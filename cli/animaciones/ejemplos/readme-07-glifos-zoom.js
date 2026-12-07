// Mundo de El Readme #07 (por qué tu IA te contesta distinto: temperatura, top-p y semilla) en estilo «Glifos · Zoom».
// Lo incrusta readme-07-glifos-zoom.py en cada página. Hilo visual: la RIFA de palabras («El cielo es ___»): barras de
// probabilidad, una tómbola con 20 boletos, boletos que se juntan o se reparten con la temperatura, una papelera para top-p y un
// dado con candado para la semilla. Cada escena declara K.ancla('portal', …) en el objeto por el que se entra a la siguiente.
// Cámara a d = 30 (1 unidad del mundo en z = 0 ≈ 119 px; todo cabe en x ∈ [−4.1, 4.1]). El golpe solo engorda a 36 px.
const { C, cl, k, eo, ei, eio, eb, mix, kf, h, alf, mat, luzm, pinta, malla, caja, cil, bola, toro, grupo, forma, rotulo, servidor, reloj, archivo, enlace, llega, sale, gordo, foco, ancla, orbita, suelo } = K;
const S = T.S, PI = Math.PI, sin = Math.sin, cos = Math.cos;
const golpe = (t, t0, d = .22, f = 1) => K.golpe(t, t0, d, f * .45);
const vis = (o, t, a, b = 1e9) => { o.visible = t >= a - 1e-6 && t < b - 1e-6; return o.visible };
const piso0 = (g, y = -4.5) => { const p = suelo(y); g.add(p); return p };
const tinta = (m, c, i = 1) => { pinta(m, c, i); if (m.emissive) m.emissive.set(c) };
const late = (t, t0, a = .12, d = .25) => 1 + (t >= t0 ? a * (1 - k(t, t0, d)) : 0);
const cam = (t, o = {}) => orbita(t, { c: [0, -.3, 0], d: 30, az: .05 * sin(t * .5), el: .09, ...o });
const piso = (g) => { const p = piso0(g); return t => { p.material.uniforms.uZ.value = t * 1.4 } };

// las cinco palabras de la rifa (ejemplo de la siguiente palabra en «El cielo es ___») y sus probabilidades
const PAL = [['azul', '#3d6fd6', 60], ['gris', '#9aa5b0', 20], ['nublado', '#1fa3a0', 10], ['rojo', C.rojo, 6], ['verde', C.verde, 4]];
const COLP = PAL.map(p => p[1]);
const A_BOL = alf(' .:-=+#%@boleto'), A_MOD = alf(' .:-=+*#%@IA'), A_TER = alf(' .:_>$#|=-');
// 20 boletos repartidos según cuántos tiene cada palabra
const reparto = cs => { const o = []; cs.forEach((n, i) => { for (let j = 0; j < n; j++) o.push(i) }); while (o.length < 20) o.push(0); return o };

