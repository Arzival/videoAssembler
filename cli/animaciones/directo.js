// Runtime 3D del estilo «Directo» (lo incrusta directo.py en cada página; no se carga suelto).
// Un plató virtual de noticiero: piso pulido que refleja (Reflector con sombreador propio), tres sets con pantalla LED vertical,
// columnas de luz, parrilla de focos y gráficos de realidad aumentada que salen del piso. La cámara es una grúa en plano
// secuencia: TODAS las páginas dibujan el mismo mundo en función del segundo global t, así que los empalmes son exactos por
// construcción. En las «zambullidas» la cámara se cuadra frente a la pantalla del set y acelera hacia ella; dentro de la pantalla
// se dibuja (con viewport) el primer cuadro de la sección siguiente y cuando llena el cuadro ya ES la sección siguiente.
//   escena → RT HDR con MSAA → bloom → viñeta, aberración leve, ACES y grano.
import * as THREE from 'three';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { FullScreenQuad } from 'three/addons/postprocessing/Pass.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { Reflector } from 'three/addons/objects/Reflector.js';

const CFG = window.__DIR;
const FUENTES = ['400 100px Anton', '600 100px "Barlow Condensed"', '700 100px "Barlow Condensed"', '800 100px "Barlow Condensed"', '700 100px "JetBrains Mono"', 'italic 400 100px "Instrument Serif"'];
await Promise.all(FUENTES.map(f => document.fonts.load(f)));
await document.fonts.ready;
{ const m = FUENTES.filter(f => !document.fonts.check(f)); if (m.length) throw new Error('faltan fuentes: ' + m); }

const W = 1080, H = 1920, AS = W / H;
const ren = new THREE.WebGLRenderer({ antialias: false, alpha: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
ren.setPixelRatio(1); ren.setSize(W, H);
ren.shadowMap.enabled = true; ren.shadowMap.type = THREE.PCFSoftShadowMap;
ren.toneMapping = THREE.ACESFilmicToneMapping; ren.toneMappingExposure = 1;
document.getElementById('c3').appendChild(ren.domElement);
ren.domElement.addEventListener('webglcontextlost', () => { window.__perdido = true });

const scene = new THREE.Scene();
scene.background = new THREE.Color('#02030a');
scene.fog = new THREE.FogExp2('#03050d', .011);
const cam = new THREE.PerspectiveCamera(40, AS, .1, 400), cam2 = new THREE.PerspectiveCamera(40, AS, .1, 400);
scene.add(cam, cam2);

// ---------- tiempo y curvas ----------
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const k = (t, a, d) => cl((t - a) / d);
const eo = p => 1 - Math.pow(1 - p, 3), ei = p => p * p * p, eio = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
const eb = p => { const c = 1.7, c3 = c + 1; return 1 + c3 * Math.pow(p - 1, 3) + c * Math.pow(p - 1, 2) };
const rebote = p => { const n = 7.5625, d = 2.75; if (p < 1 / d) return n * p * p; if (p < 2 / d) return n * (p -= 1.5 / d) * p + .75; if (p < 2.5 / d) return n * (p -= 2.25 / d) * p + .9375; return n * (p -= 2.625 / d) * p + .984375 };
const mix = (a, b, p) => a + (b - a) * p;
const h = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x) };
const ruido = (t, s = 0) => Math.sin(t * 1.31 + s * 7.1) * .5 + Math.sin(t * 2.87 + s * 3.3) * .3 + Math.sin(t * 5.93 + s * 1.7) * .2;
const CURVA = { l: p => p, o: eo, i: ei, io: eio };

// ---------- geometría del plató ----------
const ZX = CFG.ZX, SY = 5.4, SZ = -9.9, SW = 4.5, SH = 8;      // centro y tamaño de la pantalla LED de cada set (9:16 exacto)
const SECS = CFG.SECS;
const sec = t => { let s = SECS[0]; for (const q of SECS) if (t >= q.a - 1e-6) s = q; return s };

// ---------- entorno para reflejos: cajas de luz de estudio ----------
{
  const es = new THREE.Scene();
  es.add(new THREE.Mesh(new THREE.SphereGeometry(50, 16, 12), new THREE.MeshBasicMaterial({ color: '#04060c', side: THREE.BackSide })));
  const pan = (c, i, x, y, z, w, hh) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, hh), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(i), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); es.add(m) };
  pan('#ffffff', 7, 0, 30, 6, 30, 14); pan('#cfe2ff', 6, 14, 12, 24, 14, 22); pan('#5a8cff', 6, -26, 8, 4, 10, 30); pan('#ff3b3b', 4, 26, 6, -8, 8, 26);
  pan('#ffffff', 3, -8, 3, 30, 5, 18); pan('#7fa8ff', 2, 0, -18, 10, 40, 6);
  const pm = new THREE.PMREMGenerator(ren);
  scene.environment = pm.fromScene(es, .035).texture; scene.environmentIntensity = .85;
  pm.dispose();
}

