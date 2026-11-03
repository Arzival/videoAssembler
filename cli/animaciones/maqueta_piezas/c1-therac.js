// Piezas 3D del capítulo Nº1 · Therac-25 (sobrio: máquinas, sala, consola, refri, placas; nada de cuerpos).
// Todas se arman en coordenadas locales con x = derecha de pantalla y z = hacia la cámara; gíralas con rotation.y = π/4.
const thMaquina = (conSeguros = false, color = '#e8e4dc') => {
  const g = grupo(0, 0, 0,
    caja(1.0, 3.3, 1.2, color, -1.35, 0, 0),                      // columna
    caja(2.5, .85, 1.05, '#dcd7cc', -.45, 2.55, 0),                // brazo
    cil(.5, .55, '#c9cdd3', .55, 2.0, 0, 14),                      // cabezal
    cil(.32, .12, '#9aa0a8', .55, 1.9, 0, 14),                     // colimador
    caja(2.8, .42, .95, '#b9c3cc', .75, .5, 0),                    // camilla
    caja(.14, .5, .14, '#8e939b', 1.8, 0, 0), caja(.14, .5, .14, '#8e939b', -.3, 0, 0));
  // paciente: figura acostada bajo una manta (sin rasgos)
  const pac = grupo(.75, .92, 0, caja(1.6, .22, .62, '#9fb7c9', .1, 0, 0), bola(.17, '#e8e2d6', -.88, .12, 0, 0));
  g.add(pac);
  const lampara = new THREE.Mesh(new THREE.SphereGeometry(.16, 10, 8), brillo('#69d17c', 1.4)); lampara.position.set(-1.35, 3.45, 0); g.add(lampara);
  const seguros = [];
  if (conSeguros) for (const [x, y] of [[.05, 2.15], [1.05, 2.15], [-1.35, 3.0]]) {
    const s = grupo(x, y, .55, caja(.36, .36, .14, '#f2c14e'), caja(.36, .07, .15, '#22252b', 0, .14, 0));
    g.add(s); seguros.push(s);
  }
  return { g: sombra(g), lampara, pac, seguros };
};
// consola del operador: escritorio + terminal (pantalla verde) + figurita
const thConsola = () => {
  const pant = new THREE.Mesh(new THREE.BoxGeometry(.62, .42, .02), brillo('#7dffa1', .9)); pant.position.set(0, 1.13, .2);
  const g = grupo(0, 0, 0, caja(1.8, .75, .9, '#c9b79c'), caja(.8, .62, .7, '#e8e2d6', 0, .75, -.05), caja(.9, .06, .35, '#d6d1c6', 0, .75, .35),
    persona('#e8e2d6', 0, .95), pant);
  return { g: sombra(g), pant };
};
// placa conmemorativa de un accidente (sobria): estela + año + punto que se apaga
const thPlaca = (txt) => {
  const l = letrero(txt, { w: .9, h: .42, bg: '#efebe3', fg: '#3a3d48', grosor: .06 }); l.position.set(0, .9, .09);
  const banda = caja(.92, .1, .2, '#22252b', 0, 1.42, 0); banda.visible = false;
  const g = grupo(0, 0, 0, caja(1.0, 1.5, .16, '#d8d2c6'), caja(1.2, .14, .5, '#c9c0b0'), l, banda);
  return { g: sombra(g), banda };
};
// refri con puerta que abre (pivote a la izquierda) y lugar para cartones de leche
const thRefri = () => {
  const cuerpo = caja(1.1, 2.1, .9, '#dfe7ec');
  const puerta = grupo(-.55, 0, .45, caja(1.1, 2.0, .08, '#cfdbe3', .55, .05, .04), caja(.06, .5, .06, '#3a3d48', 1.0, 1.1, .12));
  const g = grupo(0, 0, 0, cuerpo, caja(1.0, .04, .8, '#d8d2c6', 0, 1.0, 0), puerta);
  return { g: sombra(g), puerta };
};
const thLeche = () => sombra(grupo(0, 0, 0, caja(.22, .38, .22, '#f7f4ee'), cono(.16, .14, '#3c6fb8', 0, .38, 0, 4)));
// corredor de una tarea del programa (figura con banda de color)
const thTarea = (c) => sombra(grupo(0, 0, 0, cil(.2, .8, '#e8e2d6', 0, 0, 0, 8), caja(.42, .16, .42, c, 0, .45, 0), bola(.18, '#e8e2d6', 0, .98, 0, 0)));