// ---------- primitivas del episodio ----------
const modelo = (r = 1.3, c = '#b8a2ff') => malla(new THREE.IcosahedronGeometry(r, 0), mat(c, { plano: true, emis: c, ei: .22, alf: A_MOD }));
const burbuja = (c, w = 1.3) => { const G = grupo(), m = mat(c, { emis: c, ei: .22 }); G.add(caja(w, .62, .22, m), forma([[-.4, -.3], [-.1, -.3], [-.45, -.6]], .22, m)); G.m = m; return G };
const marca = (ok, s = 1) => {
  const m = luzm(ok ? C.verde : C.rojo, 1.3), G = grupo();
  if (ok) G.add(forma([[-.5, .05], [-.18, -.3], [.5, .38], [.38, .5], [-.18, -.08], [-.38, .17]].map(p => [p[0] * s, p[1] * s]), .25, m));
  else { const a = caja(.22 * s, 1.1 * s, .25, m), b = caja(.22 * s, 1.1 * s, .25, m); a.rotation.z = PI / 4; b.rotation.z = -PI / 4; G.add(a, b) }
  return G;
};
// termómetro: tubo, bulbo y columna que sube (G.nivel(0–1, color))
const termo = (hh = 3.6) => {
  const G = grupo(), a = alf(' .:-=|#%@0O');
  G.add(cil(.26, .26, hh, mat('#dfe7ee', { alf: a }), 0, hh / 2 - .2, 0, 20));
  G.bulbo = bola(.55, mat(C.rojo, { emis: C.rojo, ei: .35, alf: a })); G.add(G.bulbo);
  G.col = cil(.17, .17, 1, luzm(C.rojo, 1.2, { alf: a }), 0, 0, .14, 16); G.add(G.col);
  for (let i = 0; i < 5; i++) G.add(caja(.32, .06, .06, luzm(C.gris, .8), .38, .5 + i * (hh - .9) / 4, 0));
  G.nivel = (f, c) => { const L = .2 + f * (hh - .7); G.col.scale.y = L; G.col.position.y = L / 2; pinta(G.col.material, c, 1.2); tinta(G.bulbo.material, c) };
  return G;
};
// perilla de control: disco de frente, aro y una aguja (G.gira(ángulo))
const perilla = (r = .85) => {
  const G = grupo(), a = alf(' .:-=|#O0'), d = cil(r, r, .3, mat('#8796a3', { alf: a }), 0, 0, 0, 32); d.rotation.x = PI / 2;
  G.aguja = grupo(); G.aguja.add(caja(.14, r * .8, .1, luzm(C.blanco, 1.2), 0, r * .4, .2)); G.add(d, toro(r * 1.08, .07, mat(C.blanco, { alf: a })), G.aguja, bola(.14, luzm(C.ambar, 1.3), 0, 0, .25));
  G.gira = an => { G.aguja.rotation.z = an };
  return G;
};
const boleto = (c) => caja(.9, .55, .12, mat(c, { emis: c, ei: .3, plano: true, alf: A_BOL }));
const tombola = (r = 1.9) => {
  const G = grupo(), m = mat('#cfd9e2', { alf: alf(' .:-=|/\\#') });
  G.add(toro(r, .09, m, 0, 0, .8), toro(r, .09, m, 0, 0, -.8));
  for (let i = 0; i < 8; i++) { const an = i / 8 * PI * 2; G.add(enlace([cos(an) * r, sin(an) * r, .8], [cos(an) * r, sin(an) * r, -.8], .06, m)) }
  return G;
};
// dado con puntos oscuros (se leen como huecos en la rejilla)
const dado = (l = 1.6) => {
  const G = grupo(), m = mat(C.blanco, { alf: alf(' .:-=+#%@') }), pm = mat('#05070a');
  G.add(caja(l, l, l, m));
  const pip = (x, y, z) => G.add(bola(l * .09, pm, x, y, z));
  const f = l / 2 + .01, q = l * .26;
  [[0, 0], [-q, -q], [q, q], [-q, q], [q, -q]].forEach(([x, y]) => pip(x, y, f));               // 5 al frente
  [[-q, -q], [q, q]].forEach(([x, z]) => pip(x, f, z));                                        // 2 arriba
  [[-q, -q], [0, 0], [q, q]].forEach(([y, z]) => pip(f, y, z));                                // 3 a un lado
  return G;
};
const candado = () => {
  const G = grupo(), a = alf(' .:-=n#U');
  G.add(caja(1.1, .85, .45, mat(C.ambar, { emis: C.ambar, ei: .25, plano: true, alf: a })));
  G.arco = toro(.36, .1, mat('#cfd9e2', { alf: a }), 0, 0, 0, PI); G.add(G.arco);
  G.add(bola(.1, mat('#05070a'), 0, -.05, .24));
  G.cierra = p => { G.arco.position.y = .42 + .35 * (1 - p) };
  return G;
};
const papelera = () => { const G = grupo(), m = mat('#9fb3c2', { alf: alf(' .:-=|U#') }); G.add(cil(.8, .6, 1.4, m, 0, 0, 0, 24)); const aro = toro(.8, .07, mat(C.blanco), 0, .7, 0); aro.rotation.x = PI / 2; G.add(aro); return G };
// marco de terminal (fondo negro: queda vacío de glifos y el texto nítido va encima)
const term = (w, hh) => {
  const G = grupo(), b = .14, mb = mat('#9fb3c2', { alf: A_TER });
  G.add(caja(w, hh, .24, mat('#05080b', { alf: A_TER }), 0, 0, -.02));
  G.add(caja(w, b, .3, mb, 0, hh / 2 - b / 2, 0), caja(w, b, .3, mb, 0, -hh / 2 + b / 2, 0), caja(b, hh, .3, mb, -w / 2 + b / 2, 0, 0), caja(b, hh, .3, mb, w / 2 - b / 2, 0, 0));
  G.add(caja(w, .4, .3, mat('#dfe7ee', { alf: A_TER }), 0, hh / 2 - .2, .01));
  return G;
};
// barras de probabilidad (una por palabra): G.barras[i], base en y0
const barras = (xs, y0, alto = 3.2) => PAL.map(([, c, v], i) => {
  const b = caja(.8, .2 + v / 60 * alto, .5, mat(c, { emis: c, ei: .3, plano: true, alf: A_BOL }));
  b.userData.h = .2 + v / 60 * alto; b.position.set(xs[i], y0 + b.userData.h / 2, 0); return b;
});

