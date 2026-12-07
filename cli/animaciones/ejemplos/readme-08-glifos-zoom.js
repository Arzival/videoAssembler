// Mundo de El Readme #08 (tareas programadas con systemd) en estilo «Glifos · Zoom». Lo incrusta readme-08-glifos-zoom.py en cada
// página. Mismas escenas que readme-08-glifos.js; cada una declara además K.ancla('portal', …): el detalle por el que se entra a la
// siguiente (el guion decide su glifo y sus tiempos). La escena «central» hace el único zoom hacia afuera, con la cámara 3D.
// Tiempos = segundos de readme/08/voz/voz-editada.wav (los mismos que usa el guion .py para el texto).
// Convención de cámara: con K.orbita y c ≈ [0,0,0], 1 unidad del mundo en z = 0 son 100 px (x: 540 + 100·x, y: 960 − 100·y).
const { C, cl, k, eo, ei, eio, eb, mix, kf, h, alf, mat, luzm, pinta, caja, cil, bola, toro, grupo, forma, rotulo, servidor, luna, reloj, globo, engrane, archivo, pieza, boton, cubo, suelo, enlace, llega, sale, golpe, gordo, foco, ancla, orbita, camara } = K;
const S = T.S, PI = Math.PI, sin = Math.sin, cos = Math.cos;
const A_SRV = alf(' .:-=+|[]#01%@$&'), A_IDE = alf(' .:ideasIDEAS'), A_NOC = alf(' .:nocheNOCHE');
const SRV = { alf: A_SRV, w: 4, h: 5.4, d: 3 };
const vis = (o, t, a, b = 1e9) => { o.visible = t >= a - 1e-6 && t < b - 1e-6; return o.visible };
const piso0 = (g, y = -4.5, o) => { const p = suelo(y, o); g.add(p); return p };
const tinta = (m, c, i = 1) => { pinta(m, c, i); if (m.emissive) m.emissive.set(c) };
// las dos tareas de un servidor, orbitándolo
const orbitan = (cs, m, t, rr, dy = 0) => cs.forEach((c, i) => {
  const an = t * 1.7 + i * PI;
  c.position.set(m.position.x + cos(an) * rr, m.position.y + dy + (.5 - i) * rr * .45 + .12 * sin(t * 2 + i), m.position.z + sin(an) * rr);
  c.rotation.set(t * 1.3 + i, t * 1.9, 0);
});

// ───────── 0:00 · Mi servidor ejecuta dos tareas solo cada noche y yo ni lo toco
K.escena('gancho', S[0], S[1], { polvo: .09 }, g => {
  const piso = piso0(g), srv = servidor(SRV), lun = luna(1.4), cs = [cubo(.95, C.cian, { alf: A_IDE }), cubo(.95, C.ambar, { alf: A_NOC })];
  g.add(srv, lun, ...cs);
  return (t, u) => {
    // gancho: la cámara arranca pegada al servidor (caracteres gigantes) y se abre girando
    const e0 = eo(k(t, 0, 1.4));
    orbita(t, { c: [0, mix(-1.6, -.4, e0), 0], d: mix(15, 35.8, e0), az: mix(-.9, -.14, e0) + u * .04, el: mix(.3, .1, e0) });
    gordo(1 - k(t, .1, .8));
    piso.material.uniforms.uZ.value = t * 1.4;
    srv.position.set(-.4, -1.6, 0); srv.rotation.y = .42 + u * .1;
    for (let i = 0; i < 4; i++) { const on = t > 2.33 && Math.floor(t * 9) % 4 === i; srv.led(i, on ? C.blanco : C.verde, on ? 1.5 : 1.1) }
    lun.position.set(3.4, kf(t, [[0, 1.3], [2.5, 1.3], [3.0, 1.9, eo]]), -5); lun.rotation.y = -.6 + u * .1;
    lun.scale.setScalar(1 + (t >= 2.86 ? .18 * (1 - k(t, 2.86, .3)) : 0));
    cs.forEach((c, i) => llega(c, t, [1.53, 1.64][i], { r: 190, d: .45, s: 1 }));
    orbitan(cs, srv, t, 3.6, .4);
    golpe(t, 2.86, .2, .6); golpe(t, 4.25, .28, 1);
    srv.scale.setScalar(1 + (t >= 4.25 ? .06 * (1 - k(t, 4.25, .25)) : 0));
    ancla('portal', srv.leds[1]);
  };
});

// ───────── 0:05 · Para que el tuyo haga lo mismo hay tres cosas que cuidar; la primera, la zona horaria de tu servidor
const giroGlobo = t => kf(t, [[8.59, -2.4], [9.4, 0, eo], [14.74, 0], [15.6, -PI / 2, eio]]) + .16 * sin(t * .8);
K.escena('tres', S[1], S[2], { polvo: .08 }, g => {
  const piso = piso0(g), a = servidor(SRV), b = servidor(SRV), tres = rotulo('3', { alto: 4.6, color: C.verde, alf: alf(' .:3') });
  const cs = [cubo(.8, C.cian, { alf: A_IDE }), cubo(.8, C.ambar, { alf: A_NOC })], cs2 = [cubo(.8, C.cian, { alf: A_IDE }), cubo(.8, C.ambar, { alf: A_NOC })];
  const gl = globo(2.5), mini = servidor(SRV);
  g.add(a, b, tres, ...cs, ...cs2, gl, mini);
  return (t, u) => {
    orbita(t, { c: [0, -.4, 0], az: -.14 + .07 * sin(t * .5), el: .1 });
    piso.material.uniforms.uZ.value = t * 1.4;
    const fuera = ei(k(t, 7.9, .4)) * 10;
    vis(a, t, 0, 8.3); a.position.set(-2.7 - fuera, -1.7, 0); a.scale.setScalar(.62); a.rotation.y = .5 + u * .08;
    llega(b, t, 5.70, { r: 300, s: .62 }); b.visible = b.visible && t < 8.3; b.position.set(2.7 + fuera, -1.7, 0); b.rotation.y = -.3 + u * .08;
    for (let i = 0; i < 4; i++) b.led(i, t < 6.25 ? C.ambar : C.verde);
    cs.forEach(c => vis(c, t, 0, 8.3)); orbitan(cs, a, t, 2.4, .2);
    cs2.forEach((c, i) => { llega(c, t, 6.25 + i * .1, { r: 130, d: .35, s: 1 }); c.visible = c.visible && t < 8.3 }); orbitan(cs2, b, t, 2.4, .2);
    ancla('tuyo', b, 0, -2.25);
    llega(tres, t, 6.70, { r: 400, d: .5, s: 1 }); tres.position.set(0, .6, 2); tres.rotation.y = .55 * sin(t * 1.5); sale(tres, t, 7.95);
    golpe(t, 6.70, .22, .8);
    // el planeta con sus husos: llega girando y se enciende la franja de «tu zona»
    llega(gl, t, 8.59, { r: 430, d: .55, s: 1 }); gl.position.set(0, -.8, 0); gl.eje.rotation.y = giroGlobo(t);
    gl.aqui.visible = t >= 9.26; gl.alla.visible = false;
    golpe(t, 9.26, .2, .6);
    llega(mini, t, 10.37, { r: 170, d: .4, s: .42 }); mini.position.set(3.2, -3.0, 1); mini.rotation.y = -.4 + u * .1;
    ancla('portal', mini.leds[0]);
  };
});

