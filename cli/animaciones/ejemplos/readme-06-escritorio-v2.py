"""El Readme #06 · Los cuatro modelos de Claude y tus límites — PROPUESTA «Escritorio vivo» (v2 de readme-06-escritorio.py).
Mismos tiempos de voz y mismos datos; cambia cómo se mueve el sistema: un solo cursor conduce el video (doble clic en los íconos,
pulsa × y _, arrastra, estira ventanas, tira el archivo a la papelera), las ventanas tienen foco y orden, el tapiz cambia a persiana
con cada modelo, el reloj de la barra corre (y se adelanta 5 horas cuando toca), hay avisos, y cada modelo tiene su sólido 3D
(más caras = más capaz, gira más rápido = más veloz). La pantalla vertical va llena: título, ventana principal y panel de datos.
Capas: mesa (tapiz + íconos) → una pieza por sección → encima (barra, avisos y cursor).
Tiempos = readme/06/voz/voz-editada.wav (107.71 s, con la frase de /usage regrabada) + cola.
Uso: python3 ejemplos/readme-06-escritorio-v2.py   (escribe HTML, lista.json, overlays.json y efectos.json en readme/06/escritorio-v2;
     PREV=1 escribe además _prev/<sección>.html con las tres capas juntas para revisar con foto.ts)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import escritorio as E
import escritorio_vivo as V
from escritorio import grande, progreso, N, ap
from escritorio_vivo import sprite, Mundo, Sec, on, tw, jv, solido, reloj, tanque, barra_h

OUT = os.path.expanduser('~/Documents/Videos/readme/06/escritorio-v2')
REL = 'readme/06/escritorio-v2'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 108.4
PRE = 'rme6v2-'
PIEZAS = []
X, W = 40, 1000
VD, RJ, AZ, MO = '#14a046', '#d8262a', '#0a1f8f', '#7a2fbf'
TX, TV, TR, TA = '#e8e8e8', '#33ff66', '#ff5555', '#7fb0ff'   # sobre terminal negra
TEAL = '#0e7c7b'
MODELOS = [('Haiku', VD, 'tetra', 2.6, '#0f5e3a'), ('Sonnet', AZ, 'cubo', 1.7, '#16357a'), ('Opus', MO, 'octa', 1.1, '#4b3fa0'), ('Fable', RJ, 'icosa', .55, '#7a1414')]
SOL = {n: (c, f, v) for n, c, f, v, _ in MODELOS}
M = Mundo({'readme': (35, 1560, 'archivo', 'README.md'), 'chats': (240, 1560, 'carpeta', 'chats/'), 'term': (445, 1560, 'compu', 'Terminal'),
           'modelos': (650, 1560, 'chip', 'modelos/'), 'pap': (855, 1560, 'papelera', 'Papelera', 'papelera2')}, cursor0=(540, 1612), tapiz=TEAL)
Z = M.Z


def teclea(txt, A, t, dt=None):
    n = max(3, len(E._txt(txt)))
    dt = dt or min(1.2, .03 * n + .15)
    Z(t, 'teclas', dt)
    return E.teclea(txt, A, t, dt)


def vt(txt, size=44, color='#0a0a0a', extra=''):
    return f'<div class="vt" style="font-size:{round(size * 1.3)}px;line-height:1.08;color:{color};{extra}">{txt}</div>'


def dialogo(x, y, w, ic, texto, A, t, sale=None, son=True, **kw):
    if son:
        Z(t, 'error' if ic == 'error' else 'aviso')
    if kw.get('pulsa'):
        Z(kw['pulsa'], 'clic')
    return E.dialogo(x, y, w, ic, texto, A, t, sale=sale, **kw)


def tit(s, items, t, nombre, size=100, h=326, y=96):
    """Bloc de notas con el titular de la sección (texto que se teclea y se reemplaza)."""
    A = s.A
    cu = '<div style="position:relative;height:100%">' + ''.join(ap(grande(ln, A, a, size=size), A, a, sale=b, extra='position:absolute;left:0;top:0;right:0') for ln, a, b in items) + '</div>'
    for ln, a, _ in items:
        Z(a, 'teclas', .5)
    return s.win(X, y, W, h, f'Bloc de notas — {nombre}', cu, icono='archivo', app='readme').abre(t, son='clic')


def cierra(s, pid=None, **kw):
    body = s.fin(**kw)
    end = s.NX + E.COLA if s.NX < FIN else FIN
    PIEZAS.append((s.pid, s.S, round(end, 2), body, CSS))


def medidor(nombre, n, A, t, color):
    cu = ''.join(f'<i style="--d:{A(t + i * .12)};background:{color if i < n else "#cfcfcf"}"></i>' for i in range(4))
    for i in range(n):
        Z(t + i * .12, 'blip')
    return f'<div class="med"><span class="vt">{nombre}</span><b>{cu}</b></div>'


CSS = """
.med{display:flex;align-items:center;justify-content:space-between;margin:6px 0}.med .vt{font-size:58px}
.med b{display:flex;gap:10px}.med i{display:block;width:96px;height:46px;box-shadow:3px 3px 0 #0a0a0a;transform:scaleX(0);transform-origin:left;animation:medI .2s steps(3) var(--d) forwards}
@keyframes medI{to{transform:none}}
.sello{display:inline-block;padding:6px 18px;border:6px solid #d8262a;color:#d8262a;font-family:'Jersey 15';font-weight:700;font-size:120px;transform:rotate(-8deg);background:rgba(255,255,255,.9)}
.uz.lim .pg{--pc:#d8262a}
.cel{display:flex;flex-direction:column;align-items:center;padding:10px 0 6px;font-weight:700;font-size:64px;line-height:1}
.cel.hl{background:#0a1f8f}.cel.hl>span{color:#fff!important}
.fila{display:flex;align-items:center;gap:20px;padding:6px 16px;font-weight:700;font-size:64px;line-height:1.05}
.fila.hl{background:#0a1f8f;color:#fff!important}.fila.hl *{color:#fff!important}
.rad{width:44px;height:44px;border-radius:50%;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #dfdfdf;position:relative;flex:none}
.hl .rad:after,.rad.si:after{content:'';position:absolute;left:12px;top:12px;width:20px;height:20px;border-radius:50%;background:#0a0a0a}
.cod div{font-family:VT323;font-size:44px;line-height:1.12;white-space:pre;padding:0 10px}
.cod.todo div,.cod div.sl2{background:#0a1f8f;color:#fff}
.chk{display:flex;align-items:center;gap:18px;margin:4px 0}.chk>i{display:block;width:50px;height:50px;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #dfdfdf,inset 6px 6px 0 #0a0a0a;flex:none;position:relative}
.chk>i b{position:absolute;left:6px;top:-12px;font-size:60px;color:#14a046}
.btn.prx{box-shadow:inset 3px 3px 0 #0a0a0a,inset -3px -3px 0 #fff,inset 6px 6px 0 #828282;transform:translate(2px,2px)}
.tach{text-decoration:line-through;text-decoration-color:#d8262a;text-decoration-thickness:8px}
.px{position:absolute;image-rendering:pixelated}
.strip{display:flex;justify-content:space-between;align-items:center;height:100%}
.strip span{display:flex;align-items:center;gap:10px;padding:2px 12px;font-weight:700;font-size:44px}.strip span.hl{background:#0a1f8f;color:#fff!important}
.strip i{display:block;width:26px;height:26px;box-shadow:3px 3px 0 #0a0a0a}
.dia{flex:1;height:86px;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #dfdfdf;text-align:center;font-family:VT323;font-size:60px;line-height:86px}
.dia.vis2{background:#0a1f8f;color:#fff}
"""

# ───────────────────────── 0:00 · Ibas tan bien… y de repente llegaste a tu límite
s = Sec(M, 's0-limite', 0.0, 4.75); A = s.A
tit(s, [(['Ibas tan', '*bien*…'], .1, None)], .05, 'gancho.txt')
CHAT = (vt(teclea('&gt; arregla el checkout', A, .3, .35), 50, TX) + ap(vt('› listo ✓', 50, TV), A, .8)
        + vt(teclea('&gt; ahora los correos', A, 1.2, .35), 50, TX) + ap(vt('› listo ✓', 50, TV), A, 1.7) + vt(teclea('&gt; y el panel…', A, 2.2, .3), 50, TX)
        + jv(vt('✗ límite de uso alcanzado', 50, TR), 3.05))
M.sel['term'].append((0, .45))
s.win(X, 440, W, 470, 'Claude Code', CHAT, icono='compu', cu='negro', app='term').abre(.2)
USO = (f'<div class="uz"{on((3.05, None, "lim"))}><div style="display:flex;justify-content:space-between;align-items:baseline">{vt("tokens de la sesión", 46)}'
       f'<div style="font-weight:700;font-size:84px;line-height:1">{N([(0, 78), (.8, 86, .3), (1.7, 94, .3), (2.6, 100, .45)], f="p")}</div></div>'
       + progreso([(0, 78), (.8, 86, .3), (1.7, 94, .3), (2.6, 100, .45)], color=VD) + '</div>')
s.win(X, 928, W, 250, 'Uso de la sesión', USO, icono='reloj', cu='gris').abre(.35, desde=(540, 1050))
for i in range(5):
    s.mas(dialogo(60 + i * 34, 560 + i * 118, 820, 'error', 'Llegaste a tu <b>límite</b>.', A, 3.05 + i * .13, sale=4.75 + i * .04, titulo='Límite de uso', sacude=(i == 0), z=60 + i, son=(i == 0)))
    if i:
        Z(3.05 + i * .13, 'blip')
s.mas(ap('<span class="sello" style="font-size:190px">LÍMITE</span>', A, 3.82, sale=4.75, extra='position:absolute;left:120px;top:1290px;z-index:80'))
Z(3.82, 'golpe')
M.ir(1.0, 760, 700, 'f', 0, .5); M.ir(3.05, 760, 700, 'n', 0, 0); M.ir(4.2, 606, 1262, 'f', 1, .5); M.ir(4.45, 606, 1262, 'f', 1, .1); Z(4.2, 'clic'); Z(4.45, 'clic')
M.tapiz(3.05, '#7a1414'); M.tapiz(4.75, TEAL)
cierra(s, clic=False)

# ───────────────────────── 0:05 · aquí van los cuatro modelos de Claude y cuándo usar cada uno
s = Sec(M, 's1-cuatro', 4.75, 10.6); A = s.A
tit(s, [(['*4* modelos', 'de _Claude_'], 5.4, 7.9), (['¿Cuándo usar', '*cada uno*?'], 7.94, None)], 4.9, 'modelos.txt')
T_AP, T_HV = [6.18, 6.55, 7.05, 7.33], [7.94, 8.63, 9.03, 9.43]
CEL = ''
for i, (n, c, f, v, _) in enumerate(MODELOS):
    CEL += jv(f'<div class="cel"{on((T_HV[i], T_HV[i + 1] if i < 3 else None, "hl"))}>{solido(f, c, 240, 80, v)}<span style="color:{c};margin-top:8px;font-size:76px">{n}</span></div>', T_AP[i], extra='width:470px')
    Z(T_AP[i], 'pop')
s.win(X, 440, W, 772, 'modelos/', f'<div style="display:flex;flex-wrap:wrap;justify-content:space-between;row-gap:8px">{CEL}</div>', icono='carpeta', cu='gris', app='modelos').abre(5.7, clic=True)
PROP = ''.join(jv(f'<div style="display:flex;justify-content:space-between;align-items:center"><div style="font-weight:700;font-size:110px;line-height:.9;color:{c}">{n}</div>'
                  f'<div class="vt" style="font-size:54px;text-align:right;line-height:1.05">¿para qué?<br>¿qué tan rápido?<br>¿cuánto cuesta?</div></div>',
                  T_HV[i], T_HV[i + 1] if i < 3 else None, extra='position:absolute;left:24px;right:24px;top:20px') for i, (n, c, *_r) in enumerate(MODELOS))
s.win(X, 1228, W, 290, 'Propiedades', f'<div style="position:relative;height:100%">{PROP}</div>', icono='lupa', cu='gris').abre(7.75, desde=(540, 1350))
for i, t_ in enumerate(T_HV):
    M.ir(t_, 300 + (i % 2) * 480, 690 + (i // 2) * 340, 'm', 1, .35); Z(t_, 'clic')
cierra(s)

# ───────────────────────── 0:11 · el más capaz para renombrar una variable = ir por las tortillas en un tráiler
s = Sec(M, 's2-trailer', 10.6, 17.05); A = s.A
tit(s, [(['El más *capaz*…'], 10.8, 12.6), (['…para _renombrar_', 'una variable'], 12.65, None)], 10.7, 'exceso.txt')
TER = (vt(teclea('&gt; renombra x → total', A, 12.7, .5), 54, TX) + ap(vt('› pensando a fondo…', 50, TA), A, 13.4)
       + ap(f'<div style="display:flex;align-items:center;gap:18px;margin-top:12px">{vt("tokens", 44, TR)}<div style="flex:1">{progreso([(0, 0), (13.5, 92, 3.0)], color=TR)}</div></div>', A, 13.5))
s.win(X, 440, W, 420, 'Claude Code — modelo: el más capaz', TER, icono='compu', cu='negro', app='term').abre(11.9, clic=True)
Z(13.5, 'sube', 1.2)
s.mas(dialogo(X, 878, W, 'alerta', 'Es como ir por las <b>tortillas</b> en un <b>tráiler</b>.', A, 13.92, sale=17.05, titulo='Exceso detectado', z=45))
U = 12


def caja(x, y, w, h, c, extra=''):
    return f'<i style="position:absolute;left:{x * U}px;top:{y * U}px;width:{w * U}px;height:{h * U}px;background:{c};{extra}"></i>'


def rueda(x):
    return caja(x + 1, 18, 4, 6, '#0a0a0a') + caja(x, 19, 6, 4, '#0a0a0a') + caja(x + 2, 20, 2, 2, '#c3c3c3')


TRAILER = (caja(15, 0, 50, 18, '#0a0a0a') + caja(16, 1, 48, 16, '#f2f2f2') + caja(0, 6, 14, 12, '#0a0a0a') + caja(1, 7, 12, 10, RJ) + caja(2, 8, 6, 5, '#9fd3ff') + caja(0, 17, 65, 2, '#3a3a3a')
           + caja(14, 14, 1, 3, '#0a0a0a') + rueda(3) + rueda(20) + rueda(27) + rueda(50) + rueda(57)
           + f'<div style="position:absolute;left:{16 * U}px;top:{1 * U}px;width:{48 * U}px;height:{16 * U}px;display:flex;flex-direction:column;justify-content:center;align-items:center;font-weight:700;line-height:.95">'
             f'<span style="font-size:90px;color:{RJ}">EL MÁS CAPAZ</span><span class="vt" style="font-size:56px">carga: 1 variable</span></div>')
s.mas(f'<div class="jv" style="position:absolute;top:1232px;width:780px;height:288px;z-index:30;font-style:normal"{on((14.3, 17.05, "vis"))}{tw(("left", [(0, 1100), (14.3, 286, 1.45)], "px", 22))}>{TRAILER}</div>')
TORT = ''.join(f'<i style="position:absolute;left:{10 - j * 3}px;top:{58 - j * 16}px;width:150px;height:22px;border-radius:50%;background:#e9cf8f;border:4px solid #0a0a0a"></i>' for j in range(3))
s.mas(jv(f'<div style="position:relative;width:180px;height:90px">{TORT}</div><div class="vt" style="font-size:46px;color:#fff;text-shadow:3px 3px 0 #000;text-align:center;margin-top:6px">las tortillas</div>',
         14.83, 17.05, extra='position:absolute;left:50px;top:1370px;z-index:31'))
Z(14.83, 'pop'); Z(14.3, 'motor', 1.4, g=.5)
s.mas(ap('<span class="sello" style="font-size:100px">TRÁILER</span>', A, 15.93, sale=17.05, extra='position:absolute;left:40px;top:1196px;z-index:80'))
Z(15.93, 'golpe')
M.ir(12.6, 300, 600, 'f', 0, .45); M.ir(13.4, 300, 600, 'e', 0, 0); M.ir(13.92, 300, 600, 'f', 0, 0)
cierra(s)

# ───────────────────────── 0:17 · ojo: primero revisa cuánto llevas · en Claude Code: /usage, y ahí te dice cuánto llevas
s = Sec(M, 's3-usage', 17.05, 24.2); A = s.A
tit(s, [(['*Ojo*'], 17.2, 18.0), (['Revisa', 'cuánto _llevas_'], 17.95, None)], 17.1, 'ojo.txt')
s.mas(f'<div class="jv" style="position:absolute;left:340px;top:560px"{on(*[(17.21 + i * .5, 17.21 + i * .5 + .32, "vis") for i in range(5)])}>{sprite("alerta", 400)}</div>')
Z(17.21, 'aviso')
USO = (vt(teclea('&gt; /usage', A, 20.8, .5), 64, TX)
       + ap(vt('sesión (5 h)', 44, TX, 'margin-top:12px'), A, 21.8) + ap(progreso([(0, 0), (21.9, 64, .9)], color=TV), A, 21.8)
       + ap(vt('semana', 44, TX, 'margin-top:12px'), A, 22.55) + ap(progreso([(0, 0), (22.65, 31, .7)], color=TA), A, 22.55)
       + ap(vt('(números de ejemplo)', 34, '#999', 'margin-top:10px'), A, 23.1))
s.win(X, 440, W, 540, 'Claude Code', USO, icono='compu', cu='negro', app='term').abre(19.68, clic=True)
PANEL = ('<div style="display:flex;justify-content:space-around;align-items:flex-end;height:100%">'
         + ''.join(f'<div style="display:flex;align-items:flex-end;gap:22px">{tanque([(0, 0), (t_, v_, d_)], 170, 330, c_)}<div><div style="font-weight:700;font-size:120px;line-height:.9;color:{c_}">{N([(0, 0), (t_, v_, d_)], f="p")}</div>'
                   f'{vt(n_, 50)}</div></div>' for n_, v_, t_, d_, c_ in (('sesión', 64, 21.9, .9, VD), ('semana', 31, 22.65, .7, AZ))) + '</div>')
s.win(X, 998, W, 470, 'Uso — cuánto llevas', PANEL, icono='reloj', cu='gris').abre(21.76, desde=(540, 1200))
Z(21.9, 'sube', .9); Z(22.65, 'sube', .7)
M.ir(20.7, 330, 640, 'f', 0, .5)
cierra(s)

# ───────────────────────── 0:24 · ventana de 5 horas: no se reinicia a una hora fija; empieza con tu primer mensaje
s = Sec(M, 's4-cinco', 24.2, 32.5); A = s.A
tit(s, [(['Ventana de', '*5 horas*'], 24.5, 27.95), (['No es una', '_hora fija_'], 28.02, None)], 24.35, 'limites.txt')
T0, T1 = 27.4, 29.0
LINEA = (f'<div style="display:flex;gap:30px;align-items:center">{reloj([(0, 21.7), (T0, 26.7, T1 - T0)], 230)}'
         f'<div style="flex:1">{vt("tu sesión", 50)}{progreso([(0, 0), (T0, 84, T1 - T0), (29.3, 0, .12)], color=VD)}'
         f'<div style="display:flex;justify-content:space-between">{vt("horas", 44, "#555")}<div style="font-weight:700;font-size:84px;line-height:1">{N([(0, 0), (T0, 5, T1 - T0)], f="1")} h</div></div></div></div>'
         f'<div style="position:relative;height:110px;margin-top:14px;background:#fff;box-shadow:inset 3px 3px 0 #828282">'
         f'<div style="position:absolute;left:30px;right:30px;top:48px;height:14px;background:#cfcfcf"></div>'
         + ap(f'<div style="position:absolute;left:30px;top:32px;width:46px;height:46px;background:{VD};box-shadow:3px 3px 0 #0a0a0a"></div>', A, 27.16)
         + f'<div style="position:absolute;left:30px;top:48px;height:14px;background:{VD}"{tw(("width", [(0, 0), (T0, 884, T1 - T0)], "px", 34))}></div>'
         + ap(f'<div style="position:absolute;right:30px;top:20px;width:20px;height:70px;background:{RJ}"></div>', A, 29.1) + '</div>'
         + f'<div style="display:flex;justify-content:space-between;margin-top:8px">{ap(vt("1.er mensaje", 44, VD), A, 27.16)}{ap(vt("+5 h: se reinicia", 44, RJ), A, 29.1)}</div>')
s.win(X, 440, W, 560, 'Ventana de 5 horas', LINEA, icono='reloj', cu='gris').abre(25.4, desde=(540, 700))
M.hora(T0, 300, T1 - T0); Z(T0, 'sube', T1 - T0); Z(27.16, 'golpe'); Z(29.3, 'cae')
FIJA = (f'<div style="display:flex;align-items:center;justify-content:space-between"><div><div class="vt" style="font-size:46px;color:#555">¿se reinicia a una hora fija?</div>'
        f'<div style="font-weight:700;font-size:96px;line-height:1"{on((29.27, None, "tach"))}>12:00 a. m.</div></div>'
        + jv('<span class="sello" style="font-size:92px">NO</span>', 29.68) + '</div>')
s.win(X, 1018, W, 250, 'Reinicio', FIJA, icono='alerta', cu='gris').abre(28.21, desde=(540, 1140))
Z(29.68, 'golpe')
s.mas(dialogo(X, 1276, W, 'info', 'Empieza con tu <b>primer mensaje</b>.', A, 30.45, sale=32.5, titulo='LogOS', z=45))
M.aviso(29.3, 'Tu ventana de 5 h<br>se reinició', 'reloj', 1.6, son=None)
M.ir(27.1, 110, 950, 'm', 1, .5); Z(27.1, 'clic')
cierra(s)

# ───────────────────────── 0:32 · aparte el límite semanal · la app y Claude Code salen del mismo límite
s = Sec(M, 's5-semanal', 32.5, 40.2); A = s.A
tit(s, [(['Aparte:', 'límite *semanal*'], 32.8, 35.5), (['Salen del', '_mismo_ límite'], 35.55, None)], 32.65, 'limites.txt')
DIAS = '<div style="display:flex;gap:10px;margin-bottom:14px">' + ''.join(f'<div class="dia"{on((34.31 + i * .1, None, "vis2")) if i < 2 else ""}>{d}</div>' for i, d in enumerate('LMMJVSD')) + '</div>'
s.win(X, 440, W, 340, 'Límite semanal', DIAS + vt('esta semana', 44) + progreso([(0, 0), (34.31, 31, .8)], color=AZ), icono='reloj', cu='gris').abre(33.5, desde=(540, 600))
Z(34.31, 'sube', .8)
for x_, spr, lab, t_ in ((120, 'mundo', 'la app', 36.65), (660, 'compu', 'Claude Code', 37.2)):
    s.mas(jv(f'{sprite(spr, 170, "margin:0 auto")}<div class="vt" style="font-size:56px;color:#fff;text-shadow:3px 3px 0 #000;text-align:center;white-space:nowrap">{lab}</div>', t_, 40.2, extra=f'position:absolute;left:{x_}px;top:800px;width:300px'))
    s.mas(jv('', 37.9, 40.2, extra=f'position:absolute;left:{x_ + 140}px;top:1052px;width:20px;height:98px;background:#0a0a0a;box-shadow:inset 6px 0 0 #828282'))
    Z(t_, 'pop')
    for j in range(5):
        tt = 37.97 + j * .3 + (.15 if x_ > 400 else 0)
        s.mas(f'<i class="jv" style="position:absolute;left:{x_ + 134}px;width:32px;height:32px;background:#ffd400;box-shadow:inset -4px -4px 0 #c48a3a,0 0 0 4px #0a0a0a;z-index:44"{on((tt, tt + .3, "vis"))}{tw(("top", [(0, 1040), (tt, 1150, .3)], "px", 20))}></i>')
        Z(tt + .28, 'moneda')
MISMO = (f'<div style="display:flex;gap:24px;align-items:center">{sprite("alerta", 100)}<div class="ps" style="font-size:44px;font-weight:700;line-height:1.15">Todo sale del<br><span style="color:{RJ}">mismo límite</span>.</div></div>'
         f'<div style="margin-top:16px">{progreso([(0, 31)] + [(38.25 + j * .15, 31 + (j + 1) * 3, .1) for j in range(10)], color=AZ)}</div>')
s.win(X, 1150, W, 330, 'Un solo límite', MISMO, icono='reloj', cu='gris').abre(37.75, desde=(540, 1300))
M.ir(36.6, 540, 1000, 'f', 0, .5)
cierra(s)


# ───────────────────────── fichas de modelo
def ficha(pid, S, NX, num, t, filas, usos, t_usos, titulo, extra=None, tira_hasta=None):
    nombre, color, forma, vel, fondo = MODELOS[num - 1]
    s = Sec(M, pid, S, NX); A = s.A
    M.tapiz(S + .05, fondo)
    tit(s, titulo, t - .15, f'{nombre.lower()}.txt')
    cab = (f'<div style="display:flex;align-items:center;gap:26px">{solido(forma, color, 240, 80, vel)}<div><div class="vt" style="font-size:46px;color:#555">modelo {num} de 4</div>'
           f'<div style="font-weight:700;font-size:150px;line-height:.86;color:{color}">{nombre}</div></div></div>')
    med = ''.join(medidor(a, n, A, t_, color) for a, n, t_ in filas)
    fw = s.win(X, 440, W, 540, f'Ficha — {nombre}', cab + f'<div style="margin-top:12px">{med}</div>', icono='chip', cu='gris', app='modelos').abre(t, clic=True)
    us = ''.join(ap(vt(f'<span style="color:{color}">✓</span> {u}', 54, '#0a0a0a'), A, t_) for u, t_ in usos)
    for _, t_ in usos:
        Z(t_, 'palomita')
    uw = s.win(X, 998, W, 350, 'Úsalo para…', us, icono='archivo').abre(t_usos, desde=(540, 1150)) if usos else None
    if usos:
        M.ir(t_usos + .6, 860, 1180, 'f', 0, .5)
    celdas = ''.join(f'<span class="{"hl" if i == num - 1 else ""}" style="color:{c}"><i style="background:{c}"></i>{n}{" ✓" if i < num - 1 else ""}</span>' for i, (n, c, *_r) in enumerate(MODELOS))
    tira = s.win(X, 1366, W, 150, 'modelos/ — 4 elementos', f'<div class="strip">{celdas}</div>', icono='carpeta', cu='gris')
    if num == 1:
        tira.abre(t + .25, desde='modelos')
    else:
        tira.abre(S, zoom=False, son=None)
    tira.fijo = tira_hasta is None and num < 4
    if extra:
        extra(s, A, fw, uw, tira)
    cierra(s)


ficha('s6-haiku', 40.2, 48.5, 1, 40.62, [('rapidez', 4, 42.30), ('precio', 1, 43.18), ('capacidad', 1, 43.55)],
      [('preguntas rápidas', 44.47), ('resumir', 46.03), ('renombrar cosas', 46.82)], 43.75, [(['*Haiku*'], 40.5, 41.8), (['Rápido y', '_barato_'], 41.85, None)])
ficha('s7-sonnet', 48.5, 54.5, 2, 48.95, [('rapidez', 3, 50.0), ('capacidad', 2, 50.3), ('precio', 2, 50.6)],
      [('el día a día', 51.12), ('cambios chicos', 52.07), ('que te explique código', 52.76)], 50.75, [(['*Sonnet*'], 48.75, 50.4), (['Para el', '_día a día_'], 50.45, None)])


def opus_extra(s, A, fw, uw, tira):
    s.mas(ap('<span class="sello" style="font-size:84px;border-color:#14a046;color:#14a046">RECOMENDADO</span>', A, 56.60, sale=60.9, extra='position:absolute;left:400px;top:470px;z-index:80'))
    Z(56.60, 'golpe')


ficha('s8-opus', 54.5, 60.9, 3, 54.95, [('capacidad', 3, 56.0), ('rapidez', 2, 56.2), ('precio', 3, 56.4)],
      [('programar en serio', 57.65), ('construir', 59.31), ('depurar', 60.21)], 57.37, [(['*Opus*'], 54.76, 56.2), (['Programar', 'en _serio_'], 56.28, None)], extra=opus_extra)


def fable_extra(s, A, fw, uw, tira):
    fila = lambda n, c, b, x: (f'<div style="display:flex;align-items:center;gap:18px;margin:10px 0"><div style="width:150px;font-weight:700;font-size:64px;color:{c}">{n}</div>{b}'
                               f'<div style="font-weight:700;font-size:72px;white-space:nowrap">{x}</div></div>')
    PRECIO = (fila('Opus', MO, barra_h([(0, 0), (69.0, 216, .45)], MO), '×1') + fila('Fable', RJ, barra_h([(0, 0), (69.54, 540, .8)], RJ), N([(0, 1), (69.54, 2.5, .8)], f='1', pre='×'))
              + ap(vt('precio por token', 40, '#555'), A, 70.25))
    CARR = ''.join(f'<div style="display:flex;align-items:center;gap:16px;margin:4px 0"><div style="width:190px;font-weight:700;font-size:56px;line-height:1;color:{c}">{n}</div>'
                   f'<div style="flex:1">{progreso([(0, 0), (66.25, 100, d)], color=c)}</div></div>' for (n, c, *_r), d in zip(MODELOS, (.45, .7, 1.1, 2.4)))
    cw = s.win(X, 998, W, 350, 'Rapidez — la misma tarea', CARR, icono='reloj', cu='gris').abre(65.05, desde=(540, 1150))
    Z(66.25, 'sube', 1.6); cw.cierra(68.12, clic=True)
    pw = s.win(X, 998, 620, 350, 'Precio — Fable vs Opus', PRECIO, icono='lupa', cu='gris').abre(68.22, desde=(540, 1150))
    pw.redim(69.75, 1000, 350, .55)
    Z(69.0, 'sube', .45); Z(69.54, 'sube', .8)
    tira.cierra(72.15, son=None); pw.mini(72.3, a='modelos')
    c_o, f_o, v_o = SOL['Opus']; c_f, f_f, v_f = SOL['Fable']
    SOLO = (f'<div style="display:flex;align-items:center;justify-content:space-between;height:100%">'
            f'<div style="text-align:center">{solido(f_o, c_o, 190, 64, v_o)}<div style="font-weight:700;font-size:64px;color:{c_o}">Opus</div></div>'
            f'<div style="flex:1;padding:0 26px">{progreso([(0, 0), (73.0, 58, 1.1)], color=MO)}'
            + jv(vt('✗ ya no pudo', 62, RJ, 'margin-top:8px;text-align:center'), 74.48) + '</div>'
            + jv(f'<div style="text-align:center">{solido(f_f, c_f, 190, 64, v_f)}<div style="font-weight:700;font-size:64px;color:{c_f}">Fable ✓</div></div>', 74.95) + '</div>')
    s.win(X, 998, W, 420, 'Úsalo solo cuando…', SOLO, icono='alerta', cu='gris').abre(72.6, desde=(540, 1200))
    Z(74.48, 'error'); Z(74.95, 'palomita')


ficha('s9-fable', 60.9, 75.6, 4, 61.3, [('capacidad', 4, 63.60), ('rapidez', 1, 66.25), ('precio', 4, 67.44)], [], None,
      [(['*Fable*'], 61.11, 63.05), (['El más _capaz_'], 63.12, 64.88), (['Lento y', '*caro*'], 64.94, 71.95), (['Solo si Opus', '_no pudo_'], 72.03, None)], extra=fable_extra)

# ───────────────────────── 1:16 · en mi homelab y mi día a día: Opus para lo pesado, Sonnet para lo repetitivo
s = Sec(M, 's10-homelab', 75.6, 82.85); A = s.A
M.tapiz(75.65, TEAL)
tit(s, [(['Yo, en mi', '*homelab*'], 75.83, None)], 75.7, 'armando.txt')
LAB = (f'<div style="display:flex;align-items:center;gap:20px"><div style="display:flex;gap:4px">{sprite("servidor", 110) * 2}</div><div>'
       + ap(vt(f'<b style="color:{MO}">Opus</b> → lo pesado', 50), A, 77.92) + ap(vt(f'<b style="color:{AZ}">Sonnet</b> → lo repetitivo', 50, extra='margin-top:6px'), A, 81.90) + '</div></div>')
s.win(X, 440, W, 290, 'homelab — lo que yo uso', LAB, icono='servidor', cu='gris').abre(76.4, desde=(540, 600))
PES = (f'<div style="display:flex;align-items:center;gap:26px">{solido("octa", MO, 190, 64, 1.1)}<div style="flex:1"><div style="display:flex;justify-content:space-between;align-items:baseline">{vt("una tarea pesada", 50)}'
       f'<div style="font-weight:700;font-size:72px;line-height:1">{N([(0, 0), (78.8, 100, 3.9)], f="p")}</div></div>{progreso([(0, 0), (78.8, 100, 3.9)], color=MO)}</div></div>')
s.win(X, 748, W, 310, 'Opus — lo pesado', PES, icono='chip', cu='gris').abre(78.33, desde=(540, 880))
REP = (f'<div style="display:flex;align-items:center;gap:26px">{solido("cubo", AZ, 190, 64, 1.7)}<div style="flex:1;display:grid;grid-template-columns:repeat(6,1fr);gap:22px 10px">'
       + ''.join(f'<div class="chk"><i>{jv("<b>✓</b>", 80.44 + i * .17, tag="span")}</i></div>' for i, _ in enumerate(range(12))) + '</div></div>')
for i in range(12):
    Z(80.44 + i * .17, 'tic_suave')
s.win(X, 1076, W, 330, 'Sonnet — lo repetitivo', REP, icono='chip', cu='gris').abre(79.72, desde=(540, 1250))
M.ir(78.3, 880, 600, 'f', 0, .5)
cierra(s)

# ───────────────────────── 1:23 · tres cosas para que no se te acaben los tokens
s = Sec(M, 's11-tres', 82.85, 96.2); A = s.A
tit(s, [(['Que no se', 'acaben tus *tokens*'], 83.11, 85.83), (['*1.* El modelo', 'más _chico_'], 85.88, 89.2), (['*2.* Chat nuevo', 'por _tema_'], 89.26, 92.1),
        (['*3.* No pegues', 'archivos _completos_'], 92.16, None)], 82.98, 'tres-cosas.txt')
PASOS = [('el modelo más chico que te sirva', 86.30, 88.5), ('un chat nuevo por tema', 89.68, 91.6), ('no pegues archivos completos', 92.76, 95.6)]
CHECK = ''.join(ap(f'<div class="chk"><i>{jv("<b>✓</b>", t1, tag="span")}</i>{vt(n, 46)}</div>', A, t0) for n, t0, t1 in PASOS)
for _, _, t1 in PASOS:
    Z(t1, 'palomita')
s.win(X, 1216, W, 320, 'README.md — checklist', CHECK, icono='archivo', app='readme').abre(84.62, desde=(540, 1350))
TOK = (f'<div style="display:flex;justify-content:space-between;align-items:baseline">{vt("tus tokens", 50)}<div style="font-weight:700;font-size:96px;line-height:1;color:{RJ}">{N([(0, 100), (83.42, 6, 1.5)], f="p")}</div></div>'
       + progreso([(0, 100), (83.42, 6, 1.5)], color=RJ) + jv(f'<div style="display:flex;justify-content:center;gap:40px;margin-top:22px">' + ''.join(f'<span class="sello" style="transform:none;font-size:110px;border-color:{AZ};color:{AZ}"{on((84.84 + i * .12, None, "vis"))}>{i + 1}</span>' for i in range(3)).replace('class="sello"', 'class="sello jv"') + '</div>', 84.84))
w0 = s.win(X, 440, W, 480, 'Tokens', TOK, icono='reloj', cu='gris').abre(83.3, desde=(540, 650))
Z(83.42, 'cae'); Z(84.84, 'blip'); Z(84.96, 'blip'); Z(85.08, 'blip')
w0.cierra(85.85, clic=True)
# 1 · el modelo más chico que te sirva
ORD = ['Fable', 'Opus', 'Sonnet', 'Haiku']
LISTA = ''.join(f'<div class="fila" style="color:{SOL[n][0]}"{on((86.0, 87.40, "hl")) if n == "Fable" else on((87.40, None, "hl")) if n == "Haiku" else ""}><span class="rad"></span>{n}'
                f'<span class="vt" style="margin-left:auto;font-size:50px">{"$" * (4 - i)}</span></div>' for i, n in enumerate(ORD))
SEL = (f'<div style="display:flex;gap:26px;align-items:flex-start"><div style="flex:1">{LISTA}</div><div style="position:relative;width:250px;height:250px">'
       + jv(solido('icosa', RJ, 250, 84, .55), 86.0, 87.40, extra='position:absolute;inset:0') + jv(solido('tetra', VD, 250, 84, 2.6), 87.40, extra='position:absolute;inset:0') + '</div></div>'
       + jv(vt('Haiku ✓ alcanza', 76, VD, 'margin-top:14px;text-align:center'), 87.98))
w1 = s.win(X, 440, W, 560, 'Elegir modelo', SEL, icono='chip', cu='gris', app='modelos').abre(86.0, clic=True)
M.ir(86.75, 110, 550, 'm', 0, .35); M.ir(87.40, 110, 550 + 3 * 79, 'm', 1, .5); Z(87.40, 'clic')
w1.cierra(89.15, clic=True)
# 2 · un chat nuevo por tema
VIEJO = ('<div style="background:#0a0a0a;padding:14px 20px;height:330px;overflow:hidden">' + ''.join(vt(l, 40, c) for l, c in (
    ('&gt; arregla el checkout', TX), ('› listo ✓', TV), ('&gt; ahora los correos', TX), ('› listo ✓', TV), ('&gt; y el panel de ventas', TX), ('› listo ✓', TV), ('&gt; …', TX))) + '</div>'
    f'<div style="display:flex;justify-content:space-between;align-items:center;margin-top:14px">{vt("contexto: todo lo anterior", 40, "#555")}<span class="btn def"{on((90.04, 90.2, "prx"))}>+ Chat nuevo</span></div>')
w2 = s.win(X, 440, W, 560, 'Chat — tema: checkout', VIEJO, icono='compu', cu='gris', app='chats').abre(89.4, desde='chats')
M.ir(90.04, 800, 940, 'm', 1, .4); Z(90.04, 'clic')
w2.mini(90.25, clic=False)
NUEVO = ('<div style="background:#0a0a0a;padding:14px 20px;height:330px">' + vt(teclea('&gt; ahora los pagos', A, 90.7, .45), 56, TX) + ap(vt('mesa vacía ✓', 56, TV, 'margin-top:14px'), A, 91.2) + '</div>'
         + f'<div style="margin-top:14px">{vt("contexto: solo este tema", 40, "#555")}</div>')
w3 = s.win(X, 440, W, 560, 'Chat nuevo — tema: pagos', NUEVO, icono='compu', cu='gris', app='chats').abre(90.5, desde='chats')
w3.cierra(92.1, clic=True)
# 3 · no pegues archivos completos
COD = ['import { db } from "./db"', 'import { mail } from "./mail"', 'const IVA = 0.16', '', 'function total(items) {', '  return items.reduce(suma)', '}', '',
       'function enviar(pedido) {', '  mail.send(pedido)', '}', '// … 4,000 líneas']
LIN = ''.join(f'<div{on((94.85, None, "sl2")) if 4 <= i <= 6 else ""}>{str(i + 1).rjust(2)}  {l}</div>' for i, l in enumerate(COD))
ED = (f'<div class="cod"{on((93.06, 94.3, "todo"))}>{LIN}</div>'
      + jv(f'<span class="sello" style="font-size:70px">TODO NO</span>', 93.98, 94.8, extra='position:absolute;right:30px;top:120px')
      + jv(f'<div class="ps" style="font-size:40px;font-weight:700;background:#ffffe1;padding:8px 16px;box-shadow:4px 4px 0 #0a0a0a;color:{VD}">solo la función que falla ✓</div>', 95.02, extra='position:absolute;left:150px;top:618px'))
w4 = s.win(X, 440, W, 760, 'app.js — 4,000 líneas', ED, icono='archivo').abre(92.3, desde=(540, 800))
px, py = M.centro('pap')
s.mas(f'<div class="jv" style="position:absolute;z-index:70;width:150px;text-align:center"{on((93.4, 94.25, "vis"))}{tw(("left", [(0, 465), (93.5, px - 75, .7)]), ("top", [(0, 700), (93.5, py - 60, .7)]))}>'
      f'{sprite("archivo", 110, "margin:0 auto")}<span class="vt" style="font-size:40px;background:#0a1f8f;color:#fff;padding:0 8px">app.js</span></div>')
M.ir(93.06, 300, 760, 'f', 1, .4); M.ir(93.5, 540, 760, 'a', 0, .3); M.ir(94.2, px, py, 'f', 0, .7); M.ir(94.85, 300, 760, 'f', 1, .45)
M.alt['pap'].append((94.2, 105.6)); M.sel['pap'].append((93.95, 94.4)); Z(93.06, 'clic'); Z(94.2, 'cae'); Z(94.85, 'marca')
cierra(s)

# ───────────────────────── 1:36 · una tarea grande que lee y cambia muchos archivos gasta más que un mensaje simple
s = Sec(M, 's12-gasto', 96.2, 102.25); A = s.A
tit(s, [(['Una tarea', '*grande*…'], 96.45, 99.38), (['…gasta _más_'], 99.41, None)], 96.35, 'gasto.txt')
TG = ''.join(ap(vt(f'› lee {f}', 44, TA), A, 97.75 + i * .2) for i, f in enumerate(['api/', 'web/', 'tests/'])) + ap(vt('› cambia 23 archivos', 44, TR), A, 98.43)
s.win(X, 440, W, 400, 'Claude Code — tarea grande', TG, icono='compu', cu='negro', app='term').abre(97.0, clic=True)
cx, cy = M.centro('chats')
for i in range(9):
    tt = 97.75 + i * .14
    s.mas(f'<div class="jv" style="position:absolute;z-index:70"{on((tt, tt + .42, "vis"))}{tw(("left", [(0, cx - 40), (tt, 140 + (i * 197) % 720, .42)], "px", 14), ("top", [(0, cy - 40), (tt, 640 + (i * 53) % 120, .42)], "px", 14))}>{sprite("archivo", 84)}</div>')
    Z(tt, 'carta', g=.5)
M.sel['chats'].append((97.6, 99.1))
GASTO = ('<div style="display:flex;align-items:flex-end;justify-content:space-around;height:100%;padding:0 30px">'
         f'<div style="text-align:center"><div style="width:300px;margin:0 auto;background:{VD};box-shadow:6px 0 0 #0a0a0a"{tw(("height", [(0, 0), (100.63, 30, .2)], "px", 10))}></div>{vt("mensaje simple", 46, VD)}</div>'
         f'<div style="text-align:center"><div style="width:300px;margin:0 auto;background:{RJ};box-shadow:6px 0 0 #0a0a0a"{tw(("height", [(0, 0), (99.41, 760, 1.0)], "px", 20))}></div>{vt("tarea grande", 46, RJ)}</div></div>'
         + ap(vt('(ilustrativo)', 34, '#777', 'position:absolute;left:24px;top:14px'), A, 99.9))
gw = s.win(X, 858, W, 420, 'Tokens gastados', GASTO, icono='lupa', cu='gris').abre(98.9, desde=(540, 1000))
gw.maxi(99.55, X, 440, W, 1070)
Z(99.41, 'sube', 1.0); Z(100.63, 'blip')
cierra(s)

# ───────────────────────── 1:42 · ¿a ti con qué modelo se te acaba más rápido?
s = Sec(M, 's13-turno', 102.25, 105.6); A = s.A
PREG = f'<div style="display:flex;gap:24px;align-items:flex-start">{sprite("info", 100)}{grande(["¿Con qué", "modelo se te", "*acaba* más rápido?"], A, 103.26, size=86)}</div>'
s.win(X, 96, W, 390, 'Pregunta', PREG, icono='info', cu='gris', app='readme').abre(102.41, desde='readme')
T_E = [(103.84, 0), (104.24, 1), (104.6, 2), (104.91, 3), (105.25, 2)]
ints = {i: [] for i in range(4)}
for j, (t_, i) in enumerate(T_E):
    ints[i].append((t_, T_E[j + 1][0] if j + 1 < len(T_E) else None, 'hl'))
    M.ir(t_, 130, 640 + i * 152, 'm', 0, .3)
ENC = ''.join(f'<div class="fila" style="color:{c};font-size:84px;padding:10px 16px"{on(*ints[i])}><span class="rad"></span>{n}<span style="margin-left:auto">{solido(f, c, 120, 40, v)}</span></div>' for i, (n, c, f, v, _) in enumerate(MODELOS))
s.win(X, 504, W, 700, 'Encuesta — elige uno', ENC, icono='chip', cu='gris', app='modelos').abre(102.9, desde='modelos')
s.mas(jv('<div class="ps" style="font-size:56px;font-weight:700;color:#fff;text-shadow:4px 4px 0 #000">cuéntame en los comentarios ↓</div>', 102.55, 105.6, extra='position:absolute;left:120px;top:1290px'))
cierra(s, clic=False)

# ───────────────────────── cierre
s = Sec(M, 's14-cierre', 105.6, FIN); A = s.A
M.tapiz(105.65, '#101a3a')
s.win(X, 96, W, 420, 'README.md', grande(['Nos vemos en', 'un próximo', '*README*'], A, 105.8, size=90), icono='archivo', app='readme').abre(105.7, desde='readme')
RECAP = '<div style="display:flex;justify-content:space-between">' + ''.join(jv(f'<div class="cel" style="font-size:60px">{solido(f, c, 200, 68, v)}<span style="color:{c};margin-top:8px">{n}</span></div>', 106.0 + i * .12) for i, (n, c, f, v, _) in enumerate(MODELOS)) + '</div>'
s.win(X, 900, W, 400, 'modelos/ — 4 elementos', RECAP, icono='carpeta', cu='gris', app='modelos').abre(105.9, desde='modelos')
for i in range(4):
    Z(106.0 + i * .12, 'pop')
s.mas(dialogo(110, 540, 860, 'info', '¿Guardar los cambios en <b>README.md</b>?', A, 106.6, botones=('Guardar', 'No'), pulsa=107.3, sale=107.45, titulo='⌘S', desde=(540, 640))
      + E.ventana(110, 540, 860, 'Guardando…', '<div class="vt" style="font-size:44px;margin-bottom:10px">README.md</div>' + progreso([(0, 0), (107.45, 100, .3)]), A, 107.45, sale=107.85, cu='gris', z=41)
      + E.dialogo(110, 540, 860, 'info', '<b>✓ guardado</b>', A, 107.85, titulo='LogOS', z=42))
M.ir(105.75, 300, 1420, 'f', 0, .3); M.ir(107.3, 430, 800, 'm', 1, .5); M.ir(108.2, 820, 1400, 'f', 0, .5)
Z(107.9, 'palomita')
for w in s.wins:
    w.fijo = True
cierra(s)

# ───────────────────────── mesa (tapiz, marca de agua e íconos) y encima (barra de menú, avisos, cursor)
AGUA = ('<div style="position:absolute;left:0;right:0;top:760px;text-align:center;font-weight:700;font-size:150px;color:rgba(255,255,255,.07);letter-spacing:.05em">LogOS</div>'
        '<div class="vt" style="position:absolute;left:0;right:0;top:930px;text-align:center;font-size:46px;color:rgba(255,255,255,.12)">README.md · #06 · Modelos y límites</div>')
MESA = M.mesa_html(AGUA)
SECC = [(0.0, '# Modelos y límites'), (17.05, '## Tus límites'), (40.2, '## Haiku'), (48.5, '## Sonnet'), (54.5, '## Opus'), (60.9, '## Fable'), (82.85, '## Ahorra tokens'),
        (102.25, '## Tu turno'), (105.6, '✓ guardado')]
SECS = ''.join(jv(n, t, SECC[i + 1][0] if i + 1 < len(SECC) else None, extra='position:absolute;right:0;top:0;height:64px;display:flex;align-items:center;white-space:nowrap', tag='span') for i, (t, n) in enumerate(SECC))
ENCIMA = (f'<div class="barra"><span class="lg">{sprite("compu", 40)}LogOS</span><span style="font-weight:500">README.md · #06</span>'
          f'<span class="vt" style="margin-left:auto;font-size:40px;position:relative;width:400px;height:64px;color:#0a1f8f">{SECS}</span>'
          f'<span class="hr" style="margin-left:0;width:112px;text-align:right">{M.reloj_html()}</span></div>' + M.avisos_html() + M.cursor_html())

if __name__ == '__main__':
    todas = ([('mesa', 0.0, FIN, V.page('', MESA, FIN, S0=0.0, transparente=True).replace('background:transparent', 'background:#0e7c7b', 1))]
             + [(pid, a, b_, V.page(css, body, round(b_ - a, 2), S0=a, transparente=True)) for pid, a, b_, body, css in PIEZAS]
             + [('encima', 0.0, FIN, V.page('', ENCIMA, FIN, S0=0.0, transparente=True))])
    lista, ovs = [], []
    for pid, a, b_, html in todas:
        path = f'{WORK}/{pid}.html'
        open(path, 'w').write(html)
        lista.append([path, round(min(b_, FIN) - a, 2), f'{OUT}/{PRE}{pid}.webm', 1])
        ovs.append({'file': f'{REL}/{PRE}{pid}.webm', 'html': f'{REL}/_html/{pid}.html', 'start': a, 'end': round(min(b_, FIN), 2), 'trimIn': 0, 'scale': 1, 'position': 'center'})
    json.dump(lista, open(f'{OUT}/lista.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(sorted(M.sfx, key=lambda s: s['t']), open(f'{OUT}/efectos.json', 'w'), indent=0)
    if os.environ.get('PREV'):
        os.makedirs(f'{OUT}/_prev', exist_ok=True)
        for pid, a, b_, body, css in PIEZAS:
            cuerpo = f'<div style="position:absolute;inset:0">{MESA}</div><div style="position:absolute;inset:0;z-index:15">{body}</div><div style="position:absolute;inset:0;z-index:98">{ENCIMA}</div>'
            open(f'{OUT}/_prev/{pid}.html', 'w').write(V.page(css, cuerpo, round(b_ - a, 2), S0=a, transparente=True))
    print(f'{len(todas)} piezas · {len(M.sfx)} efectos')
