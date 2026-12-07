// Runtime del estilo «Glifos» (lo incrusta glifos.py en cada página; no se carga suelto).
// Un mundo 3D hecho de caracteres: la escena three.js se dibuja chica (360×640) y un sombreador la pinta como una rejilla de
// glifos monoespaciados. Tubería por cuadro:
//   escena → RT lineal con mipmaps (alfa = alfabeto del objeto)
//   → 3 pasadas «glifo» (60×80, 30×40 y 15×20 celdas): 6 muestras por celda (2×3) → el glifo cuya FORMA se parece más
//     (no solo su densidad: los contornos salen con / \ | _ …) dentro del alfabeto del objeto, + color reforzado de la celda
//   → pasada final a 1080×1920: cada bloque de 72×96 px elige nivel (celdas de 18, 36 o 72 px) según los focos de resolución,
//     pinta el glifo desde el atlas nativo de ese nivel, polvo de fondo, brillo de fósforo barato, la capa de texto nítido
//     (lienzo 2D ajustado a la misma rejilla) y la OLA de cambio de sección.
// Todo es función pura del tiempo GLOBAL t (segundos del video final): nada de relojes ni azar sin semilla. La ola depende
// solo de (celda, t, lista global de cortes), así que las dos páginas de un empalme pintan exactamente lo mismo en el corte.
// El mundo de cada episodio es el cuerpo de una función async (K, THREE, T) que declara escenas con K.escena(...).
import * as THREE from 'three';

const CFG = window.__GLIFOS;
const FUENTES = ['700 60px "JetBrains Mono"', '800 60px "JetBrains Mono"'];
await Promise.all(FUENTES.map(f => document.fonts.load(f, 'Aa0@#ñ¿·')));
await document.fonts.ready;
{ const m = FUENTES.filter(f => !document.fonts.check(f)); if (m.length) throw new Error('faltan fuentes: ' + m); }

const W = 1080, H = 1920, AS = W / H, CW = 18, CH = 24, COLS = 60, ROWS = 80, RW = 360, RH = 640;
const el = document.getElementById('c3');
const ren = new THREE.WebGLRenderer({ antialias: false, alpha: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
ren.setPixelRatio(1);
ren.setSize(W, H);
ren.autoClear = false;
el.appendChild(ren.domElement);
ren.domElement.addEventListener('webglcontextlost', () => { window.__perdido = true });

const scene = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(30, AS, .1, 400);
scene.add(cam);

// ---------- paleta ----------
const C = { fondo: '#05070a', blanco: '#e9eff3', verde: '#3DFF8A', ambar: '#FFB000', cian: '#49d6ff', rojo: '#ff3b5c', magenta: '#ff3df0', gris: '#6d7b88', acero: '#93a1ae', tinta: '#05070a', panel: '#1a2630' };

// ---------- tiempo, azar y curvas ----------
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const k = (t, a, d) => cl((t - a) / d);
const eo = p => 1 - Math.pow(1 - p, 3);
const ei = p => p * p * p;
const eio = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
const eb = p => { const c = 1.9, c3 = c + 1; return 1 + c3 * Math.pow(p - 1, 3) + c * Math.pow(p - 1, 2) };
const mix = (a, b, p) => a + (b - a) * p;
const h = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x) };
// kf(t, [[t0, v0], [t1, v1, curva?], …]) → valor (número o arreglo) interpolado; fuera del rango se queda en el extremo
const kf = (t, K_) => {
  if (t <= K_[0][0]) return K_[0][1];
  for (let i = 1; i < K_.length; i++) {
    if (t < K_[i][0]) {
      const [t0, v0] = K_[i - 1], [t1, v1, f] = K_[i], p = (f || eio)((t - t0) / (t1 - t0));
      return Array.isArray(v0) ? v0.map((v, j) => mix(v, v1[j], p)) : mix(v0, v1, p);
    }
  }
  return K_[K_.length - 1][1];
};

// ---------- alfabetos: cada objeto puede estar hecho de sus propias letras ----------
// El 0 es el de código (puntuación y dígitos). alf(' .:timerTIMER') registra otro y devuelve su número (va en el alfa de la escena).
const CHARS = ' ' + Array.from({ length: 94 }, (_, i) => String.fromCharCode(33 + i)).join('') + '·¿¡ñáéíóú';
const NA = 16, NR = Math.ceil(CHARS.length / NA), MAXG = 64;
const ALFS = [' .,:;\'"-_~=+*<>/\\|(){}[]!?#$%&@0123456789'];
const alf = s => {
  let i = ALFS.indexOf(s);
  if (i < 0) { i = ALFS.length; if (i > 15) throw new Error('glifos: máximo 16 alfabetos por página'); ALFS.push(s) }
  return i;
};

// ---------- atlas de glifos (uno nativo por nivel: 18×24, 36×48 y 72×96 px; nada se reescala) ----------
const lienzoAtlas = L => {
  const cw = CW << L, ch = CH << L, px = 27 << L;
  const c = document.createElement('canvas'); c.width = NA * cw; c.height = NR * ch;
  const g = c.getContext('2d');
  g.fillStyle = '#000'; g.fillRect(0, 0, c.width, c.height);
  g.fillStyle = '#fff'; g.font = `800 ${px}px "JetBrains Mono"`; g.textAlign = 'center'; g.textBaseline = 'alphabetic';
  [...CHARS].forEach((s, i) => {
    const x = (i % NA) * cw, y = Math.floor(i / NA) * ch;
    g.save(); g.beginPath(); g.rect(x, y, cw, ch); g.clip();
    g.fillText(s, x + cw / 2, y + ch * .5 + px * .36);
    g.restore();
  });
  return c;
};
const ATL = [0, 1, 2].map(lienzoAtlas);
const texLienzo = c => { const t = new THREE.CanvasTexture(c); t.flipY = false; t.minFilter = t.magFilter = THREE.NearestFilter; t.generateMipmaps = false; t.colorSpace = THREE.NoColorSpace; return t };
const TA = ATL.map(texLienzo);
// forma de cada glifo: cobertura media en 6 zonas (2 columnas × 3 renglones), normalizada al máximo de cada zona
const FORMA = (() => {
  const c = ATL[1], cw = CW * 2, ch = CH * 2, d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
  const F = [...CHARS].map((_, i) => {
    const x0 = (i % NA) * cw, y0 = Math.floor(i / NA) * ch, v = [];
    for (let r = 0; r < 3; r++) for (let q = 0; q < 2; q++) {
      let s = 0;
      for (let y = 0; y < ch / 3; y++) for (let x = 0; x < cw / 2; x++) s += d[4 * ((y0 + r * ch / 3 + y) * c.width + x0 + q * cw / 2 + x)];
      v.push(s / (255 * cw / 2 * ch / 3));
    }
    return v;
  });
  const mx = [0, 1, 2, 3, 4, 5].map(j => Math.max(...F.map(v => v[j])));
  return F.map(v => v.map((x, j) => x / mx[j]));
})();
const IDX = s => { const i = CHARS.indexOf(s); return i < 0 ? 0 : i };

