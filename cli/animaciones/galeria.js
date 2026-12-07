// Runtime 3D del estilo «Galería» (lo incrusta galeria.py en cada página; no se carga suelto).
// Una sala de museo de arte contemporáneo, de noche y vacía: piso de concreto pulido (barniz con reflejos de los focos),
// muros altos, rieles con cenitales que encienden cada instalación cuando la voz habla de ella. Las instalaciones:
//   A vitrina con el escritorio del dev de madrugada (monitor generando)     B cinta de peticiones sin fin + reloj de muro
//   C silla de playa vacía («más tiempo libre»)                               D reloj de arena cuya arena son tokens
//   E 16 pedestales con 16 escritorios en miniatura (METR 2025)               F tres monolitos: con IA, sin IA y el fantasma
//   G brazo robótico que teclea junto al dev (la IA nunca se cansa)              de vidrio de «lo que creían»
// Cédulas de museo (lienzo) junto a cada pieza. Materiales PBR con envMap (RoomEnvironment), vidrio con transmisión,
// sombras suaves, conos de luz volumétricos con polvo, profundidad de campo, bloom sutil, grano y viñeta.
// Todo depende del tiempo GLOBAL t (segundos del video final) y de ESC, así el último cuadro de una página es idéntico al
// primero de la siguiente.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

const CFG = window.GAL, ESC = CFG.ESC;
await Promise.all(['500 40px "IBM Plex Mono"', '600 40px "IBM Plex Mono"', 'italic 500 40px Newsreader', '500 40px Newsreader',
  '300 40px "Inter Tight"', '500 40px "Inter Tight"'].map(f => document.fonts.load(f)));
await document.fonts.ready;

const W = 1080, H = 1920;
const ren = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
ren.setPixelRatio(location.hash.includes('preview') ? .6 : CFG.PR);
ren.setSize(W, H);
ren.shadowMap.enabled = true;
ren.shadowMap.type = THREE.PCFSoftShadowMap;
ren.toneMapping = THREE.ACESFilmicToneMapping;
ren.toneMappingExposure = 1.05;
document.getElementById('c3').appendChild(ren.domElement);
ren.domElement.addEventListener('webglcontextlost', () => { window.__perdido = true });

const scene = new THREE.Scene();
const FONDO = new THREE.Color('#070707');
scene.background = FONDO.clone();
scene.fog = new THREE.FogExp2('#070707', .028);
const pm = new THREE.PMREMGenerator(ren);
scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture;
scene.environmentIntensity = .18;
const cam = new THREE.PerspectiveCamera(36, W / H, .03, 80);

// ---------- tiempo ----------
const k = (t, a, d) => Math.min(1, Math.max(0, (t - a) / d));
const eo = p => 1 - Math.pow(1 - p, 3);
const eio = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
const h = i => { const x = Math.sin(i * 12.9898 + 4.1) * 43758.5453; return x - Math.floor(x) };
const fr = x => ((x % 1) + 1) % 1;
// interpolación por llaves [[t, v], [t, v, dur], …] (v número o arreglo)
const llaves = (K, t) => {
  if (!K || !K.length) return 0;
  let v = Array.isArray(K[0][1]) ? K[0][1].slice() : K[0][1];
  for (const [a, b, d] of K.slice(1)) {
    const p = eio(k(t, a, d || 1.2));
    if (p <= 0) continue;
    v = Array.isArray(v) ? v.map((x, i) => x + (b[i] - x) * p) : v + (b - v) * p;
  }
  return v;
};

// ---------- construcción ----------
const std = (c, r = .8, m = 0, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m, ...o });
const add = (m, p) => { m.castShadow = m.receiveShadow = true; (p || scene).add(m); return m };
const mesh = (g, mt, x = 0, y = 0, z = 0, p) => { const m = new THREE.Mesh(g, mt); m.position.set(x, y, z); return add(m, p) };
const box = (w, hh, d, mt, x, y, z, p) => mesh(new THREE.BoxGeometry(w, hh, d), mt, x, y, z, p);
const rbox = (w, hh, d, r, mt, x, y, z, p) => mesh(new RoundedBoxGeometry(w, hh, d, 3, r), mt, x, y, z, p);
const cyl = (rt, rb, hh, mt, x, y, z, p, seg = 32) => mesh(new THREE.CylinderGeometry(rt, rb, hh, seg), mt, x, y, z, p);
const grupo = (x = 0, y = 0, z = 0, ry = 0, p) => { const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; (p || scene).add(g); return g };
const lienzo = (w, hh) => { const c = document.createElement('canvas'); c.width = w; c.height = hh; const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; return { c, g: c.getContext('2d'), tex } };

// ---------- materiales ----------
const MURO = std('#3a3834', .93), TECHO = std('#141414', .9), ZOCALO = std('#1c1b1a', .6);
const YESO = std('#dcd9d2', .72), YESO2 = std('#cfccc4', .78);
const MADERA = std('#5e4c3d', .55), MADERA_C = std('#a8835c', .5), NEG = std('#121315', .42, .3), METAL = std('#9a9da3', .32, .9);
const GRAFITO = std('#2a2c30', .38, .6), TECLADO = std('#1b1d21', .5), TECLA = std('#2b2e34', .55);
const SIL = std('#0b0b0c', .95), SILLA = std('#1c1d20', .6), CER = std('#e4e0d8', .3), CAFE = std('#1c1009', .15);
const VIDRIO = new THREE.MeshPhysicalMaterial({ color: '#ffffff', roughness: .03, metalness: 0, transmission: 1, thickness: .02, ior: 1.5, envMapIntensity: 1.6, specularIntensity: 1, depthWrite: false });

