// Mundo 3D de Archivo #09 · Therac-25 (1985–1987) en estilo «Cine» (cine.js). Lo incrusta archivo09-therac-cine.py.
// Cuerpo de una función async (K, THREE, T): T = tiempos de la voz (segundos del video final). Cada K.plano es un plano
// de cine con corte seco. Historia TRÁGICA: paleta de hospital fría (verdes y azules clínicos); el rojo es solo para la
// radiación y los golpes. Los pacientes nunca se ven de frente: silueta bajo la sábana, de espaldas o la camilla vacía.
const { plano, camara, orbita, P, k, cl, eo, ei, eio, eb, mix, kf, h, azar, ruido, hdr, mat, luzm, malla, caja, cil, bola, torno, grupo, lienzo, texto, pantalla,
  luces, foco, emisor, led, cable } = K;
const PI = Math.PI;
// el haz de cine.js hace pow(vY, 1.8): si la interpolación deja vY apenas negativo sale NaN y el bloom lo riega en una franja negra
const haz = (...a) => { const o = K.haz(...a); o.material.fragmentShader = o.material.fragmentShader.replace('pow(vY,1.8)', 'pow(clamp(vY,0.,1.),1.8)').replace('pow(abs(dot(normalize(vN),normalize(vV))),1.6)', 'pow(clamp(abs(dot(normalize(vN),normalize(vV))),0.,1.),1.6)'); return o };
const ROJO = '#ff2a1f', FOS = '#8dffbf', CIAN = '#5fd4ff', VERDE = '#3dff9a';
const SALA = { cielo: ['#020707', '#071513', '#010303'], niebla: ['#041010', .018], bloom: [.5, .5, .95], entorno: .45 };
const OSC = { cielo: ['#010304', '#03090a', '#010202'], niebla: ['#020707', .03], bloom: [.55, .5, .95], entorno: .7 };
const NEGRO = { cielo: ['#000000', '#020505', '#000000'], niebla: ['#010303', .04], bloom: [.6, .5, .9], entorno: .6 };

const de = (o, x, y, z) => { o.position.set(x, y, z); return o };
const gira = (o, x, y, z) => { o.rotation.set(x, y, z); return o };
const ns = o => { o.userData.ns = 1; return o };
const piso = (g, c = '#141c1b', s = 120, o = {}) => { const m = malla(new THREE.PlaneGeometry(s, s), mat(c, { rug: o.rug ?? .35, metal: o.metal ?? .3 })); m.rotation.x = -PI / 2; m.position.y = o.y || 0; g.add(m); return m };
// palo entre dos puntos (brazos, tubos)
const palo = (a, b, r, m) => { const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), c = cil(r, r, A.distanceTo(B), m, 0, 0, 0, 14);
  c.position.copy(A).add(B).multiplyScalar(.5); c.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.clone().sub(A).normalize()); return c };
// luz de hospital: clave blanca fría + contraluz verde azulado
const LUZ = (g, o = {}) => luces(g, { clave: [o.cc || '#d6ecff', o.ci ?? 2.1, o.cp || [5, 9, 7]], contra: [o.kc || '#2fd6c4', o.ki ?? 2.6, o.kp || [-7, 6, -8]],
  amb: [o.ac || '#1c3a3a', '#050707', o.ai ?? .5], sombra: o.sombra ?? 10, hacia: o.hacia || [0, 1.5, 0] });
// azulejo de hospital
const AZ = (rep = [4, 2], c1 = '#153230', c2 = '#091817') => lienzo(512, 512, (c, w, hh) => {
  c.fillStyle = c1; c.fillRect(0, 0, w, hh); const rr = azar(5);
  for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) { c.fillStyle = `rgba(255,255,255,${rr() * .04})`; c.fillRect(i * 64 + 3, j * 64 + 3, 58, 58) }
  c.strokeStyle = c2; c.lineWidth = 5; for (let i = 0; i <= 8; i++) { c.beginPath(); c.moveTo(i * 64, 0); c.lineTo(i * 64, hh); c.stroke(); c.beginPath(); c.moveTo(0, i * 64); c.lineTo(w, i * 64); c.stroke() }
}, { rep });
const M = {
  crema: mat('#d6d1c2', { rug: .42, metal: .1, capa: .3 }),
  viejo: mat('#bdb08c', { rug: .55, metal: .15 }),
  osc: mat('#1c2125', { metal: .7, rug: .35 }),
  acero: mat('#97a1ab', { metal: 1, rug: .26 }),
  cromo: mat('#dde2e8', { metal: 1, rug: .12 }),
  sab: mat('#9fc0ca', { rug: .92 }),
  colch: mat('#29474d', { rug: .8 }),
  sil: mat('#0a0d0f', { rug: .7, metal: .05 }),
  beige: mat('#cbc4ae', { rug: .55, metal: .05 }),
};

// ---------- haz de radiación (vértice arriba, apunta hacia −Y) ----------
const rayo = (L = 1.2, r = .34, sem = 91) => {
  const g = new THREE.Group();
  const hz = haz(ROJO, 1.4, L, r), nu = ns(cil(.025, .06, L, luzm('#ff6a4a', 3), 0, -L / 2, 0, 16));
  const ch = emisor({ n: 80, tipo: 'chispa', vida: .45, vel: [L * 1.6, L * 3], dir: [0, -1, 0], abre: .14, tam: [.03, .012], col: [[6, 1.1, .5], 0, [2, .2, .05]], estira: 1.3, semilla: sem });
  const pt = foco(g, '#ff3020', 0, 0, -L + .25, .25, 9, 1.6);
  const disco = ns(malla(new THREE.CircleGeometry(r * 1.15, 32), new THREE.MeshBasicMaterial({ color: hdr(ROJO, 2), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })));
  disco.rotation.x = -PI / 2; disco.position.y = -L + .015;
  g.add(hz, nu, ch, disco);
  g.u = (t, p) => { g.visible = p > .01; const f = p * (.86 + .14 * Math.sin(t * 61) * Math.sin(t * 23.7));
    hz.material.uniforms.uC.value.copy(hdr(ROJO, 2.0 * f)); nu.material.color.copy(hdr('#ff6a4a', 3.4 * f)); pt.intensity = 16 * f; disco.material.color.copy(hdr(ROJO, 1.7 * f)); ch.u(t); ch.visible = p > .3 };
  g.u(0, 0);
  return g;
};

// ---------- la máquina: estativo, brazo y cabezal sobre la camilla ----------
const therac = () => {
  const g = new THREE.Group(), cr = M.crema;
  g.add(caja(2.2, 5.4, 2.6, cr, 2.95, 2.7, 0, .3), caja(.04, 4.4, .5, mat('#2a8f86', { rug: .5 }), 1.84, 2.5, .6));
  g.add(caja(4.0, 1.35, 2.0, cr, 1.15, 4.72, 0, .3));
  const cab = grupo(0, 3.65, 0);
  cab.add(cil(.95, .95, 1.25, cr, 0, 0, 0, 48), cil(.98, .98, .1, M.osc, 0, -.62, 0, 48), caja(1.0, .42, 1.0, M.osc, 0, -.9, 0, .06));
  const ven = ns(caja(.46, .02, .46, luzm('#e8fff6', .7), 0, -1.115, 0)); cab.add(ven);
  g.add(cab);
  const tx = texto('THERAC-25', { f: 'anton', alto: .36, color: '#22343c', i: 1 }); tx.position.set(2.95, 4.05, 1.31); g.add(tx);
  g.add(caja(1.5, .9, .05, M.osc, 2.95, 1.7, 1.31, .03));
  for (let i = 0; i < 4; i++) { const l = led(i < 2 ? VERDE : '#ffb21e', .04, 3); l.position.set(2.5 + i * .3, 1.75, 1.34); g.add(l) }
  g.userData = { cab, ven, tx };
  return g;
};
const camilla = (o = {}) => {
  const g = new THREE.Group();
  g.add(cil(.32, .42, .78, M.acero, 0, .39, .4, 32), caja(1.05, .14, 4.2, M.osc, 0, .86, 0, .05), caja(.94, .12, 4.0, M.colch, 0, 1.0, 0, .05));
  if (o.paciente) {   // silueta bajo la sábana, la cabeza hacia el fondo
    const s = M.sab;
    g.add(caja(.62, .27, 1.35, s, 0, 1.19, -.3, .12), caja(.52, .21, 1.6, s, 0, 1.16, 1.0, .09), caja(.2, .16, .24, s, -.13, 1.28, 1.8, .06), caja(.2, .16, .24, s, .13, 1.28, 1.8, .06));
    g.add(caja(.62, .1, .42, mat('#c9dade', { rug: .9 }), 0, 1.11, -1.45, .05), bola(.19, M.sil, 0, 1.31, -1.3));
  }
  return g;
};
// sala de tratamiento completa
const sala = (g, o = {}) => {
  LUZ(g, { hacia: [0, 1.5, 0], ci: o.ci ?? 2.0, sombra: o.sombra ?? 9 });
  piso(g, '#18211f', 120, { rug: .3, metal: .3 });
  g.add(caja(16, 8, .3, mat('#fff', { map: AZ([5, 2.5]), rug: .35 }), 0, 4, -5.2), caja(.3, 8, 14, mat('#fff', { map: AZ([4.5, 2.5]), rug: .35 }), -5.6, 4, 0));
  for (const [x, z] of [[-2.2, -2.4], [2.2, -2.4], [-2.2, 2], [2.2, 2]]) g.add(caja(2.7, .1, .7, M.osc, x, 6.62, z), ns(caja(2.5, .04, .5, luzm('#d8fff1', 1.8), x, 6.56, z)));
  // láseres de alineación verdes (detalle de cualquier sala de radioterapia)
  g.add(ns(caja(.02, 5.5, .012, luzm(VERDE, 2.2), 0, 3, -5.03)), ns(caja(.012, .02, 9, luzm(VERDE, 2.2), -5.43, 1.32, 0)));
  // gabinete y estantes al fondo
  g.add(caja(1.6, 2.2, .6, M.crema, -4.0, 1.1, -4.7, .05), caja(1.6, .05, .6, M.osc, -4.0, 1.5, -4.7));
  // letrero «EN TRATAMIENTO» (se enciende con el haz)
  const sg = grupo(-2.4, 4.7, -5.0); sg.add(caja(2.6, .62, .14, M.osc, 0, 0, 0, .04));
  const st = texto('EN TRATAMIENTO', { f: 'mono', alto: .26, color: '#3a1210', i: 1 }); st.position.z = .08; st.renderOrder = 9; sg.add(st); g.add(sg);
  const T25 = therac(); g.add(T25);
  const ca = camilla({ paciente: o.paciente ?? true }); g.add(ca);
  const ra = rayo(2.52 - (o.paciente ?? true ? 1.33 : 1.08)); ra.position.y = 2.52; g.add(ra);
  const fl = foco(g, '#ff2a1f', 0, .2, 2.1, .9, 7, 1.5);
  return { T25, ca, ra, st, u: (t, p = 0) => { ra.u(t, p); fl.intensity = 22 * p * (.9 + .1 * Math.sin(t * 37)); st.material.color.copy(p > .05 ? hdr(ROJO, 1.6 + .3 * Math.sin(t * 9)) : hdr('#3a1210', 1));
    T25.userData.ven.material.color.copy(hdr('#e8fff6', p > .05 ? 0 : .7)) } };
};

