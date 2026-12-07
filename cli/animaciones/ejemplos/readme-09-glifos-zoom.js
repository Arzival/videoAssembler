// Mundo de El Readme #09 (Claude Code en la app vs. en la terminal; las tres formas de usar IA) en estilo «Glifos · Zoom».
// Lo incrusta readme-09-glifos-zoom.py en cada página. Una escena por sección; cada una declara K.ancla('portal', …) cuando el
// portal va pegado a un objeto (el guion decide el carácter: cursor de la terminal, «D» de la pantalla, «o» de un commit…).
// La escena «agente» hace el zoom hacia afuera con la cámara 3D: de una sola app a ver las dos con el MISMO núcleo.
// Convención: las escenas usan la cámara a d = 30 (1 unidad del mundo en z = 0 ≈ 119 px): todo cabe en x ∈ [−4.1, 4.1].
const { C, cl, k, eo, ei, eio, eb, mix, kf, h, alf, mat, luzm, pinta, caja, cil, bola, toro, grupo, forma, rotulo, servidor, reloj, globo, engrane, archivo, enlace, llega, sale, gordo, foco, ancla, orbita, suelo } = K;
const S = T.S, PI = Math.PI, sin = Math.sin, cos = Math.cos;
// el golpe solo engorda la rejilla a celdas de 36 px: el cuadro se sacude sin volverse tosco (en el #08 llegaba a 72 px)
const golpe = (t, t0, d = .22, f = 1) => K.golpe(t, t0, d, f * .45);
const vis = (o, t, a, b = 1e9) => { o.visible = t >= a - 1e-6 && t < b - 1e-6; return o.visible };
const piso0 = (g, y = -4.5) => { const p = suelo(y); g.add(p); return p };
const tinta = (m, c, i = 1) => { pinta(m, c, i); if (m.emissive) m.emissive.set(c) };
const late = (t, t0, a = .12, d = .25) => 1 + (t >= t0 ? a * (1 - k(t, t0, d)) : 0);      // pulso de escala al decir su palabra

const A_APP = alf(' .:-=+[]|#appAPP'), A_TER = alf(' .:_>$#|=-'), A_WEB = alf(' .:-=+wbWB@#'), A_ARC = alf(' .:-=#archivo');
const A_NUC = alf(' .:-=+*#%@agente'), A_GIT = alf(' .:-o*O@git');

