# Estilo «Viñeta» (serie Archivo) — cómic animado

Propuesta A para reinventar la serie Archivo (historias tech 100 % animadas, vertical 1080×1920). Primer video: Archivo #08
(Ariane 5). Escrito para una IA que no vio la conversación donde se creó.

- Módulo: `cli/animaciones/vineta.py` (2D + armado de página) y `cli/animaciones/vineta.js` (capa 3D de tinta).
- Guion de ejemplo: `cli/animaciones/ejemplos/archivo08-ariane-vineta.py`.
- Salida del ejemplo: `~/Documents/Videos/archivo/8/animaciones-a/` (`av8a-*.html`, `overlays.json`, `lote.json`, `efectos.json`).

## Qué es y cuándo usarlo

Una **página de cómic viva**: hoja de papel hueso con trama, viñetas de marco negro grueso e inclinado que entran a golpes,
onomatopeyas enormes, cartelas de narrador y una cámara que salta de plana en plana con latigazos, zoom-punch y sacudidas.
Encima del 2D hay una capa three.js con sombreado de tinta (dos tonos + semitonos + contorno) para el objeto estrella (aquí,
los cohetes), que por estar encima «rompe el marco» de las viñetas.

Úsalo para historias de Archivo con golpes claros («pero…», «pues no», «y lo peor») y metáforas físicas. Reemplaza a
VHS + Maqueta (`archivo_corto.py`), que era bonito pero lejano y quieto. No es para devlogs ni noticias.

## Principios visuales

1. **Paleta dura**: tinta `#0d0d12`, papel hueso `#f1e7d3` / papel claro `#fffaf0`, rojo alarma `#ff3d1f` (+ `#a81a08` de sombra),
   cian técnico `#1cc4d8` (+ `#0b6f85`), amarillo `#ffd23a` solo para cartelas, estallidos y cifras. Gris `#4a4a58` para metal.
   El verde solo existe en los billetes. No agregues colores.
2. **Todo lleva contorno negro** (8–12 px) y **sombra dura desplazada** (nunca difusa). Los degradados son de **semitonos**
   (`semitono()`), nunca lisos. Fondo de viñeta = color plano + semitono + líneas (`rayos()` de foco o `veloces()` de velocidad).
3. **Nada se desvanece**: las cosas entran con `fx` (caen, golpean, se deslizan, se abren en abanico, barrido) y salen con corte o
   con `ox`. No uses opacity.
4. **Objetos «en doses»** (12 cps: toda animación de elementos y del 3D va cuantizada) y **cámara fluida** (60 cps). Además el
   texto grande «tiembla» (boil cada 1/6 s) para que nada esté quieto.
5. **Golpes**: cada «pero / pues no / lo peor / cifra» lleva a la vez `impactos` (3 cuadros en negativo + 5 de color liso con
   rayos), `golpes` (sacudida) y un punch de cámara (`ease='back'`). «PUES NO.» va en la capa `fijo` a pantalla completa.
6. **Literal**: se dibuja lo que dice la voz en ese instante, y las cifras en pantalla son las del audio.
7. **Gancho y bucle**: el cuadro 0 es la imagen más fuerte (estallido + «37 s») que se rebobina en 0.75 s; la última página
   termina saltando a una plana con esa misma composición (`estallido_gancho(..., rebobina=False)`), así el último cuadro = el primero.
8. **Fuera de registro**: las onomatopeyas llevan un borde de color desfasado (`reg=`) como impresión mal registrada; grano de
   papel encima de todo (`#grano`, se mueve cada 1/6 s).

## Geometría: hoja, planas y cámara

- La **hoja** es un lienzo infinito. Se divide en **planas** de 1080×1920 separadas `PX=1300`, `PY=2200` px. `V.plana(c, r)` hace
  que las coordenadas siguientes sean relativas a la plana (c, r). La cámara apunta al centro de una plana con `V.cam(t, c, r)`.
