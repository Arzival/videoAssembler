"""Devlog 1 · «¿cómo hago mis videos?» · propuesta A «Plastilina fluida» (plastilina_viva.py).
La misma plastilina (pastel, gordita, mate, con canto y sombra) pero viva: una sola masa a 30 cps con resortes que cae, se abre
en tarjeta, se parte, se funde, rueda a la zona libre de la toma siguiente y se vuelve la tarjeta que sigue. Flechas, contornos y
lupa de plastilina señalan cosas reales de la toma (la vista previa del editor, el monitor, la palma). Dos escenas-acción a
pantalla completa: voz → texto → tijeras que quitan silencios y errores → guion que se ensambla con un cabezal que corre en
tiempo real sobre las palabras; y la carrera 9 min (solo la Mac) contra 2.5 min (Mac + Legion).
Tiempos = timeline final de devlog/1 (154.70 s), anclados a palabras de voz/palabras.json con W().
Zonas libres medidas en los cuadros reales (proxies): 5957 y 5959 → arriba hasta y≈590; 5958 → arriba hasta y≈650; 5960 →
columna derecha (lámpara + monitor del grafo, que no es la demo); 5962–5964 → columna derecha x 600–1050; 5965 → franja
y 150–430; 5967 → arriba hasta y≈700; 5968 → arriba hasta y≈540.
Uso: SALIDA=~/Documents/Videos/devlog/1/animaciones-v2a REL=devlog/1/animaciones-v2a python3 ejemplos/devlog01-plastilina-v2a.py [ids…]
     (SOLO_HTML=1 solo escribe los HTML; siempre escribe lote.json y, sin ids, overlays.json, escenas.json y efectos.json)
Prefijo de archivos: «dv2a-».
"""
import json, os, re, subprocess, sys, unicodedata
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import plastilina_viva as PV
import ellog_gloss as G
from plastilina_viva import N

HERE = os.path.dirname(os.path.abspath(__file__))
CAP = os.path.join(HERE, '..', 'capturar.ts')
VID = os.path.expanduser('~/Documents/Videos/devlog/1')
OUT = os.path.abspath(os.environ.get('SALIDA', os.path.join(VID, 'animaciones-v2a')))
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
PRE = 'dv2a-'
FIN = 154.70
C = PV.PAS
VERDE, AZUL, ROSA = '#2f9e6a', '#3f6fe0', '#e0457b'

_PAL = json.load(open(os.path.join(VID, 'voz', 'palabras.json')))['words']


def _n(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^a-z0-9ñ%]', '', ''.join(c for c in s if unicodedata.category(c) != 'Mn'))


def W(palabra, n=1, desde=0.0):
    """Inicio de la n-ésima vez que se dice `palabra` desde el segundo `desde` (video final)."""
    k = 0
    for w in _PAL:
        if w['start'] >= desde and _n(w['word']) == _n(palabra):
            k += 1
            if k == n:
                return round(w['start'], 2)
    raise KeyError(f'{palabra} n={n} desde {desde}')


M = PV.Mundo()
sb = lambda txt, size=32, extra='': f'<div class="sb" style="font-size:{size}px;{extra}">{txt}</div>'

# ═════════ 0:00 · toma 5957 · «Todas esas animaciones las hizo Claude y tú puedes tener un video así sin saber editar»
PREV = (340, 790, 285, 470)             # vista previa del editor en el monitor (x, y, w, h)
a = M.cae(0.05, 330, 310, 560, 230, 'blanco'); M.fx(0.45, 'golpe', g=.6)
a.txt('Todo esto<br>lo animó…', 0.6, 2.45, size=76)
M.contorno(W('animaciones'), 3.4, *PREV, color='limon'); M.fx(W('animaciones'), 'lapiz', dur=.6)
M.flecha(0.95, 3.3, (360, 440), (470, 770), color='rojo')
b = a.parte(W('cloud') - .05, x=850, y=320, w=380, h=200, c='rosa'); M.fx(W('cloud'), 'pop')
b.txt('Claude', W('cloud') + .15, 4.1, size=104, extra=f'color:{ROSA}')
M.nodo(PV.i_chispa(84), W('cloud') + .3, 4.1, 1000, 215, capa='b', spin=50)
a.a(2.4, .5, w=600, h=230, x=340)
a.txt('Tú puedes tener<br>un video así', W('puedes'), 5.15, size=64)
b.a(4.1, .5, c='limon', w=380, h=200)
b.txt('sin saber<br>editar', W('sin'), 5.15, size=68); M.fx(W('sin'), 'pop')
b.funde(5.15, a, .3)
a.bola(5.2, x=540, y=300, d=.35)

# ═════════ 0:05 · toma 5958 (5.55–17.02; la laptop de cerca: libre arriba hasta y≈650)
# «si tú ya usas Claude Code, el sistema es completamente gratis»
a.a(5.6, .6, w=780, h=170, x=540, y=280, c='durazno')
a.txt('¿Ya usas Claude Code?', W('usas') - .3, 9.95, size=66)
b = a.parte(W('completamente') - .1, x=540, y=500, w=560, h=200, c='menta'); M.fx(W('completamente'), 'pop')
b.txt('completamente', W('completamente') + .1, 9.95, size=38, dy=-52, cls='sb')
b.txt('gratis', W('gratis'), 9.95, size=104, dy=22, extra=f'color:{VERDE}'); M.fx(W('gratis'), 'palomita')
# «Solamente vienes aquí, clonas mi repo y listo, le dices que lea el README y le pides que te cree un video»
b.funde(9.95, a, .35)
a.a(10.0, .6, w=940, h=120, x=540, y=225, c='blanco'); M.fx(10.05, 'abre')      # crece con cada paso (borde de arriba fijo en y=165)
a.txt('solamente:', 10.35, 16.3, size=36, dx=60, dy=38, anc='tl', cls='sb')
PASOS = [('clonas mi repo', W('clonas'), W('listo')), ('«lee el README»', W('dices'), W('pides') - .25), ('«créame un video»', W('pides'), W('video', 1, 16) + .1)]
for i, (tx, t, tp) in enumerate(PASOS):
    y = 100 + i * 118
    a.txt(f'<span style="color:{AZUL}">{i + 1}</span>&ensp;{tx}', t, 16.3 + i * .04, size=66, dx=60, dy=y, anc='tl')
    a.a(t - .25, .5, h=230 + i * 120, y=280 + i * 60)
    a.palomita(tp, 16.3, dx=820, dy=y - 2, tam=72); M.fx(tp, 'palomita')
