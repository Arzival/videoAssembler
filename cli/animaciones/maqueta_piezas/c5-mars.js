// Piezas 3D del capítulo c5-mars (Mars Climate Orbiter). Corren dentro del mundo con M y THREE a la mano.
// Coordenadas del pasillo isométrico: s = a lo ancho de la pantalla, f = hacia la cámara.
const R2m = Math.SQRT1_2, P5 = (s, f, y = 0) => [(s + f) * R2m, y, (f - s) * R2m];
const en5 = (o, s, f, y = 0) => { const [x, yy, z] = P5(s, f, y); o.position.set(x, yy, z); return o };
const add5 = (...os) => { for (const o of os) M.scene.add(M.sombra(o)); return os[0] };

// sonda: cuerpo dorado (aislante), un solo panel solar y antena de plato
const sondaMCO = () => {
  const { caja, cil, grupo } = M;
  const g = grupo(0, 0, 0, caja(.5, .55, .5, '#d9bf6a', 0, -.27, 0), caja(1.7, .05, .6, '#2c4a7a', -1.15, 0, 0), caja(.5, .06, .06, '#8e939b', -.3, 0, 0));
  const plato = cil(.3, .06, '#efe9dc', 0, .28, 0, 12); g.add(plato);
  return M.sombra(g);
};

// edificio con letrero al frente (+z) y ventanas
const edificio5 = (nombre, c = '#ece7dd', w = 3, h = 2.2, d = 2.4, fg = '#f6f3ec', bg = '#22252b') => {
  const { grupo, caja, letrero } = M;
  const g = grupo(0, 0, 0, caja(w, h, d, c), caja(w + .1, .12, d + .1, '#c9c0b0', 0, h, 0));
  for (let i = 0; i < 3; i++) g.add(caja(.55, .45, .04, '#7fb2d6', -w / 2 + .6 + i * (w - 1.2) / 2, .45, d / 2 + .01));
  const l = letrero(nombre, { w: w * .92, h: .62, bg, fg, grosor: .08 }); l.position.set(0, h - .82, d / 2 + .04); g.add(l);
  return M.sombra(g);
};

// escritorio con persona y pantalla encendida
const escritorio5 = (c = '#e8e2d6', pant = '#7fd6ff') => {
  const { grupo, caja, persona, brillo } = M;
  const g = grupo(0, 0, 0, caja(1.4, .7, .7, '#c9b79c'), caja(.7, .5, .06, '#2b2e35', 0, .7, -.18), persona(c, 0, .62));
  const p = new THREE.Mesh(new THREE.BoxGeometry(.6, .4, .02), brillo(pant, .8)); p.position.set(0, .95, -.14); g.add(p);
  return M.sombra(g);
};

// burbuja de pensamiento («?», «!») sobre una persona
const burbuja5 = (txt, bg = '#f6f3ec', fg = '#22252b') => {
  const l = M.letrero(txt, { w: .62, h: .62, bg, fg, grosor: .1 });
  const g = M.grupo(0, 0, 0, l); g.userData.s = 1; return M.sombra(g);
};

// cohete Delta II: cuerpo azul, cofia blanca y motores auxiliares
const delta5 = () => {
  const { grupo, cil, cono } = M;
  const g = grupo(0, 0, 0, cil(.38, 3.6, '#5b86ab', 0, 0, 0, 12), cil(.42, 1.1, '#f2efe8', 0, 3.6, 0, 12), cono(.42, .8, '#f2efe8', 0, 4.7, 0, 12));
  for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; g.add(cil(.13, 1.4, '#f2efe8', Math.cos(a) * .52, 0, Math.sin(a) * .52, 8)) }
  return M.sombra(g);
};

// báscula de dos platos: devuelve {g, viga, izq, der, ang(a)}
const bascula5 = () => {
  const { grupo, caja, cil } = M;
  const g = grupo(0, 0, 0, cil(.9, .25, '#8e939b', 0, 0, 0, 16), caja(.22, 2.4, .22, '#6c727c', 0, .25, 0));
  const viga = grupo(0, 2.65, 0, caja(4.4, .14, .22, '#4a5059', 0, -.07, 0)); g.add(viga);
  const plato = () => grupo(0, 0, 0, caja(.04, 1.0, .04, '#8e939b', 0, -1.0, 0), cil(.95, .08, '#b9bcc2', 0, -1.08, 0, 16));
  const izq = plato(), der = plato(); izq.position.x = -2.05; der.position.x = 2.05; viga.add(izq, der);
  const ang = a => { viga.rotation.z = a; izq.rotation.z = der.rotation.z = -a };
  return { g: M.sombra(g), viga, izq, der, ang };
};

// pesa con etiqueta en la cara de enfrente
const pesa5 = (lado, txt, c) => {
  const { grupo, caja, letrero } = M;
  const g = grupo(0, 0, 0, caja(lado, lado, lado, c));
  const l = letrero(txt, { w: lado * .92, h: lado * .5, bg: c, fg: '#f6f3ec', grosor: .02 }); l.position.set(0, lado * .25, lado / 2 + .01); g.add(l);
  return M.sombra(g);
};

// anillo horizontal (órbita) alrededor de un centro
const anillo5 = (r, c, grosor = .05, op = 1) => {
  const m = new THREE.Mesh(new THREE.TorusGeometry(r, grosor, 6, 96),
    new THREE.MeshStandardMaterial({ color: c, emissive: c, emissiveIntensity: .7, roughness: .6, transparent: op < 1, opacity: op }));
  m.rotation.x = Math.PI / 2; return m;
};

// hoja de formulario (casillas vacías)
const formulario5 = () => {
  const l = M.letrero('FORMULARIO\n[ ] ______\n[ ] ______\n[ ] ______', { w: 1.0, h: 1.3, bg: '#f7f4ee', fg: '#22252b', fam: 'Manrope', peso: 800, grosor: .03, align: 'left' });
  const g = M.grupo(0, 0, 0, l); g.userData.s = 1; return M.sombra(g);
};

// chip (adelanto del capítulo siguiente)
const chip5 = () => {
  const { grupo, caja } = M;
  const g = grupo(0, 0, 0, caja(2, .22, 2, '#2b2e35'), caja(1.1, .06, 1.1, '#b9bcc2', 0, .22, 0));
  for (let i = 0; i < 8; i++) for (const sx of [-1, 1]) { g.add(caja(.08, .05, .18, '#d9a441', sx * 1.05, .02, -.8 + i * .23)); g.add(caja(.18, .05, .08, '#d9a441', -.8 + i * .23, .02, sx * 1.05)) }
  return M.sombra(g);
};