// ---------- consola VT100 ----------
const pintaVT = (c, w, hh, lineas, o = {}) => {
  c.fillStyle = '#020a05'; c.fillRect(0, 0, w, hh);
  const px = o.px || 30; c.font = `700 ${px}px "JetBrains Mono"`; c.textBaseline = 'top';
  lineas.forEach((l, i) => { if (!l) return; const [s, col, inv] = Array.isArray(l) ? l : [l, FOS];
    const y = 30 + i * px * 1.34;
    if (inv) { c.fillStyle = col; c.fillRect(24, y - 4, c.measureText(s).width + 10, px * 1.22); c.fillStyle = '#020a05'; c.shadowBlur = 0; c.fillText(s, 29, y) }
    else { c.fillStyle = col; c.shadowColor = col; c.shadowBlur = 12; c.fillText(s, 29, y) } });
  c.shadowBlur = 0; c.fillStyle = 'rgba(0,0,0,.3)'; for (let y = 0; y < hh; y += 4) c.fillRect(0, y, w, 2);
  const gr = c.createRadialGradient(w / 2, hh / 2, hh * .3, w / 2, hh / 2, w * .72); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,.65)'); c.fillStyle = gr; c.fillRect(0, 0, w, hh);
};
// pantalla del tratamiento: tipo X|E, fila del cursor, listo, falla (MALFUNCTION 54), parpadeo
const forma = (o) => {
  const cur = n => (o.fila === n && o.bk ? '█' : ' ');
  const L = [
    'PATIENT NAME : ••••••••••',
    'TREATMENT MODE : FIX',
    ['BEAM TYPE : ' + o.tipo + cur(2), o.edita ? '#ffffff' : FOS, !!o.edita],
    'ENERGY (MeV) :  25',
    o.listo ? 'SYSTEM : BEAM READY' : 'SYSTEM : ' + cur(4),
    o.malf ? (o.bk ? ['MALFUNCTION 54', FOS, true] : ['MALFUNCTION 54', FOS]) : '',
    '',
    '               ACTUAL  PRESCR.',
    'UNIT RATE/MIN      0      200',
    'MONITOR UNITS      0      200',
    'TIME (MIN)      0.00     0.27',
    '',
    'COMMAND : ' + (o.fila === 12 && o.bk ? '█' : ''),
  ];
  return L;
};
const vt100 = (o = {}) => {
  const g = new THREE.Group(), be = M.beige;
  g.add(caja(1.3, 1.02, 1.15, be, 0, .63, -.12, .14), caja(1.12, .84, .06, M.osc, 0, .68, .46, .04), caja(.9, .12, .7, be, 0, .06, -.05, .04));
  const S = pantalla(.94, .7, o.px || 640, o.i ?? 1.45); S.m.position.set(0, .68, .495); g.add(S.m);
  const kb = grupo(0, 0, .98); kb.add(caja(1.38, .07, .5, be, 0, .035, 0, .03));
  const geo = new K.RoundedBoxGeometry(.074, .05, .074, 2, .012), im = new THREE.InstancedMesh(geo, mat('#3b3832', { rug: .6 }), 56); kb.add(im); g.add(kb);
  const M4 = new THREE.Matrix4();
  // teclas(t, [[t, índice], …]): cada pulsación hunde la tecla 0.09 s
  g.teclas = (t, lista = []) => { for (let n = 0; n < 56; n++) { const i = n % 14, j = Math.floor(n / 14); let dy = 0;
    for (const [tp, ix] of lista) if (ix === n && t >= tp && t < tp + .09) dy = -.032;
    M4.makeTranslation(-.553 + i * .085, .095 + dy, -.15 + j * .095); im.setMatrixAt(n, M4) } im.instanceMatrix.needsUpdate = true };
  g.teclas(0);
  g.userData = { S, kb };
  return g;
};
// circuito cerrado: otra escena (la sala) que se dibuja en una textura
const cctv = (w, hh, o = {}) => {
  const rt = new THREE.WebGLRenderTarget(Math.round(480 * w / hh), 480, { samples: 2 }); rt.texture.colorSpace = THREE.SRGBColorSpace;   // LDR: un NaN/Inf del haz no puede contaminar el bloom
  const sc = new THREE.Scene(); sc.background = new THREE.Color('#020606'); sc.environment = K.scene.environment; sc.fog = new THREE.FogExp2('#041010', .02);
  const c2 = new THREE.PerspectiveCamera(o.fov || 58, w / hh, .05, 200);
  const m = ns(malla(new THREE.PlaneGeometry(w, hh), new THREE.MeshBasicMaterial({ map: rt.texture, color: hdr('#d8fff0', 1.25) })));
  const ov = ns(malla(new THREE.PlaneGeometry(w, hh), new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, map: lienzo(512, 384, (c, W_, H_) => {
    c.fillStyle = 'rgba(0,0,0,.32)'; for (let y = 0; y < H_; y += 3) c.fillRect(0, y, W_, 1.4);
    const gr = c.createRadialGradient(W_ / 2, H_ / 2, H_ * .3, W_ / 2, H_ / 2, W_ * .66); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,.7)'); c.fillStyle = gr; c.fillRect(0, 0, W_, H_);
    c.font = '700 22px "JetBrains Mono"'; c.fillStyle = '#e8fff4'; c.fillText('CAM 1 · SALA 2', 22, 36) }) })));
  ov.position.z = .004; ov.renderOrder = 9;
  const pan = grupo(0, 0, 0, m, ov);
  return { sc, c2, pan, u: () => { const ren = window.__cine && window.__cine.ren; if (!ren) return; const ant = ren.getRenderTarget(); ren.setRenderTarget(rt); ren.clear(); ren.render(sc, c2); ren.setRenderTarget(ant) } };
};
// la operadora de espaldas: solo silueta
const operadora = () => {
  const g = new THREE.Group(), s = M.sil;
  g.add(caja(.6, .78, .36, s, 0, 1.47, 0, .16), caja(.76, .2, .36, s, 0, 1.8, 0, .1), cil(.08, .09, .18, s, 0, 1.96, 0), bola(.2, s, 0, 2.18, 0), bola(.11, s, 0, 2.27, .17));
  for (const sx of [-1, 1]) g.add(palo([sx * .34, 1.8, 0], [sx * .33, 1.4, -.36], .07, s), palo([sx * .33, 1.4, -.36], [sx * .17, 1.16, -.82], .06, s), bola(.065, s, sx * .17, 1.15, -.84));
  g.add(caja(.62, .08, .6, M.osc, 0, .98, .05), caja(.6, .75, .08, M.osc, 0, 1.4, .34, .03), cil(.05, .05, .9, M.acero, 0, .5, .05));
  return g;
};
// puesto de control: escritorio, VT100 y el monitor del circuito cerrado arriba
const consola = (g, o = {}) => {
  LUZ(g, { ci: .9, ki: 2.4, ai: .32, hacia: [0, 1.6, 0], sombra: 6, cp: [3, 6, 5], kp: [-5, 4, -6] });
  piso(g, '#0d1212', 60, { rug: .5, metal: .3 });
  g.add(caja(12, 6, .3, mat('#fff', { map: AZ([4, 2], '#0f1f1e', '#071010'), rug: .45 }), 0, 3, -2.2));
  const des = mat('#2c3236', { metal: .5, rug: .45 });
  g.add(caja(3.8, .08, 1.7, des, 0, 1.01, .2, .02), caja(3.7, 1.0, .06, M.osc, 0, .5, -.62));
  const vt = vt100(); vt.position.set(0, 1.05, 0); g.add(vt);
  g.add(caja(1.9, 2.35, 1.0, M.osc, .1, 1.175, -1.2, .04));
  for (let i = 0; i < 5; i++) { const l = led(i % 2 ? VERDE : '#ffb21e', .03, 3); l.position.set(-.55 + i * .22, 2.0, -.69); g.add(l) }
  g.add(caja(1.55, 1.18, 1.0, mat('#25292d', { metal: .4, rug: .4 }), .1, 2.94, -1.15, .08), caja(1.36, 1.0, .03, M.sil, .1, 2.94, -.64));
  const tv = cctv(1.24, .93); tv.pan.position.set(.1, 2.94, -.62); g.add(tv.pan);
  const sa = sala(tv.sc, { sombra: 0, ci: 2.3 }); tv.c2.position.set(-3.6, 5.6, 4.6); tv.c2.lookAt(.2, 1.6, 0);
  // otra pantalla y papeles a los lados
  g.add(gira(caja(.9, .02, 1.2, mat('#d9d4c4', { rug: .9 }), 1.35, 1.06, .35), 0, .25, 0), gira(caja(.9, .02, 1.2, mat('#c9c3b2', { rug: .9 }), 1.4, 1.075, .38), 0, .1, 0));
  const lp = foco(g, '#bff5e2', 2.2, -1.5, 2.6, .8, 6, 1.6);
  let op = null; if (o.operadora) { op = operadora(); op.position.set(-.08, 0, 1.75); g.add(op) }
  return { vt, tv, sa, op, lp, u: (t, q = {}) => {
    sa.u(t, q.haz || 0);
    if (q.c2) { tv.c2.position.set(...q.c2[0]); tv.c2.lookAt(...q.c2[1]) }
    tv.u(); vt.teclas(t, q.teclas || []);
    const f = forma({ tipo: q.tipo || 'E', fila: q.fila ?? 12, listo: !!q.listo, malf: !!q.malf, edita: !!q.edita, bk: Math.floor(t * 3.2) % 2 === 0 });
    vt.userData.S.pinta(JSON.stringify(f), (c, w, hh) => pintaVT(c, w, hh, f)) } };
};

