// Piezas 3D del capítulo c2-wannacry (YouTube Archivo #02, Nº 2). Corren dentro del mundo con M y THREE a la mano.
// Coordenadas del pasillo isométrico: s = a lo ancho de la pantalla, f = hacia la cámara.
const R2w = Math.SQRT1_2, PW = (s, f, y = 0) => [(s + f) * R2w, y, (f - s) * R2w];
const enW = (o, s, f, y = 0) => { const [x, yy, z] = PW(s, f, y); o.position.set(x, yy, z); return o };
const addW = (...os) => { for (const o of os) M.scene.add(M.sombra(o)); return os[0] };

// hospital: bloque blanco, cruz roja en la azotea, letrero y puerta de urgencias al frente (+z)
const hospitalW = (nombre = 'HOSPITAL', w = 5, h = 2.6, d = 3) => {
  const { grupo, caja, letrero } = M;
  const g = grupo(0, 0, 0, caja(w, h, d, '#f1eee8'), caja(w + .12, .14, d + .12, '#c9c0b0', 0, h, 0));
  for (let r = 0; r < 2; r++) for (let i = 0; i < 4; i++) g.add(caja(.6, .42, .04, '#8fbad8', -w / 2 + .75 + i * (w - 1.5) / 3, .6 + r * .9, d / 2 + .01));
  g.add(caja(1.1, .9, .06, '#5d6670', 0, 0, d / 2 + .02));
  const l = letrero(nombre, { w: w * .8, h: .55, bg: '#c8102e', fg: '#fff', grosor: .08 }); l.position.set(0, h - .72, d / 2 + .05); g.add(l);
  g.add(caja(.3, .9, .3, '#c8102e', 0, h + .14, 0), caja(.9, .3, .3, '#c8102e', 0, h + .44, 0));
  return M.sombra(g);
};

// ambulancia: caja blanca con franja roja y torreta
const ambulanciaW = () => {
  const { grupo, caja, cil, brillo } = M;
  const g = grupo(0, 0, 0, caja(1.5, .8, .75, '#f6f3ec', -.15, .18, 0), caja(.5, .6, .74, '#f6f3ec', .82, .18, 0),
    caja(1.52, .14, .77, '#c8102e', -.15, .55, 0), caja(.04, .3, .5, '#8fbad8', 1.07, .5, 0));
  for (const px of [-.6, .7]) for (const pz of [-.36, .36]) { const r = cil(.17, .1, '#2b2d31', px, .17, pz, 10); r.rotation.x = Math.PI / 2; g.add(r) }
  const tor = new THREE.Mesh(new THREE.BoxGeometry(.3, .12, .2), brillo('#3a7bff', 1.4)); tor.position.set(0, 1.04, 0); g.add(tor);
  g.userData.tor = tor; return M.sombra(g);
};

// computadora de escritorio con dos pantallas: normal (azul) y la del rescate (roja con texto)
const pcW = (c = '#e8e2d6') => {
  const { grupo, caja, persona, brillo, letrero } = M;
  const g = grupo(0, 0, 0, caja(1.4, .7, .7, '#c9b79c'), caja(.74, .52, .06, '#2b2e35', 0, .7, -.18), persona(c, 0, .62));
  const ok = new THREE.Mesh(new THREE.BoxGeometry(.64, .42, .02), brillo('#7fd6ff', .8)); ok.position.set(0, .96, -.14); g.add(ok);
  const err = letrero('ERROR\nNO ABRE', { w: .64, h: .42, bg: '#1a2a8a', fg: '#fff', grosor: .02 }); err.position.set(0, .75, -.135); g.add(err);
  const rojo = letrero('¡TUS ARCHIVOS\nESTÁN CIFRADOS!\n$300 ₿', { w: .64, h: .42, bg: '#b5001b', fg: '#fff', grosor: .02 }); rojo.position.set(0, .75, -.13); g.add(rojo);
  g.userData.est = e => { ok.visible = e === 0; err.visible = e === 1; rojo.visible = e === 2 };
  g.userData.est(0);
  return M.sombra(g);
};

// carpeta de archivos (amarilla) con candado opcional
const carpetaW = () => {
  const { grupo, caja } = M;
  const g = grupo(0, 0, 0, caja(.8, .56, .1, '#e8b84a'), caja(.32, .1, .1, '#e8b84a', -.22, .56, 0), caja(.7, .44, .02, '#f7f4ee', 0, .1, .06));
  g.userData.s = 1; return M.sombra(g);
};
const candadoW = (c = '#c8102e') => {
  const { grupo, caja } = M;
  const g = grupo(0, 0, 0, caja(.4, .32, .14, c));
  const arco = new THREE.Mesh(new THREE.TorusGeometry(.13, .035, 6, 16, Math.PI), M.mat('#9aa0a8')); arco.position.y = .32; g.add(arco);
  g.userData.s = 1; return M.sombra(g);
};