// ───────── 0:11 · con timedatectl · si está en otra zona, tu tarea corre a otra hora y ni te enteras
K.escena('zona', S[2], S[3], { polvo: .08 }, g => {
  const piso = piso0(g), gl = globo(2.5), tu = reloj(1.4, { hora: C.verde }), sv = reloj(1.4), ta = cubo(.9, C.ambar, { alf: A_NOC });
  g.add(gl, tu, sv, ta);
  return (t, u) => {
    orbita(t, { c: [0, -.4, 0], az: -.1 + .08 * sin(t * .45), el: .1 });
    piso.material.uniforms.uZ.value = t * 1.4;
    // el planeta sube y se achica cuando llegan los dos relojes
    const p2 = eio(k(t, 13.95, .45));
    gl.position.set(0, mix(-.8, 1.9, p2), 0); gl.scale.setScalar(mix(1, .62, p2)); gl.eje.rotation.y = giroGlobo(t);
    gl.alla.visible = t >= 14.62;
    llega(tu, t, 14.2, { r: 220, d: .4, s: 1 }); tu.position.set(-2.6, -1.5, 0); tu.rotation.y = .12 * sin(t * .9); tu.pon(22);
    llega(sv, t, 14.32, { r: 220, d: .4, s: 1 }); sv.position.set(2.6, -1.5, 0); sv.rotation.y = -.12 * sin(t * .9 + 1);
    sv.pon(kf(t, [[14.99, 22], [15.9, 28, eio]]));
    pinta(sv.mh, t >= 14.99 ? C.rojo : C.ambar, 1.2); pinta(sv.aro.material, t >= 15.9 ? C.rojo : C.blanco);
    golpe(t, 15.9, .2, .6);
    ancla('ctu', tu, 0, -1.75); ancla('csv', sv, 0, -1.75); ancla('portal', tu, 0, 0);
    // la tarea cae sobre el reloj del servidor a la hora equivocada
    llega(ta, t, 16.23, { r: 150, d: .3, s: 1 });
    ta.position.set(2.6, kf(t, [[16.23, 5.5], [16.46, .55, ei]]) + (t > 16.46 ? .12 * Math.abs(sin((t - 16.46) * 9)) * Math.exp(-(t - 16.46) * 3) : 0), .6);
    ta.rotation.set(t * 2, t * 1.4, 0); tinta(ta.material, t >= 16.46 ? C.rojo : C.ambar);
    golpe(t, 16.46, .24, .9);
    // …y tú ni te enteras: tu reloj se queda en gris
    const dor = t >= 17.94;
    pinta(tu.mh, dor ? C.gris : C.verde, dor ? .6 : 1.2); pinta(tu.mm, dor ? C.gris : C.blanco, dor ? .6 : 1.2); pinta(tu.aro.material, dor ? C.gris : C.blanco);
    golpe(t, 17.94, .18, .5);
  };
});

// ───────── 0:20 · una tarea programada: un comando que el sistema corre solo, a cierta hora o cada cierto tiempo
K.escena('tarea', S[3], S[4], { polvo: .07 }, g => {
  const piso = piso0(g), maq = grupo(), e1 = engrane(2.3, 12, { color: C.blanco, alf: alf(' .:-=+*#%@sistema') }), e2 = engrane(1.3, 7, { color: C.verde, alf: alf(' .:+*#%@$') });
  const rl = reloj(1.25), lazo = grupo(), aro = toro(1.1, .17, luzm(C.verde, 1.1)), bl = bola(.34, luzm(C.blanco, 1.3));
  maq.add(e1, e2); lazo.add(aro, bl); g.add(maq, rl, lazo);
  return (t, u) => {
    orbita(t, { c: [0, -.3, 0], az: .12 * sin(t * .5), el: .08 });
    piso.material.uniforms.uZ.value = t * 1.4;
    const pb = eio(k(t, 24.3, .4));
    maq.position.set(0, mix(0, .9, pb), 0); maq.scale.setScalar(mix(1, .56, pb)); maq.rotation.y = .25 * sin(t * .7);
    const th = .35 * (t - S[3]) + 1.6 * Math.max(0, t - 22.42);
    llega(e1, t, 19.6, { r: 330 }); e1.position.set(-1.5, .7, 0); e1.rotation.z = th;
    llega(e2, t, 20.56, { r: 220, d: .4 }); e2.position.set(1.49, -.69, 0); e2.rotation.z = -th * 12 / 7 + .2;
    tinta(e2.material, t >= 22.42 ? C.verde : C.acero); golpe(t, 22.42, .2, .6);
    ancla('sis', e1, 0, 0);
    // a cierta hora: un reloj que llega a las 22:00 · cada cierto tiempo: una vuelta, otra, otra
    llega(rl, t, 24.76, { r: 210, d: .4, s: 1 }); rl.position.set(-2.6, -2.3, 0); rl.pon(kf(t, [[24.9, 20.5], [25.4, 22, eo]])); rl.rotation.y = .15 * sin(t);
    pinta(rl.aro.material, t >= 25.4 ? C.ambar : C.blanco); golpe(t, 25.4, .15, .4);
    llega(lazo, t, 25.73, { r: 210, d: .35, s: 1 }); lazo.position.set(2.6, -2.3, 0); lazo.rotation.y = .15 * sin(t + 1);
    const fi = PI / 2 - 2 * PI * (t - 25.9) / .35; bl.position.set(cos(fi) * 1.1, sin(fi) * 1.1, .2);
    let fl = 0; for (const q of [25.9, 26.25, 26.6]) if (t >= q) fl = Math.max(fl, 1 - k(t, q, .16));
    aro.scale.setScalar(1 + .16 * fl); pinta(aro.material, fl > 0 ? C.blanco : C.verde, 1.1);
    ancla('rel', rl, 0, -1.55); ancla('laz', lazo, 0, -1.55); ancla('portal', lazo);
  };
});

