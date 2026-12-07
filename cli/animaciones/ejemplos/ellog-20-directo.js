// Mundo de El Log N.º 18 (carpeta el log/20) en «Directo»: los gráficos AR de cada sección. Es el cuerpo de una función
// async (K, THREE, T) que incrusta directo.js. Coordenadas locales al set (x derecha, y arriba, z hacia la cámara); T = tiempos.
const { cl, k, eo, ei, eio, eb, rebote, mix, h, hdr, mat, luz, vidrio, OSC, OSC2, malla, caja, cil, aro, grupo, en, texto, sombra, haz, ZX } = K;
const GOC = '#00add8', RUC = '#e8591c', LAC = '#ff2d20', PHC = '#7d84d6', VER = '#27e08a', ROJ = '#ff3b30', AMB = '#ffb21e', HUE = '#f4f1ea';
const PI = Math.PI;
const BC = { font: 'Barlow Condensed', peso: 800 };

// ---------- utilería fija de los sets ----------
{ // set D: mesa táctil
  const m = grupo(); m.position.set(ZX.D, 0, 0);
  const pie = cil(.55, .8, OSC, 40, .95); pie.position.y = .4; const tab = cil(1.75, .14, mat('#0d1326', { r: .22, m: .85 }), 64); tab.position.y = .87;
  const top = cil(1.62, .02, mat('#0a1430', { r: .08, m: .6, em: '#1c3d9a', ei: .5 }), 64); top.position.y = .95;
  const r1 = aro(1.7, .028, luz('#8fb4ff', 2.2)); r1.position.y = .95; const r2 = aro(1.0, .012, luz('#8fb4ff', 1.4)); r2.position.y = .965;
  m.add(pie, tab, top, r1, r2, sombra(2.3)); m.traverse(o => { if (o.isMesh && !o.userData.ns) { o.castShadow = true; o.receiveShadow = true } }); K.scene.add(m);
}
{ // set I: tarima baja
  const m = grupo(); m.position.set(ZX.I, 0, 0);
  const t = cil(2.7, .16, mat('#0c1224', { r: .25, m: .8 }), 72); t.position.y = .08; const r = aro(2.72, .03, luz('#8fb4ff', 2)); r.position.y = .16;
  m.add(t, r); t.receiveShadow = true; K.scene.add(m);
}
const YD = .96, YI = .16;      // altura de la mesa (set D) y de la tarima (set I)

// ---------- logos recreados (formas propias, sin arte de mascotas) ----------
const logoLaravel = (s = 1) => {
  const g = grupo(caja(1.5, 1.5, .34, mat(LAC, { r: .28, em: LAC, ei: .35 }), .2));
  const hx = new THREE.Mesh(new THREE.TorusGeometry(.5, .05, 8, 6), luz('#fff', 1.25)); hx.rotation.z = PI / 6; hx.position.z = .19; g.add(hx);
  for (const a of [PI, PI / 3, -PI / 3]) { const b = caja(.075, .5, .04, luz('#fff', 1.25), 0); b.geometry.translate(0, .25, 0); b.rotation.z = a; b.position.z = .19; g.add(b) }
  g.scale.setScalar(s); return g;
};
const logoGo = (s = 1) => {
  const g = grupo(caja(1.9, 1.1, .32, mat(GOC, { r: .28, em: GOC, ei: .4 }), .24)); g.add(en(texto('GO', { it: 1, alto: .74, px: 260 }), .08, 0, .18));
  for (let i = 0; i < 3; i++) g.add(en(caja(.5 - i * .1, .085, .08, luz(GOC, 1.7), .03), -1.32 + i * .05, .28 - i * .28, 0));
  g.scale.setScalar(s); return g;
};
const logoRust = (s = 1) => {
  const g = grupo(), r = grupo(), m = mat(RUC, { r: .32, m: .55, em: RUC, ei: .22 });
  const c = cil(.74, .3, m, 48); c.rotation.x = PI / 2; r.add(c);
  for (let i = 0; i < 12; i++) { const d = caja(.2, .3, .3, m, .04); const a = i / 12 * PI * 2; d.position.set(Math.cos(a) * .82, Math.sin(a) * .82, 0); d.rotation.z = a + PI / 2; r.add(d) }
  const o = cil(.5, .32, mat('#141a2c', { r: .3, m: .8 }), 40); o.rotation.x = PI / 2; g.add(r, o, en(texto('R', { alto: .62, px: 260 }), 0, .01, .18));
  g.userData.g = r; g.scale.setScalar(s); return g;
};
const logoPhp = (s = 1) => {
  const c = cil(.62, .3, mat(PHC, { r: .28, em: PHC, ei: .32 }), 56); c.rotation.x = PI / 2; c.scale.x = 1.7;
  const g = grupo(c, en(texto('php', { it: 1, ...BC, alto: .66, px: 260 }), 0, .02, .17)); g.scale.setScalar(s); return g;
};
// ---------- piezas AR ----------
const anillo = (r, c, i = 2.4) => { const a = aro(r, .028, luz(c, i)); a.position.y = .02; a.userData.ns = 1; return a };
const pedestal = (r, hh, c, rot = null) => { const g = grupo(); const p = cil(r, hh, mat('#0d1326', { r: .25, m: .85 }), 48); p.position.y = hh / 2; const a = aro(r * .98, .03, luz(c, 2.4)); a.position.y = hh; g.add(p, a, sombra(r * 1.5));
  if (rot) g.add(en(texto(rot, { ...BC, alto: .24, color: '#fff', bg: 'rgba(6,10,24,.92)' }), 0, hh * .5, r + .02)); return g };