// concreto pulido: lienzo determinista (manchas, poro fino y juntas cada 2 m)
const CON = lienzo(1024, 1024);
{
  const g = CON.g; g.fillStyle = '#8c8a86'; g.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 320; i++) {
    const x = h(i) * 1024, y = h(i + 300) * 1024, r = 20 + h(i + 600) * 170, l = h(i + 900) > .5 ? 255 : 0;
    const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(${l},${l},${l},${.03 + h(i + 1200) * .05})`); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.fillRect(x - r, y - r, 2 * r, 2 * r);
  }
  const id = g.getImageData(0, 0, 1024, 1024), d = id.data;
  for (let i = 0; i < d.length; i += 4) { const n = (h(i * .173) - .5) * 16; d[i] += n; d[i + 1] += n; d[i + 2] += n }
  g.putImageData(id, 0, 0);
  for (let i = 0; i < 90; i++) { g.fillStyle = `rgba(40,40,40,${.15 + h(i + 50) * .3})`; g.fillRect(h(i + 7) * 1024, h(i + 8) * 1024, 1 + h(i) * 2, 1 + h(i + 1) * 2) }
  g.fillStyle = 'rgba(28,28,28,.55)'; g.fillRect(0, 0, 1024, 3); g.fillRect(0, 0, 3, 1024); g.fillRect(0, 511, 1024, 2); g.fillRect(511, 0, 2, 1024);
  CON.tex.wrapS = CON.tex.wrapT = THREE.RepeatWrapping; CON.tex.repeat.set(10, 5);
}
const PISO = new THREE.MeshPhysicalMaterial({ map: CON.tex, color: '#6a6865', roughness: .34, clearcoat: .55, clearcoatRoughness: .16, envMapIntensity: 1.3 });

// ---------- sala ----------
const SX0 = -5, SX1 = 26, SZ0 = -5.5, SZ1 = 6.5, ALTO = 6.4;
box(SX1 - SX0, .04, SZ1 - SZ0, PISO, (SX0 + SX1) / 2, -.02, (SZ0 + SZ1) / 2);
// ESC.puerta = {x, w, h, luz: llaves 0–1}: salida en el muro del fondo con un pasillo iluminado detrás (por ahí se van los
// visitantes); sin la clave el muro es entero, como siempre
let PUERTA = null;
if (ESC.puerta) {
  const P = ESC.puerta, px = P.x, pw = P.w || 1.4, ph = P.h || 2.6, a = px - pw / 2, b = px + pw / 2, Z = SZ0 - .1;
  box(a - SX0, ALTO, .2, MURO, (SX0 + a) / 2, ALTO / 2, Z); box(SX1 - b, ALTO, .2, MURO, (b + SX1) / 2, ALTO / 2, Z);
  box(pw, ALTO - ph, .2, MURO, px, ph + (ALTO - ph) / 2, Z);
  box(a - SX0, .1, .03, ZOCALO, (SX0 + a) / 2, .05, SZ0 + .015); box(SX1 - b, .1, .03, ZOCALO, (b + SX1) / 2, .05, SZ0 + .015);
  for (const s of [-1, 1]) box(.06, ph, .24, NEG, px + s * (pw / 2 + .03), ph / 2, Z);
  box(pw + .12, .06, .24, NEG, px, ph + .03, Z);
  // pasillo: corre hacia la izquierda detrás del muro
  const PZ0 = SZ0 - 2.2, PX0 = a - 3, PX1 = b + .4, PAS = std('#cfc8bb', .9);
  box(PX1 - PX0, .04, SZ0 - PZ0, std('#6d6a64', .5), (PX0 + PX1) / 2, -.02, (SZ0 + PZ0) / 2);
  box(PX1 - PX0, .2, SZ0 - PZ0, TECHO, (PX0 + PX1) / 2, ph + .5, (SZ0 + PZ0) / 2);
  box(PX1 - PX0, ph + .5, .2, PAS, (PX0 + PX1) / 2, (ph + .5) / 2, PZ0 - .1);
  box(.2, ph + .5, SZ0 - PZ0, PAS, PX1 + .1, (ph + .5) / 2, (SZ0 + PZ0) / 2);
  const pl = new THREE.PointLight('#ffe2b8', 0, 7, 1.4); pl.position.set(px, ph - .2, SZ0 - 1.2); scene.add(pl);
  // letrero de salida
  const SL = lienzo(256, 96); { const g = SL.g; g.fillStyle = '#0c3a20'; g.fillRect(0, 0, 256, 96); g.fillStyle = '#7dffb0'; g.font = '600 46px "IBM Plex Mono"'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('SALIDA', 128, 50); SL.tex.needsUpdate = true }
  const slm = new THREE.MeshBasicMaterial({ map: SL.tex, toneMapped: false, color: '#000000' });
  box(.56, .22, .06, NEG, px, ph + .32, SZ0 + .03); const sl = new THREE.Mesh(new THREE.PlaneGeometry(.52, .19), slm); sl.position.set(px, ph + .32, SZ0 + .065); scene.add(sl);
  PUERTA = { pl, slm };
} else {
  box(SX1 - SX0, ALTO, .2, MURO, (SX0 + SX1) / 2, ALTO / 2, SZ0 - .1);
  box(SX1 - SX0, .1, .03, ZOCALO, (SX0 + SX1) / 2, .05, SZ0 + .015);
}
box(SX1 - SX0, ALTO, .2, MURO, (SX0 + SX1) / 2, ALTO / 2, SZ1 + .1);
box(.2, ALTO, SZ1 - SZ0, MURO, SX0 - .1, ALTO / 2, (SZ0 + SZ1) / 2);
box(.2, ALTO, SZ1 - SZ0, MURO, SX1 + .1, ALTO / 2, (SZ0 + SZ1) / 2);
box(SX1 - SX0, .1, SZ1 - SZ0, TECHO, (SX0 + SX1) / 2, ALTO + .05, (SZ0 + SZ1) / 2);
// zócalo y sombra de junta en los muros largos
box(SX1 - SX0, .1, .03, ZOCALO, (SX0 + SX1) / 2, .05, SZ1 - .015);
// rieles del techo
for (const z of [-2.2, 2.2]) box(SX1 - SX0 - 1, .05, .07, NEG, (SX0 + SX1) / 2, ALTO - .25, z);
for (let x = SX0 + 2; x < SX1; x += 4) for (const z of [-2.2, 2.2]) cyl(.01, .01, .25, METAL, x, ALTO - .12, z, null, 6);
// banca de museo en el pasillo
{ const b = grupo(9.5, 0, .6); rbox(1.8, .09, .5, .02, MADERA_C, 0, .45, 0, b); for (const x of [-.75, .75]) box(.06, .42, .44, NEG, x, .21, 0, b) }

// ---------- cenitales con haz volumétrico y polvo ----------
const hazMat = col => new THREE.ShaderMaterial({
  uniforms: { uI: { value: 0 }, uC: { value: new THREE.Color(col) } }, transparent: true, depthWrite: false,
  blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false,
  vertexShader: 'varying float vY;varying vec3 vN,vV;void main(){vY=uv.y;vec4 mv=modelViewMatrix*vec4(position,1.);vN=normalize(normalMatrix*normal);vV=normalize(-mv.xyz);gl_Position=projectionMatrix*mv;}',
  fragmentShader: 'uniform float uI;uniform vec3 uC;varying float vY;varying vec3 vN,vV;void main(){float e=abs(dot(vN,vV));float a=uI*pow(vY,1.7)*pow(e,1.6)*.075;gl_FragColor=vec4(uC*a,1.);}',
});
const PUNTO = (() => { const L = lienzo(32, 32), g = L.g, gr = g.createRadialGradient(16, 16, 0, 16, 16, 16); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 32, 32); L.tex.needsUpdate = true; return L.tex })();
const FOCOS = {};
const foco = (id, x, z, tx, ty, tz, ang = .3, base = 240, col = '#ffe7c4') => {
  const pos = new THREE.Vector3(x, ALTO - .35, z), tgt = new THREE.Vector3(tx, ty, tz);
  const L = new THREE.SpotLight(col, 0, 0, ang, .55, 2);
  L.position.copy(pos); L.target.position.copy(tgt);
  L.castShadow = true; L.shadow.mapSize.set(1024, 1024); L.shadow.bias = -.0002; L.shadow.normalBias = .02; L.shadow.radius = 5;
  L.shadow.camera.near = .5; L.shadow.camera.far = 14;
  scene.add(L, L.target);
  // luminaria: cuerpo cilíndrico negro apuntando al objetivo, con lente que brilla
  const dir = tgt.clone().sub(pos).normalize(), q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, -1, 0), dir);
  const lum = grupo(pos.x, pos.y, pos.z); lum.quaternion.copy(q);
  cyl(.085, .1, .28, NEG, 0, .1, 0, lum, 20); cyl(.03, .03, .12, NEG, 0, .3, 0, lum, 8);
  const lenteMat = new THREE.MeshBasicMaterial({ color: '#000000', toneMapped: false });
  const lente = new THREE.Mesh(new THREE.CircleGeometry(.08, 20), lenteMat); lente.rotation.x = Math.PI / 2; lente.position.y = -.045; lum.add(lente);
  // haz: cono abierto con el vértice en la luminaria
  const largo = pos.distanceTo(tgt) * 1.05, rad = Math.tan(ang) * largo;
  const cg = new THREE.ConeGeometry(rad, largo, 48, 1, true); cg.translate(0, -largo / 2, 0);
  const hm = hazMat(col), haz = new THREE.Mesh(cg, hm); haz.position.copy(pos); haz.quaternion.copy(q); haz.renderOrder = 5; scene.add(haz);
  // polvo dentro del haz
  const NP = 260, pg = new THREE.BufferGeometry(), pp = new Float32Array(NP * 3);
  pg.setAttribute('position', new THREE.BufferAttribute(pp, 3));
  const pmat = new THREE.PointsMaterial({ map: PUNTO, color: '#fff2dc', size: .005, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending });
  const polvo = new THREE.Points(pg, pmat); polvo.position.copy(pos); polvo.quaternion.copy(q); scene.add(polvo);
  FOCOS[id] = { L, lenteMat, hm, pmat, pg, pp, NP, largo, rad, base, n: Object.keys(FOCOS).length };
};
const mueveFocos = t => {
  for (const id in FOCOS) {
    const F = FOCOS[id], v = Math.max(0, llaves(ESC.focos[id], t));
    F.L.intensity = F.base * v; F.hm.uniforms.uI.value = v; F.pmat.opacity = .35 * v;
    F.lenteMat.color.setRGB(3 * v, 2.7 * v, 2.2 * v);
    F.L.visible = !F.off;
    if (v <= 0) continue;
    for (let i = 0; i < F.NP; i++) {
      const j = i + F.n * 1000, s = .15 + .85 * h(j), r = Math.sqrt(h(j + 1)) * F.rad * s * .9, a = h(j + 2) * 6.283 + t * .05;
      F.pp[i * 3] = Math.cos(a) * r + Math.sin(t * .3 + j) * .03;
      F.pp[i * 3 + 1] = -fr(s + t * (.004 + h(j + 3) * .008)) * F.largo;
      F.pp[i * 3 + 2] = Math.sin(a) * r + Math.cos(t * .23 + j * 1.3) * .03;
    }
    F.pg.attributes.position.needsUpdate = true;
  }
};

// ---------- cédulas (lienzo) ----------
const cedula = (p, x, y, z, ry, titulo, sub, cuerpo, w = .3) => {
  const L = lienzo(640, 400), g = L.g;
  g.fillStyle = '#efece6'; g.fillRect(0, 0, 640, 400);
  g.fillStyle = '#1a1a1a'; g.font = 'italic 500 50px Newsreader'; g.textBaseline = 'top'; g.fillText(titulo, 40, 40);
  g.fillStyle = '#6b6862'; g.font = '500 22px "IBM Plex Mono"'; g.fillText(sub.toUpperCase(), 42, 118);
  g.fillStyle = '#2b2a28'; g.font = '300 27px "Inter Tight"';
  cuerpo.forEach((l, i) => g.fillText(l, 42, 178 + i * 38));
  L.tex.needsUpdate = true;
  const gg = grupo(x, y, z, ry, p);
  rbox(w + .012, w * .625 + .012, .012, .002, YESO2, 0, 0, -.007, gg);
  const pl = new THREE.Mesh(new THREE.PlaneGeometry(w, w * .625), new THREE.MeshStandardMaterial({ map: L.tex, roughness: .8 }));
  pl.receiveShadow = true; gg.add(pl);
  return gg;
};

// ---------- pantalla compartida: chat con la IA que no para de generar ----------
const PANT = lienzo(1024, 600);
const pantMat = new THREE.MeshBasicMaterial({ map: PANT.tex, toneMapped: false });
const COL = { k: '#c792ea', s: '#c3e88d', f: '#82aaff', c: '#5c6773', p: '#c8d3f5' };
const colorea = l => /^\s*\/\//.test(l) ? COL.c : /^\s*(export|import|const|function|return|if|for|await|async|type|interface|describe|it)\b/.test(l) ? COL.k : /['"`]/.test(l) ? COL.s : /\(/.test(l) ? COL.f : COL.p;
const lineasEn = t => {
  const L = [];
  ESC.chat.forEach(([t0, quien, txt], i) => {
    if (t < t0) return;
    const fin = i + 1 < ESC.chat.length ? ESC.chat[i + 1][0] : 1e9;
    if (quien === 'yo') {
      const n = Math.min(txt.length, Math.floor((t - t0) * 20));
      L.push({ t: '› ' + txt.slice(0, n) + (n < txt.length && fr(t * 2) < .5 ? '▍' : ''), c: '#ffffff', b: 1 }); L.push({ t: '', c: '#000' });
    } else if (ESC.chatIA && txt) {
      // ESC.chatIA: la IA contesta con su texto (tecleado) en vez de generar código
      const n = Math.max(0, Math.floor((Math.min(t, ESC.apaga) - t0) * 26));
      L.push({ t: txt.slice(0, n) + (n < txt.length ? '▍' : ''), c: '#f3dcb2', ia: 1 }); L.push({ t: '', c: '#000' });
    } else {
      const n = Math.floor((Math.min(t, fin, ESC.apaga) - t0) * (ESC.vel || 9));
      for (let j = 0; j < n; j++) { const l = ESC.codigo[(i * 17 + j) % ESC.codigo.length]; L.push({ t: l, c: colorea(l) }) }
      if (t < fin) L.push({ t: '▍', c: '#a9c8ff' }); L.push({ t: '', c: '#000' });
    }
  });
  return L;
};
const pintaPantalla = (t, on) => {
  const { g } = PANT;
  if (!on) { g.fillStyle = '#020203'; g.fillRect(0, 0, 1024, 600); PANT.tex.needsUpdate = true; return }
  g.fillStyle = '#0c1018'; g.fillRect(0, 0, 1024, 600);
  g.fillStyle = '#141a26'; g.fillRect(0, 0, 1024, 44);
  g.font = '600 22px "IBM Plex Mono"'; g.textBaseline = 'middle';
  g.fillStyle = '#d97757'; g.fillRect(22, 15, 14, 14);
  g.fillStyle = '#c8d3f5'; g.fillText('claude · sesión', 48, 23);
  g.textAlign = 'right'; g.fillStyle = '#7f8ba3'; g.fillText('generando' + '.'.repeat(1 + Math.floor(t * 2) % 3), 1000, 23); g.textAlign = 'left';
  if (ESC.chatPx) {   // ESC.chatPx: letra más grande y renglones partidos, para planos cerrados a la pantalla
    const CF = ESC.chatPx, alto = Math.round(CF * 1.32), vis = Math.floor((600 - 64) / alto), R = [];
    for (const l of lineasEn(t)) {
      g.font = l.b || l.ia ? `600 ${CF}px "IBM Plex Mono"` : `500 ${CF - 2}px "IBM Plex Mono"`;
      if (!l.b && !l.ia) { R.push(l); continue }
      let cur = ''; for (const w of l.t.split(' ')) { const p = cur ? cur + ' ' + w : w; if (g.measureText(p).width > 960 && cur) { R.push({ ...l, t: cur }); cur = (l.b ? '  ' : '') + w } else cur = p }
      R.push({ ...l, t: cur });
    }
    R.slice(Math.max(0, R.length - vis)).forEach((l, i) => { g.fillStyle = l.c; g.font = l.b || l.ia ? `600 ${CF}px "IBM Plex Mono"` : `500 ${CF - 2}px "IBM Plex Mono"`; g.fillText(l.t, 24, 52 + alto * .6 + i * alto) });
    PANT.tex.needsUpdate = true; return;
  }
  const L = lineasEn(t), alto = 25, vis = Math.floor((600 - 64) / alto), ini = Math.max(0, L.length - vis);
  L.slice(ini).forEach((l, i) => { g.fillStyle = l.c; g.font = l.b ? '600 21px "IBM Plex Mono"' : '500 20px "IBM Plex Mono"'; g.fillText(l.t, 24, 66 + i * alto) });
  PANT.tex.needsUpdate = true;
};

// ---------- escritorio, silla y silueta (escala real: escritorio en z −.92, el dev mira hacia −z) ----------
const silla = (p, x = 0, z = 0, ry = 0) => {
  const g = grupo(x, 0, z, ry, p);
  rbox(.5, .07, .48, .025, SILLA, 0, .48, -.08, g);
  const re = rbox(.46, .62, .06, .03, SILLA, 0, .9, .17, g); re.rotation.x = -.1;
  for (const s of [-1, 1]) { box(.03, .3, .03, METAL, s * .22, .66, .15, g); rbox(.05, .03, .3, .01, SILLA, s * .27, .66, -.05, g); box(.025, .14, .025, METAL, s * .27, .58, .05, g) }
  cyl(.028, .028, .36, METAL, 0, .27, -.08, g, 14);
  for (let i = 0; i < 5; i++) {
    const a = i / 5 * Math.PI * 2, l = box(.3, .025, .04, METAL, Math.cos(a) * .15, .07, -.08 + Math.sin(a) * .15, g); l.rotation.y = -a;
    mesh(new THREE.SphereGeometry(.028, 10, 8), NEG, Math.cos(a) * .29, .03, -.08 + Math.sin(a) * .29, g);
  }
  return g;
};
const silueta = (p, pose = 'teclea', x = 0, z = 0, ry = 0) => {
  const dev = grupo(x, 0, z, ry, p);
  const tron = new THREE.Group(); tron.position.set(0, .5, -.08); dev.add(tron);   // pivote en la cadera: se inclina al dormirse
  const P = (g, px, py, pz, rx = 0, rz = 0, par = tron) => { const m = new THREE.Mesh(g, SIL); m.position.set(px, py, pz); m.rotation.set(rx, 0, rz); m.castShadow = true; par.add(m); return m };
  const torso = P(new THREE.CapsuleGeometry(.17, .38, 6, 16), 0, .36, .02, -.18); torso.scale.set(1.15, 1, .7);
  P(new THREE.CapsuleGeometry(.06, .2, 4, 10), 0, .65, -.06);
  const cab = P(new THREE.SphereGeometry(.105, 24, 18), 0, .8, -.12); cab.scale.set(.92, 1.08, 1);
  const hb = P(new THREE.CapsuleGeometry(.07, .3, 4, 12), 0, .56, -.02, 0, Math.PI / 2); hb.scale.set(1, 1, .8);
  const brazos = [];
  for (const s of [-1, 1]) {
    brazos.push(P(new THREE.CapsuleGeometry(.047, .24, 4, 12), s * .215, .42, -.07, -.3, s * .1));
    if (pose === 'teclea') brazos.push(P(new THREE.CapsuleGeometry(.04, .3, 4, 12), s * .17, .31, -.34, -1.5, -s * .12));
    else brazos.push(P(new THREE.CapsuleGeometry(.04, .28, 4, 12), s * .16, .16, -.24, -1.3, -s * .15));
    P(new THREE.CapsuleGeometry(.068, .34, 4, 10), s * .1, .06, -.24, Math.PI / 2, 0, dev === tron ? tron : dev).position.set(s * .1, .56, -.3);
    P(new THREE.CapsuleGeometry(.056, .38, 4, 10), s * .1, .3, -.5, 0, 0, dev);
  }
  return { dev, tron, cab, brazos };
};
const escritorio = (p, o = {}) => {
  const g = grupo(o.x || 0, o.y || 0, o.z || 0, o.ry || 0, p);
  rbox(1.5, .045, .72, .012, MADERA, 0, .74, -.92, g);
  for (const [x, z] of [[-.7, -.62], [.7, -.62], [-.7, -1.22], [.7, -1.22]]) cyl(.018, .018, .72, METAL, x, .36, z, g, 12);
  box(1.4, .05, .02, METAL, 0, .62, -1.22, g);
  // monitor (o.crt: monitor de tubo beige de antes, con su pantalla en o.pantalla)
  if (o.crt) {
    const BEIGE = std('#cdc4ae', .6);
    rbox(.5, .4, .3, .03, BEIGE, 0, 1.0, -1.12, g); rbox(.34, .3, .2, .05, BEIGE, 0, .98, -1.32, g); rbox(.2, .03, .2, .01, BEIGE, 0, .78, -1.12, g);
    if (o.pantalla) { const s = new THREE.Mesh(new THREE.PlaneGeometry(.4, .3), o.pantalla); s.position.set(0, 1.0, -.969); g.add(s) }
    o = { ...o, pantalla: null };
  } else {
  rbox(.06, .3, .05, .01, NEG, 0, .9, -1.16, g); rbox(.26, .015, .2, .006, NEG, 0, .77, -1.14, g);
  rbox(.7, .42, .035, .012, NEG, 0, 1.08, -1.135, g);
  }
  if (o.pantalla) { const s = new THREE.Mesh(new THREE.PlaneGeometry(.66, .385), o.pantalla); s.position.set(0, 1.08, -1.115); g.add(s) }
  // teclado con teclas, ratón
  rbox(.46, .018, .15, .006, TECLADO, 0, .772, -.72, g);
  const te = new THREE.InstancedMesh(new RoundedBoxGeometry(.025, .012, .025, 2, .003), TECLA, 60);
  { const m = new THREE.Matrix4(); let n = 0; for (let r = 0; r < 4; r++) for (let c = 0; c < 15; c++) { m.setPosition(-.2 + c * .0286, .786, -.767 + r * .031); te.setMatrixAt(n++, m) } }
  te.castShadow = te.receiveShadow = true; g.add(te);
  rbox(.06, .024, .1, .012, TECLADO, .34, .774, -.72, g);
  // libros, papeles, lámpara (o.limpio: escritorio sin nada, el del compañero que ya no está)
  if (!o.limpio) {
  for (let i = 0; i < 4; i++) { const b = rbox(.22 - i * .01, .035, .16, .004, std(['#3d4450', '#5a3e36', '#33433c', '#4a4038'][i], .8), -.55, .78 + i * .036, -1.0, g); b.rotation.y = (h(i + 40) - .5) * .3 }
  for (let i = 0; i < 3; i++) { const pa = box(.21, .002, .297, std('#e8e4dc', .9), .45 + i * .02, .7635 + i * .002, -.98 + i * .015, g); pa.rotation.y = .2 + i * .15 }
  cyl(.06, .07, .02, NEG, -.66, .772, -1.15, g, 18); const br = cyl(.01, .01, .4, METAL, -.66, .98, -1.15, g, 8);
  const cp = mesh(new THREE.ConeGeometry(.08, .12, 20, 1, true), NEG, -.6, 1.18, -1.1, g); cp.rotation.z = -.6;
  }
  if (o.silla !== false) silla(g);
  return g;
};
const tazas = (p, lista) => lista.map(([t0, x, z], i) => {
  const g = grupo(x, .7625, z, h(i + 3) * 6, p);
  mesh(new THREE.CylinderGeometry(.038, .033, .09, 24), CER, 0, .045, 0, g);
  const a = mesh(new THREE.TorusGeometry(.024, .007, 8, 16, Math.PI), CER, .04, .048, 0, g); a.rotation.z = -Math.PI / 2;
  const f = new THREE.Mesh(new THREE.CircleGeometry(.033, 20), CAFE); f.rotation.x = -Math.PI / 2; f.position.y = .078; g.add(f);
  return [g, t0];
});

// ================= A · vitrina con el escritorio de madrugada =================
const A = grupo(0, 0, -2.6);
rbox(2.7, .52, 2.0, .015, YESO, 0, .26, 0, A);
box(2.64, .02, 1.94, NEG, 0, .53, 0, A);
{
  const vg = new THREE.Mesh(new THREE.BoxGeometry(2.6, 1.75, 1.9), VIDRIO); vg.position.set(0, .54 + .875, 0); A.add(vg);
  const e = .018, X = 1.3, Y0 = .54, Y1 = .54 + 1.75, Z = .95;   // perfiles de acero en las aristas
  for (const [x, z] of [[-X, -Z], [X, -Z], [-X, Z], [X, Z]]) box(e, 1.75, e, METAL, x, (Y0 + Y1) / 2, z, A);
  for (const y of [Y0, Y1]) { for (const z of [-Z, Z]) box(2.6, e, e, METAL, 0, y, z, A); for (const x of [-X, X]) box(e, e, 1.9, METAL, x, y, 0, A) }
}
// ESC.vecino = {dev, x, silla: [x, z, giro]}: el dev se recorre a x = dev y junto a él queda el escritorio vacío del compañero
const VEC = ESC.vecino;
const AD = grupo(VEC ? VEC.dev : 0, .54, .1, 0, A); AD.scale.setScalar(.72);
escritorio(AD, { pantalla: pantMat });
const devA = silueta(AD, 'teclea');
const tazasA = tazas(AD, ESC.tazas || []);
const luzA = new THREE.PointLight('#9fbfff', 0, 2.2, 1.6); luzA.position.set(0, 1.0, -.85); AD.add(luzA);
cedula(A, .9, .3, 1.001, 0, ...(ESC.cedulaA || ['Una cosa más', 'Madrugada · instalación', ['Escritorio, monitor encendido,', 'tazas frías y una persona', 'que no se va a dormir.']]));
if (VEC) {
  const NG = grupo(VEC.x, .54, .1, 0, A); NG.scale.setScalar(.72);
  escritorio(NG, { pantalla: new THREE.MeshBasicMaterial({ color: '#040506' }), silla: false, limpio: true });
  silla(NG, ...(VEC.silla || [.15, .2, -.5]));
}

// ---------- dev con vida (ESC.vivo): brazos articulados que teclean, se recarga (ESC.recarga 0–1), gira la cabeza (ESC.mira,
// radianes; − = hacia su derecha) y toma la taza (ESC.sorbos = [[t, dur]], ESC.sorboTaza = [x, z] del escritorio) ----------
const tecleando = t => (ESC.chat || []).some(([t0, q, tx]) => q === 'yo' && t >= t0 && t < t0 + tx.length / 20 + .15);
const VIDA = { brazos: [] };
if (ESC.vivo) {
  for (const b of devA.brazos) b.visible = false;
  devA.cab.rotation.order = 'YXZ';
  const hueso = r => mesh(new THREE.CylinderGeometry(r, r * .86, 1, 14), SIL, 0, 0, 0, AD);
  for (const s of [-1, 1]) VIDA.brazos.push({ s, a: hueso(.05), b: hueso(.042), codo: mesh(new THREE.SphereGeometry(.05, 14, 10), SIL, 0, 0, 0, AD), mano: mesh(new THREE.SphereGeometry(.046, 14, 10), SIL, 0, 0, 0, AD) });
  if (ESC.sorboTaza) { const [[tg]] = tazas(AD, [[-99, ...ESC.sorboTaza]]); VIDA.taza = tg; VIDA.tazaPos = tg.position.clone() }
}
const _A = new THREE.Vector3(), _B = new THREE.Vector3(), _C = new THREE.Vector3(), _D = new THREE.Vector3(), _E = new THREE.Vector3(), _UP = new THREE.Vector3(0, 1, 0);
const tramo = (m, a, b) => { m.position.copy(a).add(b).multiplyScalar(.5); _D.copy(b).sub(a); m.scale.set(1, _D.length(), 1); m.quaternion.setFromUnitVectors(_UP, _D.normalize()) };
const mezcla = (a, b, p) => a.map((x, i) => x + (b[i] - x) * p);
const vida = t => {
  const rec = llaves(ESC.recarga || [[0, 0]], t), mira = llaves(ESC.mira || [[0, 0]], t), tec = tecleando(t);
  devA.tron.rotation.x = rec * .2 + Math.sin(t * .9) * .006;
  devA.tron.scale.z = 1 + Math.sin(t * 1.5) * .02;
  let sor = 0, fase = 0;
  for (const [t0, d] of ESC.sorbos || []) if (t >= t0 && t < t0 + d) { fase = (t - t0) / d; sor = 1 }
  devA.tron.updateMatrixWorld(true);
  const boca = AD.worldToLocal(devA.tron.localToWorld(new THREE.Vector3(-.02, .74, -.2))).toArray();
  for (const B of VIDA.brazos) {
    const s = B.s;
    _A.copy(AD.worldToLocal(devA.tron.localToWorld(new THREE.Vector3(s * .215, .58, -.12))));   // hombro (coordenadas del escritorio)
    let m = [s * .085 + (tec ? Math.sin(t * 5.3 + s * 2) * .035 : Math.sin(t * .7 + s) * .006), .805 + (tec ? Math.abs(Math.sin(t * 15 + s * 1.7)) * .016 : 0), -.69 + (tec ? Math.sin(t * 3.1 + s) * .012 : 0)];
    m = mezcla(m, [s * .17, .66, -.3], eio(Math.min(1, rec * 1.4)));   // al recargarse, las manos al regazo
    if (s < 0 && VIDA.taza) {
      const tp = VIDA.tazaPos, ag = [tp.x, tp.y + .055, tp.z];
      const p1 = eio(k(fase, 0, .16)), p2 = eio(k(fase, .16, .22)), p3 = eio(k(fase, .62, .2)), p4 = eio(k(fase, .84, .16));
      if (sor) { const base = m; m = mezcla(m, ag, p1); m = mezcla(m, boca, p2 * (1 - p3)); m = mezcla(m, base, p4) }
      const sube = sor ? p2 * (1 - p3) : 0;
      VIDA.taza.position.set(tp.x + (boca[0] - tp.x) * sube, tp.y + (boca[1] - .055 - tp.y) * sube, tp.z + (boca[2] - tp.z) * sube);
      VIDA.taza.rotation.x = -sube * k(fase, .38, .1) * (1 - k(fase, .56, .08)) * .7;
    }
    _B.set(...m);
    const la = .33, lb = .36; _D.copy(_B).sub(_A); let d = _D.length(); if (d > la + lb - .004) { d = la + lb - .004; _B.copy(_A).addScaledVector(_D.normalize(), d) } else _D.normalize();
    const x = (la * la - lb * lb + d * d) / (2 * d), hh = Math.sqrt(Math.max(0, la * la - x * x));
    _E.set(s * .45, -1, .25); _E.addScaledVector(_D, -_E.dot(_D)).normalize();
    _C.copy(_A).addScaledVector(_D, x).addScaledVector(_E, hh);
    tramo(B.a, _A, _C); tramo(B.b, _C, _B); B.codo.position.copy(_C); B.mano.position.copy(_B);
  }
  const beb = sor ? eio(k(fase, .3, .12)) * (1 - eio(k(fase, .58, .1))) : 0;
  devA.cab.rotation.y = mira; devA.cab.rotation.x -= beb * .3;
};

// ---------- post-its (ESC.postits = [[t, texto, x, y, z, giro, color, escala]] en la sala) que se despegan y caen uno por
// uno en ESC.postitsCaen hasta la altura ESC.postitsPiso ----------
const POST = (ESC.postits || []).map(([t0, txt, x, y, z, rot, col, esc = 1], pi) => {
  const L = lienzo(320, 320), g = L.g;
  g.fillStyle = col || '#f2df74'; g.fillRect(0, 0, 320, 320); g.fillStyle = 'rgba(0,0,0,.08)'; g.fillRect(0, 0, 320, 34);
  g.fillStyle = '#2a2a2a'; g.textAlign = 'center'; g.textBaseline = 'middle';
  const ls = txt.split('\n'), fs = ls.length > 2 ? 58 : 70;
  ls.forEach((l, i) => { let f = fs; g.font = `italic 500 ${f}px Newsreader`; const w = g.measureText(l).width; if (w > 280) { f *= 280 / w; g.font = `italic 500 ${f}px Newsreader` } g.fillText(l, 160, 170 + (i - (ls.length - 1) / 2) * fs * 1.02) });
  L.tex.needsUpdate = true;
  const grp = new THREE.Group(); grp.position.set(x, y + .04 * esc, z); grp.rotation.z = rot; grp.scale.setScalar(esc); grp.userData = { x, y: y + .04 * esc, z, rot, pi }; scene.add(grp);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(.08, .08, 1, 6), std('#ffffff', .9, 0, { map: L.tex, side: THREE.DoubleSide })); m.position.y = -.04; m.castShadow = true; grp.add(m);
  return [grp, t0];
});
const muevePostits = t => {
  for (const [grp, t0] of POST) {
    const s = eo(k(t, t0, .4)); grp.visible = t >= t0; grp.rotation.x = -(1 - s) * 1.25 + Math.sin(t * 1.7 + t0) * .015;
    const u = grp.userData, d = ESC.postitsCaen == null ? -1 : t - ESC.postitsCaen - u.pi * .45, piso = ESC.postitsPiso || 0;
    if (d > 0) {
      const pel = eio(k(d, 0, .5)), dc = Math.max(0, d - .35), y = Math.max(piso, u.y - .55 * dc * dc), ya = y <= piso;
      grp.position.set(u.x + (ya ? Math.sin(u.pi * 2.1) * .05 : Math.sin(dc * 5 + u.pi) * .035 * Math.min(1, dc * 2)), y, u.z + .012 + Math.min(.09, dc * .11));
      grp.rotation.x = ya ? -Math.PI / 2 + .04 : pel * .9 + Math.sin(dc * 7 + u.pi) * .5 * Math.min(1, dc * 2); grp.rotation.z = u.rot + (ya ? u.pi * .7 : dc * (u.pi % 2 ? 1.3 : -1.1));
    } else { grp.position.set(u.x, u.y, u.z); grp.rotation.z = u.rot }
  }
};