// ---------- expedientes (los tres errores) ----------
const hojaExp = (n, titulo) => lienzo(512, 680, (c, w, hh) => {
  c.fillStyle = '#e6e1d4'; c.fillRect(0, 0, w, hh);
  c.fillStyle = '#2a2a2a'; c.font = '800 34px "JetBrains Mono"'; c.fillText('INCIDENTE ' + n, 40, 74);
  c.font = '700 22px "JetBrains Mono"'; c.fillStyle = '#555'; c.fillText('THERAC-25', 40, 112);
  c.fillStyle = '#9a968c'; const rr = azar(n * 7); for (let i = 0; i < 12; i++) c.fillRect(40, 150 + i * 30, 300 + rr() * 130, 9);
  c.fillStyle = '#1d1d1d'; c.font = '400 54px Anton'; c.fillText(titulo, 40, 590);
  c.save(); c.translate(300, 300); c.rotate(-.22); c.strokeStyle = '#d0201a'; c.lineWidth = 9; c.strokeRect(-190, -52, 380, 104);
  c.fillStyle = '#d0201a'; c.font = '400 70px Anton'; c.textAlign = 'center'; c.fillText('SOBREDOSIS', 0, 26); c.restore();
});
const carpeta = (n, titulo) => {
  const g = new THREE.Group(), man = mat('#b39457', { rug: .8 }), man2 = mat('#9c7f48', { rug: .8 });
  g.add(caja(1.24, .02, 1.64, man2, 0, .01, 0));
  g.add(caja(1.12, .02, 1.5, [M.beige, M.beige, mat('#fff', { map: hojaExp(n, titulo), rug: .9 }), M.beige, M.beige, M.beige], 0, .03, 0));
  const piv = grupo(-.62, .05, 0);
  const tapa = caja(1.24, .02, 1.64, man, .62, 0, 0); piv.add(tapa, caja(.42, .02, .2, man, .95, 0, -.9));
  const et = texto('ERROR 0' + n, { f: 'mono', alto: .2, color: '#2a1d0a', i: 1 }); et.rotation.x = -PI / 2; et.position.set(.62, .012, -.25); piv.add(et);
  const nn = texto('0' + n, { f: 'anton', alto: .5, color: '#2a1d0a', i: 1 }); nn.rotation.x = -PI / 2; nn.position.set(.62, .012, .28); piv.add(nn);
  g.add(piv); g.userData = { piv };
  return g;
};
const expedientes = (g, o = {}) => {
  LUZ(g, { ci: 1.0, ki: 1.8, ai: .3, hacia: [0, 0, 0], sombra: 4, cp: [1.5, 6, 3] });
  g.add(caja(9, .3, 6, mat('#1b2224', { rug: .5, metal: .2 }), 0, -.15, 0));
  const lz = foco(g, '#e6f6ff', 3, -.4, 3.2, .8, 9, 1.4);
  const cs = (o.solo || [1, 2, 3]).map(n => { const c = carpeta(n, ['CAMBIO RÁPIDO', 'CONTADOR', 'SIN SEGURO'][n - 1]); c.position.set(o.solo ? 0 : (n - 2) * .12, 0, o.solo ? 0 : (n - 2) * 1.8); c.rotation.y = o.solo ? 0 : (n - 2) * -.04; g.add(c); return c });
  // u(t, abre: [t de apertura por carpeta], cae: [t de caída], cierra: t)
  return { cs, lz, u: (t, q = {}) => cs.forEach((c, i) => {
    const ta = (q.abre || [])[i] ?? 1e9, tc = (q.cae || [])[i], tz = (q.cierra || [])[i] ?? 1e9;
    let a = PI * .93 * eb(k(t, ta, .32)); if (t > tz) a *= 1 - eo(k(t, tz, .28)); c.userData.piv.rotation.z = Math.min(a, PI * .97);
    c.position.y = tc === undefined ? 0 : t < tc ? 6 : Math.max(0, 6 * (1 - ei(k(t, tc, .22)))) + (t > tc + .22 ? .08 * Math.abs(Math.sin((t - tc - .22) * 14)) * Math.exp(-(t - tc - .22) * 8) : 0);
    c.visible = tc === undefined || t >= tc - .4 }) };
};

// ---------- calendario 1985 → 1987 (seis hojas: los seis accidentes) ----------
const HOJAS = [['JUN', '1985'], ['JUL', '1985'], ['DIC', '1985'], ['MAR', '1986'], ['ABR', '1986'], ['ENE', '1987']];
const calendario = (g) => {
  LUZ(g, { ci: 1.6, ki: 2.4, hacia: [0, 2, 0], sombra: 5, cp: [3, 7, 8] });
  g.add(caja(14, 9, .3, mat('#fff', { map: AZ([5, 3]), rug: .4 }), 0, 2, -.35));
  g.add(caja(2.5, 3.3, .1, M.osc, 0, 2.05, -.1, .04), caja(2.6, .35, .2, mat('#2a8f86', { rug: .5 }), 0, 3.62, -.05, .04));
  const tz = texto('HOSPITAL GENERAL', { f: 'mono', alto: .14, color: '#d6fff6', i: 1.1 }); tz.position.set(0, 3.62, .06); g.add(tz);
  const hs = HOJAS.map(([m, y], i) => {
    const piv = grupo(0, 3.42, .02 + (HOJAS.length - i) * .006);
    const pl = malla(new THREE.PlaneGeometry(2.3, 2.9), mat('#fff', { rug: .9, side: THREE.DoubleSide, map: lienzo(460, 580, (c, w, hh) => {
      c.fillStyle = '#ece8dc'; c.fillRect(0, 0, w, hh); c.fillStyle = '#1d4a46'; c.fillRect(0, 0, w, 110);
      c.fillStyle = '#e8fff8'; c.font = '400 86px Anton'; c.textAlign = 'center'; c.fillText(m, w / 2, 92);
      c.fillStyle = '#1b1b1b'; c.font = '400 190px Anton'; c.fillText(y, w / 2, 340);
      c.fillStyle = '#8f8b82'; for (let r = 0; r < 4; r++) for (let q = 0; q < 7; q++) c.fillRect(48 + q * 54, 400 + r * 40, 34, 22);
    }) }));
    pl.position.y = -1.45; piv.add(pl); g.add(piv); return piv;
  });
  return { u: (t, vuelta) => hs.forEach((p, i) => { const tv = vuelta[i] ?? 1e9; p.rotation.x = -PI * .92 * eo(k(t, tv, .2)); p.visible = t < tv + .25 }) };
};

// ---------- placa del fabricante ----------
const placa = (g) => {
  const T25 = therac(); g.add(T25);
  const pl = caja(1.3, .62, .03, mat('#fff', { metal: .85, rug: .32, map: lienzo(780, 372, (c, w, hh) => {
    const gr = c.createLinearGradient(0, 0, w, hh); gr.addColorStop(0, '#a8aeb4'); gr.addColorStop(.5, '#d7dce0'); gr.addColorStop(1, '#9aa1a8'); c.fillStyle = gr; c.fillRect(0, 0, w, hh);
    c.fillStyle = 'rgba(0,0,0,.05)'; for (let x = 0; x < w; x += 3) c.fillRect(x, 0, 1, hh);
    c.strokeStyle = '#2b2f33'; c.lineWidth = 6; c.strokeRect(14, 14, w - 28, hh - 28);
    c.fillStyle = '#1f2327'; c.font = '400 110px Anton'; c.fillText('AECL', 46, 140); c.font = '800 30px "JetBrains Mono"'; c.fillText('ATOMIC ENERGY OF CANADA LTD.', 46, 196);
    c.font = '400 64px Anton'; c.fillText('THERAC-25', 46, 286); c.font = '800 26px "JetBrains Mono"'; c.fillText('MADE IN CANADA · FABRIQUÉ AU CANADA', 46, 336);
    for (const [x, y] of [[34, 34], [w - 34, 34], [34, hh - 34], [w - 34, hh - 34]]) { c.fillStyle = '#5b6168'; c.beginPath(); c.arc(x, y, 10, 0, 7); c.fill() }
  }) }), 2.95, 2.55, 1.32);
  g.add(pl);
  return { T25, pl };
};

