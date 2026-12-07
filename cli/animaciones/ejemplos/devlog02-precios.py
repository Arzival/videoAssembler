"""Devlog 2 · «mi homelab me avisa cuando algo baja de precio» · Plastilina fluida (plastilina_viva.py, estándar de devlogs v2a).
Una sola toma (IMG_6323): intro y cierre con tarjetas arriba, sobre el monitor de las miniaturas (la demo —el teléfono y la
tablet— va de y≈850 hacia abajo). Los 7 pasos van a pantalla completa (pedido de Armando): una sola escena con un riel de 7
bolitas arriba que se van llenando; cada paso nace de la masa del anterior.
Tiempos = voz/palabras.json de devlog/2 (voz editada = timeline final, 161.61 s), anclados con W().
Uso: SALIDA=~/Documents/Videos/devlog/2/animaciones REL=devlog/2/animaciones python3 ejemplos/devlog02-precios.py [ids…]
     (SOLO_HTML=1 solo escribe los HTML; siempre escribe lote.json y, sin ids, overlays.json, escenas.json y efectos.json)
Prefijo de archivos: «dv02-».
"""
import json, os, re, subprocess, sys, unicodedata
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import plastilina_viva as PV
import ellog_gloss as G
from plastilina_viva import N

HERE = os.path.dirname(os.path.abspath(__file__))
CAP = os.path.join(HERE, '..', 'capturar.ts')
VID = os.path.expanduser('~/Documents/Videos/devlog/2')
OUT = os.path.abspath(os.environ.get('SALIDA', os.path.join(VID, 'animaciones')))
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
PRE = 'dv02-'
FIN = 161.61
VERDE, AZUL, ROSA, ROJO = '#2f9e6a', '#3f6fe0', '#e0457b', '#e5484d'
GRIS = '#d9d4dc'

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


# ───────── íconos de este video (SVG plano; el relieve lo pone el filtro «barro»)
def logo(nombre, tam=100, c='#5b8cff', esc=2.6):
    return PV._svg(f'<circle cx="50" cy="50" r="48" fill="{c}"/><g transform="translate(19 19) scale({esc})"><path d="{G.svgpath(nombre)}" fill="#fff8ef"/></g>', tam)


def i_persona(tam=100, c='#5b8cff'):
    return PV._svg(f'<circle cx="50" cy="32" r="22" fill="{c}"/><path d="M10 96 Q10 58 50 58 Q90 58 90 96 Z" fill="{c}"/>', tam)


def i_etiqueta(tam=100, c='#ffd36b'):
    return PV._svg(f'<path d="M8 14 Q8 8 14 8 H50 L94 52 Q98 56 94 60 L60 94 Q56 98 52 94 L8 50 Z" fill="{c}"/><circle cx="28" cy="28" r="9" fill="#fff8ef"/>', tam)


def i_baja(tam=100, c='#ff6b6b'):
    return PV._svg(f'<path d="M50 94 L14 54 H36 V8 H64 V54 H86 Z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round"/>', tam)


def i_diana(tam=100):
    return PV._svg('<circle cx="50" cy="50" r="46" fill="#ff6b6b"/><circle cx="50" cy="50" r="32" fill="#fff8ef"/><circle cx="50" cy="50" r="18" fill="#ff6b6b"/>'
                   '<circle cx="50" cy="50" r="6" fill="#fff8ef"/>', tam)


def i_caja(tam=100, c='#a9745b'):
    return PV._svg(f'<path d="M50 6 L94 26 V74 L50 94 L6 74 V26 Z" fill="{c}"/><path d="M6 26 L50 46 L94 26 M50 46 V94" fill="none" stroke="rgba(0,0,0,.22)" stroke-width="5"/>', tam)


def i_python(tam=100):
    a = '<path d="M48 4 H34 Q18 4 18 20 V36 H52 V42 H14 Q2 42 2 58 V66 Q2 80 16 80 H24 V66 Q24 54 38 54 H62 Q76 54 76 40 V18 Q76 4 60 4 Z" fill="{c}"/><circle cx="34" cy="17" r="5" fill="#fff8ef"/>'
    return PV._svg(a.format(c='#5b8cff') + f'<g transform="rotate(180 50 50)">{a.format(c="#ffd36b")}</g>', tam)


def i_pausa(tam=80, c='#3b3340'):
    return PV._svg(f'<rect x="18" y="10" width="22" height="80" rx="8" fill="{c}"/><rect x="60" y="10" width="22" height="80" rx="8" fill="{c}"/>', tam)


def i_play(tam=80, c='#2f9e6a'):
    return PV._svg(f'<path d="M22 10 L88 50 L22 90 Z" fill="{c}" stroke="{c}" stroke-width="10" stroke-linejoin="round"/>', tam)


def i_marcador(tam=100, c='#ff6b6b'):
    return PV._svg(f'<path d="M20 6 H80 V94 L50 72 L20 94 Z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round"/>', tam)


def i_comentario(tam=100, c='#fff8ef'):
    return PV._svg(f'<path d="M14 10 H86 Q96 10 96 20 V62 Q96 72 86 72 H40 L20 92 V72 H14 Q4 72 4 62 V20 Q4 10 14 10 Z" fill="{c}"/>', tam)


def i_x(tam=60, c='#ff6b6b'):
    return PV._svg(f'<path d="M20 20 L80 80 M80 20 L20 80" stroke="{c}" stroke-width="20" stroke-linecap="round"/>', tam)


def captcha(t=False):
    """Cajita «No soy un robot» (HTML, capa de texto)."""
    caja = ('<div style="width:58px;height:58px;border-radius:12px;border:6px solid #9b8fa0;background:#fff;display:flex;align-items:center;justify-content:center">'
            + ('<svg width="44" height="44" viewBox="0 0 100 100"><path d="M14 54 L40 80 L88 22" fill="none" stroke="#2f9e6a" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></svg>' if t else '')
            + '</div>')
    return (f'<div style="display:flex;align-items:center;gap:24px;padding:26px 34px;background:#fff8ef;border-radius:26px;box-shadow:0 10px 0 #cfc3c9">'
            f'{caja}<b style="font:800 46px Nunito;color:#3b3340">No soy un robot</b></div>')