const columna = (n, c, w = .82) => { const g = grupo(), seg = []; g.add(en(cil(.62, .1, OSC, 40), 0, .05, 0), sombra(.95));
  for (let i = 0; i < n; i++) { const s = caja(w, .112, w, mat(c, { r: .25, em: c, ei: .95 }), .03); s.position.y = .17 + i * .138; s.visible = false; g.add(s); seg.push(s) } g.userData.seg = seg; return g };
const enciende = (g, n, t, t0) => g.userData.seg.forEach((s, i) => { s.visible = i < n; if (i < n) s.scale.setScalar(i === Math.floor(n) - 1 ? 1 + .25 * (1 - eo(k(t, t0, .2))) : 1) });
const tanque = (c, r = .44, hh = 1.5) => { const g = grupo(); const v = cil(r, hh, vidrio(), 48); v.position.y = hh / 2; v.userData.ns = 1; v.renderOrder = 3;
  const tb = cil(r + .05, .07, mat('#0d1326', { r: .2, m: .9 }), 48), tt = tb.clone(); tb.position.y = .035; tt.position.y = hh;
  const liq = new THREE.Mesh(new THREE.CylinderGeometry(r - .035, r - .035, 1, 40), mat(c, { r: .2, em: c, ei: .9 })); liq.geometry.translate(0, .5, 0); liq.position.y = .07; liq.scale.y = .001;
  const marca = aro(r + .02, .012, luz('#fff', 1.4)); marca.position.y = .07 + (hh - .1) * .5;
  g.add(liq, v, tb, tt, marca); g.userData.liq = liq; g.userData.hh = hh - .1; return g };
const nivel = (g, p) => { g.userData.liq.scale.y = Math.max(.001, p * g.userData.hh); g.userData.liq.visible = p > .002 };
const rack = (c, w = 1.05, hh = .72) => { const g = grupo(); const b = caja(w, hh, .9, mat('#0c1224', { r: .3, m: .8 }), .06); b.position.y = hh / 2; g.add(b, sombra(1));
  const L = []; for (let i = 0; i < 2; i++) for (let j = 0; j < 5; j++) { const l = caja(.1, .05, .02, luz(c, 2.2), 0); l.position.set(-.3 + j * .15, .12 + i * .13, .46); g.add(l); L.push(l) } g.userData.L = L; return g };
const puerta = (rot, c, w = 1.5, hh = 1.9) => { const g = grupo(); for (const s of [-1, 1]) { g.add(en(caja(.16, hh, .16, OSC, .04), s * w / 2, hh / 2, 0)); g.add(en(caja(.045, hh - .1, .03, luz(c, 2.4), 0), s * (w / 2 - .09), hh / 2, .08)) }
  g.add(en(caja(w + .16, .42, .2, mat('#0d1326', { r: .25, m: .85 }), .05), 0, hh + .2, 0), en(texto(rot, { ...BC, alto: .27, color: '#fff' }), 0, hh + .2, .11), sombra(w * .7, .4)); return g };
const bicho = (s = 1) => { const g = grupo(); const c = new THREE.Mesh(new THREE.IcosahedronGeometry(.2, 0), mat(ROJ, { r: .3, em: ROJ, ei: .7 })); g.add(c);
  for (let i = 0; i < 6; i++) { const p = caja(.035, .2, .035, mat('#2a0b0b', { r: .5 }), 0); const a = i / 6 * PI * 2; p.position.set(Math.cos(a) * .22, -.08, Math.sin(a) * .22); p.rotation.z = Math.cos(a) * .7; p.rotation.x = -Math.sin(a) * .7; g.add(p) }
  g.scale.setScalar(s); return g };
const marca3 = (ok, s = 1) => { const c = ok ? VER : ROJ, g = grupo(); const a = new THREE.Mesh(new THREE.TorusGeometry(.3, .045, 10, 48), luz(c, 2.2)); g.add(a);
  if (ok) { const b1 = caja(.06, .2, .05, luz(c, 2.2), 0), b2 = caja(.06, .36, .05, luz(c, 2.2), 0); b1.position.set(-.1, -.06, 0); b1.rotation.z = PI / 4; b2.position.set(.06, .01, 0); b2.rotation.z = -PI / 5; g.add(b1, b2) }
  else for (const r of [PI / 4, -PI / 4]) { const b = caja(.06, .4, .05, luz(c, 2.2), 0); b.rotation.z = r; g.add(b) }
  g.scale.setScalar(s); return g };
const calendario = (mes, dia, c) => { const g = grupo(caja(1.3, 1.5, .16, mat(HUE, { r: .5, em: '#f4f1ea', ei: .25 }), .08)); const cab = caja(1.3, .42, .18, mat(c, { r: .3, em: c, ei: .5 }), .08); cab.position.y = .54; g.add(cab);
  g.add(en(texto(mes, { ...BC, alto: .26 }), 0, .54, .1), en(texto(dia, { alto: .8, color: '#060a18', i: 1 }), 0, -.2, .09)); return g };
const paquete = (c) => { const g = grupo(caja(.3, .3, .3, mat(c, { r: .4, em: c, ei: .25 }), .04)); g.add(en(caja(.31, .05, .31, luz('#fff', 1.1), 0), 0, 0, 0)); return g };

