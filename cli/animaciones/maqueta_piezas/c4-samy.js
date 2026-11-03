// Piezas 3D del capítulo c4-samy (gusano Samy de MySpace, 2005). Corren dentro del mundo con M y THREE a la mano.
// Coordenadas del pasillo isométrico: s = a lo ancho de la pantalla, f = hacia la cámara.
const R2s = Math.SQRT1_2, P4 = (s, f, y = 0) => [(s + f) * R2s, y, (f - s) * R2s];
const en4 = (o, s, f, y = 0) => { const [x, yy, z] = P4(s, f, y); o.position.set(x, yy, z); return o };
const add4 = (...os) => { for (const o of os) M.scene.add(M.sombra(o)); return os[0] };

// tarjeta de perfil de MySpace: base, marco azul, avatar, nombre y la frase de Samy (oculta hasta el contagio)
const perfil4 = (nombre, avatar = '#e8b98a') => {
  const { grupo, caja, letrero } = M;
  const g = grupo(0, 0, 0, caja(1.7, .14, 1.1, '#e9e4da'), caja(1.5, 1.25, .1, '#2f57c9', 0, .14, -.2));
  const cara = letrero(nombre, { w: 1.3, h: .42, bg: '#f4f1ea', fg: '#22252b', grosor: .06 }); cara.position.set(0, .24, -.13); g.add(cara);
  const av = caja(.5, .5, .06, avatar, 0, .72, -.12); g.add(av);
  const ban = letrero('SAMY IS\nMY HERO', { w: 1.42, h: .62, bg: '#d9483b', fg: '#f6f3ec', grosor: .1 });
  const bg = grupo(0, .7, -.02, ban); bg.userData.s = 1; bg.visible = false; g.add(bg);
  g.userData = { s: 1, av, ban: bg };
  return M.sombra(g);
};

// navegador gigante con la página del perfil infectado
const navegador4 = () => {
  const { grupo, caja, letrero } = M;
  const g = grupo(0, 0, 0, caja(6.4, 4.2, .3, '#22252b'), caja(.5, .4, .5, '#4a5059', 0, -.4, 0));
  const barra = letrero('myspace.com/samy', { w: 6, h: .5, bg: '#2f57c9', fg: '#f6f3ec', grosor: .05, fam: 'Manrope', peso: 800 }); barra.position.set(0, 3.5, .16); g.add(barra);
  const cuerpo = letrero('SAMY\nbut most of all,\nsamy is my hero', { w: 6, h: 3.1, bg: '#f4f1ea', fg: '#22252b', grosor: .05 }); cuerpo.position.set(0, .25, .16); g.add(cuerpo);
  const cod = letrero('<scr' + 'ipt>', { w: 2.2, h: .62, bg: '#0d1a10', fg: '#7fe0a0', grosor: .12, fam: 'Manrope', peso: 800 });
  const cg = grupo(1.7, .45, .24, cod); cg.userData.s = 1; cg.visible = false; g.add(cg);
  g.userData = { s: 1, cod: cg };
  return M.sombra(g);
};

// computadora del visitante: escritorio, persona y monitor que se enciende en verde cuando corre el código
const visitante4 = () => {
  const { grupo, caja, persona, brillo } = M;
  const g = grupo(0, 0, 0, caja(1.6, .72, .8, '#c9b79c'), caja(.9, .62, .08, '#2b2e35', 0, .72, -.22), persona('#f0d9a8', 0, .55));
  const p = new THREE.Mesh(new THREE.BoxGeometry(.8, .5, .02), brillo('#7fd6ff', .8)); p.position.set(0, 1.03, -.17); g.add(p);
  g.userData = { s: 1, pant: p };
  return M.sombra(g);
};

// paquete de código que salta de pantalla en pantalla
const paquete4 = () => {
  const l = M.letrero('</>', { w: .7, h: .5, bg: '#0d1a10', fg: '#7fe0a0', grosor: .3, fam: 'Manrope', peso: 800 });
  const g = M.grupo(0, 0, 0, l); g.userData.s = 1; return M.sombra(g);
};