def producto(w, h, precio='$899', antes='$1,299', desc='-31%'):
    """Ficha de producto dentro de la captura (HTML)."""
    return (f'<div style="width:{w}px;height:{h}px;display:flex;gap:22px;align-items:center;padding:0 26px">'
            f'<div style="width:{h * .62:.0f}px;height:{h * .62:.0f}px;border-radius:24px;background:#c9b6ff;flex:none;display:flex;align-items:center;justify-content:center">{i_caja(h * .4, "#9b6bff")}</div>'
            f'<div style="display:flex;flex-direction:column;gap:6px;font-family:Nunito;font-weight:900;color:#3b3340">'
            f'<s style="font-size:{h * .14:.0f}px;opacity:.6">{antes}</s><b style="font-size:{h * .26:.0f}px">{precio}</b>'
            f'<span style="font-size:{h * .13:.0f}px;color:#2f9e6a">{desc} · hay piezas</span></div></div>')


M = PV.Mundo()
TG = logo('telegram', 90, '#5b8cff')

# ═════════ 0:00 · intro sobre la toma (libre arriba hasta y≈650: el monitor con las miniaturas)
# «Si quieres que te avisen cuando baja algo de precio de lo que quieres comprar, esto se arma en 7 pasos»
a = M.cae(0.05, 540, 300, 860, 220, 'blanco'); M.fx(0.45, 'golpe', g=.6)
a.txt('¿Quieres que te avisen<br>cuando algo baja de precio?', 0.55, 4.25, size=58)
b = a.parte(W('baja') - .1, x=540, y=525, w=470, h=140, c='limon'); M.fx(W('baja'), 'pop')
b.icono(i_etiqueta(84), W('baja'), 4.25, dx=-160, bob=(5, 5))
b.txt('$' + N([(0, 1299), (W('precio') - .1, 899, .9)], f='c'), W('baja') + .1, 4.25, size=74, dx=46, extra=f'color:{ROJO}'); M.fx(W('precio'), 'sube', dur=.8, g=.5)
b.funde(4.3, a, .3)
a.a(4.3, .55, w=560, h=240, c='menta'); M.fx(W('arma'), 'pop')
a.txt('se arma en', W('esto') + .05, 7.15, size=40, dy=-62, cls='sb')
a.txt(N([(0, 0), (W('7') - .45, 7, .5)]) + ' pasos', W('arma') - .1, 7.15, size=104, dy=24, extra=f'color:{VERDE}'); M.fx(W('7'), 'golpe', g=.6)

# «Mi homelab revisa Mercado Libre cada 3 horas y me avisa por Telegram»
a.a(7.2, .6, w=470, h=170, x=290, y=280, c='cielo')
a.icono(PV.i_laptop(120, '#d9d4dc', '#9fd3ff'), W('homelab') - .05, 11.85, dx=-130, bob=(4, 6))
a.txt('mi homelab', W('homelab'), 11.85, size=56, dx=60)
b = a.parte(W('revisa') - .1, x=790, y=280, w=440, h=170, c='limon'); M.fx(W('revisa'), 'pop')
b.txt('Mercado Libre', W('mercadolibre') - .05, 11.85, size=52, dy=-28)
b.txt('cada ' + N([(0, 0), (W('3') - .3, 3, .4)]) + ' horas', W('cada') - .05, 11.85, size=46, dy=34, extra=f'color:{AZUL}')
M.trazo('M500 280 Q540 240 575 280', W('revisa') + .1, 11.85, 'rojo', 16, .3, punta=True)
c = a.parte(W('avisa') - .1, x=540, y=505, w=820, h=150, c='blanco'); M.fx(W('telegram') + .1, 'blip')
c.icono(TG, W('avisa'), 11.85, dx=-320, bob=(4, 7))
c.txt('Telegram: <span style="color:#e5484d">bajó de precio</span>', W('telegram') - .1, 11.85, size=48, dx=40)
b.funde(11.85, a, .3); c.funde(11.85, a, .3)

# «En comentarios me preguntan cómo es que lo hago, así que guarda esta lista para que se lo pidas a tu IA que te monte algo como esto»
a.a(11.9, .6, w=820, h=230, x=540, y=300, c='blanco'); M.fx(W('comentarios') + .1, 'pop')
a.icono(i_comentario(96, '#9fd3ff'), W('comentarios'), 14.1, dx=-300, dy=-10, bob=(5, 5))
a.txt('en comentarios:', W('comentarios') + .1, 14.1, size=40, dx=170, dy=40, anc='tl', cls='sb')
a.txt('«¿Cómo lo haces?»', W('preguntan'), 14.1, size=74, dx=170, dy=100, anc='tl')
a.a(14.15, .6, w=700, h=180, c='limon', y=290); M.fx(W('guarda'), 'pop')
a.icono(i_marcador(100), W('guarda') - .05, 16.25, dx=-250, bob=(5, 5))
a.txt('guarda esta lista', W('guarda'), 16.25, size=66, dx=50)
a.a(16.3, .6, w=760, h=180, c='lila')
a.icono(PV.i_chispa(96, '#9b6bff'), W('pidas') - .05, 19.1, dx=-280, spin=40)
a.txt('pídeselo a tu IA', W('pidas'), 19.1, size=72, dx=50); M.fx(W('pidas') + .3, 'pop')
b = a.parte(W('monte') - .1, x=540, y=500, w=520, h=110, c='blanco'); M.fx(W('monte'), 'pop')
b.txt('algo como esto', W('monte'), 19.1, size=50)
M.flecha(W('como', 1, 17.8) - .1, 19.1, (720, 560), (640, 860), 'rojo', curva=-.25)        # el teléfono de la toma
b.funde(19.1, a, .25)
a.bola(19.15, x=540, y=330, d=.3, c='naranja')
ph = a

