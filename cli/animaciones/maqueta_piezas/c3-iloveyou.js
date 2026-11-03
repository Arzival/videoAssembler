// Piezas 3D del capítulo c3-iloveyou (ILOVEYOU, mayo 2000). Corren dentro del mundo con M y THREE a la mano.
// Coordenadas del pasillo isométrico: s = a lo ancho de la pantalla, f = hacia la cámara.
const R2i = Math.SQRT1_2, P3 = (s, f, y = 0) => [(s + f) * R2i, y, (f - s) * R2i];
const en3 = (o, s, f, y = 0) => { const [x, yy, z] = P3(s, f, y); o.position.set(x, yy, z); return o };
const add3 = (...os) => { for (const o of os) M.scene.add(M.sombra(o)); return os[0] };

// pantalla con texto (líneas '\n'), emisiva, para monitores CRT
const pantalla3 = (txt, { w = .78, h = .58, bg = '#1f3f8f', fg = '#f6f3ec', barra = null, peso = 800 } = {}) => {
  const tex = M.lienzo(Math.round(320 * w), Math.round(320 * h), (g, cw, ch) => {
    g.fillStyle = bg; g.fillRect(0, 0, cw, ch);
    let y0 = 0;
    if (barra) { g.fillStyle = barra; g.fillRect(0, 0, cw, ch * .16); y0 = ch * .16 }
    const ls = txt.split('\n');
    let px = (ch - y0) * .78 / ls.length; g.font = `${peso} ${px}px Manrope`;
    while (px > 8 && Math.max(...ls.map(l => g.measureText(l).width)) > cw * .9) { px -= 1; g.font = `${peso} ${px}px Manrope` }
    g.fillStyle = fg; g.textBaseline = 'middle'; g.textAlign = 'left';
    ls.forEach((l, i) => g.fillText(l, cw * .05, y0 + (ch - y0) / 2 + (i - (ls.length - 1) / 2) * px * 1.15));
  });
  return new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: tex, emissive: '#ffffff', emissiveMap: tex, emissiveIntensity: .75, roughness: .6 }));
};

// PC del año 2000 sobre escritorio: monitor CRT beige, teclado, torre y (opcional) persona.
// pantallas = [textos u opciones]; devuelve {g, pant: [mallas], ver(i)} — ver(-1) apaga todas.
const pc3 = (pantallas = [], { persona = '#e8e2d6', escala = 1 } = {}) => {
  const { grupo, caja } = M;
  const g = grupo(0, 0, 0, caja(1.5, .72, .8, '#c9b79c'), caja(.62, .5, .55, '#e6dfcf', 0, .72, -.12), caja(.5, .1, .4, '#d8d0bf', 0, .72, -.12),
    caja(.66, .06, .22, '#efe9dc', 0, .72, .26), caja(.22, .52, .5, '#e6dfcf', .58, .72, -.1));
  if (persona) { const p = M.persona(persona, 0, .62); g.add(p) }
  const pant = pantallas.map(s => { const m = typeof s === 'string' ? pantalla3(s, { w: .48, h: .36 }) : pantalla3(s.txt, { w: .48, h: .36, ...s }); m.position.set(0, .97, .156); m.visible = false; g.add(m); return m });
  g.userData.s = escala;
  return { g: M.sombra(g), pant, ver: i => pant.forEach((m, j) => m.visible = j === i) };
};

// casa de maqueta con puerta
const casa3 = (c = '#ece7dd', techo = '#c8643a') => {
  const { grupo, caja, cono } = M;
  const g = grupo(0, 0, 0, caja(2.2, 1.5, 2, c), caja(.5, .9, .05, '#7a5a3a', .3, 0, 1.01), caja(.45, .4, .05, '#7fb2d6', -.55, .7, 1.01));
  const t = cono(1.75, 1.0, techo, 0, 1.5, 0, 4); t.rotation.y = Math.PI / 4; t.scale.set(1, 1, .9); g.add(t);
  return M.sombra(g);
};

// sobre gigante con solapa que se abre (solapa.rotation.x de 0 a -2.4)
const sobreG3 = (txt = 'CARTA') => {
  const { grupo, caja, letrero } = M;
  const g = grupo(0, 0, 0, caja(2.4, .12, 1.6, '#f4f1ea'));
  const l = M.pintura(txt, 1.6, .5, '#22252b'); l.position.set(0, .13, .25); g.add(l);
  const sello = caja(.3, .03, .3, '#d9483b', .85, .12, .45); g.add(sello);
  const bis = grupo(0, .12, -.8); g.add(bis);
  const solapa = caja(2.4, .04, .9, '#ebe6dc', 0, 0, 0); solapa.geometry.translate(0, 0, .45); bis.add(solapa);
  return { g: M.sombra(g), bis };
};