// ================= B · cinta de peticiones + reloj de muro =================
const B = grupo(5.2, 0, -2.9);
const BL = 3.4;
{
  for (const s of [-1, 1]) { rbox(BL + .2, .1, .05, .01, METAL, 0, .82, s * .32, B); for (const x of [-1.5, -.5, .5, 1.5]) box(.05, .8, .05, GRAFITO, x, .4, s * .3, B) }
  for (const x of [-1.5, -.5, .5, 1.5]) box(.05, .05, .6, GRAFITO, x, .2, 0, B);
  for (let i = 0; i < 18; i++) { const r = cyl(.035, .035, .6, METAL, -BL / 2 + .1 + i * (BL - .2) / 17, .79, 0, B, 14); r.rotation.x = Math.PI / 2 }
}
const BANDA = lienzo(512, 64);
{ const g = BANDA.g; g.fillStyle = '#18191b'; g.fillRect(0, 0, 512, 64); g.fillStyle = '#25272a'; for (let x = 0; x < 512; x += 32) g.fillRect(x, 0, 6, 64); BANDA.tex.wrapS = THREE.RepeatWrapping; BANDA.tex.repeat.set(BL * 2, 1) }
const banda = box(BL, .02, .58, std('#ffffff', .6, 0, { map: BANDA.tex }), 0, .84, 0, B);
// cajas de entrada y salida (las peticiones nacen y desaparecen dentro)
rbox(.7, .62, .86, .03, GRAFITO, -BL / 2 - .2, .92, 0, B); rbox(.7, .62, .86, .03, GRAFITO, BL / 2 + .2, .92, 0, B);
for (const s of [-1, 1]) { const b = box(.02, .16, .6, std('#050505', 1), s * (BL / 2 - .15), .92, 0, B) }
const PETS = ['una cosa más', 'y luego otra', 'agrega pruebas', 'cambia el login', 'exporta a CSV', 'otra cosita', 'mejor con caché', 'corrige ese error', 'sigue', 'una más y ya'];
const ticket = txt => {
  const L = lienzo(512, 330), g = L.g;
  g.fillStyle = '#cfcac0'; g.fillRect(0, 0, 512, 330); g.fillStyle = '#9a958c'; g.font = '500 26px "IBM Plex Mono"'; g.fillText('PETICIÓN', 34, 54);
  g.fillStyle = '#1a1a1a'; g.font = 'italic 500 58px Newsreader'; g.fillText(txt, 34, 150); g.fillStyle = '#c9c4ba'; g.fillRect(34, 200, 444, 2);
  L.tex.needsUpdate = true;
  const papel = std('#d6d2c9', .85), m = [papel, papel, new THREE.MeshStandardMaterial({ map: L.tex, roughness: .8 }), papel, papel, papel];
  const t = new THREE.Mesh(new THREE.BoxGeometry(.4, .005, .26), m); t.castShadow = t.receiveShadow = true; B.add(t); return t;
};
const TICKETS = PETS.map(ticket), PASO = .52, LT = PASO * PETS.length;
const distCinta = t => { let d = 0; for (let s = -6; s < t; s += .05) d += llaves(ESC.cinta, s) * Math.min(.05, t - s); return d };
cedula(B, 1.2, .55, .62, 0, 'Y luego otra', 'Cinta transportadora', ['Peticiones que entran', 'y nunca se acaban.'], .26).rotation.x = -.5;
// reloj de muro
const R = grupo(5.2, 3.5, SZ0 + .02);
{
  const cara = mesh(new THREE.CylinderGeometry(.72, .72, .04, 64), std('#ebe8e1', .55), 0, 0, .02, R); cara.rotation.x = Math.PI / 2;
  const aro = mesh(new THREE.TorusGeometry(.72, .035, 16, 80), std('#1b1b1c', .3, .7), 0, 0, .05, R);
  const mk = new THREE.InstancedMesh(new THREE.BoxGeometry(.012, .05, .006), std('#1a1a1a', .5), 60), m4 = new THREE.Matrix4();
  for (let i = 0; i < 60; i++) { const a = i / 60 * Math.PI * 2, l = i % 5 ? .05 : .11; m4.compose(new THREE.Vector3(Math.sin(a) * (.64 - l / 2 + .025), Math.cos(a) * (.64 - l / 2 + .025), .045), new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), -a), new THREE.Vector3(i % 5 ? 1 : 2, l / .05, 1)); mk.setMatrixAt(i, m4) }
  R.add(mk); cyl(.03, .03, .03, std('#1a1a1a', .4, .6), 0, 0, .07, R).rotation.x = Math.PI / 2;
}
const manecilla = (l, w, c, z) => { const g = grupo(0, 0, z, 0, R); const m = box(w, l, .008, std(c, .45, .4), 0, l / 2 - .06, 0, g); return g };
const mH = manecilla(.42, .035, '#151515', .06), mM = manecilla(.6, .022, '#151515', .068), mS = manecilla(.62, .008, '#b3261e', .076);
const luzReloj = new THREE.SpotLight('#ffe7c4', 0, 0, .22, .5, 2); luzReloj.position.set(5.2, ALTO - .4, -2.2); luzReloj.target.position.set(5.2, 3.5, SZ0); scene.add(luzReloj, luzReloj.target);

