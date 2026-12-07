// Runtime 3D del estilo «Lluvia» (lo incrusta lluvia.py en cada página; no se carga suelto).
// Estudio de programador de noche frente a un ventanal con lluvia: el vidrio es un shader (gotas fijas y regueros que
// escurren, refracción invertida de la ciudad, vaho donde se escribe con el dedo) y además refleja el cuarto (Reflector).
// La luz de la ciudad entra por la ventana con la sombra de la lluvia proyectada (SpotLight.map) sobre la pared y el
// escritorio; el monitor ultrawide (RectAreaLight fría) y la lámpara de arquitecto (cálida) son las luces prácticas.
// Materiales PBR con envMap, sombras suaves, profundidad de campo (BokehPass), bloom sutil, grano y viñeta.
// Todo depende del tiempo GLOBAL t (segundos del video final) y de la configuración ESC del episodio, así el último
// cuadro de una página es idéntico al primero de la siguiente.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { Reflector } from 'three/addons/objects/Reflector.js';
import { RectAreaLightUniformsLib } from 'three/addons/lights/RectAreaLightUniformsLib.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const CFG = window.LLU, ESC = CFG.ESC;
await Promise.all(['500 40px "IBM Plex Mono"', '600 40px "IBM Plex Mono"', '600 60px "Caveat"', '700 60px "Caveat"'].map(f => document.fonts.load(f)));
await document.fonts.ready;

const W = 1080, H = 1920;
const ren = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
ren.setPixelRatio(location.hash.includes('preview') ? .75 : CFG.PR);
ren.setSize(W, H);
ren.shadowMap.enabled = true;
ren.shadowMap.type = THREE.PCFSoftShadowMap;
ren.toneMapping = THREE.ACESFilmicToneMapping;
ren.toneMappingExposure = 1.1;
document.getElementById('c3').appendChild(ren.domElement);
ren.domElement.addEventListener('webglcontextlost', () => { window.__perdido = true });
RectAreaLightUniformsLib.init();

const scene = new THREE.Scene();
scene.background = new THREE.Color('#05070b');
scene.fog = new THREE.FogExp2('#06080c', .045);
const _pm = new THREE.PMREMGenerator(ren);
scene.environment = _pm.fromScene(new RoomEnvironment(), .04).texture;
scene.environmentIntensity = .16;
const cam = new THREE.PerspectiveCamera(40, W / H, .02, 40);

// ---------- tiempo ----------
const k = (t, a, d) => Math.min(1, Math.max(0, (t - a) / d));
const eo = p => 1 - Math.pow(1 - p, 3);
const eio = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
const h = i => { const x = Math.sin(i * 12.9898 + 4.1) * 43758.5453; return x - Math.floor(x) };
const llaves = (K, t) => {
  let v = Array.isArray(K[0][1]) ? K[0][1].slice() : K[0][1];
  for (const [a, b, d] of K.slice(1)) {
    const p = eio(k(t, a, d || 1.2));
    if (p <= 0) continue;
    v = Array.isArray(v) ? v.map((x, i) => x + (b[i] - x) * p) : v + (b - v) * p;
  }
  return v;
};

// ---------- utilidades de modelado ----------
const std = (c, r = .8, m = 0, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m, ...o });
const add = (geo, mt, x, y, z, par = scene) => { const m = new THREE.Mesh(geo, mt); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; par.add(m); return m };
const box = (w, hh, d, mt, x, y, z, par) => add(new THREE.BoxGeometry(w, hh, d), mt, x, y, z, par);
const rbox = (w, hh, d, r, mt, x, y, z, par) => add(new RoundedBoxGeometry(w, hh, d, 3, r), mt, x, y, z, par);
const cyl = (rt, rb, hh, mt, x, y, z, seg = 28, par) => add(new THREE.CylinderGeometry(rt, rb, hh, seg), mt, x, y, z, par);
// cilindro entre dos puntos (brazos, patas)
const barra = (a, b, r, mt, par = scene) => {
  const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), L = A.distanceTo(B);
  const m = add(new THREE.CylinderGeometry(r, r, L, 16), mt, 0, 0, 0, par);
  m.position.copy(A).add(B).multiplyScalar(.5);
  m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.clone().sub(A).normalize());
  return m;
};
const tubo = (pts, r, mt) => { const c = new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(...p))); return add(new THREE.TubeGeometry(c, 64, r, 8), mt, 0, 0, 0) };
const lienzo = (w, hh) => { const c = document.createElement('canvas'); c.width = w; c.height = hh; const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; return { c, g: c.getContext('2d'), tex } };
const vetas = (w, hh, base, veta, n, seed = 0) => {
  const L = lienzo(w, hh), g = L.g; g.fillStyle = base; g.fillRect(0, 0, w, hh);
  for (let i = 0; i < n; i++) {
    g.strokeStyle = veta; g.globalAlpha = .06 + h(i + seed) * .2; g.lineWidth = .8 + h(i + 3 + seed) * 2.6; g.beginPath();
    let y = h(i + 7 + seed) * hh; g.moveTo(0, y);
    for (let x = 0; x <= w; x += 16) { y += Math.sin(x * .012 + i) * 1.2 + (h(i * 31 + x + seed) - .5) * 1.6; g.lineTo(x, y) }
    g.stroke();
  }
  g.globalAlpha = 1; L.tex.wrapS = L.tex.wrapT = THREE.RepeatWrapping; return L.tex;
};

// ---------- cuarto ----------
// piso de duela
const DUELA = lienzo(1024, 1024);
{ const g = DUELA.g; for (let r = 0; r < 8; r++) { let x = -h(r) * 300; while (x < 1024) { const w = 260 + h(r * 9 + x) * 260, v = h(r * 13 + x * .7);
  g.fillStyle = `rgb(${46 + v * 18},${36 + v * 12},${28 + v * 9})`; g.fillRect(x, r * 128, w, 128);
  for (let i = 0; i < 9; i++) { g.strokeStyle = 'rgba(20,12,6,.25)'; g.lineWidth = 1 + h(i + x) * 2; g.beginPath(); const yy = r * 128 + 10 + h(i * 7 + x) * 108; g.moveTo(x, yy); g.bezierCurveTo(x + w * .3, yy + 6, x + w * .6, yy - 6, x + w, yy + 3); g.stroke() }
  g.fillStyle = 'rgba(0,0,0,.55)'; g.fillRect(x, r * 128, 3, 128); x += w } g.fillStyle = 'rgba(0,0,0,.6)'; g.fillRect(0, r * 128, 1024, 3) } }
DUELA.tex.wrapS = DUELA.tex.wrapT = THREE.RepeatWrapping; DUELA.tex.repeat.set(3, 3);
const PISO = std('#ffffff', .48, 0, { map: DUELA.tex, envMapIntensity: .8 });
add(new THREE.PlaneGeometry(9, 9).rotateX(-Math.PI / 2), PISO, .5, 0, .8);
const MURO = std('#2a2e35', .93), TECHO = std('#1c1f24', .95);
// muro de la ventana (hueco x -1.3…2.3, y .35…2.7) y muros laterales
box(4.6, .35, .12, MURO, .5, .175, -1.66); box(4.6, .2, .12, MURO, .5, 2.8, -1.66);
box(.5, 2.9, .12, MURO, -1.55, 1.45, -1.66); box(.5, 2.9, .12, MURO, 2.55, 1.45, -1.66);
box(.12, 2.9, 5.4, MURO, -1.8, 1.45, 1); box(.12, 2.9, 5.4, MURO, 2.8, 1.45, 1);
box(4.6, .06, 5.4, TECHO, .5, 2.9, 1);
// zoclo
box(.03, .1, 5.4, std('#16181c', .6), -1.73, .05, 1);
// marco metálico de la ventana, repisa de madera
const MET = std('#15171b', .42, .7), ALU = std('#c9ccd2', .32, .95), NEG = std('#0d0e11', .5, .3);
for (const x of [-1.3, -.1, 1.1, 2.3]) box(.05, 2.4, .09, MET, x, 1.525, -1.6);
for (const y of [.35, 2.25, 2.7]) box(3.65, .05, .09, MET, .5, y, -1.6);
const NOGAL = std('#ffffff', .55, 0, { map: vetas(1024, 256, '#4a3426', '#22150c', 70) });
rbox(3.75, .035, .24, .01, NOGAL, .5, .36, -1.5);