// ---------- materiales y piezas ----------
const col = c => new THREE.Color(c);
const hdr = (c, i = 1) => new THREE.Color(c).multiplyScalar(i);
const mat = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: o.r ?? .36, metalness: o.m ?? .12, envMapIntensity: o.e ?? 1, emissive: new THREE.Color(o.em ?? '#000'), emissiveIntensity: o.ei ?? (o.em ? .6 : 0), transparent: !!o.op, opacity: o.op ?? 1 });
const luz = (c, i = 2) => new THREE.MeshBasicMaterial({ color: hdr(c, i), fog: false });
const vidrio = (c = '#bcd9ff', op = .16) => new THREE.MeshStandardMaterial({ color: c, roughness: .04, metalness: .3, transparent: true, opacity: op, envMapIntensity: 2.2, depthWrite: false, side: THREE.DoubleSide });
const OSC = mat('#0a0e1b', { r: .42, m: .7 }), OSC2 = mat('#131a2e', { r: .5, m: .5 });
const malla = (g, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); return o };
const caja = (w, hh, d, m, r = .06) => new THREE.Mesh(r > 0 ? new RoundedBoxGeometry(w, hh, d, 4, Math.min(r, w / 2 - .001, hh / 2 - .001, d / 2 - .001)) : new THREE.BoxGeometry(w, hh, d), m);
const cil = (r, hh, m, n = 48, r2 = null) => new THREE.Mesh(new THREE.CylinderGeometry(r2 ?? r, r, hh, n), m);
const aro = (r, tubo, m, n = 96) => { const o = new THREE.Mesh(new THREE.TorusGeometry(r, tubo, 10, n), m); o.rotation.x = Math.PI / 2; return o };
const grupo = (...o) => { const g = new THREE.Group(); for (const x of o) g.add(x); return g };
const en = (o, x, y, z) => { o.position.set(x, y, z); return o };
// texto en un plano (lienzo → textura). alto = altura en metros de la línea; i > 1 lo mete al bloom
const texto = (s, o = {}) => {
  const px = o.px || 220, fam = o.font || 'Anton', peso = o.peso || 400, est = o.it ? 'italic ' : '';
  const c = document.createElement('canvas'), g = c.getContext('2d'); const f = `${est}${peso} ${px}px "${fam}"`; g.font = f;
  const lineas = String(s).split('\n'), pad = o.pad ?? px * .16, lh = px * (o.lh || 1.02);
  const tw = Math.max(...lineas.map(l => g.measureText(l).width));
  c.width = Math.ceil(tw + pad * 2 + (o.it ? px * .12 : 0)); c.height = Math.ceil(lh * lineas.length + pad * 2);
  if (o.bg) { g.fillStyle = o.bg; g.beginPath(); g.roundRect(0, 0, c.width, c.height, o.radio ?? px * .14); g.fill() }
  g.font = f; g.textBaseline = 'middle'; g.textAlign = o.al || 'center'; g.fillStyle = o.color || '#fff';
  lineas.forEach((l, i) => g.fillText(l, o.al === 'left' ? pad : c.width / 2, pad + lh * (i + .5) + px * .04));
  const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8;
  const alto = (o.alto || 1) * lineas.length * (c.height / (lh * lineas.length));
  const m = new THREE.Mesh(new THREE.PlaneGeometry(alto * c.width / c.height, alto), new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false, color: hdr('#fff', o.i ?? 1.05), fog: false, side: o.doble ? THREE.DoubleSide : THREE.FrontSide }));
  m.userData.ns = 1; m.userData.w = alto * c.width / c.height; m.userData.h = alto;
  return m;
};
// sombra de contacto: mancha oscura apenas sobre el piso (el piso es espejo y no recibe sombras)
const TXS = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, 'rgba(0,0,0,.9)'); r.addColorStop(.55, 'rgba(0,0,0,.55)'); r.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = r; g.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c) })();
const sombra = (rx, rz = rx) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(rx * 2, rz * 2), new THREE.MeshBasicMaterial({ map: TXS, transparent: true, depthWrite: false, color: '#000' })); m.rotation.x = -Math.PI / 2; m.position.y = .012; m.userData.ns = 1; m.renderOrder = 1; return m };
// haz de luz (cono aditivo): atmósfera de estudio
const haz = (c, i, r, largo) => {
  const m = new THREE.Mesh(new THREE.ConeGeometry(r, largo, 40, 1, true), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { uC: { value: hdr(c, i) } },
    vertexShader: 'varying vec3 vN,vV;varying float vY;void main(){vY=uv.y;vec4 mv=modelViewMatrix*vec4(position,1.);vN=normalize(normalMatrix*normal);vV=normalize(-mv.xyz);gl_Position=projectionMatrix*mv;}',
    fragmentShader: 'uniform vec3 uC;varying vec3 vN,vV;varying float vY;void main(){float f=pow(abs(dot(normalize(vN),normalize(vV))),2.2);gl_FragColor=vec4(uC*f*pow(vY,1.6),1.);}' }));
  m.geometry.translate(0, -largo / 2, 0); m.userData.ns = 1; return m;
};