// ---------- materiales y mallas (el alfa que escriben = alfabeto / 16) ----------
const conAlf = (m, a = 0) => {
  m.userData.alf = { value: a / 16 };
  m.onBeforeCompile = sh => {
    sh.uniforms.uAlf = m.userData.alf;
    sh.fragmentShader = 'uniform float uAlf;\n' + sh.fragmentShader.replace('#include <dithering_fragment>', '#include <dithering_fragment>\n gl_FragColor.a = uAlf;');
  };
  return m;
};
// mat('#fff', {alf, emis, ei, emap, plano (caras planas), map, lado}) → material con luz (Lambert)
const mat = (c, o = {}) => conAlf(new THREE.MeshLambertMaterial({ color: c, emissive: o.emis || '#000', emissiveIntensity: o.ei ?? 1, flatShading: !!o.plano, map: o.map || null, emissiveMap: o.emap || null, side: o.lado ?? THREE.FrontSide, alphaTest: o.alphaTest || 0 }), o.alf);
// material que brilla solo (no recibe luz): i = brillo
const luzm = (c, i = 1, o = {}) => conAlf(new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(i), map: o.map || null, side: o.lado ?? THREE.FrontSide, alphaTest: o.alphaTest || 0 }), o.alf);
const pinta = (m, c, i = 1) => { m.color.set(c).multiplyScalar(i); return m };
const malla = (geo, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); return o };
const caja = (w, hh, d, m, x = 0, y = 0, z = 0) => malla(new THREE.BoxGeometry(w, hh, d), m, x, y, z);
const cil = (r1, r2, hh, m, x = 0, y = 0, z = 0, seg = 32) => malla(new THREE.CylinderGeometry(r1, r2, hh, seg), m, x, y, z);
const bola = (r, m, x = 0, y = 0, z = 0) => malla(new THREE.SphereGeometry(r, 32, 20), m, x, y, z);
const toro = (r, g, m, x = 0, y = 0, z = 0, arco = Math.PI * 2) => malla(new THREE.TorusGeometry(r, g, 10, 48, arco), m, x, y, z);
const grupo = (x = 0, y = 0, z = 0, ...hijos) => { const g = new THREE.Group(); g.position.set(x, y, z); hijos.length && g.add(...hijos); return g };

// ---------- luces: una clave dura (para que la rampa se lea) y un relleno tenue ----------
const clave = new THREE.DirectionalLight('#ffffff', 3.2); clave.position.set(-7, 10, 12);
const relleno = new THREE.HemisphereLight('#9db8ff', '#0c141c', .55);
scene.add(clave, relleno);