// ventana de aplicación: cuerpo claro, barra de título con tres puntos, panel lateral y renglones
const app = (w = 3.6, hh = 2.6, o = {}) => {
  const G = grupo(), a = o.alf ?? A_APP, d = .3;
  G.add(caja(w, hh, d, mat(o.color || '#c9d3dc', { alf: a })));
  G.add(caja(w, hh * .15, d * 1.2, mat(C.blanco, { alf: a }), 0, hh * .425, 0));
  for (let i = 0; i < 3; i++) G.add(bola(hh * .04, luzm([C.rojo, C.ambar, C.verde][i], 1.1, { alf: a }), -w * .43 + i * hh * .11, hh * .425, d * .7));
  G.add(caja(w * .26, hh * .74, .06, mat('#7c8b98', { alf: a }), -w * .36, -hh * .08, d / 2 + .03));
  G.renglones = [];
  for (let i = 0; i < 4; i++) {
    const r = caja(w * (i % 2 ? .42 : .56), hh * .075, .06, luzm(o.renglon || '#3a8fd0', 1, { alf: a }), w * .1 - (i % 2 ? w * .07 : 0), hh * .2 - i * hh * .17, d / 2 + .04);
    G.renglones.push(r); G.add(r);
  }
  return G;
};
// terminal: marco claro, fondo negro (queda vacío de glifos), prompt «>», cursor de bloque y dos renglones
const term = (w = 3.6, hh = 2.6, o = {}) => {
  const G = grupo(), a = o.alf ?? A_TER, d = .3, b = .14, mb = mat(o.marco || '#9fb3c2', { alf: a });
  G.add(caja(w, hh, d * .8, mat('#05080b', { alf: a }), 0, 0, -.02));
  G.add(caja(w, b, d, mb, 0, hh / 2 - b / 2, 0), caja(w, b, d, mb, 0, -hh / 2 + b / 2, 0), caja(b, hh, d, mb, -w / 2 + b / 2, 0, 0), caja(b, hh, d, mb, w / 2 - b / 2, 0, 0));
  G.add(caja(w, hh * .13, d, mat('#dfe7ee', { alf: a }), 0, hh / 2 - hh * .065, .01));
  G.prompt = rotulo('>', { alto: hh * .3, color: C.verde, alf: a, capas: 2 }); G.prompt.position.set(-w * .3, hh * .02, d / 2 + .02);
  G.cursor = caja(hh * .13, hh * .22, .08, luzm(C.verde, 1.3, { alf: a }), -w * .08, hh * .02, d / 2 + .05);
  G.lineas = [0, 1].map(i => caja(w * (i ? .4 : .6), hh * .06, .05, luzm('#8aa0b0', .9, { alf: a }), -w * (i ? .14 : .04), -hh * (.24 + i * .14), d / 2 + .03));
  G.add(G.prompt, G.cursor, ...G.lineas);
  G.cur = (c, br = 1.3) => pinta(G.cursor.material, c, br);
  return G;
};
// navegador: ventana con barra de dirección y un planeta adentro (la web)
const nav = (w = 3.6, hh = 2.6) => {
  const G = grupo(), a = A_WEB, d = .3;
  G.add(caja(w, hh, d, mat('#c9d3dc', { alf: a })));
  G.add(caja(w, hh * .15, d * 1.2, mat(C.blanco, { alf: a }), 0, hh * .425, 0));
  G.barra = caja(w * .7, hh * .08, .1, luzm('#5fa8d8', 1, { alf: a }), w * .08, hh * .425, d * .7); G.add(G.barra);
  G.add(caja(w * .9, hh * .7, .06, mat('#0b1622', { alf: a }), 0, -hh * .08, d / 2 + .03));
  G.globo = globo(hh * .3); G.globo.aqui.visible = false; G.globo.alla.visible = false; G.globo.position.set(0, -hh * .08, d / 2 + .3); G.add(G.globo);
  return G;
};
// computadora: monitor con pantalla encendida, pie y base
const compu = (w = 3.2, hh = 2.2) => {
  const G = grupo(), a = alf(' .:-=+[]|#');
  G.add(caja(w, hh, .3, mat('#9fb3c2', { alf: a })));
  G.pantalla = caja(w * .88, hh * .8, .06, luzm('#2a77b0', 1, { alf: a }), 0, hh * .02, .17); G.add(G.pantalla);
  G.add(cil(.12, .12, hh * .35, mat('#9fb3c2', { alf: a }), 0, -hh * .65, 0), caja(w * .45, .14, .9, mat('#c9d3dc', { alf: a }), 0, -hh * .82, 0));
  return G;
};
// el agente: engrane con el centro encendido
const nucleo = (r = 2) => { const G = grupo(); G.rueda = engrane(r, 12, { color: C.ambar, hoyo: .34, g: .5, alf: A_NUC, ei: .25 }); G.add(G.rueda, bola(r * .26, luzm(C.ambar, 1.5, { alf: A_NUC }))); return G };
const script = () => { const G = archivo(1.9, 2.5, { n: 3, alf: A_ARC }), s = rotulo('#!', { alto: .8, color: C.ambar, capas: 2 }); s.position.set(-.1, .55, .2); G.add(s); return G };
const marca = (ok, s = 1) => {
  const m = luzm(ok ? C.verde : C.rojo, 1.3), G = grupo();
  if (ok) G.add(forma([[-.5, .05], [-.18, -.3], [.5, .38], [.38, .5], [-.18, -.08], [-.38, .17]].map(p => [p[0] * s, p[1] * s]), .25, m));
  else { const a = caja(.22 * s, 1.1 * s, .25, m), b = caja(.22 * s, 1.1 * s, .25, m); a.rotation.z = PI / 4; b.rotation.z = -PI / 4; G.add(a, b) }
  return G;
};
const boton = (ok) => { const G = grupo(), c = ok ? C.verde : C.rojo; G.add(caja(2, 1, .4, mat(c, { emis: c, ei: .25, plano: true }))); const m = marca(ok, .7); m.position.z = .3; m.children.forEach(o => pinta(o.material, C.tinta, 1)); G.add(m); return G };
const lupa = (r = .9) => { const G = grupo(), m = mat(C.blanco, { emis: C.blanco, ei: .2 }); const asa = caja(r * .26, r * 1.3, r * .26, mat(C.gris)); asa.position.set(r * 1.05, -r * 1.05, 0); asa.rotation.z = PI / 4; G.add(toro(r, r * .17, m), asa); return G };
const burbuja = (c) => { const G = grupo(); G.add(caja(1.3, .62, .22, mat(c, { emis: c, ei: .2 })), forma([[-.4, -.3], [-.1, -.3], [-.45, -.6]], .22, mat(c, { emis: c, ei: .2 }))); return G };