const barra = (w, c) => { const g = grupo(caja(w, .26, .12, mat('#1a2548', { r: .3, m: .6 }), .06)); for (const y of [-.15, .15]) g.add(en(caja(w, .018, .13, luz('#9fb8ff', 1.6), 0), 0, y, 0));
  const rel = caja(w - .1, .16, .15, luz(c, 2.3), .03); rel.geometry.translate((w - .1) / 2, 0, 0); rel.position.x = -(w - .1) / 2; g.add(rel); g.userData.rel = rel; return g };
const galon = (c, s = 1) => { const f = grupo(); for (const q of [1, -1]) { const b = caja(.07, .3, .06, luz(c, 2.2), 0); b.rotation.z = q * .7; b.position.y = q * .095; f.add(b) } f.scale.setScalar(s); return f };

// ============ e00 · Laravel ahora existe en Go y en Rust · 13× y 18× más tráfico que PHP ============
K.sec('e00-gancho', (g, K) => { const { E, ancla } = K; const XC = [-1.4, 0, 1.4], C3 = [PHC, GOC, RUC], PASO = .104, Y0 = .86;
  const a0 = anillo(1.2, LAC); g.add(a0); E(a0, .15, { d: .5, out: 2.95 });
  const la = logoLaravel(1.0); en(la, 0, 1.45, 0); g.add(la); E(la, .15, { fx: 'cae', h: 5, d: .55, out: 2.95 });
  const lt = en(texto('Laravel', { ...BC, alto: .46 }), 0, .34, .5); g.add(lt); E(lt, .3, { d: .3, out: 2.95 });
  const go = logoGo(.72); g.add(go); E(go, T.go, { d: .4 });
  const ru = logoRust(.8); g.add(ru); E(ru, T.rust, { d: .4 });
  const ph = logoPhp(.5); en(ph, XC[0], .4, .52); g.add(ph); E(ph, 3.3, { d: .4 });
  for (const [x, c, t0] of [[-1.35, GOC, T.go], [1.35, RUC, T.rust]]) { const b = caja(.9, .035, .035, luz(c, 2.4), 0); en(b, x * .55, 1.45, 0); g.add(b); E(b, t0, { d: .25, out: 2.95 }) }
  const cols = [1, 13, 18].map((n, i) => { const co = grupo(), seg = []; const pl = caja(.98, .76, .98, mat('#0d1326', { r: .25, m: .85 }), .07); pl.position.y = .38; co.add(pl, sombra(1.05), en(aro(.6, .02, luz(C3[i], 2.3)), 0, .775, 0));
    for (let j = 0; j < n; j++) { const s = caja(.78, .082, .78, mat(C3[i], { r: .25, em: C3[i], ei: .95 }), .03); s.position.y = Y0 + j * PASO; s.visible = false; co.add(s); seg.push(s) } co.userData.seg = seg;
    en(co, XC[i], 0, 0); g.add(co); E(co, 3.05 + i * .1, { fx: 'sale', h: .9, d: .4 }); return co });
  return t => {
    const m = eio(k(t, 2.95, .55));
    go.position.set(mix(-1.35, XC[1], m), mix(1.45, .4, m), mix(.45, .52, m)); ru.position.set(mix(1.35, XC[2], m), mix(1.45, .4, m), mix(.45, .52, m));
    go.scale.multiplyScalar(mix(1, .58, m)); ru.scale.multiplyScalar(mix(1, .56, m)); ru.userData.g.rotation.z = -t * 1.2; la.rotation.y = .25 * Math.sin(t * 1.4);
    const ng = Math.round(13 * eo(k(t, T.n13, .55))), nr = Math.round(18 * eo(k(t, T.n18, .7))), np = t >= T.phpx ? 1 : 0;
    enciende(cols[0], np, t, T.phpx); enciende(cols[1], ng, t, T.n13); enciende(cols[2], nr, t, T.n18);
    ancla('c_php', XC[0], Y0 + .04 + np * PASO, 0); ancla('c_go', XC[1], Y0 + ng * PASO, 0); ancla('c_rust', XC[2], Y0 + nr * PASO, 0);
  };
});