# ═════════ 0:19 · ESCENA · los 7 pasos (19.45–136.60), una sola mesa
S, E = 19.45, 136.60
M.fx(S, 'sube', dur=.4, g=.6)
T = [W('primero'), W('segundo'), W('tercero'), W('cuarto'), W('para', 1, 76), W('sexto'), W('ultimo', 1, 127) - .25]
FINP = [T[1] - .2, T[2] - .2, T[3] - .2, T[4] - .1, T[5] - .2, T[6] - .2, E - .45]
COL = ['cielo', 'rosa', 'limon', 'durazno', 'menta', 'lila', 'naranja']
RAIL = []
for i in range(7):                                         # riel de 7 bolitas: cada paso llena la suya
    m = M.masa(S + .5 + i * .05, 210 + i * 110, 110, 20, 20, '#e7dccf', r=40)
    m.a(S + .5 + i * .05, .45, w=52, h=52)
    m.a(T[i] - .1, .5, w=78, h=78, c=COL[i]); M.fx(T[i], 'tic')
    m.txt(str(i + 1), T[i], E - .5, size=44)
    m.a(FINP[i], .4, w=60, h=60)
    RAIL.append(m)


def titulo(k, txt, size=82):
    M.texto(f'<span style="color:{AZUL}">{k}</span>&ensp;{txt}', T[k - 1] + .05, FINP[k - 1], 540, 255, size=size)


# ─── paso 1 · «Primero, un bot en Telegram. Le mando el link del producto y lo agrega a la lista. Si quiero también le puedo poner
#     el precio que estoy esperando, y tiene cuatro comandos: lista, objetivo, quitar y revisar»
titulo(1, 'Un bot en Telegram')
ph.brinca(T[0] + .1, 540, 990, alto=60, d=.45); ph.a(T[0] + .55, .1, 'o', w=220, h=70); ph.a(T[0] + .63, .6, 's', w=680, h=1010, c='blanco'); M.fx(T[0] + .55, 'golpe', g=.6)
M.nodo(TG, W('bot') + .1, FINP[0], 300, 560, capa='b', bob=(4, 6))
M.texto('Bot de precios', W('bot') + .2, FINP[0], 590, 560, size=48, cls='bt')
B1 = ph.parte(W('link') - .15, x=620, y=700, w=500, h=130, c='cielo'); M.fx(W('link'), 'pop')
B1.icono(PV.i_eslabon(76), W('link'), FINP[0], dx=-185)
B1.txt('link del producto', W('link') + .05, FINP[0], size=44, dx=40)
B2 = ph.parte(W('agrega') - .15, x=460, y=880, w=500, h=130, c='menta'); M.fx(W('agrega') + .2, 'palomita')
B2.palomita(W('agrega') + .1, FINP[0], dx=30, dy=32, tam=66)
B2.txt('agregado a tu lista', W('agrega'), FINP[0], size=44, dx=40)
B3 = ph.parte(W('precio', 1, 26) - .2, x=620, y=1060, w=500, h=130, c='cielo'); M.fx(W('precio', 1, 26), 'pop')
B3.icono(i_diana(76), W('precio', 1, 26), FINP[0], dx=-185)
B3.txt('precio que espero', W('precio', 1, 26) + .1, FINP[0], size=44, dx=40)
B4 = ph.parte(W('cuatro') - .2, x=460, y=1260, w=500, h=150, c='menta'); M.fx(W('cuatro'), 'pop')
B4.txt(N([(0, 0), (W('cuatro') - .1, 4, .4)]) + ' comandos', W('cuatro'), FINP[0], size=60)
CMD = [('/lista', W('lista', 1, 29.5), 'limon', 160), ('/objetivo', W('objetivo'), 'lila', 413), ('/quitar', W('quitar'), 'rosa', 666),
       ('/revisar', W('revisar'), 'cielo', 919)]
PIL = []
for tx, t, col, x in CMD:
    m = B4.parte(t - .1, x=x, y=1650, w=244, h=116, c=col, k=.3); M.fx(t, 'blip')
    m.txt(tx, t + .05, FINP[0], size=44, cls='code')
    PIL.append(m)
for m in (B1, B2, B3, B4, *PIL):
    m.funde(FINP[0], ph, .3)

# ─── paso 2 · «Segundo, una lista por personas. El bot lo usamos tres amigos y yo, y cada quien ve solamente sus productos.
#     Si alguien nuevo quiere entrar, yo lo tengo que autorizar»
titulo(2, 'Una lista por persona')
ph.a(T[1] - .1, .6, w=440, h=470, x=300, y=720, c='cielo'); M.fx(T[1] + .1, 'pop')
GENTE = [('yo', 'cielo', '#5b8cff', (300, 720), ['audífonos', 'monitor', 'SSD'])]
for k, (nom, col, ic) in enumerate((('amigo 1', 'rosa', '#ff6b6b'), ('amigo 2', 'lila', '#9b6bff'), ('amigo 3', 'limon', '#ff9f43'))):
    GENTE.append((nom, col, ic, ((780, 720), (300, 1250), (780, 1250))[k], (['tenis', 'mochila', 'perfume'], ['consola', 'control', 'cable'], ['licuadora', 'sartén', 'café'])[k]))