// ───────── 0:00 · ¿Usas Claude Code en la aplicación o en la terminal? Porque ya casi da igual, y esto es a propósito
K.escena('gancho', S[0], S[1], { polvo: .09 }, g => {
  const piso = piso0(g), ap = app(3.6, 2.6), te = term(3.6, 2.6), ig = rotulo('=', { alto: 2, color: C.verde, alf: alf(' .:=') });
  g.add(ap, te, ig);
  return (t, u) => {
    const e0 = eo(k(t, 0, 1.4));
    orbita(t, { c: [0, mix(-1.2, -.4, e0), 0], d: mix(13, 30, e0), az: mix(.8, -.06, e0) + u * .03, el: mix(.28, .08, e0) });
    gordo(1 - k(t, .1, .8));
    piso.material.uniforms.uZ.value = t * 1.4;
    const junta = eio(k(t, 4.32, .6)), xs = mix(2.3, 2.05, junta);
    ap.position.set(-xs, -.5 + .08 * sin(t * 1.3), 0); ap.rotation.y = mix(.28, .05, junta) + .04 * sin(t * .9); ap.scale.setScalar(late(t, 1.65) * late(t, 6.11, .1));
    te.position.set(xs, -.5 + .08 * sin(t * 1.3 + 1), 0); te.rotation.y = mix(-.28, -.05, junta) - .04 * sin(t * .9); te.scale.setScalar(late(t, 3.03) * late(t, 6.11, .1));
    te.cur(Math.floor(t * 2.6) % 2 ? C.verde : '#1a3a28', Math.floor(t * 2.6) % 2 ? 1.3 : .6);
    llega(ig, t, 4.89, { r: 300, d: .4, s: 1 }); ig.position.set(0, -.5, 1.2); ig.rotation.y = .5 * sin(t * 2);
    golpe(t, 4.89, .2, .8); golpe(t, 6.11, .25, 1);
    ancla('app', ap, 0, -1.65); ancla('ter', te, 0, -1.65); ancla('portal', te.cursor);
  };
});

// ───────── 0:08 · Hay tres formas de usar la IA. La primera: su página web, claude.ai o chatgpt.com
K.escena('tres', S[1], S[2], { polvo: .08 }, g => {
  const piso = piso0(g), tres = rotulo('3', { alto: 3, color: C.verde, alf: alf(' .:3') });
  const w = nav(2.6, 1.9), a = app(2.6, 1.9), te = term(2.6, 1.9);
  g.add(tres, w, a, te);
  return (t, u) => {
    orbita(t, { c: [0, -.4, 0], d: 30, az: -.05 + .07 * sin(t * .5), el: .09 });
    piso.material.uniforms.uZ.value = t * 1.4;
    llega(tres, t, 7.75, { r: 320, d: .45, s: 1 }); tres.position.set(0, 1.4, .5); tres.rotation.y = .5 * sin(t * 1.4); sale(tres, t, 9.42);
    golpe(t, 7.75, .2, .7);
    const uno = eio(k(t, 9.48, .9));          // «la primera»: la web pasa al frente y las otras dos se van
    [[w, -2.8, 8.03], [a, 0, 8.2], [te, 2.8, 8.37]].forEach(([o, x, t0], i) => {
      llega(o, t, S[1], { r: 200, d: .5 });
      if (i === 0) { o.position.set(mix(x, 0, uno), mix(-1.4, -.6, uno), mix(0, .6, uno)); o.scale.setScalar(mix(1, 1.55, uno) * late(t, t0) * late(t, 11.23) * late(t, 12.18, .06) * late(t, 13.27, .06)); o.rotation.y = mix(.15, 0, uno) + .05 * sin(t * .8) }
      else { o.position.set(x + (x > 0 ? 1 : -1) * 6 * ei(k(t, 9.6, .5)), -1.4, 0); o.scale.setScalar(late(t, t0)); o.rotation.y = -.12 * Math.sign(x) + .04 * sin(t + i); o.visible = o.visible && t < 10.1 }
    });
    w.globo.eje.rotation.y = t * .6;
    pinta(w.barra.material, t >= 12.18 ? C.cian : '#5fa8d8', t >= 12.18 ? 1.3 : 1);
    golpe(t, 11.23, .18, .5);
    ancla('web', w, 0, -1.9);
  };
});