// ---------- primitivas 3D (siluetas gruesas: tienen que reconocerse a 60×80 celdas) ----------
// rotulo('5', {alto, color, alf, capas}) → letras gigantes con fondo (varias capas hacia atrás): un «5» hecho de cincos
const rotulo = (s, o = {}) => {
  const px = 220, f = `800 ${px}px "JetBrains Mono"`, c = document.createElement('canvas'), g = c.getContext('2d');
  g.font = f; const tw = Math.ceil(g.measureText(s).width);
  c.width = tw + 40; c.height = Math.round(px * 1.2);
  g.font = f; g.fillStyle = '#fff'; g.textBaseline = 'alphabetic'; g.fillText(s, 20, px * .95);
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace;
  const alto = o.alto || 2, hh = alto * 1.2, ww = hh * c.width / c.height, G = grupo(), n = o.capas ?? 5;
  G.userData.m = [];
  for (let i = n - 1; i >= 0; i--) {
    const m = luzm(o.color || C.blanco, (o.i ?? 1.15) * (i ? .22 : 1), { map: tex, alphaTest: .5, alf: o.alf, lado: THREE.DoubleSide });
    m.userData.f = (o.i ?? 1.15) * (i ? .22 : 1); G.userData.m.push(m);
    G.add(malla(new THREE.PlaneGeometry(ww, hh), m, 0, 0, -i * (o.fondo ?? .16) * alto));
  }
  G.userData.w = ww;
  G.color = c2 => G.userData.m.forEach(m => pinta(m, c2, m.userData.f));
  return G;
};
// servidor({w, h, d, n bahías}) → rack con bahías oscuras y leds (g.leds); origen en el centro
const servidor = (o = {}) => {
  const w = o.w || 3.2, hh = o.h || 4.4, d = o.d || 2.4, n = o.n || 4, G = grupo(), a = o.alf;
  G.add(caja(w, hh, d, mat(o.color || '#7d8c9a', { alf: a })));
  G.add(caja(w * 1.08, hh * .06, d * 1.08, mat(C.blanco, { alf: a }), 0, hh / 2, 0), caja(w * 1.08, hh * .06, d * 1.08, mat(C.gris, { alf: a }), 0, -hh / 2, 0));
  G.leds = []; G.bahias = [];
  const bh = hh * .9 / n;
  for (let i = 0; i < n; i++) {
    const y = hh * .45 - bh * (i + .5);
    const b = caja(w * .9, bh * .74, .12, mat('#dfe7ee', { alf: a }), 0, y, d / 2 + .02);
    const l = caja(w * .15, bh * .36, .1, luzm(C.verde, 1.2, { alf: a }), w * .3, y, d / 2 + .1);
    const r = caja(w * .46, bh * .2, .1, mat('#0b1117', { alf: a }), -w * .16, y, d / 2 + .1);
    G.add(b, l, r); G.leds.push(l); G.bahias.push(b);
  }
  G.led = (i, c, br = 1.2) => pinta(G.leds[i].material, c, br);
  return G;
};
const luna = (r = 1.5, o = {}) => {
  const G = grupo(), a = o.alf ?? alf(' .:·*oO0()zZ@');
  G.add(bola(r, mat('#f6f0cf', { alf: a })));
  for (const [x, y, z, s] of [[-.35, .3, .86, .26], [.3, -.2, .9, .18], [.05, .62, .75, .14], [-.5, -.45, .7, .2], [.6, .35, .68, .12]])
    G.add(bola(r * s, mat('#8c8a70', { alf: a }), x * r, y * r, z * r * .93));
  return G;
};
// reloj(r) → carátula negra (queda vacía de glifos), aro claro, marcas y manecillas gruesas que brillan; g.pon(horas con decimales)
const reloj = (r = 1.5, o = {}) => {
  const G = grupo(), a = o.alf ?? alf(' .:-|/\\=+#O0');
  const cara = cil(r, r, .3, mat(o.cara || '#020304', { alf: a })); cara.rotation.x = Math.PI / 2; G.add(cara);
  G.aro = toro(r, r * .11, mat(o.aro || C.blanco, { alf: a })); G.add(G.aro);
  for (let i = 0; i < 12; i += 3) {
    const an = i / 12 * Math.PI * 2, g = i % 3 === 0;
    const q = caja(r * (g ? .12 : .07), r * (g ? .24 : .12), .1, luzm(C.blanco, g ? .9 : .45, { alf: a }), Math.sin(an) * r * .78, Math.cos(an) * r * .78, .2);
    q.rotation.z = -an; G.add(q);
  }
  const ph = grupo(0, 0, .24), pm = grupo(0, 0, .3);
  G.mh = luzm(o.hora || C.ambar, 1.2, { alf: a }); G.mm = luzm(o.min || C.blanco, 1.2, { alf: a });
  ph.add(caja(r * .2, r * .52, .1, G.mh, 0, r * .22, 0)); pm.add(caja(r * .14, r * .76, .1, G.mm, 0, r * .34, 0));
  G.add(ph, pm, cil(r * .1, r * .1, .2, luzm(C.blanco, 1, { alf: a }), 0, 0, .34).rotateX(Math.PI / 2));
  G.pon = hh => { ph.rotation.z = -(hh % 12) / 12 * Math.PI * 2; pm.rotation.z = -(hh % 1) * Math.PI * 2 };
  G.pon(0);
  return G;
};
// globo(r) → planeta con continentes, 24 husos y dos franjas: g.aqui (verde, al frente con rot. 0) y g.alla (roja, 6 husos al este)
const globo = (r = 1.8, o = {}) => {
  const c = document.createElement('canvas'); c.width = 768; c.height = 384; const g = c.getContext('2d');
  g.fillStyle = '#1b5cc0'; g.fillRect(0, 0, 768, 384);
  g.fillStyle = '#39d98a';
  for (const [x, y, rx, ry, a] of [[150, 120, 70, 50, .3], [190, 250, 38, 70, -.2], [400, 110, 60, 46, 0], [420, 220, 44, 66, .2], [560, 130, 96, 52, -.1], [640, 260, 46, 28, 0], [60, 70, 40, 22, 0], [300, 60, 30, 18, 0]]) {
    g.beginPath(); g.ellipse(x, y, rx, ry, a, 0, Math.PI * 2); g.fill();
  }
  g.fillStyle = '#eaf6ff'; g.fillRect(0, 0, 768, 22); g.fillRect(0, 362, 768, 22);
  g.fillStyle = 'rgba(255,255,255,.55)';
  for (let i = 0; i < 24; i++) g.fillRect(i * 32 - 2, 0, 4, 384);
  g.fillRect(0, 190, 768, 4);
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.wrapS = THREE.RepeatWrapping;
  const G = grupo(), a = o.alf ?? alf(' .:-+=~UTC0123456789#@');
  G.eje = grupo(); G.add(G.eje);
  G.eje.add(bola(r, mat('#ffffff', { map: tex, alf: a, emis: '#ffffff', emap: tex, ei: .32 })));
  const franja = (phi, col) => malla(new THREE.SphereGeometry(r * 1.03, 6, 24, phi - Math.PI / 24, Math.PI / 12, .25, Math.PI - .5), luzm(col, 1.2, { alf: a }));
  G.aqui = franja(Math.PI / 2, C.verde); G.alla = franja(Math.PI, C.rojo);
  G.eje.add(G.aqui, G.alla);
  G.rotation.z = -.2;
  return G;
};
// engrane(r, dientes) → rueda dentada extruida (gira sobre z)
const engrane = (r = 2, n = 10, o = {}) => {
  const s = new THREE.Shape(), ri = r * .78, da = Math.PI * 2 / n, P = (rad, an) => [Math.cos(an) * rad, Math.sin(an) * rad];
  for (let i = 0; i < n; i++) {
    const a = i * da;
    [P(ri, a), P(ri, a + da * .22), P(r, a + da * .32), P(r, a + da * .68), P(ri, a + da * .78)].forEach((p, j) => (i === 0 && j === 0) ? s.moveTo(...p) : s.lineTo(...p));
  }
  s.closePath();
  const hoyo = new THREE.Path(); hoyo.absarc(0, 0, r * (o.hoyo ?? .3), 0, Math.PI * 2, true); s.holes.push(hoyo);
  const gr = o.g ?? .6, geo = new THREE.ExtrudeGeometry(s, { depth: gr, bevelEnabled: false, curveSegments: 20 }); geo.translate(0, 0, -gr / 2);
  return malla(geo, mat(o.color || C.blanco, { plano: true, alf: o.alf, emis: o.color || C.blanco, ei: o.ei ?? .12 }));
};
// forma([[x, y], …], grosor, material) → silueta extruida centrada en z
const forma = (pts, gr, m) => {
  const s = new THREE.Shape(); pts.forEach((p, i) => i ? s.lineTo(p[0], p[1]) : s.moveTo(p[0], p[1])); s.closePath();
  const geo = new THREE.ExtrudeGeometry(s, { depth: gr, bevelEnabled: false }); geo.translate(0, 0, -gr / 2);
  return malla(geo, m);
};
// archivo(w, h) → hoja con la esquina doblada y renglones
const archivo = (w = 2.2, hh = 2.9, o = {}) => {
  const G = grupo(), q = w * .28, a = o.alf;
  G.hoja = forma([[-w / 2, -hh / 2], [w / 2, -hh / 2], [w / 2, hh / 2 - q], [w / 2 - q, hh / 2], [-w / 2, hh / 2]], .14, mat(o.color || C.blanco, { alf: a, plano: true }));
  G.add(G.hoja, forma([[w / 2 - q, hh / 2 - q], [w / 2, hh / 2 - q], [w / 2 - q, hh / 2]], .2, mat(C.gris, { alf: a, plano: true })));
  const n = o.n ?? 4;
  for (let i = 0; i < n; i++) G.add(caja(w * (i % 2 ? .5 : .68), hh * .07, .06, mat(o.tinta || '#141c24', { alf: a }), -w * (i % 2 ? .09 : 0), hh * .18 - i * hh * .17, .09));
  return G;
};
// piezas que encajan: 'izq' tiene la pestaña a la derecha, 'der' la muesca a la izquierda (se unen con centros a ±w/2)
const pieza = (lado, o = {}) => {
  const w = o.w || 3, hh = o.h || 3.4, t = hh * .2, t2 = w * .28, m = mat(o.color || C.ambar, { alf: o.alf, plano: true, emis: o.color || C.ambar, ei: .18 });
  const pts = lado === 'izq'
    ? [[-w / 2, -hh / 2], [w / 2, -hh / 2], [w / 2, -t], [w / 2 + t2, -t], [w / 2 + t2, t], [w / 2, t], [w / 2, hh / 2], [-w / 2, hh / 2]]
    : [[-w / 2, -hh / 2], [w / 2, -hh / 2], [w / 2, hh / 2], [-w / 2, hh / 2], [-w / 2, t], [-w / 2 + t2, t], [-w / 2 + t2, -t], [-w / 2, -t]];
  return forma(pts, o.g ?? .7, m);
};
// boton(r) → símbolo de encendido (aro abierto + barra); g.pon(color, brillo)
const boton = (r = 1.2, o = {}) => {
  const G = grupo(), a = o.alf ?? alf(' .:-|()01OI');
  G.m = luzm(C.verde, 1.2, { alf: a });
  const base = cil(r * 1.5, r * 1.5, .3, mat('#141d26', { alf: a })); base.rotation.x = Math.PI / 2; base.position.z = -.3;
  const aro = toro(r, r * .2, G.m, 0, 0, 0, Math.PI * 1.55); aro.rotation.z = Math.PI / 2 + Math.PI * .225;
  G.add(base, aro, caja(r * .36, r * 1.05, r * .36, G.m, 0, r * .62, 0));
  G.pon = (c, br = 1.2) => pinta(G.m, c, br);
  return G;
};
const cubo = (l = 1, color = C.cian, o = {}) => caja(l, l, l, mat(color, { alf: o.alf, plano: true, emis: color, ei: o.ei ?? .3 }));
// suelo(y) → retícula que se pierde en el horizonte (uZ la desplaza: s.material.uniforms.uZ.value = t * vel)
const suelo = (y = -4.6, o = {}) => {
  const m = new THREE.ShaderMaterial({
    uniforms: { uC: { value: new THREE.Color(o.color || '#2b8fb5') }, uZ: { value: 0 }, uAlf: { value: (o.alf ?? alf(' .,-_=+:/\\|')) / 16 }, uP: { value: o.paso || 3.2 }, uI: { value: o.i ?? 1.05 } },
    vertexShader: 'varying vec3 vW;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
    fragmentShader: `uniform vec3 uC;uniform float uZ,uAlf,uP,uI;varying vec3 vW;
    void main(){vec2 q=(vW.xz+vec2(0.,uZ))/uP;vec2 g=abs(fract(q-.5)-.5)/fwidth(q);float l=1.-min(min(g.x,g.y)/3.,1.);
     float f=exp(-max(-vW.z,0.)*.075-max(vW.z,0.)*.035-abs(vW.x)*.05);gl_FragColor=vec4(uC*l*f*uI,uAlf);}`,
  });
  const p = malla(new THREE.PlaneGeometry(240, 240), m, 0, y, 0); p.rotation.x = -Math.PI / 2;
  return p;
};
// enlace(a, b, grosor, material) → barra entre dos puntos
const enlace = (a, b, gr, m) => {
  const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), o = cil(gr, gr, A.distanceTo(B), m, 0, 0, 0, 8);
  o.position.copy(A).add(B).multiplyScalar(.5); o.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.clone().sub(A).normalize());
  return o;
};

