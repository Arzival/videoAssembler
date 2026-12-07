# Estilo «Cine» (serie Archivo) — documental 3D cinematográfico vertical

Propuesta B para Archivo #08 (Ariane 5, nov 2026). Archivos:

| Archivo | Qué es |
|---|---|
| `cli/animaciones/cine.js` | Runtime three.js: render, posproceso, kit de piezas (`K`), sistema de planos y capa de rótulos. |
| `cli/animaciones/cine.py` | Lado Python: rutas, palabras de la voz, rótulos DOM, `pagina()`, `subtitulos()`, `escribe()`. |
| `cli/animaciones/ejemplos/archivo08-ariane-cine.py` | Guion del #08: tiempos `T`, cortes, rótulos por página, efectos. Plantilla para copiar. |
| `cli/animaciones/ejemplos/archivo08-ariane-cine.js` | Mundo 3D del #08: decorados reutilizables + 34 planos. |

## Qué es y cuándo usarlo

Reemplaza a la maqueta isométrica con filtro VHS. Cada frase de la voz es un **plano de cine en 3D**: cerca, grande, con luz
dramática, y la cámara nunca quieta. Sirve para historias con objetos físicos que se pueden mostrar literalmente (cohetes,
máquinas, chips, dinero, agua). No conviene para historias de pura gente/diálogo (no hay personajes) ni si se necesita un mapa
continuo del «mundo» (aquí cada plano es un decorado aparte).

## Principios visuales (no negociables)

1. **Un plano por frase, corte seco.** Nada se desvanece. El corte cae ~0.1 s antes de la palabra. Un plano dura 0.8–5 s.
2. **Ilustración literal.** Si la voz dice «garrafón en un vaso», se ve eso, no una metáfora abstracta.
3. **Cámara siempre en movimiento**: `orbita`, travelling con `camara`, `dollyZoom`; cámara en mano automática (`P.mano`) y
   sacudida en los golpes (`P.sacude`). En los golpes («se rompe», «Pues no.», «se autodestruyó»): cámara lenta + sacudida.
4. **Luz**: clave cálida (`#ffb070`) + contraluz frío (`#4f8dff`) + ambiente bajo, fondo casi negro con niebla. Lo emisivo
   (colores HDR > 1) entra al bloom: neón, fuego, leds, pistas del circuito.
5. **Paleta de acentos**: ámbar `#ffb21e` (dato/código), rojo `#ff3b2f` (falla), verde `#3dff9a` (correcto), cian `#5fd4ff` (límite/espacio).
6. **Tipografía**: Anton (titulares, mayúsculas, contorno negro) + JetBrains Mono 800 (datos, etiquetas). Las cifras del audio
   grandes; las que se pueda, como objetos 3D (`K.texto`): «1996», «370», «PUES NO.».
7. **Gancho y bucle**: el cuadro 0 es la imagen más fuerte; el último cuadro reproduce el primero (misma función, misma cámara).
8. **Zonas** (1080×1920): sello `ARCHIVO NN` en y 236; rótulos x 60–920, y 300–1290; subtítulos y 1350–1510; nada importante a
   la derecha de x 920 ni debajo de 1580.

## Cómo funciona por dentro

- Página = HTML autocontenido: `#c3` (lienzo WebGL) + `#ui` (rótulos DOM) + un `<script type="module">` con `cine.js` y el mundo
  incrustado. three.js 0.170 y fuentes por CDN. Contrato: `window.__seek(s)` (s = segundos locales de la página; internamente
  `t = S0 + s`, tiempo GLOBAL) y `window.__listo` (promesa; se rechaza si falta una fuente o el módulo truena).
- **Todo es función pura de `t`**: partículas (posición calculada en el shader a partir de `uT` y semillas), ruido de cámara,
  grano. Ningún estado se acumula entre cuadros, así que se puede saltar a cualquier `t`.
- **Planos**: el mundo llama `K.plano(id, a, b, opciones, (g, K) => update)`. Solo se construyen los que tocan `[S0, S1]` de la
  página; en cada cuadro se muestra el grupo del plano activo y se llama `update(t, d, u)` (`d = t − a`, `u = d / (b − a)`).
  Pasado `S1` el último plano sigue dibujándose (la cola de 0.1 s bajo la página siguiente).
- **Posproceso** (en orden): escena → RT HDR con MSAA×4 y textura de profundidad → profundidad de campo (`P.foco`, `P.ap`) →
  `UnrealBloomPass` → aberración cromática + viñeta + etalonaje (sombras frías, altas cálidas) + destello → ACES → grano.
