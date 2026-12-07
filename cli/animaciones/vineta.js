// vineta.js — capa 3D «tinta» del estilo Viñeta (cómic animado). vineta.py lo incrusta en cada página y cambia
// la marca MUNDO (al final) por la escena del guion. Cámara ORTOGRÁFICA en coordenadas de la hoja (1 unidad = 1 px de la página, y hacia
// abajo como en el DOM: usa V3.pon(obj, x, y)), así el 3D queda clavado a las viñetas y sigue a la misma cámara que el 2D.
// Sombreado: 2 tonos + trama de semitonos anclada al papel (los puntos no viajan con el objeto) + negro pleno en la sombra
// profunda + brillo blanco; contorno de casco invertido de grosor fijo en px.
import * as THREE from 'three';
const W = 1080, H = 1920, CFG = window.__VCFG;
const cv = document.getElementById('c3');
const ren = new THREE.WebGLRenderer({ canvas: cv, antialias: true, alpha: true, preserveDrawingBuffer: true });
ren.setPixelRatio(1); ren.setSize(W, H, false); ren.setClearColor(0, 0);
cv.addEventListener('webglcontextlost', () => { window.__perdido = true });
const scene = new THREE.Scene();
const cam = new THREE.OrthographicCamera(-W / 2, W / 2, H / 2, -H / 2, 1, 9000);
const LUZ = new THREE.Vector3(-.55, .5, .67).normalize();
const INK = 0x0d0d12, HUESO = 0xf1e7d3, PAPEL = 0xfffaf0, ROJO = 0xff3d1f, ROJO2 = 0xa81a08, CIAN = 0x1cc4d8, CIAN2 = 0x0b6f85, AMA = 0xffd23a, GRIS = 0x4a4a58;
const h = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x) };
const q12 = t => Math.floor(t * 12 + 1e-6) / 12;
const c01 = x => x < 0 ? 0 : x > 1 ? 1 : x;