// ───────── 0:00 · Le pregunté lo mismo 5 veces a mi IA y me contestó 5 cosas diferentes. Y no está fallando
const T_P = [.95, 1.3, 1.65, 2.04, 2.45], T_R = [3.0, 3.3, 3.6, 3.9, 4.2];
K.escena('gancho', S[0], S[1], { polvo: .09 }, g => {
  const fl = piso(g), ia = modelo(1.25), q = T_P.map(() => burbuja(C.blanco, 1.5)), r = T_R.map((_, i) => burbuja(COLP[i], 1.5)), ok = marca(true, 1.2);
  g.add(ia, ...q, ...r, ok);
  return (t, u) => {
    const e0 = eo(k(t, 0, 1.4));
    orbita(t, { c: [0, mix(.3, -.3, e0), 0], d: mix(12, 30, e0), az: mix(-.7, -.05, e0) + u * .02, el: mix(.25, .09, e0) });
    gordo(1 - k(t, .1, .8)); fl(t);
    ia.position.set(0, .2, 0); ia.rotation.set(t * .5, t * .8, 0); ia.scale.setScalar(late(t, 3.0, .1) * late(t, 6.39, .14));
    const y = i => 1.9 - i * .95;
    q.forEach((o, i) => { llega(o, t, T_P[i], { r: 120, d: .3, s: 1 }); o.position.set(-2.95, y(i), 0) });
    r.forEach((o, i) => { llega(o, t, T_R[i], { r: 120, d: .3, s: 1 }); o.position.set(2.95, y(i), 0); o.rotation.y = .1 * sin(t * 2 + i) });
    tinta(ia.material, t >= 5.66 ? C.verde : '#b8a2ff');
    llega(ok, t, 6.39, { r: 200, d: .3, s: 1 }); ok.position.set(1.05, 1.2, 1.4);
    golpe(t, 4.53, .2, .8); golpe(t, 6.39, .22, .8);
    r.forEach((o, i) => ancla('r' + i, o, 0, 0));
    ancla('portal', ia);
  };
});

// ───────── 0:08 · tres cosas que deciden qué tanto cambia la respuesta
K.escena('tres', S[1], S[2], { polvo: .08 }, g => {
  const fl = piso(g), P = [0, 1, 2].map(() => perilla()), N = ['1', '2', '3'].map(n => rotulo(n, { alto: 1.0, color: C.rojo, alf: alf(' .:123') })), res = burbuja('#3d6fd6', 2.4);
  g.add(...P, ...N, res);
  const T0 = [8.44, 8.6, 8.76];
  return (t, u) => {
    cam(t); fl(t);
    P.forEach((o, i) => {
      llega(o, t, i ? T0[i] : S[1], { r: 160, d: .4, s: 1 });
      o.position.set(-2.7 + i * 2.7, .55, 0);
      o.gira(kf(t, [[T0[i], -.8], [T0[i] + .5, -.8 + .9 * (i + 1), eo], [10.28 + i * .1, 1.6 - .8 * i, eio], [11.4, -.3 + .5 * i, eio]]));
      llega(N[i], t, T0[i], { r: 100, d: .3, s: 1 }); N[i].position.set(-2.7 + i * 2.7, 1.95, 0);
    });
    // la respuesta cambia de color con cada vuelta de las perillas
    llega(res, t, 10.28, { r: 160, d: .3, s: 1 }); res.position.set(0, -1.75, .4);
    const ci = t >= 11.3 ? 4 : t >= 10.9 ? 2 : 0; tinta(res.m, COLP[ci]); res.scale.multiplyScalar(late(t, 10.9, .1) * late(t, 11.3, .1));
    golpe(t, 8.44, .2, .6); golpe(t, 10.28, .2, .6);
    ancla('portal', P[0]);
  };
});

// ───────── 0:12 · 1. la temperatura — en 0 casi igual las 5 veces; en 1.2, todas distintas
K.escena('temp', S[2], S[3], { polvo: .08 }, g => {
  const fl = piso(g), te = termo(3.6), L = [0, 1, 2, 3, 4].map(() => burbuja('#3d6fd6', 1.4)), R = [0, 1, 2, 3, 4].map((_, i) => burbuja(COLP[i], 1.4));
  g.add(te, ...L, ...R);
  return (t, u) => {
    cam(t); fl(t);
    llega(te, t, S[2], { r: 280, d: .5 }); te.position.set(0, -1.55, 0); te.rotation.y = .1 * sin(t * .8); te.scale.setScalar(late(t, 13.06, .1) * late(t, 17.25, .12));
    const f = kf(t, [[14.15, .35], [14.4, .04, eo], [17.25, .04], [18.15, .95, eio]]);
    te.nivel(f, t >= 17.6 ? C.rojo : t >= 14.15 ? '#3d6fd6' : C.ambar);
    const y = i => 1.75 - i * .78;
    L.forEach((o, i) => { llega(o, t, 14.6 + i * .3, { r: 110, d: .3, s: 1 }); o.position.set(-2.75, y(i), 0) });
    R.forEach((o, i) => { llega(o, t, 17.55 + i * .3, { r: 110, d: .3, s: 1 }); o.position.set(2.75, y(i), 0); o.rotation.z = .06 * sin(t * 3 + i) });
    golpe(t, 14.15, .2, .6); golpe(t, 17.25, .22, .8); golpe(t, 19.17, .2, .6);
    L.forEach((o, i) => ancla('l' + i, o)); R.forEach((o, i) => ancla('d' + i, o));
    ancla('izq', [-2.75, 2.45, 0]); ancla('der', [2.75, 2.45, 0]); ancla('izqb', [-2.75, -2.3, 0]); ancla('derb', [2.75, -2.3, 0]);
    ancla('portal', te.bulbo);
  };
});