// llave dorada grande
const llaveW = () => {
  const { grupo, caja } = M;
  const aro = new THREE.Mesh(new THREE.TorusGeometry(.32, .09, 8, 20), M.mat('#e2b33c'));
  aro.position.set(-.75, 0, 0);
  const g = grupo(0, 0, 0, aro, caja(1.3, .14, .1, '#e2b33c', .2, -.07, 0), caja(.12, .3, .1, '#e2b33c', .65, -.37, 0), caja(.12, .22, .1, '#e2b33c', .4, -.29, 0));
  g.userData.s = 1; return M.sombra(g);
};

// encapuchado (atacante): figura oscura con capucha
const encapuchadoW = (c = '#2a2d36') => {
  const { grupo, cil, cono, bola } = M;
  const g = grupo(0, 0, 0, cil(.2, .8, c, 0, 0, 0, 8), bola(.17, '#1a1c22', 0, .96, 0, 0), cono(.24, .5, c, 0, .86, 0, 8));
  g.userData.s = 1; return M.sombra(g);
};

// moneda de bitcoin con «₿» al frente
const monedaW = () => {
  const { grupo, letrero } = M;
  const disco = new THREE.Mesh(new THREE.CylinderGeometry(.55, .55, .12, 24), M.mat('#f2a93b')); disco.rotation.x = Math.PI / 2; disco.position.y = .55;
  const l = letrero('₿', { w: .7, h: .7, bg: '#f2a93b', fg: '#fff', grosor: .01 }); l.position.set(0, .2, .065);
  const g = grupo(0, 0, 0, disco, l); g.userData.s = 1; return M.sombra(g);
};

// mesa-mapa oscura con nodos (computadoras) que se infectan en orden de distancia al origen
const mapaW = (s0, f0, N = 96) => {
  const { grupo, caja, brillo } = M;
  const g = enW(grupo(0, 0, 0, caja(15, .7, 9, '#1b2140'), caja(15.3, .1, 9.3, '#2e365e', 0, .7, 0)), s0, f0); g.rotation.y = Math.PI / 4; addW(g);
  const nodos = [];
  for (let i = 0; i < N; i++) {
    const u = -6.6 + M.h(i + 1) * 13.2, v = -3.8 + M.h(i + 101) * 7.6;
    const m = new THREE.Mesh(new THREE.BoxGeometry(.26, .2, .26), brillo('#d8e4ff', .5));
    enW(m, s0 + u, f0 + v, .82); m.castShadow = true; M.scene.add(m);
    nodos.push({ m, d: Math.hypot(u + 4.2, v + 1.4) + M.h(i + 203) * 1.6 });
  }
  const orden = [...nodos].sort((a, b) => a.d - b.d); orden.forEach((n, i) => n.r = i / N);
  return {
    g, nodos,
    set: (t, p, vis) => {
      for (const n of nodos) {
        n.m.visible = vis; const on = n.r < p;
        n.m.material.color.set(on ? '#ff2a3d' : '#d8e4ff'); n.m.material.emissive.set(on ? '#ff2a3d' : '#d8e4ff');
        n.m.material.emissiveIntensity = on ? 1.2 + .6 * Math.sin(t * 9 + n.d * 3) : .45;
        n.m.position.y = .82 + (on ? .12 * Math.max(0, Math.sin(t * 6 + n.d * 2)) : 0);
      }
    },
  };
};