// ================= C · silla de playa vacía =================
const C = grupo(10, 0, -2.7);
rbox(2.4, .12, 1.7, .02, YESO, 0, .06, 0, C);
{
  const LONA = lienzo(256, 512), g = LONA.g; for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? '#e9e3d4' : '#3f6b78'; g.fillRect(i * 32, 0, 32, 512) } LONA.tex.needsUpdate = true;
  // perfil del asiento (en el plano yz local): pies → asiento → respaldo
  const perfil = [[.18, -.62], [.3, -.32], [.32, 0], [.36, .18], [.6, .38], [.86, .55]];
  const silla_ = grupo(0, .12, -.05, Math.PI - .35, C);
  for (const s of [-1, 1]) for (let i = 0; i < perfil.length - 1; i++) {
    const [y0, z0] = perfil[i], [y1, z1] = perfil[i + 1], l = Math.hypot(y1 - y0, z1 - z0);
    const b = box(.035, .035, l, MADERA_C, s * .3, (y0 + y1) / 2, (z0 + z1) / 2, silla_); b.rotation.x = -Math.atan2(y1 - y0, z1 - z0);
  }
  const pata = (s, y0, z0, y1, z1) => { const l = Math.hypot(y1 - y0, z1 - z0), b = box(.035, l, .035, MADERA_C, s * .3, (y0 + y1) / 2, (z0 + z1) / 2, silla_); b.rotation.x = Math.atan2(z1 - z0, y1 - y0); return b };
  for (const s of [-1, 1]) { pata(s, 0, -.62, .18, -.62); pata(s, 0, .78, .5, .4); pata(s, 0, -.15, .32, .05) }
  for (const z of [-.62, .86]) box(.64, .035, .035, MADERA_C, 0, z < 0 ? .18 : .86, z < 0 ? -.62 : .55, silla_);
  // lona: tira curva con un poco de comba
  const N = 24, pos = [], uv = [], idx = [];
  const pt = s => { const f = s * (perfil.length - 1), i = Math.min(perfil.length - 2, Math.floor(f)), u = f - i; return [perfil[i][0] + (perfil[i + 1][0] - perfil[i][0]) * u, perfil[i][1] + (perfil[i + 1][1] - perfil[i][1]) * u] };
  for (let j = 0; j <= N; j++) { const s = .04 + j / N * .9, [y, z] = pt(s), comba = Math.sin(s * Math.PI) * .05; for (const x of [-.28, .28]) { pos.push(x, y - comba + .02, z); uv.push(x < 0 ? 0 : 1, s) } }
  for (let j = 0; j < N; j++) { const a = j * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2) }
  const lg = new THREE.BufferGeometry(); lg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); lg.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); lg.setIndex(idx); lg.computeVertexNormals();
  const lona = new THREE.Mesh(lg, std('#ffffff', .9, 0, { map: LONA.tex, side: THREE.DoubleSide })); lona.castShadow = lona.receiveShadow = true; silla_.add(lona);
  // sombrilla cerrada, mesita con libro y lentes de sol
  const so = grupo(.8, .12, -.3, 0, C); cyl(.18, .2, .04, GRAFITO, 0, .02, 0, so); cyl(.012, .012, 2.1, METAL, 0, 1.05, 0, so, 10);
  const lonaS = std('#ffffff', .85, 0, { map: LONA.tex }); mesh(new THREE.ConeGeometry(.11, 1.1, 24, 1, true), lonaS, 0, 1.55, 0, so); mesh(new THREE.ConeGeometry(.11, .14, 24), lonaS, 0, 2.1, 0, so).rotation.x = Math.PI;
  const me = grupo(-.75, .12, .25, 0, C); cyl(.2, .2, .025, MADERA_C, 0, .45, 0, me, 32); cyl(.015, .015, .44, METAL, 0, .22, 0, me, 8); cyl(.12, .12, .015, METAL, 0, .008, 0, me, 24);
  rbox(.16, .03, .22, .004, std('#7a2f2a', .8), -.03, .478, 0, me).rotation.y = .4;
  for (const s of [-1, 1]) { const l = mesh(new THREE.TorusGeometry(.022, .004, 8, 20), NEG, .06 + s * .028, .468, .05, me); l.rotation.x = Math.PI / 2 }
}
cedula(C, .7, .1, .86, 0, 'Más tiempo libre', 'Promesa · sin usar', ['Nos dijeron que con IA', 'tendríamos más tiempo.'], .26).rotation.x = -.6;