// ───────── 0:20 · ¿por qué pasa? no escoge directo: calcula qué tan probable es cada palabra y luego la sortea — como una rifa
const GIRO = [0, 1, 2, 3, 4, 5, 6, 7, 8].map(i => 28.03 + i * .11);
K.escena('sorteo', S[3], S[4], { polvo: .08 }, g => {
  const fl = piso(g), ia = modelo(1.1), XS = [-3.2, -1.6, 0, 1.6, 3.2], B = barras(XS, -2.3), tom = tombola(1.95);
  const cols = reparto([12, 4, 2, 1, 1]), bol = cols.map(c => boleto(COLP[c]));
  g.add(ia, ...B, tom, ...bol);
  return (t, u) => {
    cam(t); fl(t);
    llega(ia, t, S[3], { r: 260, d: .5, s: 1 }); ia.position.set(0, .4, 0); ia.rotation.set(t * .5, t * .8, 0); sale(ia, t, 24.85);
    golpe(t, 22.5, .18, .5);
    // las probabilidades: una barra por palabra; el sorteo salta de barra en barra y cae en «azul»
    let sel = -1; GIRO.forEach((q, j) => { if (t >= q) sel = j % 5 }); if (t >= GIRO[8]) sel = 0;
    B.forEach((b, i) => {
      llega(b, t, 24.95 + i * .25, { r: 120, d: .3 }); vis(b, t, 24.95 + i * .25, 29.22);
      const s = t >= 25.0 + i * .25 ? eo(k(t, 25.0 + i * .25, .35)) : .01;
      b.scale.set(1, Math.max(.01, s), 1); b.position.y = -2.3 + b.userData.h * s / 2;
      const on = sel === i && t < 29.2; b.position.z = on ? .6 : 0; tinta(b.material, PAL[i][1], on ? 1.5 : 1);
      ancla('b' + i, [XS[i], i % 2 ? -3.0 : -2.6, 0]); ancla('p' + i, [XS[i], -2.3 + b.userData.h + .35, 0]);
    });
    golpe(t, 28.03, .16, .4); golpe(t, GIRO[8], .22, .8);
    // la rifa: una tómbola con 20 boletos (12 de «azul», 4 de «gris», 2 de «nublado», 1 de «rojo», 1 de «verde»)
    llega(tom, t, 29.25, { r: 320, d: .5, s: 1 }); tom.position.set(0, .1, 0); tom.rotation.z = (t - 29.25) * 1.3;
    bol.forEach((o, i) => {
      llega(o, t, 29.4 + i * .03, { r: 80, d: .25 });
      const an = h(i) * PI * 2 + (t - 29.25) * (1.3 + .4 * h(i + 3)), rr = .4 + 1.15 * h(i + 7);
      o.position.set(cos(an) * rr, .1 + sin(an) * rr, (h(i + 11) - .5) * 1.2); o.rotation.set(t * (1 + h(i)) * .5, t * (1.3 + h(i + 1)) * .5, 0);
      o.scale.setScalar(1.35 * (cols[i] === 0 && t >= 31.88 ? late(t, 31.88 + i * .02, .35, .4) * (t >= 33.86 ? 1.15 : 1) : 1));
    });
    golpe(t, 30.41, .22, .7); golpe(t, 33.86, .22, .8);
    ancla('portal', bol[0]);
  };
});