// ---------- piso: espejo con sombreador propio (reflejo atenuado + rejilla + aros de luz por set) ----------
const AC = { value: new THREE.Color('#ff2d20') };              // acento de la noticia en curso (lo comparten tiras LED y piso)
const piso = new Reflector(new THREE.PlaneGeometry(160, 110), { textureWidth: W, textureHeight: H, clipBias: .003, multisample: 4 });
piso.rotation.x = -Math.PI / 2; piso.position.set(0, 0, 10);
Object.assign(piso.material.uniforms, { uAc: AC, uCam: { value: new THREE.Vector3() }, uZ: { value: new THREE.Vector3(ZX.I, ZX.C, ZX.D) }, uOn: { value: new THREE.Vector3(1, 1, 1) } });
piso.material.vertexShader = 'uniform mat4 textureMatrix;varying vec4 vUv;varying vec3 vW;void main(){vUv=textureMatrix*vec4(position,1.);vW=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}';
piso.material.fragmentShader = `uniform sampler2D tDiffuse;uniform vec3 uAc,uCam,uZ,uOn;varying vec4 vUv;varying vec3 vW;
float linea(float d,float g){float w=fwidth(d)*1.2;return 1.-smoothstep(g,g+w,abs(d));}
void main(){vec2 uv=vUv.xy/vUv.w;vec2 px=vec2(1./1080.,1./1920.);
 vec3 r=texture2D(tDiffuse,uv).rgb*.36;r+=(texture2D(tDiffuse,uv+px*vec2(3.,0.)).rgb+texture2D(tDiffuse,uv-px*vec2(3.,0.)).rgb+texture2D(tDiffuse,uv+px*vec2(0.,4.)).rgb+texture2D(tDiffuse,uv-px*vec2(0.,4.)).rgb)*.16;
 vec3 V=normalize(uCam-vW);float fr=pow(1.-clamp(V.y,0.,1.),2.4);float kk=mix(.2,.8,fr);
 float dc=length(vW.xz-uCam.xz);
 vec3 base=vec3(.010,.014,.030);
 vec2 g=abs(fract(vW.xz/2.+.5)-.5)*2.;float rej=max(linea(g.x,.012),linea(g.y,.012))*exp(-dc*.045);base+=vec3(.05,.09,.2)*rej*.5;
 for(int i=0;i<3;i++){float zx=i==0?uZ.x:(i==1?uZ.y:uZ.z);float on=i==0?uOn.x:(i==1?uOn.y:uOn.z);float rr=length(vW.xz-vec2(zx,0.));
  base+=uAc*(linea(rr-3.4,.045)*2.4+linea(rr-3.75,.012)*1.2)*on;base+=vec3(.35,.5,1.)*linea(rr-5.2,.01)*.6;
  base+=uAc*.05*smoothstep(3.4,0.,rr)*on;}
 vec3 c=base+r*kk;c*=smoothstep(70.,22.,length(vW.xz-vec2(uCam.x,-4.)));
 gl_FragColor=vec4(c,1.);}`;
scene.add(piso);

