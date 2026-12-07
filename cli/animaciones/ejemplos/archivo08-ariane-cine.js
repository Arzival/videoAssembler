// Mundo 3D de Archivo #08 · Ariane 5 (1996) en estilo «Cine» (cine.js). Lo incrusta archivo08-ariane-cine.py.
// Cuerpo de una función async (K, THREE, T): T = tiempos de la voz (segundos del video final). Cada K.plano es un plano
// de cine con corte seco; los «decorados» de arriba (plataforma, hangar, sri, ranura…) se reutilizan entre planos.
const { plano, camara, orbita, dollyZoom, P, k, cl, eo, ei, eio, eb, mix, kf, h, azar, ruido, hdr, mat, luzm, malla, caja, cil, bola, torno, grupo, lienzo, texto, pantalla,
  luces, foco, haz, emisor, pluma, explosion, pcb, chip, led, cable, disipador, ariane5, ariane4, fuego5 } = K;
const PI = Math.PI;
const NOCHE = { cielo: ['#01030b', '#10314a', '#04070b'], estrellas: 1, niebla: ['#07121c', .006] };
const VUELO = { cielo: ['#01030b', '#16405c', '#0b2233'], estrellas: 1, resplandor: ['#5a2408', [.4, -.5, -.7]], bloom: [.45, .5, 1] };
const DENTRO = { cielo: ['#020308', '#05080e', '#010204'], niebla: ['#03060b', .03], bloom: [.5, .5, 1], entorno: .9 };

const piso = (g, c = '#0b0d11', s = 300, o = {}) => { const m = malla(new THREE.PlaneGeometry(s, s), mat(c, { rug: o.rug ?? .5, metal: o.metal ?? .45 })); m.rotation.x = -PI / 2; m.position.y = o.y || 0; g.add(m); return m };
const de = (o, x, y, z) => { o.position.set(x, y, z); return o };
const gira = (o, x, y, z) => { o.rotation.set(x, y, z); return o };

// nubes y líneas de velocidad que pasan hacia −dir (el cohete «sube» quieto en el origen)
const viento = (g, o = {}) => {
  const d = o.dir || [0, -1, 0], v = o.vel || 30;
  const nu = emisor({ n: o.n || 46, tipo: 'humo', vida: 2.6, vel: [v * .9, v * 1.15], dir: d, abre: .02, caja: o.caja || [46, 4, 14], tam: [7, 11], col: ['#2a4460', '#1c3046', '#101c2a'], alfa: o.alfa ?? .5, semilla: 61, gira: .15 });
  nu.position.set(-d[0] * 36, -d[1] * 36, (o.z ?? -16));
  const li = emisor({ n: 70, tipo: 'chispa', vida: .9, vel: [v * 2.2, v * 3], dir: d, abre: .01, caja: [18, 6, 14], tam: [.03, .03], col: [[.6, .8, 1.2], 0, [.2, .3, .6]], estira: 1.1, semilla: 62, alfa: .5 });
  li.position.set(-d[0] * 22, -d[1] * 22, 0);
  g.add(nu, li);
  return t => { nu.u(t); li.u(t) };
};

// ---------- plataforma de lanzamiento (noche, reflectores) ----------
const plataforma = (g, o = {}) => {
  luces(g, { clave: ['#ffc08a', 2.6, [7, 9, 8]], contra: ['#4f8dff', 2.6, [-8, 6, -9]], amb: ['#1c2c44', '#0a0806', .5], sombra: 14, hacia: [0, 5, 0] });
  piso(g, '#0d0f13', 400, { rug: .42, metal: .5 });
  const ace = mat('#3a2422', { metal: .7, rug: .45 }), osc = mat('#1b1e24', { metal: .7, rug: .4 }), horm = mat('#2b2e33', { rug: .8 });
  g.add(caja(6.4, 1.0, 5, horm, 0, .5, 0, .08), caja(7.4, .16, 6, osc, 0, 1.0, 0));
  // foso de llamas
  g.add(caja(2.4, .1, 1.6, luzm('#000', 1), 0, 1.06, 0));
  // torre de servicio (celosía)
  const tw = grupo(-3.5, 1, -1.4), geoV = new THREE.BoxGeometry(.12, 13, .12), geoH = new THREE.BoxGeometry(1.5, .09, .09), geoD = new THREE.BoxGeometry(.07, 1.85, .07);
  for (const [x, z] of [[-.7, -.7], [.7, -.7], [-.7, .7], [.7, .7]]) tw.add(malla(geoV, ace, x, 6.5, z));
  for (let i = 0; i <= 10; i++) { const y = i * 1.3;
    tw.add(malla(geoH, ace, 0, y, -.7), malla(geoH, ace, 0, y, .7), gira(malla(geoH, ace, -.7, y, 0), 0, PI / 2, 0), gira(malla(geoH, ace, .7, y, 0), 0, PI / 2, 0));
    if (i < 10) { tw.add(gira(malla(geoD, ace, 0, y + .65, .7), 0, 0, (i % 2 ? 1 : -1) * .86), gira(malla(geoD, ace, .7, y + .65, 0), (i % 2 ? 1 : -1) * .86, 0, 0)) } }
  tw.add(caja(1.8, .14, 1.8, osc, 0, 13.1, 0)); const bal = led('#ff3b2f', .09, 8); bal.position.set(0, 13.4, 0); tw.add(bal);
  for (const y of [4.2, 7.6]) tw.add(caja(2.3, .1, .3, osc, 1.7, y, 1.0), cil(.05, .05, 2.2, mat('#c9a86a', { metal: 1, rug: .3 }), 1.7, y - .2, 1.15).rotateZ(PI / 2));
  g.add(tw);
  // pararrayos lejanos y reflectores con haz
  for (const [x, z, s] of [[5.2, 3.2, 1], [-5.6, 3.6, -1], [5.8, -4.5, 1]]) {
    const ms = grupo(x, 0, z); ms.add(cil(.06, .1, 3.4, osc, 0, 1.7, 0, 10), caja(.7, .42, .16, osc, 0, 3.5, 0), caja(.6, .32, .04, luzm('#fff3dc', 9), 0, 3.5, .1));
    ms.rotation.y = Math.atan2(-x, -z); const hz = haz('#ffdcae', .16, 14, 2.6, 0, 3.5, .1); hz.rotation.x = PI / 2 + .55; ms.add(hz); g.add(ms);
  }
  // luces lejanas del horizonte
  const rr = azar(77), lm = luzm('#ffcf8a', 5), lg = new THREE.SphereGeometry(.12, 6, 4), im = new THREE.InstancedMesh(lg, lm, 60), M4 = new THREE.Matrix4();
  for (let i = 0; i < 60; i++) { const a = rr() * 6.283, r = 60 + rr() * 110; M4.setPosition(Math.cos(a) * r, .2 + rr() * (rr() < .2 ? 6 : .6), Math.sin(a) * r); im.setMatrixAt(i, M4) } im.userData.ns = 1; g.add(im);
  const co = ariane5(); co.position.y = 1.55; g.add(co);
  const fu = fuego5({ largo: 4.2 }); fu.position.y = .1; co.add(fu);
  // humo que corre por el suelo al encender
  const hp = emisor({ n: 200, tipo: 'humo', vida: 3.4, vel: [3, 10], dir: [-.25, 1, -.5], abre: 1.35, freno: .7, tam: [1.0, 4.6], caja: [1.5, .2, 1.2], col: ['#6a5a4c', '#3a3633', '#1c1b1d'], luz: [.7, .2, .03], alfa: .6, turb: .8, grav: [0, .5, 0], semilla: 44, gira: .4 });
  hp.position.y = 1.2; g.add(hp);
  const lf = foco(g, '#ff9340', 0, 0, 1.6, 1.5, 70, 1.4);
  // u(t, t0 de encendido, y de despegue)
  return { co, u: (t, t0 = 1e9, sube = 0) => { const p = cl((t - t0) / .35); co.position.y = 1.55 + sube; fu.u(t, p, t0); fu.visible = p > 0; hp.u(t, t0); hp.visible = t > t0; lf.intensity = 70 * p * (.85 + .15 * Math.sin(t * 53)); bal.enc(Math.floor(t * 1.2) % 2 === 0, 8) } };
};

// ---------- la bola de fuego del gancho (también cierra el bucle) ----------
const BOLA = { p: [2.6, -8.5, 13.5], l: [.2, 2.3, 0], fov: 37 };
const bolaFuego = (g, o = {}) => {
  luces(g, { clave: ['#ffb070', 2, [5, 8, 6]], contra: ['#4f8dff', 2.2, [-6, 3, -7]], sombra: 0 });
  const ex = explosion({ r: o.r || 3.3, semilla: o.semilla || 5 }); g.add(ex);
  const co = ariane5(); co.position.y = -5; const piv = grupo(0, 0, 0, co); piv.rotation.z = -.42; g.add(piv);
  const fu = fuego5({ largo: 5, humo: 160 }); co.add(fu);
  const vi = viento(g, { dir: [.38, -.92, 0], vel: 22, alfa: .4 });
  return { ex, piv, u: (e, t) => { ex.u(e); piv.visible = e < .05; fu.u(t, 1); vi(t); P.flash = e >= 0 && !o.sinFlash ? Math.exp(-e * 14) * .8 : 0 } };
};

// ================= PÁGINA 1 · gancho =================
plano('g1', 0, T.g2a, VUELO, (g) => {
  const B = bolaFuego(g, { sinFlash: 1 });
  return (t, d) => {
    // 0 → .55 s: cámara lenta dentro del estallido; luego REBOBINA hasta el cohete entero
    const R0 = .55, e = d < R0 ? .5 + d * .22 : mix(.5 + R0 * .22, -.06, eio(k(d, R0, T.g2a - R0 - .02)));
    B.u(e, d < R0 ? d * .2 : 3 - d * 6);
    const q = eio(k(d, R0, T.g2a - R0));
    camara([mix(BOLA.p[0], 4.5, q), mix(BOLA.p[1] + d * .5, -3, q), mix(BOLA.p[2] - d * 1.2, 17, q)], BOLA.l, mix(BOLA.fov, 44, q), -.05 * q);
    P.sacude = d < R0 ? .35 : .9; P.ca = d < R0 ? .003 : .008; P.foco = 0;
  };
});
plano('g2a', T.g2a, T.g2b, NOCHE, (g) => {
  const S = plataforma(g);
  return (t, d, u) => { S.u(t);
    // «nuevecito»: travelling pegado a la cofia, bajando; reflejos que corren
    camara([3.4 - u * 1.2, 12.4 - u * 2.6, 6.2 - u * .8], [0, 9.9 - u * 2.2, 0], 32, .07);
    P.foco = 4; P.ap = .5 };
});
plano('g2b', T.g2b, T.g3, NOCHE, (g) => {
  const S = plataforma(g);
  return (t, d, u) => { const sube = 14 * Math.pow(cl((d - .45) / 1.4), 2.2); S.u(t, T.g2b + .02, sube);
    // contrapicado a ras de suelo junto a las toberas: encendido y despegue
    camara([3.4 - u * 1.2, .9 + u * .5, 5.6 - u * .8], [0, 2.6 + sube * .55 + u * 1.6, 0], 46 - u * 4, -.04 + u * .06);
    P.sacude = .5 * cl(d / .3) + .4 * u; P.flash = Math.exp(-d * 8) * .5; P.exp = .9 };
});
plano('g3', T.g3, T.c1, VUELO, (g) => {
  luces(g, { clave: ['#ffb070', 2.4, [6, -4, 7]], contra: ['#5aa0ff', 3, [-7, 6, -6]], sombra: 0 });
  const co = ariane5(); co.position.y = -5; const piv = grupo(0, 0, 0, co); piv.rotation.z = -.1; g.add(piv);
  const fu = fuego5({ largo: 6 }); co.add(fu); const vi = viento(g, { dir: [.1, -1, 0], vel: 34 });
  return (t, d, u) => { fu.u(t, 1); vi(t);
    // la cámara sube por el fuselaje, del fuego a la cofia: «todo va perfecto»
    const y = mix(-5.5, 3.2, eio(u));
    camara([3.6 - u * 1.4, y - 1.6, 6.6 - u * 1.2], [0, y + .9, 0], 42, .05 - u * .1);
    co.position.x = .05 * ruido(t * 9, 4); P.sacude = .12 };
});