// ---------- ciudad (lienzo que se pinta cada cuadro: luces, letreros, autos, amanecer) ----------
const CW = 1440, CH = 940;
const CIU = lienzo(CW, CH); CIU.tex.generateMipmaps = true; CIU.tex.minFilter = THREE.LinearMipmapLinearFilter;
const EDIF = [];   // [capa, x, w, alto, color]
const VENT = [];   // ventanas encendidas
const capa = (n, y0, y1, wmin, wmax, color, vw, vh, dens, sx = 0) => {
  let x = -20 + h(n) * 30;
  while (x < CW + 20) {
    const w = wmin + h(x * .37 + n) * (wmax - wmin), top = y0 + h(x * .13 + n * 7) * (y1 - y0);
    EDIF.push({ n, x, w, top, color });
    for (let y = top + vh; y < CH - 80; y += vh * 2.1) for (let xx = x + vw; xx < x + w - vw * 1.5; xx += vw * 1.9)
      if (h(xx * 1.7 + y * 3.1 + n) < dens) VENT.push({ x: xx, y, w: vw, h: vh, c: h(xx + y) > .78 ? [190, 214, 255] : [255, 196, 120], v: .45 + h(xx * y) * .55, off: .15 + h(xx + y * 7 + n) * .85, t: 18 + h(xx * 5 + y) * 150 });
    x += w + sx + h(x + n * 3) * 8;
  }
};
capa(0, 430, 560, 30, 70, '#1b2130', 3, 4, .32, 2);
capa(1, 330, 540, 50, 120, '#11151e', 5, 7, .26, 6);
capa(2, 120, 330, 140, 260, '#090b10', 8, 11, .22, 120);
const LETREROS = [
  { txt: 'HOTEL', x: 210, y: 300, vert: 1, c: '#ff4a3d', s: 42 },
  { txt: 'FARMACIA', x: 840, y: 470, c: '#4dffb0', s: 30 },
  { txt: 'LAVANDERÍA', x: 1160, y: 380, c: '#6fd8ff', s: 26 },
  { txt: 'ABIERTO', x: 520, y: 560, c: '#ffb347', s: 24 },
];
const BASE = document.createElement('canvas'); BASE.width = CW; BASE.height = CH;
{ const g = BASE.getContext('2d');
  for (const e of EDIF) {
    g.fillStyle = e.color; g.fillRect(e.x, e.top, e.w, CH - e.top);
    if (e.n === 2) { g.fillStyle = '#07080c'; g.fillRect(e.x + e.w * .2, e.top - 18, e.w * .25, 18); g.fillRect(e.x + e.w * .62, e.top - 40, 4, 40) }   // tinacos y antenas
    if (e.n === 1 && h(e.x) > .6) { g.fillRect(e.x + e.w * .5, e.top - 24, 3, 24) }
  }
}
const pintaCiudad = (t, am, lluvia, rayo = 0) => {
  const g = CIU.g;
  // cielo bajo y nublado, iluminado de naranja por la ciudad
  const gr = g.createLinearGradient(0, 0, 0, CH);
  gr.addColorStop(0, `rgb(${14 + 70 * am},${15 + 76 * am},${24 + 84 * am})`);
  gr.addColorStop(.42, `rgb(${40 + 70 * am},${30 + 74 * am},${38 + 72 * am})`);
  gr.addColorStop(.62, `rgb(${70 + 60 * am},${46 + 70 * am},${40 + 70 * am})`);
  gr.addColorStop(1, `rgb(${40 + 60 * am},${28 + 60 * am},${26 + 60 * am})`);
  g.fillStyle = gr; g.fillRect(0, 0, CW, CH);
  // nubes que avanzan
  for (let i = 0; i < 14; i++) { const x = ((h(i) * CW + t * (6 + h(i + 1) * 6)) % (CW + 400)) - 200, y = 40 + h(i + 2) * 240;
    const rg = g.createRadialGradient(x, y, 0, x, y, 180 + h(i + 3) * 160); rg.addColorStop(0, `rgba(${110 + 80 * am},${80 + 90 * am},${70 + 100 * am},.22)`); rg.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = rg; g.fillRect(x - 400, y - 400, 800, 800) }
  g.drawImage(BASE, 0, 0);
  // ventanas que se van apagando
  for (const v of VENT) { if (am > v.off || t > v.t) continue; g.fillStyle = `rgba(${v.c[0]},${v.c[1]},${v.c[2]},${v.v})`; g.fillRect(v.x, v.y, v.w, v.h) }
  // letreros de neón (se apagan con el amanecer)
  const neon = 1 - k(am, .35, .25);
  if (neon > 0) for (const [i, L] of LETREROS.entries()) {
    const fl = (h(Math.floor(t * 9) + i * 17) > .965) ? .25 : 1;
    g.save(); g.globalAlpha = neon * fl; g.fillStyle = L.c; g.shadowColor = L.c; g.shadowBlur = 26; g.font = `600 ${L.s}px "IBM Plex Mono"`; g.textBaseline = 'top';
    if (L.vert) [...L.txt].forEach((ch, j) => g.fillText(ch, L.x, L.y + j * L.s * 1.05)); else g.fillText(L.txt, L.x, L.y);
    g.restore();
  }
  // luces rojas de aviso en las azoteas
  g.fillStyle = '#ff2a20';
  for (const [j, e] of EDIF.filter(e => e.n === 2).entries()) if (((t + j * .37) % 1.6) < .5) { g.save(); g.shadowColor = '#ff2a20'; g.shadowBlur = 16; g.beginPath(); g.arc(e.x + e.w * .62 + 2, e.top - 42, 4, 0, 7); g.fill(); g.restore() }
  // calle: resplandor y faros (bokeh) que pasan
  const st = g.createLinearGradient(0, CH - 160, 0, CH); st.addColorStop(0, 'rgba(255,150,70,0)'); st.addColorStop(1, `rgba(255,150,70,${.35 - .2 * am})`);
  g.fillStyle = st; g.fillRect(0, CH - 160, CW, 160);
  for (let i = 0; i < 26; i++) { const dir = i % 2 ? 1 : -1, sp = 70 + h(i) * 90, x = (((h(i + 4) * CW + dir * t * sp) % (CW + 200)) + CW + 200) % (CW + 200) - 100;
    const y = CH - 40 - (i % 2) * 34 - h(i + 9) * 10, r = 7 + h(i + 6) * 7, c = dir > 0 ? '255,240,215' : '255,60,50';
    const rg = g.createRadialGradient(x, y, 0, x, y, r * 2.4); rg.addColorStop(0, `rgba(${c},.95)`); rg.addColorStop(.4, `rgba(${c},.45)`); rg.addColorStop(1, `rgba(${c},0)`);
    g.fillStyle = rg; g.fillRect(x - r * 3, y - r * 3, r * 6, r * 6) }
  // neblina gris del amanecer
  if (am > 0) { g.fillStyle = `rgba(130,140,155,${am * .32})`; g.fillRect(0, 0, CW, CH) }
  if (rayo > 0) { g.fillStyle = `rgba(215,225,255,${rayo * .5})`; g.fillRect(0, 0, CW, CH * .7) }
  // lluvia que cae afuera (trazos finos)
  g.strokeStyle = `rgba(200,210,230,${.16 * lluvia})`; g.lineWidth = 1.2; g.beginPath();
  const fr = Math.floor(t * 30);
  for (let i = 0; i < 240 * lluvia; i++) { const x = h(i + fr * 3.1) * CW, y = h(i * 7 + fr) * CH; g.moveTo(x, y); g.lineTo(x - 6, y + 34) }
  g.stroke();
  CIU.tex.needsUpdate = true;
};

