// Mundo 3D de Archivo #11 · Apolo 11, alarmas 1202 (1969) en estilo «Cine» (cine.js). Lo incrusta archivo11-apolo-cine.py.
// Cuerpo de una función async (K, THREE, T): T = tiempos de la voz (segundos del video final). Cada K.plano es un plano
// de cine con corte seco; los decorados de arriba (suelo lunar, Eagle, DSKY, bandejas, cocina, control de misión, sala de
// cine…) se reutilizan entre planos. El gancho (DSKY con 1202 sobre la luna) también cierra el bucle: misma función, misma cámara.
const { plano, camara, orbita, P, k, cl, eo, ei, eio, eb, mix, kf, h, azar, ruido, hdr, mat, luzm, malla, caja, cil, bola, torno, grupo, lienzo, texto, pantalla,
  luces, foco, haz, emisor, pluma, led, tobera } = K;
const PI = Math.PI;
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
// cielo lunar: negro con estrellas, sin niebla (no hay aire)
const ESPACIO = { cielo: ['#000000', '#020307', '#000000'], estrellas: 1, entorno: .55, bloom: [.45, .5, 1] };
const DENTRO = { cielo: ['#020308', '#05080e', '#010204'], niebla: ['#03060b', .03], bloom: [.5, .5, 1], entorno: .9 };
const de = (o, x, y, z) => { o.position.set(x, y, z); return o };
const gira = (o, x, y, z) => { o.rotation.set(x, y, z); return o };
const ns = o => { o.userData.ns = 1; return o };
// barra entre dos puntos (puntales de las patas, antenas)
const barra3 = (a, b, r, m) => { const A = V3(...a), B = V3(...b), me = cil(r, r, A.distanceTo(B), m, 0, 0, 0, 10); me.position.copy(A).add(B).multiplyScalar(.5); me.quaternion.setFromUnitVectors(V3(0, 1, 0), B.clone().sub(A).normalize()); return me };
const parpadeo = (q, per = .5, on = .3) => (((q % per) + per) % per) < on;

// ---------- texturas compartidas (se crean una vez por página) ----------
const memo = {};
const una = (k_, f) => memo[k_] || (memo[k_] = f());
const foil = () => una('foil', () => lienzo(512, 512, (c, w, hh) => {
  c.fillStyle = '#e0aa45'; c.fillRect(0, 0, w, hh); const r = azar(5);
  for (let i = 0; i < 900; i++) { const x = r() * w, y = r() * hh, s = 8 + r() * 46; c.fillStyle = r() < .5 ? `rgba(255,236,170,${.08 + r() * .3})` : `rgba(90,52,8,${.08 + r() * .3})`;
    c.beginPath(); c.moveTo(x, y); for (let j = 0; j < 4; j++) c.lineTo(x + (r() - .5) * s, y + (r() - .5) * s); c.fill() }
}, { rep: [2, 1] }));
const regolito = () => una('reg', () => lienzo(512, 512, (c, w, hh) => {
  c.fillStyle = '#808080'; c.fillRect(0, 0, w, hh); const r = azar(11);
  for (let i = 0; i < 9000; i++) { const v = 90 + r() * 90 | 0; c.fillStyle = `rgb(${v},${v},${v - 4})`; c.fillRect(r() * w, r() * hh, 1 + r() * 3, 1 + r() * 3) }
  for (let i = 0; i < 60; i++) { c.strokeStyle = `rgba(40,40,40,${.15 + r() * .2})`; c.lineWidth = 2; c.beginPath(); c.arc(r() * w, r() * hh, 3 + r() * 14, 0, 7); c.stroke() }
}, { rep: [40, 40] }));

// ---------- suelo lunar (campo de alturas con cráteres; alt(x, z) sirve para apoyar cosas) ----------
const CR = (() => { const r = azar(7), a = []; for (let i = 0; i < 90; i++) { const x = (r() - .5) * 220, z = (r() - .5) * 220; if (Math.hypot(x, z) > 12) a.push([x, z, 1.4 + Math.pow(r(), 3) * 16]) } a.push([-16, -22, 9], [14, -40, 13], [-30, 6, 6], [9, 14, 3.2], [-7, 18, 2.4]); return a })();
const alt = (x, z) => {
  let y = .5 * Math.sin(x * .05 + 1.3) * Math.sin(z * .04) + .14 * Math.sin(x * .31 + z * .23) + .05 * Math.sin(x * 1.3 - z * 1.7);
  for (const [cx, cz, r] of CR) { const d = Math.hypot(x - cx, z - cz) / r; if (d < 1) y += r * (.07 * Math.pow(d, 6) - .2 * (1 - d * d)); else if (d < 2.2) y += r * .07 * Math.exp(-(d - 1) * (d - 1) * 9) }
  return y;
};
const suelo = (g, o = {}) => {
  const geo = una('suelo', () => { const G = new THREE.PlaneGeometry(260, 260, 340, 340); G.rotateX(-PI / 2); const p = G.attributes.position;
    for (let i = 0; i < p.count; i++) p.setY(i, alt(p.getX(i), p.getZ(i))); G.computeVertexNormals(); return G });
  const m = mat('#9a9893', { rug: .97, metal: 0, map: regolito() }); m.bumpMap = regolito(); m.bumpScale = 1.2;
  const gg = new THREE.Group(); g.add(gg); const s = malla(geo, m); gg.add(s);
  // piedras
  const rr = azar(o.semilla || 19), N = 260, im = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 0), mat('#8d8b86', { rug: .95 }), N), M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler();
  for (let i = 0; i < N; i++) { const x = (rr() - .5) * 90, z = (rr() - .5) * 90, s_ = .05 + Math.pow(rr(), 3) * .7; if (Math.hypot(x, z) < 5.5) { im.setMatrixAt(i, M4.makeScale(0, 0, 0)); continue }
    M4.compose(V3(x, alt(x, z) + s_ * .3, z), Q.setFromEuler(E.set(rr() * 3, rr() * 3, rr() * 3)), V3(s_, s_ * (.5 + rr() * .5), s_ * (.7 + rr() * .5))); im.setMatrixAt(i, M4) }
  gg.add(im);
  return gg;
};
// sol rasante (sombras largas y negras, como en las fotos del Apolo) + rebote frío casi nulo
const solLunar = (g, o = {}) => luces(g, { clave: ['#fff1dc', o.i ?? 3.6, o.sol || [34, 9, -14]], contra: ['#6d8fff', o.c ?? .5, [-20, 8, 18]], amb: ['#1a2233', '#0c0c0c', o.amb ?? .16], sombra: o.R ?? 30, hacia: o.hacia || [0, 0, 0] });
const tierra = (g, x, y, z, r = 5) => {
  const tx = lienzo(1024, 512, (c, w, hh) => { c.fillStyle = '#1f4f9e'; c.fillRect(0, 0, w, hh); const q = azar(23);
    c.fillStyle = '#3d6b3a'; for (let i = 0; i < 26; i++) { c.beginPath(); c.ellipse(q() * w, hh * (.25 + q() * .5), 20 + q() * 90, 10 + q() * 60, q() * 3, 0, 7); c.fill() }
    for (let i = 0; i < 140; i++) { c.strokeStyle = `rgba(255,255,255,${.3 + q() * .6})`; c.lineWidth = 4 + q() * 14; c.beginPath(); const y0 = q() * hh; c.moveTo(q() * w, y0); c.bezierCurveTo(q() * w, y0 + 30, q() * w, y0 - 30, q() * w, y0 + (q() - .5) * 40); c.stroke() } });
  const e = bola(r, mat('#fff', { map: tx, rug: .6, emis: '#3a64b8', ei: .12 }), x, y, z); e.rotation.set(.3, 2.2, .1); ns(e); g.add(e); return e;
};
// la luna entera (gancho, aborto): esfera con cráteres pintados y relieve
const lunaEsfera = (R) => {
  const tx = una('lunaTx', () => lienzo(2048, 1024, (c, w, hh) => { c.fillStyle = '#a4a29c'; c.fillRect(0, 0, w, hh); const q = azar(31);
    for (let i = 0; i < 60; i++) { c.fillStyle = `rgba(60,60,66,${.12 + q() * .22})`; c.beginPath(); c.ellipse(q() * w, hh * (.15 + q() * .7), 40 + q() * 260, 30 + q() * 150, q() * 3, 0, 7); c.fill() }
    for (let i = 0; i < 1400; i++) { const x = q() * w, y = hh * (.12 + q() * .76), r = 1.5 + Math.pow(q(), 4) * 60, sx = 1 / Math.max(.25, Math.cos((y / hh - .5) * PI));
      const gr = c.createRadialGradient(x + r * .2, y + r * .2, r * .1, x, y, r); gr.addColorStop(0, 'rgba(150,148,142,.22)'); gr.addColorStop(.6, 'rgba(60,60,64,.3)'); gr.addColorStop(.85, 'rgba(70,70,74,.18)'); gr.addColorStop(1, 'rgba(70,70,74,0)');
      c.fillStyle = gr; c.save(); c.translate(x, y); c.scale(sx, 1); c.translate(-x, -y); c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.restore() } }));
  const m = mat('#fff', { map: tx, rug: .95 }); m.bumpMap = tx; m.bumpScale = 3;
  const s = malla(new THREE.SphereGeometry(R, 96, 64), m); s.receiveShadow = false; ns(s); return s;
};