// ---------- cabezal en corte: el plato giratorio y la pieza que debía ir enfrente ----------
const corte = (g) => {
  LUZ(g, { ci: 1.3, ki: 2.8, ai: .35, hacia: [0, .5, 0], sombra: 6, cp: [4, 6, 7] });
  const cas = malla(new THREE.CylinderGeometry(2.3, 2.3, 4.4, 64, 1, true, PI / 2, PI), mat('#5d6a70', { metal: .5, rug: .45, side: THREE.DoubleSide })); foco(g, '#dff4ff', 7, .4, 1.4, 1.6, 7, 1.4); cas.position.y = .4; g.add(cas);
  const tapa = malla(new THREE.CircleGeometry(2.3, 64, 0, PI), mat('#2a3134', { metal: .6, rug: .4, side: THREE.DoubleSide })); tapa.rotation.x = -PI / 2; tapa.position.y = 2.6; g.add(tapa);
  // acelerador y magneto que dobla el haz hacia abajo
  g.add(gira(cil(.17, .17, 3.4, M.cromo, -1.7, 2.1, 0, 24), 0, 0, PI / 2), caja(.8, .9, .7, mat('#8a4a2a', { metal: 1, rug: .35 }), 0, 1.95, 0, .06));
  const tubo = ns(gira(cil(.035, .035, 3.4, luzm('#ff6a4a', 0), -1.7, 2.1, .2, 10), 0, 0, PI / 2)); g.add(tubo);
  // plato giratorio con tres estaciones (centro desplazado: la estación activa queda bajo el haz en x = 0)
  const tt = grupo(1.0, .35, 0); tt.add(cil(1.55, 1.55, .16, M.acero, 0, 0, 0, 72), cil(.2, .2, .5, M.osc, 0, .3, 0, 20)); g.add(tt);
  const est = [];
  const fil = grupo(0, 0, 0); fil.add(torno([[0, .55], [.18, .5], [.34, .32], [.42, .1], [.44, 0]], mat('#c99a4a', { metal: 1, rug: .25 }), 40), cil(.3, .3, .06, mat('#5a5f66', { metal: 1, rug: .3 }), 0, .62, 0, 24));
  const ima = grupo(0, 0, 0); ima.add(caja(.22, .4, .5, mat('#7a1f1a', { metal: .6, rug: .4 }), -.24, .2, 0, .03), caja(.22, .4, .5, mat('#1f3f7a', { metal: .6, rug: .4 }), .24, .2, 0, .03));
  const esp = grupo(0, 0, 0); esp.add(gira(caja(.5, .02, .5, mat('#e8f4ff', { metal: 1, rug: .02 }), 0, .25, 0), 0, 0, .7), cil(.03, .03, .3, M.osc, -.15, .12, 0, 8));
  [[fil, 0, 'FILTRO'], [ima, 2 * PI / 3, 'IMANES'], [esp, 4 * PI / 3, 'ESPEJO']].forEach(([o, a, nm]) => { o.position.set(-Math.cos(a), .08, -Math.sin(a)); tt.add(o); est.push([o, a, nm]) });
  // haz: arriba del plato (fino) y abajo (lo que sale hacia el paciente)
  const arriba = rayo(1.4, .08, 93); arriba.position.y = 1.55; g.add(arriba);
  const abajo = rayo(4.2, .5, 94); abajo.position.y = .2; g.add(abajo);
  // fantasma: dónde debía estar el filtro
  const fan = ns(torno([[0, .55], [.18, .5], [.34, .32], [.42, .1], [.44, 0]], new THREE.MeshBasicMaterial({ color: hdr(CIAN, 2.2), wireframe: true, transparent: true, depthWrite: false }), 20)); fan.position.set(0, .43, 0); g.add(fan);
  const fl = texto('FILTRO', { f: 'mono', alto: .26, color: CIAN, i: 2.4, ancla: 'd' }); fl.position.set(-.62, .75, .3); fl.renderOrder = 9; g.add(fl);
  // indicador de posición
  const R = pantalla(1.5, .62, 220, 1.6); R.m.position.set(-1.25, -1.15, .9); R.m.rotation.y = .25; g.add(R.m, gira(caja(1.62, .74, .06, M.osc, -1.25, -1.15, .86, .03), 0, .25, 0));
  g.add(caja(1.6, .08, 1.0, M.osc, -1.25, -1.55, .7));
  return { tt, arriba, abajo, fan, fl, tubo, u: (t, q = {}) => {
    tt.rotation.y = q.phi ?? 0;
    const p = q.haz ?? 0; arriba.u(t, p * .8); abajo.u(t, p); tubo.material.color.copy(hdr('#ff6a4a', 2.2 * p));
    fan.visible = fl.visible = (q.fan ?? 0) > 0; fan.material.color.copy(hdr(CIAN, 2.2 * (q.fan ?? 0) * (.75 + .25 * Math.sin(t * 14))));
    const pos = q.pos ?? 100, bk = Math.floor(t * 3) % 2;
    R.pinta(Math.round(pos) + 'x' + bk + (q.rot || ''), (c, w, hh) => { c.fillStyle = '#031009'; c.fillRect(0, 0, w, hh); c.font = '800 46px "JetBrains Mono"'; c.fillStyle = FOS; c.textBaseline = 'middle';
      c.fillText(q.rot || 'POSICIÓN', 24, 52); c.strokeStyle = FOS; c.lineWidth = 4; c.strokeRect(24, 100, w - 200, 70); c.fillStyle = pos < 100 ? '#ffb21e' : FOS; c.fillRect(32, 108, (w - 216) * pos / 100, 54);
      if (pos < 100 && bk || pos >= 100) { c.fillStyle = pos < 100 ? '#ffb21e' : FOS; c.fillText(Math.round(pos) + '%', w - 160, 136) } });
  } };
};

// ---------- cocina: el pedido que cambias cuando ya se está cocinando ----------
const cocina = (g) => {
  LUZ(g, { cc: '#ffe6c8', ci: 1.7, ki: 2.4, hacia: [0, 1, 0], sombra: 5, cp: [3, 7, 6] });
  piso(g, '#151a1a', 60);
  const inox = mat('#8c969f', { metal: 1, rug: .3 });
  g.add(caja(7, .9, 2.6, inox, 0, .45, 0, .04), caja(12, 6, .3, mat('#fff', { map: AZ([6, 3], '#d8dedc', '#9aa4a2'), rug: .3 }), 0, 3, -1.6));
  g.add(cil(.55, .6, .06, M.osc, -.2, .93, .3, 32));
  const fu = emisor({ n: 140, tipo: 'fuego', vida: .3, vel: [.5, 1.1], dir: [0, 1, 0], abre: .35, caja: [.75, 0, .75], tam: [.13, .04], col: [[.5, 1.0, 3.2], [.3, .4, 2], [.05, .05, .3]], alfa: .35, semilla: 71 }); fu.position.set(-.2, .95, .3); g.add(fu);
  g.add(cil(.66, .52, .16, mat('#1e2124', { metal: .8, rug: .35 }), -.2, 1.06, .3, 48), gira(caja(1.1, .05, .12, M.osc, .9, 1.13, .3, .02), 0, 0, .06));
  g.add(cil(.38, .38, .13, mat('#4a2818', { rug: .85 }), -.2, 1.19, .3, 32), cil(.37, .37, .02, mat('#2e170d', { rug: .9 }), -.2, 1.26, .3, 32));
  const va = emisor({ n: 40, tipo: 'humo', vida: 2.2, vel: [.3, .7], dir: [0, 1, 0], abre: .3, caja: [.6, 0, .6], tam: [.2, .9], col: ['#c9d4d6', '#8a9496', '#4a5254'], alfa: .22, turb: .2, semilla: 72 }); va.position.set(-.2, 1.3, .3); g.add(va);
  const lf = foco(g, '#5a8aff', 4, -.2, 1.0, .3, 3, 1.6);
  // riel de comandas
  g.add(caja(4.4, .06, .1, M.cromo, 0, 2.62, -1.2));
  const C1 = pantalla(.78, 1.12, 420, 1.05); const p1 = grupo(-.55, 2.6, -1.12); C1.m.position.y = -.56; p1.add(C1.m); g.add(p1);
  const C2 = pantalla(.7, .95, 360, .95); C2.m.position.set(.55, 2.12, -1.13); C2.pinta('a', (c, w, hh) => { c.fillStyle = '#efece4'; c.fillRect(0, 0, w, hh); c.fillStyle = '#333'; c.font = '800 34px "JetBrains Mono"'; c.fillText('MESA 7', 24, 60); c.fillText('2 SOPA', 24, 130); c.fillText('1 PAN', 24, 180) }); g.add(C2.m);
  return { u: (t, tc) => { fu.u(t); va.u(t); lf.intensity = 4 + Math.sin(t * 31); p1.rotation.x = t > tc ? .25 * Math.sin((t - tc) * 18) * Math.exp(-(t - tc) * 4) : 0;
    const c = t > tc + .15 ? 2 : t > tc ? 1 : 0;
    C1.pinta('c' + c, (cx, w, hh) => { cx.fillStyle = '#f2efe7'; cx.fillRect(0, 0, w, hh); cx.fillStyle = '#c03a2a'; cx.fillRect(0, 0, w, 14); cx.fillStyle = '#222'; cx.font = '800 38px "JetBrains Mono"'; cx.fillText('MESA 4', 24, 72);
      cx.font = '400 40px Anton'; cx.fillText('1 HAMBURGUESA', 20, 170); if (c) { cx.strokeStyle = '#111'; cx.lineWidth = 8; cx.beginPath(); cx.moveTo(14, 156); cx.lineTo(w - 14, 152); cx.stroke() }
      if (c > 1) { cx.fillStyle = '#1d4fd6'; cx.font = '400 44px Anton'; cx.fillText('→ 1 ENSALADA', 20, 258) } cx.fillStyle = '#999'; for (let i = 0; i < 4; i++) cx.fillRect(24, 320 + i * 22, 200 + i * 30 % 90, 6) }) } };
};

// ---------- odómetro: el contador que debía quedarse fijo ----------
const odometro = (g) => {
  LUZ(g, { ci: 1.4, ki: 2.6, ai: .35, hacia: [0, 0, 0], sombra: 5, cp: [3, 5, 7] });
  g.add(caja(3.3, 1.9, 1.3, M.crema, 0, 0, -.45, .16), caja(2.75, 1.25, .1, M.osc, 0, 0, .22, .05), caja(14, 9, .3, mat('#fff', { map: AZ([5, 3]), rug: .4 }), 0, 0, -1.6));
  const ts = [-.82, 0, .82].map(x => { const d = grupo(x, 0, .55);
    d.add(gira(cil(.47, .47, .66, mat('#121416', { rug: .5, metal: .3 }), 0, 0, 0, 10), 0, 0, PI / 2), gira(cil(.5, .5, .04, M.acero, -.35, 0, 0, 30), 0, 0, PI / 2), gira(cil(.5, .5, .04, M.acero, .35, 0, 0, 30), 0, 0, PI / 2));
    for (let i = 0; i < 10; i++) { const b = -i * PI / 5, tx = texto(String(i), { f: 'mono', alto: .38, color: '#f4efe6', i: 1 }); tx.position.set(0, .48 * Math.sin(b), .48 * Math.cos(b)); tx.rotation.x = -b; d.add(tx) }
    g.add(d); return d });
  // máscara con ranura: solo se ve el dígito de enfrente
  g.add(caja(2.9, .44, .08, M.crema, 0, .45, 1.1, .03), caja(2.9, .44, .08, M.crema, 0, -.45, 1.1, .03), caja(2.62, .03, .03, M.osc, 0, .24, 1.15), caja(2.62, .03, .03, M.osc, 0, -.24, 1.15));
  const tl = texto('CONTADOR', { f: 'mono', alto: .2, color: '#22343c', i: 1 }); tl.position.set(0, .48, 1.15); g.add(tl);
  const lr = led(ROJO, .1, 4), lv = led(VERDE, .1, 3); lr.position.set(-1.25, -.82, 1.16); lv.position.set(1.25, -.82, 1.16); g.add(caja(2.9, .3, .08, M.osc, 0, -.82, 1.1, .03)); g.add(lr, lv);
  const tr = texto('SIN REVISAR', { f: 'mono', alto: .12, color: '#ff7a6a', i: 1.6, ancla: 'i' }); tr.position.set(-1.08, -.82, 1.16); const tv = texto('REVISADO', { f: 'mono', alto: .12, color: VERDE, i: 1.4, ancla: 'd' }); tv.position.set(1.08, -.82, 1.16); g.add(tr, tv);
  const vid = ns(caja(2.6, 1.1, .03, mat('#9fd8ff', { transparent: true, opacity: .08, rug: .03, metal: .2, depthWrite: false, envMapIntensity: 2 }), 0, 0, 1.1)); g.add(vid);
  return { u: (v, t, mal = 0) => {
    const o = v % 10, d = Math.floor(v / 10) + Math.max(0, o - 9), c = Math.floor(v / 100) + Math.max(0, (Math.floor(v / 10) % 10) + Math.max(0, o - 9) - 9);
    [c, d, v].forEach((x, i) => { ts[i].rotation.x = -x * PI / 5 });
    const on = mal > 0 && Math.floor(t * 5) % 2 === 0; lr.enc(on, 6); lv.enc(mal <= 0, 4); tr.visible = mal > 0; tv.visible = mal <= 0 } };
};