TA = [W('lista', 1, 34) + .1, W('tres') - .05, W('tres') + .12, W('amigos', 1, 37) + .05]
LIS = []
for k, (nom, col, ic, (x, y), prods) in enumerate(GENTE):
    t = TA[k]
    m = ph if k == 0 else ph.parte(t, x=x, y=y, w=440, h=470, c=col, k=.5)
    if k:
        M.fx(t, 'pop', g=.8)
    m.icono(i_persona(84, ic), t + .1, FINP[1], dx=72, dy=70, anc='tl')
    m.txt(nom, (W('yo', 1, 37.8) if k == 0 else t + .15), FINP[1], size=54, dx=130, dy=44, anc='tl')
    for j, p in enumerate(prods):
        m.txt(f'<span style="color:{AZUL}">·</span> {p}', t + .3 + j * .08, FINP[1], size=44, dx=44, dy=160 + j * 90, anc='tl', cls='code')
    LIS.append(m)
for k, m in enumerate(LIS):
    t = W('solamente') + k * .12
    m.icono(PV.i_candado(64), t, FINP[1], dx=380, dy=70, anc='tl'); M.fx(t, 'tic_suave') if k else M.fx(t, 'clic')
nuevo = M.masa(W('alguien') - .1, -120, 1720, 130, 130, GRIS, r=70)
nuevo.a(W('alguien') - .1, .6, x=330); M.fx(W('nuevo'), 'pop')
nuevo.icono(i_persona(84, '#9b8fa0'), W('alguien'), FINP[1])
nuevo.txt('?', W('nuevo'), W('autorizar') + .2, size=58, dx=90, dy=-60, extra=f'color:{ROJO}')
bt = nuevo.parte(W('tengo') - .1, x=720, y=1720, w=380, h=120, c='blanco', k=.5); M.fx(W('tengo'), 'pop')
bt.txt('autorizar', W('tengo'), FINP[1], size=52)
bt.a(W('autorizar') + .1, .3, c='verde'); bt.a(W('autorizar'), .1, 'o', h=90); bt.a(W('autorizar') + .1, .45, 'g', h=120); M.fx(W('autorizar') + .1, 'clic')
nuevo.a(W('autorizar') + .3, .5, c='menta'); M.fx(W('autorizar') + .5, 'palomita')
nuevo.palomita(W('autorizar') + .4, FINP[1], dx=60, dy=-80, tam=60)
for m in LIS[1:]:
    m.funde(FINP[1], ph, .3)
bt.funde(FINP[1], ph, .3); nuevo.funde(FINP[1], ph, .3)

# ─── paso 3 · «Tercero. Cada cierto tiempo, un proceso en Python abre cada producto: Mercado Libre cada 3 horas y Amazon cada 12.
#     Lo abre en mi Chrome normal, con mi sesión iniciada. Ahí toma una captura. ¿Por qué lo hago así? Porque cuando usaba un
#     navegador aparte, Mercado Libre me ponía el típico captcha de no soy un robot»
T_POR = W('por', 1, 57.5)
titulo(3, 'Abre cada producto')
ph.a(T[2] - .1, .6, w=900, h=180, x=540, y=490, c='blanco'); M.fx(T[2] + .1, 'pop')
ph.icono(i_python(110), W('python') - .1, T_POR - .2, dx=-330, entra='cae'); M.fx(W('python'), 'golpe', g=.5)
ph.txt('un proceso en Python', W('proceso') - .1, T_POR - .2, size=58, dx=230, dy=62, anc='tl')
M.nodo(PV.i_reloj(150), W('cada', 1, 45.5), T_POR - .2, 900, 690, capa='b', entra='cae')
M.nodo(PV.i_manecilla(150), W('cada', 1, 45.5) + .1, T_POR - .2, 900, 690, capa='b', spin=260)
ml = ph.parte(W('mercado', 1, 49) - .2, x=440, y=720, w=700, h=130, c='limon'); M.fx(W('mercado', 1, 49), 'pop')
ml.txt('Mercado Libre', W('mercado', 1, 49), T_POR - .2, size=50, dx=40, dy=40, anc='tl')
ml.txt('cada ' + N([(0, 0), (W('3', 1, 50) - .3, 3, .4)]) + ' h', W('cada', 1, 50), T_POR - .2, size=50, dx=-120, anc='r', extra=f'color:{AZUL}')
am = ph.parte(W('amazon') - .2, x=440, y=880, w=700, h=130, c='durazno'); M.fx(W('amazon'), 'pop')
am.icono(logo('amazon', 76, '#3b3340'), W('amazon'), T_POR - .2, dx=-280)
am.txt('Amazon', W('amazon') + .05, T_POR - .2, size=50, dx=130, dy=40, anc='tl')
am.txt('cada ' + N([(0, 0), (W('12') - .4, 12, .5)]) + ' h', W('cada', 1, 51.5), T_POR - .2, size=50, dx=-130, anc='r', extra=f'color:{AZUL}')
WIN = (540, 1290, 820, 480)
ch = ph.parte(W('abre', 1, 52.5) - .15, x=540, y=1290, w=860, h=520, c='blanco'); M.fx(W('chrome'), 'abre')
M.nodo(PV.i_ventana(800, 460, 'mi Chrome', producto(800, 380)), W('chrome') - .05, T_POR - .2, 540, 1290, z=1)
ses = ch.parte(W('sesion') - .1, x=540, y=1640, w=520, h=110, c='menta'); M.fx(W('sesion'), 'palomita')
ses.palomita(W('sesion') + .1, T_POR - .2, dx=30, dy=22, tam=64)
ses.txt('sesión iniciada', W('sesion'), T_POR - .2, size=48, dx=46)
cap = ch.parte(W('captura') - .2, x=540, y=1290, w=820, h=480, c='durazno', k=.95); M.fx(W('captura'), 'clic')        # flash de la captura
cap.a(W('captura') - .2, .25, c='blanco')
cap.icono(PV.i_camara(130), W('captura') - .1, W('captura') + .7, dx=0, dy=0)
cap.a(W('captura') + .5, .6, x=860, y=1690, w=330, h=210, c='durazno'); M.fx(W('captura') + .9, 'encima')
cap.txt('captura', W('captura') + .9, T[3] + .2, size=46)
ses.funde(T_POR - .2, ch, .3); ml.funde(T_POR - .2, ph, .3); am.funde(T_POR - .2, ph, .3)
# ¿por qué así?: mi Chrome (sí) contra un navegador aparte (captcha)
ph.a(T_POR - .2, .55, w=820, h=170, y=500, c='lila')
ph.txt('¿Por qué así?', T_POR, FINP[2], size=88); M.fx(T_POR + .1, 'pop')
ch.a(T_POR - .2, .6, x=290, y=1060, w=420, h=380, c='menta')
ch.txt('mi Chrome', T_POR + .1, FINP[2], size=50, dy=-80)
ch.palomita(T_POR + .3, FINP[2], dx=-40, dy=10, tam=90, anc='c')
ap = ch.parte(W('navegador') - .1, x=790, y=1060, w=420, h=380, c=GRIS, k=.6); M.fx(W('navegador'), 'pop')
ap.txt('navegador<br>aparte', W('navegador') + .05, FINP[2], size=50, dy=-50)
M.nodo(captcha(), W('captcha') - .1, FINP[2], 640, 1390, z=2); M.fx(W('captcha'), 'error')
ap.a(W('robot') - .2, .3, c='rojo'); ap.a(W('robot'), .06, 'o', x=770); ap.a(W('robot') + .06, .4, 'g', x=790); M.fx(W('robot'), 'golpe', g=.6)
ap.icono(i_x(110, '#fff8ef'), W('robot'), FINP[2], dy=60)
ap.funde(FINP[2], ph, .3)