// ---------- el módulo lunar «Eagle» (origen al ras de las patas; 1 u ≈ 1 m) ----------
const eagle = (o = {}) => {
  const g = new THREE.Group();
  const oro = mat('#fff', { map: foil(), metal: .95, rug: .22, capa: .4 }), negro = mat('#17181b', { metal: .5, rug: .55 }), plata = mat('#c9ccd1', { metal: .9, rug: .25 });
  const gris = mat('#c4c7cc', { metal: .35, rug: .45 }), osc = mat('#3a3d43', { metal: .6, rug: .45 });
  // etapa de descenso: octágono dorado
  const des = grupo(0, 0, 0); g.add(des);
  const oc = cil(2.1, 2.1, 1.6, oro, 0, 1.95, 0, 8); oc.rotation.y = PI / 8; des.add(oc, de(gira(cil(2.12, 2.12, .08, negro, 0, 2.78, 0, 8), 0, PI / 8, 0), 0, 2.78, 0));
  const tb = tobera(.72, .8, osc); tb.position.y = .35; des.add(tb);
  const patas = [];
  for (let i = 0; i < 4; i++) { const a = i * PI / 2, cx = Math.sin(a), cz = Math.cos(a), R = 4.0;
    const pie = [cx * R, .1, cz * R];
    des.add(barra3([cx * 1.95, 2.55, cz * 1.95], [cx * (R - .05), .32, cz * (R - .05)], .085, oro));
    for (const s of [-1, 1]) des.add(barra3([cx * 1.95 + cz * s * 1.1, 1.3, cz * 1.95 - cx * s * 1.1], [cx * 3.3, .95, cz * 3.3], .045, plata));
    const fp = cil(.46, .36, .2, plata, ...pie, 24); des.add(fp);
    const sonda = grupo(cx * (R + .3), .05, cz * (R + .3)); sonda.add(cil(.018, .018, 1.7, plata, 0, -.85, 0, 6)); if (i !== 0) des.add(sonda); patas.push({ fp, sonda });
  }
  // escalera en la pata delantera (+z) y porche
  for (let j = 0; j < 9; j++) des.add(caja(.5, .04, .05, plata, 0, .55 + j * .24, 2.05 + (1 - (.55 + j * .24) / 2.6) * 1.75 + .1));
  // etapa de ascenso (se separa en el aborto)
  const asc = grupo(0, 2.82, 0); g.add(asc);
  asc.add(caja(2.7, 1.9, 2.1, gris, 0, 1.05, .25, .06), caja(2.4, 1.5, 1.0, negro, 0, 1.1, -1.25, .05), caja(.05, 1.3, 1.5, negro, 1.37, 1.0, .2), caja(.05, 1.3, 1.5, negro, -1.37, 1.0, .2));
  const fr = caja(2.5, .7, .9, gris, 0, 1.92, .85, .05); fr.rotation.x = .55; asc.add(fr, caja(.8, .8, .04, mat('#8d9096', { metal: .4, rug: .5 }), 0, .55, 1.31, .03), caja(1.0, .05, .5, plata, 0, .12, 1.55));
  for (const s of [-1, 1]) { const v = malla(new THREE.ShapeGeometry(new THREE.Shape([new THREE.Vector2(0, 0), new THREE.Vector2(s * .62, 0), new THREE.Vector2(0, .5)])), mat('#05070a', { metal: .9, rug: .05, side: THREE.DoubleSide })); v.position.set(s * .14, 1.22, 1.32); asc.add(v) }
  asc.add(cil(.42, .42, .45, gris, 0, 2.2, .1, 24), cil(.48, .48, .06, osc, 0, 2.45, .1, 24));
  // radar de encuentro y antena orientable
  asc.add(barra3([.6, 1.95, 1.0], [.7, 2.5, 1.2], .03, plata)); const dish = malla(new THREE.SphereGeometry(.32, 20, 10, 0, PI * 2, 0, .9), plata); dish.position.set(.7, 2.55, 1.25); dish.rotation.x = 1.2; asc.add(dish);
  asc.add(barra3([-1.2, 1.9, -.6], [-1.8, 2.6, -.8], .03, plata)); const d2 = malla(new THREE.SphereGeometry(.42, 20, 10, 0, PI * 2, 0, .8), plata); d2.position.set(-1.85, 2.65, -.82); d2.rotation.set(.4, 0, .9); asc.add(d2);
  // cuatro racimos de propulsores RCS
  for (const [x, z] of [[1.55, 1.2], [-1.55, 1.2], [1.55, -.9], [-1.55, -.9]]) { const q = grupo(x, 1.6, z); q.add(caja(.28, .28, .28, osc)); for (const [a, b] of [[0, .22], [0, -.22], [.22 * Math.sign(x), 0]]) q.add(de(gira(cil(.04, .09, .16, plata, 0, 0, 0, 10), b ? PI / 2 * Math.sign(b) : 0, 0, a ? -PI / 2 * Math.sign(a) : 0), a * 1.2, b ? 0 : 0, b * 1.2)); asc.add(q) }
  const ta = tobera(.32, .3, osc); ta.position.y = -.02; asc.add(ta);
  // escapes: descenso (casi invisible: azulado) y ascenso
  const pd = pluma(.55, 3.2, [.55, .65, 1.2], [.2, .25, .55]); pd.position.y = .35; des.add(pd);
  const pa = pluma(.24, 2.2, [2.4, 2.1, 1.6], [1.6, .7, .2]); pa.position.y = -.05; asc.add(pa); pa.u(0, 0);
  g.userData = { des, asc, pd, pa, patas };
  return g;
};

// ---------- DSKY: la computadora de guía (teclado y pantalla verde) ----------
const ROJO = '#ff3b2f', VERDE = '#3dff9a', AMBAR = '#ffb21e';
const dsky = () => {
  const g = new THREE.Group();
  const cuerpo = mat('#6a7078', { metal: .55, rug: .42 }), marco = mat('#24272c', { metal: .5, rug: .5 }), tecla = mat('#d9d6cc', { rug: .55, metal: .05 });
  g.add(caja(2.3, 2.75, .4, cuerpo, 0, -.05, -.2, .07), caja(1.0, 1.15, .06, marco, -.56, .66, .02, .03), caja(1.0, 1.15, .06, marco, .56, .66, .02, .03));
  for (const [x, y] of [[-1.03, 1.2], [1.03, 1.2], [-1.03, -1.32], [1.03, -1.32]]) g.add(cil(.05, .05, .06, mat('#c7c9cc', { metal: 1, rug: .2 }), x, y, .02, 12).rotateX(PI / 2));
  const st = pantalla(.9, 1.05, 420, 1.5); st.m.position.set(-.56, .66, .056); g.add(st.m);
  const di = pantalla(.9, 1.05, 420, 1.8); di.m.position.set(.56, .66, .056); g.add(di.m);
  const keys = [['VERB', -.9, -.37], ['NOUN', -.9, -.67], ['ENTR', .9, -.37], ['RSET', .9, -.67]];
  [['+', '7', '8', '9', 'CLR'], ['−', '4', '5', '6', 'PRO'], ['0', '1', '2', '3', 'KEY REL']].forEach((f, j) => f.forEach((s, i) => keys.push([s, -.6 + i * .3, -.22 - j * .3])));
  const K_ = {};
  for (const [s, x, y] of keys) { const b = caja(.26, .24, .09, tecla, x, y, .045, .025); g.add(b); const t = texto(s, { f: 'mono', alto: s.length > 3 ? .055 : s.length > 1 ? .07 : .11, color: '#20242a', i: 1, tinta: '#fff' }); t.position.set(x, y, .092); g.add(t); K_[s] = b }
  const LAMP = [['UPLINK ACTY', 'TEMP'], ['NO ATT', 'GIMBAL LOCK'], ['STBY', 'PROG'], ['KEY REL', 'RESTART'], ['OPR ERR', 'TRACKER'], ['', 'ALT'], ['', 'VEL']];
  // u(t, s): s = {cod: '1202', on: parpadeo, prog: '63', verb, noun, regs: [...], restart, ok}
  const u = (t, s = {}) => {
    const clave = JSON.stringify(s);
    st.pinta(clave, (c, w, hh) => { c.fillStyle = '#16181b'; c.fillRect(0, 0, w, hh); const cw = w / 2 - 18, ch_ = hh / 7 - 12;
      LAMP.forEach((f, j) => f.forEach((n, i) => { if (!n) return; const x = 12 + i * (cw + 12), y = 8 + j * (ch_ + 12);
        const lit = (n === 'PROG' && s.on) || (n === 'RESTART' && s.restart) || (n === 'UPLINK ACTY' && s.ok);
        c.fillStyle = lit ? (n === 'PROG' ? '#ffb21e' : '#f4efe6') : '#2b2d31'; c.fillRect(x, y, cw, ch_);
        c.fillStyle = lit ? '#1a1206' : '#6a6d73'; c.font = `800 ${n.length > 9 ? 22 : 27}px "JetBrains Mono"`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(n, x + cw / 2, y + ch_ / 2 + 1) })) });
    di.pinta(clave, (c, w, hh) => { c.fillStyle = '#060a07'; c.fillRect(0, 0, w, hh); c.textBaseline = 'middle';
      const lab = (txt, x, y, ww, on = true) => { c.fillStyle = on ? '#3dff9a' : '#0e2a17'; c.fillRect(x, y, ww, 34); c.fillStyle = '#04140a'; c.font = '800 24px "JetBrains Mono"'; c.textAlign = 'center'; c.fillText(txt, x + ww / 2, y + 18) };
      lab('COMP', 14, 14, 120, !!s.acty); lab('ACTY', 14, 50, 120, !!s.acty); lab('PROG', 200, 14, 140);
      const al = !!s.cod;
      c.textAlign = 'right'; c.font = '800 92px "JetBrains Mono"';
      if (al) { if (s.on) { c.fillStyle = '#ff3b2f'; c.shadowColor = '#ff3b2f'; c.shadowBlur = 18; c.font = '800 112px "JetBrains Mono"'; c.fillText(s.cod, w - 12, 128); c.shadowBlur = 0 } }
      else { c.fillStyle = '#7dff8a'; c.fillText(s.prog || '63', w - 14, 104) }
      lab('VERB', 14, 170, 150); lab('NOUN', 196, 170, 150);
      c.fillStyle = '#7dff8a'; c.font = '800 70px "JetBrains Mono"'; c.textAlign = 'center'; c.fillText(s.verb || '06', 89, 248); c.fillText(s.noun || '63', 271, 248);
      (s.regs || ['+00327', '−00154', '+02915']).forEach((r, j) => { c.fillStyle = '#163a20'; c.fillRect(14, 292 + j * 42, w - 28, 3); c.fillStyle = '#7dff8a'; c.font = '800 34px "JetBrains Mono"'; c.textAlign = 'right'; c.fillText(r, w - 18, 314 + j * 42 + 8) });
    });
  };
  g.u = u; g.K = K_;
  return g;
};

// ---------- bandejas: las 7 tareas que la computadora puede llevar a la vez ----------
const TAREAS = ['GUIADO', 'MOTOR', 'ALTITUD', 'PANTALLA', 'RADAR', 'TELEMETRÍA', 'CÁLCULOS'];
const PASO = .66;
const bandeja = (n, nombre, o = {}) => {
  const g = new THREE.Group(), met = mat('#2a2e35', { metal: .85, rug: .35 }), fr = mat(o.frente || '#c9ccd1', { metal: .6, rug: .38 });
  g.add(caja(2.9, .44, 1.9, met, 0, 0, -.95, .03), caja(3.0, .54, .1, fr, 0, 0, .02, .03));
  const nu = texto(String(n), { alto: .36, color: '#1b1e23', i: 1, tinta: '#fff' }); nu.position.set(-1.25, 0, .08);
  const tx = texto(nombre, { f: 'mono', alto: .2, color: '#1b1e23', i: 1, tinta: '#fff', ancla: 'i' }); tx.position.set(-1.0, 0, .08);
  const tira = ns(caja(.62, .12, .03, luzm('#1a1d22', 1), 1.05, 0, .08)); const asa = caja(.5, .06, .1, mat('#8a8f97', { metal: 1, rug: .2 }), 1.05, -.17, .1);
  const carga = ns(caja(2.3, .2, 1.5, luzm('#1a1d22', 1), 0, .05, -.95));
  g.add(nu, tx, tira, asa, carga);
  g.enc = (c, i = 3) => { tira.material.color.copy(c ? hdr(c, i) : hdr('#1a1d22', 1)); carga.material.color.copy(c ? hdr(c, i * .45) : hdr('#111316', 1)) };
  g.tx = tx; g.nu = nu;
  return g;
};
const rack = (g, o = {}) => {
  const met = mat('#1b1e23', { metal: .85, rug: .38 }), alto = 7 * PASO + .5;
  g.add(caja(.16, alto, 2.2, met, -1.62, alto / 2 - .3, -.95), caja(.16, alto, 2.2, met, 1.62, alto / 2 - .3, -.95), caja(3.4, .14, 2.2, met, 0, alto - .23, -.95), caja(3.4, .2, 2.2, met, 0, -.4, -.95), caja(3.4, alto, .1, met, 0, alto / 2 - .3, -2.05));
  const placa = texto(o.titulo || 'COMPUTADORA DE GUÍA · 7 TAREAS', { f: 'mono', alto: .17, color: '#9fb4cc', i: 1.2 }); placa.position.set(0, alto - .02, .02); g.add(placa);
  const tr = TAREAS.map((n, i) => { const b = bandeja(i + 1, (o.nombres || TAREAS)[i]); b.position.set(0, (6 - i) * PASO, 0); g.add(b); return b });
  // luces y piso brillante
  const pi = malla(new THREE.PlaneGeometry(80, 80), mat('#0b0d11', { rug: .3, metal: .6 })); pi.rotation.x = -PI / 2; pi.position.y = -.5; g.add(pi);
  return { tr, alto, placa };
};