// ============ e01 · tu código en PHP no cambia · hoy mismo, cualquiera de los dos, en un proyecto pequeño ============
K.sec('e01-codigo', (g, K) => { const { E } = K;
  const la = logoLaravel(.5); en(la, -1.15, YD + .55, .2); g.add(la); E(la, T.laravel1, { d: .35, out: 11.85 });
  const hoja = grupo(caja(1.05, 1.36, .06, mat(HUE, { r: .5, em: HUE, ei: .22 }), .05)); for (let i = 0; i < 5; i++) hoja.add(en(caja(.7 - (i % 2) * .22, .06, .02, mat('#27314f', { r: .6 }), 0), -.1 - (i % 2) * .11, .36 - i * .17, .04));
  const pp = logoPhp(.3); en(pp, .22, -.48, .06); hoja.add(pp); en(hoja, .25, YD + .85, .1); hoja.rotation.y = -.25; g.add(hoja); E(hoja, T.codigo, { d: .4 });
  const ok = marca3(true, 1.25); en(ok, 1.2, YD + 1.25, .5); g.add(ok); E(ok, T.nocambia, { d: .35, out: 11.85 });
  const cand = caja(.34, .28, .1, mat(VER, { r: .3, em: VER, ei: .6 }), .05); en(cand, 1.2, YD + .6, .5); g.add(cand); E(cand, T.nocambia + .15, { d: .3, out: 11.85 });
  const go = logoGo(.52); en(go, -.7, YD + 1.25, .5); g.add(go); E(go, T.cualquiera, { fx: 'cae', h: 3, d: .5 });
  const ru = logoRust(.56); en(ru, .75, YD + 1.25, .5); g.add(ru); E(ru, T.cualquiera + .3, { fx: 'cae', h: 3, d: .5 });
  const cubo = grupo(caja(.9, .6, .6, mat('#12204a', { r: .2, m: .5, em: '#2f6bff', ei: .5 }), .06)); cubo.add(en(texto('PEQUEÑO', { ...BC, alto: .22 }), 0, 0, .31)); en(cubo, 0, YD + .32, .8); g.add(cubo); E(cubo, T.proyecto, { fx: 'pop', d: .4 });
  const ar = aro(.62, .02, luz('#8fb4ff', 2.2)); en(ar, 0, YD + .02, .75); g.add(ar); E(ar, T.proyecto, { d: .4 });
  return t => { const m = eio(k(t, 11.85, .5)); hoja.position.x = mix(.25, -1.45, m); hoja.position.y = YD + mix(.85, .5, m) + .03 * Math.sin(t * 2); hoja.scale.multiplyScalar(mix(1, .5, m)); hoja.rotation.y = mix(-.25, .35, m);
    ru.userData.g.rotation.z = -t * 1.2; cubo.rotation.y = .5 * Math.sin(t * .9); ok.rotation.y = .3 * Math.sin(t * 2.2) };
});

// ============ e02 · Laravel Rust en beta el 1 de diciembre, un día después Laravel Go · gratis y de código abierto ============
K.sec('e02-beta', (g, K) => { const { E, ancla } = K;
  const ru = logoRust(.62); en(ru, -1.25, YI + 2.0, 0); g.add(ru); E(ru, T.lrust, { fx: 'cae', h: 4, d: .5 });
  const c1 = calendario('DIC', '1', RUC); en(c1, -1.25, YI + .85, .1); c1.rotation.y = .18; g.add(c1); E(c1, T.uno, { d: .4 });
  const go = logoGo(.56); en(go, 1.25, YI + 2.0, 0); g.add(go); E(go, T.lgo, { fx: 'cae', h: 4, d: .5 });
  const c2 = calendario('DIC', '2', GOC); en(c2, 1.25, YI + .85, .1); c2.rotation.y = -.18; g.add(c2); E(c2, T.dos, { d: .4 });
  const fl = []; for (let i = 0; i < 3; i++) { const f = grupo(); for (const s of [1, -1]) { const b = caja(.07, .3, .06, luz('#fff', 2), 0); b.rotation.z = s * .7; b.position.y = s * .095; f.add(b) } en(f, -.3 + i * .3, YI + .95, .3); g.add(f); E(f, T.undia + i * .14, { d: .2 }); fl.push(f) }
  const mon = grupo(); const d = cil(.42, .1, mat(VER, { r: .22, m: .6, em: VER, ei: .5 }), 48); d.rotation.x = PI / 2; mon.add(d, en(texto('$0', { alto: .44, color: '#060a18', i: 1 }), 0, 0, .06)); en(mon, -.55, YI + .5, 1.3); g.add(mon); E(mon, T.gratis, { fx: 'cae', h: 3, d: .55 });
  const ab = grupo(caja(1.0, .62, .12, mat('#12204a', { r: .22, m: .5, em: '#2f6bff', ei: .55 }), .08)); ab.add(en(texto('</>', { font: 'JetBrains Mono', peso: 700, alto: .36 }), 0, 0, .07)); en(ab, .6, YI + .48, 1.3); g.add(ab); E(ab, T.abierto, { fx: 'cae', h: 3, d: .55 });
  return t => { ru.userData.g.rotation.z = -t * 1.2; mon.rotation.y = .6 * Math.sin(t * 1.7); ab.rotation.y = .3 * Math.sin(t * 1.3 + 1); c1.position.y = YI + .85 + .03 * Math.sin(t * 1.5); c2.position.y = YI + .85 + .03 * Math.sin(t * 1.5 + 2);
    ancla('cal1', -1.25, YI + 2.65, 0); ancla('cal2', 1.25, YI + 2.65, 0) };
});