// ───────── 0:35 · temperatura baja: casi siempre gana la favorita; alta: los boletos se reparten — por eso va cambiando
const FASES = [[0, [12, 4, 2, 1, 1]], [35.89, [19, 1, 0, 0, 0]], [39.13, [6, 5, 4, 3, 2]]];
K.escena('reparte', S[4], S[5], { polvo: .08 }, g => {
  const fl = piso(g), bol = Array.from({ length: 20 }, () => boleto('#3d6fd6')), riel = caja(6.2, .22, .3, mat('#8796a3')), perno = bola(.32, luzm(C.ambar, 1.3)), fill = caja(1, .24, .32, luzm('#3d6fd6', 1.1));
  const SAL = [41.95, 42.25, 42.55], GAN = [0, 2, 1];
  g.add(...bol, riel, perno, fill);
  return (t, u) => {
    cam(t); fl(t);
    let fi = 0; FASES.forEach((f, j) => { if (t >= f[0]) fi = j });
    const cols = reparto(FASES[fi][1]), prev = reparto(FASES[Math.max(0, fi - 1)][1]), tf = FASES[fi][0];
    bol.forEach((o, i) => {
      llega(o, t, S[4], { r: 300, d: .5 });
      const p = fi ? k(t, tf + i * .025, .35) : 1, c = p < .5 ? prev[i] : cols[i];
      o.position.set(-2.4 + (i % 5) * 1.2, 1.55 - Math.floor(i / 5) * .82, 0); o.rotation.set(0, PI * eio(p), 0);
      tinta(o.material, COLP[c]);
      // los tres sorteos: un boleto se enciende por sorteo
      const gana = SAL.findIndex((s0, j) => t >= s0 && t < s0 + .28 && cols[i] === GAN[j] && i === cols.indexOf(GAN[j]));
      o.scale.setScalar(gana >= 0 ? 1.35 : 1); o.position.z = gana >= 0 ? .7 : 0;
    });
    // el deslizador de la temperatura
    const v = kf(t, [[35.89, .45], [36.4, .06, eo], [39.13, .06], [39.73, .92, eio]]), c = t >= 39.13 ? C.rojo : t >= 35.89 ? '#3d6fd6' : C.ambar;
    riel.position.set(0, -2.25, 0); perno.position.set(-3.1 + 6.2 * v, -2.25, .25); pinta(perno.material, c, 1.3);
    fill.scale.x = Math.max(.01, 6.2 * v); fill.position.set(-3.1 + 3.1 * v, -2.25, .05); pinta(fill.material, c, 1.1);
    golpe(t, 35.89, .2, .6); golpe(t, 39.13, .22, .8); SAL.forEach(s0 => golpe(t, s0, .14, .4));
  };
});

// ───────── 0:44 · En Ollama, la temperatura la cambias con /set parameter temperature, y ahí le asignas el número
K.escena('ollama', S[5], S[6], { polvo: .07 }, g => {
  const fl = piso(g), tr = term(8.1, 3.9), te = termo(2.6), cero = rotulo('0', { alto: 1.3, color: C.ambar, alf: alf(' .:0O') });
  g.add(tr, te, cero);
  return (t, u) => {
    cam(t, { az: .03 * sin(t * .5) }); fl(t);
    llega(tr, t, S[5], { r: 320, d: .5 }); tr.position.set(0, -.75, 0);
    llega(te, t, 44.56, { r: 160, d: .35, s: 1 }); te.position.set(2.9, 1.2, -.8); te.scale.multiplyScalar(.75);
    te.nivel(kf(t, [[49.94, .6], [50.4, .04, eo]]), t >= 49.94 ? '#3d6fd6' : C.ambar);
    // el número sale de la terminal y se va al termómetro
    const p = k(t, 49.94, .45); vis(cero, t, 49.94, 50.5);
    cero.position.set(mix(2.0, 2.9, eio(p)), mix(-.6, 1.1, eio(p)), 1); cero.scale.setScalar(mix(1, .3, ei(p)));
    golpe(t, 44.02, .2, .6); golpe(t, 49.94, .2, .7);
  };
});

// ───────── 0:51 · 2. top-p: saca de la rifa las palabras menos probables
const T_OUT = { 3: 54.35, 4: 55.0 };
K.escena('topp', S[6], S[7], { polvo: .08 }, g => {
  const fl = piso(g), XS = [-3.3, -2.05, -.8, .45, 1.7], B = barras(XS, -2.3, 3.0), pa = papelera();
  g.add(...B, pa);
  return (t, u) => {
    cam(t); fl(t);
    B.forEach((b, i) => {
      llega(b, t, S[6], { r: 220, d: .5 });
      const to = T_OUT[i], p = to ? k(t, to - .45, .55) : 0;
      // las menos probables saltan a la papelera
      b.position.set(mix(XS[i], 3.1, eio(p)), mix(-2.3 + b.userData.h / 2, -1.2, eio(p)) + 1.8 * sin(PI * p), 0);
      b.rotation.z = -p * 2.2; b.scale.setScalar(mix(1, .45, p)); b.visible = b.visible && !(to && t >= to + .1);
      tinta(b.material, PAL[i][1], t >= 55.55 && !to ? 1.4 : 1);
      if (!to || t < to - .45) { ancla('b' + i, [XS[i], i % 2 ? -3.0 : -2.6, 0]); ancla('p' + i, [XS[i], -2.3 + b.userData.h + .35, 0]) }
    });
    llega(pa, t, 52.61, { r: 180, d: .35, s: 1 }); pa.position.set(3.1, -1.75, 0); pa.scale.multiplyScalar(late(t, 54.35, .15) * late(t, 55.0, .15));
    golpe(t, 52.61, .2, .6); golpe(t, 55.55, .2, .6);
    ancla('portal', pa, 0, .2);
  };
});