// ---------- el gancho (y el bucle): el DSKY con «1202» rojo sobre la luna que se acerca ----------
const GANCHO = (g) => {
  luces(g, { clave: ['#ffe6c8', 2.6, [6, 4, 7]], contra: ['#4f8dff', 2.6, [-6, 3, -5]], amb: ['#1b2a44', '#050505', .35], sombra: 0 });
  const D = dsky(); g.add(D);
  const L = lunaEsfera(40); g.add(L);
  const sol = new THREE.DirectionalLight('#fff1dc', 3.2); sol.position.set(60, 20, 10); sol.target = L; g.add(sol);
  // q: segundos «del gancho» (0 = cuadro 0; negativo = antes, para el bucle del final)
  return q => { D.u(q, { cod: '1202', on: parpadeo(q + .1, .5, .35), acty: 1, verb: '05', noun: '09', regs: ['+01202', '', ''] });
    L.position.set(-6, -50 + q * 1.4, -86 + q * 9); L.rotation.y = .4 + q * .02;
    D.rotation.set(-.08, -.32 + q * .03, .05);
    camara([1.9 - q * .25, .25 + q * .05, 7.3 - q * .5], [.05, .45, 0], 40, .05);
    P.foco = 7.2; P.ap = .25; P.sacude = .18; P.ca = .002 };
};
plano('g1', 0, T.e1, ESPACIO, (g) => { const G = GANCHO(g); return (t, d) => G(d) });

// ================= PÁGINA 1 · faltan 3 minutos y las alarmas =================
// el Eagle bajando sobre el suelo gris
plano('e1', T.e1, T.a1, ESPACIO, (g) => {
  suelo(g); solLunar(g, { hacia: [0, 0, 0], R: 34 }); tierra(g, -70, 95, -230, 9);
  const E = eagle(); g.add(E);
  return (t, d, u) => { const y = mix(46, 38, u); E.position.set(-2 + u * 3, y, 4 - u * 4); E.rotation.set(.12, .5 + u * .1, -.05); E.userData.pd.u(t, 1);
    // cámara que lo sigue de cerca por encima, con el suelo muy abajo (picada)
    camara([E.position.x + 8.5 - u * 2, y + 6.5 - u, E.position.z + 11 - u * 1.5], [E.position.x, y + 3.2, E.position.z], 52 - u * 4, .06 - u * .08);
    P.foco = 0; P.sacude = .08 };
});
plano('a1', T.a1, T.a2, DENTRO, (g) => {
  luces(g, { clave: ['#ffd2a0', 2.2, [5, 5, 7]], contra: ['#4f8dff', 2.6, [-6, 3, -5]], amb: ['#1b2a44', '#050505', .4], sombra: 6, hacia: [0, 0, 0] });
  const D = dsky(); g.add(D);
  // panel de la cabina alrededor del DSKY
  const pm = mat('#4b5058', { metal: .5, rug: .5 }); g.add(caja(9, 7, .2, pm, 0, 0, -.45));
  const rr = azar(55); for (let i = 0; i < 26; i++) { const x = (rr() - .5) * 8, y = (rr() - .5) * 6; if (Math.abs(x) < 1.5 && Math.abs(y) < 1.7) continue; g.add(cil(.06, .06, .14, mat('#c8cbd0', { metal: 1, rug: .2 }), x, y, -.3, 10).rotateX(PI / 2)); const l = led(i % 4 ? '#3dff9a' : '#ffb21e', .05, 3); l.position.set(x + .2, y, -.32); g.add(l) }
  const lz = foco(g, '#ff3b2f', 0, 0, .5, 2, 9, 1.5);
  return (t, d, u) => { const al = t >= T.alarmas - .05, on = al && parpadeo(t - T.alarmas, .5, .32);
    D.u(t, al ? { cod: '1202', on, acty: 1, verb: '05', noun: '09', regs: ['+01202', '', ''] } : { acty: Math.floor(t * 7) % 3 !== 0, prog: '63' });
    lz.intensity = on ? 9 : 0;
    // travelling lateral que acaba encima de la pantalla al sonar la alarma
    const q = eio(k(t, T.alarmas - .6, .8));
    camara([mix(-2.4, .9, u), mix(.9, .7, q), mix(5.6, 3.1, q)], [mix(-.2, .5, q), mix(.2, .85, q), 0], mix(40, 34, q), mix(-.06, .03, u));
    P.foco = mix(5.6, 3, q); P.ap = .35; P.sacude = al ? .5 * Math.exp(-(t - T.alarmas) * 4) + .12 : .05; P.tinte = on ? [1.12, .9, .88] : [1, 1, 1] };
});
plano('a2', T.a2, T.s1, DENTRO, (g) => {
  luces(g, { clave: ['#ffd2a0', 1.6, [5, 5, 7]], contra: ['#ff3b2f', 2, [-6, 3, -5]], amb: ['#2a1414', '#050505', .3], sombra: 0 });
  const D = dsky(); g.add(D);
  // una tras otra: los códigos salen disparados hacia la cámara
  const COD = ['1202', '1201', '1202', '1202', '1201'];
  const tx = COD.map((c, i) => { const m = texto(c, { f: 'mono', alto: .32, color: i % 2 ? AMBAR : ROJO, i: 2.6 }); m.renderOrder = 9; g.add(m); return m });
  const lz = foco(g, '#ff3b2f', 0, 0, .5, 2, 9, 1.5);
  return (t, d, u) => { const on = parpadeo(d, .3, .16);
    D.u(t, { cod: COD[Math.min(4, Math.floor(d / .34))], on: true, acty: 1, verb: '05', noun: '09', regs: ['+0' + COD[Math.min(4, Math.floor(d / .34))], '', ''] });
    tx.forEach((m, i) => { const t0 = i * .34, e = d - t0; m.visible = e > 0; const r = (i % 2 ? 1 : -1); m.position.set(.56 + r * e * (1.3 + i * .25), .7 + e * (.9 + (i % 3) * .4), .2 + e * 1.5); m.rotation.z = r * e * .3 });
    lz.intensity = on ? 12 : 3;
    orbita([.3, .5, 0], mix(4.3, 3.4, u), mix(-16, 18, u), mix(4, 10, u), 38, mix(.08, -.08, u), 0);
    P.foco = 3.8; P.ap = .3; P.sacude = .35 + .3 * (1 - (d % .34) / .34); P.tinte = on ? [1.15, .88, .86] : [1, 1, 1] };
});

// ================= PÁGINA 2 · siete tareas y la octava; Aldrin; Apolo 11 =================
plano('s1', T.s1, T.s2, DENTRO, (g) => {
  luces(g, { clave: ['#ffb070', 2.4, [5, 7, 7]], contra: ['#3f8dff', 2.8, [-6, 5, -6]], amb: ['#152238', '#070605', .5], sombra: 9, hacia: [0, 2, 0] });
  const R = rack(g);
  return (t, d, u) => { R.tr.forEach((b, i) => { const ti = T.siete + i * .09; b.enc(t >= ti ? VERDE : null, t >= ti ? 3 + 2 * Math.exp(-(t - ti) * 6) : 1); b.position.z = t >= ti ? .1 * Math.exp(-(t - ti) * 8) : 0 });
    // «a la vez»: todas laten juntas
    if (t > T.vez) R.tr.forEach(b => b.enc(VERDE, 3 + 1.5 * Math.abs(Math.sin((t - T.vez) * 8))));
    orbita([0, 2.9, -.6], mix(10.5, 8.6, eio(u)), mix(-30, -8, u), mix(4, 12, u), 42, mix(.05, -.03, u), 0);
    P.foco = mix(10.5, 8.6, eio(u)); P.ap = .25 };
});
plano('s2', T.s2, T.b1, DENTRO, (g) => {
  luces(g, { clave: ['#ffb070', 2.4, [5, 7, 7]], contra: ['#3f8dff', 2.8, [-6, 5, -6]], amb: ['#152238', '#070605', .5], sombra: 9, hacia: [0, 2, 0] });
  const R = rack(g); const B8 = bandeja(8, 'OCTAVA', { frente: '#e8b04a' }); g.add(B8);
  const ch = emisor({ n: 200, tipo: 'chispa', rafaga: 1, esc: .1, vida: 1, vel: [2, 8], dir: [0, 1, 1], abre: 1.3, grav: [0, -9, 0], tam: [.07, .025], col: [[14, 6, 2], 0, [5, .8, .1]], estira: 1.3, semilla: 17 }); ch.position.set(0, R.alto - .2, .2); g.add(ch);
  const TI = T.octava + .05;
  return (t, d, u) => {
    // la octava baja (no hay hueco), choca contra el techo del rack y rebota
    let y = mix(R.alto + 6, R.alto + .3, ei(k(t, T.pedir - .2, TI - T.pedir + .2)));
    if (t > TI) { const e = t - TI; y = R.alto + .3 + Math.abs(Math.sin(e * 9)) * .6 * Math.exp(-e * 3.5) }
    B8.position.set(0, y, 0); B8.rotation.z = t > TI ? .08 * Math.sin((t - TI) * 13) * Math.exp(-(t - TI) * 2) : 0; B8.enc(t > TI ? ROJO : AMBAR, t > TI ? 3 + 2 * Math.sin(t * 20) : 3);
    R.tr.forEach((b, i) => b.enc(t > TI + i * .03 ? ROJO : VERDE, t > TI ? 2.6 + Math.sin(t * 18 + i) : 3));
    ch.u(t, TI); ch.visible = t >= TI;
    const q = eio(k(t, T.s2, 1.2));
    orbita([0, mix(3.2, 4.4, q), -.6], mix(12, 10.5, q), mix(18, -6, u), mix(20, 10, q), 42, mix(-.04, .04, u), 0);
    P.foco = mix(12, 10.5, q); P.ap = .25; P.sacude = t > TI ? 1.1 * Math.exp(-(t - TI) * 3) : 0; P.flash = t > TI ? .2 * Math.exp(-(t - TI) * 10) : 0 };
});
// casco de Buzz Aldrin: visor dorado con la luna reflejada
plano('b1', T.b1, T.b2, { cielo: ['#000000', '#03050a', '#000000'], estrellas: .6, entorno: 1, bloom: [.45, .5, .95] }, (g) => {
  luces(g, { clave: ['#fff1dc', 3.2, [6, 3, 5]], contra: ['#5aa0ff', 2.4, [-6, 4, -6]], amb: ['#1a2233', '#080808', .3], sombra: 0 });
  const blanco = mat('#eceae4', { rug: .35, metal: .05, capa: .6 }), tela = mat('#bdb9b0', { rug: .92 });
  const cas = grupo(0, 0, 0); g.add(cas);
  cas.add(de(malla(new THREE.SphereGeometry(1, 64, 40), blanco), 0, 0, 0)); cas.children[0].scale.set(1, 1.06, 1.04);
  const refl = lienzo(512, 512, (c, w, hh) => { c.fillStyle = '#000'; c.fillRect(0, 0, w, hh); const gr = c.createLinearGradient(0, hh * .55, 0, hh); gr.addColorStop(0, '#9a968e'); gr.addColorStop(1, '#3a3834'); c.fillStyle = gr; c.beginPath(); c.moveTo(0, hh * .62); c.quadraticCurveTo(w / 2, hh * .5, w, hh * .62); c.lineTo(w, hh); c.lineTo(0, hh); c.fill();
    c.fillStyle = '#c9a046'; c.fillRect(w * .58, hh * .44, 30, 34); c.fillStyle = '#ddd'; c.fillRect(w * .585, hh * .40, 22, 14); for (const s of [-1, 1]) { c.strokeStyle = '#bbb'; c.lineWidth = 4; c.beginPath(); c.moveTo(w * .6 + 15, hh * .5); c.lineTo(w * .6 + 15 + s * 34, hh * .58); c.stroke() }
    c.fillStyle = '#4a7bd0'; c.beginPath(); c.arc(w * .25, hh * .22, 14, 0, 7); c.fill() });
  const visor = malla(new THREE.SphereGeometry(1.05, 64, 40, PI / 2 - 1.0, 2.0, .62, 1.05), mat('#d6a347', { metal: 1, rug: .1, emis: '#fff', ei: .4, emissiveMap: refl, side: THREE.DoubleSide })); cas.add(visor);
  const aro = malla(new THREE.TorusGeometry(.78, .09, 16, 64), mat('#c7c9cc', { metal: 1, rug: .25 })); aro.rotation.x = PI / 2; aro.position.y = -.92; cas.add(aro);
  const torso = caja(3.4, 1.6, 1.8, tela, 0, -1.9, -.1, .6); g.add(torso);
  g.add(caja(1.1, .5, .35, mat('#2a2d33', { metal: .5, rug: .45 }), 0, -1.75, .85, .06)); for (const [x, c] of [[-.75, '#2f5bd0'], [-.45, '#c8202a'], [.45, '#2f5bd0'], [.75, '#c8202a']]) g.add(cil(.11, .11, .14, mat(c, { metal: .6, rug: .3 }), x, -1.5, .82, 18).rotateX(PI / 2));
  const bandera = lienzo(300, 160, (c, w, hh) => { for (let i = 0; i < 13; i++) { c.fillStyle = i % 2 ? '#f4f4f4' : '#b8202a'; c.fillRect(0, i * hh / 13, w, hh / 13) } c.fillStyle = '#2a3a78'; c.fillRect(0, 0, w * .42, hh * 7 / 13) });
  const pb = malla(new THREE.PlaneGeometry(.5, .27), mat('#fff', { map: bandera, rug: .8 })); pb.position.set(-1.25, -1.35, .78); pb.rotation.set(-.3, -.35, 0); g.add(pb);
  return (t, d, u) => { cas.rotation.set(.05 - u * .05, -.25 + u * .35, 0);
    orbita([0, -.75, 0], mix(7.6, 6.4, eio(u)), mix(-30, 12, u), mix(6, 3, u), 38, mix(.04, -.04, u), 0);
    P.foco = mix(7.6, 6.4, eio(u)); P.ap = .35; P.exp = .85 };
});
// el Apolo 11 en 1969: el Eagle de héroe, con «1969» de pie en el horizonte
plano('b2', T.b2, T.f1, ESPACIO, (g) => {
  suelo(g); solLunar(g, { hacia: [0, 0, -10], R: 40 }); tierra(g, -30, 60, -200, 9);
  const E = eagle(); g.add(E);
  const a = texto('1969', { alto: 11, color: AMBAR, i: 1.9 }); a.position.set(-30, 20, -62); a.renderOrder = 9; g.add(a);
  return (t, d, u) => { E.position.set(0, 14 - u * 2, 0); E.rotation.set(.04, -.4 + u * .3, .02); E.userData.pd.u(t, 1);
    const z = t >= T.y1969 ? Math.exp(-(t - T.y1969) * 7) : 0; a.visible = false; a.scale.setScalar(1 + z * .6);
    orbita([0, 15.5 - u * 2, 0], mix(17, 21, eio(u)), mix(40, 14, u), mix(-6, -2, u), 40, mix(.06, -.03, u), mix(-.5, 1.5, u));
    P.foco = mix(17, 21, eio(u)); P.ap = .12; P.sacude = z * .7 };
});