// ───────── 0:27 · la forma clásica: cron · cinco campos (minuto, hora, día, mes, día de la semana)
const T_C = [31.24, 31.85, 32.50, 33.26, 33.75];
K.escena('cron', S[4], S[5], { polvo: .07 }, g => {
  const piso = piso0(g), des = grupo(), rl = reloj(1.9), A_CR = alf(' .:cron#');
  const c1 = bola(.62, mat(C.ambar, { emis: C.ambar, ei: .25 }), -1.25, 2.05, 0), c2 = bola(.62, mat(C.ambar, { emis: C.ambar, ei: .25 }), 1.25, 2.05, 0);
  des.add(rl, c1, c2, caja(.3, .9, .3, mat(C.blanco), -1.2, -2.0, 0), caja(.3, .9, .3, mat(C.blanco), 1.2, -2.0, 0), caja(.5, .5, .3, mat(C.blanco), 0, 2.5, 0));
  const cron = rotulo('cron', { alto: 3.3, color: C.ambar, alf: A_CR }), cinco = rotulo('5', { alto: 3.3, color: C.verde, alf: alf(' .:5') });
  const ran = [0, 1, 2, 3, 4].map(i => {
    const G = grupo(-3.8 + 1.9 * i, -1.3, 0), m = luzm(C.gris, .7);
    G.add(caja(1.6, 2.4, .2, mat('#101a22')), caja(1.6, .16, .4, m, 0, 1.2, 0), caja(1.6, .16, .4, m, 0, -1.2, 0), caja(.16, 2.4, .4, m, -.8, 0, 0), caja(.16, 2.4, .4, m, .8, 0, 0));
    G.m = m; return G;
  });
  g.add(des, cron, cinco, ...ran);
  return (t, u) => {
    orbita(t, { c: [0, -.3, 0], az: -.08 + .1 * sin(t * .5), el: .08 });
    piso.material.uniforms.uZ.value = t * 1.4;
    // el despertador de cuerda (lo clásico): suena cuando se dice «cron»
    vis(des, t, 0, 29.5); const son = t >= 29.0 && t < 29.5;
    des.position.set(son ? .06 * sin(t * 80) : 0, .35, 0); des.rotation.y = .3 * sin(t * .8); des.rotation.z = son ? .05 * sin(t * 70) : 0;
    rl.pon(10 + (t - S[4]) * .55); sale(des, t, 29.5, 1);
    llega(cron, t, 29.39, { r: 520, d: .4, s: 1 }); cron.position.set(0, -.9, 1); cron.rotation.y = .22 * sin(t * 1.6); sale(cron, t, 30.12);
    golpe(t, 29.39, .2, .7);
    // cinco campos = cinco ranuras que se llenan
    llega(cinco, t, 30.17, { r: 300, d: .45, s: 1 }); cinco.position.set(0, 2.55, 0); cinco.rotation.y = .5 * sin(t * 1.2);
    golpe(t, 30.17, .22, .8);
    let act = -1; T_C.forEach((q, i) => { if (t >= q) act = i });
    ran.forEach((G, i) => {
      llega(G, t, 30.3 + i * .07, { r: 110, d: .3 });
      const lleno = t >= T_C[i], yo = act === i;
      pinta(G.m, yo ? C.blanco : lleno ? C.ambar : C.gris, yo ? 1.3 : lleno ? 1 : .7);
      G.scale.setScalar(1 + (lleno ? .14 * (1 - k(t, T_C[i], .2)) : 0)); G.rotation.y = .18 * sin(t * 1.1 + i);
      ancla('v' + i, G, 0, .62 + 3 * (1 - eo(k(t, T_C[i], .2))));
    });
    ancla('portal', ran[4]);
  };
});