M.flecha(W('aqui') - .1, 12.75, (300, 660), (360, 830), color='rojo', curva=-.2)      # «vienes aquí»: el repo en la pantalla
a.bola(16.35, x=200, y=330, d=.35)

# ═════════ 0:17 · toma 5959 (17.02–24.39; libre arriba hasta y≈590)
# «Me han preguntado cómo es que hago mis videos y sí, uso Claude Code. Pero ojo, Claude Code no edita solamente a mano»
a.a(16.75, .6, w=700, h=240, x=420, y=300, c='blanco'); M.fx(16.8, 'pop')
cola = a.parte(16.95, x=150, y=455, w=70, h=70, k=.2)                 # colita del globo de comentario
a.txt('me han preguntado:', 17.0, 20.6, size=32, dx=50, dy=34, anc='tl', cls='sb')
a.txt('«¿Cómo haces<br>tus videos?»', W('como') - .2, 20.6, size=70, dy=22)
b = a.parte(W('si', 1, 19), x=790, y=520, w=500, h=130, c='menta'); M.fx(W('si', 1, 19), 'pop')
b.txt('Sí: Claude Code', W('uso') - .1, 21.35, size=48, dx=-44)
b.palomita(W('cloud', 1, 19.5), 21.35, dx=424, dy=36, tam=56); M.fx(W('cloud', 1, 19.5), 'palomita')
cola.funde(20.6, a, .25)
a.a(20.65, .6, w=540, h=210, x=340, y=300, c='limon'); M.fx(W('ojo'), 'aviso', g=.5)
a.txt('pero ojo', W('ojo') - .25, 23.5, size=92, dx=-70)
a.icono(PV.i_ojo(120), W('ojo'), 23.5, dx=185, dy=0, bob=(7, 5))
b.a(21.4, .5, c='rosa', w=560, h=170, x=770, y=520)
b.txt('no edita<br>solamente a mano', W('edita') - .15, 23.5, size=50)
b.funde(23.5, a, .3)
a.bola(23.55, x=800, y=260, d=.4)

# ═════════ 0:24 · toma 5960 (24.39–32.05; la demo está en el monitor izquierdo: se usa la columna derecha)
# «Yo solo grabo mis tomas con el teléfono y también mi voz. Ya después le digo qué video es el que quiero. Reviso y apruebo»
a.a(24.1, .65, w=550, h=520, x=790, y=420, c='blanco'); M.fx(24.15, 'abre')
a.txt('yo solo:', 24.25, 30.95, size=36, dx=46, dy=34, anc='tl', cls='sb')
MIO = [('grabo mis tomas', W('grabo'), PV.i_camara(64)), ('grabo mi voz', W('voz', 1, 26), PV.i_micro(64)),
       ('le digo qué video', W('digo'), PV.i_chispa(60, '#ff9f43')), ('reviso y apruebo', W('reviso'), PV.i_lupa(64))]
for i, (tx, t, ic) in enumerate(MIO):
    y = 96 + i * 104
    a.icono(ic, t, 30.95, dx=74, dy=y + 30, anc='tl')
    a.txt(tx, t + .05, 30.95 + i * .03, size=42, dx=124, dy=y + 8, anc='tl')
    tp = W('apruebo') if i == 3 else t + .75
    a.palomita(tp, 30.95, dx=486, dy=y + 6, tam=46); M.fx(tp, 'palomita', g=.8)
a.bola(31.0, d=.3, c='#e1f1ff')
a.brinca(31.2, 540, 900, alto=120, d=.35)
a.fin(31.6)
M.fx(31.55, 'sube', dur=.4, g=.6)

# ═════════ 0:31 · ESCENA 1 (31.55–51.95) · voz → texto → fuera silencios y errores → guion
S1, E1 = 31.55, 51.95
T_Q, T_D = W('quita'), W('despues', 1, 42)
# — fase 1 · «Primero Claude pasa mi voz a texto, palabra por palabra. Eso corre en mi propia computadora»
M.palabras(['Mi voz', 'a *texto*'], 31.85, T_Q - .45, y=195, size=150)
M.nodo(PV.i_micro(150), 31.95, T_Q - .45, 100, 770, capa='b', bob=(6, 4))
BAR = []
for i in range(13):
    m = M.masa(31.95 + i * .025, 205 + i * 63, 770, 44, 6, 'azul', r=22)
    m.a(31.95 + i * .025, .4, h=56)
    m.e['osc'] = [230, 9 + (i * 37 % 7), i * 1.7, 32.2, T_Q - .5]
    BAR.append(m)
PILL = []
for i, (p, n) in enumerate((('palabra', 1), ('por', 1), ('palabra', 2))):
    t = W(p, n, 33.5)
    m = BAR[3 + i * 3].parte(t - .12, x=350, y=985 + i * 100, w=560, h=86, c='blanco', k=1); M.fx(t, 'blip')
    m.txt(f'<span style="color:{AZUL}">[{t:05.2f}]</span>&ensp;{p}', t + .05, T_Q - .45, size=52, cls='code')
    PILL.append(m)
lap = M.nodo(PV.i_laptop(300, '#d9d4dc', '#9fd3ff'), W('computadora') - .35, T_Q - .4, 850, 1040, capa='b', entra='cae'); M.fx(W('computadora'), 'golpe', g=.5)
M.nodo(PV.i_candado(92), W('computadora') + .1, T_Q - .4, 850, 1010, capa='b')
cap = M.cae(W('corre') - .3, 540, 1560, 880, 150, 'azul')
cap.txt('en mi propia computadora', W('propia') - .1, T_Q - .45, size=58, cls='bt cl')
# — fase 2 · «y luego quita los silencios y también todos los errores que cometí a la hora de grabar»
M.palabras(['Quita los'], T_Q, T_D - .5, y=195, size=120)
M.palabras(['*silencios*'], W('silencios'), T_D - .47, y=318, size=120)
M.palabras(['y *errores*'], W('errores') - .3, T_D - .44, y=441, size=120)
SEG = [('v', 190), ('s', 110), ('v', 150), ('e', 150), ('v', 130), ('s', 100), ('v', 110)]
YS = 880
segs, x = [], 70
for k, w in SEG:
    m = M.masa(T_Q - .5, x + w / 2, YS, w, 20, {'v': 'azul', 's': '#cfc6cf', 'e': 'rojo'}[k], r=30)
    m.a(T_Q - .45, .5, h={'v': 140, 's': 46, 'e': 140}[k])
    segs.append([k, w, m, x + w / 2])
    x += w
