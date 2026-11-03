// Runtime 3D del estilo «Madrugada» (lo incrusta madrugada.py en cada página; no se carga suelto).
// Cuarto de programador a escala real, de noche: la luz fría del monitor es la fuente principal; ventana con la ciudad
// que amanece, reloj de escritorio, tazas que se acumulan, polvo en suspensión y la silueta del dev (sin rostro).
// Cámara en perspectiva con profundidad de campo (BokehPass) y grano + viñeta en un pase final.
// Todo depende del tiempo GLOBAL t (segundos del video final) y de la configuración del episodio ESC, así el último
// cuadro de una página es idéntico al primero de la siguiente.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

const CFG = window.MAD, ESC = CFG.ESC;
await Promise.all(['500 40px "IBM Plex Mono"', '600 40px "IBM Plex Mono"'].map(f => document.fonts.load(f)));
await document.fonts.ready;

const W = 1080, H = 1920;
const ren = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
ren.setPixelRatio(location.hash.includes('preview') ? .75 : CFG.PR);
ren.setSize(W, H);
ren.shadowMap.enabled = true;
ren.shadowMap.type = THREE.PCFSoftShadowMap;
ren.toneMapping = THREE.ACESFilmicToneMapping;
ren.toneMappingExposure = 1.15;
document.getElementById('c3').appendChild(ren.domElement);
ren.domElement.addEventListener('webglcontextlost', () => { window.__perdido = true });

const scene = new THREE.Scene();
scene.background = new THREE.Color('#05070b');
scene.fog = new THREE.FogExp2('#05070b', .09);
const cam = new THREE.PerspectiveCamera(40, W / H, .02, 40);

// ---------- tiempo ----------
const k = (t, a, d) => Math.min(1, Math.max(0, (t - a) / d));
const eo = p => 1 - Math.pow(1 - p, 3);
const eio = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
const h = i => { const x = Math.sin(i * 12.9898 + 4.1) * 43758.5453; return x - Math.floor(x) };
// interpolación por llaves [[t, v], [t, v, dur], …] (v número o arreglo)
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
const box = (w, hh, d, mt, x, y, z) => { const g = new THREE.BoxGeometry(w, hh, d); const m = new THREE.Mesh(g, mt); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; scene.add(m); return m };
const lienzo = (w, hh) => { const c = document.createElement('canvas'); c.width = w; c.height = hh; const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; return { c, g: c.getContext('2d'), tex } };