// ---------- arquitectura: muro de fondo, tres sets (pantalla + columnas), parrilla ----------
const MAC = new THREE.MeshBasicMaterial({ color: hdr('#ff2d20', 2.6), fog: false });        // tiras LED en el acento
const MFR = new THREE.MeshBasicMaterial({ color: hdr('#8fb4ff', 1.5), fog: false });        // tiras frías
const fondo = caja(90, 18, .6, mat('#070a15', { r: .55, m: .35 }), 0); fondo.position.set(0, 9, -10.6); scene.add(fondo);
for (let i = -19; i <= 19; i++) { const x = i * 2.2 + 1.1; if (Object.values(ZX).some(z => Math.abs(x - z) < 3.4)) continue;
  const p = caja(1.9, 17, .25, i % 2 ? OSC : OSC2, .04); p.position.set(x, 8.5, -10.25 + (i % 2 ? .12 : 0)); scene.add(p);
  if (i % 3 === 0) { const l = caja(.07, 13, .05, MFR, 0); l.position.set(x + 1.02, 7.5, -10.1); scene.add(l) } }
const PANT = {};
for (const z of Object.keys(ZX)) {
  const x = ZX[z], g = new THREE.Group(); g.position.set(x, 0, 0); scene.add(g);
  const marco = caja(SW + .5, SH + .5, .5, mat('#0c1020', { r: .3, m: .85 }), .1); marco.position.set(0, SY, SZ - .3); g.add(marco);
  const pm = new THREE.MeshBasicMaterial({ color: hdr('#fff', 1.25), fog: false });
  const p = malla(new THREE.PlaneGeometry(SW, SH), pm, 0, SY, SZ); p.userData.ns = 1; g.add(p);
  for (const s of [-1, 1]) {
    const c1 = caja(.5, 14, .5, OSC, .08); c1.position.set(s * 3.4, 7, SZ + .3); g.add(c1);
    const l1 = caja(.1, 12.6, .06, MAC, 0); l1.position.set(s * 3.4, 6.9, SZ + .58); g.add(l1);
    const c2 = caja(.3, 11, .3, OSC2, .06); c2.position.set(s * 4.6, 5.5, SZ + 1.6); g.add(c2);
    const l2 = caja(.06, 10, .05, MFR, 0); l2.position.set(s * 4.6, 5.5, SZ + 1.78); g.add(l2);
  }
  const base = caja(SW + 2.4, .5, 1.6, mat('#0c1122', { r: .25, m: .8 }), .08); base.position.set(0, .25, SZ + .2); g.add(base);
  const lb = caja(SW + 2.2, .06, .05, MAC, 0); lb.position.set(0, .42, SZ + 1.02); g.add(lb);
  const pl = new THREE.PointLight('#ffffff', 60, 22, 2); pl.position.set(0, SY, SZ + 2.5); g.add(pl);
  PANT[z] = { m: pm, luz: pl, tx: {} };
}
// parrilla de focos con haces
const HACES = [];
for (const zz of [-3, 4.5]) { const b = caja(80, .3, .3, OSC, 0); b.position.set(0, 13.2, zz); scene.add(b) }
for (let i = -6; i <= 6; i++) { const x = i * 4.33; const f = cil(.34, .5, OSC, 20); f.position.set(x, 12.85, -3); scene.add(f);
  const d = malla(new THREE.CircleGeometry(.27, 20), luz(i % 2 ? '#bcd4ff' : '#ffffff', 5), x, 12.59, -3); d.rotation.x = Math.PI / 2; scene.add(d);
  const hz = haz(i % 2 ? '#3f6dff' : '#9fb8ff', .1, 3.4, 14); hz.position.set(x, 12.6, -3); scene.add(hz); HACES.push([hz, i]) }

// luces: clave con sombra (sigue al set que mira la cámara) + contras de color
scene.add(new THREE.HemisphereLight('#7f97d6', '#05060c', .5));
const clave = new THREE.DirectionalLight('#fff4e6', 2.6); clave.castShadow = true; clave.shadow.mapSize.set(2048, 2048); clave.shadow.bias = -.0004; clave.shadow.normalBias = .03;
Object.assign(clave.shadow.camera, { left: -9, right: 9, top: 11, bottom: -5, near: 1, far: 60 }); clave.shadow.radius = 5; scene.add(clave, clave.target);
const contraA = new THREE.DirectionalLight('#4f7dff', 2.2), contraR = new THREE.DirectionalLight('#ff3a2e', 1.5); scene.add(contraA, contraA.target, contraR, contraR.target);

