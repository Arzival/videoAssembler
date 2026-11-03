// Piezas 3D del capítulo c5-xz (YouTube Archivo #02: la puerta trasera de XZ Utils). Corren dentro del mundo con M y THREE.
// Coordenadas del pasillo isométrico: s = a lo ancho de la pantalla, f = hacia la cámara.
const R2x = Math.SQRT1_2, PX = (s, f, y = 0) => [(s + f) * R2x, y, (f - s) * R2x];
const enX = (o, s, f, y = 0) => { const [x, yy, z] = PX(s, f, y); o.position.set(x, yy, z); return o };
const addX = (...os) => { for (const o of os) M.scene.add(M.sombra(o)); return os[0] };

// escritorio con persona y pantalla encendida (frente = +z)
const mesaX = (c = '#e8e2d6', pant = '#7fd6ff') => {
  const { grupo, caja, persona, brillo } = M;
  const g = grupo(0, 0, 0, caja(1.4, .7, .7, '#c9b79c'), caja(.7, .5, .06, '#2b2e35', 0, .7, -.18), persona(c, 0, .62));
  const p = new THREE.Mesh(new THREE.BoxGeometry(.6, .4, .02), brillo(pant, .8)); p.position.set(0, .95, -.14); g.add(p);
  g.userData.pant = p; return M.sombra(g);
};

// burbuja / letrero chico flotante («!», «z», «?»)
const globoX = (txt, bg = '#f6f3ec', fg = '#22252b', w = .62) => {
  const l = M.letrero(txt, { w, h: .62, bg, fg, grosor: .1 });
  const g = M.grupo(0, 0, 0, l); g.userData.s = 1; return M.sombra(g);
};

// caja de versión (paquete) con su número al frente y una puertita roja escondida a la derecha del frente
const versionX = (txt, c = '#e9e1cf', fg = '#22252b') => {
  const { grupo, caja, letrero } = M;
  const g = grupo(0, 0, 0, caja(1.4, 1.0, 1.0, c), caja(1.44, .12, 1.04, '#c9b48c', 0, .5, 0));
  const l = letrero(txt, { w: .82, h: .42, bg: '#f6f3ec', fg, grosor: .03 }); l.position.set(-.2, .3, .51); g.add(l);
  const puerta = grupo(.45, .12, .53, caja(.32, .62, .04, '#d9483b'), caja(.06, .06, .06, '#ffcf3a', .1, .3, .03));
  puerta.userData.s = 1; g.add(puerta); g.userData.puerta = puerta;
  g.userData.s = 1; return M.sombra(g);
};

// llave dorada (aro + vástago + dientes), acostada para que se lea de lado
const llaveX = (c = '#e3b341') => {
  const { grupo, caja, brillo } = M;
  const aro = new THREE.Mesh(new THREE.TorusGeometry(.32, .09, 8, 20), brillo(c, .35)); aro.position.x = -.55;
  const g = grupo(0, 0, 0, aro, caja(1.1, .12, .12, c, .1, -.06, 0), caja(.12, .26, .12, c, .5, -.3, 0), caja(.12, .18, .12, c, .3, -.22, 0));
  const mt = brillo(c, .35); g.children.forEach(m => { if (m.isMesh) m.material = mt });
  g.userData.s = 1; return M.sombra(g);
};

// medidor de gravedad: 10 bloques que se encienden de abajo hacia arriba
const medidorX = () => {
  const { grupo, caja, letrero, brillo } = M;
  const g = grupo(0, 0, 0, caja(1.5, .2, 1.1, '#2b2e35'));
  const bloques = [...Array(10)].map((_, i) => {
    const b = new THREE.Mesh(new THREE.BoxGeometry(1.1, .24, .7).translate(0, .12, 0), new THREE.MeshStandardMaterial({ color: '#5b6070', roughness: .5, flatShading: true }));
    b.position.y = .25 + i * .36; b.castShadow = true; g.add(b); return b;
  });
  const l = letrero('GRAVEDAD', { w: 1.8, h: .42, bg: '#22252b', fg: '#f6f3ec', grosor: .06 }); l.position.set(0, 3.95, 0); g.add(l);
  return { g: M.sombra(g), bloques };
};