// ---------- cuarto ----------
const MURO = std('#2a2f38', .95), PISO = std('#1d1f24', .8), MADERA = std('#3a3029', .7), NEGRO = std('#0b0c0f', .5, .2);
box(8, .02, 8, PISO, 0, -.01, 0);
// muro del fondo con hueco de ventana (x .95–1.85, y .95–2.15)
box(2.55, 3, .1, MURO, -.325, 1.5, -1.5);           // izquierda del hueco
box(1.3, 3, .1, MURO, 2.5, 1.5, -1.5);              // derecha
box(.9, .95, .1, MURO, 1.4, .475, -1.5);            // abajo
box(.9, .85, .1, MURO, 1.4, 2.575, -1.5);           // arriba
box(.1, 3, 6, MURO, -1.6, 1.5, 1.4);                // muro izquierdo
// marco de la ventana
const MARCO = std('#15171b', .6);
box(.94, .04, .14, MARCO, 1.4, .95, -1.47); box(.94, .04, .14, MARCO, 1.4, 2.15, -1.47);
box(.04, 1.24, .14, MARCO, .95, 1.55, -1.47); box(.04, 1.24, .14, MARCO, 1.85, 1.55, -1.47); box(.025, 1.2, .1, MARCO, 1.4, 1.55, -1.47);
// cielo + ciudad (lienzo que cambia con el amanecer)
const CIELO = lienzo(512, 680);
const vidrio = new THREE.Mesh(new THREE.PlaneGeometry(.9, 1.2), new THREE.MeshBasicMaterial({ map: CIELO.tex, fog: false }));
vidrio.position.set(1.4, 1.55, -1.56); scene.add(vidrio);
const EDIF = [...Array(16)].map((_, i) => ({ x: i * 34 - 10, w: 26 + h(i) * 26, hh: 140 + h(i + 9) * 300 }));
const VENT = [];
EDIF.forEach((e, i) => { for (let y = 680 - e.hh + 14; y < 670; y += 18) for (let x = e.x + 5; x < e.x + e.w - 6; x += 11) if (h(x * 3.1 + y) > .55) VENT.push({ x, y, apaga: 4 + h(x + y * 7) * 90 }) });
const pintaCielo = (t, amanecer) => {
  const { g } = CIELO, a = amanecer;
  const gr = g.createLinearGradient(0, 0, 0, 680);
  gr.addColorStop(0, `rgb(${6 + 30 * a},${10 + 48 * a},${24 + 80 * a})`);
  gr.addColorStop(.62, `rgb(${12 + 70 * a},${18 + 70 * a},${38 + 80 * a})`);
  gr.addColorStop(1, `rgb(${20 + 200 * a},${22 + 110 * a},${40 + 50 * a})`);
  g.fillStyle = gr; g.fillRect(0, 0, 512, 680);
  // estrellas que se apagan
  g.fillStyle = `rgba(220,230,255,${.7 * (1 - a)})`;
  for (let i = 0; i < 40; i++) g.fillRect(h(i) * 512, h(i + 40) * 300, 2, 2);
  for (const e of EDIF) { g.fillStyle = `rgb(${8 + 18 * a},${9 + 20 * a},${14 + 26 * a})`; g.fillRect(e.x, 680 - e.hh, e.w, e.hh) }
  g.fillStyle = '#e8c27a';
  for (const v of VENT) if (t < v.apaga) g.fillRect(v.x, v.y, 6, 9);
  CIELO.tex.needsUpdate = true;
};
// repisa con libros sobre el escritorio
box(1.1, .03, .24, MADERA, -.5, 1.72, -1.33);
for (let i = 0; i < 14; i++) { const w = .03 + h(i) * .03, hh = .18 + h(i + 3) * .1; box(w, hh, .17, std(['#30343c', '#3c3530', '#2a3330', '#3a2f33'][i % 4], .9), -.98 + i * .055, 1.735 + hh / 2, -1.33) }

