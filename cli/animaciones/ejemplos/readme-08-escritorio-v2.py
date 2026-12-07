"""El Readme #08 · Tareas programadas con systemd (timers) — Escritorio vivo (parte de la plantilla readme-06-escritorio-v2.py).
Un solo cursor conduce el video; ventanas con foco que abren/cierran a su ícono; tapiz de noche al inicio y al final, negro cuando
la máquina se apaga; reloj de la barra que corre (20:25 → 20:30 → 22:00 → +1 h en el reintento); sólidos 3D en canvas.
Capas: mesa (tapiz + íconos) → una pieza por sección → encima (barra, avisos y cursor).
Tiempos = readme/08/voz/voz-editada.wav (107.83 s) + cola.
Uso: python3 ejemplos/readme-08-escritorio-v2.py   (escribe HTML, lista.json, overlays.json y efectos.json en readme/08/escritorio-v2;
     PREV=1 escribe además _prev/<sección>.html con las tres capas juntas para revisar con foto.ts)
Cada pieza se captura 0.1 s más larga que su tramo y su overlay termina 0.1 s después (queda debajo de la siguiente; el render suelta
la capa en su último cuadro).
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import escritorio as E
import escritorio_vivo as V
from escritorio import grande, progreso, N, ap
from escritorio_vivo import sprite, Mundo, Sec, on, tw, jv, solido, reloj

OUT = os.path.expanduser('~/Documents/Videos/readme/08/escritorio-v2')
REL = 'readme/08/escritorio-v2'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 108.6
PRE = 'rme8v2-'
EXTRA = 0.1          # cada pieza dura 0.1 s más que su tramo
PIEZAS = []
X, W = 40, 1000
VD, RJ, AZ, MO, AM = '#14a046', '#d8262a', '#0a1f8f', '#7a2fbf', '#c48a00'
TX, TV, TR, TA, TY = '#e8e8e8', '#33ff66', '#ff5555', '#7fb0ff', '#ffd400'   # sobre terminal negra
TEAL, NOCHE, APAGADO = '#0e7c7b', '#101a3a', '#050505'
M = Mundo({'readme': (35, 1560, 'archivo', 'README.md'), 'term': (240, 1560, 'compu', 'Terminal'), 'systemd': (445, 1560, 'carpeta', 'systemd/'),
           'server': (650, 1560, 'servidor', 'homelab'), 'pap': (855, 1560, 'papelera', 'Papelera', 'papelera2')}, cursor0=(540, 1612), tapiz=NOCHE)
M.clk = [(0, 20 * 60 + 25)]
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


def cierra(s, **kw):
    body = s.fin(**kw)
    end = s.NX + E.COLA if s.NX < FIN else FIN
    PIEZAS.append((s.pid, s.S, round(end, 2), body, CSS))


def sello(txt, A, t, sale, x, y, size=100, color=RJ, rot=-8):
    Z(t, 'golpe')
    return ap(f'<span class="sello" style="font-size:{size}px;border-color:{color};color:{color};transform:rotate({rot}deg)">{txt}</span>', A, t, sale=sale,
              extra=f'position:absolute;left:{x}px;top:{y}px;z-index:80')


def cod(lineas):
    """Archivo de configuración: [(texto, color, intervalos on 'hl')]."""
    return '<div class="cfg">' + ''.join(f'<div style="color:{c}"{on(*hl) if hl else ""}>{t}</div>' for t, c, hl in lineas) + '</div>'


CSS = """
.sello{display:inline-block;padding:6px 18px;border:6px solid #d8262a;color:#d8262a;font-family:'Jersey 15';font-weight:700;font-size:120px;background:rgba(255,255,255,.92);white-space:nowrap}
.fila{display:flex;align-items:center;gap:20px;padding:6px 16px;font-weight:700;font-size:58px;line-height:1.05}
.fila.hl{background:#0a1f8f;color:#fff!important}.fila.hl *{color:#fff!important}
.chk{display:flex;align-items:center;gap:18px;margin:6px 0}.chk>i{display:block;width:50px;height:50px;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #dfdfdf,inset 6px 6px 0 #0a0a0a;flex:none;position:relative}
.chk>i b{position:absolute;left:6px;top:-12px;font-size:60px;color:#14a046}
.chk.hl{background:#0a1f8f}.chk.hl .vt{color:#fff!important}
.cfg div{font-family:VT323;font-size:54px;line-height:1.12;white-space:pre;padding:0 10px}
.cfg div.hl{background:#0a1f8f;color:#fff!important}
.tach{text-decoration:line-through;text-decoration-color:#d8262a;text-decoration-thickness:8px}
.th div.hl{background:#33ff66;color:#0a0a0a!important}
.campo{flex:1;text-align:center;padding:10px 0 12px;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #dfdfdf}
.campo.hl{background:#0a1f8f}.campo.hl *{color:#fff!important}
.fld.hl{background:#33ff66;color:#0a0a0a!important}
.carril{position:relative;height:90px;margin:10px 0;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #dfdfdf}
.carril b{position:absolute;top:14px;height:62px;box-shadow:4px 4px 0 #0a0a0a;display:flex;align-items:center;padding-left:14px;font-family:VT323;font-size:46px;color:#fff;white-space:nowrap;overflow:hidden}
.osc{position:absolute;inset:0;background:#050505;display:flex;align-items:center;justify-content:center}
"""

# ───────────────────────── 0:00 · Mi servidor ejecuta dos tareas solo cada noche y yo ni lo toco
s = Sec(M, 's0-noche', 0.0, 5.15); A = s.A
tit(s, [(['*2* tareas', 'cada _noche_'], .15, 3.45), (['Y yo ni', 'lo *toco*'], 3.5, None)], .05, 'gancho.txt')
FILA = lambda h, n, c: (f'<div style="display:flex;align-items:center;gap:22px;margin:8px 0">{vt(h, 50, TY)}{vt("▶ " + n, 50, TX, "flex:1")}'
                        f'{vt("✓", 60, c)}</div>')
TER = (vt(teclea('$ systemctl list-timers', A, .35, .45), 48, TX)
       + ap(FILA('20:30', 'ideas.timer', TV), A, 1.53) + ap(FILA('22:00', 'noche.timer', TV), A, 2.86)
       + ap(vt('› sin intervención humana', 46, TA, 'margin-top:14px'), A, 3.98))
s.win(X, 440, W, 470, 'homelab — Terminal', TER, icono='compu', cu='negro', app='term').abre(.25)
M.hora(.9, 5, .6); M.hora(2.0, 90, .85)
Z(1.53, 'palomita'); Z(2.86, 'palomita')
SOL = (f'<div style="display:flex;justify-content:space-around;align-items:center;height:100%">'
       + jv(f'<div style="text-align:center">{solido("cubo", AZ, 200, 72, 1.7)}{vt("ideas", 46)}</div>', 1.53)
       + jv(f'<div style="text-align:center">{solido("octa", MO, 200, 72, 1.1)}{vt("noche", 46)}</div>', 2.86)
       + f'<div style="text-align:center"><div style="font-weight:700;font-size:150px;line-height:.9;color:{RJ}">{N([(0, 0)])}</div>{vt("veces que lo toqué", 40)}</div></div>')
s.win(X, 928, W, 380, 'Corriendo solas', SOL, icono='servidor', cu='gris', app='server').abre(1.3, desde='server')
s.mas(sello('AUTOMÁTICO', A, 4.25, 5.15, 150, 1330, size=110, color=VD))
M.ir(1.0, 960, 1450, 'f', 0, .5); M.ir(3.5, 980, 1460, 'e', 0, .2)
cierra(s, clic=False)

# ───────────────────────── 0:05 · tres cosas que cuidar · la primera: la zona horaria de tu servidor
s = Sec(M, 's1-tres', 5.15, 10.95); A = s.A
M.tapiz(5.2, TEAL)
tit(s, [(['*3* cosas', 'que _cuidar_'], 5.3, 7.8), (['*1.* La zona', '_horaria_'], 7.85, None)], 5.2, 'cuidar.txt')
ITEMS = [('zona horaria', 6.70, 7.95), ('que no se encimen', 6.85, None), ('variables de entorno', 7.0, None)]
LST = ''.join(ap(f'<div class="chk" style="padding:6px 12px"{on((hl, None, "hl")) if hl else ""}><i></i>{vt(f"{i + 1}. {n}", 50)}</div>', A, t0) for i, (n, t0, hl) in enumerate(ITEMS))
for _, t0, _h in ITEMS:
    Z(t0, 'pop')
s.win(X, 440, W, 380, 'README.md — checklist', LST, icono='archivo', app='readme').abre(6.2, clic=True)
ZH = (f'<div style="display:flex;gap:30px;align-items:center">{sprite("mundo", 200)}{reloj([(0, 22.0), (9.26, 28.0, 1.0)], 230)}'
      f'<div>{vt("¿qué hora cree", 46)}{vt("tu servidor", 46)}{vt("que es?", 46, RJ)}</div></div>')
s.win(X, 838, W, 330, 'Zona horaria', ZH, icono='reloj', cu='gris').abre(8.6, desde=(540, 1000))
Z(9.26, 'sube', 1.0)
M.ir(7.95, 120, 520, 'm', 1, .45); Z(7.95, 'clic')
cierra(s)

# ───────────────────────── 0:11 · con timedatectl · si está en otra zona, tu tarea corre a otra hora y ni te enteras
s = Sec(M, 's2-zona', 10.95, 19.6); A = s.A
tit(s, [(['Revisa con', '_timedatectl_'], 11.1, 13.85), (['Otra zona =', 'otra *hora*'], 13.9, 17.4), (['…y ni te', 'vas a *enterar*'], 17.45, None)], 11.0, 'zona.txt')
TD = ('<div class="th">' + vt(teclea('$ timedatectl', A, 11.7, .5), 54, TX)
      + ap(vt('Local time: 04:00 UTC', 46, TX, 'margin-top:12px'), A, 12.8)
      + ap(f'<div{on((14.62, None, "hl"))} style="color:{TR}">{vt("Time zone: UTC (+0000)", 46, "inherit")}</div>', A, 12.95)
      + ap(vt('NTP service: active', 46, TX), A, 13.1) + '</div>')
s.win(X, 440, W, 420, 'Terminal', TD, icono='compu', cu='negro', app='term').abre(11.4, clic=True)
Z(12.8, 'blip')
DOS = (f'<div style="display:flex;justify-content:space-around;align-items:flex-start">'
       f'<div style="text-align:center">{reloj([(0, 22.0)], 230)}{vt("tú: 22:00", 50, VD)}</div>'
       f'<div style="text-align:center">{reloj([(0, 22.0), (14.99, 28.0, .9)], 230)}{vt("servidor: 04:00", 50, RJ)}</div></div>'
       + ap(vt('▶ tu tarea corrió a las 04:00', 48, RJ, 'text-align:center;margin-top:10px'), A, 16.46))
s.win(X, 878, W, 500, 'Dos relojes', DOS, icono='reloj', cu='gris').abre(14.2, desde=(540, 1050))
Z(14.99, 'sube', .9); Z(16.46, 'error')
s.mas(dialogo(110, 1250, 860, 'info', 'Notificaciones nuevas: <b>ninguna</b>.', A, 17.94, sale=19.6, titulo='LogOS', z=45))
M.ir(14.5, 900, 760, 'f', 0, .5)
cierra(s)

# ───────────────────────── 0:20 · una tarea programada: un comando que el sistema corre solo, a cierta hora o cada cierto tiempo
s = Sec(M, 's3-tarea', 19.6, 26.85); A = s.A
tit(s, [(['Tarea', '*programada*'], 19.85, 23.9), (['A una _hora_ o', '*cada* tanto'], 23.95, None)], 19.7, 'tarea.txt')
CMD = (f'<div style="display:flex;gap:30px;align-items:center">{solido("cubo", AZ, 230, 80, 1.7)}<div style="flex:1">'
       + vt('un comando:', 46, '#555') + f'<div style="background:#0a0a0a;padding:10px 18px;margin:6px 0 14px">{vt(teclea("$ respaldo.sh", A, 21.5, .5), 56, TX)}</div>'
       + ap(vt('lo corre el <b>sistema</b>', 54, AZ), A, 22.42) + ap(vt('por sí solo ✓', 54, VD), A, 23.39) + '</div></div>')
s.win(X, 440, W, 420, 'Tarea programada', CMD, icono='chip', cu='gris').abre(20.5, desde=(540, 650))
Z(22.42, 'pop'); Z(23.39, 'palomita')
MODOS = (f'<div style="display:flex;justify-content:space-around;align-items:center;height:100%">'
         + jv(f'<div style="text-align:center">{reloj([(0, 21.5), (24.9, 22.0, .4)], 220)}{vt("a cierta hora", 50)}{vt("22:00", 56, AZ)}</div>', 24.76)
         + jv(f'<div style="text-align:center"><div style="font-weight:700;font-size:170px;line-height:1;color:{VD}">⟳</div>{vt("cada cierto tiempo", 50)}'
              f'{vt(N([(0, 0), (25.9, 1, .05), (26.25, 2, .05), (26.6, 3, .05)], pre="corrida "), 56, VD)}</div>', 25.73) + '</div>')
s.win(X, 878, W, 440, 'Cuándo corre', MODOS, icono='reloj', cu='gris').abre(24.5, desde=(540, 1050))
Z(24.9, 'sube', .4)
for t_ in (25.9, 26.25, 26.6):
    Z(t_, 'blip')
M.ir(21.3, 360, 720, 'f', 0, .5); M.ir(22.9, 980, 1460, 'f', 0, .5)
cierra(s)

# ───────────────────────── 0:27 · la forma clásica: cron · cinco campos
s = Sec(M, 's4-cron', 26.85, 34.95); A = s.A
tit(s, [(['La clásica:', '*cron*'], 27.3, 29.85), (['*5* campos'], 29.9, None)], 27.0, 'cron.txt')
T_C = [31.24, 31.85, 32.50, 33.26, 33.75]
VALS = ['0', '22', '*', '*', '*']
LIN = (''.join(f'<span class="fld"{on((T_C[i], T_C[i + 1] if i < 4 else 34.9, "hl"))}>{v}</span> ' for i, v in enumerate(VALS))
       + '<span style="color:#e8e8e8">/home/armando/tarea.sh</span>')
CT = (vt(teclea('$ crontab -e', A, 27.85, .45), 54, TX)
      + ap(vt('# m  h  dom mon dow  comando', 44, '#999', 'margin-top:14px'), A, 28.6)
      + ap(f'<div class="vt" style="font-size:66px;line-height:1.1;color:{TY};white-space:nowrap">{LIN}</div>', A, 28.69))
s.win(X, 440, W, 400, 'Terminal — crontab', CT, icono='compu', cu='negro', app='term').abre(27.6, clic=True)
Z(28.69, 'teclas', .4)
LAB = ['minuto', 'hora', 'día', 'mes', 'día de la semana']
CAMPOS = ('<div style="display:flex;gap:12px">' + ''.join(
    jv(f'<div class="campo"{on((T_C[i], T_C[i + 1] if i < 4 else 34.9, "hl"))} style="height:330px;flex:none"><div style="font-weight:700;font-size:110px;line-height:1.1;color:{AZ}">{v}</div>'
       f'{vt(LAB[i], 34, "#0a0a0a", "padding:0 4px")}</div>', T_C[i], extra='flex:1') for i, v in enumerate(VALS)) + '</div>')
s.win(X, 858, W, 420, 'Los 5 campos', CAMPOS, icono='lupa', cu='gris').abre(31.0, desde=(540, 1050))
for t_ in T_C:
    Z(t_, 'pop')
s.mas(sello('5 CAMPOS', A, 30.17, 31.0, 300, 980, size=100, color=AZ))
for i, t_ in enumerate(T_C):
    M.ir(t_, 135 + i * 202, 1200, 'm', 0, .3)
cierra(s)

# ───────────────────────── 0:35 · yo uso los temporizadores de systemd · dos archivos: .timer = cuándo, .service = qué
s = Sec(M, 's5-systemd', 34.95, 44.55); A = s.A
tit(s, [(['Yo uso', '*systemd*'], 35.25, 39.2), (['*2* archivos'], 39.25, None)], 35.05, 'systemd.txt')
ARCH = (f'<div style="display:flex;justify-content:space-around;align-items:center;height:100%">{solido("octa", MO, 170, 64, 1.1)}'
        + jv(f'{sprite("archivo", 120, "margin:0 auto")}{vt("ideas.timer", 46, "#0a0a0a", "text-align:center")}', 39.39, extra='text-align:center')
        + jv(f'{sprite("archivo", 120, "margin:0 auto")}{vt("ideas.service", 46, "#0a0a0a", "text-align:center")}', 39.64, extra='text-align:center') + '</div>')
fw = s.win(X, 440, W, 310, 'systemd/ — temporizadores', ARCH, icono='carpeta', cu='gris', app='systemd').abre(37.0, clic=True)
Z(39.39, 'pop'); Z(39.64, 'pop')
TIM = cod([('[Timer]', '#555', None), ('OnCalendar=*-*-* 20:30', '#0a0a0a', [(41.0, None, 'hl')])])
s.win(X, 768, W, 340, 'ideas.timer — ¿CUÁNDO?', TIM, icono='reloj', app='systemd').abre(40.4, desde=(300, 590))
s.mas(sello('CUÁNDO', A, 41.71, 44.55, 600, 1000, size=90, color=AZ))
SRV = cod([('[Service]', '#555', None), ('ExecStart=', '#0a0a0a', None), ('  /home/armando/ideas.sh', '#0a0a0a', [(42.9, None, 'hl')])])
s.win(X, 1126, W, 380, 'ideas.service — ¿QUÉ?', SRV, icono='chip', app='systemd').abre(42.29, desde=(780, 590))
s.mas(sello('QUÉ', A, 43.75, 44.55, 720, 1400, size=90, color=VD))
M.ir(40.3, 300, 590, 'f', 2, .4); Z(40.1, 'clic'); Z(40.3, 'clic'); M.ir(42.2, 780, 590, 'f', 2, .5); Z(42.0, 'clic'); Z(42.2, 'clic')
cierra(s)

# ───────────────────────── 0:45 · aquí están los míos: uno a las 10 de la noche, el otro me prepara ideas a las 8 y media
s = Sec(M, 's6-mios', 44.55, 53.3); A = s.A
tit(s, [(['Aquí están', 'los *míos*'], 44.85, None)], 44.65, 'mis-timers.txt')
LT = ('<div class="th">' + vt(teclea('$ systemctl list-timers', A, 45.2, .5), 50, TX)
      + ap(vt('NEXT    UNIT', 44, '#999', 'margin-top:10px'), A, 45.8)
      + ap(f'<div{on((46.11, 48.66, "hl"))} style="color:{TX}">{vt("22:00   noche.timer", 54, "inherit")}</div>', A, 46.0)
      + ap(f'<div{on((48.66, None, "hl"))} style="color:{TX}">{vt("20:30   ideas.timer", 54, "inherit")}</div>', A, 46.15) + '</div>')
s.win(X, 440, W, 380, 'Terminal', LT, icono='compu', cu='negro', app='term').abre(45.0, clic=True)
Z(46.0, 'blip'); Z(46.15, 'blip')
C1 = (f'<div style="display:flex;align-items:center;gap:30px">{reloj([(0, 20.0), (46.52, 22.0, .9)], 200)}<div>'
      f'<div style="font-weight:700;font-size:96px;line-height:1;color:{MO}">22:00</div>{vt("todos los días", 50)}{vt("10 de la noche", 50, "#555")}</div>'
      f'<div style="margin-left:auto">{solido("octa", MO, 170, 64, 1.1)}</div></div>')
s.win(X, 838, W, 316, 'noche.timer', C1, icono='reloj', cu='gris').abre(46.3, desde=(540, 1000))
Z(46.52, 'sube', .9)
IDEAS = ''.join(ap(vt(f'<span style="color:{VD}">✓</span> {t}', 40), A, 50.4 + i * .3) for i, t in enumerate(['idea: tareas programadas', 'idea: zona horaria', 'idea: rutas completas']))
C2 = (f'<div style="display:flex;align-items:center;gap:30px">{solido("cubo", AZ, 170, 64, 1.7)}<div><div style="display:flex;align-items:baseline;gap:22px"><div style="font-weight:700;font-size:86px;line-height:1;color:{AZ}">'
      f'8:30</div>{vt("ideas para videos", 44)}</div>{IDEAS}</div></div>')
s.win(X, 1172, W, 372, 'ideas.timer', C2, icono='info', cu='gris').abre(49.2, desde=(540, 1300))
for i in range(3):
    Z(50.4 + i * .3, 'palomita')
M.ir(46.11, 700, 610, 'f', 0, .4); M.ir(48.66, 700, 670, 'f', 0, .4)
cierra(s)

# ───────────────────────── 0:53 · todo queda registrado en el journalctl
s = Sec(M, 's7-journal', 53.3, 56.75); A = s.A
tit(s, [(['Todo queda', '*registrado*'], 53.55, None)], 53.4, 'journal.txt')
LOG = [('nov 08 20:30', 'ideas.sh: 3 ideas ✓'), ('nov 08 22:00', 'noche.sh: listo ✓'), ('nov 09 20:30', 'ideas.sh: 3 ideas ✓'), ('nov 09 22:00', 'noche.sh: listo ✓'),
       ('nov 10 20:30', 'ideas.sh: 3 ideas ✓'), ('nov 10 22:00', 'noche.sh: listo ✓')]
JL = vt(teclea('$ journalctl -u ideas -u noche', A, 54.0, .6), 46, TX) + ''.join(
    ap(f'<div style="display:flex;gap:18px">{vt(d, 42, TA)}{vt(m, 42, TV)}</div>', A, 54.75 + i * .2) for i, (d, m) in enumerate(LOG))
s.win(X, 440, W, 560, 'Terminal — registro', JL, icono='compu', cu='negro', app='term').abre(53.8, clic=True)
for i in range(len(LOG)):
    Z(54.75 + i * .2, 'tic_suave')
CNT = (f'<div style="display:flex;align-items:center;gap:30px">{sprite("lupa", 150)}<div><div style="font-weight:700;font-size:130px;line-height:1;color:{AZ}">'
       f'{N([(0, 0), (54.75, 6, 1.2)])}</div>{vt("entradas en el registro", 50)}</div></div>')
s.win(X, 1018, W, 300, 'journalctl', CNT, icono='lupa', cu='gris').abre(55.4, desde=(540, 1150))
cierra(s)

# ───────────────────────── 0:57 · si la máquina estaba apagada, Persistent hace que corra lo que se perdió al encenderla
s = Sec(M, 's8-persistent', 56.75, 63.85); A = s.A
tit(s, [(['¿Estaba', '*apagada*?'], 57.0, 58.6), (['Persistent=_true_'], 58.65, None)], 56.85, 'persistent.txt')
SRVW = (f'<div style="position:relative;height:100%"><div style="display:flex;align-items:center;gap:30px">{sprite("servidor", 200)}<div>'
        + vt('homelab', 56) + jv(vt('encendida ✓', 46, VD), 62.43) + jv(vt('corre lo pendiente', 46, VD), 62.5)
        + jv(f'<div style="margin-top:8px;width:560px">{progreso([(0, 0), (62.6, 100, .8)], color=VD)}</div>', 62.5)
        + '</div></div>'
        + jv(f'<div class="osc" style="flex-direction:column">{vt("⏻ apagada", 80, "#828282")}{jv(vt("20:30 ideas.timer: perdida ✗", 46, TR), 58.12)}</div>', 57.72, 62.39, extra='position:absolute;inset:0') + '</div>')
s.win(X, 440, W, 400, 'homelab', SRVW, icono='servidor', cu='gris', app='server').abre(57.1, desde='server')
M.tapiz(57.72, APAGADO, .2); M.tapiz(62.39, TEAL, .32)
Z(57.72, 'cae'); Z(58.12, 'error'); Z(62.43, 'abre'); Z(62.6, 'sube', .8); Z(63.4, 'palomita')
PER = cod([('[Timer]', '#555', None), ('OnCalendar=*-*-* 20:30', '#0a0a0a', None), ('Persistent=true', '#0a0a0a', [(59.48, None, 'hl')])])
s.win(X, 858, W, 380, 'ideas.timer', PER, icono='reloj', app='systemd').abre(58.8, desde='systemd')
s.mas(sello('PENDIENTE ✓', A, 63.01, 63.85, 230, 1250, size=90, color=VD))
M.ir(59.4, 600, 1110, 'f', 1, .4); Z(59.4, 'clic')
cierra(s)

# ───────────────────────── 1:04 · si algo falla, systemd-run para que se vuelva a intentar en una hora
s = Sec(M, 's9-reintento', 63.85, 70.95); A = s.A
tit(s, [(['Si algo', '*falla*…'], 64.3, 65.7), (['…reintenta en', '_1 hora_'], 65.75, None)], 63.95, 'reintento.txt')
s.mas(dialogo(110, 470, 860, 'error', '<b>noche.service</b> falló.', A, 65.14, sale=65.9, titulo='systemd', sacude=True, z=60))
RUN = (vt(teclea('$ systemd-run --on-active=1h', A, 66.2, .6), 50, TX) + ap(vt('    /home/armando/noche.sh', 50, TX), A, 66.85)
       + ap(vt('› Running timer as unit: run-r1.timer', 42, TA, 'margin-top:12px'), A, 67.6))
s.win(X, 440, W, 400, 'Terminal', RUN, icono='compu', cu='negro', app='term').abre(65.95, clic=True)
Z(67.6, 'blip')
RE = (f'<div style="display:flex;align-items:center;gap:30px">{reloj([(0, 22.0), (69.2, 23.0, 1.0)], 230)}<div style="flex:1">'
      + vt('reintento en', 50) + f'<div style="font-weight:700;font-size:110px;line-height:1;color:{AZ}">1 hora</div>'
      + f'<div style="margin-top:8px">{progreso([(0, 0), (69.2, 100, 1.0)], color=AZ)}</div>'
      + jv(vt('23:00 segundo intento ✓', 46, VD), 70.3) + '</div></div>')
s.win(X, 858, W, 400, 'Reintento', RE, icono='reloj', cu='gris').abre(68.4, desde=(540, 1050))
M.hora(69.2, 60, 1.0); Z(69.2, 'sube', 1.0); Z(70.3, 'palomita')
M.aviso(70.35, 'noche.service<br>terminó ✓', 'campana', .55, son=None)
M.ir(65.6, 560, 690, 'f', 1, .4); Z(65.6, 'clic')
cierra(s)

# ───────────────────────── 1:11 · que tus dos ejecuciones no se encimen · con systemd, si una sigue corriendo no inicia la otra
s = Sec(M, 's10-encimen', 70.95, 80.15); A = s.A
tit(s, [(['*2.* Que no se', '_encimen_'], 71.4, 75.0), (['Con systemd', '_no te preocupas_'], 75.05, None)], 71.05, 'encimen.txt', size=96)
CAR = ('<div class="carril">' + f'<b style="left:12px;background:{VD}"{tw(("width", [(0, 0), (72.1, 700, 1.4)], "px", 20))}>ejecución 1</b></div>'
       + '<div class="carril">' + f'<b style="left:330px;background:{RJ}"{tw(("width", [(0, 0), (73.14, 620, 1.0)], "px", 20))}>ejecución 2</b></div>'
       + jv(vt('✗ las dos a la vez sobre lo mismo', 50, RJ, 'margin-top:6px'), 74.37))
s.win(X, 440, W, 400, 'Sin cuidado — se encima', CAR, icono='alerta', cu='gris').abre(71.7, desde=(540, 650))
Z(72.1, 'sube', 1.4); Z(73.14, 'sube', 1.0); Z(74.37, 'error')
s.mas(sello('ENCIMADAS', A, 74.37, 75.3, 480, 800, size=90))
SD = ('<div class="carril">' + f'<b style="left:12px;background:{VD}"{tw(("width", [(0, 0), (75.8, 940, 3.2)], "px", 20))}>ejecución 1 · corriendo…</b></div>'
      + '<div class="carril">' + jv(f'<b style="left:330px;width:600px;background:#828282;position:absolute">ejecución 2</b>', 78.66, extra='position:absolute;inset:0') + '</div>'
      + jv(vt('› ya está corriendo: no inicia la otra', 46, AZ, 'margin-top:6px'), 78.86))
s.win(X, 858, W, 400, 'systemd — una a la vez', SD, icono='chip', cu='gris').abre(75.3, desde=(540, 1050))
Z(75.8, 'sube', 3.2); Z(78.86, 'chicharra')
s.mas(sello('NO INICIA', A, 78.86, 80.15, 320, 1290, size=90, color=AZ))
M.ir(78.66, 700, 1040, 'f', 0, .4); M.ir(78.86, 700, 1040, 'n', 0, 0)
cierra(s)

# ───────────────────────── 1:21 · tu tarea no tiene tus variables de entorno · a mano sí y sola no · usa rutas completas
s = Sec(M, 's11-entorno', 80.15, 92.55); A = s.A
tit(s, [(['*3.* Variables', 'de _entorno_'], 80.7, 85.4), (['A mano sí,', 'sola *no*'], 85.45, 89.75), (['Usa rutas', '_completas_'], 89.8, None)], 80.25, 'entorno.txt')
PATH_T = ''.join(ap(vt(p, 36, TV), A, 83.95 + i * .12) for i, p in enumerate(['$HOME/.local/bin', '/usr/local/bin', '/usr/bin', '/bin']))
PATH_S = ''.join(ap(vt(p, 36, TV), A, 82.0 + i * .12) for i, p in enumerate(['/usr/bin', '/bin'])) + ap(vt('(nada más)', 36, TR), A, 82.42)
wt = s.win(X, 440, 490, 470, 'tu terminal', vt('$ echo $PATH', 40, TX) + PATH_T, icono='compu', cu='negro', app='term').abre(83.7, desde='term')
ws = s.win(550, 440, 490, 470, 'tu tarea', vt('$ echo $PATH', 40, TX) + PATH_S, icono='chip', cu='negro').abre(81.6, desde=(800, 650))
for t_ in (82.0, 83.95):
    Z(t_, 'teclas', .4)
PR = (f'<div style="display:flex;align-items:center;gap:20px;margin:6px 0">{vt("a mano:", 52, "#0a0a0a", "width:220px")}{vt("node script.js", 50, AZ, "flex:1")}'
      + jv(vt('✓', 70, VD), 86.48) + '</div>'
      + f'<div style="display:flex;align-items:center;gap:20px;margin:6px 0">{vt("sola:", 52, "#0a0a0a", "width:220px")}{vt("node script.js", 50, AZ, "flex:1")}'
      + jv(vt('✗', 70, RJ), 87.8) + '</div>' + jv(vt('› node: command not found', 46, RJ, 'margin-top:6px'), 87.8))
w2 = s.win(X, 928, W, 380, 'Prueba', PR, icono='lupa', cu='gris').abre(85.6, desde=(540, 1100))
Z(86.48, 'palomita'); Z(87.8, 'error')
s.mas(sello('CASI SIEMPRE ES ESO', A, 88.49, 89.75, 90, 1330, size=76))
w2.cierra(89.7, clic=True)
wt.cierra(89.72, son=None); ws.cierra(89.74, son=None)
FIX = cod([('[Service]', '#555', None), ('<span{}>ExecStart=node script.js</span>'.format(on((90.5, None, 'tach'))), '#0a0a0a', None)]) + jv(cod([
    ('ExecStart=/usr/bin/node', VD, [(90.93, None, 'hl')]), ('  /home/armando/script.js', VD, [(90.93, None, 'hl')])]), 90.93) + jv(vt('✓ funciona sola', 56, VD, 'margin-top:10px;padding-left:10px'), 91.3)
s.win(X, 440, W, 560, 'noche.service', FIX, icono='archivo', app='systemd').abre(89.9, desde='systemd')
Z(90.5, 'marca'); Z(90.93, 'teclas', .4); Z(91.3, 'palomita')
M.ir(89.7, X + W - 30, 959, 'f', 1, .4)
cierra(s)

# ───────────────────────── 1:33 · ojo: perfecto para una sola máquina; con varios servidores, un programador central
s = Sec(M, 's12-central', 92.55, 101.85); A = s.A
tit(s, [(['*Ojo*'], 93.0, 93.9), (['Perfecto para', '_una_ máquina'], 93.95, 96.2), (['¿Varios', '*servidores*?'], 96.25, 99.35), (['Programador', '_central_'], 99.4, None)], 92.65, 'ojo.txt')
s.mas(f'<div class="jv" style="position:absolute;left:340px;top:560px;z-index:50"{on(*[(93.0 + i * .4, 93.0 + i * .4 + .26, "vis") for i in range(2)])}>{sprite("alerta", 400)}</div>')
Z(93.0, 'aviso')
SV = [(390, 440, 94.92), (60, 700, 97.22), (720, 700, 97.4), (60, 380, 97.57), (720, 380, 97.75)]
RED = ''
for i, (x_, y_, t_) in enumerate(SV):
    RED += jv(f'{sprite("servidor", 150, "margin:0 auto")}{vt(f"srv-{i + 1}", 40, "#fff", "text-align:center;text-shadow:3px 3px 0 #000")}'
              + (jv(vt('✓ una sola', 40, '#33ff66', 'text-align:center;text-shadow:3px 3px 0 #000'), 95.43, 96.3) if i == 0 else ''),
              t_, extra=f'position:absolute;left:{x_}px;top:{y_}px;width:210px;text-align:center;z-index:3')
    Z(t_, 'pop')
LINEAS = ''.join(f'<line x1="495" y1="290" x2="{x_ + 105}" y2="{y_ + 10}" stroke="#ffd400" stroke-width="8" stroke-dasharray="18 12"/>' for x_, y_, _ in SV)
RED += jv(f'<svg width="990" height="820" style="position:absolute;left:0;top:0">{LINEAS}</svg>', 100.32, extra='position:absolute;inset:0;z-index:1')
RED += jv(f'<div style="display:flex;flex-direction:column;align-items:center">{solido("icosa", AM, 220, 80, .7)}{vt("programador central", 44, "#ffd400", "text-shadow:3px 3px 0 #000;white-space:nowrap")}</div>',
          100.32, extra='position:absolute;left:345px;top:20px;width:300px;z-index:4')
CUERPO = f'<div style="position:relative;height:100%;background:#16357a;margin:-18px -20px;padding:0">{RED}</div>'
s.win(X, 440, W, 1060, 'red — mis servidores', CUERPO, icono='mundo', cu='gris', app='server').abre(94.5, desde='server')
Z(100.32, 'golpe'); Z(100.99, 'palomita')
M.ir(97.2, 980, 1480, 'f', 0, .5)
cierra(s)

# ───────────────────────── 1:42 · ¿qué dejarías corriendo solo mientras tú duermes?
s = Sec(M, 's13-turno', 101.85, 105.8); A = s.A
M.tapiz(101.9, NOCHE)
PREG = f'<div style="display:flex;gap:24px;align-items:flex-start">{sprite("info", 100)}{grande(["¿Qué dejarías", "corriendo *solo*", "mientras _duermes_?"], A, 103.04, size=86)}</div>'
s.win(X, 96, W, 390, 'Pregunta', PREG, icono='info', cu='gris', app='readme').abre(102.4, desde='readme')
Z(103.04, 'teclas', 1.4)
TU = cod([('[Timer]', '#555', None), ('OnCalendar=*-*-* 03:00', '#0a0a0a', None), ('[Service]', '#555', None),
          ('ExecStart=<span style="background:#ffd400">¿tu idea?</span>', '#0a0a0a', [(104.43, None, 'hl')])])
s.win(X, 504, W, 470, 'tu-tarea.timer', TU, icono='reloj', app='systemd').abre(103.5, desde='systemd')
s.mas(jv('<div class="ps" style="font-size:56px;font-weight:700;color:#fff;text-shadow:4px 4px 0 #000">cuéntame en los comentarios ↓</div>', 102.5, 105.8,
         extra='position:absolute;left:120px;top:1080px'))
M.ir(104.4, 600, 860, 'f', 1, .5); Z(104.4, 'clic')
cierra(s, clic=False)

# ───────────────────────── cierre
s = Sec(M, 's14-cierre', 105.8, FIN); A = s.A
s.win(X, 96, W, 420, 'README.md', grande(['Nos vemos en', 'un próximo', '*README*'], A, 105.95, size=90), icono='archivo', app='readme').abre(105.85, desde='readme')
RECAP = ''.join(f'<div class="chk"><i>{jv("<b>✓</b>", 106.1 + i * .15, tag="span")}</i>{vt(n, 46)}</div>' for i, n in enumerate(['zona horaria', 'que no se encimen', 'variables de entorno']))
s.win(X, 1000, W, 300, 'README.md — checklist', RECAP, icono='archivo', cu='gris').abre(106.0, desde='readme')
for i in range(3):
    Z(106.1 + i * .15, 'palomita')
s.mas(dialogo(110, 560, 860, 'info', '¿Guardar los cambios en <b>README.md</b>?', A, 106.6, botones=('Guardar', 'No'), pulsa=107.3, sale=107.45, titulo='⌘S', desde=(540, 660))
      + E.ventana(110, 560, 860, 'Guardando…', '<div class="vt" style="font-size:44px;margin-bottom:10px">README.md</div>' + progreso([(0, 0), (107.45, 100, .3)]), A, 107.45, sale=107.85, cu='gris', z=41)
      + E.dialogo(110, 560, 860, 'info', '<b>✓ guardado</b>', A, 107.85, titulo='LogOS', z=42))
M.ir(105.9, 300, 1420, 'f', 0, .3); M.ir(107.3, 430, 820, 'm', 1, .5); M.ir(108.2, 820, 1400, 'f', 0, .5)
Z(107.9, 'palomita')
for w in s.wins:
    w.fijo = True
cierra(s)

# ───────────────────────── mesa (tapiz, marca de agua e íconos) y encima (barra de menú, avisos, cursor)
AGUA = ('<div style="position:absolute;left:0;right:0;top:760px;text-align:center;font-weight:700;font-size:150px;color:rgba(255,255,255,.07);letter-spacing:.05em">LogOS</div>'
        '<div class="vt" style="position:absolute;left:0;right:0;top:930px;text-align:center;font-size:46px;color:rgba(255,255,255,.12)">README.md · #08 · Tareas programadas</div>')
MESA = M.mesa_html(AGUA)
SECC = [(0.0, '# Tareas programadas'), (10.95, '## 1. Zona horaria'), (19.6, '## Qué es'), (26.85, '## cron'), (34.95, '## systemd'),
        (56.75, '## Persistent'), (63.85, '## Reintentos'), (70.95, '## 2. Sin encimarse'), (80.15, '## 3. Entorno'), (92.55, '## Ojo'),
        (101.85, '## Tu turno'), (105.8, '✓ guardado')]
SECS = ''.join(jv(n, t, SECC[i + 1][0] if i + 1 < len(SECC) else None, extra='position:absolute;right:0;top:0;height:64px;display:flex;align-items:center;white-space:nowrap', tag='span') for i, (t, n) in enumerate(SECC))
ENCIMA = (f'<div class="barra"><span class="lg">{sprite("compu", 40)}LogOS</span><span style="font-weight:500">README.md · #08</span>'
          f'<span class="vt" style="margin-left:auto;font-size:40px;position:relative;width:400px;height:64px;color:#0a1f8f">{SECS}</span>'
          f'<span class="hr" style="margin-left:0;width:112px;text-align:right">{M.reloj_html()}</span></div>' + M.avisos_html() + M.cursor_html())

if __name__ == '__main__':
    todas = ([('mesa', 0.0, FIN, V.page('', MESA, FIN, S0=0.0, transparente=True).replace('background:transparent', f'background:{NOCHE}', 1))]
             + [(pid, a, b_, V.page(css, body, round(min(b_ + EXTRA, FIN) - a, 2), S0=a, transparente=True)) for pid, a, b_, body, css in PIEZAS]
             + [('encima', 0.0, FIN, V.page('', ENCIMA, FIN, S0=0.0, transparente=True))])
    lista, ovs = [], []
    for pid, a, b_, html in todas:
        path = f'{WORK}/{pid}.html'
        open(path, 'w').write(html)
        fin = round(min(b_ + EXTRA, FIN), 2)
        lista.append({'html': path, 'dur': round(fin - a, 2), 'out': f'{OUT}/{PRE}{pid}.webm'})
        ovs.append({'file': f'{REL}/{PRE}{pid}.webm', 'html': f'{REL}/_html/{pid}.html', 'start': a, 'end': fin, 'trimIn': 0, 'scale': 1, 'position': 'center'})
    json.dump(lista, open(f'{OUT}/lista.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(sorted(M.sfx, key=lambda s: s['t']), open(f'{OUT}/efectos.json', 'w'), indent=0)
    if os.environ.get('PREV'):
        os.makedirs(f'{OUT}/_prev', exist_ok=True)
        for pid, a, b_, body, css in PIEZAS:
            cuerpo = f'<div style="position:absolute;inset:0">{MESA}</div><div style="position:absolute;inset:0;z-index:15">{body}</div><div style="position:absolute;inset:0;z-index:98">{ENCIMA}</div>'
            open(f'{OUT}/_prev/{pid}.html', 'w').write(V.page(css, cuerpo, round(b_ - a, 2), S0=a, transparente=True))
    print(f'{len(todas)} piezas · {len(M.sfx)} efectos')