// ================= PÁGINA 2 · 37 segundos =================
plano('c1', T.c1, T.c2, VUELO, (g) => {
  luces(g, { clave: ['#ffb070', 2.4, [6, -4, 7]], contra: ['#5aa0ff', 3, [-7, 6, -6]], sombra: 0 });
  const co = ariane5(); co.position.y = -5; const piv = grupo(0, 0, 0, co); g.add(piv);
  const fu = fuego5({ largo: 6 }); co.add(fu); const vi = viento(g, { dir: [.25, -.97, 0], vel: 36 });
  const ch = emisor({ n: 120, tipo: 'chispa', vida: .8, vel: [3, 12], dir: [1, -.4, 0], abre: .9, grav: [0, -8, 0], tam: [.07, .03], col: [[12, 8, 3], 0, [4, 1, .1]], estira: 1.2, semilla: 12 }); ch.position.set(.3, -3.6, .4); piv.add(ch);
  return (t, d, u) => { fu.u(t, 1); vi(t);
    // dolly-zoom (vértigo) hacia el cohete mientras corre el cronómetro; al final se ladea
    const gi = eio(k(t, T.c2 - .5, .5)); piv.rotation.z = -.12 - gi * .5; piv.position.x = gi * .8;
    ch.u(t, T.c2 - .5); ch.visible = t > T.c2 - .5;
    dollyZoom([0, .2 - u * .6, 0], [.75, -.35, 1], mix(13, 9, u), mix(62, 22, eio(u)), mix(.12, -.06, u));
    P.sacude = .1 + gi * .8; P.ca = .0016 + gi * .004 };
});
plano('c2', T.c2, T.c3, VUELO, (g) => {
  const B = bolaFuego(g, { semilla: 9, r: 3.4 });
  return (t, d, u) => { const e = kf(d, [[0, 0], [.2, .34, eo], [1.3, .62, x => x]]); B.u(e, d * .15); B.piv.visible = false;
    // «se rompe»: estalla y se CONGELA en cámara lenta; cámara que retrocede de golpe
    camara([-2.4 + u * .5, -6.5, 12 + eo(k(d, 0, .25)) * 5], [0, .6, 0], 40, .08);
    P.sacude = 1.6 * Math.exp(-d * 4) + .15; P.ca = .012 * Math.exp(-d * 5) + .002 };
});
plano('c3', T.c3, T.c4, { cielo: ['#010402', '#03140c', '#010201'], niebla: ['#020a06', .02], bloom: [.6, .5, .95] }, (g) => {
  // «no fue un ataque»: radar de defensa: el barrido no encuentra nada, la señal de ataque se cancela
  luces(g, { clave: ['#7dffb0', .8, [3, 6, 6]], contra: ['#2d7dff', 1.6, [-6, 4, -6]], sombra: 0 });
  const con = caja(7, 1.2, 4, mat('#15181c', { metal: .8, rug: .35 }), 0, -.6, 0, .1); g.add(con);
  const R = pantalla(5, 5, 768, 2.2); R.m.rotation.x = -PI / 2 + .5; R.m.position.set(0, .55, 0); g.add(R.m);
  g.add(gira(de(malla(new THREE.TorusGeometry(2.62, .14, 12, 64), mat('#2a2f36', { metal: 1, rug: .3 })), 0, .55, 0), -PI / 2 + .5, 0, 0));
  for (let i = 0; i < 8; i++) { const l = led(i % 3 ? '#3dff9a' : '#ffb21e', .06, 5); l.position.set(-3 + i * .32, .05, 1.9); g.add(l) }
  return (t, d, u) => {
    R.pinta(Math.floor(t * 30), (c, w, hh) => { c.fillStyle = '#021208'; c.fillRect(0, 0, w, hh); c.translate(w / 2, hh / 2); c.strokeStyle = '#1f9c5c'; c.lineWidth = 3;
      for (const r of [.15, .3, .45]) { c.beginPath(); c.arc(0, 0, w * r, 0, 7); c.stroke() } for (let i = 0; i < 6; i++) { c.rotate(PI / 3); c.beginPath(); c.moveTo(0, 0); c.lineTo(w * .47, 0); c.stroke() }
      const a = t * 5; for (let i = 0; i < 40; i++) { c.strokeStyle = `rgba(80,255,160,${(1 - i / 40) * .8})`; c.lineWidth = 8; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(a - i * .02) * w * .46, Math.sin(a - i * .02) * w * .46); c.stroke() }
      c.fillStyle = '#baffd8'; c.beginPath(); c.arc(-w * .2, w * .08, 12, 0, 7); c.fill(); c.font = '800 34px "JetBrains Mono"'; c.fillText('VUELO 501', -w * .2 + 22, w * .08 + 10);
      c.setTransform(1, 0, 0, 1, 0, 0) });
    orbita([0, .7, 0], 9.5 - eo(u) * 2.2, -18 + u * 26, 38 - u * 6, 40, .05, .2); P.foco = 8; P.ap = .25; P.sacude = .5 * Math.exp(-d * 5) };
});

// ---------- la columna de 64 bits y la ranura (16 o 64 celdas) ----------
const PASO = .26;
const ranura = (g, prof = 16, o = {}) => {
  const N = 64, rr = azar(21), alto = prof * PASO;
  luces(g, { clave: ['#ffb070', 2.2, [5, 8, 7]], contra: ['#3f8dff', 2.6, [-6, 5, -7]], amb: ['#152238', '#070605', .5], sombra: 9, hacia: [0, 2, 0] });
  const pl = pcb(14, 14, { semilla: 5 }); pl.position.y = -.03; g.add(pl);
  const rz = azar(31), osc = mat('#15171b', { rug: .35, metal: .3, capa: .4 });
  for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283 + rz(), r = 2.6 + rz() * 3.6, c = chip(.5 + rz() * .9, .4 + rz() * .6, .1 + rz() * .08, ['SRI', 'BH', 'ADA', 'RAM', 'IO', 'CLK'][i % 6]); c.position.set(Math.cos(a) * r, 0, Math.sin(a) * r); c.rotation.y = Math.floor(rz() * 4) * PI / 2; g.add(c) }
  for (let i = 0; i < 10; i++) { const a = rz() * 6.283, r = 2.2 + rz() * 4; g.add(cil(.11, .11, .32, mat('#2b4a8a', { metal: .7, rug: .3 }), Math.cos(a) * r, .16, Math.sin(a) * r, 16)) }
  // zócalo: base, 4 postes, paredes de vidrio y marcas de celda
  const mt = mat('#2a2f38', { metal: 1, rug: .28 }), vid = mat('#7fd0ff', { transparent: true, opacity: .13, rug: .04, metal: .2, depthWrite: false, envMapIntensity: 2.5, side: THREE.DoubleSide });
  g.add(caja(1.3, .24, 1.3, mt, 0, .0, 0, .05));
  for (const [x, z] of [[-.3, -.3], [.3, -.3], [-.3, .3], [.3, .3]]) g.add(caja(.07, alto, .07, mt, x * 1.3, alto / 2 + .1, z * 1.3));
  for (const [x, z, ry] of [[0, -.39, 0], [-.39, 0, PI / 2], [.39, 0, PI / 2]]) { const v = caja(.72, alto, .015, vid, x, alto / 2 + .1, z); v.rotation.y = ry; v.userData.ns = 1; g.add(v) }
  const aro = caja(.98, .08, .98, luzm('#5fd4ff', 2.4), 0, alto + .14, 0); aro.userData.ns = 1;
  const hueco = caja(.6, .1, .6, luzm('#000', 1), 0, alto + .15, 0); hueco.userData.ns = 1; g.add(aro, hueco);
  const mk = luzm('#5fd4ff', 1.5); for (let i = 0; i <= prof; i += (prof > 16 ? 4 : 1)) { const m = caja(.2, .02, .02, mk, -.52, .1 + i * PASO, .4); m.userData.ns = 1; g.add(m) }
  // celdas del número
  const geo = new K.RoundedBoxGeometry(.22, .22, .22, 2, .035), im = new THREE.InstancedMesh(geo, new THREE.MeshBasicMaterial({ color: '#fff' }), N); im.userData.ns = 1; im.frustumCulled = false; g.add(im);
  const bits = [], vel = []; for (let i = 0; i < N; i++) { bits.push(rr() < .55 || i > 60 ? 1 : 0); const a = rr() * 6.283; vel.push([Math.cos(a) * (1.2 + rr() * 3.4), 1.5 + rr() * 5 + (i - prof) * .02, Math.sin(a) * (1.2 + rr() * 3.4) * .8 + .8, rr() * 9, rr() * 9]) }
  const ch = emisor({ n: 240, tipo: 'chispa', rafaga: 1, esc: .1, vida: 1.1, vel: [2, 9], dir: [0, 1, 0], abre: 1.3, grav: [0, -9, 0], tam: [.07, .025], col: [[14, 9, 3], 0, [5, 1, .1]], estira: 1.3, semilla: 17 }); ch.position.y = alto + .2; g.add(ch);
  const ch2 = emisor({ n: 160, tipo: 'chispa', rafaga: 1, esc: .06, vida: .8, vel: [2, 7], dir: [0, 1, 0], abre: 1.3, grav: [0, -9, 0], tam: [.06, .02], col: [[14, 9, 3], 0, [5, 1, .1]], estira: 1.3, semilla: 18 }); ch2.position.y = alto + .2; g.add(ch2);
  const lz = foco(g, '#ffb060', 0, 0, alto + 1, .8, 14, 1.6);
  const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), V = new THREE.Vector3(), S = new THREE.Vector3(1, 1, 1), c = new THREE.Color();
  // u(yb: altura de la base de la columna, t, {golpes: [t…] chispas, rompe: t en que se desparrama lo que sobra, error: 0..1, bien: 0..1})
  const u = (yb, t, e = {}) => {
    const rot = e.rompe ?? 1e9, a = t - rot;
    for (let i = 0; i < N; i++) {
      let x = 0, y = yb + i * PASO + .23, z = 0; E.set(0, 0, 0);
      const dentro = y < alto + .12;
      if (a > 0 && i >= prof) { const v = vel[i], dl = Math.max(0, a - (i - prof) * .006); x = v[0] * dl * .8; y = Math.max(.13, y + v[1] * dl - 6.5 * dl * dl); z = v[2] * dl * .8; if (y > .14) E.set(v[3] * dl, v[4] * dl, 0); else { x = v[0] * Math.min(dl, 1.4) * .8 + 0; z = v[2] * Math.min(dl, 1.4) * .8 } }
      V.set(x, y, z); Q.setFromEuler(E); M4.compose(V, Q, S); im.setMatrixAt(i, M4);
      const on = bits[i] ? 1 : .22;
      if (e.bien && dentro) c.setRGB(.3 * on * (1 + e.bien * 2), 3.2 * on, 1.2 * on); else if (e.error && (dentro || a > 0)) c.setRGB(4.2 * on * (.7 + .3 * Math.sin(t * 30 + i)), .35 * on, .12 * on);
      else if (dentro) c.setRGB(.5 * on, 2.6 * on, 3.6 * on); else c.setRGB(3.6 * on, 1.9 * on, .35 * on);
      im.setColorAt(i, c);
    }
    im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true;
    const gs = e.golpes || []; ch.u(t, gs[0] ?? 1e9); ch.visible = t >= (gs[0] ?? 1e9); ch2.u(t, gs[1] ?? 1e9); ch2.visible = t >= (gs[1] ?? 1e9);
    let li = 0; for (const q of gs) if (t >= q) li = Math.max(li, Math.exp(-(t - q) * 6)); lz.intensity = 30 * li;
    aro.material.color.copy(e.error ? hdr('#ff3b2f', 2 + 2 * e.error * (.6 + .4 * Math.sin(t * 25))) : e.bien ? hdr('#3dff9a', 2 + 2 * e.bien) : hdr('#5fd4ff', 2.4));
  };
  // letreros físicos junto a la columna y al zócalo
  const l64 = texto(o.l64 || '64 BITS', { f: 'mono', alto: .46, color: '#ffb21e', i: 2.2, ancla: 'i' }); const l16 = texto(o.l16 || `${prof} BITS`, { f: 'mono', alto: .46, color: '#5fd4ff', i: 2.2, ancla: 'i' });
  l16.position.set(.75, alto * .55, .3); g.add(l64, l16);
  return { u, l64, l16, alto };
};
// caída con dos rebotes: devuelve la altura de la base de la columna (0 = hasta el fondo; tope = prof celdas dentro)
const caida = (t, t0, t1, y0, tope) => {
  if (t < t1) return mix(y0, tope, ei(k(t, t0, t1 - t0)));
  const d = t - t1; if (d < .34) return tope + Math.sin(d / .34 * PI) * .9; if (d < .6) return tope + Math.sin((d - .34) / .26 * PI) * .4; return tope;
};

plano('c4', T.c4, T.k1, DENTRO, (g) => {
  const Rn = ranura(g, 16); Rn.l64.visible = false; Rn.l16.visible = false;
  const TI = T.cabia + .12;
  return (t, d, u) => {
    // macro a ras de la placa: el número cae hacia la ranura y NO CABE
    const yb = caida(t, T.c4, TI, 9, 0);
    Rn.u(yb, t, { golpes: [TI, TI + .34], rompe: TI + .6, error: cl((t - TI) / .2) });
    const q = eio(u); orbita([0, mix(yb + 2.2, 3.6, q), 0], mix(8.5, 7.4, q), mix(38, -22, u), mix(-10, 14, q), 44, .04, 0);
    P.foco = mix(8.5, 7.4, q); P.ap = .4; P.sacude = t > TI ? 1.1 * Math.exp(-(t - TI) * 3.5) + .9 * Math.exp(-Math.abs(t - TI - .34) * 8) : 0; P.flash = t > TI ? Math.exp(-(t - TI) * 12) * .22 : 0 };
});

// ---------- el cartucho de código (módulo que se saca del Ariane 4) ----------
const cartucho = (o = {}) => {
  const g = new THREE.Group(), met = mat('#1b1e25', { metal: .85, rug: .3, capa: .5 }), oro = mat('#e0b85a', { metal: 1, rug: .22 });
  g.add(caja(1.6, .34, 1.0, met, 0, 0, 0, .05));
  for (let i = 0; i < 6; i++) g.add(caja(.045, .37, .92, mat('#2c313c', { metal: .9, rug: .3 }), -.72 + i * .1, 0, 0));
  g.add(caja(.14, .14, .78, oro, .84, 0, 0)); for (let i = 0; i < 12; i++) g.add(caja(.1, .16, .03, oro, .9, 0, -.36 + i * .065));
  const ven = caja(.98, .02, .66, luzm(o.color || '#ff9d2e', 1.7), .12, .18, 0); ven.userData.ns = 1; g.add(ven);
  const t1 = texto('CÓDIGO', { alto: .3, tinta: '#1a0d00', i: 1.6, color: o.color || '#ff9d2e' }); t1.rotation.x = -PI / 2; t1.position.set(.12, .195, -.1);
  const t2 = texto(o.sub || 'ARIANE 4', { f: 'mono', alto: .13, tinta: '#1a0d00', i: 1.6, color: o.color || '#ff9d2e' }); t2.rotation.x = -PI / 2; t2.position.set(.12, .195, .2);
  const t3 = texto(`CÓDIGO · ${o.sub || 'ARIANE 4'}`, { f: 'mono', alto: .14, color: o.color || '#ff9d2e', i: 2.4 }); t3.position.set(.05, 0, .505);
  const l = led('#3dff9a', .035, 5); l.position.set(-.6, .19, .36);
  g.add(t1, t2, t3, l); g.userData = { ven, led: l, t3 };
  return g;
};

