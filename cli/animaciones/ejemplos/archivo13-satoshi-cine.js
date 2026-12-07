// Mundo 3D de Archivo #13 · Satoshi Nakamoto y Bitcoin (2008) en estilo «Cine» (cine.js), tono noir. Lo incrusta archivo13-satoshi-cine.py.
// Cuerpo de una función async (K, THREE, T): T = tiempos de la voz (segundos del video final). Cada K.plano es un plano con corte
// seco; los decorados de arriba (cuarto de noche, escritorio con CRT, encapuchado sin cara, calabaza, monedas, cuaderno de cuentas,
// bóveda, billetes, bloques) se reutilizan entre planos. El gancho (la silueta frente al correo «31 OCT 2008») cierra el bucle.
const { plano, camara, orbita, P, k, cl, eo, ei, eio, eb, mix, kf, h, azar, ruido, hdr, mat, luzm, malla, caja, cil, bola, torno, grupo, lienzo, texto, pantalla,
  luces, foco, emisor } = K;
// el haz de cine.js hace pow(vY, 1.8): si la interpolación deja vY apenas negativo sale NaN y el bloom lo riega (ver #09)
const haz = (...a) => { const o = K.haz(...a); o.material.fragmentShader = o.material.fragmentShader.replace('pow(vY,1.8)', 'pow(clamp(vY,0.,1.),1.8)').replace('pow(abs(dot(normalize(vN),normalize(vV))),1.6)', 'pow(clamp(abs(dot(normalize(vN),normalize(vV))),0.,1.),1.6)'); return o };
const PI = Math.PI;
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
const ROJO = '#ff3b2f', VERDE = '#3dff9a', AMBAR = '#ffb21e', CIAN = '#5fd4ff', CALA = '#ff8a2a';
const NOCHE = { cielo: ['#020308', '#070a12', '#010204'], niebla: ['#04060b', .05], bloom: [.5, .5, .95], entorno: .55 };
const OSCURO = { cielo: ['#010103', '#040507', '#000000'], niebla: ['#030304', .05], bloom: [.55, .5, .9], entorno: .5 };
const ORO_OPC = { cielo: ['#050301', '#120a03', '#020100'], niebla: ['#0a0603', .045], bloom: [.55, .55, .9], entorno: .9 };
const de = (o, x, y, z) => { o.position.set(x, y, z); return o };
const ns = o => { o.userData.ns = 1; return o };
const barra3 = (a, b, r, m) => { const A = V3(...a), B = V3(...b), me = cil(r, r, A.distanceTo(B), m, 0, 0, 0, 12); me.position.copy(A).add(B).multiplyScalar(.5); me.quaternion.setFromUnitVectors(V3(0, 1, 0), B.clone().sub(A).normalize()); return me };
const parpadeo = (q, per = .5, on = .3) => (((q % per) + per) % per) < on;
const M4 = new THREE.Matrix4(), QQ = new THREE.Quaternion(), EE = new THREE.Euler(), SS = new THREE.Vector3(), PP = new THREE.Vector3();
const pon = (im, i, x, y, z, rx = 0, ry = 0, rz = 0, sx = 1, sy = sx, sz = sx) => { PP.set(x, y, z); QQ.setFromEuler(EE.set(rx, ry, rz)); SS.set(sx, sy, sz); M4.compose(PP, QQ, SS); im.setMatrixAt(i, M4) };

// ---------- texturas compartidas (una vez por página) ----------
const memo = {};
const una = (k_, f) => memo[k_] || (memo[k_] = f());
// ₿ dibujado a mano (Anton no trae el glifo): una B con dos rayitas arriba y abajo
const bitcoin = (c, x, y, px, col) => { c.save(); c.fillStyle = col; c.font = `400 ${px}px Anton`; c.textAlign = 'center'; c.textBaseline = 'alphabetic';
  const m = c.measureText('B'), a = m.actualBoundingBoxAscent, d = m.actualBoundingBoxDescent, yb = y + (a - d) / 2, top = yb - a, bot = yb + d, w = m.width;
  c.fillText('B', x, yb); const bw = px * .075; for (const dx of [-w * .17, w * .13]) { c.fillRect(x + dx - bw / 2, top - px * .13, bw, px * .16); c.fillRect(x + dx - bw / 2, bot - px * .03, bw, px * .16) } c.restore() };
const txMoneda = () => una('txMon', () => lienzo(256, 256, (c, w, hh) => {
  const gr = c.createRadialGradient(w * .42, hh * .38, 10, w / 2, hh / 2, w / 2); gr.addColorStop(0, '#ffe7a8'); gr.addColorStop(.7, '#e2a63c'); gr.addColorStop(1, '#a06a1a');
  c.fillStyle = gr; c.fillRect(0, 0, w, hh); c.strokeStyle = '#8a5a14'; c.lineWidth = 12; c.beginPath(); c.arc(w / 2, hh / 2, w * .43, 0, 7); c.stroke();
  c.lineWidth = 4; c.beginPath(); c.arc(w / 2, hh / 2, w * .35, 0, 7); c.stroke(); bitcoin(c, w / 2, hh / 2 + 4, 130, '#8a5a14') }));
const oro = () => una('oro', () => mat('#e2a845', { metal: 1, rug: .28 }));
const matMoneda = () => una('mMon', () => [oro(), mat('#fff', { map: txMoneda(), metal: .95, rug: .3 }), mat('#fff', { map: txMoneda(), metal: .95, rug: .3 })]);
const GEO_MON = new THREE.CylinderGeometry(.16, .16, .034, 36);
const monedas = n => { const im = new THREE.InstancedMesh(GEO_MON, matMoneda(), n); im.frustumCulled = false; return im };
const txPiso = () => una('txPiso', () => lienzo(512, 512, (c, w, hh) => { c.fillStyle = '#5a5650'; c.fillRect(0, 0, w, hh); const r = azar(4);
  for (let i = 0; i < 5000; i++) { const v = 60 + r() * 60 | 0; c.fillStyle = `rgba(${v},${v - 2},${v - 6},.35)`; c.fillRect(r() * w, r() * hh, 2 + r() * 4, 2 + r() * 4) }
  c.strokeStyle = 'rgba(20,18,16,.5)'; c.lineWidth = 3; for (let x = 0; x <= w; x += 128) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, hh); c.stroke(); c.beginPath(); c.moveTo(0, x); c.lineTo(w, x); c.stroke() } }, { rep: [12, 12] }));
const piso = (g, color = '#2a2622', y = 0) => { const p = malla(new THREE.PlaneGeometry(60, 60), mat(color, { rug: .55, metal: .15, map: txPiso() })); p.rotation.x = -PI / 2; p.position.y = y; g.add(p); return p };
const madera = () => una('madera', () => mat('#fff', { map: lienzo(512, 256, (c, w, hh) => { c.fillStyle = '#3a2416'; c.fillRect(0, 0, w, hh); const r = azar(8);
  for (let i = 0; i < 80; i++) { c.strokeStyle = `rgba(${r() < .5 ? '20,10,4' : '90,55,30'},${.15 + r() * .25})`; c.lineWidth = 1 + r() * 3; c.beginPath(); const y = r() * hh; c.moveTo(0, y); c.bezierCurveTo(w * .3, y + (r() - .5) * 20, w * .6, y + (r() - .5) * 20, w, y + (r() - .5) * 10); c.stroke() } }), rug: .45, capa: .4 }));

// ---------- personajes: el encapuchado SIN cara y una silueta genérica (sin rasgos) ----------
const tela = () => una('tela', () => mat('#1b1d23', { rug: .93 }));
const vacio = () => una('vacio', () => new THREE.MeshBasicMaterial({ color: '#000000' }));
// origen en la cadera; de pie, los pies quedan en y −0.9. Mira hacia +z. brazos: grupos en el hombro (rotation.x < 0 los levanta al frente)
const encapuchado = (o = {}) => {
  const g = new THREE.Group(), m = o.m || tela(), pie = !!o.pie;
  const perfil = pie ? [[.42, -.9], [.39, -.45], [.35, 0], [.36, .4], [.33, .62], [.24, .76], [.1, .82], [0, .83]] : [[.34, -.02], [.38, .14], [.37, .4], [.33, .62], [.24, .76], [.1, .82], [0, .83]];
  const cu = torno(perfil.map(([r, y]) => [r * .82, y]), m, 40); cu.scale.z = .72; g.add(cu);
  const capm = una('capm' + (o.m ? 'x' : ''), () => { const q = m.clone(); q.side = THREE.DoubleSide; return q });
  const cap = malla(new THREE.SphereGeometry(.17, 44, 26, PI / 2 + .5, 2 * PI - 1.0, 0, PI * .8), capm); cap.scale.set(1, 1.25, 1.38); cap.position.set(0, .98, -.03); g.add(cap);
  // la capucha cae sobre los hombros
  const cw = torno([[.27, .64], [.21, .76], [.14, .84], [.1, .88]], capm, 32); cw.scale.z = .85; g.add(cw);
  // la punta de la capucha
  const pu = malla(new THREE.ConeGeometry(.13, .36, 24), capm); pu.scale.x = .8; pu.position.set(0, 1.03, -.27); pu.rotation.x = -2.2; g.add(pu);
  const hu = ns(bola(.15, vacio(), 0, .985, -.01)); hu.scale.set(1, 1.2, 1); g.add(hu);
  // el borde de la capucha: un aro de tela que enmarca el hueco
  const bo = malla(new THREE.TorusGeometry(.085, .01, 8, 32), m); bo.position.set(0, .985, .166); bo.scale.set(1, 1.5, .5); g.add(bo);
  const brazos = [-1, 1].map(s => { const b = grupo(s * .26, .68, 0); b.add(cil(.065, .08, .62, m, 0, -.31, 0, 14), bola(.075, m, 0, -.62, 0)); g.add(b); return b });
  if (!pie) { brazos.forEach(b => b.rotation.set(-1.05, 0, 0)); for (const s of [-1, 1]) g.add(barra3([s * .15, .02, .05], [s * .15, .02, .5], .1, m), barra3([s * .15, .02, .5], [s * .15, -.48, .55], .085, m)) }
  g.userData = { brazos, cap, hu };
  return g;
};
const persona = (o = {}) => {
  const g = new THREE.Group(), m = o.m || mat(o.color || '#2b313b', { rug: .75 });
  for (const s of [-1, 1]) g.add(cil(.085, .07, .86, m, s * .12, -.47, 0, 14));
  const cu = torno([[.2, -.06], [.24, .3], [.3, .6], [.24, .74], [.08, .8], [0, .8]], m, 32); cu.scale.z = .62; g.add(cu);
  g.add(cil(.05, .055, .14, m, 0, .84, 0, 12), bola(.125, m, 0, 1.0, 0)); g.children[g.children.length - 1].scale.set(.92, 1.1, 1);
  const brazos = [-1, 1].map(s => { const b = grupo(s * .31, .7, 0); b.add(cil(.06, .055, .62, m, 0, -.31, 0, 12), bola(.06, m, 0, -.63, 0)); b.rotation.z = s * .06; g.add(b); return b });
  g.userData = { brazos };
  return g;
};

