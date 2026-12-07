"""El Log N.º 18 (carpeta el log/20) · Laravel ahora existe en Go y en Rust — propuesta «Directo»: plató virtual de noticiero
con gráficos de realidad aumentada (directo.py + directo.js; el mundo 3D de este número vive en ellog-20-directo.js).
Mismos datos, textos y voz que ellog-20-recorte3d-v2.py (el log/20/voz/voz-editada.wav, 98.28 s; FIN 99.1). Los cortes de
sección se mueven unas décimas respecto a Recorte para que las zambullidas caigan en las pausas de la voz.
Uso: python3 ejemplos/ellog-20-directo.py   → el log/20/directo/ell20d-*.html + lista.json + overlays.json + efectos.json
Pista de efectos: python3 cli/efectos-reales.py "<…>/directo/efectos.json" 99.1 "<…>/el log/20/negro-directo.mp4"
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import directo as D
from directo import S, tit, chip, tercio, num, etiqueta, sello, palomita, codigo, libre

AQUI = os.path.dirname(os.path.abspath(__file__))
FIN = 99.1
D.configura('~/Documents/Videos/el log/20/directo', 'el log/20/directo', 'ell20d-', fin=FIN, num=18, voz='~/Documents/Videos/el log/20/voz')
GO, RU, LA, PH, VER, ROJ, AMB, AZ = '#00add8', '#e8591c', '#ff2d20', '#7d84d6', '#27e08a', '#ff3b30', '#ffb21e', '#2f6bff'
OSC = '#060a18'

# tiempos de la voz (segundos de voz-editada.wav) que usa el mundo 3D
T = dict(go=1.59, rust=1.96, n13=4.32, n18=4.84, phpx=7.54, laravel1=9.49, codigo=10.17, nocambia=10.95, cualquiera=13.04, proyecto=14.46,
         lrust=16.71, uno=18.06, undia=19.24, dos=20.24, lgo=21.96, gratis=22.88, abierto=23.51, prueba=25.64, lostres=27.83, cuanto=31.44, gastan=32.64,
         uso=34.6, siete=37.0, cuatro=39.29, go5=40.89, simple=43.35, compila5=45.78, rapido=46.48, muchas=49.66, apis=51.25, ia=52.10,
         frente=53.61, algunos=54.74, pruebas=58.34, rust7=60.03, mas7=60.67, menos=62.49, su=64.06, compilador=64.30, atrapa=65.12, antes=66.60,
         dificil=69.18, compila8=70.59, php9=72.63, necesita=73.15, compilar9=73.92, maduro=75.37, paquetes=76.52, servidor9=78.79,
         go10=80.09, rust10=80.33, siguen=80.63, cambiar=82.98, php11=86.51, go11=91.58, rust11=95.46)
Y3 = 1290        # primer tercio inferior

# ───────── 0:00 · Laravel ahora existe en Go y en Rust; en las mismas pruebas aguantaron 13 y 18 veces más tráfico que el de PHP
D.seccion('e00-gancho', 0.0, 8.35, 'C', LA, 'GO|RUST')
D.cam(0.0, 'C', (-1.6, 3.6, 14.5), (0, 2.1, 0), 44); D.cam(2.7, 'C', (.5, 2.5, 10.4), (0, 1.3, 0), 44, 'o')
D.cam(3.6, 'C', (.9, 2.7, 11.6), (0, 1.5, 0), 44); D.cam(8.05, 'C', (1.5, 3.0, 12.4), (0, 1.55, 0), 44)
tit(['Laravel ahora', 'existe en *Go*', 'y en *Rust*'], [.15, .58, .96, 1.44, 1.59, 1.78, 1.81, 1.96], b=2.95, px=138)
chip('En las mismas pruebas…', 54, 300, 2.71, 8.2)
tit(['Más *tráfico*'], [5.68, 6.01], b=8.2, y=382, px=170)
chip('que el de PHP', 54, 610, 6.99, 8.2, osc=True)
num([(4.32, 0), (4.87, 13)], pin='c_go', a=4.32, b=8.2, px=130, color=GO, suf='×')
num([(4.84, 0), (5.54, 18)], pin='c_rust', a=4.84, b=8.2, px=130, color=RU, suf='×')
num([(7.54, 1)], pin='c_php', a=7.54, b=8.2, px=110, color=PH, suf='×', son=False)
tercio('13 y 18 veces más', 1440, 4.32, 8.2, marca='TRÁFICO')
S(.15, 'bum', g=.8); S(1.59, 'pop'); S(1.96, 'pop'); S(2.95, 'whoosh', .5); S(7.54, 'clic')
for i in range(0, 13, 2):
    S(4.32 + i * .04, 'tic', g=.6)
for i in range(0, 18, 2):
    S(4.84 + i * .04, 'tic', g=.6)
D.barrido(8.35)

# ───────── 0:08 · Si programas en Laravel, tu código en PHP no cambia. Y hoy mismo puedes probar cualquiera de los dos en un proyecto pequeño
D.seccion('e01-codigo', 8.35, 16.15, 'D', AZ, 'TU|CÓDIGO')
D.cam(8.65, 'D', (-.7, 2.7, 10.9), (0, 1.45, 0), 44); D.cam(11.8, 'D', (.7, 2.6, 10.3), (0, 1.45, 0), 44); D.cam(14.85, 'D', (.1, 2.8, 10.8), (0, 1.5, 0), 44)
B = D.zambullida(16.15, 'D')
chip('Si programas en Laravel…', 54, 300, 8.92, 11.85)
tit(['Tu código', 'en *PHP*'], [10.04, 10.17, 10.63, 10.76], b=11.85, y=382, px=150)
codigo([("Route::get('/', fn () =>", 9.0), ("    view('inicio'));", 9.6)], 54, 1330, b=11.85)
sello('No cambia', 560, 1130, 10.95, 11.85, px=104, color=VER)
tit(['Hoy *mismo*'], [12.03, 12.11], b=B, y=300, px=180)
tercio('Pruébalo', Y3, 12.65, B, claro=True, px=72)
tercio('Cualquiera de los dos', Y3 + 118, 13.04, B)
tercio('en un proyecto pequeño', Y3 + 228, 14.2, B, px=60)
S(10.17, 'papel'); S(13.04, 'golpe', g=.6); S(13.34, 'golpe', g=.6); S(14.46, 'pop')

# ───────── 0:16 · Laravel Rust salió en beta el 1 de diciembre y un día después, el 2, salió Laravel Go. Gratis y de código abierto
D.seccion('e02-beta', 16.15, 24.9, 'I', RU, 'BETA')
D.cam(16.15, 'I', (.9, 2.7, 11.3), (0, 1.5, 0), 44); D.cam(20.0, 'I', (-.6, 2.6, 10.5), (0, 1.5, 0), 44); D.cam(24.6, 'I', (.3, 2.9, 11.2), (0, 1.45, 0), 44)
etiqueta('Laravel Rust', 16.27, pin='cal1', color=RU)
tit(['Salieron en *beta*'], [17.03, 17.49, 17.61], y=300, px=124)
etiqueta('Laravel Go', 21.51, pin='cal2', color=GO)
chip('un día después →', 300, 1290, 19.24, osc=True, px=54)
sello('Gratis', 90, 1400, 22.88, px=110, color=VER, rot=-5)
sello('Código abierto', 400, 1500, 23.5, px=84, color='#8fb4ff', rot=3)
S(16.71, 'golpe', g=.6); S(18.06, 'pop'); S(20.24, 'pop'); S(21.96, 'golpe', g=.6); S(22.88, 'metal', g=.6)
for i in range(3):
    S(19.24 + i * .14, 'tic')
D.barrido(24.9)

# ───────── 0:25 · En la prueba de Laravel, con tráfico normal, los tres respondieron casi igual de rápido. La diferencia es en cuánto servidor gastan
D.seccion('e03-prueba', 24.9, 33.55, 'C', AZ, 'LA|PRUEBA', post=0)
D.cam(25.2, 'C', (-.9, 4.5, 11.2), (0, .6, 0), 44); D.cam(29.9, 'C', (.6, 4.3, 10.6), (0, .6, 0), 44); D.cam(30.6, 'C', (.3, 2.6, 11.2), (0, 1.4, 0), 44); D.cam(33.3, 'C', (-.2, 2.8, 11.0), (0, 1.5, 0), 44)
chip('En la prueba de Laravel…', 54, 300, 25.64, 30.4)
tit(['Con tráfico', '*normal*'], [26.66, 26.84, 27.32], b=30.4, y=382, px=150)
for i, (n, c) in enumerate((('PHP', PH), ('Go', GO), ('Rust', RU))):
    etiqueta(n, 27.83, 30.3, pin=f'pk{i}', color=c, px=40)
tercio('Los tres respondieron…', Y3 + 60, 27.83, 30.4, px=58)
tercio('Casi igual de rápido', Y3 + 170, 29.0, 30.4, claro=True, marca='≈')
tit(['La *diferencia*'], [30.6, 30.7], y=300, px=150, b=33.45)
tercio('Cuánto servidor gastan', Y3 + 170, 31.44, 33.45)
S(26.0, 'metal', g=.5); S(27.83, 'whoosh', 1.6, .8); S(29.5, 'check'); S(30.4, 'whoosh', .3)
for i in range(3):
    S(31.44 + i * .12, 'golpe', g=.6)
S(32.64, 'zumbido', .8, .5)

# ───────── 0:34 · PHP usó casi la mitad del procesador, Go el 7 % y Rust solamente el 4 %
D.seccion('e04-cpu', 33.55, 40.75, 'C', PH, 'CPU', pre=3.2)
D.cam(34.0, 'C', (-.6, 2.9, 10.9), (0, 1.5, 0), 44); D.cam(39.4, 'C', (.7, 2.7, 10.3), (0, 1.5, 0), 44)
B = D.zambullida(40.75, 'C')
tit(['PHP usó', 'casi la *mitad*'], [33.89, 34.06, 34.35, 34.67, 34.83], b=B, y=300, px=140)
chip('del procesador', 54, 640, 35.22, B)
num([(34.6, 0), (35.5, 52)], pin='tq0', a=34.6, b=B - .3, px=108, color=PH, suf=' %')
num([(37.0, 0), (37.4, 7)], pin='tq1', a=37.0, b=B - .3, px=108, color=GO, suf=' %')
num([(39.29, 0), (39.6, 4)], pin='tq2', a=39.29, b=B - .3, px=108, color=RU, suf=' %')
tercio('Go: el 7 %', Y3 + 60, 36.95, B, px=70)
tercio('Rust: solamente…', Y3 + 176, 37.54, 39.29, claro=True, px=70)
tercio('Rust: solamente el', Y3 + 176, 39.29, B, claro=True, px=70, marca='4 %')
palomita(800, Y3 + 176, 39.6, B)
S(34.6, 'agua', .9, .5); S(37.0, 'gota'); S(39.29, 'gota')

# ───────── 0:41 · Go tiene tres ventajas: simple y fácil de aprender, compila muy rápido y muy bueno con muchas llamadas a otras APIs o a la IA
D.seccion('e05-go', 40.75, 52.85, 'D', GO, 'GO')
D.cam(40.75, 'D', (.8, 2.7, 11.3), (0, 1.6, 0), 44); D.cam(46.0, 'D', (-.6, 2.6, 10.5), (0, 1.55, 0), 44); D.cam(52.55, 'D', (.5, 2.9, 11.0), (0, 1.6, 0), 44)
tit(['*Go*: tres', 'ventajas'], [40.89, 41.35, 41.68], y=300, px=160)
tercio('1 · Simple y fácil de aprender', Y3, 43.35, px=58)
tercio('2 · Compila muy rápido', Y3 + 110, 45.78, px=58, claro=True)
tercio('3 · Muchas llamadas a APIs o IA', Y3 + 220, 49.66, px=58)
palomita(940, Y3 - 6, 44.5, px=84); palomita(940, Y3 + 104, 46.6, px=84); palomita(940, Y3 + 214, 52.3, px=84)
S(40.89, 'golpe', g=.7); S(46.48, 'whoosh', .25); S(51.25, 'pop'); S(52.1, 'pop')
for i in range(3):
    S(43.35 + i * .16 + .3, 'golpe', g=.5)
for i in range(8):
    S(49.66 + i * .2, 'tic', g=.5)
D.barrido(52.85, .7)

# ───────── 0:53 · Lo malo, frente a Rust: algunos errores no los ves al compilar sino hasta que lo pruebas
D.seccion('e06-go-malo', 52.85, 59.9, 'I', GO, 'LO|MALO')
D.cam(53.2, 'I', (-.7, 2.7, 11.1), (0, 1.35, 0), 44); D.cam(58.5, 'I', (.6, 2.6, 10.5), (0, 1.35, 0), 44)
B = D.zambullida(59.9, 'I')
tit(['Lo *malo*'], [53.13, 53.17], b=B, y=300, px=180)
chip('frente a Rust…', 54, 540, 53.61, B)
tercio('Algunos errores', Y3, 54.74, B, claro=True, px=72)
tercio('no los ves al compilar', Y3 + 118, 55.84, B)
tercio('sino hasta que lo pruebas', Y3 + 228, 57.21, B, marca='✗')
palomita(a=58.34, b=B - .45, pin='probar', color=ROJ, marca='!', px=100)
for i in range(3):
    S(54.74 + i * .3, 'pop', g=.5); S(55.85 + i * .32, 'check', g=.5)
S(58.34, 'alarma', .9, .6)

# ───────── 1:00 · Rust es el que más tráfico aguanta y el que menos servidor gasta; su compilador atrapa muchos errores antes de subir tu aplicación
D.seccion('e07-rust', 59.9, 68.3, 'C', RU, 'RUST')
D.cam(59.9, 'C', (.7, 2.8, 11.4), (0, 1.45, 0), 44); D.cam(63.7, 'C', (-.4, 2.6, 10.6), (0, 1.45, 0), 44); D.cam(64.4, 'C', (.2, 2.6, 10.9), (0, 1.2, 0), 44); D.cam(68.0, 'C', (.7, 2.7, 10.5), (0, 1.2, 0), 44)
tit(['*Rust*'], [60.03], b=63.8, y=300, px=230)
tercio('Más tráfico', Y3 + 60, 60.67, 63.8, px=72)
tercio('Menos servidor', Y3 + 178, 62.26, 63.8, claro=True, px=72)
palomita(a=63.48, b=63.8, pin='r_tq')
tit(['Su *compilador*'], [64.06, 64.30], y=300, px=140)
sello('Atrapa errores', 90, Y3 + 20, 65.12, px=108, color=RU, rot=-4)
tercio('antes de subir tu aplicación', Y3 + 210, 66.6, px=58)
S(60.03, 'golpe', g=.7); S(60.67, 'riser', .8, .5); S(62.49, 'gota'); S(63.8, 'whoosh', .4); S(64.06, 'metal', g=.6); S(66.6, 'check')
for i in range(3):
    S(65.12 + i * .25, 'golpe'); S(65.14 + i * .25, 'tachon', g=.6)
D.barrido(68.3)

# ───────── 1:08 · Lo malo: es un poco difícil de aprender y compila lento
D.seccion('e08-rust-malo', 68.3, 72.5, 'D', RU, 'LO|MALO')
D.cam(68.6, 'D', (-.6, 2.7, 11.0), (0, 1.5, 0), 44); D.cam(71.2, 'D', (.4, 2.6, 10.5), (0, 1.5, 0), 44)
B = D.zambullida(72.5, 'D')
tit(['Lo *malo*'], [68.60, 68.62], b=B, y=300, px=180)
tercio('Difícil de aprender', Y3 + 60, 69.18, B, px=72)
tercio('Compila lento', Y3 + 178, 70.59, B, claro=True, px=72, marca='…')
for i in range(4):
    S(69.18 + i * .2, 'golpe', g=.55)
S(70.59, 'zumbido', 1.1, .5)

# ───────── 1:12 · Y PHP no necesita compilar, es el más maduro y el que más paquetes tiene, pero es el que más servidor gasta
D.seccion('e09-php', 72.5, 79.75, 'I', PH, 'PHP')
D.cam(72.5, 'I', (.8, 2.7, 11.3), (0, 1.5, 0), 44); D.cam(76.0, 'I', (-.4, 2.6, 10.7), (0, 1.5, 0), 44); D.cam(79.45, 'I', (.4, 2.8, 11.1), (0, 1.5, 0), 44)
tit(['Y *PHP*'], [72.61, 72.63], y=300, px=200)
tercio('No necesita compilar', Y3, 73.15, px=62)
tercio('El más maduro', Y3 + 112, 75.09, claro=True, px=62)
tercio('Más paquetes', Y3 + 224, 76.14, px=62)
tercio('Más servidor', Y3 + 224, 78.5, x=520, px=62, marca='gasta')
S(72.63, 'golpe', g=.7); S(73.92, 'tachon'); S(75.37, 'metal', g=.5); S(78.79, 'zumbido', .8, .5)
for i in range(0, 27, 3):
    S(76.52 + i * .045 + .25, 'pop', g=.5)
D.barrido(79.75)

# ───────── 1:20 · Y ojo: Go y Rust siguen en beta, así que todavía pueden cambiar
D.seccion('e10-beta', 79.75, 84.8, 'C', AMB, 'OJO', alerta=True)
D.cam(80.05, 'C', (0, 2.2, 10.2), (0, 1.75, 0), 44); D.cam(83.5, 'C', (.4, 2.5, 10.9), (0, 1.6, 0), 44)
B = D.zambullida(84.8, 'C')
tit(['*Ojo*'], [80.0], b=B, y=300, px=250, kc=OSC)
chip('Go y Rust…', 470, 400, 80.09, B, px=60)
tercio('Siguen en beta', Y3 + 40, 80.63, B, claro=True, px=92)
tercio('todavía pueden cambiar', Y3 + 186, 82.32, B, px=64)
S(80.0, 'alarma', .8, .55); S(80.63, 'metal'); S(81.2, 'golpe', g=.7); S(82.98, 'whoosh', .8, .7)

# ───────── 1:25 · Para la mayoría de los proyectos PHP sigue alcanzando muy bien; velocidad y algo fácil, Go; lo máximo y que el compilador te cuide, Rust
D.seccion('e11-veredicto', 84.8, 95.9, 'C', LA, '¿CUÁL|ELIJO?', post=4)
D.cam(84.8, 'C', (-2.4, 2.7, 11.6), (-1.2, 1.3, 0), 44); D.cam(88.9, 'C', (-1.9, 2.6, 10.9), (-1.2, 1.3, 0), 44); D.cam(89.6, 'C', (.3, 2.7, 11.1), (0, 1.35, 0), 44)
D.cam(92.2, 'C', (.1, 2.6, 10.8), (0, 1.35, 0), 44); D.cam(92.9, 'C', (2.2, 2.7, 11.1), (1.2, 1.4, 0), 44); D.cam(95.7, 'C', (1.8, 2.6, 10.7), (1.2, 1.4, 0), 44)
tit(['Para la', '*mayoría*'], [84.91, 85.03, 85.13], b=88.95, y=300, px=150)
tercio('PHP sigue alcanzando', Y3 + 60, 86.51, 88.95, px=68)
tercio('muy bien', Y3 + 174, 88.12, 88.95, claro=True, px=68)
palomita(330, Y3 + 170, 88.39, 88.95, px=84)
tit(['¿Velocidad', 'y algo *fácil*?'], [89.75, 90.32, 90.38, 90.65], b=92.7, y=300, px=140)
tercio('Tienes', Y3 + 100, 91.45, 92.7, px=96, marca='Go')
tit(['¿Lo *máximo*?'], [92.86, 93.01], b=95.85, y=300, px=150)
chip('y que el compilador te cuide', 54, 500, 93.56, 95.85, px=52)
tercio('Lo máximo', Y3 + 100, 95.4, 96.05, px=96, marca='Rust')
for t_ in (86.51, 91.58, 95.46):
    S(t_ - .3, 'whoosh', .3, .6); S(t_, 'bum', g=.7); S(t_ + .05, 'enciende', g=.6)
for i in range(3):
    S(84.95 + i * .15, 'golpe', g=.5)

# ───────── 1:36 · Nos vemos en el próximo Log (y «Sígueme»)
D.seccion('e12-cierre', 95.9, FIN, 'C', LA, 'EL|LOG')
D.cam(96.7, 'C', (0, 4.4, 18.5), (0, 2.9, 0), 46); D.cam(FIN, 'C', (0, 4.9, 20.5), (0, 3.1, 0), 46, 'l')
tit(['Nos vemos', 'en el próximo', '*Log*'], [96.12, 96.35, 96.73, 96.88, 97.03, 97.81], y=300, px=132)
libre('<div style="background:#f4f1ea;color:#060a18;border-left:22px solid #ff2d20;padding:22px 34px 26px;box-shadow:0 12px 0 rgba(2,3,10,.8)">'
      '<div style="font-weight:700;font-size:48px;line-height:1">Sígueme</div><div style="font-family:Anton;font-size:104px;line-height:1.02">EL LOG</div>'
      '<div style="font-weight:700;font-size:44px;line-height:1.1">cada semana · Armando</div></div>', 96.4, fx='lado', x=54, y=1230, d=.4)
sello('Seguir ✓', 560, 1500, 97.4, px=84, color=VER, rot=-4)
S(95.9, 'whoosh', .8, .8); S(96.4, 'whoosh', .3); S(97.81, 'bum', g=.8)

CAPS = [(0.0, 'Go y Rust'), (8.35, 'Tu código'), (16.15, 'Beta'), (24.9, 'La prueba'), (33.55, 'Procesador'), (40.75, 'Go'), (52.85, 'Lo malo de Go'),
        (59.9, 'Rust'), (68.3, 'Lo malo de Rust'), (72.5, 'PHP'), (79.75, 'Ojo'), (84.8, '¿Cuál elijo?'), (95.9, 'Cierre')]
CORRIDO = ['Laravel ahora existe en Go y en Rust', 'Laravel Rust: beta desde el 1 de diciembre', 'Laravel Go: beta desde el 2 de diciembre',
           'Los dos son gratis y de código abierto', 'Ojo: siguen en beta y todavía pueden cambiar']

if __name__ == '__main__':
    mundo = open(os.path.join(AQUI, 'ellog-20-directo.js')).read()
    n, ndom = D.escribe(mundo, CAPS, CORRIDO, T)
    n3 = len(re.findall(r'\bE\(', mundo))
    print(f'{n} páginas · {ndom} rótulos DOM animados (+ los gráficos 3D: ver window.__n3 en _todo.html) · {len(D.SFX)} efectos')