// ============ e03 · con tráfico normal los tres respondieron casi igual de rápido ============
K.sec('e03-prueba', (g, K) => { const { E, ancla } = K;
  const C3 = [PHC, GOC, RUC], Z3 = [1.1, 0, -1.1], fin = [29.62, 29.5, 29.44], OUT = 30.35, X0 = -1.9, X1 = 1.5;
  const linea = caja(.14, .03, 3.3, luz('#fff', 2.3), 0); en(linea, X1 + .4, .03, 0); g.add(linea); E(linea, 26.0, { d: .35, out: OUT });
  const meta = grupo(caja(1.15, .44, .08, mat('#0d1326', { r: .25, m: .85 }), .05)); meta.add(en(texto('META', { ...BC, alto: .3 }), 0, 0, .05)); en(meta, X1 + .4, 1.45, -1.8); g.add(meta); E(meta, 26.0, { fx: 'cae', h: 3, d: .45, out: OUT });
  for (const z of [-1.8, 1.8]) { const p = caja(.07, z < 0 ? 1.25 : .5, .07, OSC, 0); en(p, X1 + .4, z < 0 ? .62 : .25, z); g.add(p); E(p, 26.0, { fx: 'sale', h: 1.4, d: .4, out: OUT }) }
  const pk = C3.map((c, i) => { const carril = caja(4.3, .03, .12, luz(c, 1.4), 0); en(carril, -.2, .03, Z3[i]); g.add(carril); E(carril, 25.64 + i * .1, { d: .35, out: OUT });
    const p = grupo(caja(.62, .3, .5, mat(c, { r: .25, em: c, ei: .7 }), .12)); const est = caja(.9, .12, .34, luz(c, 1.6), .04); est.position.x = -.75; p.add(est); p.userData.est = est; en(p, X0, .21, Z3[i]); g.add(p); E(p, T.prueba + i * .12, { d: .3, out: OUT }); return p });
  return t => pk.forEach((p, i) => { const q = eio(k(t, T.lostres, fin[i] - T.lostres)); p.position.x = mix(X0, X1, q); const e = p.userData.est; e.scale.x = Math.max(.01, Math.sin(q * PI) * 1.7); e.position.x = -.34 - .45 * e.scale.x; ancla('pk' + i, p.position.x, .5, Z3[i]) });
});

// ============ e04 · cuánto servidor gastan: PHP casi la mitad del procesador, Go 7 %, Rust 4 % (los racks salen desde e03) ============
K.sec('e04-cpu', (g, K) => { const { E, ancla } = K;
  const X = [-1.5, 0, 1.5], C3 = [PHC, GOC, RUC], N3 = ['PHP', 'GO', 'RUST'], t0 = [T.cuanto, T.cuanto + .12, T.cuanto + .24];
  const R = X.map((x, i) => { const r = rack(C3[i]); en(r, x, 0, 0); g.add(r); E(r, t0[i], { fx: 'sale', h: .9, d: .4 }); const n = en(texto(N3[i], { ...BC, alto: .24 }), x, .5, .47); g.add(n); E(n, t0[i] + .2, { d: .25 }); return r });
  const Tq = X.map((x, i) => { const q = tanque(C3[i], .44, 1.2); en(q, x, .72, 0); g.add(q); E(q, [33.6, 33.75, 33.9][i], { fx: 'pop', d: .4 }); return q });
  const niv = [[T.uso, .9, .524], [T.siete, .5, .072], [T.cuatro, .4, .042]];
  return t => { Tq.forEach((q, i) => { const p = niv[i][2] * eo(k(t, niv[i][0], niv[i][1])); nivel(q, p); ancla('tq' + i, X[i], 2.04, 0) });
    R.forEach((r, i) => r.userData.L.forEach((l, j) => { const on = i === 0 ? (t >= T.gastan ? h(j + Math.floor(t * 8)) > .25 : j % 3 === 0) : (h(j * 3.1 + i + Math.floor(t * 4)) > .7); l.visible = on; if (i === 0) l.material.color.copy(hdr(t >= T.gastan ? ROJ : PHC, 2.4)) })) };
});

// ============ e05 · Go: tres ventajas (simple y fácil, compila muy rápido, muchas llamadas a APIs o IA) ============
K.sec('e05-go', (g, K) => { const { E } = K;
  const go = logoGo(.66); en(go, 0, YD + 1.55, -.5); g.add(go); E(go, T.go5, { fx: 'cae', h: 4, d: .55 });
  const X = [-1.15, 0, 1.05], Z = .6;
  X.forEach((x, i) => { const p = cil(.44, .08, mat('#0d1326', { r: .25, m: .85 }), 40); en(p, x, YD + .05, Z); g.add(p); const a = aro(.44, .016, luz(GOC, 2.2)); en(a, x, YD + .1, Z); g.add(a); E(p, [T.simple, T.compila5, T.muchas][i] - .15, { d: .3 }); E(a, [T.simple, T.compila5, T.muchas][i] - .1, { d: .3 }) });
  const abc = ['A', 'B', 'C'].map((l, i) => { const c = [GOC, HUE, '#2f6bff'][i], b = grupo(caja(.36, .36, .36, mat(c, { r: .3, em: c, ei: .35 }), .05)); b.add(en(texto(l, { alto: .26, color: i === 1 ? '#060a18' : '#fff', i: 1 }), 0, 0, .19)); en(b, X[0], YD + .28 + i * .37, Z); g.add(b); E(b, T.simple + i * .16, { fx: 'cae', h: 2.5, d: .45 }); return b });
  const bar = barra(.9, GOC); en(bar, X[1], YD + .42, Z); g.add(bar); E(bar, T.compila5, { d: .3 });
  const gal = [0, 1, 2].map(i => { const f = galon(AMB, 1.25); en(f, X[1] - .3 + i * .3, YD + .92, Z); g.add(f); E(f, T.rapido + i * .07, { d: .18 }); return f });
  const nodo = new THREE.Mesh(new THREE.SphereGeometry(.19, 24, 16), mat(GOC, { r: .2, em: GOC, ei: .9 })); en(nodo, X[2] - .1, YD + .36, Z); g.add(nodo); E(nodo, T.muchas, { d: .3 });
  const api = grupo(caja(.72, .4, .08, mat('#12204a', { r: .22, em: '#2f6bff', ei: .6 }), .07)); api.add(en(texto('API', { ...BC, alto: .27 }), 0, 0, .05)); en(api, X[2] - .38, YD + 1.2, Z); g.add(api); E(api, T.apis, { d: .3 });
  const ia = grupo(caja(.6, .4, .08, mat('#1c1030', { r: .22, em: '#a05cff', ei: .6 }), .07)); ia.add(en(texto('IA', { ...BC, alto: .27 }), 0, 0, .05)); en(ia, X[2] + .5, YD + .92, Z); g.add(ia); E(ia, T.ia, { d: .3 });
  const pq = []; for (let i = 0; i < 8; i++) { const s = new THREE.Mesh(new THREE.SphereGeometry(.05, 10, 8), luz(i % 2 ? '#fff' : GOC, 2.6)); g.add(s); pq.push(s) }
  return t => { bar.userData.rel.scale.x = Math.max(.001, eo(k(t, T.rapido, .22))); abc.forEach((b, i) => b.rotation.y = (i - 1) * .3 + .15 * Math.sin(t * 1.2 + i));
    pq.forEach((s, i) => { const d = i % 2 ? ia.position : api.position, t0 = i % 2 ? T.ia : T.apis, f = ((t * 1.6 + i * .31) % 1 + 1) % 1; s.visible = t >= T.muchas + (i >> 1) * .12 && (i < 2 || t >= t0 - .5);
      s.position.set(mix(nodo.position.x, d.x, f), mix(nodo.position.y, d.y - .2, f) + .18 * Math.sin(f * PI), Z) }) };
});