// ================= PÁGINA 3 · abortar =================
plano('f1', T.f1, T.f2, DENTRO, (g) => {
  luces(g, { clave: ['#ffd2a0', 2.4, [4, 5, 7]], contra: ['#4f8dff', 2.6, [-6, 3, -5]], amb: ['#1b2a44', '#050505', .4], sombra: 6, hacia: [0, 0, 0] });
  const pm = mat('#5b6068', { metal: .45, rug: .55 }); g.add(caja(7, 5, .3, pm, 0, 0, -.15));
  const lb = (s, x, y, a = .13) => { const m = texto(s, { f: 'mono', alto: a, color: '#f4efe6', i: 1 }); m.position.set(x, y, .02); g.add(m) };
  lb('ENGINE ARM', -1.9, 1.35); lb('ABORT', -.65, 1.1, .16); lb('ABORT STAGE', .9, 1.1, .16); lb('DES ENG CMD OVRD', -1.9, -1.0, .1); lb('MASTER ARM', 2.2, -1.0, .1);
  for (const [x, y] of [[-2.2, .55], [-1.6, .55], [2.0, .55], [2.5, .55], [-1.9, -1.4], [2.2, -1.4]]) { g.add(cil(.13, .13, .08, mat('#9aa0a8', { metal: 1, rug: .25 }), x, y, .04, 18).rotateX(PI / 2)); const pa = cil(.035, .02, .4, mat('#d8dade', { metal: 1, rug: .2 }), x, y + .14, .2, 10); pa.rotation.x = .5; g.add(pa) }
  const bot = (x, txt) => { const b = grupo(x, .35, 0); const c = caja(.95, .95, .3, mat('#2a2c30', { metal: .6, rug: .4 }), 0, 0, .1, .05), f = caja(.82, .82, .1, luzm('#3a1010', 1), 0, 0, .27, .03); ns(f); const tt = texto(txt, { f: 'mono', alto: txt.length > 6 ? .09 : .14, color: '#fff', i: 1 }); tt.position.set(0, 0, .33); b.add(c, f, tt); g.add(b); b.f = f; return b };
  const A = bot(-.65, 'ABORT'), AS = bot(.9, 'ABORT STAGE');
  // tapa de seguridad (a rayas) del ABORT STAGE, con bisagra arriba
  const rayas = lienzo(256, 256, (c, w, hh) => { c.fillStyle = '#ffb21e'; c.fillRect(0, 0, w, hh); c.fillStyle = '#111'; for (let i = -8; i < 8; i++) { c.beginPath(); c.moveTo(i * 40, 0); c.lineTo(i * 40 + 20, 0); c.lineTo(i * 40 + 20 + hh, hh); c.lineTo(i * 40 + hh, hh); c.fill() } });
  const bis = grupo(.9, .86, .5); const tapa = caja(1.1, 1.05, .08, mat('#fff', { map: rayas, rug: .5 }), 0, -.52, 0, .03); bis.add(tapa); g.add(bis);
  return (t, d, u) => {
    bis.rotation.x = -eb(k(t, T.cancela, .3)) * 1.9;
    const pr = k(t, T.ya - .05, .12), on = t >= T.ya;
    AS.position.z = -.12 * Math.sin(PI * pr); AS.f.material.color.copy(on ? hdr('#ff2414', 1.8) : hdr('#3a1010', 1)); A.f.material.color.copy(hdr('#3a1010', 1));
    const q = eio(k(t, T.cancela - .2, .8));
    camara([mix(-1.6, 1.4, u), mix(.4, .9, q), mix(6.6, 4.8, q)], [mix(-.2, .5, q), .5, 0], mix(42, 38, q), mix(-.05, .03, u));
    P.foco = mix(6.6, 4.8, q); P.ap = .35; P.sacude = on ? .9 * Math.exp(-(t - T.ya) * 5) : 0; P.flash = on ? .2 * Math.exp(-(t - T.ya) * 10) : 0 };
});
// «pues no»: la etapa de ascenso se separa del descenso y sube
plano('f2', T.f2, T.f3, ESPACIO, (g) => {
  suelo(g); solLunar(g, { hacia: [0, 20, 0], R: 30 });
  const E = eagle(); g.add(E); const { asc, des, pa, pd } = E.userData;
  return (t, d, u) => {
    const e = Math.max(0, t - T.cancelar);
    E.position.set(0, 22, 0); E.rotation.set(0, .4, 0); pd.u(t, e > 0 ? 0 : 1);
    asc.position.y = 2.82 + 2.6 * e * e + 1.2 * e; des.position.y = -1.4 * e * e; des.rotation.z = -.05 * e;
    pa.u(t, e > 0 ? 1 : 0);
    camara([7.5 - u * 1.5, 22 + 1.5 + asc.position.y * .55, 9.5 - u * 1.5], [0, 22 + asc.position.y * .7, 0], 44, .05 - u * .06);
    P.foco = 0; P.sacude = t > T.no2 - .05 && t < T.no2 + .6 ? .9 * Math.exp(-(t - T.no2) * 4) : e > 0 ? .3 : .06; P.flash = e > 0 ? .15 * Math.exp(-e * 9) : 0 };
});
// «sin pisar la luna»: la etapa de ascenso se va y la luna entera se queda abajo, cada vez más chica
plano('f3', T.f3, T.h1, ESPACIO, (g) => {
  luces(g, { clave: ['#fff1dc', 3.4, [30, 10, 10]], contra: ['#6d8fff', .6, [-10, 5, -10]], amb: ['#1a2233', '#0c0c0c', .2], sombra: 0 });
  const E = eagle(); g.add(E); const { asc, des, pa } = E.userData; des.visible = false;
  const L = lunaEsfera(60); g.add(L); const sol = new THREE.DirectionalLight('#fff1dc', 3); sol.position.set(80, 30, 20); sol.target = L; g.add(sol);
  return (t, d, u) => { pa.u(t, 1); asc.position.y = 2.82;
    const sube = 8 + d * 20 + d * d * 30; L.position.set(-4, -60 - sube, -10); L.rotation.set(PI / 2, d * .05, 0);
    camara([4 + u * .8, 14 + u, 8], [0, -8, -3], 50, .08 - u * .1);
    P.foco = 0; P.sacude = .25 };
});