// ───────── 0:15 · sirve para platicar, escribir o analizar un archivo; pero es distinta: no ve tu computadora; hay que subirle o pegarle
K.escena('web', S[2], S[3], { polvo: .08 }, g => {
  const piso = piso0(g), w = nav(3, 2.2), pc = compu(2.9, 2.0);
  const b1 = burbuja(C.blanco), b2 = burbuja(C.cian), ren = [0, 1, 2].map(i => caja(1.5 - i * .3, .14, .1, luzm(C.blanco, 1)));
  const arc = archivo(1, 1.3, { n: 3, alf: A_ARC }), muro = caja(.35, 4.3, 2.4, mat('#9fe4ff', { emis: '#2f7f9f', ei: .5, alf: alf(' .:|!/') }));
  const no = marca(false, 1.3), sub = [0, 1, 2].map(() => archivo(.85, 1.1, { n: 2, alf: A_ARC }));
  g.add(w, pc, b1, b2, ...ren, arc, muro, no, ...sub);
  return (t, u) => {
    orbita(t, { c: [0, -.3, 0], d: 30, az: .05 * sin(t * .45), el: .09 });
    piso.material.uniforms.uZ.value = t * 1.4;
    w.position.set(-2.35, -.4, 0); w.rotation.y = .12 + .04 * sin(t * .8); w.globo.eje.rotation.y = t * .6;
    pc.position.set(2.5, -.2, 0); pc.rotation.y = -.18 + .04 * sin(t * .7); pc.scale.setScalar(late(t, 21.55));
    // platicar, escribir, analizar un archivo: lo que pasa dentro de la web
    llega(b1, t, 15.57, { r: 120, d: .3, s: 1 }); b1.position.set(-3.0, 1.35 + .05 * sin(t * 2), .6); sale(b1, t, 18.5);
    llega(b2, t, 15.85, { r: 120, d: .3, s: 1 }); b2.position.set(-1.7, 1.95 + .05 * sin(t * 2 + 1), .6); sale(b2, t, 18.5);
    ren.forEach((r, i) => { vis(r, t, 16.27 + i * .15, 18.5); r.position.set(-2.35 - i * .15, -.2 - i * .3, .9); r.scale.x = eo(k(t, 16.27 + i * .15, .25)) + .001 });
    llega(arc, t, 17.6, { r: 140, d: .3 }); arc.position.set(-2.35, mix(3, -.5, eo(k(t, 17.6, .35))), 1.0); arc.rotation.z = .1 * sin(t * 2); vis(arc, t, 17.6, 18.5);
    golpe(t, 17.6, .16, .5);
    // el muro: la web no ve tu computadora
    vis(muro, t, 19.9); muro.position.set(.05, mix(8, -.3, eb(k(t, 19.9, .35))), -.6); muro.rotation.y = .55;
    golpe(t, 20.25, .24, 1);
    llega(no, t, 21.19, { r: 200, d: .3, s: 1 }); no.position.set(0, 1.2, 1.8); no.rotation.y = .2 * sin(t * 3); sale(no, t, 22.45);
    // subir o pegar: los archivos saltan el muro, de la compu a la web
    sub.forEach((o, i) => {
      const t0 = [24.76, 25.0, 25.73][i], p = k(t, t0, i === 2 ? .27 : .55);
      vis(o, t, t0);
      o.position.set(mix(2.5, -2.35 + (i - 1) * .9, eio(p)), mix(-.2, -.5 + (i === 2 ? .2 : 0), p) + 3.4 * sin(PI * p), 1.1 + i * .1); o.rotation.z = (1 - p) * -2;
      o.scale.setScalar(i === 2 ? late(t, 26.0, .25) : 1);
    });
    golpe(t, 26.0, .2, .8);
    ancla('compu', pc, 0, -1.75); ancla('portal', pc.pantalla);
  };
});

// ───────── 0:27 · también la aplicación de escritorio, y ya también la terminal, con Claude Code, Codex o Gemini CLI
K.escena('app', S[3], S[4], { polvo: .08 }, g => {
  const piso = piso0(g), a = app(4.4, 3.1), te = term(3.6, 2.6);
  g.add(a, te);
  return (t, u) => {
    orbita(t, { c: [0, -.3, 0], d: 30, az: -.04 + .07 * sin(t * .5), el: .09 });
    piso.material.uniforms.uZ.value = t * 1.4;
    const lado = eio(k(t, 29.9, .6));
    llega(a, t, S[3], { r: 320, d: .5 }); a.position.set(mix(0, -2.25, lado), -.4, 0); a.scale.setScalar(mix(1, .8, lado) * late(t, 27.98) * late(t, 28.81, .06)); a.rotation.y = mix(0, .18, lado) + .04 * sin(t * .8);
    llega(te, t, 30.22, { r: 260, d: .45 }); te.position.set(mix(6, 2.25, eo(k(t, 30.22, .4))), -.4, 0); te.rotation.y = -.18 + .04 * sin(t * .8);
    te.scale.setScalar(late(t, 30.35) * late(t, 31.32, .08) * late(t, 32.47, .08) * late(t, 33.13, .08));
    te.cur(Math.floor(t * 2.6) % 2 ? C.verde : '#1a3a28', Math.floor(t * 2.6) % 2 ? 1.3 : .6);
    a.renglones.forEach((r, i) => pinta(r.material, t >= 27.98 + i * .12 ? C.cian : '#3a8fd0', t >= 27.98 + i * .12 ? 1.2 : 1));
    golpe(t, 27.98, .2, .6); golpe(t, 30.35, .2, .6);
    ancla('app', a, 0, -1.6); ancla('ter', te, 0, -1.7);
  };
});