// caballo de Troya de madera sobre plataforma con ruedas
const caballo3 = () => {
  const { grupo, caja, cil } = M, mad = '#b98a52', osc = '#8a6236';
  const g = grupo(0, 0, 0, caja(2.6, .2, 1.1, osc, 0, .22, 0));
  for (const [x, z] of [[-1, .6], [1, .6], [-1, -.6], [1, -.6]]) { const r = cil(.24, .12, '#5b4228', x, .24, z, 12); r.rotation.x = Math.PI / 2; g.add(r) }
  for (const [x, z] of [[-.75, .3], [.75, .3], [-.75, -.3], [.75, -.3]]) g.add(caja(.2, .9, .2, mad, x, .42, z));
  g.add(caja(2, .75, .8, mad, 0, 1.3, 0), caja(.45, 1.0, .45, mad, .85, 1.85, 0), caja(.85, .38, .42, mad, 1.2, 2.65, 0), caja(.12, .3, .3, osc, .95, 2.95, 0));
  g.add(caja(.14, .7, .12, osc, -1.05, 1.4, 0));
  return M.sombra(g);
};

// edificio con letrero al frente (+z) y ventanas
const edificio3 = (nombre, c = '#ece7dd', w = 3.4, h = 2.4, d = 2.4, fg = '#f6f3ec', bg = '#22252b') => {
  const { grupo, caja, letrero } = M;
  const g = grupo(0, 0, 0, caja(w, h, d, c), caja(w + .1, .12, d + .1, '#c9c0b0', 0, h, 0));
  for (let i = 0; i < 4; i++) g.add(caja(.5, .45, .04, '#7fb2d6', -w / 2 + .55 + i * (w - 1.1) / 3, .5, d / 2 + .01));
  const l = letrero(nombre, { w: w * .92, h: .66, bg, fg, grosor: .08 }); l.position.set(0, h - .86, d / 2 + .04); g.add(l);
  return M.sombra(g);
};

// tribunal: escalones, columnas y frontón con letrero
const tribunal3 = () => {
  const { grupo, caja, cil, cono, letrero } = M;
  const g = grupo(0, 0, 0, caja(4.4, .25, 2.8, '#d6d1c6'), caja(4.0, .25, 2.5, '#e3ded4', 0, .25, 0), caja(3.6, 2.2, 1.6, '#ece7dd', 0, .5, -.4));
  for (let i = 0; i < 5; i++) g.add(cil(.16, 2.2, '#f4f1ea', -1.6 + i * .8, .5, .75, 12));
  g.add(caja(3.9, .3, 2.2, '#e3ded4', 0, 2.7, -.1));
  const fr = cono(2.3, .8, '#ece7dd', 0, 3.0, -.1, 4); fr.rotation.y = Math.PI / 4; fr.scale.set(1.2, 1, .5); g.add(fr);
  const l = letrero('TRIBUNAL', { w: 2.2, h: .5, bg: '#22252b', fg: '#f6f3ec', grosor: .06 }); l.position.set(0, 1.9, .25); g.add(l);
  return M.sombra(g);
};

// pila de billetes (verde)
const billetes3 = (n = 6) => {
  const g = M.grupo(0, 0, 0);
  for (let i = 0; i < n; i++) g.add(M.caja(1.1, .14, .55, i % 2 ? '#6fae6a' : '#5e9c5a', (M.h(i) - .5) * .08, i * .145, (M.h(i + 7) - .5) * .06));
  return M.sombra(g);
};

// panel de configuración tipo Windows 2000 con casillas; set(i, on) prende/apaga la palomita
const opciones3 = (filas) => {
  const { grupo, caja, letrero } = M;
  const g = grupo(0, 0, 0, caja(4.2, .2, .6, '#8e939b'), caja(4, 2.6, .14, '#d4d0c8', 0, .2, 0), caja(4, .36, .16, '#0a246a', 0, 2.44, 0));
  const tl = letrero('OPCIONES DE CARPETA', { w: 3.6, h: .3, bg: '#0a246a', fg: '#ffffff', grosor: .02 }); tl.position.set(0, 2.47, .09); g.add(tl);
  const cas = filas.map((txt, i) => {
    const y = 1.75 - i * .8;
    const caja0 = caja(.42, .42, .06, '#ffffff', -1.65, y, .08); g.add(caja0);
    const pal = letrero('✓', { w: .36, h: .36, bg: '#ffffff', fg: '#1d1d1d', grosor: .02 }); pal.position.set(-1.65, y + .03, .12); g.add(pal);
    const tx = letrero(txt, { w: 3.0, h: .5, bg: '#d4d0c8', fg: '#1d1d1d', fam: 'Manrope', peso: 800, grosor: .02, align: 'left' }); tx.position.set(.1, y - .04, .09); g.add(tx);
    return { caja0, pal };
  });
  return { g: M.sombra(g), cas };
};