// ---------- hangar con los dos cohetes ----------
const hangar = (g) => {
  luces(g, { clave: ['#ffb070', 2.6, [6, 10, 9]], contra: ['#4f8dff', 3, [-8, 7, -9]], amb: ['#182840', '#0a0806', .45], sombra: 13, hacia: [0, 5, -2] });
  piso(g, '#0c0e12', 240, { rug: .25, metal: .65 });
  g.add(caja(60, 30, .5, mat('#10131a', { metal: .6, rug: .5 }), 0, 15, -11));
  for (const x of [-10.5, -6.5, -4.3, .1, 5.3, 8.5, 12]) { const s = caja(.14, 19, .1, luzm('#9fc8ff', 1.5), x, 10, -10.6); s.userData.ns = 1; g.add(s) }
  for (let y = 3; y < 22; y += 3.2) g.add(caja(60, .2, .3, mat('#1b2029', { metal: .8, rug: .4 }), 0, y, -10.6));
  for (const x of [-2.9, 2.7]) { const hz = haz('#bcd8ff', .07, 24, 4.5, x, 23.5, -1); g.add(hz) }
  const osc = mat('#1a1d23', { metal: .8, rug: .35 });
  const a4 = ariane4(); a4.position.set(-2.7, .3, -2); const a5 = ariane5(); a5.position.set(2.5, .5, -2); a5.rotation.y = .5;
  g.add(a4, a5, caja(2.4, .3, 2.4, osc, -2.7, .15, -2, .05), caja(3.4, .5, 2.8, osc, 2.5, .25, -2, .05));
  // escotillas iluminadas por donde sale y entra el cartucho (y = 4.6)
  const e4 = caja(.05, .62, 1.3, luzm('#ffb21e', 2.6), -2.34, 4.6, -2), e5 = caja(.05, .62, 1.3, luzm('#5fd4ff', 2.6), 1.96, 4.6, -2); e4.userData.ns = e5.userData.ns = 1; g.add(e4, e5);
  for (let i = -5; i <= 5; i++) { const s = caja(.07, .02, 26, luzm(i % 2 ? '#ffb21e' : '#5fd4ff', .9), i * 1.5 + .75, .015, 3); s.userData.ns = 1; g.add(s) }
  return { a4, a5, e4, e5 };
};

// ================= PÁGINA 3 · código viejo =================
plano('k1', T.k1, T.k2, { cielo: ['#020308', '#070b12', '#010204'], niebla: ['#05080e', .012], entorno: .9 }, (g) => {
  hangar(g);
  const ca = cartucho(); g.add(ca); const lz = foco(g, '#ffa040', 14, 0, 0, 0, 9, 1.6);
  const l4 = texto('ARIANE 4', { f: 'mono', alto: .34, color: '#ffb21e', i: 2.2, ancla: 'i' }); l4.position.set(-3.6, .95, -.5);
  const l5 = texto('ARIANE 5', { f: 'mono', alto: .34, color: '#5fd4ff', i: 2.2, ancla: 'i' }); l5.position.set(1.2, 1.3, -.3); g.add(l4, l5);
  const ch = emisor({ n: 120, tipo: 'chispa', rafaga: 1, esc: .05, vida: .7, vel: [1, 6], dir: [-1, .3, .4], abre: 1.1, grav: [0, -7, 0], tam: [.05, .02], col: [[3, 6, 12], 0, [.4, 1.5, 4]], estira: 1.2, semilla: 25 }); ch.position.set(1.9, 4.6, -2); g.add(ch);
  const TA = T.traia - .1, TB = T.codigo + .25, TC = T.anterior - .1, TD = T.k2 - .28;
  return (t, d, u) => {
    // sale del Ariane 4 (TA→TB), viaja al 5 (TB→TC) y se enchufa (TC→TD)
    const x = kf(t, [[TA, -3.1], [TB, -1.2, eo], [TC, .9, eio], [TD, 2.25, ei]]), z = -2 + 1.6 * Math.sin(PI * k(t, TB, TC - TB)) * .9, y = 4.6 + .25 * Math.sin(PI * k(t, TB, TC - TB));
    ca.position.set(x, y, z); ca.rotation.y = .5 * Math.sin(PI * k(t, TB, TC - TB)); ca.rotation.x = .12 * Math.sin(PI * k(t, TB, TC - TB)); lz.position.set(x, y + .6, z + .8);
    ch.u(t, TD); ch.visible = t >= TD;
    const q = eio(k(t, T.k1 + .3, 1.3));
    camara([mix(-.4, x * .8 + .4, q), mix(1.0, y + 1.5, q), mix(10.5, z + 6.2, q)], [mix(0, x, q), mix(4.8, y + .75, q), mix(-2, z, q)], mix(50, 36, q), mix(-.05, .04, u));
    P.foco = mix(12, 6.3, q); P.ap = .4 * q; P.sacude = t > TD ? .8 * Math.exp(-(t - TD) * 5) : 0; P.flash = t > TD ? .25 * Math.exp(-(t - TD) * 9) : 0 };
});

// bahía de aviónica donde queda enchufado el cartucho
const bahia = (g, o = {}) => {
  luces(g, { clave: ['#ffb070', 2.4, [4, 7, 6]], contra: ['#3f8dff', 2.8, [-6, 4, -6]], amb: ['#152238', '#070605', .5], sombra: 7 });
  const pl = pcb(12, 12, { semilla: 9 }); pl.position.y = -.2; g.add(pl);
  const mt = mat('#2a2f38', { metal: 1, rug: .28 }), oro = mat('#e0b85a', { metal: 1, rug: .22 });
  g.add(caja(2.0, .1, 1.3, mt, 0, -.12, 0, .03), caja(1.9, .3, .08, mt, 0, .0, .6), caja(1.9, .3, .08, mt, 0, .0, -.6), caja(.5, .62, 1.3, mt, 1.2, .14, 0, .04), caja(.08, .2, .82, oro, .96, .02, 0));
  const leds = []; for (let i = 0; i < 6; i++) { const l = led('#3dff9a', .045, 5); l.position.set(-.75 + i * .3, .19, .62); g.add(l); leds.push(l) }
  const cab = [], rz = azar(41);
  for (let i = 0; i < 5; i++) { const z0 = -.44 + i * .22, pts = [[1.45, .2, z0], [2.2, .25, z0 * 1.6], [3.2, -.1, z0 * 3.2 + rz() - .5], [4.6, -.12, z0 * 5 + rz() * 2 - 1], [6.5, -.12, z0 * 7]]; const c = cable(pts, .045, mat(['#1d2026', '#3a1d1d', '#1d2a3a'][i % 3], { rug: .45, metal: .2 })); g.add(c); cab.push(c) }
  const rz2 = azar(43); for (let i = 0; i < 14; i++) { const a = rz2() * 6.283, r = 2.8 + rz2() * 2.8, c = chip(.5 + rz2() * .8, .4 + rz2() * .5, .1, ['ADA', 'BH', 'RAM', 'IO', 'CLK', 'SRI'][i % 6]); c.position.set(Math.cos(a) * r, -.17, Math.sin(a) * r - .5); c.rotation.y = Math.floor(rz2() * 4) * PI / 2; if (Math.abs(c.position.z) > 1.2 || c.position.x < -1.6) g.add(c) }
  const pul = []; for (let i = 0; i < 10; i++) { const b = bola(.07, luzm('#3dff9a', 5)); b.userData.ns = 1; g.add(b); pul.push(b) }
  const ca = cartucho(o); g.add(ca);
  return { ca, leds, cab, u: (t, tv = 1e9, c = '#3dff9a') => { leds.forEach((l, i) => l.enc(t > tv + i * .09 ? 1 : Math.floor(t * 6 + i) % 4 === 0, 5, t > tv + i * .09 ? c : '#ffb21e'));
    pul.forEach((b, i) => { const cu = cab[i % 5].curva, ph = ((t - tv) * .9 - i * .23); b.visible = t > tv && ph > 0; if (b.visible) b.position.copy(cu.getPointAt(((ph % 1) + 1) % 1)).y += .06 }) } };
};
plano('k2', T.k2, T.v1, DENTRO, (g) => {
  const B = bahia(g);
  const R = pantalla(2.6, .8, 256, 2); R.m.position.set(-.1, 1.25, -1.5); R.m.rotation.x = -.12; g.add(R.m, caja(2.8, 1.0, .1, mat('#15171b', { metal: .8, rug: .35 }), -.1, 1.25, -1.57, .05), caja(.1, 1, .1, mat('#2a2f38', { metal: 1, rug: .3 }), -.1, .4, -1.6));
  const TP = T.probado;
  return (t, d, u) => { B.u(t, TP);
    R.pinta((t < TP ? 'a' + (Math.floor(t * 5) % 2) : 'b'), (c, w, hh) => { c.fillStyle = t < TP ? '#1a1000' : '#02170c'; c.fillRect(0, 0, w, hh); c.textAlign = 'center'; c.textBaseline = 'middle';
      if (t < TP) { c.fillStyle = '#ffb21e'; c.font = '800 96px "JetBrains Mono"'; if (Math.floor(t * 5) % 2) c.fillText('PROBANDO…', w / 2, hh / 2 + 6) }
      else { c.fillStyle = '#3dff9a'; c.font = '400 150px Anton'; c.fillText('PROBADO', w / 2 + 90, hh / 2 + 10); c.strokeStyle = '#3dff9a'; c.lineWidth = 30; c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath(); c.moveTo(60, hh * .5); c.lineTo(110, hh * .74); c.lineTo(200, hh * .24); c.stroke() } });
    // macro en órbita lenta con poco foco; golpe de zoom al aprobar
    const z = t > TP ? Math.exp(-(t - TP) * 6) : 0;
    orbita([0, .45, -.3], mix(4.7, 3.8, eio(u)) - z * .5, mix(-32, 24, u), mix(26, 17, u), 38, .03, .25);
    P.foco = mix(4.7, 3.8, eio(u)); P.ap = .5; P.sacude = z * .5 };
});

// ================= PÁGINA 4 · más rápido en horizontal =================
const dosCohetes = (g) => {
  luces(g, { clave: ['#ffb070', 2.6, [6, -3, 7]], contra: ['#5aa0ff', 3, [-7, 6, -6]], sombra: 0 });
  const mk = (R, x, y, z, rz, L) => { R.position.y = -R.userData.alto / 2; const p = grupo(x, y, z, R); p.rotation.z = rz; g.add(p); return p };
  const a5 = ariane5(), p5 = mk(a5, 0, 0, 0, -1.05), f5 = fuego5({ largo: 5.5, humo: 180 }); a5.add(f5);
  const a4 = ariane4(), p4 = mk(a4, -2.6, 5.4, -7, -.62);
  const f4 = grupo(0, 0, 0); for (let i = 0; i < 4; i++) { const a = i * PI / 2, pq = pluma(.14, 3.2, [1.6, 1.8, 2.6], [1.6, .6, .12]); pq.position.set(Math.cos(a) * .17, .1, Math.sin(a) * .17); f4.add(pq) }
  for (let i = 0; i < 4; i++) { const a = i * PI / 2 + PI / 4, pq = pluma(.15, 2.6, [2.4, 2, 1.4], [1.8, .6, .08]); pq.position.set(Math.cos(a) * .52, .05, Math.sin(a) * .52); f4.add(pq) }
  a4.add(f4);
  const vi = viento(g, { dir: [-.85, -.5, 0], vel: 34, caja: [14, 46, 14] });
  return { p5, p4, u: t => { f5.u(t, 1); f4.children.forEach(pq => pq.u(t, 1)); vi(t) } };
};
const flecha = (c, i = 3, r = .11) => { const g = new THREE.Group(), m = luzm(c, i); const s = cil(r, r, 1, m, 0, 0, 0, 16); s.geometry.rotateZ(-PI / 2); s.geometry.translate(.5, 0, 0); const p = malla(new THREE.ConeGeometry(r * 3.4, r * 8, 24), m); p.geometry.rotateZ(-PI / 2); s.userData.ns = p.userData.ns = 1; g.add(s, p);
  g.largo = L => { const Ls = Math.max(.01, L - r * 4); s.scale.x = Ls; p.position.x = Ls + r * 4; g.visible = L > .05 }; return g };
