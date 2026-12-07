"""El Readme #07 · Por qué tu IA te contesta distinto: temperatura, top-p y semilla — «Escritorio vivo» (plantilla v2 de readme-06).
Un solo cursor conduce el video; la «rifa» de palabras es el hilo: los boletos se juntan o se reparten con la temperatura, top-p
tira a la papelera las palabras menos probables y la semilla (un dado 3D) fija el sorteo. Cada tema cambia el tapiz.
Capas: mesa (tapiz + íconos) → una pieza por sección → encima (barra, avisos y cursor).
Tiempos = readme/07/voz/voz-editada.wav (111.42 s) + cola. Cada pieza dura 0.1 s más que su tramo (queda debajo de la siguiente).
Uso: python3 ejemplos/readme-07-escritorio-v2.py   (escribe HTML, lista.json, overlays.json y efectos.json en readme/07/escritorio-v2;
     PREV=1 escribe además _prev/<sección>.html con las tres capas juntas para revisar con foto.ts)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import escritorio as E
import escritorio_vivo as V
from escritorio import grande, progreso, N, ap
from escritorio_vivo import sprite, Mundo, Sec, on, tw, jv, solido, barra_h

OUT = os.path.expanduser('~/Documents/Videos/readme/07/escritorio-v2')
REL = 'readme/07/escritorio-v2'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 112.1
PRE = 'rme7v2-'
EXTRA = 0.1      # cada pieza 0.1 s más larga que su tramo (el render suelta la capa en su último cuadro)
PIEZAS = []
X, W = 40, 1000
VD, RJ, AZ, MO = '#14a046', '#d8262a', '#0a1f8f', '#7a2fbf'
TX, TV, TR, TA = '#e8e8e8', '#33ff66', '#ff5555', '#7fb0ff'   # sobre terminal negra
TEAL, NAR, LILA, VERDE, ROJO, NOCHE, MAR = '#0e7c7b', '#8a3a10', '#4b3fa0', '#0f5e3a', '#7a1414', '#101a3a', '#16357a'

# sprites propios de este video (solo se agregan al diccionario en memoria; el módulo no cambia)
V.SPR['dado'] = [" kkkkkkkkkkkkkk ", " kwwwwwwwwwwwwk ", " kwkkwwwwwwkkwk ", " kwkkwwwwwwkkwk ", " kwwwwwwwwwwwwk ", " kwwwwwwwwwwwwk ",
                 " kwwwwwkkwwwwwk ", " kwwwwwkkwwwwwk ", " kwwwwwwwwwwwwk ", " kwwwwwwwwwwwwk ", " kwkkwwwwwwkkwk ", " kwkkwwwwwwkkwk ",
                 " kwwwwwwwwwwwwk ", " kkkkkkkkkkkkkk ", "                ", "                "]
V.SPR['termo'] = ["      kkk       ", "     kwwwk  kk  ", "     kwwwk      ", "     kwrwk  kk  ", "     kwrwk      ", "     kwrwk  kk  ",
                  "     kwrwk      ", "     kwrwk  kk  ", "     kwrwk      ", "    kkrrrkk     ", "   krrrrrrrk    ", "   krrwrrrrk    ",
                  "   krrrrrrrk    ", "    krrrrrk     ", "     kkkkk      ", "                "]
V.SPR['boleto'] = ["                ", "                ", "                ", "kkkkkkkkkkkkkkkk", "kyyyyyykyyyyyyyk", "kyykkyykyykkkyyk",
                   "kyyyyyykyyyyyyyk", " kyyyyykyykkkyk ", " kyyyyykyyyyyyk ", "kyyyyyykyykkkyyk", "kyykkyykyyyyyyyk", "kyyyyyykyyyyyyyk",
                   "kkkkkkkkkkkkkkkk", "                ", "                ", "                "]

M = Mundo({'readme': (35, 1560, 'archivo', 'README.md'), 'chat': (240, 1560, 'robot', 'Chat IA'), 'term': (445, 1560, 'compu', 'Terminal'),
           'rifa': (650, 1560, 'boleto', 'Rifa.exe'), 'pap': (855, 1560, 'papelera', 'Papelera', 'papelera2')}, cursor0=(540, 1612), tapiz=TEAL)
Z = M.Z

# la rifa: «El cielo es…» (probabilidades ilustrativas)
PAL = [('azul', '#3d6fd6', 60), ('gris', '#828282', 20), ('nublado', '#0e7c7b', 10), ('rojo', '#d8262a', 6), ('verde', '#14a046', 4)]
NOMBRES = ['Nébula', 'Pixelo', 'Kodo', 'Nimbus', 'Brío']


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
    end = s.NX + E.COLA + EXTRA if s.NX < FIN else FIN
    PIEZAS.append((s.pid, s.S, round(min(end, FIN), 2), body, CSS))


def deslizador(keys, w=700, color=RJ):
    """Control deslizante: keys en px de la perilla [(0, x0), (t, x, dur)]."""
    return (f'<div style="position:relative;width:{w}px;height:70px"><div style="position:absolute;left:0;right:0;top:26px;height:18px;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #dfdfdf,inset 6px 6px 0 #0a0a0a"></div>'
            f'<div style="position:absolute;left:0;top:26px;height:18px;background:{color}"{tw(("width", keys, "px", 10))}></div>'
            f'<div class="kn"{tw(("left", keys, "px", 10))}></div></div>')


def boletos(fases, n=20, size=78, marca=None):
    """Rejilla de boletos que cambian de dueño: fases = [(t, [cuántos por palabra])] (la primera con t=0)."""
    html = ''
    for i in range(n):
        ints = []
        for j, (t, cuenta) in enumerate(fases):
            fin = fases[j + 1][0] if j + 1 < len(fases) else None
            acu, k = 0, 4
            for kk, c in enumerate(cuenta):
                acu += c
                if i < acu:
                    k = kk
                    break
            ints.append((t, fin, f'c{k}'))
        if marca and i < fases[0][1][0]:
            ints.append((marca[0], marca[1], 'ou'))
        html += f'<i class="tq"{on(*ints)} style="width:{size}px;height:{round(size * .62)}px"></i>'
    return f'<div class="tqs">{html}</div>'


def leyenda(cuentas=None, size=36):
    return '<div style="display:flex;flex-wrap:wrap;gap:6px 22px;margin-top:10px">' + ''.join(
        f'<span class="vt" style="display:flex;align-items:center;gap:8px;font-size:{round(size * 1.3)}px"><i style="display:block;width:30px;height:30px;background:{c};box-shadow:3px 3px 0 #0a0a0a"></i>{p}</span>'
        for p, c, _ in PAL) + '</div>'


def fila_prob(p, c, v, t, extra_on='', w=560):
    return (f'<div class="pr"{extra_on}><div class="pw" style="color:{c}">{p}</div>{barra_h([(0, 0), (t, round(v / 60 * w), .5)], c)}'
            f'<div class="pv">{N([(0, 0), (t, v, .5)], f="p")}</div></div>')


CSS = """
.sello{display:inline-block;padding:6px 18px;border:6px solid #d8262a;color:#d8262a;font-family:'Jersey 15';font-weight:700;font-size:120px;transform:rotate(-8deg);background:rgba(255,255,255,.9)}
.kn{position:absolute;top:0;width:40px;height:70px;margin-left:-20px;background:#c3c3c3;box-shadow:inset -3px -3px 0 #0a0a0a,inset 3px 3px 0 #fff,inset -6px -6px 0 #828282}
.tqs{display:flex;flex-wrap:wrap;gap:12px;justify-content:center}
.tq{display:block;box-shadow:inset -4px -4px 0 rgba(0,0,0,.35),0 0 0 4px #0a0a0a;position:relative}
.tq:after{content:'';position:absolute;left:12%;right:12%;top:46%;height:4px;background:rgba(255,255,255,.55)}
.tq.c0{background:#3d6fd6}.tq.c1{background:#828282}.tq.c2{background:#0e7c7b}.tq.c3{background:#d8262a}.tq.c4{background:#14a046}
.tq.ou{box-shadow:inset -4px -4px 0 rgba(0,0,0,.35),0 0 0 4px #0a0a0a,0 0 0 9px #ffd400;transform:translateY(-6px)}
.pr{display:flex;align-items:center;gap:18px;margin:8px 0;padding:2px 8px}.pr .pw{width:230px;font-weight:700;font-size:62px;line-height:1}
.pr .pv{font-weight:700;font-size:56px;width:120px;text-align:right}
.pr.hl{background:#0a1f8f}.pr.hl .pw,.pr.hl .pv{color:#fff!important}
.pr.dim{opacity:.25}
.res{display:flex;align-items:center;gap:20px;font-family:VT323;font-size:58px;line-height:1.12;color:#e8e8e8}
.res b{color:#7fb0ff;font-weight:400;width:170px;flex:none;white-space:nowrap}
.ok{background:#14a046;color:#fff!important;padding:0 10px}
.cel{display:flex;flex-direction:column;align-items:center;font-weight:700;font-size:64px;line-height:1}
.chk{display:flex;align-items:center;gap:18px;margin:4px 0}.chk>i{display:block;width:50px;height:50px;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #dfdfdf,inset 6px 6px 0 #0a0a0a;flex:none;position:relative}
.chk>i b{position:absolute;left:6px;top:-12px;font-size:60px;color:#14a046}
.cmp{display:flex;align-items:center;gap:14px;margin:6px 0;font-weight:700;font-size:58px;line-height:1}
.cmp i{display:block;width:48px;height:48px;box-shadow:3px 3px 0 #0a0a0a}
.ta{display:block;height:34px;margin:12px 0;background:#0a0a0a}
.lock{outline:6px solid #14a046;outline-offset:4px}
.fila{display:flex;align-items:center;gap:20px;padding:8px 16px;font-weight:700;font-size:72px;line-height:1.05}
.fila.hl{background:#0a1f8f;color:#fff!important}.fila.hl *{color:#fff!important}
.rad{width:44px;height:44px;border-radius:50%;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #dfdfdf;position:relative;flex:none}
.hl .rad:after{content:'';position:absolute;left:12px;top:12px;width:20px;height:20px;border-radius:50%;background:#0a0a0a}
.seg{height:100%;display:block;flex:none;box-shadow:inset -3px 0 0 #0a0a0a}
"""

# ───────────────────────── 0:00 · Le pregunté lo mismo 5 veces a mi IA y me contestó 5 cosas diferentes · y no está fallando
s = Sec(M, 's0-gancho', 0.0, 7.45); A = s.A
tit(s, [(['La *misma*', 'pregunta, 5 veces'], .15, 3.7), (['¿5 respuestas', '_distintas_?'], 3.73, 5.62), (['Y no está', '*fallando*'], 5.66, None)], .05, 'gancho.txt')
T_P = [.95, 1.3, 1.65, 2.04, 2.45]
T_R = [3.0, 3.3, 3.6, 3.9, 4.2]
FILAS = ''
for i in range(5):
    FILAS += (ap(f'<div class="res"><b>#{i + 1} &gt;</b><span style="color:{TX}">nombre para mi app</span></div>', A, T_P[i])
              + ap(f'<div class="res" style="padding-left:190px;color:{TV}">› {NOMBRES[i]}</div>', A, T_R[i]))
    Z(T_P[i], 'teclas', .25); Z(T_R[i], 'blip')
s.win(X, 440, W, 760, 'Chat IA — misma pregunta', FILAS, icono='robot', cu='negro', app='chat').abre(.3, clic=True)
CUENTA = (f'<div style="display:flex;align-items:center;justify-content:space-between">{vt("respuestas distintas", 46)}'
          f'<div style="font-weight:700;font-size:120px;line-height:1;color:{RJ}">{N([(0, 0), (3.73, 5, .8)])}</div></div>')
s.win(X, 1218, W, 250, 'Comparar respuestas', CUENTA, icono='lupa', cu='gris').abre(3.5, desde=(540, 1340))
Z(3.73, 'sube', .8)
s.mas(dialogo(X + 60, 860, W - 120, 'info', 'Diagnóstico: <b>sin errores</b>.<br>Funciona como debe.', A, 5.66, sale=7.45, titulo='LogOS', z=60, pulsa=6.9, desde=(540, 1000)))
M.ir(1.0, 700, 600, 'f', 0, .5); M.ir(4.6, 700, 1330, 'f', 0, .5); M.ir(6.9, 500, 1060, 'f', 1, .5)
cierra(s, clic=False)

# ───────────────────────── 0:07 · tres cosas que deciden qué tanto cambia la respuesta
s = Sec(M, 's1-tres', 7.45, 12.15); A = s.A
tit(s, [(['*3* cosas', 'que _deciden_'], 7.65, 9.6), (['¿Qué tanto', '_cambia_?'], 9.66, None)], 7.5, 'tres-cosas.txt')
CTL = ''
for i, t_ in enumerate((8.44, 8.6, 8.76)):
    wig = [(0, 80), (t_ + .1, 80 + 120 * (i + 1), .4), (10.28 + i * .1, 640 - 150 * i, .5)]
    CTL += jv(f'<div style="display:flex;align-items:center;gap:24px;margin:18px 0"><div style="font-weight:700;font-size:90px;width:60px;color:{RJ}">{i + 1}</div>'
              f'<div><div class="vt" style="font-size:52px">control {i + 1} · ???</div>{deslizador(wig, 720)}</div></div>', t_)
    Z(t_, 'pop'); Z(10.28 + i * .1, 'tic_suave')
s.win(X, 440, W, 680, 'Panel de control — respuesta', CTL, icono='chip', cu='gris').abre(8.2, desde=(540, 700))
s.win(X, 1138, W, 360, 'Respuesta', vt('› ' + teclea('Nébula', A, 10.4, .3), 60, TV) + ap(vt('› ' + 'Kodo', 60, TV), A, 10.9) + ap(vt('› ' + 'Brío', 60, TV), A, 11.3),
      icono='robot', cu='negro', app='chat').abre(10.0, desde='chat')
Z(10.9, 'blip'); Z(11.3, 'blip')
M.ir(10.25, 300, 700, 'a', 0, .4); M.ir(10.9, 600, 870, 'f', 0, .5)
cierra(s)

# ───────────────────────── 0:12 · 1. la temperatura · en 0 casi igual las 5 veces; en 1.2 todas distintas
s = Sec(M, 's2-temp', 12.15, 20.2); A = s.A
M.tapiz(12.2, NAR)
tit(s, [(['*1.* La', '_temperatura_'], 12.35, 14.05), (['En *0* vs', 'en *1.2*'], 14.08, None)], 12.25, 'temperatura.txt')
IZQ = ''.join(ap(vt(f'› {"Nébula" if i < 4 else "Nébula App"}', 50, TV), A, 14.6 + i * .3) for i in range(5))
DER = ''.join(ap(vt(f'› {n}', 50, TV), A, 17.55 + i * .3) for i, n in enumerate(NOMBRES))
for i in range(5):
    Z(14.6 + i * .3, 'blip'); Z(17.55 + i * .3, 'blip')
EXP = (f'<div style="display:flex;gap:30px;height:100%"><div style="flex:1;background:#0a0a0a;padding:14px 20px;position:relative">{vt("temp 0", 50, TA)}{IZQ}'
       + jv(vt('casi igual', 52, '#fff', 'background:#14a046;padding:0 12px;display:inline-block;margin-top:10px'), 15.49) + '</div>'
       f'<div style="flex:1;background:#0a0a0a;padding:14px 20px;position:relative">{vt("temp 1.2", 50, TR)}{DER}'
       + jv(vt('distintas', 52, '#fff', f'background:{RJ};padding:0 12px;display:inline-block;margin-top:10px'), 19.17) + '</div></div>')
s.win(X, 440, W, 660, 'Experimento — 5 intentos', EXP, icono='lupa', cu='gris', app='chat').abre(14.3, desde='chat')
Z(15.49, 'palomita'); Z(19.17, 'golpe')
TEMP = (f'<div style="display:flex;align-items:center;gap:26px">{sprite("termo", 150)}<div style="flex:1">'
        f'<div style="display:flex;justify-content:space-between;align-items:baseline">{vt("temperatura", 50)}<div style="font-weight:700;font-size:110px;line-height:1;color:{RJ}">{jv("0", 0, 17.08, tag="span")}{jv(N([(0, 0), (17.08, 1.2, .9)], f="1"), 17.08, tag="span")}</div></div>'
        f'{deslizador([(0, 0), (17.08, 600, .9)], 680)}</div></div>')
s.win(X, 1118, W, 380, 'Temperatura', TEMP, icono='termo', cu='gris').abre(13.1, desde=(540, 1300))
Z(17.08, 'sube', .9)
M.ir(14.0, 140, 1270, 'a', 0, .5); M.ir(17.08, 140, 1270, 'a', 0, 0); M.ir(17.98, 740, 1270, 'a', 0, .9); M.ir(18.6, 860, 980, 'f', 0, .5)
cierra(s)

# ───────────────────────── 0:20 · ¿por qué pasa? calcula qué tan probable es cada palabra, luego la sortea · como una rifa
s = Sec(M, 's3-sorteo', 20.2, 34.85); A = s.A
tit(s, [(['¿Y por qué', '*pasa*?'], 20.35, 22.3), (['No *escoge*', 'directo…'], 22.37, 24.8), (['Calcula', '_probabilidades_'], 24.87, 27.95),
        (['…y luego', '*sortea*'], 28.0, 29.2), (['Como una', '_rifa_'], 29.25, None)], 20.25, 'por-que.txt')
GIRO = [28.03 + i * .11 for i in range(9)]
PROBS = ''
for k, (p, c, v) in enumerate(PAL):
    hls = [(g, g + .11, 'hl') for j, g in enumerate(GIRO[:-1]) if j % 5 == k] + ([(GIRO[-1], 34.85, 'hl')] if k == 0 else [])
    PROBS += ap(fila_prob(p, c, v, 25.0 + k * .25, on(*hls) if hls else ''), A, 24.95 + k * .25)
    Z(24.95 + k * .25, 'pop')
for g in GIRO[:-1]:
    Z(g, 'tic_suave')
Z(GIRO[-1], 'palomita')
FRASE = (f'<div style="font-weight:700;font-size:80px;line-height:1;margin-bottom:12px">{teclea("El cielo es", A, 22.4, .45)} '
         f'<span style="display:inline-block;min-width:200px;border-bottom:8px solid #0a0a0a;color:#3d6fd6">{jv("azul", GIRO[-1], tag="span")}</span></div>')
s.win(X, 440, W, 640, 'Chat IA — la siguiente palabra', FRASE + vt('¿qué tan probable es cada una?', 40, '#555') + PROBS
      + ap(vt('(ilustrativo)', 34, '#777', 'position:absolute;right:24px;top:14px'), A, 26.5), icono='robot', cu='gris', app='chat').abre(21.2, clic=True)
RIFA = (boletos([(0, [12, 4, 2, 1, 1])], 20, 76, marca=(31.88, 34.85)) + leyenda()
        + jv(f'<div style="display:flex;align-items:center;justify-content:center;gap:16px;margin-top:12px"><span class="vt" style="font-size:52px">azul:</span>'
             f'<b style="font-size:84px;line-height:1;color:#3d6fd6">12 boletos</b><span class="vt" style="font-size:52px">de 20</span></div>', 33.09))
s.win(X, 1098, W, 420, 'Rifa.exe', RIFA, icono='boleto', cu='gris', app='rifa').abre(29.6, clic=True)
s.mas(ap('<span class="sello" style="font-size:80px;border-color:#14a046;color:#14a046">MÁS CHANCES</span>', A, 33.86, sale=34.85, extra='position:absolute;left:530px;top:900px;z-index:80'))
Z(31.88, 'marca'); Z(33.09, 'sube', .4); Z(33.86, 'golpe')
M.ir(25.0, 820, 820, 'f', 0, .5); M.ir(28.0, 820, 820, 'e', 0, .1); M.ir(29.2, 820, 820, 'f', 0, .1)
cierra(s)

# ───────────────────────── 0:35 · temperatura baja: casi siempre gana la favorita; alta: los boletos se reparten · por eso cambia
s = Sec(M, 's4-reparte', 34.85, 43.85); A = s.A
tit(s, [(['Temperatura', '*baja*'], 34.99, 38.08), (['Temperatura', '_alta_'], 38.11, 41.6), (['Por *eso*', '_cambia_'], 41.66, None)], 34.9, 'rifa.txt')
FASES = [(0, [12, 4, 2, 1, 1]), (35.89, [19, 1, 0, 0, 0]), (39.13, [6, 5, 4, 3, 2])]
RIFA = (boletos(FASES, 20, 150) + leyenda(size=40)
        + jv(vt('casi siempre gana la favorita', 46, '#3d6fd6', 'text-align:center;margin-top:10px;font-weight:700'), 36.39, 39.13)
        + jv(vt('los boletos se reparten', 46, RJ, 'text-align:center;margin-top:10px'), 40.38))
for i in range(20):
    Z(35.89 + (i % 6) * .05, 'tic_suave') if i < 6 else None
    Z(39.13 + (i % 6) * .05, 'tic_suave') if i < 6 else None
s.win(X, 440, W, 720, 'Rifa.exe — 20 boletos', RIFA, icono='boleto', cu='gris', app='rifa').abre(35.1, desde='rifa')
TEMP = (f'<div style="display:flex;align-items:center;gap:26px">{sprite("termo", 130)}<div style="flex:1">'
        f'<div style="display:flex;justify-content:space-between;align-items:baseline">{vt("temperatura", 50)}<div style="font-weight:700;font-size:100px;line-height:1;color:{RJ}">'
        f'{jv("baja", 35.89, 39.13, tag="span")}{jv("alta", 39.13, tag="span")}</div></div>{deslizador([(0, 340), (35.89, 60, .5), (39.13, 640, .6)], 700)}</div></div>')
tw_ = s.win(X, 1178, W, 330, 'Temperatura', TEMP, icono='termo', cu='gris').abre(35.3, desde=(540, 1300))
M.ir(35.6, 160 + 340 + 20, 1320, 'a', 0, .4); M.ir(36.4, 160 + 60 + 20, 1320, 'a', 0, .5); M.ir(38.7, 160 + 60 + 20, 1320, 'a', 0, .3); M.ir(39.73, 160 + 640 + 20, 1320, 'a', 0, .6)
M.ir(40.5, 860, 1100, 'f', 0, .4)
tw_.cierra(41.4, clic=True)
SAL = ''.join(ap(f'<div class="res"><b style="width:250px">sorteo {i + 1}</b><span style="color:{PAL[k][1] if k else TA}">› el cielo es {PAL[k][0]}</span></div>', A, 41.95 + i * .3) for i, k in enumerate((0, 2, 1)))
for i in range(3):
    Z(41.95 + i * .3, 'blip')
s.win(X, 1178, W, 330, 'Chat IA — 3 respuestas', SAL, icono='robot', cu='negro', app='chat').abre(41.55, desde='chat')
cierra(s)

# ───────────────────────── 0:44 · en Ollama: /set parameter temperature, y ahí le asignas el número
s = Sec(M, 's5-ollama', 43.85, 50.95); A = s.A
M.tapiz(43.9, NOCHE)
tit(s, [(['En', '*Ollama*'], 44.0, 48.8), (['Le asignas', 'el _número_'], 48.87, None)], 43.95, 'ollama.txt')
TER = (vt('$ ollama run tu-modelo', 50, TX) + ap(vt('&gt;&gt;&gt; ' + teclea('/set parameter temperature', A, 45.81, 1.3), 50, TX), A, 45.7)
       + ap(vt('<span style="color:#ffd400;background:#3a3a3a;padding:0 10px">' + teclea(' 0', A, 49.3, .2) + '</span>', 64, TX, 'margin-left:60px;margin-top:6px'), A, 49.25)
       + ap(vt("Set parameter 'temperature' to '0'", 46, TV, 'margin-top:14px'), A, 50.1))
s.win(X, 440, W, 520, 'Terminal — ollama', TER, icono='compu', cu='negro', app='term').abre(44.6, clic=True)
Z(50.1, 'palomita')
NUM = (f'<div style="display:flex;align-items:center;gap:30px">{sprite("termo", 130)}<div><div class="vt" style="font-size:52px">temperature</div>'
       f'<div style="display:flex;align-items:center;gap:20px"><div style="width:240px;height:110px;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset 6px 6px 0 #0a0a0a;font-weight:700;font-size:100px;line-height:110px;text-align:center"'
       f'{on((49.94, None, "lock"))}>{jv("0", 49.4, tag="span")}</div>{jv(vt("← el número", 56, RJ), 49.94)}</div></div></div>')
s.win(X, 978, W, 330, 'Parámetro', NUM, icono='chip', cu='gris').abre(48.9, desde=(540, 1100))
Z(49.94, 'marca')
M.ir(46.0, 780, 760, 'f', 0, .5); M.ir(49.3, 220, 1180, 'f', 1, .5)
cierra(s)

# ───────────────────────── 0:51 · 2. top-p: saca de la rifa las palabras menos probables
s = Sec(M, 's6-topp', 50.95, 56.5); A = s.A
M.tapiz(51.0, LILA)
tit(s, [(['*2.* Top-p'], 51.18, 53.2), (['Fuera las', '_menos probables_'], 53.26, None)], 51.05, 'top-p.txt')
T_OUT = {'rojo': 54.35, 'verde': 55.0}
LIS = ''
for k, (p, c, v) in enumerate(PAL):
    t_o = T_OUT.get(p)
    row = fila_prob(p, c, v, 51.4 + k * .1)
    LIS += jv(row, 0, t_o - .55) if t_o else row
LIS += jv(vt('quedan las más probables ✓', 48, VD, 'margin-top:10px;font-weight:700'), 55.55)
s.win(X, 440, W, 620, 'Rifa.exe — top-p', LIS, icono='boleto', cu='gris', app='rifa').abre(51.4, clic=True)
px, py = M.centro('pap')
for p, t_o in T_OUT.items():
    k = [q[0] for q in PAL].index(p)
    y0 = 528 + k * 75
    s.mas(f'<div class="jv" style="position:absolute;z-index:70"{on((t_o - .55, t_o + .05, "vis"))}{tw(("left", [(0, 120), (t_o, px - 120, .55)], "px", 14), ("top", [(0, y0), (t_o, py - 40, .55)], "px", 14))}>'
          f'<span class="vt" style="font-size:56px;background:#0a1f8f;color:#fff;padding:0 12px;box-shadow:4px 4px 0 #0a0a0a">{p}</span></div>')
    M.ir(t_o - .55, 150, y0 + 30, 'a', 0, .35); M.ir(t_o, px, py, 'a', 0, .55); Z(t_o, 'cae')
M.alt['pap'].append((54.35, 112.1)); M.sel['pap'].append((54.3, 55.1))
SUMA = (f'<div style="position:relative;height:90px;display:flex;box-shadow:0 0 0 4px #0a0a0a">'
        + ''.join(f'<i class="seg" style="width:{v}%;background:{c}"{on((54.35 if p == "rojo" else 55.0, None, "dim")) if p in T_OUT else ""}></i>' for p, c, v in PAL)
        + f'<i style="position:absolute;left:90%;top:-18px;width:8px;height:126px;background:#ffd400;box-shadow:0 0 0 3px #0a0a0a"></i></div>'
        f'<div style="display:flex;justify-content:space-between;margin-top:16px">{vt("se quedan: 90 %", 46, VD)}{vt("fuera", 46, RJ)}</div>'
        + vt('(top-p 0.9, ejemplo)', 34, '#555', 'margin-top:4px'))
s.win(X, 1078, W, 360, 'Suma de probabilidades', SUMA, icono='lupa', cu='gris').abre(52.6, desde=(540, 1250))
cierra(s)

# ───────────────────────── 0:57 · 3. la semilla o seed: si la fijas, el sorteo sale igual · yo la fijé: 5 veces, idénticas
s = Sec(M, 's7-seed', 56.5, 70.8); A = s.A
M.tapiz(56.55, VERDE)
tit(s, [(['*3.* La', '_semilla_ (seed)'], 56.68, 60.1), (['Fíjala: sale', '_igual_'], 60.17, 63.55), (['5 veces:', '*idénticas*'], 63.61, None)], 56.6, 'seed.txt')
DADO = (f'<div style="display:flex;align-items:center;gap:34px"><div style="position:relative;width:250px;height:250px">'
        + solido('cubo', '#ffffff', 250, 84, 2.2) + '</div>'
        f'<div><div class="vt" style="font-size:52px">seed</div><div style="display:flex;align-items:center;gap:18px">'
        f'<div style="width:260px;height:110px;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset 6px 6px 0 #0a0a0a;font-weight:700;font-size:96px;line-height:110px;text-align:center"{on((60.41, None, "lock"))}>'
        f'{teclea("42", A, 59.3, .3)}</div>{jv(sprite("candado", 110), 60.41)}</div>'
        + ap(vt('(número de ejemplo)', 34, '#555', 'margin-top:8px'), A, 59.6) + '</div></div>')
s.win(X, 440, W, 430, 'Ajustes — semilla', DADO, icono='dado', cu='gris').abre(57.3, desde=(540, 650))
Z(60.41, 'llave')
FIJO = (f'<div style="display:flex;align-items:center;gap:16px;margin-bottom:8px">{vt("sorteo con seed 42 →", 46, TA)}{jv(vt("azul", 50, "#fff", "background:#3d6fd6;padding:0 12px"), 61.18)}'
        f'{jv(vt("azul", 50, "#fff", "background:#3d6fd6;padding:0 12px"), 61.74)}{jv(vt("azul", 50, "#fff", "background:#3d6fd6;padding:0 12px"), 62.08)}</div>')
for t_ in (61.18, 61.74, 62.08):
    Z(t_, 'blip')
REP = ''.join(ap(f'<div class="res"><b>#{i + 1} &gt;</b><span style="color:{TX};width:330px">misma pregunta</span>'
                 f'<span{on((68.29, None, "ok"))} style="color:{TV}">› Nébula</span>{jv("<span style=color:#33ff66>✓</span>", 68.29 + i * .12, tag="span")}</div>', A, 64.6 + i * .3) for i in range(5))
for i in range(5):
    Z(64.6 + i * .3, 'teclas', .2); Z(68.29 + i * .12, 'tic_suave')
s.win(X, 888, W, 620, 'Chat IA — seed fija', '<div style="padding:4px 4px">' + FIJO + REP + '</div>', icono='robot', cu='negro', app='chat').abre(60.6, desde='chat')
s.mas(ap('<span class="sello" style="font-size:110px;border-color:#14a046;color:#14a046">IDÉNTICAS</span>', A, 68.9, sale=70.8, extra='position:absolute;left:330px;top:1405px;z-index:80'))
Z(68.9, 'golpe')
M.ir(59.2, 520, 640, 'f', 1, .5); M.ir(60.41, 790, 640, 'f', 1, .5); M.ir(63.0, 860, 1000, 'f', 0, .5)
cierra(s)

# ───────────────────────── 1:11 · gracias a este sorteo parece que nerfearon a tu modelo: da la sensación de que lo hicieron más tonto
s = Sec(M, 's8-nerf', 70.8, 78.6); A = s.A
M.tapiz(70.85, ROJO)
tit(s, [(['Gracias a', 'este _sorteo_…'], 70.96, 73.5), (['¿Lo', '*nerfearon*?'], 73.55, 75.45), (['¿Más', '_tonto_?'], 75.5, None)], 70.9, 'nerf.txt')
MOD = (f'<div style="display:flex;align-items:center;gap:30px">{solido("icosa", "#b8a2ff", 280, 90, .9)}<div style="flex:1">{vt("tu modelo", 52)}'
       f'<div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:10px">{vt("qué tan listo se siente", 40, "#555")}'
       f'<div style="font-weight:700;font-size:96px;line-height:1;color:{RJ}">{N([(0, 100), (75.97, 55, 1.6)], f="p")}</div></div>'
       f'{progreso([(0, 100), (75.97, 55, 1.6)], color=RJ)}</div></div>')
s.win(X, 440, W, 420, 'Tu modelo', MOD, icono='robot', cu='gris', app='chat').abre(71.6, clic=True)
Z(75.97, 'cae')
s.mas(ap('<span class="sello" style="font-size:150px">¿NERF?</span>', A, 73.73, sale=78.6, extra='position:absolute;left:340px;top:900px;z-index:80'))
Z(73.73, 'golpe')
s.mas(dialogo(X, 1140, W, 'alerta', 'Da la <b>sensación</b> de que lo hicieron <b>más tonto</b>.', A, 76.0, sale=78.6, titulo='¿Lo nerfearon?', sacude=True, z=60, desde=(540, 1250)))
M.ir(73.0, 520, 640, 'f', 0, .5); M.ir(76.6, 520, 1300, 'f', 0, .5)
cierra(s, clic=False)

# ───────────────────────── 1:19 · a veces el modelo es el mismo; la empresa cambia el sorteo, las instrucciones escondidas, cuánto piensa
s = Sec(M, 's9-mismo', 78.6, 89.7); A = s.A
M.tapiz(78.65, MAR)
tit(s, [(['El modelo', 'es el *mismo*'], 78.77, 81.25), (['Cambia', 'el _sorteo_…'], 81.31, 84.58), (['…y lo que', '*no ves*'], 84.63, None)], 78.7, 'mismo.txt')
IGUAL = ('<div style="display:flex;align-items:center;justify-content:space-around">'
         f'<div class="cel">{solido("icosa", "#b8a2ff", 220, 74, .9)}<span style="margin-top:8px">ayer</span></div>'
         + jv('<div style="font-weight:700;font-size:150px;color:#14a046">=</div>', 79.57)
         + jv(f'<div class="cel">{solido("icosa", "#b8a2ff", 220, 74, .9)}<span style="margin-top:8px">hoy</span></div>', 79.27)
         + '</div>' + jv(vt('mismo modelo ✓', 52, VD, 'text-align:center;font-weight:700'), 80.5))
s.win(X, 440, W, 440, 'Modelo — ayer vs hoy', IGUAL, icono='robot', cu='gris').abre(78.9, desde=(540, 650))
Z(79.27, 'pop'); Z(79.57, 'marca'); Z(80.5, 'palomita')
OCULTO = ('<div class="vt" style="font-size:44px;color:#555;margin-bottom:6px">lo que la empresa puede cambiar</div>'
          + ap(f'<div style="display:flex;align-items:center;gap:20px;margin:8px 0">{sprite("boleto", 90)}<div style="flex:1">{vt("el sorteo", 50)}'
               f'{deslizador([(0, 200), (82.67, 520, .5), (83.33, 360, .4)], 700, NAR)}</div></div>', A, 81.9)
          + ap(f'<div style="display:flex;align-items:center;gap:20px;margin:8px 0">{sprite("archivo", 90)}<div style="flex:1">{vt("instrucciones escondidas", 50)}'
               + ''.join(f'<i class="ta" style="width:{w_}px"></i>' for w_ in (700, 560, 640)) + '</div></div>', A, 84.76)
          + ap(f'<div style="display:flex;align-items:center;gap:20px;margin:8px 0">{sprite("reloj", 90)}<div style="flex:1">{vt("cuánto piensa antes de contestar", 46)}'
               f'{progreso([(0, 80), (87.01, 35, .8)], color=MO)}</div></div>', A, 86.73))
s.win(X, 880, W, 660, 'Ajustes de la empresa — ocultos', OCULTO, icono='candado', cu='gris').abre(81.44, desde=(540, 1100))
Z(81.9, 'pop'); Z(82.67, 'tic_suave'); Z(84.76, 'pop'); Z(86.73, 'pop'); Z(87.01, 'cae')
M.ir(82.67, 160 + 200 + 20, 1070, 'a', 0, .4); M.ir(83.17, 160 + 520 + 20, 1070, 'a', 0, .5); M.ir(83.73, 160 + 360 + 20, 1070, 'a', 0, .4); M.ir(84.4, 880, 1200, 'f', 0, .5)
cierra(s)

# ───────────────────────── 1:30 · con pocas pruebas es muy fácil confundir la suerte con un cambio real
s = Sec(M, 's10-pruebas', 89.7, 93.95); A = s.A
M.tapiz(89.75, '#3a3a3a')
tit(s, [(['¿Suerte o', '*cambio real*?'], 89.83, None)], 89.75, 'pruebas.txt')
POCAS = ('<div style="display:flex;gap:14px;justify-content:center;margin:10px 0">' + ''.join(jv(f'<i style="display:block;width:120px;height:120px;background:{RJ};box-shadow:4px 4px 0 #0a0a0a"></i>', 90.4 + i * .2) for i in range(2)) + '</div>'
         + jv(vt('«¡lo hicieron más tonto!»', 48, RJ, 'text-align:center'), 91.0))
s.win(X, 440, 420, 520, 'Pocas pruebas', POCAS, icono='lupa', cu='gris').abre(90.0, desde=(250, 700))
MUCHAS = ('<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:10px">'
          + ''.join(jv(f'<i style="display:block;height:56px;background:{RJ if i in (3, 11, 17, 22) else VD};box-shadow:3px 3px 0 #0a0a0a"></i>', 91.4 + i * .03) for i in range(24)) + '</div>'
          + jv(vt('era suerte', 52, VD, 'text-align:center;margin-top:12px;font-weight:700'), 92.05))
s.win(480, 440, 560, 520, 'Muchas pruebas', MUCHAS, icono='lupa', cu='gris').abre(91.2, desde=(760, 700))
for i in range(2):
    Z(90.4 + i * .2, 'blip')
Z(91.4, 'teclas', .7); Z(92.05, 'palomita')
s.mas(dialogo(X, 1000, W, 'info', 'Con pocas pruebas, la <b>suerte</b> parece un <b>cambio real</b>.', A, 92.5, sale=93.95, titulo='LogOS', z=60, desde=(540, 1100)))
M.ir(91.0, 250, 900, 'f', 0, .5); M.ir(92.2, 760, 900, 'f', 0, .5)
cierra(s)

# ───────────────────────── 1:34 · ojo: temperatura 0 no garantiza la misma respuesta en las APIs grandes · para comparar, repite la pregunta
s = Sec(M, 's11-ojo', 93.95, 103.8); A = s.A
M.tapiz(94.0, NAR)
tit(s, [(['*Ojo:*', 'temperatura 0'], 94.11, 95.95), (['No _garantiza_', 'lo mismo'], 95.98, 99.4), (['Para comparar:', '*repite*'], 99.44, None)], 94.05, 'ojo.txt')
API = (vt('POST /api — temperature: 0', 46, TA)
       + ap(f'<div class="res"><b>#1</b><span style="color:{TV}">› Nébula</span></div>', A, 96.6)
       + ap(f'<div class="res"><b>#2</b><span style="color:{TV}">› Nébula Studio</span></div>', A, 97.0)
       + jv(vt('✗ no salió igual', 52, TR, 'margin-top:8px'), 97.21))
s.win(X, 440, W, 470, 'API grande — temperatura 0', API, icono='mundo', cu='negro').abre(95.2, desde=(540, 650))
Z(96.6, 'blip'); Z(97.0, 'blip'); Z(97.21, 'error')
s.mas(dialogo(X, 928, W, 'alerta', 'En las <b>APIs grandes</b>, temperatura 0 <b>no garantiza</b> la misma respuesta.', A, 98.27, sale=99.85, titulo='Ojo', z=60, son=True))
REPITE = ''.join(ap(f'<div class="chk"><i>{jv("<b>✓</b>", 101.3 + i * .2, tag="span")}</i>{vt(f"misma pregunta · intento {i + 1}", 46)}</div>', A, 100.87 + i * .12) for i in range(5))
for i in range(5):
    Z(101.3 + i * .2, 'palomita' if i == 4 else 'tic_suave')
s.win(X, 928, W, 560, 'Antes de comparar — repite', REPITE + jv(vt('varias veces ✓', 52, VD, 'margin-top:6px;font-weight:700'), 102.5), icono='archivo', app='readme').abre(99.95, desde='readme')
M.ir(98.9, 500, 1180, 'f', 1, .5); Z(98.9, 'clic'); M.ir(101.3, 140, 1040, 'f', 0, .4); M.ir(102.4, 140, 1460, 'f', 0, 1.0)
cierra(s)

# ───────────────────────── 1:44 · cuéntame: ¿ya te pasó que tu IA te contesta distinto y sentiste que se volvió más tonta?
s = Sec(M, 's12-turno', 103.8, 109.2); A = s.A
M.tapiz(103.85, TEAL)
PREG = f'<div style="display:flex;gap:24px;align-items:flex-start">{sprite("info", 100)}{grande(["¿Tu IA te", "contesta *distinto*?"], A, 104.75, size=90)}</div>'
s.win(X, 96, W, 330, 'Pregunta', PREG, icono='info', cu='gris', app='readme').abre(104.0, desde='readme')
T_E = [(106.6, 0), (107.2, 1), (107.9, 2), (108.5, 0)]
ints = {i: [] for i in range(3)}
for j, (t_, i) in enumerate(T_E):
    ints[i].append((t_, T_E[j + 1][0] if j + 1 < len(T_E) else None, 'hl'))
    M.ir(t_, 130, 640 + i * 150, 'm', 0, .3)
OPC = ['Sí, me pasó', 'Se volvió más tonta', 'Nunca']
ENC = ''.join(f'<div class="fila"{on(*ints[i])}><span class="rad"></span>{o}</div>' for i, o in enumerate(OPC))
s.win(X, 460, W, 560, 'Encuesta — elige uno', ENC, icono='robot', cu='gris', app='chat').abre(105.2, desde='chat')
s.mas(jv('<div class="ps" style="font-size:56px;font-weight:700;color:#fff;text-shadow:4px 4px 0 #000">cuéntame en los comentarios ↓</div>', 104.1, 109.2, extra='position:absolute;left:120px;top:1150px'))
cierra(s, clic=False)

# ───────────────────────── cierre
s = Sec(M, 's13-cierre', 109.2, FIN); A = s.A
M.tapiz(109.25, NOCHE)
s.win(X, 96, W, 420, 'README.md', grande(['Nos vemos en', 'un próximo', '*README*'], A, 109.4, size=90), icono='archivo', app='readme').abre(109.3, desde='readme')
RECAP = '<div style="display:flex;justify-content:space-between">' + ''.join(
    jv(f'<div class="cel" style="font-size:56px">{sprite(sp, 150)}<span style="margin-top:10px">{n}</span></div>', 109.6 + i * .12)
    for i, (sp, n) in enumerate((('termo', 'temperatura'), ('papelera', 'top-p'), ('dado', 'semilla')))) + '</div>'
s.win(X, 900, W, 400, '3 cosas — README.md', RECAP, icono='carpeta', cu='gris').abre(109.5, desde=(540, 1100))
for i in range(3):
    Z(109.6 + i * .12, 'pop')
s.mas(dialogo(110, 540, 860, 'info', '¿Guardar los cambios en <b>README.md</b>?', A, 110.3, botones=('Guardar', 'No'), pulsa=110.95, sale=111.1, titulo='⌘S', desde=(540, 640))
      + E.ventana(110, 540, 860, 'Guardando…', '<div class="vt" style="font-size:44px;margin-bottom:10px">README.md</div>' + progreso([(0, 0), (111.1, 100, .3)]), A, 111.1, sale=111.5, cu='gris', z=41)
      + E.dialogo(110, 540, 860, 'info', '<b>✓ guardado</b>', A, 111.5, titulo='LogOS', z=42))
M.ir(109.35, 300, 1420, 'f', 0, .3); M.ir(110.95, 430, 800, 'm', 1, .5); M.ir(111.9, 820, 1400, 'f', 0, .5)
Z(111.55, 'palomita')
for w in s.wins:
    w.fijo = True
cierra(s)

# ───────────────────────── mesa (tapiz, marca de agua e íconos) y encima (barra de menú, avisos, cursor)
M.aviso(56.0, 'top-p tiró 2 palabras<br>a la Papelera', 'papelera2', 1.6, son=None)
AGUA = ('<div style="position:absolute;left:0;right:0;top:760px;text-align:center;font-weight:700;font-size:150px;color:rgba(255,255,255,.07);letter-spacing:.05em">LogOS</div>'
        '<div class="vt" style="position:absolute;left:0;right:0;top:930px;text-align:center;font-size:46px;color:rgba(255,255,255,.12)">README.md · #07 · Temperatura, top-p y seed</div>')
MESA = M.mesa_html(AGUA)
SECC = [(0.0, '# Respuestas distintas'), (12.15, '## 1 · Temperatura'), (43.85, '## Ollama'), (50.95, '## 2 · Top-p'), (56.5, '## 3 · Seed'),
        (70.8, '## ¿Lo nerfearon?'), (93.95, '## Ojo'), (103.8, '## Tu turno'), (109.2, '✓ guardado')]
SECS = ''.join(jv(n, t, SECC[i + 1][0] if i + 1 < len(SECC) else None, extra='position:absolute;right:0;top:0;height:64px;display:flex;align-items:center;white-space:nowrap', tag='span') for i, (t, n) in enumerate(SECC))
ENCIMA = (f'<div class="barra"><span class="lg">{sprite("compu", 40)}LogOS</span><span style="font-weight:500">README.md · #07</span>'
          f'<span class="vt" style="margin-left:auto;font-size:40px;position:relative;width:420px;height:64px;color:#0a1f8f">{SECS}</span>'
          f'<span class="hr" style="margin-left:0;width:112px;text-align:right">{M.reloj_html()}</span></div>' + M.avisos_html() + M.cursor_html())

if __name__ == '__main__':
    todas = ([('mesa', 0.0, FIN, V.page('', MESA, FIN, S0=0.0, transparente=True).replace('background:transparent', f'background:{TEAL}', 1))]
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
