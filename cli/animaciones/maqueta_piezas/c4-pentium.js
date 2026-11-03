// Piezas del capítulo Nº4 · el Pentium que no sabía dividir (FDIV, 1994). Corren dentro del mundo con M y THREE.
// chipPentium(): chip gigante con su «tabla» interna (rejilla de celdas) encima; edificio(): bloque con letrero en la azotea;
// cajaCPU(): caja de procesador; pizarron(): pizarrón con la división; multitud(): gente enojada con pancartas.
const chipPentium = (n = 10, lado = 4.2) => {
  const {caja, grupo, brillo, sombra} = M;
  const g = grupo(0, 0, 0, caja(lado, .5, lado, '#2b2e35'));
  const tapa = new THREE.Mesh(new THREE.BoxGeometry(lado * .8, .1, lado * .8).translate(0, .05, 0), brillo('#b9bcc2', 0));
  tapa.position.y = .5; g.add(tapa);
  for (let i = 0; i < 12; i++) for (const sx of [-1, 1]) {
    g.add(caja(.12, .08, .26, '#d9a441', sx * (lado / 2 + .08), .05, -lado * .42 + i * lado * .84 / 11));
    g.add(caja(.26, .08, .12, '#d9a441', -lado * .42 + i * lado * .84 / 11, .05, sx * (lado / 2 + .08)));
  }
  // la tabla: n×n celdas sobre la tapa (cada una con su propio material para encenderla)
  const paso = lado * .8 / n, celdas = [];
  for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) {
    const m = new THREE.Mesh(new THREE.BoxGeometry(paso * .8, .12, paso * .8).translate(0, .06, 0), brillo('#3d4a5c', 0));
    m.position.set(-lado * .4 + paso * (c + .5), .6, -lado * .4 + paso * (r + .5)); m.castShadow = m.receiveShadow = true;
    m.userData = {r, c, y0: .6}; g.add(m); celdas.push(m);
  }
  // huecos rojos debajo de las celdas que faltan
  const hueco = (cel) => { const m = new THREE.Mesh(new THREE.BoxGeometry(paso * .82, .04, paso * .82), brillo('#ff3347', 0)); m.position.set(cel.position.x, .57, cel.position.z); m.visible = false; g.add(m); return m };
  return {g: sombra(g), tapa, celdas, hueco, paso};
};
const edificio = (nombre, w, h, d, c = '#e9e4da', {bg = '#22252b', fg = '#f6f3ec'} = {}) => {
  const {caja, grupo, letrero, sombra} = M;
  const g = grupo(0, 0, 0, caja(w, h, d, c));
  for (let y = .6; y < h - .4; y += .7) for (let x = -w / 2 + .5; x < w / 2 - .3; x += .7) g.add(caja(.4, .38, .04, '#9fb3c8', x + .2, y, d / 2));
  g.add(caja(w * .3, .9, .06, '#6d7480', 0, 0, d / 2));
  const l = letrero(nombre, {w: Math.min(w * .9, nombre.length * .75 + .8), h: 1, bg, fg, grosor: .12});
  l.position.set(0, h, 0); g.add(l);
  g.userData.s = 1; return {g: sombra(g), l};
};
const cajaCPU = (c = '#2a6fd6') => {
  const {caja, grupo, sombra} = M;
  const g = grupo(0, 0, 0, caja(.6, .36, .44, '#f1ede4'), caja(.62, .12, .46, c, 0, .12, 0), caja(.18, .02, .18, '#2b2e35', .12, .37, .08));
  g.userData.s = 1; return sombra(g);
};
const pizarron = (txt) => {
  const {caja, grupo, letrero, sombra} = M;
  const l = letrero(txt, {w: 4.6, h: 1.7, bg: '#24402f', fg: '#eef2e4', fam: '"Space Grotesk"', peso: 500, grosor: .1, canto: '#8a6a44'});
  l.position.y = .9;
  const g = grupo(0, 0, 0, caja(.1, .9, .1, '#8a6a44', -2, 0, 0), caja(.1, .9, .1, '#8a6a44', 2, 0, 0), l);
  g.userData.s = 1; return sombra(g);
};
const multitud = (n, radio, semilla = 3) => {
  const {persona, grupo, caja, letrero, h, sombra} = M;
  const cols = ['#e8e2d6', '#f0d9a8', '#bcd3e6', '#d6c4e0', '#c9dcc0'];
  return [...Array(n)].map((_, i) => {
    const a = h(i + semilla) * Math.PI * 2, r = radio * (.45 + .55 * h(i * 7 + semilla));
    const p = grupo(Math.cos(a) * r, 0, Math.sin(a) * r, persona(cols[i % 5]));
    if (i % 2 === 0) {
      const pc = letrero(i % 4 ? '¡!' : '÷ ?', {w: .55, h: .4, bg: '#d9483b', fg: '#fff', grosor: .04});
      pc.position.set(0, 1.25, 0); p.add(caja(.04, .5, .04, '#8a6a44', 0, .8, 0)); p.add(pc);
    }
    p.rotation.y = Math.PI / 4; p.userData.s = 1; return sombra(p);
  });
};