// ---------- el cuarto de noche, el escritorio con CRT y la calabaza ----------
const cuarto = (g, o = {}) => {
  piso(g, '#2a2420');
  g.add(caja(14, 5, .2, mat('#1c1f27', { rug: .9 }), 0, 2.5, -1.7));
  const vx = o.vx ?? 1.25;
  g.add(ns(caja(1.1, 1.3, .02, luzm('#1a2e4c', 1.3), vx, 1.95, -1.58)));
  const lu = ns(bola(.13, luzm('#e4ecff', 2.6), vx + .22, 2.25, -1.585)); lu.scale.z = .05; g.add(lu);
  const mo = mat('#0b0c10', { rug: .7 }); g.add(caja(1.22, .06, .08, mo, vx, 1.95, -1.55), caja(.06, 1.36, .08, mo, vx, 1.95, -1.55), caja(1.22, .08, .1, mo, vx, 1.28, -1.54), caja(1.22, .08, .1, mo, vx, 2.62, -1.54));
  foco(g, '#6f9bff', 1.6, vx, 1.9, -1.0, 5, 2);
};
const txTeclado = () => una('txTec', () => lienzo(512, 160, (c, w, hh) => { c.fillStyle = '#121316'; c.fillRect(0, 0, w, hh);
  for (let j = 0; j < 5; j++) for (let i = 0; i < 15; i++) { const cw = w / 15, ch = hh / 5; c.fillStyle = '#34363c'; c.fillRect(i * cw + 3, j * ch + 3, cw - 6, ch - 6); c.fillStyle = 'rgba(255,255,255,.08)'; c.fillRect(i * cw + 3, j * ch + 3, cw - 6, 4) } }));
// pantallas del CRT (lienzo 658×512)
const LISTA = 'EXPERTOS EN CRIPTOGRAFÍA';
const scan = (c, w, hh) => { c.fillStyle = 'rgba(0,0,0,.28)'; for (let y = 0; y < hh; y += 4) c.fillRect(0, y, w, 2); const gr = c.createRadialGradient(w / 2, hh / 2, hh * .3, w / 2, hh / 2, hh * .85); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,.6)'); c.fillStyle = gr; c.fillRect(0, 0, w, hh) };
const MONO = px => `800 ${px}px "JetBrains Mono"`;
const pintaCorreo = (c, w, hh, o = {}) => {
  c.fillStyle = '#04100a'; c.fillRect(0, 0, w, hh);
  c.fillStyle = '#ffb21e'; c.fillRect(0, 0, w, 64); c.fillStyle = '#140b00'; c.font = MONO(34); c.textBaseline = 'middle'; c.fillText(o.enviado ? 'CORREO ENVIADO' : 'CORREO NUEVO', 24, 34);
  const fila = (a, b, y, col = '#7dff9a') => { c.fillStyle = '#3a8a5a'; c.font = MONO(28); c.fillText(a, 24, y); c.fillStyle = col; c.font = MONO(30); c.fillText(b, 150, y) };
  fila('PARA:', 'EXPERTOS EN', 112); fila('', 'CRIPTOGRAFÍA', 150); fila('DE:', '??????', 198); fila('FECHA:', '31 OCT 2008', 246, '#ffd27a');
  c.fillStyle = '#1d4a30'; c.fillRect(24, 282, w - 48, 3);
  const r = azar(12); for (let i = 0; i < 4; i++) { c.fillStyle = 'rgba(125,255,154,.35)'; c.fillRect(24, 310 + i * 30, (w - 60) * (.55 + r() * .45), 14) }
  c.fillStyle = o.enviado ? '#3dff9a' : '#0c2a18'; c.fillRect(w - 250, hh - 92, 220, 62); c.strokeStyle = '#3dff9a'; c.lineWidth = 4; c.strokeRect(w - 250, hh - 92, 220, 62);
  c.fillStyle = o.enviado ? '#04100a' : '#3dff9a'; c.font = MONO(32); c.textAlign = 'center'; c.fillText(o.enviado ? 'ENVIADO' : 'ENVIAR', w - 140, hh - 60); c.textAlign = 'left';
  if (o.cursor) { c.fillStyle = '#7dff9a'; c.fillRect(24 + (w - 60) * .62, 400, 16, 22) }
  scan(c, w, hh);
};
const CODIGO = ['bloque = nuevo_bloque()', 'bloque.anterior = cadena.ultimo()', 'bloque.cuentas = pendientes()', 'mientras no valido(bloque):', '    bloque.intento += 1',
  'cadena.agregar(bloque)', 'avisar_a_todos(bloque)', '# cada copia del cuaderno', '# revisa a las demas', 'si cadena_mas_larga(otra):', '    cadena = otra', 'repetir()'];
const pintaCodigo = (c, w, hh, s = 0, o = {}) => {
  c.fillStyle = '#030a06'; c.fillRect(0, 0, w, hh); c.font = MONO(27); c.textBaseline = 'middle';
  const off = (s % 1) * 38, i0 = Math.floor(s);
  for (let j = 0; j < 14; j++) { const L = CODIGO[(i0 + j) % CODIGO.length], y = 30 + j * 38 - off; c.fillStyle = L.startsWith('#') ? '#3a8a5a' : '#7dff9a'; c.fillText(L, 22, y) }
  if (o.cadena) { c.fillStyle = '#030a06'; c.fillRect(0, hh - 92, w, 92); const n = o.cadena; for (let i = 0; i < n; i++) { const x = 30 + i * 60; if (x > w - 50) break; c.fillStyle = '#ffb21e'; c.fillRect(x, hh - 70, 40, 40); if (i) { c.fillRect(x - 20, hh - 52, 20, 4) } } }
  scan(c, w, hh);
};
const MSJ = 'YA ME PASÉ A OTRA COSA.';
const pintaMensaje = (c, w, hh, n, cur) => {
  c.fillStyle = '#04100a'; c.fillRect(0, 0, w, hh); c.fillStyle = '#ffb21e'; c.fillRect(0, 0, w, 64); c.fillStyle = '#140b00'; c.font = MONO(34); c.textBaseline = 'middle'; c.fillText('MENSAJE · 2011', 24, 34);
  c.fillStyle = '#3a8a5a'; c.font = MONO(28); c.fillText('DE:  SATOSHI', 24, 112);
  c.fillStyle = '#7dff9a'; c.font = MONO(46); const s1 = MSJ.slice(0, Math.min(n, 13)), s2 = MSJ.slice(13, Math.max(13, n));
  c.fillText(s1, 24, 220); c.fillText(s2, 24, 290);
  if (cur) { const tx = n <= 13 ? c.measureText(s1).width : c.measureText(s2).width; c.fillRect(30 + tx, n <= 13 ? 198 : 268, 24, 44) }
  scan(c, w, hh);
};
// escritorio con CRT al centro (pantalla en z ≈ 0, centro y ≈ 1.14), teclado y silla. o.sinMonitor: solo la mesa
const escritorio = (g, o = {}) => {
  const ma = madera();
  g.add(caja(2.2, .06, .95, ma, 0, .78, 0, .01));
  for (const [x, z] of [[-1.02, -.4], [1.02, -.4], [-1.02, .4], [1.02, .4]]) g.add(caja(.06, .75, .06, ma, x, .375, z));
  let pan = null, mon = null;
  if (!o.sinMonitor) {
    mon = grupo(0, .81, -.18); g.add(mon);
    const carc = mat('#2c2e33', { rug: .5, metal: .15 });
    mon.add(caja(.68, .56, .5, carc, 0, .33, -.08, .04), caja(.5, .44, .34, carc, 0, .33, -.42, .08), caja(.28, .04, .24, carc, 0, .02, -.05), cil(.06, .08, .06, carc, 0, .05, -.05));
    pan = pantalla(.56, .436, 512, o.brillo ?? 1.35); pan.m.position.set(0, .34, .176); mon.add(pan.m);
    const led_ = ns(bola(.012, luzm(VERDE, 3), .28, .1, .175)); mon.add(led_);
  }
  const tm = [mat('#1e2024'), mat('#1e2024'), mat('#fff', { map: txTeclado(), rug: .6 }), mat('#1e2024'), mat('#1e2024'), mat('#1e2024')];
  const tec = caja(.58, .025, .19, tm, 0, .823, .2); g.add(tec);
  // silla
  const sm = mat('#14151a', { rug: .6, metal: .2 });
  const silla = grupo(0, 0, .85); silla.add(caja(.5, .06, .48, sm, 0, .46, 0, .02), caja(.48, .62, .05, sm, 0, .82, .25, .02), cil(.03, .03, .42, mat('#5a5e66', { metal: 1, rug: .3 }), 0, .22, 0, 10), cil(.25, .25, .03, sm, 0, .02, 0, 5));
  g.add(silla);
  const lz = foco(g, '#8fd0ff', o.luzPan ?? 2.2, 0, 1.2, .45, 3.5, 2);
  return { mon, pan, tec, silla, lz };
};
const calabaza = () => {
  const g = new THREE.Group();
  const tx = una('txCal', () => lienzo(512, 256, (c, w, hh) => { c.fillStyle = '#d4601a'; c.fillRect(0, 0, w, hh); for (let i = 0; i < 12; i++) { const x = i * w / 12; const gr = c.createLinearGradient(x, 0, x + w / 12, 0); gr.addColorStop(0, 'rgba(70,20,0,.55)'); gr.addColorStop(.5, 'rgba(255,170,80,.12)'); gr.addColorStop(1, 'rgba(70,20,0,.55)'); c.fillStyle = gr; c.fillRect(x, 0, w / 12, hh) } }));
  const te = una('txCalE', () => lienzo(512, 256, (c, w, hh) => { c.fillStyle = '#000'; c.fillRect(0, 0, w, hh); c.fillStyle = '#ffd27a';
    const cx = w * .25; for (const s of [-1, 1]) { c.beginPath(); c.moveTo(cx + s * 34 - 18, hh * .44); c.lineTo(cx + s * 34 + 18, hh * .44); c.lineTo(cx + s * 34, hh * .3); c.fill() }
    c.beginPath(); c.moveTo(cx - 9, hh * .53); c.lineTo(cx + 9, hh * .53); c.lineTo(cx, hh * .46); c.fill();
    c.beginPath(); c.moveTo(cx - 60, hh * .58); for (let i = 0; i <= 8; i++) c.lineTo(cx - 60 + i * 15, hh * (i % 2 ? .62 : .58)); c.lineTo(cx + 55, hh * .66); for (let i = 8; i >= 0; i--) c.lineTo(cx - 60 + i * 15, hh * (i % 2 ? .7 : .74)); c.fill() }));
  const b = malla(new THREE.SphereGeometry(.17, 40, 24), mat('#fff', { map: tx, rug: .55, emis: '#ffb040', ei: 3.2, emissiveMap: te })); b.scale.set(1.1, .8, 1.1); g.add(b);
  g.add(cil(.018, .026, .08, mat('#3d3a1c', { rug: .8 }), 0, .15, 0, 10));
  return g;
};
// el cuarto completo del gancho: escritorio, encapuchado sentado tecleando y calabaza encendida
const escena = (g, o = {}) => {
  cuarto(g, o); const E = escritorio(g, o);
  let F = null; if (o.figura !== false) { F = encapuchado(); F.position.set(0, .5, .82); F.rotation.y = PI; g.add(F) }
  const cx = o.calX ?? .44; const Ca = calabaza(); Ca.position.set(cx, .93, cx > 0 ? .3 : .12); Ca.rotation.y = cx > 0 ? -.75 : .5; g.add(Ca); foco(g, CALA, 1.4, cx, .96, .34, 2.2, 2);
  luces(g, { clave: ['#ffb070', .45, [3, 4, 4]], contra: ['#4f8dff', 2.6, [-3, 3, -5]], amb: ['#1b2a44', '#050505', .3], sombra: 4, hacia: [0, 1, 0] });
  return { E, F, Ca };
};
const teclea = (F, t, on = 1) => { if (!F) return; F.userData.brazos.forEach((b, i) => { b.rotation.x = -1.05 + on * .05 * Math.max(0, Math.sin(t * 15 + i * 2.1)) }) };