// ───────── 0:57 · 3. la semilla o seed: si la fijas, el sorteo sale igual; yo la fijé: 5 veces, idénticas
K.escena('seed', S[7], S[8], { polvo: .08 }, g => {
  const fl = piso(g), d = dado(1.6), ca = candado(), tk = [0, 1, 2].map(() => boleto('#3d6fd6')), R = [0, 1, 2, 3, 4].map(() => burbuja('#3d6fd6', 1.35)), oks = R.map(() => marca(true, .55));
  g.add(d, ca, ...tk, ...R, ...oks);
  return (t, u) => {
    cam(t); fl(t);
    // el dado rueda hasta que el candado fija la semilla
    llega(d, t, S[7], { r: 260, d: .5 }); d.position.set(-1.7, .95, 0);
    const fija = t >= 60.41, tt = Math.min(t, 60.41);
    d.rotation.set(fija ? 0 : tt * 3.1, fija ? 0 : tt * 2.3, 0); if (fija) d.rotation.set(-.35, .45, 0);
    d.scale.setScalar(late(t, 58.35, .1) * late(t, 60.41, .12));
    llega(ca, t, 60.17, { r: 160, d: .3, s: 1 }); ca.position.set(-.1, 1.9, .9); ca.cierra(eo(k(t, 60.41, .2)));
    golpe(t, 60.41, .22, .8);
    // el sorteo con la semilla fija: azul, azul, azul
    tk.forEach((o, i) => { const t0 = [61.18, 61.74, 62.08][i]; llega(o, t, t0, { r: 100, d: .3, s: 1.2 }); o.position.set(1.4 + i * 1.15, 1.0, 0); o.rotation.y = .2 * sin(t * 2 + i); ancla('t' + i, o, 0, -.6) });
    // cinco veces la misma pregunta: cinco respuestas idénticas
    R.forEach((o, i) => { llega(o, t, 64.6 + i * .3, { r: 100, d: .3, s: 1 }); o.position.set(-3.05 + i * 1.53, -1.75, 0); o.scale.multiplyScalar(late(t, 68.29 + i * .12, .12)); ancla('n' + i, o) });
    oks.forEach((o, i) => { llega(o, t, 68.29 + i * .12, { r: 80, d: .25, s: 1 }); o.position.set(-3.05 + i * 1.53, -.85, .5) });
    golpe(t, 68.29, .2, .6); golpe(t, 68.9, .24, .9);
    ancla('portal', ca, 0, .55);
  };
});

// ───────── 1:11 · gracias a este sorteo parece que nerfearon a tu modelo: da la sensación de que lo hicieron más tonto
K.escena('nerf', S[8], S[9], { polvo: .08 }, g => {
  const fl = piso(g), m = modelo(1.55), riel = caja(6, .3, .3, mat('#55636e')), barra = caja(1, .32, .34, luzm('#b8a2ff', 1.1));
  g.add(m, riel, barra);
  return (t, u) => {
    cam(t); fl(t);
    const tonto = eio(k(t, 75.97, 1.6));
    llega(m, t, S[8], { r: 300, d: .5 }); m.position.set(0, .7, 0); m.rotation.set(t * .45 * (1 - .6 * tonto), t * .7 * (1 - .6 * tonto), 0);
    m.scale.setScalar(mix(1, .72, tonto) * late(t, 73.73, .15)); tinta(m.material, t >= 73.73 && t < 74.0 ? C.rojo : t >= 75.97 ? (tonto > .5 ? '#6d6880' : '#9a8fcf') : '#b8a2ff');
    const v = mix(1, .55, tonto);
    riel.position.set(0, -2.15, 0); barra.scale.x = 6 * v; barra.position.set(-3 + 3 * v, -2.15, .05); pinta(barra.material, tonto > .3 ? C.rojo : '#b8a2ff', 1.1);
    golpe(t, 73.73, .24, .9); golpe(t, 77.87, .2, .6);
    ancla('modelo', m, 0, 2.05); ancla('medidor', [0, -1.65, 0]);
    ancla('portal', m);
  };
});