// ---------- el seguro físico: un cerrojo de acero que no deja bajar el botón de disparo ----------
const seguro = (g, o = {}) => {
  LUZ(g, { ci: 1.5, ki: 2.6, ai: .38, hacia: [0, 2.4, 0], sombra: 6, cp: [3, 7, 6] });
  piso(g, '#141b1b', 60, { rug: .3, metal: .45 });
  g.add(caja(16, 9, .3, mat('#fff', { map: AZ([5, 3]), rug: .4 }), 0, 4.5, -2.4));
  const cr = o.viejo ? M.viejo : M.crema;
  g.add(caja(3.8, 2.0, 1.9, cr, 0, 1.0, 0, .14), caja(3.5, .05, 1.6, M.osc, 0, 2.0, 0));
  g.add(cil(.36, .42, .3, M.osc, 0, 2.15, 0, 40));
  const pl = grupo(0, 0, 0);
  pl.add(cil(.11, .11, 1.0, M.cromo, 0, 2.6, 0, 24), cil(.46, .4, .2, mat('#a8140f', { rug: .35, capa: .6 }), 0, 3.27, 0, 40));
  const dom = malla(new THREE.SphereGeometry(.46, 36, 12, 0, PI * 2, 0, PI / 2), mat('#b8170f', { rug: .3, capa: .7 })); dom.scale.y = .38; dom.position.y = 3.37; pl.add(dom);
  g.add(pl);
  for (const sx of [-1, 1]) g.add(caja(.28, 1.22, .5, M.acero, sx * .62, 2.6, 0, .04));
  const pt = texto('DISPARAR', { f: 'mono', alto: .16, color: '#20262a', i: 1 }); pt.position.set(0, 2.06, .78); pt.rotation.x = -PI / 2; g.add(pt);
  // cerrojo: barra de acero con collar de seguridad (amarillo y negro)
  const cer = grupo(0, 2.98, 0);
  const rayas = lienzo(256, 64, (c, w, hh) => { c.fillStyle = '#f2c21b'; c.fillRect(0, 0, w, hh); c.fillStyle = '#111'; for (let x = -64; x < w; x += 48) { c.beginPath(); c.moveTo(x, hh); c.lineTo(x + 24, hh); c.lineTo(x + 56, 0); c.lineTo(x + 32, 0); c.fill() } });
  cer.add(gira(cil(.12, .12, 2.2, M.cromo, 0, 0, 0, 24), 0, 0, PI / 2), gira(cil(.17, .17, .36, mat('#fff', { map: rayas, rug: .5 }), 1.05, 0, 0, 24), 0, 0, PI / 2), bola(.19, M.osc, 1.32, 0, 0));
  const ce = texto('SEGURO', { f: 'mono', alto: .16, color: '#1a1a1a', i: 1 }); ce.position.set(.62, 2.2, .26); g.add(ce, cer);
  // lámparas
  const lb = led(ROJO, .11, 4), ll = led(VERDE, .11, 3); lb.position.set(-1.25, 1.55, .97); ll.position.set(1.25, 1.55, .97); g.add(lb, ll);
  const tb = texto('BLOQUEADO', { f: 'mono', alto: .13, color: '#2a2a2a', i: 1 }); tb.position.set(-1.25, 1.27, .96); const tl = texto(o.viejo ? 'LISTO' : 'SEGURO', { f: 'mono', alto: .13, color: '#2a2a2a', i: 1 }); tl.position.set(1.25, 1.27, .96); g.add(tb, tl);
  const pla = texto(o.viejo ? 'MODELO ANTERIOR' : 'THERAC-25', { f: 'anton', alto: .3, color: '#22343c', i: 1 }); pla.position.set(0, .55, .96); g.add(pla);
  const ch = emisor({ n: 90, tipo: 'chispa', rafaga: 1, esc: .04, vida: .5, vel: [1, 4], dir: [0, 1, .6], abre: 1.2, grav: [0, -7, 0], tam: [.04, .015], col: [[10, 7, 3], 0, [3, .8, .1]], estira: 1.2, semilla: 81 }); ch.position.set(0, 3.1, .3); g.add(ch);
  const ch2 = emisor({ n: 90, tipo: 'chispa', rafaga: 1, esc: .04, vida: .5, vel: [1, 4], dir: [0, 1, .6], abre: 1.2, grav: [0, -7, 0], tam: [.04, .015], col: [[10, 7, 3], 0, [3, .8, .1]], estira: 1.2, semilla: 82 }); ch2.position.set(0, 3.1, .3); g.add(ch2);
  // u(t, {emp: [t de empujones], fuera: t en que el cerrojo sale, entra: t en que regresa, ok: verde})
  return { cer, pl, lb, ll, u: (t, q = {}) => {
    const sale = q.fuera ?? 1e9, entra = q.entra ?? -1e9;
    // posición del cerrojo
    let x = 0, y = 0, rz = 0, ry = 0;
    if (q.entra !== undefined) { const p = k(t, entra, .22); x = (1 - eo(p)) * 3.4 + (p >= 1 ? -.05 * Math.sin((t - entra - .22) * 30) * Math.exp(-(t - entra - .22) * 9) : 0) }
    else if (t > sale) { const a = t - sale; x = 3.4 * eo(cl(a / .45)); if (a > .45) { const b = a - .45; y = -Math.min(2.85, 9 * b * b); rz = b * 5; ry = b * 2; if (9 * b * b > 2.85) { const c2 = b - Math.sqrt(2.85 / 9); y = -2.85 + Math.abs(Math.sin(c2 * 12)) * .3 * Math.exp(-c2 * 6); rz = Math.sqrt(2.85 / 9) * 5 + c2 * .6 } } }
    cer.position.set(x, 2.98 + y, 0); cer.rotation.set(0, ry, rz);
    const hay = Math.abs(x) < .4;
    // empujones al botón
    let dz = 0, golpe = -1e9; for (const te of q.emp || []) { const a = t - te; if (a >= 0 && a < .5) { const prof = hay ? .1 : .32; dz = Math.max(dz, prof * (a < .12 ? eo(a / .12) : 1 - eo(cl((a - .25) / .25)))); golpe = te + .12 } }
    pl.position.y = -dz;
    const e0 = (q.emp || [])[0] ?? 1e9, e1 = (q.emp || [])[1] ?? 1e9; ch.u(t, e0 + .12); ch.visible = hay && t > e0 + .1; ch2.u(t, e1 + .12); ch2.visible = hay && t > e1 + .1;
    const bloq = hay && t > golpe && t < golpe + .8;
    lb.enc(bloq && Math.floor((t - golpe) * 8) % 2 === 0, 7); ll.enc(!!q.ok && t > entra + .2 && hay, 5);
    P.sacude = Math.max(P.sacude, hay && t > golpe ? .9 * Math.exp(-(t - golpe) * 7) : 0);
  } };
};

// ---------- 250 veces: un cubo de dosis normal contra 250 ----------
const dosis = (g) => {
  LUZ(g, { ci: 1.2, ki: 2.4, ai: .3, hacia: [0, 2, 0], sombra: 8, cp: [4, 8, 6] });
  piso(g, '#0b1111', 80, { rug: .22, metal: .55 });
  g.add(caja(16, 12, .3, mat('#fff', { map: AZ([5, 4], '#0e1f1e', '#061010'), rug: .4 }), 0, 6, -4));
  g.add(caja(2.3, .2, 2.3, M.osc, 0, .1, 0, .04), caja(.7, .2, .7, M.osc, -2.4, .1, .6, .04));
  const nor = caja(.3, .3, .3, mat('#0b2a1a', { emis: VERDE, ei: .85, rug: .4 }), -2.4, .36, .6, .03); g.add(nor);
  const nl = texto('NORMAL', { f: 'mono', alto: .17, color: VERDE, i: 1.15 }); nl.position.set(-2.4, .72, .6); g.add(nl);
  const geo = new K.RoundedBoxGeometry(.3, .3, .3, 2, .03), im = new THREE.InstancedMesh(geo, mat('#3a0705', { emis: ROJO, ei: 1.15, rug: .4 }), 250); im.frustumCulled = false; g.add(im);
  const M4 = new THREE.Matrix4();
  const lz = foco(g, '#ff3020', 0, 0, 2, 2.2, 14, 1.4);
  return { u: (t, t0, dt = .1) => { let n = 0;
    for (let i = 0; i < 250; i++) { const L = Math.floor(i / 25), r = i % 25, gx = r % 5, gz = Math.floor(r / 5), ta = t0 + L * dt + r * .004, p = k(t, ta, .18);
      const y = .37 + L * .34 + (1 - ei(p)) * 7; M4.makeTranslation(-.68 + gx * .34, t < ta ? -50 : y, -.68 + gz * .34); im.setMatrixAt(i, M4); if (t >= ta + .18) n++ }
    im.instanceMatrix.needsUpdate = true; lz.intensity = 4 + n * .1; lz.position.y = 1 + n / 25 * .34 } };
};