// ───────── 0:34 · las empresas las emparejan a propósito: las dos usan el mismo agente por dentro; leen, cambian, corren, Git
K.escena('agente', S[4], S[5], { polvo: .08 }, g => {
  const piso = piso0(g), a = app(3.3, 2.6, { color: '#c9d3dc' }), te = term(3.3, 2.6), nu = nucleo(1.75), igual = rotulo('=', { alto: 1.4, color: C.verde, alf: alf(' .:=') });
  const files = [0, 1, 2].map(() => archivo(.8, 1.05, { n: 2, alf: A_ARC })), cmd = rotulo('>_', { alto: .9, color: C.verde, alf: A_TER, capas: 2 });
  const nodos = [0, 1, 2].map(() => bola(.33, luzm(C.verde, 1.3, { alf: A_GIT }))), ramas = [enlace([-1.7, -2.55, 0], [0, -2.55, 0], .08, luzm(C.verde, 1)), enlace([0, -2.55, 0], [1.7, -2.55, 0], .08, luzm(C.verde, 1))];
  g.add(a, te, nu, igual, ...files, cmd, ...nodos, ...ramas);
  return (t, u) => {
    // zoom hacia afuera: de cerca a una sola app → se ve la terminal a su lado (las emparejan)
    const ab = eio(k(t, 34.59, 1.7));
    orbita(t, { c: [mix(-2.05, 0, ab), mix(-.3, -.4, ab), 0], d: mix(11.5, 32, ab), az: .05 * sin(t * .5), el: .08 });
    piso.material.uniforms.uZ.value = t * 1.4;
    const par = eio(k(t, 35.69, .7)), abre = eio(k(t, 38.28, .5));
    a.position.set(-2.05, mix(-.1, -.4, par) + .9 * abre, 0); a.rotation.y = mix(.22, 0, par); a.scale.setScalar(late(t, 36.45, .08));
    te.position.set(2.05, mix(-.7, -.4, par) + .9 * abre, 0); te.rotation.y = mix(-.22, 0, par); te.scale.setScalar(late(t, 36.45, .08));
    golpe(t, 36.45, .2, .7);
    // el mismo agente por dentro: las dos ventanas suben y debajo aparece UN solo núcleo, conectado a las dos
    llega(nu, t, 38.28, { r: 260, d: .45, s: 1 }); nu.position.set(0, -.5, .6); nu.rueda.rotation.z = t * (t >= 42.56 ? 2.4 : .8);
    nu.scale.multiplyScalar(late(t, 38.67, .12) * late(t, 42.56, .1));
    golpe(t, 38.67, .22, .8);
    files.forEach((f, i) => {
      const t0 = 39.94 + i * .2, p = eio(k(t, t0, .55)), c2 = t >= 41.62;
      vis(f, t, t0, 42.4);
      f.position.set(mix(-3.6 + i * 3.6, 0, p) + (c2 ? (i - 1) * 2.6 * eo(k(t, 41.62, .5)) : 0), mix(-3.6, -.5, p) + (c2 ? 1.5 * eo(k(t, 41.62, .5)) : 0), 1.6);
      f.scale.setScalar(mix(1, .55, p) * (c2 ? mix(.55, 1, eo(k(t, 41.62, .4))) / .55 : 1)); tinta(f.hoja.material, c2 ? C.verde : C.blanco, c2 ? 1.1 : 1);
    });
    llega(cmd, t, 42.56, { r: 140, d: .3, s: 1 }); cmd.position.set(0, -.55, 1.9); cmd.rotation.y = .3 * sin(t * 2); sale(cmd, t, 44.3);
    nodos.forEach((n, i) => { llega(n, t, [44.41, 44.6, 44.87][i], { r: 110, d: .3, s: 1 }); n.position.set(-1.7 + i * 1.7, -2.55, .2) });
    ramas.forEach((r, i) => vis(r, t, [44.6, 44.87][i]));
    golpe(t, 44.87, .2, .7);
    llega(igual, t, 46.12, { r: 220, d: .35, s: 1 }); igual.position.set(0, 1.55, 1); igual.rotation.y = .4 * sin(t * 2);
    golpe(t, 46.96, .22, .8);
    ancla('nucleo', nu, 0, 2.15); ancla('portal', nodos[2]);
  };
});

