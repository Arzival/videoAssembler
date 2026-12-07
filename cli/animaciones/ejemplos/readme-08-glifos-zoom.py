"""El Readme #08 · Tareas programadas con systemd — tercera propuesta, «Glifos · Zoom» (glifos_zoom.py + glifos_zoom.js).

El mundo de caracteres de «Glifos» (mismas escenas, mismos textos ya sincronizados con la voz) con las transiciones de «Zoom»:
nunca hay corte. Al final de cada sección un detalle de la escena se vuelve UN carácter grande y la cámara se zambulle en él; la
sección siguiente vive en su hueco. Recorrido de portales (tabla PORTALES abajo):
  LED del servidor «O» → cursor junto a «tu servidor» → eje del reloj «tú» «O» → aro de «cada cierto tiempo» «O» → quinta ranura
  del cron (bloque) → la «O» de «OnCalendar» → reloj de los míos «O» → cursor de journalctl → botón de encendido «O» → la tarea
  rearmada (bloque) → engrane de la ejecución que corre «O» → node, al final de la ruta «O» → (la cámara se ALEJA: una máquina
  entre muchas) reloj del programador central «O» → cursor de «¿tu idea?».
Los cortes caen justo antes de la primera palabra de cada sección: la zambullida ocupa el silencio previo.

Uso: python3 cli/animaciones/ejemplos/readme-08-glifos-zoom.py [ids…]
     escribe en readme/08/glifos-zoom/: rme8gz-NN-nombre.html, lista.json, overlays.json y efectos.json (no captura nada).
Pista de efectos: python3 cli/efectos-reales.py ~/Documents/Videos/readme/08/glifos-zoom/efectos.json 108.6 ~/Documents/Videos/readme/08/negro-glifos-zoom.mp4
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import glifos_zoom as G
from glifos_zoom import VERDE, AMBAR, CIAN, ROJO, MAGENTA, BLANCO

G.configura('readme', 8, sub='glifos-zoom', pre='rme8gz-', estado=['README.md', '#08', 'Tareas programadas'])
FIN = 108.6
assert .5 < FIN - G.fin_voz() < 1.2, G.fin_voz()
# cortes de sección: 0.03–0.07 s antes de la primera palabra de cada sección (la zambullida ocupa el silencio anterior)
S = [0, 5.25, 11.5, 19.95, 27.25, 35.15, 44.8, 53.5, 56.93, 64.27, 71.45, 80.63, 93.0, 102.3, 105.9, FIN]
MUNDO = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'readme-08-glifos-zoom.js')).read()
PAGS = []
X = 72                      # margen izquierdo del texto
Y1, Y2, Y3 = 1392, 1464, 1536   # renglones de la «terminal» de abajo (60 px)


def pag(pid, i, miga):
    p = G.Pag(pid, S[i], S[i + 1], miga)
    PAGS.append(p)
    return p


# ───────── 0:00 · Mi servidor ejecuta dos tareas solo cada noche y yo ni lo toco
p = pag('01-gancho', 0, '# Tareas programadas')
p.tit([[('Mi ', .14), ('servidor', .29)], [('ejecuta ', .84), ('2 tareas', 1.53, 'V')], [('solo, ', 2.33), ('cada ', 2.50), ('noche', 2.86, 'A')]], b=3.46)
p.tit([[('y yo ', 3.52), ('ni lo', 3.73)]])
p.L(X, 408, 120, [('toco', 4.25, 'V')])
p.cmd('systemctl list-timers', X, Y1, t=.35, hasta=1.5)
p.L(X, Y2, 60, [('20:30 ', 1.53, 'a'), ('ideas.timer ', 1.53), ('✓', 1.8, 'v')])
p.L(X, Y3, 60, [('22:00 ', 2.86, 'a'), ('noche.timer ', 2.86), ('✓', 3.1, 'v')])
p.Z(.02, 'bum', g=.8); p.teclas(.35, 21); p.Z(1.53, 'pop'); p.Z(1.8, 'check'); 
p.Z(2.86, 'golpe', g=.6); p.Z(4.25, 'bum')

# ───────── 0:05 · para que el tuyo haga lo mismo hay tres cosas que cuidar; la primera, la zona horaria de tu servidor
p = pag('02-tres', 1, '## 3 cosas que cuidar')
p.tit([[('Para que el ', 5.28), ('tuyo', 5.70, 'A')], [('haga lo ', 5.92), ('mismo', 6.25, 'V')]], b=6.5)
p.tit([[('3', 6.70, 'V'), (' cosas', 6.93)], [('que ', 7.26), ('cuidar', 7.44)]], b=7.82)
p.tit([[('1.', 7.95, 'V'), (' revisar la', 8.59)], [('zona ', 9.26, 'A'), ('horaria', 9.62, 'A')], [('de tu ', 9.98), ('servidor', 10.37)]])
p.L(0, 0, 45, [('el tuyo', 5.70, 'A')], anc='tuyo', al='c', b=7.9)
for i, (n, t0) in enumerate([('1. zona horaria', 6.70), ('2. que no se encimen', 6.85), ('3. variables de entorno', 7.0)]):
    p.L(X, Y1 + 72 * i, 60, [(n, t0, '', 7.95, 'V' if i == 0 else 'g')])
p.Z(5.70, 'pop'); p.Z(6.25, 'clic'); p.Z(6.70, 'golpe'); p.Z(7.95, 'clic')
p.Z(8.59, 'pop'); p.Z(9.26, 'golpe', g=.7)

# ───────── 0:11 · con timedatectl · si está en otra zona, tu tarea corre a otra hora y ni te enteras
p = pag('03-zona', 2, '## 1. Zona horaria')
p.tit([[('Revisa con', 11.56)], [('timedatectl', 11.96, 'V')]], b=13.85)
p.cmd('timedatectl', X, 1320, t=11.96, b=14.15, cps=22)
p.L(X, Y1, 60, [('Local time: ', 12.8), ('04:00 UTC', 12.8, 'a')], b=14.15)
p.L(X, Y2, 60, [('Time zone: ', 12.95), ('UTC (+0000)', 12.95, 'a')], b=14.15)
p.tit([[('¿Otra ', 14.74), ('zona', 14.99, 'R'), ('?', 15.24)], [('= otra ', 16.85), ('hora', 17.18, 'R')]], b=17.42)
p.tit([[('y tú ', 17.48), ('ni te vas', 17.94)], [('a ', 18.66), ('enterar', 18.76, 'R')]])
p.L(0, 0, 45, [('tú', 14.2, 'v', 17.94, 'g')], anc='ctu', al='c')
p.L(0, 48, 90, [('22:00', 14.2, '', 17.94, 'g')], anc='ctu', al='c')
p.L(0, 0, 45, [('servidor', 14.32, 'g', 14.99, 'r')], anc='csv', al='c')
p.L(0, 48, 90, [dict(x=dict(k=[[14.99, 1320], [15.9, 1680]], f='hm'), t=14.32, e='', t2=14.99, e2='r')], anc='csv', al='c')
p.L(54, Y2, 60, [('tu tarea corrió a las ', 16.46), ('04:00', 16.85, 'R')])
p.L(54, Y3, 60, [('notificaciones: ', 17.94, 'g'), ('ninguna', 18.3, 'A')])
p.teclas(11.96, 11, 22); p.Z(14.2, 'pop')
p.Z(14.99, 'rebobina', .9, g=.7); p.Z(16.46, 'golpe'); p.Z(16.85, 'tachon'); p.Z(17.94, 'apagon', g=.6)

# ───────── 0:20 · una tarea programada: un comando que el sistema corre solo, a cierta hora o cada cierto tiempo
p = pag('04-tarea', 3, '## Qué es')
p.tit([[('Tarea ', 20.14), ('programada', 20.56, 'V')], [('= un ', 21.37), ('comando', 21.51, 'A')]], b=24.7)
p.cmd('respaldo.sh', X, 1224, t=21.51, b=24.7, px=90, cps=20)
p.L(X, 1368, 60, [('lo corre el ', 22.32), ('sistema', 22.42, 'V')], b=24.7)
p.L(X, 1440, 60, [('por sí solo ', 23.39), ('✓', 23.73, 'v')], b=24.7)
p.tit([[('a cierta ', 24.76), ('hora', 25.28, 'A')], [('o cada cierto', 25.58)], [('tiempo', 26.27, 'V')]])
p.L(0, 0, 45, [('a cierta hora', 24.76)], anc='rel', al='c')
p.L(0, 48, 90, [('22:00', 25.28, 'A')], anc='rel', al='c')
p.L(0, 0, 45, [('cada cierto tiempo', 25.73)], anc='laz', al='c')
p.L(0, 60, 60, [('corrida ', 25.9), dict(x=dict(k=[[25.9, 1], [26.24, 1], [26.25, 2], [26.59, 2], [26.6, 3]]), t=25.9, e='V')], anc='laz', al='c')
p.Z(20.56, 'metal', g=.6); p.teclas(21.51, 11, 20); p.Z(22.42, 'zumbido', 1.3, g=.5); p.Z(23.73, 'check')
p.Z(24.76, 'pop'); p.Z(25.73, 'pop'); p.Z(25.9, 'tic'); p.Z(26.6, 'tic')

# ───────── 0:27 · la forma clásica: cron · cinco campos (minuto, hora, día, mes, día de la semana)
p = pag('05-cron', 4, '## cron')
T_C = [31.24, 31.85, 32.50, 33.26, 33.75]
VALS, LAB = ['0', '22', '*', '*', '*'], ['minuto', 'hora', 'día', 'mes', 'día de la semana']
p.tit([[('La forma ', 27.29), ('clásica', 27.84, 'A')], [('es ', 28.46), ('cron', 29.39, 'V')]], b=29.85)
p.tit([[('le das ', 29.88), ('5', 30.17, 'V'), (' campos', 30.55)]])
p.cmd('crontab -e', X, 1344, t=27.85, cps=22, hasta=29.3)
p.L(X, 1416, 45, [('# m h dom mon dow comando', 28.6, 'g')])
p.L(X, 1464, 45, [s for i, v in enumerate(VALS) for s in ((v, 28.69, 'a', T_C[i], 'A', T_C[i + 1] if i < 4 else 34.9, 'a'), (' ', 28.69))] + [('/home/armando/tarea.sh', 28.69)])
for i, v in enumerate(VALS):
    fin = T_C[i + 1] if i < 4 else None
    p.L(0, -60, 90, [(v, T_C[i], 'B', fin or 1e6, 'a')], anc=f'v{i}', al='c')
    p.L(540, 1212, 90, [(LAB[i], T_C[i], 'V')], al='c', b=fin)
p.teclas(27.85, 10, 22); p.Z(29.02, 'alarma', .4, g=.4); p.Z(29.39, 'golpe'); p.Z(30.17, 'golpe')
for t_ in T_C:
    p.Z(t_, 'clic')

# ───────── 0:35 · yo ocupo los temporizadores de systemd · dos archivos: .timer = cuándo, .service = qué
p = pag('06-systemd', 5, '## systemd')
p.tit([[('Yo ocupo', 35.39)], [('temporizadores', 36.39, 'A')], [('de ', 37.42), ('systemd', 37.68, 'V')]], b=39.36)
p.tit([[('2', 39.39, 'V'), (' archivos', 39.64)], [('.timer', 40.62, 'a', 40.97, 'A'), (' = ', 41.41), ('cuándo', 41.71)], [('.service', 42.45, 'v', 42.92, 'V'), (' = ', 43.43), ('qué', 43.75)]])
p.L(0, 0, 45, [('ideas.timer', 39.64, 'A')], anc='pt', al='c')
p.L(0, 0, 45, [('ideas.service', 39.85, 'V')], anc='ps', al='c')
p.L(X, 1320, 45, [('[Timer]', 40.4, 'g')])
p.L(X, 1368, 60, [('OnCalendar=', 40.97), ('*-*-* 20:30', 41.41, 'a', 41.71, 'A')])
p.L(X, 1464, 45, [('[Service]', 42.29, 'g')])
p.L(X, 1512, 45, [('ExecStart=', 42.92), ('/home/armando/ideas.sh', 43.43, 'v', 43.75, 'V')])
p.Z(36.39, 'pop'); p.Z(37.68, 'golpe'); p.Z(39.39, 'whoosh', .4, g=.5); p.Z(39.64, 'whoosh', .4, g=.5); 
p.Z(41.71, 'sello'); p.Z(43.75, 'sello'); p.Z(44.08, 'metal')

# ───────── 0:45 · aquí están los míos: uno todos los días a las 10 de la noche; el otro prepara ideas a las 8 y media
p = pag('07-mios', 6, '## Los míos')
p.tit([[('Aquí están', 44.86)], [('los ', 45.35), ('míos', 45.51, 'V')]], b=46.06)
p.tit([[('uno: ', 46.11), ('todos', 46.52)], [('los días', 46.87)], [('10', 47.66, 'A'), (' de la noche', 48.04)]], b=48.62)
p.tit([[('el otro: ', 48.77), ('ideas', 50.08, 'C')], [('para estos videos', 50.41)], [('a las ', 51.67), ('8 y media', 51.95, 'C')]])
p.L(X, 1296, 90, [('noche.timer ', 46.11), ('22:00', 47.66, 'A')])
p.L(X, 1416, 90, [('ideas.timer ', 48.77), ('20:30', 51.95, 'C')])
p.Z(46.52, 'tic'); p.Z(47.43, 'rebobina', .5, g=.6); p.Z(47.66, 'golpe')
p.Z(50.08, 'papel'); p.Z(50.41, 'papel'); p.Z(50.73, 'papel'); p.Z(51.62, 'rebobina', .55, g=.6); p.Z(51.95, 'golpe')

# ───────── 0:53 · todo queda registrado en el journalctl
p = pag('08-journal', 7, '## journalctl')
p.tit([[('Todo queda', 53.57)], [('registrado', 54.34, 'V')]])
LOG = [('nov 08 20:30', 'ideas.sh: 3 ideas'), ('nov 08 22:00', 'noche.sh: listo'), ('nov 09 20:30', 'ideas.sh: 3 ideas'), ('nov 09 22:00', 'noche.sh: listo'),
       ('nov 10 20:30', 'ideas.sh: 3 ideas'), ('nov 10 22:00', 'noche.sh: listo')]
for i, (d, m) in enumerate(LOG):
    t0 = 54.4 + i * .2
    p.L(X, 1176 + 48 * i, 45, [(d + ' ', t0, 'c'), (m + ' ', t0), ('✓', t0 + .12, 'v')], rev=0)
    if i % 2 == 0:
        p.Z(t0, 'tic', g=.8)
p.cmd('journalctl -u ideas -u noche', X, 1104, t=55.6, px=45, cps=40)
p.L(X, 1488, 60, [dict(x=dict(k=[[54.4, 0], [55.5, 6, 'l']]), t=54.4, e='V'), (' entradas en el registro', 54.4)])
p.Z(54.34, 'papel'); p.teclas(55.6, 12, 40)

# ───────── 0:57 · si la máquina estaba apagada, Persistent hace que corra lo que se perdió al encenderla
p = pag('09-persistent', 8, '## Persistent')
p.tit([[('¿Y si estaba', 57.01)], [('apagada', 58.12, 'R'), ('?', 58.3)]], b=58.62)
p.tit([[('la opción', 58.83)], [('Persistent', 59.48, 'A')]], b=60.42)
p.tit([[('corre lo que', 60.82)], [('se ', 61.56), ('perdió', 61.72, 'A')]], b=62.33)
p.tit([[('al ', 62.39), ('encenderla', 63.01, 'V')]])
p.L(0, -24, 45, [('20:30 ideas.timer', 57.2, 'c', 58.3, 'r', 60.82, 'a')], anc='ta', b=63.0)
p.L(0, 24, 45, [('perdida ✗', 58.45, 'R')], anc='ta', b=60.8)
p.L(0, 24, 45, [('pendiente', 60.82, 'A')], anc='ta', b=63.0)
p.L(0, -24, 45, [('corre lo pendiente ', 63.05, 'v'), ('✓', 63.3, 'v')], anc='ta')
p.L(X, Y1, 45, [('[Timer]', 59.27, 'g')])
p.L(X, 1440, 60, [('OnCalendar=*-*-* 20:30', 59.27)])
p.L(X, 1512, 60, [('Persistent=true', 59.48, 'A')], fx='tecla', cps=30)
p.Z(58.12, 'apagon'); p.Z(58.45, 'tachon'); p.Z(58.75, 'golpe', g=.6); p.teclas(59.48, 12); p.Z(60.82, 'riser', .88, g=.45)
p.Z(62.85, 'clic'); p.Z(63.01, 'enciende'); p.Z(63.3, 'check')

# ───────── 1:04 · si algo falla, systemd-run para que se vuelva a intentar en una hora
p = pag('10-reintento', 9, '## Reintentos')
p.tit([[('Si algo', 64.60)], [('falla', 65.14, 'R')]], b=65.72)
p.tit([[('uso', 65.78)], [('systemd-run', 66.24, 'V')]], b=67.98)
p.tit([[('se vuelve a', 68.47)], [('intentar', 69.20, 'A')], [('en ', 69.87), ('1 hora', 70.03, 'V')]])
p.L(0, -24, 45, [('noche.service', 64.25, 'v')], anc='cu', al='c', b=65.14)
p.L(X, 1296, 60, [('noche.service ', 65.14, 'r'), ('falló', 65.3, 'R')], b=68.0)
p.cmd('systemd-run --on-active=1h', X, Y1, t=66.24, px=45, cps=34, hasta=68.0)
p.L(X, 1440, 45, [('  /home/armando/noche.sh', 66.95)])
p.L(X, 1488, 45, [('Running timer as unit: run-r1.timer', 67.6, 'c')])
p.L(0, -60, 90, [dict(x=dict(k=[[69.2, 1320], [70.2, 1380, 'l']], f='hm'), t=68.47, e='', t2=70.28, e2='V')], anc='rl')
p.L(X, 1560, 45, [('23:00 segundo intento ', 70.28), ('✓', 70.45, 'v')])
p.Z(65.14, 'vidrio'); p.teclas(66.24, 26, 34); p.Z(68.07, 'rebobina', .95, g=.6)
p.Z(69.2, 'tic'); p.Z(69.86, 'tic'); p.Z(70.28, 'golpe'); p.Z(70.45, 'check')

# ───────── 1:11 · que tus dos ejecuciones no se encimen · con systemd, si una sigue corriendo no inicia la otra
p = pag('11-encimen', 10, '## 2. Sin encimarse')
p.tit([[('2.', 71.53, 'V'), (' cuida que', 72.07)]], b=72.76)
p.tit([[('tus 2 ejecuciones', 72.80)], [('no se ', 74.06), ('encimen', 74.37, 'R')]], b=75.0)
p.tit([[('Con ', 75.26), ('systemd', 75.26, 'V')], [('no te preocupas', 75.93)]], b=77.2)
p.tit([[('si una sigue', 77.40)], [('corriendo', 77.92, 'V')], [('no', 78.66, 'R'), (' inicia la otra', 78.86)]])
p.L(0, -48, 45, [('ejecución 1', 72.8, 'v', 74.37, 'r')], anc='e1', al='c', b=75.05)
p.L(0, -48, 45, [('ejecución 2', 73.4, 'a', 74.37, 'r')], anc='e2', al='c', b=75.05)
p.L(X, Y1, 45, [('✗ ', 74.37, 'r'), ('las dos a la vez sobre lo mismo', 74.37, 'r')], b=75.05)
p.L(0, -48, 45, [('ejecución 1', 75.45, 'v')], anc='e1', al='c', a=75.45)
p.L(0, -48, 45, [('ejecución 2', 77.40, 'a', 78.66, 'g')], anc='e2', al='c', a=77.40)
p.L(0, -72, 60, [('systemd', 75.26, 'V')], anc='pu', al='c')
p.L(X, Y1, 45, [('ya está corriendo: ', 78.86, 'c'), ('no inicia la otra', 78.86, 'c')])
p.Z(71.53, 'golpe', g=.8); p.Z(72.7, 'whoosh', .5, g=.4); p.Z(73.3, 'whoosh', .6, g=.5); p.Z(74.37, 'metal'); 
p.Z(75.26, 'pop'); p.Z(75.8, 'zumbido', 1.6, g=.4); p.Z(77.40, 'whoosh', .6, g=.4); p.Z(78.66, 'metal'); p.Z(78.76, 'golpe')

# ───────── 1:21 · tu tarea no tiene tus variables de entorno · a mano sí y sola no · usa rutas completas
p = pag('12-entorno', 11, '## 3. Entorno')
p.tit([[('3.', 80.7, 'V'), (' tu tarea', 81.39)], [('no tiene las', 81.82)]], b=82.38)
p.tit([[('variables', 82.42, 'A')], [('de entorno', 82.96, 'A')], [('de tu terminal', 84.25)]], b=85.4)
p.tit([[('si ', 85.91), ('a mano ', 86.07), ('sí', 86.48, 'V')], [('y sola ', 87.39), ('no', 87.80, 'R')]], b=89.76)
p.tit([[('así que ', 89.81), ('mejor usa', 90.40)], [('rutas ', 90.93), ('completas', 91.30, 'V')]])
p.L(0, -24, 45, [('tu tarea', 81.58, 'A')], anc='td', al='c', b=89.8)
p.L(0, -24, 45, [('tu terminal', 83.71, 'C')], anc='ti', al='c', b=89.8)
for i, r in enumerate(['/bin', '/usr/bin']):
    p.L(0, -24, 45, [(r, 82.42 + i * .2 + .1)], anc=f'd{i}', al='c', b=89.8)
for i, r in enumerate(['/bin', '/usr/bin', '/usr/local/bin', '$HOME/.local/bin']):
    p.L(0, -24, 45, [(r, 83.95 + i * .13 + .1)], anc=f'i{i}', al='c', b=89.8)
p.L(X, 1368, 45, [('a mano: node script.js ', 86.07), ('✓', 86.48, 'v')], b=89.8)
p.L(X, 1416, 45, [('sola:   node script.js ', 87.60), ('✗', 87.80, 'r')], b=89.8)
p.L(X, 1464, 45, [('node: command not found', 87.85, 'r')], b=89.8)
p.L(X, Y3, 60, [('casi siempre ', 88.16), ('es por eso', 89.02, 'A')], b=89.8)
p.L(0, -36, 60, [('/usr/bin/node', 90.93, 'V')], anc='pu', al='c')
p.L(X, 1368, 45, [dict(x='ExecStart=node script.js', t=89.95, e='g', tach=90.5)])
p.L(X, 1416, 45, [('ExecStart=/usr/bin/node', 90.93, 'v')])
p.L(X, 1464, 45, [('  /home/armando/script.js', 91.0, 'v')])
p.L(X, Y3, 60, [('✓ ', 91.3, 'v'), ('funciona sola', 91.3)])
p.Z(80.7, 'golpe', g=.8); p.Z(81.39, 'pop'); p.Z(82.42, 'pop'); p.Z(83.95, 'pop'); p.Z(86.48, 'check'); p.Z(87.8, 'tachon')
p.Z(89.46, 'golpe'); p.Z(90.5, 'tachon'); p.Z(90.93, 'tic'); p.Z(91.23, 'tic'); p.Z(91.3, 'check')

# ───────── 1:33 · ojo: perfecto para una sola máquina; con varios servidores, un programador central
p = pag('13-central', 12, '## Ojo')
Q = lambda t: ('> ', t, 'm')
p.L(X, 288, 120, [Q(93.05), ('Ojo', 93.23, 'M')], b=93.9)
p.tit([[Q(93.95), ('perfecto para', 94.11)], [Q(93.95), ('1', 94.92, 'V'), (' sola máquina', 95.14)]], b=97.12)
p.tit([[Q(97.16), ('¿varios', 97.22)], [Q(97.16), ('servidores', 97.57, 'A'), ('?', 97.9)]], b=99.35)
p.tit([[Q(99.4), ('programador', 100.32)], [Q(99.4), ('central', 100.99, 'V')]])
for i, t0 in enumerate([94.11, 97.22, 97.4, 97.57, 97.75]):
    p.L(0, 0, 45, [(f'srv-{i + 1}', t0 + .1, 'g', 100.99, 'a')], anc=f's{i}', al='c', a=t0)
p.L(X, Y3, 60, [('una sola máquina ', 95.14), ('✓', 95.43, 'v')], b=97.12)
p.Z(93.05, 'alarma', .5, g=.45); p.Z(93.23, 'golpe'); p.Z(96.3, 'viento', 1.45, g=.45); p.Z(95.43, 'check'); p.Z(97.22, 'pop'); p.Z(97.57, 'pop'); p.Z(97.75, 'pop')
p.Z(100.32, 'bum'); p.Z(100.5, 'chispa', .4, g=.5); p.Z(100.99, 'golpe')

# ───────── 1:42 · ¿qué dejarías corriendo solo mientras tú duermes?
p = pag('14-turno', 13, '## Tu turno')
p.tit([[('Cuéntame:', 102.47, 'A')]], b=103.0)
p.tit([[('¿Qué dejarías', 103.04)], [('corriendo ', 103.77), ('solo', 104.22, 'V')], [('mientras ', 104.43), ('duermes', 105.07, 'A'), ('?', 105.3)]])
p.L(X, Y1, 60, [('ExecStart=', 103.32, 'g'), ('¿tu idea?', 103.5, 'A')], cur=[103.32, 106.5], cc='a')
p.L(54, 1488, 60, [('cuéntame en los comentarios', 102.47)])
p.Z(102.47, 'pop'); p.Z(103.04, 'pop', g=.8); p.Z(103.5, 'teclado'); p.Z(105.07, 'golpe', g=.6)

# ───────── cierre · nos vemos en un próximo Readme
p = pag('15-cierre', 14, '## Fin')
p.tit([[('Nos vemos en', 105.95)], [('un próximo', 106.43)]])
p.L(X, 528, 120, [('README', 107.19, 'V')])
for i, n in enumerate(['zona horaria', 'que no se encimen', 'variables de entorno']):
    p.L(X, Y1 + 72 * i, 60, [('✓ ', 106.2 + i * .3, 'v'), (n, 106.2 + i * .3)])
    p.Z(106.2 + i * .3, 'check')
p.Z(107.19, 'bum')

# ───────── portales: (página, glifo, tamaño, color, aparece, dura la zambullida, dónde, sonidos de la zambullida)
# dónde: 'portal' = el ancla que declara la escena; (x, y) = una celda fija de texto (el carácter ya está en pantalla, no «salta»).
# Los sonidos nombran lo que se ve: el zumbido del LED, la tecla del cursor, los tics del reloj, el aro que rebobina, el sello de la
# ranura, el viento de la O enorme, el papel del registro, la chispa del botón, el metal del engrane…
PORTALES = [
    ('O', 90, VERDE, 4.5, .6, 'portal', [('zumbido', 0, .6, .45), ('pop', 'S')]),
    ('bloque', 90, VERDE, 10.6, .6, 'portal', [('teclado', 0), ('whoosh', .05, .55, .45), ('clic', 'S')]),
    ('O', 90, BLANCO, 19.05, .7, 'portal', [('tic', 0), ('tic', .25), ('tic', .45), ('metal', 'S')]),
    ('O', 120, VERDE, 26.3, .6, 'portal', [('rebobina', 0, .6, .6), ('golpe', 'S', None, .7)]),
    ('bloque', 90, AMBAR, 34.38, .6, 'portal', [('whoosh', 0, .6, .5), ('sello', 'S')]),
    ('O', 60, AMBAR, 43.95, .6, (72, 1368), [('viento', 0, .6, .5), ('pop', 'S')]),
    ('O', 90, CIAN, 52.6, .6, 'portal', [('riser', 0, .6, .45), ('papel', 'S')]),
    ('bloque', 45, VERDE, 56.3, .5, (828, 1104), [('whoosh', 0, .5, .45), ('tic', 'S')]),
    ('O', 120, VERDE, 63.45, .6, 'portal', [('chispa', 0, .4, .5), ('golpe', 'S', None, .7)]),
    ('bloque', 120, VERDE, 70.55, .65, 'portal', [('riser', 0, .65, .45), ('metal', 'S')]),
    ('O', 90, BLANCO, 79.6, .7, 'portal', [('rebobina', 0, .7, .55), ('clic', 'S')]),
    ('O', 90, BLANCO, 91.95, .7, 'portal', [('gota', 0), ('whoosh', .02, .7, .5)]),
    ('O', 90, AMBAR, 101.4, .65, 'portal', [('viento', 0, .65, .5), ('tic', 'S')]),
    ('bloque', 60, AMBAR, 105.3, .5, (756, 1392), [('teclado', 0), ('whoosh', .02, .5, .45), ('golpe', 'S', None, .6)]),
]
assert len(PORTALES) == len(PAGS) - 1
for p, (k, px, col, tp, dur, donde, son) in zip(PAGS, PORTALES):
    kw = dict(anc=donde) if donde == 'portal' else dict(x=donde[0], y=donde[1])
    G.portal(p, k, px, col, tp, dur=dur, **kw)
    tz = p.b - dur
    for q in son:
        tipo, dt = q[0], q[1]
        t_ = p.b if dt == 'S' else tz + dt
        p.Z(t_, tipo, q[2] if len(q) > 2 else None, q[3] if len(q) > 3 else None)

# efectos que sobran al sumar los de las zambullidas (máx. 130): la 2.ª y 3.ª tecla de un mismo comando, un clic de cada dos
# ranuras del cron, tics y pops seguidos del mismo objeto
SOBRAN = {(0.70, 'teclado'), (12.21, 'teclado'), (21.79, 'teclado'), (28.08, 'teclado'), (55.75, 'teclado'), (59.68, 'teclado'),
          (66.50, 'teclado'), (66.75, 'teclado'), (31.85, 'clic'), (33.26, 'clic'), (50.41, 'papel'), (54.80, 'tic'), (69.86, 'tic'),
          (39.64, 'whoosh'), (97.57, 'pop'), (106.50, 'check'), (91.23, 'tic'), (19.50, 'tic'), (102.47, 'pop'), (25.73, 'pop')}
for p in PAGS:
    p.sfx = [e for e in p.sfx if (round(e['t'], 2), e['tipo']) not in SOBRAN]
assert 90 <= sum(len(p.sfx) for p in PAGS) <= 130, sum(len(p.sfx) for p in PAGS)

if __name__ == '__main__':
    G.escribe(PAGS, FIN, MUNDO, dict(S=S), ids=sys.argv[1:])