- Capas, de abajo arriba: `hoja` (2D) → 3D → `sobre` (2D; textos y lo que deba tapar al 3D) → `fijo` (pegado a pantalla; sello).
- Plantilla de plana que funcionó: viñeta principal `vineta(40, 250, 1000, 1060)`, hueco de papel y 1310–1570 donde caen los
  subtítulos, y viñeta de pie `(40, 1570, 1000, 340)` solo con dibujo. Titular arriba a la izquierda en (70, ~296).
- **Zonas seguras**: texto importante en x 60–920 y 300–1290. Subtítulos en y 1350–1540. Sello «ARCHIVO Nº 08» fijo en (54, 148).

## API de `vineta.py`

Tiempos SIEMPRE en segundos del video final (los de `voz/voz-editada.wav`).

| Función | Qué hace |
|---|---|
| `configura(n, sub, pre)` | Rutas de `archivo/<n>`: salida `archivo/<n>/<sub>/`, prefijo `pre`. `SALIDA`/`REL` del entorno las cambian. |
| `W(palabra, desde=0, fin=False)` | Segundo en que se dice una palabra (de `voz/palabras.json`). |
| `nueva(S0)` / `plana(c, r)` | Empieza una página / fija la plana para las coordenadas. |
| `el(html, x, y, i, o, fx, d, ox, od, w, h, r, tr, vivo, amp, org, z, q, rel)` | Elemento animado visible de `i` a `o`. `fx`: corte, pop, golpe, cae, izq, der, arriba, abajo, abanico, barrido, barridov, estira, gira. `ox`: corte, izq, der, arriba, abajo, cae, encoge. `tr`: pistas `{'x','y','r','s','sx','sy','w','h','cr','ct': [[t, valor, ease]]}`. `vivo`: tiembla, vibra, late, flota. |
| `en(...)` / `pon(html, x, y)` | Lo mismo pero relativo al padre (dentro de una viñeta); `pon` = fijo sin entrada. |
| `vineta(x, y, w, h, i, o, cont, fondo, fx, r, borde, sombra)` | Viñeta que recorta `cont`. |
| `ono(txt, x, y, size, i, o, color, reg, r, vivo)` | Onomatopeya/cifra gigante (Bangers, contorno, sombra, fuera de registro). |
| `tit(txt, x, y, size, i, o, color, fondo)` | Titular Anton; con `fondo` es una etiqueta con marco. |
| `cart(txt, x, y, i, o, size, fondo)` | Cartela de narrador (Comic Neue). |
| `globo(txt, x, y, i, o, size, cola)` | Globo de diálogo. |
| `cuenta(claves, x, y, size, i, o, ...)` | Número que rueda: `[[t, valor, dur]]`. |
| Dibujo | `semitono`, `rayos`, `veloces`, `estallido`, `manchas`, `nube`, `compu`, `maleta`, `garrafon`, `vaso`, `gota`, `escudo`, `billete`, `hojita`, `palomita`, `tache`, `torre`, `flecha` (anima su ancho con `tr={'w':…}`), `casillas`, `svg`. Devuelven HTML para meter en `el/en/pon`. |
| `cam(t, c, r, z, rot, d, ease, dx, dy)` | Clave de cámara: en `t` sale hacia la plana (c, r) y llega en `d` s. `ease`: whip, back, io, out, lin. |
| `pagina(S0, S1, hoja, sobre, fijo, cam, golpes, impactos, mundo, T, js, deriva)` | Arma el HTML. `golpes=[(t, px, dur)]`, `impactos=[(t, color)]`, `mundo` = JS de la escena 3D, `T` = dict de tiempos (el mundo lo lee como `V3.T`), `js` puede definir `window.__esc=(T,Tq)=>{}`. |
| `subtitulos(G, dur, ocultar)` | Capa transparente de subtítulos (cartela blanca, palabra activa en rojo, 12 cps). |
| `escribe(paginas, fin, ocultar, ids)` | Escribe los HTML, `overlays.json` y `lote.json`. Con `SOLO_HTML=1` no captura. |