// ---------- pasillo con seis camillas vacías y seis luces ----------
const pasillo = (g) => {
  LUZ(g, { ci: .55, ki: 1.5, ai: .22, hacia: [0, 1, 0], sombra: 12, cp: [2, 8, 6] });
  piso(g, '#0c1312', 120, { rug: .2, metal: .55 });
  g.add(caja(30, 10, .3, mat('#fff', { map: AZ([10, 3.3], '#0a1918', '#040b0b'), rug: .6, metal: .1 }), 0, 5, -3.2));
  const ls = [];
  for (let i = 0; i < 6; i++) {
    const x = (i - 2.5) * 2.4, ca = camilla(); ca.position.x = x; ca.scale.setScalar(.9); g.add(ca);
    g.add(cil(.02, .02, 1.6, M.osc, x, 5.2, 0, 6), cil(.38, .44, .22, M.osc, x, 4.3, 0, 32));
    const bu = ns(malla(new THREE.CircleGeometry(.34, 32), luzm('#1a0b0a', 1))); bu.rotation.x = PI / 2; bu.position.set(x, 4.185, 0); g.add(bu);
    const hz = haz(ROJO, .0, 3.4, 1.0, x, 4.18, 0); g.add(hz);
    const pt = foco(g, '#ff2a1f', 0, x, 3.6, .2, 7, 1.6);
    ls.push({ bu, hz, pt });
  }
  return { u: (t, on = [], off = []) => ls.forEach((l, i) => { const a = t >= (on[i] ?? 1e9) && t < (off[i] ?? 1e9);
    const f = a ? (t - on[i] < .08 ? .6 : 1) : 0;
    l.bu.material.color.copy(a ? hdr(ROJO, 2.6 * f) : hdr('#1a0b0a', 1)); l.hz.material.uniforms.uC.value.copy(hdr(ROJO, .22 * f)); l.pt.intensity = 9 * f }) };
};

// ---------- el candado de verdad ----------
const candado = () => {
  const g = new THREE.Group(), lat = mat('#b8913e', { metal: 1, rug: .26 }), ac = mat('#d6dce2', { metal: 1, rug: .14 });
  g.add(caja(1.3, 1.1, .55, lat, 0, 0, 0, .14), bola(.09, M.sil, 0, -.08, .28), caja(.06, .22, .02, M.sil, 0, -.23, .28));
  const arco = grupo(-.38, .5, 0), a2 = grupo(.38, 0, 0);
  a2.add(malla(new THREE.TorusGeometry(.38, .085, 16, 48, PI), ac), cil(.085, .085, .62, ac, -.38, -.31, 0, 20), cil(.085, .085, .62, ac, .38, -.31, 0, 20));
  a2.children[0].position.y = 0; arco.add(a2); g.add(arco);
  // u(abierto 0..1)
  return { g, u: (ab) => { a2.position.y = .38 * cl(ab * 1.6); arco.rotation.y = 1.1 * cl(ab * 1.6 - .6) } };
};
const linea = (s, o = {}) => texto(s, { f: 'mono', alto: o.alto || .3, color: o.c || CIAN, i: o.i ?? 2.2, ancla: o.ancla || 'c' });
// pantalla de código (el seguro que quedó en software)
const pintaCodigo = (c, w, hh, bk, brillo = 1) => {
  c.fillStyle = '#020a05'; c.fillRect(0, 0, w, hh); c.font = '800 64px "JetBrains Mono"'; c.textBaseline = 'top';
  const L = [['if (todo_ok) {', FOS], ['    disparar();', '#ffffff'], ['}', FOS]];
  L.forEach(([s, col], i) => { c.fillStyle = col; c.shadowColor = col; c.shadowBlur = 16 * brillo; c.fillText(s, 36, 60 + i * 90) });
  if (bk) { c.fillStyle = FOS; c.fillRect(110, 60 + 2 * 90 + 6, 34, 60) }
  c.shadowBlur = 0; c.fillStyle = 'rgba(0,0,0,.3)'; for (let y = 0; y < hh; y += 4) c.fillRect(0, y, w, 2);
};

// ===================================================== PÁGINA 1 · gancho y el error
// el cuadro del gancho (y del bucle): la consola con «MALFUNCTION 54» y, en el monitor, el haz rojo sobre el paciente
const GAN = { p: [.42, 2.2, 5.6], l: [.06, 2.3, -.6], fov: 40 };
const ganchoCam = (r) => camara([GAN.p[0] + r * .25, GAN.p[1] - r * .15, GAN.p[2] + r * .9], GAN.l, GAN.fov + r * 3, .02 * r);
const ganchoC2 = () => [[-2.9, 3.9, 3.7], [.25, 1.75, -.3]];
plano('g1', 0, T.g2, OSC, (g) => {
  const C = consola(g);
  return (t, d, u) => { C.u(t, { haz: 1, tipo: 'E', malf: 1, fila: 12, c2: ganchoC2(t) });
    // empuja hacia la consola (la sala en el monitor arde en rojo)
    camara([GAN.p[0] - d * .08, GAN.p[1] + d * .03, GAN.p[2] - d * .45], GAN.l, GAN.fov - d * 1.5, .02 - d * .02);
    P.foco = 5.4 - d * .4; P.ap = .22; P.sacude = .22; P.ca = .0025; P.tinte = [1.06, .97, .97] };
});
plano('g2', T.g2, T.g3, OSC, (g) => {
  const C = consola(g, { operadora: 1 });
  return (t, d, u) => { C.u(t, { haz: 0, tipo: 'X', fila: 12, c2: [[-2.4, 3.6, 3.8], [0, 1.2, -.4]] });
    // la operadora de espaldas: por encima del hombro, la consola y el paciente en el monitor
    camara([mix(1.35, 1.15, u), mix(3.0, 2.9, u), mix(5.2, 4.7, u)], [-.1, mix(1.85, 1.95, u), -.6], 42, -.02);
    P.foco = 4.2; P.ap = .3 };
});
plano('g3', T.g3, T.g4, SALA, (g) => {
  const S = sala(g);
  return (t, d, u) => { S.u(t, 0);
    // el paciente bajo la sábana y el cabezal encima: contrapicado desde los pies, órbita lenta
    orbita([0, 1.9, -.2], mix(10.5, 9.4, eio(u)), mix(24, 12, u), mix(7, 11, u), 42, .03, .2);
    P.foco = mix(10.5, 9.4, eio(u)); P.ap = .2 };
});
plano('g4', T.g4, T.g5, OSC, (g) => {
  const C = consola(g);
  // tecleo: sube a la fila BEAM TYPE, cambia X por E y baja a toda velocidad con ENTER
  const TE = T.dato + .05, tecl = []; const rr = azar(9);
  for (let i = 0; i < 4; i++) tecl.push([T.g4 + .15 + i * .1, 3]);                 // flecha arriba
  tecl.push([TE - .08, 19], [TE + .02, 30]);                                       // borrar, E
  for (let i = 0; i < 9; i++) tecl.push([TE + .3 + i * .135, 41 + (i % 2)]);        // ENTER, ENTER…
  for (let i = 0; i < 4; i++) tecl.push([T.g4 + .5 + rr() * 1.6, Math.floor(rr() * 56)]);
  return (t, d, u) => {
    const fila = t < T.g4 + .15 ? 12 : t < T.g4 + .5 ? Math.max(2, 12 - Math.floor((t - T.g4 - .15) / .1) * 3) : t < TE + .3 ? 2 : Math.min(12, 2 + Math.floor((t - TE - .3) / .135) * 1.2);
    C.u(t, { haz: 0, tipo: t < TE ? 'X' : 'E', edita: t > T.g4 + .5 && t < TE + .3, fila: Math.round(fila), listo: t > TE + 1.5, teclas: tecl, c2: [[-2.4, 3.6, 3.8], [0, 1.2, -.4]] });
    // de la pantalla a las teclas: macro con poco foco
    const q = eio(k(t, TE + .15, .55));
    camara([mix(.3, .75, q), mix(2.02, 1.8, q), mix(2.3, 2.2, q)], [mix(-.12, -.05, q), mix(1.9, 1.12, q), mix(.5, 1.0, q)], mix(38, 40, q), mix(.04, -.05, u));
    P.foco = mix(1.8, 1.3, q); P.ap = .42 };
});
plano('g5', T.g5, T.g6, SALA, (g) => {
  const S = sala(g);
  return (t, d, u) => { const p = t > T.da ? 1 : 0; S.u(t, p);
    // el cabezal desde abajo: se enciende el haz
    camara([mix(1.3, 1.15, u), 1.45, mix(1.9, 1.7, u)], [0, 2.75, -.1], 50, -.06 + u * .03);
    P.foco = 2.0; P.ap = .3; P.sacude = t > T.da ? 1.0 * Math.exp(-(t - T.da) * 6) : 0; P.flash = t > T.da ? .3 * Math.exp(-(t - T.da) * 10) : 0;
    if (p) P.tinte = [1.08, .95, .95] };
});
plano('g6', T.g6, T.e1, SALA, (g) => {
  const S = sala(g);
  return (t, d, u) => { S.u(t, 1);
    // «sobredosis»: plano general lateral, cámara lenta que se acerca
    orbita([0, 1.85, -.25], mix(7.6, 5.4, eo(u)), mix(-58, -44, u), mix(8, 13, u), 42, -.04, 0);
    P.foco = mix(7.6, 5.4, eo(u)); P.ap = .18; P.sacude = .9 * Math.exp(-d * 3) + .15; P.ca = .006 * Math.exp(-d * 2) + .002; P.tinte = [1.1, .94, .94] };
});