for i, m in enumerate(BAR):                                  # la onda se funde en la tira
    xb = 205 + i * 63
    m.funde(T_Q - .5, min(segs, key=lambda s: abs(s[3] - xb))[2], .3)
for m in PILL:
    m.funde(T_Q - .5, segs[1][2], .35)
cap.a(T_Q - .5, .6, c='negro', w=760, h=84, y=1580)          # la base azul se vuelve la charola a donde cae lo cortado
cap.txt('fuera', W('silencios') + .5, T_D - .5, size=44, cls='bt cl')
segs[1][2].txt('silencio', T_Q + .1, W('silencios') + .15, size=34, dy=-70, cls='sb')
segs[5][2].txt('silencio', T_Q + .2, W('silencios') + .75, size=34, dy=-70, cls='sb')
segs[3][2].txt('error', T_Q + .3, W('errores') + .1, size=46, cls='bt cl')
tj = M.nodo('', T_Q + .1, 41.6, 1300, YS + 145, entra=None, sale=None)
h1 = M.nodo(PV.i_hoja_tijera(190, '#ff9f43'), T_Q + .1, 41.6, sigue=tj, capa='b', entra=None, sale=None, rot=-20)
h2 = M.nodo(PV.i_hoja_tijera(190, '#ff9f43', espejo=True), T_Q + .1, 41.6, sigue=tj, capa='b', entra=None, sale=None, rot=20)
vivos = list(segs)


def corta(seg, t, caex, rot):
    """La tijera llega bajo el tramo, corta, el tramo cae a la charola y la tira se cierra."""
    tj.a(t - .42, .38, 's', x=seg[2].en(t - .42)['x'])
    for h, s in ((h1, -1), (h2, 1)):
        h.a(t - .08, .08, 'i', rot=0); h.a(t + .02, .3, 's', rot=20 * s)
    M.fx(t, 'clic')
    m = seg[2]
    m.a(t + .04, .5, 'q', y=1544 - m.en(t)['h'] / 2); m.a(t + .04, .5, 'l', x=caex, rot=rot)
    m.a(t + .54, .08, 'o', h=m.en(t)['h'] * .6); m.a(t + .62, .4, 's', h=m.en(t)['h'])
    M.fx(t + .54, 'encima', g=.7)
    vivos.remove(seg)
    x = 540 - sum(s[1] for s in vivos) / 2
    for s in vivos:
        s[2].a(t + .12, .55, 's', x=x + s[1] / 2)
        x += s[1]


corta(segs[1], W('silencios') + .15, 330, -14)
corta(segs[5], W('silencios') + .75, 740, 11)
corta(segs[3], W('errores') + .1, 540, -6)
tj.a(41.05, .5, 'i', x=1320)
limpia = vivos[0][2]
M.palomita(W('grabar'), T_D + 1.25, 860, YS - 60, tam=110); M.fx(W('grabar'), 'palomita')
M.texto('voz limpia', W('grabar') + .1, T_D + 1.25, 540, YS - 120, size=44, cls='sb')
for s in vivos:
    s[2].a(W('grabar'), .5, 'g', h=156)
# — fase 3 · «escribe un guion para la animación. Cada escena entra justo cuando digo una palabra. Por ejemplo, el logo de Arc…»
for s in (segs[1], segs[5], segs[3]):
    s[2].funde(T_D - .5, cap, .3)
cap.a(T_D - .2, .45, 'i', y=2100).fin(T_D + .3)
M.palabras(['Escribe', 'el *guion*'], W('escribe') - .2, None, y=195, size=150)
for s in vivos[1:]:
    s[2].funde(T_D + 1.25, limpia, .3)
limpia.a(T_D + 1.3, .7, x=540, y=850, w=940, h=520, c='blanco', r=70); M.fx(T_D + 1.35, 'abre')
GUION = [('<b>"plantilla"</b>: "logo"', W('guion'), 'cielo', -700), ('<b>"logo"</b>: "arc"', W('animacion'), 'lila', 1780),
         ('<b>"entra"</b>: { "palabra": <i>"Arc"</i> }', W('entra', 1, 47), 'limon', -700)]
FILAS = []
for i, (tx, t, col, x0) in enumerate(GUION):
    m = M.masa(t - .3, x0, 700 + i * 150, 850, 118, col, r=50)
    m.a(t - .3, .6, 's', x=540); M.fx(t - .05, 'encima')
    m.txt(tx, t + .05, None, size=50, cls='code')
    FILAS.append(m)
FILAS[2].a(W('palabra', 1, 49), .12, 'o', h=150); FILAS[2].a(W('palabra', 1, 49) + .12, .5, 'g', h=118)
FILAS[2].a(W('palabra', 1, 49), .3, c='durazno')
# línea de tiempo con las palabras: el cabezal corre en tiempo real y cada palabra dispara su pieza del guion
T0, T1, X0, X1 = W('escribe'), W('ark'), 90, 925
xt = lambda t: X0 + (X1 - X0) * (t - T0) / (T1 - T0)
via = M.masa(T_D + 1.2, X0, 1650, 40, 44, 'negro', r=22)
via.a(T_D + 1.2, .6, 'o', w=950, x=540)
for p, t, w in (('guion', W('guion'), 180), ('escena', W('escena'), 200), ('palabra', W('palabra', 1, 49), 220), ('Arc', W('ark'), 140)):
    m = M.masa(T_D + 1.5, xt(t), 1650, 30, 30, 'limon', r=42)
    m.a(T_D + 1.5, .5, w=w, h=84)
    m.txt(p, T_D + 1.6, None, size=44)
    m.a(t - .02, .1, 'o', y=1625, h=100); m.a(t + .08, .5, 'g', y=1650, h=84); m.a(t, .2, c='menta')
    if p != 'Arc':
        M.fx(t, 'tic')