// bóveda de la NSA: edificio gris + puerta redonda
const nsaW = () => {
  const { grupo, caja, letrero } = M;
  const g = grupo(0, 0, 0, caja(4.2, 2.6, 3, '#5c6470'), caja(4.3, .14, 3.1, '#3f454e', 0, 2.6, 0));
  const l = letrero('NSA', { w: 2.2, h: .6, bg: '#1d2230', fg: '#ffcf3a', grosor: .08 }); l.position.set(0, 1.85, 1.55); g.add(l);
  const puerta = new THREE.Mesh(new THREE.CylinderGeometry(.62, .62, .12, 20), M.mat('#9aa0a8')); puerta.rotation.x = Math.PI / 2; puerta.position.set(0, .82, 1.56); g.add(puerta);
  g.userData.puerta = puerta;
  return M.sombra(g);
};
// herramienta EternalBlue: cristal azul brillante con aro
const eternalW = () => {
  const { grupo, brillo } = M;
  const cr = new THREE.Mesh(new THREE.OctahedronGeometry(.45, 0), brillo('#2f8cff', 1.8)); cr.position.y = .5;
  const aro = new THREE.Mesh(new THREE.TorusGeometry(.62, .04, 6, 32), brillo('#9fd0ff', 1.2)); aro.position.y = .5; aro.rotation.x = Math.PI / 2;
  const g = grupo(0, 0, 0, cr, aro); g.userData.s = 1; return M.sombra(g);
};
// muro «WINDOWS» con un hueco al centro
const muroW = () => {
  const { grupo, caja, letrero } = M;
  const g = grupo(0, 0, 0, caja(1.5, 2.4, .3, '#3a6fd6', -1.25, 0, 0), caja(1.5, 2.4, .3, '#3a6fd6', 1.25, 0, 0), caja(1, 1.1, .3, '#3a6fd6', 0, 1.3, 0), caja(1, .25, .3, '#3a6fd6', 0, 0, 0));
  const l = letrero('WINDOWS', { w: 3.6, h: .5, bg: '#22252b', fg: '#fff', grosor: .08 }); l.position.set(0, 2.45, 0); g.add(l);
  return M.sombra(g);
};
// caja del parche (moño dorado) y calendario «MARZO»
const parcheW = () => {
  const { grupo, caja, letrero } = M;
  const g = grupo(0, 0, 0, caja(1.2, .9, 1.2, '#3fa463'), caja(1.24, .9, .16, '#ffcf3a'), caja(.16, .9, 1.24, '#ffcf3a'), caja(.5, .18, .5, '#ffcf3a', 0, .9, 0));
  const l = letrero('PARCHE', { w: 1.1, h: .34, bg: '#f6f3ec', fg: '#1f6b3d', grosor: .04 }); l.position.set(0, .34, .63); g.add(l);
  g.userData.s = 1; return M.sombra(g);
};
const calendarioW = (mes = 'MARZO') => {
  const { grupo, caja, letrero } = M;
  const l = letrero(`${mes}\n2017`, { w: 1.2, h: 1.3, bg: '#f7f4ee', fg: '#22252b', grosor: .06, marco: '#c8102e' });
  const g = grupo(0, 0, 0, caja(.08, .6, .08, '#8e939b', 0, 0, 0), l); l.position.y = .6; g.userData.s = 1; return M.sombra(g);
};
// computadora vieja (CRT beige) para «versiones que ya no recibían actualizaciones»
const crtW = () => {
  const { grupo, caja, brillo } = M;
  const g = grupo(0, 0, 0, caja(.9, .14, .7, '#d9cfb8'), caja(.8, .7, .7, '#e3d9c1', 0, .14, -.05));
  const p = new THREE.Mesh(new THREE.BoxGeometry(.6, .46, .02), brillo('#2a6b4a', .7)); p.position.set(0, .5, .31); g.add(p);
  g.userData.s = 1; return M.sombra(g);
};
// palanca del interruptor de apagado: base + brazo que gira (set(p): 0 = ARRIBA/encendido, 1 = ABAJO/apagado)
const palancaW = () => {
  const { grupo, caja, cil, bola, letrero, brillo } = M;
  const g = grupo(0, 0, 0, caja(2.2, 1.2, 1.4, '#4a5059'), caja(2.3, .12, 1.5, '#2f343b', 0, 1.2, 0));
  const l = letrero('DOMINIO', { w: 1.9, h: .4, bg: '#22252b', fg: '#ffcf3a', grosor: .06 }); l.position.set(0, .55, .72); g.add(l);
  const brazo = grupo(0, 1.32, 0, cil(.07, 1.4, '#c9ccd1', 0, 0, 0, 8), bola(.2, '#c8102e', 0, 1.45, 0, 1)); g.add(brazo);
  const foco = new THREE.Mesh(new THREE.SphereGeometry(.18, 12, 8), brillo('#ff2a3d', 1.6)); foco.position.set(.8, 1.4, .4); g.add(foco);
  g.userData.set = (p, t) => { brazo.rotation.z = .65 - p * 1.3; const on = p > .5; foco.material.color.set(on ? '#3fd16b' : '#ff2a3d'); foco.material.emissive.set(on ? '#3fd16b' : '#ff2a3d');
    foco.material.emissiveIntensity = on ? 1.6 : 1.2 + Math.sin(t * 12) * .6 };
  return M.sombra(g);
};
// bandera en un asta (letrero)
const banderaW = (txt, bg, fg = '#fff') => {
  const { grupo, caja, letrero } = M;
  const l = letrero(txt, { w: 1.9, h: .6, bg, fg, grosor: .05 }); l.position.set(1.0, 1.2, 0);
  const g = grupo(0, 0, 0, caja(.07, 1.85, .07, '#8e939b'), l); g.userData.s = 1; return M.sombra(g);
};