// ===================================================== PÁGINA 2 · tres errores · 1985–1987 · Therac-25 · Canadá
plano('e1', T.e1, T.e2, NEGRO, (g) => {
  const E = expedientes(g);
  return (t, d, u) => { E.u(t, { abre: [T.error - .05] });
    camara([mix(.3, .1, u), mix(6.4, 5.9, u), mix(1.6, 1.2, u)], [-.35, 0, mix(-1.2, -1.5, u)], 44, mix(.04, .01, u));
    P.foco = 6.4; P.ap = .25; P.sacude = t > T.error + .25 ? .5 * Math.exp(-(t - T.error - .25) * 8) : 0 };
});
plano('e2', T.e2, T.d1, NEGRO, (g) => {
  const E = expedientes(g);
  return (t, d, u) => { E.u(t, { abre: [T.e2 - 9, T.tres - .05, T.tres + .2] });
    // fueron tres: se abren las otras dos y la cámara sube
    camara([mix(.4, .2, eo(u)), mix(6.0, 7.6, eo(u)), mix(1.6, 1.8, eo(u))], [-.5, 0, -1.25], 44, mix(-.03, 0, u));
    P.foco = mix(6.3, 7.8, eo(u)); P.ap = .2; let s = 0; for (const tt of [T.tres + .25, T.tres + .5]) if (t > tt) s = Math.max(s, Math.exp(-(t - tt) * 8)); P.sacude = s * .6 };
});
plano('d1', T.d1, T.d2, SALA, (g) => {
  const Ca = calendario(g);
  const v = [T.y85 + .32, T.y85 + .55, T.y87 - .5, T.y87 - .3, T.y87 - .12];
  return (t, d, u) => { Ca.u(t, v);
    camara([mix(-.6, .5, u), mix(1.5, 1.9, u), mix(8.6, 7.6, eio(u))], [0, 1.75, 0], 40, mix(-.05, .04, u));
    P.foco = mix(8.6, 7.6, eio(u)); P.ap = .25; let s = 0; for (const tt of v) if (t > tt + .1) s = Math.max(s, Math.exp(-(t - tt - .1) * 9)); P.sacude = s * .3 };
});
plano('d2', T.d2, T.d3, SALA, (g) => {
  const S = sala(g, { paciente: false });
  return (t, d, u) => { S.u(t, 0);
    // la máquina completa: contrapicado que la rodea y sube
    orbita([1.2, 2.6, 0], mix(12, 10.5, eio(u)), mix(42, 18, u), mix(2, 9, u), 46, .04, .6);
    P.foco = mix(12, 10.5, eio(u)); P.ap = .14 };
});
plano('d3', T.d3, T.f1, SALA, (g) => {
  sala(g, { paciente: false }).u(0, 0); const Pl = placa(g);
  return (t, d, u) => {
    // travelling macro sobre la placa del fabricante
    camara([mix(2.25, 3.45, eio(u)), mix(2.62, 2.5, u), 2.65], [mix(2.65, 3.1, eio(u)), 2.55, 1.32], 34, mix(-.04, .03, u));
    P.foco = 1.35; P.ap = .45 };
});

// ===================================================== PÁGINA 3 · el primer error · la cocina · sin la pieza
plano('f1', T.f1, T.f2, NEGRO, (g) => {
  const E = expedientes(g, { solo: [1] });
  return (t, d, u) => { E.u(t, { abre: [T.primero + .15] });
    camara([mix(.4, .2, u), mix(2.6, 2.3, u), mix(1.9, 1.6, u)], [0, 0, 0], 40, .05);
    P.foco = 3.1; P.ap = .35; P.sacude = t > T.primero + .4 ? .5 * Math.exp(-(t - T.primero - .4) * 8) : 0 };
});
plano('f2', T.f2, T.f3, NEGRO, (g) => {
  const Co = corte(g);
  return (t, d, u) => {
    // el plato empieza a girar hacia su lugar… y se queda a medias
    const phi = kf(t, [[T.f2, 4 * PI / 3], [T.cambio + .1, 4 * PI / 3], [T.medias - .2, 4 * PI / 3 + PI * .36, eo]]), pos = kf(t, [[T.cambio + .1, 0], [T.medias - .2, 47, eo]]);
    Co.u(t, { phi, haz: 0, pos, rot: t > T.medias - .2 ? 'A MEDIAS' : 'POSICIONANDO' });
    orbita([-.35, -.1, 0], mix(9.6, 8.8, eio(u)), mix(-12, 10, u), mix(20, 26, u), 42, .03, 0);
    P.foco = mix(9.6, 8.8, eio(u)); P.ap = .22; P.sacude = t > T.medias - .2 ? .4 * Math.exp(-(t - T.medias + .2) * 6) : 0 };
});
plano('f3', T.f3, T.f4, OSC, (g) => {
  const Ci = cocina(g);
  return (t, d, u) => { Ci.u(t, T.cambiar + .3);
    // de la comanda que cambia a la sartén que ya está cocinando
    const q = eio(k(t, T.cocina - .3, 1.1));
    camara([mix(-.4, .6, q), mix(2.4, 2.6, q), mix(2.4, 3.2, q)], [mix(-.5, -.2, q), mix(2.05, 1.15, q), mix(-1.1, .3, q)], mix(40, 44, q), mix(.04, -.03, u));
    P.foco = mix(3.5, 3.1, q); P.ap = .4 };
});
plano('f4', T.f4, T.r1, NEGRO, (g) => {
  const Co = corte(g);
  return (t, d, u) => { const p = t > T.radiacion ? 1 : 0;
    Co.u(t, { phi: 4 * PI / 3 + PI * .36, haz: p, pos: 47, rot: 'A MEDIAS', fan: t > T.pieza - .1 ? 1 : 0 });
    const q = eio(k(t, T.pieza - .3, .9));
    orbita([0, mix(.3, .45, q), 0], mix(6.8, 3.6, q), mix(18, -10, u), mix(10, 6, q), 42, -.03, 0);
    P.foco = mix(6.8, 3.6, q); P.ap = .25; P.sacude = p ? .9 * Math.exp(-(t - T.radiacion) * 4) + .12 : 0; P.flash = p ? .25 * Math.exp(-(t - T.radiacion) * 10) : 0; if (p) P.tinte = [1.08, .96, .96] };
});

// ===================================================== PÁGINA 4 · «y ya» · PUES NO · el contador
plano('r1', T.r1, T.r2, NEGRO, (g) => {
  const E = expedientes(g, { solo: [1] });
  const st = texto('CORREGIDO', { f: 'anton', alto: .24, color: VERDE, i: 1.05 }); st.rotation.set(-PI / 2, 0, .2); g.add(st);
  const TS = T.corrige + .35;
  return (t, d, u) => { E.u(t, { abre: [T.r1 - 9], cierra: [T.corrige - .1] });
    st.visible = t > TS; st.position.set(0, .08 + (1 - eo(k(t, TS, .12))) * 1.2, .66); st.scale.setScalar(1 + (1 - eo(k(t, TS, .12))) * .6);
    camara([mix(.3, .1, u), mix(2.9, 3.2, u), mix(2.0, 2.2, u)], [0, 0, 0], 40, mix(.03, -.02, u));
    P.foco = 3.6; P.ap = .3; P.sacude = t > TS + .12 ? .5 * Math.exp(-(t - TS - .12) * 8) : 0 };
});
plano('r2', T.r2, T.r3, NEGRO, (g) => {
  LUZ(g, { ci: .4, ki: 1.2, ai: .15, sombra: 0 });
  g.add(caja(14, 9, .3, mat('#fff', { map: AZ([5, 3], '#0c1c1b', '#050c0c'), rug: .4 }), 0, 0, -1));
  const tx = texto('PUES NO.', { f: 'anton', alto: .62, color: ROJO, i: 2.6 }); tx.position.set(0, -.5, -.7); g.add(tx);
  const lz = foco(g, ROJO, 0, 0, 0, .6, 8, 1.4);
  return (t, d, u) => { const on = t > T.no - .05 ? 1 : (Math.floor(t * 20) % 3 === 0 ? .4 : .1);
    tx.material.color.copy(hdr(ROJO, 2.6 * on)); lz.intensity = 12 * on;
    camara([0, -.2, mix(6.4, 5.6, u)], [0, .25, -.7], 40, mix(-.06, .04, u)); P.sacude = t > T.no - .05 ? 1.4 * Math.exp(-(t - T.no + .05) * 6) + .1 : .1; P.ca = .006 };
});
plano('r3', T.r3, T.r4, OSC, (g) => {
  const O = odometro(g);
  return (t, d, u) => { const v = kf(t, [[T.contador, 0], [T.fijo + .2, 12, ei], [T.r4, 178, x => x * x]]); O.u(v, t, 0);
    orbita([0, .25, .4], mix(8.8, 7.3, eio(u)), mix(-26, 14, u), mix(10, 4, u), 40, mix(.05, -.03, u), 0);
    P.foco = mix(7.8, 6.3, eio(u)); P.ap = .35 };
});
plano('r4', T.r4, T.r4b, OSC, (g) => {
  const O = odometro(g);
  return (t, d, u) => { const TT = T.tope + .05, TC = T.cero + .05;
    const v = kf(t, [[T.r4, 178], [TT, 255, eo], [T.regresaba, 255], [TC, 0, eio]]); O.u(v, t, t > TC ? 1 : 0);
    const z = t > TT ? Math.exp(-(t - TT) * 7) : 0, z2 = t > TC ? Math.exp(-(t - TC) * 7) : 0;
    camara([mix(.6, -.3, u), mix(.4, .1, u), mix(7.6, 6.9, u) - z * .6], [0, .2, .4], 40, mix(-.04, .05, u) + (t > TC ? -.04 : 0));
    P.foco = mix(6.0, 5.4, u); P.ap = .4; P.sacude = z * .8 + z2 * 1.1; P.flash = z * .12 };
});
plano('r4b', T.r4b, T.s0, NEGRO, (g) => {
  const Co = corte(g);
  return (t, d, u) => { const p = t > T.falla2 ? 1 : 0;
    Co.u(t, { phi: 4 * PI / 3 + PI * .36, haz: p, pos: 47, rot: 'SIN REVISAR', fan: p });
    orbita([0, .2, 0], mix(4.2, 5.4, eo(u)), mix(-30, -8, u), mix(-6, 4, u), 46, .05, .2);
    P.foco = mix(4.2, 5.4, eo(u)); P.ap = .25; P.sacude = p ? .9 * Math.exp(-(t - T.falla2) * 4) + .15 : 0; P.flash = p ? .2 * Math.exp(-(t - T.falla2) * 10) : 0; if (p) P.tinte = [1.08, .96, .96] };
});