// ---------- vaho: lo escrito con el dedo (blanco = vidrio limpio) ----------
const VW = 2880, VH = 1880;
const VAHO = lienzo(VW, VH); VAHO.tex.colorSpace = THREE.NoColorSpace;
const aVidrio = (x, y) => [(x + 1.3) / 3.6 * VW, (1 - (y - .35) / 2.35) * VH];   // metros del vidrio → lienzo
let _vahoClave = '';
const pintaVaho = t => {
  const vis = (ESC.vaho || []).map(([t0, d]) => t < t0 ? 0 : Math.min(1, (t - t0) / d));
  const got = ESC.gotea ? (ESC.vaho || []).map(([t0, d]) => Math.max(0, Math.min(9, t - t0 - d))) : [];
  const clave = vis.map(v => v.toFixed(3)).join(',') + got.map(v => v.toFixed(2)).join(',');
  if (clave === _vahoClave) return; _vahoClave = clave;
  const g = VAHO.g; g.fillStyle = '#000'; g.fillRect(0, 0, VW, VH);
  (ESC.vaho || []).forEach(([t0, d, txt, x, y, s], i) => {
    const p = vis[i]; if (p <= 0) return;
    const [cx, cy] = aVidrio(x, y), px = s / 2.35 * VH;
    g.save(); g.font = `600 ${px}px "Caveat"`; g.textBaseline = 'alphabetic';
    const lineas = txt.split('\n'), anchos = lineas.map(l => g.measureText(l).width), total = anchos.reduce((a, b) => a + b, 0);
    let resto = p * total;
    lineas.forEach((l, j) => {
      const w = anchos[j], vis = Math.max(0, Math.min(w, resto)); resto -= w;
      if (vis <= 0) return;
      g.save(); g.beginPath(); g.rect(cx - 10, cy + j * px * 1.05 - px, vis + 14 + (ESC.gotea && vis >= w ? px * .3 : 0), px * 1.4); g.clip();
      g.fillStyle = '#fff'; g.strokeStyle = '#fff'; g.lineWidth = px * .03; g.lineJoin = 'round'; g.shadowColor = '#fff'; g.shadowBlur = px * .03;
      g.fillText(l, cx, cy + j * px * 1.05); g.strokeText(l, cx, cy + j * px * 1.05); g.restore();
      // el agua condensada escurre desde las letras (ESC.gotea)
      if (got[i] > 0) for (let q = 0; q < 5; q++) { const ret = h(i * 9 + j * 5 + q) * 2.2, dt = got[i] - ret; if (dt <= 0) continue;
        const gx = cx + (.08 + h(q * 3.3 + j + i) * .84) * w, gy = cy + j * px * 1.05 - px * (.05 + h(q + j * 7) * .3), L = Math.min(px * (.9 + h(q * 7 + i) * 2.2), dt * px * .55);
        g.strokeStyle = '#fff'; g.lineCap = 'round'; g.lineWidth = px * .03; g.beginPath(); g.moveTo(gx, gy);
        for (let y2 = 0; y2 <= L; y2 += px * .08) g.lineTo(gx + Math.sin(y2 / px * 7 + q) * px * .012, gy + y2); g.stroke();
        g.fillStyle = '#fff'; g.beginPath(); g.ellipse(gx + Math.sin(L / px * 7 + q) * px * .012, gy + L, px * .028, px * .04, 0, 0, 7); g.fill() }
    });
    g.restore();
  });
  VAHO.tex.needsUpdate = true;
};