// barra de CPU (se llena) sobre un pedestal con letrero
const cpuX = () => {
  const { grupo, caja, letrero, brillo } = M;
  const g = grupo(0, 0, 0, caja(.9, .14, .9, '#2b2e35'), caja(.7, 3.0, .08, '#3a3d48', 0, .14, -.32));
  const barra = new THREE.Mesh(new THREE.BoxGeometry(.56, 2.9, .3).translate(0, 1.45, 0), brillo('#ff3347', 1.1));
  barra.position.set(0, .18, 0); g.add(barra);
  const l = letrero('CPU', { w: .9, h: .36, bg: '#22252b', fg: '#f6f3ec', grosor: .06 }); l.position.set(0, 3.2, 0); g.add(l);
  return { g: M.sombra(g), barra };
};

// servidor: edificio con racks, puerta principal «OPEN SSH» al frente y, a su derecha, una puerta trasera que al principio
// es del color del muro (hoja con material propio: se pinta de rojo al descubrirla) — devuelve {g, racks, bisagra, hoja, alarma}
const servidorX = () => {
  const { grupo, caja, letrero, cuarto, rack, led, malla, brillo } = M;
  const g = grupo(0, 0, 0, cuarto(0, 0, 5, 4, 2.8, '#e3e9ef', '#cfd6dd'), caja(5, 1.1, .2, '#e3e9ef', 0, 0, 1.9));
  const racks = [-1.6, -.5, .6].map(x => { const r = rack(x, -1.2, 2.3, .9); g.add(r.g); r.leds.forEach(l => led(l, '#69d17c', .9)); return r });
  const marco = grupo(-.9, 0, 1.95, caja(1.5, 1.9, .14, '#2f57c9'), caja(1.1, 1.6, .16, '#9fb7e8', 0, .08, 0));
  const ls = letrero('OPEN SSH', { w: 1.9, h: .5, bg: '#22252b', fg: '#f6f3ec', grosor: .08 }); ls.position.set(0, 2.0, .02); marco.add(ls);
  g.add(marco);
  const bisagra = grupo(1.2, .05, 2.02);
  const hoja = malla(new THREE.BoxGeometry(.9, 1.2, .08).translate(.45, .6, 0), new THREE.MeshStandardMaterial({ color: '#e3e9ef', roughness: .7, flatShading: true }));
  bisagra.add(hoja); g.add(bisagra);
  const alarma = new THREE.Mesh(new THREE.SphereGeometry(.22, 10, 8), brillo('#ff3347', .2)); alarma.position.set(1.9, 2.95, -1.6); g.add(alarma);
  return { g: M.sombra(g), racks, bisagra, hoja, alarma };
};

// taller de XZ Utils: cuarto en corte con letrero, estante de cajas y buzón de cambios
const tallerX = () => {
  const { grupo, caja, letrero, cuarto } = M;
  const g = grupo(0, 0, 0, cuarto(0, 0, 6, 4.4, 2.4, '#efe6d6', '#d8cdb8'));
  const l = letrero('XZ UTILS', { w: 2.8, h: .7, bg: '#3f8f5a', fg: '#f6f3ec', grosor: .1 }); l.position.set(-.6, 2.5, -2.1); g.add(l);
  const est = grupo(-2.55, 0, .4, caja(.5, 2.0, 2.4, '#b59a72'));
  for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) est.add(caja(.36, .32, .5, ['#e9e1cf', '#d7c7a6', '#efe9dc'][(i + j) % 3], .1, .25 + i * .62, -.7 + j * 1.1));
  g.add(est);
  const buzon = grupo(1.9, 0, 1.7, caja(.12, 1.0, .12, '#6c727c'), caja(.6, .45, .45, '#d9483b', 0, 1.0, 0));
  g.add(buzon);
  return M.sombra(g);
};