// ===================================================== PÁGINA 5 · el tercero: el seguro físico
plano('s0', T.s0, T.s1, NEGRO, (g) => {
  const E = expedientes(g, { solo: [3] });
  return (t, d, u) => { E.u(t, { abre: [T.peor - .15] }); E.lz.color.set(t > T.peor ? '#ffd0c8' : '#e6f6ff');
    camara([mix(.1, .3, u), mix(3.3, 2.5, eio(u)), mix(2.4, 1.6, eio(u))], [0, 0, 0], 40, mix(-.04, .03, u));
    P.foco = mix(4.0, 2.9, eio(u)); P.ap = .3; P.sacude = t > T.peor + .1 ? .7 * Math.exp(-(t - T.peor - .1) * 7) : 0 };
});
plano('s1', T.s1, T.s2, SALA, (g) => {
  const Sg = seguro(g, { viejo: 1 });
  return (t, d, u) => { Sg.u(t, {});
    // las máquinas de antes: órbita que descubre el cerrojo de acero
    orbita([.2, 2.5, 0], mix(9.5, 6.8, eio(u)), mix(-34, 18, u), mix(20, 13, u), 42, .04, 0);
    P.foco = mix(9.5, 6.8, eio(u)); P.ap = .25 };
});
plano('s2', T.s2, T.s3, SALA, (g) => {
  const Sg = seguro(g, { viejo: 1 });
  return (t, d, u) => { Sg.u(t, { emp: [T.mal - .05, T.disparar] });
    camara([mix(1.4, 1.1, u), mix(3.9, 3.7, u), mix(3.2, 2.8, u)], [.1, 2.95, 0], 40, mix(.05, -.02, u));
    P.foco = mix(3.5, 3.1, u); P.ap = .35 };
});
plano('s3', T.s3, T.s4, SALA, (g) => {
  const Sg = seguro(g);
  return (t, d, u) => { Sg.u(t, { fuera: T.quito - .25 });
    // en esta, la empresa lo quitó: el cerrojo sale y cae al piso
    const q = eio(k(t, T.quito + .2, .8));
    camara([mix(1.4, 3.0, q), mix(3.9, 2.8, q), mix(5.0, 6.4, q)], [mix(.3, 2.8, q), mix(2.9, .9, q), mix(0, .3, q)], 42, mix(-.03, .04, u));
    P.foco = mix(5.0, 6.2, q); P.ap = .3; const tc = T.quito - .25 + .45 + Math.sqrt(2.85 / 9); P.sacude = Math.max(P.sacude, t > tc ? .8 * Math.exp(-(t - tc) * 7) : 0) };
});
plano('s4', T.s4, T.x1, SALA, (g) => {
  const Sg = seguro(g); Sg.cer.visible = false;
  const vt = vt100(); vt.position.set(-2.55, 2.0, .1); vt.rotation.y = .35; vt.userData.kb.visible = false; g.add(vt);
  const S = vt.userData.S;
  const cab = cable([[0, 2.2, .3], [-.6, 2.06, .75], [-1.6, 2.06, .7], [-2.3, 2.1, .3]], .028, luzm(CIAN, 1.6)); g.add(cab);
  const pul = []; for (let i = 0; i < 4; i++) { const b = ns(bola(.05, luzm(CIAN, 5))); g.add(b); pul.push(b) }
  return (t, d, u) => { Sg.u(t, {});
    S.pinta(Math.floor(t * 3) % 2, (c, w, hh) => pintaCodigo(c, w, hh, Math.floor(t * 3) % 2));
    pul.forEach((b, i) => { const ph = (t - T.s4) * .8 - i * .25; b.visible = ph > 0; if (b.visible) b.position.copy(cab.curva.getPointAt(((ph % 1) + 1) % 1)) });
    // todo quedó en manos del software: de la pantalla al botón, y abre
    const q = eio(k(t, T.manos - .2, 1.6));
    camara([mix(-1.85, .9, q), mix(3.4, 4.6, q), mix(3.2, 6.6, q)], [mix(-2.6, -.9, q), mix(2.7, 2.4, q), mix(.2, 0, q)], mix(38, 44, q), mix(.05, -.03, u));
    P.foco = mix(2.8, 6.4, q); P.ap = .3 };
});

// ===================================================== PÁGINA 6 · 250 veces · 6 sobredosis, 3 murieron
plano('x1', T.x1, T.x2, OSC, (g) => {
  const D = dosis(g);
  return (t, d, u) => { D.u(t, T.n250 - .05, .085);
    // del cubo verde (dosis normal) a la torre de 250 que se arma
    const q = eio(k(t, T.n250 - .2, .5)), q2 = eio(k(t, T.veces, T.x2 - T.veces));
    camara([mix(-1.6, 1.8, q) + q2 * .6, mix(.9, 1.8, q) + q2 * 2.4, mix(2.6, 7.8, q) + q2 * 1.2], [mix(-2.4, -.3, q), mix(.45, 1.6, q) + q2 * 1.4, mix(.6, 0, q)], mix(36, 46, q), mix(.04, -.03, u));
    P.foco = mix(2.2, 7.6, q); P.ap = .3 };
});
const ON6 = () => [0, 1, 2, 3, 4, 5].map(i => T.n6 - .05 + i * .14), APAGA = () => { const a = []; a[1] = T.n3 + .05; a[3] = T.n3 + .4; a[4] = T.n3 + .75; return a };
plano('x2', T.x2, T.x3, OSC, (g) => {
  const Pa = pasillo(g);
  return (t, d, u) => { Pa.u(t, ON6(), []);
    // travelling lateral lento a lo largo de las seis camillas vacías
    camara([mix(-11.5, -10.2, u), mix(3.3, 3.0, u), mix(3.6, 3.0, u)], [2, 2.3, -.3], 44, -.02);
    P.foco = 9; P.ap = .15; P.mano = .6 };
});
plano('x3', T.x3, T.l1, OSC, (g) => {
  const Pa = pasillo(g);
  return (t, d, u) => { Pa.u(t, ON6(), APAGA());
    // en 3 casos: tres luces se apagan; cámara alta que se aleja despacio
    camara([mix(10.4, 11.6, u), mix(5.4, 6.0, u), mix(4.2, 4.8, u)], [-1.5, 1.8, -.3], 44, 0);
    P.foco = mix(11, 12.5, u); P.ap = .1; P.mano = .5; P.sat = .9 };
});

// ===================================================== PÁGINA 7 · lección · un if no es un candado · bucle
plano('l1', T.l1, T.l2, SALA, (g) => {
  const S = sala(g);
  const c1 = linea('if (todo_ok)', { alto: .24 }), c2 = linea('disparar();', { alto: .24, c: '#ffffff', i: 1.4 }); c1.position.set(0, 2.25, .55); c2.position.set(0, 1.92, .55); c1.renderOrder = c2.renderOrder = 9; g.add(c1, c2);
  return (t, d, u) => { S.u(t, 0); const b = t > T.unico ? 1.25 : 1; c1.material.color.copy(hdr(CIAN, 2.2 * b * (.9 + .1 * Math.sin(t * 9)))); c2.material.color.copy(hdr('#fff', 1.4 * b));
    // lo único que cuida a una persona: una línea de código flotando entre el cabezal y el paciente
    camara([mix(2.0, 1.3, eio(u)), mix(2.6, 2.4, u), mix(9.0, 7.4, eio(u))], [0, mix(1.95, 1.9, u), -.2], 42, mix(.04, -.02, u));
    P.foco = mix(8.6, 7.0, eio(u)); P.ap = .25 };
});
plano('l2', T.l2, T.l3, SALA, (g) => {
  const Sg = seguro(g);
  return (t, d, u) => { const TE = T.seguro2 + .08; Sg.u(t, { entra: TE, ok: 1 });
    // ponle un seguro que no sea código: el cerrojo vuelve de golpe
    orbita([.3, 2.8, 0], mix(4.6, 4.0, eio(u)), mix(26, -8, u), mix(16, 10, u), 42, .04, 0);
    P.foco = mix(4.6, 4.0, eio(u)); P.ap = .3; P.sacude = t > TE + .2 ? 1.1 * Math.exp(-(t - TE - .2) * 6) : 0; P.flash = t > TE + .2 ? .12 * Math.exp(-(t - TE - .2) * 10) : 0 };
});
plano('l3', T.l3, T.l4, NEGRO, (g) => {
  LUZ(g, { ci: 1.5, ki: 2.8, ai: .3, hacia: [0, 0, 0], sombra: 5, cp: [3, 6, 6] });
  g.add(caja(14, 10, .3, mat('#fff', { map: AZ([5, 3], '#0f2120', '#061010'), rug: .4 }), 0, 0, -2.5));
  const i1 = linea('if', { alto: 1.2 }), i2 = linea('(todo_ok)', { alto: .3 }); i1.position.set(-1.45, .25, 0); i2.position.set(-1.45, -.55, 0); g.add(i1, i2);
  const Ca = candado(); Ca.g.position.set(1.45, .2, 0); Ca.g.rotation.y = -.25; g.add(Ca.g);
  const lz = foco(g, '#ffe7b0', 0, 1.6, .6, 1.4, 6, 1.6);
  return (t, d, u) => { const TC = T.candado + .1;
    // el if parpadea y tiembla; el candado cierra de golpe
    const gl = h(Math.floor(t * 24)) < .18; i1.position.x = -1.45 + (gl ? (h(Math.floor(t * 24) + 3) - .5) * .12 : 0); i1.material.color.copy(hdr(CIAN, gl ? .6 : 2.2)); i2.material.color.copy(hdr(CIAN, gl ? .5 : 1.8));
    Ca.u(t < TC - .25 ? 1 : 1 - ei(k(t, TC - .25, .25))); lz.intensity = t > TC ? 6 + 10 * Math.exp(-(t - TC) * 6) : 6;
    const q = eio(k(t, T.no3 - .25, .9));
    camara([mix(-1.2, .9, q), mix(.2, .1, q), mix(6.4, 5.4, q)], [mix(-1.45, 1.3, q), -.15, 0], 40, mix(.04, -.03, u));
    P.foco = mix(6.4, 5.2, q); P.ap = .35; P.sacude = t > TC ? 1.0 * Math.exp(-(t - TC) * 7) : 0 };
});
plano('l4', T.l4, T.FIN, OSC, (g) => {
  const C = consola(g);
  return (t, d, u) => { C.u(t, { haz: t > T.l4 + .25 ? 1 : 0, tipo: 'E', malf: t > T.l4 + .25, fila: 12, c2: ganchoC2(t) });
    // regreso al cuadro del gancho: la cámara se asienta EXACTAMENTE en la posición del primer cuadro (bucle)
    const r = 1 - eo(cl(u * 1.05));
    ganchoCam(r);
    P.foco = 5.4; P.ap = .22; P.sacude = .22 + r * .4; P.ca = .0025; P.tinte = t > T.l4 + .25 ? [1.06, .97, .97] : [1, 1, 1]; P.flash = t > T.l4 + .25 ? .2 * Math.exp(-(t - T.l4 - .25) * 10) : 0 };
});
