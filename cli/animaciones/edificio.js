// Runtime 3D del estilo «Edificio» (lo incrusta edificio.py en cada página; no se carga suelto).
// Un edificio de departamentos de noche en corte (sección arquitectónica a escala real, en metros): 5 × 6 cuartos con el
// frente abierto, casi todos con un dev despierto frente a su monitor; azotea con espectacular, calle con postes de luz y
// la ciudad alrededor. El cuarto del narrador (piso 4, al centro) está modelado a detalle: escritorio, monitor con el chat
// de la IA, teclado, lámpara encendida, reloj de pared, tazas que se acumulan con vapor, libros, planta, cama, cortinas,
// cables y polvo. Materiales PBR con entorno (RoomEnvironment), sombras suaves, bloom sutil, profundidad de campo, grano y
// viñeta. Todo depende del tiempo GLOBAL t y de ESC, así el último cuadro de una página es idéntico al primero de la siguiente.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

const CFG = window.EDI, ESC = CFG.ESC;
await Promise.all(['500 40px "IBM Plex Mono"', '600 40px "IBM Plex Mono"', '600 100px "Inter Tight"', '300 100px "Inter Tight"', ...(ESC.postits ? ['700 80px "Caveat"'] : [])].map(f => document.fonts.load(f)));
await document.fonts.ready;

const W = 1080, H = 1920;
const ren = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
ren.setPixelRatio(location.hash.includes('preview') ? .75 : CFG.PR);
ren.setSize(W, H);
ren.shadowMap.enabled = true;
ren.shadowMap.type = THREE.PCFSoftShadowMap;
ren.toneMapping = THREE.ACESFilmicToneMapping;
ren.toneMappingExposure = 1.2;
document.getElementById('c3').appendChild(ren.domElement);
ren.domElement.addEventListener('webglcontextlost', () => { window.__perdido = true });

const scene = new THREE.Scene();
scene.background = new THREE.Color('#05070b');
scene.fog = new THREE.FogExp2('#070a12', .0042);
const pm = new THREE.PMREMGenerator(ren);
scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture;
scene.environmentIntensity = .12;
const cam = new THREE.PerspectiveCamera(40, W / H, .02, 900);

// ---------- tiempo ----------
const k = (t, a, d) => Math.min(1, Math.max(0, (t - a) / d));
const eo = p => 1 - Math.pow(1 - p, 3);
const eio = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
const h = i => { const x = Math.sin(i * 12.9898 + 4.1) * 43758.5453; return x - Math.floor(x) };
const lerp = (a, b, p) => a + (b - a) * p;
const llaves = (K, t) => {
  let v = Array.isArray(K[0][1]) ? K[0][1].slice() : K[0][1];
  for (const [a, b, d] of K.slice(1)) {
    const p = eio(k(t, a, d || 1.2));
    if (p <= 0) continue;
    v = Array.isArray(v) ? v.map((x, i) => x + (b[i] - x) * p) : v + (b - v) * p;
  }
  return v;
};

// ---------- materiales ----------
const std = (c, r = .85, m = 0, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m, ...o });
const CONC = std('#3b3f47', .93), CORTE = std('#6a6f78', .9), PISO = std('#3a2f27', .62), MADERA = std('#4b3b2f', .55),
  NEG = std('#0d0e11', .42, .25), MET = std('#9aa0a8', .32, .9), TELA = std('#262c38', .97), TELA2 = std('#3a3f4a', .97),
  SIL = std('#06070a', .95), CER = std('#dcd8cf', .3), CAFE = std('#1a0f08', .15), HOJA = std('#21402d', .65),
  MACETA = std('#6b4a37', .8), ASF = std('#101216', .9), ACERA = std('#1d1f24', .86), MARCO = std('#17191d', .55, .3),
  VIDRIO = new THREE.MeshPhysicalMaterial({ color: '#0a0f17', roughness: .06, metalness: .55, clearcoat: 1 }),
  CROMO = std('#c9ced6', .18, 1);
const PINT = [std('#30353e', .95), std('#3b3631', .95), std('#2c3634', .95), std('#3b3337', .95), std('#34373a', .95)];
const lienzo = (w, hh) => { const c = document.createElement('canvas'); c.width = w; c.height = hh; const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; return { c, g: c.getContext('2d'), tex } };
const BX = (w, hh, d) => new THREE.BoxGeometry(w, hh, d);
const RB = (w, hh, d, r = .015) => new RoundedBoxGeometry(w, hh, d, 3, Math.min(r, w / 2.1, hh / 2.1, d / 2.1));
const CY = (r1, r2, hh, s = 20) => new THREE.CylinderGeometry(r1, r2, hh, s);
const CAP = (r, l, s = 10) => new THREE.CapsuleGeometry(r, l, 4, s);
const mk = (g, mt, x, y, z, par, rx = 0, ry = 0, rz = 0) => { const m = new THREE.Mesh(g, mt); m.position.set(x, y, z); m.rotation.set(rx, ry, rz); m.castShadow = m.receiveShadow = true; par.add(m); return m };

// geometría fija: se arma en grupos temporales y se fusiona por material (pocas llamadas de dibujo, mismas sombras)
const CUBO = new Map();
const SUELTAS = !!(ESC.apagadoPisos || ESC.vacios);   // v2: las pantallas de los cuartos no se fusionan, así sí se apagan
const fija = obj => {
  (obj.parent || obj).updateMatrixWorld(true);
  const sueltas = [];
  obj.traverse(m => {
    if (!m.isMesh) return;
    if (m.userData.suelta) { sueltas.push(m); return }
    const g = m.geometry.clone().applyMatrix4(m.matrixWorld);
    for (const a of Object.keys(g.attributes)) if (!['position', 'normal', 'uv'].includes(a)) g.deleteAttribute(a);
    if (!g.index) g.setIndex([...Array(g.attributes.position.count).keys()]);   // RoundedBoxGeometry no trae índice: sin esto se perdían escritorio, teclado y cajonera
    if (!CUBO.has(m.material)) CUBO.set(m.material, []);
    CUBO.get(m.material).push(g);
  });
  for (const m of sueltas) scene.attach(m);
  if (obj.parent) obj.parent.remove(obj);
};
const fusiona = () => {
  for (const [mt, gs] of CUBO) {
    const m = new THREE.Mesh(mergeGeometries(gs), mt);
    m.castShadow = m.receiveShadow = true; scene.add(m);
  }
};

// brillo falso de monitor/lámpara sobre muros, techo y piso (tarjetas aditivas; luces reales solo en el cuarto del narrador)
const GLOW = lienzo(256, 256);
{ const gr = GLOW.g.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.35, 'rgba(255,255,255,.45)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); GLOW.g.fillStyle = gr; GLOW.g.fillRect(0, 0, 256, 256); GLOW.tex.colorSpace = THREE.NoColorSpace }
const tarjeta = (w, hh, color, op, x, y, z, rx = 0, ry = 0) => {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, hh), new THREE.MeshBasicMaterial({ map: GLOW.tex, color, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthWrite: false, fog: false }));
  m.position.set(x, y, z); m.rotation.set(rx, ry, 0); m.renderOrder = 2; scene.add(m); return m;
};