// ---------- el gancho (y el bucle): por encima del hombro, el correo en la pantalla ----------
const GANCHO = (g) => {
  const S = escena(g);
  return q => { const cur = parpadeo(q + .1, .9, .6);
    S.E.pan.pinta('g' + cur, (c, w, hh) => pintaCorreo(c, w, hh, { cursor: cur }));
    teclea(S.F, q);
    camara([1.0 - q * .05, 1.58 - q * .02, 2.55 - q * .1], [-.14, 1.3, -.02], 40, .04);
    P.foco = 2.55 - q * .1; P.ap = .3; P.sacude = .05 };
};
plano('g1', 0, T.g2, NOCHE, (g) => { const G = GANCHO(g); return (t, d) => G(d) });

// ================= PÁGINA 1 · Halloween, el correo, el podio y la rueda de reconocimiento =================
// de frente: dentro de la capucha no hay cara
plano('g2', T.g2, T.m, NOCHE, (g) => {
  const S = escena(g, { sinMonitor: 1, luzPan: 0, calX: -.55 }); const lz = foco(g, '#8fd0ff', 1.6, 0, 1.25, .2, 3, 2);
  return (t, d, u) => { teclea(S.F, t);
    const q = eio(k(t, T.sin - .15, .7));
    camara([mix(.5, .12, q), mix(1.45, 1.5, q), mix(-1.0, -.55, q)], [0, mix(1.62, 1.58, q), .8], mix(40, 36, q), mix(-.05, .02, u));
    lz.intensity = 1.6 + .3 * Math.sin(t * 31) * Math.sin(t * 7);
    P.foco = mix(1.9, 1.38, q); P.ap = .3; P.sacude = .06 };
});
// el correo sale de la pantalla
const sobre = () => {
  const g = new THREE.Group(), pa = mat('#a59c86', { rug: .85 });
  g.add(caja(.32, .2, .012, pa));
  const sh = new THREE.Shape([new THREE.Vector2(-.16, .1), new THREE.Vector2(.16, .1), new THREE.Vector2(0, -.02)]);
  const so = malla(new THREE.ShapeGeometry(sh), mat('#8f8670', { rug: .85, side: THREE.DoubleSide })); so.position.z = .007; g.add(so);
  const se = cil(.026, .026, .01, mat('#a8141a', { rug: .4 }), 0, -.015, .012, 20); se.rotation.x = PI / 2; g.add(se);
  return g;
};
plano('m', T.m, T.x, NOCHE, (g) => {
  const S = escena(g, { figura: false }); const so = sobre(); g.add(so);
  return (t, d, u) => { const env = t > T.correo - .25;
    S.E.pan.pinta('m' + env, (c, w, hh) => pintaCorreo(c, w, hh, { enviado: env }));
    const e = k(t, T.correo - .2, .75), p = eo(e);
    so.visible = env; so.position.set(mix(0, .3, p), mix(1.14, 1.36, p), mix(.02, 1.3, ei(e))); so.rotation.set(mix(0, -.25, p), mix(0, .5, p), mix(0, -.35, p)); so.scale.setScalar(mix(.35, 1, p));
    camara([mix(-.1, .06, u), mix(1.26, 1.3, u), mix(2.0, 1.6, eio(u))], [0, 1.24, 0], 40, mix(.03, -.02, u));
    P.foco = mix(2.0, 1.6, eio(u)); P.ap = .25; P.sacude = env ? .15 : .04 };
});
// llega a una pared de monitores: los expertos en criptografía
const pintaMini = (c, w, hh, on, i) => { c.fillStyle = on ? '#04100a' : '#0b0d0f'; c.fillRect(0, 0, w, hh);
  if (!on) { const r = azar(i + 3); for (let j = 0; j < 160; j++) { const v = 30 + r() * 40 | 0; c.fillStyle = `rgb(${v},${v},${v})`; c.fillRect(r() * w, r() * hh, 4, 3) } scan(c, w, hh); return }
  c.fillStyle = '#5fd4ff'; c.fillRect(0, 0, w, 52); c.fillStyle = '#021018'; c.font = MONO(24); c.textBaseline = 'middle'; c.fillText('CRIPTOGRAFÍA', 14, 28);
  c.fillStyle = '#ece4cf'; c.fillRect(w / 2 - 70, 90, 140, 90); c.strokeStyle = '#8a7f66'; c.lineWidth = 5; c.beginPath(); c.moveTo(w / 2 - 70, 90); c.lineTo(w / 2, 145); c.lineTo(w / 2 + 70, 90); c.stroke();
  c.fillStyle = '#7dff9a'; c.font = MONO(22); c.textAlign = 'center'; c.fillText('CORREO NUEVO', w / 2, 215); c.textAlign = 'left'; scan(c, w, hh) };
plano('x', T.x, T.r1, OSCURO, (g) => {
  piso(g, '#1d1c1b');
  luces(g, { clave: ['#ffb070', .7, [4, 5, 6]], contra: ['#4f8dff', 2.4, [-4, 4, -6]], amb: ['#1b2a44', '#050505', .35], sombra: 0 });
  const carc = mat('#25272c', { rug: .5, metal: .2 }), M = [];
  for (let j = 0; j < 4; j++) for (let i = 0; i < 3; i++) {
    const x = (i - 1) * .82, y = .5 + j * .66, z = -Math.abs(i - 1) * .35, mo = grupo(x, y, z); mo.rotation.y = -(i - 1) * .35;
    mo.add(caja(.7, .56, .5, carc, 0, 0, -.25, .04)); const pn = pantalla(.58, .45, 256, 1.4); pn.m.position.z = .005; mo.add(pn.m); g.add(mo);
    M.push({ pn, mo, ti: T.x + .45 + ((j * 3 + i) * 7 % 12) * .17, so: null });
  }
  g.add(caja(3, .08, .8, mat('#141518', { rug: .7 }), 0, .19, -.3));
  M.forEach(m_ => { m_.so = sobre(); m_.so.scale.setScalar(.6); g.add(m_.so) });
  return (t, d, u) => {
    M.forEach((m_, i) => { const on = t >= m_.ti; m_.pn.pinta(on ? 1 : 0, (c, w, hh) => pintaMini(c, w, hh, on, i));
      const e = k(t, m_.ti - .32, .32), wp = m_.mo.position;
      m_.so.visible = e > 0 && e < 1; m_.so.position.set(mix(0, wp.x, eio(e)), mix(1.6, wp.y, eio(e)) + Math.sin(e * PI) * .3, mix(3.2, wp.z, e)); m_.so.rotation.set(0, (1 - e) * 2, (1 - e) * .8) });
    camara([mix(.35, -.3, u), mix(1.7, 1.95, u), mix(5.0, 6.3, eio(u))], [0, 2.25, -.2], 40, mix(.04, -.03, u));
    P.foco = mix(5.1, 6.4, eio(u)); P.ap = .2 };
});
// podio: hoy podría ser de las personas más ricas del mundo (un «?» en lugar de cara)
const lluviaMonedas = (g, n, sem, area = [5, 3], alto = 7) => { const im = monedas(n), r = azar(sem), S_ = []; for (let i = 0; i < n; i++) S_.push([(r() - .5) * area[0], (r() - .5) * area[1] - 1.0, r(), r() * 6, r() * 6, .8 + r() * .5]); g.add(im);
  im.u = t => { S_.forEach(([x, z, f, a, b, v], i) => { const y = alto - ((t * 2.2 * v + f * alto) % alto); pon(im, i, x, y, z, a + t * 3 * v, b, t * 2) }); im.instanceMatrix.needsUpdate = true }; return im };
plano('r1', T.r1, T.c1, OSCURO, (g) => {
  piso(g, '#1a1816');
  luces(g, { clave: ['#ffcf9a', 1.2, [3, 6, 5]], contra: ['#4f8dff', 2.6, [-3, 4, -6]], amb: ['#1b2a44', '#050505', .3], sombra: 6, hacia: [0, 1, 0] });
  const mr = mat('#121317', { rug: .22, metal: .35, capa: .9 }), filo = luzm(AMBAR, 1.8);
  for (const [x, hh] of [[0, 1.0], [-1.3, .6], [1.3, .4]]) { g.add(caja(1.25, hh, 1.1, mr, x, hh / 2, 0, .02)); g.add(ns(caja(1.27, .025, .02, filo, x, hh - .02, .56))) }
  const F = encapuchado({ pie: 1 }); F.position.set(0, 1.9, 0); F.userData.brazos.forEach((b, i) => { b.rotation.z = (i ? 1 : -1) * .08 }); g.add(F);
  const q = texto('?', { alto: .3, color: AMBAR, i: 2.6 }); q.position.set(0, 1.9 + .97, .2); q.renderOrder = 9; g.add(q);
  const sp = new THREE.SpotLight('#ffd9a0', 60, 14, .32, .6, 1.4); sp.position.set(0, 7, .6); sp.target.position.set(0, 1.6, 0); g.add(sp, sp.target);
  const hz = haz('#ffd9a0', .35, 6.2, 1.25, 0, 7, .3); g.add(hz);
  const L = lluviaMonedas(g, 120, 3, [6, 2], 7);
  return (t, d, u) => { L.u(t);
    q.scale.setScalar(1 + .06 * Math.sin(t * 6)); q.lookAt(camPos);
    const c = [mix(.9, -.3, u), mix(.9, 1.2, u), mix(8.2, 6.6, eio(u))]; camPos.set(...c);
    camara(c, [0, 2.45, 0], 40, mix(-.04, .03, u));
    P.foco = mix(8.2, 6.6, eio(u)); P.ap = .2; P.sacude = t > T.mundo - .05 && t < T.mundo + .5 ? .5 * Math.exp(-(t - T.mundo) * 6) : 0 };
});
const camPos = V3(0, 0, 10);
// rueda de reconocimiento: 5 siluetas genéricas, nadie ha podido probar quién es
const txRueda = () => una('txRueda', () => lienzo(1024, 512, (c, w, hh) => { c.fillStyle = '#3a3c42'; c.fillRect(0, 0, w, hh);
  for (let y = 0; y < hh; y += hh / 12) { c.fillStyle = 'rgba(230,230,230,.55)'; c.fillRect(0, y, w, y % (hh / 3) < 1 ? 5 : 2) } }));