### 3D (`vineta.js`, objeto `V3` dentro de `mundo`)

`mundo` es el cuerpo de una función que recibe `V3` y devuelve `t => {…}` (t = segundo del video final). Cámara ortográfica en
px de la hoja: `V3.pon(obj, x, y, z)` coloca en coordenadas de página (la plana (c, r) empieza en `c*1300, r*2200`).
`cohete5()`, `cohete4()`, `fuego(g, t, potencia)`, `revienta(g, p, seed, fuerza)` (p 0→1), `humareda(n)` (+ `userData.sube(p)`),
`pieza(geo, color, opts)`, `torno(perfil, color)`, `tinta(color, opts)`, `q12(t)`, `h(n)` (azar determinista) y
`window.__tk(claves, t)` para interpolar. Cuantiza con `const q = q12(t)`.

## Cómo hacer un video nuevo

1. Voz: igual que siempre (`cli/revisar-voz.py`, `cli/editar-voz.py`) → `voz/voz-editada.wav`, `palabras.json`, `grupos.json`.
2. Copia `ejemplos/archivo08-ariane-vineta.py` a `archivoNN-<tema>-vineta.py`. Cambia `V.configura(NN, …)`, `FIN` (voz + ~2.5 s)
   y el dict `T` con `W('palabra', desde)`.
3. Parte la voz en páginas de ≤ 15 s (`P = [...]`), cortando ~0.2 s antes de la frase. Cada página: 1–3 planas, una idea por plana.
4. Por plana: viñeta principal + pie, titular, 1–2 onomatopeyas/cifras, la metáfora dibujada, y algo nuevo cada ≤ 1.5 s.
   Arma cada página con `pag(n, hoja, sobre, fijo, camara, golpes, impactos, mundo, js)`. El sonido va aparte (ver «Sonido»).
5. Primera página: `estallido_gancho(0, .75)` adaptado a la imagen más fuerte; última: la misma con `rebobina=False`.
6. `SOLO_HTML=1 python3 cli/animaciones/ejemplos/archivoNN-….py [ids]` y revisa con
   `node cli/animaciones/foto.ts <html> out.png <t - S0>` (ojo: t LOCAL de la página). Una foto a la vez. En la Mac de Armando
   NUNCA se captura video: `lote.json` se manda a otra máquina (`node cli/animaciones/capturar.ts --lote lote.json`).
7. Manifest: clip base negro, voz a volumen 1, música de la serie a 0.08, `overlays.json` (las 11 páginas + `sub` encima de todo),
   y el clip de efectos (ver «Sonido») con `keepAudio` y `audioVolume` ~0.3.

## Sonido

Los efectos se sintetizan con `cli/efectos-reales.py` (NO con `efectos-sonido.py`, que suena a 8 bits):
`python3 cli/efectos-reales.py efectos.json <FIN> efectos.mp4`. El guion escribe `efectos.json` desde una sola función,
`sonido()`, al final del archivo, con `S(t, tipo, g, dur)`; las páginas no agregan sonidos solas.

- Vocabulario único: whoosh(dur) viento(dur) riser(dur) rebobina(dur) golpe bum explosion escombros(dur) metal vidrio sello pop
  cohete(dur) fuego(dur) chispa(dur) zumbido(dur) apagon enciende alarma(dur) clic teclado tic papel hoja billete tinta check
  tachon agua(dur) gota.
- Cada evento nombra lo que SE VE en ese instante: latigazo de cámara = `whoosh` (dur = lo que dura el movimiento); viñeta u
  objeto que cae = `golpe` (+ `papel`); titular/cifra que se estampa = `sello`; cifra gigante o «PUES NO.» = `bum`; despegue o
  cohete volando = `cohete` con dur; estallido = `explosion` + `escombros`; computadora que se detiene = `apagon`; hoja ERROR =
  `hoja`; palomitas = `check`; taches = `tachon`; escudos y empujones de bloques = `metal`; garrafón = `agua` con dur + `gota`;
  billetes ardiendo = `fuego` con dur + `billete`; medidor/señal = `zumbido` con dur; límite = `alarma`.