// ---------- edificio ----------
const NC = 5, NF = 6, RW = 3.4, RP = 3.2, RD = 4, Y0 = 4, SL = .25, NARR = 17;
const xc = c => (c - 2) * RW, yf = f => Y0 + f * RP;
const DARK = [1, 8, 13, 20, 24, 29];
const CUARTOS = [];
for (let f = 0; f < NF; f++) for (let c = 0; c < NC; c++) CUARTOS.push({ i: f * NC + c, c, f, x: xc(c), y: yf(f) });
const ANCHO = NC * RW;    // 17
{
  const G = new THREE.Group();
  // losas (la cara frontal es el corte: un filete claro)
  for (let f = 0; f <= NF; f++) {
    const y = yf(f) - SL / 2;
    mk(BX(ANCHO + .4, SL, RD + .25), CONC, 0, y, -(RD + .25) / 2, G);
    mk(BX(ANCHO + .4, SL, .03), CORTE, 0, y, .015, G);
  }
  // muros divisorios
  for (let j = 0; j <= NC; j++) {
    const x = -ANCHO / 2 + j * RW, ext = j === 0 || j === NC, w = ext ? .35 : .2;
    for (let f = 0; f < NF; f++) {
      const hh = RP - SL;
      mk(BX(w, hh, RD), CONC, x + (j === 0 ? -.075 : j === NC ? .075 : 0), yf(f) + hh / 2, -RD / 2, G);
      mk(BX(w, hh, .03), CORTE, x + (j === 0 ? -.075 : j === NC ? .075 : 0), yf(f) + hh / 2, .015, G);
    }
  }
  // planta baja: columnas, vitrina oscura, marquesina
  for (let j = 0; j <= NC; j++) mk(BX(.5, Y0 - SL, .5), CONC, -ANCHO / 2 + j * RW, (Y0 - SL) / 2, -.35, G);
  mk(BX(ANCHO, Y0 - SL, .2), CONC, 0, (Y0 - SL) / 2, -RD, G);
  mk(BX(ANCHO + .4, .18, 1.6), CONC, 0, 3.0, .45, G);
  // azotea: pretil, tinaco, equipos, antena
  const YR = yf(NF);
  mk(BX(ANCHO + .4, .9, .2), CONC, 0, YR + .45, -.1, G); mk(BX(ANCHO + .4, .9, .2), CONC, 0, YR + .45, -RD - .15, G);
  mk(BX(.2, .9, RD + .25), CONC, -ANCHO / 2 - .1, YR + .45, -RD / 2, G); mk(BX(.2, .9, RD + .25), CONC, ANCHO / 2 + .1, YR + .45, -RD / 2, G);
  mk(CY(1.05, 1.05, 1.9, 28), std('#2c2f35', .6, .3), -5.6, YR + 1.75, -2.6, G);
  for (const [x, z] of [[-6.3, -1.9], [-4.9, -1.9], [-6.3, -3.3], [-4.9, -3.3]]) mk(CY(.04, .04, .8, 8), MET, x, YR + .4, z, G);
  for (const x of [4.2, 5.7]) { mk(RB(1.2, .8, .9, .04), std('#5b6068', .5, .5), x, YR + .4, -3.1, G); mk(CY(.32, .32, .04, 24), NEG, x, YR + .82, -3.1, G) }
  mk(CY(.035, .05, 5, 8), MET, 7.4, YR + 2.5, -3.5, G);
  // espectacular sobre la azotea (la cara la pinta un lienzo)
  for (const x of [-3.6, 3.6]) { mk(CY(.12, .12, 2.4, 12), NEG, x, YR + 1.2, -1.9, G); mk(BX(.08, 2.6, .08), NEG, x * .5, YR + 1.3, -1.9, G) }
  mk(BX(9.4, 3.6, .25), NEG, 0, YR + 4.1, -2.0, G);
  mk(BX(9.6, .08, .9), MET, 0, YR + 2.25, -1.55, G);
  for (const x of [-3, 0, 3]) { mk(BX(.05, .05, 1.2), NEG, x, YR + 6.0, -1.4, G); mk(RB(.34, .16, .22, .03), NEG, x, YR + 5.95, -.82, G) }
  // calle
  mk(BX(400, .02, 400), ASF, 0, -.01, 0, G);
  mk(BX(140, .16, 4.2), ACERA, 0, .08, 2.1, G); mk(BX(140, .16, 4), ACERA, 0, .08, 16.6, G);
  mk(BX(140, .14, .18), CORTE, 0, .07, 4.25, G);
  for (let i = 0; i < 26; i++) mk(BX(2.2, .015, .14), std('#8d8a80', .7), -65 + i * 5.2, .012, 9.4, G);
  // banca y botes en la banqueta
  mk(RB(1.6, .06, .45, .02), MADERA, -6, .55, 2.6, G); for (const x of [-6.7, -5.3]) mk(BX(.06, .5, .4), MET, x, .3, 2.6, G);
  fija(G);
}
// faroles: poste, brazo y cabeza encendida + charco de luz en el piso
const FAROL = std('#1a1c20', .5, .6);
for (const x of [-12, -4, 4, 12]) {
  const G = new THREE.Group();
  mk(CY(.07, .1, 6.4, 12), FAROL, x, 3.2, 3.6, G); mk(BX(.08, .08, 1.3), FAROL, x, 6.35, 3.0, G);
  fija(G);
  const cab = new THREE.Mesh(RB(.5, .12, .28, .04), new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffd49a').multiplyScalar(3) }));
  cab.position.set(x, 6.27, 2.45); scene.add(cab);
  tarjeta(9, 9, '#ffb05a', .38, x, .2, 2.6, -Math.PI / 2);
}
const farolLuz = new THREE.PointLight('#ffc27a', 30, 14, 1.6); farolLuz.position.set(-4, 5.9, 2.6); scene.add(farolLuz);
const farolLuz2 = farolLuz.clone(); farolLuz2.position.set(4, 5.9, 2.6); scene.add(farolLuz2);

// ---------- pantallas genéricas (3 variantes de código que corre) ----------
const COL = ['#c792ea', '#c3e88d', '#82aaff', '#5c6773', '#c8d3f5', '#f78c6c'];
const SCR = [0, 1, 2].map(v => { const L = lienzo(256, 160); return { ...L, v, mat: new THREE.MeshBasicMaterial({ map: L.tex, toneMapped: false, fog: false }) } });
const pintaSCR = t => SCR.forEach(({ g, tex, v }) => {
  g.fillStyle = ['#0b1019', '#0c120f', '#110f16'][v]; g.fillRect(0, 0, 256, 160);
  g.fillStyle = '#18202e'; g.fillRect(0, 0, 256, 14); g.fillStyle = '#d97757'; g.fillRect(6, 4, 6, 6);
  const off = t * (5 + v * 2.5);
  for (let j = 0; j < 15; j++) {
    const n = Math.floor(off) + j, y = 22 + j * 9.5 - (off % 1) * 9.5;
    if (y < 16) continue;
    g.fillStyle = COL[Math.floor(h(n * 1.7 + v * 9) * 6)];
    g.fillRect(12 + (Math.floor(h(n * 5.1) * 4)) * 9, y, 18 + h(n * 3.3 + v) * 160, 4);
  }
  tex.needsUpdate = true;
});

// ---------- figuras (sin rostro) ----------
const silla = (par, x, y, z, ry = 0) => {
  const G = new THREE.Group(); G.position.set(x, y, z); G.rotation.y = ry; par.add(G);
  const S = std('#121318', .7, .1);
  mk(RB(.5, .07, .48, .03), S, 0, .48, 0, G); mk(RB(.46, .62, .07, .03), S, 0, .88, .23, G, -.1);
  mk(CY(.025, .025, .3, 10), CROMO, 0, .3, 0, G);
  for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2; mk(BX(.035, .03, .3), S, Math.sin(a) * .15, .08, Math.cos(a) * .15, G, 0, a); mk(new THREE.SphereGeometry(.03, 10, 8), NEG, Math.sin(a) * .29, .03, Math.cos(a) * .29, G) }
  for (const s of [-1, 1]) { mk(BX(.04, .2, .04), S, s * .25, .6, .05, G); mk(RB(.06, .03, .26, .012), S, s * .25, .71, .02, G) }
  return G;
};
// pose: 0 erguido tecleando, 1 encorvado, 2 recargado con brazos abajo, 3 mano en la cabeza
const BRAZOS = {
  t: { u: [.21, .38, -.12, .62], f: [.17, .27, -.4, 1.5] },
  l: { u: [.22, .34, .02, .05], f: [.18, .16, -.12, 1.25] },
  c: { u: [.2, .5, -.2, 2.3], f: [.12, .7, -.24, .25] },
};
const dev = (par, x, y, z, pose, ry = 0) => {
  const G = new THREE.Group(); G.position.set(x, y, z); G.rotation.y = ry; par.add(G);
  const up = new THREE.Group(); up.position.set(0, .52, 0); G.add(up);
  up.rotation.x = [0, -.3, .3, -.1][pose];
  const torso = mk(CAP(.17, .34, 16), SIL, 0, .3, 0, up); torso.scale.set(1.15, 1, .7);
  const hb = mk(CAP(.07, .3, 12), SIL, 0, .52, -.02, up, 0, 0, Math.PI / 2); hb.scale.set(1, 1, .8);
  mk(CAP(.055, .12, 10), SIL, 0, .64, -.04, up);
  const cab = mk(new THREE.SphereGeometry(.105, 24, 18), SIL, 0, .78, -.06, up); cab.scale.set(.92, 1.08, 1);
  if (pose === 1) cab.position.set(0, .73, -.13);
  for (const s of [-1, 1]) {
    mk(CAP(.075, .32), SIL, s * .1, .5, -.2, G, Math.PI / 2);
    mk(CAP(.06, .36), SIL, s * .1, .27, -.4, G);
    mk(RB(.1, .06, .22, .03), SIL, s * .1, .03, -.47, G);
    const b = pose === 2 ? BRAZOS.l : pose === 3 && s > 0 ? BRAZOS.c : BRAZOS.t;
    const ua = mk(CAP(.045, .24), SIL, s * b.u[0], b.u[1], b.u[2], up, b.u[3]);
    const fa = mk(CAP(.038, .25), SIL, s * b.f[0], b.f[1], b.f[2], up, b.f[3]);
    G.userData[s > 0 ? 'der' : 'izq'] = [ua, fa];
  }
  G.userData.up = up; G.userData.cab = cab;
  return G;
};