plano('c1', T.c1, T.b1, OSCURO, (g) => {
  piso(g, '#0d0c0b');
  g.add(caja(9, 3.6, .1, mat('#fff', { map: txRueda(), rug: .85 }), 0, 1.8, -.7));
  luces(g, { clave: ['#ffcf9a', .5, [3, 5, 5]], contra: ['#4f8dff', 2.2, [-3, 4, -6]], amb: ['#1b2a44', '#050505', .3], sombra: 0 });
  const AL = [.95, .88, 1.0, .9, .93], CO = ['#2b313b', '#33302c', '#2a2f2a', '#36343a', '#2c2c33'], X = [-2, -1, 0, 1, 2];
  const pe = X.map((x, i) => { const p = persona({ color: CO[i] }); p.scale.setScalar(AL[i]); p.position.set(x, .9 * AL[i], 0); p.rotation.y = (h(i + 2) - .5) * .3; g.add(p); return p });
  const sp = X.map((x, i) => { const s = new THREE.SpotLight('#fff1dc', 0, 7, .38, .5, 1.4); s.position.set(x, 3.7, 1.0); s.target.position.set(x, .8, -.2); s.castShadow = true; s.shadow.mapSize.set(512, 512); g.add(s, s.target); return s });
  const hz = X.map(x => { const z = haz('#fff1dc', .3, 3.5, .7, x, 3.65, .9); z.rotation.x = .1; g.add(z); return z });
  const qs = X.map((x, i) => { const m = texto('?', { alto: .4, color: ROJO, i: 2.4 }); m.position.set(x, 1.95 * AL[i] + .35, .1); m.renderOrder = 9; g.add(m); return m });
  return (t, d, u) => {
    X.forEach((x, i) => { const ti = T.cinco - .05 + i * .13, on = t >= ti, rojo = t >= T.es_q - .05; sp[i].intensity = on ? 30 : 0; sp[i].color.set(rojo ? '#ff7a6a' : '#fff1dc'); hz[i].visible = on;
      hz[i].material.uniforms.uC.value.copy(hdr(rojo ? '#ff6a5a' : '#fff1dc', .3)); const tq = T.quien + i * .06; qs[i].visible = t >= tq; qs[i].scale.setScalar(t >= tq ? 1 + .5 * Math.exp(-(t - tq) * 9) : 1); qs[i].lookAt(camPos) });
    const c = [mix(3.4, 2.6, u), mix(1.5, 1.7, u), mix(10.8, 10.0, eio(u))]; camPos.set(...c);
    camara(c, [mix(-.1, .05, u), 1.45, -.2], 40, .03);
    P.foco = mix(11.3, 10.4, u); P.ap = .2; P.sacude = t > T.es_q - .05 ? .5 * Math.exp(-(t - T.es_q + .05) * 6) : 0 };
});

// ================= PÁGINA 2 · el plan de Bitcoin, la firma, la primera versión y el cuaderno =================
// hoja de papel con lienzo dinámico (recibe luz). Acostada en el plano XZ: el borde de arriba del lienzo queda hacia −z
const papel = (w, hh, px, o = {}) => {
  const c = document.createElement('canvas'); c.width = Math.round(px * w / hh); c.height = px; const g2 = c.getContext('2d');
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const m = malla(new THREE.PlaneGeometry(w, hh), mat('#fff', { map: t, rug: .85, side: THREE.DoubleSide, emis: o.emis, ei: o.ei, emissiveMap: o.emis ? t : undefined }));
  if (o.acostada !== false) m.rotation.x = -PI / 2;
  let ant = null; m.pinta = (clave, f) => { if (clave === ant) return; ant = clave; f(g2, c.width, c.height); t.needsUpdate = true };
  m.W = c.width; m.H = c.height; m.w = w; m.hh = hh;
  return m;
};
// la firma: un garabato con lazos (puntos en px del lienzo de la hoja de 1024 × 1330)
const FIRMA = (() => { const p = []; for (let i = 0; i <= 160; i++) { const s = i / 160, x = 150 + s * 520 + 38 * Math.sin(s * PI * 9), y = 1135 - 42 * Math.sin(s * PI * 9 + .6) * (1 - s * .4) - s * 30; p.push([x, y]) } return p })();
const NOMBRE = 'SATOSHI NAKAMOTO';
const pintaPlan = (c, w, hh, o = {}) => {
  c.fillStyle = '#efeadf'; c.fillRect(0, 0, w, hh);
  c.fillStyle = '#111'; c.font = '400 170px Anton'; c.textAlign = 'center'; c.textBaseline = 'alphabetic'; c.fillText('BITCOIN', w / 2, 230);
  c.font = MONO(30); c.fillStyle = '#444'; c.fillText('EL PLAN · 2008', w / 2, 290);
  c.textAlign = 'left'; const r = azar(21);
  for (let i = 0; i < 9; i++) { c.fillStyle = 'rgba(30,30,30,.45)'; c.fillRect(110, 360 + i * 34, (w - 220) * (i === 8 ? .5 : .85 + r() * .15), 13) }
  // diagrama: bloques encadenados
  for (let i = 0; i < 4; i++) { const x = 120 + i * 210; c.strokeStyle = '#222'; c.lineWidth = 6; c.strokeRect(x, 700, 150, 120); bitcoin(c, x + 75, 762, 70, '#222'); if (i) { c.fillStyle = '#222'; c.fillRect(x - 60, 757, 60, 6) } }
  for (let i = 0; i < 4; i++) { c.fillStyle = 'rgba(30,30,30,.4)'; c.fillRect(110, 880 + i * 34, (w - 220) * (.7 + r() * .3), 13) }
  // la firma
  c.fillStyle = '#555'; c.fillRect(140, 1180, 560, 3); c.font = MONO(26); c.fillStyle = '#666'; c.fillText('FIRMA', 140, 1218);
  const n = Math.floor((o.firma ?? 0) * FIRMA.length); if (n > 1) { c.strokeStyle = '#13203f'; c.lineWidth = 8; c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath(); c.moveTo(...FIRMA[0]); for (let i = 1; i < n; i++) c.lineTo(...FIRMA[i]); c.stroke() }
  if (o.nombre) { c.fillStyle = '#111'; c.font = MONO(44); c.fillText(NOMBRE.slice(0, o.nombre), 140, 1280) }
};
const pluma = () => { const g = new THREE.Group(); const neg = mat('#0c0d10', { rug: .2, metal: .3, capa: 1 }), dor = mat('#b89048', { metal: 1, rug: .5 });
  const b = grupo(0, 0, 0); b.add(cil(.016, .019, .2, neg, 0, .13, 0, 20), cil(.02, .02, .02, dor, 0, .23, 0, 20), cil(.014, .006, .04, dor, 0, .015, 0, 16)); b.rotation.set(.45, 0, -.35); g.add(b); return g };
const mesa = (g, y = 0) => { const p = malla(new THREE.PlaneGeometry(8, 8), madera()); p.rotation.x = -PI / 2; p.position.y = y; g.add(p); return p };
plano('b1', T.b1, T.b2, NOCHE, (g) => {
  mesa(g); luces(g, { clave: ['#ffcf9a', 2.2, [2, 5, 3]], contra: ['#4f8dff', 1.6, [-3, 3, -4]], amb: ['#1b2a44', '#050505', .35], sombra: 3 });
  for (let i = 0; i < 4; i++) { const s = malla(new THREE.PlaneGeometry(.8, 1.04), mat('#e3ddd0', { rug: .9 })); s.rotation.set(-PI / 2, 0, (h(i) - .5) * .25); s.position.set((h(i + 5) - .5) * .1, .002 + i * .002, (h(i + 9) - .5) * .1); g.add(s) }
  const hoja = papel(.8, 1.04, 1330); hoja.position.y = .012; g.add(hoja);
    return (t, d, u) => { hoja.pinta('p', (c, w, hh) => pintaPlan(c, w, hh));
    const e = k(t, T.y2008 - .05, .35);
    camara([mix(-.25, .15, u), mix(2.2, 1.95, eio(u)), mix(1.25, 1.45, eio(u))], [mix(-.05, 0, u), 0, mix(-.62, -.5, u)], 40, mix(-.08, .03, u));
    P.foco = mix(2.4, 2.25, u); P.ap = .25; P.sacude = e > 0 && e < 1 ? .3 * (1 - e) : 0 };
});
const _c = V3(0, 0, 0); const cam3 = () => _c.copy(K.cam.position);
plano('b2', T.b2, T.v1, NOCHE, (g) => {
  mesa(g); luces(g, { clave: ['#ffcf9a', 2.4, [2, 5, 3]], contra: ['#4f8dff', 1.6, [-3, 3, -4]], amb: ['#1b2a44', '#050505', .35], sombra: 3 });
  const hoja = papel(.8, 1.04, 1330); hoja.position.y = .01; g.add(hoja);
  const pl = pluma(); g.add(pl);
  const aW = (px, py) => [(px / 1024 - .5) * .8, .012, (py / 1330 - .5) * 1.04];
  return (t, d, u) => {
    const f = k(t, T.firma - .05, T.nakamoto - .3 - T.firma), nn = Math.floor(cl((t - T.satoshi + .05) / (T.nakamoto + .7 - T.satoshi)) * NOMBRE.length);
    hoja.pinta(Math.round(f * 160) + '·' + nn, (c, w, hh) => pintaPlan(c, w, hh, { firma: f, nombre: nn }));
    const pt = FIRMA[Math.min(159, Math.floor(f * 160))], tip = aW(...pt), alza = f >= 1 ? eo(k(t, T.nakamoto - .3, .5)) : 0;
    pl.position.set(tip[0] + alza * .3, tip[1] + alza * .06, tip[2] - alza * .1);
    const cx = mix(-.17, -.12, u);
    camara([cx + .04, mix(.7, .76, u), mix(1.05, 1.1, u)], [cx, 0, .27], 40, mix(-.05, .04, u));
    P.foco = mix(.95, 1.0, u); P.ap = .4 };
});
// enero 2009: la PC se enciende y sale el primer bloque
const txBloque = () => una('txBlo', () => lienzo(256, 256, (c, w, hh) => { c.fillStyle = '#6a4512'; c.fillRect(0, 0, w, hh); c.strokeStyle = '#ffcf6a'; c.lineWidth = 10; c.strokeRect(10, 10, w - 20, hh - 20); bitcoin(c, w / 2, hh / 2 + 6, 140, '#ffd27a') }));
const bloque = (s = .4) => { const m = mat('#fff', { map: txBloque(), metal: .7, rug: .3, emis: '#ffb21e', ei: .5, emissiveMap: txBloque() }); const b = caja(s, s, s, m, 0, 0, 0, s * .06); return b };
const pintaVersion = (c, w, hh, p) => { c.fillStyle = '#04100a'; c.fillRect(0, 0, w, hh); c.fillStyle = '#ffb21e'; c.font = '400 120px Anton'; c.textAlign = 'center'; c.fillText('BITCOIN', w / 2, 190);
  c.fillStyle = '#7dff9a'; c.font = MONO(34); c.fillText('PRIMERA VERSIÓN', w / 2, 262); c.strokeStyle = '#3dff9a'; c.lineWidth = 4; c.strokeRect(80, 320, w - 160, 50);
  c.fillStyle = '#3dff9a'; c.fillRect(88, 328, (w - 176) * p, 34); c.textAlign = 'left'; scan(c, w, hh) };