// ================= D · reloj de arena: los tokens caen =================
const D = grupo(14.6, 0, -2.7);
rbox(1.3, .32, 1.3, .015, YESO, 0, .16, 0, D);
const Y0 = .32, CUELLO = 1.4, YT = 2.48;
const radio = y => {   // perfil de las dos ampollas
  const u = y > CUELLO ? (y - CUELLO) / (YT - .06 - CUELLO) : (CUELLO - y) / (CUELLO - Y0 - .06);
  const c = Math.min(1, Math.max(0, u));
  return .03 + .4 * Math.pow(Math.sin(Math.min(1, c * 1.12) * Math.PI / 2), 1.3) * (1 - Math.pow(Math.max(0, c - .82) / .18, 2) * .55);
};
{
  cyl(.56, .58, .08, MADERA, 0, Y0 + .04, 0, D, 48); cyl(.56, .56, .08, MADERA, 0, YT + .04, 0, D, 48);
  for (let i = 0; i < 3; i++) { const a = i / 3 * Math.PI * 2 + .5; cyl(.025, .025, YT - Y0, MADERA, Math.cos(a) * .48, (Y0 + YT) / 2 + .04, Math.sin(a) * .48, D, 12) }
  const pts = []; for (let i = 0; i <= 80; i++) { const y = Y0 + .08 + i / 80 * (YT - Y0 - .08); pts.push(new THREE.Vector2(radio(y), y)) }
  const ga = new THREE.Mesh(new THREE.LatheGeometry(pts, 64), new THREE.MeshPhysicalMaterial({ color: '#ffffff', roughness: .02, transmission: 1, thickness: .04, ior: 1.45, envMapIntensity: 1.8, side: THREE.DoubleSide, depthWrite: false }));
  D.add(ga);
}
const NA = 2600, ag = new THREE.BufferGeometry(), ap = new Float32Array(NA * 3), ac = new Float32Array(NA * 3);
ag.setAttribute('position', new THREE.BufferAttribute(ap, 3)); ag.setAttribute('color', new THREE.BufferAttribute(ac, 3));
{ const cs = ['#ffcf8a', '#ffb45c', '#c3e88d', '#82aaff', '#f0e6d2'].map(c => new THREE.Color(c)); for (let i = 0; i < NA; i++) { const c = cs[h(i + 3) < .75 ? (h(i + 4) < .6 ? 0 : 1) : 2 + Math.floor(h(i + 5) * 3)]; ac.set([c.r, c.g, c.b], i * 3) } }
const arena = new THREE.Points(ag, new THREE.PointsMaterial({ size: .016, vertexColors: true, transparent: true, opacity: .95, depthWrite: false, blending: THREE.AdditiveBlending }));
D.add(arena);
const mueveArena = (t, f) => {
  const arriba = (1 - f), yU = CUELLO + .04 + .78 * Math.pow(arriba, .7), yL = Y0 + .1 + .7 * Math.pow(f, .7);
  for (let i = 0; i < NA; i++) {
    let x = 0, y = -50, z = 0; const a = h(i + 2) * 6.283, q = Math.sqrt(h(i + 1));
    if (i < 2200) {
      if (h(i + 77) < arriba) { y = CUELLO + .04 + h(i) * (yU - CUELLO - .04); const r = radio(y) * .9 * q; x = Math.cos(a) * r; z = Math.sin(a) * r }
      else if (h(i + 77) < arriba + f) { const s = Math.pow(h(i), 1.6), yy = Y0 + .1 + s * (yL - Y0 - .1); const r = radio(yy) * .9 * q * (1 - .85 * s); y = yy; x = Math.cos(a) * r; z = Math.sin(a) * r }
    } else if (f > 0 && f < 1) { y = CUELLO - fr(h(i) + t * 1.4) * (CUELLO - yL); x = (h(i + 9) - .5) * .012; z = (h(i + 11) - .5) * .012 }
    ap[i * 3] = x; ap[i * 3 + 1] = y; ap[i * 3 + 2] = z;
  }
  ag.attributes.position.needsUpdate = true;
};
const luzArena = new THREE.PointLight('#ffb45c', 0, 2.2, 2); luzArena.position.set(0, .9, 0); D.add(luzArena);
cedula(D, .85, .32, .66, -.3, 'Más tiempo que nunca', 'Vidrio y tokens', ['Las horas caen al ritmo', 'de lo que la IA genera.'], .26).rotation.x = -.6;