// ───────── 0:35 · yo ocupo los temporizadores de systemd · dos archivos: .timer = cuándo, .service = qué
K.escena('systemd', S[5], S[6], { polvo: .07 }, g => {
  const piso = piso0(g), cro = grupo(), rl = reloj(1.9, { hora: C.verde, min: C.verde });
  cro.add(rl, cil(.34, .34, .7, mat(C.blanco), 0, 2.25, 0), toro(.42, .12, mat(C.blanco), 0, 2.95, 0));
  const mk = () => { const G = grupo(), r = reloj(1.9, { hora: C.verde, min: C.verde }); G.add(r, cil(.34, .34, .7, mat(C.blanco), 0, 2.25, 0), toro(.42, .12, mat(C.blanco), 0, 2.95, 0)); G.r = r; return G };
  const c2 = mk(), c3 = mk();
  const pt = pieza('izq', { color: C.ambar, alf: alf(' .:-timerTIMER') }), ps = pieza('der', { color: C.verde, alf: alf(' .:-serviceSERVICE') });
  g.add(cro, c2, c3, pt, ps);
  return (t, u) => {
    orbita(t, { c: [0, -.3, 0], az: .06 + .1 * sin(t * .5), el: .08 });
    piso.material.uniforms.uZ.value = t * 1.4;
    // temporizadores (en plural): al cronómetro grande se le suman dos; con «systemd» los tres se ponen en verde y corren
    const sdm = t >= 37.68, vel = t2 => (t2 - S[5]) * .7 + Math.max(0, t2 - 37.68) * 1.6;
    vis(cro, t, 0, 39.42); cro.position.set(0, -.2, 0); cro.rotation.y = .3 * sin(t * .9); rl.pon(vel(t)); sale(cro, t, 39.42, 1 + (sdm ? .12 * (1 - k(t, 37.68, .25)) : 0));
    [[c2, -3.4, 36.39], [c3, 3.4, 36.6]].forEach(([o, x, t0], i) => { llega(o, t, t0, { r: 200, d: .4, s: .5 }); o.position.set(x, -2.6, 0); o.rotation.y = .3 * sin(t * .9 + 1 + i); o.r.pon(vel(t) * (1.4 + i * .5) + i * .3); sale(o, t, 39.42); pinta(o.r.aro.material, sdm ? C.verde : C.blanco) });
    pinta(rl.aro.material, sdm ? C.verde : C.blanco);
    golpe(t, 37.68, .22, .8);
    // las dos piezas llegan de los lados, hablan por turnos y al final encajan
    const junta = eio(k(t, 43.92, .2)), fa = t >= 40.4 && t < 42.25 ? 1 : 0, fb = t >= 42.29 && t < 43.92 ? 1 : 0;
    llega(pt, t, 39.3, { r: 260, d: .5 }); pt.position.set(mix(mix(-10, -2.35, eo(k(t, 39.3, .34))), -1.5, junta), -.35 + .1 * sin(t * 1.7), fa * .8);
    pt.scale.setScalar(.92 + .14 * fa - .1 * fb); pt.rotation.y = (1 - junta) * .3 * sin(t * 1.1);
    llega(ps, t, 39.55, { r: 260, d: .5 }); ps.position.set(mix(mix(10, 2.35, eo(k(t, 39.55, .34))), 1.5, junta), -.35 + .1 * sin(t * 1.7 + 2) * (1 - junta) + .1 * sin(t * 1.7) * junta, fb * .8);
    ps.scale.setScalar(.92 + .14 * fb - .1 * fa); ps.rotation.y = (1 - junta) * .3 * sin(t * 1.1 + 2);
    if (junta >= 1) { pt.scale.setScalar(1); ps.scale.setScalar(1) }
    golpe(t, 44.1, .22, 1);
    ancla('pt', pt, -.1, 2.25); ancla('ps', ps, .1, 2.25);
  };
});

// ───────── 0:45 · aquí están los míos: uno todos los días a las 10 de la noche; el otro prepara ideas a las 8 y media
K.escena('mios', S[6], S[7], { polvo: .07 }, g => {
  const piso = piso0(g), srv = servidor(SRV), cs = [cubo(.7, C.cian, { alf: A_IDE }), cubo(.7, C.ambar, { alf: A_NOC })], rl = reloj(1.85);
  const dias = [0, 1, 2, 3, 4, 5, 6].map(i => caja(.78, .55, .25, luzm(C.gris, .5), (i - 3) * .98 + .2, 2.2, 0));
  const ideas = [0, 1, 2].map(() => archivo(1.05, 1.35, { n: 3 }));
  g.add(srv, ...cs, rl, ...dias, ...ideas);
  return (t, u) => {
    orbita(t, { c: [0, -.3, 0], az: -.06 + .1 * sin(t * .5), el: .08 });
    piso.material.uniforms.uZ.value = t * 1.4;
    srv.position.set(-3.1, -.5, 0); srv.scale.setScalar(.5); srv.rotation.y = .5 + u * .05;
    const B = t >= 46.11 && t < 48.66, Cc = t >= 48.66;
    orbitan(cs, srv, t, 1.9, .1); cs[1].scale.setScalar(B ? 1.5 : 1); cs[0].scale.setScalar(Cc ? 1.5 : 1);
    rl.position.set(2.1, .1, 0); rl.rotation.y = .14 * sin(t * .8);
    rl.pon(kf(t, [[47.43, 20], [47.95, 22, eo], [51.62, 22], [52.2, 20.5, eo]]) + .004 * sin(t * 9));
    pinta(rl.mh, Cc ? C.cian : C.ambar, 1.2); pinta(rl.aro.material, t >= 47.95 && t < 48.66 ? C.ambar : t >= 52.2 ? C.cian : C.blanco);
    golpe(t, 47.66, .2, .7); golpe(t, 51.95, .2, .7);
    ancla('portal', rl);
    // todos los días: la semana se va encendiendo
    dias.forEach((d, i) => { vis(d, t, 46.3, 48.66); const on = t >= 46.52 + i * .12; pinta(d.material, on ? C.verde : C.gris, on ? 1.1 : .5); d.scale.setScalar(on ? 1 + .3 * (1 - k(t, 46.52 + i * .12, .15)) : 1) });
    if (t >= 46.3 && t < 46.6) foco([0.2, 2.2, 0], 400, 1 - k(t, 46.3, .3));
    // ideas para los videos: salen hojas del servidor
    ideas.forEach((o, i) => {
      const t0 = [50.08, 50.41, 50.73][i], p = eo(k(t, t0, .4));
      llega(o, t, t0, { r: 140, d: .35 }); o.scale.setScalar(.4 + .6 * p);
      o.position.set(mix(-3.1, -1.5 + i * 1.15, p), mix(.6, -2.35 + .12 * sin(t * 1.6 + i), p) + 1.6 * sin(p * PI), 1.2); o.rotation.set(0, .4 * sin(t * 1.2 + i), (1 - p) * 2 - .12 + .12 * i);
    });
  };
});

