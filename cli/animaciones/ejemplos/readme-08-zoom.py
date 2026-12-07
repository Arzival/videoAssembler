"""El Readme #08 · Tareas programadas con systemd — estilo «Zoom» (zoom.py): plano secuencia de zoom infinito, vector neobrutalista.

Mismo audio que la versión Escritorio (readme/08/voz/voz-editada.wav, 107.83 s + cola = 108.6): cada sección vive dentro de un
detalle de la anterior y la cámara se zambulle en él. Recorrido de portales:
  LED del servidor → reloj de la lista → eje del reloj «tú» → eje del engrane «el sistema» → centro del asterisco del 5.º campo
  → punto de «.timer» → tique del registro → cursor de la terminal → botón de encendido → centro del reintento → ojo del candado
  → última parada de la ruta → (aquí la cámara se ALEJA: una máquina entre muchas) pantalla del programador central → punto del «?».
Los tiempos son los de voz/grupos.json; los textos, los ya aprobados en readme-08-escritorio-v2.py.

Uso: python3 cli/animaciones/ejemplos/readme-08-zoom.py [ids…]   (solo escribe HTML + lista.json + overlays.json + efectos.json;
     la captura se hace aparte con lista.json)
"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import zoom as Z
from zoom import K, Y, P, B, L, C, W, S, CAE, SELLO, pz, tit, hb, tecla, mono, tira, peg, sello, caja, disco, barra, svg, engrane, reloj, marca, servidor, hoja, bucle, icono

OUT = os.path.expanduser('~/Documents/Videos/readme/08/zoom')
FIN = 108.6
V = Z.Video(OUT, 'readme/08/zoom', 'rme8z-', FIN, ('README.md', '#08', 'Tareas programadas'))
IZQ = dict(out='vuela', ox=-1400, oy=0)          # salida de los titulares: se van volando a la izquierda
GRIS = '#444444'                                  # sombra dura sobre fondo negro


def teclas(t, n=1, paso=.22, g=.5):
    for i in range(n):
        S(t + i * paso, 'teclado', g=g)


def gira(t, grados, dur, t0=0):
    """Pista de giro lineal desde t (engranes)."""
    return {'r': [[t0, 0], [t, grados, dur, 'l']]}


# ───────────────────────── 0:00 · Mi servidor ejecuta dos tareas solo cada noche y yo ni lo toco.
e = V.escena('01-servidor', 0.0, 5.2, K, 'puntos', tinta='#2B2B2B', sombra=GRIS)
V.miga(.29, '# Mi servidor')
e.cam(z=[[0, .58], [0, 1, .6, 'b'], [.6, 1.07, 3.85, 'l']], y=[[0, 1100], [0, 960, .6, 'o']])
e += barra(-3000, 1592, 7080, 10, bg=C)
led = e.portal(492, 636, d=48, bo=6, so=0, rot=8)
PARPA = lambda y, f: disco(492, y, 60, bg='#3a3a3a', so=0, bo=6, tr={'visibility': [[0, 'hidden']] + [[.62 + f + i * .16, 'inherit' if i % 2 == 0 else 'hidden'] for i in range(6)]})
e += servidor(250, 770, 580, 800, bg=C, leds=(L, P, None), dentro=led + PARPA(133, 0) + PARPA(384, .08), a=0, fx='cae', aplasta=[[1.53, .05], [1.64, .05], [4.25, .07]])
S(CAE, 'golpe')
e += tit('<i>#</i> Mi servidor', 70, 300, 120, color=C, a=.14, fx='desliza', b=3.5, **IZQ)
e += engrane(150, 1010, 230, bg=P, n=9, a=1.53, fx='salta', tr=gira(1.53, 1500, 10))
e += engrane(915, 1290, 230, bg=B, n=9, a=1.64, fx='salta', tr=gira(1.64, -1500, 10))
e += peg('tarea 1', 40, 1150, bg=C, px=44, r=-5, a=1.64, fx='salta')
e += peg('tarea 2', 800, 1430, bg=C, px=44, r=4, a=1.75, fx='salta')
S(1.53, 'pop')
e += tit('<b>2</b> tareas', 70, 420, 190, color=C, a=1.53 - SELLO, fx='sello', b=3.5, **IZQ)
e += peg('solo', 770, 470, bg=L, px=70, r=7, a=2.33, fx='salta', b=3.5, out='encoge')
e += marca(240, 925, 100, a=2.33, fx='salta'); e += marca(1000, 1205, 100, a=2.42, fx='salta')
S(2.33, 'check')
e += tit('cada noche', 70, 610, 150, color=Y, a=2.50, fx='desliza', b=3.5, **IZQ)
e += icono('luna', 900, 690, 170, bg=Y, a=2.86, fx='gira', b=3.5, out='encoge', osc=[['r', 5, 2.2, 0]])
e += tit('Y yo ni', 70, 300, 200, color=C, a=3.52, fx='desliza')
e += tit('<b>lo toco</b>', 70, 500, 200, hl=P, a=4.25 - SELLO, fx='sello')
e += icono('cursor', 640, 1300, 230, bg=W, a=3.52, fx='desliza', dx=560, dy=520, dur=.6,
           tr={'x': [[0, 0], [4.25, 250, .55, 'o']], 'y': [[0, 0], [4.25, 330, .55, 'r']], 'r': [[0, 0], [4.25, 70, .55, 'o']]})
e += marca(560, 1180, 230, ok=False, a=4.25 - SELLO, fx='sello')
S(3.52, 'whoosh', .35, g=.5); S(4.25, 'sello')

# ───────────────────────── 0:05 · Para que el tuyo haga lo mismo hay tres cosas que cuidar y la primera es revisar la zona horaria de tu servidor.
e = V.escena('02-tres', 5.2, 11.0, Y, 'cuadricula', tinta='#EDC400', zambullida=.6)
V.miga(6.70, '## 3 cosas que cuidar')
V.miga(9.26, '## 1. Zona horaria')
e.cam(y=[[5.2, 960], [6.55, 940, .6, 'io'], [9.9, 980, .5, 'io']])
e += tit('<i>#</i> El tuyo', 70, 330, 170, a=5.58, fx='desliza', b=6.62, **IZQ)
e += tit('<i>##</i> <b>3</b> cosas', 70, 300, 180, hl=P, a=6.70 - SELLO, fx='sello')
e += tit('que cuidar', 70, 490, 150, a=7.26, fx='desliza')
S(6.70, 'sello')
CHK = f'<div style="position:absolute;left:24px;top:35px;width:84px;height:84px;border:8px solid {K};background:{W}"></div>'
ojo = e.portal(862, 77, d=64, bo=8, so=0, rot=-7, a=9.62, fx='salta')
e += caja(70, 690, 940, 170, C, CHK + tit('1.', 136, 26, 116) + tit(tecla('Zona horaria', 9.26, 16), 262, 34, 96) + ojo,
          a=6.70 - CAE, fx='cae', tr={'background': [[0, C], [7.95, L]]}, pulso=[[7.95, .07]])
e += caja(70, 885, 940, 170, C, CHK + tit('2.', 136, 26, 116) + barra(262, 56, 400, 58) + barra(690, 56, 150, 58), a=6.93 - CAE, fx='cae')
e += caja(70, 1080, 940, 170, C, CHK + tit('3.', 136, 26, 116) + barra(262, 56, 250, 58) + barra(540, 56, 90, 58) + barra(658, 56, 230, 58), a=7.26 - CAE, fx='cae')
S(6.93, 'golpe', g=.7); S(7.26, 'golpe', g=.7)
e += peg('la primera', 90, 636, bg=P, px=56, r=-4, a=7.95, fx='salta')
e += peg('es revisar', 580, 636, bg=W, px=56, r=4, a=8.42, fx='salta')
S(7.95, 'pop'); teclas(9.26)
LEDS = (disco(402, 79, 60, bg=K, so=0, bo=6, tr={'background': [[0, '#3a3a3a'], [6.25, L]]})
        + disco(402, 222, 60, bg=K, so=0, bo=6, tr={'background': [[0, '#3a3a3a'], [6.40, P]]}))
LEDS += peg('el tuyo', 30, -44, bg=W, px=54, r=-5, a=5.70, fx='salta', b=10.16) + peg('tu servidor', 30, -44, bg=W, px=54, r=-5, a=10.16, fx='salta')
# al aterrizar la máquina llena el cuadro; se va a su esquina cuando llega la lista
e += servidor(70, 1330, 490, 330, bg=C, bahias=2, leds=(None,), dentro=LEDS, aplasta=[[6.25, .08], [10.37, .08]],
              tr={'s': [[0, 1.5], [6.0, 1, .45, 'io']], 'x': [[0, 225], [6.0, 0, .45, 'io']], 'y': [[0, -360], [6.0, 0, .45, 'io']]})
e += engrane(720, 1420, 220, bg=P, n=9, a=6.25, fx='salta', tr=gira(6.25, 900, 6))
e += engrane(900, 1560, 220, bg=B, n=9, a=6.40, fx='salta', tr=gira(6.40, -900, 6))
S(6.25, 'clic')

# ───────────────────────── 0:11 · con timedatectl. Porque si está en otra zona horaria, tu tarea va a correr a otra hora y tú ni te vas a enterar.
e = V.escena('03-zona', 11.0, 19.6, B, 'puntos', tinta='#1E47D8')
e.cam(x=[[11.0, 540], [14.9, 570, .6, 'io'], [15.8, 520, .6, 'io'], [16.5, 565, .6, 'io'], [17.5, 520, .6, 'io']],
      y=[[11.0, 960], [15.8, 1000, .6, 'io']])
e += tira(tecla('timedatectl', 11.96, 14), 70, 310, 96, a=11.56, fx='desliza', b=13.9, **IZQ)
e += peg('Time zone: UTC (+0000)', 90, 520, bg=C, px=50, r=-2, a=12.95, fx='salta', b=13.9, og='0 50%', **IZQ)
teclas(11.96); S(12.95, 'pop')
e += tit('<i>##</i> Otra zona', 70, 300, 150, color=C, md=Y, a=14.62, fx='desliza', b=17.5, **IZQ)
e += tit('= <b>otra hora</b>', 70, 465, 150, color=C, hl=P, a=16.89 - SELLO, fx='sello', b=17.5, **IZQ)
e += tit('…y ni te vas', 70, 300, 150, color=C, a=17.64, fx='desliza')
e += tit('a <b>enterar</b>', 70, 465, 150, color=C, hl=Y, a=18.66 - SELLO, fx='sello')
eje = e.portal(210, 210, d=56, bo=6, so=0, rot=-8)
e += reloj(280, 930, 420, [[0, 22]], cara=Y, eje=None, dentro=eje, osc=[['r', 1.2, 3.1, 0]])
e += reloj(800, 930, 420, [[0, 22], [14.99, 28, 1.0, 'io']], cara=[[0, C], [15.24, P]], tiembla=[[14.19, 10, .4], [15.95, 14, .5]], osc=[['r', 1.2, 2.7, .3]])
e += peg('tú', 225, 1105, bg=L, px=70, r=-5)
e += peg('servidor', 640, 1105, bg=W, px=64, r=4, pulso=[[14.31, .1]])
e += peg('22:00', 110, 1225, bg=C, px=92, r=0)
e += peg('', 630, 1225, bg=C, px=92, r=0, n=dict(k=[[0, 1320], [14.99, 1680, 1.0, 'io']], f='hm'), tr={'background': [[0, C], [15.24, P]]}, pulso=[[17.18, .12]])
S(14.99, 'rebobina', 1.0, g=.6)
TOK = engrane(72, 72, 96, bg=W, n=8, so=0, tr=gira(15.82, 1300, 4)) + mono('tu tarea', 138, 40, 50)
e += caja(70, 1410, 410, 150, L, TOK, a=15.82 - CAE, fx='cae',
          tr={'x': [[0, 0], [16.46, 540, .5, 'io']], 'y': [[0, 0], [16.46, -170, .25, 'o'], [16.71, 0, .25, 'i']]}, aplasta=[[16.96, .2]])
S(16.46, 'whoosh', .45, g=.5); S(16.96, 'golpe', g=.8)
e += icono('campana', 270, 1500, 270, bg=C, a=17.64, fx='salta', osc=[['r', 4, 1.3, 0]])
e += marca(370, 1420, 160, ok=False, a=17.94 - SELLO, fx='sello')
S(17.94, 'sello')

# ───────────────────────── 0:20 · Una tarea programada es un comando que el sistema corre por sí solo y lo hace a cierta hora o cada cierto tiempo.
e = V.escena('04-tarea', 19.6, 26.9, C, 'cuadricula', tinta='#EFE0BB')
V.miga(20.14, '## Tarea programada')
e.cam(y=[[19.6, 960], [24.6, 1030, .6, 'io']])
e += tit('<i>##</i> Tarea', 70, 300, 170, a=20.14, fx='desliza')
e += tit('<b>programada</b>', 70, 478, 150, a=20.56 - SELLO, fx='sello')
S(20.56, 'sello')
e += tira(tecla('respaldo.sh', 21.51, 18), 70, 690, 100)
e += peg('un comando', 600, 608, bg=Y, px=56, r=5, a=21.37, fx='salta')
teclas(21.51)
eje = e.portal(244, 244, d=96, bo=8, so=0, rot=10)
e += engrane(300, 1120, 480, bg=B, n=12, eje=None, dentro=eje, tr={'r': [[19.6, 0], [19.6, 70, 3.39, 'l'], [22.99, 1100, 4.4, 'l']]}, pulso=[[22.42, .05]])
e += engrane(676, 1040, 250, bg=Y, n=8, tr={'r': [[22.99, 0], [22.99, -1545, 4.4, 'l']]}, pulso=[[22.99, .08]])
e += peg('el sistema', 70, 1330, bg=W, px=60, r=-5, a=22.42, fx='salta')
e += peg('corre', 760, 900, bg=P, px=60, r=6, a=22.99, fx='salta')
S(22.42, 'pop'); S(22.99, 'clic')
e += peg('por sí solo', 540, 1215, bg=L, px=60, r=-4, a=23.39, fx='salta')
e += marca(940, 1340, 120, a=23.73, fx='salta')
S(23.73, 'check')
e += reloj(150, 1500, 170, [[0, 21.4], [24.90, 22, .45, 'b']], cara=W, so=8, a=24.76, fx='salta')
e += peg('a cierta hora', 270, 1462, bg=Y, px=60, r=-2, a=24.90, fx='desliza', dx=900, og='0 50%')
e += bucle(150, 1680, 150, tr=gira(25.73, 1200, 3.5, 25.73), a=25.73, fx='gira')
e += peg('o cada cierto tiempo', 270, 1642, bg=P, px=56, r=2, a=25.73, fx='desliza', dx=900, og='0 50%')
S(24.90, 'tic'); S(25.73, 'whoosh', .3, g=.4)

# ───────────────────────── 0:27 · La forma clásica es ocupar un cron, le das cinco campos, el minuto, la hora, el día, el mes y el día de la semana.
e = V.escena('05-cron', 26.9, 35.0, P, 'puntos', tinta='#EA3A7E', zambullida=.55)
V.miga(29.39, '## cron')
e.cam(x=[[26.9, 540], [31.2, 515, .5, 'io'], [32.5, 540, .5, 'io'], [33.7, 556, .5, 'io']], y=[[26.9, 960], [30.1, 1000, .6, 'io']])
e += tit('<i>##</i> La clásica:', 70, 300, 140, md=Y, a=27.37, fx='desliza')
e += tit('<b>cron</b>', 70, 450, 230, a=29.39 - SELLO, fx='sello')
S(29.39, 'sello')
e += reloj(540, 1180, 600, [[0, 9.9], [26.9, 22, 3.1, 'io']], cara=C, b=30.2, out='cae', osc=[['r', 2, 2.3, 0]], pulso=[[27.84, .06]])
e += tira(tecla('crontab -e', 28.69, 16), 70, 740, 84, a=28.46, fx='desliza', b=30.2, **IZQ)
teclas(28.69)
e += peg('5 campos', 570, 545, bg=C, px=76, r=-4, a=30.17, fx='salta')
T_C = [31.24, 31.85, 32.50, 33.26, 33.75]
ROT = ['minuto', 'hora', 'día', 'mes', 'día de la semana']
CHICO = ['minuto', 'hora', 'día', 'mes', 'día<br>de la<br>semana']
for i in range(5):
    x, t0 = 70 + i * 192, 30.17 + i * .13
    lado = [[0, C], [T_C[i], Y]] + ([[T_C[i + 1], C]] if i < 4 else [])
    e += caja(x, 790, 172, 360, C, a=t0 - CAE, fx='cae', tr={'background': lado}, aplasta=[[T_C[i], .12]])
    if i < 2:
        e += tit(['0', '22'][i], x, 898, 150, ancho=75, st='width:172px;text-align:center', og='50% 50%', a=T_C[i] - CAE, fx='cae', dy=-500)
    else:
        centro = e.portal(70, 70, d=48, bo=6, so=0, rot=-9) if i == 4 else disco(70, 70, 60, bg=L, so=0, bo=6)
        brazos = ''.join(f'<rect x="56" y="0" width="28" height="140" fill="{K}" transform="rotate({g} 70 70)"/>' for g in (0, 60, 120))
        e += pz(svg(brazos, 140, 140, st='position:absolute;left:0;top:0') + centro, x + 16, 900, 140, 140, og='50% 50%', a=T_C[i] - CAE, fx='cae', dy=-500)
    e += mono(CHICO[i], x, 1176, 44, st='width:172px;text-align:center;white-space:normal;line-height:1.08', og='50% 0', a=T_C[i], fx='salta')
    fin = dict(b=T_C[i + 1]) if i < 4 else {}
    e += tit(f'<b>{ROT[i]}</b>', 70, 1400, 150 if i < 4 else 116, hl=W, a=T_C[i], fx='salta', **fin)
    S(T_C[i], 'pop')
    if i == 0:
        S(t0, 'golpe', g=.7)
e += barra(70, 1640, 940, 14, a=30.17, fx='crece', og='0 50%')
for i in range(5):
    e += barra(70 + i * 192 + 79, 1610, 14, 44, a=30.3 + i * .1, fx='crecey', og='50% 100%')

# ───────────────────────── 0:35 · Pero yo ocupo mejor los temporizadores de systemd. Son dos archivos, el .timer dice cuándo y el .service dice qué.
e = V.escena('06-systemd', 35.0, 44.6, L, 'cuadricula', tinta='#A2DC00', zambullida=.6)
V.miga(37.68, '## systemd')
e.cam(y=[[35.0, 960], [40.3, 930, .6, 'io'], [42.3, 1040, .6, 'io']])
e += tit('<i>##</i> Yo ocupo mejor', 70, 300, 124, a=35.39, fx='desliza', b=39.25, **IZQ)
e += tit('<b>systemd</b>', 70, 440, 230, hl=K, hlc=L, a=37.68 - SELLO, fx='sello', b=39.25, **IZQ)
S(37.68, 'sello')
# el temporizador: un cronómetro grande
CRON = (barra(232, -86, 96, 70, st=f'border:8px solid {K};background:{Y}') + barra(262, -30, 36, 40)
        + reloj(280, 280, 560, [[0, 0], [35.0, 2.6, 4.3, 'l']], cara=W, eje=P, so=14))
e += pz(CRON, 260, 820, 560, 560, og='50% 50%', b=39.3, out='encoge', osc=[['r', 2.5, 1.9, 0]], pulso=[[36.39, .07], [38.21, .07]])
e += peg('temporizadores', 250, 1430, bg=W, px=64, r=-4, a=36.39, fx='salta', b=39.3, out='encoge')
S(36.39, 'pop')
e += tit('<i>##</i> <b>2</b> archivos', 70, 320, 170, a=39.39 - SELLO, fx='sello')
S(39.39, 'sello')
# dos piezas que encajan: la de arriba (.timer) tiene una pestaña; la de abajo (.service), el hueco
PEST = f'<div style="position:absolute;left:362px;top:444px;width:200px;height:80px;background:{C};border:8px solid {K};border-top:0"></div>'
HUECO = f'<div style="position:absolute;left:354px;top:-8px;width:216px;height:88px;background:{K}"></div>'
SRV = (HUECO + disco(84, 226, 52, bg=K, so=0, bo=0, a=42.45, fx='salta') + mono(tecla('service', 42.92, 16), 124, 126, 124)
       + sello('qué', 690, 130, color=B, px=96, r=6, a=43.75 - SELLO)
       + mono('ExecStart=/home/armando/ideas.sh', 44, 332, 44, a=43.3, fx='barre'))
e += caja(70, 1180, 940, 460, Y, SRV, a=39.85 - CAE, fx='cae', tr={'y': [[0, 0], [43.38, -92, .14, 'i']]}, tiembla=[[43.52, 10, .3]])
punto = e.portal(84, 226, d=44, bo=6, so=0, rot=9, a=40.62, fx='salta')
TIM = (PEST + punto + mono(tecla('timer', 40.97, 16), 124, 126, 124)
       + sello('cuándo', 560, 130, color=P, px=96, r=6, a=41.71 - SELLO)
       + mono('OnCalendar=*-*-* 20:30', 44, 332, 50, a=41.95, fx='barre'))
e += caja(70, 620, 940, 460, C, TIM, a=39.64 - CAE, fx='cae', tiembla=[[43.52, 10, .3]])
S(39.64, 'golpe', g=.7); teclas(40.97); S(41.71, 'sello'); teclas(42.92); S(43.52, 'metal', g=.8); S(43.75, 'sello')

# ───────────────────────── 0:45 · Aquí están los míos. Uno corre todos los días a las 10 de la noche y el otro me prepara ideas para estos videos a las 8 y media.
e = V.escena('07-mios', 44.6, 53.3, B, 'circuito', tinta='#2450E8')
V.miga(45.51, '## Los míos')
e.cam(y=[[44.6, 960], [46.0, 940, .6, 'io'], [48.7, 1050, .6, 'io']])
e += tit('<i>##</i> Aquí están', 70, 300, 140, color=C, md=Y, a=44.86, fx='desliza')
e += tit('los ' + hb('míos', 45.51), 70, 440, 150, color=C, hl=L, a=45.35, fx='desliza')
DIAS = ''.join(pz(d, 330 + i * 82, 50, 70, 70, cls='mo', st=f'font-size:44px;line-height:58px;text-align:center;border:6px solid {K}', a=46.52 + i * .07, fx='salta',
                  tr={'background': [[0, W], [46.87 + i * .07, L]]}) for i, d in enumerate('LMMJVSD'))
UNO = (reloj(170, 230, 260, [[0, 19], [47.66, 22, .7, 'io']], cara=W, so=8) + DIAS
       + tit('22:00', 330, 138, 170, a=47.66 - SELLO, fx='sello') + peg('10 de la noche', 340, 330, bg=K, color=Y, px=50, r=-2, a=48.04, fx='salta'))
e += hoja(70, 665, 940, 440, Y, UNO, aplasta=[[46.11, .06]])
e += peg('noche.timer', 100, 625, bg=W, px=50, r=-3, a=46.11, fx='salta')
S(46.11, 'pop'); S(46.52, 'tic'); S(47.66, 'sello')
IDEA = lambda i: caja(330 + i * 196, 46, 180, 84, C, icono('foco', 30, 36, 50, bg=Y) + mono('idea', 58, 8, 44), so=6, bo=6, a=50.08 + i * .17, fx='salta', r=[-3, 2, -2][i])
DOS = (reloj(170, 230, 260, [[0, 18], [51.95, 20.5, .6, 'io']], cara=W, so=8) + IDEA(0) + IDEA(1) + IDEA(2)
       + tit('20:30', 330, 138, 170, a=51.95 - SELLO, fx='sello') + peg('8 y media', 340, 330, bg=K, color=Y, px=50, r=-2, a=52.17, fx='salta'))
e += hoja(70, 1165, 940, 440, P, DOS, aplasta=[[49.04, .06], [49.66, .05]])
e += peg('ideas.timer', 100, 1125, bg=W, px=50, r=-3, a=49.04, fx='salta')
e += peg('para estos videos', 520, 1130, bg=L, px=44, r=3, a=50.73, fx='salta', pulso=[[51.14, .12]])
S(49.04, 'pop'); S(50.08, 'papel'); S(50.42, 'papel'); S(51.95, 'sello')
e += e.portal(900, 1620, w=54, bo=6, so=6, rot=7, a=52.5, fx='barrey')
S(52.5, 'papel', g=.9)

# ───────────────────────── 0:53 · Todo queda registrado en el journalctl.
e = V.escena('08-registro', 53.3, 56.8, K, 'puntos', tinta='#2B2B2B', zambullida=.6, sombra=GRIS)
V.miga(55.73, '## journalctl')
e += tit('<i>##</i> Todo queda', 70, 300, 140, color=C, md=L, a=53.57, fx='desliza')
e += tit('<b>registrado</b>', 70, 442, 150, hl=L, a=54.34 - SELLO, fx='sello')
S(54.34, 'sello')
e += tira(tecla('journalctl', 55.73, 22), 70, 650, 96, color=L, prec=C, a=55.46, fx='desliza', st=f'border-color:{C}')
teclas(55.73)
LOG = [('nov 08 20:30', 'ideas.sh'), ('nov 08 22:00', 'noche.sh'), ('nov 09 20:30', 'ideas.sh'), ('nov 09 22:00', 'noche.sh'), ('nov 10 20:30', 'ideas.sh'), ('nov 10 22:00', 'noche.sh')]
T_L = [0, 0, 53.75, 54.05, 54.62, 54.92]
ROLLO = ''
for i, (f, n) in enumerate(LOG):
    an = dict(a=T_L[i], fx='barre') if T_L[i] else {}
    ROLLO += mono(f'{f} <span style="color:{B}">{n}</span>', 44, 36 + i * 100, 50, **an)
    ROLLO += marca(800, 68 + i * 100, 64, **(dict(a=T_L[i] + .2, fx='salta') if T_L[i] else {}))
    if T_L[i] and i != 3:
        S(T_L[i], 'tic', g=.6)
cur = e.portal(62, 668, w=36, bo=0, so=0, rot=0, tr={'visibility': [[0, 'inherit'], [53.6, 'hidden'], [53.9, 'inherit'], [54.2, 'hidden'], [54.5, 'inherit'], [54.8, 'hidden'], [55.1, 'inherit'], [55.4, 'hidden'], [55.7, 'inherit']]})
e += caja(90, 860, 900, 1300, C, ROLLO + cur, tr={'y': [[53.3, 0], [53.75, -14, .12, 'o'], [53.87, 0, .12], [54.62, -14, .12, 'o'], [54.74, 0, .12]]})

# ───────────────────────── 0:57 · Y si la máquina estaba apagada, la opción de Persistent hace que corra lo que se perdió al momento de encenderla.
e = V.escena('09-persistent', 56.8, 63.9, Y, 'puntos', tinta='#E8BE00', zambullida=.6)
V.miga(59.48, '## Persistent')
e.cam(x=[[56.8, 540], [58.6, 580, .6, 'io'], [59.4, 540, .6, 'io']], y=[[56.8, 960], [60.8, 1010, .6, 'io']])
e += tit('<i>##</i> ¿Estaba', 70, 300, 160, a=57.72, fx='desliza', b=59.3, **IZQ)
e += tit('<b>apagada</b>&thinsp;?', 70, 465, 170, hl=K, hlc=C, a=58.12 - SELLO, fx='sello', b=59.3, **IZQ)
e += barra(-3000, 1640, 7080, 10)
# la máquina: pantalla que se apaga y se enciende, botón de encendido (portal)
PANT = (engrane(250, 165, 210, bg=W, n=9, so=0, tr={'r': [[56.8, 0], [56.8, 150, .92, 'l'], [63.2, 600, 1.2, 'l']]}, b=57.72)
        + engrane(250, 165, 210, bg=W, n=9, so=0, tr=gira(63.2, 700, 1.4, 63.2), a=63.2, fx='salta')
        + mono('- -', 196, 110, 110, color='#3a3a3a', a=57.72, b=62.83))
boton = e.portal(290, 468, d=56, bo=8, so=0, rot=-6, pulso=[[62.43, .25]])
MAQ = (pz(PANT, 40, 36, 500, 330, st=f'border:8px solid {K};overflow:hidden', tr={'background': [[0, L], [57.72, K], [62.83, L]]}) + boton
       + barra(70, 458, 120, 16) + barra(390, 458, 120, 16))
e += barra(240, 1480, 240, 110) + barra(150, 1580, 420, 60)
e += caja(70, 930, 580, 560, C, MAQ, aplasta=[[57.72, .05], [58.52, .1], [62.43, .08]])
e += peg('la máquina', 90, 890, bg=W, px=54, r=-4, a=57.22, fx='salta')
S(57.72, 'apagon')
# la tarea de las 20:30 rebota en la máquina apagada y cae al piso; al encender, entra y corre
e += caja(250, 800, 260, 120, P, mono('20:30', 30, 22, 64), a=58.52 - CAE, fx='cae',
          tr={'x': [[0, 0], [58.56, 470, .55, 'l'], [63.0, 100, .3, 'io']], 'y': [[0, 0], [58.56, -150, .2, 'o'], [58.76, 710, .35, 'i'], [60.82, 640, .4, 'b'], [63.0, 300, .3, 'io']],
              'r': [[0, 0], [58.56, 16, .55, 'o'], [60.82, 0, .4, 'b']], 's': [[0, 1], [63.0, .72, .3, 'io']]},
          aplasta=[[59.11, .25]], osc=[['y', 8, 1.1, 0]], zi=5)
e += marca(960, 1480, 120, ok=False, a=59.15, fx='salta', b=60.82, out='encoge')
S(58.52, 'golpe', g=.8); S(59.11, 'golpe', g=.6)
e += tira(tecla('Persistent=true', 59.48, 24), 70, 310, 92, pre='', a=59.27, fx='desliza')
e += peg('la opción', 690, 270, bg=W, px=54, r=5, a=58.83, fx='salta')
teclas(59.48)
e += tit('Corre lo que', 70, 520, 140, a=60.82, fx='desliza')
e += tit('se <b>perdió</b>', 70, 665, 150, hl=P, a=61.72 - SELLO, fx='sello')
S(61.72, 'sello')
e += peg('al encenderla', 560, 880, bg=L, px=54, r=4, a=62.43, fx='salta')
S(62.43, 'clic'); S(62.5, 'enciende'); S(63.3, 'check')
e += marca(650, 950, 130, a=63.3, fx='salta')

# ───────────────────────── 1:04 · Pero si algo falla, uso el systemd-run para que la tarea se vuelva a intentar en una hora.
e = V.escena('10-reintento', 63.9, 71.0, P, 'cuadricula', tinta='#F03A80', zambullida=.6)
V.miga(65.14, '## Si algo falla')
e.cam(y=[[63.9, 960], [67.3, 1000, .6, 'io']])
e += tit('<i>##</i> Si algo', 70, 300, 160, md=Y, a=64.60, fx='desliza', b=66.05, **IZQ)
e += tit('<b>falla</b>…', 70, 465, 200, hl=K, hlc=P, a=65.14 - SELLO, fx='sello', b=66.05, **IZQ)
# la tarea: una caja con su engrane; al fallar se traba, se ladea y recibe el tache
TAR = engrane(250, 215, 330, bg=B, n=10, tr={'r': [[63.9, 0], [63.9, 190, 1.24, 'l'], [65.14, 205, .2, 'r'], [70.3, 800, 1.4, 'l']]}) + peg('noche.sh', 150, 400, bg=W, px=50, r=-3)
CENTRO = [[0, 210], [66.75, 0, .5, 'io']]       # al aterrizar la tarea está al centro; se hace a un lado para el reintento
e += caja(70, 880, 520, 480, C, TAR, tr={'r': [[0, 0], [65.14, 9, .3, 'r'], [68.63, 0, .5, 's']], 'y': [[0, 0], [65.14, 40, .3, 'r'], [68.63, 0, .5, 's']], 'x': CENTRO},
          tiembla=[[65.14, 18, .5]], og='0 100%')
e += marca(330, 1100, 300, ok=False, a=65.14 - SELLO, fx='sello', b=68.63, out='encoge', tr={'x': CENTRO})
S(65.14, 'vidrio', g=.7); S(65.14, 'golpe')
e += tira(tecla('systemd-run', 66.24, 14), 70, 320, 96, a=66.12, fx='desliza')
teclas(66.24)
e += peg('la tarea', 90, 840, bg=W, px=54, r=-4, a=68.07, fx='salta')
e += tit('se vuelve a', 70, 530, 130, a=68.47, fx='desliza')
e += tit('<b>intentar</b>', 70, 660, 150, a=69.20 - SELLO, fx='sello')
centro = e.portal(170, 170, d=72, bo=8, so=0, rot=8)
e += pz(bucle(170, 170, 340, grosor=34, tr={'r': [[66.9, 0], [67.32, 50, 1.3, 'io'], [68.63, 770, 2.2, 'o']]}) + centro, 650, 950, 340, 340, og='50% 50%', a=67.32, fx='gira')
S(68.63, 'whoosh', .6, g=.5); S(69.20, 'sello')
e += reloj(200, 1530, 250, [[0, 22], [70.03, 23, .55, 'io']], cara=W, so=8, a=69.87, fx='salta')
e += tit('en <b>1 hora</b>', 360, 1455, 140, hl=Y, a=70.03, fx='salta')
S(70.03, 'tic')
e += marca(580, 890, 130, a=70.45, fx='salta')
S(70.45, 'check')

# ───────────────────────── 1:11 · También cuida que tus dos ejecuciones no se encimen, con systemd no te preocupas porque si una sigue corriendo no va a iniciar la otra.
e = V.escena('11-encimen', 71.0, 80.2, C, 'puntos', tinta='#E8DAB6', zambullida=.65)
V.miga(72.07, '## 2. Que no se encimen')
e.cam(y=[[71.0, 960], [77.3, 1010, .6, 'io']])
e += peg('también', 70, 330, bg=Y, px=70, r=-3, a=71.53, fx='salta', b=72.07, og='0 50%')
e += tit('<i>##</i> 2. Cuida que', 70, 300, 130, a=72.07, fx='desliza', b=75.2, **IZQ)
e += tit('no se ' + hb('encimen', 74.37 - SELLO, 'sello'), 70, 440, 150, hl=P, a=74.06, fx='desliza', b=75.2, **IZQ)
for i in range(2):      # los dos carriles
    e += caja(70, 680 + i * 300, 940, 250, W, tit(str(i + 1), -4, 52, 140, st='width:110px;text-align:center', og='50% 50%')
              + f'<div style="position:absolute;left:104px;top:0;width:8px;height:234px;background:{K}"></div>')
BAR = lambda txt, bg, col=W: f'<div class="mo" style="position:absolute;inset:0;background:{bg};border:8px solid {K};overflow:hidden;color:{col};font-size:60px;line-height:154px;padding-left:18px">{txt}</div>'
e += pz(BAR('ejecución 1', B), 200, 720, 0, 170, tr={'width': [[0, 0], [72.91, 640, 1.4, 'l']]}, a=72.91, b=75.2, out='encoge', tiembla=[[74.37, 16, .5]])
e += pz(BAR('ejecución 2', P, K), 420, 1020, 0, 170, tr={'width': [[0, 0], [73.45, 520, .9, 'l']], 'y': [[0, 0], [74.2, -250, .2, 'i']], 'r': [[0, 0], [74.2, -5, .2, 'i']]},
        a=73.45, b=75.2, out='cae', tiembla=[[74.37, 16, .5]])
e += marca(880, 790, 210, ok=False, a=74.37 - SELLO, fx='sello', b=75.2, out='encoge')
S(72.91, 'whoosh', 1.2, g=.3); S(74.37, 'golpe'); S(74.37, 'sello')
e += tit('<i>##</i> Con systemd', 70, 300, 140, a=75.26, fx='desliza')
e += tit('no te ' + hb('preocupas', 76.23), 70, 445, 126, hl=L, a=75.93, fx='desliza')
e += marca(960, 520, 120, a=76.6, fx='salta')
e += pz(BAR('ejecución 1', B), 200, 720, 0, 170, tr={'width': [[0, 0], [77.25, 770, 2.9, 'l']]}, a=77.25)
e += engrane(215, 805, 150, bg=Y, n=8, so=0, tr={'r': [[77.25, 0], [77.25, 1300, 3.3, 'l']], 'x': [[0, 0], [77.25, 770, 2.9, 'l']]}, a=77.25, fx='salta', zi=3)
e += pz(BAR('2', P, K), 200, 1020, 120, 170, a=78.5, fx='salta', tr={'x': [[0, 0], [78.66, 150, .12, 'o'], [78.78, 0, .12, 'i'], [78.95, 110, .1, 'o'], [79.05, 0, .12, 'i']]})
ojo = e.portal(130, 180, d=44, bo=6, so=0, rot=-8)
e += pz(icono('candado', 130, 130, 260, bg=Y) + ojo, 600, 960, 260, 260, og='50% 50%', a=78.86 - CAE, fx='cae', dy=-900, zi=4)
e += peg('no inicia la otra', 340, 1300, bg=K, color=Y, px=56, r=-3, a=78.86, fx='salta')
S(77.25, 'whoosh', 1.4, g=.3); S(78.66, 'golpe', g=.5); S(78.86, 'metal'); S(79.0, 'clic')
e += reloj(230, 1500, 280, [[71.0, 0], [71.0, 9.2, 9.2, 'l']], cara=Y, so=8)
e += peg('corriendo', 410, 1520, bg=W, px=56, r=3, a=77.92, fx='salta')

# ───────────────────────── 1:21 · Y por último, tu tarea no tiene las variables de entorno que tú tienes en la terminal, así que si a mano sí funciona y sola no,
#                                  casi siempre es por eso, así que mejor usa rutas completas.   (tres paradas: la cámara baja de una a otra)
e = V.escena('12-entorno', 80.2, 92.6, B, 'cuadricula', tinta='#2450E8')
V.miga(82.42, '## 3. Variables de entorno')
Y2, Y3 = 1800, 3600
e.cam(y=[[80.2, 960], [85.32, 960 + Y2, .5, 'io'], [89.6, 960 + Y3, .5, 'io']])
S(85.32, 'whoosh', .5, g=.6); S(89.6, 'whoosh', .5, g=.6)
e += peg('y por último', 70, 330, bg=Y, px=70, r=-3, a=80.70, fx='salta', b=82.40, og='0 50%', **IZQ)
e += tit('<i>##</i> 3. Variables', 70, 300, 140, color=C, md=Y, a=82.42, fx='desliza')
e += tit('de ' + hb('entorno', 83.10), 70, 442, 150, color=C, hl=Y, a=82.96, fx='desliza')
BLO = lambda txt, i, bg, t, w: caja(10, 660 - (i + 1) * 118, w, 106, bg, mono(txt, 12, 22, 44), so=6, bo=6, a=t - CAE, fx='cae', dy=-700)
e += caja(60, 700, 400, 760, W, BLO('/bin', 0, C, 81.94, 364) + BLO('/usr/bin', 1, C, 82.12, 364), st='border-top:0')
e += caja(480, 700, 540, 760, W, BLO('/bin', 0, L, 83.95, 504) + BLO('/usr/bin', 1, L, 84.10, 504) + BLO('/usr/local/bin', 2, L, 84.25, 504) + BLO('$HOME/.local/bin', 3, L, 84.40, 504), st='border-top:0')
e += peg('tu tarea', 80, 1485, bg=P, px=56, r=-3, a=81.58, fx='salta')
e += peg('tu terminal', 560, 1485, bg=L, px=56, r=3, a=84.37, fx='salta')
e += peg('$PATH', 150, 640, bg=K, color=C, px=56, r=-2) + peg('$PATH', 640, 640, bg=K, color=C, px=56, r=2)
e += marca(260, 990, 170, ok=False, a=82.3, fx='salta')
S(81.94, 'golpe', g=.6); S(83.95, 'golpe', g=.6)
# parada 2: a mano sí, sola no
e += tit('A mano ' + hb('sí', 86.48 - SELLO, 'sello') + ',', 70, Y2 + 300, 160, color=C, hl=L, a=86.07, fx='desliza')
e += tit('sola ' + hb('no', 87.80 - SELLO, 'sello'), 70, Y2 + 480, 160, color=C, hl=P, a=87.60, fx='desliza')
PRU = lambda quien: peg(quien, 26, 56, bg=K, color=C, px=50, r=0) + mono('node script.js', 290, 58, 56)
e += caja(70, Y2 + 720, 940, 190, C, PRU('a mano'), a=85.91, fx='desliza', dx=1100, aplasta=[[86.73, .1]])
e += marca(950, Y2 + 815, 150, a=86.48 - SELLO, fx='sello')
e += caja(70, Y2 + 960, 940, 190, C, PRU('sola'), a=87.39, fx='desliza', dx=1100, tiembla=[[87.80, 14, .4], [89.17, 12, .4]])
e += marca(950, Y2 + 1055, 150, ok=False, a=87.80 - SELLO, fx='sello')
e += tira('node: command not found', 70, Y2 + 1210, 56, color=P, pre='', a=87.95, fx='salta', pulso=[[89.17, .08]])
e += sello('casi siempre<br>es por eso', 150, Y2 + 1400, color=K, px=110, r=-5, a=88.49 - SELLO, st='white-space:normal;line-height:.95;background:' + Y)
S(86.48, 'check'); S(87.80, 'tachon'); S(88.49, 'sello')
# parada 3: rutas completas (una ruta con sus paradas)
e += tit('<i>##</i> Usa rutas', 70, Y3 + 300, 150, color=C, md=Y, a=90.71, fx='desliza')
e += tit('<b>completas</b>', 70, Y3 + 455, 170, hl=Y, a=91.30 - SELLO, fx='sello')
e += tira('node script.js', 70, Y3 + 700, 84, pre='', a=89.95, fx='desliza')
e += barra(96, Y3 + 762, 220, 22, bg=P, a=90.40, fx='crece', og='0 50%', zi=3)
S(90.40, 'tachon')
e += barra(190, Y3 + 1108, 720, 24, a=90.93, fx='crece', og='0 50%', dur=.45)
for i, (n, t) in enumerate((('/usr', 90.93), ('/bin', 91.12))):
    e += disco(190 + i * 360, Y3 + 1120, 120, bg=C, a=t, fx='salta') + mono(n, 110 + i * 360, Y3 + 1215, 70, color=C, a=t, fx='salta', st='width:160px;text-align:center', og='50% 50%')
e += e.portal(910, Y3 + 1120, d=104, bo=8, so=10, rot=-10, a=91.30, fx='salta')
e += mono('node', 830, Y3 + 1215, 70, color=C, a=91.30, fx='salta', st='width:160px;text-align:center', og='50% 50%')
e += tira('/usr/bin/node', 70, Y3 + 1370, 96, color=L, pre='', a=91.45, fx='barre')
S(90.93, 'pop'); S(91.30, 'sello')

# ───────────────────────── 1:33 · Pero ojo, esto te va perfecto para una sola máquina. Pero si ya son varios servidores los que tú tienes, conviene mejor un
#                                  programador central.   (el único zoom hacia AFUERA: la máquina era una entre muchas)
e = V.escena('13-ojo', 92.6, 101.9, Y, 'rayas', tinta='#F5CB00')
V.miga(93.23, '&gt; Ojo')
ZA, CYA = .3, 560                                   # cámara abierta: escala y centro (mundo)
ax = lambda sx: round(540 + (sx - 540) / ZA)        # de pantalla (cámara abierta) a mundo
ay = lambda sy: round(CYA + (sy - 960) / ZA)
e.cam(z=[[92.6, 1], [92.6, 1.03, .6, 'o'], [93.2, 1.06, 3.0, 'l'], [96.3, ZA, 1.8, 'io']], y=[[92.6, 960], [96.3, CYA, 1.8, 'io']])
S(96.3, 'whoosh', 1.8, g=.7)
e += barra(70, 300, 26, 0, tr={'height': [[0, 0], [93.1, 430, .3, 'o']]}, b=96.5, out='encoge')
e += tit('<b>Ojo</b>', 130, 300, 170, hl=K, hlc=Y, a=93.23 - SELLO, fx='sello', b=96.5, out='encoge')
e += tit('Perfecto para', 130, 505, 110, a=94.11, fx='desliza', b=96.5, out='encoge')
e += tit('<b>una sola</b> máquina', 130, 622, 104, hl=W, a=94.92, fx='desliza', b=96.5, out='encoge')
S(93.23, 'sello')
# las máquinas (la primera es la del cuadro inicial; las demás se descubren al alejarse)
SRVS = [(540, 1140), (150, 1140), (930, 1140), (150, 790), (930, 790), (150, 1490), (540, 1490), (930, 1490), (150, 1840), (540, 1840), (930, 1840)]
T_S = [0, 97.22, 97.4, 97.57, 97.75, 97.9, 98.05, 98.2, 98.38, 98.5, 98.6]
COL = [C, W, L, C, P, W, C, L, P, C, W]
for i, (sx, sy) in enumerate(SRVS):                  # cables del programador central a cada máquina (van debajo)
    dx, dy = ax(sx) - ax(540), ay(sy) - ay(770)
    e += barra(ax(540), ay(770) - 16, round(math.hypot(dx, dy)), 32, og='0 50%', r=round(math.degrees(math.atan2(dy, dx)), 2), a=100.55 + i * .03, fx='crece', dur=.35)
for i, (sx, sy) in enumerate(SRVS):
    e += servidor(ax(sx) - 290, ay(sy) - 400, 580, 800, bg=COL[i], leds=(L, P, B) if i else (L, L, L), aplasta=[[T_S[i], .1], [101.0, .08]] if i else [[94.11, .06], [95.43, .08], [101.0, .08]])
e += marca(840, 920, 170, a=94.11 - SELLO, fx='sello', b=96.5, out='encoge')
S(94.11, 'check'); S(97.57, 'pop')
G = 1 / ZA                                           # lo que se ve con la cámara abierta se dibuja ×4
e += tit('¿Varios', ax(70), ay(290), round(150 * G), a=97.22, fx='desliza', dx=-4000, b=99.4, out='encoge')
e += tit('<b>servidores</b>?', ax(70), ay(445), round(140 * G), hl=W, a=97.57, fx='desliza', dx=-4000, b=99.4, out='encoge')
e += tit('Programador', ax(70), ay(290), round(142 * G), a=100.32, fx='desliza', dx=-4000)
e += tit('<b>central</b>', ax(70), ay(428), round(150 * G), hl=K, hlc=Y, a=100.99 - SELLO, fx='sello')
pant = e.portal(900, 540, w=180, bo=28, so=0, rot=0)
PRG = (reloj(400, 540, 600, [[100.3, 0], [100.3, 1.6, 1.7, 'l']], cara=W, so=0, eje=Y) + pant
       + ''.join(barra(120 + j * 150, 960, 90, 90, bg=[L, Y, W][j % 3], st=f'border:24px solid {K}') for j in range(6)))
e += pz(PRG, ax(540) - 600, ay(770) - 600, 1200, 1200, og='50% 50%', st=f'background:{P};border:32px solid {K};box-shadow:44px 44px 0 {K}', a=100.32 - SELLO, fx='sello')
S(100.32, 'sello'); S(100.34, 'bum', g=.6); S(100.99, 'golpe', g=.7)

# ───────────────────────── 1:42 · Pero cuéntame, ¿qué dejarías corriendo solo mientras tú duermes?
# La pregunta se lee entera hasta que acaba «duermes» (105.55): empuje mínimo para que no se salga de la zona segura y zambullida seca.
e = V.escena('14-pregunta', 101.9, 105.8, K, 'puntos', tinta='#2B2B2B', zambullida=.25, sombra=GRIS)
V.miga(102.47, '## Cuéntame')
e.cam(z=[[101.9, 1], [101.9, 1.015, .6, 'o'], [102.5, 1.03, 3.05, 'l']])
e += icono('luna', 880, 420, 300, bg=Y, osc=[['r', 6, 2.6, 0]])
for i, (x, y, d) in enumerate(((640, 330, 26), (720, 560, 18), (1000, 640, 22), (560, 470, 14))):
    e += barra(x, y, d, d, bg=C, r=45, osc=[['s', .35, 1.1, i * .3]])
e += peg('cuéntame', 100, 320, bg=P, px=76, r=-4, a=102.47, fx='salta', og='0 50%')
e += tit('¿Qué dejarías', 100, 500, 150, color=C, a=103.04, fx='desliza')
e += tit('corriendo ' + hb('solo', 104.22), 100, 660, 140, color=C, hl=L, a=103.77, fx='desliza')
e += tit('mientras tú', 100, 815, 140, color=C, a=104.43, fx='desliza')
e += tit('<b>duermes</b>?', 100, 965, 170, color=C, hl=Y, a=105.07, fx='salta')
S(102.47, 'pop'); S(103.04, 'whoosh', .3, g=.4); S(105.07, 'pop')
e += engrane(280, 1440, 420, bg=L, n=11, eje=K, tr={'r': [[101.9, 0], [101.9, 520, 4.5, 'l']]})
GANCHO = 'M60 150 A110 110 0 1 1 170 256 V330'
punto = e.portal(170, 440, d=72, bo=8, so=0, rot=9)
e += pz(svg(f'<path d="{GANCHO}" fill="none" stroke="{K}" stroke-width="84"/><path d="{GANCHO}" fill="none" stroke="{P}" stroke-width="56"/>', 340, 500,
            st='position:absolute;left:0;top:0') + punto, 640, 1150, 340, 500, og='50% 100%', osc=[['r', 3, 1.7, 0]], pulso=[[103.04, .1]])
for i in range(3):
    e += tit('z', 560 + i * 60, 1330 - i * 90, 70 + i * 36, color=C, osc=[['y', 12, 1.6, i * .25]], a=104.94 + i * .1, fx='salta')

# ───────────────────────── 1:46 · Nos vemos en un próximo Readme.
e = V.escena('15-cierre', 105.8, FIN, L, 'cuadricula', tinta='#A2DC00')
V.miga(105.95, '## Nos vemos')
e.cam(z=[[105.8, 1], [105.8, 1.03, .6, 'o'], [106.4, 1.08, 2.2, 'l']])
e += tit('<i>#</i> Nos vemos', 70, 300, 150, a=105.95, fx='desliza')
e += tit('en un próximo', 70, 452, 130, a=106.43, fx='desliza')
e += tit('<b>README</b>', 70, 592, 230, hl=K, hlc=L, a=107.19 - SELLO, fx='sello')
S(107.19, 'sello')
for i, n in enumerate(('Zona horaria', 'Que no se encimen', 'Variables de entorno')):
    e += caja(70, 930 + i * 200, 940, 170, C, CHK + tit(f'{i + 1}.', 136, 26, 116) + tit(n, 262, 46, 76) + marca(66, 77, 96, a=106.1 + i * .22, fx='salta'), pulso=[[106.1 + i * .22, .05]])
    S(106.1 + i * .22, 'check')
e += engrane(900, 1640, 260, bg=P, n=9, tr={'r': [[105.8, 0], [105.8, 400, 2.8, 'l']]})
e += engrane(710, 1730, 200, bg=B, n=8, tr={'r': [[105.8, 0], [105.8, -500, 2.8, 'l']]})

if __name__ == '__main__':
    if os.environ.get('PARCIAL'):       # mientras se arma: solo las escenas que ya existen
        if V.E[-1].P:
            V.escena('99-fin', V.E[-1].S1, V.E[-1].S1 + 2, C)
        V.fin = V.E[-1].S1
    V.escribe(sys.argv[1:])
