"""El Readme #05 · La ventana de contexto — edición «Escritorio» (LogOS). La idea del guion se vuelve literal: el escritorio ES la mesa;
los mensajes, respuestas y archivos son ventanas que se enciman y las viejas se caen por abajo de la pantalla. Después: tokens, resumen que
pierde detalles, el estudio «Lost in the Middle» (la mitad se aprovecha peor) y las cuatro cosas que puedes hacer.
Capas: mesa (opaca) → una pieza transparente por sección → barra de menú. Efectos del sistema más caídas de ventanas en `sfx`.
Tiempos = readme/05/voz/voz-editada.wav (97.04 s) + cola.
Uso: python3 ejemplos/readme-05-escritorio.py   (escribe HTML, lista.json, overlays.json y efectos.json; la captura va con granja.py)
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import escritorio as E
from escritorio import grande, progreso, N, icono, cursor, ap, sprite

OUT = os.path.expanduser('~/Documents/Videos/readme/05/escritorio')
REL = 'readme/05/escritorio'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 97.8
PRE = 'rme5-'
PIEZAS, sfx = [], []
X, W = 40, 1000
VD, RJ, AZ = '#14a046', '#d8262a', '#0a1f8f'
TX, TV, TR, TA = '#e8e8e8', '#33ff66', '#ff5555', '#7fb0ff'   # sobre terminal negra
IC = {'readme': (155, 1755), 'chat': (385, 1755), 'term': (615, 1755), 'pap': (845, 1755)}


def Z(t, tipo, dur=None):
    sfx.append({'t': round(t, 3), 'tipo': tipo, **({'dur': round(dur, 3)} if dur else {})})


def teclea(txt, A, t, dt=None):
    n = max(3, len(E._txt(txt)))
    dt = dt or min(1.2, .03 * n + .15)
    Z(t, 'teclas', dt)
    return E.teclea(txt, A, t, dt)


def ventana(x, y, w, titulo_, cuerpo, A, t, sale=None, son='abre', **kw):
    Z(t, son)
    if sale is not None:
        Z(sale, 'cierra')
    return E.ventana(x, y, w, titulo_, cuerpo, A, t, sale=sale, **kw)


def dialogo(x, y, w, ic, texto, A, t, sale=None, **kw):
    Z(t, 'error' if ic == 'error' else 'aviso')
    if kw.get('pulsa'):
        Z(kw['pulsa'], 'clic')
    return E.dialogo(x, y, w, ic, texto, A, t, sale=sale, **kw)


def tit(lineas_items, A, t, sale, h=230, size=100, nombre='notas.txt', y=110):
    cu = f'<div style="position:relative;height:{h}px">' + ''.join(ap(grande(ln, A, a, size=size), A, a, sale=b, extra='position:absolute;left:0;top:0;right:0') for ln, a, b in lineas_items) + '</div>'
    return ventana(X, y, W, f'Bloc de notas — {nombre}', cu, A, t, sale=sale, son='clic', desde=IC['readme'])


def vt(txt, size=44, color='#0a0a0a', extra=''):
    return f'<div class="vt" style="font-size:{round(size * 1.3)}px;line-height:1.08;color:{color};{extra}">{txt}</div>'


def seccion(pid, start, end, body, css=''):
    end = end + E.COLA if end < FIN else end
    PIEZAS.append((pid, start, round(end, 2), E.page(CSS + css, body, round(end - start, 2), S0=start, transparente=True)))


def cae(html, A, t, gira=9, d=.7):
    """La ventana se resbala y se cae por abajo de la pantalla."""
    Z(t, 'cae', d)
    return f'<div class="caida" style="--c:{A(t)};--g:{gira}deg;--cd:{d}s">{html}</div>'


CSS = """
.caida{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 1000px;animation:caida var(--cd,.7s) cubic-bezier(.55,0,.9,.5) var(--c) forwards;pointer-events:none}
@keyframes caida{to{transform:translateY(1700px) rotate(var(--g))}}
.pieza{display:inline-block;padding:6px 12px;margin:4px;background:#fff;box-shadow:3px 3px 0 #0a0a0a;font-family:'VT323',monospace;font-size:50px;line-height:1;opacity:0;animation:opn .01s steps(1) var(--d) forwards}
@keyframes opn{to{opacity:1}}
.sinver{background:repeating-linear-gradient(135deg,#dcdcdc 0 14px,#c9c9c9 14px 28px)}
.curva{position:relative;display:flex;align-items:flex-end;gap:10px;height:320px;background:#fff;padding:12px;box-shadow:inset 3px 3px 0 #828282}
.curva i{flex:1;height:var(--h);background:var(--c,#0a1f8f);transform-origin:bottom;transform:scaleY(0);animation:cre .3s steps(5) var(--d) forwards;box-shadow:3px 0 0 #0a0a0a}
@keyframes cre{to{transform:none}}
.sello{display:inline-block;padding:6px 18px;border:6px solid #d8262a;color:#d8262a;font-family:'Jersey 15';font-weight:700;font-size:120px;transform:rotate(-8deg);background:rgba(255,255,255,.85)}
"""

# ───────────────────────── mesa: el escritorio con la franja de «lo que tu IA ve»
A = E.at(0)
MESA = (f'<div style="position:absolute;left:0;right:0;top:760px;text-align:center;font-weight:700;font-size:150px;color:rgba(255,255,255,.07);letter-spacing:.05em">LogOS</div>'
        f'<div class="vt" style="position:absolute;left:0;right:0;top:930px;text-align:center;font-size:46px;color:rgba(255,255,255,.12)">README.md · #05 · Ventana de contexto</div>'
        + icono(60, 1700, 'archivo', 'README.md', A, 0) + icono(290, 1700, 'carpeta', 'chats/', A, 0) + icono(520, 1700, 'compu', 'Terminal', A, 0))
MESA_CSS = '.mesa{background-image:radial-gradient(rgba(0,0,0,.18) 1.2px,transparent 1.4px),linear-gradient(rgba(255,255,255,.035) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.035) 2px,transparent 2px);background-size:6px 6px,96px 96px,96px 96px}'
PIEZAS.append(('mesa', 0.0, FIN, E.page(MESA_CSS, MESA, FIN, S0=0.0, mesa='', menu=False)))

# ───────────────────────── 0:00 · ¿llevas horas con tu IA y se le olvidó? · te toca repetirlo todo · le dijiste que no tocara un archivo · sí lo hace
S = 0.0; A = E.at(S); NX = 12.05
CHAT1 = (vt(teclea('&gt; arregla el login', A, .5, .4), 50, TX) + ap(vt('› listo ✓', 50, TV), A, 1.1)
         + vt(teclea('&gt; ¿qué te había pedido?', A, 2.1, .55), 50, TX) + ap(vt('› no tengo ese dato ✕', 54, TR), A, 3.0))
REPITE = ''.join(vt(teclea('&gt; te lo repito: usa el login…', A, 5.7 + i * .5, .35), 42, TX) for i in range(3))
b = (tit([(['¿Se le', '*olvidó*?'], .1, 4.2), (['Te toca', '_repetirlo todo_'], 4.25, 8.1), (['«No toques', 'ese *archivo*»'], 8.15, None)], A, .05, NX, nombre='gancho.txt')
     + ventana(X, 470, W, 'Chat con tu IA — hace 3 horas', CHAT1, A, .35, sale=8.1, cu='negro', icono='robot', desde=IC['chat'])
     + ventana(X, 880, W, 'Repetir', REPITE, A, 5.5, sale=8.1, cu='negro', icono='compu', desde=IC['term'])
     + ventana(X, 470, W, 'config.env', vt('no tocar este archivo', 54, RJ) + ap(vt('modificado hace 1 min', 46, AZ, 'margin-top:12px'), A, 10.55), A, 8.3, sale=NX, icono='archivo', desde=IC['chat'])
     + ventana(X, 800, W, 'Chat con tu IA', vt(teclea('&gt; no toques config.env', A, 8.9, .5), 50, TX) + ap(vt('› entendido ✓', 50, TV), A, 9.6) + ap(vt('› editando config.env…', 50, TR), A, 10.3),
               A, 8.7, sale=NX, cu='negro', icono='robot', desde=IC['term'])
     + dialogo(X, 1250, W, 'error', '¿<b>Por qué</b> lo tocó?', A, 11.0, sale=NX, titulo='Error'))
seccion('s0-gancho', S, NX, b)

# ───────────────────────── 0:12 · no es que te ignore: ya no le cabe más contexto
S = 12.05; A = E.at(S); NX = 18.0
b = (tit([(['No te está', '*ignorando*'], 12.15, 13.5), (['Ya no le', '_cabe_ más'], 13.55, None)], A, 12.1, NX, nombre='no-te-ignora.txt')
     + ventana(X, 470, W, 'Memoria de la IA', vt('espacio usado', 44) + progreso([(0, 72), (13.6, 100, 2.0)], color=RJ) + vt(f'{N([(0, 72), (13.6, 100, 2.0)])} %', 96, RJ, 'margin-top:10px'),
               A, 12.5, sale=NX, icono='robot', cu='gris', desde=IC['chat'])
     + dialogo(X, 910, W, 'alerta', 'Ya no cabe <b>más contexto</b>.', A, 15.3, sale=NX, titulo='Advertencia'))
Z(13.6, 'sube', 1.8)
seccion('s1-cabe', S, NX, b)

# ───────────────────────── 0:18 · imagina una mesa: mensajes, respuestas, archivos se enciman · lo viejo se empieza a caer
S = 18.0; A = E.at(S); NX = 28.45
MSJ = lambda i, t0: ventana(60 + (i * 137) % 420, 470 + i * 118, 560, f'mensaje {i + 1}', vt(f'&gt; hazme esto #{i + 1}', 38, TX), A, t0, sale=NX, son='encima', z=20 + i, cu='negro', icono='compu')
RES = lambda i, t0: ventana(480 - (i * 91) % 300, 560 + i * 130, 560, f'respuesta {i + 1}', vt(f'› hecho, paso {i + 1} ✓', 38, VD), A, t0, sale=NX, son='encima', z=26 + i, cu='gris', icono='robot')
ARC = lambda i, n, t0: ventana(90 + i * 300, 1060 + i * 90, 520, n, vt('■■■■■ ■■■ ■■■■', 30), A, t0, sale=NX, son='encima', z=32 + i, icono='archivo')
b = (tit([(['Imagina una', '*mesa*'], 18.2, 22.8), (['Se van', '_encimando_'], 22.85, 24.55), (['Lo viejo', 'se *cae*'], 24.6, None)], A, 18.1, NX, nombre='la-mesa.txt')
     + cae(MSJ(0, 20.5), A, 26.3, -8) + cae(RES(0, 21.0), A, 26.65, 11, .65) + cae(MSJ(1, 20.8), A, 27.0, -6, .6)
     + RES(1, 21.5) + MSJ(2, 21.2) + ARC(0, 'login.js', 22.0) + ARC(1, 'reglas.md', 22.4) + MSJ(3, 22.95) + RES(2, 23.3)
     + dialogo(X, 800, W, 'alerta', 'Ya no cabe <b>nada más</b>.', A, 25.1, titulo='Mesa llena', sale=NX, z=48))
seccion('s2-mesa', S, NX, b)

# ───────────────────────── 0:29 · esa mesa = ventana de contexto · lo que puede ver a la vez · tokens = pedacitos de palabras
S = 28.45; A = E.at(S); NX = 40.1
TK = ''.join(f'<span class="pieza" style="--d:{A(36.0 + i * .22)};color:{c}">{p}</span>'
             for i, (p, c) in enumerate([('ven', AZ), ('tana', RJ), (' de', VD), (' con', AZ), ('tex', RJ), ('to', VD), (' = ', '#0a0a0a'), ('6', AZ), (' tokens', RJ)]))
for i in range(9):
    Z(36.0 + i * .22, 'blip')
b = (tit([(['Ventana de', '*contexto*'], 28.65, 31.85), (['Lo que ve', '_a la vez_'], 31.9, 35.15), (['Se mide', 'en *tokens*'], 35.2, None)], A, 28.5, NX, nombre='definicion.txt')
     + ventana(X, 470, W, 'contexto — la mesa', f'<div style="display:flex;gap:10px;height:260px">'
               f'<div class="sinver" style="flex:1;display:flex;align-items:center;justify-content:center">{vt("no ve", 46, "#777")}</div>'
               f'<div style="flex:2;background:#fff;box-shadow:inset 3px 3px 0 #828282;padding:14px">{vt("mensajes", 46)}{vt("respuestas", 46, VD)}{vt("archivos", 46, AZ)}</div>'
               f'<div class="sinver" style="flex:1;display:flex;align-items:center;justify-content:center">{vt("no ve", 46, "#777")}</div></div>', A, 29.2, sale=35.15, icono='lupa', cu='gris', desde=IC['chat'])
     + ap(vt(teclea('sí ve ↑ · lo demás no existe para ella', A, 33.0, .6), 48, '#fff', 'position:absolute;left:60px;top:900px;text-shadow:3px 3px 0 #000'), A, 33.0, sale=35.15)
     + ventana(X, 470, W, 'Tokenizador', f'<div style="padding:10px;background:#efefef;min-height:200px">{TK}</div>' + ap(vt('pedacitos de palabras', 58, AZ, 'margin-top:14px'), A, 37.5), A, 35.4, sale=NX, icono='archivo', cu='gris', desde=IC['term'])
     + ap(vt('(por así decirlo)', 44, '#fff', 'position:absolute;left:380px;top:860px;text-shadow:3px 3px 0 #000'), A, 38.85, sale=NX))
seccion('s3-tokens', S, NX, b)

# ───────────────────────── 0:40 · cuando se llena, algunas herramientas resumen o recortan lo viejo · se pierden muchos detalles
S = 40.1; A = E.at(S); NX = 47.4
LARGO = ''.join(vt(t_, 42) for t_ in ('no toques config.env', 'el login usa el token nuevo', 'la prueba 12 falla en Safari', 'el cliente pidió botón azul'))
b = (tit([(['Cuando se', '*llena*'], 40.25, 41.05), (['Resume', 'o _recorta_'], 41.1, 44.25), (['Se pierden', '*detalles*'], 44.3, None)], A, 40.15, NX, nombre='resumen.txt')
     + ventana(X, 470, W, 'Compactando…', vt('resumiendo lo viejo', 44) + progreso([(0, 0), (41.4, 100, 2.4)], color=AZ), A, 41.0, sale=44.25, icono='reloj', cu='gris', desde=IC['term'])
     + ventana(X, 830, W, 'lo-viejo.txt', LARGO, A, 41.4, sale=44.25, icono='archivo', desde=IC['chat'])
     + ventana(X, 470, W, 'resumen.txt — 1 línea', vt(teclea('se trabajó en el login.', A, 44.5, .5), 56), A, 44.35, sale=NX, icono='archivo', desde=IC['chat'])
     + ventana(X, 800, W, 'Se perdió', ''.join(ap(vt(f'✕ {t_}', 44, RJ), A, 45.0 + i * .33) for i, t_ in enumerate(['no toques config.env', 'la prueba 12 en Safari', 'botón azul'])), A, 44.8, sale=NX, icono='alerta', cu='gris', desde=(540, 800)))
Z(41.4, 'sube', 2.2)
seccion('s4-resumen', S, NX, b)

# ───────────────────────── 0:47 · Stanford 2023: aprovecha peor lo del medio que el principio o el final | hasta con mesas muy grandes | mesa grande no siempre ayuda
S = 47.4; A = E.at(S); NX = 67.5
BAR = ''.join(f'<i style="--h:{h}%;--d:{A(53.0 + i * .13)};--c:{RJ if 25 < h < 62 else VD}"></i>' for i, h in enumerate([95, 80, 58, 44, 36, 33, 37, 46, 60, 78, 92]))
for i in range(11):
    Z(53.0 + i * .13, 'blip')
b = (ventana(X, 110, W, 'Bloc de notas — ojo.txt', f'<div style="display:flex;align-items:center;gap:26px">{sprite("alerta", 110)}{grande(["&gt; Ojo"], A, 47.6, size=110)}'
             f'<span class="ps" style="font-size:40px;font-weight:700;color:{RJ};margin-left:auto">{teclea("«Lost in the Middle»", A, 48.0, .5)}</span></div>', A, 47.5, sale=NX, son='aviso', desde=IC['readme'])
     + ventana(X, 470, W, 'estudio-2023.pdf', vt(teclea('2023 · Stanford y otros', A, 49.75, .6), 60, AZ) + ap(vt('¿Dónde aprovecha mejor la info?', 44, '#0a0a0a', 'margin-top:8px'), A, 51.0), A, 48.8, sale=52.65, icono='archivo', desde=IC['chat'])
     + ventana(X, 470, W, 'tu mensaje: del principio al final', f'<div class="curva">{BAR}</div>'
               f'<div style="display:flex;justify-content:space-between;margin-top:8px">{ap(vt("principio ✓", 44, VD), A, 58.25)}{ap(vt("medio ✕", 50, RJ), A, 55.1)}{ap(vt("final ✓", 44, VD), A, 59.05)}</div>',
               A, 52.7, sale=60.45, icono='lupa', cu='gris', desde=(540, 600))
     + ap(vt('(curva ilustrativa)', 34, '#fff', 'position:absolute;left:60px;top:1110px;text-shadow:3px 3px 0 #000'), A, 54.0, sale=60.45)
     + ventana(X, 470, W, 'Mesa XXL', vt('contexto muy grande', 46) + progreso([(0, 0), (60.7, 100, .9)], color=AZ) + ap(vt('el medio se aprovecha peor ✕', 54, RJ, 'margin-top:12px'), A, 61.95), A, 60.5, sale=63.35, icono='robot', cu='gris', desde=IC['chat'])
     + dialogo(X, 470, W, 'alerta', 'Una mesa más grande <b>no siempre</b> va a ayudar.', A, 63.45, sale=NX, titulo='LogOS', desde=(540, 600))
     + ap('<div style="position:absolute;left:130px;top:960px"><span class="sello">NO SIEMPRE</span></div>', A, 65.3, sale=NX))
Z(65.3, 'golpe')
seccion('s5-estudio', S, NX, b)

# ───────────────────────── 1:08 · Haz cuatro cosas: chat nuevo · resumen y pégalo · reglas en un archivo (CLAUDE.md) · lo importante al principio o al final
S = 67.5; A = E.at(S); NX = 90.85
def paso(n, t, activo):
    return ap(vt(f'{n}. {t}', 50), A, activo, extra='')
CHECK = (lambda T: ''.join(ap(vt(f'{i + 1}. {n}', 46, '#0a0a0a'), A, t0) for i, (n, t0) in enumerate(T)))
PASOS = [('chat nuevo', 70.55), ('resumen y pégalo', 73.8), ('reglas en un archivo', 78.7), ('al principio o al final', 84.15)]
b = (tit([(['Haz cuatro', '*cosas*'], 67.75, 70.5), (['*1.* Chat', '_nuevo_'], 70.55, 73.75), (['*2.* Resumen', 'y _pégalo_'], 73.8, 78.6), (['*3.* Reglas en', 'un _archivo_'], 78.65, 84.05),
          (['*4.* Principio', 'o _final_'], 84.1, None)], A, 67.6, NX, nombre='cuatro-cosas.txt')
     + ventana(X, 1240, W, 'README.md — checklist', CHECK(PASOS), A, 68.9, sale=NX, icono='archivo', desde=IC['readme'])
     # 1: chat nuevo al cambiar de tema
     + ventana(X, 470, W, 'Chat — tema: login', vt('&gt; ya quedó el login', 46, TX), A, 70.7, sale=72.0, cu='negro', icono='compu', desde=IC['chat'])
     + ventana(X, 470, W, 'Chat nuevo — tema: pagos', vt(teclea('&gt; ahora los pagos', A, 72.2, .5), 56, TX) + ap(vt('mesa vacía ✓', 56, TV, 'margin-top:14px'), A, 72.8), A, 72.0, sale=73.75, cu='negro', icono='compu', desde=IC['term'])
     # 2: resumen → pegar
     + ventana(X, 470, W, 'Chat viejo', vt(teclea('&gt; resúmeme lo que hicimos', A, 75.6, .5), 42, TX) + ap(vt('› resumen.txt ✓', 42, TV), A, 76.3), A, 74.3, sale=78.6, cu='negro', icono='compu', desde=IC['chat'])
     + ventana(X, 870, W, 'Chat nuevo', ap(vt('&gt; [pegar resumen.txt]', 42, TA), A, 77.1) + ap(vt('› ya tengo el contexto ✓', 42, TV), A, 77.75), A, 76.9, sale=78.6, cu='negro', icono='compu', desde=IC['term'])
     # 3: reglas fijas en CLAUDE.md
     + ventana(X, 470, W, 'Bloc de notas — CLAUDE.md', ''.join(f'<div class="vt" style="font-size:64px">{teclea(t_, A, a, .45)}</div>' for t_, a in [('# Reglas fijas', 79.5), ('- no tocar config.env', 80.1), ('- usa pnpm', 80.8)])
               + ap(vt('se lee en cada sesión ✓', 50, VD, 'margin-top:12px'), A, 82.5), A, 79.2, sale=84.05, icono='archivo', desde=IC['chat'])
     # 4: lo importante nunca en medio
     + ventana(X, 470, W, 'tu mensaje', ap(vt('① LO IMPORTANTE', 58, VD), A, 86.35) + vt('… mucho texto …', 44, '#777', 'margin:8px 0') + ap(vt('② LO IMPORTANTE', 58, VD), A, 87.45)
               + ap(vt('nunca en medio ✕', 54, RJ, 'margin-top:12px'), A, 89.3), A, 84.3, sale=NX, icono='archivo', cu='gris', desde=IC['term']))
seccion('s6-cuatro', S, NX, b)

# ───────────────────────── 1:31 · ¿qué se le olvidó a tu IA? · nos vemos cuando toque actualizar este README (⌘S)
S = 90.85; A = E.at(S); NX = 93.85
b = (ventana(X, 110, W, 'Pregunta', f'<div style="display:flex;gap:24px;align-items:flex-start">{sprite("info", 100)}{grande(["¿Qué se le", "olvidó a", "tu *IA*?"], A, 91.3, size=90)}</div>', A, 91.0, sale=NX, cu='gris', desde=IC['readme'])
     + ap('<div class="ps" style="position:absolute;left:120px;top:640px;font-size:56px;font-weight:700;color:#fff;text-shadow:4px 4px 0 #000">cuéntame en los comentarios ↓</div>', A, 92.0, sale=NX))
seccion('s7-turno', S, NX, b)

S = 93.85; A = E.at(S)
b = (ventana(X, 110, W, 'README.md', grande(['Nos vemos cuando', 'toque *actualizar*', 'este README'], A, 94.05, size=90), A, 93.9, icono='archivo', desde=IC['readme'])
     + dialogo(110, 560, 860, 'info', '¿Guardar los cambios en <b>README.md</b>?', A, 95.3, botones=('Guardar', 'No'), pulsa=96.1, sale=96.25, titulo='⌘S', desde=(540, 660))
     + ventana(110, 560, 860, 'Guardando…', '<div class="vt" style="font-size:44px;margin-bottom:10px">README.md</div>' + progreso([(0, 0), (96.25, 100, .3)]), A, 96.25, sale=96.65, son='clic', cu='gris')
     + dialogo(110, 560, 860, 'info', '<b>✓ guardado</b>', A, 96.65, titulo='LogOS')
     + cursor([(95.4, 900, 1500), (96.1, 385, 770, True), (97.0, 800, 1300)]))
Z(96.7, 'palomita')
seccion('s8-cierre', S, FIN, b)

# ───────────────────────── barra de menú (todo el video, encima)
SECC = [(0.0, '# Ventana de contexto'), (18.0, '## La mesa'), (28.45, '## Tokens'), (40.1, '## Cuando se llena'), (47.4, '&gt; ⚠ Ojo'), (67.5, '## Qué hacer'), (90.85, '## Tu turno'), (93.85, '✓ guardado')]
A = E.at(0)
SECS = ''.join(ap(f'<span>{n}</span>', A, t, sale=SECC[i + 1][0] if i + 1 < len(SECC) else None, extra='position:absolute;right:24px;top:0;height:64px;display:flex;align-items:center;white-space:nowrap')
               for i, (t, n) in enumerate(SECC))
BARRA = (f'<div class="barra"><span class="lg">{sprite("compu", 40)}LogOS</span><span style="font-weight:500">README.md · #05</span>'
         f'<span class="vt" style="margin-left:auto;font-size:40px;position:relative;width:560px;height:64px;color:#0a1f8f">{SECS}</span></div>')
PIEZAS.append(('barra', 0.0, FIN, E.page('', BARRA, FIN, S0=0.0, transparente=True)))

if __name__ == '__main__':
    lista, ovs = [], []
    for pid, a, b_, html in PIEZAS:
        path = f'{WORK}/{pid}.html'
        open(path, 'w').write(html)
        lista.append([path, round(min(b_, FIN) - a, 2), f'{OUT}/{PRE}{pid}.webm', 1])
        ovs.append({'file': f'{REL}/{PRE}{pid}.webm', 'html': f'{REL}/_html/{pid}.html', 'start': a, 'end': round(min(b_, FIN), 2), 'trimIn': 0, 'scale': 1, 'position': 'center'})
    json.dump(lista, open(f'{OUT}/lista.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(sorted(sfx, key=lambda s: s['t']), open(f'{OUT}/efectos.json', 'w'), indent=0)
    print(f'{len(PIEZAS)} piezas · {len(sfx)} efectos')