// ============ e06 · lo malo de Go: algunos errores no los ves al compilar sino hasta que lo pruebas ============
K.sec('e06-go-malo', (g, K) => { const { E, ancla } = K; const PX = 1.15, PZ = -.1;
  const go = logoGo(.5); en(go, -1.85, YI + 2.0, -.6); g.add(go); E(go, 53.2, { d: .35 });
  const pt = puerta('COMPILAR', VER, 1.25, 1.35); en(pt, -.85, YI, .5); pt.rotation.y = .18; g.add(pt); E(pt, T.frente, { fx: 'sale', h: 2.3, d: .45 });
  const base = cil(.78, .06, mat('#0d1326', { r: .25, m: .85 }), 48); en(base, PX, YI + .03, PZ); g.add(base); E(base, T.frente + .2, { d: .35 });
  const ar = aro(.78, .03, luz(AMB, 2.4)); en(ar, PX, YI + .07, PZ); g.add(ar); E(ar, T.frente + .25, { d: .35 });
  const rot = en(texto('PROBAR', { ...BC, alto: .28, bg: 'rgba(6,10,24,.9)' }), PX, YI + 1.75, PZ); g.add(rot); E(rot, T.frente + .3, { d: .3 });
  const B = [0, 1, 2].map(i => { const b = bicho(1.05); g.add(b); E(b, T.algunos + i * .3, { d: .25 }); return b });
  const pulso = aro(.3, .03, luz(ROJ, 3)); en(pulso, PX, YI + .09, PZ); g.add(pulso); E(pulso, T.pruebas, { d: .1 });
  const RUTA = [[-2.3, 2.1], [-.85, .5], [-.35, -.6], [PX, PZ]];
  return t => { let pasa = false;
    B.forEach((b, i) => { const t0 = T.algunos + i * .3, q = k(t, t0, 2.7 + i * .12) * 3, n = Math.min(2, Math.floor(q)), f = eio(cl(q - n)), A = RUTA[n], Z_ = RUTA[n + 1]; const fin = n === 2 ? [(i - 1) * .42, (i % 2) * .3 - .1] : [0, 0];
      b.position.set(mix(A[0], Z_[0] + fin[0], f), YI + .3 + .07 * Math.abs(Math.sin(t * 9 + i * 2)), mix(A[1], Z_[1] + fin[1], f)); b.rotation.y = t * 2 + i; if (q > .8 && q < 1.25) pasa = true;
      const al = t >= T.pruebas; b.children[0].material.emissiveIntensity = al ? 1.6 + 1.2 * Math.sin(t * 22) : .5; b.scale.multiplyScalar(al ? 1.25 + .12 * Math.sin(t * 22 + i) : 1) });
    pt.children.forEach(o => { if (o.material && o.material.isMeshBasicMaterial && !o.material.map) o.material.color.copy(hdr(VER, pasa ? 4.6 : 2.2)) });
    const f = (((t - T.pruebas) * 1.6) % 1 + 1) % 1; pulso.scale.setScalar(t >= T.pruebas ? 1 + f * 3 : .001); ar.material.color.copy(hdr(t >= T.pruebas ? ROJ : AMB, 2.6)); ancla('probar', PX, YI + 1.25, PZ) };
});