// ───────── 0:48 · la única diferencia: la terminal se puede automatizar — un script, sola, a cierta hora o en un servidor sin pantallas
K.escena('auto', S[5], S[6], { polvo: .08 }, g => {
  const piso = piso0(g), te = term(4.2, 3.0), sc = script(), rl = reloj(1.15), e1 = engrane(.9, 9, { color: C.verde, g: .35 }), e2 = engrane(.65, 8, { color: C.cian, g: .35 });
  const srv = servidor({ alf: alf(' .:-=+|[]#01%@$&'), w: 2.6, h: 3.8, d: 2.2, n: 4, color: '#56626d' });
  g.add(te, sc, rl, e1, e2, srv);
  return (t, u) => {
    orbita(t, { c: [0, -.3, 0], d: 30, az: .05 * sin(t * .5), el: .09 });
    piso.material.uniforms.uZ.value = t * 1.4;
    const vaS = eio(k(t, 56.0, .6)), entra = eio(k(t, 57.2, .5));
    te.position.set(mix(0, -2.1, vaS) + mix(0, 2.1, entra), -.4, mix(0, .2, vaS)); te.scale.setScalar(mix(1, .62, vaS) * mix(1, .05, entra) * late(t, 50.42) * late(t, 54.67, .08));
    te.rotation.y = .05 * sin(t * .8); vis(te, t, 0, 57.7);
    // corre sola: los renglones se encienden solos, uno tras otro
    te.lineas.forEach((l, i) => pinta(l.material, t >= 54.15 && Math.floor((t - 54.15) * 6 + i) % 2 ? C.verde : '#8aa0b0', 1.1));
    te.cur(Math.floor(t * (t >= 54.15 && t < 56 ? 8 : 2.6)) % 2 ? C.verde : '#1a3a28', Math.floor(t * 2.6) % 2 ? 1.3 : .6);
    llega(e1, t, 51.39, { r: 120, d: .3, s: 1 }); e1.position.set(-2.6, 1.3, .3); e1.rotation.z = t * 1.6; sale(e1, t, 55.95);
    llega(e2, t, 51.55, { r: 120, d: .3, s: 1 }); e2.position.set(-1.45, 1.95, .3); e2.rotation.z = -t * 2.2 + .3; sale(e2, t, 55.95);
    golpe(t, 51.39, .22, .8);
    const ent = eio(k(t, 53.55, .55));
    llega(sc, t, 53.1, { r: 160, d: .3 }); sc.position.set(mix(-3.8, -.3, ent), mix(1.3, -.4, ent), 1.2); sc.scale.setScalar(mix(1, .25, eio(k(t, 53.95, .3)))); sc.rotation.z = .15 * sin(t * 2);
    sc.visible = sc.visible && t < 54.25;
    llega(rl, t, 55.11, { r: 160, d: .35, s: 1 }); rl.position.set(2.4, 1.2, .5); rl.pon(kf(t, [[55.11, 9], [55.56, 22, eo]])); rl.rotation.y = -.15; sale(rl, t, 55.95);
    pinta(rl.aro.material, t >= 55.56 ? C.ambar : C.blanco); golpe(t, 55.56, .18, .6);
    // el servidor sin pantallas: la terminal entra en él y solo quedan sus luces
    llega(srv, t, 56.32, { r: 260, d: .45 }); srv.position.set(mix(4.5, 1.9, eo(k(t, 56.32, .4))) - 1.9 * entra * 0, -.6, 0); srv.scale.setScalar(.9 * late(t, 57.2, .08)); srv.rotation.y = -.35 + .04 * sin(t * .7);
    for (let i = 0; i < 4; i++) { const on = t > 57.2 && Math.floor(t * 8) % 4 === i; srv.led(i, on ? C.blanco : C.verde, on ? 1.5 : 1.1) }
    golpe(t, 57.2, .22, .8);
    ancla('portal', srv.bahias[0], .35, 0);
  };
});

// ───────── 0:59 · la aplicación, en cambio, es más cómoda para revisar los cambios: lo ves con botones y con ventanas
K.escena('revisar', S[6], S[7], { polvo: .08 }, g => {
  const piso = piso0(g), marco = grupo(), win = app(5, 3.6, { renglon: '#55636e' }), ok = boton(true), no = boton(false);
  const COL = [C.verde, C.rojo, C.verde, '#55636e', C.rojo], dif = COL.map((c, i) => caja(2.6 - (i % 2) * .6, .26, .08, luzm(c, 1.1)));
  const sg = COL.map(c => rotulo(c === C.rojo ? '-' : c === C.verde ? '+' : ' ', { alto: .38, color: c, capas: 1 }));
  win.renglones.forEach(r => r.visible = false);
  dif.forEach((d, i) => { d.position.set(-.35 + (2.6 - (i % 2) * .6) / 2, 1.05 - i * .5, .22); marco.add(d) });
  sg.forEach((r, i) => { r.position.set(-.75, 1.05 - i * .5, .3); marco.add(r) });
  marco.add(win);
  const w2 = app(2.2, 1.6), w3 = app(2.2, 1.6);
  g.add(marco, ok, no, w2, w3);
  return (t, u) => {
    orbita(t, { c: [0, -.3, 0], d: 30, az: .05 * sin(t * .5), el: .09 });
    piso.material.uniforms.uZ.value = t * 1.4;
    llega(marco, t, S[6], { r: 340, d: .5 }); marco.position.set(0, .45, 0); marco.rotation.y = .04 * sin(t * .8);
    marco.scale.setScalar(1.3 * late(t, 58.90, .06) * late(t, 60.52, .06));
    dif.forEach((d, i) => { d.scale.y = late(t, 61.18 + i * .12, .6, .3) });
    golpe(t, 61.84, .2, .6);
    llega(ok, t, 62.82, { r: 160, d: .35, s: 1 }); ok.position.set(-1.3, -2.45, .3); ok.scale.multiplyScalar(1.15 * late(t, 63.9, .1));
    llega(no, t, 62.98, { r: 160, d: .35, s: 1.15 }); no.position.set(1.3, -2.45, .3);
    golpe(t, 62.82, .2, .6);
    llega(w2, t, 63.63, { r: 180, d: .35, s: 1 }); w2.position.set(-3.0, 2.2, -1.2); w2.rotation.y = .3;
    llega(w3, t, 63.8, { r: 180, d: .35, s: 1 }); w3.position.set(3.0, 1.95, -1.4); w3.rotation.y = -.3;
    ancla('portal', ok);
  };
});