// ---------- escenas ----------
const ESC = [];
// K.escena(id, a, b, {polvo, pc}, (g, K) => (t, u, p) => {…}): g = grupo de la escena; u = segundos desde a; p = avance 0–1
const escena = (id, a, b, opts, haz) => ESC.push({ id, a, b, opts: opts || {}, haz });
const CAM = { p: new THREE.Vector3(0, 0, 35.83), l: new THREE.Vector3(), fov: 30, roll: 0 };
const camara = (p, l, fov = 30, roll = 0) => { CAM.p.set(...p); CAM.l.set(...l); CAM.fov = fov; CAM.roll = roll };
// con c = [0,0,0], d = 35.83 y fov 30, una unidad del mundo en z = 0 son 100 px (x: 540 + 100·x, y: 960 − 100·y)
const orbita = (t, o = {}) => {
  const c = o.c || [0, 0, 0], d = (o.d ?? 35.83) * (1 + (o.resp ?? .025) * Math.sin(t * .47)), az = o.az ?? .1 * Math.sin(t * .33), e = o.el ?? .06;
  camara([c[0] + d * Math.sin(az) * Math.cos(e), c[1] + d * Math.sin(e), c[2] + d * Math.cos(az) * Math.cos(e)], c, o.fov ?? 30, o.roll ?? 0);
};
const FOCOS = [], ANCLAS = {}, PEND = [];
let GORDO = 0;
const V3 = new THREE.Vector3();
const mundoDe = o => o.isObject3D ? o.getWorldPosition(new THREE.Vector3()) : new THREE.Vector3(...o);
// foco(objeto | [x,y,z], radio px, cantidad 0–1): alrededor de ese punto la rejilla engorda (1 = celdas de 72 px)
const foco = (o, r, a) => { if (a > 0) PEND.push(['f', o, r, a]) };
// ancla(nombre, objeto | [x,y,z], dx, dy): punto de pantalla al que se pega un texto (dx, dy en unidades del mundo)
const ancla = (n, o, dx = 0, dy = 0) => PEND.push(['a', o, n, dx, dy]);
// golpe: toda la rejilla engorda un instante
const gordo = a => { GORDO = Math.max(GORDO, a) };
const golpe = (t, t0, d = .22, f = 1) => { if (t >= t0 && t < t0 + d) gordo(f * (1 - (t - t0) / d)) };
// llega(o, t, t0, {r, d, s}): el objeto aparece en t0 como unos pocos caracteres gigantes y se resuelve en d segundos
const llega = (o, t, t0, q = {}) => {
  o.visible = t >= t0 - 1e-6;
  if (!o.visible) return 0;
  const d = q.d ?? .5, p = k(t, t0, d);
  if (p < 1) foco(o, q.r ?? 260, 1 - p);
  if (q.s !== undefined) o.scale.setScalar(q.s * (.55 + .45 * eb(k(t, t0, .3))));
  return p;
};
// sale(o, t, t1[, s]): se encoge en 0.14 s y desaparece en t1 (sin desvanecer). Sin s multiplica la escala que ya puso llega() en este cuadro
const sale = (o, t, t1, s) => {
  const f = Math.max(.001, 1 - ei(k(t, t1 - .14, .14)));
  s === undefined ? o.scale.multiplyScalar(f) : o.scale.setScalar(s * f);
  if (t >= t1 - 1e-6) o.visible = false;
};

const K = {
  THREE, scene, cam, C, W, H, cl, k, eo, ei, eio, eb, mix, h, kf, alf, mat, luzm, pinta, malla, caja, cil, bola, toro, grupo, forma, rotulo, servidor, luna, reloj, globo,
  engrane, archivo, pieza, boton, cubo, suelo, enlace, escena, camara, orbita, foco, ancla, gordo, golpe, llega, sale, clave, relleno,
};