cab = M.masa(T_D + 1.3, X0, -100, 70, 70, 'rojo', libre=True)
cab.a(T_D + 1.3, .35, 'q', y=1545)
cab.a(T0, T1 - T0, 'l', x=X1)
ARC = G.svgpath('arc')
cab.a(T1 - .02, .45, w=170, h=170, y=1470, r=90); M.fx(T1, 'pop')
glifo = M.nodo(PV._svg(f'<g transform="translate(19 19) scale(2.6)"><path d="{ARC}" fill="#fff8ef"/></g>', 170), T1 + .05, 53.78, sigue=cab, capa='b', libre=True)
CLIP1 = dict(x=540, y=[[S1, 900], [E1 - .5, 1470, .01, 'l']], r=[[S1, 60], [S1, 2300, .45, 'q'], [E1 - .4, 0, .38, 'e']])
CLIP1['x'] = [[S1, 540], [E1 - .5, X1, .01, 'l']]
M.fx(E1 - .3, 'cierra')
M.corta(E1, menos=[cab, glifo])

# ═════════ 0:52 · toma 5961 · la ficha de Arc brinca y cae en la palma abierta «cuando yo digo ARC» (palma medida cuadro a cuadro)
T_ARC = W('ark', 2)
cab.brinca(52.0, 500, 1085, alto=150, d=.4)
cab.a(52.4, .08, 'o', h=130, w=200); cab.a(52.48, .4, 's', h=170, w=170)
cab.brinca(T_ARC - .38, 772, 1352, alto=330, d=.4); M.fx(T_ARC + .02, 'golpe', g=.8)
cab.a(T_ARC + .02, .08, 'o', h=110, w=215); cab.a(T_ARC + .1, .45, 'g', h=160, w=160)
cab.a(53.45, .2, 'e', x=800, y=1368)
cab.a(53.62, .1, 'e', x=820, y=1400)

# ═════════ 0:54 · tomas 5962–5963 (cerca: la vista previa ocupa x 160–600 → columna derecha x 600–1050)
# «Y aquí viene lo importante: Claude no escribe código nuevo en cada video, solo va cambiando los datos que están en pantalla»
a = cab
a.a(53.7, .25, 'e', w=110, h=110)
a.brinca(53.7, 825, 250, alto=500, d=.5)
a = a.relevo(54.2)
a.a(54.2, .6, w=440, h=150, c='limon', r=60); M.fx(54.2, 'golpe', g=.5)
a.txt('lo importante', W('importante') - .3, 56.2, size=56)
a.a(56.25, .55, w=440, h=200, y=275, c='rosa')
a.txt('código<br>nuevo', W('codigo') - .15, 58.55, size=66)
M.trazo('M655 300 Q825 240 995 262', W('nuevo') + .15, 58.55, 'rojo', 20, .3); M.fx(W('nuevo') + .15, 'lapiz', dur=.3)
a.a(58.6, .6, w=450, h=280, y=315, c='blanco')
a.txt('<b>"titulo"</b>:', W('cambiando') - .2, 62.2, size=46, dx=40, dy=38, anc='tl', cls='code')
v = a.parte(W('cambiando'), x=825, y=375, w=400, h=110, c='cielo', k=.3, libre=True)
VALS = [('"Arc se apaga"', W('cambiando') + .15, 'cielo'), ('"PHP2Shell"', W('datos'), 'lila'), ('"Laravel"', W('mostrandose'), 'durazno')]
for i, (tx, t, col) in enumerate(VALS):
    t1 = VALS[i + 1][1] if i + 1 < len(VALS) else 62.2
    v.txt(tx, t, t1, size=44, cls='code', extra=f'color:{AZUL}')
    if i:
        v.a(t - .1, .1, 'o', h=70, w=430); v.a(t, .45, 'g', h=110, w=400); v.a(t - .1, .25, c=col); M.fx(t, 'blip')
c = a.parte(W('datos') + .2, x=825, y=560, w=440, h=150, c='menta'); M.fx(W('datos') + .2, 'pop')
c.txt('solo cambian<br>los datos', W('datos') + .4, 62.2, size=46, extra=f'color:{VERDE}')
M.flecha(W('pantalla') - .2, 62.3, (610, 640), (470, 700), 'rojo', curva=.25)
v.funde(62.2, a, .25); c.funde(62.2, a, .3)
# «Por eso le puedo pedir video tras video, cada animación es una página web y un navegador escondido graba… con transparencia»
a.a(62.3, .55, w=430, h=120, y=230, c='blanco')
a.txt('video tras video', W('video', 1, 63.3) - .15, 64.75, size=48)
TIL = []
for i, (t, col) in enumerate(((W('video', 1, 63.3), 'lila'), (W('tras'), 'cielo'), (W('video', 1, 64.2), 'durazno'))):
    m = a.parte(t, x=690 + i * 135, y=420, w=112, h=170, c=col, k=.4); M.fx(t, 'pop', g=.8)
    m.a(t, .1, r=30)
    m.icono(PV._svg('<path d="M30 20 L82 50 L30 80Z" fill="#fff8ef" stroke="#fff8ef" stroke-width="10" stroke-linejoin="round"/>', 54), t + .15, 64.75)
    TIL.append(m)
for m in TIL:
    m.funde(64.75, a, .3)