// ---------- cuartos genéricos ----------
const PANTALLAS = [], TARJETAS = [], MARCOS = [], VAC = [];
const VENTANA = (G, R, wx, pint) => {
  const z = -RD - .125, y0 = R.y, hh = RP - SL, ww = 1.5, s0 = .95, s1 = 2.35, x0 = R.x - 1.6, x1 = R.x + 1.6;
  mk(BX(wx - ww / 2 - x0, hh, .25), pint, (x0 + wx - ww / 2) / 2, y0 + hh / 2, z, G);
  mk(BX(x1 - wx - ww / 2, hh, .25), pint, (x1 + wx + ww / 2) / 2, y0 + hh / 2, z, G);
  mk(BX(ww, s0, .25), pint, wx, y0 + s0 / 2, z, G);
  mk(BX(ww, hh - s1, .25), pint, wx, y0 + (s1 + hh) / 2, z, G);
  mk(BX(ww + .08, .05, .3), MARCO, wx, y0 + s0, z + .03, G); mk(BX(ww + .08, .05, .3), MARCO, wx, y0 + s1, z, G);
  mk(BX(.05, s1 - s0, .2), MARCO, wx - ww / 2, y0 + (s0 + s1) / 2, z, G); mk(BX(.05, s1 - s0, .2), MARCO, wx + ww / 2, y0 + (s0 + s1) / 2, z, G);
  mk(BX(.03, s1 - s0, .12), MARCO, wx, y0 + (s0 + s1) / 2, z, G);
  mk(BX(ww + .2, .04, .22), std('#d6d2c8', .6), wx, y0 + s0 - .02, z + .14, G);   // repisa de la ventana
};
const libros = (G, x, y, z, n, rot, ancho, seed) => {
  let p = 0;
  for (let i = 0; i < n && p < ancho; i++) {
    const w = .025 + h(seed + i) * .03, hh = .17 + h(seed + i + 3) * .09;
    const m = mk(BX(rot ? .17 : w, hh, rot ? w : .17), [std('#38404c', .9), std('#4a3c34', .9), std('#2e3b36', .9), std('#46353d', .9), std('#5b5348', .9)][Math.floor(h(seed + i * 2) * 5)], 0, 0, 0, G);
    if (rot) m.position.set(x, y + hh / 2, z + p); else m.position.set(x + p, y + hh / 2, z);
    p += w + .004;
  }
};
const planta = (G, x, y, z, s, seed) => {
  const pts = [[0, 0], [.13, 0], [.16, .05], [.18, .34], [.2, .36], [0, .36]].map(([a, b]) => new THREE.Vector2(a * s, b * s));
  mk(new THREE.LatheGeometry(pts, 20), MACETA, x, y, z, G);
  for (let i = 0; i < 9; i++) {
    const a = h(seed + i) * 6.3, l = (.35 + h(seed + i + 5) * .35) * s;
    const hj = mk(new THREE.SphereGeometry(.06 * s, 8, 6), HOJA, x + Math.sin(a) * l * .35, y + .36 * s + l * .7, z + Math.cos(a) * l * .35, G, Math.cos(a) * .7, 0, -Math.sin(a) * .7);
    hj.scale.set(1, 4.2, .35);
  }
};
const cama = (G, x, y, z, seed) => {
  mk(RB(.98, .28, 2.0, .03), MADERA, x, y + .14, z, G);
  mk(RB(.92, .16, 1.92, .06), std('#d0ccc3', .9), x, y + .36, z, G);
  const cob = mk(RB(.96, .1, 1.3, .05), [TELA, TELA2, std('#3d3a46', .97)][Math.floor(h(seed) * 3)], x + .02, y + .46, z + .3, G, 0, (h(seed + 1) - .5) * .12);
  cob.scale.y = 1.2;
  mk(RB(.6, .12, .32, .06), std('#e3dfd6', .9), x, y + .5, z - .78, G, -.15);
  mk(RB(.98, .7, .06, .03), MADERA, x, y + .45, z - 1.02, G);
};
const escritorio = (G, x, y, z, w = 1.4, dos = false, idx = 0) => {
  mk(RB(w, .04, .7, .01), MADERA, x, y + .74, z, G);
  for (const [dx, dz] of [[-w / 2 + .05, -.3], [w / 2 - .05, -.3], [-w / 2 + .05, .3], [w / 2 - .05, .3]]) mk(BX(.04, .72, .04), NEG, x + dx, y + .36, z + dz, G);
  // monitor(es)
  const mons = dos ? [[x - .33, .18], [x + .33, -.18]] : [[x, 0]];
  for (const [mx, ry] of mons) {
    const M = new THREE.Group(); M.position.set(mx, y, z - .21); M.rotation.y = ry; G.add(M);
    mk(BX(.06, .26, .04), NEG, 0, .88, 0, M); mk(RB(.24, .015, .18, .006), NEG, 0, .765, .02, M);
    mk(RB(.6, .36, .03, .008), NEG, 0, 1.06, .02, M);
    const s = new THREE.Mesh(new THREE.PlaneGeometry(.56, .32), SCR[(idx + (mx > x ? 1 : 0)) % 3].mat);
    s.position.set(0, 1.06, .036); M.add(s);
    PANTALLAS.push([s, idx]); if (SUELTAS) s.userData.suelta = 1;
  }
  mk(RB(.42, .016, .14, .005), std('#1b1d22', .5), x, y + .768, z + .1, G);
  mk(RB(.06, .025, .1, .012), std('#1b1d22', .45), x + .32, y + .772, z + .1, G);
};
for (const R of CUARTOS) {
  if (R.i === NARR) continue;
  const G = new THREE.Group(), r = j => h(R.i * 13.7 + j), pint = PINT[Math.floor(r(1) * PINT.length)], lit = !DARK.includes(R.i);
  const wx = R.x + (r(2) - .5) * .8;
  VENTANA(G, R, wx, pint);
  mk(BX(RW - .2, .02, RD), PISO, R.x, R.y + .01, -RD / 2, G);
  mk(CY(.16, .2, .08, 16), std('#22252b', .6), R.x, R.y + RP - SL - .04, -2, G);   // lámpara de techo apagada
  const dx = Math.max(R.x - .75, Math.min(R.x + .75, wx + (r(3) - .5) * .6));
  const dos = r(4) > .72;
  if (lit || r(12) > .5) escritorio(G, dx, R.y, -3.55, 1.4, dos, R.i);
  const lado = r(6) > .5 ? 1 : -1;
  if (r(5) > .4) cama(G, R.x + lado * 1.08, R.y, -1.35, R.i);
  if (r(7) > .5) {   // librero contra el muro opuesto a la cama
    const lx = R.x - lado * 1.44;
    mk(BX(.3, 1.8, 1.0), MADERA, lx, R.y + .9, -1.6, G);
    for (let s = 0; s < 4; s++) libros(G, lx, R.y + .1 + s * .44, -2.05, 18, true, .9, R.i * 7 + s);
  }
  if (r(8) > .55) planta(G, R.x + (r(9) > .5 ? 1.3 : -1.3), R.y, -3.6, 1 + r(10) * .5, R.i);
  if (r(11) > .55) mk(BX(.02, .7, .5), std(['#55606e', '#6e5a4c', '#4d6157'][Math.floor(r(13) * 3)], .8), R.x + lado * 1.59, R.y + 1.75, -2.6, G);
  fija(G);
  if (lit) {
    const pose = Math.floor(r(14) * 4);
    const F = new THREE.Group(); silla(F, dx, R.y, -2.72, (r(15) - .5) * .3); dev(F, dx, R.y, -2.69, pose);
    // ESC.vacios = [[t, cuarto]]: ese dev se levanta y se va en t (queda la silla vacía); sus piezas no se fusionan para poder moverlas
    const vac = (ESC.vacios || []).find(v => v[1] === R.i);
    if (vac) { scene.add(F); const [S, D] = F.children; VAC.push({ S, D, t: vac[0], i: R.i, ry: S.rotation.y, z: S.position.z, pose,
      fa: ['der', 'izq'].map(l => [D.userData[l][1], D.userData[l][1].rotation.x]) }) } else fija(F);
    const frio = new THREE.Color().setHSL(.6 + r(16) * .04, .55, .55);
    const op = .3 + r(17) * .25;
    const ts = [tarjeta(3.0, 2.3, frio, op, dx, R.y + 1.2, -3.98), tarjeta(2.6, 2.8, frio, op * .45, dx, R.y + RP - SL - .01, -2.6, Math.PI / 2),
      tarjeta(2.4, 2.8, frio, op * .4, dx, R.y + .03, -2.4, -Math.PI / 2)];
    if (r(18) > .7) {   // lámpara cálida encendida
      const L = new THREE.Group(); mk(CY(.07, .08, .02, 16), NEG, dx - .55, R.y + .77, -3.75, L); mk(CY(.01, .01, .4, 6), NEG, dx - .55, R.y + .97, -3.75, L); fija(L);
      const b = new THREE.Mesh(new THREE.ConeGeometry(.08, .1, 16, 1, true), new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffc58a').multiplyScalar(2), side: THREE.DoubleSide }));
      b.position.set(dx - .5, R.y + 1.18, -3.72); scene.add(b);
      ts.push(tarjeta(1.6, 1.6, '#ffae5e', .5, dx - .5, R.y + 1.0, -3.97), b);
    }
    TARJETAS.push([ts, R.i]);
  }
  // marco ámbar del corte (resalta a los 16 del estudio)
  const fr = new THREE.Group(), MA = new THREE.MeshBasicMaterial({ color: new THREE.Color('#f2b45a').multiplyScalar(2.2), fog: false });
  const a = RW - .32, b = RP - SL - .1;
  for (const [w, hh, x, y] of [[a, .05, 0, b / 2], [a, .05, 0, -b / 2], [.05, b, -a / 2, 0], [.05, b, a / 2, 0]]) { const m = new THREE.Mesh(BX(w, hh, .04), MA); m.position.set(x, y, 0); fr.add(m) }
  fr.position.set(R.x, R.y + (RP - SL) / 2, .05); fr.visible = false; scene.add(fr);
  MARCOS.push([fr, R.i]);
}
// los 16: cuartos encendidos (sin el del narrador), en orden de lectura casual
const DIECISEIS = CUARTOS.filter(R => R.i !== NARR && !DARK.includes(R.i)).sort((p, q) => h(p.i * 7.7) - h(q.i * 7.7)).slice(0, ESC.marcosN || 16).map(R => R.i);

// ---------- cuarto del narrador (a detalle) ----------
const RN = CUARTOS[NARR];
const NR = new THREE.Group(); NR.position.set(RN.x, RN.y, 0); scene.add(NR);   // coordenadas locales: piso en y 0, frente en z 0
const dX = -.35, dZ = -2.63;                                                   // del escritorio de «Madrugada» a este cuarto
{
  const G = new THREE.Group(); NR.add(G);
  const pint = std('#2f343c', .95);
  VENTANA(G, { x: 0, y: 0 }, dX, pint);
  mk(BX(RW - .2, .02, RD), PISO, 0, .01, -RD / 2, G);
  mk(BX(1.6, .006, 1.2), std('#2a2d3a', 1), dX, .023, -2.5, G);   // tapete
  mk(CY(.16, .2, .08, 16), std('#22252b', .6), 0, RP - SL - .04, -2, G);
  // escritorio con cajonera: veta de madera, sin reflejo del entorno y canto visible, para que se lea como mueble en los planos cerrados
  const veta = (() => { const c = document.createElement('canvas'); c.width = 1024; c.height = 512; const g = c.getContext('2d'); g.fillStyle = '#8a6443'; g.fillRect(0, 0, 1024, 512);
    for (let i = 0; i < 260; i++) { const y = h(i * 3.1) * 512, a = .05 + h(i * 7.3) * .16; g.strokeStyle = h(i) > .5 ? `rgba(58,36,20,${a})` : `rgba(176,134,92,${a})`; g.lineWidth = .6 + h(i * 2.2) * 2.4;
      g.beginPath(); g.moveTo(0, y); for (let x = 0; x <= 1024; x += 64) g.lineTo(x, y + Math.sin(x * .008 + i) * (3 + h(i * 5) * 7)); g.stroke() }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t })();
  const lam = o => new THREE.MeshLambertMaterial(o);   // Lambert: scene.environment no le aplica, así no refleja el cielo de la ventana
  const TABLA = lam({ map: veta });
  mk(RB(1.7, .05, .72, .012), TABLA, dX, .74, -3.55, G);
  mk(BX(1.56, .07, .03), lam({ color: '#3a2a1e' }), dX, .68, -3.22, G);   // faldón bajo el canto
  mk(RB(.72, .004, .3, .002), lam({ color: '#23262c' }), dX + .04, .768, -3.35, G);   // tapete del teclado
  for (const [x, z] of [[-.8, -.3], [-.8, .3]]) mk(BX(.045, .72, .045), NEG, dX + x, .36, -3.55 + z, G);
  mk(RB(.42, .7, .66, .01), MADERA, dX + .6, .36, -3.55, G);
  for (let i = 0; i < 3; i++) { mk(RB(.38, .2, .02, .006), std('#56463a', .5), dX + .6, .15 + i * .22, -3.21, G); mk(BX(.12, .015, .02), CROMO, dX + .6, .2 + i * .22, -3.195, G) }
  // monitor
  mk(BX(.07, .3, .05), NEG, dX, .9, -3.79, G); mk(RB(.3, .018, .22, .006), lam({ color: '#2a2c31' }), dX, .772, -3.77, G);
  mk(RB(.7, .43, .035, .01), NEG, dX, 1.08, -3.76, G);
  // teclado (base) + ratón + audífonos + hojas
  mk(RB(.46, .018, .15, .006), lam({ color: '#3a3e46' }), dX, .778, -3.35, G);
  mk(RB(.065, .026, .105, .013), std('#16181c', .45), dX + .34, .773, -3.35, G);
  mk(new THREE.TorusGeometry(.085, .012, 8, 24, Math.PI), std('#1c1e23', .5), dX + .58, .82, -3.72, G, 0, .9, 0);
  for (const s of [-1, 1]) mk(CY(.04, .04, .03, 18), std('#1c1e23', .5), dX + .58 + s * .054, .78, -3.72 + s * .065, G, Math.PI / 2, 0, .9);
  for (let i = 0; i < 3; i++) mk(BX(.21, .002, .29), std('#d9d6ce', .9), dX - .62 + i * .02, .7645 + i * .002, -3.3 - i * .02, G, 0, .2 - i * .15, 0);
  mk(CY(.007, .007, .14, 8), std('#2b4f8a', .5), dX - .5, .772, -3.25, G, 0, 0, Math.PI / 2 + .3);
  // cables: monitor → escritorio → enchufe
  const cable = pts => mk(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(...p))), 40, .006, 6), std('#0a0a0b', .5), 0, 0, 0, G);
  cable([[dX, .95, -3.82], [dX + .05, .8, -3.86], [dX + .12, .74, -3.93], [dX + .2, .4, -3.97], [dX + .28, .05, -3.96], [dX + .7, .03, -3.94]]);
  cable([[dX + .34, .775, -3.4], [dX + .36, .77, -3.6], [dX + .3, .745, -3.9], [dX + .25, .4, -3.96]]);
  // lámpara de escritorio articulada
  mk(CY(.07, .08, .02, 20), NEG, dX - .68, .77, -3.75, G);
  mk(CY(.009, .009, .34, 8), CROMO, dX - .68, .93, -3.75, G, 0, 0, .25);
  mk(CY(.009, .009, .3, 8), CROMO, dX - .66, 1.18, -3.68, G, .6, 0, -.5);
  mk(new THREE.ConeGeometry(.075, .11, 20, 1, true), std('#1d2026', .55, .3, { side: THREE.DoubleSide }), dX - .6, 1.27, -3.6, G, -.6, 0, .4);
  // librero en el muro izquierdo
  mk(BX(.3, 1.9, 1.1), MADERA, -1.44, .95, -1.6, G);
  for (let s = 0; s < 4; s++) { mk(BX(.28, .02, 1.06), std('#3d3027', .6), -1.44, .1 + s * .46, -1.6, G); libros(G, -1.44, .11 + s * .46, -2.1, 20, true, .95, 300 + s) }
  planta(G, -1.4, 1.9, -1.35, .6, 41);
  // cama a la derecha, póster encima
  cama(G, 1.08, 0, -1.25, 5);
  mk(BX(.02, .78, .56), MARCO, 1.59, 1.75, -1.3, G);
  // planta grande en la esquina
  planta(G, 1.25, 0, -3.55, 1.7, 9);
  // repisa con libros sobre el escritorio (a la izquierda de la ventana)
  mk(BX(.42, .025, .22), MADERA, -1.36, 1.55, -3.88, G);
  libros(G, -1.55, 1.565, -3.88, 8, false, .38, 77);
  fija(G);
}
// póster (arte abstracto de líneas)
{
  const P = lienzo(256, 360); const g = P.g; g.fillStyle = '#1d2330'; g.fillRect(0, 0, 256, 360);
  g.strokeStyle = '#a9c8ff'; g.lineWidth = 2; for (let i = 0; i < 24; i++) { g.beginPath(); g.moveTo(20, 40 + i * 12); g.bezierCurveTo(90, 30 + i * 12 + Math.sin(i) * 30, 170, 60 + i * 11, 236, 40 + i * 12); g.stroke() }
  g.fillStyle = '#f2b45a'; g.fillRect(20, 330, 60, 6);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(.5, .72), std('#ffffff', .8, 0, { map: P.tex })); m.position.set(1.578, 1.75, -1.3); m.rotation.y = -Math.PI / 2; NR.add(m);
}
// pantalla del narrador
const PANT = lienzo(1024, 600);
const pantalla = new THREE.Mesh(new THREE.PlaneGeometry(.66, .39), new THREE.MeshBasicMaterial({ map: PANT.tex, toneMapped: false }));
pantalla.position.set(dX, 1.08, -3.741); NR.add(pantalla);
// teclas
const tecla = new THREE.InstancedMesh(RB(.026, .01, .026, .004), std('#131519', .62), 60);
{ const m = new THREE.Matrix4(); let n = 0; for (let r = 0; r < 4; r++) for (let c = 0; c < 15; c++) { m.setPosition(dX - .2 + c * .0286, .785, -3.405 + r * .031); tecla.setMatrixAt(n++, m) } }
tecla.castShadow = tecla.receiveShadow = true; NR.add(tecla);
// foco de la lámpara (encendido)
const foco = new THREE.Mesh(new THREE.SphereGeometry(.026, 12, 10), new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffd09a').multiplyScalar(3) }));
foco.position.set(dX - .58, 1.235, -3.58); NR.add(foco);
// reloj de pared analógico (a la izquierda de la ventana, junto a la lámpara)
const RELP = [-1.36, 2.02, -3.985];
{
  const C = lienzo(256, 256), g = C.g;
  g.fillStyle = '#d9d5cb'; g.beginPath(); g.arc(128, 128, 126, 0, 7); g.fill();
  g.fillStyle = '#1b1c20'; for (let i = 0; i < 60; i++) { g.save(); g.translate(128, 128); g.rotate(i / 60 * Math.PI * 2); g.fillRect(-1.5, -116, i % 5 ? 3 : 6, i % 5 ? 10 : 22); g.restore() }
  g.font = '600 18px "IBM Plex Mono"'; g.textAlign = 'center'; g.fillText('DEBUG', 128, 178);
  mk(CY(.17, .17, .035, 40), std('#16171a', .4, .4), RELP[0], RELP[1], RELP[2] + .018, NR, Math.PI / 2);
  const cara = new THREE.Mesh(new THREE.CircleGeometry(.155, 40), std('#ffffff', .6, 0, { map: C.tex })); cara.position.set(RELP[0], RELP[1], RELP[2] + .037); NR.add(cara);
}
const manecilla = (l, w, mt) => { const P = new THREE.Group(); P.position.set(RELP[0], RELP[1], RELP[2] + .042); const m = new THREE.Mesh(BX(w, l, .004), mt); m.position.y = l * .38; P.add(m); NR.add(P); return P };
const MH = manecilla(.09, .012, std('#121316', .5)), MM = manecilla(.13, .008, std('#121316', .5)), MS = manecilla(.135, .003, std('#c2362b', .5));
const horaEn = t => llaves(ESC.hora, t);   // minutos desde medianoche
// tazas (ESC.tazas en coordenadas del escritorio de «Madrugada»: [t, x, z])
const TAZAS = ESC.tazas.map(([t0, x, z], i) => {
  const g = new THREE.Group();
  const c = new THREE.Mesh(new THREE.LatheGeometry([[0, 0], [.033, 0], [.036, .006], [.039, .09], [.035, .09], [.032, .012], [0, .012]].map(([a, b]) => new THREE.Vector2(a, b)), 24), CER);
  c.castShadow = c.receiveShadow = true;
  const a = new THREE.Mesh(new THREE.TorusGeometry(.024, .007, 8, 16, Math.PI), CER); a.position.set(.04, .048, 0); a.rotation.z = -Math.PI / 2;
  const f = new THREE.Mesh(new THREE.CircleGeometry(.034, 20), CAFE); f.rotation.x = -Math.PI / 2; f.position.y = .072;
  g.add(c, a, f); g.position.set(x + dX, .7625, z + dZ); g.rotation.y = h(i) * 6; NR.add(g);
  return [g, t0];
});
// vapor de la taza más reciente
const VAP = lienzo(64, 64);
{ const gr = VAP.g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,.55)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); VAP.g.fillStyle = gr; VAP.g.fillRect(0, 0, 64, 64) }
const VAPOR = [...Array(16)].map(() => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: VAP.tex, color: '#c9d6ea', transparent: true, depthWrite: false, opacity: .4 })); NR.add(s); return s });
// cortinas (se mecen)
const CORT = [-.6, .6].map(x => {
  const g = new THREE.PlaneGeometry(.34, 1.75, 14, 6), m = new THREE.Mesh(g, std('#2e3546', .95, 0, { side: THREE.DoubleSide }));
  m.position.set(dX + x, 1.6, -3.84); m.castShadow = m.receiveShadow = true; NR.add(m);
  return [m, g, g.attributes.position.array.slice()];
});
mk(CY(.012, .012, 1.7, 8), CROMO, dX, 2.5, -3.86, NR, 0, 0, Math.PI / 2);
// silla y silueta del narrador
silla(NR, dX, 0, dZ - .08);
const yo = dev(NR, dX, 0, dZ - .06, 0);
const P0 = { u: BRAZOS.t.u, f: BRAZOS.t.f }, P2 = { u: BRAZOS.l.u, f: BRAZOS.l.f };
// ---------- narrador con vida (ESC.vivo): brazos articulados que teclean mientras escribe en el chat, se recargan con ESC.recl,
// la cabeza (con capucha, para que se lea el giro) voltea con ESC.mira (radianes; + = hacia su izquierda) y toma la taza
// (ESC.sorbos = [[t, dur]], ESC.sorboTaza = [x, z] en coordenadas de Madrugada). Sin ESC.vivo queda como siempre. ----------
const VIVO = !!ESC.vivo, VIDA = { brazos: [], taza: null }, ON = new THREE.Vector3(RN.x, RN.y, 0);
const tecleando = t => (ESC.chat || []).some(([t0, q, tx]) => q === 'yo' && t >= t0 && t < t0 + tx.length / 20);
if (VIVO) {
  for (const l of ['der', 'izq']) yo.userData[l].forEach(m => { m.visible = false });
  const malla = g => { const m = new THREE.Mesh(g, SIL); m.castShadow = true; scene.add(m); return m };
  for (const s of [-1, 1]) VIDA.brazos.push({ s, a: malla(new THREE.CylinderGeometry(.038, .032, 1, 12)), b: malla(new THREE.CylinderGeometry(.031, .025, 1, 12)),
    codo: malla(new THREE.SphereGeometry(.034, 12, 10)), mano: malla(new THREE.SphereGeometry(.03, 12, 10)) });
  const cab = yo.userData.cab; cab.rotation.order = 'YXZ';
  const cap = new THREE.Mesh(new THREE.SphereGeometry(.125, 22, 14, 0, Math.PI * 2, 0, Math.PI * .6), SIL); cap.position.set(0, .012, .035); cap.rotation.x = -.55; cap.castShadow = true; cab.add(cap);
  if (ESC.sorboTaza) {
    const g = new THREE.Group(), c = new THREE.Mesh(new THREE.LatheGeometry([[0, 0], [.033, 0], [.036, .006], [.039, .09], [.035, .09], [.032, .012], [0, .012]].map(([a, b]) => new THREE.Vector2(a, b)), 24), CER);
    const a = new THREE.Mesh(new THREE.TorusGeometry(.024, .007, 8, 16, Math.PI), CER); a.position.set(.04, .048, 0); a.rotation.z = -Math.PI / 2;
    const f = new THREE.Mesh(new THREE.CircleGeometry(.034, 20), CAFE); f.rotation.x = -Math.PI / 2; f.position.y = .072;
    c.castShadow = true; g.add(c, a, f); g.rotation.y = 2.6; g.position.set(ESC.sorboTaza[0] + dX, .7625, ESC.sorboTaza[1] + dZ); NR.add(g);
    VIDA.taza = g; VIDA.tp = g.position.clone();
  }
}
const _A = new THREE.Vector3(), _B = new THREE.Vector3(), _C = new THREE.Vector3(), _D = new THREE.Vector3(), _E = new THREE.Vector3(), _Q = new THREE.Vector3(), _UP = new THREE.Vector3(0, 1, 0);
const tramo = (m, a, b) => { m.position.copy(a).add(b).multiplyScalar(.5); _D.copy(b).sub(a); m.scale.set(1, _D.length(), 1); m.quaternion.setFromUnitVectors(_UP, _D.normalize()) };
const mezcla = (a, b, p) => a.map((x, i) => x + (b[i] - x) * p);
const vida = t => {
  const rec = llaves(ESC.recl || [[0, 0]], t), mira = llaves(ESC.mira || [[0, 0]], t), tec = tecleando(t), up = yo.userData.up, cab = yo.userData.cab;
  up.rotation.y = mira * .22; cab.rotation.y = mira * .78;
  let sor = 0, fase = 0;
  for (const [t0, d] of ESC.sorbos || []) if (t >= t0 && t < t0 + d) { fase = (t - t0) / d; sor = 1 }
  const beb = sor ? eio(k(fase, .3, .12)) * (1 - eio(k(fase, .58, .1))) : 0;
  cab.rotation.x = -beb * .3;
  yo.updateMatrixWorld(true);
  const boca = cab.localToWorld(_Q.set(0, -.06, -.15)).toArray();
  for (const B of VIDA.brazos) {
    const s = B.s;
    up.localToWorld(_A.set(s * .2, .5, -.03));   // hombro
    let m = [ON.x + dX + s * .085 + (tec ? Math.sin(t * 5.3 + s * 2) * .03 : 0), ON.y + .815 + (tec ? Math.abs(Math.sin(t * 15 + s * 1.7)) * .014 : 0), -3.33 + (tec ? Math.sin(t * 3.1 + s) * .012 : 0)];
    m = mezcla(m, [ON.x + dX + s * .13, ON.y + .64, dZ - .3], eio(Math.min(1, rec * 1.4)));   // regazo
    if (s < 0 && VIDA.taza) {
      const tp = VIDA.tp, ag = [ON.x + tp.x, ON.y + tp.y + .055, tp.z];
      const p1 = eio(k(fase, 0, .16)), p2 = eio(k(fase, .16, .22)), p3 = eio(k(fase, .62, .2)), p4 = eio(k(fase, .84, .16));
      if (sor) { const base = m; m = mezcla(m, ag, p1); m = mezcla(m, boca, p2 * (1 - p3)); m = mezcla(m, base, p4) }
      const sube = sor ? p2 * (1 - p3) : 0;
      VIDA.taza.position.set(tp.x + (boca[0] - ON.x - tp.x) * sube, tp.y + (boca[1] - ON.y - .055 - tp.y) * sube, tp.z + (boca[2] - tp.z) * sube);
      VIDA.taza.rotation.x = -sube * k(fase, .38, .1) * (1 - k(fase, .56, .08)) * .7;
    }
    _B.set(...m);
    // IK de dos huesos, codo hacia abajo y afuera
    const la = .32, lb = .35; _D.copy(_B).sub(_A); let d = _D.length(); if (d > la + lb - .004) { d = la + lb - .004; _B.copy(_A).addScaledVector(_D.normalize(), d) } else _D.normalize();
    const x = (la * la - lb * lb + d * d) / (2 * d), hh = Math.sqrt(Math.max(0, la * la - x * x));
    _E.set(s * .45, -1, .25); _E.addScaledVector(_D, -_E.dot(_D)).normalize();
    _C.copy(_A).addScaledVector(_D, x).addScaledVector(_E, hh);
    tramo(B.a, _A, _C); tramo(B.b, _C, _B); B.codo.position.copy(_C); B.mano.position.copy(_B);
  }
};
// vecinos que se van (ESC.vacios): teclean mientras están; en t se levantan, empujan la silla y desaparecen; el cuarto se apaga 1 s después
const vecinos = t => {
  for (const V of VAC) {
    const u = eio(k(t, V.t, .8)), up = V.D.userData.up;
    V.D.visible = t < V.t + .8;
    up.rotation.x = [0, -.3, .3, -.1][V.pose] + Math.sin(t * .9 + V.i) * .012 + u * .35;
    V.D.position.y = u * .28; V.D.position.z = -2.69 + u * .3;
    for (const [fa, rx] of V.fa) fa.rotation.x = rx + (u ? 0 : Math.sin(t * 13 + V.i + rx * 9) * .05);
    V.S.rotation.y = V.ry + u * .7; V.S.position.z = V.z + u * .32;
  }
};
const vacioEn = i => { const V = VAC.find(v => v.i === i); return V ? V.t + 1 : 1e9 };
// post-its en la pared junto a la ventana (ESC.postits = [[t, texto, x, y, z, giro, color, escala]], coordenadas del cuarto del
// narrador: piso y 0, pared del fondo z −4); ESC.postitsCaen = segundo en que se despegan uno por uno y caen al piso
const POST = (ESC.postits || []).map(([t0, txt, x, y, z, rot, col, esc = 1], pi) => {
  const L = lienzo(320, 320), g = L.g;
  const gr = g.createLinearGradient(0, 0, 0, 320); gr.addColorStop(0, col || '#f2df74'); gr.addColorStop(1, col || '#e9cf5c');
  g.fillStyle = gr; g.fillRect(0, 0, 320, 320); g.fillStyle = 'rgba(0,0,0,.08)'; g.fillRect(0, 0, 320, 34);
  g.fillStyle = '#2a2a2a'; g.textAlign = 'center'; g.textBaseline = 'middle';
  const ls = txt.split('\n'), fs = ls.length > 2 ? 64 : 78;
  ls.forEach((l, i) => { let f = i === 0 && ls.length > 1 ? fs * 1.12 : fs; g.font = `700 ${f}px "Caveat"`; const w = g.measureText(l).width; if (w > 280) { f *= 280 / w; g.font = `700 ${f}px "Caveat"` }
    g.fillText(l, 160, 170 + (i - (ls.length - 1) / 2) * fs * 1.02) });
  const grp = new THREE.Group(); grp.position.set(x, y + .04 * esc, z); grp.rotation.z = rot; grp.scale.setScalar(esc); grp.userData = { x, y: y + .04 * esc, z, rot, pi }; NR.add(grp);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(.08, .08, 1, 6), std('#ffffff', .9, 0, { map: L.tex, side: THREE.DoubleSide })); m.position.y = -.04; m.castShadow = true; grp.add(m);
  return [grp, t0];
});
const muevePostits = t => {
  for (const [grp, t0] of POST) {
    const s = eo(k(t, t0, .4)), u = grp.userData; grp.visible = t >= t0;
    grp.position.set(u.x, u.y, u.z); grp.rotation.set(-(1 - s) * 1.25 + Math.sin(t * 1.7 + t0) * .015, 0, u.rot);
    if (ESC.postitsCaen == null) continue;
    const d = t - ESC.postitsCaen - u.pi * .45, piso = .03;
    if (d <= 0) continue;
    const pel = eio(k(d, 0, .5)), dc = Math.max(0, d - .35), y = Math.max(piso, u.y - 2.2 * dc * dc), ya = y <= piso;
    grp.position.set(u.x + (ya ? Math.sin(u.pi * 2.1) * .12 : Math.sin(dc * 5 + u.pi) * .05 * Math.min(1, dc * 2)), y, u.z + .012 + Math.min(.35, dc * .3));
    grp.rotation.set(ya ? -Math.PI / 2 + .02 : pel * .9 + Math.sin(dc * 7 + u.pi) * .5 * Math.min(1, dc * 2), 0, u.rot + (ya ? u.pi * .7 : dc * (u.pi % 2 ? 1.3 : -1.1)));
  }
};
// relámpagos secos sobre la ciudad (ESC.rayos = [t, …])
const rayoEn = t => { let f = 0; for (const t0 of ESC.rayos || []) { const d = t - t0; if (d < 0 || d > .9) continue; f = Math.max(f, d < .06 ? 1 : d < .13 ? .12 : d < .22 ? .8 : .8 * Math.exp(-(d - .22) * 7)) } return f };
// polvo del cuarto
const NP = 700, pg = new THREE.BufferGeometry(), pp = new Float32Array(NP * 3);
pg.setAttribute('position', new THREE.BufferAttribute(pp, 3));
const polvo = new THREE.Points(pg, new THREE.PointsMaterial({ color: '#c9dcff', size: .0026, transparent: true, opacity: .5, depthWrite: false, blending: THREE.AdditiveBlending }));
NR.add(polvo);
const muevePolvo = t => {
  for (let i = 0; i < NP; i++) {
    pp[i * 3] = dX + (h(i) - .5) * 2.4 + Math.sin(t * .23 + i) * .04;
    pp[i * 3 + 1] = ((((h(i + 5) * 2.2 + t * (.004 + h(i) * .01)) % 2.2) + 2.2) % 2.2) + .4;
    pp[i * 3 + 2] = -3.7 + h(i + 2) * 2.6 + Math.cos(t * .17 + i * 1.7) * .04;
  }
  pg.attributes.position.needsUpdate = true;
};