// ================= PÁGINA 4 · Margaret Hamilton y su código =================
// la pila de listados de código, tan alta como ella (silueta a contraluz junto a la pila)
const pila = (g) => {
  const borde = lienzo(256, 64, (c, w, hh) => { c.fillStyle = '#efeadf'; c.fillRect(0, 0, w, hh); c.fillStyle = 'rgba(80,140,90,.35)'; for (let y = 0; y < hh; y += 6) c.fillRect(0, y, w, 2); });
  const cara = lienzo(512, 512, (c, w, hh) => { c.fillStyle = '#f3efe4'; c.fillRect(0, 0, w, hh); for (let y = 30; y < hh; y += 48) { c.fillStyle = 'rgba(120,190,130,.25)'; c.fillRect(0, y, w, 24) } c.fillStyle = 'rgba(30,30,30,.55)'; c.font = '800 18px "JetBrains Mono"'; const q = azar(4); for (let y = 24; y < hh; y += 22) c.fillText('TC  ' + ['BANKCALL', 'NOVAC', 'BAILOUT', 'PRIO30', 'ENDOFJOB', 'FINDVAC'][Math.floor(q() * 6)] + '   ' + (q() * 1e5 | 0), 20, y) });
  const mb = mat('#fff', { map: borde, rug: .85 }), mc = mat('#fff', { map: cara, rug: .85 });
  const N = 46, im = new THREE.InstancedMesh(new THREE.BoxGeometry(.62, .036, .46), [mb, mb, mc, mb, mb, mb], N), M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), r = azar(9);
  for (let i = 0; i < N; i++) { M4.compose(V3((r() - .5) * .06, .02 + i * .0365, (r() - .5) * .05), Q.setFromEuler(E.set(0, (r() - .5) * .12, 0)), V3(1, 1, 1)); im.setMatrixAt(i, M4) }
  const st = grupo(0, 0, 0); for (const [x, z, s] of [[0, 0, 1], [.75, -.1, .32], [1.25, .05, .18]]) { const c = im.clone(); c.position.set(x, 0, z); c.scale.y = s; c.count = N; st.add(c) }
  g.add(st);
  return st;
};
const silueta = () => lienzo(512, 1024, (c, w, hh) => {
  c.fillStyle = '#000'; const cx = w * .5;
  c.beginPath(); c.ellipse(cx, 150, 70, 88, 0, 0, 7); c.fill();                           // cabeza
  c.beginPath(); c.ellipse(cx, 128, 96, 92, 0, PI * 1.02, PI * 1.98); c.lineTo(cx + 100, 210); c.quadraticCurveTo(cx + 70, 250, cx + 50, 215); c.lineTo(cx - 50, 215); c.quadraticCurveTo(cx - 70, 250, cx - 100, 210); c.fill(); // pelo corto de los 60
  c.fillRect(cx - 26, 220, 52, 50);                                                         // cuello
  c.beginPath(); c.moveTo(cx - 120, 300); c.quadraticCurveTo(cx - 118, 262, cx - 40, 262); c.lineTo(cx + 40, 262); c.quadraticCurveTo(cx + 118, 262, cx + 120, 300);
  c.lineTo(cx + 108, 520); c.lineTo(cx + 150, 790); c.lineTo(cx - 150, 790); c.lineTo(cx - 108, 520); c.fill();                // vestido
  c.fillRect(cx - 132, 300, 30, 230); c.fillRect(cx + 102, 300, 30, 230);                  // brazos
  c.fillRect(cx - 62, 790, 32, 200); c.fillRect(cx + 30, 790, 32, 200); c.fillRect(cx - 74, 975, 50, 22); c.fillRect(cx + 26, 975, 50, 22);
});
plano('h1', T.h1, T.h2, { cielo: ['#020308', '#0a0d14', '#010204'], niebla: ['#0a0c12', .03], bloom: [.55, .6, .9], entorno: .8 }, (g) => {
  luces(g, { clave: ['#ffcf9a', 2.0, [3, 5, 5]], contra: ['#8fb6ff', 3.4, [-2, 3, -6]], amb: ['#1b2333', '#0a0806', .5], sombra: 5, hacia: [0, .8, 0] });
  const pi = malla(new THREE.PlaneGeometry(40, 40), mat('#2a221c', { rug: .7 })); pi.rotation.x = -PI / 2; g.add(pi);
  // ventanal de la oficina del MIT a contraluz
  const ve = ns(caja(5.2, 3.2, .05, luzm('#9fb8e0', .9), -.4, 1.9, -2.2)); g.add(ve); for (const x of [-1.7, -.4, .9]) g.add(caja(.08, 3.3, .1, mat('#111'), x, 1.9, -2.15)); g.add(caja(5.3, .1, .1, mat('#111'), -.4, 1.2, -2.15));
  pila(g);
  const si = malla(new THREE.PlaneGeometry(.85, 1.7), new THREE.MeshBasicMaterial({ map: silueta(), color: '#05070b', transparent: true, alphaTest: .5, side: THREE.DoubleSide })); si.position.set(-.62, .85, .1); g.add(si);
  const mit = texto('MIT · LABORATORIO DE INSTRUMENTACIÓN', { f: 'mono', alto: .12, color: '#9fb4cc', i: 1.4 }); mit.position.set(-.4, 3.7, -2.1); g.add(mit);
  const regla = grupo(1.65, 0, .2); regla.add(ns(caja(.03, 1.7, .03, luzm(AMBAR, 2.2), 0, .85, 0)), ns(caja(.2, .03, .03, luzm(AMBAR, 2.2), 0, 1.7, 0)), ns(caja(.2, .03, .03, luzm(AMBAR, 2.2), 0, .01, 0))); g.add(regla);
  return (t, d, u) => { const q = eio(u);
    regla.visible = t > T.margaret; regla.scale.y = cl((t - T.margaret) / .5);
    camara([mix(1.2, 2.2, q), mix(.7, 1.3, q), mix(5.2, 6.0, q)], [mix(.1, -.05, q), mix(1.1, .95, q), 0], 40, mix(.04, -.03, u));
    P.foco = mix(5.2, 6.1, q); P.ap = .25; P.exp = .85 };
});
// el listado: el código hecho pensando en que algo iba a fallar
plano('h2', T.h2, T.o1, { cielo: ['#020308', '#0a0d14', '#010204'], bloom: [.5, .5, .95], entorno: .8 }, (g) => {
  luces(g, { clave: ['#ffd8a8', 2.4, [3, 6, 4]], contra: ['#6f9bff', 2, [-4, 3, -5]], amb: ['#1b2333', '#0a0806', .5], sombra: 4 });
  const L = ['# PROGRAMA DE ALUNIZAJE (P63)', 'BURNBABY  TC   PHASCHNG', '          OCT  04024', '          CAF  PRIO30', '          TC   FINDVAC', '# SI SE ACABAN LOS ESPACIOS:', '          TC   BAILOUT', '          OCT  01202', '# REINICIA SOLO LO QUE IMPORTA', '          TC   PHASCHNG', '          TC   ENDOFJOB', '# TEMPORARY, I HOPE HOPE HOPE', '          CA   ZERO', '          TS   NEWJOB'];
  const hoja = lienzo(1024, 1400, (c, w, hh) => { c.fillStyle = '#d6d0c2'; c.fillRect(0, 0, w, hh); for (let y = 40; y < hh; y += 120) { c.fillStyle = 'rgba(120,190,130,.28)'; c.fillRect(0, y, w, 60) }
    c.fillStyle = '#d9d3c4'; for (let y = 20; y < hh; y += 46) { c.beginPath(); c.arc(22, y, 9, 0, 7); c.fill(); c.beginPath(); c.arc(w - 22, y, 9, 0, 7); c.fill() }
    c.font = '800 38px "JetBrains Mono"'; L.forEach((s, i) => { const y = 110 + i * 88; c.fillStyle = s.startsWith('#') ? '#555' : '#1a1a1a'; if (s.includes('BAILOUT') || s.includes('01202')) { c.fillStyle = 'rgba(255,178,30,.55)'; c.fillRect(56, y - 40, w - 120, 56); c.fillStyle = '#1a1a1a' } c.fillText(s, 70, y) });
    c.strokeStyle = '#d0281e'; c.lineWidth = 7; c.beginPath(); c.ellipse(560, 110 + 6 * 88 - 12, 300, 62, -.03, 0, 7); c.stroke() });
  const p = malla(new THREE.PlaneGeometry(4, 5.47), mat('#fff', { map: hoja, rug: .85 })); p.rotation.x = -PI / 2; g.add(p);
  const p2 = malla(new THREE.PlaneGeometry(4, 5.47), mat('#e8e3d6', { rug: .85 })); p2.rotation.set(-PI / 2, 0, .06); p2.position.set(.2, -.01, -5.3); g.add(p2);
  const lap = grupo(1.5, .05, .4); lap.add(gira(cil(.04, .04, 1.6, mat('#c0392b', { rug: .5 }), 0, 0, 0, 6), 0, 0, PI / 2)); lap.rotation.y = .6; g.add(lap);
  return (t, d, u) => { // travelling a ras de la hoja, de arriba hacia el círculo rojo
    const q = eio(k(t, T.pensando - .3, 1.6));
    camara([mix(-.6, .2, u), mix(3.4, 3.0, q), mix(-.4, 1.4, q)], [mix(-.3, .1, q), 0, mix(-1.6, -.1, q)], 40, mix(-.06, .03, u));
    P.foco = 3.2; P.ap = .15; P.exp = .7 };
});

// ================= PÁGINA 5 · se satura, suelta y reinicia =================
const rackPlano = (g) => { luces(g, { clave: ['#ffb070', 2.4, [5, 7, 7]], contra: ['#3f8dff', 2.8, [-6, 5, -6]], amb: ['#152238', '#070605', .5], sombra: 9, hacia: [0, 2, 0] }); return rack(g) };
plano('o1', T.o1, T.o2, DENTRO, (g) => {
  const R = rackPlano(g); const B8 = bandeja(8, 'OCTAVA', { frente: '#e8b04a' }); B8.position.set(0, R.alto + .32, .1); B8.rotation.z = .05; g.add(B8);
  const ch = emisor({ n: 140, tipo: 'chispa', vida: .7, vel: [1, 6], dir: [0, .3, 1], abre: 1.2, grav: [0, -8, 0], tam: [.06, .02], col: [[14, 5, 1.5], 0, [4, .6, .1]], caja: [3, 4.2, .2], estira: 1.2, semilla: 41 }); ch.position.set(0, 2.1, .3); g.add(ch);
  const COD = ['1202', '1201', '1202']; const tx = COD.map((c, i) => { const m = texto(c, { f: 'mono', alto: .6, color: ROJO, i: 2.6 }); m.renderOrder = 9; m.position.set([-2.6, 2.7, -2.3][i], [5.6, 4.4, 1.6][i], .8); g.add(m); return m });
  return (t, d, u) => { R.tr.forEach((b, i) => { b.enc(ROJO, 2.2 + 1.6 * Math.sin(t * 16 + i * 1.3)); b.position.x = .03 * Math.sin(t * 40 + i * 2) }); B8.enc(ROJO, 3 + 2 * Math.sin(t * 22));
    ch.u(t, T.saturo - .1); ch.visible = t > T.saturo - .1;
    tx.forEach((m, i) => { m.visible = t > T.saturo + i * .25 && parpadeo(t + i * .1, .36, .24) });
    orbita([0, 2.6, -.6], mix(9, 12.5, eo(u)), mix(-8, 12, u), mix(6, 12, u), 42, mix(.05, -.05, u), 0);
    P.foco = mix(9, 12.5, eo(u)); P.ap = .2; P.sacude = t > T.saturo ? .6 : .2; P.tinte = [1.08, .94, .92] };
});
plano('o2', T.o2, T.o3, DENTRO, (g) => {
  const R = rackPlano(g); const B8 = bandeja(8, 'OCTAVA', { frente: '#e8b04a' }); g.add(B8);
  // suelta lo que puede esperar: la octava y las 3 de abajo salen y caen al vacío
  const TS = [T.solto, T.solto + .45, T.podia + .1, T.esperar + .05];
  return (t, d, u) => {
    const e8 = Math.max(0, t - TS[0]); B8.position.set(e8 * .9, R.alto + .32 - 5 * e8 * e8, .1 + e8 * 2.5); B8.rotation.set(e8 * 1.5, 0, .05 + e8 * 2); B8.enc(t < TS[0] ? ROJO : null, 3);
    R.tr.forEach((b, i) => { if (i < 4) { b.enc(AMBAR, 3); b.position.set(0, (6 - i) * PASO, 0); return } const ts = TS[i - 3], e = Math.max(0, t - ts);
      const sale = Math.min(e, .25) * 9, cae = Math.max(0, e - .25); b.position.set(0, (6 - i) * PASO - 5.5 * cae * cae, sale + cae * 2.2); b.rotation.x = cae * 1.6; b.enc(t < ts ? ROJO : null, 3) });
    orbita([0, 2.2, -.2], mix(11, 10, u), mix(30, 44, u), mix(10, 4, u), 42, mix(.05, -.02, u), 0);
    let sh = 0; for (const q of TS) if (t > q) sh = Math.max(sh, Math.exp(-(t - q) * 7)); P.foco = 10.5; P.ap = .2; P.sacude = sh * .6 };
});
plano('o3', T.o3, T.k1, DENTRO, (g) => {
  const R = rackPlano(g); R.tr.forEach((b, i) => { b.visible = i < 4 });
  const D = dsky(); D.position.set(0, .75, .5); D.scale.setScalar(.66); g.add(D);
  const TR = T.volvio, TA = T.arrancar;
  return (t, d, u) => { const apa = t > TR && t < TA + .05;
    R.tr.forEach((b, i) => { if (i > 3) return; const ti = TA + .12 + i * .16; b.enc(apa ? null : t < TR ? AMBAR : t > ti ? VERDE : null, t > ti ? 3 + 3 * Math.exp(-(t - ti) * 6) : 3) });
    D.u(t, apa ? { restart: 1 } : t > TA ? { prog: '63', acty: 1, ok: 1 } : { cod: '1202', on: parpadeo(t, .5, .3), verb: '05', noun: '09', regs: ['+01202', '', ''] });
    orbita([0, 2.2, -.4], mix(11, 9.4, eio(u)), mix(-16, 8, u), mix(10, 6, u), 42, mix(-.04, .04, u), 0);
    P.foco = mix(11, 9.4, eio(u)); P.ap = .25; P.exp = apa ? .35 : 1; P.flash = t > TA ? .18 * Math.exp(-(t - TA) * 8) : 0 };
});