plano('v1', T.v1, T.l1, OSCURO, (g) => {
  cuarto(g, { vx: -1.3 }); const E = escritorio(g, { brillo: 1.3, luzPan: 0 });
  luces(g, { clave: ['#ffb070', .6, [3, 4, 4]], contra: ['#4f8dff', 2.2, [-3, 3, -5]], amb: ['#1b2a44', '#050505', .25], sombra: 4, hacia: [0, 1, 0] });
  const tor = grupo(.62, .81, -.1); const cm = mat('#2a2c31', { rug: .5, metal: .2 }); tor.add(caja(.24, .52, .5, cm, 0, .26, 0, .02)); for (let i = 0; i < 3; i++) tor.add(caja(.18, .04, .01, mat('#15161a'), 0, .42 - i * .07, .251));
  const pw = ns(bola(.014, luzm('#1a1d22', 1), .07, .1, .252)); tor.add(pw); g.add(tor);
  const B = bloque(.32); g.add(B); const lzB = foco(g, AMBAR, 0, 0, 1.6, .3, 3, 2);
  const ch = emisor({ n: 120, tipo: 'chispa', rafaga: 1, esc: .05, vida: 1, vel: [.6, 2.2], abre: 3.2, grav: [0, -2, 0], tam: [.025, .008], col: [[6, 3.5, 1], 0, [2, .6, .1]], estira: .8, semilla: 13 }); g.add(ch);
  return (t, d, u) => { const on = t >= T.lanza;
    pw.material.color.copy(on ? hdr(VERDE, 4) : hdr('#1a1d22', 1)); E.lz.intensity = on ? 2.2 : 0;
    const p = cl((t - T.lanza - .15) / 1.0);
    E.pan.pinta(on ? 'v' + Math.round(p * 20) : 'off', (c, w, hh) => { if (!on) { c.fillStyle = '#060708'; c.fillRect(0, 0, w, hh); scan(c, w, hh) } else pintaVersion(c, w, hh, p) });
    const e = k(t, T.version - .1, .55); B.visible = e > 0; B.position.set(0, mix(1.0, 1.66, eb(e)), mix(-.1, .15, e)); B.rotation.set(.3 + t * .4, .6 + t * .9, 0); lzB.intensity = e > 0 ? 1.6 : 0;
    ch.position.set(0, 1.66, .15); ch.u(t, T.version + .45); ch.visible = t > T.version + .45;
    const q = eio(k(t, T.lanza - .3, 1.6));
    camara([mix(.75, .35, q), mix(1.25, 1.45, q), mix(2.4, 2.1, q)], [mix(.25, 0, q), mix(1.15, 1.5, q), 0], 40, mix(-.05, .03, u));
    P.foco = mix(2.4, 2.1, q); P.ap = .25; P.flash = on ? .12 * Math.exp(-(t - T.lanza) * 8) : 0; P.sacude = t > T.version + .4 ? .4 * Math.exp(-(t - T.version - .4) * 5) : 0 };
});
// el cuaderno de cuentas que todos comparten: el mismo cuaderno en muchas mesas
const pintaCuentas = (c, w, hh, o = {}) => {
  c.fillStyle = '#ece5d2'; c.fillRect(0, 0, w, hh); c.strokeStyle = 'rgba(70,110,160,.35)'; c.lineWidth = 2; for (let y = 120; y < hh; y += 52) { c.beginPath(); c.moveTo(20, y); c.lineTo(w - 20, y); c.stroke() }
  c.strokeStyle = 'rgba(200,60,60,.45)'; c.beginPath(); c.moveTo(70, 0); c.lineTo(70, hh); c.stroke();
  c.fillStyle = '#1a1a1a'; c.font = '400 60px Anton'; c.textBaseline = 'alphabetic'; c.fillText(o.titulo ?? 'CUENTAS', 90, 92);
  const L = o.filas || [['A', 'B'], ['C', 'A'], ['B', 'D'], ['D', 'E'], ['E', 'C'], ['A', 'F'], ['F', 'B'], ['C', 'D']];
  const n = o.n ?? L.length;
  L.slice(0, n).forEach(([a, b], i) => { const y = 160 + i * 52; c.fillStyle = '#1d2b55'; c.font = MONO(32); c.fillText(`${a}  →  ${b}`, 90, y); bitcoin(c, w - 90, y - 12, 38, '#1d2b55') });
};
const cuaderno = (o = {}) => {
  const g = new THREE.Group();
  g.add(caja(1.0, .03, .68, mat('#3a1c12', { rug: .5, capa: .3 }), 0, .015, 0, .01));
  const iz = papel(.47, .64, 700), de_ = papel(.47, .64, 700);
  iz.position.set(-.245, .036, 0); iz.rotation.set(-PI / 2, -.05, 0); de_.position.set(.245, .036, 0); de_.rotation.set(-PI / 2, .05, 0);
  g.add(iz, de_, cil(.008, .008, .64, mat('#bfc3c8', { metal: 1, rug: .3 }), 0, .04, 0, 8).rotateX(PI / 2));
  g.userData = { iz, de: de_ };
  return g;
};
const txCuadernoMini = () => una('txCM', () => lienzo(512, 350, (c, w, hh) => { c.fillStyle = '#3a1c12'; c.fillRect(0, 0, w, hh); c.fillStyle = '#e4dcc6'; c.fillRect(10, 10, w / 2 - 14, hh - 20); c.fillRect(w / 2 + 4, 10, w / 2 - 14, hh - 20);
  c.fillStyle = 'rgba(29,43,85,.6)'; for (let i = 0; i < 8; i++) { c.fillRect(40, 50 + i * 34, 140, 10); c.fillRect(w / 2 + 30, 50 + i * 34, 140, 10) } }));
plano('l1', T.l1, T.n1, NOCHE, (g) => {
  piso(g, '#191714');
  luces(g, { clave: ['#ffcf9a', 1.0, [3, 6, 4]], contra: ['#4f8dff', 2.0, [-4, 5, -6]], amb: ['#1b2a44', '#050505', .35], sombra: 4, hacia: [0, .8, 0] });
  const N = 7, SP = 3.2, n = N * N - 1;
  const mesas = new THREE.InstancedMesh(new THREE.BoxGeometry(1.5, .06, 1.0), madera(), N * N), cms = new THREE.InstancedMesh(new THREE.BoxGeometry(1.0, .03, .68), [mat('#3a1c12'), mat('#3a1c12'), mat('#fff', { map: txCuadernoMini(), rug: .8 }), mat('#3a1c12'), mat('#3a1c12'), mat('#3a1c12')], N * N);
  const fo = new THREE.InstancedMesh(new THREE.SphereGeometry(.07, 12, 8), luzm('#ffd9a0', 3), N * N);
  let i = 0; for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) { const x = (a - 3) * SP, z = (b - 3) * SP; pon(mesas, i, x, .75, z); pon(cms, i, x, .795, z, 0, (h(i) - .5) * .2, 0, a === 3 && b === 3 ? 0 : 1); pon(fo, i, x + .55, 1.25, z - .3); i++ }
  mesas.frustumCulled = cms.frustumCulled = fo.frustumCulled = false; g.add(mesas, cms, fo);
  const CU = cuaderno(); CU.position.set(0, .78, 0); g.add(CU); foco(g, '#ffcf9a', .5, .6, 1.6, -.3, 3, 2);
  // líneas de luz que conectan todas las mesas
  const red = []; for (let a = 0; a < N; a++) { const l1 = ns(caja(SP * (N - 1), .015, .015, luzm(CIAN, 2.2), 0, .8, (a - 3) * SP)), l2 = ns(caja(.015, .015, SP * (N - 1), luzm(CIAN, 2.2), (a - 3) * SP, .8, 0)); g.add(l1, l2); red.push(l1, l2) }
  return (t, d, u) => {
    const fn = cl(Math.floor((t - T.l1) * 3.2) + 3, 3, 8);
    CU.userData.iz.pinta('i' + fn, (c, w, hh) => pintaCuentas(c, w, hh, { n: fn })); CU.userData.de.pinta('d', (c, w, hh) => pintaCuentas(c, w, hh, { titulo: '', filas: [['B', 'C'], ['D', 'A'], ['E', 'F']] }));
    const e = k(t, T.todos - .1, .6); red.forEach((l, j) => { l.visible = e > 0; if (j % 2) l.scale.z = Math.max(.001, e); else l.scale.x = Math.max(.001, e) });
    const q = eio(k(t, T.cuaderno - .1, 2.4));
    camara([mix(.05, 5.5, q), mix(2.2, 9.5, q), mix(1.1, 11, q)], [0, mix(.78, -.5, q), mix(-.25, -2.5, q)], mix(40, 44, q), mix(-.04, .05, q));
    P.foco = q < .2 ? mix(1.7, 3, q * 5) : 0; P.ap = .3 };
});