// casa de Kamkar (techo de cuatro aguas y puerta al frente)
const casa4 = () => {
  const { grupo, caja, cono } = M;
  const g = grupo(0, 0, 0, caja(3.4, 2.1, 2.8, '#e9dcc6'), caja(3.6, .12, 3, '#c9b79c', 0, 2.1, 0));
  const techo = cono(2.7, 1.5, '#8a5a44', 0, 2.2, 0, 4); techo.rotation.y = Math.PI / 4; g.add(techo);
  for (const x of [-1.05, 1.05]) g.add(caja(.6, .5, .05, '#7fb2d6', x, 1.05, 1.41));
  const bisagra = grupo(-.35, .02, 1.42, caja(.7, 1.25, .08, '#6b4a33', .35, 0, 0)); g.add(bisagra);
  g.userData = { s: 1, puerta: bisagra };
  return M.sombra(g);
};

// camioneta negra con torreta roja/azul
const suv4 = () => {
  const { grupo, caja, cil, brillo } = M;
  const g = grupo(0, 0, 0, caja(1.1, .65, 2.4, '#1c1f26', 0, .25, 0), caja(1.0, .5, 1.5, '#262a33', 0, .9, -.2), caja(.9, .3, .05, '#7fb2d6', 0, 1.0, .56));
  for (const [x, z] of [[-.55, .8], [.55, .8], [-.55, -.8], [.55, -.8]]) { const r = cil(.24, .2, '#111', x, .24, z, 10); r.rotation.z = Math.PI / 2; g.add(r) }
  const rojo = new THREE.Mesh(new THREE.BoxGeometry(.32, .14, .2), brillo('#ff3347', .2)); rojo.position.set(-.2, 1.47, -.2); g.add(rojo);
  const azul = new THREE.Mesh(new THREE.BoxGeometry(.32, .14, .2), brillo('#2f6bff', .2)); azul.position.set(.2, 1.47, -.2); g.add(azul);
  g.userData = { s: 1, rojo, azul };
  return M.sombra(g);
};

// juzgado: escalones, columnas, frontón y letrero
const juzgado4 = () => {
  const { grupo, caja, cil, cono, letrero } = M;
  const g = grupo(0, 0, 0, caja(5.6, .25, 3.6, '#a9a090'), caja(5.2, .25, 3.3, '#b8af9f', 0, .25, 0), caja(4.8, .25, 3, '#c6bdad', 0, .5, 0));
  for (let i = 0; i < 5; i++) g.add(cil(.2, 2.4, '#efe9dc', -1.9 + i * .95, .75, 1.1, 12));
  g.add(caja(4.4, 2.4, 1.6, '#8e8676', 0, .75, -.4));
  g.add(caja(5, .35, 3, '#d8cfbf', 0, 3.15, 0));
  const fr = cono(2.6, .75, '#b8af9f', 0, 3.5, 0, 4); fr.rotation.y = Math.PI / 4; fr.scale.z = .45; g.add(fr);
  const l = letrero('CORTE', { w: 2.4, h: .5, bg: '#22252b', fg: '#f6f3ec', grosor: .08 }); l.position.set(0, 3.12, 1.52); g.add(l);
  return M.sombra(g);
};

// mazo de juez sobre su base; devuelve {g, brazo}
const mazo4 = () => {
  const { grupo, caja, cil } = M;
  const g = grupo(0, 0, 0, cil(.55, .18, '#6b4a33', 0, 0, 0, 16));
  const brazo = grupo(-.9, .5, 0);
  const mango = caja(1.3, .1, .1, '#8a5a44', .65, -.05, 0); brazo.add(mango);
  const cabeza = cil(.22, .7, '#6b4a33', 1.2, -.35, 0, 12); cabeza.rotation.x = Math.PI / 2; cabeza.position.set(1.2, 0, -.35); brazo.add(cabeza);
  g.add(brazo);
  return { g: M.sombra(g), brazo };
};

// banda transportadora con la compuerta que escapa el texto
const banda4 = () => {
  const { grupo, caja, letrero } = M;
  const g = grupo(0, 0, 0, caja(9, .5, 1.3, '#4a5059'), caja(9.1, .06, 1.1, '#2b2e35', 0, .5, 0));
  for (const x of [-.9, .9]) g.add(caja(.22, 2.2, .22, '#3fa463', 0, .5, x));
  g.add(caja(.3, .3, 2.1, '#3fa463', 0, 2.7, 0));
  const l = letrero('ESCAPAR', { w: 2.2, h: .5, bg: '#1f6b3d', fg: '#f6f3ec', grosor: .08 }); l.position.set(0, 3.0, 1.12); g.add(l);
  return M.sombra(g);
};
