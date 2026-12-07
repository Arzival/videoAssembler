"""El Readme #06 · Los cuatro modelos de Claude y tus límites — edición «Escritorio» (LogOS). El aviso de «llegaste a tu límite» abre el video;
luego /usage, la ventana de 5 horas y el límite semanal; una ficha por modelo (Haiku, Sonnet, Opus, Fable) y tres consejos para que no se acaben los tokens.
La frase de /usage se regrabó (readme/06/correccion.wav, 9 nov) y reemplaza a la de «diagonal status»; la voz anterior quedó en voz/voz-editada-con-status.wav.
Capas: mesa (opaca) → una pieza transparente por sección → barra de menú. Efectos del sistema en `sfx`.
Tiempos = readme/06/voz/voz-editada.wav (107.71 s) + cola.
Uso: python3 ejemplos/readme-06-escritorio.py   (escribe HTML, lista.json, overlays.json y efectos.json; la captura va con granja.py)
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import escritorio as E
from escritorio import grande, progreso, N, icono, cursor, ap, sprite

OUT = os.path.expanduser('~/Documents/Videos/readme/06/escritorio')
REL = 'readme/06/escritorio'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 108.4
PRE = 'rme6-'
PIEZAS, sfx = [], []
X, W = 40, 1000
VD, RJ, AZ, MO = '#14a046', '#d8262a', '#0a1f8f', '#7a2fbf'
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


def medidor(nombre, n, A, t, color):
    """Fila «rapidez ■■■□» que se llena bloque por bloque."""
    cu = ''.join(f'<i style="--d:{A(t + i * .12)};background:{color if i < n else "#cfcfcf"}"></i>' for i in range(4))
    for i in range(n):
        Z(t + i * .12, 'blip')
    return f'<div class="med"><span class="vt">{nombre}</span><b>{cu}</b></div>'


def ficha(num, nombre, color, filas, usos, A, t, sale, t_usos, titulo, sale_t=None):
    """Ficha de un modelo: medidores de rapidez/capacidad/precio y para qué usarlo."""
    cab = f'<div style="display:flex;align-items:center;gap:22px">{sprite("chip", 110)}<div><div class="vt" style="font-size:44px;color:#555">modelo {num} de 4</div><div style="font-weight:700;font-size:118px;line-height:.9;color:{color}">{nombre}</div></div></div>'
    med = ''.join(medidor(a, n, A, t + .5 + i * .45, color) for i, (a, n) in enumerate(filas))
    us = ''.join(ap(vt(f'› {u}', 52, '#0a0a0a'), A, t_ + 0) for u, t_ in usos)
    return (tit(titulo, A, t - .1, sale_t or sale, nombre=f'{nombre.lower()}.txt')
            + ventana(X, 470, W, f'Ficha — {nombre}', cab + f'<div style="margin-top:18px">{med}</div>', A, t, sale=sale, icono='robot', cu='gris', desde=IC['chat'])
            + ventana(X, 1150, W, 'Úsalo para…', us, A, t_usos, sale=sale, icono='archivo', desde=IC['term']))


CSS = """
.med{display:flex;align-items:center;justify-content:space-between;margin:8px 0}.med .vt{font-size:58px}
.med b{display:flex;gap:10px}.med i{display:block;width:96px;height:46px;box-shadow:3px 3px 0 #0a0a0a;transform:scaleX(0);transform-origin:left;animation:medI .2s steps(3) var(--d) forwards}
@keyframes medI{to{transform:none}}
.barras{display:flex;align-items:flex-end;gap:60px;height:440px;padding:20px 60px;background:#fff;box-shadow:inset 3px 3px 0 #828282}
.barras div{flex:1;text-align:center}.barras i{display:block;height:var(--h);background:var(--c);box-shadow:4px 0 0 #0a0a0a;transform:scaleY(0);transform-origin:bottom;animation:medI .5s steps(6) var(--d) forwards}
.sello{display:inline-block;padding:6px 18px;border:6px solid #d8262a;color:#d8262a;font-family:'Jersey 15';font-weight:700;font-size:120px;transform:rotate(-8deg);background:rgba(255,255,255,.85)}
"""

# ───────────────────────── mesa
A = E.at(0)
MESA = (f'<div style="position:absolute;left:0;right:0;top:760px;text-align:center;font-weight:700;font-size:150px;color:rgba(255,255,255,.07);letter-spacing:.05em">LogOS</div>'
        f'<div class="vt" style="position:absolute;left:0;right:0;top:930px;text-align:center;font-size:46px;color:rgba(255,255,255,.12)">README.md · #06 · Modelos y límites</div>'
        + icono(60, 1700, 'archivo', 'README.md', A, 0) + icono(290, 1700, 'carpeta', 'chats/', A, 0) + icono(520, 1700, 'compu', 'Terminal', A, 0))
MESA_CSS = '.mesa{background-image:radial-gradient(rgba(0,0,0,.18) 1.2px,transparent 1.4px),linear-gradient(rgba(255,255,255,.035) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.035) 2px,transparent 2px);background-size:6px 6px,96px 96px,96px 96px}'
PIEZAS.append(('mesa', 0.0, FIN, E.page(MESA_CSS, MESA, FIN, S0=0.0, mesa='', menu=False)))

# ───────────────────────── 0:00 · Ibas tan bien… y de repente llegaste a tu límite
S = 0.0; A = E.at(S); NX = 4.75
CHAT = (vt(teclea('&gt; arregla el checkout', A, .3, .35), 50, TX) + ap(vt('› listo ✓', 50, TV), A, .8)
        + vt(teclea('&gt; ahora los correos', A, 1.2, .35), 50, TX) + ap(vt('› listo ✓', 50, TV), A, 1.7) + vt(teclea('&gt; y el panel…', A, 2.2, .3), 50, TX))
b = (tit([(['Ibas tan', '*bien*…'], .1, None)], A, .05, NX, nombre='gancho.txt')
     + ventana(X, 470, W, 'Claude Code', CHAT, A, .2, sale=NX, cu='negro', icono='compu', desde=IC['term'])
     + dialogo(X, 1000, W, 'error', 'Llegaste a tu <b>límite</b>.', A, 3.05, sale=NX, titulo='Límite de uso', sacude=True)
     + ap('<div style="position:absolute;left:150px;top:1330px"><span class="sello">LÍMITE</span></div>', A, 3.82, sale=NX))
Z(3.82, 'golpe')
seccion('s0-limite', S, NX, b)

# ───────────────────────── 0:05 · aquí van los cuatro modelos de Claude y cuándo usar cada uno
S = 4.75; A = E.at(S); NX = 10.6
MOD = [('Haiku', VD, 6.18), ('Sonnet', AZ, 6.55), ('Opus', MO, 7.05), ('Fable', RJ, 7.33)]
CARP = ''.join(ap(f'<div style="text-align:center;width:210px">{sprite("chip", 130, "margin:0 auto")}<div style="font-weight:700;font-size:56px;color:{c}">{n}</div></div>', A, t_) for n, c, t_ in MOD)
for _, _, t_ in MOD:
    Z(t_, 'blip')
b = (tit([(['*4* modelos', 'de _Claude_'], 5.4, 7.9), (['¿Cuándo usar', '*cada uno*?'], 7.94, None)], A, 4.9, NX, nombre='modelos.txt')
     + ventana(X, 470, W, 'modelos/', f'<div style="display:flex;justify-content:space-between;padding:20px 6px">{CARP}</div>', A, 5.7, sale=NX, icono='carpeta', cu='gris', desde=IC['chat']))
seccion('s1-cuatro', S, NX, b)

# ───────────────────────── 0:11 · el más capaz para renombrar una variable = ir por las tortillas en un tráiler
S = 10.6; A = E.at(S); NX = 17.05
b = (tit([(['El más *capaz*…'], 10.8, 13.7), (['…para _renombrar_', 'una variable'], 12.65, None)], A, 10.7, NX, nombre='exceso.txt')
     + ventana(X, 470, W, 'Claude Code — modelo: el más capaz', vt(teclea('&gt; renombra x → total', A, 12.7, .5), 54, TX) + ap(vt('› pensando a fondo…', 50, TA), A, 13.4), A, 11.9, sale=NX, cu='negro', icono='compu', desde=IC['term'])
     + dialogo(X, 900, W, 'alerta', 'Es como ir por las <b>tortillas</b> en un <b>tráiler</b>.', A, 13.92, sale=NX, titulo='Exceso detectado')
     + ap('<div style="position:absolute;left:190px;top:1320px"><span class="sello">TRÁILER</span></div>', A, 15.93, sale=NX))
Z(15.93, 'golpe')
seccion('s2-trailer', S, NX, b)

# ───────────────────────── 0:17 · ojo: primero revisa cuánto llevas · en Claude Code: /usage, y ahí te dice cuánto llevas
S = 17.05; A = E.at(S); NX = 24.2
USO = (vt(teclea('&gt; /usage', A, 20.8, .5), 64, TX)
       + ap(vt('sesión (5 h)', 44, TX, 'margin-top:12px'), A, 21.8) + ap(progreso([(0, 0), (21.9, 64, .9)], color=TV), A, 21.8)
       + ap(vt('semana', 44, TX, 'margin-top:12px'), A, 22.55) + ap(progreso([(0, 0), (22.65, 31, .7)], color=TA), A, 22.55)
       + ap(vt('(números de ejemplo)', 34, '#999', 'margin-top:10px'), A, 23.1))
b = (tit([(['*Ojo*'], 17.2, 18.0), (['Revisa', 'cuánto _llevas_'], 18.06, None)], A, 17.1, NX, nombre='ojo.txt')
     + ventana(X, 470, W, 'Claude Code', USO, A, 19.7, sale=NX, cu='negro', icono='compu', desde=IC['term']))
Z(21.9, 'sube', .9)
seccion('s3-usage', S, NX, b)

# ───────────────────────── 0:24 · ventana de 5 horas: no se reinicia a una hora fija; empieza con tu primer mensaje
S = 24.2; A = E.at(S); NX = 32.5
LINEA = (f'<div style="position:relative;height:150px;background:#fff;box-shadow:inset 3px 3px 0 #828282">'
         f'<div style="position:absolute;left:30px;right:30px;top:68px;height:14px;background:#cfcfcf"></div>'
         + ap(f'<div style="position:absolute;left:30px;top:52px;width:46px;height:46px;background:{VD};box-shadow:3px 3px 0 #0a0a0a"></div>', A, 28.0)
         + ap(f'<div style="position:absolute;left:30px;top:68px;height:14px;width:880px;background:{VD};transform-origin:left;animation:medI 1.2s steps(10) {A(28.4)} both"></div>', A, 28.4)
         + ap(f'<div style="position:absolute;right:30px;top:40px;width:20px;height:70px;background:{RJ}"></div>', A, 29.2) + '</div>'
         + f'<div style="display:flex;justify-content:space-between;margin-top:10px">{ap(vt("1.er mensaje", 44, VD), A, 28.0)}{ap(vt("+5 h: se reinicia", 44, RJ), A, 29.3)}</div>')
b = (tit([(['Ventana de', '*5 horas*'], 24.4, 27.9), (['No es una', '_hora fija_'], 27.94, None)], A, 24.3, NX, nombre='limites.txt')
     + ventana(X, 470, W, 'Ventana de 5 horas', LINEA, A, 26.4, sale=NX, icono='reloj', cu='gris', desde=IC['chat'])
     + dialogo(X, 1000, W, 'info', 'Empieza con tu <b>primer mensaje</b>.', A, 30.37, sale=NX, titulo='LogOS'))
Z(27.07, 'golpe'); Z(28.4, 'sube', 1.2)
seccion('s4-cinco', S, NX, b)

# ───────────────────────── 0:32 · aparte el límite semanal · la app y Claude Code salen del mismo límite
S = 32.5; A = E.at(S); NX = 40.2
b = (tit([(['Aparte:', 'límite *semanal*'], 32.7, 35.4), (['Salen del', '_mismo_ límite'], 35.47, None)], A, 32.6, NX, nombre='limites.txt')
     + ventana(X, 470, W, 'Límite semanal', vt('esta semana', 44) + progreso([(0, 0), (34.3, 31, .8)], color=AZ), A, 33.5, sale=NX, icono='reloj', cu='gris', desde=IC['chat'])
     + ap(f'<div style="position:absolute;left:90px;top:860px;display:flex;gap:60px;align-items:center">'
          f'<div style="text-align:center">{sprite("mundo", 150)}<div class="vt" style="font-size:54px;color:#fff;text-shadow:3px 3px 0 #000">la app</div></div>'
          f'<div class="vt" style="font-size:120px;color:#fff;text-shadow:4px 4px 0 #000">+</div>'
          f'<div style="text-align:center">{sprite("compu", 150)}<div class="vt" style="font-size:54px;color:#fff;text-shadow:3px 3px 0 #000">Claude Code</div></div></div>', A, 36.58, sale=NX)
     + dialogo(X, 1240, W, 'alerta', 'Todo sale del <b>mismo límite</b>.', A, 38.22, sale=NX, titulo='LogOS'))
Z(36.58, 'blip'); Z(37.12, 'blip')
seccion('s5-semanal', S, NX, b)

# ───────────────────────── 0:40 · Haiku: el más rápido y el más barato · preguntas rápidas, resumir, renombrar
S = 40.2; A = E.at(S); NX = 48.5
b = ficha(1, 'Haiku', VD, [('rapidez', 4), ('capacidad', 1), ('precio', 1)], [('preguntas rápidas', 44.39), ('resumir', 45.95), ('renombrar cosas', 46.74)], A, 40.41, NX, 43.98, [(['*Haiku*'], 40.41, 41.7), (['Rápido y', '_barato_'], 41.77, None)])
seccion('s6-haiku', S, NX, b)

# ───────────────────────── 0:48 · Sonnet: el día a día · cambios chicos o que te explique código
S = 48.5; A = E.at(S); NX = 54.5
b = ficha(2, 'Sonnet', AZ, [('rapidez', 3), ('capacidad', 2), ('precio', 2)], [('el día a día', 50.66), ('cambios chicos', 51.99), ('que te explique código', 52.77)], A, 48.67, NX, 50.35, [(['*Sonnet*'], 48.67, 50.3), (['Para el', '_día a día_'], 50.35, None)])
seccion('s7-sonnet', S, NX, b)

# ───────────────────────── 0:55 · Opus: el recomendado para programar en serio · construir y depurar
S = 54.5; A = E.at(S); NX = 60.9
b = (ficha(3, 'Opus', MO, [('rapidez', 2), ('capacidad', 3), ('precio', 3)], [('programar en serio', 57.29), ('construir', 59.24), ('depurar', 60.14)], A, 54.68, NX, 56.5, [(['*Opus*'], 54.68, 56.15), (['Programar', 'en _serio_'], 56.2, None)])
     + ap('<div style="position:absolute;left:420px;top:960px"><span class="sello" style="font-size:80px;border-color:#14a046;color:#14a046">RECOMENDADO</span></div>', A, 56.51, sale=NX))
Z(56.51, 'golpe')
seccion('s8-opus', S, NX, b)

# ───────────────────────── 1:01 · Fable: el más capaz · el más lento y el más caro · ~2.5× lo que cuesta Opus · solo cuando Opus ya no pudo
S = 60.9; A = E.at(S); NX = 75.6
BARRAS = (f'<div class="barras"><div><i style="--h:104px;--c:{MO};--d:{A(69.0)}"></i>{vt("Opus", 50, MO)}<div class="vt" style="font-size:52px">×1</div></div>'
          f'<div><i style="--h:260px;--c:{RJ};--d:{A(69.6)}"></i>{vt("Fable", 50, RJ)}<div class="vt" style="font-size:52px">{N([(0, 1), (69.6, 2.5, .6)], f="1", pre="×")}</div></div></div>'
          + ap(vt('precio por token', 40, '#555', 'margin-top:8px'), A, 70.2))
b = (ficha(4, 'Fable', RJ, [('rapidez', 1), ('capacidad', 4), ('precio', 4)], [('cuando Opus', 73.94), ('ya no pudo', 74.66)], A, 61.04, 68.1, 72.27, [(['*Fable*'], 61.04, 62.95), (['El más _capaz_'], 63.03, 64.8), (['Lento y', '*caro*'], 64.86, 71.9), (['Solo si Opus', '_no pudo_'], 71.95, None)], sale_t=NX)
     + ventana(X, 470, W, 'Precio — Fable vs Opus', BARRAS, A, 68.15, sale=NX, icono='lupa', cu='gris', desde=(540, 700)))
Z(69.0, 'sube', .5); Z(69.6, 'sube', .6)
seccion('s9-fable', S, NX, b)

# ───────────────────────── 1:16 · en mi homelab y mi día a día: Opus para lo pesado, Sonnet para lo repetitivo
S = 75.6; A = E.at(S); NX = 82.85
b = (tit([(['Yo, en mi', '*homelab*'], 75.75, None)], A, 75.7, NX, nombre='armando.txt')
     + ventana(X, 470, W, 'homelab — lo que yo uso', f'<div style="display:flex;align-items:center;gap:26px">{sprite("servidor", 130)}<div>'
               + ap(vt(f'<b style="color:{MO}">Opus</b> → lo pesado', 64), A, 77.84) + ap(vt(f'<b style="color:{AZ}">Sonnet</b> → lo repetitivo', 64, extra='margin-top:10px'), A, 81.82) + '</div></div>',
               A, 76.4, sale=NX, icono='servidor', cu='gris', desde=IC['chat']))
seccion('s10-homelab', S, NX, b)

# ───────────────────────── 1:23 · tres cosas para que no se te acaben los tokens: modelo más chico · chat nuevo por tema · no pegues archivos completos
S = 82.85; A = E.at(S); NX = 96.2
PASOS = [('el modelo más chico que te sirva', 86.22), ('un chat nuevo por tema', 89.6), ('no pegues archivos completos', 92.98)]
CHECK = ''.join(ap(vt(f'{i + 1}. {n}', 46, '#0a0a0a'), A, t0) for i, (n, t0) in enumerate(PASOS))
for _, t0 in PASOS:
    Z(t0, 'palomita')
b = (tit([(['Que no se', 'acaben tus *tokens*'], 83.03, 85.75), (['*1.* El modelo', 'más _chico_'], 85.79, 89.1), (['*2.* Chat nuevo', 'por _tema_'], 89.19, 92.0),
          (['*3.* No pegues', 'archivos _completos_'], 92.08, None)], A, 82.95, NX, nombre='tres-cosas.txt')
     + ventana(X, 1240, W, 'README.md — checklist', CHECK, A, 84.5, sale=NX, icono='archivo', desde=IC['readme'])
     + ventana(X, 470, W, 'modelo', vt('Fable', 56, '#999', 'text-decoration:line-through') + ap(vt('Haiku ✓ alcanza', 60, VD), A, 87.27), A, 86.3, sale=89.1, icono='robot', cu='gris', desde=IC['chat'])
     + ventana(X, 470, W, 'Chat nuevo — tema: pagos', vt(teclea('&gt; ahora los pagos', A, 90.3, .5), 56, TX) + ap(vt('mesa vacía ✓', 56, TV, 'margin-top:14px'), A, 90.9), A, 89.6, sale=92.0, cu='negro', icono='compu', desde=IC['term'])
     + ventana(X, 470, W, 'Pegar', vt('app.js — 4,000 líneas', 52, RJ, 'text-decoration:line-through') + ap(vt('solo la función que falla ✓', 52, VD, 'margin-top:10px'), A, 94.0), A, 92.9, sale=NX, icono='archivo', cu='gris', desde=IC['chat']))
seccion('s11-tres', S, NX, b)

# ───────────────────────── 1:36 · una tarea grande que lee y cambia muchos archivos gasta más que un mensaje simple
S = 96.2; A = E.at(S); NX = 102.25
GASTO = (f'<div class="barras"><div><i style="--h:30px;--c:{VD};--d:{A(100.6)}"></i>{vt("mensaje simple", 42, VD)}</div>'
         f'<div><i style="--h:260px;--c:{RJ};--d:{A(98.8)}"></i>{vt("tarea grande", 42, RJ)}</div></div>' + ap(vt('(ilustrativo)', 34, '#777', 'margin-top:8px'), A, 99.5))
b = (tit([(['Una tarea', '*grande*…'], 96.35, 99.3), (['…gasta _más_'], 99.33, None)], A, 96.3, NX, nombre='gasto.txt')
     + ventana(X, 470, W, 'Claude Code — tarea grande', ''.join(ap(vt(f'› lee {f}', 42, TA), A, 97.7 + i * .2) for i, f in enumerate(['api/', 'web/', 'tests/'])) + ap(vt('› cambia 23 archivos', 42, TR), A, 98.4), A, 97.0, sale=99.3, cu='negro', icono='compu', desde=IC['term'])
     + ventana(X, 470, W, 'Tokens gastados', GASTO, A, 98.7, sale=NX, icono='lupa', cu='gris', desde=(540, 700)))
Z(98.8, 'sube', .5)
seccion('s12-gasto', S, NX, b)

# ───────────────────────── 1:42 · ¿a ti con qué modelo se te acaba más rápido?
S = 102.25; A = E.at(S); NX = 105.6
b = (ventana(X, 110, W, 'Pregunta', f'<div style="display:flex;gap:24px;align-items:flex-start">{sprite("info", 100)}{grande(["¿Con qué", "modelo se te", "*acaba* más rápido?"], A, 103.18, size=86)}</div>', A, 102.4, sale=NX, cu='gris', desde=IC['readme'])
     + ap('<div class="ps" style="position:absolute;left:120px;top:680px;font-size:56px;font-weight:700;color:#fff;text-shadow:4px 4px 0 #000">cuéntame en los comentarios ↓</div>', A, 103.9, sale=NX))
seccion('s13-turno', S, NX, b)

S = 105.6; A = E.at(S)
b = (ventana(X, 110, W, 'README.md', grande(['Nos vemos en', 'un próximo', '*README*'], A, 105.73, size=90), A, 105.65, icono='archivo', desde=IC['readme'])
     + dialogo(110, 560, 860, 'info', '¿Guardar los cambios en <b>README.md</b>?', A, 106.6, botones=('Guardar', 'No'), pulsa=107.3, sale=107.45, titulo='⌘S', desde=(540, 660))
     + ventana(110, 560, 860, 'Guardando…', '<div class="vt" style="font-size:44px;margin-bottom:10px">README.md</div>' + progreso([(0, 0), (107.45, 100, .3)]), A, 107.45, sale=107.85, son='clic', cu='gris')
     + dialogo(110, 560, 860, 'info', '<b>✓ guardado</b>', A, 107.85, titulo='LogOS')
     + cursor([(106.7, 900, 1500), (107.3, 385, 770, True), (108.2, 800, 1300)]))
Z(107.9, 'palomita')
seccion('s14-cierre', S, FIN, b)

# ───────────────────────── barra de menú (todo el video, encima)
SECC = [(0.0, '# Modelos y límites'), (17.05, '## Tus límites'), (40.2, '## Haiku'), (48.5, '## Sonnet'), (54.5, '## Opus'), (60.9, '## Fable'), (82.85, '## Ahorra tokens'),
        (102.25, '## Tu turno'), (105.6, '✓ guardado')]
A = E.at(0)
SECS = ''.join(ap(f'<span>{n}</span>', A, t, sale=SECC[i + 1][0] if i + 1 < len(SECC) else None, extra='position:absolute;right:24px;top:0;height:64px;display:flex;align-items:center;white-space:nowrap')
               for i, (t, n) in enumerate(SECC))
BARRA = (f'<div class="barra"><span class="lg">{sprite("compu", 40)}LogOS</span><span style="font-weight:500">README.md · #06</span>'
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