// ================= PÁGINA 3 · la noticia escondida, 2011 y se va =================
const pintaPeriodico = (c, w, hh, o = {}) => {
  c.fillStyle = '#e6dfca'; c.fillRect(0, 0, w, hh); const r = azar(31);
  c.fillStyle = '#111'; c.fillRect(30, 30, w - 60, 6); c.fillRect(30, 44, w - 60, 2);
  c.font = '400 118px Anton'; c.textBaseline = 'alphabetic'; c.fillText('RESCATE A', 34, 170); c.fillText('LOS BANCOS', 34, 290);
  for (let i = 0; i < 2; i++) { c.fillStyle = 'rgba(20,20,20,.55)'; c.fillRect(34, 320 + i * 30, (w - 80) * (.9 - i * .25), 16) }
  // foto de un edificio con columnas (tramado)
  const fx = 34, fy = 400, fw = w * .5, fh = hh - 440; c.fillStyle = '#bdb6a2'; c.fillRect(fx, fy, fw, fh);
  for (let y = fy; y < fy + fh; y += 8) for (let x = fx; x < fx + fw; x += 8) { const cx = (x - fx) / fw, cy = (y - fy) / fh; let v = .25;
    if (cy > .25 && cy < .9 && ((cx * 7) % 1) < .45 && cx > .08 && cx < .92) v = .7; if (cy > .1 && cy < .25 && Math.abs(cx - .5) < .5 - (cy - .1) * 2.5) v = .6; if (cy > .9) v = .55;
    c.fillStyle = '#222'; c.beginPath(); c.arc(x + 4, y + 4, 3.6 * v, 0, 7); c.fill() }
  for (let i = 0; i < 16; i++) { c.fillStyle = 'rgba(20,20,20,.42)'; c.fillRect(fx + fw + 26, fy + i * 30, (w - fw - 100) * (.8 + r() * .2), 12) }
  if (o.marca > 0) { c.strokeStyle = '#d0281e'; c.lineWidth = 12; c.lineCap = 'round'; c.beginPath(); c.ellipse(w * .45, 220, w * .48, 150, -.03, -PI * .9, -PI * .9 + o.marca * PI * 2.1); c.stroke() }
};
plano('n1', T.n1, T.n2, NOCHE, (g) => {
  mesa(g); luces(g, { clave: ['#ffcf9a', 2.0, [2, 5, 3]], contra: ['#4f8dff', 1.6, [-3, 3, -4]], amb: ['#1b2a44', '#050505', .35], sombra: 2 });
  const CU = cuaderno(); g.add(CU);
  const pe = papel(.36, .27, 512); g.add(pe);
  return (t, d, u) => {
    CU.userData.iz.pinta('i', (c, w, hh) => pintaCuentas(c, w, hh, { titulo: 'PRIMERA HOJA', n: 6 })); CU.userData.de.pinta('d', (c, w, hh) => pintaCuentas(c, w, hh, { titulo: '', n: 0 }));
    pe.pinta('p', (c, w, hh) => pintaPeriodico(c, w, hh));
    const e = eio(k(t, T.escondida - .1, 1.2));
    pe.position.set(mix(-.26, -.2, e), mix(.026, .06, e), mix(.02, .3, e)); pe.rotation.set(-PI / 2 + e * .3, 0, mix(.04, -.1, e));
    const q = eio(u);
    camara([mix(-.08, -.16, q), mix(1.05, .95, q), mix(.6, .95, q)], [-.22, .03, mix(-.1, .02, q)], 40, mix(-.06, .03, u));
    P.foco = mix(1.1, 1.0, q); P.ap = .35 };
});
plano('n2', T.n2, T.s1, NOCHE, (g) => {
  mesa(g); luces(g, { clave: ['#ffcf9a', 2.4, [2, 5, 3]], contra: ['#4f8dff', 1.4, [-3, 3, -4]], amb: ['#1b2a44', '#050505', .35], sombra: 2 });
  const pe = papel(1.2, .9, 1024); pe.position.y = .005; pe.rotation.z = .04; g.add(pe);
  return (t, d, u) => { const mk = k(t, T.bancos + .05, .45);
    pe.pinta('m' + Math.round(mk * 30), (c, w, hh) => pintaPeriodico(c, w, hh, { marca: mk }));
    camara([mix(-.42, -.32, u), mix(1.9, 1.8, u), mix(.55, .62, u)], [mix(-.3, -.22, u), 0, -.4], 40, mix(-.07, .04, u));
    P.foco = mix(1.95, 1.9, u); P.ap = .3; P.sacude = mk > 0 && mk < 1 ? .15 : 0 };
});
plano('s1', T.s1, T.s2, NOCHE, (g) => {
  const S = escena(g);
  return (t, d, u) => { const n = Math.floor(cl((t - T.escribe) / (T.cosa + .2 - T.escribe)) * MSJ.length), cur = parpadeo(t, .5, .3) || (n > 0 && n < MSJ.length);
    S.E.pan.pinta('s' + n + cur, (c, w, hh) => pintaMensaje(c, w, hh, n, cur));
    teclea(S.F, t, t > T.escribe && t < T.cosa + .2 ? 1 : 0);
    camara([mix(-.85, -.68, u), mix(1.72, 1.66, u), mix(2.35, 2.05, eio(u))], [.02, 1.36, 0], 40, mix(-.05, .02, u));
    P.foco = mix(2.55, 2.2, eio(u)); P.ap = .3 };
});
// y nunca más se supo de él: se levanta, sale por la puerta y se apaga la luz
plano('s2', T.s2, T.d1, NOCHE, (g) => {
  const S = escena(g, { figura: false, vx: -1.4 });
  const F = encapuchado({ pie: 1 }); g.add(F);
  // puerta al fondo con luz del pasillo
  const px = 1.45; g.add(ns(caja(.95, 2.05, .02, luzm('#ffcf9a', 1.6), px, 1.03, -1.585)));
  const mo = mat('#0b0c10', { rug: .7 }); g.add(caja(.08, 2.15, .12, mo, px - .5, 1.07, -1.55), caja(.08, 2.15, .12, mo, px + .5, 1.07, -1.55), caja(1.08, .08, .12, mo, px, 2.12, -1.55));
  const bis = grupo(px + .47, 0, -1.56); const hoja = caja(.94, 2.04, .05, mat('#2a1d14', { rug: .6 }), -.47, 1.02, 0); bis.add(hoja); g.add(bis);
  const lp = foco(g, '#ffcf9a', 4, px, 1.5, -1.1, 5, 2);
  return (t, d, u) => {
    const ts = T.supo - .1, cerr = eo(k(t, ts, .22)), ap = t > T.supo + .35;
    bis.rotation.y = mix(1.6, 0, cerr); lp.intensity = 4 * (1 - cerr);
    const p = cl((t - T.s2 - .2) / (ts - .3 - T.s2)); F.visible = p < 1;
    F.position.set(mix(.8, px, eio(p)), .9 + .03 * Math.abs(Math.sin(t * 6)), mix(.45, -1.45, eio(p))); F.rotation.y = Math.atan2(px - .8, -1.9);
    S.E.pan.pinta(ap ? 'off' : 'on', (c, w, hh) => { if (ap) { c.fillStyle = '#000'; c.fillRect(0, 0, w, hh) } else pintaCorreo(c, w, hh, { enviado: 1 }) });
    S.E.lz.intensity = ap ? 0 : 2.2;
    camara([mix(-1.5, -1.25, u), mix(1.75, 1.65, u), mix(3.4, 3.0, u)], [.45, 1.15, -.6], 40, mix(-.03, .02, u));
    P.foco = 0; P.exp = ap ? .5 : 1; P.sacude = t > ts && t < ts + .4 ? .4 : 0 };
});

// ================= PÁGINA 4 · el rastro del dinero, la bóveda y la montaña de monedas =================
const ZB = -9;   // pared de la bóveda
const boveda = (g, o = {}) => {
  const con = mat('#3a3a3c', { rug: .85, map: txPiso() }), ac = o.polvo ? mat('#8a867c', { metal: .6, rug: .75 }) : mat('#9aa1a9', { metal: 1, rug: .32 });
  if (o.hueco) { g.add(caja(6, 7, .6, con, -4, 3.5, ZB), caja(6, 7, .6, con, 4, 3.5, ZB), caja(2, 3.7, .6, con, 0, 4.55, ZB), caja(2, .7, .6, con, 0, .35, ZB));
    g.add(ns(caja(2, 2, .05, luzm('#ffb65a', 2.2), 0, 1.7, ZB - .6))) }
  else g.add(caja(14, 7, .6, con, 0, 3.5, ZB));
  g.add(malla(new THREE.TorusGeometry(1.52, .1, 16, 64), mat('#5c6168', { metal: 1, rug: .4 }), 0, 1.7, ZB + .32));
  const bis = grupo(-1.45, 1.7, ZB + .55); g.add(bis);
  const pu = grupo(1.45, 0, 0); bis.add(pu);
  const disco = cil(1.45, 1.45, .45, ac, 0, 0, 0, 64); disco.rotation.x = PI / 2; pu.add(disco);
  pu.add(de(malla(new THREE.TorusGeometry(1.3, .045, 10, 64), ac), 0, 0, .24));
  for (let i = 0; i < 16; i++) { const a = i / 16 * PI * 2; const pe = cil(.06, .06, .08, ac, Math.cos(a) * 1.2, Math.sin(a) * 1.2, .25, 12); pe.rotation.x = PI / 2; pu.add(pe) }
  const hub = cil(.22, .26, .2, ac, 0, 0, .32, 32); hub.rotation.x = PI / 2; pu.add(hub);
  const rueda = grupo(0, 0, .46); pu.add(rueda); rueda.add(malla(new THREE.TorusGeometry(.6, .05, 12, 48), ac));
  for (let i = 0; i < 3; i++) { const s = caja(1.2, .07, .07, ac); s.rotation.z = i * PI / 3; rueda.add(s) }
  for (const y of [.9, -.9]) bis.add(caja(.3, .45, .4, mat('#4a4f56', { metal: 1, rug: .4 }), -.05, y, -.05));
  const lamp = ns(bola(.12, luzm('#3a1010', 1), 0, 3.55, ZB + .4)); g.add(lamp); const ll = foco(g, ROJO, 0, 0, 3.4, ZB + 1.2, 6, 2);
  return { bis, pu, rueda, lamp, ll };
};
plano('d1', T.d1, T.d2, OSCURO, (g) => {
  piso(g, '#24211d'); const B = boveda(g);
  luces(g, { clave: ['#ffcf9a', .3, [3, 6, 4]], contra: ['#4f8dff', 1.4, [-4, 5, -6]], amb: ['#1b2a44', '#050505', .25], sombra: 0 });
  const NM = 60, im = monedas(NM); for (let i = 0; i < NM; i++) { const z = 2.6 - i * .19, x = .55 * Math.sin(z * .45) + (h(i) - .5) * .12; pon(im, i, x, .02, z, (h(i + 3) - .5) * .2, h(i + 7) * 6, (h(i + 9) - .5) * .2) } g.add(im);
  const sp = new THREE.SpotLight('#fff1dc', 40, 14, .42, .55, 1.2); sp.castShadow = true; g.add(sp, sp.target);
  return (t, d, u) => {
    const q = eio(u), cz = mix(4.0, -1.6, q), ve = eio(k(t, T.encuentras - .3, .7));
    const c = [.4 * Math.sin(cz * .45), mix(.75, 1.25, ve), cz];
    camara(c, [.4 * Math.sin((cz - 3) * .45) * (1 - ve), mix(.1, 1.7, ve), mix(cz - 3, ZB, ve)], 40, .03 * Math.sin(t * 1.3));
    sp.position.set(c[0] + .25, c[1] - .1, c[2] - .2); sp.target.position.set(c[0], 0, c[2] - 3.5); sp.intensity = 40 * (1 - ve * .9);
    const on = t > T.encuentras - .3; B.lamp.material.color.copy(on ? hdr(AMBAR, 3) : hdr('#3a1010', 1)); B.ll.color.set(AMBAR); B.ll.intensity = on ? 10 : 0;
    P.foco = 0; P.sacude = .05 };
});
plano('d2', T.d2, T.w1, OSCURO, (g) => {
  piso(g, '#24211d'); const B = boveda(g);
  luces(g, { clave: ['#ffcf9a', 1.2, [3, 4, 6]], contra: ['#4f8dff', 1.6, [-4, 5, -2]], amb: ['#1b2a44', '#050505', .3], sombra: 0 });
  return (t, d, u) => {
    const a = t < T.no_pues ? eo(k(t, T.d2, T.no_pues - T.d2)) * .9 : .9 - eb(k(t, T.no_pues, .25)) * .35;
    B.rueda.rotation.z = -a;
    const on = t >= T.no_pues; B.lamp.material.color.copy(on && parpadeo(t - T.no_pues, .2, .12) ? hdr(ROJO, 4) : hdr('#3a1010', 1)); B.ll.intensity = on ? 14 : 0;
    camara([mix(.7, .45, u), mix(1.55, 1.5, u), ZB + mix(5.6, 5.0, u)], [0, 2.15, ZB + .4], 40, on ? -.04 : .02);
    P.foco = 4.6; P.ap = .3; P.sacude = on ? 1.3 * Math.exp(-(t - T.no_pues) * 5) : .1; P.tinte = on ? [1.15, .88, .86] : [1, 1, 1] };
});
// la cartera no se ha movido desde 2010: polvo, telarañas y el letrero del último movimiento
const telarana = (x, y, z, s, sem) => { const r = azar(sem), pts = []; const R = [];
  for (let i = 0; i < 9; i++) { const a = i / 8 * PI / 2 + (r() - .5) * .1; R.push(a); pts.push(0, 0, 0, Math.cos(a) * s, -Math.sin(a) * s, 0) }
  for (let j = 1; j < 7; j++) { const rr = j / 7 * s; for (let i = 0; i < 8; i++) { const a = R[i], b = R[i + 1], ra = rr * (.92 + r() * .1), rb = rr * (.92 + r() * .1); pts.push(Math.cos(a) * ra, -Math.sin(a) * ra, 0, Math.cos(b) * rb, -Math.sin(b) * rb, 0) } }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pts, 3));
  const l = new THREE.LineSegments(geo, new THREE.LineBasicMaterial({ color: hdr('#d8dce2', 1.1), transparent: true, opacity: .35 })); l.position.set(x, y, z); l.userData.ns = 1; return l };