// ───────── 1:05 · Pero ojo: la app y la terminal sí tocan tus archivos de verdad — revisa lo que cambió antes de aceptarlo
K.escena('ojo', S[7], S[8], { polvo: .08 }, g => {
  const piso = piso0(g), arc = archivo(2.6, 3.4, { n: 0, alf: A_ARC }), a = app(2.2, 1.6), te = term(2.2, 1.6), lu = lupa(.75), ok = marca(true, 1.4);
  const ojo = rotulo('!', { alto: 1.9, color: C.magenta, alf: alf(' .:!ojoOJO') });
  const L = [0, 1, 2, 3, 4].map(i => caja(i % 2 ? 1.3 : 1.8, .2, .08, luzm('#8aa0b0', 1)));
  const rayos = [enlace([-2.7, -.2, 0], [-1.3, .2, .3], .07, luzm(C.cian, 1.2)), enlace([2.7, -.2, 0], [1.3, .2, .3], .07, luzm(C.cian, 1.2))];
  g.add(arc, a, te, lu, ok, ojo, ...L, ...rayos);
  return (t, u) => {
    orbita(t, { c: [0, -.3, 0], d: 30, az: .05 * sin(t * .5), el: .09 });
    piso.material.uniforms.uZ.value = t * 1.4;
    const tiembla = t >= 68.01 && t < 68.5 ? .06 * sin(t * 70) * (1 - k(t, 68.01, .5)) : 0;
    llega(arc, t, S[7], { r: 300, d: .5 }); arc.position.set(tiembla, -.1, 0); arc.rotation.y = .05 * sin(t * .8);
    L.forEach((l, i) => {
      const cambia = i === 1 || i === 3, c = t >= 66.83 && cambia ? (i === 1 ? C.rojo : C.verde) : '#8aa0b0';
      l.position.set(tiembla - .25 + (i % 2 ? -.25 : 0), .8 - i * .55, .2); pinta(l.material, c, (t >= 69.92 && cambia) ? 1.5 : 1.05);
      l.scale.y = cambia ? late(t, 69.92, .9, .35) : 1;
    });
    llega(ojo, t, 64.83, { r: 260, d: .35, s: 1 }); ojo.position.set(2.5, 1.6, 1); ojo.rotation.y = .5 * sin(t * 3); sale(ojo, t, 65.4);
    golpe(t, 64.83, .22, .9);
    llega(a, t, 65.38, { r: 140, d: .35, s: 1 }); a.position.set(-2.9, -.4, -.3); a.rotation.y = .35;
    llega(te, t, 66.11, { r: 140, d: .35, s: 1 }); te.position.set(2.9, -.4, -.3); te.rotation.y = -.35;
    rayos.forEach(r => vis(r, t, 66.83, 68.7));
    golpe(t, 66.83, .2, .6); golpe(t, 68.01, .22, .9);
    // revisa lo que cambió: la lupa baja por el archivo y se detiene en los renglones que cambiaron
    llega(lu, t, 69.11, { r: 160, d: .35, s: 1 });
    lu.position.set(kf(t, [[69.11, 1.6], [69.92, .1], [70.6, .5, eo]]), kf(t, [[69.11, 2.0], [69.5, .25], [69.92, -.85, eio], [70.6, -.2, eo]]), 1.2);
    llega(ok, t, 70.76, { r: 200, d: .3, s: 1 }); ok.position.set(-.2, -1.6, 1.1); ok.rotation.y = .2 * sin(t * 2);
    golpe(t, 70.76, .22, .8);
    ancla('portal', lu);
  };
});

// ───────── 1:12 · para platicar o escribir, la web; para programar, la que más te funcione; en mi caso, la terminal
K.escena('cual', S[8], S[9], { polvo: .08 }, g => {
  const piso = piso0(g), w = nav(2.6, 1.9), a = app(2.6, 1.9), te = term(2.6, 1.9), llave = enlace([-1.3, -1.85, 0], [4.1, -1.85, 0], .07, luzm(C.verde, 1.2));
  g.add(w, a, te, llave);
  return (t, u) => {
    orbita(t, { c: [0, -.4, 0], d: 30, az: .05 * sin(t * .5), el: .09 });
    piso.material.uniforms.uZ.value = t * 1.4;
    const mio = eio(k(t, 79.71, .5)), sube = (t0, t1) => (t >= t0 && t < t1 ? .35 : 0);
    [[w, -2.8], [a, 0], [te, 2.8]].forEach(([o, x], i) => {
      llega(o, t, S[8], { r: 220, d: .5 });
      const y = -.6 + (i === 0 ? sube(72.36, 75.3) : sube(75.93, 79.7)) + .05 * sin(t * 1.3 + i);
      o.position.set(i === 2 ? mix(x, 2.2, mio) : x - (i === 1 ? 1.0 * mio : 0), y + (i === 2 ? .3 * mio : 0), i === 2 ? 1.2 * mio : 0);
      o.scale.setScalar((i === 2 ? mix(1, 1.4, mio) : i === 1 ? mix(1, .8, mio) : 1) * (i === 0 ? late(t, 72.36) * late(t, 73.54) : 1) * (i === 1 ? late(t, 77.73) : 1) * (i === 2 ? late(t, 78.04) : 1));
      o.rotation.y = -.1 * (i - 1) + .04 * sin(t + i);
    });
    w.globo.eje.rotation.y = t * .6;
    te.cur(Math.floor(t * 2.6) % 2 ? C.verde : '#1a3a28', Math.floor(t * 2.6) % 2 ? 1.3 : .6);
    vis(llave, t, 75.93, 79.71); llave.scale.y = eo(k(t, 75.93, .3)) + .001; llave.position.set(0, 0, 0);
    golpe(t, 72.36, .18, .5); golpe(t, 75.93, .2, .6); golpe(t, 79.71, .22, .8);
    ancla('web', w, 0, -1.45); ancla('web2', w, 0, -1.85); ancla('prog', [1.4, -1.95, 0], 0, 0); ancla('portal', te.cursor);
  };
});