await (async (K, THREE, T) => { __MUNDO__ })(K, THREE, CFG.T || {});

// solo se construyen las escenas que tocan el tramo de la página
const MIAS = ESC.filter(e => e.b > CFG.S0 + 1e-3 && e.a < CFG.S1 - 1e-3).sort((x, y) => x.a - y.a);
if (!MIAS.length) throw new Error('glifos: la página no tiene escenas en su tramo');
for (const e of MIAS) { e.g = new THREE.Group(); e.g.visible = false; scene.add(e.g); e.u = e.haz(e.g, K) }

// ---------- tabla de alfabetos (textura flotante: por glifo, sus 6 valores de forma y su índice en el atlas) ----------
const TAB = (() => {
  const d = new Float32Array(MAXG * 2 * 16 * 4);
  ALFS.forEach((s, r) => {
    const cs = [...new Set([' ', ...s])].filter(c => CHARS.includes(c)).slice(0, MAXG);
    // densidad ecualizada: el glifo de rango r (de menos a más tinta) responde a la luminancia r/(n−1); así una zona lisa
    // recorre toda la rampa del alfabeto y la forma decide entre glifos de tinta parecida
    const den = cs.map(c => FORMA[CHARS.indexOf(c)].reduce((q, x) => q + x, 0) / 6);
    const ord = cs.map((_, j) => j).sort((x, y) => den[x] - den[y]), rango = []; ord.forEach((j, r) => { rango[j] = r / Math.max(1, cs.length - 1) });
    cs.forEach((c, j) => {
      const i = CHARS.indexOf(c), f = den[j] > 1e-4 ? rango[j] / den[j] : 0, v = FORMA[i].map(x => Math.min(1.25, x * f)), o = (r * MAXG * 2 + j * 2) * 4;
      d.set([v[0], v[1], v[2], i, v[3], v[4], v[5], 1], o);
    });
  });
  const t = new THREE.DataTexture(d, MAXG * 2, 16, THREE.RGBAFormat, THREE.FloatType); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true;
  return t;
})();

// ---------- blancos de render ----------
const RS = new THREE.WebGLRenderTarget(RW, RH, { type: THREE.HalfFloatType, format: THREE.RGBAFormat, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter, depthBuffer: true });
const RG = [0, 1, 2].map(L => new THREE.WebGLRenderTarget(COLS >> L, ROWS >> L, { type: THREE.UnsignedByteType, format: THREE.RGBAFormat, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, depthBuffer: false, generateMipmaps: false }));
const VQ = 'void main(){gl_Position=vec4(position.xy,0.,1.);}';
const qcam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), qgeo = new THREE.PlaneGeometry(2, 2);
const cuadro = m => { const s = new THREE.Scene(); const q = new THREE.Mesh(qgeo, m); q.frustumCulled = false; s.add(q); return s };

// pasada «glifo»: por celda, 6 muestras de luminancia → el glifo del alfabeto con la forma más parecida, y el color de la celda
const MG = new THREE.ShaderMaterial({
  uniforms: { tS: { value: RS.texture }, tTab: { value: TAB }, uN: { value: new THREE.Vector2(COLS, ROWS) }, uLod: { value: 1.5 }, uGan: { value: 2.1 }, uExp: { value: 1.5 } },
  vertexShader: VQ, depthTest: false, depthWrite: false,
  fragmentShader: `precision highp float;
  uniform sampler2D tS, tTab; uniform vec2 uN; uniform float uLod, uGan, uExp;
  float lum(vec3 c){ return dot(c, vec3(.2126, .7152, .0722)); }
  void main(){
    vec2 cel = floor(gl_FragCoord.xy), sz = 1. / uN, uv0 = cel * sz;
    float v[6]; vec3 cs = vec3(0.); float m = 0.;
    for (int i = 0; i < 6; i++) {
      vec2 q = vec2((float(i - (i / 2) * 2) + .5) / 2., (2.5 - float(i / 2)) / 3.);
      vec3 c = max(textureLod(tS, uv0 + q * sz, uLod).rgb, 0.); cs += c;
      float l = pow(clamp(lum(c) * uGan, 0., 1.), .4545); v[i] = l; m = max(m, l);
    }
    vec3 c = cs / 6.;
    float L = pow(clamp(lum(c) * uGan, 0., 1.), .4545);
    if (m > 1e-4) for (int i = 0; i < 6; i++) v[i] = m * pow(v[i] / m, uExp);
    ivec2 ts = textureSize(tS, 0);
    int al = int(floor(texelFetch(tS, ivec2((cel + .5) * sz * vec2(ts)), 0).a * 16. + .5));
    float mejor = 1e9, idx = 0.;
    for (int j = 0; j < ${MAXG}; j++) {
      vec4 a = texelFetch(tTab, ivec2(j * 2, al), 0), b = texelFetch(tTab, ivec2(j * 2 + 1, al), 0);
      if (b.a < .5) break;
      vec3 d0 = vec3(v[0], v[1], v[2]) - a.rgb, d1 = vec3(v[3], v[4], v[5]) - b.rgb;
      float d = dot(d0, d0) + dot(d1, d1);
      if (d < mejor) { mejor = d; idx = a.a; }
    }
    float mx = max(max(c.r, c.g), max(c.b, 1e-5));
    vec3 col = pow(c / mx, vec3(.4545));
    col = clamp(mix(vec3(dot(col, vec3(.3333))), col, 1.3), 0., 1.) * mix(.5, 1., smoothstep(.05, .75, L));
    if (L < .06) { idx = 0.; col *= L / .06; }
    gl_FragColor = vec4(col, idx / 255.);
  }`,
});
const SG = cuadro(MG);