const VS = `varying vec3 vN;varying vec3 vW;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;vN=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*w;}`;
const FS = `uniform vec3 uC,uS,uK,uL;uniform float uD,uB;varying vec3 vN;varying vec3 vW;
void main(){vec3 n=normalize(vN);float d=dot(n,uL);
 vec2 p=mat2(.7071,-.7071,.7071,.7071)*vW.xy/uD;float r=length(fract(p)-.5);
 float tono=clamp((.5-d)/.95,0.,1.);float rad=tono*.74;float aa=fwidth(r)*.9;
 float m=smoothstep(rad+aa,rad-aa,r)*step(.02,tono);
 vec3 c=mix(uC,uS,m);
 c=mix(c,uK,step(d,-.5));
 c=mix(c,vec3(1.),uB*step(.9,d));
 gl_FragColor=vec4(c,1.);
 #include <colorspace_fragment>
}`;
/** Material de tinta: color base, color de la trama (sombra) y tamaño de celda de los puntos en px. */
function tinta(color, o = {}) {
  return new THREE.ShaderMaterial({
    uniforms: { uC: { value: new THREE.Color(color) }, uS: { value: new THREE.Color(o.sombra ?? CIAN2) }, uK: { value: new THREE.Color(o.negro ?? INK) },
      uL: { value: LUZ }, uD: { value: o.puntos ?? 13 }, uB: { value: o.brillo === false ? 0 : 1 } }, vertexShader: VS, fragmentShader: FS, side: o.doble ? THREE.DoubleSide : THREE.FrontSide,
  });
}
const MC = new Map();
function contorno(g) {
  if (!MC.has(g)) MC.set(g, new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: { uG: { value: g } },
    vertexShader: 'uniform float uG;void main(){vec4 w=modelMatrix*vec4(position,1.);vec3 n=normalize(mat3(modelMatrix)*normal);w.xyz+=n*uG;gl_Position=projectionMatrix*viewMatrix*w;}',
    fragmentShader: 'void main(){gl_FragColor=vec4(.051,.051,.071,1.);}' }));
  return MC.get(g);
}
/** Malla con sombreado de tinta + contorno negro (o.g = grosor en px, 0 = sin contorno; o.plano = color liso sin luz). */
function pieza(geo, color, o = {}) {
  const m = new THREE.Mesh(geo, o.plano ? new THREE.MeshBasicMaterial({ color, depthTest: o.encima ? false : true }) : tinta(color, o));
  if (o.encima) m.renderOrder = 5;
  if (o.g !== 0) m.add(new THREE.Mesh(geo, contorno(o.g ?? 6)));
  return m;
}
const torno = (p, c, o) => pieza(new THREE.LatheGeometry(p.map(([r, y]) => new THREE.Vector2(r, y)), 36), c, o);
function llama(r, largo, y) {
  const g = new THREE.Group();
  const a = pieza(new THREE.ConeGeometry(r, largo, 14), ROJO, { plano: 1, g: 5 }); a.rotation.x = Math.PI; a.position.y = -largo / 2;
  const b = pieza(new THREE.ConeGeometry(r * .55, largo * .6, 12), AMA, { plano: 1, g: 0, encima: 1 }); b.rotation.x = Math.PI; b.position.y = -largo * .3;
  const c = pieza(new THREE.ConeGeometry(r * .25, largo * .3, 10), PAPEL, { plano: 1, g: 0, encima: 1 }); c.rotation.x = Math.PI; c.position.y = -largo * .15; c.renderOrder = 6;
  g.add(a, b, c); g.position.y = y; return g;
}
function esquirlas(g, n, seed) {
  const col = [HUESO, ROJO, INK, PAPEL, CIAN];
  for (let i = 0; i < n; i++) {
    const s = pieza(new THREE.TetrahedronGeometry(10 + h(seed + i * 3.1) * 22), col[i % col.length], { g: 4 });
    s.userData.esq = 1; s.visible = false; g.add(s);
  }
}
function registra(g) { g.rotation.order = 'ZYX'; g.userData.partes = g.children.filter(c => c !== g.userData.llama).map(c => (c.userData.p0 = c.position.clone(), c.userData.r0 = c.rotation.clone(), c)); return g }
/** Ariane 5 de tinta: ~580 px de alto a escala 1, origen al centro, nariz hacia arriba. userData.llama (grupo) y fuego(g, T, potencia). */
function cohete5() {
  const g = new THREE.Group();
  const cuerpo = torno([[0, -250], [36, -250], [36, 96]], HUESO);
  const banda = torno([[36.5, 84], [38.5, 84], [38.5, 112], [36.5, 112]], ROJO, { sombra: ROJO2, g: 0 });
  const cofia = torno([[36, 96], [43, 118], [43, 200], [38, 238], [26, 268], [12, 286], [0, 292]], PAPEL);
  const franja = torno([[36.5, -120], [37.5, -120], [37.5, -96], [36.5, -96]], INK, { g: 0, brillo: false });
  const tob = torno([[0, -294], [27, -294], [13, -250]], GRIS, { sombra: INK, g: 5 });
  g.add(cuerpo, banda, cofia, franja, tob);
  for (const sx of [-1, 1]) {
    const b = new THREE.Group();
    b.add(torno([[0, -268], [20, -268], [21, -250], [21, 96], [20, 112], [12, 150], [0, 176]], PAPEL),
      torno([[21.5, 60], [22.5, 60], [22.5, 96], [21.5, 96]], ROJO, { sombra: ROJO2, g: 0 }),
      torno([[21.5, -200], [22.5, -200], [22.5, -180], [21.5, -180]], INK, { g: 0, brillo: false }),
      torno([[0, -298], [19, -298], [10, -268]], GRIS, { sombra: INK, g: 5 }));
    b.position.x = sx * 59; g.add(b);
  }
  const f = new THREE.Group();
  f.add(llama(22, 170, -292), llama(25, 250, -296), llama(25, 250, -296));
  f.children[1].position.x = -59; f.children[2].position.x = 59;
  g.add(f); g.userData.llama = f; esquirlas(g, 22, 5); return registra(g);
}
/** Ariane 4 (la versión anterior): más delgado y chico, cuatro propulsores cortos. */
function cohete4() {
  const g = new THREE.Group();
  g.add(torno([[0, -230], [24, -230], [24, 120]], HUESO), torno([[24.5, 100], [26, 100], [26, 124], [24.5, 124]], CIAN, { g: 0 }),
    torno([[24, 120], [31, 138], [31, 200], [24, 236], [12, 258], [0, 266]], PAPEL), torno([[0, -262], [19, -262], [9, -230]], GRIS, { sombra: INK, g: 5 }));
  for (let i = 0; i < 4; i++) {
    const a = i * Math.PI / 2 + Math.PI / 4, b = new THREE.Group();
    b.add(torno([[0, -236], [11, -236], [11, -70], [6, -40], [0, -28]], PAPEL, { g: 5 }), torno([[0, -254], [10, -254], [5, -236]], GRIS, { sombra: INK, g: 4 }));
    b.position.set(Math.cos(a) * 36, 0, Math.sin(a) * 36); g.add(b);
  }
  const f = new THREE.Group(); f.add(llama(22, 230, -262)); g.add(f); g.userData.llama = f; esquirlas(g, 6, 9); return registra(g);
}
/** Enciende/apaga y hace parpadear la llama (a 12 cps). */
function fuego(g, T, pot = 1) {
  const f = g.userData.llama; f.visible = pot > 0.01; if (!f.visible) return;
  const k = Math.floor(T * 12);
  f.children.forEach((c, i) => { c.scale.set(pot * (.85 + .3 * h(k * 1.7 + i)), pot * (.75 + .5 * h(k * 2.3 + i * 5)), pot * (.85 + .3 * h(k + i))) });
}
/** Rompe el cohete: p = 0 entero, 1 = pedazos lejos (función pura de p). */
function revienta(g, p, seed = 1, fuerza = 1) {
  g.userData.partes.forEach((c, i) => {
    const a = h(seed + i * 7.3) * 6.283, d = (c.userData.esq ? 260 + 620 * h(seed + i * 3.7) : 120 + 300 * h(seed + i * 1.9)) * fuerza, e = 1 - Math.pow(1 - c01(p), 2.2);
    c.position.set(c.userData.p0.x + Math.cos(a) * d * e, c.userData.p0.y + Math.sin(a) * d * e - (c.userData.esq ? 0 : 60 * p * p), c.userData.p0.z + (h(i) - .5) * 200 * e);
    c.rotation.set(c.userData.r0.x + e * 5 * (h(i * 2.1 + seed) - .5), c.userData.r0.y + e * 4 * (h(i * 5.3) - .5), c.userData.r0.z + e * 7 * (h(i * 9.7 + seed) - .5));
    if (c.userData.esq) c.visible = p > .02;
  });
  if (p > .02) g.userData.llama.visible = false;
}
/** Nube de humo de bolas de tinta: userData.sube(p, ancho, alto) la infla y la reparte (p 0→1+). */
function humareda(n = 9, seed = 3, color = PAPEL) {
  const g = new THREE.Group();
  for (let i = 0; i < n; i++) g.add(pieza(new THREE.IcosahedronGeometry(60 + 70 * h(seed + i * 2.9), 3), color, { sombra: 0x8a94a6, g: 6, brillo: false, puntos: 15 }));
  g.userData.sube = (p, ancho = 420, alto = 160) => g.children.forEach((c, i) => {
    const q = c01(p * 1.5 - h(seed + i) * .5), e = q <= 0 ? 0 : 1 + 2.9 * Math.pow(q - 1, 3) + 1.9 * Math.pow(q - 1, 2);
    c.visible = q > 0; c.scale.setScalar(Math.max(.001, e) * (1 + .25 * Math.max(0, p - 1)));
    c.position.set((i / (n - 1) - .5) * 2 * ancho * (.35 + .65 * c01(p)) + (h(seed + i * 4.1) - .5) * 60, (h(seed + i * 6.3)) * alto * c01(p) + 40 * Math.max(0, p - 1) * h(i), (h(seed + i * 1.3) - .5) * 200);
  });
  return g;
}
const V3 = { THREE, scene, cam, tinta, pieza, torno, cohete5, cohete4, fuego, revienta, humareda, llama, q12, h, c01, E: window.__E, T: CFG.T,
  PL: (c, r) => [c * CFG.PX, r * CFG.PY], pon: (o, x, y, z = 0) => (o.position.set(x, -y, z), o),
  C: { INK, HUESO, PAPEL, ROJO, ROJO2, CIAN, CIAN2, AMA, GRIS } };
const upd = (function (V3) { /*__MUNDO__*/ })(V3);
window.__u3 = (T, C) => {
  if (window.__perdido || ren.getContext().isContextLost()) throw new Error('WebGL perdido');
  upd && upd(T);
  cam.position.set(C.x, -C.y, 4000); cam.zoom = C.z; cam.rotation.set(0, 0, C.r * Math.PI / 180); cam.updateProjectionMatrix();
  ren.render(scene, cam);
};
window.__c3ok();