// ---------- pantallas: una textura por sección (gráfica del canal con la palabra de la noticia) ----------
const txPantalla = s => {
  const c = document.createElement('canvas'); c.width = 540; c.height = 960; const g = c.getContext('2d');
  const gr = g.createLinearGradient(0, 0, 0, 960); gr.addColorStop(0, '#0d1a44'); gr.addColorStop(.55, '#07102b'); gr.addColorStop(1, '#040817'); g.fillStyle = gr; g.fillRect(0, 0, 540, 960);
  g.save(); g.translate(270, 480); g.rotate(-.5); g.fillStyle = s.ac; g.globalAlpha = .75; g.fillRect(-600, 150, 1200, 46); g.globalAlpha = .35; g.fillRect(-600, 214, 1200, 14); g.fillRect(-600, -330, 1200, 10); g.restore();
  g.globalAlpha = .1; g.fillStyle = '#9fc0ff'; for (let y = 0; y < 960; y += 6) g.fillRect(0, y, 540, 2); g.globalAlpha = 1;
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#c9d8ff'; g.font = 'italic 400 80px "Instrument Serif"'; g.fillText('El Log', 270, 110);
  g.fillStyle = s.ac; g.fillRect(190, 160, 160, 6);
  let px = 250; g.font = `400 ${px}px Anton`; const lin = s.kw.split('|'); while (Math.max(...lin.map(l => g.measureText(l).width)) > 470) { px -= 8; g.font = `400 ${px}px Anton` }
  g.fillStyle = '#2b4a9c'; lin.forEach((l, i) => g.fillText(l, 270, 520 + (i - (lin.length - 1) / 2) * px * 1.02));
  g.font = '700 34px "Barlow Condensed"'; g.fillStyle = '#9fb6e8'; g.fillText('N.º ' + CFG.NUM + '  ·  EN VIVO', 270, 880);
  const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8; return tx;
};
// qué sección muestra cada pantalla en t: la del set mientras dura, y la siguiente del set desde que termina la anterior
const enPantalla = (z, t) => { const L = SECS.filter(s => s.z === z); if (!L.length) return SECS[0]; let r = L[0]; for (let i = 1; i < L.length; i++) if (t >= L[i - 1].b - 1e-6) r = L[i]; return r };

// ---------- secciones (las declara el mundo del episodio) ----------
const DEF = {}, ANC = {};
let N3 = 0;
const K = {
  THREE, scene, cl, k, eo, ei, eio, eb, rebote, mix, h, ruido, col, hdr, mat, luz, vidrio, OSC, OSC2, malla, caja, cil, aro, grupo, en, texto, sombra, haz, RoundedBoxGeometry, ZX,
  sec: (id, f) => { DEF[id] = f },
  ancla: (n, x, y, z) => { (ANC[n] || (ANC[n] = new THREE.Vector3())).set(x, y, z); ANC[n].on = true },
};
await (async (K, THREE, T) => { __MUNDO__ })(K, THREE, CFG.T || {});

// solo se construyen las secciones que tocan el tramo de la página (y la siguiente: se ve dentro de la pantalla al zambullirse)
const VIVAS = [];
for (const s of SECS) {
  if (!(s.b + 1 > CFG.S0 && s.a - 1 < CFG.S1 + .2) && !CFG.TODO) continue;
  if (!DEF[s.id]) throw new Error('falta la sección ' + s.id);
  const g = new THREE.Group(); g.position.set(ZX[s.z], 0, 0); g.visible = false; scene.add(g);
  const E = [];
  // E(objeto, t0, {fx: sale|pop|cae|lado, d, h, dx, out}) → entrada animada; cuenta como elemento
  const ctx = { ...K, s, g, E: (o, t0, op = {}) => { E.push({ o, t0, fx: op.fx || 'pop', d: op.d || .5, hh: op.h, dx: op.dx || 0, out: op.out ?? s.sal ?? null, y: o.position.y, x: o.position.x, sc: o.scale.clone() }); N3++; return o },
    ancla: (n, x, y, z) => K.ancla(n, ZX[s.z] + x, y, z) };
  const u = DEF[s.id](g, ctx) || (() => { });
  g.traverse(o => { if (o.isMesh && !o.userData.ns && !o.material.transparent) { o.castShadow = true; o.receiveShadow = true } });
  VIVAS.push({ s, g, E, u });
}
window.__n3 = N3;
if (CFG.TODO) { const d = document.createElement('div'); d.style.cssText = 'position:absolute;left:40px;top:900px;z-index:99;font:700 90px monospace;color:#0f0;background:#000'; d.textContent = '3D=' + N3 + ' DOM=' + document.querySelectorAll('.r').length; document.body.appendChild(d) }