- Depuración: `window.__cine` (`scene, cam, ren, P, bloom, MIOS, K`) y `window.__plano()` (id del plano activo).

## API de `cine.py`

- `configura(n, letra='b', pre=None)` — rutas de `archivo/<n>`: salida `animaciones-<letra>/`, prefijo `av<n><letra>-`
  (variables de entorno `SALIDA`, `REL`, `VOZ` las cambian).
- `W(palabra, desde=0, fin=False)` — segundo en que empieza (o termina) esa palabra en `voz/palabras.json`. `fin_voz()`.
- Rótulos (devuelven HTML; x, y en px; t0/t1 en segundos globales; `fx`: `golpe` | `barre` | `sube` | `tecla` | `corte`):
  - `rot(txt, x, y, px, t0, t1, fx='golpe', color, st)` — titular Anton. Ancho ≈ 0.46 × px × nº de letras: que no pase de 850 px.
  - `mono(txt, x, y, px, t0, t1, fx='barre', color, cps)` — dato mono (`fx='tecla'` lo teclea).
  - `chip(txt, x, y, t0, t1, bg, px=44, osc=False, parpadea=(periodo, hasta))` — etiqueta con fondo.
  - `num(keys, x, y, px, t0, t1, f, pre, suf, cls)` — contador; `keys = [[t, v], [t, v, 'l'|'o'], …]`; `f='t'` cronómetro.
  - `barra(x, y, w, h, t0, t1, bg)` — tachón/subrayado. `sello(n)` lo pone `pagina()`.
- `pagina(S0, S1, body, mundo, T)` — HTML opaco de la página. `T` (dict de tiempos) llega al mundo JS como `T`.
- `subtitulos(G, fin, ocultar=(), top=1350)` — capa transparente palabra por palabra (activa en ámbar).
- `escribe(paginas, fin, ocultar=(), ids=None)` — valida que cubran 0→fin sin huecos y ≤ 15 s; escribe `<pre><id>.html`,
  `overlays.json`, `lote.json` y la capa `sub`. Con ids solo regenera esas (lote en `lote-parcial.json`). **Sin `SOLO_HTML=1`
  lanza la captura** (no hacerlo en la Mac de Armando).

## API de `cine.js` (objeto `K` que recibe el mundo)

- Tiempo/curvas: `k(t, a, dur)` (0..1), `cl`, `eo`, `ei`, `eio`, `eb` (rebote), `mix`, `kf(t, [[t0, v0], [t1, v1, curva], …])`
  (números o arreglos), `h(n)` (hash), `azar(semilla)` (generador), `ruido(t, s)` (ruido suave).
- Materiales/mallas: `mat(color, {metal, rug, emis, ei, capa, trans, map, transparent, opacity…})`, `luzm(color, i)` (emisivo
  puro; i > 1 = bloom), `hdr(color, i)`, `caja(w, h, d, mat, x, y, z, radio)`, `cil(r1, r2, h, mat, x, y, z, seg, abierto)`,
  `bola`, `torno(perfil, mat)`, `grupo(x, y, z, …hijos)`, `malla(geo, mat, x, y, z)`, `lienzo(w, h, pinta)` (textura de canvas).
- Texto: `texto(str, {alto, f: 'anton'|'mono', color, i, tinta, ancla: 'c'|'i'|'d', fondo})` → plano con el texto (una línea).
  `pantalla(w, h, px, i)` → `{m, pinta(clave, (ctx, W, H) => …)}`: lienzo dinámico que se repinta solo si cambia la clave.
- Luz: `luces(g, {clave: [color, i, [x, y, z]], contra, amb: [cielo, suelo, i], sombra: R (0 = sin sombras), hacia})`,
  `foco(g, color, i, x, y, z, dist, decae)` (puntual), `haz(color, i, largo, r)` (cono volumétrico aditivo).
- Partículas: `emisor({n, tipo: 'fuego'|'humo'|'chispa'|'agua', vida, vel: [a, b], dir, abre, tam: [nace, muere], grav, freno,
  turb, caja, col: [c0, c1, c2], luz, alfa, rafaga, esc, estira, semilla})` → malla con `.u(t, t0, t1)` (continuo: emite entre
  t0 y t1; ráfaga: estalla en t0). `pluma(r, largo, c0, c1)` (núcleo de llama, `.u(t, potencia)`),
  `explosion({r, semilla, restos})` (`.u(e)`, e = segundos desde el estallido; pásale e lento para cámara lenta).
