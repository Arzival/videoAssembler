// Piezas 3D del capítulo c3-ariane (Ariane 5, 1996). Corren dentro del mundo con M y THREE a la mano.
// Coordenadas del pasillo isométrico: s = a lo ancho de la pantalla, f = hacia la cámara.
const R23 = Math.SQRT1_2, P3 = (s, f, y = 0) => [(s + f) * R23, y, (f - s) * R23];
const en3 = (o, s, f, y = 0) => { const [x, yy, z] = P3(s, f, y); o.position.set(x, yy, z); return o };
const add3 = (...os) => { for (const o of os) M.scene.add(M.sombra(o)); return os[0] };
const EJE_F3 = new THREE.Vector3(1, 0, 1).normalize();   // girar sobre este eje = inclinarse a la izquierda/derecha en pantalla

// Ariane 5: etapa central + dos aceleradores laterales + tobera (devuelve piezas sueltas para romperlo)
const ariane5 = (s = 1) => {
  const { caja, cil, cono, grupo } = M;
  const nucleo = grupo(0, 0, 0, cil(.45 * s, 3.4 * s, '#f2efe8', 0, 0, 0, 14), cono(.45 * s, 1.0 * s, '#f2efe8', 0, 3.4 * s, 0, 14),
    cil(.46 * s, .1 * s, '#2b4fa8', 0, 2.5 * s, 0, 14), cil(.46 * s, .06 * s, '#d9483b', 0, 2.68 * s, 0, 14));
  const acel = sx => grupo(sx * .72 * s, 0, 0, cil(.24 * s, 2.6 * s, '#e6e1d6', 0, 0, 0, 10), cono(.24 * s, .5 * s, '#e6e1d6', 0, 2.6 * s, 0, 10),
    cil(.2 * s, .3 * s, '#3a3d44', 0, -.3 * s, 0, 8));
  const bL = acel(1), bR = acel(-1);
  const tob = grupo(0, 0, 0, cil(.26 * s, .38 * s, '#3a3d44', 0, -.38 * s, 0, 10));
  const g = grupo(0, 0, 0, nucleo, bL, bR, tob);
  return { g: M.sombra(g), nucleo, bL, bR, tob };
};

// Ariane 4: más bajito y delgado, con aceleradores chicos
const ariane4 = (s = 1) => {
  const { cil, cono, grupo } = M;
  const g = grupo(0, 0, 0, cil(.33 * s, 3.0 * s, '#e9e4d8', 0, 0, 0, 12), cono(.33 * s, .8 * s, '#e9e4d8', 0, 3.0 * s, 0, 12),
    cil(.34 * s, .08 * s, '#2b4fa8', 0, 2.2 * s, 0, 12));
  for (const [x, z] of [[.48, 0], [-.48, 0], [0, .48], [0, -.48]]) g.add(cil(.13 * s, 1.1 * s, '#d6d1c6', x * s, 0, z * s, 8), cono(.13 * s, .3 * s, '#d6d1c6', x * s, 1.1 * s, z * s, 8));
  return M.sombra(g);
};

// plataforma de lanzamiento con torre roja y blanca
const plataforma3 = (w = 3, torre = 5.4) => {
  const { caja, grupo } = M;
  const g = grupo(0, 0, 0, caja(w, .5, w, '#b9b2a6'), caja(w * .5, .06, w * .5, '#8e8a82', 0, .5, 0));
  const tw = grupo(-w / 2 + .3, .5, -w / 2 + .3);
  for (let i = 0; i < 9; i++) tw.add(caja(.36, torre / 9, .36, i % 2 ? '#f2efe8' : '#d9483b', 0, i * torre / 9, 0));
  tw.add(caja(.9, .08, .12, '#8e939b', .45, torre * .75, 0));
  g.add(tw);
  return M.sombra(g);
};

// satélite chiquito (cuerpo dorado + dos paneles)
const satelite3 = () => { const { caja, grupo } = M; return M.sombra(grupo(0, 0, 0, caja(.22, .2, .22, '#d9bf6a', 0, -.1, 0), caja(.5, .03, .18, '#2c4a7a', -.36, 0, 0), caja(.5, .03, .18, '#2c4a7a', .36, 0, 0))) };