a.a(64.85, .6, w=440, h=290, y=315, c='blanco')
M.nodo(PV.i_ventana(408, 258, 'escena.html'), W('pagina') - .25, 71.25, 825, 315)
a.txt('una<br>página web', W('pagina'), 71.25, size=50, dy=34)
b = a.parte(W('navegador'), x=825, y=560, w=440, h=110, c='negro'); M.fx(W('navegador'), 'pop')
b.txt('navegador escondido', W('navegador') + .15, 71.25, size=38, cls='bt cl')
c = b.parte(W('graba') - .1, x=825, y=720, w=280, h=120, c='rojo'); M.fx(W('graba'), 'tic')
c.icono(PV.i_punto(40, '#fff8ef'), W('graba'), W('transparencia') - .2, dx=-78)
c.txt('graba', W('graba') + .05, W('transparencia') - .2, size=52, dx=22, cls='bt cl')
c.a(W('transparencia') - .2, .55, w=440, h=170, c='lila', y=745); M.fx(W('transparencia'), 'pop')
DAMERO = PV._svg(''.join(f'<rect x="{x * 25}" y="{y * 25}" width="25" height="25" fill="{"#fff8ef" if (x + y) % 2 else "#b9a9b5"}"/>' for x in range(4) for y in range(4)), 96)
c.icono(f'<div style="border-radius:22px;overflow:hidden">{DAMERO}</div>', W('transparencia'), 71.25, dx=-145)
c.txt('.webm', W('transparencia') - .05, 71.25, size=60, dx=50, dy=-26)
c.txt('con transparencia', W('transparencia') + .15, 71.25, size=28, dx=50, dy=34, cls='sb')
c.funde(71.25, a, .3); b.funde(71.25, a, .3)
a.sale(71.3, 'der', d=.3)

# «Al principio estaba ocupando HyperFrames, pero… tomé esa idea base y al final terminé construyendo este motor de animaciones»
a = M.cae(71.95, 825, 255, 440, 180, 'blanco'); M.fx(72.35, 'golpe', g=.6)
a.txt('al principio', 72.5, 77.3, size=32, dy=-44, cls='sb')
a.txt('HyperFrames', W('hyperframes') - .2, 77.3, size=62, dy=18)
b = a.parte(W('tome'), x=825, y=475, w=440, h=140, c='limon'); M.fx(W('tome'), 'pop')
b.icono(PV.i_foco(96), W('idea') - .2, 77.65, dx=-150, bob=(5, 4))
b.txt('la idea<br>base', W('idea'), 77.65, size=50, dx=50)
a.funde(77.35, b, .35)
b.a(77.7, .6, w=450, h=400, y=420, c='rosa'); M.fx(W('construyendo'), 'abre')
b.icono(PV.i_engrane(170, '#9b6bff'), W('construyendo'), 80.7, dx=-62, dy=-78, spin=70)
b.icono(PV.i_engrane(120, '#ff9f43', 6), W('construyendo') + .25, 80.7, dx=84, dy=-112, spin=-93, rot=14)
b.txt('este motor', W('motor') - .1, 80.7, size=70, dy=62, extra=f'color:{ROSA}'); M.fx(W('motor'), 'golpe', g=.5)
b.txt('de animaciones', W('animaciones', 1, 79), 80.7, size=44, dy=132)
b.sale(80.75, 'der', d=.3)

# ═════════ 1:21 · toma 5964 (vista previa en x 260–550, y 360–870)
# «Y antes de renderizarlo lo veo en vivo en el editor; con el modo de comparar puedo ver hasta 4 videos a la vez»
a = M.cae(81.45, 825, 210, 440, 90, 'blanco'); M.fx(81.85, 'golpe', g=.6)
a.txt('antes del render', 82.0, 89.25, size=32, dx=96, dy=26, anc='tl', cls='sb')
a.a(W('vivo') - .3, .5, h=180, y=255)
a.icono(PV.i_punto(46), W('vivo'), 89.25, dx=-150, dy=20)
a.txt('en vivo', W('vivo') - .15, 89.25, size=76, dx=30, dy=18)
M.flecha(W('editor') - .5, 85.7, (610, 330), (540, 470), 'rojo', curva=.3)
M.contorno(W('editor') - .2, 85.7, 262, 352, 292, 528, color='limon'); M.fx(W('editor') - .2, 'lapiz', dur=.6)
b = a.parte(W('comparar') - .15, x=825, y=580, w=450, h=370, c='cielo'); M.fx(W('comparar'), 'pop')
b.txt('modo comparar', W('comparar'), 89.25, size=34, dy=-140, cls='sb')
t2, t4 = W('ver', 1, 86), W('4')
m0 = b.parte(W('comparar') + .25, x=825, y=555, w=84, h=136, c='blanco', k=.2, libre=True); m0.a(W('comparar') + .25, .1, r=24)
m1 = m0.parte(t2, x=880, k=1); m0.a(t2, .5, x=770); M.fx(t2, 'pop', g=.7)
m2 = m0.parte(t4, x=675, k=1); m3 = m1.parte(t4, x=975, k=1); m0.a(t4, .5, x=775); m1.a(t4, .5, x=875); M.fx(t4, 'pop')
b.txt(f'hasta {N([(0, 1), (t2, 2, .15), (t4, 4, .15)])} videos', W('puedo', 1, 86), 89.25, size=56, dy=92, extra=f'color:{AZUL}')
b.txt('a la vez', W('vez'), 89.25, size=34, dy=142, cls='sb')
for m in (m0, m1, m2, m3):
    m.funde(89.25, b, .25)
b.funde(89.35, a, .3)
a.bola(89.4, x=290, y=290, d=.4)