- Electrónica: `pcb(w, d, {semilla, ei})`, `chip(w, d, h, etiqueta)`, `led(color, r, i)` (`.enc(on, i, color)`),
  `cable(puntos, r, mat)` (`.curva` para mover pulsos), `disipador(w, d, h, n)`.
- Cohetes: `ariane5()` (10 u de alto; `userData.tobs` = toberas orientables), `ariane4()`, `fuego5({largo, humo})`
  (`.u(t, potencia, t0)`), `fuselaje(tono, letrero, {bandas…})`, `tobera(r, h, mat)`.
- Planos y cámara: `plano(id, a, b, {cielo: [cenit, horizonte, suelo], estrellas, resplandor, niebla: [color, densidad],
  bloom: [fuerza, radio, umbral], entorno, exp}, haz)`; `camara(pos, mira, fov, giro)`, `orbita(centro, r, azimut°, elevación°,
  fov, giro, sube)`, `dollyZoom(centro, dir, anchoVisible, fov, giro)`.
- Estado por cuadro `K.P` (se reinicia antes de cada update): `foco` (distancia enfocada; 0 = sin desenfoque), `ap` (0.2–0.5),
  `sacude` (0–1.7), `mano`, `flash` (0–0.5), `ca`, `vin`, `grano`, `sat`, `tinte: [r, g, b]`, `exp`, `bloom`.

Decorados del #08 que conviene copiar (en `archivo08-ariane-cine.js`): `plataforma` (torre, reflectores, despegue), `bolaFuego`,
`viento` (nubes y líneas de velocidad), `ranura` (columna de bits contra zócalo), `cartucho`, `hangar`, `bahia`, `sri`
(caja de aviónica con tapa de vidrio y `.vida(v, t)`), `compartimento`, `bastidor`, `paquete`, `modulos` (7 variables con escudo).

## Video nuevo, paso a paso

1. Voz como en `cli/animaciones/README.md` («Serie Archivo»): `voz/voz-editada.wav`, `palabras.json`, `grupos.json`.
2. Copia los dos `archivo08-ariane-cine.*` a `archivoNN-<tema>-cine.*`; cambia `C.configura(NN, 'b')` y `FIN` (voz + ~2.5 s).
3. Llena `T` con `W('palabra', desde)` para cada palabra que dispare algo, y los cortes (`T.update(...)`, palabra − ~0.1 s).
4. Escribe la lista de planos: una frase → un plano literal; decide cámara y qué golpea. Empieza por el gancho (cuadro 0) y
   haz que el último plano llame a la misma función con la misma cámara al llegar a `FIN`.
5. En el `.js`: decorados como funciones `(g) => {…; return {u}}` y un `plano(...)` por corte. En el `.py`: una función por
   página (≤ 15 s, sus límites deben coincidir con cortes de plano) con los rótulos, y `PAGINAS`.
6. `SOLO_HTML=1 python3 cli/animaciones/ejemplos/archivoNN-…-cine.py` y revisa con
   `node cli/animaciones/foto.ts <pagina.html> out.png <t local>` (t local = t global − inicio de la página), **una foto a la vez**.
7. `efectos.json` lo escribe el guion (`efectos()`); vocabulario de `cli/efectos-reales.py`.
8. La captura (`lote.json` con `capturar.ts --lote`) va en la máquina con GPU; después, manifest como en el README
   (clip base negro, voz, música de la serie a 0.08, `overlays.json`; la capa `sub` va al final para quedar encima).

## Trampas encontradas

- **`smoothstep(a, b, x)` con a > b es indefinido en GLSL**: en Chrome/ANGLE devolvió 1 y toda partícula salió como cuadro
  blanco. Escribe siempre `1.-smoothstep(menor, mayor, x)`.
- **El bloom castiga**: colores HDR de 8–12 con mezcla aditiva dejan la pantalla blanca. Fuego ≈ 2–3.5 con `alfa` 0.15–0.25;
  neón 1.6–3. Un `flash` > 0.3 lava el cuadro en gris.