# ─── paso 4 · «Cuarto, la IA, en este caso Claude con su modelo de Sonnet, lee la captura, saca el precio y el precio de antes,
#     si es que tiene descuento y si todavía hay piezas»
titulo(4, 'La IA lee la captura')
ch.funde(FINP[2], ph, .3)
ph.a(T[3] - .1, .6, w=720, h=190, y=490, c='durazno'); M.fx(W('claude') + .1, 'pop')
ph.icono(logo('claude', 110, '#e0457b', 2.6), W('claude') - .05, FINP[3], dx=-260)
ph.txt('Claude', W('claude'), FINP[3], size=80, dx=180, dy=28, anc='tl')
ph.txt('modelo Sonnet', W('sonnet') - .1, FINP[3], size=44, dx=184, dy=118, anc='tl', cls='sb')
cap.a(T[3] - .1, .7, x=540, y=830, w=840, h=330, c='blanco'); M.fx(T[3] + .3, 'encima')
M.nodo(producto(800, 300), T[3] + .5, FINP[3], 540, 830, z=1)
lu = M.nodo(PV.i_lupa(170), W('lee') - .1, FINP[3] - .2, 900, 900, capa='b')
lu.a(W('lee'), .5, 's', x=440, y=820); lu.a(W('precio', 1, 70) + .2, .5, 'e', x=470, y=820); lu.a(W('descuento', 1, 73) - .2, .5, 'e', x=520, y=930)
DAT = [('<b>"precio"</b>: <i>"$899"</i>', W('precio', 1, 70), 'cielo'), ('<b>"antes"</b>: <i>"$1,299"</i>', W('antes'), 'lila'),
       ('<b>"descuento"</b>: <i>"31%"</i>', W('descuento', 1, 73), 'limon'), ('<b>"hay_piezas"</b>: <i>true</i>', W('piezas'), 'menta')]
FIL = []
for i, (tx, t, col) in enumerate(DAT):
    m = cap.parte(t - .25, x=540, y=1150 + i * 140, w=760, h=116, c=col, k=.3); M.fx(t, 'blip')
    m.txt(tx, t - .05, FINP[3], size=48, cls='code')
    FIL.append(m)
FIL[3].palomita(W('piezas') + .2, FINP[3], dx=690, dy=26, tam=60)

# ─── paso 5 · «Para pasar al quinto paso, que es que se pone a comparar lo que ya tenía guardado para después detonar la
#     notificación por Telegram con la captura. Y esto lo hace en 4 casos…»
titulo(5, 'Compara y me avisa')
for m in FIL:
    m.funde(FINP[3], cap, .3)
cap.a(T[4] - .1, .6, x=795, y=800, w=400, h=280, c='cielo')
ph.a(T[4] - .1, .5, x=285, y=800, w=90, h=90, c='lila')
cap.txt('nuevo', T[4] + .2, W('casos') - .3, size=44, dy=-70, cls='sb')
cap.txt('$899', T[4] + .25, W('casos') - .3, size=92, dy=20)
gu = ph
gu.a(W('comparar') - .2, .6, w=400, h=280); M.fx(W('comparar') + .1, 'pop')
gu.txt('guardado', W('comparar') + .1, W('casos') - .3, size=44, dy=-70, cls='sb')
gu.txt('$1,099', W('ya', 1, 80), W('casos') - .3, size=92, dy=20)
M.texto('vs', W('comparar') + .3, W('casos') - .3, 540, 810, size=64, extra=f'color:{ROJO}')
no = cap.parte(W('detonar') - .25, x=540, y=1250, w=880, h=200, c='blanco'); M.fx(W('detonar'), 'golpe', g=.8)
no.icono(TG, W('detonar'), FINP[4], dx=-340, bob=(4, 7))
no.txt('Bajó de precio', W('detonar') + .1, FINP[4], size=58, dx=180, dy=30, anc='tl')
no.txt('$1,099 → <b style="color:#e5484d">$899</b>', W('notificacion') - .1, FINP[4], size=46, dx=180, dy=104, anc='tl', cls='code')
mini = cap.parte(W('captura', 1, 85) - .2, x=860, y=1250, w=150, h=150, c='durazno', k=.3); M.fx(W('captura', 1, 85), 'encima')
mini.icono(PV.i_camara(80), W('captura', 1, 85), FINP[4])
# «…el primero es si sale con un descuento nuevo o más grande… cuando el precio ha bajado bastante… si llega al precio que yo
#  quería… y cuarto y último, me avisa cada vez que se agota o cada vez que regresa el producto»
T_C = W('casos')
cap.funde(T_C - .3, no, .35)
no.a(T_C - .3, .6, y=520, h=180); mini.a(T_C - .3, .6, y=520, w=130, h=130)
li = ph
li.a(T_C - .25, .65, x=540, y=1210, w=920, h=920, c='blanco'); M.fx(T_C, 'abre')
li.txt(N([(0, 0), (T_C - .1, 4, .4)]) + ' casos', T_C, FINP[4], size=56, dy=-395, extra=f'color:{AZUL}')
CASOS = [('descuento nuevo<br>o más grande', W('primero', 1, 88), W('descuento', 1, 90), i_etiqueta(100), 'limon'),
         ('el precio bajó<br>bastante', W('despues', 1, 93.5), W('bastante'), i_baja(100), 'rosa'),
         ('llega al precio<br>que yo quería', W('tercera'), W('precio', 1, 101.9), i_diana(100), 'cielo'),
         ('se agota o<br>regresa', W('cuarto', 1, 103.5), W('regresa'), i_caja(100), 'menta')]