const mundo = t => {
  const sa = sec(t);
  AC.value.set(sa.ac); MAC.color.copy(hdr(sa.ac, 2.6 + .5 * Math.sin(t * 2.1)));
  for (const z of Object.keys(ZX)) { const P = PANT[z], q = enPantalla(z, t); const tx = P.tx[q.id] || (P.tx[q.id] = txPantalla(q)); if (P.m.map !== tx) { const n = !P.m.map; P.m.map = tx; if (n) P.m.needsUpdate = true } P.m.color.copy(hdr('#fff', .9 + .05 * Math.sin(t * 3.3 + ZX[z]))); P.luz.color.set(q.ac).lerp(col('#fff'), .55) }
  piso.material.uniforms.uOn.value.set(1, 1, 1);
  for (const [hz, i] of HACES) { hz.rotation.z = .16 * Math.sin(t * .35 + i * 1.3); hz.rotation.x = .22 + .1 * Math.sin(t * .27 + i * .7) }
  contraR.color.set(sa.alerta ? '#ff7a1a' : '#ff3a2e'); contraR.intensity = sa.alerta ? 2.4 + 1.2 * Math.sin(t * 9) : 1.5;
  for (const n in ANC) ANC[n].on = false;
  for (const v of VIVAS) {
    const s = v.s; v.g.visible = t >= s.a - (s.pre ?? .05) && t < s.b + (s.post ?? .6); if (!v.g.visible) continue;
    for (const e of v.E) { const o = e.o, p = k(t, e.t0, e.d); let on = t >= e.t0 - 1e-6, sc = 1;
      if (e.fx === 'pop') sc = Math.max(.001, eb(p));
      else if (e.fx === 'sale') o.position.y = e.y - (1 - eo(p)) * (e.hh || 3);
      else if (e.fx === 'cae') o.position.y = e.y + (1 - rebote(p)) * (e.hh || 6);
      else if (e.fx === 'lado') o.position.x = e.x + (1 - eo(p)) * e.dx;
      if (e.out != null) { const q = k(t, e.out, .28); sc *= Math.max(.001, 1 - ei(q)); if (q >= 1) on = false }
      o.visible = on; o.scale.copy(e.sc).multiplyScalar(sc); }
    v.u(t);
  }
};

// ---------- cámara: grúa por claves + zambullidas ----------
const CAMK = CFG.CAM;                                   // [t, [x, y, z], [tx, ty, tz], fov, curva]
const V3 = new THREE.Vector3(), VA = new THREE.Vector3(), VB = new THREE.Vector3(), E1 = new THREE.Euler(), Q1 = new THREE.Quaternion();
const claves = t => {
  if (t <= CAMK[0][0]) return [CAMK[0][1], CAMK[0][2], CAMK[0][3]];
  for (let i = 1; i < CAMK.length; i++) if (t < CAMK[i][0]) { const A = CAMK[i - 1], B = CAMK[i], p = (CURVA[B[4]] || eio)((t - A[0]) / (B[0] - A[0])); return [A[1].map((v, j) => mix(v, B[1][j], p)), A[2].map((v, j) => mix(v, B[2][j], p)), mix(A[3], B[3], p)] }
  const Z = CAMK[CAMK.length - 1]; return [Z[1], Z[2], Z[3]];
};
const DFOV = 40, D1 = (SH / 2) / Math.tan(DFOV * Math.PI / 360), PRE = .55;
const pose = (c, t, quieto = 0) => {      // pose de la grúa en t (con respiración de cámara en mano)
  const [p, l, f] = claves(t); c.position.set(...p); c.up.set(0, 1, 0); c.lookAt(l[0], l[1], l[2]);
  const m = .0028 * (1 - quieto); E1.set(m * ruido(t * 1.2, 1), m * ruido(t * 1.05, 2), m * .5 * ruido(t * .9, 3)); c.quaternion.multiply(Q1.setFromEuler(E1));
  c.fov = f; c.updateProjectionMatrix(); c.updateMatrixWorld();
};
const zamb = t => CFG.DIVES.find(d => t >= d.tc - d.d - PRE - 1e-6 && t < d.tc - 1e-6);