- Una esfera aditiva de «destello» se ve como disco duro: usa `P.flash` (posproceso).
- `visible = null/0` no oculta en three.js: usa `!!x`.
- Los `texto` son transparentes sin escritura de profundidad: el humo (renderOrder 5) los tapa; dales `renderOrder = 9`.
- Texto tintado: el color final es `tinta × color × i`. Texto blanco sobre caja emisiva: `tinta '#fff', color '#fff'`.
- Cámara dentro del humo = cuadro lavado: apunta el emisor lejos de la cámara o bájale `alfa`/`luz`.
- Dos objetos apilados (bastidor): una picada sobre el de abajo atraviesa el de arriba; pon arriba el que se ve en picada.
- `rot` con `golpe` crece desde la izquierda: un titular de más de ~850 px se sale un instante por la derecha.
- Los letreros 3D cerca de la cámara salen gigantes y desenfocados: ponlos junto al objeto y revisa en foto.
- El cronómetro y cualquier rótulo que deba verse en el último cuadro necesitan `t1 > FIN` (el rótulo se oculta en `t ≥ t1`).
- (#11) Un `haz()` largo con la punta junto a la cámara metió NaN y el bloom dejó **todo el cuadro negro** (sin error en consola).
  Si un plano sale negro, oculta el haz primero; para un proyector usa un cono `MeshBasicMaterial` aditivo o polvo (`emisor` chispa).
- (#11) `texto` con `fondo`: `color` multiplica también el fondo. Letrero oscuro sobre fondo de color: `color '#fff'`, `tinta` oscura.
- (#11) Parpadeo en el bucle: el último cuadro capturado es `FIN − 1/cps`, no `FIN`; si el gancho parpadea, que la fase esté encendida
  también un poco antes de 0 (`parpadeo(q + .1, …)`) o el último cuadro sale apagado.
- (#11) DOM propio animado (diálogo, cursor): sin clase `.r`, `capas()` no lo toca; muévelo desde el update de **cada** plano de la
  página (también su `visibility`), con una función pura de `t`. Ejemplo: `blooper` en `archivo11-apolo-cine.js`.
- (#11) Los mapas equirectangulares de la luna se estiran en los polos: si la cámara ve la esfera desde arriba, gírala (`rotation.x = PI/2`)
  y escala los cráteres por `1/cos(lat)` al pintarlos. Bordes claros en los cráteres = «burbujas»: usa solo sombra + `bumpMap`.
- **Franja negra de lado a lado = un NaN que el bloom riega** (Archivo #09). El `haz` de `cine.js` hace `pow(vY, 1.8)` y en
  algunos ángulos la interpolación deja `vY` apenas negativo. En el #09 se envuelve `K.haz` y se cambia a `pow(clamp(vY,0.,1.),1.8)`
  (ver `archivo09-therac-cine.js`); para buscar otro, oculta grupos de objetos y lee un píxel con `gl.readPixels`.
- Monitor dentro del plano (circuito cerrado): otra `THREE.Scene` que se dibuja con `window.__cine.ren` a un render target
  dentro del `update` del plano. Usa un RT **LDR** (8 bits, `colorSpace = SRGB`): uno HalfFloat con el haz adentro metía Inf/NaN al bloom.
- `W('esta')` también encuentra «está» (se quitan acentos): pon siempre `desde` en palabras cortas o comunes.
- En vertical solo se ven ~2.7 u de ancho a 6 u de distancia (fov 40): los objetos anchos (expedientes, camillas, odómetro)
  se acomodan a lo largo de la profundidad o la cámara se aleja mucho más de lo que parece.

## Lo que quedó flojo (pendientes honestos)

- **No se ha visto en movimiento**: solo fotos fijas. Ritmo de cámara, sacudidas y rebotes están calculados, no vistos.
- Agua del garrafón: chorro = tubo fijo con gotas; funciona pero no es fluido de verdad. El charco es un disco.
- Página 10 (4 de 7): correcta y legible, pero menos espectacular que el resto; los núcleos de frente parecen discos planos.
- Plumas de los motores muy de cerca saturan a blanco (plano del despegue y del giro de toberas).
- El túnel del mensaje de error es oscuro: los anillos casi no se leen.
- `l1b` (el número que sí cabe): la columna queda delgada en el cuadro.
- Sin sombras de contacto ni reflejos en el piso (no hay SSR); se compensa con tiras de luz y niebla.
- Costo: cada página compila varios shaders y renderiza a 1080×1920 con MSAA + 56 muestras de desenfoque + bloom; en la Mac una
  foto tarda ~5 s. No se midió la captura completa ni el riesgo de pérdida de contexto con capturas en paralelo.