plano('w1', T.w1, T.w2, OSCURO, (g) => {
  piso(g, '#24211d'); const B = boveda(g, { polvo: 1 });
  luces(g, { clave: ['#ffcf9a', 1.4, [-4, 6, 6]], contra: ['#4f8dff', 1.6, [4, 5, -2]], amb: ['#1b2a44', '#050505', .3], sombra: 0 });
  const w1 = telarana(-1.62, 3.3, ZB + .33, 1.1, 3); g.add(w1); const w2 = telarana(1.62, 3.3, ZB + .33, 1.0, 9); w2.scale.x = -1; g.add(w2);
  const w3 = telarana(-.62, .5, ZB + 1.03, .55, 5); w3.rotation.z = PI / 2; B.pu.add(w3); w3.position.set(.52, .5, .5);
  const pn = pantalla(.95, .3, 200, 1.6); pn.m.position.set(0, -.98, .26); B.pu.add(pn.m);
  pn.pinta('x', (c, w, hh) => { c.fillStyle = '#1a1204'; c.fillRect(0, 0, w, hh); c.fillStyle = '#ffb21e'; c.font = MONO(36); c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('ÚLTIMO MOVIMIENTO', w / 2, hh * .3); c.font = MONO(72); c.fillText('2010', w / 2, hh * .7) });
  const po = emisor({ n: 260, tipo: 'chispa', vida: 7, vel: [.02, .12], abre: 3.2, caja: [4, 3.4, 2.5], tam: [.018, .018], col: [[.9, .75, .5], [.9, .75, .5], [.6, .5, .35]], grav: [0, -.01, 0], semilla: 21, turb: .15 }); po.position.set(0, 1.9, ZB + 1.8); g.add(po);
  const hz = haz('#ffe2b0', .22, 7, 1.3, -3.2, 5.6, ZB + 2.5); hz.rotation.z = -.55; g.add(hz);
  return (t, d, u) => { po.u(t);
    orbita([0, 2.0, ZB + .4], mix(7.4, 6.4, eio(u)), mix(-16, 6, u), mix(2, -2, u), 40, mix(.04, -.03, u), 0);
    P.foco = mix(7.4, 6.4, eio(u)); P.ap = .25; P.exp = .95 };
});
plano('w2', T.w2, T.w3, OSCURO, (g) => {
  piso(g, '#24211d'); const B = boveda(g, { polvo: 1, hueco: 1 });
  luces(g, { clave: ['#ffcf9a', 1.0, [-4, 6, 6]], contra: ['#4f8dff', 1.6, [4, 5, -2]], amb: ['#1b2a44', '#050505', .3], sombra: 0 });
  const lo = foco(g, '#ffb65a', 0, 0, 1.7, ZB - .9, 14, 1.2);
  const po = emisor({ n: 200, tipo: 'chispa', vida: 7, vel: [.02, .12], abre: 3.2, caja: [4, 3.4, 3], tam: [.018, .018], col: [[1.4, 1, .5], [1.2, .9, .5], [.6, .5, .35]], semilla: 22, turb: .15 }); po.position.set(0, 1.9, ZB + 2); g.add(po);
  return (t, d, u) => { po.u(t);
    B.rueda.rotation.z = -eio(k(t, T.hay - .95, .5)) * PI * 1.5;
    const ab = eio(k(t, T.hay - .5, .7)); B.bis.rotation.y = ab * 1.3; lo.intensity = ab * 10;
    camara([mix(-.3, .2, u), mix(1.6, 1.55, u), ZB + mix(7.4, 5.6, eio(u))], [0, 2.1, ZB], 40, mix(-.02, .02, u));
    P.foco = 0; P.sacude = ab > 0 && ab < 1 ? .25 : .04; P.flash = .08 * ab };
});
// montaña de monedas dentro de la bóveda
const montana = (g, n, R, H, sem) => { const im = monedas(n), r = azar(sem);
  for (let i = 0; i < n; i++) { const a = r() * PI * 2, rr = R * Math.sqrt(r()), y = H * Math.pow(1 - rr / R, 1.25) * (.9 + .1 * r()); pon(im, i, Math.cos(a) * rr, y + .02, Math.sin(a) * rr, (r() - .5) * 1.6, r() * 6, (r() - .5) * 1.6, 1.35) }
  g.add(im); const co = cil(.1, R * .97, H * .94, mat('#4a300c', { metal: .8, rug: .5 }), 0, H * .47, 0, 48); g.add(co); return im };
plano('w3', T.w3, T.m1, ORO_OPC, (g) => {
  piso(g, '#2a2218');
  luces(g, { clave: ['#ffcf8a', 2.2, [3, 7, 5]], contra: ['#4f8dff', 2.4, [-5, 4, -6]], amb: ['#3a2a14', '#050505', .4], sombra: 8, hacia: [0, 1, 0] });
  montana(g, 6500, 3.4, 2.4, 5);
  g.add(caja(16, 8, .4, mat('#3a3c40', { metal: .8, rug: .4 }), 0, 4, -6), caja(.4, 8, 16, mat('#3a3c40', { metal: .8, rug: .4 }), -7, 4, 0));
  const cae = monedas(50), S_ = []; const r = azar(8); for (let i = 0; i < 50; i++) S_.push([(r() - .5) * .6, (r() - .5) * .6, r(), r() * 6]); g.add(cae);
  foco(g, '#ffcf8a', 6, 0, 4.2, 1.5, 9, 1.5);
  return (t, d, u) => { S_.forEach(([x, z, f, a], i) => { const y = 2.4 + 4 - ((t * 3 + f * 4) % 4); pon(cae, i, x, y, z, a + t * 4, a, t * 3) }); cae.instanceMatrix.needsUpdate = true;
    orbita([0, 1.4, 0], mix(9.8, 8.4, eio(u)), mix(-28, 16, u), mix(24, 34, eio(u)), 40, mix(.05, -.03, u), 1.6);
    P.foco = mix(9.6, 8.2, eio(u)); P.ap = .2; P.sacude = t > T.bitcoins && t < T.bitcoins + .6 ? .5 * Math.exp(-(t - T.bitcoins) * 6) : 0 };
});

// ================= PÁGINA 5 · noviembre 2021, los millones, pasa el código y la cadena sigue =================
const pintaCalendario = (c, w, hh) => { c.fillStyle = '#efe9da'; c.fillRect(0, 0, w, hh); c.fillStyle = '#b8231a'; c.fillRect(0, 0, w, 210);
  c.fillStyle = '#fff'; c.font = '400 130px Anton'; c.textAlign = 'center'; c.textBaseline = 'alphabetic'; c.fillText('NOVIEMBRE', w / 2, 165);
  c.fillStyle = '#111'; c.font = '400 330px Anton'; c.fillText('2021', w / 2, 560);
  c.strokeStyle = 'rgba(20,20,20,.35)'; c.lineWidth = 3; for (let j = 0; j < 4; j++) for (let i = 0; i < 7; i++) c.strokeRect(50 + i * (w - 100) / 7, 640 + j * 120, (w - 100) / 7, 120) };
plano('m1', T.m1, T.m2, ORO_OPC, (g) => {
  piso(g, '#2a2218');
  luces(g, { clave: ['#ffcf8a', 2.6, [3, 6, 6]], contra: ['#4f8dff', 2.2, [-5, 4, -6]], amb: ['#3a2a14', '#050505', .4], sombra: 0 });
  const mg = grupo(0, 0, -4); g.add(mg); montana(mg, 1200, 3.4, 2.4, 6);
  const cal = papel(1.1, 1.43, 1100, { acostada: false }); g.add(cal);
  const ani = [-.35, 0, .35].map(x => { const a = malla(new THREE.TorusGeometry(.05, .012, 8, 20), mat('#bfc3c8', { metal: 1, rug: .3 })); a.rotation.y = PI / 2; g.add(a); a.userData.x = x; return a });
  return (t, d, u) => { cal.pinta('c', pintaCalendario);
    const e = k(t, T.m1, T.noviembre - T.m1 + .05); const y = mix(4.2, 1.55, ei(e)) + (e >= 1 ? .05 * Math.exp(-(t - T.noviembre) * 9) * Math.sin((t - T.noviembre) * 40) : 0);
    cal.position.set(0, y, 0); cal.rotation.set(-.08, 0, mix(.3, 0, e)); ani.forEach(a => a.position.set(a.userData.x, y + .72, .01));
    camara([mix(.3, -.15, u), mix(1.7, 1.6, u), mix(4.8, 4.2, eio(u))], [0, 2.0, 0], 40, mix(-.04, .03, u));
    P.foco = mix(4.8, 4.2, eio(u)); P.ap = .3; P.sacude = t > T.noviembre && t < T.noviembre + .5 ? .6 * Math.exp(-(t - T.noviembre) * 7) : 0 };
});
// eso habría valido unos 73 000 millones de dólares: torres de fajos de billetes
const txBillete = () => una('txBil', () => lienzo(512, 220, (c, w, hh) => { c.fillStyle = '#9db98a'; c.fillRect(0, 0, w, hh); c.strokeStyle = '#2f4a2a'; c.lineWidth = 8; c.strokeRect(12, 12, w - 24, hh - 24);
  c.lineWidth = 3; c.strokeRect(26, 26, w - 52, hh - 52); c.fillStyle = '#c9dbb8'; c.beginPath(); c.ellipse(w / 2, hh / 2, 70, 80, 0, 0, 7); c.fill(); c.stroke();
  c.fillStyle = '#2f4a2a'; c.font = '400 120px Anton'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('$', w / 2, hh / 2 + 4); c.font = '400 56px Anton'; c.fillText('$', 60, 62); c.fillText('$', w - 60, hh - 58);
  c.fillStyle = 'rgba(47,74,42,.35)'; for (let i = 0; i < 6; i++) { c.fillRect(110, 50 + i * 22, 90, 6); c.fillRect(w - 200, 50 + i * 22, 90, 6) } }));