// ---------- posproceso ----------
const RT0 = new THREE.WebGLRenderTarget(W, H, { samples: 4, type: THREE.HalfFloatType });
const RT1 = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, depthBuffer: false });
const VS = 'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}';
const COPIA = new FullScreenQuad(new THREE.ShaderMaterial({ uniforms: { tD: { value: RT0.texture } }, vertexShader: VS, depthTest: false, depthWrite: false, toneMapped: false, fragmentShader: 'uniform sampler2D tD;varying vec2 vUv;void main(){vec3 c=texture2D(tD,vUv).rgb;if(!(c.r==c.r)||!(c.g==c.g)||!(c.b==c.b))c=vec3(0.);gl_FragColor=vec4(clamp(c,0.,60.),1.);}' }));
const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), .34, .5, 1.12);
const FINAL = new FullScreenQuad(new THREE.ShaderMaterial({
  uniforms: { tD: { value: RT1.texture }, uT: { value: 0 }, uCA: { value: .0012 }, uVin: { value: .5 }, uGr: { value: .035 } }, vertexShader: VS, depthTest: false, depthWrite: false,
  fragmentShader: `uniform sampler2D tD;uniform float uT,uCA,uVin,uGr;varying vec2 vUv;
  float hs(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
  void main(){vec2 c=vUv-.5;vec2 q=c*vec2(.5625,1.);float r2=dot(q,q)*4.;vec2 off=c*uCA*(.5+r2*2.);
   vec3 col=vec3(texture2D(tD,vUv+off).r,texture2D(tD,vUv).g,texture2D(tD,vUv-off).b);
   col*=1.-uVin*smoothstep(.3,1.3,r2);
   float l=dot(col,vec3(.2126,.7152,.0722));col=mix(vec3(l),col,1.1);
   gl_FragColor=vec4(max(col,0.),1.);
   #include <tonemapping_fragment>
   #include <colorspace_fragment>
   float g=hs(gl_FragCoord.xy+fract(uT*7.13)*vec2(311.,197.))-.5;gl_FragColor.rgb+=g*uGr*(1.-.6*dot(gl_FragColor.rgb,vec3(.333)));}`,
}));

// ---------- capa DOM: cinta del canal + rótulos (todo función pura de t; nada se desvanece) ----------
const S0 = CFG.S0;
const ROT = [...document.querySelectorAll('.r')].map(e => ({ e, a: +e.dataset.a, b: +e.dataset.b, fx: e.dataset.fx || 'golpe', d: +(e.dataset.d || .18), pin: e.dataset.pin || null, tr: e.dataset.tr || '', w: e.querySelector('.tl>span:last-child') }));
const NUM = [...document.querySelectorAll('[data-n]')].map(e => [e, JSON.parse(e.dataset.n), e.dataset.pre || '', e.dataset.suf || '']);
const CAPS = [...document.querySelectorAll('.cp')].map(e => [e, +e.dataset.a, +e.dataset.b]);
const TICK = document.querySelector('.tick .mv'), VIVO = document.querySelector('.vivo i');
const kfn = (t, K_) => { if (t <= K_[0][0]) return K_[0][1]; for (let i = 1; i < K_.length; i++) if (t < K_[i][0]) { const A = K_[i - 1], B = K_[i]; return mix(A[1], B[1], eo((t - A[0]) / (B[0] - A[0]))) } return K_[K_.length - 1][1] };
const capas = t => {
  for (const [e, K_, pre, suf] of NUM) { const s = pre + String(Math.round(kfn(t, K_))) + suf; if (e.textContent !== s) e.textContent = s }
  for (const [e, a, b] of CAPS) { const on = t >= a - 1e-6 && t < b - 1e-6; e.style.visibility = on ? 'visible' : 'hidden'; if (on) e.style.clipPath = `inset(0 ${(100 - 100 * eo(k(t, a, .22))).toFixed(1)}% 0 0)` }
  if (TICK) TICK.style.transform = `translateX(${(-t * 118).toFixed(1)}px)`;
  if (VIVO) VIVO.style.visibility = Math.floor(t * 1.6) % 2 ? 'hidden' : 'visible';
  for (const r of ROT) {
    const e = r.e; if (t < r.a - 1e-6 || t >= r.b - 1e-6) { e.style.visibility = 'hidden'; continue }
    let tr = r.tr, clip = '';
    if (r.pin) { const A = ANC[r.pin]; if (!A || !A.on) { e.style.visibility = 'hidden'; continue } V3.copy(A).project(cam); if (V3.z > 1) { e.style.visibility = 'hidden'; continue }
      tr = `translate(${((V3.x + 1) / 2 * W).toFixed(1)}px,${((1 - V3.y) / 2 * H).toFixed(1)}px) translate(-50%,-100%) ` + tr }
    e.style.visibility = 'visible';
    const p = k(t, r.a, r.d), q = k(t, r.b - .16, .16);
    if (r.fx === 'golpe') { const g = ` scale(${(1 + (1 - eo(p)) * .5).toFixed(4)}) rotate(${((1 - eo(p)) * -4).toFixed(2)}deg)`; if (r.w) r.w.style.transform = g; else tr += g }
    else if (r.fx === 'barre') clip = `inset(-40px ${(100 - 100 * eo(p)).toFixed(2)}% -40px -40px)`;
    else if (r.fx === 'sube') { clip = `inset(-40px -40px ${(100 - 100 * eo(p)).toFixed(2)}% -40px)`; tr += ` translateY(${((1 - eo(p)) * 50).toFixed(1)}px)` }
    else if (r.fx === 'lado') tr += ` translateX(${((1 - eo(p)) * -1100).toFixed(1)}px)`;
    if (q > 0) clip = `inset(-40px -40px -40px ${(ei(q) * 104).toFixed(2)}%)`;      // sale por barrido, nunca por opacidad
    e.style.transform = tr; e.style.clipPath = clip || 'none';
  }
};

