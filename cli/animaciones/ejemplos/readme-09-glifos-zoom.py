"""El Readme #09 · Claude Code en la app vs. en la terminal (y las tres formas de usar IA) — estilo «Glifos · Zoom».

Parte de readme-08-glifos-zoom.py con el mismo módulo (glifos_zoom.py + glifos_zoom.js, sin cambios): un mundo de caracteres sin
cortes; cada sección vive dentro de un carácter de la anterior. Recorrido de portales (tabla PORTALES abajo), el carácter según
el objeto:
  cursor de la terminal (bloque) → la «o» de «chatgpt.com» → la «D» de la pantalla de tu computadora → la «C» de «Gemini CLI»
  → la «o» del último commit de Git → el «#» de la rejilla del servidor sin pantallas → el botón verde de aceptar (bloque)
  → la «O» de la lupa → el cursor de la terminal (bloque) → la «O» del reloj de la automatización.
Zoom hacia afuera: en «las empresas las están emparejando» la cámara 3D se aleja de una sola app hasta ver las dos, y debajo
aparece el MISMO agente. El golpe del mundo solo engorda la rejilla a 36 px (en el #08 llegaba a 72 px y el cuadro se veía tosco).
Los cortes caen 0.03–0.05 s antes de la primera palabra de cada sección: la zambullida ocupa el silencio previo.
Tiempos = readme/09/voz/voz-editada.wav (89.39 s) + cola; total 90.2 s.

Uso: python3 cli/animaciones/ejemplos/readme-09-glifos-zoom.py [ids…]
     escribe en readme/09/animaciones/: rme09-NN-nombre.html, lista.json, overlays.json y efectos.json (no captura nada).
Pista de efectos: python3 cli/efectos-reales.py ~/Documents/Videos/readme/09/animaciones/efectos.json 90.2 ~/Documents/Videos/readme/09/negro.mp4
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import glifos_zoom as G
from glifos_zoom import VERDE, AMBAR, CIAN, ROJO, MAGENTA, BLANCO

G.configura('readme', 9, sub='animaciones', pre='rme09-', estado=['README.md', '#09', 'App vs. terminal'])
FIN = 90.2
assert .5 < FIN - G.fin_voz() < 1.2, G.fin_voz()
S = [0, 7.6, 15.0, 26.7, 34.45, 47.75, 58.75, 64.65, 72.18, 80.83, 85.7, FIN]
MUNDO = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'readme-09-glifos-zoom.js')).read()
PAGS = []
X = 72                          # margen izquierdo del texto
Y1, Y2, Y3 = 1392, 1464, 1536   # renglones de abajo (60 px)
L1, L2, L3 = 288, 408, 528      # renglones del titular (90 px): x de la letra n = X + 54·n


def pag(pid, i, miga):
    p = G.Pag(pid, S[i], S[i + 1], miga)
    PAGS.append(p)
    return p


# ───────── 0:00 · ¿Usas Claude Code en la aplicación o en la terminal? Porque ya casi da igual, y esto es a propósito
p = pag('01-gancho', 0, '# App vs. terminal')
p.tit([[('¿Usas ', .14), ('Claude Code', .48, 'V')], [('en la ', 1.29), ('aplicación', 1.65, 'A')], [('o en la ', 2.68), ('terminal', 3.03, 'C'), ('?', 3.4)]], b=3.98)
p.tit([[('porque ya', 4.01)], [('casi ', 4.49), ('da igual', 4.89, 'V')]], b=5.5)
p.tit([[('y esto es a', 5.51)], [('propósito', 6.11, 'A')]])
p.L(0, 0, 45, [('aplicación', 1.65, 'a')], anc='app', al='c')
p.L(0, 0, 45, [('terminal', 3.03, 'c')], anc='ter', al='c')
p.Z(.02, 'bum', g=.8); p.Z(1.65, 'pop'); p.Z(3.03, 'pop'); p.Z(4.32, 'whoosh', .5, g=.35); p.Z(4.89, 'golpe'); p.Z(6.11, 'sello')

# ───────── 0:08 · Hay tres formas de usar la IA. La primera, su página web: claude.ai o chatgpt.com
p = pag('02-tres', 1, '## 3 formas')
p.tit([[('Hay ', 7.64), ('3', 7.75, 'V'), (' formas', 8.03)], [('de usar la ', 8.47), ('IA', 9.02, 'V')]], b=9.42)
p.tit([[('la primera:', 9.45)], [('su página ', 10.64), ('web', 11.23, 'C')]], b=12.12)
p.tit([[('claude.ai', 12.18, 'c'), (' o', 13.16)], [('chatgpt.com', 13.27, 'c')]])
p.L(0, 0, 45, [('web', 11.23, 'c')], anc='web', al='c')
p.Z(7.75, 'golpe'); p.Z(8.03, 'pop'); p.Z(8.2, 'pop', g=.8); p.Z(8.37, 'pop', g=.7); p.Z(9.6, 'whoosh', .45, g=.4); p.Z(11.23, 'pop')
p.Z(12.18, 'tic'); p.Z(13.27, 'tic')

# ───────── 0:15 · sirve para platicar, escribir o analizar un archivo; pero es distinta: no ve tu computadora; se lo subes o lo pegas
p = pag('03-web', 2, '## 1. La web')
p.tit([[('Sirve para', 15.03)], [('platicar', 15.57, 'C')], [('escribir', 16.27, 'C')]], b=16.8)
p.tit([[('o analizar', 16.83)], [('un ', 17.46), ('archivo', 17.60, 'C')]], b=18.5)
p.tit([[('pero es la ', 18.54), ('única', 18.80)], [('de verdad', 19.38)], [('distinta', 20.03, 'R')]], b=20.66)
p.tit([[('no ve tu', 21.19)], [('computadora', 21.55, 'R')]], b=22.46)
p.tit([[('lo que quieres', 22.49)], [('que vea', 23.37)]], b=24.04)
p.tit([[('tienes que', 24.08)], [('subir', 24.76, 'A'), (' o', 25.16)], [('estarlo ', 25.17), ('pegando', 25.73, 'A')]])
p.L(0, 0, 45, [('tu computadora', 21.42, 'r')], anc='compu', al='c')
p.Z(15.57, 'pop'); p.Z(15.85, 'pop', g=.8); p.Z(16.27, 'teclado'); p.Z(17.6, 'papel'); p.Z(20.25, 'vidrio'); p.Z(21.19, 'tachon')
p.Z(24.76, 'whoosh', .6, g=.45); p.Z(25.73, 'hoja'); p.Z(26.0, 'sello')

# ───────── 0:27 · también la aplicación de escritorio, y ya también la terminal, con Claude Code, Codex o Gemini CLI
p = pag('04-app', 3, '## 2. App y terminal')
p.tit([[('También la', 26.75)], [('aplicación', 27.98, 'A')], [('de escritorio', 28.69)]], b=29.42)
p.tit([[('y ya también', 29.43)], [('la ', 30.22), ('terminal', 30.35, 'C')]], b=30.9)
p.tit([[('con ', 30.93), ('Claude Code', 31.32, 'V')], [('Codex', 32.47, 'V'), (' o', 33.02)], [('Gemini CLI', 33.13, 'V')]])
p.Z(27.98, 'pop'); p.Z(30.22, 'whoosh', .4, g=.4); p.Z(31.32, 'clic'); p.Z(32.47, 'clic'); p.Z(33.13, 'clic')

# ───────── 0:34 · las empresas las están emparejando a propósito; las dos usan el mismo agente por dentro: leen, cambian, corren, Git
p = pag('05-agente', 4, '## Mismo agente')
p.tit([[('Las empresas', 34.49)], [('las están', 35.11)], [('emparejando', 35.69, 'A')]], b=37.28)
p.tit([[('las dos usan', 37.33)], [('el ', 38.12), ('mismo agente', 38.28, 'V')], [('por dentro', 39.17)]], b=45.3)
p.tit([[('con las dos', 45.35)], [('se programa', 46.04)], [('igual', 46.96, 'V')]])
for y, (txt, t0) in zip((1296, 1368, 1440, 1512), [('leen tus archivos', 39.94), ('y los van cambiando', 41.07), ('corren comandos', 42.56), ('pueden ocupar Git', 43.92)]):
    p.L(X, y, 60, [('✓ ', t0 + .3, 'v'), (txt, t0)])
p.Z(34.59, 'viento', 1.6, g=.4); p.Z(36.45, 'clic'); p.Z(38.28, 'bum', g=.8); p.Z(39.94, 'papel'); p.Z(40.14, 'papel', g=.8); p.Z(40.34, 'papel', g=.7)
p.Z(41.62, 'check'); p.Z(42.56, 'teclado'); p.Z(42.8, 'teclado', g=.7); p.Z(44.41, 'pop'); p.Z(44.6, 'pop', g=.8); p.Z(44.87, 'pop'); p.Z(46.96, 'golpe')

# ───────── 0:48 · la única diferencia: la terminal se puede automatizar — un script, sola, a cierta hora o en un servidor sin pantallas
p = pag('06-auto', 5, '## Automatizar')
p.tit([[('Y por último,', 47.80)], [('la única', 48.47)], [('diferencia', 48.92, 'A')]], b=50.25)
p.tit([[('la ', 50.29), ('terminal', 50.42, 'C')], [('se puede', 50.94)], [('automatizar', 51.39, 'V')]], b=52.45)
p.tit([[('le puedes meter', 52.49)], [('algún ', 53.10), ('script', 53.55, 'A')]], b=54.12)
p.tit([[('lo corre ', 54.15), ('sola', 54.67, 'V')], [('o a ', 54.96), ('cierta hora', 55.11, 'A')]], b=55.86)
p.tit([[('o en un ', 55.89), ('servidor', 56.32, 'C')], [('sin ', 56.88), ('pantallas', 57.20, 'R')]])
p.Z(50.42, 'pop'); p.Z(51.39, 'metal'); p.Z(53.1, 'papel'); p.Z(53.6, 'whoosh', .45, g=.4); p.Z(54.15, 'teclado'); p.Z(54.67, 'teclado', g=.8)
p.Z(55.11, 'tic'); p.Z(55.33, 'tic'); p.Z(55.56, 'clic'); p.Z(56.32, 'golpe'); p.Z(57.2, 'zumbido', .9, g=.45)

# ───────── 0:59 · la aplicación, en cambio, es más cómoda para revisar los cambios: lo ves con botones y con ventanas
p = pag('07-revisar', 6, '## Revisar cambios')
p.tit([[('Y la ', 58.78), ('aplicación', 58.90, 'A')], [('en cambio', 59.61)]], b=60.06)
p.tit([[('es más ', 60.08), ('cómoda', 60.52, 'V')], [('para revisar', 61.01)], [('los cambios', 61.61, 'V')]], b=62.3)
p.tit([[('lo ves con', 62.34)], [('botones', 62.82, 'V')], [('y con ', 63.28), ('ventanas', 63.63, 'C')]])
p.Z(58.9, 'pop'); p.Z(61.18, 'tic'); p.Z(61.42, 'tic', g=.8); p.Z(61.66, 'tic', g=.7); p.Z(62.82, 'pop'); p.Z(62.98, 'pop', g=.8)
p.Z(63.63, 'hoja'); p.Z(63.8, 'hoja', g=.8)

# ───────── 1:05 · Pero ojo: la app y la terminal sí tocan tus archivos de verdad, así que revisa lo que cambió antes de aceptarlo
p = pag('08-ojo', 7, '## Ojo')
Q = lambda t: ('> ', t, 'm')
p.L(X, L1, 120, [Q(64.68), ('Ojo', 64.83, 'M')], b=65.35)
p.tit([[Q(65.1), ('la app y la', 65.38)], [Q(65.1), ('terminal', 66.11, 'C')]], b=66.6)
p.tit([[Q(66.63), ('sí ', 66.63), ('tocan', 66.83, 'R')], [Q(66.63), ('tus archivos', 67.19)], [Q(66.63), ('de verdad', 67.88, 'R')]], b=68.8)
p.tit([[Q(68.83), ('así que', 68.83)], [Q(68.83), ('revisa', 69.11, 'A'), (' lo que', 69.57)], [Q(68.83), ('cambió', 69.92, 'A')]], b=70.3)
p.tit([[Q(70.32), ('antes de', 70.32)], [Q(70.32), ('aceptarlo', 70.76, 'V')]])
p.Z(64.68, 'alarma', .4, g=.4); p.Z(64.83, 'golpe'); p.Z(65.38, 'pop'); p.Z(66.11, 'pop'); p.Z(66.83, 'chispa', .4, g=.5); p.Z(68.01, 'golpe')
p.Z(69.11, 'whoosh', .4, g=.35); p.Z(69.92, 'tic'); p.Z(70.76, 'sello')

# ───────── 1:12 · para platicar o escribir, la web; para programar, la que más te funcione; en mi caso, la terminal
p = pag('09-cual', 8, '## ¿Cuál uso?')
p.tit([[('Para ', 72.22), ('platicar', 72.36, 'C')], [('o ', 72.77), ('escribir', 72.82, 'C')], [('la ', 73.48), ('web', 73.54, 'C'), (' es tu', 73.76)],
       [('mejor opción', 74.23, 'V')]], b=75.3)
p.tit([[('pero para', 75.35)], [('programar', 75.93, 'V')]], b=76.9)
p.tit([[('ocupa la que', 76.95)], [('más te ', 77.73), ('funciona', 78.04, 'A')], [('a ti', 78.47)]], b=78.86)
p.tit([[('en mi caso', 78.89)], [('la ', 79.69), ('terminal', 79.71, 'V')]])
p.L(0, 0, 45, [('platicar', 72.36, 'c')], anc='web', al='c', b=79.7)
p.L(0, 0, 45, [('escribir', 72.82, 'c')], anc='web2', al='c', b=79.7)
p.L(0, 0, 45, [('programar', 75.93, 'v')], anc='prog', al='c', b=79.7)
p.Z(72.36, 'pop'); p.Z(72.82, 'pop', g=.8); p.Z(74.53, 'check'); p.Z(75.93, 'pop'); p.Z(77.73, 'tic'); p.Z(78.04, 'tic', g=.8); p.Z(79.71, 'golpe')

# ───────── 1:21 · y si quieres meter temas de automatización, la terminal sería tu mejor opción
p = pag('10-automatiza', 9, '## Automatización')
p.tit([[('Y ya, si quieres', 80.86)], [('meter temas de', 81.65)], [('automatización', 82.37, 'V')]], b=83.45)
p.tit([[('la ', 83.47), ('terminal', 83.65, 'C')], [('sería tu', 84.13)], [('mejor opción', 84.64, 'V')]])
p.Z(82.37, 'metal'); p.Z(82.6, 'tic'); p.Z(83.65, 'golpe'); p.Z(84.97, 'check')

# ───────── 1:26 · Pero cuéntame, ¿tú cuál usas? Nos vemos en un próximo README
p = pag('11-cierre', 10, '## Fin')
p.tit([[('Pero ', 85.74), ('cuéntame', 85.82, 'A')], [('¿tú cuál ', 86.28), ('usas', 86.70, 'V'), ('?', 87.0)]], b=87.28)
p.tit([[('Nos vemos en', 87.31)], [('un próximo', 87.88)]])
p.L(X, L3, 120, [('README', 88.68, 'V')])
for y, (a_, b_, c_, t0) in zip((Y1, Y2, Y3), [('web', 'platicar', 'c', 85.9), ('app/terminal', 'programar', 'a', 86.15), ('terminal', 'automatizar', 'v', 86.4)]):
    p.L(X, y, 60, [(a_, t0, c_), (' -> ', t0, 'g'), (b_, t0)])
p.Z(85.82, 'pop'); p.Z(85.9, 'check'); p.Z(86.15, 'check', g=.8); p.Z(86.4, 'check', g=.7); p.Z(86.55, 'tic'); p.Z(86.82, 'tic', g=.8); p.Z(88.68, 'bum')

# ───────── portales: (glifo, tamaño, color, aparece, dura la zambullida, dónde, sonidos de la zambullida)
# dónde: 'portal' = el ancla que declara la escena; (x, y) = celda fija de texto (ese carácter ya está en pantalla y solo cambia de color).
PORTALES = [
    ('bloque', 90, VERDE, 6.7, .6, 'portal', [('teclado', 0), ('whoosh', .03, .55, .45), ('pop', 'S')]),
    ('o', 90, CIAN, 14.3, .6, (X + 9 * 54, L2), [('viento', 0, .6, .45), ('hoja', 'S')]),
    ('D', 90, CIAN, 25.95, .5, 'portal', [('zumbido', 0, .5, .4), ('clic', 'S')]),
    ('C', 90, VERDE, 33.85, .5, (X + 7 * 54, L3), [('rebobina', 0, .5, .55), ('metal', 'S')]),
    ('o', 90, VERDE, 47.05, .55, 'portal', [('riser', 0, .55, .45), ('tic', 'S')]),
    ('#', 90, VERDE, 58.0, .6, 'portal', [('whoosh', 0, .6, .45), ('gota', 'S')]),
    ('bloque', 120, VERDE, 64.0, .6, 'portal', [('clic', 0), ('whoosh', .03, .55, .45), ('golpe', 'S', None, .6)]),
    ('O', 90, MAGENTA, 71.45, .6, 'portal', [('viento', 0, .6, .45), ('pop', 'S')]),
    ('bloque', 90, AMBAR, 80.2, .55, 'portal', [('teclado', 0), ('whoosh', .03, .5, .45), ('tic', 'S')]),
    ('O', 90, AMBAR, 85.05, .55, 'portal', [('rebobina', 0, .55, .5), ('golpe', 'S', None, .6)]),
]
assert len(PORTALES) == len(PAGS) - 1
for p, (k, px, col, tp, dur, donde, son) in zip(PAGS, PORTALES):
    kw = dict(anc=donde) if donde == 'portal' else dict(x=donde[0], y=donde[1])
    G.portal(p, k, px, col, tp, dur=dur, **kw)
    tz = p.b - dur
    for q in son:
        tipo, dt = q[0], q[1]
        p.Z(p.b if dt == 'S' else tz + dt, tipo, q[2] if len(q) > 2 else None, q[3] if len(q) > 3 else None)
assert 90 <= sum(len(p.sfx) for p in PAGS) <= 130, sum(len(p.sfx) for p in PAGS)

if __name__ == '__main__':
    G.escribe(PAGS, FIN, MUNDO, dict(S=S), ids=sys.argv[1:])