for i, (tx, t0, tp, ic, col) in enumerate(CASOS):
    y = -260 + i * 190
    m = li.parte(t0 - .15, x=540, y=1210 + y, w=840, h=168, c=col, k=.3); M.fx(t0, 'pop', g=.8)
    m.icono(ic, t0, FINP[4], dx=-330)
    m.txt(tx, t0 + .05, FINP[4], size=46, dx=170, dy=34, anc='tl')
    m.palomita(tp, FINP[4], dx=740, dy=48, tam=70); M.fx(tp, 'palomita')
    m.icono(logo('telegram', 64, '#5b8cff'), tp + .25, FINP[4], dx=230); M.fx(tp + .25, 'blip')
    m.funde(FINP[4], li, .3)
no.funde(FINP[4], ph, .3); mini.funde(FINP[4], ph, .3)

# ─── paso 6 · «En sexto paso, si aún me sale el captcha de no soy un robot, mi homelab pausa esa tienda y me avisa para que yo lo
#     resuelva en mi Chrome, para después cada hora volver a estar checando un producto nuevo hasta que Mercado Libre lo deje
#     volver a checar de manera normal»
titulo(6, 'Si sale el captcha')
T_CA, T_PA, T_AV, T_RE, T_HO = W('captcha', 1, 112), W('pausa'), W('avisa', 1, 116), W('resuelva'), W('hora', 1, 119)
ph.a(T[5] - .1, .6, w=820, h=200, y=520, c='rojo')
M.nodo(captcha(), T[5] + .35, T_RE + .3, 540, 520, z=2); M.fx(T_CA, 'error')
M.nodo(captcha(True), T_RE + .3, FINP[5], 540, 520, z=2); M.fx(T_RE + .35, 'palomita')
ph.a(T_RE + .3, .4, c='verde')
lap = M.nodo(PV.i_laptop(220, '#3b3340', '#9b6bff'), W('home', 1, 114) - .1, FINP[5], 220, 840, capa='b', entra='cae'); M.fx(W('home', 1, 114) + .2, 'encima')
M.texto('mi homelab', W('home', 1, 114), FINP[5], 220, 960, size=44, cls='sb')
ml = ph.parte(W('pausa') - .3, x=700, y=840, w=560, h=150, c='limon'); M.fx(T_PA, 'pop')
ml.txt('Mercado Libre', T_PA - .2, FINP[5], size=50, dx=40, dy=50, anc='tl')
ml.a(T_PA + .1, .4, c=GRIS)
ml.icono(i_pausa(70), T_PA + .1, W('normal', 1, 125) - .1, dx=210); M.fx(T_PA + .15, 'clic')
ml.icono(i_play(70), W('normal', 1, 125), FINP[5], dx=210)
ml.a(W('normal', 1, 125) - .1, .5, c='limon'); M.fx(W('normal', 1, 125), 'palomita')
no = ph.parte(T_AV - .2, x=540, y=1100, w=880, h=170, c='blanco'); M.fx(T_AV, 'blip')
no.icono(TG, T_AV, FINP[5], dx=-340)
no.txt('resuélvelo en tu Chrome', T_AV + .1, FINP[5], size=52, dx=180, dy=56, anc='tl')
M.nodo(PV.i_reloj(160), T_HO - .1, FINP[5], 180, 1430, capa='b', entra='cae')
M.nodo(PV.i_manecilla(160), T_HO, FINP[5], 180, 1430, capa='b', spin=360)
M.texto('cada hora', T_HO + .05, FINP[5], 180, 1570, size=46, cls='sb')
M.texto('prueba un producto', W('un', 1, 121) - .05, FINP[5], 640, 1570, size=46, cls='sb')
PRU = [(W('checando') - .2, False), (W('nuevo', 1, 121) + .3, False), (W('mercado', 1, 123) + .2, False), (W('normal', 1, 125) - .2, True)]
for i, (t, ok) in enumerate(PRU):
    m = M.masa(t - .3, 400 + i * 160, 1300, 30, 30, 'verde' if ok else 'rojo', r=60)
    m.a(t - .3, .5, y=1430, w=120, h=120)
    if ok:
        m.palomita(t + .1, FINP[5], dx=-36, dy=-36, tam=72, anc='c', color='#fff8ef'); M.fx(t + .1, 'palomita')
    else:
        m.icono(i_x(56, '#fff8ef'), t + .05, FINP[5]); M.fx(t + .05, 'tic_suave')
    m.funde(FINP[5], ph, .3)
ml.funde(FINP[5], ph, .3); no.funde(FINP[5], ph, .3)