// ---------- cuadro ----------
const cuadro = t => {
  if (window.__perdido || ren.getContext().isContextLost()) throw new Error('contexto WebGL perdido');
  mundo(t);
  const d = zamb(t); let rect = null;
  if (d) {
    const zx = ZX[d.z], t1 = d.tc - d.d, D0 = D1 / (d.s0 || .5);
    VB.set(zx, SY, SZ + D0);
    if (t < t1) {                                  // se cuadra frente a la pantalla
      pose(cam, t); const p = eio(k(t, t1 - PRE, PRE)); const [pp, l] = claves(t);
      VA.set(...pp).lerp(VB, p); V3.set(...l).lerp(new THREE.Vector3(zx, SY, SZ), p);
      cam.position.copy(VA); cam.up.set(0, 1, 0); cam.lookAt(V3); cam.fov = mix(cam.fov, DFOV, p); cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    } else {                                       // zambullida: la pantalla crece hasta llenar el cuadro (escala exponencial que acelera)
      const q = Math.pow(k(t, t1, d.d), 1.7), dist = D0 * Math.pow(D1 / D0, q);
      cam.position.set(zx, SY, SZ + dist); cam.quaternion.identity(); cam.fov = DFOV; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
      const hh = Math.min(H, Math.round(H * D1 / dist / 2) * 2), ww = Math.min(W, Math.round(hh * AS / 2) * 2); rect = [(W - ww) / 2, (H - hh) / 2, ww, hh];
    }
  } else pose(cam, t);
  // la luz clave sigue al punto que mira la cámara
  cam.getWorldDirection(V3); const tx = cl(cam.position.x + V3.x * 12, ZX.I - 4, ZX.D + 4);
  clave.target.position.set(tx, 1, 0); clave.position.set(tx - 7, 16, 13); contraA.target.position.set(tx, 2, 0); contraA.position.set(tx - 12, 9, -8); contraR.target.position.set(tx, 2, 0); contraR.position.set(tx + 12, 7, -7);
  clave.target.updateMatrixWorld(); contraA.target.updateMatrixWorld(); contraR.target.updateMatrixWorld();
  piso.material.uniforms.uCam.value.copy(cam.position);
  capas(t);
  RT0.viewport.set(0, 0, W, H); RT0.scissorTest = false;
  ren.setRenderTarget(RT0); ren.clear(); ren.render(scene, cam);
  if (rect) {                                      // dentro de la pantalla: el primer cuadro de la sección siguiente
    mundo(d.tc + 1e-4); pose(cam2, d.tc);
    cam2.getWorldDirection(V3); const tx2 = cl(cam2.position.x + V3.x * 12, ZX.I - 4, ZX.D + 4);
    clave.target.position.set(tx2, 1, 0); clave.position.set(tx2 - 7, 16, 13); contraA.target.position.set(tx2, 2, 0); contraA.position.set(tx2 - 12, 9, -8); contraR.target.position.set(tx2, 2, 0); contraR.position.set(tx2 + 12, 7, -7);
    clave.target.updateMatrixWorld(); contraA.target.updateMatrixWorld(); contraR.target.updateMatrixWorld();
    piso.material.uniforms.uCam.value.copy(cam2.position);
    RT0.viewport.set(...rect); RT0.scissor.set(...rect); RT0.scissorTest = true;
    ren.setRenderTarget(RT0); ren.clear(); ren.render(scene, cam2);
    RT0.viewport.set(0, 0, W, H); RT0.scissorTest = false;
  }
  ren.setRenderTarget(RT1); COPIA.render(ren);
  bloom.render(ren, null, RT1, 0, false);
  FINAL.material.uniforms.uT.value = t;
  ren.setRenderTarget(null); FINAL.render(ren);
};
window.__dir = { scene, cam, ren, K, VIVAS, bloom };
window.__seek = s => { const t = S0 + s; window.__T = t; cuadro(t) };
window.__seek(0);
window.__c3ok();