// ───────── 0:53 · todo queda registrado en el journalctl
K.escena('journal', S[7], S[8], { polvo: .06 }, g => {
  const piso = piso0(g), c = document.createElement('canvas'); c.width = 256; c.height = 1024; const x = c.getContext('2d');
  x.fillStyle = '#0b131a'; x.fillRect(0, 0, 256, 1024);
  for (let i = 0; i < 16; i++) { x.fillStyle = ['#3DFF8A', '#e9eff3', '#49d6ff', '#e9eff3'][i % 4]; x.fillRect(18, i * 64 + 14, 40, 30); x.fillRect(72, i * 64 + 14, 60 + Math.floor(h(i) * 110), 30) }
  const tex = new K.THREE.CanvasTexture(c); tex.colorSpace = K.THREE.SRGBColorSpace; tex.wrapT = K.THREE.RepeatWrapping; tex.repeat.set(1, 2.2);
  const geo = new K.THREE.PlaneGeometry(5.6, 34); geo.translate(0, 17, 0);
  const tira = K.malla(geo, luzm('#ffffff', 1, { map: tex, alf: alf(' .:-=#journalctl') }), 0, -2.3, 2), rod = cil(.55, .55, 6.4, mat(C.blanco), 0, -2.3, 2.3, 10);
  rod.rotation.z = PI / 2; rod.material.flatShading = true;
  g.add(tira, rod);
  return (t, u) => {
    orbita(t, { c: [0, 0, 0], az: .1 * sin(t * .8), el: .1 });
    piso.material.uniforms.uZ.value = t * 1.4;
    tira.rotation.x = -1.02; tex.offset.y = -(t - S[7]) * .42 - Math.max(0, t - 54.34) * .5;
    rod.rotation.x = t * 5;
    golpe(t, 54.34, .2, .6);
  };
});

// ───────── 0:57 · si la máquina estaba apagada, Persistent hace que corra lo que se perdió al encenderla
K.escena('persistent', S[8], S[9], { polvo: .06 }, g => {
  const piso = piso0(g), srv = servidor(SRV), bt = boton(1.15), ta = cubo(1, C.cian, { alf: A_IDE });
  g.add(srv, bt, ta);
  return (t, u) => {
    orbita(t, { c: [0, -.3, 0], az: -.05 + .1 * sin(t * .5), el: .08 });
    const off = t >= 58.12 && t < 63.01;
    K.clave.intensity = off ? .28 : 3.2; K.relleno.intensity = off ? .22 : .55;
    piso.material.uniforms.uZ.value = off ? 58.12 * 1.4 : t * 1.4; piso.material.uniforms.uI.value = off ? .35 : 1;
    srv.position.set(-2.1, -1.5, 0); srv.scale.setScalar(.8); srv.rotation.y = .45 + u * .03;
    for (let i = 0; i < 4; i++) { const on = !off && Math.floor(t * 8) % 4 === i; srv.led(i, off ? C.rojo : on ? C.blanco : C.verde, off ? (i === 0 ? .9 : .12) : 1.2) }
    bt.position.set(2.6, -.6, 0); bt.rotation.y = -.25 + .12 * sin(t * .9);
    bt.pon(off ? C.rojo : C.verde, off ? .8 : 1.25);
    bt.scale.setScalar(1 - (t >= 62.85 && t < 63.01 ? .16 : 0) + (t >= 63.01 ? .22 * (1 - k(t, 63.01, .25)) : 0));
    golpe(t, 58.12, .22, .8); golpe(t, 63.01, .28, 1);
    ancla('portal', bt);
    // la tarea de las 20:30 se cae (perdida), Persistent la levanta y al encender corre
    const y = kf(t, [[58.3, 1.9], [58.75, -3.7, ei], [60.82, -3.7], [61.7, 2.1, eio]]);
    vis(ta, t, 0); ta.position.set(-2.1, y + (y > 0 ? .15 * sin(t * 2.4) : 0), y < 0 ? 2.2 : 0);
    const cor = t >= 63.01;
    ta.rotation.set(y < -3 ? .5 : t * (cor ? 6 : 1.2), y < -3 ? .7 : t * (cor ? 8 : 1.6), 0);
    tinta(ta.material, cor ? C.verde : t >= 60.82 ? C.ambar : t >= 58.3 ? C.rojo : C.cian, off && t < 60.82 ? 2.4 : 1);
    ta.scale.setScalar(1 + (t >= 59.48 ? .3 * (1 - k(t, 59.48, .25)) : 0));
    golpe(t, 58.75, .16, .5);
    ancla('ta', ta, 1.0, 0);
  };
});

// ───────── 1:04 · si algo falla, systemd-run para que se vuelva a intentar en una hora
K.escena('reintento', S[9], S[10], { polvo: .07 }, g => {
  const piso = piso0(g), m = mat(C.verde, { plano: true, emis: C.verde, ei: .3, alf: A_NOC }), G = grupo(), rl = reloj(1.25);
  const ps = []; for (let i = 0; i < 27; i++) { const o = caja(.72, .72, .72, m); o.userData.p = [i % 3 - 1, Math.floor(i / 3) % 3 - 1, Math.floor(i / 9) - 1]; ps.push(o); G.add(o) }
  g.add(G, rl);
  return (t, u) => {
    orbita(t, { c: [0, -.2, 0], az: .1 * sin(t * .5), el: .08 });
    piso.material.uniforms.uZ.value = t * 1.4;
    // la tarea revienta al fallar y se vuelve a armar para el segundo intento
    const E = kf(t, [[65.14, 0], [65.5, 1, eo], [68.07, 1.12, x => x], [69.05, 0, eio]]), ok = t >= 70.28;
    tinta(m, ok ? C.verde : t >= 68.07 ? C.ambar : t >= 65.14 ? C.rojo : C.verde);
    G.position.set(.6, .7, 0); G.rotation.set(.35, t * (ok ? 4 : .8), 0); G.scale.setScalar(1 + (ok ? .2 * (1 - k(t, 70.28, .25)) : 0));
    ps.forEach((o, i) => { const p = o.userData.p, f = .8 * (1 + E * (2.3 + 1.6 * h(i))); o.position.set(p[0] * f, p[1] * f, p[2] * f); o.rotation.set(E * h(i + 5) * 5, E * h(i + 9) * 5, 0) });
    golpe(t, 65.14, .26, 1); golpe(t, 69.05, .16, .5); golpe(t, 70.28, .22, .8);
    ancla('cu', G, 0, 2.3); ancla('portal', G);
    llega(rl, t, 68.47, { r: 210, d: .4, s: 1 }); rl.position.set(-3.3, -2.5, 0); rl.rotation.y = .15 * sin(t); rl.pon(kf(t, [[69.2, 22], [70.2, 23, x => x]]));
    pinta(rl.aro.material, ok ? C.verde : C.blanco);
    ancla('rl', rl, 1.75, .6);
  };
});