# ─── paso 7 · «Y por último, guarda mi historial de precios de cada producto. Todo está hecho en Python y corre en el homelab,
#     que es la laptop que tengo prendida todo el día»
titulo(7, 'Historial de precios')
ph.a(T[6] - .1, .65, w=920, h=600, y=760, c='blanco'); M.fx(T[6] + .15, 'abre')
M.trazo('M150 980 H930 M150 980 V560', W('historial') - .3, E - .5, '#9b8fa0', 12, .35)
M.trazo('M170 640 L280 700 L380 660 L480 760 L580 730 L680 840 L790 820 L900 930', W('historial'), E - .5, 'azul', 20, 1.6); M.fx(W('historial'), 'lapiz', dur=1.4)
for x, y in ((280, 700), (480, 760), (680, 840), (900, 930)):
    M.nodo(PV.i_punto(34, '#5b8cff'), W('historial') + (x - 170) / 730 * 1.6, E - .5, x, y, capa='b')
M.texto('$1,299', W('historial') + .2, E - .5, 250, 600, size=40, cls='sb')
M.texto('$899', W('precios') + .5, E - .5, 880, 860, size=52, extra=f'color:{VERDE}')
py = ph.parte(W('python', 1, 131) - .3, x=300, y=1250, w=440, h=170, c='limon'); M.fx(W('python', 1, 131), 'pop')
py.icono(i_python(96), W('python', 1, 131), E - .5, dx=-130)
py.txt('Python', W('python', 1, 131) + .05, E - .5, size=60, dx=50)
hl = ph.parte(W('homelab', 1, 132) - .3, x=780, y=1250, w=440, h=170, c='cielo'); M.fx(W('homelab', 1, 132), 'pop')
hl.txt('homelab', W('homelab', 1, 132), E - .5, size=60)
lp = ph.parte(W('laptop') - .3, x=540, y=1590, w=760, h=260, c='lila'); M.fx(W('laptop'), 'encima')
lp.icono(PV.i_laptop(200, '#3b3340', '#9b6bff'), W('laptop'), E - .5, dx=-220)
lp.icono(PV.i_punto(36, '#4cc38a'), W('prendida'), E - .5, dx=-220, dy=-30, bob=(3, 8))
lp.txt('prendida', W('prendida'), E - .5, size=46, dx=90, dy=-50, cls='sb')
lp.txt(N([(0, 0), (W('todo', 1, 135) - .2, 24, .7)]) + ' h al día', W('todo', 1, 135) - .2, E - .5, size=78, dx=90, dy=26, extra=f'color:{VERDE}'); M.fx(W('dia', 1, 135), 'palomita')
for m in (py, hl, lp):
    m.funde(E - .5, ph, .3)
ph.a(E - .5, .4, w=110, h=110, x=540, y=300, c='naranja')
for m in RAIL:
    m.funde(E - .55, ph, .35)
CLIP = dict(x=540, y=330, r=[[S, 60], [S, 2300, .45, 'q'], [E - .55, 0, .5, 'e']])
sem = M.masa(E - .55, 540, 300, 8, 8, 'naranja', libre=True).a(E - .55, .35, w=110, h=110)          # la mancha se recoge en esta bola
M.fx(E - .45, 'cierra')
M.corta(E, menos=[sem])

# ═════════ 2:16 · cierre sobre la toma (libre arriba hasta y≈650)
# «Así que si quieres armar el tuyo, pídeselo a tu IA paso por paso de esta manera que yo lo hice»
a = sem.relevo(E)
a.a(E + .05, .6, w=760, h=180, x=540, y=280, c='limon'); M.fx(E + .1, 'pop')
a.txt('arma el tuyo', W('armar') - .2, W('pideselo') - .05, size=76)
a.icono(PV.i_chispa(90, '#9b6bff'), W('pideselo'), W('pero', 1, 142.5), dx=-290, spin=40)
a.txt('pídeselo a tu IA', W('pideselo'), W('pero', 1, 142.5), size=70, dx=40)
b = a.parte(W('paso', 1, 140) - .15, x=540, y=480, w=560, h=120, c='menta'); M.fx(W('paso', 1, 140), 'pop')
b.txt('paso por paso', W('paso', 1, 140), W('pero', 1, 142.5), size=56)
b.funde(W('pero', 1, 142.5), a, .3)
# «pero ojo, revisa poco a poco de manera seguida para no estar saturando la página. Por eso es que yo lo dejé cada 3 horas»
T_OJO = W('ojo')
a.a(T_OJO - .1, .6, w=520, h=190, x=300, c='rosa'); M.fx(T_OJO, 'aviso', g=.5)
a.icono(PV.i_ojo(110), T_OJO, W('por', 1, 148), dx=-140, bob=(6, 5))
a.txt('pero ojo', T_OJO - .05, W('por', 1, 148), size=74, dx=60)
b = a.parte(W('revisa', 1, 143) - .15, x=795, y=280, w=420, h=190, c='blanco'); M.fx(W('revisa', 1, 143), 'pop')
b.txt('revisa poco<br>a poco', W('revisa', 1, 143), W('saturando') - .1, size=54)
b.txt('sin saturar<br>la página', W('saturando') - .05, W('por', 1, 148), size=54, extra=f'color:{ROJO}'); M.fx(W('saturando'), 'pop', g=.7)
b.funde(W('por', 1, 148), a, .3)
a.a(W('por', 1, 148), .6, w=700, h=190, x=540, c='cielo')
a.icono(PV.i_reloj(120), W('deje', 1, 148), W('preferencia') - .1, dx=-250)
a.icono(PV.i_manecilla(120), W('deje', 1, 148) + .05, W('preferencia') - .1, dx=-250, spin=200)
a.txt('cada ' + N([(0, 0), (W('3', 1, 149) - .3, 3, .4)]) + ' horas', W('cada', 1, 149) - .1, W('preferencia') - .1, size=78, dx=50, extra=f'color:{AZUL}')
# «y de preferencia úsalo para ti y para tus amigos»
a.a(W('preferencia') - .1, .6, w=760, h=190, c='menta')
a.txt('úsalo para ti', W('usalo') - .1, W('pero', 1, 153.5) - .05, size=66, dy=-34)
a.txt('y tus amigos', W('tus') - .1, W('pero', 1, 153.5) - .05, size=50, dy=44, cls='sb')
for k, (x, c) in enumerate(((-330, '#5b8cff'), (300, '#ff6b6b'), (360, '#9b6bff'))):
    a.icono(i_persona(70, c), (W('usalo') if k == 0 else W('amigos', 1, 152)) + k * .08, W('pero', 1, 153.5) - .05, dx=x, dy=(-10, -40, 30)[k])