// ───────── 1:19 · a veces el modelo es el mismo; la empresa cambia el sorteo, las instrucciones escondidas, cuánto piensa
K.escena('mismo', S[9], S[10], { polvo: .08 }, g => {
  const fl = piso(g), ay = modelo(1.0), hoy = modelo(1.0), ig = rotulo('=', { alto: 1.2, color: C.verde, alf: alf(' .:=') });
  const tk = boleto(C.ambar), deslz = caja(2.2, .18, .2, mat('#55636e')), perno = bola(.2, luzm(C.ambar, 1.3)), doc = archivo(1.2, 1.55, { n: 3, color: '#55636e' }), rl = reloj(.75);
  g.add(ay, hoy, ig, tk, deslz, perno, doc, rl);
  return (t, u) => {
    cam(t); fl(t);
    llega(ay, t, S[9], { r: 220, d: .5 }); ay.position.set(-2.2, 1.75, 0); ay.rotation.set(t * .5, t * .8, 0);
    llega(hoy, t, 79.27, { r: 200, d: .4 }); hoy.position.set(2.2, 1.75, 0); hoy.rotation.set(t * .5, t * .8, 0);
    llega(ig, t, 79.57, { r: 180, d: .35, s: 1 }); ig.position.set(0, 1.75, .5); ig.rotation.y = .3 * sin(t * 2);
    golpe(t, 80.50, .2, .6);
    // lo que la empresa sí puede cambiar sin cambiar el modelo
    llega(tk, t, 81.9, { r: 140, d: .3, s: 1 }); tk.position.set(-2.8, -1.25, 0);
    llega(deslz, t, 81.9, { r: 100, d: .3 }); deslz.position.set(-2.8, -1.95, 0);
    const v = kf(t, [[82.67, .25], [83.17, .75, eio], [83.33, .75], [83.73, .5, eio]]);
    vis(perno, t, 81.9); perno.position.set(-3.9 + 2.2 * v, -1.95, .2);
    llega(doc, t, 84.76, { r: 140, d: .3, s: 1 }); doc.position.set(0, -1.55, 0); doc.rotation.y = .15 * sin(t);
    llega(rl, t, 86.73, { r: 140, d: .3, s: 1 }); rl.position.set(2.8, -1.55, 0); rl.pon(kf(t, [[86.73, 0], [87.43, 8, eo], [88.6, 3.5, eio]]));
    pinta(rl.aro.material, t >= 87.43 ? C.rojo : C.blanco);
    golpe(t, 84.76, .2, .6); golpe(t, 86.73, .2, .6);
    ancla('ay', ay, 0, -1.25); ancla('hoy', hoy, 0, -1.25); ancla('ig', [0, .5, 0]); ancla('emp', [0, -.3, 0]);
    ancla('i0', [-2.8, -2.1, 0]); ancla('i1', [0, -2.4, 0]); ancla('i2', [2.8, -2.4, 0]);
    ancla('portal', rl);
  };
});

// ───────── 1:30 · con pocas pruebas es muy fácil confundir la suerte con un cambio real
K.escena('pruebas', S[10], S[11], { polvo: .08 }, g => {
  const fl = piso(g), pocas = [0, 1].map(() => caja(.9, .9, .9, mat(C.rojo, { emis: C.rojo, ei: .3, plano: true })));
  const ROJOS = [3, 11, 17, 22], muchas = Array.from({ length: 24 }, (_, i) => caja(.48, .48, .48, mat(ROJOS.includes(i) ? C.rojo : C.verde, { emis: ROJOS.includes(i) ? C.rojo : C.verde, ei: .3, plano: true })));
  g.add(...pocas, ...muchas);
  return (t, u) => {
    cam(t); fl(t);
    pocas.forEach((o, i) => { llega(o, t, i ? 90.6 : S[10], { r: 140, d: .35, s: 1 }); o.position.set(-2.75, .9 - i * 1.25, 0); o.rotation.set(.3, t * .6 + i, 0) });
    muchas.forEach((o, i) => { llega(o, t, 91.4 + i * .03, { r: 60, d: .25, s: 1 }); o.position.set(.6 + (i % 6) * .62, 1.15 - Math.floor(i / 6) * .62, 0); o.rotation.y = .3 + .1 * sin(t + i) });
    golpe(t, 92.05, .2, .6);
    ancla('pocas', [-2.75, 1.85, 0]); ancla('muchas', [2.15, 1.85, 0]); ancla('suerte', [2.15, -1.45, 0]);
    ancla('portal', muchas[0]);
  };
});