// ---------- capa de texto nítido (lienzo 2D ajustado a la rejilla; entra al sombreador final como textura) ----------
const tc = document.createElement('canvas'); tc.width = W; tc.height = H;
const tg = tc.getContext('2d');
const TT = texLienzo(tc);
const BH = { 45: 48, 60: 72, 90: 120, 120: 144, 150: 192 };
const SCR = '#$%&@*+=<>/\\|{}[]01?!;:';
// estilos: mayúscula = bloque invertido (selección de terminal); minúscula = letra de color; '' = casi blanco; g = gris
const TONO = { v: C.verde, a: C.ambar, c: C.cian, r: C.rojo, m: C.magenta, b: C.blanco, g: C.gris };
const estilo = e => { const lo = (e || '').toLowerCase(), inv = !!e && e !== lo, c = TONO[lo[0]] || C.blanco; return inv ? [C.tinta, c] : [c, null] };
const hI = (a, b, c) => { let x = (Math.imul(a | 0, 374761393) + Math.imul(b | 0, 668265263) + Math.imul(c | 0, 2147483647)) | 0; x = Math.imul(x ^ (x >>> 13), 1274126177); return ((x ^ (x >>> 16)) >>> 0) };
const aj = (v, m) => Math.round(v / m) * m;
const fmt = (o, t) => {
  const v = kf(t, o.k.map(q => [q[0], q[1], q[2] === 'l' ? (x => x) : q[2] === 'o' ? eo : eio]));
  if (o.f === 'hm') { const m = ((Math.round(v) % 1440) + 1440) % 1440; return String(Math.floor(m / 60)).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0') }
  return (o.pre || '') + Math.round(v) + (o.suf || '');
};
let R0 = [], R1 = [], GL = [], LN = [];
const especial = (ch, x, y, cw, bh, px, col) => {
  // ✓ ✗ │ no vienen en el subconjunto de la fuente: se trazan a mano dentro de su celda
  tg.strokeStyle = col; tg.lineWidth = px * .13; tg.lineCap = 'square'; tg.lineJoin = 'miter';
  const cx = x + cw / 2, cy = y + bh / 2, s = px * .3;
  tg.beginPath();
  if (ch === '✓') { tg.moveTo(cx - s * .85, cy + s * .05); tg.lineTo(cx - s * .25, cy + s * .7); tg.lineTo(cx + s * .9, cy - s * .75) }
  else if (ch === '✗') { tg.moveTo(cx - s * .75, cy - s * .75); tg.lineTo(cx + s * .75, cy + s * .75); tg.moveTo(cx + s * .75, cy - s * .75); tg.lineTo(cx - s * .75, cy + s * .75) }
  else { tg.lineWidth = px * .08; tg.moveTo(cx, y + bh * .12); tg.lineTo(cx, y + bh * .88) }
  tg.stroke();
};
const linea = (it, t) => {
  if (t < it.a - 1e-6 || t >= it.b - 1e-6) return;
  const px = it.px, cw = px * .6, bh = BH[px], pad = it.pad ?? Math.min(18, cw / 2);
  let x = it.x, y = it.y;
  if (it.anc) { const A = ANCLAS[it.anc]; if (!A) return; x = aj(A[0] + it.x, CW / 2); y = aj(A[1] + it.y, CH / 2) }
  const txts = it.s.map(sg => typeof sg.x === 'object' ? fmt(sg.x, t) : sg.x);
  const n = txts.reduce((q, s) => q + [...s].length, 0);
  if (it.al === 'c') x -= aj(n * cw / 2, CW / 2); else if (it.al === 'd') x -= n * cw;
  const sale_ = it.rev !== 0 && t > it.b - .1, paso = Math.floor(t * 30);
  let i = 0, fin = x, vis = false;
  it.s.forEach((sg, si) => {
    const s = [...txts[si]], m = s.length, e = (sg.t3 != null && t >= sg.t3) ? sg.e3 : (sg.t2 != null && t >= sg.t2) ? sg.e2 : sg.e, [fg, bg] = estilo(e);
    const tecla = (sg.fx || it.fx) === 'tecla', cps = it.cps || 30, d = tecla ? m / cps : cl(.05 * m, .16, .4);
    if (t >= sg.t - 1e-6) for (let j = 0; j < m; j++) {
      const X = x + (i + j) * cw, ch = s[j];
      if (tecla) { if (t < sg.t + (j + 1) / cps) continue } else if (t < sg.t + d * .45 * j / m) continue;
      const res = (tecla || t >= sg.t + d * (j + 1) / m) && !(sale_ && hI(j, i, paso) % 3);
      R0.push([X - pad, y, cw + 2 * pad, bh]);
      if (bg && res) R1.push([X, y + bh * .06, cw + .5, bh * .88, bg]);
      if (res) { if (ch !== ' ') GL.push([ch, X, y, px, bh, fg]) }
      else GL.push([SCR[hI(j + i * 7, it.y, paso) % SCR.length], X, y, px, bh, bg || (fg === C.blanco ? C.verde : fg)]);
      if (sg.tach != null && t >= sg.tach) LN.push([X, y + bh * .52, cw, px * .09, C.rojo]);
      fin = X + cw; vis = true;
    }
    i += m;
  });
  // cursor de bloque: sólido mientras se teclea, luego parpadea
  if (it.cur && t >= it.cur[0] && t < it.cur[1]) {
    const ult = it.s[it.s.length - 1], tecleando = t < ult.t + [...txts[txts.length - 1]].length / (it.cps || 30) + .12;
    if (tecleando || Math.floor(t * 2.6) % 2 === 0) { R0.push([fin - pad, y, cw + 2 * pad, bh]); R1.push([fin + cw * .08, y + bh * .12, cw * .84, bh * .76, TONO[it.cc || 'v']]) }
  }
};
// línea de estado tipo vim/tmux (idéntica en todas las páginas) + miga markdown de la sección + avance del video
const BAR = [156, 216, 276];
const estado = t => {
  const px = 45, cw = 27, y = BAR[0], bh = BAR[1] - BAR[0];
  tg.fillStyle = '#dfe7ee'; tg.fillRect(0, y, W, bh);
  const partes = CFG.ESTADO || [];
  let x = 27;
  tg.font = `800 ${px}px "JetBrains Mono"`; tg.textAlign = 'center'; tg.textBaseline = 'alphabetic';
  partes.forEach((s, i) => {
    const m = [...s].length;
    if (i === 0) { tg.fillStyle = C.verde; tg.fillRect(0, y, x + m * cw + cw / 2, bh) }
    else { especial('│', x, y, cw, bh, px, '#3b4650'); x += cw * 2 }
    tg.fillStyle = C.tinta;
    [...s].forEach((ch, j) => tg.fillText(ch, x + j * cw + cw / 2, y + bh / 2 + px * .355));
    x += m * cw + (i === 0 ? cw : cw);
    if (i === 0) x -= 0;
  });
  // miga (cambia con la sección; se decodifica al cambiar)
  const M = CFG.MIGAS || []; let mi = 0; for (let i = 0; i < M.length; i++) if (t >= M[i][0] - 1e-6) mi = i;
  if (M.length) linea({ a: -1, b: 1e9, x: 27, y: BAR[1], px: 45, pad: 13.5, rev: 0, s: [{ x: M[mi][1], t: M[mi][0], e: 'v' }] }, t);
  const pc = String(Math.min(100, Math.floor(100 * t / CFG.FIN))).padStart(2, ' ') + '%';
  linea({ a: -1, b: 1e9, x: W - 27 - 27 * pc.length, y: BAR[1], px: 45, pad: 13.5, rev: 0, s: [{ x: pc, t: -1, e: 'g' }] }, t);
};
const texto = t => {
  R0 = []; R1 = []; GL = []; LN = [];
  tg.clearRect(0, 0, W, H);
  for (const it of CFG.TXT) linea(it, t);
  const pintaLote = () => {
    tg.fillStyle = '#070a0e'; for (const r of R0) tg.fillRect(r[0], r[1], r[2], r[3]);
    for (const r of R1) { tg.fillStyle = r[4]; tg.fillRect(r[0], r[1], r[2], r[3]) }
    tg.textAlign = 'center'; tg.textBaseline = 'alphabetic';
    let f = 0;
    for (const [ch, x, y, px, bh, col] of GL) {
      if ('✓✗│'.includes(ch)) { especial(ch, x, y, px * .6, bh, px, col); continue }
      if (px !== f) { tg.font = `800 ${px}px "JetBrains Mono"`; f = px }
      tg.fillStyle = col; tg.fillText(ch, x + px * .3, y + bh / 2 + px * .355);
    }
    for (const r of LN) { tg.fillStyle = r[4]; tg.fillRect(r[0], r[1], r[2], r[3]) }
    R0 = []; R1 = []; GL = []; LN = [];
  };
  pintaLote();
  estado(t); pintaLote();
  TT.needsUpdate = true;
};

// ---------- ola de cambio de sección (función de t global y de la lista global de cortes) ----------
const OLA = (CFG.CORTES || []).map(c => ({ t: c.t, tipo: c.tipo || 0, fila: c.fila || 0, c: new THREE.Color(c.c || C.verde) }));
// Lo que cubre el cuadro en el corte no es ruido: es el propio README (markdown) pasando de largo hasta el título de la sección
// que llega, en celdas de 36 px. Estilo por renglón: 1 título (#), 2 código ($, =, [..]), 3 cita (>), 0 texto.
const RDM = (CFG.README && CFG.README.length ? CFG.README : ['# README', '']);
const TR = (() => {
  const d = new Uint8Array(32 * RDM.length * 4);
  RDM.forEach((ln, r) => {
    const st = ln.startsWith('#') ? 1 : ln.startsWith('>') ? 3 : /^[$\[]|=|^\s*\//.test(ln) ? 2 : 0;
    [...ln].slice(0, 32).forEach((ch, c) => { d[(r * 32 + c) * 4] = IDX(ch); d[(r * 32 + c) * 4 + 1] = st; d[(r * 32 + c) * 4 + 3] = 255 });
  });
  const t = new THREE.DataTexture(d, 32, RDM.length, THREE.RGBAFormat, THREE.UnsignedByteType); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true;
  return t;
})();
const D = s => IDX(s);
const MF = new THREE.ShaderMaterial({
  uniforms: {
    tG0: { value: RG[0].texture }, tG1: { value: RG[1].texture }, tG2: { value: RG[2].texture }, tA0: { value: TA[0] }, tA1: { value: TA[1] }, tA2: { value: TA[2] },
    tS: { value: RS.texture }, tT: { value: TT }, tR: { value: TR }, uRn: { value: RDM.length }, uT: { value: 0 }, uG: { value: 0 }, uPolvo: { value: .05 }, uBrillo: { value: .1 },
    uF: { value: Array.from({ length: 8 }, () => new THREE.Vector4()) }, uOla: { value: new THREE.Vector4() }, uOc: { value: new THREE.Color(C.verde) },
    uPc: { value: new THREE.Color('#5d7f95') }, uFondo: { value: new THREE.Color(C.fondo) }, uBar: { value: new THREE.Vector2(BAR[0], BAR[2]) },
    uDust: { value: [D('.'), D('·'), D('+'), D('*'), D(':'), D('\''), D('`'), D(',')] },
  },
  vertexShader: VQ, depthTest: false, depthWrite: false,
  fragmentShader: `precision highp float;
  uniform sampler2D tG0, tG1, tG2, tA0, tA1, tA2, tS, tT, tR;
  uniform float uT, uG, uPolvo, uBrillo, uRn; uniform vec4 uF[8]; uniform vec4 uOla; uniform vec3 uOc, uPc, uFondo; uniform vec2 uBar; uniform float uDust[8];
  float h21(vec2 p){ vec3 q = fract(vec3(p.xyx) * .1031); q += dot(q, q.yzx + 33.33); return fract((q.x + q.y) * q.z); }
  float h31(vec3 p){ p = fract(p * .1031); p += dot(p, p.zyx + 31.32); return fract((p.x + p.y) * p.z); }
  float masc(int L, float idx, vec2 f){
    ivec2 cs = ivec2(${CW}, ${CH}) * (1 << L);
    ivec2 q = ivec2(int(mod(idx, ${NA}.)), int(idx / ${NA}.)) * cs + ivec2(clamp(f, 0., .9999) * vec2(cs));
    return L == 0 ? texelFetch(tA0, q, 0).r : L == 1 ? texelFetch(tA1, q, 0).r : texelFetch(tA2, q, 0).r;
  }
  vec4 celda(int L, ivec2 c){
    ivec2 n = ivec2(${COLS}, ${ROWS}) / (1 << L), q = ivec2(clamp(c.x, 0, n.x - 1), n.y - 1 - clamp(c.y, 0, n.y - 1));
    return L == 0 ? texelFetch(tG0, q, 0) : L == 1 ? texelFetch(tG1, q, 0) : texelFetch(tG2, q, 0);
  }
  void main(){
    vec2 p = vec2(gl_FragCoord.x, ${H}. - gl_FragCoord.y);
    vec2 c0 = floor(p / vec2(${CW}., ${CH}.)), blk = floor(p / vec2(72., 96.));
    // nivel de la rejilla en este bloque: los focos (objetos que llegan) y los golpes la engordan; cada bloque se resuelve a su ritmo
    float hb = h21(blk + 7.3), a = uG; vec2 bc = (blk + .5) * vec2(72., 96.);
    for (int i = 0; i < 8; i++) { vec4 F = uF[i]; if (F.w > 0.) a = max(a, F.w * step(distance(bc, F.xy), F.z)); }
    int L = a > .5 + .4 * hb ? 2 : (a > .08 + .34 * hb ? 1 : 0);
    vec2 cs = vec2(${CW}., ${CH}.) * exp2(float(L)), c = floor(p / cs), f = fract(p / cs);
    vec4 g = celda(L, ivec2(c));
    float idx = floor(g.a * 255. + .5);
    vec3 col = uFondo + g.rgb * g.rgb * .22;
    col = mix(col, g.rgb, masc(L, idx, f));
    // polvo de caracteres en las celdas vacías
    if (idx < .5 && L == 0) {
      float hd = h21(c0 + 91.7);
      if (hd < uPolvo) {
        float tw = h31(vec3(c0, floor(uT * 2.2 + hd * 40.)));
        col = mix(col, uPc * (.3 + .7 * tw), masc(0, uDust[int(h21(c0 + 3.3) * 7.99)], fract(p / vec2(${CW}., ${CH}.))) * step(.25, tw));
      }
    }
    // brillo de fósforo: la escena muy desenfocada (un mip alto) sumada debajo
    col += sqrt(max(textureLod(tS, gl_FragCoord.xy / vec2(${W}., ${H}.), 4.2).rgb, 0.)) * uBrillo;
    vec4 tx = texelFetch(tT, ivec2(p), 0);
    bool barra = p.y >= uBar.x && p.y < uBar.y;
    if (uOla.z > .5) {
      float tw = uOla.x; int tp = int(uOla.y + .5);
      vec2 n = c0 / vec2(${COLS - 1}., ${ROWS - 1}.);
      float s = tp == 0 ? n.x : tp == 1 ? 1. - n.x : tp == 2 ? n.y : tp == 3 ? 1. - n.y : tp == 4 ? (n.x + n.y) * .5 : tp == 5 ? 1. - (n.x + n.y) * .5 : clamp(length(n - .5) * 1.414, 0., 1.);
      float tin = -.30 + s * .16 + h21(vec2(c0.x, 3.1)) * .06 + h21(c0) * .02;
      float tout = .08 + s * .16 + h21(vec2(c0.x, 9.9)) * .06;
      if (tw > tin && tw < tout) {
        col = uFondo;
        if (tw - tin < .075 || tout - tw < .065) {
          // orillas de la ola: revoltura de caracteres (celdas de los tres tamaños)
          float bk = floor(uT * 7.);
          int LL = h31(vec3(floor(p / vec2(72., 96.)), bk)) < .1 ? 2 : (h31(vec3(floor(p / vec2(36., 48.)), bk + 3.)) < .3 ? 1 : 0);
          vec2 cs2 = vec2(${CW}., ${CH}.) * exp2(float(LL)), cc = floor(p / cs2), ff = fract(p / cs2);
          float st = floor(uT * 15.) + float(LL) * 17.;
          float gi = 1. + floor(h31(vec3(cc, st)) * 93.99);
          vec3 wc = (tw - tin < .03 || tout - tw < .03) ? vec3(1.) : uOc * (.45 + .55 * h31(vec3(cc, 9.)));
          col = mix(col + uOc * .06, wc, masc(LL, gi, ff) * step(.2, h31(vec3(cc, st + 5.))));
        } else {
          // el README pasando: renglones de 36 px; el título de la sección que llega cruza el cuadro en bloque invertido
          vec2 cm = floor(p / vec2(36., 48.)), fm = fract(p / vec2(36., 48.));
          float fila = uOla.w + floor(tw * 34.) + cm.y - 15.;
          bool titulo = abs(fila - uOla.w) < .5;
          fila = mod(fila + uRn * 8., uRn);
          vec4 q = (cm.x >= 2. && cm.x < 29.) ? texelFetch(tR, ivec2(int(cm.x) - 2, int(fila)), 0) : vec4(0.);
          float gi = floor(q.r * 255. + .5); int es = int(q.g * 255. + .5);
          vec3 tc = es == 1 ? vec3(.24, 1., .54) : es == 2 ? vec3(1., .69, 0.) : es == 3 ? vec3(1., .24, .94) : vec3(.72, .77, .8);
          float mk = masc(1, gi, fm);
          if (titulo && cm.x >= 1. && q.a > .5) col = mix(uOc, uFondo, mk); else if (titulo && cm.x >= 1. && cm.x < 2.) col = uOc; else col = mix(col, tc, mk);
        }
        if (!barra) tx.a = 0.;
      }
    }
    col = mix(col, tx.rgb, tx.a);
    gl_FragColor = vec4(col, 1.);
  }`,
});
const SF = cuadro(MF);

// ---------- cuadro ----------
const S0 = CFG.S0, Q1 = new THREE.Quaternion(), E1 = new THREE.Euler();
let actual = null;
const proy = v => { V3.copy(v).project(cam); return [(V3.x + 1) / 2 * W, (1 - V3.y) / 2 * H] };
window.__glifos = { scene, cam, ren, K, MIAS, ALFS };
window.__escena = () => actual && actual.id;
const dibuja = t => {
  if (window.__perdido || ren.getContext().isContextLost()) throw new Error('contexto WebGL perdido');
  let e = MIAS[0]; for (const q of MIAS) if (t >= q.a - 1e-6) e = q;
  if (e !== actual) { for (const q of MIAS) q.g.visible = q === e; actual = e }
  FOCOS.length = 0; PEND.length = 0; GORDO = 0; for (const n in ANCLAS) delete ANCLAS[n];
  clave.intensity = 3.2; relleno.intensity = .55; clave.position.set(-7, 10, 12);
  orbita(t);
  e.u(t, t - e.a, (t - e.a) / (e.b - e.a));
  cam.position.copy(CAM.p); cam.up.set(0, 1, 0); cam.lookAt(CAM.l);
  if (CAM.roll) cam.quaternion.multiply(Q1.setFromEuler(E1.set(0, 0, CAM.roll)));
  cam.fov = CAM.fov; cam.updateProjectionMatrix();
  scene.updateMatrixWorld(true);
  for (const q of PEND) {
    const w = mundoDe(q[1]);
    if (q[0] === 'f') { const s = proy(w); FOCOS.push([s[0], s[1], q[2], q[3]]) }
    else { w.x += q[3]; w.y += q[4]; ANCLAS[q[2]] = proy(w) }
  }
  // 1) escena chica
  ren.setRenderTarget(RS); ren.setClearColor(0x000000, 0); ren.clear(); ren.render(scene, cam);
  // 2) glifos por nivel
  for (let L = 0; L < 3; L++) { MG.uniforms.uN.value.set(COLS >> L, ROWS >> L); MG.uniforms.uLod.value = 1.5 + L; ren.setRenderTarget(RG[L]); ren.render(SG, qcam) }
  // 3) texto y composición final
  texto(t);
  const u = MF.uniforms;
  u.uT.value = t; u.uG.value = GORDO; u.uPolvo.value = e.opts.polvo ?? .05; u.uPc.value.set(e.opts.pc || '#5d7f95'); u.uBrillo.value = e.opts.brillo ?? .1;
  FOCOS.sort((x, y) => y[3] - x[3]);
  for (let i = 0; i < 8; i++) { const F = FOCOS[i]; F ? u.uF.value[i].set(F[0], F[1], F[2], F[3]) : u.uF.value[i].set(0, 0, 0, 0) }
  let o = null; for (const q of OLA) if (t - q.t > -.34 && t - q.t < .34) o = q;
  if (o) { u.uOla.value.set(t - o.t, o.tipo, 1, o.fila); u.uOc.value.copy(o.c) } else u.uOla.value.set(0, 0, 0, 0);
  ren.setRenderTarget(null); ren.render(SF, qcam);
};
window.__seek = s => { const t = S0 + s; window.__T = t; dibuja(t) };
window.__seek(0);
window.__gok();