plano('v1', T.v1, T.v2, VUELO, (g) => {
  const D = dosCohetes(g);
  const l4 = texto('ARIANE 4', { f: 'mono', alto: .55, color: '#5fd4ff', i: 2 }); l4.position.set(-5.2, 9.6, -7); const l5 = texto('ARIANE 5', { f: 'mono', alto: .5, color: '#ffb21e', i: 2.2 }); l5.position.set(-2.4, -3.6, 2); g.add(l4, l5);
  return (t, d, u) => { D.u(t);
    // el 5 adelanta al 4: travelling lateral que lo persigue
    D.p5.position.x = mix(-2.5, 1.2, eio(u)); D.p4.position.x = mix(-1.2, -4.2, u); l4.position.set(D.p4.position.x + 2.6, 2.6, -7); l5.position.set(D.p5.position.x + .4, -2.5, 2);
    camara([mix(-3, 2.5, u), mix(-2.4, -1.2, u), mix(16, 13.5, u)], [mix(-1.6, .4, u), 1.2, -2], 46, mix(-.08, .05, u));
    l4.visible = false; P.sacude = .12 };
});
plano('v2', T.v2, T.n1, VUELO, (g) => {
  const D = dosCohetes(g); D.p4.position.set(-3.4, 5.2, -6);
  const f5 = flecha('#ffb21e', 3.2, .13); f5.position.set(-.4, -.9, 1.6); g.add(f5);
  const f4 = flecha('#5fd4ff', 2.6, .08); f4.position.set(-3.4, 4.3, -5.4); g.add(f4);
  const tv = texto('VELOCIDAD HORIZONTAL', { f: 'mono', alto: .4, color: '#ffb21e', i: 2.4, ancla: 'i' }); tv.position.set(-.3, -.25, 1.6); g.add(tv);
  const l4 = texto('ARIANE 4', { f: 'mono', alto: .42, color: '#5fd4ff', i: 2, ancla: 'i' }); l4.position.set(-3.4, 3.5, -5.4); g.add(l4);
  const lz = foco(g, '#ffb21e', 0, 0, 0, 0, 12, 1.6);
  return (t, d, u) => { D.u(t);
    const L = kf(t, [[T.v2, 0], [T.v2 + .25, 1.6, eo], [T.horizontal, 2.2], [T.queel, 8.5, eio], [T.n1, 10, x => x]]); f5.largo(L); f4.largo(kf(t, [[T.queel - .1, 0], [T.queel + .35, 2.3, eo]]));
    tv.visible = L > 6.2; l4.visible = t > T.queel - .1; lz.position.set(-.4 + L, -.6, 2.4); lz.intensity = 14;
    // la cámara sigue la punta de la flecha y luego abre para comparar con el Ariane 4
    const q = eio(k(t, T.horizontal, T.queel - T.horizontal)), q2 = eio(k(t, T.queel - .1, .6));
    const cx = mix(.2, 3.0, q) - q2 * 1.9;
    camara([cx + .6, mix(-1.2, .2, q2), mix(9, 12.5, q) + q2 * 3.5], [cx, mix(-.2, 1.6, q2), 0], 46, mix(.05, -.03, q));
    P.sacude = .1 };
});
plano('n1', T.n1, T.m1, DENTRO, (g) => {
  // «más grande de lo esperado»: el medidor sube, pasa la marca y revienta su tubo
  luces(g, { clave: ['#ffb070', 2.3, [5, 8, 7]], contra: ['#3f8dff', 2.8, [-6, 5, -7]], amb: ['#152238', '#070605', .5], sombra: 9, hacia: [0, 3, 0] });
  const pl = pcb(16, 16, { semilla: 13 }); pl.position.y = -.03; g.add(pl);
  const rz = azar(51); for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283 + rz(), r = 2.4 + rz() * 4, c = chip(.5 + rz() * .9, .4 + rz() * .6, .1 + rz() * .08, ['SRI', 'BH', 'ADA', 'RAM', 'IO', 'CLK'][i % 6]); c.position.set(Math.cos(a) * r, 0, Math.sin(a) * r); c.rotation.y = Math.floor(rz() * 4) * PI / 2; g.add(c) }
  const mt = mat('#2a2f38', { metal: 1, rug: .28 }), HT = 6.2, YE = 3.6;
  g.add(cil(.95, 1.1, .5, mt, 0, .25, 0, 48), cil(.62, .62, .12, mat('#e0b85a', { metal: 1, rug: .22 }), 0, .56, 0, 48));
  const tubo = cil(.56, .56, HT, mat('#9fd8ff', { transparent: true, opacity: .16, rug: .03, metal: .2, depthWrite: false, envMapIntensity: 3, side: THREE.DoubleSide }), 0, .6 + HT / 2, 0, 48, true); tubo.userData.ns = 1; g.add(tubo);
  const tapa = cil(.64, .64, .22, mt, 0, .6 + HT + .11, 0, 48); g.add(tapa);
  const b1 = cil(.42, .42, 1, luzm('#ffb21e', 2.2), 0, .6, 0, 32), b2 = cil(.42, .42, 1, luzm('#ff3b2f', 3), 0, .6 + YE, 0, 32); b1.geometry.translate(0, .5, 0); b2.geometry.translate(0, .5, 0); b1.userData.ns = b2.userData.ns = 1; g.add(b1, b2);
  const aro = malla(new THREE.TorusGeometry(.66, .04, 10, 48), luzm('#5fd4ff', 3), 0, .6 + YE, 0); aro.rotation.x = PI / 2; aro.userData.ns = 1; g.add(aro);
  const le = texto('ESPERADO', { f: 'mono', alto: .34, color: '#5fd4ff', i: 2.4, ancla: 'd' }); le.position.set(-1.0, .6 + YE, .3); const lin = caja(.5, .035, .035, luzm('#5fd4ff', 3), -.75, .6 + YE, .3); lin.userData.ns = 1; g.add(le, lin);
  for (let i = 0; i <= 12; i++) { const m = caja(i % 4 ? .12 : .22, .02, .02, luzm('#8aa0b8', 1.2), .72, .6 + i * HT / 12, .3); m.userData.ns = 1; g.add(m) }
  const R = pantalla(1.7, .5, 200, 2.2); R.m.position.set(0, .27, 1.06); R.m.rotation.x = -.1; g.add(R.m);
  const vid = emisor({ n: 150, tipo: 'chispa', rafaga: 1, esc: .05, vida: 1.6, vel: [2, 9], dir: [0, 1, 0], abre: 1.5, grav: [0, -8, 0], tam: [.09, .04], col: [[3, 5, 8], 0, [.6, 1.2, 3]], estira: .6, semilla: 71 }); vid.position.y = .6 + HT; g.add(vid);
  const chs = emisor({ n: 150, tipo: 'chispa', rafaga: 1, esc: .1, vida: 1.2, vel: [3, 10], dir: [0, 1, 0], abre: 1.2, grav: [0, -9, 0], tam: [.07, .025], col: [[14, 6, 2], 0, [5, 1, .1]], estira: 1.2, semilla: 72 }); chs.position.y = .6 + HT; g.add(chs);
  const lz = foco(g, '#ffb21e', 10, 0, 2, 1.4, 12, 1.6);
  const TR = T.delo + .12;
  return (t, d, u) => {
    const hg = kf(t, [[T.n1 + .1, .2], [T.mas2 + .05, YE, eio], [TR, HT, ei], [T.esperado + .9, 15, eo]]);
    b1.scale.y = Math.min(hg, YE); b2.visible = hg > YE; b2.scale.y = Math.max(.01, hg - YE);
    const a = t - TR; tubo.visible = a < 0; tapa.visible = true; if (a > 0) { tapa.position.set(a * 1.8, .6 + HT + .11 + a * 7 - a * a * 7, a * 1.1); tapa.rotation.set(a * 7, 0, a * 5) }
    vid.u(t, TR); vid.visible = a > 0; chs.u(t, TR); chs.visible = a > 0; lz.position.y = Math.min(hg, 9) + .6; lz.color.set(hg > YE ? '#ff3b2f' : '#ffb21e'); lz.intensity = hg > YE ? 22 : 10;
    aro.material.color.copy(hdr(hg > YE ? '#ff3b2f' : '#5fd4ff', hg > YE ? 3 + 2 * Math.sin(t * 26) : 3));
    const val = Math.round(hg / YE * 32767 * (hg > YE ? 1 + (hg - YE) * .9 : 1));
    R.pinta(val, (c, w, hh) => { c.fillStyle = hg > YE ? '#1c0403' : '#140c00'; c.fillRect(0, 0, w, hh); c.fillStyle = hg > YE ? '#ff5a4a' : '#ffb21e'; c.font = '800 130px "JetBrains Mono"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(val.toLocaleString('es-MX').replace(/,/g, ' '), w / 2, hh / 2 + 8) });
    // la cámara sube con la punta de la barra
    const cy = Math.min(mix(1.4, hg + .4, eio(k(d, .2, 1))), 7.6);
    orbita([0, cy, 0], mix(6.2, 9.5, eio(u)), mix(28, -14, u), mix(4, -6, u), 44, mix(.05, -.04, u));
    P.foco = mix(6.2, 9.5, eio(u)); P.ap = .35; P.sacude = a > 0 ? Math.exp(-a * 4) * 1.1 : .25 * cl((hg - YE) / 2.6); P.flash = a > 0 ? Math.exp(-a * 12) * .2 : 0 };
});

// ---------- la computadora de guía (SRI): caja de aviónica con tapa de vidrio; se ve la placa por dentro ----------
const sri = (nombre, o = {}) => {
  const g = new THREE.Group(), mt = mat('#2b3038', { metal: .85, rug: .34 }), osc = mat('#191c22', { metal: .8, rug: .4 });
  g.add(caja(2.7, .12, 1.9, mt, 0, .06, 0, .03), caja(2.7, .86, .09, mt, 0, .53, .9), caja(2.7, .86, .09, mt, 0, .53, -.9), caja(.09, .86, 1.9, mt, -1.3, .53, 0), caja(.09, .86, 1.9, mt, 1.3, .53, 0));
  for (let i = 0; i < 9; i++) g.add(caja(.05, .7, .12, osc, -1.37, .53, -.72 + i * .18), caja(.05, .7, .12, osc, 1.37, .53, -.72 + i * .18));
  const lid = caja(2.56, .04, 1.76, mat('#9fc8ff', { transparent: true, opacity: .12, rug: .04, metal: .2, depthWrite: false, envMapIntensity: 2.5 }), 0, .95, 0); lid.userData.ns = 1; g.add(lid);
  for (const [x, z] of [[-1.2, -.8], [1.2, -.8], [-1.2, .8], [1.2, .8]]) g.add(cil(.05, .05, .05, mat('#c8ccd4', { metal: 1, rug: .2 }), x, .98, z, 12));
  const pl = pcb(2.46, 1.66, { semilla: o.semilla || 7, ei: 1.8 }); pl.position.y = .16; g.add(pl);
  const cpu = chip(.62, .62, .1, 'CPU'); cpu.position.set(-.55, .18, -.15); const ds = disipador(.5, .5, .22, 7); ds.position.set(-.55, .32, -.15); g.add(cpu, ds);
  for (let i = 0; i < 3; i++) { const c = chip(.5, .22, .08, 'RAM'); c.position.set(-.6 + i * .0, .18, .38 + i * .0); c.position.x = -.95 + i * .56; c.position.z = .55; g.add(c) }
  for (let i = 0; i < 5; i++) g.add(cil(.06, .06, .2, mat('#2b4a8a', { metal: .7, rug: .3 }), .1 + i * .17, .28, -.62, 14));
  // el cartucho de código, en chico, enchufado dentro
  const ca = cartucho(); ca.scale.setScalar(.56); ca.position.set(.62, .34, .12); g.add(ca);
  // frente: placa con nombre, leds, pantalla y conectores
  const nm = texto(nombre, { alto: .3, color: '#e8eef8', i: 1.3, ancla: 'i' }); nm.position.set(-1.18, .7, .95); g.add(nm);
  const leds = []; for (let i = 0; i < 5; i++) { const l = led('#3dff9a', .04, 5); l.position.set(.25 + i * .2, .76, .955); g.add(l); leds.push(l) }
  const scr = pantalla(1.05, .26, 128, 2); scr.m.position.set(.67, .47, .951); g.add(scr.m);
  for (let i = 0; i < 3; i++) g.add(gira(cil(.09, .09, .12, mat('#c9a86a', { metal: 1, rug: .25 }), -1.0 + i * .3, .34, .96, 16), PI / 2, 0, 0));
  const li = new THREE.PointLight('#38ffd0', 2.5, 4, 1.6); li.position.set(0, .7, 0); g.add(li);
  // vida(v, t): v = 1 funcionando … 0 detenido (apagado en cascada); rojo = parpadeo del led de falla
  g.vida = (v, t, txt) => {
    pl.userData.m.emissiveIntensity = 1.8 * cl(v * 1.4 - .2) + .03; li.intensity = 2.5 * v; ca.userData.ven.material.color.copy(hdr('#ff9d2e', .12 + 1.6 * cl(v * 2)));
    leds.forEach((l, i) => { const on = v > (i + .5) / 5; if (on) l.enc(Math.floor(t * 7 + i * 1.7) % 5 !== 0, 5); else if (i === 0) l.enc(Math.floor(t * 3) % 2 === 0, 7, '#ff3b2f'); else l.enc(0) });
    const s = txt || (v > .5 ? 'GUIADO OK' : 'DETENIDO');
    scr.pinta(s + (v > .5 ? 1 : Math.floor(t * 3) % 2), (c, w, hh) => { c.fillStyle = v > .5 ? '#02170c' : '#1c0403'; c.fillRect(0, 0, w, hh); if (v > .5 || Math.floor(t * 3) % 2 === 0) { c.fillStyle = v > .5 ? '#3dff9a' : '#ff5a4a'; c.font = '800 78px "JetBrains Mono"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(s, w / 2, hh / 2 + 5) } });
  };
  g.vida(1, 0);
  return g;
};
// compartimento de equipos del cohete: estante con cables y costillas del fuselaje al fondo
const compartimento = (g, o = {}) => {
  luces(g, { clave: ['#ffb070', 2.6, [5, 7, 7]], contra: ['#3f8dff', 3, [-6, 4, -6]], amb: ['#152238', '#070605', .5], sombra: 8, hacia: [0, .5, 0] });
  const mt = mat('#1d2128', { metal: .85, rug: .4 });
  g.add(caja(16, .2, 6, mt, 0, -.1, 0, .04));
  for (let i = -4; i <= 4; i++) g.add(caja(.25, 14, .5, mat('#23272f', { metal: .8, rug: .45 }), i * 2.2, 3, -3.4));
  for (let y = -2; y < 10; y += 2.4) g.add(caja(22, .3, .3, mat('#2a2f38', { metal: .9, rug: .35 }), 0, y, -3.2));
  g.add(caja(26, 16, .2, mat('#0d1016', { metal: .5, rug: .6 }), 0, 3, -3.8));
  const rz = azar(o.semilla || 81); for (let i = 0; i < 7; i++) { const z = -1.6 - rz() * 1, y0 = 1.6 + rz() * 3; g.add(cable([[-9, y0, z], [-4, y0 - .6 - rz(), z + .2], [0, y0 - .2, z], [4, y0 - .8 - rz(), z + .2], [9, y0, z]], .05 + rz() * .04, mat(['#15171c', '#3a1d1d', '#1d2a3a', '#3a321d'][i % 4], { rug: .5 }), 60)) }
  for (let i = 0; i < 6; i++) { const l = led(i % 2 ? '#ffb21e' : '#5fd4ff', .05, 4); l.position.set(-6 + i * 2.4, 4.6, -3.0); g.add(l) }
};

// ================= PÁGINA 5 · el número grande en un espacio pequeño =================
plano('m1', T.m1, T.m2, DENTRO, (g) => {
  compartimento(g); const S = sri('SRI 1'); g.add(S);
  const cb = cable([[1.35, .4, .3], [2.4, .3, .6], [3.6, .1, .2], [6, .1, .8]], .07); g.add(cb);
  return (t, d, u) => { S.vida(1, t);
    // «la computadora»: órbita que cae en picada hacia la tapa de vidrio
    orbita([0, .55, 0], mix(8.4, 5.4, eio(u)), mix(-34, 16, u), mix(16, 44, eio(u)), 40, mix(.06, -.03, u), 0);
    P.foco = mix(8.4, 5.4, eio(u)); P.ap = .4 };
});
plano('m2', T.m2, T.a1, DENTRO, (g) => {
  const Rn = ranura(g, 16); Rn.l64.position.set(.75, 8.5, .3);
  const TI = T.pequeno + .05;
  return (t, d, u) => {
    const yb = caida(t, T.m2 - .3, TI, 9.5, 0); Rn.l64.position.y = Math.max(yb + 9, 6.2);
    Rn.u(yb, t, { golpes: [TI, TI + .34], rompe: TI + .6, error: cl((t - TI) / .2) });
    // de arriba (64 bits) baja a la ranura (16 bits) y recibe el golpe de frente
    const q = eio(k(t, T.m2, T.espacio - T.m2 + .3));
    orbita([1.1, mix(yb + 9, 3.2, q), 0], mix(10, 9.4, q), mix(-20, 14, u), mix(-6, 9, q), 46, mix(-.04, .04, u), 0);
    P.foco = 9.6; P.ap = .3; P.sacude = t > TI ? 1.2 * Math.exp(-(t - TI) * 3.5) + .9 * Math.exp(-Math.abs(t - TI - .34) * 8) : 0; P.flash = t > TI ? Math.exp(-(t - TI) * 12) * .2 : 0 };
});

// ================= PÁGINA 6 · garrafón en un vaso =================
plano('a1', T.a1, T.a2, { cielo: ['#020308', '#0a1320', '#010204'], niebla: ['#04080e', .02], entorno: 1.1, bloom: [.4, .5, 1] }, (g) => {
  luces(g, { clave: ['#ffc08a', 2.8, [5, 8, 6]], contra: ['#4f9dff', 3.4, [-6, 5, -7]], amb: ['#1a2a44', '#080605', .55], sombra: 7, hacia: [0, 2, 0] });
  const mesa = caja(14, .3, 9, mat('#14161b', { metal: .7, rug: .22 }), 0, -.15, 0, .05); g.add(mesa);
  const agua = (op = .78) => mat('#3f9dff', { transparent: true, opacity: op, rug: .05, metal: 0, envMapIntensity: .9, emis: '#1463c8', ei: 1.3, depthWrite: false });
  // vaso (r .5, alto 1.5) y su agua
  const VH = 1.5, VR = .5;
  const vaso = torno([[0, .0], [VR * .86, .0], [VR, VH], [VR - .035, VH], [VR * .82, .07], [0, .07]], mat('#cfe6ff', { transparent: true, opacity: .22, rug: .02, metal: .15, envMapIntensity: 3, depthWrite: false, side: THREE.DoubleSide }), 48); vaso.userData.ns = 1; vaso.renderOrder = 3; g.add(vaso);
  const niv = cil(VR * .93, VR * .8, 1, agua(.82), 0, .08, 0, 40); niv.geometry.translate(0, .5, 0); niv.userData.ns = 1; niv.renderOrder = 2; g.add(niv);
  const cort = cil(VR + .03, VR * .9 + .03, VH, agua(.5), 0, VH / 2, 0, 40, true); cort.userData.ns = 1; cort.renderOrder = 4; g.add(cort);
  const charco = cil(1, 1, .03, mat('#1d5fae', { transparent: true, opacity: .55, rug: .03, metal: .3, envMapIntensity: 2, depthWrite: false }), 0, .02, 0, 48); charco.userData.ns = 1; g.add(charco);
  // garrafón (20 L) en un pivote: se inclina y vacía
  const PV = [-1.15, 5.1, 0], gar = grupo(...PV), gm = mat('#2f86e0', { transparent: true, opacity: .5, rug: .06, metal: .1, envMapIntensity: 2.6, emis: '#0a2a66', ei: .5, depthWrite: false, side: THREE.DoubleSide });
  const perfil = [[0, 0], [1.02, 0], [1.1, .12], [1.1, .7], [1.04, .78], [1.1, .86], [1.1, 1.5], [1.04, 1.58], [1.1, 1.66], [1.1, 2.3], [.95, 2.7], [.5, 3.0], [.3, 3.12], [.27, 3.5], [.31, 3.52], [.31, 3.6], [.22, 3.6]];
  const cuerpo = torno(perfil, gm, 48); cuerpo.position.y = -3.6; cuerpo.userData.ns = 1; cuerpo.renderOrder = 3; gar.add(cuerpo);
  const dentro = torno(perfil.slice(0, 12).map(p => [p[0] * .93, p[1] * .96 + .05]), agua(.6), 40); dentro.position.y = -3.6; dentro.userData.ns = 1; dentro.renderOrder = 2; gar.add(dentro);
  g.add(gar);
  // chorro: tubo en parábola de la boca al vaso; se revela con drawRange
  const pts = []; for (let i = 0; i <= 24; i++) { const s = i / 24; pts.push(new THREE.Vector3(mix(-.86, -.05, Math.pow(s, .62)), mix(4.92, 1.2, s * s * .75 + s * .25), 0)) }
  const cu = new THREE.CatmullRomCurve3(pts), SEG = 60, cho = malla(new THREE.TubeGeometry(cu, SEG, .16, 14, false), agua(.8)); cho.userData.ns = 1; cho.renderOrder = 4; g.add(cho);
  const sal = emisor({ n: 150, tipo: 'agua', vida: .75, vel: [1.5, 4.2], dir: [0, 1, 0], abre: 1.0, grav: [0, -11, 0], tam: [.075, .04], caja: [.5, .05, .5], col: [[.25, .6, 1.1], [.8, 1.2, 1.7], [1.5, 1.7, 2]], semilla: 91, gira: 0 }); sal.position.set(0, VH, 0); g.add(sal);
  const got = emisor({ n: 120, tipo: 'agua', vida: .6, vel: [.2, 1.4], dir: [0, -1, 0], abre: .5, grav: [0, -9, 0], tam: [.09, .06], caja: [.3, .2, .3], col: [[.25, .6, 1.1], [.8, 1.2, 1.7], [1.5, 1.7, 2]], semilla: 92, gira: 0 }); got.position.set(-.3, 3.2, 0); g.add(got);
  const lg = texto('NÚMERO GRANDE', { f: 'mono', alto: .3, color: '#ffb21e', i: 2.2, ancla: 'i' }); lg.position.set(-2.55, 6.3, .2); const lv = texto('ESPACIO PEQUEÑO', { f: 'mono', alto: .2, color: '#5fd4ff', i: 2.2, ancla: 'd' }); lv.position.set(-.66, .5, .5); g.add(lg, lv);
  const TV = T.vaciar, TC = T.garrafon, TLL = T.vaso + .1, TD = T.desborda;
  return (t, d, u) => {
    const inc = kf(t, [[TV - .1, .25], [TC, 1.95, eio], [T.a2, 2.15, x => x]]); gar.rotation.z = -inc; gar.position.x = PV[0] - .0; 
    const pc = eo(k(t, TC - .1, .42)); cho.visible = pc > 0; cho.geometry.setDrawRange(0, Math.floor(pc * SEG) * 14 * 6);
    const lv_ = kf(t, [[TC + .3, .0], [TLL + .25, VH - .1, x => x]]); niv.scale.y = Math.max(.01, lv_); niv.visible = lv_ > .01;
    const od = k(t, TD - .1, .5); cort.visible = od > 0; cort.scale.y = Math.max(.01, eo(od)); cort.position.y = VH - VH * eo(od) / 2;
    const cr = kf(t, [[TD + .1, .01], [T.a2 + .3, 1.9, eo]]); charco.scale.set(cr, 1, cr * .9); charco.visible = t > TD + .1;
    sal.u(t, TLL - .1); sal.visible = t > TLL - .1; got.u(t, TC + .2); got.visible = t > TC + .2; lv.visible = t > T.enun; lg.visible = t > T.a1 + .3;
    // del garrafón baja con el chorro hasta quedar a ras de mesa frente al vaso que se desborda
    const q = eio(k(t, TC + .1, TLL - TC)), q2 = eio(k(t, TD - .2, .8));
    camara([mix(1.2, 2.6, q) - q2 * .9, mix(4.6, 1.6, q) - q2 * .5, mix(9.6, 5.6, q) - q2 * .9], [mix(-1.0, .1, q), mix(3.9, 1.3, q) - q2 * .2, 0], mix(42, 38, q), mix(.06, -.04, q));
    P.foco = mix(8.3, 5.9, q) - q2; P.ap = .35; P.sacude = t > TD ? .5 * Math.exp(-(t - TD) * 4) : 0 };
});
plano('a2', T.a2, T.s1, DENTRO, (g) => {
  compartimento(g); const S = sri('SRI 1'); g.add(S);
  const lz = foco(g, '#ff3b2f', 0, 0, 1.6, 1.6, 8, 1.6);
  const ch = emisor({ n: 90, tipo: 'chispa', rafaga: 1, esc: .2, vida: .9, vel: [1, 5], dir: [0, 1, .4], abre: 1.1, grav: [0, -8, 0], tam: [.05, .02], col: [[12, 7, 2], 0, [4, 1, .1]], estira: 1.2, semilla: 95 }); ch.position.set(.6, .95, .2); g.add(ch);
  const TD = T.detuvo + .05;
  return (t, d, u) => { const v = 1 - eo(k(t, TD, .55)); S.vida(v, t, v > .5 ? 'GUIADO OK' : 'DETENIDO');
    ch.u(t, TD); ch.visible = t >= TD; lz.intensity = v < .5 ? (Math.floor(t * 3) % 2 === 0 ? 9 : 0) : 0;
    // travelling de retroceso; al detenerse, golpe y la luz se va (solo queda el led rojo)
    const z = t > TD ? Math.exp(-(t - TD) * 5) : 0;
    orbita([0, .55, 0], mix(5.2, 7.2, eio(u)) - z * .3, mix(22, -20, u), mix(34, 18, eio(u)), 40, mix(-.04, .05, u), 0);
    P.foco = mix(5.2, 7.2, eio(u)); P.ap = .4; P.sacude = z * .9; P.exp = mix(.8, 1, v); P.tinte = v < .5 ? [1.1, .82, .82] : [1, 1, 1] };
});

// ================= PÁGINA 7 · la segunda computadora =================
// bastidor con los dos SRI (1 arriba, 2 abajo) y el interruptor de cuchilla que conmuta al respaldo
const bastidor = (g) => {
  compartimento(g, { semilla: 83 });
  const mt = mat('#2a2f38', { metal: 1, rug: .3 }), oro = mat('#e0b85a', { metal: 1, rug: .22 });
  for (const [x, z] of [[-1.6, -1.05], [1.6, -1.05], [-1.6, 1.05], [1.6, 1.05]]) g.add(caja(.12, 4.3, .12, mt, x, 2.05, z));
  g.add(caja(3.4, .08, 2.3, mt, 0, 1.96, 0));
  const s1 = sri('SRI 1', { semilla: 7 }); const s2 = sri('SRI 2', { semilla: 7 }); s2.position.y = 2.0; g.add(s1, s2);
  // interruptor: base a la derecha, cuchilla que apunta arriba (1) o abajo (2)
  const ix = grupo(2.25, 1.75, 1.0); ix.add(caja(.5, 1.7, .1, mat('#15171b', { rug: .5 }), 0, 0, -.06, .03), caja(.16, .16, .14, oro, 0, .66, .04), caja(.16, .16, .14, oro, 0, -.66, .04), cil(.07, .07, .2, oro, 0, 0, .05, 16).rotateX(PI / 2));
  const cu = grupo(0, 0, .12); cu.add(caja(.07, .74, .03, oro, 0, .37, 0), cil(.07, .07, .34, mat('#c8102e', { rug: .4 }), 0, .78, .12, 14).rotateX(PI / 2)); ix.add(cu); g.add(ix);
  const t1 = texto('1', { f: 'mono', alto: .2, color: '#ffb21e', i: 2 }); t1.position.set(.36, -.66, .0); const t2 = texto('2', { f: 'mono', alto: .2, color: '#3dff9a', i: 2 }); t2.position.set(.36, .66, 0); ix.add(t1, t2);
  const ch = emisor({ n: 110, tipo: 'chispa', rafaga: 1, esc: .1, vida: .8, vel: [1, 6], dir: [0, 0, 1], abre: 1.3, grav: [0, -8, 0], tam: [.05, .02], col: [[5, 9, 14], 0, [1, 2, 5]], estira: 1.2, semilla: 85 }); ch.position.set(2.25, 2.4, 1.2); g.add(ch);
  // u(t, v1, v2, tx = momento en que conmuta)
  return { s1, s2, u: (t, v1, v2, tx = 1e9, txt2) => { s1.vida(v1, t); s2.vida(v2, t, txt2); cu.rotation.z = PI * (1 - eb(k(t, tx, .28))); ch.u(t, tx + .2); ch.visible = t >= tx + .2 } };
};
plano('s1', T.s1, T.s2, DENTRO, (g) => {
  const B = bastidor(g); const TX = T.porsi + .15, TS = T.segunda - .05;
  return (t, d, u) => { const v2 = eo(k(t, TS, .5)); B.u(t, 0, v2, TX, v2 < .5 ? 'EN ESPERA' : undefined);
    // del SRI 1 muerto baja al SRI 2, que enciende; luego abre para ver el interruptor
    const q = eio(k(t, TS - .5, .9)), q2 = eio(k(t, TX - .4, .9));
    orbita([mix(0, .5, q2), mix(.6, 2.6, q) - q2 * .9, 0], mix(6.2, 5.6, q) + q2 * 3.2, mix(-22, 8, u) + q2 * 14, mix(10, 16, q), 40, mix(.05, -.03, u), 0);
    P.foco = mix(6.2, 5.6, q) + q2 * 3.2; P.ap = .35; P.sacude = t > TX + .2 ? .6 * Math.exp(-(t - TX - .2) * 5) : 0; P.exp = mix(.85, 1, q) };
});
plano('s2', T.s2, T.s3, { ...DENTRO, bloom: [.7, .55, .95] }, (g) => {
  const B = bastidor(g);
  const a = texto('PUES', { alto: .95, color: '#ff1a0e', i: 1.7 }), b = texto('NO.', { alto: 1.6, color: '#ff1a0e', i: 1.9 }); a.position.set(-.1, 4.0, 2.3); b.position.set(-.1, 2.55, 2.3); g.add(a, b);
  const lz = foco(g, '#ff2a1a', 40, 0, 3.2, 3.4, 14, 1.4);
  return (t, d, u) => { B.u(t, 0, 1, T.s2 - 2);
    b.visible = t >= T.no - .04; const z = Math.exp(-d * 9), z2 = t >= T.no - .04 ? Math.exp(-(t - T.no + .04) * 9) : 0;
    a.scale.setScalar(1 + z * .5); b.scale.setScalar(1 + z2 * .6); lz.intensity = 30 + 40 * (z + z2);
    // golpe: empujón de cámara y congelado
    camara([.3 * (1 - eo(u)), 3.0, 9.6 - eo(k(d, 0, .3)) * 1.2 - u * .3], [-.1, 3.1, 2.3], 44, .02 - z2 * .05);
    P.sacude = 1.3 * (z + z2); P.ca = .002 + .008 * (z + z2); P.tinte = [1.12, .86, .86]; P.vin = .8 };
});
plano('s3', T.s3, T.e1, DENTRO, (g) => {
  const B = bastidor(g); const TD = T.sedetuvo + .3;
  const lm = texto('EL MISMO CÓDIGO', { f: 'mono', alto: .15, color: '#ffb21e', i: 2.6 }); lm.rotation.x = -PI / 2; lm.position.set(.5, 3.0, .72); g.add(lm);
  const lz = foco(g, '#ff3b2f', 0, 0, 2.4, 2.4, 9, 1.6);
  return (t, d, u) => { const v = 1 - eo(k(t, TD, .5)); B.u(t, 0, v, T.s3 - 3);
    lm.visible = false; lz.intensity = v < .5 ? (Math.floor(t * 3) % 2 ? 8 : 0) : 0;
    // picada sobre el SRI 2: adentro está el mismo cartucho; se apaga y la cámara abre a los dos muertos
    const q = eio(k(t, T.s3, T.codigo3 - T.s3)), q2 = eio(k(t, TD - .1, 1.2)), z = t > TD ? Math.exp(-(t - TD) * 5) : 0;
    orbita([mix(0, .55, q) * (1 - q2), mix(2.6, 2.7, q) - q2 * 1.1, mix(0, .1, q)], mix(5.6, 2.9, q) + q2 * 5.6, mix(8, -6, u), mix(18, 62, q) - q2 * 50, 40, mix(-.03, .04, u), 0);
    P.foco = mix(5.6, 2.9, q) + q2 * 5.4; P.ap = .4; P.sacude = z * .9; P.exp = mix(1.15, 1, v); P.tinte = v < .5 ? [1.1, .82, .82] : [1, 1, 1] };
});

// ================= PÁGINA 8 · el mensaje de error =================
const paquete = (txt, c, tinta) => { const g = new THREE.Group(); const b = caja(1.1, .5, .6, luzm(c, .85), 0, 0, 0, .08); b.userData.ns = 1; g.add(b);
  const largo = txt.length > 6, mk = () => texto(txt, { alto: largo ? .15 : .34, tinta, color: '#fff', i: tinta === '#fff' ? 2.2 : 1, f: largo ? 'mono' : 'anton' });
  for (const [z, ry] of [[.31, 0], [-.31, PI]]) { const tx = mk(); tx.position.z = z; tx.rotation.y = ry; g.add(tx) }
  const tt = mk(); tt.rotation.x = -PI / 2; tt.position.y = .26; g.add(tt);
  const l = new THREE.PointLight(c, 14, 9, 1.5); l.position.y = .5; g.add(l); return g };
plano('e1', T.e1, T.e2, DENTRO, (g) => {
  compartimento(g, { semilla: 87 }); const S = sri('SRI 2'); g.add(S);
  // el cable de datos sale del SRI y corre por el túnel del fuselaje (anillos)
  const pts = [[1.35, .4, .3], [2.6, .35, .7], [4, .5, .2]]; for (let i = 1; i <= 14; i++) pts.push([4 + i * 4, .9 + Math.sin(i * 1.3) * .5, Math.sin(i * .9) * .8]);
  const cb = cable(pts, .09, mat('#20242b', { metal: .5, rug: .4 }), 240); g.add(cb);
  const am = mat('#2a2f38', { metal: 1, rug: .3 }); for (let i = 0; i < 14; i++) { const r = malla(new THREE.TorusGeometry(2.6, .14, 10, 40), am, 7 + i * 4, 1.2, 0); r.rotation.y = PI / 2; g.add(r); const l = led(i % 2 ? '#ff3b2f' : '#5fd4ff', .07, 4); l.position.set(7 + i * 4, 3.7, 0); g.add(l) }
  const pq = paquete('ERROR', '#e01208', '#fff'); g.add(pq);
  const est = emisor({ n: 90, tipo: 'chispa', vida: .5, vel: [2, 7], dir: [-1, 0, 0], abre: .5, tam: [.05, .02], col: [[14, 3, 1.5], 0, [4, .5, .1]], estira: 1.4, semilla: 97 }); pq.add(est);
  const TM = T.mando, V = new THREE.Vector3(), V2 = new THREE.Vector3();
  return (t, d, u) => { S.vida(0, t);
    const w = kf(t, [[TM, 0], [TM + .5, .05, eo], [T.e2 + .1, .92, x => x * x * .6 + x * .4]]);
    pq.visible = t >= TM; cb.curva.getPointAt(w, V); cb.curva.getTangentAt(w, V2); pq.position.copy(V).y += .38; pq.rotation.y = -Math.atan2(V2.z, V2.x); pq.rotation.z = Math.atan2(V2.y, Math.hypot(V2.x, V2.z)); est.u(t, TM); est.visible = w > .03;
    // primero el SRI detenido; cuando sale el paquete la cámara lo persigue por el túnel
    const q = eio(k(t, TM - .15, .8));
    const c0 = [mix(-1.6, 1.2, k(d, 0, 2)), 1.7, 5.6], c1 = [V.x - 3.4 + u * 1.2, V.y + 1.25, V.z + 2.3];
    camara(c0.map((v, i) => mix(v, c1[i], q)), [mix(.3, V.x - .2, q), mix(.55, V.y + .3, q), mix(0, V.z, q)], mix(40, 52, q), mix(.04, -.08, q));
    P.foco = mix(5.6, 4.2, q); P.ap = .35; P.sacude = .25 * q + (t > TM ? Math.exp(-(t - TM) * 6) : 0); P.tinte = [1.06, .9, .9] };
});
plano('e2', T.e2, T.e3, DENTRO, (g) => {
  // la computadora de vuelo: el paquete rojo cruza el lector y sale marcado como «DATOS DE VUELO»
  luces(g, { clave: ['#ffb070', 2.3, [5, 8, 7]], contra: ['#3f8dff', 2.8, [-6, 5, -7]], amb: ['#152238', '#070605', .5], sombra: 9 });
  const pl = pcb(18, 12, { semilla: 23 }); pl.position.y = -.03; g.add(pl);
  const mt = mat('#2a2f38', { metal: 1, rug: .28 }), oro = mat('#e0b85a', { metal: 1, rug: .22 });
  g.add(caja(11, .08, .12, oro, -.5, .05, .34), caja(11, .08, .12, oro, -.5, .05, -.34));
  g.add(caja(.2, 1.9, .2, mt, 0, .95, .75), caja(.2, 1.9, .2, mt, 0, .95, -.75), caja(.3, .24, 1.9, mt, 0, 1.95, 0, .05));
  const laser = caja(.03, 1.75, 1.3, new THREE.MeshBasicMaterial({ color: hdr('#5fd4ff', 2.2), transparent: true, opacity: .45, blending: THREE.AdditiveBlending, depthWrite: false }), 0, .95, 0); laser.userData.ns = 1; g.add(laser);
  const lt = texto('LECTOR', { f: 'mono', alto: .16, color: '#5fd4ff', i: 2.4 }); lt.position.set(0, 1.95, .98); g.add(lt);
  const obc = chip(2.4, 2.0, .3, 'VUELO', { tinta: '#cfd6e2' }); obc.position.set(4.3, 0, 0); g.add(obc);
  const R = pantalla(2.72, 1.2, 300, 2); R.m.position.set(3.2, 2.9, -1.7); R.m.rotation.set(-.08, -.25, 0); g.add(R.m); const marco = caja(2.9, 1.38, .1, mat('#15171b', { metal: .8, rug: .35 }), 3.2, 2.9, -1.77, .05); marco.rotation.copy(R.m.rotation); g.add(marco, caja(.12, 2, .12, mt, 3.2, 1.1, -1.8));
  const rz = azar(53); for (let i = 0; i < 14; i++) { const c = chip(.5 + rz() * .8, .4 + rz() * .5, .1, ['IO', 'RAM', 'CLK', 'ADA'][i % 4]); c.position.set(-7 + rz() * 14, 0, (rz() < .5 ? -1 : 1) * (1.5 + rz() * 3)); if (Math.hypot(c.position.x - 4.3, c.position.z) > 2.2) g.add(c) }
  const pe = paquete('ERROR', '#e01208', '#fff'), pd = paquete('DATOS DE VUELO', '#2fe08a', '#02170c'); g.add(pe, pd);
  const ch = emisor({ n: 100, tipo: 'chispa', rafaga: 1, esc: .1, vida: .7, vel: [1, 5], dir: [0, 1, 0], abre: 1.4, grav: [0, -7, 0], tam: [.05, .02], col: [[3, 12, 7], 0, [.5, 4, 1.5]], estira: 1.2, semilla: 99 }); ch.position.set(3.1, .5, 0); g.add(ch);
  const TG = T.leyo + .32, TA = T.vuelo2 + .1;
  return (t, d, u) => {
    const x = kf(t, [[T.e2 - .1, -6], [TG, 0, eo], [TA, 2.75, eio]]); pe.position.set(x, .42, 0); pd.position.set(x, .42, 0); pe.visible = x < 0; pd.visible = x >= 0;
    laser.material.opacity = .3 + .3 * Math.sin(t * 40) + (Math.abs(x) < .6 ? .5 : 0); ch.u(t, TA); ch.visible = t >= TA;
    const est = t < T.leyo ? 0 : t < T.datos ? 1 : 2;
    R.pinta(est + '-' + (est === 1 ? Math.floor(t * 6) % 4 : est === 2 && t > TA ? 9 : 0), (c, w, hh) => { c.fillStyle = est === 2 ? '#02170c' : '#06101c'; c.fillRect(0, 0, w, hh); c.textAlign = 'left'; c.textBaseline = 'middle'; c.font = '800 54px "JetBrains Mono"';
      c.fillStyle = '#5fd4ff'; if (est === 0) c.fillText('ESPERANDO DATOS', 40, hh * .5); if (est === 1) c.fillText('LEYENDO' + '.'.repeat(Math.floor(t * 6) % 4), 40, hh * .5);
      if (est === 2) { c.fillStyle = '#3dff9a'; c.fillText('ENTRADA:', 40, hh * .2); c.font = '400 100px Anton'; c.fillText('DATOS DE VUELO', 40, hh * .52); if (t > TA) { c.font = '800 54px "JetBrains Mono"'; c.fillStyle = '#ffb21e'; c.fillText('ORDEN: GIRAR TOBERAS', 40, hh * .85) } } });
    // travelling lateral con el paquete; termina cerrando sobre la pantalla
    const q = eio(k(t, T.datos - .2, 1));
    camara([mix(x + .8, 3.5, q), mix(1.9, 2.6, q), mix(5.6, 8.4, q)], [mix(x + .3, 3.0, q), mix(.9, 1.7, q), -.6 * q], mix(44, 40, q), mix(-.04, .04, u));
    P.foco = mix(5.7, 7.2, q); P.ap = .3; P.sacude = t > TA ? .5 * Math.exp(-(t - TA) * 5) : 0 };
});
plano('e3', T.e3, T.e4, VUELO, (g) => {
  luces(g, { clave: ['#ffb070', 2.4, [6, -4, 7]], contra: ['#5aa0ff', 3, [-7, 6, -6]], sombra: 0 });
  const co = ariane5(); co.position.y = -5; const piv = grupo(0, 0, 0, co); g.add(piv);
  const fu = fuego5({ largo: 6 }); co.add(fu); const vi = viento(g, { dir: [.1, -1, 0], vel: 36 });
  const TG = T.giro;
  return (t, d, u) => { vi(t);
    // «giró de golpe»: las tres toberas se van a tope y el cohete se atraviesa
    const a = eb(k(t, TG, .16)) * .42; co.userData.tobs.forEach(o => { o.rotation.z = a }); fu.rotation.z = a * .9; fu.u(t, 1);
    const gi = Math.pow(k(t, TG + .05, T.e4 - TG), 1.6); piv.rotation.z = -.08 - gi * 1.25; piv.position.x = gi * 1.6;
    const q = eio(k(t, TG - .05, .7));
    camara([mix(2.6, 4.2, q), mix(-7.6, -4.5, q), mix(4.6, 15, q)], [mix(.2, .6, q), mix(-4.2, -.6, q), 0], mix(46, 44, q), mix(.06, -.12, q));
    P.sacude = .15 + (t > TG ? 1.2 * Math.exp(-(t - TG) * 3) + .3 : 0); P.ca = t > TG ? .004 : .001 };
});
plano('e4', T.e4, T.h1, VUELO, (g) => {
  const B = bolaFuego(g, { semilla: 14, r: 3.6 }); B.piv.rotation.z = -1.35; const TX = T.autodes + .06;
  return (t, d, u) => { const e = t < TX ? -1 : kf(t - TX, [[0, 0], [.22, .36, eo], [2, .78, x => x]]); B.u(e, t); B.piv.visible = t < TX; B.piv.rotation.z = -1.35 - d * .9; B.piv.rotation.x = d * .5;
    // se autodestruye: plano general desde arriba, estallido y cámara lenta con los restos cayendo
    camara([-3.2 + u * 1.2, 5.5 - u * 1.5, 13 + eo(k(t, TX, .3)) * 4.5], [0, -.2, 0], 42, -.08 + u * .05);
    P.sacude = t > TX ? 1.7 * Math.exp(-(t - TX) * 3.5) + .15 : .5; P.ca = t > TX ? .012 * Math.exp(-(t - TX) * 5) + .002 : .003 };
});

// ================= PÁGINA 9 · 1996, Ariane 5, 370 millones =================
plano('h1', T.h1, T.h2, { cielo: ['#03040a', '#22100c', '#070404'], estrellas: .6, resplandor: ['#5a1c06', [0, .2, -1]], niebla: ['#150a08', .012] }, (g) => {
  luces(g, { clave: ['#ff9a50', 2.6, [4, -3, 8]], contra: ['#4f8dff', 2, [-6, 6, -6]], sombra: 0 });
  const ds = ['1', '9', '9', '6'].map((c, i) => { const m = texto(c, { alto: 2.5, color: '#ffe0b0', i: 2.1 }); m.userData.x = -2.0 + i * 1.28; m.renderOrder = 9; g.add(m); return m });
  const hu = emisor({ n: 150, tipo: 'humo', vida: 5, vel: [.3, 1.4], dir: [.3, 1, 0], abre: 1.2, tam: [3, 7], caja: [22, 12, 6], col: ['#3a2218', '#1c1512', '#0c0a0a'], luz: [.5, .12, .02], alfa: .32, semilla: 111, gira: .2 }); hu.position.set(0, -3, -9); g.add(hu);
  const br = emisor({ n: 200, tipo: 'chispa', vida: 3, vel: [3, 9], dir: [.25, -1, 0], abre: .3, caja: [16, 2, 10], tam: [.07, .03], col: [[8, 3.5, .8], 0, [3, .5, .05]], estira: 1.1, semilla: 112 }); br.position.set(-2, 11, -2); g.add(br);
  const rs = emisor({ n: 14, tipo: 'humo', vida: 4, vel: [5, 9], dir: [.3, -1, 0], abre: .25, caja: [14, 1, 6], tam: [.5, 1.4], col: ['#4a3024', '#221a16', '#0c0a0a'], luz: [1.6, .5, .08], alfa: .8, semilla: 113 }); rs.position.set(-2, 12, -5); g.add(rs);
  return (t, d, u) => { hu.u(t + 20); br.u(t + 20); rs.u(t + 20); let sh = 0;
    // las cifras caen del cielo una por una y se clavan
    ds.forEach((m, i) => { const t0 = T.y1996 - .12 + i * .33, p = k(t, t0, .16); m.visible = t >= t0; m.position.set(m.userData.x, mix(9, 0, ei(p)) + (p >= 1 ? Math.sin(Math.min(1, (t - t0 - .16) / .2) * PI) * .25 : 0), 0); m.rotation.z = (1 - p) * (i % 2 ? .3 : -.3); if (p >= 1) sh = Math.max(sh, Math.exp(-(t - t0 - .16) * 7)) });
    orbita([0, .3, 0], mix(15.5, 13.2, eio(u)), mix(-16, 12, u), mix(-16, -8, u), 44, mix(.05, -.03, u), .4);
    P.sacude = sh * 1.1 + .1; P.tinte = [1.05, .95, .9] };
});
plano('h2', T.h2, T.d1, NOCHE, (g) => {
  const S = plataforma(g);
  return (t, d, u) => { S.u(t);
    // el Ariane 5 en su plataforma: grúa que sube de las toberas a la cofia mientras orbita
    const q = eio(u); orbita([0, mix(2.6, 8.2, q), 0], mix(7.5, 13.5, q), mix(40, -12, u), mix(-10, -22, q), mix(44, 40, q), mix(.07, -.04, u), mix(.5, .3, q));
    P.foco = 0 };
});
plano('d1', T.d1, T.p1, { cielo: ['#020204', '#0c0706', '#020101'], niebla: ['#0a0504', .02], entorno: .8, bloom: [.5, .5, 1] }, (g) => {
  luces(g, { clave: ['#ff9a50', 1.1, [4, 7, 7]], contra: ['#4f8dff', 2.2, [-6, 5, -7]], amb: ['#1a2030', '#0a0504', .3], sombra: 8, hacia: [0, 1, 0] });
  piso(g, '#0b0c0f', 200, { rug: .3, metal: .6 });
  // montaña de fajos
  const tx = lienzo(256, 128, (c, w, hh) => { c.fillStyle = '#3f7d55'; c.fillRect(0, 0, w, hh); c.strokeStyle = '#9fd8b0'; c.lineWidth = 5; c.strokeRect(10, 10, w - 20, hh - 20); c.beginPath(); c.arc(w / 2, hh / 2, 34, 0, 7); c.stroke(); c.fillStyle = '#d8f0dc'; c.font = '800 44px "JetBrains Mono"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('$', w / 2, hh / 2 + 3); c.fillStyle = '#efe6cf'; c.fillRect(w * .14, 0, 30, hh); c.fillRect(w * .78, 0, 30, hh) });
  const mb = mat('#fff', { map: tx, rug: .7 }), lado = mat('#d9d2bd', { rug: .8 });
  const N = 520, im = new THREE.InstancedMesh(new THREE.BoxGeometry(.62, .2, .3), [lado, lado, mb, mb, lado, lado], N), M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), V = new THREE.Vector3(), S1 = new THREE.Vector3(1, 1, 1), rr = azar(131);
  let n = 0; for (let L = 0; L < 13 && n < N; L++) { const R = 3.1 - L * .23, cnt = Math.round(R * R * 13); for (let i = 0; i < cnt && n < N; i++) { const a = rr() * 6.283, r = Math.sqrt(rr()) * R; V.set(Math.cos(a) * r, .1 + L * .2 + rr() * .04, Math.sin(a) * r * .85); E.set((rr() - .5) * .25, rr() * 6.283, (rr() - .5) * .25); M4.compose(V, Q.setFromEuler(E), S1); im.setMatrixAt(n++, M4) } } im.count = n; g.add(im);
  const fu = emisor({ n: 150, tipo: 'fuego', vida: 1.1, vel: [1.4, 3.2], dir: [0, 1, 0], abre: .35, tam: [.8, .3], caja: [4.2, .5, 3.2], col: [[2.6, 1.1, .2], [1.8, .32, .02], [.2, .02, .005]], alfa: .2, turb: .4, semilla: 133 }); fu.position.y = 1.5; g.add(fu);
  const hu = emisor({ n: 90, tipo: 'humo', vida: 4, vel: [1.5, 3.2], dir: [.1, 1, 0], abre: .35, tam: [1, 4], caja: [3.5, .3, 2.6], col: ['#2a1a12', '#15110f', '#0b0a0a'], luz: [.5, .1, .01], alfa: .32, turb: .8, semilla: 134, gira: .3 }); hu.position.y = 3; g.add(hu);
  const br = emisor({ n: 170, tipo: 'chispa', vida: 2.6, vel: [1.5, 5], dir: [0, 1, 0], abre: .6, caja: [4.6, .4, 3.6], tam: [.06, .02], col: [[9, 4, .8], 0, [3, .5, .05]], turb: 1.4, estira: .5, semilla: 135 }); br.position.y = 1.4; g.add(br);
  const lf = foco(g, '#ff8a30', 12, 0, 3.6, 1.5, 22, 1.5);
  const bi = []; const bg = new THREE.PlaneGeometry(.6, .28), bm = mat('#fff', { map: tx, rug: .8, side: THREE.DoubleSide, emis: '#ff6a10', ei: .25 });
  for (let i = 0; i < 46; i++) { const m = malla(bg, bm); g.add(m); bi.push([m, rr(), rr(), rr(), rr()]) }
  const n3 = texto('370', { alto: 3.9, color: '#ffb21e', i: 2 }); n3.position.set(-.35, 7.4, -3.2); n3.renderOrder = 9; g.add(n3);
  const mi = texto('MILLONES', { alto: 1.25, color: '#ffe2a8', i: 1.5 }); mi.position.set(-.35, 4.9, -3.2); mi.renderOrder = 9; g.add(mi);
  return (t, d, u) => { fu.u(t + 9); hu.u(t + 9); br.u(t + 9); lf.intensity = 11 + 4 * ruido(t * 9, 3);
    for (const [m, a, b, c, e] of bi) { const ph = ((t * .22 * (.6 + a) + b) % 1 + 1) % 1; m.position.set((c - .5) * 6 + Math.sin(ph * 9 + a * 6) * .7, .8 + ph * 9, (e - .5) * 4 + Math.cos(ph * 7 + b * 6) * .6); m.rotation.set(ph * 14 * (a + .3), ph * 9 * (b + .3), ph * 11 * c) }
    const z = t >= T.m370 ? Math.exp(-(t - T.m370) * 8) : 0, z2 = t >= T.millones ? Math.exp(-(t - T.millones) * 8) : 0;
    n3.visible = t >= T.m370; n3.scale.setScalar(1 + z * .7); n3.material.color.copy(hdr('#ffb21e', 2 + .35 * ruido(t * 14, 5))); mi.visible = t >= T.millones; mi.scale.setScalar(1 + z2 * .5);
    orbita([0, mix(1.6, 4.3, eio(k(t, T.masde, .9))), 0], mix(8.5, 14, eio(k(t, T.masde, .9))) - u * 1.2, mix(-28, 18, u), mix(4, -4, u), 44, mix(.05, -.04, u), 0);
    P.sacude = (z + z2) * .9 + .06 };
});

// ================= PÁGINA 10 · 4 de 7 variables =================
// 7 variables en un tablero: columna izquierda = las 4 que se protegen; columna derecha = las 3 que quedan expuestas
const POSV = i => i < 4 ? [-1.55, 9 - i * 2.2] : [1.55, 9 - (i - 4) * 2.2];
const modulos = (g) => {
  luces(g, { clave: ['#ffb070', 2.4, [5, 6, 9]], contra: ['#3f8dff', 2.8, [-7, 5, -3]], amb: ['#152238', '#070605', .55], sombra: 10, hacia: [0, 5.5, 0] });
  const tabl = pcb(26, 22, { semilla: 29, ei: .9 }); tabl.rotation.x = PI / 2; tabl.position.set(0, 5, -.25); g.add(tabl);
  const mt = mat('#2a2f38', { metal: 1, rug: .28 }), osc = mat('#15171b', { metal: .7, rug: .4 });
  const ms = [];
  for (let i = 0; i < 7; i++) { const [x, y] = POSV(i), m = grupo(x, y, 0), prot = i < 4;
    m.add(gira(cil(.74, .8, .22, mt, 0, 0, .1, 40), PI / 2, 0, 0), caja(2.1, 2.5, .1, osc, 0, -.22, -.05, .06));
    const nuc = gira(cil(.3, .34, .62, luzm('#ffb21e', 2), 0, 0, .5, 24), PI / 2, 0, 0); nuc.userData.ns = 1; m.add(nuc);
    const aro = malla(new THREE.TorusGeometry(.66, .045, 10, 48), luzm('#5a6472', 1), 0, 0, .23); aro.userData.ns = 1; m.add(aro);
    const ok = texto('PROTEGIDA', { f: 'mono', alto: .27, color: '#3dff9a', i: 2.2 }); ok.position.set(0, -1.1, .1); const no = texto(i === 6 ? 'VEL. HORIZONTAL' : 'SIN PROTEGER', { f: 'mono', alto: i === 6 ? .2 : .25, color: '#ff3b2f', i: 2.6 }); no.position.set(0, -1.1, .1); m.add(ok, no);
    // escudo: cúpula de vidrio con bisagra a la izquierda
    const bis = grupo(-.74, 0, .25), dom = malla(new THREE.SphereGeometry(.68, 36, 18, 0, PI * 2, 0, PI / 2), mat('#58ffb0', { transparent: true, opacity: .3, rug: .04, metal: .3, emis: '#1cff8a', ei: .5, depthWrite: false, envMapIntensity: 2.5, side: THREE.DoubleSide })); dom.rotation.x = PI / 2; dom.position.x = .74; dom.userData.ns = 1; dom.renderOrder = 4;
    const ani = malla(new THREE.TorusGeometry(.69, .05, 10, 48), mt, .74, 0, 0); bis.add(dom, ani, caja(.12, .3, .12, mt, 0, 0, 0)); m.add(bis);
    g.add(m); ms.push({ m, nuc, aro, ok, no, bis, dom, prot });
  }
  // u(t, cierra: [t de cierre por módulo], rojo: t en que las expuestas entran en alarma, fant: [i, avance 0..1] escudo que intenta cerrarse)
  return { ms, u: (t, cierra, rojo = 1e9, fant = null) => ms.forEach((o, i) => {
    const tc = cierra[i] ?? 1e9, p = eb(k(t, tc, .22)), cerr = t >= tc + .2, esF = !!(fant && fant[0] === i);
    let ang = 2.2 * (1 - cl(p, 0, 1.08)); o.bis.visible = o.prot || esF; if (esF) ang = 2.2 * (1 - fant[1]);
    o.bis.rotation.y = -ang; o.ok.visible = cerr; const al = !o.prot && t >= rojo; o.no.visible = al && Math.floor((t - rojo) * 4 + i) % 4 !== 3;
    o.aro.material.color.copy(cerr ? hdr('#3dff9a', 3) : al ? hdr('#ff3b2f', 2.2 + 1.6 * Math.sin(t * 18 + i)) : hdr('#5a6472', 1));
    o.nuc.material.color.copy(al ? hdr('#ff5a2a', 2.6 + Math.sin(t * 18 + i)) : hdr('#ffb21e', 2 + .3 * Math.sin(t * 5 + i * 2)));
    o.dom.material.emissiveIntensity = cerr ? .5 + Math.exp(-(t - tc - .2) * 6) * 3 : .25; }) };
};
plano('p1', T.p1, T.p2, DENTRO, (g) => {
  const Mo = modulos(g); const TC = T.protegido, cierra = [TC, TC + .22, TC + .44, TC + .66];
  const ch = emisor({ n: 120, tipo: 'chispa', vida: .7, vel: [1, 5], dir: [0, 0, 1], abre: 1.3, grav: [0, -6, 0], tam: [.05, .02], col: [[14, 4, 1.5], 0, [4, .6, .1]], caja: [.8, 5, .2], estira: 1.2, semilla: 141 }); ch.position.set(1.55, 6.8, .6); g.add(ch);
  return (t, d, u) => { Mo.u(t, cierra, T.contra); ch.u(t, T.desastre - .1); ch.visible = t > T.desastre - .1;
    // baja pegada a la columna de variables → abre al cerrarse los 4 escudos (tablero bajo el rótulo) → cierra sobre las 3 sin proteger
    const qa = eio(k(t, T.p1, TC - T.p1 - .1)), qb = eio(k(t, TC - .1, .75)), qc = eio(k(t, T.contra - .25, 1));
    const cx = mix(mix(-1.3, -1.1, qa), .15, qb), cy = mix(mix(9.2, 5.2, qa), 8.4, qb), r = mix(mix(4.6, 5.4, qa), 18.6, qb);
    orbita([mix(cx, 1.3, qc), mix(cy, 8.3, qc), 0], mix(r, 12.5, qc), mix(-26, 12, u), mix(4, 0, qb), 44, mix(.05, -.04, u), 0);
    let sh = 0; for (const c of cierra) if (t > c + .2) sh = Math.max(sh, Math.exp(-(t - c - .2) * 9));
    P.foco = mix(r, 11.5, qc); P.ap = .3 * (1 - qb); P.sacude = sh * .7 + (t > T.desastre ? .3 : 0) };
});
plano('p2', T.p2, T.l1, DENTRO, (g) => {
  const Mo = modulos(g);
  // el medidor de carga del procesador, bajo las variables sin proteger
  const R = pantalla(2.3, 2.5, 520, 2); R.m.position.set(1.55, 1.55, .3); g.add(R.m, caja(2.5, 2.7, .14, mat('#15171b', { metal: .8, rug: .35 }), 1.55, 1.55, .2, .05));
  const TI = T.cargar - .1, TF = T.computadora3 + .5;
  return (t, d, u) => {
    const f = kf(t, [[TI, 0], [TI + .7, .62, eio], [TF - .25, .62], [TF + .15, 0, eio]]); Mo.u(t, [-9, -9, -9, -9], T.p2 - 2, f > 0 ? [4, f] : null);
    const lvl = .58 + f * .52 + .015 * ruido(t * 7, 2), tope = lvl >= .86;
    R.pinta(Math.round(lvl * 200) + (tope ? 'x' + Math.floor(t * 6) % 2 : ''), (c, w, hh) => { c.fillStyle = '#06101c'; c.fillRect(0, 0, w, hh); c.textAlign = 'center'; c.textBaseline = 'middle';
      c.fillStyle = '#9fb4cc'; c.font = '800 44px "JetBrains Mono"'; c.fillText('CARGA DE LA CPU', w / 2, 50);
      const x0 = w * .3, bw = w * .4, y0 = 100, bh = hh - 130; c.strokeStyle = '#3a4a60'; c.lineWidth = 4; c.strokeRect(x0, y0, bw, bh);
      const L = Math.min(1, lvl); c.fillStyle = tope ? '#ff3b2f' : '#3dff9a'; c.fillRect(x0 + 6, y0 + bh - (bh - 12) * L - 6, bw - 12, (bh - 12) * L);
      const yl = y0 + bh - (bh - 12) * .86 - 6; c.fillStyle = '#ffb21e'; c.fillRect(x0 - 30, yl - 4, bw + 60, 8); c.font = '800 40px "JetBrains Mono"'; if (!tope || Math.floor(t * 6) % 2 === 0) { c.fillStyle = tope ? '#ff3b2f' : '#ffb21e'; c.textAlign = 'left'; c.fillText('LÍMITE', x0 + bw + 14, yl + 40) } });
    // de las 3 expuestas baja al medidor: intentar protegerlas lo lleva al tope
    const q = eio(k(t, T.para - .3, 1));
    orbita([mix(1.2, 1.2, q), mix(7.0, 5.0, q), 0], mix(11.5, 15.5, q), mix(-14, 10, u), mix(2, 4, u), 44, mix(.04, -.04, u), 0);
    P.foco = mix(11.5, 15.5, q); P.ap = .2; P.sacude = lvl >= .86 ? .35 : 0 };
});

// ================= PÁGINA 11 · lección y bucle =================
plano('l1', T.l1, T.l1b, DENTRO, (g) => {
  const B = bahia(g); const TE = T.reutilizas + .55;
  const ch = emisor({ n: 100, tipo: 'chispa', rafaga: 1, esc: .05, vida: .6, vel: [1, 5], dir: [-1, .5, 0], abre: 1.2, grav: [0, -7, 0], tam: [.05, .02], col: [[12, 8, 3], 0, [4, 1, .1]], estira: 1.2, semilla: 151 }); ch.position.set(.95, .1, 0); g.add(ch);
  return (t, d, u) => { B.u(t); B.ca.position.x = kf(t, [[T.l1, -3.6], [T.reutilizas, -1.7, eo], [TE, 0, ei]]); B.ca.position.y = kf(t, [[T.l1, 1.1], [T.reutilizas, .25, eo], [TE, 0, ei]]); ch.u(t, TE); ch.visible = t >= TE;
    // el mismo cartucho vuelve a enchufarse: órbita a ras de placa
    const z = t > TE ? Math.exp(-(t - TE) * 6) : 0;
    orbita([-.3, .5, 0], mix(6.2, 4.6, eio(u)), mix(28, -22, u), mix(14, 24, u), 40, mix(-.04, .04, u), 0); P.foco = mix(6.2, 4.6, eio(u)); P.ap = .4; P.sacude = z * .8 };
});
plano('l1b', T.l1b, T.l2, DENTRO, (g) => {
  const Rn = ranura(g, 64, { l16: '64 BITS', l64: '64 BITS' }); Rn.l16.material.color.copy(hdr('#3dff9a', 2.2)); Rn.l16.position.set(.8, 9, .3);
  const TQ = T.quepan + .1;
  return (t, d, u) => { const yb = mix(19, 0, eio(k(t, T.l1b - .2, TQ - T.l1b + .2))), b = cl((t - TQ) / .25);
    Rn.u(yb, t, { bien: b * (1 + Math.exp(-(t - TQ) * 5)), golpes: [1e9] }); Rn.l64.position.set(.8, yb + 18.5, .3);
    // «revisa que quepan»: ahora la ranura mide lo mismo que el número y entra completo
    const q = eio(k(t, T.l1b, TQ - T.l1b));
    orbita([1, mix(yb * .55 + 6, 8.0, q), 0], mix(17, 19.5, q), mix(-20, 12, u), mix(2, 4, q), 46, mix(-.04, .03, u), 0);
    P.foco = mix(17, 19.5, q); P.ap = .2; P.sacude = t > TQ ? .6 * Math.exp(-(t - TQ) * 5) : 0; P.flash = t > TQ ? .12 * Math.exp(-(t - TQ) * 8) : 0 };
});
plano('l2', T.l2, T.l3, { cielo: ['#020308', '#070b12', '#010204'], niebla: ['#05080e', .012], entorno: .9 }, (g) => {
  hangar(g); const ca = cartucho(); g.add(ca); const lz = foco(g, '#ffa040', 16, 0, 5.4, 3, 9, 1.6);
  return (t, d, u) => {
    ca.position.set(0, 4.7 + .08 * Math.sin(t * 2.2), 2.4); ca.rotation.set(.5, .5 + t * .5, .12);
    // primero solo el cartucho («el mismo»); en «pero el cohete no» la cámara abre y sube: el 5 es otro animal
    const q = eio(k(t, T.pero3 - .12, .85));
    camara([mix(.3, -.6, q), mix(5.3, 2.4, q), mix(7.4, 13.8, q)], [mix(0, .2, q), mix(4.7, 5.4, q), mix(2.4, -2, q)], mix(34, 50, q), mix(.04, -.05, u));
    P.foco = mix(5, 15, q); P.ap = mix(.5, .1, q) };
});
plano('l3', T.l3, T.l3b, NOCHE, (g) => {
  const S = plataforma(g);
  return (t, d, u) => { const sube = 26 * Math.pow(cl((d - .3) / 1.2), 2.2); S.u(t, T.l3 + .03, sube);
    // despega otra vez: general bajo que lo ve irse hacia arriba
    camara([4.6 - u * 1.4, 1.1, 8.2], [0, 4.4 + sube * .8, 0], 50, .05 - u * .1);
    P.sacude = .5 * cl(d / .3) + .3 * u; P.exp = .95 };
});
plano('l3b', T.l3b, T.FIN, VUELO, (g) => {
  const B = bolaFuego(g, { sinFlash: 1 });
  return (t, d, u) => { const e = .5 * eo(Math.min(1, u)), r = 1 - eo(Math.min(1, u));
    // estalla a los 37 s y FRENA hasta el cuadro exacto con el que abre el video (bucle)
    B.u(e, (t - T.FIN) * .2); B.piv.visible = false;
    camara([BOLA.p[0] + r * 1.5, BOLA.p[1] - r * 1.5, BOLA.p[2] + r * 5], BOLA.l, BOLA.fov + r * 4, 0);
    P.sacude = .35 + r * 1.2; P.ca = .003 + r * .008; P.flash = Math.exp(-d * 22) * .3 };
});