// ───────── 1:21 · y si quieres meter temas de automatización, la terminal sería tu mejor opción
K.escena('automatiza', S[9], S[10], { polvo: .08 }, g => {
  const piso = piso0(g), te = term(4, 2.9), rl = reloj(1.0), e1 = engrane(.85, 9, { color: C.verde, g: .35 }), e2 = engrane(.6, 8, { color: C.cian, g: .35 }), ok = marca(true, 1.3);
  g.add(te, rl, e1, e2, ok);
  return (t, u) => {
    orbita(t, { c: [0, -.3, 0], d: 30, az: .05 * sin(t * .5), el: .09 });
    piso.material.uniforms.uZ.value = t * 1.4;
    llega(te, t, S[9], { r: 320, d: .5 }); te.position.set(0, -.5, 0); te.rotation.y = .05 * sin(t * .8); te.scale.setScalar(late(t, 83.65, .1));
    te.cur(Math.floor(t * 2.6) % 2 ? C.verde : '#1a3a28', Math.floor(t * 2.6) % 2 ? 1.3 : .6);
    te.lineas.forEach((l, i) => pinta(l.material, t >= 82.37 && Math.floor((t - 82.37) * 6 + i) % 2 ? C.verde : '#8aa0b0', 1.1));
    // la automatización gira alrededor de la terminal: un reloj y dos engranes en órbita
    [[rl, 0], [e1, 2.1], [e2, 4.2]].forEach(([o, f], i) => {
      llega(o, t, 82.37 + i * .15, { r: 140, d: .35, s: 1 });
      const an = (t - 82.37) * 1.1 + f; o.position.set(cos(an) * 3.1, -.3 + sin(an) * 1.9 + 1.1, sin(an) * 1.2 + .6);
    });
    rl.pon(3 + (t - 82.37) * 2); e1.rotation.z = t * 1.6; e2.rotation.z = -t * 2.2;
    llega(ok, t, 84.97, { r: 200, d: .3, s: 1 }); ok.position.set(1.4, -.6, 1.3);
    golpe(t, 82.37, .2, .6); golpe(t, 83.65, .22, .8); golpe(t, 84.97, .2, .7);
    ancla('ter', te, 0, -1.95); ancla('portal', rl);
  };
});

// ───────── 1:26 · Pero cuéntame, ¿tú cuál usas? Nos vemos en un próximo README
K.escena('cierre', S[10], S[11], { polvo: .1 }, g => {
  const piso = piso0(g), w = nav(2.4, 1.75), a = app(2.4, 1.75), te = term(2.4, 1.75), q = rotulo('?', { alto: 1.4, color: C.ambar, alf: alf(' .:?') });
  g.add(w, a, te, q);
  return (t, u) => {
    orbita(t, { c: [0, -.3, 0], d: mix(33, 30, eo(k(t, S[10], 3))), az: .08 * sin(t * .7), el: .09 });
    piso.material.uniforms.uZ.value = t * 1.4;
    [[w, -2.9], [a, 0], [te, 2.9]].forEach(([o, x], i) => {
      llega(o, t, S[10], { r: 200, d: .5 });
      o.position.set(x, -.3 + .06 * sin(t * 1.3 + i), 0); o.rotation.y = -.1 * (i - 1) + .05 * sin(t + i);
      o.scale.setScalar(late(t, 86.28 + i * .25, .1) * late(t, 88.68, .1));
    });
    w.globo.eje.rotation.y = t * .6;
    te.cur(Math.floor(t * 2.6) % 2 ? C.verde : '#1a3a28', Math.floor(t * 2.6) % 2 ? 1.3 : .6);
    // ¿cuál? el signo salta de una a otra
    llega(q, t, 86.28, { r: 180, d: .3, s: 1 });
    const j = cl(Math.floor((t - 86.28) / .27), 0, 3), xq = [-2.9, 0, 2.9, 0][j], p = ((t - 86.28) / .27) % 1;
    q.position.set(t < 87.36 ? xq : 0, 1.55 + (t < 87.36 ? .5 * Math.abs(sin(PI * p)) : .2 * sin(t * 2)), .8); q.rotation.y = .4 * sin(t * 2);
    golpe(t, 86.70, .2, .6); golpe(t, 88.68, .24, .9);
  };
});