// ================= E · 16 pedestales, 16 escritorios en miniatura =================
const E = grupo(20.3, 0, -1.9);
const MINI = [];
for (let i = 0; i < 16; i++) {
  const x = (i % 4 - 1.5) * 1.05, z = (Math.floor(i / 4) - 1.5) * 1.05;
  rbox(.44, 1.0, .44, .015, YESO, x, .5, z, E);
  const m = grupo(x, 1.0, z + .06, 0, E); m.scale.setScalar(.2);
  rbox(1.5, .05, .72, .012, MADERA, 0, .74, -.92, m);
  for (const [lx, lz] of [[-.7, -.62], [.7, -.62], [-.7, -1.22], [.7, -1.22]]) cyl(.025, .025, .72, METAL, lx, .36, lz, m, 8);
  rbox(.7, .42, .04, .012, NEG, 0, 1.08, -1.135, m); box(.06, .3, .05, NEG, 0, .9, -1.16, m);
  const sm = new THREE.MeshBasicMaterial({ color: '#000000', toneMapped: false }); const s = new THREE.Mesh(new THREE.PlaneGeometry(.64, .38), sm); s.position.set(0, 1.08, -1.112); m.add(s);
  rbox(.5, .07, .48, .03, SILLA, 0, .48, -.08, m); rbox(.46, .6, .06, .03, SILLA, 0, .88, .17, m); cyl(.03, .03, .4, METAL, 0, .25, -.08, m, 8);
  mesh(new THREE.CapsuleGeometry(.17, .38, 4, 10), SIL, 0, .86, -.06, m).scale.set(1.15, 1, .7);
  mesh(new THREE.SphereGeometry(.105, 14, 10), SIL, 0, 1.3, -.2, m);
  MINI.push({ sm, i });
}
cedula(E, 0, .45, 2.0, 0, '16', 'METR · 2025', ['Programadores con experiencia', 'en proyectos grandes de', 'código abierto.'], .34).rotation.x = -.5;
const ced16 = E.children[E.children.length - 1];
{ const pie = rbox(.44, .9, .2, .01, YESO2, 0, .45, 2.12, E) }
ced16.position.set(0, .98, 2.05);

// ================= F · monolitos: sensación y realidad =================
const F = grupo(15.2, 0, 3.3, Math.PI);
rbox(3.2, .1, 1.5, .02, std('#1d1d1e', .5, .2), 0, .05, .1, F);
const PIEDRA = std('#45464b', .5, .15), PIEDRA2 = std('#4a4035', .42, .35);
const H0 = 2.0, DX = .92;
const mono = (x, alto, mt) => { const g = new RoundedBoxGeometry(.62, 1, .42, 3, .015); g.translate(0, .5, 0); const m = mesh(g, mt, x, .1, 0, F); m.userData.alto = alto; return m };
const MON = {
  creian: mono(-DX, H0 * .75, new THREE.MeshPhysicalMaterial({ color: '#c4d6ff', roughness: .4, transmission: .7, thickness: .4, ior: 1.4, envMapIntensity: 1.6, emissive: '#3f5f99', emissiveIntensity: .18, depthWrite: false })),
  sin: mono(0, H0, PIEDRA),
  con: mono(DX, H0 * 1.19, PIEDRA2),
};
{ // contorno del monolito fantasma: se lee como «lo que creían»
  const ln = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(.62, 1, .42).translate(0, .5, 0)), new THREE.LineBasicMaterial({ color: '#cfe0ff', transparent: true, opacity: .8 }));
  MON.creian.add(ln);
}
const filo = new THREE.Mesh(new THREE.BoxGeometry(.62, .012, .012), new THREE.MeshBasicMaterial({ color: '#000000', toneMapped: false }));
F.add(filo);
const placaF = (x, txt, sub) => {
  const L = lienzo(512, 220), g = L.g; g.fillStyle = '#e9e5dd'; g.fillRect(0, 0, 512, 220);
  g.fillStyle = '#1a1a1a'; g.font = '600 50px "IBM Plex Mono"'; g.textBaseline = 'top'; g.fillText(txt, 30, 34);
  g.fillStyle = '#5b5852'; g.font = 'italic 500 54px Newsreader'; g.fillText(sub, 30, 112); L.tex.needsUpdate = true;
  const gg = grupo(x, .1, .52, 0, F);
  box(.025, .32, .025, NEG, 0, .16, -.02, gg);
  const p = new THREE.Mesh(new THREE.PlaneGeometry(.56, .24), new THREE.MeshStandardMaterial({ map: L.tex, roughness: .8 })); p.position.set(0, .4, 0); p.rotation.x = -.25; p.receiveShadow = true; gg.add(p);
};
placaF(-DX, 'LO QUE CREÍAN', '¼ más rápido'); placaF(0, 'SIN IA', 'el tiempo real'); placaF(DX, 'CON IA', '19 % más');

// ================= G · el brazo que nunca se cansa =================
const G = grupo(6.2, 0, 3.4, Math.PI);
rbox(2.6, .08, 2.0, .02, std('#1d1d1e', .5, .2), 0, .04, -.5, G);
const GD = grupo(0, .08, 0, 0, G);
escritorio(GD, { pantalla: pantMat, silla: false });
silla(GD, -.62, .02, -.45);
const devG = silueta(GD, 'mira', -.62, .02, -.45);
tazas(GD, [[-9, -.42, -.75], [-9, -.3, -1.05]]);
const luzG = new THREE.PointLight('#9fbfff', 0, 2.4, 1.6); luzG.position.set(0, 1.0, -.85); GD.add(luzG);
// brazo robótico industrial sobre su base, a la derecha del teclado
const BLANCO = std('#c9cacd', .38, .1), ACENTO = std('#e0a04a', .4, .2, { emissive: '#e0a04a', emissiveIntensity: .25 });
const RB = grupo(.5, .765, -.98, 0, GD);
cyl(.12, .13, .05, GRAFITO, 0, .025, 0, RB, 40);
const J1 = grupo(0, .05, 0, 0, RB); cyl(.095, .1, .1, BLANCO, 0, .05, 0, J1, 40); cyl(.1, .1, .012, ACENTO, 0, .1, 0, J1, 40);
const J2 = new THREE.Group(); J2.position.set(0, .16, 0); J1.add(J2);
mesh(new THREE.CylinderGeometry(.06, .06, .16, 32), GRAFITO, 0, 0, 0, J2).rotation.x = Math.PI / 2;
const L1 = .32, L2 = .29;
rbox(L1, .07, .08, .03, BLANCO, L1 / 2, 0, 0, J2);
const J3 = new THREE.Group(); J3.position.set(L1, 0, 0); J2.add(J3);
mesh(new THREE.CylinderGeometry(.048, .048, .13, 28), GRAFITO, 0, 0, 0, J3).rotation.x = Math.PI / 2;
mesh(new THREE.CylinderGeometry(.05, .05, .012, 28), ACENTO, 0, 0, .066, J3).rotation.x = Math.PI / 2;
rbox(L2, .055, .065, .025, BLANCO, L2 / 2, 0, 0, J3);
const J4 = new THREE.Group(); J4.position.set(L2, 0, 0); J3.add(J4);
mesh(new THREE.CylinderGeometry(.035, .035, .09, 24), GRAFITO, 0, 0, 0, J4).rotation.x = Math.PI / 2;
const efe = mesh(new THREE.CylinderGeometry(.022, .028, .06, 20), BLANCO, .04, 0, 0, J4); efe.rotation.z = Math.PI / 2;
const punta = mesh(new THREE.ConeGeometry(.012, .05, 16), GRAFITO, .095, 0, 0, J4); punta.rotation.z = -Math.PI / 2;
const PUNTA_L = .12;
const ikBrazo = (tx, ty, tz) => {   // objetivo en coordenadas de RB → ángulos (la punta mira hacia abajo)
  const yaw = Math.atan2(-tz, tx); J1.rotation.y = yaw;
  const d = Math.hypot(tx, tz), y = ty + PUNTA_L - .21;          // la muñeca queda PUNTA_L arriba del objetivo
  const r = Math.min(L1 + L2 - .001, Math.hypot(d, y));
  const c2 = (r * r - L1 * L1 - L2 * L2) / (2 * L1 * L2), a2 = -Math.acos(Math.max(-1, Math.min(1, c2)));
  const a1 = Math.atan2(y, d) - Math.atan2(L2 * Math.sin(a2), L1 + L2 * Math.cos(a2));
  J2.rotation.z = a1; J3.rotation.z = a2; J4.rotation.z = -Math.PI / 2 - a1 - a2;
};
const REPOSO = [-.05, .38, .12];
const mueveBrazo = t => {
  const v = Math.max(0, Math.min(1, llaves(ESC.robot, t)));
  const P = .19, n = Math.floor(t / P), u = fr(t / P);
  const tecla = j => [-.5 + (h(j) - .5) * .36, .02, .26 + (h(j + 7) - .5) * .08];   // teclas en coordenadas de RB (el teclado queda a −.6 en x)
  const a = tecla(n), b = tecla(n + 1), m = eio(Math.min(1, u / .6));
  let x = a[0] + (b[0] - a[0]) * m, z = a[2] + (b[2] - a[2]) * m, y = a[1] + Math.sin(Math.min(1, u / .6) * Math.PI) * .05;
  if (u > .75) y = a[1] - .004 * Math.sin((u - .75) / .25 * Math.PI);
  ikBrazo(REPOSO[0] + (x - REPOSO[0]) * v, REPOSO[1] + (y - REPOSO[1]) * v, REPOSO[2] + (z - REPOSO[2]) * v);
};
cedula(G, -1.0, .1, .51, 0, 'Nunca se cansa', 'Brazo robótico · teclado', ['Sigue trabajando', 'mientras tú te apagas.'], .26).rotation.x = -.6;

// ---------- luces ----------
const hemi = new THREE.HemisphereLight('#7d7569', '#151412', .25); scene.add(hemi);
foco('A', 0, -1.6, 0, .9, -2.6, .33, 260);
foco('B', 5.2, -1.6, 5.2, .6, -2.9, .36, 75);
foco('C', 10, -1.6, 10, .2, -2.7, .32, 70);
foco('D', 14.6, -1.6, 14.6, .9, -2.7, .26, 200);
foco('E', 20.3, -.6, 20.3, .6, -1.9, .42, 200);
foco('F', 15.2, 2.7, 15.2, 1.1, 3.3, .32, 150);
foco('G', 6.2, 2.4, 6.2, .8, 3.9, .3, 120);
// bañadores de muro: un degradado de luz detrás de los monolitos y del brazo (fondo para que las siluetas se lean)
const BANOS = [[15.2, 'F', 70], [6.2, 'G', 45]].map(([x, id, I]) => { const L = new THREE.SpotLight('#e9dcc8', 0, 0, .55, 1, 2); L.position.set(x, ALTO - .3, 4.6); L.target.position.set(x, 1.2, SZ1); scene.add(L, L.target); return [L, id, I] });