- Antes de cada golpe grande, un `riser` corto (0.3–0.5 s) que termina justo en el golpe.
- Pocos y con peso: ~90–120 eventos por video de 90 s (Archivo #08 lleva 117). Nada de ráfagas (una fila de 6 palomitas suena
  3 veces, no 6) ni fondos continuos. Cambiar `sonido()` no cambia los HTML.

## Trampas encontradas

- `visibility:visible` en un hijo gana a `hidden` del padre: el runtime pone `inherit`. No fuerces `visibility` a mano.
- La primera clave de cámara toma el tiempo `S0` de la página; si no, la deriva de zoom se acumula desde 0 (ya corregido, tope 9 %).
- En punches (`ease='back'`) no uses `dx` positivo grande ni `dy` grande: los titulares de la izquierda se salen o quedan bajo el sello.
- Un elemento con pista `x` larga se mete en la plana vecina: ponle `o` antes del latigazo.
- Rotaciones del cohete: `rotation.order='ZYX'` (inclinación en pantalla + giro propio). Si no, la inclinación cambia de lado al girar.
- Los perfiles de `torno` van de abajo hacia arriba; al revés las normales (y el contorno) salen hacia adentro.
- `vineta.js` tiene una sola marca `/*__MUNDO__*/`; no la repitas ni en comentarios.
- `foto.ts` no tiene timeout en `__listo`: si el módulo 3D truena, se cuelga. Depura con un script de Playwright que imprima `pageerror`.
- El JSON de `data-a` va entre comillas simples: no metas comillas simples en textos de pistas.
- (#10) Lo que va en `fijo` (p. ej. «PUES NO.») usa coordenadas de pantalla: llama `V.plana(0, 0)` antes de armarlo; si no, hereda
  el desfase de la última plana y queda fuera de cuadro.
- (#10) Dentro del HTML de un elemento, `font-family` con espacio va entre comillas simples (`'Comic Neue'`): las dobles cierran el
  `style="…"` y el texto sale invisible sin error.
- (#10) Un punch centrado en la plana (z ≥ 1.1) más la deriva sube los titulares de y≈300 bajo el sello y corta los de x≈70.
  `archivo10-pentium-vineta.py` trae `pu()` (baja el centro dy ≤ 700/z − 660 y lo corre dx = −450·(z−1)) y `revisa()`, que simula la
  cámara de cada página y avisa de textos bajo el sello, en el 12 % de arriba o cortados a la izquierda (ignora los latigazos).
- (#10) Bangers no trae «≠» (sale con fuente de respaldo): dibújalo en SVG (`neq()` en el guion del #10).
- (#10) La franja de subtítulos (y 1322–1558) va como viñeta propia (`franja()` en el guion del #10: tinta + semitono + fila de «÷» que
  corre), así nunca queda papel vacío entre la viñeta principal y la de pie.

## Lo que quedó flojo

- No se ha visto en movimiento (prohibido capturar en esta Mac): ritmo de latigazos, sacudidas y 12 cps están ajustados a ojo con fotos.
- La franja de papel y 1310–1570 queda vacía cuando no hay subtítulo; algunas viñetas de pie son solo relleno (binario, semitono).
- Las computadoras, el garrafón y las maletas son 2D planos; solo los cohetes son 3D. Los pedazos del cohete al estallar son pocos y grandes.
- Los contornos 3D se abren en aristas vivas (tapas de toberas) y los semitonos del 2D son por franjas, no continuos.
- No hay recorte del 3D contra la viñeta (siempre va encima), ni líneas de movimiento propias del 3D.
- `32 768`, `16 BITS · MÁX 32 767`, `64 BITS`, `4 DE JUNIO · KOUROU`, `VUELO 501` y `SRI` son datos reales que NO dice el audio; el
  contador de «un número más grande» muestra dígitos al azar (no es la cifra real).