// ───────── 1:11 · que tus dos ejecuciones no se encimen · con systemd, si una sigue corriendo no inicia la otra
K.escena('encimen', S[10], S[11], { polvo: .07 }, g => {
  const piso = piso0(g, -6), riel = caja(13, .22, 1.6, mat(C.gris), 0, -2.0, 0);
  const A_E = alf(' .:-=#12ejecucion'), e1 = caja(2.8, 1.4, 1.4, mat(C.verde, { plano: true, emis: C.verde, ei: .3, alf: A_E })), e2 = caja(2.8, 1.4, 1.4, mat(C.ambar, { plano: true, emis: C.ambar, ei: .3, alf: A_E }));
  const puerta = grupo(), brazo = grupo(-1.3, -.35, .9), mb = luzm(C.verde, 1.1), rueda = engrane(.62, 8, { color: C.blanco, g: .3 });
  puerta.add(caja(.4, 4.3, .4, mat(C.blanco), -1.3, .1, -.9), caja(.4, 4.3, .4, mat(C.blanco), -1.3, .1, .9), caja(.5, .5, 2.4, mat(C.blanco), -1.3, 2.4, 0), brazo);
  brazo.add(caja(.42, 3.0, .42, mb, 0, 1.5, 0));
  const dos = rotulo('2', { alto: 4.2, color: C.verde, alf: alf(' .:2') });
  g.add(riel, e1, e2, puerta, rueda, dos);
  return (t, u) => {
    orbita(t, { c: [0, .1, 0], d: 30, az: -.16 + .08 * sin(t * .5), el: .16 });
    piso.material.uniforms.uZ.value = t * 1.4;
    const B = t >= 75.05, choque = t >= 74.37 && !B, cae = B ? ei(k(t, 75.05, .3)) * 9 : 0;
    riel.position.y = -2.0;
    llega(dos, t, S[10], { r: 400, d: .5, s: 1 }); dos.position.set(0, 0, 1); dos.rotation.y = .55 * sin(t * 1.5); sale(dos, t, 72.75); golpe(t, 71.53, .2, .7);
    if (!B || t < 75.4) {
      // sin cuidado: la segunda alcanza a la primera y se enciman
      llega(e1, t, 72.7, { r: 230, d: .4 }); llega(e2, t, 73.3, { r: 230, d: .4 });
      const tm = choque ? .07 * sin(t * 70) * Math.exp(-(t - 74.37) * 5) : 0;
      e1.position.set(kf(t, [[72.7, -8], [73.15, -1.2, eo], [74.37, .9, x => x]]) + tm, -1.2 - cae, 0);
      e2.position.set(kf(t, [[73.3, -8], [74.37, -.5, ei]]) - tm, -.95 - cae * 1.2, .5);
      e1.rotation.z = 0; e2.rotation.z = choque || B ? .1 : 0;
      tinta(e1.material, choque || B ? C.rojo : C.verde); tinta(e2.material, choque || B ? C.rojo : C.ambar);
      rueda.visible = false;
    } else {
      // con systemd: mientras la primera corre, la barrera no deja arrancar a la otra
      llega(e1, t, 75.45, { r: 230, d: .4 }); e1.position.set(2.3 + .05 * sin(t * 30), -1.2, 0); e1.rotation.z = 0; tinta(e1.material, C.verde);
      llega(rueda, t, 75.8, { r: 120, d: .3 }); rueda.position.set(2.3, .15, 0); rueda.rotation.z = t * 4;
      llega(e2, t, 77.40, { r: 230, d: .4 }); e2.position.set(kf(t, [[77.40, -9], [78.6, -3.0, eo]]), -1.2, 0); e2.rotation.z = 0;
      tinta(e2.material, t >= 78.66 ? C.gris : C.ambar);
    }
    golpe(t, 74.37, .26, 1);
    llega(puerta, t, 75.26, { r: 300, d: .45 }); puerta.position.set(0, -2.0, 0);
    brazo.rotation.z = kf(t, [[75.26, 0], [78.66, 0], [78.76, PI / 2, ei]]) ; pinta(mb, t >= 78.66 ? C.rojo : C.verde, 1.2);
    golpe(t, 78.76, .22, .9);
    ancla('portal', rueda);
    ancla('e1', e1, 0, 1.25); ancla('e2', e2, 0, B ? 1.25 : 1.6); ancla('pu', [-1.3, .9, 0], 0, 0);
  };
});