// ================= piezas opcionales (Debug #03 en adelante); sin sus claves la sala queda como siempre =================
// ESC.ocultar = ['B', …]: instalaciones que no van en este episodio (se van con su cenital y sus luces)
const PIEZAS = { A, B, C, D, E, F, G };
for (const id of ESC.ocultar || []) { if (PIEZAS[id]) PIEZAS[id].visible = false; if (FOCOS[id]) FOCOS[id].off = true }
for (const [L, id] of BANOS) if ((ESC.ocultar || []).includes(id)) L.visible = false;
// ESC.reloj = [x, y]: el reloj de muro se cuelga en otro punto del muro del fondo
if (ESC.reloj) { R.position.set(ESC.reloj[0], ESC.reloj[1], SZ0 + .02); luzReloj.position.set(ESC.reloj[0], ALTO - .4, SZ0 + 2.6); luzReloj.target.position.set(ESC.reloj[0], ESC.reloj[1], SZ0) }
// ESC.focosExtra = [[id, x, z, tx, ty, tz, ángulo, potencia, color]]: cenitales nuevos (sus llaves van en ESC.focos)
for (const f of ESC.focosExtra || []) foco(...f);

// ESC.techo = llaves 0–1: luz general de museo abierto (tubos del techo); ESC.golpes = [t]: los tubos parpadean al encender
// o al apagarse de golpe y dejan ver la sala vacía
let TECHO_L = null;
if (ESC.techo) {
  const tubo = new THREE.MeshBasicMaterial({ color: '#000000', toneMapped: false });
  for (const z of [-1.1, 1.1]) for (let x = SX0 + 1.5; x < SX1 - 1; x += 3) box(2.2, .03, .12, tubo, x, ALTO - .03, z);
  const dir = new THREE.DirectionalLight('#e9eef6', 0); dir.position.set(6, ALTO, 2); dir.target.position.set(4, 0, -1); scene.add(dir, dir.target);
  const amb = new THREE.AmbientLight('#d8dde6', 0); scene.add(amb);
  TECHO_L = { tubo, dir, amb };
}
const golpeEn = t => { let f = 0; for (const t0 of ESC.golpes || []) { const d = t - t0; if (d < 0 || d > 1) continue; f = Math.max(f, d < .05 ? 1 : d < .11 ? 0 : d < .17 ? .85 : d < .21 ? .1 : .75 * Math.exp(-(d - .21) * 6)) } return f };

// ESC.muro = {x, y, t0, ritmo, corte, on}: videoarte de 100 pantallas en el muro del fondo; se prenden en ola desde t0 y en
// «corte» se apagan todas menos «on» (el 51 %)
const MURO_P = [];
let muroLuz = null;
if (ESC.muro) {
  const M = ESC.muro, MG = grupo(M.x, M.y, SZ0 + .04);
  const T = lienzo(192, 128); { const g = T.g; g.fillStyle = '#0c1018'; g.fillRect(0, 0, 192, 128); g.fillStyle = '#1a2130'; g.fillRect(0, 0, 192, 18); g.fillStyle = '#d97757'; g.fillRect(8, 5, 8, 8);
    for (let i = 0; i < 6; i++) { g.fillStyle = i % 3 === 0 ? '#3a4a66' : ['#c792ea', '#c3e88d', '#82aaff', '#c8d3f5'][i % 4]; g.fillRect(i % 3 === 0 ? 12 : 22, 28 + i * 15, 40 + h(i + 70) * 110, 7) } T.tex.needsUpdate = true }
  const orden = [...Array(100).keys()].sort((a, b) => h(a + 500) - h(b + 500));   // rango de encendido
  const elegidos = new Set([...Array(100).keys()].sort((a, b) => h(a + 900) - h(b + 900)).slice(0, M.on || 51));
  box(10 * .3 + .1, 10 * .21 + .1, .03, NEG, 0, 0, 0, MG);
  for (let i = 0; i < 100; i++) {
    const c = i % 10, r = Math.floor(i / 10), x = (c - 4.5) * .3, y = (4.5 - r) * .21;
    rbox(.28, .19, .03, .006, GRAFITO, x, y, .02, MG);
    const mt = new THREE.MeshBasicMaterial({ map: T.tex, color: '#000000', toneMapped: false });
    const s = new THREE.Mesh(new THREE.PlaneGeometry(.26, .17), mt); s.position.set(x, y, .036); MG.add(s);
    MURO_P.push({ mt, a: M.t0 + orden.indexOf(i) * (M.ritmo || .02), queda: elegidos.has(i), b: M.corte + h(i + 40) * .5 });
  }
  muroLuz = new THREE.PointLight('#a9c8ff', 0, 6, 1.6); muroLuz.position.set(M.x, M.y, SZ0 + 1.2); scene.add(muroLuz);
}

// ESC.rotulos = [[t0, dur, texto, x, y, z, giro, alto, color]]: vinil de museo que se escribe en un muro o en un vidrio
const ROT = (ESC.rotulos || []).map(([t0, d, txt, x, y, z, ry, alto, col]) => {
  const L = lienzo(1024, 256), mt = new THREE.MeshStandardMaterial({ map: L.tex, transparent: true, roughness: .7, color: col || '#f1eee8', emissive: col || '#f1eee8', emissiveMap: L.tex, emissiveIntensity: .35, depthWrite: false });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(alto * 4, alto), mt); m.position.set(x, y, z); m.rotation.y = ry || 0; m.renderOrder = 6; scene.add(m);
  return { L, t0, d, txt, ult: -1 };
});
const pintaRotulos = t => {
  for (const R_ of ROT) {
    const p = Math.round(Math.min(1, Math.max(0, (t - R_.t0) / R_.d)) * 200) / 200; if (p === R_.ult) continue; R_.ult = p;
    const g = R_.L.g; g.clearRect(0, 0, 1024, 256); g.fillStyle = '#ffffff'; g.font = 'italic 500 190px Newsreader'; g.textBaseline = 'middle'; g.textAlign = 'center';
    let w = g.measureText(R_.txt).width; if (w > 960) { g.font = `italic 500 ${Math.floor(190 * 960 / w)}px Newsreader`; w = g.measureText(R_.txt).width }
    g.save(); g.beginPath(); g.rect(512 - w / 2 - 10, 0, (w + 30) * p, 256); g.clip(); g.fillText(R_.txt, 512, 140); g.restore();
    R_.L.tex.needsUpdate = true;
  }
};