# ═════════ 1:30 · toma 5965 (modo comparar a todo lo ancho → franja y 150–430)
# «El Log lleva más o menos unas 140 animaciones; desde que inicio… grabar el audio hasta la parte final, unos 45 minutos»
a.a(89.85, .6, w=480, h=250, x=290, y=292, c='blanco')
a.txt('El Log lleva', 90.0, 101.6, size=34, dy=-84, cls='sb')
a.txt('~' + N([(0, 0), (W('140') - .5, 140, 1.1)]), W('unas'), 101.6, size=124, dy=-8, extra='color:#ff6b6b'); M.fx(W('140') - .5, 'sube', dur=1.0, g=.5)
a.txt('animaciones', W('animaciones', 1, 92), 101.6, size=36, dy=84, cls='sb')
M.flecha(90.2, 92.4, (150, 430), (190, 520), 'rojo', curva=.2, dur=.35)
b = a.parte(W('desde') - .1, x=790, y=292, w=460, h=250, c='cielo'); M.fx(W('desde'), 'pop')
b.icono(PV.i_reloj(120), W('desde') + .15, 101.6, dx=-150, dy=-30)
b.icono(PV.i_manecilla(120), W('desde') + .15, 101.6, dx=-150, dy=-30, spin=300)
b.txt('del audio al final', W('audio') - .2, 101.6, size=30, dx=62, dy=-88, cls='sb')
b.txt(N([(0, 0), (W('45') - .6, 45, 1.0)]) + ' min', W('unos', 1, 100) - .2, 101.6, size=92, dx=64, dy=-22, extra=f'color:{AZUL}'); M.fx(W('45') - .6, 'sube', dur=.9, g=.5)
pr = b.parte(W('inicio'), x=790, y=375, w=60, h=40, c='azul', k=.1, libre=True)
pr.a(W('inicio'), W('final', 1, 98) + .4 - W('inicio'), 'l', w=400)
pr.a(W('final', 1, 98) + .4, .4, 'g', h=44)
# «Para hacer esto más rápido ocupo las dos computadoras: lo que estamos viendo aquí es la Mac… y la Legion… de mi homelab»
pr.funde(101.6, b, .25)
b.funde(101.7, a, .35)
a.a(101.8, .65, w=640, h=210, x=540, y=292, c='limon'); M.fx(101.85, 'pop')
a.icono(PV.i_rayo(130, '#ff9f43'), W('rapido') - .1, 104.3, dx=-230, bob=(6, 6))
a.txt('más rápido', W('mas', 1, 102.5) - .15, 104.3, size=88, dx=60); M.fx(W('rapido'), 'golpe', g=.5)
a.a(104.35, .6, w=440, h=240, x=290, c='cielo')
b = a.parte(104.35, x=790, y=292, w=440, h=240, c='lila', k=.8); M.fx(W('dos', 1, 104), 'pop')
a.icono(PV.i_laptop(150, '#d9d4dc', '#9fd3ff'), W('dos', 1, 104), 112.25, dx=-110)
b.icono(PV.i_laptop(150, '#3b3340', '#9b6bff'), W('computadoras'), 112.25, dx=-110)
a.txt('compu 1', W('dos', 1, 104) + .1, W('mac') - .1, size=52, dx=90)
b.txt('compu 2', W('computadoras') + .1, W('legion') - .1, size=52, dx=90)
a.txt('Mac', W('mac'), 112.25, size=84, dx=90); M.fx(W('mac'), 'blip')
M.flecha(W('aqui', 1, 107) - .15, 108.9, (290, 425), (330, 530), 'rojo', curva=-.2, dur=.35)
b.txt('Legion', W('legion'), 112.25, size=68, dx=92, dy=-22); M.fx(W('legion'), 'blip')
b.txt('mi homelab', W('home'), 112.25, size=30, dx=92, dy=40, cls='sb')
a.bola(112.3, x=440, y=300, d=.4, c='azul')
b.bola(112.3, x=640, y=300, d=.4, c='morado')

# ═════════ 1:53 · ESCENA 2 (112.75–124.45) · la carrera: 9 min con una compu contra 2.5 min con dos
S2, E2 = 112.75, 124.45
CLIP2 = dict(x=540, y=300, r=[[S2, 190], [S2, 2300, .45, 'q'], [E2 - .55, 0, .5, 'e']])
M.fx(S2, 'sube', dur=.4, g=.6)
M.palabras(['Grabar las', '*animaciones*'], W('grabacion') - .25, None, y=190, size=118)
T9, TA, TDIV, T2 = W('9'), W('ahora'), W('dividiendo'), W('2', 1, 121)
# carril 1 · antes, solo la Mac
M.texto('antes · solo la Mac', S2 + .3, None, 70, 520, size=42, cls='sb', al='l')
a.a(S2 + .15, .5, x=125, y=660, w=110, h=110, c='azul')
t0 = W('tardaba')
a.a(t0, T9 + .35 - t0, 'l', w=800, x=470)
a.a(T9 + .35, .12, 'o', h=128); a.a(T9 + .47, .5, 'g', h=110); M.fx(T9 + .35, 'golpe', g=.7)
a.icono(PV.i_laptop(120, '#d9d4dc', '#9fd3ff'), S2 + .5, None, dx=80, anc='r', bob=(4, 9))
a.txt(N([(0, 0), (t0, 9, T9 + .35 - t0, 'l')]) + ' min', t0, None, size=70, dx=-125, anc='r', cls='bt cl'); M.fx(t0, 'sube', dur=1.6, g=.4)
# carril 2 · ahora, Mac + Legion: el trabajo se divide
M.texto('ahora · Mac + Legion', TA, None, 70, 838, size=42, cls='sb', al='l')
b.a(S2 + .15, .5, x=125, y=1025, w=110, h=110, c='morado')
m2 = b.parte(TDIV, y=1090, k=1, d=.5); b.a(TDIV, .5, y=965); m2.a(TDIV, .3, c='azul'); M.fx(TDIV, 'pop')
BLO = []
for i in range(8):                                       # el trabajo: bloques que se reparten entre las dos
    t = TA + .2 + i * .07
    m = a.parte(t, x=300 + i * 78, y=780, w=58, h=58, c='durazno', k=.3, d=.5); m.a(t, .1, r=18)
    BLO.append(m)
M.fx(TA + .25, 'carta'); M.fx(TA + .5, 'carta')
for i, m in enumerate(BLO):
    t = TDIV + .35 + i * .16
    dest = b if i % 2 == 0 else m2
    m.brinca(t, 125, 965 if i % 2 == 0 else 1090, alto=60, d=.4)
    m.fin(t + .4)
    dest.a(t + .36, .08, 'o', w=128, h=96); dest.a(t + .44, .3, 'g', w=110, h=110)
    if i % 2 == 0:
        M.fx(t + .38, 'tic_suave')
b.a(W('dos', 1, 119) + .9, .4, h=84, w=110); m2.a(W('dos', 1, 119) + .9, .4, h=84, w=110)
b.icono(PV.i_laptop(100, '#3b3340', '#9b6bff'), W('dos', 1, 119), None, dx=70, anc='r', bob=(4, 11))
m2.icono(PV.i_laptop(100, '#d9d4dc', '#9fd3ff'), W('computadoras', 1, 119), None, dx=70, anc='r', bob=(4, 12, 2))
t0 = W('tardando')
for m in (b, m2):
    m.a(t0, T2 + .5 - t0, 'l', w=222, x=181)
    m.a(T2 + .5, .1, 'o', h=100); m.a(T2 + .6, .5, 'g', h=84)