// ================= PÁGINA 6 · la cocina en hora pico; control de misión =================
const cocina = (g) => {
  luces(g, { clave: ['#ffb070', 2.2, [3, 7, 6]], contra: ['#4f8dff', 2.2, [-6, 4, -6]], amb: ['#2a2018', '#0a0806', .5], sombra: 7, hacia: [0, 1, 0] });
  const ace = mat('#c9ccd1', { metal: 1, rug: .22 }), osc = mat('#1b1e23', { metal: .7, rug: .4 });
  g.add(caja(9, .12, 2.4, mat('#5c6066', { metal: .25, rug: .6 }), 0, 1, 0, .03), caja(9, 1, 2.2, osc, 0, .45, 0));
  // repisa de lámparas de calor
  g.add(caja(9, .18, .8, ace, 0, 2.7, -.3, .03)); for (const x of [-3, -1, 1, 3]) { g.add(cil(.05, .05, 1.6, ace, x * 1.3, 1.9, -.9, 8)); const lmp = ns(caja(1.8, .05, .5, luzm('#ff7a2a', 2.4), x, 2.6, -.3)); g.add(lmp); const hz = haz('#ff9a4a', .12, 1.6, .9, x, 2.58, -.3); g.add(hz) }
  foco(g, '#ff8a3a', 4, 0, 2.3, 0, 8, 1.5);
  // riel de comandas
  g.add(caja(9, .06, .06, ace, 0, 3.05, .08));
  const coms = []; const rr = azar(61); for (let i = 0; i < 12; i++) { const tx = lienzo(128, 200, (c, w, hh) => { c.fillStyle = '#f4f1e8'; c.fillRect(0, 0, w, hh); c.fillStyle = '#222'; c.font = '800 20px "JetBrains Mono"'; c.fillText('MESA ' + (1 + (i * 7) % 19), 10, 28); for (let j = 0; j < 6; j++) c.fillRect(10, 48 + j * 22, 30 + rr() * 80, 6) });
    const m = malla(new THREE.PlaneGeometry(.42, .66), mat('#fff', { map: tx, rug: .8, side: THREE.DoubleSide })); g.add(m); coms.push(m) }
  // platos fuertes y postres
  const plato = (x, z) => { const p = grupo(x, 1.06, z); p.add(cil(.42, .34, .05, mat('#cfccc4', { rug: .5 }), 0, .03, 0, 32), caja(.44, .14, .3, mat('#5a2e18', { rug: .6 }), 0, .13, 0, .06), caja(.18, .1, .18, mat('#d9b24a', { rug: .7 }), .22, .1, .12, .04)); for (let j = 0; j < 5; j++) p.add(bola(.045, mat('#2f8a3a', { rug: .7 }), -.2 + j * .05, .1, -.16)); g.add(p); return p };
  const postre = (x, z) => { const p = grupo(x, 1.06, z); p.add(cil(.3, .26, .04, mat('#cfccc4', { rug: .5 }), 0, .02, 0, 28));
    const reb = malla(new THREE.CylinderGeometry(.28, .28, .22, 16, 1, false, 0, PI / 3.2), mat('#f2dcc0', { rug: .6 })); reb.position.y = .15; const cub = malla(new THREE.CylinderGeometry(.285, .285, .05, 16, 1, false, 0, PI / 3.2), mat('#e05a7a', { rug: .5 })); cub.position.y = .28; p.add(reb, cub, bola(.05, mat('#c4122c', { rug: .2, capa: 1 }), .12, .33, .12)); g.add(p); return p };
  const fuertes = [plato(-2.8, .5), plato(-1.0, .55), plato(.8, .45), plato(2.6, .5)], postres = [postre(-1.9, -.4), postre(-.1, -.45), postre(1.7, -.4)];
  const cam_ = ns(caja(.25, .14, .25, mat('#d9b24a', { metal: 1, rug: .2 }), 3.7, 1.15, .7)); const timbre = grupo(3.7, 1.06, .7); timbre.add(malla(new THREE.SphereGeometry(.2, 24, 12, 0, PI * 2, 0, PI / 2), mat('#d9dce0', { metal: 1, rug: .15 }))); g.add(timbre); void cam_;
  const vapor = emisor({ n: 70, tipo: 'humo', vida: 2.6, vel: [.3, .8], dir: [0, 1, 0], abre: .3, tam: [.3, 1.4], caja: [7, .1, .6], col: ['#a59a90', '#6a625c', '#2a2624'], alfa: .22, turb: .4, semilla: 63 }); vapor.position.set(0, 1.3, .5); g.add(vapor);
  return { fuertes, postres, coms, timbre, u: (t, n = 12) => { vapor.u(t + 5); coms.forEach((m, i) => { m.visible = i < n; m.position.set(-4 + i * .7, 2.7, .12 + .002 * i); m.rotation.z = .08 * Math.sin(t * 6 + i) }) } };
};
plano('k1', T.k1, T.k2, { cielo: ['#050302', '#120a06', '#020101'], niebla: ['#0c0705', .03], bloom: [.55, .5, .95], entorno: .8 }, (g) => {
  const C = cocina(g);
  return (t, d, u) => { C.u(t, Math.min(12, 3 + Math.floor(d * 6)));
    C.fuertes.forEach((p, i) => { p.position.y = 1.06 + .03 * Math.abs(Math.sin(t * 14 + i)) });
    orbita([0, 1.6, 0], mix(8.4, 6.6, eio(u)), mix(-32, -6, u), mix(18, 12, u), 44, mix(.06, -.03, u), 0);
    P.foco = mix(8.4, 6.6, eio(u)); P.ap = .25; P.sacude = .15 };
});
plano('k2', T.k2, T.k3, { cielo: ['#050302', '#120a06', '#020101'], niebla: ['#0c0705', .03], bloom: [.55, .5, .95], entorno: .8 }, (g) => {
  const C = cocina(g);
  return (t, d, u) => { C.u(t, 12);
    // los postres se van a un lado (después)
    C.postres.forEach((p, i) => { const e = eo(k(t, T.postres - .1 + i * .12, .45)); p.position.x = mix([-1.9, -.1, 1.7][i], -3.2 - i * .55, e); p.position.z = mix(-.4, -.85, e); p.rotation.y = e * .6 });
    camara([mix(3.8, 3.4, u), mix(2.7, 2.5, u), mix(3.4, 3.0, u)], [mix(-1.0, -1.6, u), 1.1, -.3], 46, mix(-.04, .03, u));
    P.foco = 0 };
});
plano('k3', T.k3, T.j1, { cielo: ['#050302', '#120a06', '#020101'], niebla: ['#0c0705', .03], bloom: [.55, .5, .95], entorno: .8 }, (g) => {
  const C = cocina(g);
  C.postres.forEach((p, i) => { p.position.set(-3.2 - i * .55, 1.06, -.85); p.rotation.y = .6 });
  return (t, d, u) => { C.u(t, 12);
    // los platos fuertes salen primero, hacia la cámara; suena el timbre
    C.fuertes.forEach((p, i) => { const e = eio(k(t, T.platos - .25 + i * .1, .55)); p.position.z = mix(.5, 1.9, e); p.position.y = 1.06 + .1 * Math.sin(PI * e) });
    const tb = t > T.primero ? Math.exp(-(t - T.primero) * 10) : 0; C.timbre.scale.set(1 + tb * .2, 1 - tb * .3, 1 + tb * .2);
    camara([mix(-4.2, -3.6, eio(u)), mix(2.1, 1.8, u), mix(4.4, 4.0, eio(u))], [mix(.4, .9, u), 1.1, .7], 46, mix(.05, -.04, u));
    P.foco = 0; P.sacude = tb * .5 };
});
// control de misión (Houston): filas de consolas, pantallas verdes, humo de cigarro
const consola = (lineas) => { const g = new THREE.Group(), osc = mat('#3a3f47', { metal: .4, rug: .55 }), cre = mat('#c9c3b2', { rug: .7 });
  g.add(caja(1.7, .8, .9, cre, 0, .4, 0, .04), gira(caja(1.7, .6, .1, osc, 0, 1.05, -.25, .03), -.5, 0, 0));
  for (const x of [-.42, .42]) { const s = ns(malla(new THREE.PlaneGeometry(.66, .48), new THREE.MeshBasicMaterial({ map: lineas, color: hdr('#fff', 1.5) }))); s.position.set(x, 1.08, -.19); s.rotation.x = -.5; g.add(s) }
  g.add(caja(1.7, .05, .45, osc, 0, .82, .25)); return g };