// ---------- ciudad alrededor ----------
const VT = lienzo(256, 512);
{
  const g = VT.g; g.fillStyle = '#000'; g.fillRect(0, 0, 256, 512);
  for (let r = 0; r < 32; r++) for (let c = 0; c < 8; c++) {
    const v = h(r * 31 + c * 7);
    if (v < .5) continue;
    g.fillStyle = v > .93 ? '#9fbff0' : v > .7 ? '#e9c27e' : '#6f5a3c';
    g.fillRect(8 + c * 31, 6 + r * 16, 18, 9);
  }
}
const CIUDAD = [];
{
  const S = [];
  for (let gx = -12; gx <= 12; gx++) for (let gz = -9; gz <= 6; gz++) {
    const x = gx * 13 + (h(gx * 9 + gz) - .5) * 4, z = gz * 13 - 20 + (h(gx + gz * 5) - .5) * 4;
    if (z > -13 && Math.abs(x) < 17) continue;          // el edificio y su calle
    if (z > -2 && z < 22) continue;                     // la calle de enfrente queda libre
    if (Math.hypot(x, z) > 165) continue;
    const w = 7 + h(gx * 3 + gz) * 6, d = 7 + h(gx + gz * 3) * 6, hh = 8 + Math.pow(h(gx * 5 + gz * 11), 1.6) * 42;
    S.push([x, z, w, d, hh]);
  }
  for (const cls of [0, 1, 2]) {
    const sel = S.filter(s => (s[4] < 18 ? 0 : s[4] < 32 ? 1 : 2) === cls);
    const tex = VT.tex.clone(); tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(1, [1, 2, 3][cls]); tex.needsUpdate = true;
    const mt = std('#14171e', .88, .1, { emissive: '#ffffff', emissiveMap: tex, emissiveIntensity: 1.2 });
    const im = new THREE.InstancedMesh(BX(1, 1, 1), mt, sel.length), m = new THREE.Matrix4();
    sel.forEach(([x, z, w, d, hh], i) => { m.compose(new THREE.Vector3(x, hh / 2, z), new THREE.Quaternion(), new THREE.Vector3(w, hh, d)); im.setMatrixAt(i, m) });
    im.receiveShadow = true; scene.add(im); CIUDAD.push(mt);
  }
  // luces rojas de aviso en los más altos
  const altos = S.filter(s => s[4] > 30);
  const RO = new THREE.MeshBasicMaterial({ color: new THREE.Color('#ff3b2f').multiplyScalar(3) });
  const im = new THREE.InstancedMesh(new THREE.SphereGeometry(.25, 8, 6), RO, altos.length), m = new THREE.Matrix4();
  altos.forEach(([x, z, w, d, hh], i) => { m.setPosition(x, hh + .4, z); im.setMatrixAt(i, m) });
  scene.add(im); CIUDAD.avisos = RO;
}

