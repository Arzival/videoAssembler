// Archivo #02 (YouTube) · sala de archivo del intro y del cierre: cinco pedestales en la diagonal que se ve horizontal,
// una pieza por hackeo. Nº1 la red de 1988 (terminales + cables, el gusano viaja por ellos), Nº2 hospital + ambulancia,
// Nº3 el sobre con corazón, Nº4 el perfil de MySpace, Nº5 el servidor con candado SSH. Pieza local (lx, lz) del pedestal i
// = punto del mundo P(S[i] + lx, lz) porque cada pieza va girada π/4 (x local = derecha en pantalla, z local = hacia la cámara).
const SALA2 = (M) => {
  const { caja, cil, cono, bola, grupo, letrero, rack, led, cable, avanza, brota, k, eo, eio, h, mat, brillo, sombra, camion } = M;
  const add = o => { M.scene.add(sombra(o)); return o };
  const R2 = Math.SQRT1_2, P = (s, f, y = 0) => [(s + f) * R2, y, (f - s) * R2];
  const en = (o, s, f, y = 0) => { const [x, yy, z] = P(s, f, y); o.position.set(x, yy, z); return o };
  add(caja(90, .4, 90, '#ddd6c8', 0, -.4, 0));
  const S = [-8.5, -4.25, 0, 4.25, 8.5];
  const ped = S.map(s => { const g = grupo(0, 0, 0, caja(3, .7, 3, '#ece7dd'), caja(3.2, .12, 3.2, '#c9c0b0', 0, .7, 0)); en(g, s, 0); return add(g) });
  const nombres = ['Nº1\nMORRIS', 'Nº2\nWANNACRY', 'Nº3\nI LOVE YOU', 'Nº4\nSAMY', 'Nº5\nXZ UTILS'];
  const placas = nombres.map((n, i) => { const g = grupo(0, 0, 0, letrero(n, { w: 2.4, h: .95, bg: '#22252b', fg: '#f6f3ec', grosor: .08 })); en(g, S[i], 2.1); g.rotation.y = Math.PI / 4; return add(g) });
  const pieza = i => { const g = grupo(0, 0, 0); en(g, S[i], 0, .82); g.rotation.y = Math.PI / 4; M.scene.add(g); return g };

  // ---- Nº1 la red de 1988: 6 terminales, el gusano sale de MIT (3) y se copia de una a otra
  const g1 = pieza(0);
  const NOD = [[-1.1, -.75], [0, -1.0], [1.1, -.75], [-1.1, .6], [0, .85], [1.1, .6]];
  const term = NOD.map(([x, z]) => {
    const pant = caja(.32, .22, .02, brillo('#7dffa0', 1.1), 0, .08, .19);
    const g = grupo(x, 0, z, caja(.44, .36, .36, '#e6dfcf'), pant, caja(.5, .05, .22, '#cfc7b6', 0, 0, .34));
    g1.add(sombra(g)); return { g, pant, x, z };
  });
  const arco = (a, b) => { const [x0, z0] = NOD[a], [x1, z1] = NOD[b]; return [[x0, .04, z0], [(x0 + x1) / 2, .22, (z0 + z1) / 2], [x1, .04, z1]] };
  const TODAS = [[3, 0], [0, 1], [1, 2], [2, 5], [5, 4], [4, 3], [1, 4]];
  const base = TODAS.map(([a, b]) => { const c = cable(arco(a, b), .035, '#2f3237'); g1.add(c); return c });
  const DIST = [1, 2, 3, 0, 1, 2];                       // saltos desde MIT
  const VIAJE = [[3, 0], [3, 4], [0, 1], [4, 5], [1, 2]];
  const rojos = VIAJE.map(([a, b]) => { const c = cable(arco(a, b), .05, '#d9483b'); c.material.emissive.set('#d9483b'); c.material.emissiveIntensity = .8; g1.add(c); c.visible = false; return c });
  const gus = VIAJE.map(() => { const b = caja(.12, .12, .12, brillo('#ff3347', 1.6)); g1.add(b); b.visible = false; return b });
  const red = (t, t0, tp, paso = 1.0) => {
    const inf = n => t0 + DIST[n] * paso;
    const roto = t >= tp, sep = eo(k(t, tp, .6)) * .32;
    term.forEach((m, n) => {
      const ya = t >= inf(n);
      led(m.pant, ya ? '#ff3347' : '#7dffa0', ya ? 1.2 + .6 * Math.sin(t * 9 + n) : 1.1);
      const L = Math.hypot(m.x, m.z) || 1; m.g.position.set(m.x + m.x / L * sep, 0, m.z + m.z / L * sep);
    });
    base.forEach(c => c.visible = !roto);
    VIAJE.forEach(([a, b], e) => {
      const p = k(t, inf(a), paso);
      rojos[e].visible = !roto && p > 0; if (rojos[e].visible) avanza(rojos[e], p);
      gus[e].visible = !roto && p > 0 && p < 1;
      if (gus[e].visible) gus[e].position.copy(rojos[e].userData.curva.getPointAt(p)).add(new M.THREE.Vector3(0, .02, 0));
    });
  };

  // ---- Nº2 hospital + ambulancia (llega, no la dejan entrar y se da la vuelta)
  const g2 = pieza(1);
  const rx = brillo('#d9483b', 1.2);
  g2.add(sombra(grupo(-.5, 0, -.55, caja(1.5, 1.2, .9, '#f4f1ea'), caja(1.6, .1, 1.0, '#c9c0b0', 0, 1.2, 0), caja(.36, .1, .03, rx, 0, .72, .46), caja(.1, .36, .03, rx, 0, .59, .46),
    caja(.5, .5, .03, '#8fb3c9', 0, 0, .46))));
  const amb = camion('#d9483b'); amb.scale.setScalar(.5); g2.add(sombra(amb));
  const sirena = caja(.18, .08, .18, brillo('#ff3347', .3), .8, .73, 0); amb.add(sirena);
  const ambulancia = (t, tIn, tVuelta) => {
    amb.visible = t >= tIn;
    const ida = eio(k(t, tIn, 1.2)), vuelta = eio(k(t, tVuelta, .7)), sale = eio(k(t, tVuelta + .6, 1.4));
    amb.position.set(1.3 - ida * .95 + sale * 1.0, 0, .55);
    amb.rotation.y = Math.PI * (1 - vuelta);
    sirena.material.emissiveIntensity = t >= tIn ? (Math.sin(t * 16) > 0 ? 2.2 : .2) : .2;
  };

  // ---- Nº3 la carta de amor: sobre parado con su sello de corazón
  const g3 = pieza(2);
  const sobre = grupo(0, 0, 0, caja(1.9, 1.25, .06, '#f4ecdc'));
  for (const sx of [-1, 1]) { const l = caja(1.15, .035, .02, '#b9ad97', sx * -.475, .925, .035); l.rotation.z = sx * -.6; sobre.add(l) }
  const rojo = brillo('#e0263a', .9);
  const corazon = grupo(0, .66, .06, bola(.16, rojo, -.12, 0, 0), bola(.16, rojo, .12, 0, 0));
  const punta = cono(.235, .34, rojo, 0, -.02, 0, 12); punta.rotation.z = Math.PI; corazon.add(punta);
  sobre.add(corazon); sobre.rotation.x = -.12; sobre.position.y = .05; g3.add(sombra(sobre));
  g3.add(sombra(caja(2.0, .1, .5, '#c9c0b0', 0, 0, -.1)));

  // ---- Nº4 el perfil de MySpace en un monitor
  const g4 = pieza(3);
  const pant4 = letrero('MySpace\nbut most of all,\nsamy is my hero', { w: 1.8, h: 1.15, bg: '#eef3fb', fg: '#1d4fa8', grosor: .02 });
  pant4.position.set(0, .48, .07);
  g4.add(sombra(grupo(0, 0, 0, caja(.25, .38, .25, '#2b2e35'), caja(.8, .05, .5, '#2b2e35'), caja(2.0, 1.35, .12, '#2b2e35', 0, .38, 0), pant4)));
  const fan = [-1.1, 1.1].map(x => { const p = M.persona('#bcd3e6', x, .7); g4.add(sombra(p)); return p });

  // ---- Nº5 el servidor con candado SSH
  const g5 = pieza(4);
  const r5 = rack(-.35, -.2, 2.0, .9); g5.add(r5.g); r5.leds.forEach(l => led(l, '#69d17c', .9));
  const candado = grupo(.6, 0, .55, caja(.62, .5, .24, '#d9a441', 0, .3, 0),
    letrero('SSH', { w: .42, h: .2, bg: '#22252b', fg: '#ffcf3a', grosor: .02 }));
  candado.children[1].position.set(0, .45, .13);
  const arco5 = new M.THREE.Mesh(new M.THREE.TorusGeometry(.2, .055, 8, 16, Math.PI), mat('#a9adb3')); arco5.position.y = .8; candado.add(arco5);
  g5.add(sombra(candado));

  // ---- anillos de «el detalle chico» (uno por pedestal) e hilo rojo que une las cinco piezas
  const anillos = S.map(s => { const r = new M.THREE.Mesh(new M.THREE.TorusGeometry(1.75, .07, 6, 40), brillo('#ff3347', 1.4)); r.rotation.x = Math.PI / 2; en(r, s, 0, .86); r.visible = false; M.scene.add(r); return r });
  const hilo = cable(S.map((s, i) => P(s, 0, 3.7 + (i % 2) * .5)), .06, '#d9483b'); hilo.material.emissive.set('#d9483b'); hilo.material.emissiveIntensity = .6; add(hilo); hilo.visible = false;

  const piezas = [g1, g2, g3, g4, g5];
  return { S, P, en, ped, placas, piezas, red, ambulancia, anillos, hilo, fan, rack5: r5, k, eo, eio, brota };
};