// ---------- vidrio: lluvia + refracción + vaho + reflejo del cuarto ----------
const VIDRIO = {
  name: 'VidrioLluvia',
  uniforms: { color: { value: null }, tDiffuse: { value: null }, textureMatrix: { value: null }, tCity: { value: null }, tVaho: { value: null },
    uT: { value: 0 }, uRain: { value: 1 }, uFog: { value: 0 }, uRefl: { value: .38 }, uGain: { value: 1.25 } },
  vertexShader: `uniform mat4 textureMatrix;varying vec4 vR;varying vec2 vUv;varying vec3 vW;
    void main(){vUv=uv;vR=textureMatrix*vec4(position,1.);vW=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
  fragmentShader: `uniform vec3 color;uniform sampler2D tDiffuse,tCity,tVaho;uniform float uT,uRain,uFog,uRefl,uGain;varying vec4 vR;varying vec2 vUv;varying vec3 vW;
    float hs(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
    // gotas quietas: (normal xy en el disco de la gota, máscara). esc = celdas por alto del vidrio
    vec3 fijas(vec2 uv,float esc,float dens){
      vec2 p=uv*vec2(esc*1.532,esc),id=floor(p),f=fract(p)-.5;
      float r=hs(id),r2=hs(id+7.1),r3=hs(id+3.7);
      vec2 c=vec2(r-.5,r2-.5)*.28;float rad=.1+.22*r3;
      float vive=step(r3*.9+.08,dens);
      float ci=fract(uT*.05*(.4+r)+r2);vive*=smoothstep(0.,.04,ci)*smoothstep(1.,.9,ci);
      vec2 d=(f-c)/vec2(1.,1.15);float l=length(d);
      float m=smoothstep(rad,rad*.82,l)*vive;
      return vec3(d/rad*m,m);
    }
    // gotas que escurren con su reguero: (normal xy, máscara, reguero)
    vec4 escurre(vec2 uv,float cols,float dens){
      float px=uv.x*cols*1.532,id=floor(px),fx=fract(px)-.5;
      float r=hs(vec2(id,1.3)),r2=hs(vec2(id,8.7)),r3=hs(vec2(id,4.1));
      float on=step(r3,dens*.8);
      float vel=.035+.07*r;
      float y0=1.2-fract(uT*vel+r2)*1.5;
      float wob=sin(uv.y*31.+r*6.)*.1+sin(uv.y*11.+r2*4.)*.08;
      float x=fx-wob-(r-.5)*.25;
      float dy=(uv.y-y0)*cols;
      vec2 d=vec2(x,dy*.8);float l=length(d),rad=.15+.07*r2;
      float cab=smoothstep(rad,rad*.8,l)*on;
      float ras=smoothstep(.07,.015,abs(x))*step(0.,dy)*smoothstep(7.,0.,dy)*on;
      float gy=fract(uv.y*cols*1.6+r*3.)-.5;vec2 gd=vec2(x,gy*.55);float gl=length(gd);
      float got=smoothstep(.07,.05,gl)*ras*step(.45,hs(vec2(id,floor(uv.y*cols*1.6+r*3.))));
      vec2 n=d/rad*cab+gd/.07*got;
      return vec4(n,max(cab,got),ras);
    }
    void main(){
      vec2 uv=vUv;
      vec3 a=fijas(uv,110.,uRain),b=fijas(uv+.37,190.,uRain*.92);
      vec4 c=escurre(uv,40.,uRain),e=escurre(uv+vec2(.13,0.),70.,uRain*.85);
      // la ciudad está lejos (plano a 60 m detrás del vidrio): se muestrea por la dirección de la mirada (paralaje real)
      vec3 dir=normalize(vW-cameraPosition);float tt=(-61.6-vW.z)/min(dir.z,-1e-3);vec3 hit=vW+dir*tt;
      vec2 uc=vec2((hit.x+59.5)/120.,(hit.y+28.)/78.);
      // cada gota es una lente: muestra invertida y reducida una zona más grande alrededor
      vec2 n=a.xy+b.xy+c.xy+e.xy;
      float gota=clamp(a.z+b.z+c.z+e.z,0.,1.),ras=clamp(c.w+e.w*.7,0.,1.);
      float esc=texture2D(tVaho,uv).r;
      // donde pasó el dedo no quedan gotas quietas
      gota*=1.-esc*.85;n*=1.-esc*.85;
      float nie=uFog*(1.-esc)*(1.-ras*.85)*(1.-gota);
      float lod=mix(3.8,2.4,max(gota,ras*.5));lod=mix(lod,1.6,esc*uFog);lod=mix(lod,5.4,nie);
      vec3 col=texture2D(tCity,uc-n*vec2(.07,.1),lod).rgb*uGain;
      col=mix(col,col*.3+vec3(.165,.175,.195),nie*.93);
      // borde oscuro (fresnel) y punto de brillo arriba de cada gota
      float ln=length(n);
      col*=(1.+gota*.35)*(1.-gota*.32*smoothstep(.6,1.,ln));
      col+=gota*smoothstep(.45,.0,length(n-vec2(-.3,.45)))*.22*uGain;
      vec3 rf=texture2DProj(tDiffuse,vR).rgb;
      col+=rf*uRefl*(1.-gota*.6)*(1.-nie*.5);
      gl_FragColor=vec4(col,1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }`,
};
const vidrio = new Reflector(new THREE.PlaneGeometry(3.6, 2.35), { textureWidth: 760, textureHeight: 496, clipBias: .003, shader: VIDRIO, multisample: 4 });
vidrio.position.set(.5, 1.525, -1.6); scene.add(vidrio);
vidrio.material.uniforms.tCity.value = CIU.tex; vidrio.material.uniforms.tVaho.value = VAHO.tex;
{ const obr = vidrio.onBeforeRender; vidrio.onBeforeRender = function (r, s, c) { if (s.overrideMaterial) return; obr.call(this, r, s, c) } }

// ---------- librero en el muro izquierdo ----------
const ESTANTE = std('#ffffff', .6, 0, { map: vetas(512, 128, '#2e241d', '#120b06', 40, 5) });
for (const y of [.9, 1.3, 1.7, 2.1]) rbox(.26, .025, 1.2, .005, ESTANTE, -1.6, y, -.55);
{ const cols = ['#3b2f2a', '#2c3a3a', '#463a2c', '#2b2f3d', '#3a2a30', '#51473a', '#22272e'];
  for (const [j, y] of [.9, 1.3, 1.7].entries()) { let z = -1.1; while (z < -.02) { const w = .025 + h(z * 9 + j) * .03, hh = .2 + h(z * 5 + j) * .12;
    if (h(z * 3 + j * 11) > .88) { z += .08; continue }
    box(.18, hh, w, std(cols[Math.floor(h(z * 7 + j) * cols.length)], .85), -1.6, y + .0125 + hh / 2, z + w / 2); z += w + .003 } } }

// ---------- escritorio ----------
const MESA = std('#ffffff', .5, 0, { map: vetas(1024, 512, '#5a3f2c', '#2a170b', 120, 2), envMapIntensity: .9 });
rbox(1.8, .04, .78, .012, MESA, .2, .72, -1.04);
const PATA = std('#1a1c20', .35, .8);
for (const x of [-.62, 1.02]) { box(.05, .7, .05, PATA, x, .35, -.72); box(.05, .7, .05, PATA, x, .35, -1.36); box(.05, .04, .66, PATA, x, .06, -1.04) }
box(1.6, .04, .03, PATA, .2, .66, -1.38);
const SUP = .74;   // superficie
// tapete
rbox(.62, .004, .3, .02, std('#1b1d22', .95), .26, SUP + .002, -.79);

// monitor ultrawide curvo
const MON = new THREE.Group(); MON.position.set(.2, 1.1, -1.2); scene.add(MON);
const RC = 1.3, ARC = .84 / RC;
const curva = (r, hh, arc, mt, side) => { const g = new THREE.CylinderGeometry(r, r, hh, 64, 1, true, Math.PI - arc / 2, arc); g.translate(0, 0, RC); const m = new THREE.Mesh(g, mt); m.material.side = side; m.castShadow = m.receiveShadow = true; MON.add(m); return m };
const PANT = lienzo(1680, 700);
PANT.tex.wrapS = THREE.RepeatWrapping; PANT.tex.repeat.x = -1; PANT.tex.offset.x = 1;
const pantMat = new THREE.MeshBasicMaterial({ map: PANT.tex, toneMapped: false });
const pantalla = curva(RC, .35, ARC, pantMat, THREE.BackSide); pantalla.castShadow = false;
curva(RC + .003, .366, ARC + .016, std('#060709', .4, .2), THREE.BackSide);
curva(RC + .03, .372, ARC + .018, std('#1b1d21', .38, .6), THREE.FrontSide);
rbox(.06, .2, .03, .01, ALU, 0, -.13, -.06, MON);
rbox(.28, .012, .2, .006, std('#6f7278', .55, .8), .2, SUP + .006, -1.2);
barra([.2, SUP + .01, -1.24], [.2, 1.0, -1.27], .018, ALU);
const monLuz = new THREE.RectAreaLight('#a9c8ff', 2.6, .82, .33); monLuz.position.set(.2, 1.1, -1.17); monLuz.lookAt(.2, 1.06, 0); scene.add(monLuz);
const monPunto = new THREE.PointLight('#8fb4ff', 1.6, 2.4, 1.8); monPunto.position.set(.2, 1.18, -.9); scene.add(monPunto);

// teclado mecánico: carcasa de aluminio, teclas redondeadas instanciadas que se hunden al teclear
const KX = .16, KZ = -.78;
rbox(.36, .022, .13, .006, std('#30333a', .35, .85), KX, SUP + .011, KZ);
const KEYS = [];
for (let r = 0; r < 5; r++) for (let c = 0; c < 15; c++) { if (r === 4 && c > 3 && c < 11) continue; KEYS.push([KX - .133 + c * .019, KZ - .044 + r * .021, (r === 0 && c === 0) || (r === 2 && c === 14) || (r === 4 && c === 14)]) }
const KG = new RoundedBoxGeometry(.0165, .011, .0165, 2, .003);
const tecA = new THREE.InstancedMesh(KG, std('#25282e', .5, .1), KEYS.length), tecB = new THREE.InstancedMesh(KG, std('#c7c3b8', .45), KEYS.length);
tecA.castShadow = tecB.castShadow = tecA.receiveShadow = tecB.receiveShadow = true; scene.add(tecA, tecB);
const espacio = rbox(.13, .011, .0165, .003, std('#25282e', .5, .1), KX, SUP + .028, KZ + .04);
const _m4 = new THREE.Matrix4(), _cero = new THREE.Matrix4().makeScale(0, 0, 0);
const tecleando = t => (ESC.chat || []).some(([t0, q, tx]) => q === 'yo' && t >= t0 && t < t0 + tx.length / 20);
const pintaTeclas = t => {
  const on = tecleando(t), f = Math.floor(t * 16), pulsa = on && (t * 16 % 1) < .55 ? Math.floor(h(f) * KEYS.length) : -1, pulsa2 = on && h(f + .5) > .6 ? Math.floor(h(f + 3) * KEYS.length) : -1;
  KEYS.forEach(([x, z, cl], i) => { const y = SUP + .028 - ((i === pulsa || i === pulsa2) ? .004 : 0); _m4.makeTranslation(x, y, z); tecA.setMatrixAt(i, cl ? _cero : _m4); tecB.setMatrixAt(i, cl ? _m4 : _cero) });
  tecA.instanceMatrix.needsUpdate = tecB.instanceMatrix.needsUpdate = true;
  espacio.position.y = SUP + .028 - (on && h(f + 9) > .82 && (t * 16 % 1) < .5 ? .004 : 0);
};
// ratón
{ const m = add(new THREE.SphereGeometry(1, 32, 20), std('#202227', .38, .2), .5, SUP + .012, -.78); m.scale.set(.03, .016, .052) }
// cables
const CABLE = std('#0b0c0e', .55);
tubo([[KX, SUP + .01, KZ - .065], [KX + .02, SUP + .006, -.95], [.12, SUP + .006, -1.12], [.2, SUP + .02, -1.27], [.2, .9, -1.32]], .0035, CABLE);
tubo([[.2, .98, -1.29], [.24, .8, -1.36], [.4, .74, -1.4], [.6, .5, -1.42], [.7, .1, -1.45], [.9, .02, -1.4]], .004, CABLE);
tubo([[.5, SUP + .01, -.83], [.48, SUP + .005, -.98], [.3, SUP + .005, -1.13], [.22, SUP + .02, -1.25]], .0025, CABLE);

// lámpara de arquitecto (luz cálida)
const LB = [-.6, SUP, -1.24];
cyl(.07, .075, .02, NEG, LB[0], SUP + .01, LB[2]);
const J1 = [-.6, SUP + .03, -1.24], J2 = [-.58, 1.16, -1.33], J3 = [-.4, 1.2, -1.08];
barra(J1, J2, .007, NEG); barra([J1[0] + .02, J1[1], J1[2]], [J2[0] + .02, J2[1], J2[2]], .004, NEG);
barra(J2, J3, .007, NEG); barra([J2[0], J2[1] - .02, J2[2]], [J3[0], J3[1] - .02, J3[2]], .004, NEG);
for (const j of [J1, J2]) add(new THREE.SphereGeometry(.014, 16, 12), NEG, ...j);
const cabezaL = new THREE.Group(); cabezaL.position.set(...J3); scene.add(cabezaL);
{ const c = add(new THREE.ConeGeometry(.065, .1, 32, 1, true), std('#15161a', .45, .5, { side: THREE.DoubleSide }), 0, -.03, 0, cabezaL); c.rotation.x = .5 }
const foco = add(new THREE.SphereGeometry(.022, 16, 12), new THREE.MeshStandardMaterial({ color: '#ffd9a8', emissive: '#ffb76b', emissiveIntensity: 2.6 }), 0, -.06, .025, cabezaL); foco.castShadow = false;
const lampLuz = new THREE.SpotLight('#ffb46b', 2.4, 3, .85, .75, 1.6);
lampLuz.position.set(J3[0], J3[1] - .06, J3[2] + .03); lampLuz.target.position.set(-.3, SUP, -.86);
lampLuz.castShadow = true; lampLuz.shadow.mapSize.set(1024, 1024); lampLuz.shadow.bias = -.0005; lampLuz.shadow.radius = 5;
scene.add(lampLuz, lampLuz.target);

// reloj digital de escritorio (rojo)
const RG = new THREE.Group(); RG.position.set(.8, SUP, -1.1); RG.rotation.y = -.35; scene.add(RG);
rbox(.2, .085, .07, .012, std('#121316', .35, .3), 0, .0425, 0, RG);
const RELOJ = lienzo(256, 100);
add(new THREE.PlaneGeometry(.18, .07), new THREE.MeshBasicMaterial({ map: RELOJ.tex, toneMapped: false }), 0, .0425, .0355, RG).castShadow = false;
const relojLuz = new THREE.PointLight('#ff3b2f', .06, .5, 2); relojLuz.position.set(0, .05, .08); RG.add(relojLuz);
const hora = t => llaves(ESC.hora, t);
const pintaReloj = (t, dos) => {
  const { g } = RELOJ; g.fillStyle = '#050505'; g.fillRect(0, 0, 256, 100);
  const m = Math.floor(hora(t)), hh = Math.floor(m / 60) % 24, mm = m % 60;
  g.font = '600 78px "IBM Plex Mono"'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillStyle = '#2a0806'; g.fillText('88:88', 128, 54);
  g.fillStyle = '#ff3b2f'; g.shadowColor = '#ff3b2f'; g.shadowBlur = 14;
  g.fillText(`${String(hh).padStart(2, '0')}${dos ? ':' : ' '}${String(mm).padStart(2, '0')}`, 128, 54); g.shadowBlur = 0;
  RELOJ.tex.needsUpdate = true;
};

// audífonos sobre la mesa
{ const A = new THREE.Group(); A.position.set(.95, SUP, -.86); A.rotation.set(0, .5, 0); scene.add(A);
  const CU = std('#17181b', .5, .3), PAD = std('#0d0d0f', .95);
  const banda = add(new THREE.TorusGeometry(.085, .009, 10, 40, Math.PI), std('#202226', .4, .6), 0, .012, 0, A); banda.rotation.x = -Math.PI / 2 + .25;
  for (const s of [-1, 1]) { const c = add(new THREE.CylinderGeometry(.045, .045, .03, 32), CU, s * .085, .02, .01, A); c.rotation.z = Math.PI / 2;
    const p = add(new THREE.TorusGeometry(.036, .012, 12, 32), PAD, s * .068, .02, .01, A); p.rotation.y = Math.PI / 2 } }
// libros apilados
{ let y = SUP; [['#3a2f2a', .05], ['#2b3340', .035], ['#4a3b2a', .04]].forEach(([c, hh], i) => { rbox(.24 - i * .02, hh, .17 - i * .01, .004, std(c, .8), 1.0 + i * .008, y + hh / 2, -1.3, undefined).rotation.y = (h(i) - .5) * .3; y += hh }) }

// tazas de cerámica (torno) que se acumulan: ESC.tazas = [[t, x, z]]
const perfil = [[0, 0], [.03, 0], [.034, .004], [.036, .02], [.04, .085], [.041, .095], [.037, .095], [.033, .02], [0, .008]].map(([x, y]) => new THREE.Vector2(x, y));
const TAZA_G = new THREE.LatheGeometry(perfil, 40);
const CER = new THREE.MeshPhysicalMaterial({ color: '#dcd8cf', roughness: .32, clearcoat: .6, clearcoatRoughness: .2 }), CAFE = std('#1a0d06', .15);
const TAZAS = ESC.tazas.map(([t0, x, z], i) => {
  const g = new THREE.Group(); g.position.set(x, SUP, z); g.rotation.y = h(i) * 6; scene.add(g);
  add(TAZA_G, CER, 0, 0, 0, g);
  const a = add(new THREE.TorusGeometry(.024, .0065, 10, 20, Math.PI * 1.2), CER, .042, .05, 0, g); a.rotation.z = -Math.PI / 2 - .3;
  const f = add(new THREE.CircleGeometry(.034, 24), CAFE, 0, .07 - (i % 3) * .015, 0, g); f.rotation.x = -Math.PI / 2;
  return [g, t0];
});
// vapor de la taza más reciente
const VAPOR = new THREE.ShaderMaterial({
  uniforms: { uT: { value: 0 }, uA: { value: 1 } }, transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending,
  vertexShader: 'varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: `uniform float uT,uA;varying vec2 vUv;
    float hs(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
    float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+1.),f.x),f.y);}
    void main(){vec2 p=vUv;float x=p.x-.5+sin(p.y*6.-uT*1.3)*.12*p.y;
      float w=n(vec2(x*5.,p.y*3.-uT*.9))*n(vec2(x*9.+3.,p.y*5.-uT*1.4));
      float a=smoothstep(.22,.0,abs(x))*smoothstep(0.,.15,p.y)*smoothstep(1.,.45,p.y)*w*1.4*uA;
      gl_FragColor=vec4(vec3(.85,.9,1.),a*.55);}`,
});
const vapor = new THREE.Group(); scene.add(vapor);
for (let i = 0; i < 3; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(.1, .26), VAPOR); m.position.y = .13; m.rotation.y = i * Math.PI / 3; vapor.add(m) }

// planta (sansevieria) en el piso
{ const P = new THREE.Group(); P.position.set(1.6, 0, -1.25); scene.add(P);
  add(new THREE.LatheGeometry([[0, 0], [.1, 0], [.13, .3], [.135, .32], [.125, .32], [0, .3]].map(([x, y]) => new THREE.Vector2(x, y)), 32), std('#2a2c30', .55, .1), 0, 0, 0, P);
  const HOJA = std('#2f4a35', .55, 0, { side: THREE.DoubleSide });
  for (let i = 0; i < 11; i++) { const L = .45 + h(i) * .35, g = new THREE.PlaneGeometry(.06, L, 1, 8), p = g.attributes.position;
    for (let v = 0; v < p.count; v++) { const y = p.getY(v) / L + .5; p.setX(v, p.getX(v) * (1 - y * .9)); p.setZ(v, Math.pow(y, 2) * .06) }
    g.computeVertexNormals(); g.translate(0, L / 2, 0);
    const m = add(g, HOJA, (h(i + 2) - .5) * .12, .3, (h(i + 5) - .5) * .12, P); m.rotation.set((h(i + 7) - .5) * .4, h(i + 9) * 6, (h(i + 11) - .5) * .4) } }

// silla de oficina y silueta del dev (sin rostro)
const TELA = std('#14161a', .92), SIL = std('#16191f', .85, 0, { envMapIntensity: .35 });
const SX = .2, SZ = -.1;
rbox(.5, .07, .48, .03, TELA, SX, .48, SZ); const respaldo = rbox(.46, .64, .06, .03, TELA, SX, .86, SZ + .26); respaldo.rotation.x = -.08;
cyl(.025, .025, .38, std('#2a2c30', .3, .8), SX, .26, SZ);
for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2; barra([SX, .07, SZ], [SX + Math.cos(a) * .3, .04, SZ + Math.sin(a) * .3], .015, std('#1d1f23', .4, .6)); add(new THREE.SphereGeometry(.022, 12, 10), NEG, SX + Math.cos(a) * .3, .022, SZ + Math.sin(a) * .3) }
// silla vacía del compañero de al lado: ESC.sillaVacia = [x, z, giro]
if (ESC.sillaVacia) { const [vx, vz, vr] = ESC.sillaVacia, G = new THREE.Group(); G.position.set(vx, 0, vz); G.rotation.y = vr; scene.add(G);
  rbox(.5, .07, .48, .03, TELA, 0, .48, 0, G); rbox(.46, .64, .06, .03, TELA, 0, .86, .26, G).rotation.x = -.08;
  cyl(.025, .025, .38, std('#2a2c30', .3, .8), 0, .26, 0, 28, G);
  for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2 + .3; barra([0, .07, 0], [Math.cos(a) * .3, .04, Math.sin(a) * .3], .015, std('#1d1f23', .4, .6), G); add(new THREE.SphereGeometry(.022, 12, 10), NEG, Math.cos(a) * .3, .022, Math.sin(a) * .3, G) } }
// el dev cuelga de un pivote en la cadera (ESC.vivo lo recarga y lo gira); sin ESC.vivo queda como siempre
const VIVO = !!ESC.vivo;
const devPiv = new THREE.Group(); devPiv.position.set(SX, .52, SZ + .1); scene.add(devPiv);
const dev = new THREE.Group(); dev.position.set(-SX, -.52, -SZ - .1); devPiv.add(dev);
const parte = (g, x, y, z, rx = 0) => { const m = add(g, SIL, x, y, z, dev); m.rotation.x = rx; return m };
const torso = parte(new THREE.CapsuleGeometry(.17, .38, 6, 18), SX, .86, SZ + .04, -.18); torso.scale.set(1.15, 1, .72);
parte(new THREE.CapsuleGeometry(.06, .2, 4, 12), SX, 1.15, SZ - .04);
const cabeza = parte(new THREE.SphereGeometry(.105, 28, 20), SX, 1.3, SZ - .1); cabeza.scale.set(.92, 1.08, 1);
const capucha = parte(new THREE.SphereGeometry(.13, 24, 16, 0, Math.PI * 2, 0, Math.PI * .62), SX, 1.31, SZ - .07); capucha.rotation.x = -.5;
const BRAZOS = [];
for (const s of [-1, 1]) {
  const b = parte(new THREE.CapsuleGeometry(.05, .26, 4, 12), SX + s * .22, .92, SZ - .12, -.9); b.rotation.z = s * .12;
  BRAZOS.push(b, parte(new THREE.CapsuleGeometry(.042, .26, 4, 12), SX + s * .13, .8, SZ - .42, -1.45));
}
{ const hb = parte(new THREE.CapsuleGeometry(.075, .3, 4, 12), SX, 1.07, SZ); hb.rotation.z = Math.PI / 2; hb.scale.set(1, 1, .8) }
const cabezaY = t => llaves(ESC.cabeza, t);
// ---------- dev con vida (ESC.vivo): brazos articulados que teclean, se recarga (ESC.recarga 0–1), gira la cabeza
// (ESC.mira, radianes; + = hacia su izquierda) y toma la taza (ESC.sorbos = [[t, dur]], ESC.sorboTaza = [x, z]) ----------
const VIDA = { brazos: [], taza: null };
if (VIVO) {
  for (const b of BRAZOS) b.visible = false;
  cabeza.rotation.order = capucha.rotation.order = 'YXZ';
  const hueso = r => { const m = add(new THREE.CylinderGeometry(r, r * .86, 1, 14), SIL, 0, 0, 0); return m };
  for (const s of [-1, 1]) VIDA.brazos.push({ s, a: hueso(.05), b: hueso(.042), codo: add(new THREE.SphereGeometry(.05, 14, 10), SIL, 0, 0, 0), mano: add(new THREE.SphereGeometry(.046, 14, 10), SIL, 0, 0, 0) });
  const [tx, tz] = ESC.sorboTaza || [-.1, -.76];
  const g = new THREE.Group(); g.position.set(tx, SUP, tz); scene.add(g); add(TAZA_G, CER, 0, 0, 0, g);
  add(new THREE.TorusGeometry(.024, .0065, 10, 20, Math.PI * 1.2), CER, .042, .05, 0, g).rotation.z = -Math.PI / 2 - .3; g.rotation.y = 2.4;
  add(new THREE.CircleGeometry(.034, 24), CAFE, 0, .06, 0, g).rotation.x = -Math.PI / 2;
  VIDA.taza = g; VIDA.tazaPos = new THREE.Vector3(tx, SUP, tz);
}
const _A = new THREE.Vector3(), _B = new THREE.Vector3(), _C = new THREE.Vector3(), _D = new THREE.Vector3(), _E = new THREE.Vector3(), _UP = new THREE.Vector3(0, 1, 0);
const tramo = (m, a, b) => { m.position.copy(a).add(b).multiplyScalar(.5); _D.copy(b).sub(a); m.scale.set(1, _D.length(), 1); m.quaternion.setFromUnitVectors(_UP, _D.normalize()) };
const mezcla = (a, b, p) => a.map((x, i) => x + (b[i] - x) * p);
const vida = t => {
  const rec = llaves(ESC.recarga || [[0, 0]], t), mira = llaves(ESC.mira || [[0, 0]], t), tec = tecleando(t);
  devPiv.rotation.x = rec * .2 + Math.sin(t * .9) * .004; devPiv.rotation.y = mira * .22;
  respaldo.rotation.x = -.08 + rec * .17; respaldo.position.z = SZ + .26 + rec * .07;
  torso.scale.z = .72 * (1 + Math.sin(t * 1.5) * .025);
  // sorbo: 0 nada · sube la taza a la boca · la devuelve
  let sor = 0, fase = 0;
  for (const [t0, d] of ESC.sorbos || []) if (t >= t0 && t < t0 + d) { fase = (t - t0) / d; sor = 1 }
  const boca = [SX - .02, 1.2 - cabezaY(t) * .07 + rec * .0, SZ - .23 + rec * .2];
  devPiv.updateMatrixWorld(true);
  for (const B of VIDA.brazos) {
    const s = B.s;
    _A.set(SX + s * .225, 1.07, SZ).applyMatrix4(dev.matrixWorld);   // hombro
    let m = [KX + s * .075 + (tec ? Math.sin(t * 5.3 + s * 2) * .035 : 0), SUP + .05 + (tec ? Math.abs(Math.sin(t * 15 + s * 1.7)) * .014 : 0), KZ + .05 + (tec ? Math.sin(t * 3.1 + s) * .012 : 0)];
    const regazo = [SX + s * .17, .64, SZ - .2];
    m = mezcla(m, regazo, eio(Math.min(1, rec * 1.4)));
    if (s < 0 && VIDA.taza) {
      const tp = VIDA.tazaPos, ag = [tp.x + .0, tp.y + .055, tp.z + .0];
      const p1 = eio(k(fase, 0, .16)), p2 = eio(k(fase, .16, .22)), p3 = eio(k(fase, .62, .2)), p4 = eio(k(fase, .84, .16));
      if (sor) { const base = m; m = mezcla(m, ag, p1); m = mezcla(m, boca, p2 * (1 - p3)); m = mezcla(m, base, p4) }
      const sube = sor ? p2 * (1 - p3) : 0;
      VIDA.taza.position.set(tp.x + (boca[0] - tp.x) * sube, tp.y + (boca[1] - .055 - tp.y) * sube, tp.z + (boca[2] - tp.z) * sube);
      VIDA.taza.rotation.x = -sube * k(fase, .38, .1) * (1 - k(fase, .56, .08)) * .7;
    }
    _B.set(...m);
    // IK de dos huesos con el codo hacia abajo y afuera
    const la = .33, lb = .36; _D.copy(_B).sub(_A); let d = _D.length(); if (d > la + lb - .004) { d = la + lb - .004; _B.copy(_A).addScaledVector(_D.normalize(), d) } else _D.normalize();
    const x = (la * la - lb * lb + d * d) / (2 * d), hh = Math.sqrt(Math.max(0, la * la - x * x));
    _E.set(s * .45, -1, .25); _E.addScaledVector(_D, -_E.dot(_D)).normalize();
    _C.copy(_A).addScaledVector(_D, x).addScaledVector(_E, hh);
    tramo(B.a, _A, _C); tramo(B.b, _C, _B); B.codo.position.copy(_C); B.mano.position.copy(_B);
  }
  // cabeza: gira (mira) y se echa atrás al beber
  const beb = sor ? eio(k(fase, .3, .12)) * (1 - eio(k(fase, .58, .1))) : 0;
  for (const p of [cabeza, capucha]) { p.rotation.y = mira; p.rotation.x -= beb * .28 }
};
const rayoEn = t => { let f = 0; for (const t0 of ESC.rayos || []) { const d = t - t0; if (d < 0 || d > .9) continue; f = Math.max(f, d < .06 ? 1 : d < .13 ? .12 : d < .22 ? .8 : .8 * Math.exp(-(d - .22) * 7)) } return f };

// post-its (se pegan al vidrio o al monitor): ESC.postits = [[t, texto, x, y, z, giro, color]]
const POST = (ESC.postits || []).map(([t0, txt, x, y, z, rot, col, esc = 1], pi) => {
  const L = lienzo(320, 320), g = L.g;
  const gr = g.createLinearGradient(0, 0, 0, 320); gr.addColorStop(0, col || '#f2df74'); gr.addColorStop(1, col ? col : '#e9cf5c');
  g.fillStyle = gr; g.fillRect(0, 0, 320, 320); g.fillStyle = 'rgba(0,0,0,.08)'; g.fillRect(0, 0, 320, 34);
  g.fillStyle = '#1b2230'; g.textAlign = 'center'; g.textBaseline = 'middle';
  const ls = txt.split('\n'), fs = ls.length > 2 ? 64 : 78;
  ls.forEach((l, i) => { let f = i === 0 && ls.length > 1 ? fs * 1.12 : fs; g.font = `700 ${f}px "Caveat"`; const w = g.measureText(l).width; if (w > 280) { f *= 280 / w; g.font = `700 ${f}px "Caveat"` }
    g.fillText(l, 160, 170 + (i - (ls.length - 1) / 2) * fs * 1.02) });
  const grp = new THREE.Group(); grp.position.set(x, y + .04 * esc, z); grp.rotation.z = rot; grp.scale.setScalar(esc); grp.userData = { x, y: y + .04 * esc, z, rot, pi }; scene.add(grp);
  const m = add(new THREE.PlaneGeometry(.08, .08, 1, 6), std('#ffffff', .9, 0, { map: L.tex, side: THREE.DoubleSide }), 0, -.04, 0, grp);
  return [grp, m, t0];
});

// ---------- luces ----------
scene.add(new THREE.HemisphereLight('#2c3650', '#0a0a0c', .35));
// luz de la ciudad que entra por la ventana con la sombra de las gotas proyectada
const LLM = lienzo(256, 256); LLM.tex.colorSpace = THREE.NoColorSpace;
const pintaSombraLluvia = (t, ll) => {
  const g = LLM.g; g.fillStyle = '#fff'; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 120 * ll; i++) { const ci = (t * .05 * (.4 + h(i)) + h(i + 2)) % 1; if (ci > .9) continue;
    const x = h(i * 3.3) * 256, y = h(i * 5.1) * 256, r = 1.5 + h(i + 9) * 3.5;
    g.fillStyle = 'rgba(0,0,0,.42)'; g.beginPath(); g.ellipse(x, y, r, r * 1.15, 0, 0, 7); g.fill();
    g.fillStyle = 'rgba(255,255,255,1)'; g.beginPath(); g.arc(x - r * .2, y + r * .25, r * .35, 0, 7); g.fill() }
  g.strokeStyle = 'rgba(0,0,0,.35)'; g.lineCap = 'round';
  for (let i = 0; i < 16 * ll; i++) { const vel = .035 + .07 * h(i + 1), y0 = (1.2 - ((t * vel + h(i + 4)) % 1) * 1.5) * 256, x = h(i * 7.7) * 256;
    g.lineWidth = 2 + h(i) * 3; g.beginPath(); g.moveTo(x, 256 - y0); for (let s = 0; s < 8; s++) g.lineTo(x + Math.sin(s * 1.3 + i) * 3, 256 - y0 - s * 9); g.stroke() }
  LLM.tex.needsUpdate = true;
};
const ventLuz = new THREE.SpotLight('#9fb2d6', 9, 0, .62, .55, 1.1);
ventLuz.position.set(.9, 2.5, -4.2); ventLuz.target.position.set(.1, .7, -.4); ventLuz.map = LLM.tex;
ventLuz.castShadow = true; ventLuz.shadow.mapSize.set(2048, 2048); ventLuz.shadow.bias = -.0004; ventLuz.shadow.radius = 4; ventLuz.shadow.camera.near = 1;
scene.add(ventLuz, ventLuz.target);
const ventSuave = new THREE.RectAreaLight('#8796b8', 1.2, 3.6, 2.35); ventSuave.position.set(.5, 1.525, -1.55); ventSuave.lookAt(.5, 1.4, 1); scene.add(ventSuave);
const sodio = new THREE.PointLight('#ff9a55', .9, 4, 1.5); sodio.position.set(.5, .5, -1.9); scene.add(sodio);

// ---------- pantalla ultrawide: chat a la izquierda, código que no para a la derecha ----------
const COL = { k: '#c792ea', s: '#c3e88d', f: '#82aaff', c: '#5c6773', p: '#c8d3f5' };
const colorea = l => /^\s*\/\//.test(l) ? COL.c : /^\s*(export|import|const|function|return|if|for|await|async|type|interface|describe|it)\b/.test(l) ? COL.k : /['"`]/.test(l) ? COL.s : /\(/.test(l) ? COL.f : COL.p;
const chatEn = t => {
  const C = [], L = []; let gen = false;
  ESC.chat.forEach(([t0, quien, txt], i) => {
    if (t < t0) return;
    const fin = i + 1 < ESC.chat.length ? ESC.chat[i + 1][0] : 1e9;
    if (quien === 'yo') { const n = Math.min(txt.length, Math.floor((t - t0) * 20)); C.push({ yo: 1, t: txt.slice(0, n) + (n < txt.length && (t * 2 % 1) < .5 ? '▍' : '') }) }
    else {
      const n = Math.floor((Math.min(t, fin) - t0) * (ESC.vel || 9)); gen = t < fin;
      // ESC.chatIA: la IA contesta con su texto (tecleado) en vez del rótulo genérico
      C.push({ yo: 0, t: ESC.chatIA && txt ? txt.slice(0, Math.floor((t - t0) * 26)) : t < fin ? 'Escribiendo los cambios…' : 'Listo. Revisa los cambios.' });
      for (let j = 0; j < n; j++) L.push(ESC.codigo[(i * 17 + j) % ESC.codigo.length]);
    }
  });
  return { C, L, gen };
};
const envolver = (g, txt, w) => { const out = []; let cur = ''; for (const p of txt.split(' ')) { const s = cur ? cur + ' ' + p : p; if (g.measureText(s).width > w && cur) { out.push(cur); cur = p } else cur = s } out.push(cur); return out };
const pintaPantalla = (t, on) => {
  const { g } = PANT, PW = 1680, PH = 700;
  if (!on) { g.fillStyle = '#020203'; g.fillRect(0, 0, PW, PH); PANT.tex.needsUpdate = true; return }
  g.fillStyle = '#0b0f17'; g.fillRect(0, 0, PW, PH);
  g.fillStyle = '#131926'; g.fillRect(0, 0, PW, 46);
  g.font = '600 22px "IBM Plex Mono"'; g.textBaseline = 'middle'; g.textAlign = 'left';
  g.fillStyle = '#d97757'; g.fillRect(24, 16, 14, 14); g.fillStyle = '#c8d3f5'; g.fillText('claude · sesión', 50, 24);
  const { C, L, gen } = chatEn(t);
  g.textAlign = 'right'; g.fillStyle = '#7f8ba3'; g.fillText(gen ? 'generando' + '.'.repeat(1 + Math.floor(t * 2) % 3) : 'en espera', PW - 24, 24); g.textAlign = 'left';
  // panel de chat
  g.fillStyle = '#0e131d'; g.fillRect(0, 46, 560, PH - 46); g.fillStyle = '#1b2232'; g.fillRect(560, 46, 2, PH - 46);
  const CF = ESC.chatPx || 21, CL = Math.round(CF * 1.333);   // ESC.chatPx: cuerpo del chat (para planos cerrados a la pantalla)
  g.font = `500 ${CF}px "IBM Plex Mono"`;
  const bloques = []; for (const m of C) { const ls = envolver(g, m.t, 470); bloques.push({ m, ls, alto: ls.length * CL + 30 }) }
  let y = PH - 20; for (let i = bloques.length - 1; i >= 0 && y > 60; i--) { const b = bloques[i]; y -= b.alto;
    g.fillStyle = b.m.yo ? '#1c2537' : 'transparent'; if (b.m.yo) { g.beginPath(); g.roundRect(20, y, 520, b.alto - 10, 10); g.fill() }
    g.fillStyle = b.m.yo ? '#ffffff' : '#9aa6bd'; g.font = b.m.yo ? `600 ${CF}px "IBM Plex Mono"` : `500 ${CF}px "IBM Plex Mono"`;
    b.ls.forEach((l, j) => g.fillText((j === 0 && b.m.yo ? '› ' : '  ') + l, 34, y + 22 + j * CL)) }
  // editor con el código que llega
  const alto = 24, vis = Math.floor((PH - 70) / alto), ini = Math.max(0, L.length - vis);
  g.font = '500 19px "IBM Plex Mono"';
  L.slice(ini).forEach((l, i) => { g.fillStyle = '#2a3346'; g.fillRect(586, 66 + i * alto - 2, 4, 4); g.fillStyle = colorea(l); g.fillText(l, 606, 66 + i * alto) });
  if (gen) { g.fillStyle = '#a9c8ff'; g.fillRect(606, 66 + Math.min(L.length - ini, vis) * alto - 10, 11, 20) }
  PANT.tex.needsUpdate = true;
};

// ---------- posproceso ----------
const comp = new EffectComposer(ren);
comp.setPixelRatio(ren.getPixelRatio()); comp.setSize(W, H);
comp.addPass(new RenderPass(scene, cam));
const bokeh = new BokehPass(scene, cam, { focus: 1.5, aperture: .006, maxblur: .014 });
comp.addPass(bokeh);
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .32, .55, .82);
comp.addPass(bloom);
comp.addPass(new OutputPass());
const grano = new ShaderPass({
  uniforms: { tDiffuse: { value: null }, uT: { value: 0 }, uG: { value: .06 } },
  vertexShader: 'varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: `uniform sampler2D tDiffuse;uniform float uT,uG;varying vec2 vUv;
    float r(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+uT*7.13)*43758.5453);}
    void main(){vec4 c=texture2D(tDiffuse,vUv);vec2 q=vUv-.5;q.x*=.62;float v=smoothstep(.78,.16,length(q));
    c.rgb*=mix(.42,1.,v);c.rgb+=(r(vUv*vec2(1080.,1920.))-.5)*uG;gl_FragColor=c;}`,
});
comp.addPass(grano);

// ---------- cámara: ESC.cam = [[t, [px,py,pz], [tx,ty,tz], fov, foco, apertura, dur], …] ----------
const camEn = t => {
  const K = ESC.cam;
  let v = [...K[0][1], ...K[0][2], K[0][3], K[0][4], K[0][5]];
  for (const c of K.slice(1)) { const p = eio(k(t, c[0], c[6] || 2)); if (p <= 0) continue; const n = [...c[1], ...c[2], c[3], c[4], c[5]]; v = v.map((x, i) => x + (n[i] - x) * p) }
  return v;
};
window.__proy = p => { const P = new THREE.Vector3(...p).project(cam); return [(P.x + 1) / 2 * W, (1 - P.y) / 2 * H] };

window.__u3 = t => {
  if (window.__perdido || ren.getContext().isContextLost()) throw new Error('contexto WebGL perdido');
  const on = t < ESC.apaga;
  const parp = t >= ESC.apaga - .18 && t < ESC.apaga && ((t - ESC.apaga + .18) * 22 % 2) < 1;
  const luz = on && !parp ? 1 : 0;
  const am = llaves(ESC.amanecer, t), ll = llaves(ESC.lluvia, t);
  const ry = rayoEn(t);
  pintaCiudad(t, am, ll, ry); pintaVaho(t); pintaSombraLluvia(t, ll);
  pintaReloj(t, (t % 1) < .6); pintaPantalla(t, luz > 0); pintaTeclas(t);
  const U = vidrio.material.uniforms; U.uT.value = t; U.uRain.value = ll; U.uFog.value = llaves(ESC.empanado, t); U.uGain.value = 1.25 + am * .5 + ry * .9;
  monLuz.intensity = 2.6 * luz; monPunto.intensity = 1.6 * luz;
  // ESC.lampOn = segundo en que se enciende la lámpara (parpadea al prender); sin la clave está prendida desde el inicio
  const lOn = ESC.lampOn == null ? 1 : t < ESC.lampOn ? 0 : (t - ESC.lampOn < .28 && ((t - ESC.lampOn) * 18 % 2) > 1.1) ? 0 : 1;
  const lamp = t < ESC.apaga + .5 ? lOn : 0; lampLuz.intensity = 2.4 * lamp; foco.material.emissiveIntensity = 2.6 * lamp;
  ventLuz.intensity = 9 + am * 14 + ry * 42; ventLuz.color.setRGB(.62 + am * .2 + ry * .2, .7 + am * .12 + ry * .15, .84 + ry * .1);
  ventSuave.intensity = 1.2 + am * 3.5 + ry * 3; sodio.intensity = .9 * (1 - am);
  scene.fog.color.setRGB(.024 + am * .05, .03 + am * .05, .045 + am * .06); scene.background.copy(scene.fog.color);
  // tazas
  let ult = null;
  for (const [g, t0] of TAZAS) { const s = eo(k(t, t0, .35)); g.visible = s > 0; g.scale.set(1, Math.max(.001, s), 1); if (s > 0) ult = [g, t0] }
  vapor.visible = !!ult; if (ult) { vapor.position.copy(ult[0].position); VAPOR.uniforms.uT.value = t; VAPOR.uniforms.uA.value = Math.max(0, 1 - (t - Math.max(0, ult[1])) / 60) * (.6 + .4 * lamp) }
  // post-its: se pegan doblándose desde el borde de arriba
  for (const [grp, m, t0] of POST) { const s = eo(k(t, t0, .4)); grp.visible = t >= t0; grp.rotation.x = -(1 - s) * 1.25 + Math.sin(t * 1.7 + t0) * .015;
    // ESC.postitsCaen = segundo en que se despegan uno por uno y caen a la repisa
    if (ESC.postitsCaen != null) { const u = grp.userData, d = t - ESC.postitsCaen - u.pi * .45, piso = .385;
      if (d > 0) { const pel = eio(k(d, 0, .5)), dc = Math.max(0, d - .35), y = Math.max(piso, u.y - .55 * dc * dc), ya = y <= piso;
        grp.position.set(u.x + (ya ? Math.sin(u.pi * 2.1) * .05 : Math.sin(dc * 5 + u.pi) * .035 * Math.min(1, dc * 2)), y, u.z + .012 + Math.min(.07, dc * .09));
        grp.rotation.x = ya ? -Math.PI / 2 + .04 : pel * .9 + Math.sin(dc * 7 + u.pi) * .5 * Math.min(1, dc * 2); grp.rotation.z = u.rot + (ya ? u.pi * .7 : dc * (u.pi % 2 ? 1.3 : -1.1)) }
      else { grp.position.set(u.x, u.y, u.z); grp.rotation.z = u.rot } } }
  // cansancio
  const hy = cabezaY(t); for (const p of [cabeza, capucha]) { p.position.y = (p === cabeza ? 1.3 : 1.31) - hy * .07; p.position.z = (p === cabeza ? SZ - .1 : SZ - .07) - hy * .03 }
  cabeza.rotation.x = hy * .35; capucha.rotation.x = -.5 + hy * .35;
  dev.rotation.x = Math.sin(t * .9) * .006;
  if (VIVO) vida(t);
  const c = camEn(t), tb = Math.sin(t * .37) * .005, tc = Math.cos(t * .29) * .004;
  cam.position.set(c[0] + tb, c[1] + tc, c[2]); cam.fov = c[6]; cam.updateProjectionMatrix(); cam.lookAt(c[3], c[4], c[5]);
  bokeh.uniforms.focus.value = c[7]; bokeh.uniforms.aperture.value = c[8];
  grano.uniforms.uT.value = Math.floor(t * 30) / 30;
  comp.render();
};
window.__u3(CFG.S0);
window.__c3ok();