// ---------- cielo ----------
const cielo = new THREE.Mesh(new THREE.SphereGeometry(500, 32, 16), new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { uA: { value: 0 }, uF: { value: 0 } },
  vertexShader: 'varying vec3 vP;void main(){vP=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: `uniform float uA,uF;varying vec3 vP;void main(){float y=max(vP.y,0.);
    vec3 top=mix(vec3(.006,.009,.022),vec3(.08,.13,.26),uA),hor=mix(vec3(.025,.032,.06),vec3(.75,.42,.26),uA);
    vec3 c=mix(hor,top,pow(y,.45))+uF*vec3(.55,.6,.78)*(.35+.65*pow(y,.3));gl_FragColor=vec4(c,1.);}`,
}));
cielo.renderOrder = -1; scene.add(cielo);
const NE = 600, eg = new THREE.BufferGeometry(), ep = new Float32Array(NE * 3);
for (let i = 0; i < NE; i++) { const a = h(i) * 6.283, e = .12 + h(i + 99) * 1.3, r = 480; ep[i * 3] = Math.cos(a) * Math.cos(e) * r; ep[i * 3 + 1] = Math.sin(e) * r; ep[i * 3 + 2] = Math.sin(a) * Math.cos(e) * r }
eg.setAttribute('position', new THREE.BufferAttribute(ep, 3));
const estrellas = new THREE.Points(eg, new THREE.PointsMaterial({ color: '#dfe7ff', size: 1.6, sizeAttenuation: false, transparent: true, fog: false, depthWrite: false }));
scene.add(estrellas);
const luna = new THREE.Mesh(new THREE.CircleGeometry(9, 40), new THREE.MeshBasicMaterial({ color: new THREE.Color('#e8eefc').multiplyScalar(1.6), fog: false, transparent: true }));
luna.position.set(-170, 230, -360); luna.lookAt(0, 0, 0); scene.add(luna);

// ---------- espectacular de la azotea: la promesa ----------
const ESP = lienzo(1024, 400);
{
  const g = ESP.g, gr = g.createLinearGradient(0, 0, 0, 400); gr.addColorStop(0, '#162238'); gr.addColorStop(1, '#0b111d');
  g.fillStyle = gr; g.fillRect(0, 0, 1024, 400);
  g.fillStyle = '#f2b45a'; g.font = '600 34px "IBM Plex Mono"'; g.fillText('C O N   I A', 70, 105);
  g.fillStyle = '#eef1f6'; g.font = '600 118px "Inter Tight"'; g.fillText('Más tiempo', 64, 232);
  g.fillText('libre.', 64, 346);
  g.strokeStyle = 'rgba(169,200,255,.5)'; g.lineWidth = 3; g.beginPath(); g.arc(860, 230, 92, 0, 7); g.stroke();
  g.beginPath(); g.moveTo(860, 230); g.lineTo(860, 160); g.moveTo(860, 230); g.lineTo(905, 252); g.stroke();
}
// ESC.espTxt = [[t, etiqueta, línea 1, línea 2, cuerpo de la línea 1 (opcional)]]: el espectacular cambia de anuncio en t (parpadea al cambiar)
let _espI = -1;
const pintaESP = i => {
  const [, tag, l1, l2, px] = ESC.espTxt[i], g = ESP.g, gr = g.createLinearGradient(0, 0, 0, 400);
  gr.addColorStop(0, '#162238'); gr.addColorStop(1, '#0b111d'); g.fillStyle = gr; g.fillRect(0, 0, 1024, 400);
  g.fillStyle = '#f2b45a'; g.font = '600 34px "IBM Plex Mono"'; g.textBaseline = 'alphabetic'; g.fillText(tag, 70, 105);
  const linea = (txt, s, y) => { g.font = `600 ${s}px "Inter Tight"`; const w = g.measureText(txt).width; if (w > 890) g.font = `600 ${s * 890 / w}px "Inter Tight"`; g.fillText(txt, 64, y) };
  g.fillStyle = '#eef1f6';
  if (px) { linea(l1, px, 128 + px * .78); if (l2) { g.fillStyle = '#a9c8ff'; linea(l2, 44, 372) } }
  else { linea(l1, 118, 232); if (l2) linea(l2, 118, 346) }
  ESP.tex.needsUpdate = true;
};
const espMat = std('#111318', .6, 0, { emissive: '#ffffff', emissiveMap: ESP.tex, emissiveIntensity: 1.1, map: ESP.tex });
const espect = new THREE.Mesh(new THREE.PlaneGeometry(9.1, 3.4), espMat); espect.position.set(0, yf(NF) + 4.1, -1.86); scene.add(espect);
const espFocos = [-3, 0, 3].map(x => { const m = new THREE.Mesh(new THREE.CircleGeometry(.07, 12), new THREE.MeshBasicMaterial({ color: new THREE.Color('#fff1d6').multiplyScalar(4) })); m.position.set(x, yf(NF) + 5.86, -.7); m.rotation.x = Math.PI / 2 + .5; scene.add(m); return m });

fusiona();

// ---------- luces ----------
const hemi = new THREE.HemisphereLight('#3b4a6e', '#0b0c10', .5); scene.add(hemi);
const clave = new THREE.DirectionalLight('#8ea4d6', .7);
clave.position.set(-24, 40, 32); clave.target.position.set(0, 12, -2);
clave.castShadow = true; clave.shadow.mapSize.set(2048, 2048); clave.shadow.bias = -.0004; clave.shadow.normalBias = .03;
Object.assign(clave.shadow.camera, { left: -24, right: 24, top: 24, bottom: -24, near: 1, far: 140 });
scene.add(clave, clave.target);
const NW = (x, y, z) => new THREE.Vector3(RN.x + x, RN.y + y, z);
const monLuz = new THREE.SpotLight('#a9c8ff', 9, 6, 1.2, 1, 1.4);
monLuz.position.copy(NW(dX, 1.08, -3.68)); monLuz.target.position.copy(NW(dX, 1.0, 0));
monLuz.castShadow = true; monLuz.shadow.mapSize.set(1024, 1024); monLuz.shadow.bias = -.0004; monLuz.shadow.radius = 6;
scene.add(monLuz, monLuz.target);
const monRelleno = new THREE.PointLight('#8fb4ff', 1.4, 2.4, 1.6); monRelleno.position.copy(NW(dX, 1.0, -3.3)); scene.add(monRelleno);
const lampLuz = new THREE.PointLight('#ffb36b', 1.3, 2.6, 1.7); lampLuz.position.copy(NW(dX - .58, 1.2, -3.55)); scene.add(lampLuz);
const contra = new THREE.PointLight('#5a72a8', .8, 3.2, 1.5); contra.position.copy(NW(.4, 2.2, -1.4)); scene.add(contra);
// brillo del cuarto del narrador visto desde afuera
const NGLOW = [tarjeta(3.0, 2.3, '#7fa3e8', .42, RN.x + dX, RN.y + 1.2, -3.975), tarjeta(2.6, 2.8, '#7fa3e8', .2, RN.x + dX, RN.y + RP - SL - .01, -2.6, Math.PI / 2)];
const LGLOW = tarjeta(1.7, 1.7, '#ffae5e', .5, RN.x + dX - .58, RN.y + 1.05, -3.97);

// ---------- pantalla del narrador: chat con la IA que no para de generar ----------
const CODIGO = ESC.codigo;
const CC = { k: '#c792ea', s: '#c3e88d', f: '#82aaff', c: '#5c6773', p: '#c8d3f5' };
const colorea = l => /^\s*\/\//.test(l) ? CC.c : /^\s*(export|import|const|function|return|if|for|await|async|type|interface|describe|it)\b/.test(l) ? CC.k : /['"`]/.test(l) ? CC.s : /\(/.test(l) ? CC.f : CC.p;
const lineasEn = t => {
  const L = [];
  ESC.chat.forEach(([t0, quien, txt], i) => {
    if (t < t0) return;
    const fin = i + 1 < ESC.chat.length ? ESC.chat[i + 1][0] : 1e9;
    if (quien === 'yo') {
      const n = Math.min(txt.length, Math.floor((t - t0) * 20));
      L.push({ t: '› ' + txt.slice(0, n) + (n < txt.length && (t * 2 % 1) < .5 ? '▍' : ''), c: '#ffffff', b: 1 });
      L.push({ t: '', c: '#000' });
    } else if (ESC.chatIA && txt) {   // ESC.chatIA: la IA contesta con su texto (tecleado), sin código
      const n = Math.min(txt.length, Math.floor((t - t0) * 26));
      L.push({ t: '◆ ' + txt.slice(0, n), c: '#f0c9a8', b: 1 });
      L.push({ t: '', c: '#000' });
    } else {
      const n = Math.floor((Math.min(t, fin) - t0) * (ESC.vel || 9));
      for (let j = 0; j < n; j++) { const l = CODIGO[(i * 17 + j) % CODIGO.length]; L.push({ t: l, c: colorea(l) }) }
      if (t < fin) L.push({ t: '▍', c: '#a9c8ff' });
      L.push({ t: '', c: '#000' });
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
  const CF = ESC.chatPx || 20, alto = ESC.chatPx ? Math.round(CF * 1.25) : 25;   // ESC.chatPx: cuerpo del chat para planos cerrados
  const L = lineasEn(t), vis = Math.floor((600 - 64) / alto), ini = Math.max(0, L.length - vis);
  L.slice(ini).forEach((l, i) => { g.fillStyle = l.c; g.font = l.b ? `600 ${CF + 1}px "IBM Plex Mono"` : `500 ${CF}px "IBM Plex Mono"`; g.fillText(l.t, 24, 66 + i * alto) });
  PANT.tex.needsUpdate = true;
};

// ---------- posproceso: bloom sutil + profundidad de campo + grano y viñeta ----------
const comp = new EffectComposer(ren);
comp.setPixelRatio(ren.getPixelRatio()); comp.setSize(W, H);
comp.addPass(new RenderPass(scene, cam));
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .5, .55, .9);
comp.addPass(bloom);
const bokeh = new BokehPass(scene, cam, { focus: 1.5, aperture: .006, maxblur: .012 });
comp.addPass(bokeh);
comp.addPass(new OutputPass());
const grano = new ShaderPass({
  uniforms: { tDiffuse: { value: null }, uT: { value: 0 }, uG: { value: .065 } },
  vertexShader: 'varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: `uniform sampler2D tDiffuse;uniform float uT,uG;varying vec2 vUv;
    float r(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+uT*7.13)*43758.5453);}
    void main(){vec4 c=texture2D(tDiffuse,vUv);vec2 q=vUv-.5;q.x*=.62;float v=smoothstep(.78,.2,length(q));
    c.rgb*=mix(.42,1.,v);c.rgb+=(r(vUv*vec2(1080.,1920.))-.5)*uG;gl_FragColor=c;}`,
});
comp.addPass(grano);

// ---------- cámara: ESC.cam = [[t, [px,py,pz], [tx,ty,tz], fov, foco, apertura, dur], …] (metros, mundo) ----------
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

// ESC.apagadoPisos: los cuartos se apagan piso por piso (de arriba abajo) en vez de al azar
const apagaCuarto = i => ESC.apagadoPisos ? ESC.apagado[0] + ((NF - 1 - Math.floor(i / NC)) + h(i * 3.3) * .7) / NF * (ESC.apagado[1] - ESC.apagado[0])
  : ESC.apagado[0] + h(i * 3.3) * (ESC.apagado[1] - ESC.apagado[0]);
window.__u3 = t => {
  if (window.__perdido || ren.getContext().isContextLost()) throw new Error('contexto WebGL perdido');
  const on = t < ESC.apaga;
  const parp = t >= ESC.apaga - .18 && t < ESC.apaga && ((t - ESC.apaga + .18) * 22 % 2) < 1;
  // ESC.lampOn = segundo en que se prende la lámpara del narrador (parpadea al prender); sin la clave está prendida desde el inicio
  const lOn = ESC.lampOn == null ? 1 : t < ESC.lampOn ? 0 : (t - ESC.lampOn < .28 && ((t - ESC.lampOn) * 18 % 2) > 1.1) ? 0 : 1;
  const luz = on && !parp ? 1 : 0, lamp = t < ESC.apaga + .9 ? lOn : 0;
  const am = llaves(ESC.amanecer, t);
  // narrador
  pintaPantalla(t, luz > 0);
  monLuz.intensity = 9 * luz; monRelleno.intensity = 1.4 * luz; NGLOW.forEach(m => { m.visible = !!luz });
  lampLuz.intensity = 1.3 * lamp; foco.visible = !!lamp; LGLOW.visible = !!lamp;
  const m = horaEn(t);
  MH.rotation.z = -(m / 720) * Math.PI * 2; MM.rotation.z = -(m / 60) * Math.PI * 2; MS.rotation.z = -(Math.floor(t) % 60) / 60 * Math.PI * 2;
  let ult = null;
  for (const [g, t0] of TAZAS) { const s = eo(k(t, t0, .35)); g.visible = s > 0; g.scale.set(1, Math.max(.001, s), 1); if (s > 0 && (!ult || t0 >= ult[1])) ult = [g, t0] }
  VAPOR.forEach((s, i) => {
    const ok = ult && t - ult[1] > .4;
    s.visible = !!ok; if (!ok) return;
    const ph = ((((t * .32 + h(i)) % 1) + 1) % 1);
    s.position.set(ult[0].position.x + Math.sin(t * 1.3 + i * 2) * .02 * (1 + ph * 3), .84 + ph * .38, ult[0].position.z + Math.cos(t * 1.1 + i) * .015 * (1 + ph * 2));
    const sc = .03 + ph * .09; s.scale.set(sc, sc, 1); s.material.opacity = .32 * Math.sin(ph * Math.PI);
  });
  CORT.forEach(([mm, g, base], j) => {
    const a = g.attributes.position.array;
    for (let i = 0; i < a.length; i += 3) { const caida = (.875 - base[i + 1]) / 1.75; a[i + 2] = base[i + 2] + Math.sin(t * .8 + base[i] * 9 + j * 2) * .018 * caida + Math.sin(base[i] * 22) * .012 }
    g.attributes.position.needsUpdate = true; g.computeVertexNormals();
  });
  const cans = llaves(ESC.cabeza, t), recl = llaves(ESC.recl, t);
  const up = yo.userData.up; up.rotation.x = -.14 * cans + .3 * recl;
  yo.userData.cab.position.set(0, .78 - cans * .07, -.06 - cans * .05);
  for (const [lado, s] of [['der', 1], ['izq', -1]]) {
    const [ua, fa] = yo.userData[lado];
    ua.position.set(s * lerp(P0.u[0], P2.u[0], recl), lerp(P0.u[1], P2.u[1], recl), lerp(P0.u[2], P2.u[2], recl)); ua.rotation.x = lerp(P0.u[3], P2.u[3], recl);
    fa.position.set(s * lerp(P0.f[0], P2.f[0], recl), lerp(P0.f[1], P2.f[1], recl), lerp(P0.f[2], P2.f[2], recl)); fa.rotation.x = lerp(P0.f[3], P2.f[3], recl);
  }
  yo.rotation.x = Math.sin(t * .9) * .006;
  if (VIVO) vida(t);
  if (VAC.length) vecinos(t);
  if (POST.length) muevePostits(t);
  muevePolvo(t); polvo.material.opacity = .2 + .35 * luz;
  // edificio: pantallas y brillos se apagan uno por uno al final; marcos de los 16
  pintaSCR(t);
  for (const [s, i] of PANTALLAS) s.visible = !DARK.includes(i) && t < apagaCuarto(i) && t < vacioEn(i);
  for (const [ts, i] of TARJETAS) { const v = t < apagaCuarto(i) && t < vacioEn(i); ts.forEach(x => { x.visible = v }) }
  const [m0, mr, m1, m2, m3] = ESC.marcos;
  for (const [fr, i] of MARCOS) { const j = DIECISEIS.indexOf(i); fr.visible = j >= 0 && ((t >= m0 + j * mr && t < m1) || (t >= m2 && t < m3)) }
  // ciudad, cielo, amanecer
  const ci = llaves(ESC.ciudad, t);
  CIUDAD.forEach(mt => { mt.emissiveIntensity = 1.2 * ci });
  CIUDAD.avisos.color.setRGB(3 * ((t % 1.6) < .5 ? 1 : .15), .35 * ((t % 1.6) < .5 ? 1 : .15), .25 * ((t % 1.6) < .5 ? 1 : .15));
  cielo.material.uniforms.uA.value = am; estrellas.material.opacity = .85 * (1 - am); luna.material.opacity = 1 - am * .7;
  clave.intensity = .7 + am * 1.2; clave.color.setRGB(.55 + am * .4, .64 + am * .2, .84 - am * .2);
  scene.fog.color.setRGB(.027 + am * .2, .039 + am * .13, .07 + am * .1);
  espMat.emissiveIntensity = 1.1 * (t < ESC.espect ? 1 : 0); espFocos.forEach(f => { f.visible = t < ESC.espect });
  if (ESC.espTxt) {
    let i = 0; ESC.espTxt.forEach(([t0], j) => { if (t >= t0) i = j });
    if (i !== _espI) { _espI = i; pintaESP(i) }
    const dc = t - ESC.espTxt[i][0], dp = ESC.espect - t;   // parpadea al cambiar de anuncio y antes de apagarse
    if ((i > 0 && dc < .3 && (dc * 20 % 2) < 1) || (dp > 0 && dp < .35 && (dp * 18 % 2) < 1)) espMat.emissiveIntensity = .15;
  }
  if (ESC.rayos) {
    const ry = rayoEn(t);
    cielo.material.uniforms.uF.value = ry; clave.intensity += ry * 5; hemi.intensity = .5 + ry * 2.2;
    scene.fog.color.r += ry * .05; scene.fog.color.g += ry * .055; scene.fog.color.b += ry * .07;
  }
  // cámara (en mano, muy leve: proporcional a la distancia)
  const c = camEn(t), dist = Math.hypot(c[0] - c[3], c[1] - c[4], c[2] - c[5]), amp = .004 + dist * .0012;
  cam.position.set(c[0] + Math.sin(t * .37) * amp, c[1] + Math.cos(t * .29) * amp, c[2]); cam.fov = c[6]; cam.updateProjectionMatrix(); cam.lookAt(c[3], c[4], c[5]);
  bokeh.uniforms.focus.value = c[7]; bokeh.uniforms.aperture.value = c[8];
  grano.uniforms.uT.value = Math.floor(t * 30) / 30;
  comp.render();
};
window.__u3(CFG.S0);
window.__c3ok();