M.fx(T2 + .5, 'palomita')
M.texto(N([(0, 0), (t0, 2.5, T2 + .5 - t0, 'l')], f='1') + ' min', t0, None, 720, 1020, size=128, extra=f'color:{VERDE}'); M.fx(t0, 'sube', dur=1.2, g=.4)
M.texto('en promedio', W('promedio'), None, 720, 1122, size=42, cls='sb')
# abajo: el cronómetro corre y las dos compus trabajan
M.nodo(PV.i_reloj(250), S2 + .6, None, 210, 1610, capa='b', entra='cae')
M.nodo(PV.i_manecilla(250), S2 + .9, None, 210, 1610, capa='b', spin=420)
M.nodo(PV.i_laptop(250, '#d9d4dc', '#9fd3ff'), W('dos', 1, 119), None, 560, 1600, capa='b', entra='cae', bob=(5, 7)); M.fx(W('dos', 1, 119) + .3, 'encima')
M.nodo(PV.i_laptop(250, '#3b3340', '#9b6bff'), W('computadoras', 1, 119), None, 860, 1600, capa='b', entra='cae', bob=(5, 7, 2)); M.fx(W('computadoras', 1, 119) + .3, 'encima')
M.texto('Mac', W('dos', 1, 119) + .3, None, 560, 1745, size=40, cls='sb')
M.texto('Legion', W('computadoras', 1, 119) + .3, None, 860, 1745, size=40, cls='sb')
sem = M.masa(E2 - .55, 540, 300, 8, 8, 'verde', libre=True).a(E2 - .55, .35, w=110, h=110)          # la mancha se recoge en esta bola, que sigue viva
M.fx(E2 - .45, 'cierra')
M.corta(E2, menos=[sem])

# ═════════ 2:04 · toma 5967 (monitor lejos: libre arriba hasta y≈700; vista previa en x 260–535, y 810–1135)
# «…Claude hace el trabajo pesado, pero aún así yo tengo que… estar revisando que el video completo… darle el visto bueno y… renderizarlo»
a = sem.relevo(E2)
a.a(E2 + .05, .6, w=480, h=150, x=300, y=280, c='limon'); M.fx(E2 + .1, 'pop')
a.txt('que quede claro:', W('claro') - .9, 126.45, size=50)
a.a(126.5, .55, h=240, y=300, c='cielo')
a.txt('Claude', W('cloud', 1, 126) - .05, 135.1, size=78, dx=-70, dy=-40)
a.txt('el trabajo pesado', W('trabajo'), 135.1, size=40, dy=52, cls='sb')
a.icono(PV.i_pesa(120), W('pesado') - .1, 135.1, dx=150, dy=-46, entra='cae', bob=(7, 5)); M.fx(W('pesado') + .2, 'golpe', g=.6)
b = a.parte(W('yo', 1, 129) - .15, x=795, y=300, w=450, h=240, c='rosa'); M.fx(W('yo', 1, 129), 'pop')
b.txt('Yo', W('yo', 1, 129), 135.1, size=78, dy=-44)
b.txt('reviso el video completo', W('revisando') - .1, 135.1, size=34, dy=50, cls='sb')
PV2 = (246, 684, 298, 476)
lu = M.nodo(PV.i_lupa(170), W('revisando'), 134.6, 800, 470, capa='b')
lu.a(W('revisando') + .45, .6, 's', x=430, y=800)
lu.a(131.6, .7, 'e', x=340, y=1040); lu.a(132.4, .7, 'e', x=470, y=1050); lu.a(133.2, .6, 'e', x=400, y=860)
M.contorno(W('video', 1, 131) - .1, 134.5, *PV2, color='limon'); M.fx(W('video', 1, 131) - .1, 'lapiz', dur=.6)
a.funde(135.15, b, .35)
b.a(135.2, .65, w=680, h=230, x=540, y=300, c='menta')
M.palomita(W('visto'), 138.3, 310, 300, tam=120, d=.35); M.fx(W('visto') + .1, 'palomita')
b.txt('visto bueno', W('visto') + .05, 138.3, size=74, dx=95, extra=f'color:{VERDE}'); M.fx(W('bueno'), 'sello', g=.7)
c = b.parte(W('ponga') - .1, x=540, y=520, w=680, h=120, c='blanco'); M.fx(W('ponga'), 'pop')
c.txt('render', W('ponga') + .1, 138.3, size=38, dx=40, dy=38, anc='tl', cls='sb')
c.txt(N([(0, 0), (W('renderizarlo', 1, 137), 100, 1.0)], f='p'), W('ponga') + .1, 138.3, size=44, dx=-85, anc='r')
pr = c.parte(W('ponga') + .15, x=410, y=520, w=60, h=44, c='verde', k=.1, libre=True)
pr.a(W('renderizarlo', 1, 137), 1.0, 'e', w=320, x=540)
pr.funde(138.3, c, .2); c.funde(138.3, b, .25)
b.sale(138.35, 'arriba', d=.25)

# ═════════ 2:18 · toma 5968 (libre arriba hasta y≈540)
# «si quieres videos animados sin saber editar, recuerda que el repo es 100% gratis. Te lo dejo en el link… en mi biografía»
a = M.cae(138.95, 540, 270, 640, 200, 'durazno'); M.fx(139.35, 'golpe', g=.6)
a.txt('videos animados', W('videos', 1, 139) - .1, 141.75, size=62, dy=-40)
a.txt('sin saber editar', W('sin', 1, 140), 141.75, size=50, dy=38)
a.a(141.8, .6, w=940, h=130, y=235, c='blanco'); M.fx(W('repo', 1, 142), 'abre')
a.txt('github.com/<b>Arzival</b>/videoAssembler', W('repo', 1, 142) - .2, 146.6, size=44, cls='code')
b = a.parte(W('100%') - .1, x=300, y=430, w=470, h=170, c='menta'); M.fx(W('100%'), 'pop')
b.txt(N([(0, 0), (W('100%') - .05, 100, .6)], f='p') + ' gratis', W('100%'), 146.6, size=70, extra=f'color:{VERDE}'); M.fx(W('gratis', 1, 143), 'palomita')
c = a.parte(W('link') - .15, x=795, y=430, w=450, h=170, c='limon'); M.fx(W('link'), 'pop')
c.icono(PV.i_eslabon(96), W('link'), 146.6, dx=-150, bob=(4, 5))
c.txt('el link', W('link') + .05, 146.6, size=58, dx=50, dy=-26)
c.txt('en mi biografía', W('biografia') - .1, 146.6, size=30, dx=50, dy=36, cls='sb')
b.funde(146.6, a, .3); c.funde(146.6, a, .3)
a.bola(146.7, x=300, y=330, d=.4)