// ───────── 1:21 · tu tarea no tiene tus variables de entorno · a mano sí y sola no · usa rutas completas
K.escena('entorno', S[11], S[12], { polvo: .07 }, g => {
  const piso = piso0(g), A_P = alf(' .:-=/usrbinlocal#');
  const losa = c => caja(4.3, .64, 1.8, mat(c, { plano: true, emis: c, ei: .22, alf: A_P }));
  const izq = [0, 1, 2, 3].map(() => losa(C.cian)), der = [0, 1].map(() => losa(C.ambar));
  const n1 = bola(.5, mat(C.blanco, { emis: C.blanco, ei: .3 })), n2 = bola(.5, mat(C.blanco, { emis: C.blanco, ei: .3 }));
  const ta = cubo(1.3, C.ambar, { alf: A_NOC }), nd = bola(.7, mat(C.blanco, { emis: C.blanco, ei: .3, alf: alf(' .:nodeNODE@') })), pu = [0, 1, 2, 3, 4].map(() => caja(.82, .4, 1.2, mat(C.verde, { plano: true, emis: C.verde, ei: .3, alf: A_P })));
  const tres = rotulo('3', { alto: 4.4, color: C.verde, alf: alf(' .:3') }), tb = cubo(1.1, C.ambar, { alf: A_NOC });
  g.add(...izq, ...der, n1, n2, ta, nd, ...pu, tres, tb);
  return (t, u) => {
    orbita(t, { c: [0, -.4, 0], az: .08 * sin(t * .45), el: .13 });
    piso.material.uniforms.uZ.value = t * 1.4;
    const fin = t >= 89.8, cae = ei(k(t, 89.8, .3)) * 9;
    llega(tres, t, S[11], { r: 400, d: .5, s: 1 }); tres.position.set(-1.6, -.6, 1); tres.rotation.y = .55 * sin(t * 1.5); sale(tres, t, 82.36); golpe(t, 80.87, .2, .7);
    // «tu tarea» llega sola, sin nada encima: flota sobre el lugar de su pila
    llega(tb, t, 81.39, { r: 200, d: .4, s: 1 }); tb.visible = tb.visible && t < 89.8; tb.position.set(2.62, kf(t, [[82.3, -1.6], [82.7, .45, eio]]) + .12 * sin(t * 2), 0); tb.rotation.set(.4, t * .9, 0);
    // dos pilas: lo que trae tu terminal (4 rutas) y lo que trae la tarea (2)
    izq.forEach((o, i) => { const t0 = 83.95 + i * .13; llega(o, t, t0, { r: 240, d: .35 }); o.visible = o.visible && t < 90.1; o.position.set(-2.62, -3.2 + i * .8 + 2.5 * (1 - eo(k(t, t0, .22))) - cae, 0); ancla('i' + i, o, 0, 0) });
    der.forEach((o, i) => { const t0 = 82.42 + i * .2; llega(o, t, t0, { r: 240, d: .35 }); o.visible = o.visible && t < 90.1; o.position.set(2.62, -3.2 + i * .8 + 2.5 * (1 - eo(k(t, t0, .22))) - cae * 1.2, 0); ancla('d' + i, o, 0, 0) });
    ancla('ti', [-2.62, .55, 0]); ancla('td', [2.62, 1.55, 0]);
    // la prueba: «node» cae en cada pila; a mano se queda, sola se va de largo
    vis(n1, t, 86.07, 89.8); n1.position.set(-2.62, kf(t, [[86.07, 4.5], [86.48, .7, ei]]) + (t > 86.48 ? .5 * Math.abs(sin((t - 86.48) * 8)) * Math.exp(-(t - 86.48) * 4) : 0), .3);
    tinta(n1.material, t >= 86.48 ? C.verde : C.blanco); golpe(t, 86.48, .16, .5);
    vis(n2, t, 87.5, 88.6); n2.position.set(2.62 + Math.max(0, t - 87.8) * 3.2, kf(t, [[87.5, 4.5], [87.8, -.9, ei], [87.98, .1, eo], [88.5, -7, ei]]), .3);
    tinta(n2.material, t >= 87.8 ? C.rojo : C.blanco); golpe(t, 87.8, .2, .8);
    golpe(t, 89.46, .22, .8);
    // rutas completas: un puente pieza por pieza de la tarea hasta node
    llega(ta, t, 89.95, { r: 200, d: .4, s: 1 }); ta.position.set(-3.5, -1.0, 0); ta.rotation.set(.4, t * (t >= 91.3 ? 3 : .9), 0); tinta(ta.material, t >= 91.3 ? C.verde : C.ambar);
    llega(nd, t, 90.1, { r: 180, d: .4, s: 1 }); nd.position.set(3.5, -1.0, 0);
    pu.forEach((o, i) => { const t0 = 90.93 + i * .075; llega(o, t, t0, { r: 90, d: .2 }); o.position.set(-2.1 + i * 1.05, -1.0 + 1.5 * (1 - eo(k(t, t0, .14))), 0) });
    golpe(t, 91.3, .24, .9);
    ancla('pu', [0, -2.0, 0]); ancla('portal', nd);
  };
});