// ---------- escritorio ----------
box(1.7, .045, .72, MADERA, 0, .74, -.92);
for (const [x, z] of [[-.8, -.6], [.8, -.6], [-.8, -1.24], [.8, -1.24]]) box(.045, .72, .045, NEGRO, x, .36, z);
// monitor
box(.07, .3, .05, NEGRO, 0, .9, -1.16); box(.26, .015, .2, NEGRO, 0, .77, -1.14);
box(.68, .41, .03, NEGRO, 0, 1.08, -1.13);
const PANT = lienzo(1024, 600);
const pantMat = new THREE.MeshBasicMaterial({ map: PANT.tex, toneMapped: false });
const pantalla = new THREE.Mesh(new THREE.PlaneGeometry(.64, .375), pantMat);
pantalla.position.set(0, 1.08, -1.113); scene.add(pantalla);
// teclado (teclas instanciadas) y ratón
box(.46, .018, .15, std('#16181c', .5), 0, .772, -.72);
const tecla = new THREE.InstancedMesh(new THREE.BoxGeometry(.026, .01, .026), std('#22252b', .55), 60);
{ const m = new THREE.Matrix4(); let n = 0; for (let r = 0; r < 4; r++) for (let c = 0; c < 15; c++) { m.setPosition(-.2 + c * .0286, .785, -.775 + r * .031); tecla.setMatrixAt(n++, m) } }
tecla.castShadow = tecla.receiveShadow = true; scene.add(tecla);
box(.06, .022, .1, std('#16181c', .45), .34, .773, -.72);
// lámpara apagada
box(.12, .02, .12, NEGRO, -.68, .77, -1.12); box(.018, .42, .018, NEGRO, -.68, .98, -1.12);
const pantalla2 = new THREE.Mesh(new THREE.ConeGeometry(.09, .12, 18, 1, true), std('#1b1d22', .6)); pantalla2.position.set(-.62, 1.2, -1.08); pantalla2.rotation.z = -.6; scene.add(pantalla2);
// reloj digital de escritorio (rojo)
box(.2, .085, .07, NEGRO, .6, .7825, -1.02);
const RELOJ = lienzo(256, 100);
const caraReloj = new THREE.Mesh(new THREE.PlaneGeometry(.18, .07), new THREE.MeshBasicMaterial({ map: RELOJ.tex, toneMapped: false }));
caraReloj.position.set(.6, .7825, -.984); scene.add(caraReloj);
const relojLuz = new THREE.PointLight('#ff3b2f', .05, .6, 2); relojLuz.position.set(.6, .79, -.92); scene.add(relojLuz);
const hora = t => llaves(ESC.hora, t);   // minutos desde medianoche
const pintaReloj = (t, on) => {
  const { g } = RELOJ; g.fillStyle = '#050505'; g.fillRect(0, 0, 256, 100);
  const m = Math.floor(hora(t)), hh = Math.floor(m / 60) % 24, mm = m % 60;
  g.font = '600 78px "IBM Plex Mono"'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillStyle = '#2a0806'; g.fillText('88:88', 128, 54);
  g.fillStyle = '#ff3b2f'; g.shadowColor = '#ff3b2f'; g.shadowBlur = 14;
  g.fillText(`${String(hh).padStart(2, '0')}${on ? ':' : ' '}${String(mm).padStart(2, '0')}`, 128, 54); g.shadowBlur = 0;
  RELOJ.tex.needsUpdate = true;
};
// tazas (aparecen en ESC.tazas: [t, x, z])
const CER = std('#d9d6cf', .35), CAFE = std('#1a0f08', .2);
const TAZAS = ESC.tazas.map(([t0, x, z], i) => {
  const g = new THREE.Group();
  const c = new THREE.Mesh(new THREE.CylinderGeometry(.038, .033, .09, 22), CER); c.position.y = .045; c.castShadow = c.receiveShadow = true;
  const a = new THREE.Mesh(new THREE.TorusGeometry(.024, .007, 8, 16, Math.PI), CER); a.position.set(.04, .048, 0); a.rotation.z = -Math.PI / 2;
  const f = new THREE.Mesh(new THREE.CircleGeometry(.033, 18), CAFE); f.rotation.x = -Math.PI / 2; f.position.y = .075;
  g.add(c, a, f); g.position.set(x, .7625, z); g.rotation.y = h(i) * 6; scene.add(g);
  return [g, t0];
});

// ---------- silla y silueta ----------
const SIL = std('#07080a', 1), SILLA = std('#0e0f12', .7);
box(.5, .06, .48, SILLA, 0, .48, -.08); box(.48, .62, .05, SILLA, 0, .86, .16); box(.05, .45, .05, SILLA, 0, .23, -.08);
const dev = new THREE.Group(); scene.add(dev);
const parte = (g, mt, x, y, z, rx = 0) => { const m = new THREE.Mesh(g, mt); m.position.set(x, y, z); m.rotation.x = rx; m.castShadow = true; dev.add(m); return m };
const torso = parte(new THREE.CapsuleGeometry(.17, .38, 6, 16), SIL, 0, .86, -.06, -.18); torso.scale.set(1.15, 1, .7);
parte(new THREE.CapsuleGeometry(.06, .2, 4, 10), SIL, 0, 1.15, -.14);                       // cuello
const cabeza = parte(new THREE.SphereGeometry(.105, 24, 18), SIL, 0, 1.3, -.2); cabeza.scale.set(.92, 1.08, 1);
for (const s of [-1, 1]) {
  const b = parte(new THREE.CapsuleGeometry(.045, .26, 4, 10), SIL, s * .22, .9, -.22, -.9);   // brazo
  b.rotation.z = s * .12;
  parte(new THREE.CapsuleGeometry(.038, .26, 4, 10), SIL, s * .14, .8, -.5, -1.45);            // antebrazo hacia el teclado
}
{ const hb = parte(new THREE.CapsuleGeometry(.07, .3, 4, 12), SIL, 0, 1.06, -.1); hb.rotation.z = Math.PI / 2; hb.scale.set(1, 1, .8) }  // hombros
const cabezaY = t => llaves(ESC.cabeza, t);   // cuánto se hunde la cabeza (cansancio)