# ═════════ 2:27 · Sígueme + «¿qué video harías tú gracias a que la IA ya lo puede animar? Nos vemos en un próximo commit»
a.a(147.15, .6, w=500, h=280, x=300, y=320, c='blanco')
a.txt('¿Qué video<br>harías tú?', W('que', 1, 147.5), None, size=72, dy=-36)
a.txt('la IA ya lo puede animar', W('ia') - .1, None, size=32, dy=92, cls='sb')
b = a.parte(W('tu', 1, 148.5) + .2, x=800, y=320, w=440, h=310, c='rosa'); M.fx(W('tu', 1, 148.5) + .2, 'pop')
b.txt('Sígueme', W('tu', 1, 148.5) + .4, None, size=32, dy=-112, cls='sb')
b.txt('Armando', W('tu', 1, 148.5) + .5, None, size=76, dy=-58)
b.txt('homelab · IA · código', W('tu', 1, 148.5) + .6, None, size=28, dy=-2, cls='sb')
TS = W('animar') + .15
bo = b.parte(W('tu', 1, 148.5) + .7, x=800, y=405, w=230, h=80, c='rojo', k=.2, libre=True)
bo.txt('Seguir', W('tu', 1, 148.5) + .85, TS, size=44, cls='bt cl')
bo.a(TS - .05, .1, 'o', h=56, w=260); bo.a(TS + .05, .5, 'g', h=80, w=330); bo.a(TS, .25, c='verde'); M.fx(TS, 'clic'); M.fx(TS + .15, 'palomita')
bo.txt('Siguiendo', TS + .05, None, size=44, dx=-30, cls='bt cl')
bo.palomita(TS + .15, None, dx=286, dy=40, tam=42, color='#fff8ef')
c = a.parte(W('nos'), x=300, y=545, w=500, h=100, c='negro'); M.fx(W('nos'), 'pop')
c.txt('<span style="color:#a8e6cf">$</span> git commit -m "nos vemos"', W('nos') + .2, None, size=32, cls='code cl')

# ═════════ piezas: cortes del mismo mundo (la masa continúa de una a la siguiente)
CORTES = [('c01-gancho', 0.0, 5.4), ('c02-repo', 5.4, 16.7), ('c03-pregunta', 16.7, 24.0), ('c04-mio', 24.0, S1),
          ('e1-voz', S1, E1, 'cielo', CLIP1, AZUL), ('m-arc', E1, 53.9), ('c05-datos', 53.9, 62.5), ('c06-web', 62.5, 71.75),
          ('c07-motor', 71.9, 81.2), ('c08-vivo', 81.4, 89.8), ('c09-numeros', 89.8, 101.8), ('c10-compus', 101.8, S2),
          ('e2-granja', S2, E2, 'menta', CLIP2, VERDE), ('c12-revisa', E2, 138.65), ('c13-gratis', 138.9, 147.1), ('seguir', 147.1, FIN)]
PIEZAS = []          # (id, inicio, fin, html, pantalla_completa)
for c in CORTES:
    pid, s, e = c[:3]
    if len(c) > 3:
        PIEZAS.append((pid, s, e, M.pagina(s, e, fondo=c[3], clip=c[4], ac=c[5]), True))
    else:
        PIEZAS.append((pid, s, e, M.pagina(s, e), False))

PESO = {'palomita': 3, 'golpe': 3, 'clic': 3, 'cierra': 3, 'sello': 3, 'sube': 2, 'pop': 2, 'abre': 2, 'encima': 2, 'aviso': 2}


def efectos(tope=44, aire=1.5):
    """De todos los golpes marcados en el guion se quedan los de más peso, con aire entre ellos (solo efectos puntuales, sin amontonar)."""
    out = []
    for e in sorted(M.FX, key=lambda e: (-PESO.get(e['tipo'], 1), e['t'])):
        if len(out) < tope and all(abs(e['t'] - o['t']) >= aire for o in out):
            out.append(e)
    return sorted(out, key=lambda e: e['t'])


if __name__ == '__main__':
    solo = set(sys.argv[1:])
    lote = []
    for pid, a_, b_, html, _ in PIEZAS:
        if solo and pid not in solo:
            continue
        path = f'{WORK}/{pid}.html'
        open(path, 'w').write(html)
        print('html', pid, f'{a_:7.2f}–{b_:7.2f}')
        lote.append(dict(html=path, dur=round(b_ - a_, 2), out=f'{OUT}/{PRE}{pid}.webm'))
    json.dump(lote, open(f'{OUT}/lote.json', 'w'), indent=1)
    if not solo:
        rel = os.environ.get('REL', 'devlog/1/animaciones-v2a')
        ovs = [{'file': f'{rel}/{PRE}{pid}.webm', 'html': f'{rel}/_html/{pid}.html', 'start': a_, 'end': round(min(b_, FIN), 2), 'trimIn': 0,
                'scale': 1, 'position': 'center'} for pid, a_, b_, _, _ in PIEZAS]
        json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=2, ensure_ascii=False)
        json.dump([[a_, b_] for _, a_, b_, _, full in PIEZAS if full], open(f'{OUT}/escenas.json', 'w'))
        fx = efectos()
        json.dump(fx, open(f'{OUT}/efectos.json', 'w'), indent=0, ensure_ascii=False)
        print(f'overlays.json · escenas.json · efectos.json ({len(fx)} de {len(M.FX)} golpes marcados)')
    if not os.environ.get('SOLO_HTML'):
        subprocess.run(['node', CAP, '--lote', f'{OUT}/lote.json'], check=True)
