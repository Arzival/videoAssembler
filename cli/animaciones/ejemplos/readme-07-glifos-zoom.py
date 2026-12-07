"""El Readme #07 · Por qué tu IA te contesta distinto: temperatura, top-p y semilla — estilo «Glifos · Zoom».

Parte de readme-09-glifos-zoom.py con el mismo módulo (glifos_zoom.py + glifos_zoom.js, sin cambios). Textos en pantalla y
contenido de ejemplo = los ya aprobados en readme-07-escritorio-v2.py (con sus correcciones de la transcripción: Ollama,
/set parameter temperature, top-p, «tu IA», «comparar»). Hilo visual: la rifa de palabras en 3D de caracteres.
Recorrido de portales (tabla PORTALES), el carácter según el objeto:
  la IA «O» → la perilla «o» → el bulbo del termómetro «Q» → un boleto de la tómbola (bloque) → la «o» de «eso» → el cursor de
  Ollama (bloque) → la papelera «U» → el candado «n» → el modelo «D» → el reloj de cuánto piensa «O» → un cubo de las pruebas
  (bloque) → la rejilla del servidor de la API «#» → el botón de la encuesta «o».
Los cortes caen 0.03–0.04 s antes de la primera palabra de cada sección. Tiempos = readme/07/voz/voz-editada.wav (111.42 s) + cola.

Uso: python3 cli/animaciones/ejemplos/readme-07-glifos-zoom.py [ids…]
     escribe en readme/07/animaciones/: rme07-NN-nombre.html, lista.json, overlays.json y efectos.json (no captura nada).
Pista de efectos: python3 cli/efectos-reales.py ~/Documents/Videos/readme/07/animaciones/efectos.json 112.1 ~/Documents/Videos/readme/07/negro.mp4
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import glifos_zoom as G
from glifos_zoom import VERDE, AMBAR, CIAN, ROJO, MAGENTA, BLANCO

G.configura('readme', 7, sub='animaciones', pre='rme07-', estado=['README.md', '#07', 'Temperatura y semilla'])
FIN = 112.1
assert .5 < FIN - G.fin_voz() < 1.2, G.fin_voz()
S = [0, 7.6, 12.28, 20.3, 34.95, 43.95, 51.15, 56.62, 70.92, 78.73, 89.8, 94.07, 103.9, 109.32, FIN]
MUNDO = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'readme-07-glifos-zoom.js')).read()
PAGS = []
X = 72
Y1, Y2, Y3 = 1392, 1464, 1536
L1, L2, L3 = 288, 408, 528
PAL = [('azul', 60), ('gris', 20), ('nublado', 10), ('rojo', 6), ('verde', 4)]
NOMBRES = ['Nébula', 'Pixelo', 'Kodo', 'Nimbus', 'Brío']      # respuestas de ejemplo (las mismas de la versión Escritorio)


def pag(pid, i, miga):
    p = G.Pag(pid, S[i], S[i + 1], miga)
    PAGS.append(p)
    return p


# ───────── 0:00 · Le pregunté lo mismo 5 veces a mi IA y me contestó 5 cosas diferentes. Y no está fallando
p = pag('01-gancho', 0, '# Respuestas distintas')
p.tit([[('La misma', .18)], [('pregunta, ', .5), ('5 veces', 1.30, 'A')]], b=3.7)
p.tit([[('¿', 3.73), ('5', 3.73, 'V'), (' respuestas', 4.13)], [('distintas', 4.53, 'R'), ('?', 4.9)]], b=5.62)
p.tit([[('Y no está', 5.66)], [('fallando', 6.39, 'V')]])
p.L(X, Y1, 60, [('> ', .95, 'g'), ('nombre para mi app', .95)], b=5.62)
for i, n in enumerate(NOMBRES):
    p.L(0, 0, 45, [(n, [3.0, 3.3, 3.6, 3.9, 4.2][i])], anc=f'r{i}', al='c')
p.L(X, Y2, 45, [('Diagnóstico: ', 5.66, 'g'), ('sin errores', 5.85, 'v'), ('.', 5.9)])
p.L(X, Y3, 45, [('Funciona como debe.', 6.1)])
p.Z(.02, 'bum', g=.8); p.Z(.95, 'pop'); p.Z(2.04, 'pop', g=.8); p.Z(3.0, 'tic'); p.Z(3.6, 'tic'); p.Z(4.2, 'tic')
p.Z(4.53, 'golpe'); p.Z(6.39, 'check')

# ───────── 0:08 · tres cosas que deciden qué tanto cambia la respuesta
p = pag('02-tres', 1, '## 3 cosas')
p.tit([[('3', 8.44, 'V'), (' cosas', 8.68)], [('que ', 8.96), ('deciden', 9.17, 'A')]], b=9.62)
p.tit([[('¿Qué tanto', 9.66)], [('cambia', 10.28, 'C'), ('?', 10.6)]])
for y, (n, t0) in zip((Y1, Y2, Y3), [('Nébula', 10.4), ('Kodo', 10.9), ('Brío', 11.3)]):
    p.L(X, y, 60, [('› ', t0, 'v'), (n, t0)])
p.Z(8.44, 'pop'); p.Z(8.76, 'pop', g=.8); p.Z(10.28, 'whoosh', .4, g=.4); p.Z(10.9, 'tic'); p.Z(11.3, 'tic')

# ───────── 0:12 · 1. la temperatura — en 0 me contestó casi igual las 5 veces; en 1.2 todas salieron distintas
p = pag('03-temp', 2, '## 1. Temperatura')
p.tit([[('1.', 12.31, 'V'), (' La', 12.31)], [('temperatura', 13.06, 'A')]], b=14.05)
p.tit([[('En ', 14.08), ('0', 14.15, 'C'), (' vs', 16.97)], [('en ', 17.08), ('1.2', 17.25, 'R')]])
p.L(0, 0, 45, [('temp 0', 14.15, 'c')], anc='izq', al='c')
p.L(0, 0, 45, [('temp 1.2', 17.25, 'r')], anc='der', al='c')
for i in range(5):
    p.L(0, 0, 45, [('Nébula' if i < 4 else 'Nébula App', 14.6 + i * .3)], anc=f'l{i}', al='c')
    p.L(0, 0, 45, [(NOMBRES[i], 17.55 + i * .3)], anc=f'd{i}', al='c')
p.L(0, 0, 60, [('casi igual', 15.49, 'V')], anc='izqb', al='c')
p.L(0, 0, 60, [('distintas', 19.17, 'R')], anc='derb', al='c')
p.Z(14.15, 'golpe', g=.7); p.Z(14.6, 'pop'); p.Z(15.5, 'pop', g=.8); p.Z(17.25, 'riser', .9, g=.45); p.Z(17.55, 'pop'); p.Z(18.45, 'pop', g=.8)
p.Z(19.17, 'golpe')

# ───────── 0:20 · ¿por qué pasa? la IA no escoge directo: calcula qué tan probable es cada palabra y luego la sortea — una rifa
p = pag('04-sorteo', 3, '## La rifa')
p.tit([[('¿Y por qué', 20.33)], [('pasa', 20.75, 'A'), ('?', 21.0)]], b=22.3)
p.tit([[('No ', 22.37), ('escoge', 22.50, 'V')], [('directo…', 22.93)]], b=24.8)
p.tit([[('Calcula', 24.87)], [('probabilidades', 25.82, 'C')]], b=27.95)
p.tit([[('…y luego', 27.95)], [('sortea', 28.03, 'A')]], b=29.2)
p.tit([[('Como una', 29.25)], [('rifa', 30.41, 'V')]])
p.L(X, Y1, 60, [dict(x='El cielo es ', t=22.4, e='', fx='tecla'), ('azul', 28.91, 'C')], cps=27)
for i, (n, v) in enumerate(PAL):
    p.L(0, 0, 45, [(n, 25.0 + i * .25)], anc=f'b{i}', al='c', b=29.2)
    p.L(0, 0, 45, [(f'{v}%', 25.0 + i * .25, 'a')], anc=f'p{i}', al='c', b=29.2)
p.L(X, Y2, 45, [('(ilustrativo)', 26.5, 'g')], b=29.2)
p.L(X, Y2, 60, [('azul: ', 33.09, 'c'), ('12 boletos', 33.09, 'C'), (' de 20', 33.3)], a=33.09)
p.L(X, Y3, 60, [('MÁS CHANCES', 33.86, 'V')])
p.Z(22.4, 'teclado'); p.Z(22.5, 'clic'); p.Z(25.0, 'pop'); p.Z(25.5, 'pop', g=.8); p.Z(26.0, 'pop', g=.7)
p.Z(28.03, 'tic'); p.Z(28.36, 'tic'); p.Z(28.69, 'tic'); p.Z(28.91, 'golpe'); p.Z(29.25, 'metal'); p.Z(29.6, 'viento', 1.6, g=.3)
p.Z(31.88, 'pop'); p.Z(33.09, 'billete'); p.Z(33.86, 'sello')

# ───────── 0:35 · temperatura baja: casi siempre gana la favorita; alta: los boletos se reparten más — por eso va cambiando
p = pag('05-reparte', 4, '## Baja vs. alta')
p.tit([[('Temperatura', 35.23)], [('baja', 35.89, 'C')]], b=38.08)
p.tit([[('Temperatura', 38.36)], [('alta', 39.13, 'R')]], b=41.6)
p.tit([[('Por ', 41.66), ('eso', 41.71, 'V')], [('cambia', 42.17, 'A')]])
p.L(X, Y1, 45, [('casi siempre gana la favorita', 36.39, 'c')], b=39.13)
p.L(X, Y1, 45, [('los boletos se reparten', 40.38, 'r')], b=41.9)
for i, (y, k) in enumerate(zip((Y1, Y2, Y3), (0, 2, 1))):
    t0 = 41.95 + i * .3
    p.L(X, y, 45, [(f'sorteo {i + 1} ', t0, 'g'), ('› el cielo es ', t0), (PAL[k][0], t0, 'c')])
p.Z(35.89, 'hoja'); p.Z(39.13, 'hoja'); p.Z(40.38, 'whoosh', .4, g=.4); p.Z(41.95, 'tic'); p.Z(42.25, 'tic', g=.8); p.Z(42.55, 'tic', g=.7)

# ───────── 0:44 · En Ollama la temperatura la cambias con /set parameter temperature, y ahí le asignas el número
p = pag('06-ollama', 5, '## Ollama')
p.tit([[('En ', 43.99), ('Ollama', 44.02, 'V')]], b=49.1)
p.tit([[('Le asignas', 49.16)], [('el ', 49.88), ('número', 49.94, 'A')]])
XT = 90
p.L(XT, 852, 45, [('$ ollama run tu-modelo', 44.6)])
p.L(XT, 924, 45, [('>>> ', 45.7, 'g'), dict(x='/set parameter temperature', t=45.81, e='', fx='tecla'), dict(x=' 0', t=49.3, e='A', fx='tecla')],
    cps=20, cur=[45.7, 51.3], cc='v')
p.L(XT, 996, 45, [("Set parameter 'temperature' to '0'", 50.1, 'v')])
p.Z(44.6, 'teclado'); p.Z(45.81, 'teclado'); p.Z(46.5, 'teclado', g=.8); p.Z(49.3, 'teclado'); p.Z(49.94, 'pop'); p.Z(50.1, 'check')

# ───────── 0:51 · 2. top-p: saca de la rifa las palabras menos probables
p = pag('07-topp', 6, '## 2. Top-p')
p.tit([[('2.', 51.18, 'V'), (' Top-p', 52.61, 'A')]], b=53.2)
p.tit([[('Fuera las', 53.26)], [('menos probables', 55.21, 'R')]])
FUERA = {3: 53.9, 4: 54.55}
for i, (n, v) in enumerate(PAL):
    p.L(0, 0, 45, [(n, S[6])], anc=f'b{i}', al='c', b=FUERA.get(i))
    p.L(0, 0, 45, [(f'{v}%', S[6], 'a')], anc=f'p{i}', al='c', b=FUERA.get(i))
p.L(X, Y1, 45, [('(top-p 0.9, ejemplo)', 52.61, 'g')])
p.L(X, Y2, 45, [('se quedan: ', 55.0, 'g'), ('90 %', 55.0, 'v')])
p.L(X, Y3, 60, [('quedan las más probables ', 55.55, 'v'), ('✓', 55.8, 'v')])
p.Z(52.61, 'metal'); p.Z(53.9, 'whoosh', .45, g=.4); p.Z(54.35, 'papel'); p.Z(54.55, 'whoosh', .45, g=.4); p.Z(55.0, 'papel'); p.Z(55.8, 'check')

# ───────── 0:57 · 3. la semilla o seed: si la fijas, el sorteo sale igual; yo la fijé: 5 veces, idénticas
p = pag('08-seed', 7, '## 3. Semilla')
p.tit([[('3.', 56.86, 'V'), (' La', 58.18)], [('semilla', 58.35, 'A'), (' (seed)', 59.23)]], b=60.1)
p.tit([[('Fíjala: sale', 60.17)], [('igual', 62.08, 'V')]], b=63.55)
p.tit([[('5 veces:', 63.61)], [('idénticas', 68.29, 'V')]])
p.L(X, Y1, 60, [('seed ', 59.3, 'g'), dict(x='42', t=59.3, e='A', fx='tecla')], cps=8, b=64.5)
p.L(X, Y2, 45, [('(número de ejemplo)', 59.6, 'g')], b=61.1)
p.L(X, Y2, 45, [('sorteo con seed 42 -> ', 61.18, 'g'), ('azul ', 61.18, 'c'), ('azul ', 61.74, 'c'), ('azul', 62.08, 'c')], a=61.18, b=64.5)
for i in range(5):
    p.L(0, 0, 45, [('Nébula', 64.6 + i * .3)], anc=f'n{i}', al='c')
p.L(X, 1416, 90, [('IDÉNTICAS', 68.9, 'V')])
p.Z(57.3, 'tic'); p.Z(57.9, 'tic', g=.8); p.Z(59.3, 'teclado'); p.Z(60.41, 'metal'); p.Z(60.5, 'clic')
p.Z(61.18, 'billete'); p.Z(61.74, 'billete', g=.8); p.Z(62.08, 'billete', g=.7); p.Z(64.6, 'pop'); p.Z(65.5, 'pop', g=.8)
p.Z(68.29, 'check'); p.Z(68.9, 'sello')

# ───────── 1:11 · gracias a este sorteo parece que nerfearon a tu modelo: da la sensación de que lo hicieron más tonto
p = pag('09-nerf', 8, '## ¿Lo nerfearon?')
p.tit([[('Gracias a', 71.20)], [('este ', 71.87), ('sorteo', 72.20, 'A'), ('…', 72.6)]], b=73.5)
p.tit([[('¿Lo', 73.55)], [('nerfearon', 73.73, 'R'), ('?', 74.2)]], b=75.45)
p.tit([[('¿Más', 75.5)], [('tonto', 77.87, 'R'), ('?', 78.1)]])
p.L(0, 0, 45, [('tu modelo', 71.6)], anc='modelo', al='c')
p.L(0, 0, 45, [('qué tan listo se siente ', 71.6, 'g'), dict(x=dict(k=[[75.97, 100], [77.57, 55, 'o']], suf=' %'), t=71.6, e='r')], anc='medidor', al='c')
p.L(X, Y2, 45, [('Da la ', 75.51), ('sensación', 75.97, 'A'), (' de que', 76.69)])
p.L(X, Y3, 45, [('lo hicieron ', 77.11), ('más tonto', 77.58, 'R'), ('.', 77.9)])
p.Z(72.2, 'tic'); p.Z(73.73, 'golpe'); p.Z(75.97, 'rebobina', .9, g=.5); p.Z(77.87, 'golpe', g=.7)

# ───────── 1:19 · a veces el modelo es el mismo; la empresa cambia el sorteo, las instrucciones escondidas, cuánto piensa
p = pag('10-mismo', 9, '## El mismo modelo')
p.tit([[('El modelo', 79.57)], [('es el ', 80.10), ('mismo', 80.50, 'V')]], b=81.25)
p.tit([[('Cambia', 81.31)], [('el ', 83.33), ('sorteo', 83.69, 'A'), ('…', 84.0)]], b=84.58)
p.tit([[('…y lo que', 84.63)], [('no ves', 85.37, 'R')]])
p.L(0, 0, 45, [('ayer', S[9], 'g')], anc='ay', al='c')
p.L(0, 0, 45, [('hoy', 79.27, 'g')], anc='hoy', al='c')
p.L(0, 0, 45, [('mismo modelo ', 80.5, 'v'), ('✓', 80.7, 'v')], anc='ig', al='c')
p.L(0, 0, 45, [('lo que la empresa puede cambiar', 81.44, 'g')], anc='emp', al='c')
p.L(X, Y1, 45, [('· ', 81.9, 'a'), ('el sorteo', 81.9)])
p.L(X, Y2, 45, [('· ', 84.76, 'a'), ('instrucciones ', 84.76), ('escondidas', 85.37, 'r')])
p.L(X, Y3, 45, [('· ', 87.01, 'a'), ('cuánto piensa antes de contestar', 87.01)])
p.Z(79.27, 'pop'); p.Z(79.57, 'golpe', g=.7); p.Z(80.5, 'check'); p.Z(81.9, 'billete'); p.Z(82.67, 'whoosh', .4, g=.35); p.Z(84.76, 'papel')
p.Z(86.73, 'tic'); p.Z(87.43, 'rebobina', .6, g=.45)

# ───────── 1:30 · con pocas pruebas es muy fácil confundir la suerte con un cambio real
p = pag('11-pruebas', 10, '## Suerte o cambio')
p.tit([[('¿Suerte o', 89.83)], [('cambio real', 92.66, 'R'), ('?', 93.1)]])
p.L(0, 0, 45, [('Pocas pruebas', 90.0, 'g')], anc='pocas', al='c')
p.L(0, 0, 45, [('Muchas pruebas', 91.2, 'g')], anc='muchas', al='c')
p.L(0, 0, 60, [('era suerte', 92.05, 'V')], anc='suerte', al='c')
p.L(X, Y1, 45, [('«¡lo hicieron más tonto!»', 91.0, 'r')])
p.L(X, Y2, 45, [('Con pocas pruebas, la ', 92.5), ('suerte', 92.5, 'A')])
p.L(X, Y3, 45, [('parece un ', 92.5), ('cambio real', 92.5, 'R'), ('.', 92.6)])
p.Z(90.6, 'pop'); p.Z(91.4, 'pop', g=.8); p.Z(92.05, 'check'); p.Z(92.5, 'tic')

# ───────── 1:34 · ojo: temperatura 0 no garantiza la misma respuesta en las APIs grandes; si vas a comparar, repite la pregunta
p = pag('12-ojo', 11, '## Ojo')
Q = lambda t: ('> ', t, 'm')
p.L(X, L1, 120, [Q(94.11), ('Ojo:', 94.32, 'M')], b=95.95)
p.L(X, 432, 90, [Q(94.11), ('temperatura 0', 94.80)], b=95.95)
p.tit([[Q(95.98), ('No ', 95.98), ('garantiza', 95.98, 'R')], [Q(95.98), ('lo mismo', 96.86)]], b=99.4)
p.tit([[Q(99.44), ('Para comparar:', 100.25)], [Q(99.44), ('repite', 100.87, 'V')]])
p.L(X, Y1, 45, [('POST /api — temperature: 0', 95.2, 'c')], b=99.6)
p.L(0, 0, 45, [('API grande', 98.27, 'c')], anc='api', al='c', b=99.6)
p.L(0, 0, 45, [('#1 › Nébula', 96.6)], anc='r1', al='c', b=99.45)
p.L(0, 0, 45, [('#2 › Nébula Studio', 97.0)], anc='r2', al='c', b=99.45)
p.L(X, Y2, 60, [('✗ ', 97.21, 'r'), ('no salió igual', 97.21, 'r')], b=99.6)
for i in range(5):
    p.L(0, -24, 45, [(f'misma pregunta · intento {i + 1}', 100.87 + i * .12)], anc=f'c{i}')
p.L(X, Y3, 60, [('varias veces ', 102.13), ('✓', 102.5, 'v')])
p.Z(94.11, 'alarma', .4, g=.4); p.Z(94.32, 'golpe'); p.Z(96.6, 'pop'); p.Z(97.0, 'pop', g=.8); p.Z(97.21, 'tachon'); p.Z(99.6, 'whoosh', .5, g=.4)
p.Z(100.87, 'pop'); p.Z(101.3, 'check'); p.Z(102.5, 'golpe', g=.6)

# ───────── 1:44 · cuéntame: ¿ya te pasó que tu IA te contesta distinto y sentiste que se volvió más tonta?
p = pag('13-turno', 12, '## Tu turno')
p.tit([[('Pero ', 103.94), ('cuéntame', 104.09, 'A')]], b=104.7)
p.tit([[('¿Tu IA te', 104.75)], [('contesta ', 106.09), ('distinto', 106.57, 'V'), ('?', 106.9)]])
for i, o in enumerate(['Sí, me pasó', 'Se volvió más tonta', 'Nunca']):
    p.L(0, -36, 60, [(o, 105.2 + i * .12)], anc=f'f{i}')
p.L(X, Y2, 60, [('cuéntame en los comentarios', 104.1)])
p.Z(104.09, 'pop'); p.Z(105.2, 'hoja'); p.Z(106.6, 'tic'); p.Z(107.2, 'tic'); p.Z(107.9, 'tic'); p.Z(108.5, 'tic')

# ───────── cierre · Nos vemos en un próximo README — temperatura, top-p, semilla
p = pag('14-cierre', 13, '## Fin')
p.tit([[('Nos vemos en', 109.36)], [('un próximo', 110.02)]])
p.L(X, L3, 120, [('README', 110.77, 'V')])
for i, n in enumerate(['temperatura', 'top-p', 'semilla']):
    p.L(0, 0, 45, [(n, 109.6 + i * .12)], anc=f'k{i}', al='c')
p.Z(109.6, 'check'); p.Z(109.84, 'check', g=.8); p.Z(110.77, 'bum')

# ───────── portales: (glifo, tamaño, color, aparece, dura la zambullida, dónde, sonidos de la zambullida)
PORTALES = [
    ('O', 90, VERDE, 6.85, .6, 'portal', [('zumbido', 0, .6, .45), ('pop', 'S')]),
    ('o', 90, BLANCO, 11.6, .55, 'portal', [('rebobina', 0, .55, .55), ('clic', 'S')]),
    ('Q', 90, ROJO, 19.6, .6, 'portal', [('riser', 0, .6, .45), ('golpe', 'S', None, .6)]),
    ('bloque', 90, CIAN, 34.2, .6, 'portal', [('whoosh', 0, .6, .45), ('papel', 'S')]),
    ('o', 90, VERDE, 43.3, .55, (X + 6 * 54, L1), [('viento', 0, .55, .45), ('pop', 'S')]),
    ('bloque', 45, VERDE, 50.5, .55, (XT + 32 * 27, 924), [('teclado', 0), ('whoosh', .03, .5, .45), ('tic', 'S')]),
    ('U', 90, BLANCO, 56.0, .55, 'portal', [('rebobina', 0, .55, .5), ('metal', 'S')]),
    ('n', 90, AMBAR, 70.3, .55, 'portal', [('clic', 0), ('whoosh', .03, .5, .45), ('golpe', 'S', None, .6)]),
    ('D', 90, MAGENTA, 78.1, .55, 'portal', [('riser', 0, .55, .45), ('pop', 'S')]),
    ('O', 90, AMBAR, 89.1, .55, 'portal', [('tic', 0), ('viento', .03, .5, .4), ('gota', 'S')]),
    ('bloque', 60, VERDE, 93.45, .55, 'portal', [('whoosh', 0, .55, .45), ('tic', 'S')]),
    ('#', 90, VERDE, 103.2, .55, 'portal', [('zumbido', 0, .55, .4), ('pop', 'S')]),
    ('o', 90, VERDE, 108.7, .55, 'portal', [('teclado', 0), ('whoosh', .03, .5, .45), ('golpe', 'S', None, .6)]),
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