plano('j1', T.j1, T.j2, { cielo: ['#020407', '#08121a', '#010203'], niebla: ['#0a1620', .045], bloom: [.55, .5, .9], entorno: .6 }, (g) => {
  luces(g, { clave: ['#ffd7a8', 1.4, [3, 7, 6]], contra: ['#5aa0ff', 2.6, [-6, 5, -6]], amb: ['#1a2a3c', '#0a0806', .5], sombra: 0 });
  const pi = malla(new THREE.PlaneGeometry(80, 80), mat('#15181c', { rug: .7 })); pi.rotation.x = -PI / 2; g.add(pi);
  const lin = lienzo(256, 192, (c, w, hh) => { c.fillStyle = '#031208'; c.fillRect(0, 0, w, hh); c.fillStyle = '#7dff8a'; c.font = '800 15px "JetBrains Mono"'; const q = azar(3); for (let y = 18; y < hh; y += 17) c.fillText(Array.from({ length: 4 }, () => (q() * 99999 | 0).toString().padStart(5, '0')).join(' '), 8, y) });
  for (let f = 0; f < 4; f++) for (let i = -3; i <= 3; i++) { const c = consola(lin); c.position.set(i * 1.8, f * .45, -f * 2.4); g.add(c); if (f) g.add(caja(14, f * .45, 2.4, mat('#1d2126', { rug: .8 }), 0, f * .45 / 2, -f * 2.4)) }
  // pantallas grandes del fondo: la luna y la trayectoria de descenso
  const mapa = lienzo(1024, 512, (c, w, hh) => { c.fillStyle = '#020a14'; c.fillRect(0, 0, w, hh); c.strokeStyle = '#1a4a7a'; c.lineWidth = 2; for (let x = 0; x < w; x += 64) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, hh); c.stroke() } for (let y = 0; y < hh; y += 64) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke() }
    c.strokeStyle = '#ffd27a'; c.lineWidth = 6; c.beginPath(); c.moveTo(40, 60); c.quadraticCurveTo(w * .55, 80, w - 120, hh - 70); c.stroke(); c.fillStyle = '#ff5a3a'; c.beginPath(); c.arc(w - 120, hh - 70, 16, 0, 7); c.fill(); c.fillStyle = '#ffd27a'; c.font = '800 34px "JetBrains Mono"'; c.fillText('EAGLE · DESCENSO', 60, hh - 40) });
  for (const [x, w] of [[-7, 5], [0, 7], [7, 5]]) { const s = ns(malla(new THREE.PlaneGeometry(w, 3.4), new THREE.MeshBasicMaterial({ map: mapa, color: hdr('#fff', 1.3) }))); s.position.set(x, 4.6, -11); g.add(s) }
  const hu = emisor({ n: 50, tipo: 'humo', vida: 6, vel: [.05, .2], dir: [0, 1, 0], abre: 1.2, tam: [2, 5], caja: [14, 2, 8], col: ['#4a5868', '#2c3846', '#18202a'], alfa: .14, turb: .6, semilla: 71 }); hu.position.set(0, 2.2, -4); g.add(hu);
  return (t, d, u) => { hu.u(t + 8);
    // grúa que baja de las pantallas grandes hacia las filas de consolas
    camara([mix(-3, 1.5, u), mix(4.4, 2.6, eio(u)), mix(6.5, 4.2, eio(u))], [mix(-1, 1.2, u), mix(2.6, 1.2, eio(u)), -4], 46, mix(.05, -.04, u));
    P.foco = 0; P.sacude = .05 };
});
plano('j2', T.j2, T.l1, { cielo: ['#020407', '#08121a', '#010203'], niebla: ['#0a1620', .05], bloom: [.6, .5, .9], entorno: .6 }, (g) => {
  luces(g, { clave: ['#ffd7a8', 1.8, [3, 6, 6]], contra: ['#5aa0ff', 2.6, [-6, 5, -6]], amb: ['#1a2a3c', '#0a0806', .5], sombra: 4, hacia: [0, 1, 0] });
  const pi = malla(new THREE.PlaneGeometry(40, 40), mat('#15181c', { rug: .7 })); pi.rotation.x = -PI / 2; g.add(pi);
  const osc = mat('#3a3f47', { metal: .4, rug: .55 }), cre = mat('#c9c3b2', { rug: .7 });
  g.add(caja(3.2, .9, 1.2, cre, 0, .45, 0, .05), gira(caja(3.2, 1.2, .12, osc, 0, 1.45, -.45, .04), -.42, 0, 0), caja(3.2, .06, .6, osc, 0, .93, .25));
  const S = pantalla(1.5, 1.05, 420, 1.7); S.m.position.set(-.55, 1.47, -.38); S.m.rotation.x = -.42; g.add(S.m);
  // la placa del ingeniero y su chuleta de alarmas pegada en la consola
  const pl = texto('GARMAN', { f: 'mono', alto: .14, color: '#fff', tinta: '#20242a', fondo: '#d9d6cc', i: 1 }); pl.position.set(.95, .98, .33); pl.rotation.x = -PI / 2 + .25; g.add(pl);
  const nota = lienzo(300, 360, (c, w, hh) => { c.fillStyle = '#f6efc4'; c.fillRect(0, 0, w, hh); c.fillStyle = '#1b2a6a'; c.font = '800 34px "JetBrains Mono"'; ['ALARMAS LGC', '1201 → GO', '1202 → GO'].forEach((s, i) => c.fillText(s, 22, 70 + i * 74)); c.strokeStyle = '#c0392b'; c.lineWidth = 5; c.strokeRect(12, 110, w - 24, 60) });
  const no = malla(new THREE.PlaneGeometry(.42, .5), mat('#fff', { map: nota, rug: .9 })); no.position.set(.6, 1.5, -.36); no.rotation.set(-.42, 0, .06); g.add(no);
  for (let i = 0; i < 12; i++) { const l = led(i % 3 ? '#3dff9a' : '#ffb21e', .03, 3); l.position.set(-1.3 + i * .22, .97, .45); g.add(l) }
  const GO = texto('GO', { alto: .8, color: VERDE, i: 2.2 }); GO.position.set(-.55, 2.75, -.9); GO.renderOrder = 9; g.add(GO);
  return (t, d, u) => { const go = t >= T.entiende;
    S.pinta(go ? 'go' : 'al' + (Math.floor(t * 4) % 2), (c, w, hh) => { c.fillStyle = '#031208'; c.fillRect(0, 0, w, hh); c.textAlign = 'center'; c.textBaseline = 'middle';
      if (go) { c.fillStyle = '#3dff9a'; c.font = '400 230px Anton'; c.fillText('GO', w / 2, hh / 2 + 10) }
      else { c.fillStyle = '#7dff8a'; c.font = '800 46px "JetBrains Mono"'; c.fillText('LGC ALARMA', w / 2, 70); if (Math.floor(t * 4) % 2 === 0) { c.fillStyle = '#ff5a4a'; c.font = '800 170px "JetBrains Mono"'; c.fillText('1202', w / 2, hh / 2 + 40) } } });
    const z = go ? Math.exp(-(t - T.entiende) * 7) : 0; GO.visible = go; GO.scale.setScalar(1 + z * .8);
    orbita([0, 1.75, -.2], mix(6.4, 5.4, eio(u)), mix(-22, 8, u), mix(12, 8, u), 40, mix(.04, -.04, u), 0);
    P.foco = mix(6.4, 5.4, eio(u)); P.ap = .35; P.sacude = z * .6 };
});

// ================= PÁGINA 7 · siguen bajando y tocan; la lección =================
plano('l1', T.l1, T.l2, ESPACIO, (g) => {
  suelo(g); solLunar(g, { hacia: [0, 0, 0], R: 22 }); tierra(g, -40, 70, -220, 8);
  const E = eagle(); g.add(E);
  const po = emisor({ n: 260, tipo: 'humo', vida: 1.6, vel: [5, 13], dir: [0, 1, 0], abre: 1.52, grav: [0, -2, 0], freno: .4, tam: [.4, 2.2], caja: [3, 0, 3], col: ['#8c8880', '#6a6660', '#3a3834'], alfa: .3, semilla: 81 }); po.position.y = alt(0, 0) + .1; g.add(po);
  return (t, d, u) => { const y = alt(0, 0) + mix(9, 4.5, u); E.position.set(0, y, 0); E.rotation.set(0, .9, 0); E.userData.pd.u(t, 1);
    po.u(t, T.l1 - 1); po.U.uAlfa.value = .18 + u * .2;
    camara([mix(12, 10.5, u), alt(0, 0) + 1.3, mix(13, 11.5, u)], [0, (alt(0, 0) + y) / 2 + 2.2, 0], 46, mix(.06, .02, u));
    P.foco = 12; P.ap = .1; P.sacude = .1 };
});
plano('l2', T.l2, T.m1, ESPACIO, (g) => {
  suelo(g); solLunar(g, { hacia: [3.5, 0, 0], R: 12, sol: [30, 7, -10] });
  const E = eagle(); g.add(E); E.rotation.y = 0;
  const y0 = alt(4, 0);
  const po = emisor({ n: 300, tipo: 'humo', vida: 1.4, vel: [6, 15], dir: [0, 1, 0], abre: 1.52, grav: [0, -2, 0], freno: .5, tam: [.3, 2], caja: [3, 0, 3], col: ['#8c8880', '#6a6660', '#3a3834'], alfa: .35, semilla: 82 }); po.position.y = y0; g.add(po);
  const pz = emisor({ n: 160, tipo: 'humo', rafaga: 1, esc: .1, vida: 2, vel: [1, 4], dir: [0, 1, 0], abre: 1.5, freno: 1.5, tam: [.2, 1.1], caja: [.6, 0, .6], col: ['#a8a49c', '#7a766e', '#45423d'], alfa: .55, semilla: 83 }); g.add(pz);
  const TT = T.tocan;
  return (t, d, u) => {
    // la sonda de la pata toca el polvo; se enciende la luz de contacto y apagan el motor
    const h_ = t < TT ? mix(2.6, 1.55, k(t, T.l2, TT - T.l2)) : mix(1.55, 0, eo(k(t, TT, .9)));
    E.position.set(0, y0 + h_ + .05, 0); E.userData.pd.u(t, t < TT + .25 ? 1 : 0);
    po.u(t, -1e9, TT + .25); po.visible = t < TT + 1.5; pz.position.set(4.3, alt(4.3, 0), 0); pz.u(t, TT); pz.visible = t >= TT;
    const q = eio(k(t, TT + .4, .9));
    camara([mix(6.2, 8, q), y0 + mix(.35, 1.2, q), mix(2.2, 6.5, q)], [mix(4.2, 2, q), y0 + mix(.5, 2.6, q), 0], mix(44, 50, q), mix(.03, -.03, u));
    P.foco = mix(3, 7, q); P.ap = .3 * (1 - q); P.sacude = t > TT ? .8 * Math.exp(-(t - TT) * 4) : .25; P.flash = t > TT ? .15 * Math.exp(-(t - TT) * 9) : 0 };
});
plano('m1', T.m1, T.m2, DENTRO, (g) => {
  const R = rackPlano(g);
  const D = dsky(); D.position.set(-3, 1.6, .9); D.rotation.y = .5; D.scale.setScalar(.75); g.add(D);
  return (t, d, u) => { R.tr.forEach((b, i) => b.enc(i < 4 ? VERDE : AMBAR, 3)); D.u(t, { prog: '68', acty: Math.floor(t * 5) % 2, ok: 1 });
    orbita([-.6, 2.2, -.4], mix(12, 10, eio(u)), mix(-26, -6, u), mix(16, 9, u), 42, mix(.05, -.03, u), 0);
    P.foco = mix(12, 10, eio(u)); P.ap = .2 };
});
plano('m2', T.m2, T.n1, DENTRO, (g) => {
  const R = rackPlano(g);
  const et = texto('PUEDE ESPERAR', { f: 'mono', alto: .24, color: '#fff', tinta: '#1a1206', fondo: '#ffb21e', i: 1 }); et.renderOrder = 9; g.add(et);
  const TS = T.suelta;
  return (t, d, u) => { R.tr.forEach((b, i) => { b.enc(i < 4 ? VERDE : AMBAR, 3); b.position.z = 0 });
    const b = R.tr[6], e = eo(k(t, TS, .45)); b.position.z = e * 1.6; b.enc(t > TS ? AMBAR : AMBAR, t > TS ? 4 : 3);
    et.visible = t > T.decide + .3; et.position.set(.3, b.position.y + .4, b.position.z + .12);
    orbita([0, 1.5, .4], mix(10.5, 9, eio(u)), mix(24, 8, u), mix(10, 6, u), 40, mix(-.04, .03, u), 0);
    P.foco = mix(10.5, 9, eio(u)); P.ap = .25; P.sacude = t > TS ? .5 * Math.exp(-(t - TS) * 6) : 0 };
});

