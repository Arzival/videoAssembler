"""El Readme #08 · Tareas programadas con systemd (timers) — «Escritorio · Zoom» (escritorio_zoom.py).
Mismo guion y mismos tiempos que readme-08-escritorio-v2.py (voz: readme/08/voz/voz-editada.wav, 107.83 s + cola), pero cada
sección es UNA página opaca con cámara: encuadres dentro de la sección y, al final, una zambullida a un detalle del escritorio
que resulta ser el escritorio siguiente (el hueco del 0, una casilla, el reloj de arena, la carpeta systemd/, la pantalla del
ícono Terminal, el reloj de la barra, la lupa, el LED rojo, un bloque de la barra de progreso, la O de un sello, el cursor del
editor, el monitor de otro servidor y la hoja del ícono README.md). En «¿varios servidores?» la cámara sale del escritorio:
era el monitor de srv-1.
Uso: python3 ejemplos/readme-08-escritorio-zoom.py   (escribe rme8ez-*.html, lista.json, overlays.json y efectos.json en
     readme/08/escritorio-zoom; FOTOS=0 reutiliza las fotos de empalme que ya existan)
Los cortes van en décimas (5.15 → 5.2…); lo que se ve dentro de cada sección conserva sus segundos del v2.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import escritorio as E
import escritorio_zoom as Z
from escritorio import grande, progreso, N, ap
from escritorio_vivo import sprite, on, tw, jv, solido, reloj
from escritorio_zoom import rotulo, adhesiva

OUT = os.path.expanduser('~/Documents/Videos/readme/08/escritorio-zoom')
REL = 'readme/08/escritorio-zoom'
FIN = 108.6
X, W = 40, 1000
VD, RJ, AZ, MO, AM = '#14a046', '#d8262a', '#0a1f8f', '#7a2fbf', '#c48a00'
TX, TV, TR, TA, TY = '#e8e8e8', '#33ff66', '#ff5555', '#7fb0ff', '#ffd400'   # sobre terminal negra
TEAL, NOCHE, APAGADO = '#0e7c7b', '#101a3a', '#050505'
IY = 1540                                                                       # fila de íconos
M = Z.Mundo({'readme': (35, IY, 'archivo', 'README.md'), 'term': (240, IY, 'compu', 'Terminal'), 'systemd': (445, IY, 'carpeta', 'systemd/'),
             'server': (650, IY, 'servidor', 'homelab'), 'pap': (855, IY, 'papelera', 'Papelera', 'papelera2')}, cursor0=(540, 1700))
M.clk = [(0, 20 * 60 + 25)]
SFX = M.Z
MIGAS = [(0.0, '# Tareas programadas'), (11.0, '## 1. Zona horaria'), (19.6, '## Qué es'), (26.9, '## cron'), (35.0, '## systemd'),
         (56.8, '## Persistent'), (63.9, '## Reintentos'), (71.0, '## 2. Sin encimarse'), (80.2, '## 3. Entorno'), (92.6, '## Ojo'),
         (101.9, '## Tu turno'), (105.8, '## Cierre'), (107.85, '✓ guardado')]

CSS = """
.sello{display:inline-block;padding:6px 18px;border:6px solid #d8262a;color:#d8262a;font-family:'Jersey 15';font-weight:700;font-size:120px;line-height:1;background:rgba(255,255,255,.94);white-space:nowrap;box-shadow:8px 8px 0 rgba(0,0,0,.55)}
.chk{display:flex;align-items:center;gap:22px;margin:8px 0;padding:6px 12px}
.chk>i{display:block;width:64px;height:64px;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #dfdfdf,inset 6px 6px 0 #0a0a0a;flex:none;position:relative}
.chk>i b{position:absolute;left:8px;top:-16px;font-size:78px;color:#14a046}
.chk.hl{background:#0a1f8f}.chk.hl .vt{color:#fff!important}
.cfg div{font-family:VT323;font-size:var(--cf,54px);line-height:1.12;white-space:pre;padding:0 10px}
.cfg div.hl{background:#0a1f8f;color:#fff!important}
.tach{text-decoration:line-through;text-decoration-color:#d8262a;text-decoration-thickness:8px}
.th div.hl{background:#33ff66;color:#0a0a0a!important}
.campo{flex:1;text-align:center;padding:10px 0 12px;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #dfdfdf}
.campo.hl{background:#0a1f8f}.campo.hl *{color:#fff!important}
.fld.hl{background:#33ff66;color:#0a0a0a!important}
.carril{position:relative;height:96px;margin:12px 0;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #dfdfdf}
.carril b{position:absolute;top:14px;height:68px;box-shadow:4px 4px 0 #0a0a0a;display:flex;align-items:center;padding-left:14px;font-family:VT323;font-size:50px;font-weight:400;color:#fff;white-space:nowrap;overflow:hidden}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:8px}
.dsem{font-family:VT323;font-size:46px;line-height:1;text-align:center;color:#0a1f8f}
.dia{position:relative;height:96px;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #dfdfdf;font-family:VT323;font-size:46px;line-height:1;padding:8px 12px;color:#555}
.dia b{position:absolute;right:10px;bottom:0;font-size:68px;line-height:1;color:#14a046;font-weight:400}
.osc{position:absolute;inset:0;background:#050505;display:flex;align-items:center;justify-content:center}
.aro{position:relative;width:200px;height:200px;margin:0 auto 14px;border:28px solid #14a046;border-radius:50%;box-shadow:6px 6px 0 #0a0a0a,inset 6px 6px 0 #0a0a0a}
.aro:after{content:'';position:absolute;right:-46px;top:38px;border:30px solid transparent;border-top:42px solid #14a046;border-bottom:0}
.mon{position:absolute;width:1080px;height:1920px;outline:60px solid #c3c3c3;box-shadow:0 0 0 72px #0a0a0a,110px 110px 0 72px rgba(0,0,0,.55);overflow:hidden}
.mon .mb{position:absolute;left:0;right:0;top:0;height:64px;background:#c3c3c3;box-shadow:inset 0 -3px 0 #0a0a0a}
.mon .mv{position:absolute;background:#c3c3c3;box-shadow:inset -6px -6px 0 #0a0a0a,inset 6px 6px 0 #fff,16px 16px 0 rgba(0,0,0,.6)}
.mon .mv:before{content:'';position:absolute;left:10px;right:10px;top:10px;height:60px;background:#0a1f8f}
.et{position:absolute;width:1080px;text-align:center;font-size:170px;line-height:1;color:#fff;text-shadow:14px 14px 0 #0a0a0a;white-space:nowrap}
.rot.xl .big{text-shadow:28px 28px 0 #0a0a0a}
"""

V = Z.Video(OUT, REL, 'rme8ez-', FIN, M, tab='README.md · #08', migas=MIGAS, agua=('LogOS', 'README.md · #08 · Tareas programadas'), css=CSS)


def teclea(txt, A, t, dt=None):
    n = max(3, len(E._txt(txt)))
    dt = dt or min(1.2, .03 * n + .15)
    SFX(t, 'teclas', dt)
    return E.teclea(txt, A, t, dt)


def vt(txt, size=44, color='#0a0a0a', extra=''):
    return f'<div class="vt" style="font-size:{round(size * 1.3)}px;line-height:1.08;color:{color};{extra}">{txt}</div>'


def dialogo(x, y, w, ic, texto, A, t, sale=None, son=True, **kw):
    if son:
        SFX(t, 'error' if ic == 'error' else 'aviso')
    if kw.get('pulsa'):
        SFX(kw['pulsa'], 'clic')
    return E.dialogo(x, y, w, ic, texto, A, t, sale=sale, **kw).replace('font-size:36px', 'font-size:44px')


def bloc(s, items, t, nombre, y=96, size=120, h=370, x=X, w=W):
    """Bloc de notas con el titular de la sección (texto que se teclea y se reemplaza)."""
    A = s.A
    cu = '<div style="position:relative;height:100%">' + ''.join(ap(grande(ln, A, a, size=size), A, a, sale=b, extra='position:absolute;left:0;top:0;right:0') for ln, a, b in items) + '</div>'
    for ln, a, _ in items:
        SFX(a, 'teclas', .5)
    return s.win(x, y, w, h, f'Bloc de notas — {nombre}', cu, icono='archivo', app='readme').abre(t, son='clic')


def sello(txt, A, t, sale, x, y, size=100, color=RJ, rot=-8):
    SFX(t, 'golpe')
    return ap(f'<span class="sello" style="font-size:{size}px;border-color:{color};color:{color};transform:rotate({rot}deg)">{txt}</span>', A, t, sale=sale,
              extra=f'position:absolute;left:{x}px;top:{y}px;z-index:80')


def cod(lineas, px=None):
    """Archivo de configuración: [(texto, color, intervalos on 'hl')]."""
    st = f' style="--cf:{px}px"' if px else ''
    return f'<div class="cfg"{st}>' + ''.join(f'<div style="color:{c}"{on(*hl) if hl else ""}>{t}</div>' for t, c, hl in lineas) + '</div>'


def apunta(t, x, y, clic=0, dur=.4, forma='f'):
    """El cursor llega con la punta en (x, y): se usa justo abajo a la derecha del portal, para señalarlo sin taparlo."""
    M.ir(t, x, y, forma, clic, dur)
    for i in range(clic):
        SFX(t + i * .2, 'clic')


# ───────────────────────── 0:00 · Mi servidor ejecuta dos tareas solo cada noche y yo ni lo toco  →  portal: el hueco del 0
s = V.sec('s0-noche', 0.0, 5.2, NOCHE, 'estrellas'); A = s.A
s.mas(rotulo(s, 44, 92, [(['*2* tareas', 'cada _noche_'], .15, 3.45), (['Y yo ni', 'lo *toco*'], 3.5, None)], size=176))
FILA = lambda h, n, c: (f'<div style="display:flex;align-items:center;gap:22px;margin:8px 0">{vt(h, 50, TY)}{vt("▶ " + n, 50, TX, "flex:1")}'
                        f'{vt("✓", 60, c)}</div>')
TER = (vt(teclea('$ systemctl list-timers', A, .35, .45), 48, TX)
       + ap(FILA('20:30', 'ideas.timer', TV), A, 1.53) + ap(FILA('22:00', 'noche.timer', TV), A, 2.86)
       + ap(vt('› sin intervención humana', 46, TA, 'margin-top:14px'), A, 3.98))
s.win(X, 452, 920, 470, 'homelab — Terminal', TER, icono='compu', cu='negro', app='term').abre(.25)
M.hora(.9, 5, .6); M.hora(2.0, 90, .85)
SFX(1.53, 'palomita'); SFX(2.86, 'palomita')
CERO = (f'<div style="position:relative;display:inline-block;font-size:230px;line-height:.86;color:{RJ}">0'
        + s.portal(18, 'position:absolute;left:50%;top:50%;margin:-14px 0 0 -9px') + '</div>')
SOL = (f'<div style="display:flex;justify-content:space-around;align-items:center;height:100%">'
       + jv(f'<div style="text-align:center">{solido("cubo", AZ, 220, 72, 1.7)}{vt("ideas", 46)}</div>', 1.53)
       + jv(f'<div style="text-align:center">{solido("octa", MO, 220, 72, 1.1)}{vt("noche", 46)}</div>', 2.86)
       + f'<div style="text-align:center">{CERO}{vt("veces que", 40)}{vt("lo toqué", 40)}</div></div>')
s.win(120, 946, 920, 400, 'Corriendo solas', SOL, icono='servidor', cu='gris', app='server').abre(1.3, desde='server')
s.mas(sello('AUTOMÁTICO', A, 4.25, None, 70, 1385, size=96, color=VD))
M.ir(1.0, 990, 1500, 'f', 0, .5); apunta(4.3, 892, 1144, 0, .5)
s.cam(1.3, 540, 0, 1.045, .7).cam(2.86, 540, 0, 1.07, .6).cam(3.5, 540, 0, 1.03, .5)
s.zambulle()

# ───────────────────────── 0:05 · tres cosas que cuidar · la primera: la zona horaria de tu servidor  →  portal: la casilla 1
s = V.sec('s1-tres', 5.2, 11.0, TEAL, 'tramado'); A = s.A
s.mas(rotulo(s, 44, 92, [(['*3* cosas', 'que _cuidar_'], 5.3, 7.8), (['*1.* La zona', '_horaria_'], 7.85, None)], size=176))
ITEMS = [('zona horaria', 6.70, 7.95), ('que no se encimen', 6.85, None), ('variables de entorno', 7.0, None)]
PT1 = jv(s.portal(27, 'position:absolute;left:19px;top:8px'), 7.95, tag='span')
LST = ''.join(ap(f'<div class="chk"{on((hl, None, "hl")) if hl else ""}><i>{PT1 if i == 0 else ""}</i>{vt(f"{i + 1}. {n}", 54)}</div>', A, t0) for i, (n, t0, hl) in enumerate(ITEMS))
for _, t0, _h in ITEMS:
    SFX(t0, 'pop')
s.win(80, 452, 920, 420, 'README.md — checklist', LST, icono='archivo', app='readme').abre(6.2, clic=True)
ZH = (f'<div style="display:flex;gap:34px;align-items:center;height:100%">{sprite("mundo", 250)}{reloj([(0, 22.0), (9.26, 28.0, 1.0)], 260)}'
      f'<div>{vt("¿qué hora", 52)}{vt("cree tu", 52)}{vt("servidor", 52)}{vt("que es?", 52, RJ)}</div></div>')
s.win(X, 905, W, 470, 'Zona horaria', ZH, icono='reloj', cu='gris').abre(8.6, desde=(540, 1100))
SFX(9.26, 'sube', 1.0)
apunta(7.95, 172, 596, 1, .45, 'm'); apunta(10.2, 173, 627, 1, .4)
s.cam(6.25, 540, 0, 1.045, .6).cam(7.95, 540, 0, 1.07, .4).cam(8.6, 540, 0, 1.045, .6)
s.zambulle()

# ───────────────────────── 0:11 · con timedatectl · si está en otra zona, tu tarea corre a otra hora y ni te enteras  →  portal: el reloj de arena
s = V.sec('s2-zona', 11.0, 19.6, '#3b2a78', 'diagonal'); A = s.A
TD = ('<div class="th">' + vt(teclea('$ timedatectl', A, 11.7, .5), 54, TX)
      + ap(vt('Local time: 04:00 UTC', 46, TX, 'margin-top:12px'), A, 12.8)
      + ap(f'<div{on((14.62, None, "hl"))} style="color:{TR}">{vt("Time zone: UTC (+0000)", 46, "inherit")}</div>', A, 12.95)
      + ap(vt('NTP service: active', 46, TX), A, 13.1) + '</div>')
s.win(X, 92, W, 420, 'Terminal', TD, icono='compu', cu='negro', app='term').abre(11.4, clic=True)
SFX(12.8, 'blip')
bloc(s, [(['Revisa con', '_timedatectl_'], 11.1, 13.85), (['Otra zona =', 'otra *hora*'], 13.9, 17.4), (['…y ni te', 'vas a *enterar*'], 17.45, None)], 11.05, 'zona.txt', y=540, size=124, h=370)
DOS = (f'<div style="display:flex;justify-content:space-around;align-items:flex-start">'
       f'<div style="text-align:center">{reloj([(0, 22.0)], 250)}{vt("tú: 22:00", 52, VD)}</div>'
       f'<div style="text-align:center">{reloj([(0, 22.0), (14.99, 28.0, .9)], 250)}{vt("servidor: 04:00", 52, RJ)}</div></div>'
       + ap(vt('▶ tu tarea corrió a las 04:00', 50, RJ, 'text-align:center;margin-top:10px'), A, 16.46))
s.win(X, 940, W, 530, 'Dos relojes', DOS, icono='reloj', cu='gris').abre(14.2, desde=(540, 1150))
SFX(14.99, 'sube', .9); SFX(16.46, 'error')
s.mas(dialogo(110, 150, 860, 'info', 'Notificaciones nuevas: <b>ninguna</b>.', A, 17.94, titulo='LogOS', z=45))
M.ir(14.5, 930, 900, 'f', 0, .5)
M.ir(18.55, 820, 790, 'e', 0, .45)
M.ir(19.6, 820, 790, 'f', 0, 0)
s.en_cursor = jv(s.portal(18, 'position:absolute;left:-9px;top:-20px'), 18.55, tag='span')
s.cam(11.45, 540, 880, 1.045, .6).cam(13.9, 540, 960, 1.0, .5).cam(14.25, 540, 1040, 1.045, .6).cam(17.45, 540, 960, 1.0, .5)
s.zambulle()

# ───────────────────────── 0:20 · una tarea programada: un comando que el sistema corre solo, a cierta hora o cada cierto tiempo  →  portal: el centro del aro
s = V.sec('s3-tarea', 19.6, 26.9, '#1d5a3a', 'rejilla'); A = s.A
s.mas(rotulo(s, 44, 92, [(['Tarea', '*programada*'], 19.85, 23.9), (['A una _hora_ o', '*cada* tanto'], 23.95, None)], size=164))
CMD = (f'<div style="display:flex;gap:30px;align-items:center;height:100%">{solido("cubo", AZ, 260, 80, 1.7)}<div style="flex:1">'
       + vt('un comando:', 46, '#555') + f'<div style="background:#0a0a0a;padding:10px 18px;margin:6px 0 14px">{vt(teclea("$ respaldo.sh", A, 21.5, .5), 60, TX)}</div>'
       + ap(vt('lo corre el <b>sistema</b>', 56, AZ), A, 22.42) + ap(vt('por sí solo ✓', 56, VD), A, 23.39) + '</div></div>')
s.win(X, 430, W, 470, 'Tarea programada', CMD, icono='chip', cu='gris').abre(20.5, desde=(540, 650))
SFX(22.42, 'pop'); SFX(23.39, 'palomita')
ARO = f'<div class="aro">{s.portal(36, "position:absolute;left:54px;top:40px")}</div>'
MODOS = (f'<div style="display:flex;justify-content:space-around;align-items:center;height:100%">'
         + jv(f'<div style="text-align:center">{reloj([(0, 21.5), (24.9, 22.0, .4)], 240)}{vt("a cierta hora", 50)}{vt("22:00", 60, AZ)}</div>', 24.76)
         + jv(f'<div style="text-align:center">{ARO}{vt("cada cierto tiempo", 50)}'
              f'{vt(N([(0, 0), (25.9, 1, .05), (26.25, 2, .05), (26.6, 3, .05)], pre="corrida "), 60, VD)}</div>', 25.73) + '</div>')
s.win(X, 930, W, 530, 'Cuándo corre', MODOS, icono='reloj', cu='gris').abre(24.5, desde=(540, 1150))
SFX(24.9, 'sube', .4)
for t_ in (25.9, 26.25, 26.6):
    SFX(t_, 'blip')
M.ir(21.3, 360, 760, 'f', 0, .5); M.ir(22.9, 990, 1500, 'f', 0, .5); apunta(26.1, 765, 1179, 1, .5)
s.cam(20.5, 540, 0, 1.045, .6).cam(22.42, 540, 0, 1.07, .4).cam(24.5, 540, 0, 1.045, .6)
s.zambulle()

# ───────────────────────── 0:27 · la forma clásica: cron · cinco campos  →  portal: dentro de la carpeta systemd/
s = V.sec('s4-cron', 26.9, 35.0, '#6b1d2a', 'tramado'); A = s.A
T_C = [31.24, 31.85, 32.50, 33.26, 33.75]
VALS = ['0', '22', '*', '*', '*']
LIN = (''.join(f'<span class="fld"{on((T_C[i], T_C[i + 1] if i < 4 else 34.9, "hl"))}>{v}</span> ' for i, v in enumerate(VALS))
       + '<span style="color:#e8e8e8">/home/armando/tarea.sh</span>')
CT = (vt(teclea('$ crontab -e', A, 27.85, .45), 54, TX)
      + ap(vt('# m  h  dom mon dow  comando', 44, '#999', 'margin-top:14px'), A, 28.6)
      + ap(f'<div class="vt" style="font-size:66px;line-height:1.1;color:{TY};white-space:nowrap">{LIN}</div>', A, 28.69))
s.win(X, 92, W, 380, 'Terminal — crontab', CT, icono='compu', cu='negro', app='term').abre(27.6, clic=True)
SFX(28.69, 'teclas', .4)
s.mas(rotulo(s, 44, 505, [(['La clásica:', '*cron*'], 27.3, 29.85), (['*5* campos'], 29.9, None)], size=176))
DIAS = ''.join(f'<div class="dsem">{d}</div>' for d in 'LMMJVSD') + ''.join(f'<div class="dia">{d}{jv("<b>✓</b>", 28.95 + i * .045, tag="span")}</div>' for i, d in enumerate(range(1, 29)))
cal = s.win(X, 860, W, 590, 'Calendario', f'<div class="cal">{DIAS}</div>', icono='reloj', cu='gris').abre(28.75, desde=(540, 1100))
cal.cierra(30.95, son=None); SFX(28.95, 'sube', 1.2)
LAB = ['minuto', 'hora', 'día', 'mes', 'día de la semana']
CAMPOS = ('<div style="display:flex;gap:12px">' + ''.join(
    jv(f'<div class="campo"{on((T_C[i], T_C[i + 1] if i < 4 else 34.9, "hl"))} style="height:370px;flex:none"><div style="font-size:150px;line-height:1.1;color:{AZ}">{v}</div>'
       f'{vt(LAB[i], 36, "#0a0a0a", "padding:0 4px")}</div>', T_C[i], extra='flex:1') for i, v in enumerate(VALS)) + '</div>')
s.win(X, 860, W, 500, 'Los 5 campos', CAMPOS, icono='lupa', cu='gris').abre(31.0, desde=(540, 1100))
for t_ in T_C:
    SFX(t_, 'pop')
s.mas(sello('5 CAMPOS', A, 30.17, 31.0, 300, 1010, size=110, color=AZ))
for i, t_ in enumerate(T_C):
    M.ir(t_, 135 + i * 196, 1290, 'm', 0, .3)
s.en_icono['systemd'] = jv(s.portal(18, 'position:absolute;left:55px;top:56px'), 34.2, tag='span')
apunta(34.2, 551, 1630, 2, .4); M.sel['systemd'].append((34.2, 35.2))
s.cam(27.65, 540, 880, 1.045, .6).cam(29.9, 540, 960, 1.0, .4).cam(31.0, 540, 1040, 1.045, .6).cam(33.85, 540, 960, 1.0, .4)
s.zambulle()

# ───────────────────────── 0:35 · yo uso los temporizadores de systemd · dos archivos: .timer = cuándo, .service = qué  →  portal: la pantalla del ícono Terminal
s = V.sec('s5-systemd', 35.0, 44.6, '#1f3f73', 'circuito'); A = s.A
s.mas(rotulo(s, 44, 92, [(['Yo uso', '*systemd*'], 35.25, 39.2), (['*2* archivos'], 39.25, None)], size=176))
ARCH = (f'<div style="display:flex;justify-content:space-around;align-items:center;height:100%">{solido("octa", MO, 230, 72, 1.1)}'
        + jv(f'{sprite("archivo", 176, "margin:0 auto")}{vt("ideas.timer", 46, "#0a0a0a", "text-align:center")}', 39.39, extra='text-align:center')
        + jv(f'{sprite("archivo", 176, "margin:0 auto")}{vt("ideas.service", 46, "#0a0a0a", "text-align:center")}', 39.64, extra='text-align:center') + '</div>')
s.win(X, 440, W, 400, 'systemd/ — temporizadores', ARCH, icono='carpeta', cu='gris', app='systemd').abre(37.0, clic=True)
SFX(39.39, 'pop'); SFX(39.64, 'pop')
TIM = cod([('[Timer]', '#555', None), ('OnCalendar=*-*-* 20:30', '#0a0a0a', [(41.0, None, 'hl')])], 62)
s.win(X, 866, 900, 290, 'ideas.timer — ¿CUÁNDO?', TIM, icono='reloj', app='systemd').abre(40.4, desde=(470, 620))
s.mas(sello('CUÁNDO', A, 41.71, None, 650, 1060, size=96, color=AZ))
SRV = cod([('[Service]', '#555', None), ('ExecStart=', '#0a0a0a', None), ('  /home/armando/ideas.sh', '#0a0a0a', [(42.9, None, 'hl')])], 62)
s.win(140, 1176, 900, 350, 'ideas.service — ¿QUÉ?', SRV, icono='chip', app='systemd').abre(42.29, desde=(810, 620))
s.mas(sello('QUÉ', A, 43.75, None, 800, 1290, size=96, color=VD))
apunta(40.3, 470, 620, 2, .4); apunta(42.2, 810, 620, 2, .5)
s.en_icono['term'] = jv(s.portal(18, 'position:absolute;left:55px;top:32px'), 43.85, tag='span')
apunta(43.85, 346, 1606, 2, .5); M.sel['term'].append((43.85, 44.8))
s.cam(37.0, 540, 0, 1.045, .6).cam(40.4, 540, 0, 1.07, .6).cam(42.3, 540, 0, 1.07, .5).cam(43.35, 540, 960, 1.0, .45)
s.zambulle()

# ───────────────────────── 0:45 · aquí están los míos: uno a las 10 de la noche, el otro me prepara ideas a las 8 y media  →  portal: el reloj de la barra
s = V.sec('s6-mios', 44.6, 53.3, '#0b5c6b', 'rejilla'); A = s.A
s.mas(rotulo(s, 44, 96, [(['Aquí están los *míos*'], 44.85, None)], size=112))
LT = ('<div class="th">' + vt(teclea('$ systemctl list-timers', A, 45.2, .5), 50, TX)
      + ap(vt('NEXT    UNIT', 44, '#999', 'margin-top:10px'), A, 45.8)
      + ap(f'<div{on((46.11, 48.66, "hl"))} style="color:{TX}">{vt("22:00   noche.timer", 56, "inherit")}</div>', A, 46.0)
      + ap(f'<div{on((48.66, None, "hl"))} style="color:{TX}">{vt("20:30   ideas.timer", 56, "inherit")}</div>', A, 46.15) + '</div>')
s.win(X, 240, W, 420, 'Terminal', LT, icono='compu', cu='negro', app='term').abre(45.0, clic=True)
SFX(46.0, 'blip'); SFX(46.15, 'blip')
C1 = (f'<div style="display:flex;align-items:center;gap:26px;height:100%">{reloj([(0, 20.0), (46.52, 22.0, .9)], 250)}<div>'
      f'<div class="lcd" style="font-size:130px">22:00</div>{vt("todos los días", 46, "#0a0a0a", "margin-top:8px")}{vt("10 de la noche", 46, "#555")}</div>'
      f'<div style="margin-left:auto">{solido("octa", MO, 220, 72, 1.1)}</div></div>')
s.win(X, 690, W, 420, 'noche.timer', C1, icono='reloj', cu='gris').abre(46.3, desde=(540, 900))
SFX(46.52, 'sube', .9)
IDEAS = ''.join(ap(vt(f'<span style="color:{VD}">✓</span> {t}', 44), A, 50.4 + i * .3) for i, t in enumerate(['idea: tareas programadas', 'idea: zona horaria', 'idea: rutas completas']))
C2 = (f'<div style="display:flex;align-items:center;gap:26px">{solido("cubo", AZ, 180, 64, 1.7)}<div><div style="display:flex;align-items:baseline;gap:22px"><div style="font-size:120px;line-height:.9;color:{AZ}">'
      f'8:30</div>{vt("ideas para videos", 44)}</div>{IDEAS}</div></div>')
s.mas(jv(adhesiva(70, 1160, 940, C2, rot=-1.5), 49.2, extra='position:absolute;left:0;top:0;z-index:30'))
SFX(49.2, 'papel')
for i in range(3):
    SFX(50.4 + i * .3, 'palomita')
M.ir(46.11, 760, 530, 'f', 0, .4); M.ir(48.66, 760, 605, 'f', 0, .4)
s.en_reloj = jv(s.portal(18, 'position:absolute;left:59px;top:6px'), 52.35, tag='span')
apunta(52.35, 1027, 50, 1, .5)
s.cam(45.0, 540, 0, 1.045, .6).cam(46.3, 540, 0, 1.07, .6).cam(49.2, 540, 0, 1.07, .6).cam(51.7, 540, 960, 1.0, .5)
s.zambulle()

# ───────────────────────── 0:53 · todo queda registrado en el journalctl  →  portal: el cristal de la lupa
s = V.sec('s7-journal', 53.3, 56.8, '#2b2b36', 'tramado'); A = s.A
s.mas(rotulo(s, 44, 92, [(['Todo queda', '*registrado*'], 53.55, None)], size=176))
LOG = [('nov 08 20:30', 'ideas.sh: 3 ideas ✓'), ('nov 08 22:00', 'noche.sh: listo ✓'), ('nov 09 20:30', 'ideas.sh: 3 ideas ✓'), ('nov 09 22:00', 'noche.sh: listo ✓'),
       ('nov 10 20:30', 'ideas.sh: 3 ideas ✓'), ('nov 10 22:00', 'noche.sh: listo ✓')]
JL = vt(teclea('$ journalctl -u ideas -u noche', A, 54.0, .6), 46, TX) + ''.join(
    ap(f'<div style="display:flex;gap:18px">{vt(d, 44, TA)}{vt(m, 44, TV)}</div>', A, 54.75 + i * .2) for i, (d, m) in enumerate(LOG))
s.win(X, 440, W, 590, 'Visor de registro — journalctl', JL, icono='compu', cu='negro', app='term').abre(53.8, clic=True)
for i in range(len(LOG)):
    SFX(54.75 + i * .2, 'tic_suave')
LUPA = f'<div style="position:relative;width:210px;height:210px;flex:none">{sprite("lupa", 210)}{s.portal(27, "position:absolute;left:65px;top:48px")}</div>'
CNT = (f'<div style="display:flex;align-items:center;gap:30px;height:100%">{LUPA}<div><div style="font-size:170px;line-height:.9;color:{AZ}">'
       f'{N([(0, 0), (54.75, 6, 1.2)])}</div>{vt("entradas en", 50)}{vt("el registro", 50)}</div></div>')
s.win(160, 1060, 880, 400, 'journalctl', CNT, icono='lupa', cu='gris').abre(55.4, desde=(540, 1250))
apunta(55.95, 279, 1287, 1, .45)
s.cam(53.8, 540, 0, 1.045, .6).cam(55.4, 540, 0, 1.07, .5)
s.zambulle()

# ───────────────────────── 0:57 · si la máquina estaba apagada, Persistent hace que corra lo que se perdió al encenderla  →  portal: el LED rojo
s = V.sec('s8-persistent', 56.8, 63.9, TEAL, 'circuito'); A = s.A
bloc(s, [(['¿Estaba', '*apagada*?'], 57.0, 58.6), (['Persistent=_true_'], 58.65, None)], 56.85, 'persistent.txt', size=124, h=370, y=92)
TORRE = f'<div style="position:relative;width:256px;height:256px;flex:none">{sprite("servidor", 256)}{s.portal(9, "position:absolute;left:84px;top:160px;outline:0")}</div>'
SRVW = (f'<div style="position:relative;height:100%"><div style="display:flex;align-items:center;gap:30px;height:100%">{TORRE}<div>'
        + vt('homelab', 60) + jv(vt('encendida ✓', 50, VD), 62.43) + jv(vt('corre lo pendiente', 50, VD), 62.5)
        + jv(f'<div style="margin-top:8px;width:600px">{progreso([(0, 0), (62.6, 100, .8)], color=VD)}</div>', 62.5)
        + '</div></div>'
        + jv(f'<div class="osc" style="flex-direction:column">{vt("⏻ apagada", 84, "#828282")}{jv(vt("20:30 ideas.timer: perdida ✗", 48, TR), 58.12)}</div>', 57.72, 62.39, extra='position:absolute;inset:0') + '</div>')
s.win(X, 490, W, 430, 'homelab', SRVW, icono='servidor', cu='gris', app='server').abre(57.1, desde='server')
s.tapiz(57.72, APAGADO, 'liso', .2); s.tapiz(62.39, TEAL, 'circuito', .32)
SFX(57.72, 'cae'); SFX(58.12, 'error'); SFX(62.39, 'enciende'); SFX(62.6, 'sube', .8); SFX(63.4, 'palomita')
PER = cod([('[Timer]', '#555', None), ('OnCalendar=*-*-* 20:30', '#0a0a0a', None), ('Persistent=true', '#0a0a0a', [(59.48, None, 'hl')])], 64)
s.win(X, 950, W, 370, 'ideas.timer', PER, icono='reloj', app='systemd').abre(58.8, desde='systemd')
s.mas(sello('PENDIENTE ✓', A, 63.01, None, 250, 1360, size=100, color=VD))
apunta(59.4, 620, 1260, 1, .4); apunta(63.05, 160, 789, 1, .5)
s.cam(57.1, 540, 0, 1.045, .6).cam(58.8, 540, 0, 1.07, .6).cam(62.2, 540, 0, 1.045, .5)
s.zambulle()

# ───────────────────────── 1:04 · si algo falla, systemd-run para que se vuelva a intentar en una hora  →  portal: un bloque de la barra de progreso
s = V.sec('s9-reintento', 63.9, 71.0, '#5a1a30', 'diagonal'); A = s.A
s.mas(rotulo(s, 44, 92, [(['Si algo', '*falla*…'], 64.3, 65.7), (['…reintenta en', '_1 hora_'], 65.75, None)], size=160))
s.mas(dialogo(110, 470, 860, 'error', '<b>noche.service</b> falló.', A, 65.14, sale=65.9, titulo='systemd', sacude=True, z=60))
RUN = (vt(teclea('$ systemd-run --on-active=1h', A, 66.2, .6), 50, TX) + ap(vt('    /home/armando/noche.sh', 50, TX), A, 66.85)
       + ap(vt('› Running timer as unit: run-r1.timer', 40, TA, 'margin-top:12px'), A, 67.6))
s.win(X, 420, W, 380, 'Terminal', RUN, icono='compu', cu='negro', app='term').abre(65.95, clic=True)
SFX(67.6, 'blip')
BAR = (f'<div style="position:relative;width:560px;margin-top:8px">{progreso([(0, 0), (69.2, 100, 1.0)], color=AZ)}'
       + jv(s.portal(18, 'position:absolute;left:479px;top:11px;outline:0'), 70.1, tag='span') + '</div>')
RE = (f'<div style="display:flex;align-items:center;gap:30px;height:100%">{reloj([(0, 22.0), (69.2, 23.0, 1.0)], 290)}<div style="flex:1">'
      + vt('reintento en', 52) + f'<div style="font-size:150px;line-height:.9;color:{AZ}">1 hora</div>' + BAR
      + jv(vt('23:00 segundo intento ✓', 46, VD, 'margin-top:8px'), 70.3) + '</div></div>')
s.win(X, 830, W, 520, 'Reintento', RE, icono='reloj', cu='gris').abre(68.4, desde=(540, 1050))
M.hora(69.2, 60, 1.0); SFX(69.2, 'sube', 1.0); SFX(70.3, 'palomita')
M.aviso(70.35, 'noche.service<br>terminó ✓', 'campana', .55, son=None)
M.ir(65.6, 560, 790, 'f', 1, .4); SFX(65.6, 'clic'); apunta(70.2, 884, 1214, 1, .5)
s.cam(65.95, 540, 0, 1.045, .6).cam(68.4, 540, 0, 1.07, .6)
s.zambulle()

# ───────────────────────── 1:11 · que tus dos ejecuciones no se encimen · con systemd, si una sigue corriendo no inicia la otra  →  portal: la O del sello
s = V.sec('s10-encimen', 71.0, 80.2, '#3d2a6e', 'diagonal'); A = s.A
CAR = ('<div class="carril">' + f'<b style="left:12px;background:{VD}"{tw(("width", [(0, 0), (72.1, 700, 1.4)], "px", 20))}>ejecución 1</b></div>'
       + '<div class="carril">' + f'<b style="left:330px;background:{RJ}"{tw(("width", [(0, 0), (73.14, 620, 1.0)], "px", 20))}>ejecución 2</b></div>'
       + jv(vt('✗ las dos a la vez sobre lo mismo', 50, RJ, 'margin-top:6px'), 74.37))
s.win(X, 92, W, 420, 'Sin cuidado — se encima', CAR, icono='alerta', cu='gris').abre(71.7, desde=(540, 300))
SFX(72.1, 'sube', 1.4); SFX(73.14, 'sube', 1.0); SFX(74.37, 'error')
s.mas(sello('ENCIMADAS', A, 74.37, 75.3, 520, 665, size=96))
s.mas(rotulo(s, 44, 545, [(['*2.* Que no se', '_encimen_'], 71.4, 75.0), (['Con systemd', '_no te preocupas_'], 75.05, None)], size=132))
SD = ('<div class="carril">' + f'<b style="left:12px;background:{VD}"{tw(("width", [(0, 0), (75.8, 940, 3.2)], "px", 20))}>ejecución 1 · corriendo…</b></div>'
      + '<div class="carril">' + jv(f'<b style="left:330px;width:600px;background:#828282;position:absolute">ejecución 2</b>', 78.66, extra='position:absolute;inset:0') + '</div>'
      + jv(vt('› ya está corriendo: no inicia la otra', 46, AZ, 'margin-top:6px'), 78.86))
s.win(X, 820, W, 420, 'systemd — una a la vez', SD, icono='chip', cu='gris').abre(75.3, desde=(540, 1030))
SFX(75.8, 'sube', 3.2); SFX(78.86, 'chicharra')
OPT = f'<span style="position:relative;display:inline-block">O{s.portal(18, "position:absolute;left:50%;top:50%;margin:-14px 0 0 -9px;outline:0")}</span>'
s.mas(sello(f'N{OPT} INICIA', A, 78.86, None, 280, 1300, size=140, color=AZ, rot=0))        # derecho: el portal no puede ir dentro de algo girado
M.ir(78.66, 720, 1075, 'f', 0, .4); M.ir(78.86, 720, 1075, 'n', 0, 0)
s.cam(71.7, 540, 880, 1.045, .6).cam(75.3, 540, 1040, 1.045, .6)
s.zambulle()

# ───────────────────────── 1:21 · tu tarea no tiene tus variables de entorno · a mano sí y sola no · usa rutas completas  →  portal: el cursor del editor
s = V.sec('s11-entorno', 80.2, 92.6, '#0f4a44', 'circuito'); A = s.A
M.ir(80.2, 720, 1075, 'f', 0, 0)
s.mas(rotulo(s, 44, 92, [(['*3.* Variables', 'de _entorno_'], 80.7, 85.4), (['A mano sí,', 'sola *no*'], 85.45, 89.75), (['Usa rutas', '_completas_'], 89.8, None)], size=164))
PATH_T = ''.join(ap(vt(p, 38, TV), A, 83.95 + i * .12) for i, p in enumerate(['$HOME/.local/bin', '/usr/local/bin', '/usr/bin', '/bin']))
PATH_S = ''.join(ap(vt(p, 38, TV), A, 82.0 + i * .12) for i, p in enumerate(['/usr/bin', '/bin'])) + ap(vt('(nada más)', 38, TR), A, 82.42)
wt = s.win(X, 430, 490, 480, 'tu terminal', vt('$ echo $PATH', 40, TX) + PATH_T, icono='compu', cu='negro', app='term').abre(83.7, desde='term')
ws = s.win(550, 430, 490, 480, 'tu tarea', vt('$ echo $PATH', 40, TX) + PATH_S, icono='chip', cu='negro').abre(81.6, desde=(800, 650))
for t_ in (82.0, 83.95):
    SFX(t_, 'teclas', .4)
PR = (f'<div style="display:flex;align-items:center;gap:20px;margin:6px 0">{vt("a mano:", 54, "#0a0a0a", "width:240px")}{vt("node script.js", 54, AZ, "flex:1")}'
      + jv(vt('✓', 74, VD), 86.48) + '</div>'
      + f'<div style="display:flex;align-items:center;gap:20px;margin:6px 0">{vt("sola:", 54, "#0a0a0a", "width:240px")}{vt("node script.js", 54, AZ, "flex:1")}'
      + jv(vt('✗', 74, RJ), 87.8) + '</div>' + jv(vt('› node: command not found', 48, RJ, 'margin-top:6px'), 87.8))
w2 = s.win(X, 940, W, 420, 'Prueba', PR, icono='lupa', cu='gris').abre(85.6, desde=(540, 1150))
SFX(86.48, 'palomita'); SFX(87.8, 'error')
s.mas(sello('CASI SIEMPRE ES ESO', A, 88.49, 89.75, 80, 1340, size=84))
w2.cierra(89.7, clic=True)
CARET = jv(s.portal(27, 'vertical-align:-4px;margin-left:6px;outline:0'), 90.93, tag='span')
FIX = cod([('[Service]', '#555', None), ('<span{}>ExecStart=node script.js</span>'.format(on((90.5, None, 'tach'))), '#0a0a0a', None)], 64) + jv(cod([
    ('ExecStart=/usr/bin/node', VD, [(90.93, None, 'hl')]), ('  /home/armando/script.js' + CARET, VD, [(90.93, None, 'hl')])], 64), 90.93) + jv(vt('✓ funciona sola', 58, VD, 'margin-top:10px;padding-left:10px'), 91.3)
s.win(X, 940, W, 530, 'noche.service', FIX, icono='archivo', app='systemd').abre(89.9, desde='systemd')
SFX(90.5, 'marca'); SFX(90.93, 'teclas', .4); SFX(91.3, 'palomita')
s.cam(81.6, 540, 0, 1.045, .6).cam(85.6, 540, 0, 1.07, .6).cam(88.4, 540, 960, 1.0, .5).cam(89.9, 540, 0, 1.07, .6)
s.zambulle()

# ───────────────────────── 1:33 · ojo: perfecto para una sola máquina; con varios servidores, un programador central  →  zoom hacia AFUERA y portal: el monitor de srv-5
s = V.sec('s12-central', 92.6, 101.9, '#16357a', 'rejilla', dive=.75, pot=2.0); A = s.A
bloc(s, [(['*Ojo*'], 93.0, 93.9), (['Perfecto para', '_una_ máquina'], 93.95, None)], 92.65, 'ojo.txt', size=124, h=370, y=92)
s.mas(f'<div class="jv" style="position:absolute;left:340px;top:640px;z-index:50"{on(*[(93.0 + i * .4, 93.0 + i * .4 + .26, "vis") for i in range(2)])}>{sprite("alerta", 400)}</div>')
SFX(93.0, 'aviso')
UNA = (f'<div style="display:flex;align-items:center;gap:40px;height:100%">{sprite("servidor", 400)}<div>{vt("srv-1", 80)}{vt("homelab", 50, "#555")}'
       + jv(vt('✓ una sola', 64, VD, 'margin-top:20px'), 95.43) + jv(vt('máquina', 64, VD), 95.43) + '</div></div>')
s.win(X, 500, W, 600, 'red — mis servidores', UNA, icono='mundo', cu='gris', app='server').abre(94.5, desde='server')
SFX(94.92, 'pop'); SFX(95.43, 'palomita')
# el mundo de afuera: el escritorio es el monitor de srv-1; con la cámara a 0.28 caben cinco monitores, el titular y el programador central
ZO, CX, CY = .28, 540, 1929
wx = lambda sx: round((sx - 540) / ZO + CX)
wy = lambda sy: round((sy - 960) / ZO + CY)
MON = [(0, 0, 'srv-1', None, None), (-1290, 0, 'srv-2', 97.22, '#6b1d2a'), (1290, 0, 'srv-3', 97.4, '#1d5a3a'), (-660, 2330, 'srv-4', 97.57, '#3b2a78'), (660, 2330, 'srv-5', 97.75, None)]
SALA = f'<div style="position:absolute;left:-9000px;top:-9000px;width:19080px;height:21000px;background:{Z.tapiz_css("#0b0f1e", "rejilla")}"></div>'
FUERA, SOBRE = SALA + '<div class="mon" style="left:0;top:0"></div>', ''
for mx, my, nom, t_, col in MON:
    if t_ is not None:
        dentro = (s.portal(1080, 'position:absolute;left:0;top:0;outline:0') if col is None else
                  f'<div class="tz" style="background:{Z.tapiz_css(col, "tramado")}"></div><div class="mb"></div><div class="mv" style="left:60px;top:150px;width:900px;height:620px"></div>'
                  '<div class="mv" style="left:140px;top:860px;width:880px;height:520px"></div>')
        SOBRE += jv(f'<div class="mon" style="left:{mx}px;top:{my}px">{dentro}</div>', t_, extra='position:absolute;left:0;top:0;z-index:2')
        SFX(t_, 'pop')
    SOBRE += jv(f'<div class="et" style="left:{mx}px;top:{my + 2000}px">{nom}</div>', 96.9 if t_ is None else t_, extra='position:absolute;left:0;top:0;z-index:3')
SOBRE += rotulo(s, wx(44), wy(96), [(['¿Varios', '*servidores*?'], 96.25, 99.35), (['Programador', '_central_'], 99.4, None)], size=round(132 / ZO), w=3600, extra='z-index:5').replace('class="rot"', 'class="rot xl"')
PCX, PCY = wx(900), wy(360)                                                          # de aquí salen las líneas a cada servidor
LINEAS = ''.join(f'<line x1="{PCX}" y1="{PCY}" x2="{mx + 540}" y2="{my - 80}" stroke="#ffd400" stroke-width="26" stroke-dasharray="64 44"/>' for mx, my, *_ in MON)
SOBRE += jv(f'<svg width="1" height="1" style="position:absolute;left:0;top:0;overflow:visible">{LINEAS}</svg>', 100.32, extra='position:absolute;left:0;top:0;z-index:1')
SOBRE += jv(f'<div style="position:absolute;left:{PCX - 380}px;top:{PCY - 800}px;width:760px;height:760px;box-shadow:28px 28px 0 #0a0a0a">{solido("icosa", AM, 760, 80, .7)}</div>', 100.32, extra='position:absolute;left:0;top:0;z-index:4')
s.fuera, s.sobre = FUERA, SOBRE
SFX(100.32, 'golpe'); SFX(100.99, 'palomita'); SFX(96.25, 'whoosh', .9)
M.ir(94.4, 990, 1500, 'f', 0, .5)
s.cam(94.5, 540, 0, 1.045, .6).cam(96.25, CX, CY, ZO, .9, libre=True)
s.zambulle()

# ───────────────────────── 1:42 · ¿qué dejarías corriendo solo mientras tú duermes?  →  portal: la hoja del ícono README.md
s = V.sec('s13-turno', 101.9, 105.8, NOCHE, 'estrellas'); A = s.A
PREG = f'<div style="display:flex;gap:24px;align-items:flex-start">{sprite("info", 110)}{grande(["¿Qué dejarías", "corriendo *solo*", "mientras _duermes_?"], A, 103.04, size=100)}</div>'
s.win(X, 92, W, 440, 'Pregunta', PREG, icono='info', cu='gris', app='readme').abre(102.4, desde='readme')
SFX(103.04, 'teclas', 1.4)
TU = cod([('[Timer]', '#555', None), ('OnCalendar=*-*-* 03:00', '#0a0a0a', None), ('[Service]', '#555', None),
          ('ExecStart=<span style="background:#ffd400">¿tu idea?</span>', '#0a0a0a', [(104.43, None, 'hl')])], 62)
s.win(X, 562, W, 430, 'tu-tarea.timer', TU, icono='reloj', app='systemd').abre(103.5, desde='systemd')
s.mas(jv(adhesiva(110, 1050, 860, '<div style="font-size:104px;line-height:.95">cuéntame en los comentarios ↓</div>', rot=-2), 102.5, extra='position:absolute;left:0;top:0;z-index:30'))
SFX(102.5, 'papel')
M.ir(104.4, 640, 950, 'f', 1, .5); SFX(104.4, 'clic')
s.en_icono['readme'] = jv(s.portal(36, 'position:absolute;left:38px;top:42px'), 104.95, tag='span')
apunta(104.95, 144, 1650, 2, .45); M.sel['readme'].append((104.95, 105.9))
s.cam(102.4, 540, 0, 1.045, .6).cam(104.6, 540, 960, 1.0, .4)
s.zambulle()

# ───────────────────────── cierre
s = V.sec('s14-cierre', 105.8, FIN, TEAL, 'tramado'); A = s.A
s.win(X, 92, W, 500, 'README.md', grande(['Nos vemos en', 'un próximo', '*README*'], A, 105.95, size=124), icono='archivo', app='readme').abre(105.85, desde='readme')
SFX(105.95, 'teclas', 1.0)
RECAP = ''.join(f'<div class="chk"><i>{jv("<b>✓</b>", 106.1 + i * .15, tag="span")}</i>{vt(n, 54)}</div>' for i, n in enumerate(['zona horaria', 'que no se encimen', 'variables de entorno']))
s.win(X, 1010, W, 420, 'README.md — checklist', RECAP, icono='archivo', cu='gris').abre(106.0, desde='readme')
for i in range(3):
    SFX(106.1 + i * .15, 'palomita')
s.mas(dialogo(110, 630, 860, 'info', '¿Guardar los cambios en <b>README.md</b>?', A, 106.6, botones=('Guardar', 'No'), pulsa=107.3, sale=107.45, titulo='⌘S', desde=(540, 730))
      + E.ventana(110, 630, 860, 'Guardando…', '<div class="vt" style="font-size:54px;margin-bottom:10px">README.md</div>' + progreso([(0, 0), (107.45, 100, .3)]), A, 107.45, sale=107.85, cu='gris', z=41)
      + E.dialogo(110, 630, 860, 'info', '<b>✓ guardado</b>', A, 107.85, titulo='LogOS', z=42).replace('font-size:36px', 'font-size:54px'))
M.ir(105.9, 300, 1480, 'f', 0, .3); M.ir(107.3, 430, 900, 'm', 1, .5); M.ir(108.2, 860, 1480, 'f', 0, .5)
SFX(107.9, 'palomita')

if __name__ == '__main__':
    V.escribe()