const txCanto = () => una('txCan', () => lienzo(64, 256, (c, w, hh) => { for (let y = 0; y < hh; y += 3) { c.fillStyle = y % 6 ? '#a9c99a' : '#567d48'; c.fillRect(0, y, w, 3) } c.fillStyle = '#e8e2cc'; c.fillRect(0, hh * .47, w, hh * .06) }, { rep: [1, 4] }));
plano('m2', T.m2, T.k1, ORO_OPC, (g) => {
  piso(g, '#1e1c18');
  luces(g, { clave: ['#fff2dc', 2.2, [5, 9, 6]], contra: ['#4f8dff', 2.2, [-6, 5, -6]], amb: ['#1f2a22', '#050505', .45], sombra: 0 });
  const canto = mat('#fff', { map: txCanto(), rug: .8 }), cara = mat('#fff', { map: txBillete(), rug: .75 });
  const N = 17, n = N * N, im = new THREE.InstancedMesh(new THREE.BoxGeometry(.32, 1, .14), [canto, canto, cara, cara, canto, canto], n); im.frustumCulled = false; g.add(im);
  const D = []; let i = 0; for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) { const x = (a - 8) * .46, z = (b - 8) * .3, r = Math.hypot(x, z * 1.5); D.push([x, z, (.6 + h(i) * 1.4) * (1 + 2.2 * Math.exp(-r * .5)), r]); i++ }
  return (t, d, u) => {
    D.forEach(([x, z, H, r], j) => { const t0 = T.m2 + .2 + r * .22 + h(j + 4) * .2, s = Math.max(.001, eo(k(t, t0, .5)) * H * (t > T.millones ? 1 + .25 * eo(k(t, T.millones, .4)) : 1)); pon(im, j, x, s / 2, z, 0, (h(j) - .5) * .2, 0, 1, s, 1) });
    im.instanceMatrix.needsUpdate = true;
    const q = eio(u);
    camara([mix(1.2, 5.2, q), mix(.6, 6.8, q), mix(5.2, 7.2, q)], [0, mix(1.5, .8, q), 0], mix(44, 40, q), mix(.06, -.04, u));
    P.foco = 0; P.sacude = t > T.millones && t < T.millones + .6 ? .7 * Math.exp(-(t - T.millones) * 6) : 0; P.flash = t > T.millones ? .12 * Math.exp(-(t - T.millones) * 9) : 0 };
});
// antes de irse, le pasó el código a otro programador
const carpeta = () => { const g = new THREE.Group(); g.add(caja(.36, .27, .03, mat('#c8902e', { rug: .6 }), 0, 0, 0, .01), ns(caja(.37, .012, .032, luzm(AMBAR, 2.2), 0, .14, 0)));
  const t = texto('CÓDIGO', { f: 'mono', alto: .065, color: '#1a1206', i: 1, tinta: '#fff' }); t.position.z = .017; g.add(t); return g };
plano('k1', T.k1, T.k2, OSCURO, (g) => {
  piso(g, '#1c1b1a');
  luces(g, { clave: ['#ffcf9a', .6, [3, 6, 5]], contra: ['#4f8dff', 2.6, [-3, 4, -6]], amb: ['#1b2a44', '#050505', .3], sombra: 5, hacia: [0, 1, 0] });
  const sp = new THREE.SpotLight('#ffe0b0', 50, 9, .5, .5, 1.3); sp.position.set(0, 4.2, .3); sp.target.position.set(0, 1, 0); sp.castShadow = true; g.add(sp, sp.target);
  const hz = haz('#ffe0b0', .25, 4.2, 1.6, 0, 4.25, 0); g.add(hz);
  const A = encapuchado({ pie: 1 }); A.position.set(-.72, .9, 0); A.rotation.y = PI / 2; g.add(A);
  const B = persona({ color: '#3a4352' }); B.position.set(.72, .9, 0); B.rotation.y = -PI / 2; g.add(B);
  const CA = carpeta(); g.add(CA);
  return (t, d, u) => {
    const ua = eio(k(t, T.irse - .2, .5)), ub = eio(k(t, T.codigo - .3, .5)), pa = eio(k(t, T.codigo, T.programador - T.codigo)), suelta = eio(k(t, T.programador + .1, .4));
    A.userData.brazos[1].rotation.x = -1.25 * ua * (1 - suelta); B.userData.brazos[0].rotation.x = -1.25 * ub;
    CA.position.set(mix(-.18, .18, pa) + mix(0, .05, suelta), 1.33 + .06 * Math.sin(pa * PI) - .02 * suelta, -.3); CA.rotation.set(0, PI / 2 * 0 + mix(.4, -.4, pa), 0); CA.visible = ua > .5;
    if (suelta > 0) A.position.x = -.72 - suelta * .3;
    orbita([0, 1.25, 0], mix(6.0, 5.2, eio(u)), mix(24, 6, u), mix(6, 9, u), 40, mix(.04, -.02, u), .35);
    P.foco = mix(6.0, 5.2, eio(u)); P.ap = .25 };
});
// y Bitcoin siguió funcionando sin él: la cadena de bloques no para
plano('k2', T.k2, T.x1, OSCURO, (g) => {
  piso(g, '#141312');
  luces(g, { clave: ['#ffcf9a', 1.4, [3, 6, 5]], contra: ['#4f8dff', 2.6, [-3, 4, -6]], amb: ['#1b2a44', '#050505', .35], sombra: 0 });
  const NB = 18, PASO = .78, BL = [], LK = [];
  for (let i = 0; i < NB; i++) { const b = bloque(.48); g.add(b); BL.push(b); const l = ns(cil(.03, .03, PASO - .48, luzm(AMBAR, 2.4), 0, 0, 0, 10)); l.rotation.z = PI / 2; g.add(l); LK.push(l) }
  const lz = foco(g, AMBAR, 4, 0, 1.6, 1, 5, 2);
  const N0 = 10, ti = j => T.k2 + .25 + (j - N0) * .42;   // los primeros N0 ya estaban
  return (t, d, u) => {
    let cab = 0; BL.forEach((b, j) => { const e = j < N0 ? 1 : k(t, ti(j), .3); b.visible = e > 0; if (e > 0) cab = j;
      b.position.set(j * PASO - (N0 - 1) * PASO, .5 + (1 - eb(e)) * 1.4, 0); b.rotation.set(0, (1 - e) * 1.5, 0);
      const l = LK[j]; l.visible = j > 0 && e >= 1; l.position.set(b.position.x - PASO / 2, .5, 0) });
    const hx = (cab - N0 + 1) * PASO; lz.position.set(hx, 1.6, 1);
    const cx = mix(-1.2, hx, .5) + .3;
    camara([cx + 2.4, mix(1.7, 1.9, u), 3.6], [cx - 1.0, .75, -.3], 40, mix(.05, -.03, u));
    P.foco = 4.2; P.ap = .2 };
});

// ================= PÁGINA 6 · la lección, la silla vacía y el bucle =================
plano('x1', T.x1, T.x2, NOCHE, (g) => {
  const S = escena(g, { figura: false });
  const tk = new THREE.InstancedMesh(new THREE.BoxGeometry(.034, .018, .034), mat('#34363c', { rug: .55 }), 75); tk.frustumCulled = false; g.add(tk);
  S.E.tec.material = S.E.tec.material.map((m, i) => i === 2 ? mat('#121316') : m);
  return (t, d, u) => { S.E.pan.pinta('c' + Math.floor(t * 6), (c, w, hh) => pintaCodigo(c, w, hh, t * 1.2));
    const f = Math.floor(t * 14);
    for (let j = 0; j < 5; j++) for (let i = 0; i < 15; i++) { const n = j * 15 + i, pr = h(n * 3.1 + f) < .09 ? -.008 : 0; pon(tk, n, -.27 + i * .0385, .844 + pr, .13 + j * .036) }
    tk.instanceMatrix.needsUpdate = true;
    camara([mix(-.38, -.18, u), mix(1.02, .98, u), mix(.62, .5, u)], [mix(-.05, .08, u), .87, .12], 40, mix(-.12, -.05, u));
    P.foco = mix(.62, .48, u); P.ap = .45 };
});
const DOC = ['CÓMO FUNCIONA', 'CÓMO SE ARRANCA', 'QUÉ HACER SI FALLA', 'POR QUÉ LO HICE ASÍ', 'SI YO NO ESTOY:', 'LEE ESTO.'];
const pintaDoc = (c, w, hh, p) => { c.fillStyle = '#ece5d2'; c.fillRect(0, 0, w, hh); c.strokeStyle = 'rgba(70,110,160,.35)'; c.lineWidth = 2; for (let y = 120; y < hh; y += 52) { c.beginPath(); c.moveTo(20, y); c.lineTo(w - 20, y); c.stroke() }
  c.fillStyle = '#1a1a1a'; c.font = '400 54px Anton'; c.textBaseline = 'alphabetic'; c.fillText('DOCUMENTACIÓN', 40, 92);
  c.font = MONO(25); DOC.forEach((s, i) => { const q = cl(p * DOC.length - i); if (q <= 0) return; c.fillStyle = i >= 4 ? '#b8231a' : '#1d2b55'; c.fillText(s.slice(0, Math.ceil(q * s.length)), 40, 162 + i * 104);
    if (i < 4 && q >= 1) { c.fillStyle = 'rgba(29,43,85,.4)'; c.fillRect(40, 188 + i * 104, w * .6, 8) } }) };
plano('x2', T.x2, T.z1, NOCHE, (g) => {
  mesa(g); luces(g, { clave: ['#ffcf9a', 2.2, [2, 5, 3]], contra: ['#4f8dff', 1.6, [-3, 3, -4]], amb: ['#1b2a44', '#050505', .35], sombra: 2 });
  const CU = cuaderno(); g.add(CU); const pl = pluma(); g.add(pl);
  return (t, d, u) => { const p = cl((t - T.dejalo - .1) / (T.estar - T.dejalo - .1));
    CU.userData.de.pinta('d' + Math.round(p * 120), (c, w, hh) => pintaDoc(c, w, hh, p)); CU.userData.iz.pinta('i', (c, w, hh) => pintaCuentas(c, w, hh, { titulo: 'NOTAS', n: 5 }));
    const li = Math.min(DOC.length - 1, Math.floor(p * DOC.length)), lq = cl(p * DOC.length - li), s = DOC[li];
    const px = 40 + lq * s.length * 15, py = 162 + li * 104;
    pl.position.set(.245 + (px / 514 - .5) * .47, .04, (py / 700 - .5) * .64);
    const q = eio(u);
    camara([mix(.3, .22, q), mix(.98, .9, q), mix(.6, .66, q)], [.24, .02, mix(-.1, -.02, q)], 40, mix(-.06, .04, u));
    P.foco = mix(1.05, 1.0, q); P.ap = .3 };
});
plano('z1', T.z1, T.z2, NOCHE, (g) => {
  const S = escena(g, { figura: false });
  return (t, d, u) => { S.E.pan.pinta('c' + Math.floor(t * 6), (c, w, hh) => pintaCodigo(c, w, hh, t * 1.2, { cadena: 3 + Math.floor((t - T.z1) * 2) }));
    camara([mix(1.45, 1.25, u), mix(1.5, 1.55, u), mix(2.5, 2.2, eio(u))], [-.1, .92, .3], 40, .04);
    P.foco = mix(2.0, 1.8, u); P.ap = .25 };
});
plano('z2', T.z2, T.zg, NOCHE, (g) => {
  const S = escena(g, { figura: false });
  return (t, d, u) => { S.E.pan.pinta('c' + Math.floor(t * 8), (c, w, hh) => pintaCodigo(c, w, hh, t * 1.6, { cadena: 6 + Math.floor((t - T.z2) * 2.5) }));
    const q = eio(u);
    camara([mix(.12, -.02, q), mix(1.32, 1.26, q), mix(1.9, 1.45, q)], [0, 1.22, 0], 40, mix(-.03, .02, u));
    P.foco = mix(1.9, 1.45, q); P.ap = .25; P.sacude = t > T.no_final && t < T.no_final + .4 ? .4 * Math.exp(-(t - T.no_final) * 6) : 0 };
});
plano('zg', T.zg, T.FIN, NOCHE, (g) => { const G = GANCHO(g); return (t) => G(t - T.FIN) });