# «Pero cuéntame, ¿a ti qué producto te gustaría que te avisara cuando baje de precio? Nos vemos en un próximo commit»
T_CU = W('pero', 1, 153.5)
a.a(T_CU, .6, w=500, h=300, x=300, y=320, c='blanco')
a.txt('cuéntame:', T_CU + .1, None, size=40, dy=-100, cls='sb')
a.txt('¿Qué producto<br>quieres que<br>te avise?', W('que', 1, 155), None, size=58, dy=28)
b = a.parte(W('gustaria') - .2, x=800, y=320, w=440, h=310, c='rosa'); M.fx(W('gustaria'), 'pop')
b.txt('Sígueme', W('gustaria'), None, size=40, dy=-112, cls='sb')
b.txt('Armando', W('gustaria') + .1, None, size=76, dy=-58)
b.txt('homelab · IA · código', W('gustaria') + .2, None, size=32, dy=-2, cls='sb')
TS = W('precio', 1, 157.9) + .1
bo = b.parte(W('gustaria') + .3, x=800, y=405, w=230, h=80, c='rojo', k=.2, libre=True)
bo.txt('Seguir', W('gustaria') + .45, TS, size=44, cls='bt cl')
bo.a(TS - .05, .1, 'o', h=56, w=260); bo.a(TS + .05, .5, 'g', h=80, w=330); bo.a(TS, .25, c='verde'); M.fx(TS, 'clic'); M.fx(TS + .15, 'palomita')
bo.txt('Siguiendo', TS + .05, None, size=44, dx=-30, cls='bt cl')
bo.palomita(TS + .15, None, dx=286, dy=40, tam=42, color='#fff8ef')
c = a.parte(W('nos'), x=540, y=545, w=760, h=100, c='negro'); M.fx(W('nos'), 'pop')
c.txt('<span style="color:#a8e6cf">$</span> git commit -m "nos vemos"', W('nos') + .2, None, size=40, cls='code cl')

# ═════════ piezas: cortes del mismo mundo (la masa continúa de una a la siguiente)
CORTES = [('c01-gancho', 0.0, 7.2), ('c02-homelab', 7.2, 11.9), ('c03-lista', 11.9, S),
          ('p1-bot', S, T[1] - .1, 'crema', CLIP), ('p2-personas', T[1] - .1, T[2] - .1, 'crema', None), ('p3-abre', T[2] - .1, T[3] - .1, 'crema', None),
          ('p4-ia', T[3] - .1, T[4] - .1, 'crema', None), ('p5-avisa', T[4] - .1, T[5] - .1, 'crema', None), ('p6-captcha', T[5] - .1, T[6] - .1, 'crema', None),
          ('p7-historial', T[6] - .1, E, 'crema', CLIP),
          ('c04-arma', E, T_OJO - .1), ('c05-ojo', T_OJO - .1, T_CU), ('seguir', T_CU, FIN)]
PIEZAS = []          # (id, inicio, fin, html, pantalla_completa)
for c_ in CORTES:
    pid, s, e = c_[:3]
    if len(c_) > 3:
        PIEZAS.append((pid, round(s, 2), round(e, 2), M.pagina(s, e, fondo=c_[3], clip=c_[4], ac=AZUL), True))
    else:
        PIEZAS.append((pid, round(s, 2), round(e, 2), M.pagina(s, e), False))

EXTRA = .1          # cada pieza dura 0.1 s de más y queda debajo de la siguiente: el render suelta una capa en su último cuadro y asomaba el negro

PESO = {'palomita': 3, 'golpe': 3, 'clic': 3, 'cierra': 3, 'sello': 3, 'error': 3, 'sube': 2, 'pop': 2, 'abre': 2, 'encima': 2, 'aviso': 2}


def efectos(tope=48, aire=1.4):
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
        ext = 0 if b_ >= FIN else EXTRA
        lote.append(dict(html=path, dur=round(b_ - a_ + ext, 2), out=f'{OUT}/{PRE}{pid}.webm'))
    json.dump(lote, open(f'{OUT}/lote.json', 'w'), indent=1)
    if not solo:
        rel = os.environ.get('REL', 'devlog/2/animaciones')
        ovs = [{'file': f'{rel}/{PRE}{pid}.webm', 'html': f'{rel}/_html/{pid}.html', 'start': a_, 'end': round(min(b_ + EXTRA, FIN), 2), 'trimIn': 0,
                'scale': 1, 'position': 'center'} for pid, a_, b_, _, _ in PIEZAS]
        json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=2, ensure_ascii=False)
        json.dump([[a_, b_] for _, a_, b_, _, full in PIEZAS if full], open(f'{OUT}/escenas.json', 'w'))
        fx = efectos()
        json.dump(fx, open(f'{OUT}/efectos.json', 'w'), indent=0, ensure_ascii=False)
        print(f'overlays.json · escenas.json · efectos.json ({len(fx)} de {len(M.FX)} golpes marcados)')
    if not os.environ.get('SOLO_HTML'):
        subprocess.run(['node', CAP, '--lote', f'{OUT}/lote.json'], check=True)