// ───────── 1:33 · ojo: perfecto para una sola máquina; con varios servidores, un programador central
K.escena('central', S[12], S[13], { polvo: .07 }, g => {
  const piso = piso0(g), ojo = rotulo('!', { alto: 2.1, color: C.magenta, alf: alf(' .:!ojoOJO') });
  const P = [[0, -1.5], [-3.5, .35], [3.5, .35], [-3.5, -3.3], [3.5, -3.3]];
  // más máquinas al fondo (sin nombre): al alejarse la cámara, la máquina era una entre muchas (todas quedan fuera del encuadre
  // cercano del principio, para que aparezcan solo al alejarse)
  const EX = [[-6.4, -1.2, -7], [6.4, -1.2, -7], [-6.2, 2.8, -9], [6.2, 2.8, -9], [-4.6, 4.8, -12], [4.6, 4.8, -12], [-8.6, -4.6, -9], [8.6, -4.6, -9]];
  const mk = () => { const G = grupo(), s_ = servidor(SRV), r = reloj(.62); s_.scale.setScalar(.34); r.position.set(0, 1.55, 0); G.add(s_, r); G.s = s_; G.r = r; return G };
  const sv = P.map(mk), ex = EX.map(mk);
  const hub = grupo(), hr = reloj(1.15, { hora: C.ambar }), he = engrane(1.75, 12, { color: C.ambar, hoyo: .7, g: .4 }); hub.add(he, hr);
  const HP = [0, 2.35, 0], ml = luzm(C.ambar, 1.1), ln = [...P.map(p => [p[0], p[1] + 1.6, 0]), ...EX.map(p => [p[0], p[1] + 1.6, p[2]])].map(q => enlace(HP, q, .09, ml));
  g.add(ojo, ...sv, ...ex, hub, ...ln);
  return (t, u) => {
    // de cerca a una sola máquina (93.0–96.3) → la cámara se aleja mientras dice «varios servidores» (96.3–97.75)
    const ab = eio(k(t, 96.3, 1.45));
    orbita(t, { c: [0, mix(-1.5, -.5, ab), 0], d: mix(13, 37, ab), az: .05 + .1 * sin(t * .5), el: mix(.04, .1, ab) });
    piso.material.uniforms.uZ.value = t * 1.4;
    llega(ojo, t, 93.05, { r: 500, d: .4, s: 1 }); ojo.position.set(1.05, -1.2, 2.5); ojo.rotation.y = .5 * sin(t * 3); ojo.scale.setScalar(1 + .1 * sin(t * 14)); sale(ojo, t, 93.95);
    golpe(t, 93.23, .26, 1); golpe(t, 95.43, .18, .5);
    const sinc = t >= 100.99;
    [...sv, ...ex].forEach((G, i) => {
      if (i === 0) llega(G, t, S[12], { r: 360, d: .5 }); else G.visible = true;
      const p_ = i < 5 ? [...P[i], 0] : EX[i - 5];
      G.position.set(...p_); G.scale.setScalar(1 + (sinc ? .15 * (1 - k(t, 100.99 + (i % 5) * .03, .25)) : 0)); G.rotation.y = .35 * sin(t * .7 + i * 1.3);
      // cada servidor con su propio reloj: cada quien por su lado… hasta que el central los pone a la misma hora
      G.r.pon(sinc ? 3 + (t - 100.99) * 1.2 : 1 + i * 2.6 + t * (.5 + (i % 5) * .33));
      pinta(G.r.aro.material, sinc ? C.ambar : C.blanco); pinta(G.r.mh, sinc ? C.ambar : [C.verde, C.cian, C.rojo, C.magenta, C.blanco][i % 5], 1.2);
      if (i < 5) ancla('s' + i, G, 0, -1.2);
    });
    llega(hub, t, 100.32, { r: 300, d: .45 }); hub.position.set(HP[0], mix(7, HP[1], eo(k(t, 100.32, .3))), 0); he.rotation.z = t * 1.1; hr.pon(3 + (t - 100.99) * 1.2); hub.rotation.y = .2 * sin(t * .9);
    ln.forEach((o, i) => vis(o, t, 100.5 + (i % 5) * .08 + (i >= 5 ? .2 : 0)));
    golpe(t, 100.32, .22, .8); golpe(t, 100.99, .24, 1);
    ancla('portal', hr);
  };
});

// ───────── 1:42 · ¿qué dejarías corriendo solo mientras tú duermes?
K.escena('turno', S[13], S[14], { polvo: .12, pc: '#8aa0c8' }, g => {
  const piso = piso0(g), lun = luna(2.1), srv = servidor(SRV), q = rotulo('?', { alto: 1.9, color: C.ambar, alf: alf(' .:?') });
  const zs = [1.4, 2.0, 2.7].map(a => rotulo('z', { alto: a, color: C.cian, alf: alf(' .:zZ'), capas: 3 }));
  g.add(lun, srv, q, ...zs);
  return (t, u) => {
    orbita(t, { c: [0, -.3, 0], az: -.1 + .1 * sin(t * .5), el: .09 });
    piso.material.uniforms.uZ.value = t * 1.4;
    lun.position.set(2.5, .3, -4); lun.rotation.y = -.5 + u * .12;
    srv.position.set(-2.3, -1.9, 0); srv.scale.setScalar(.66); srv.rotation.y = .5 + u * .06;
    for (let i = 0; i < 4; i++) { const on = Math.floor(t * 6) % 4 === i; srv.led(i, on ? C.blanco : C.verde, on ? 1.5 : 1.1) }
    llega(q, t, 103.04, { r: 200, d: .4, s: 1 }); const an = t * 1.9; q.position.set(-2.3 + cos(an) * 2.5, -1.4, sin(an) * 2.5); q.rotation.y = .4 * sin(t * 2);
    zs.forEach((z, i) => { const f = ((t - 104.43) * .8 + i * .33) % 1; vis(z, t, 104.43 + i * .2); z.position.set(.6 + i * 1.5 + .3 * sin(t * 2 + i), -3.6 + f * 2.2 + i * .7, 1.5); z.rotation.z = .25 * sin(t * 1.5 + i) });
    golpe(t, 105.07, .2, .6);
  };
});

// ───────── cierre · nos vemos en un próximo Readme
K.escena('cierre', S[14], S[15], { polvo: .1 }, g => {
  const piso = piso0(g), doc = archivo(3.4, 4.4, { n: 4, alf: alf(' .:#=-READMEreadme') }), gato = rotulo('#', { alto: 1.5, color: C.verde, alf: alf(' .:#') });
  const cs = [C.verde, C.ambar, C.cian].map(c => cubo(.7, c));
  doc.add(gato); gato.position.set(-.75, 1.25, .4);
  g.add(doc, ...cs);
  return (t, u) => {
    orbita(t, { c: [0, -.3, 0], d: mix(35.8, 31, eo(k(t, S[14], 2.8))), az: .12 * sin(t * .7), el: .08 });
    piso.material.uniforms.uZ.value = t * 1.4;
    doc.position.set(0, -1.15, 0); doc.rotation.y = .5 * sin(t * 1.1) + (t >= 107.19 ? (1 - eo(k(t, 107.19, .5))) * PI * 2 : 0); doc.rotation.x = -.08;
    doc.scale.setScalar(1 + (t >= 107.19 ? .12 * (1 - k(t, 107.19, .3)) : 0));
    cs.forEach((c, i) => { llega(c, t, 106.2 + i * .3, { r: 110, d: .3, s: 1 }); const an = t * 1.6 + i * PI * 2 / 3; c.position.set(cos(an) * 3.3, -1.15 + .8 * sin(an * .7 + i), sin(an) * 3.3); c.rotation.set(t * 1.5, t * 2, 0) });
    golpe(t, 107.19, .26, 1);
  };
});