// ---------- luces ----------
scene.add(new THREE.HemisphereLight('#3a4a6a', '#0a0b0e', .5));
const monLuz = new THREE.SpotLight('#a9c8ff', 9, 6, 1.2, 1, 1.4);
monLuz.position.set(0, 1.08, -1.05); monLuz.target.position.set(0, 1.0, .8);
monLuz.castShadow = true; monLuz.shadow.mapSize.set(1024, 1024); monLuz.shadow.bias = -.0004; monLuz.shadow.radius = 6;
scene.add(monLuz, monLuz.target);
const monRelleno = new THREE.PointLight('#8fb4ff', 1.6, 2.2, 1.6); monRelleno.position.set(0, 1.0, -.85); scene.add(monRelleno);
const luna = new THREE.DirectionalLight('#6d86b8', .35); luna.position.set(2.6, 2.2, -3.2); luna.target.position.set(0, .8, 0);
luna.castShadow = true; luna.shadow.mapSize.set(1024, 1024); luna.shadow.camera.left = -3; luna.shadow.camera.right = 3; luna.shadow.camera.top = 3; luna.shadow.camera.bottom = -3;
scene.add(luna, luna.target);
const contra = new THREE.PointLight('#5a72a8', .9, 3, 1.5); contra.position.set(.4, 1.9, .9); scene.add(contra);

// ---------- polvo ----------
const NP = 900, pg = new THREE.BufferGeometry(), pp = new Float32Array(NP * 3);
pg.setAttribute('position', new THREE.BufferAttribute(pp, 3));
const polvo = new THREE.Points(pg, new THREE.PointsMaterial({ color: '#c9dcff', size: .0022, transparent: true, opacity: .55, depthWrite: false, blending: THREE.AdditiveBlending }));
scene.add(polvo);
const muevePolvo = t => {
  for (let i = 0; i < NP; i++) {
    const y = ((((h(i + 5) * 1.6 + t * (.004 + h(i) * .01)) % 1.6) + 1.6) % 1.6) + .5;
    pp[i * 3] = (h(i) - .5) * 1.9 + Math.sin(t * .23 + i) * .04;
    pp[i * 3 + 1] = y;
    pp[i * 3 + 2] = -1.05 + h(i + 2) * 2.1 + Math.cos(t * .17 + i * 1.7) * .04;
  }
  pg.attributes.position.needsUpdate = true;
};

// ---------- pantalla: chat con la IA que no para de generar ----------
const CODIGO = ESC.codigo;
const COL = { k: '#c792ea', s: '#c3e88d', f: '#82aaff', c: '#5c6773', n: '#f78c6c', p: '#c8d3f5' };
const colorea = l => /^\s*\/\//.test(l) ? COL.c : /^\s*(export|import|const|function|return|if|for|await|async|type|interface)\b/.test(l) ? COL.k : /['"`]/.test(l) ? COL.s : /\(/.test(l) ? COL.f : COL.p;
const lineasEn = t => {
  // reconstruye todo el historial hasta t (determinista): mensajes del usuario tecleados, respuestas en streaming
  const L = []; let gen = 0;
  ESC.chat.forEach(([t0, quien, txt], i) => {
    if (t < t0) return;
    const fin = i + 1 < ESC.chat.length ? ESC.chat[i + 1][0] : 1e9;
    if (quien === 'yo') {
      const n = Math.min(txt.length, Math.floor((t - t0) * 20));
      L.push({ t: '› ' + txt.slice(0, n) + (n < txt.length && (t * 2 % 1) < .5 ? '▍' : ''), c: '#ffffff', b: 1 });
      L.push({ t: '', c: '#000' });
    } else {
      const vel = ESC.vel || 9, n = Math.floor((Math.min(t, fin) - t0) * vel);
      for (let j = 0; j < n; j++) { const l = CODIGO[(i * 17 + j) % CODIGO.length]; L.push({ t: l, c: colorea(l) }); gen++ }
      if (t < fin) L.push({ t: '▍', c: '#a9c8ff' });
      L.push({ t: '', c: '#000' });
    }
  });
  return { L, gen };
};
const pintaPantalla = (t, on) => {
  const { g } = PANT;
  if (!on) { g.fillStyle = '#020203'; g.fillRect(0, 0, 1024, 600); PANT.tex.needsUpdate = true; return }
  g.fillStyle = '#0c1018'; g.fillRect(0, 0, 1024, 600);
  g.fillStyle = '#141a26'; g.fillRect(0, 0, 1024, 44);
  g.font = '600 22px "IBM Plex Mono"'; g.textBaseline = 'middle';
  g.fillStyle = '#d97757'; g.fillRect(22, 15, 14, 14);
  g.fillStyle = '#c8d3f5'; g.fillText('claude · sesión', 48, 23);
  const { L, gen } = lineasEn(t);
  g.textAlign = 'right'; g.fillStyle = '#7f8ba3'; g.fillText(t < ESC.apaga ? 'generando' + '.'.repeat(1 + Math.floor(t * 2) % 3) : '', 1000, 23); g.textAlign = 'left';
  const alto = 25, vis = Math.floor((600 - 64) / alto), ini = Math.max(0, L.length - vis);
  g.font = '500 20px "IBM Plex Mono"';
  L.slice(ini).forEach((l, i) => { g.fillStyle = l.c; g.font = l.b ? '600 21px "IBM Plex Mono"' : '500 20px "IBM Plex Mono"'; g.fillText(l.t, 24, 66 + i * alto) });
  PANT.tex.needsUpdate = true;
};