// nube low-poly
const nube3 = (s = 1) => { const { bola, grupo } = M; const g = grupo(0, 0, 0, bola(.7 * s, '#f6f3ec', 0, 0, 0, 1), bola(.55 * s, '#f6f3ec', .75 * s, -.1 * s, 0, 1), bola(.5 * s, '#f6f3ec', -.7 * s, -.15 * s, .1, 1)); g.traverse(m => { if (m.isMesh) m.castShadow = false }); return g };

// caja de bits: base + n×n ranuras (devuelve {g, base, celdas:[[s,f]] relativas al centro})
const bandeja3 = (n, paso = .34, c = '#3a3f4a') => {
  const { caja, grupo, mat } = M;
  const w = n * paso + .3;
  const base = caja(w, .18, w, c, 0, 0, 0, { emissive: '#000' });
  const g = grupo(0, 0, 0, base);
  const celdas = [];
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
    const ss = (i - (n - 1) / 2) * paso, ff = (j - (n - 1) / 2) * paso;
    celdas.push([ss, ff]);
    const r = caja(paso * .82, .03, paso * .82, '#22252b'); r.position.set((ss + ff) * R23, .18, (ff - ss) * R23); r.rotation.y = 0; g.add(r);
  }
  base.rotation.y = Math.PI / 4;
  g.children.forEach(m => { m.rotation.y = Math.PI / 4 });
  return { g: M.sombra(g), base, celdas };
};

// tambor del odómetro: 10 placas con los dígitos alrededor del eje x local; gira con valor v (0–10, continuo)
const tambor3 = (r = .5, w = .62, hh = .32) => {
  const { grupo, letrero } = M;
  const g = grupo(0, 0, 0);
  for (let d = 0; d < 10; d++) {
    const a = d * Math.PI / 5;
    const l = letrero(String(d), { w, h: hh, bg: '#f4f1ea', fg: '#22252b', grosor: .03, fam: 'Manrope', peso: 800 });
    l.position.y = -hh / 2;
    const p = grupo(0, 0, 0, l); p.position.set(0, -r * Math.sin(a), r * Math.cos(a)); p.rotation.x = a; g.add(p);
  }
  return { g, pon: v => { g.rotation.x = -v * Math.PI / 5 } };
};

// coche viejo de lado (largo sobre su x local)
const coche3 = (c = '#c8643a') => {
  const { caja, cil, grupo } = M;
  const g = grupo(0, 0, 0, caja(2.3, .55, 1.0, c, 0, .22, 0), caja(1.15, .48, .92, '#e9e3d6', -.15, .77, 0), caja(1.0, .36, .94, '#7fb2d6', -.15, .82, 0));
  const ruedas = [];
  for (const x of [-.75, .75]) for (const z of [-.5, .5]) { const w = cil(.25, .16, '#2b2d31', 0, 0, 0, 12); w.geometry.translate(0, -.08, 0); w.rotation.x = Math.PI / 2; const p = grupo(x, .25, z, w); g.add(p); ruedas.push(w) }
  return { g: M.sombra(g), ruedas };
};

// candado dorado
const candado3 = () => {
  const { caja, grupo, mat } = M;
  const arco = new THREE.Mesh(new THREE.TorusGeometry(.12, .035, 6, 14, Math.PI), mat('#b9bcc2'));
  arco.position.y = .3;
  return M.sombra(grupo(0, 0, 0, caja(.36, .3, .2, '#d9a441'), arco, caja(.06, .1, .02, '#5a4520', 0, .1, .1)));
};

// caja de computadora (SRI / computadora de vuelo) con letrero al frente y LED
const compu3 = (nombre, w = 1.5, hh = 1.2, d = 1.1, c = '#d6d1c6') => {
  const { caja, grupo, letrero, brillo } = M;
  const g = grupo(0, 0, 0, caja(w + .2, .3, d + .2, '#9b958a'), caja(w, hh, d, c, 0, .3, 0));
  const l = letrero(nombre, { w: w * .86, h: .5, bg: '#22252b', fg: '#f6f3ec', grosor: .05 }); l.position.set(0, .3 + hh * .45, d / 2 + .02); g.add(l);
  const led = new THREE.Mesh(new THREE.SphereGeometry(.11, 10, 8), brillo('#69d17c', 1.2)); led.position.set(w / 2 - .25, .3 + hh * .2, d / 2 + .05); g.add(led);
  for (let i = 0; i < 4; i++) g.add(caja(w * .6, .05, .02, '#8e939b', -.15, .3 + .14 + i * .1, d / 2 + .01));
  return { g: M.sombra(g), led };
};