// ================= PÁGINA 8 · llegaron; la huella; el chiste; el blooper; bucle =================
// capa DOM del blooper (diálogo «¿BORRAR?» y cursor); la manejan los planos de esta página cuadro a cuadro
const dlg = document.getElementById('dlg'), cur = document.getElementById('cur'), bB = document.getElementById('bB'), bD = document.getElementById('bD');
const blooper = t => { if (!dlg) return;
  const v = t >= T.dlg0 && t < T.dlg1; dlg.style.visibility = v ? 'visible' : 'hidden'; cur.style.visibility = v ? 'visible' : 'hidden'; if (!v) return;
  const p = k(t, T.dlg0, .14); dlg.style.transform = `scale(${(1 + (1 - eo(p)) * .35).toFixed(3)})`;
  // cursor: entra → BORRAR (en «borra») → clic → salta a DÉJALO («no, mentira») → clic («déjalo»)
  const [x, y] = kf(t, [[T.dlg0, [980, 1420]], [T.borra, [310, 1085], eo], [T.no5, [310, 1085]], [T.si3, [690, 1085], eo]]);
  const clic = (t > T.esto && t < T.esto + .12) || (t > T.dejalo && t < T.dejalo + .12);
  cur.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${clic ? .85 : 1})`;
  bB.className = t >= T.borra - .05 && t < T.no5 ? 'on' : ''; bD.className = t >= T.si3 - .05 ? 'on' : '' };
plano('n1', T.n1, T.n2, ESPACIO, (g) => {
  suelo(g); solLunar(g, { hacia: [0, 0, 0], R: 26 }); tierra(g, 20, 34, -160, 7);
  const E = eagle(); g.add(E); E.position.y = alt(0, 0) - .05; E.rotation.y = .5; E.userData.patas.forEach(p => { p.sonda.visible = false });
  const COD = ['1202', '1201', '1202', '1202', '1201'].map((c, i) => { const m = texto(c, { f: 'mono', alto: 1.1, color: ROJO, i: 2.2 }); m.position.set(-9 + i * 4.6, 9 + (i % 2) * 2.6, -14 - i); m.renderOrder = 9; g.add(m); return m });
  return (t, d, u) => { blooper(t);
    COD.forEach((m, i) => { m.visible = parpadeo(t + i * .13, .5, .32) && t > T.n1 + i * .12 });
    orbita([0, 3.2, 0], mix(20, 16, eio(u)), mix(-32, -12, u), mix(6, 9, u), 44, mix(.05, -.02, u), 1);
    P.foco = 0 };
});
// la huella en el polvo (la bota de Aldrin)
plano('n2', T.n2, T.x1, { cielo: ['#000000', '#020307', '#000000'], estrellas: .3, entorno: .4, bloom: [.45, .5, .95] }, (g) => {
  luces(g, { clave: ['#fff1dc', 4.2, [6, 2.4, -2]], contra: ['#6d8fff', .4, [-6, 4, 4]], amb: ['#1a2233', '#0a0a0a', .14], sombra: 3, hacia: [0, 0, 0] });
  const pie = (x, z) => { // suela con relieve de barras (bota del traje A7L): ~33 × 15 cm
    const u_ = x / .075, v_ = z / .17; if (u_ * u_ + Math.pow(Math.max(0, Math.abs(v_) - .55), 2) * 6 > 1) return 0;
    return -.022 - (Math.sin(z * 180) > .1 ? .008 : 0) };
  const G = new THREE.PlaneGeometry(4, 4, 600, 600); G.rotateX(-PI / 2); const p = G.attributes.position, r = azar(3);
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i); let y = .0018 * Math.sin(x * 23 + z * 17) + .0012 * Math.sin(x * 61 - z * 47) + .0015 * (r() - .5); const f = pie(x, z); if (f) y += f; else { const ux = x / .092, vz = z / .2; const d = ux * ux + Math.pow(Math.max(0, Math.abs(vz) - .55), 2) * 6; if (d < 1.5) y += .007 * Math.max(0, 1 - Math.abs(d - 1.12) * 3) } p.setY(i, y) }
  G.computeVertexNormals(); const m = mat('#9b9993', { rug: .97, map: regolito() }); m.bumpMap = regolito(); m.bumpScale = .3; g.add(malla(G, m));
  return (t, d, u) => { blooper(t);
    camara([mix(-.55, .45, eio(u)), mix(.95, .55, eio(u)), mix(.85, .75, u)], [0, -.03, -.02], 40, mix(-.08, .04, u));
    P.foco = mix(1.3, 1.0, eio(u)); P.ap = .4; P.flash = t > T.sabia ? .08 * Math.exp(-(t - T.sabia) * 6) : 0 };
});
// «no como tú con tu ex»: la bandeja «TU EX» que no se suelta
plano('x1', T.x1, T.x2, DENTRO, (g) => {
  const R = rackPlano(g); R.tr[6].tx.visible = false; const ex = texto('TU EX', { f: 'mono', alto: .26, color: '#1b1e23', i: 1, tinta: '#fff', ancla: 'i' }); ex.position.set(-1.0, 0, .08); R.tr[6].add(ex);
  return (t, d, u) => { blooper(t); R.tr.forEach((b, i) => b.enc(i === 6 ? ROJO : VERDE, i === 6 ? 3 + 2 * Math.sin(t * 20) : 2.4));
    // intenta salir y se regresa sola, dos veces
    const e = t - T.ex + .1; R.tr[6].position.z = e > 0 ? Math.max(0, Math.sin(e * 9) * .7 * Math.exp(-e * 1.2)) : 0; R.tr[6].position.x = e > 0 ? .04 * Math.sin(t * 50) : 0;
    orbita([0, .9, .3], mix(7.4, 6.2, eio(u)), mix(-18, 6, u), mix(12, 8, u), 38, mix(.06, -.05, u), 0);
    P.foco = mix(7.4, 6.2, eio(u)); P.ap = .4; P.sacude = e > 0 ? .25 : 0 };
});
// el blooper: sala de cine, la película del chiste se pausa, se borra y se rebobina
plano('x2', T.x2, T.z1, { cielo: ['#000000', '#030203', '#000000'], niebla: ['#060304', .02], bloom: [.6, .55, .85], entorno: .3 }, (g) => {
  luces(g, { clave: ['#ffe3c0', .5, [0, 6, 8]], contra: ['#4f8dff', .6, [-6, 4, -6]], amb: ['#20141a', '#050304', .3], sombra: 0 });
  const SC = pantalla(9.6, 5.4, 720, 1.25); SC.m.position.set(0, 4.2, -10); g.add(SC.m);
  g.add(caja(10.4, .3, .2, mat('#0a0a0a'), 0, 1.35, -10.05), caja(10.4, .3, .2, mat('#0a0a0a'), 0, 7.05, -10.05));
  const tel = mat('#6a0f18', { rug: .75, metal: .05 }); for (const s of [-1, 1]) for (let i = 0; i < 9; i++) g.add(cil(.24, .24, 9, tel, s * (5.3 + i * .32), 4, -9.8 + (i % 2) * .15, 12));
  const asi = mat('#3a0c12', { rug: .8 }), M4 = new THREE.Matrix4(), im = new THREE.InstancedMesh(new K.RoundedBoxGeometry(.62, .9, .5, 2, .12), asi, 72);
  for (let f = 0; f < 6; f++) for (let i = 0; i < 12; i++) { M4.makeTranslation((i - 5.5) * .78, .45 + f * .32, 1 + f * 1.1); im.setMatrixAt(f * 12 + i, M4) } g.add(im);
  const mot = emisor({ n: 160, tipo: 'chispa', vida: 6, vel: [.05, .2], dir: [0, 1, 0], abre: 3.2, caja: [9, 5, 10], tam: [.025, .025], col: [[1.4, 1.3, 1.1], [1, .9, .8], [.4, .35, .3]], turb: .4, alfa: .6, semilla: 91 }); mot.position.set(0, 4.5, 2); g.add(mot);
  const fl = foco(g, '#9fb8ff', 4, 0, 4.2, -7, 16, 1.4);
  const TXT = 'NO COMO TÚ CON TU EX.';
  return (t, d, u) => { blooper(t);
    // estado: corre → pausa («no») → se borra («borra esto») → rebobina («no, mentira») → corre («déjalo»)
    let n = TXT.length, modo = 'play';
    if (t >= T.no5) { n = Math.round(mix(Math.max(0, TXT.length - Math.floor((T.no5 - T.esto) * 26)), TXT.length, k(t, T.mentira, .3))); modo = t < T.dejalo ? 'rew' : 'play' }
    else if (t >= T.esto) { n = Math.max(0, TXT.length - Math.floor((t - T.esto) * 26)); modo = 'del' }
    else if (t >= T.no_eh) modo = 'pausa';
    const fr = Math.floor(t * 24), jit = modo === 'play' ? (h(fr) - .5) * 10 : modo === 'rew' ? (h(fr) - .5) * 40 : 0;
    SC.pinta(modo + n + (modo === 'pausa' ? '' : fr), (c, w, hh) => { c.fillStyle = '#0d0b0a'; c.fillRect(0, 0, w, hh);
      const gr = c.createRadialGradient(w / 2, hh / 2, 50, w / 2, hh / 2, w * .7); gr.addColorStop(0, '#2a2520'); gr.addColorStop(1, '#0a0908'); c.fillStyle = gr; c.fillRect(0, 0, w, hh);
      c.save(); c.translate(0, jit); c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = '400 150px Anton'; c.lineWidth = 16; c.strokeStyle = '#000'; c.lineJoin = 'round';
      const s1 = TXT.slice(0, Math.min(n, 11)), s2 = n > 11 ? TXT.slice(11, n) : '';
      c.strokeText(s1, w / 2, hh * .36); c.fillStyle = '#f4efe6'; c.fillText(s1, w / 2, hh * .36); c.strokeText(s2, w / 2, hh * .64); c.fillStyle = '#ffb21e'; c.fillText(s2, w / 2, hh * .64); c.restore();
      // película: rayas y polvo; rebobinado: barras de tracking
      const q = azar(fr + 1); c.fillStyle = 'rgba(255,255,255,.25)'; for (let i = 0; i < 5; i++) c.fillRect(q() * w, 0, 2, hh);
      if (modo === 'rew' || modo === 'del') { for (let i = 0; i < 4; i++) { c.fillStyle = `rgba(255,255,255,${.12 + q() * .2})`; c.fillRect(0, q() * hh, w, 10 + q() * 30) } c.fillStyle = modo === 'del' ? '#ff3b2f' : '#ffb21e'; c.font = '800 64px "JetBrains Mono"'; c.textAlign = 'left'; c.fillText(modo === 'del' ? '■ BORRANDO…' : '◀◀ REBOBINA', 40, 70) }
      if (modo === 'pausa') { c.fillStyle = '#f4efe6'; c.fillRect(40, 30, 22, 70); c.fillRect(78, 30, 22, 70) } });
    fl.intensity = 4 * (modo === 'play' ? .85 + .15 * h(fr) : 1); mot.u(t + 10);
    // empuje lento hacia la pantalla desde las butacas; el «clic» sacude
    camara([mix(1.2, .3, u), mix(3.2, 3.6, u), mix(8.5, 5.2, eio(u))], [0, 4.1, -10], 46, mix(.04, -.02, u));
    const cl_ = Math.max(t > T.esto ? Math.exp(-(t - T.esto) * 8) : 0, t > T.dejalo ? Math.exp(-(t - T.dejalo) * 8) : 0);
    P.foco = 0; P.sacude = cl_ * .8 + (modo === 'rew' ? .4 : 0); P.ca = modo === 'rew' || modo === 'del' ? .006 : .002; P.grano = .09 };
});
// cierre: de vuelta al gancho (mismo DSKY, misma luna, misma cámara en el último cuadro)
plano('z1', T.z1, T.FIN, ESPACIO, (g) => { const G = GANCHO(g); return (t) => { blooper(t); G(t - T.FIN) } });