// ============ e07 · Rust: más tráfico y menos servidor · su compilador atrapa errores antes de subir ============
K.sec('e07-rust', (g, K) => { const { E, ancla } = K; const OUT = 63.75, GX = -.75, GZ = .45;
  const ru = logoRust(.95); en(ru, 0, 1.7, -.4); g.add(ru); E(ru, T.rust7, { fx: 'cae', h: 5, d: .55 });
  const co = columna(18, RUC, .7); en(co, -1.5, 0, .3); g.add(co); E(co, T.mas7 - .1, { fx: 'sale', h: .4, d: .3, out: OUT });
  const rk = rack(RUC, .9, .6); en(rk, 1.5, 0, .3); g.add(rk); E(rk, T.menos - .1, { fx: 'sale', h: .8, d: .35, out: OUT });
  const tq = tanque(RUC, .36, 1.2); en(tq, 1.5, .6, .3); g.add(tq); E(tq, T.menos, { d: .35, out: OUT });
  const pt = puerta('COMPILADOR', RUC, 1.5, 1.35); en(pt, GX, 0, GZ); pt.rotation.y = .2; g.add(pt); E(pt, T.su, { fx: 'sale', h: 2.2, d: .45 });
  const esc = caja(1.3, 1.26, .05, vidrio('#ffb38a', .28), .03); en(esc, GX, .68, GZ + .02); esc.rotation.y = .2; esc.userData.ns = 1; g.add(esc); E(esc, T.compilador, { d: .3 });
  const pr = puerta('PRODUCCIÓN', VER, 1.35, 1.35); en(pr, 1.2, 0, -.5); pr.rotation.y = -.15; g.add(pr); E(pr, T.su + .25, { fx: 'sale', h: 2.2, d: .45 });
  const B = [0, 1, 2].map(i => { const b = bicho(1.0); g.add(b); E(b, T.compilador + .1 + i * .12, { d: .2, out: T.atrapa + i * .25 + .1 }); return b });
  [0, 1, 2].forEach(i => { const x = marca3(false, .62); en(x, GX + (i - 1) * .4, .5 + (i % 2) * .42, GZ + .12); x.rotation.y = .2; g.add(x); E(x, T.atrapa + i * .25, { d: .2 }) });
  const okp = marca3(true, .8); en(okp, 1.2, 2.15, -.5); g.add(okp); E(okp, T.antes, { d: .3 });
  return t => { ru.userData.g.rotation.z = -t * 1.4;
    const m = eio(k(t, 63.8, .45)); ru.position.x = mix(0, -1.8, m); ru.position.y = mix(1.7, 2.25, m) + .04 * Math.sin(t * 1.6); ru.scale.multiplyScalar(mix(1, .5, m));
    const n = Math.round(18 * eo(k(t, T.mas7, .8))); enciende(co, n, t, T.mas7); nivel(tq, .042 * eo(k(t, T.menos, .5))); ancla('r_tq', 1.5, 1.95, .3);
    B.forEach((b, i) => { const a = T.compilador + .1 + i * .12, hit = T.atrapa + i * .25, q = ei(k(t, a, hit - a)) * .35 + k(t, a, hit - a) * .65; b.position.set(mix(-2.3 + i * .25, GX + (i - 1) * .4, q), .3 + .07 * Math.abs(Math.sin(t * 10 + i)), mix(2.2, GZ + .3, q)); b.rotation.y = t * 2.4 + i });
    let dest = 0; for (let i = 0; i < 3; i++) { const t0 = T.atrapa + i * .25; if (t >= t0) dest = Math.max(dest, 1 - k(t, t0, .3)) } esc.material.opacity = .28 + .5 * dest };
});

// ============ e08 · lo malo de Rust: difícil de aprender y compila lento ============
K.sec('e08-rust-malo', (g, K) => { const { E } = K;
  const ru = logoRust(.5); en(ru, -1.3, YD + 1.85, -.4); g.add(ru); E(ru, 68.65, { d: .35 });
  const H4 = [.22, .52, .9, 1.36];
  H4.forEach((hh, i) => { const e = caja(.42, hh, .7, mat('#17224a', { r: .25, m: .5, em: RUC, ei: .14 + i * .1 }), .04); en(e, -1.3 + i * .44, YD + hh / 2, .5); g.add(e); E(e, T.dificil + i * .2, { fx: 'sale', h: hh + .1, d: .3 });
    const f = caja(.42, .035, .04, luz(RUC, 2.4), 0); en(f, -1.3 + i * .44, YD + hh, .86); g.add(f); E(f, T.dificil + i * .2 + .1, { d: .2 }) });
  const bar = barra(1.45, RUC); bar.scale.setScalar(1.25); en(bar, .95, YD + .8, .7); g.add(bar); E(bar, T.compila8, { d: .3 });
  const pt = []; for (let i = 0; i < 3; i++) { const d = new THREE.Mesh(new THREE.SphereGeometry(.07, 12, 8), luz('#fff', 2)); en(d, .7 + i * .25, YD + 1.28, .7); g.add(d); pt.push(d) }
  return t => { ru.userData.g.rotation.z = -t * .5; bar.userData.rel.scale.x = Math.max(.001, .04 + .14 * k(t, T.compila8, 2.2)); pt.forEach((d, i) => d.visible = t >= T.compila8 && Math.floor((t - T.compila8) * 3) % 4 > i) };
});