// ESC.visitantes = [[x, z, giro, tSale, ruta [[x, z], …], gesto, alto]]: público de la sala con vida (se balancea, voltea, platica
// si gesto = 'platica'); en tSale camina por la ruta y se va. gesto 'platica' mueve las manos y asiente.
const PUB = (ESC.visitantes || []).map(([x, z, ry, tSale, ruta, gesto, alto = 1], i) => {
  const mat = std(['#1d1e22', '#24211f', '#1a1d24', '#262626'][i % 4], .9);
  const g = grupo(x, 0, z, ry); g.scale.setScalar(alto);
  const cuerpo = grupo(0, 0, 0, 0, g);
  const P = (geo, px, py, pz, par) => { const m = new THREE.Mesh(geo, mat); m.position.set(px, py, pz); m.castShadow = true; par.add(m); return m };
  const piernas = [-1, 1].map(s => { const p = grupo(s * .1, .9, 0, 0, g); P(new THREE.CapsuleGeometry(.07, .7, 4, 10), 0, -.43, 0, p); P(new THREE.BoxGeometry(.1, .06, .22), 0, -.86, -.05, p); return p });
  const torso = P(new THREE.CapsuleGeometry(.17, .42, 6, 14), 0, 1.22, 0, cuerpo); torso.scale.set(1.12, 1, .68);
  P(new THREE.CapsuleGeometry(.055, .1, 4, 10), 0, 1.58, 0, cuerpo);
  const cab = P(new THREE.SphereGeometry(.105, 22, 16), 0, 1.72, 0, cuerpo); cab.scale.set(.92, 1.1, 1); cab.rotation.order = 'YXZ';
  const brazos = [-1, 1].map(s => { const p = grupo(s * .22, 1.46, 0, 0, cuerpo); P(new THREE.CapsuleGeometry(.05, .26, 4, 10), 0, -.17, 0, p); const an = grupo(0, -.34, 0, 0, p); P(new THREE.CapsuleGeometry(.045, .24, 4, 10), 0, -.15, 0, an); return [p, an] });
  // ruta: distancia acumulada
  const pts = [[x, z], ...(ruta || [])], acum = [0]; for (let j = 1; j < pts.length; j++) acum.push(acum[j - 1] + Math.hypot(pts[j][0] - pts[j - 1][0], pts[j][1] - pts[j - 1][1]));
  return { g, cuerpo, piernas, cab, brazos, pts, acum, ry, tSale, gesto, i };
});
const angLerp = (a, b, p) => { let d = ((b - a + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI; return a + d * p };
const muevePublico = t => {
  for (const V of PUB) {
    const fase = h(V.i + 31) * 6.28, VEL = 1.15, tl = V.tSale == null ? -1 : t - V.tSale;
    let andar = 0, ry = V.ry, px = V.pts[0][0], pz = V.pts[0][1];
    if (tl > 0 && V.pts.length > 1) {
      const vuelta = Math.min(1, tl / .6), d = Math.max(0, tl - .35) * VEL, tot = V.acum[V.acum.length - 1];
      if (d >= tot) { V.g.visible = false; continue }
      let j = 1; while (j < V.acum.length - 1 && V.acum[j] < d) j++;
      const u = (d - V.acum[j - 1]) / (V.acum[j] - V.acum[j - 1]), [ax, az] = V.pts[j - 1], [bx, bz] = V.pts[j];
      px = ax + (bx - ax) * u; pz = az + (bz - az) * u;
      const dir = Math.atan2(-(bx - ax), -(bz - az));
      ry = angLerp(V.ry, dir, eio(vuelta)); andar = Math.min(1, tl / .5);
    }
    V.g.visible = true; V.g.position.set(px, 0, pz); V.g.rotation.y = ry;
    const pasos = (Math.max(0, tl - .35)) * 5.6;
    V.piernas.forEach((p, s) => { p.rotation.x = andar * Math.sin(pasos + s * Math.PI) * .42 });
    V.cuerpo.position.y = andar * Math.abs(Math.cos(pasos)) * .03;
    // de pie: balanceo y cabeza que voltea a ratos
    V.cuerpo.rotation.z = (1 - andar) * Math.sin(t * .6 + fase) * .02;
    const habla = V.gesto === 'platica' && !andar;
    V.cab.rotation.y = (1 - andar) * (Math.sin(t * .31 + fase) * .35 + Math.sin(t * .83 + fase * 2) * .12);
    V.cab.rotation.x = habla ? Math.sin(t * 3.1 + fase) * .07 + .05 : (1 - andar) * .08;
    V.brazos.forEach(([p, an], s) => {
      const sg = s ? 1 : -1;
      p.rotation.x = andar * Math.sin(pasos + (s ? 0 : Math.PI)) * .35 + (habla && s ? -.55 + Math.sin(t * 2.3 + fase) * .25 : 0);
      p.rotation.z = sg * .06; an.rotation.x = habla && s ? -1.1 + Math.sin(t * 3.7 + fase) * .3 : -.15 - andar * .2;
    });
  }
};

// ESC.antes = {x, z, voltea, habla, risa}: diorama de la oficina de antes (dos escritorios juntos, monitores de tubo); los dos
// se voltean a ver (voltea 0–1), platican (habla) y se ríen (risa); en seVa el de la derecha ya no está (silla vacía, su
// monitor apagado)
let ANTES = null;
if (ESC.antes) {
  const Q = ESC.antes, AG = grupo(Q.x, 0, Q.z);
  rbox(2.7, .52, 2.0, .015, YESO, 0, .26, 0, AG); box(2.64, .02, 1.94, NEG, 0, .53, 0, AG);
  const crt = new THREE.MeshBasicMaterial({ color: '#000000', toneMapped: false });
  const CRT = lienzo(256, 192); { const g = CRT.g; g.fillStyle = '#041a10'; g.fillRect(0, 0, 256, 192); g.fillStyle = '#5dff9a'; for (let i = 0; i < 9; i++) g.fillRect(14 + (i % 3) * 8, 18 + i * 18, 60 + h(i + 80) * 140, 8); CRT.tex.needsUpdate = true }
  crt.map = CRT.tex;
  const figs = [-1, 1].map(s => {
    const D_ = grupo(s * (Q.sep || .56), .54, .1, 0, AG); D_.scale.setScalar(.72);
    const mt = crt.clone();
    escritorio(D_, { crt: 1, pantalla: mt, silla: false, limpio: s > 0 });
    const si = silla(D_, 0, 0, 0), f = silueta(D_, 'teclea');
    return { D_, si, f, s, mt };
  });
  // taza y papeles compartidos entre los dos escritorios
  tazas(figs[0].D_, [[-99, .6, -.75]]);
  const lc = new THREE.PointLight('#7dffb0', 0, 1.6, 1.8); lc.position.set(0, 1.35, -.75); AG.add(lc);
  cedula(AG, .9, .3, 1.001, 0, ...(Q.cedula || ['Antes', 'Diorama · oficina', ['Te atorabas y le preguntabas', 'al de al lado.']]));
  ANTES = { Q, figs, crt, lc };
}
const mueveAntes = t => {
  if (!ANTES) return;
  const { Q, figs } = ANTES, v = llaves(Q.voltea, t), ha = llaves(Q.habla, t), ri = llaves(Q.risa, t);
  const on = t < ESC.apaga ? 1 : 0, ido = Q.seVa != null && t >= Q.seVa; ANTES.lc.intensity = .5 * on;
  for (const { D_, si, f, s, mt } of figs) {
    const pr = s > 0 && ido ? 0 : .9 * on; mt.color.setRGB(pr, pr, pr);
    f.dev.visible = !(s > 0 && ido);
    // giran silla y cuerpo uno hacia el otro (el de la izquierda gira a su derecha)
    const g = s * v * (Q.giro || 1.05);
    f.dev.rotation.y = g; si.rotation.y = g;
    const habla = ha * (s < 0 ? Math.max(0, Math.sin(t * 1.3)) : Math.max(0, -Math.sin(t * 1.3)));
    f.cab.rotation.x = Math.sin(t * 4.2 + s) * .08 * habla + ri * (-.25 + Math.abs(Math.sin(t * 9 + s)) * .12);
    f.tron.rotation.x = ri * (.08 - Math.abs(Math.sin(t * 11 + s * 2)) * .07) + Math.sin(t * .9 + s) * .006;
    f.tron.rotation.z = ri * Math.sin(t * 7 + s) * .03;
  }
};

// ---------- posproceso: profundidad de campo + bloom + grano + viñeta ----------
const comp = new EffectComposer(ren);
comp.setPixelRatio(ren.getPixelRatio()); comp.setSize(W, H);
comp.addPass(new RenderPass(scene, cam));
const bokeh = new BokehPass(scene, cam, { focus: 3, aperture: .004, maxblur: .01 });
comp.addPass(bokeh);
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .32, .55, .9);
comp.addPass(bloom);
comp.addPass(new OutputPass());
const grano = new ShaderPass({
  uniforms: { tDiffuse: { value: null }, uT: { value: 0 }, uG: { value: .06 } },
  vertexShader: 'varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: `uniform sampler2D tDiffuse;uniform float uT,uG;varying vec2 vUv;
    float r(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+uT*7.13)*43758.5453);}
    void main(){vec4 c=texture2D(tDiffuse,vUv);vec2 q=vUv-.5;q.x*=.62;float v=smoothstep(.78,.2,length(q));
    c.rgb*=mix(.42,1.,v);c.rgb+=(r(vUv*vec2(1080.,1920.))-.5)*uG;gl_FragColor=c;}`,
});
comp.addPass(grano);

// ---------- cámara: ESC.cam = [[t, [px,py,pz], [tx,ty,tz], fov, foco, apertura, dur], …] ----------
const camEn = t => {
  const K = ESC.cam;
  let v = [...K[0][1], ...K[0][2], K[0][3], K[0][4], K[0][5]];
  for (const c of K.slice(1)) {
    const p = eio(k(t, c[0], c[6] || 2));
    if (p <= 0) continue;
    const n = [...c[1], ...c[2], c[3], c[4], c[5]];
    v = v.map((x, i) => x + (n[i] - x) * p);
  }
  return v;
};

window.__proy = p => { const P = new THREE.Vector3(...p).project(cam); return [(P.x + 1) / 2 * W, (1 - P.y) / 2 * H] };

window.__u3 = t => {
  if (window.__perdido || ren.getContext().isContextLost()) throw new Error('contexto WebGL perdido');
  // monitores: parpadean dos veces al apagarse (cambio de luz en la escena, no un fundido)
  const parp = t >= ESC.apaga - .18 && t < ESC.apaga && fr((t - ESC.apaga + .18) * 11) < .5;
  const on = t < ESC.apaga && !parp;
  pintaPantalla(t, on);
  luzA.intensity = on ? 1.4 * Math.min(1, llaves(ESC.focos.A, t) + .5) : 0;
  luzG.intensity = on ? 1.6 : 0;
  hemi.intensity = .7 * llaves(ESC.sala, t);
  mueveFocos(t);
  for (const [L, id, I] of BANOS) L.intensity = I * Math.max(0, llaves(ESC.focos[id], t));
  // A: tazas que se acumulan y cabeza que se hunde
  for (const [g, t0] of tazasA) { const s = eo(k(t, t0, .35)); g.visible = !!(s > 0); g.scale.set(1, Math.max(.001, s), 1) }
  const ca = llaves(ESC.cabezaA, t); devA.cab.position.y = .8 - ca * .07; devA.cab.rotation.x = ca * .35; devA.tron.rotation.x = Math.sin(t * .9) * .006;
  // B: cinta y peticiones; reloj de muro
  const dist = distCinta(t);
  BANDA.tex.offset.x = fr(-dist * 2);
  TICKETS.forEach((tk, i) => {
    const u = fr((dist + i * PASO) / LT) * LT, x = -BL / 2 - .25 + u;
    tk.visible = !!(x < BL / 2 + .25);
    tk.position.set(x, .855, (h(i + 21) - .5) * .12); tk.rotation.y = (h(i + 22) - .5) * .35;
  });
  const min = llaves(ESC.hora, t);
  mM.rotation.z = -(min % 60) / 60 * Math.PI * 2; mH.rotation.z = -((min / 60) % 12) / 12 * Math.PI * 2; mS.rotation.z = -Math.floor(t) / 60 * Math.PI * 2;
  luzReloj.intensity = 30 * Math.max(0, llaves(ESC.focos.B, t));
  // D: arena
  const f = Math.max(0, Math.min(1, llaves(ESC.arena, t))); mueveArena(t, f); luzArena.intensity = .6 * Math.max(0, llaves(ESC.focos.D, t));
  // E: pantallas de los 16 escritorios que se encienden una a una
  for (const { sm, i } of MINI) { const a = ESC.mini[0] + i * ESC.mini[1], v = t >= a && t < ESC.apaga ? 1 : 0; sm.color.setRGB(.35 * v, .5 * v, .9 * v) }
  // F: monolitos que crecen desde la plataforma
  for (const key of ['creian', 'sin', 'con']) { const m = MON[key], s = Math.max(.001, llaves(ESC.alto[key], t)); m.scale.y = m.userData.alto * s; m.visible = !!(s > .002) }
  const sc = Math.max(.001, llaves(ESC.alto.con, t)); filo.position.set(DX, .1 + MON.con.userData.alto * sc + .006, .216); filo.visible = !!(sc > .01);
  const fv = llaves(ESC.filo, t); filo.material.color.setRGB(3 * fv, 1.7 * fv, .5 * fv);
  // piezas opcionales
  if (ESC.vivo) vida(t);
  if (ESC.focoReloj) luzReloj.intensity = 30 * Math.max(0, llaves(ESC.focoReloj, t));
  if (POST.length) muevePostits(t);
  if (ROT.length) pintaRotulos(t);
  if (PUB.length) muevePublico(t);
  mueveAntes(t);
  if (PUERTA) { const v = Math.max(0, llaves(ESC.puerta.luz, t)); PUERTA.pl.intensity = 3.2 * v; PUERTA.slm.color.setRGB(1.4 * v, 1.4 * v, 1.4 * v) }
  if (TECHO_L) {
    const g = golpeEn(t), v = Math.min(1.3, Math.max(0, llaves(ESC.techo, t)) + g);
    TECHO_L.tubo.color.setRGB(2.2 * v, 2.3 * v, 2.5 * v); TECHO_L.dir.intensity = 1.1 * v; TECHO_L.amb.intensity = .55 * v;
  }
  if (MURO_P.length) {
    let n = 0;
    for (const P of MURO_P) { const on = t >= P.a && t < ESC.apaga && (P.queda || t < P.b); const parp = on && t - P.a < .12 && fr((t - P.a) * 16) < .5; const v = on && !parp ? 1 : 0; P.mt.color.setRGB(v, v, v); n += v }
    muroLuz.intensity = n / 100 * 3 * Math.max(.25, llaves(ESC.focos.M, t));
  }
  // G: el brazo teclea; el dev mira y se duerme
  mueveBrazo(t);
  const cg = llaves(ESC.cabezaG, t), su = llaves(ESC.sueno, t);
  devG.cab.position.y = .8 - cg * .06; devG.cab.rotation.x = cg * .3 + su * .25; devG.tron.rotation.x = -su * .55 + Math.sin(t * .9) * .006;
  // cámara (en mano, muy leve)
  const c = camEn(t), tb = Math.sin(t * .37) * .008, tc = Math.cos(t * .29) * .006;
  cam.position.set(c[0] + tb, c[1] + tc, c[2]); cam.fov = c[6]; cam.updateProjectionMatrix(); cam.lookAt(c[3], c[4], c[5]);
  bokeh.uniforms.focus.value = c[7]; bokeh.uniforms.aperture.value = c[8];
  grano.uniforms.uT.value = Math.floor(t * 30) / 30;
  comp.render();
};
window.__u3(CFG.S0);
window.__c3ok();