// ---------- posproceso: profundidad de campo + grano + viñeta ----------
const comp = new EffectComposer(ren);
comp.setPixelRatio(ren.getPixelRatio()); comp.setSize(W, H);
comp.addPass(new RenderPass(scene, cam));
const bokeh = new BokehPass(scene, cam, { focus: 1.5, aperture: .006, maxblur: .012 });
comp.addPass(bokeh);
comp.addPass(new OutputPass());
const grano = new ShaderPass({
  uniforms: { tDiffuse: { value: null }, uT: { value: 0 }, uG: { value: .07 } },
  vertexShader: 'varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: `uniform sampler2D tDiffuse;uniform float uT,uG;varying vec2 vUv;
    float r(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+uT*7.13)*43758.5453);}
    void main(){vec4 c=texture2D(tDiffuse,vUv);vec2 q=vUv-.5;q.x*=.62;float v=smoothstep(.75,.18,length(q));
    c.rgb*=mix(.38,1.,v);c.rgb+=(r(vUv*vec2(1080.,1920.))-.5)*uG;gl_FragColor=c;}`,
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
  const on = t < ESC.apaga;
  // la pantalla «parpadea» dos veces al apagarse (cambio de luz dentro de la escena, no un fundido de imagen)
  const parp = t >= ESC.apaga - .18 && t < ESC.apaga && ((t - ESC.apaga + .18) * 22 % 2) < 1;
  const luz = on && !parp ? 1 : 0;
  const am = llaves(ESC.amanecer, t);
  pintaCielo(t, am); pintaReloj(t, (t % 1) < .6); pintaPantalla(t, luz > 0);
  monLuz.intensity = 9 * luz; monRelleno.intensity = 1.6 * luz;
  luna.intensity = .35 + am * 1.4; luna.color.setRGB(.43 + am * .5, .52 + am * .25, .72 - am * .2);
  scene.fog.color.setRGB(.02 + am * .05, .027 + am * .05, .043 + am * .06); scene.background.copy(scene.fog.color);
  for (const [g, t0] of TAZAS) { const s = eo(k(t, t0, .35)); g.visible = s > 0; g.scale.set(1, Math.max(.001, s), 1) }
  const hy = cabezaY(t); cabeza.position.y = 1.3 - hy * .07; cabeza.position.z = -.2 - hy * .03; cabeza.rotation.x = hy * .35;
  dev.rotation.x = Math.sin(t * .9) * .006;   // respiración
  muevePolvo(t); polvo.material.opacity = .25 + .35 * luz;
  const c = camEn(t), tb = Math.sin(t * .37) * .006, tc = Math.cos(t * .29) * .005;  // cámara en mano, muy leve
  cam.position.set(c[0] + tb, c[1] + tc, c[2]); cam.fov = c[6]; cam.updateProjectionMatrix(); cam.lookAt(c[3], c[4], c[5]);
  bokeh.uniforms.focus.value = c[7]; bokeh.uniforms.aperture.value = c[8];
  grano.uniforms.uT.value = Math.floor(t * 30) / 30;
  comp.render();
};
window.__u3(CFG.S0);
window.__c3ok();