// ============ e09 · PHP: no necesita compilar, el más maduro, el que más paquetes tiene, el que más servidor gasta ============
K.sec('e09-php', (g, K) => { const { E } = K;
  const ped = pedestal(.72, .55, PHC); en(ped, .05, YI, -.3); g.add(ped); E(ped, T.maduro - .2, { fx: 'sale', h: .7, d: .4 });
  const ph = logoPhp(.85); g.add(ph); en(ph, .05, YI + 1.5, -.3); E(ph, T.php9, { fx: 'cae', h: 4, d: .5 });
  const pt = puerta('COMPILAR', '#5b6a94', 1.05, 1.05); en(pt, -1.45, YI, .5); pt.rotation.y = .22; g.add(pt); E(pt, T.necesita, { fx: 'sale', h: 2, d: .4 });
  const tacha = caja(1.9, .1, .08, luz(ROJ, 2.6), .03); en(tacha, -1.45, YI + .8, .72); tacha.rotation.z = .5; tacha.rotation.y = .22; g.add(tacha); E(tacha, T.compilar9, { d: .2 });
  for (let i = 0; i < 24; i++) { const c = [PHC, HUE, '#2f6bff', AMB][(i * 3 + (i >> 2)) % 4], p = paquete(c); en(p, 1.02 + (i % 4) * .29, YI + .16 + Math.floor(i / 4) * .29, .45 + ((i * 7) % 3) * .02); g.add(p); E(p, T.paquetes + i * .05, { fx: 'cae', h: 2.5, d: .35 }) }
  const rk = rack(ROJ, .9, .55); en(rk, -.25, YI, 1.3); g.add(rk); E(rk, T.servidor9 - .25, { fx: 'sale', h: .8, d: .35 });
  return t => { ph.position.y = YI + 1.5 + .03 * Math.sin(t * 1.6); ph.rotation.y = .2 * Math.sin(t * 1.1);
    rk.userData.L.forEach((l, j) => l.visible = t >= T.servidor9 ? h(j + Math.floor(t * 9)) > .15 : j % 4 === 0) };
});

// ============ e10 · ojo: Go y Rust siguen en beta, todavía pueden cambiar ============
K.sec('e10-beta', (g, K) => { const { E } = K;
  const car = grupo(caja(3.3, 1.2, .16, mat(AMB, { r: .35, em: AMB, ei: .55 }), .08)); car.add(en(texto('BETA', { alto: .86, color: '#060a18', i: 1 }), 0, -.02, .09));
  for (const s of [-1, 1]) { const f = grupo(); for (let i = 0; i < 11; i++) { const b = caja(.2, .19, .02, mat(i % 2 ? '#060a18' : AMB, { r: .4, em: i % 2 ? '#000' : AMB, ei: .5 }), 0); b.position.x = -1.5 + i * .3; f.add(b) } f.position.set(0, s * .7, .06); car.add(f);
    car.add(en(caja(.03, 5, .03, OSC, 0), s * 1.4, 3.1, 0)) }
  en(car, 0, 1.55, 0); g.add(car); E(car, T.siguen, { fx: 'cae', h: 6, d: .6 });
  const go = logoGo(.56); en(go, -1.05, .55, .9); g.add(go); E(go, T.go10, { d: .3 });
  const ru = logoRust(.6); en(ru, 1.05, .55, .9); g.add(ru); E(ru, T.rust10, { d: .3 });
  const bal = [-2.1, 2.1].map((x, i) => { const b = grupo(cil(.16, .2, OSC, 24)); const l = cil(.14, .26, luz(AMB, 3.2), 24); l.position.y = .22; b.add(l); const hz = haz(AMB, .5, 1.6, 5); hz.rotation.z = PI / 2; hz.position.y = .25; b.add(hz); b.userData.h = hz; en(b, x, .1, .4); g.add(b); E(b, 80.0 + i * .1, { fx: 'sale', h: .6, d: .3 }); return b });
  const A = [[-1.05, GOC], [1.05, RUC]].map(([x, c], i) => { const a = anillo(.62, c); en(a, x, .02, .9); g.add(a); E(a, [T.go10, T.rust10][i], { d: .3 }); return a });
  return t => { car.rotation.z = .05 * Math.sin((t - T.siguen) * 3.2) * Math.exp(-Math.max(0, t - T.siguen) * .8); bal.forEach((b, i) => b.userData.h.rotation.y = t * 5 + i * PI); ru.userData.g.rotation.z = -t * 1.2;
    const q = k(t, T.cambiar, .9), sw = Math.sin(q * PI); go.position.set(-1.05, .55 + sw * .5, .9); go.rotation.y = eio(q) * PI * 2; ru.position.set(1.05, .55 + sw * .5, .9); ru.rotation.y = -eio(q) * PI * 2 };
});

// ============ e11 · veredicto: PHP para la mayoría, Go si quieres velocidad y algo fácil, Rust si quieres lo máximo ============
K.sec('e11-veredicto', (g, K) => { const { E } = K;
  const X = [-1.75, 0, 1.75], C3 = [PHC, GOC, RUC], R3 = ['MAYORÍA', 'VELOCIDAD', 'LO MÁXIMO'], t0 = [T.php11, T.go11, T.rust11], L = [logoPhp(.7), logoGo(.62), logoRust(.72)], HH = [.5, .62, .8];
  const hz = X.map((x, i) => { const p = pedestal(.72, HH[i], C3[i], R3[i]); en(p, x, 0, 0); g.add(p); E(p, 84.95 + i * .15, { fx: 'sale', h: HH[i] + .2, d: .45 });
    en(L[i], x, HH[i] + .72, 0); g.add(L[i]); E(L[i], t0[i] - .32, { fx: 'cae', h: 5, d: .5 });
    const z = haz(C3[i], .55, 1.15, 9); en(z, x, 9, 0); g.add(z); E(z, t0[i], { d: .15 }); return z });
  return t => { L[2].userData.g.rotation.z = -t * 1.2; L.forEach((l, i) => l.rotation.y = .22 * Math.sin(t * 1.2 + i * 2)); hz.forEach(z => { z.rotation.set(0, 0, 0) }) };
});

// ============ e12 · cierre (queda el podio; la cámara se abre a todo el plató) ============
K.sec('e12-cierre', () => () => { });