// ───────── 1:34 · ojo: temperatura 0 no garantiza la misma respuesta en las APIs grandes; para comparar, repite la pregunta
K.escena('ojo', S[11], S[12], { polvo: .08 }, g => {
  const fl = piso(g), srv = servidor({ alf: alf(' .:-=+|[]#01%@$&'), w: 2.4, h: 3.4, d: 2.0, n: 4, color: '#56626d' }), b1 = burbuja('#3d6fd6', 1.6), b2 = burbuja('#1fa3a0', 2.0), no = marca(false, 1.0);
  const cajas = [0, 1, 2, 3, 4].map(() => caja(.55, .55, .2, mat(C.blanco, { alf: alf(' .:-=[]|#') }))), oks = cajas.map(() => marca(true, .5));
  g.add(srv, b1, b2, no, ...cajas, ...oks);
  return (t, u) => {
    cam(t); fl(t);
    const va = eio(k(t, 99.6, .6));
    llega(srv, t, S[11], { r: 300, d: .5 }); srv.position.set(mix(-2.3, 3.1, va), mix(-.2, 1.55, va), 0); srv.scale.setScalar(mix(1, .5, va)); srv.rotation.y = .3 + .04 * sin(t * .7);
    for (let i = 0; i < 4; i++) { const on = Math.floor(t * 7) % 4 === i; srv.led(i, on ? C.blanco : C.verde, on ? 1.5 : 1.1) }
    llega(b1, t, 96.6, { r: 120, d: .3, s: 1 }); b1.position.set(1.8, 1.0, .3); sale(b1, t, 99.6);
    llega(b2, t, 97.0, { r: 120, d: .3, s: 1 }); b2.position.set(1.8, -.4, .3); sale(b2, t, 99.6);
    llega(no, t, 97.21, { r: 160, d: .3, s: 1 }); no.position.set(3.4, .3, 1); sale(no, t, 99.6);
    golpe(t, 95.98, .2, .7); golpe(t, 97.21, .2, .7);
    // repite la misma pregunta varias veces
    cajas.forEach((o, i) => { llega(o, t, 100.87 + i * .12, { r: 80, d: .25, s: 1 }); o.position.set(-3.35, .95 - i * .72, 0); ancla('c' + i, o, .4, 0) });
    oks.forEach((o, i) => { llega(o, t, 101.3 + i * .2, { r: 60, d: .2, s: 1 }); o.position.set(-3.3, .98 - i * .72, .3) });
    golpe(t, 102.5, .2, .6);
    ancla('api', srv, 0, 2.15); ancla('r1', b1); ancla('r2', b2);
    ancla('portal', srv.bahias[1], .3, 0);
  };
});

// ───────── 1:44 · cuéntame: ¿ya te pasó que tu IA te contesta distinto y sentiste que se volvió más tonta?
const T_E = [[106.6, 0], [107.2, 1], [107.9, 2], [108.5, 0]];
K.escena('turno', S[12], S[13], { polvo: .1 }, g => {
  const fl = piso(g), filas = [0, 1, 2].map(() => caja(6.6, .82, .2, mat('#2a3540', { alf: alf(' .:-=') }))), rad = [0, 1, 2].map(() => toro(.26, .07, mat(C.blanco))), pun = [0, 1, 2].map(() => bola(.16, luzm(C.verde, 1.4)));
  const m = modelo(.8);
  g.add(...filas, ...rad, ...pun, m);
  return (t, u) => {
    cam(t); fl(t);
    let on = -1; T_E.forEach(([q, i]) => { if (t >= q) on = i });
    llega(m, t, S[12], { r: 200, d: .5 }); m.position.set(3.0, 2.05, -.5); m.rotation.set(t * .5, t * .8, 0);
    filas.forEach((f, i) => {
      llega(f, t, 105.2 + i * .12, { r: 140, d: .3 }); f.position.set(0, .8 - i * 1.05, 0);
      pinta(f.material, on === i ? '#3a8f5a' : '#2a3540'); if (f.material.emissive) f.material.emissive.set(on === i ? '#1d5a35' : '#000');
      vis(rad[i], t, 105.2 + i * .12); rad[i].position.set(-2.85, .8 - i * 1.05, .2);
      vis(pun[i], t, 105.2 + i * .12); pun[i].visible = pun[i].visible && on === i; pun[i].position.set(-2.85, .8 - i * 1.05, .25);
      ancla('f' + i, [-2.45, .8 - i * 1.05, .2]);
    });
    T_E.forEach(([q]) => golpe(t, q, .14, .4));
    ancla('portal', rad[0]);
  };
});

// ───────── cierre · Nos vemos en un próximo README — las 3 cosas: temperatura, top-p, semilla
K.escena('cierre', S[13], S[14], { polvo: .1 }, g => {
  const fl = piso(g), te = termo(2.6), pa = papelera(), d = dado(1.2);
  g.add(te, pa, d);
  return (t, u) => {
    orbita(t, { c: [0, -.3, 0], d: mix(33, 30, eo(k(t, S[13], 2.5))), az: .07 * sin(t * .7), el: .09 });
    fl(t);
    [[te, -2.8, -1.6], [pa, 0, -.6], [d, 2.8, -.4]].forEach(([o, x, y], i) => {
      llega(o, t, S[13], { r: 200, d: .5 }); o.position.set(x, y, 0);
      o.scale.setScalar((i === 1 ? 1.1 : 1) * late(t, 109.6 + i * .12, .15) * late(t, 110.77, .1));
    });
    te.nivel(.5 + .4 * sin(t * 1.5), C.rojo); d.rotation.set(-.35, t * .6, 0);
    golpe(t, 110.77, .24, .9);
    ancla('k0', [-2.8, -2.4, 0]); ancla('k1', [0, -1.75, 0]); ancla('k2', [2.8, -1.4, 0]);
  };
});
