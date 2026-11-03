"""El Log #12 · el robo a Binance · edición «Escritorio» (noticia muy importante): LogOS con marquesina «ÚLTIMA HORA».
Capas: 'mesa' → un capítulo transparente por tema → 'seguir' → 'barra' (la cinta). Plantilla: ellog-08-escritorio.py.
Tiempos = noticias/12/voz/voz-editada.wav (84.40 s). Cada ventana, diálogo, clic y tecleo se anota en `sfx`; al final va a
animaciones/efectos.json para que cli/efectos-sonido.py arme la pista de efectos.
Uso: python3 ejemplos/ellog-12-escritorio.py [--lista]   (--lista escribe los HTML, lista.json, overlays.json y efectos.json sin capturar)
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import escritorio as E
from escritorio import sprite, teclea, progreso, N, cursor, grafica, ap

OUT = os.path.expanduser('~/Documents/Videos/noticias/12/animaciones')
REL = 'noticias/12/animaciones'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 85.4
TOP = 150
PRE = 'elle12-'
PIEZAS, sfx = [], []
CSS = ('.btn.pr{animation:pr .25s steps(1) var(--p) forwards}'
       '.op{opacity:0;animation:opn .01s steps(1) var(--d) forwards}.op.x{animation:opn .01s steps(1) var(--d) forwards,opf .01s steps(1) var(--x) forwards}'
       '@keyframes opn{to{opacity:1}}@keyframes opf{to{opacity:0}}')

E.SPR['papelera'] = ["   kkkkkkkkkk   ", "  kggggggggggk  ", " kkkkkkkkkkkkkk ", "  kwggwggwggwk  ", "  kwggwggwggwk  ", "  kwggwggwggwk  ",
                     "  kwggwggwggwk  ", "  kwggwggwggwk  ", "  kwggwggwggwk  ", "  kwggwggwggwk  ", "  kwggwggwggwk  ", "  kwggwggwggwk  ",
                     "  kkkkkkkkkkkk  ", "                ", "                ", "                "]
ICX = {'Cartera': 30, 'Binance': 290, 'FBI': 550, 'Papelera': 810}
ICY = 1690
DESDE = {k: (x + 95, ICY + 55) for k, x in ICX.items()}


def S(t, tipo, dur=None):
    sfx.append({'t': round(t, 3), 'tipo': tipo, **({'dur': round(dur, 3)} if dur else {})})


def op(html, A, t, sale=None, extra='', son='pop'):
    if son:
        S(t, son)
    cls, st = 'op', f'--d:{A(t)};'
    if sale is not None:
        cls += ' x'; st += f'--x:{A(sale)};'
    return f'<div class="{cls}" style="{st}{extra}">{html}</div>'


def tec(txt, A, t, dt=None):
    n = max(3, len(E._txt(txt)))
    dt = dt or min(1.2, .035 * n + .15)
    S(t, 'teclas', dt)
    return teclea(txt, A, t, dt)


def escena(pid, start, end, body, sigue=True):
    if sigue:
        end += E.COLA
    PIEZAS.append((pid, start, round(end, 2), E.page(CSS, body, round(end - start, 2), S0=start, transparente=True)))


def _zoom(x, y, w, hz, t, sale, desde):
    v = [[t - .2, 0, .2]] + ([[sale, 1, .2]] if sale is not None else [])
    return f"<div class=\"zm\" data-z='{json.dumps({'o': [desde[0] - 30, desde[1] - 30, 60, 60], 'r': [x, y, w, hz], 'v': v})}'></div>"


def win(x, y, w, hz, titulo, cuerpo, A, t, sale=None, desde=None, **kw):
    S(t - .2, 'abre')
    if sale is not None:
        S(sale, 'cierra')
    return (_zoom(x, y, w, hz, t, sale, desde) if desde else '') + E.ventana(x, y, w, titulo, cuerpo, A, t, sale=sale, **kw)


def dlg(x, y, w, hz, icono, texto, A, t, desde=None, sale=None, **kw):
    S(t, 'error' if kw.get('sacude') else 'aviso')
    if sale is not None:
        S(sale, 'cierra')
    if kw.get('pulsa'):
        S(kw['pulsa'], 'clic')
    d = E.dialogo(x, y, w, icono, texto, A, t, sale=sale, **kw)
    return (_zoom(x, y, w, hz, t, sale, desde) if desde else '') + d


def bloque(lineas, A, t, ancho=930, maxs=104):
    n = max(len(re.sub(r'[*_]|<[^>]+>', '', l)) for l in lineas)
    tt = t
    for ln in lineas:
        dt = max(.2, len(re.sub(r'[*_]', '', ln)) * .035)
        S(tt, 'teclas', dt); tt += dt + .05
    return E.grande(lineas, A, t, size=min(maxs, int(ancho / (.67 * n))))


def bloc(y, bloques, A, t, sale=None, desde=DESDE['Binance'], nombre='alerta.txt', hz=420):
    cu = ''.join(f'<div style="margin-top:{14 if i else 0}px">{bloque(ls, A, tb)}</div>' for i, (ls, tb) in enumerate(bloques))
    return win(40, y, 1000, hz, f'{nombre} — Bloc de notas', cu, A, t, sale=sale, desde=desde, icono='archivo')


def cur(keys):
    for k in keys:
        if len(k) > 3 and k[3]:
            S(k[0], 'clic')
    return cursor(keys)


def prog(keys, color=None, son=True):
    if son:
        for k in keys:
            if len(k) > 2:
                S(k[0], 'sube', k[2])
    return progreso(keys, color)


def fila(html, extra=''):
    return f'<div class="ps" style="font-size:34px;font-weight:600;padding:8px 0;display:flex;align-items:center;gap:18px;{extra}">{html}</div>'


def grandote(html, size=150, color='#d8262a'):
    return f'<div class="big" style="font-size:{size}px;color:{color};text-align:center;line-height:1">{html}</div>'


ROJO, VERDE = '#d8262a', '#14a046'

# ───────── 0:00 · Están saliendo de Binance 6,300 millones · casi todo en solamente 20 minutos
S0 = 0.0; A = E.at(S0)
LOG = ''.join(op(f'<div class="vt" style="font-size:44px;color:{"#ff5f5f" if i % 2 else "#33ff66"}">{l}</div>', A, t, son='blip') for i, (l, t) in enumerate(
    [('RETIRO  XRP', 1.1), ('RETIRO  SOL', 2.0), ('RETIRO  BTC', 2.9), ('RETIRO  USDT', 3.7), ('RETIRO  ETH', 4.4)]))
c0 = (bloc(TOP, [(['Salen de *Binance*'], .15), (['*6,300* millones', 'de dólares'], 1.75)], A, .1, sale=9.75, nombre='ultima-hora.txt', hz=460)
      + win(70, 690, 940, 330, 'Monitor de retiros', grandote(N([(0, 0), (1.8, 6300, 2.4)], pre='US$ ', suf=' M'), 104) + '<div style="margin-top:14px"></div>'
            + prog([(0, 0), (1.8, 100, 2.4)], ROJO), A, 1.4, sale=9.75, desde=DESDE['Binance'], cu='gris', icono='alerta')
      + win(70, 1090, 460, 500, 'Registro', LOG, A, .9, sale=9.75, desde=DESDE['Binance'], cu='negro', icono='compu')
      + dlg(560, 1090, 480, 240, 'error', '<b>Salida anormal</b> de fondos', A, 4.7, titulo='Binance', sacude=True, desde=(800, 1200), sale=9.75, botones=('Ver',))
      + win(560, 1370, 480, 230, 'Cronómetro', grandote(N([(0, 0), (6.7, 20, 1.3)], suf=' min'), 86) + op('<div class="ps" style="font-size:30px;font-weight:700;text-align:center">casi todo</div>', A, 5.9),
            A, 5.7, sale=9.75, desde=(800, 1500), cu='gris', icono='reloj')
      + cur([(5.0, 1000, 1640), (5.2, 800, 1290), (5.45, 800, 1290, True), (6.4, 950, 1620)]))
escena('c0-robo', S0, 9.75, c0)

# ───────── 0:10 · Si tienes cripto en un exchange como Binance · casa de cambio · esto también es contigo
S0 = 9.75; A = E.at(S0)
c1 = (bloc(TOP, [(['¿Tienes *cripto*', 'en un exchange?'], 9.95)], A, 9.85, sale=16.05, nombre='pregunta.txt', hz=320)
      + win(60, 540, 960, 370, 'Diccionario', '<div class="big" style="font-size:72px">exchange</div>'
            + f'<div class="vt" style="font-size:54px;margin-top:8px">{tec("/ˈeks.tʃeɪndʒ/ sustantivo", A, 11.6, .4)}</div>'
            + f'<div class="ps" style="font-size:50px;font-weight:700;margin-top:14px;color:#0a1f8f">{tec("= casa de cambio de cripto", A, 12.9, .55)}</div>',
            A, 11.3, sale=16.05, desde=DESDE['Cartera'], icono='lupa')
      + win(60, 980, 960, 300, 'Mi cuenta en Binance', ''.join(op(fila(f'<span class="vt" style="font-size:44px">{a}</span>' + f'<span style="margin-left:auto">{b}</span>'), A, t, son='blip')
                                                                for a, b, t in [('BTC', '0.05', 12.0), ('ETH', '1.20', 12.4), ('USDT', '850.00', 12.8)]),
            A, 11.8, sale=16.05, desde=DESDE['Binance'], cu='gris', icono='candado')
      + dlg(100, 1340, 880, 250, 'alerta', 'Esto <b>también es contigo.</b>', A, 14.0, botones=('Ya voy',), pulsa=15.1, titulo='LogOS', sacude=True, desde=(540, 1450), sale=16.05)
      + cur([(14.2, 1020, 1650), (14.9, 540, 1520), (15.1, 540, 1520, True), (15.8, 900, 1650)]))
escena('c1-contigo', S0, 16.05, c1)

# ───────── 0:16 · sale de billeteras en 10 redes · la mayor parte Ethereum y Bitcoin
S0 = 16.05; A = E.at(S0)
REDES = ''
for i in range(10):
    c, r = i % 5, i // 5
    t0 = 18.3 + i * .12
    REDES += op(f'<div style="position:absolute;left:{10 + c * 182}px;top:{r * 170}px;text-align:center;width:170px">{sprite("mundo", 96)}<div class="vt" style="font-size:36px">red {i + 1}</div></div>', A, t0, son='blip')
c2 = (bloc(TOP, [(['Salen de sus', '_billeteras_'], 16.2), (['En *10* redes'], 18.2)], A, 16.15, sale=23.45, nombre='rastro.txt', hz=460)
      + win(40, 680, 1000, 440, 'Redes de cripto', f'<div style="position:relative;height:350px">{REDES}</div>', A, 17.9, sale=23.45, desde=DESDE['Binance'], cu='gris', icono='mundo')
      + win(40, 1180, 1000, 410, 'Dónde salió más (estimado de Elliptic)',
            op(fila('<b style="width:230px">Ethereum</b><span style="margin-left:auto" class="vt">US$ 3,800 M</span>'), A, 21.6) + prog([(0, 0), (21.6, 100, .6)], '#6b5bd6')
            + op(fila('<b style="width:230px">Bitcoin</b><span style="margin-left:auto" class="vt">US$ 1,480 M</span>', 'margin-top:12px'), A, 22.4) + prog([(0, 0), (22.4, 39, .5)], '#f08c1c'),
            A, 21.4, sale=23.45, desde=(540, 1400), cu='gris', icono='chip'))
escena('c2-redes', S0, 23.45, c2)

# ───────── 0:23 · no te preocupes, Binance frenó las operaciones · el robo más grande de la historia
S0 = 23.45; A = E.at(S0); X = 30.05
c3 = (dlg(70, TOP + 10, 940, 340, 'candado', '<b>Binance frenó las operaciones.</b><br>Retiros en pausa.', A, 24.5, botones=('Entendido',), titulo='Binance · Estado', desde=DESDE['Binance'], sale=X)
      + bloc(560, [(['El robo de cripto', 'más *grande*', 'de la historia'], 26.75)], A, 26.65, sale=X, nombre='record.txt', hz=500)
      + win(70, 1110, 940, 470, 'Propiedades del incidente',
            op(fila('📅 Fecha: <b>29 de octubre de 2026</b>'), A, 27.4) + op(fila(f'{sprite("error", 44)} Tipo: <span style="color:#d8262a">robo de cripto</span>'), A, 27.9)
            + op(fila('💰 Monto: <b>~US$ 6,300 M</b> (estimado de Binance)'), A, 28.4) + op(fila('🏆 Récord: <b>histórico</b>'), A, 28.9),
            A, 27.2, sale=X, desde=(540, 1300), cu='gris', icono='info'))
escena('c3-record', S0, X, c3)

# ───────── 0:30 · el récord anterior era de 1,500 millones (en pantalla: más de 4 veces)
S0 = 30.05; A = E.at(S0); X = 34.45
c4 = (bloc(TOP, [(['Récord anterior:'], 30.2), (['*1,500* millones'], 31.6)], A, 30.1, sale=X, nombre='comparar.txt', hz=340)
      + win(40, 560, 1000, 660, 'Robos de cripto',
            op(fila('<b>Récord anterior</b><span style="margin-left:auto" class="vt">US$ 1,500 M</span>'), A, 31.65) + prog([(0, 0), (31.65, 24, .8)], '#828282')
            + op(fila('<b>Binance · 2026</b><span style="margin-left:auto;color:#d8262a" class="vt">US$ 6,300 M</span>', 'margin-top:40px'), A, 32.7) + prog([(0, 0), (32.7, 100, .9)], ROJO)
            + op(grandote('más de 4×', 120), A, 33.7, extra='margin-top:44px', son='golpe'),
            A, 31.2, sale=X, desde=DESDE['Papelera'], cu='gris', icono='chip')
      + dlg(170, 1290, 740, 230, 'info', 'El récord <b>ya quedó atrás.</b>', A, 33.2, titulo='LogOS', desde=(540, 1400), sale=X))
escena('c4-anterior', S0, X, c4)

# ───────── 0:34 · ¿quién está detrás? · FBI: Corea del Norte · grupo de hackers | ¿cómo entraron? sin confirmar al 100 %
S0 = 34.45; A = E.at(S0); X1 = 41.35; X2 = 46.25
TERM = (f'<div>{tec("$ cómo_entraron --confirmado", A, 42.2, .6)}</div>'
        f'<div style="color:#ffd400">{tec("? laptop de un ingeniero (posible)", A, 43.1, .6)}</div>'
        f'<div style="color:#ffd400">{tec("? otros puntos de entrada (Binance)", A, 43.9, .6)}</div>'
        f'<div style="color:#ff5f5f">{tec("x aún no al 100 %", A, 44.8, .4)}</div><span class="car"></span>')
c5 = (bloc(TOP, [(['¿Quién está *detrás*?'], 34.6)], A, 34.5, sale=X1, nombre='sospechoso.txt', desde=DESDE['FBI'], hz=220)
      + win(70, 440, 940, 500, 'Expediente — FBI', op(fila(f'{sprite("lupa", 64)}<b>Comunicado del FBI</b>'), A, 35.7)
            + op(fila('Veredicto: <b style="color:#d8262a">CONFIRMADO</b>'), A, 36.6)
            + op(grandote('Corea del Norte', 92, '#0a0a0a'), A, 37.6, extra='margin:18px 0', son='golpe')
            + prog([(0, 0), (36.2, 100, 1.4)], ROJO), A, 35.5, sale=X1, desde=DESDE['FBI'], cu='gris', icono='archivo')
      + win(70, 1000, 940, 540, 'Grupo sospechoso', f'<div style="display:flex;gap:24px;align-items:center">{sprite("robot", 130)}<div style="flex:1">'
            + op(fila('Nombre: <b class="vt" style="font-size:52px">TraderTraitor</b>'), A, 38.7) + op(fila('Parte de: <b>Lazarus Group</b>'), A, 39.3)
            + op(fila('Ligado al: <b>gobierno norcoreano</b>'), A, 39.9) + '</div></div>'
            + f'<div class="vt" style="font-size:48px;margin-top:16px">{tec("Estado: lavando lo robado…", A, 40.3, .5)}</div>',
            A, 38.5, sale=X1, desde=DESDE['FBI'], cu='gris', icono='alerta')
      # fase 2
      + bloc(TOP, [(['¿Cómo *entraron*?'], 41.95)], A, 41.8, sale=X2, nombre='duda.txt', desde=DESDE['Papelera'], hz=220)
      + win(40, 460, 1000, 520, 'Terminal — investigación', TERM, A, 42.0, sale=X2, desde=DESDE['FBI'], cu='negro', icono='compu')
      + win(70, 1040, 940, 300, 'Confirmado', grandote('¿ ? ?', 110, '#f08c1c') + '<div style="margin-top:8px"></div>' + prog([(0, 0), (43.2, 55, 1.6)], '#f08c1c'),
            A, 43.0, sale=X2, desde=(540, 1200), cu='gris', icono='reloj')
      + dlg(110, 1390, 860, 220, 'alerta', 'Todavía <b>no está 100 % confirmado.</b>', A, 44.9, titulo='Sin confirmar', sacude=True, desde=(540, 1500), sale=X2))
escena('c5-quien', S0, X2, c5)

# ───────── 0:46 · Binance va a cubrir las pérdidas · reabre los retiros por partes
S0 = 46.25; A = E.at(S0); X = 52.5
RET = ''.join(op(fila(f'<span class="vt" style="font-size:46px;width:300px">{n}</span>' + f'<span style="margin-left:auto;color:{c}">{e}</span>'), A, t, son='palomita' if '✓' in e else 'blip')
              for n, e, c, t in [('Bitcoin', 'abierto ✓', VERDE, 50.3), ('Red 2', 'en espera…', '#828282', 50.8), ('Red 3', 'en espera…', '#828282', 51.2), ('Red 4', 'en espera…', '#828282', 51.6)])
c6 = (bloc(TOP, [(['Binance va a', '*cubrir* las pérdidas'], 46.5)], A, 46.4, sale=X, hz=320)
      + win(70, 540, 940, 330, 'Reposición de fondos', op(fila('Fuente: <b>fondo SAFU + dinero de la empresa</b>', 'font-size:30px'), A, 47.5)
            + f'<div class="vt" style="font-size:50px;margin:8px 0">{tec("Reponiendo pérdidas…", A, 48.0, .5)}</div>' + prog([(0, 0), (48.2, 90, 1.5)], VERDE), A, 47.3, sale=X, desde=DESDE['Binance'], cu='gris', icono='servidor')
      + win(70, 930, 940, 490, 'Retiros', op(f'<div class="big" style="font-size:66px;margin-bottom:8px">Por <span class="rj">partes</span></div>', A, 50.0) + RET, A, 49.8, sale=X, desde=DESDE['Cartera'], cu='gris', icono='candado'))
escena('c6-cubre', S0, X, c6)

# ───────── 0:52 · lo que tienes en un exchange lo guarda otra empresa · esta vez puede cubrir · eso no siempre pasa
S0 = 52.5; A = E.at(S0); X = 61.35
c7 = (bloc(TOP, [(['Tu cripto la guarda', 'otra *empresa*'], 52.8)], A, 52.65, sale=X, nombre='custodia.txt', hz=320)
      + win(40, 540, 1000, 370, '¿Quién tiene tus llaves?', '<div style="display:flex;align-items:center;justify-content:space-around;text-align:center">'
            + op(f'<div>{sprite("compu", 130)}<div class="ps" style="font-size:36px;font-weight:700">Tú</div></div>', A, 53.5)
            + op('<div class="big" style="font-size:110px">→</div>', A, 54.0)
            + op(f'<div>{sprite("servidor", 130)}<div class="ps" style="font-size:36px;font-weight:700">Exchange</div></div>', A, 54.4)
            + op('<div class="big" style="font-size:110px">→</div>', A, 55.0)
            + op(f'<div>{sprite("candado", 130)}<div class="ps" style="font-size:36px;font-weight:700">Llaves de ellos</div></div>', A, 55.4)
            + '</div>', A, 53.3, sale=X, desde=DESDE['Cartera'], cu='gris', icono='candado')
      + dlg(90, 970, 900, 260, 'info', 'Esta vez, Binance <b style="color:#14a046">puede cubrir el robo ✓</b>', A, 56.7, titulo='Binance', desde=DESDE['Binance'], botones=('Bien',), pulsa=58.0, sale=X)
      + win(90, 1290, 900, 300, 'Y eso no siempre pasa', op(fila(f'{sprite("error", 56)}<b>Mt. Gox, 2014:</b> sus clientes esperaron <b style="color:#d8262a">años</b>'), A, 59.3)
            + op(grandote('No siempre', 70), A, 60.0, son='golpe'), A, 59.0, sale=X, desde=DESDE['Papelera'], cu='gris', icono='alerta')
      + cur([(57.0, 1020, 1650), (57.8, 540, 1160), (58.0, 540, 1160, True), (58.7, 950, 1640)]))
escena('c7-custodia', S0, X, c7)

# ───────── 1:01 · abre tu exchange · verificación en dos pasos · direcciones de retiro de confianza · solo a donde lo aprobaste
S0 = 61.35; A = E.at(S0); X = 75.4


def switch(t):
    S(t, 'clic')
    return (f'<span style="margin-left:auto;display:inline-block;position:relative;width:150px;height:56px;background:#828282;box-shadow:inset 3px 3px 0 #0a0a0a">'
            + op(f'<i style="position:absolute;inset:0;background:{VERDE}"></i>', A, t, son=None)
            + f'<i style="position:absolute;left:5px;top:5px;width:60px;height:46px;background:#c3c3c3;box-shadow:inset -3px -3px 0 #0a0a0a,inset 3px 3px 0 #fff"></i>'
            + op('<i style="position:absolute;left:85px;top:5px;width:60px;height:46px;background:#fff;box-shadow:inset -3px -3px 0 #0a0a0a"></i>', A, t, son=None) + '</span>')


DIRS = ''.join(op(fila(f'<span style="color:{c};font-size:42px">{m}</span><span class="vt" style="font-size:44px">{d}</span>'), A, t, son=s)
               for m, d, c, t, s in [('✓', '0x7f3a…mi-wallet', VERDE, 68.7, 'palomita'), ('✓', 'bc1q…mi-ledger', VERDE, 69.4, 'palomita')])
c8 = (bloc(TOP, [(['Ahorita: abre', 'tu _exchange_'], 61.6)], A, 61.5, sale=X, nombre='te-toca.txt', hz=320)
      + win(40, 540, 1000, 430, 'Seguridad de la cuenta',
            op(fila('🔐 <b>Verificación en dos pasos</b>' + switch(66.3)), A, 65.3)
            + op(f'<div class="vt" style="font-size:54px;margin:12px 0;text-align:center">{tec("Código: 482 913", A, 66.7, .4)}</div>', A, 66.6, son=None)
            + op(fila('📒 <b>Direcciones de confianza</b>' + switch(69.8)), A, 67.95),
            A, 64.9, sale=X, desde=DESDE['Binance'], cu='gris', icono='candado')
      + win(40, 1030, 1000, 270, 'Direcciones aprobadas', DIRS, A, 68.4, sale=X, desde=DESDE['Cartera'], cu='gris', icono='archivo')
      + dlg(40, 1350, 1000, 280, 'error', 'Retiro a <b>0xBAD…desconocida</b><br><b style="color:#d8262a">Rechazado:</b> no la aprobaste.', A, 72.8, titulo='Binance', sacude=True, desde=(540, 1500), sale=X, botones=('Bien hecho',))
      + op(f'<div style="position:absolute;left:60px;top:1350px;width:960px;background:#14a046;color:#fff;padding:10px 20px;z-index:50" class="ps"><b style="font-size:36px">✓ Solo sale a donde tú ya lo aprobaste</b></div>', A, 71.2, sale=72.7, son='palomita')
      + cur([(65.0, 1000, 1640), (66.1, 930, 770), (66.3, 930, 770, True), (67.6, 950, 1000), (69.6, 930, 870), (69.8, 930, 870, True), (71.0, 1000, 1640)]))
escena('c8-revisa', S0, X, c8)

# ───────── 1:15 · los hackers tardaron unos 20 minutos · revisa tu exchange en menos tiempo
S0 = 75.4; A = E.at(S0); X = 81.95
TAREAS = ''.join(op(fila(f'<span style="color:#14a046;font-size:42px">☑</span> {x}'), A, t, son='palomita')
                 for x, t in [('Abrir mi exchange', 79.8), ('Verificación en dos pasos', 80.4), ('Direcciones de confianza', 81.0)])
c9 = (bloc(TOP, [(['Ellos: unos *20* minutos'], 75.85), (['Tú: _menos tiempo_'], 79.3)], A, 75.75, sale=X, nombre='reloj.txt', desde=DESDE['FBI'], hz=320)
      + win(70, 540, 940, 410, 'Cuenta regresiva', grandote(N([(0, 20), (77.2, 0, 2.0)], suf=':00'), 180) + '<div style="margin-top:14px"></div>' + prog([(0, 100), (77.2, 0, 2.0)], ROJO),
            A, 77.0, sale=X, desde=DESDE['FBI'], cu='gris', icono='reloj')
      + win(70, 1010, 940, 400, 'Mi lista', TAREAS, A, 79.5, sale=X, desde=DESDE['Cartera'], cu='gris', icono='archivo'))
escena('c9-tiempo', S0, X, c9)

# ───────── 1:22 · cierre + Sígueme
S0 = 81.95; A = E.at(S0)
PERFIL = (f'<div style="display:flex;gap:26px;align-items:center">{sprite("compu", 120)}<div><div class="big" style="font-size:72px">Armando</div>'
          f'<div class="ps" style="font-size:32px;font-weight:600">El Log · cada semana</div></div></div>'
          f'<div style="margin-top:22px;display:flex;justify-content:center"><span class="btn def pr" style="--p:{A(83.5)};min-width:340px;font-size:38px">'
          f'{op("Seguir", A, 0, sale=83.55, extra="display:inline", son=None)}{op("Siguiendo ✓", A, 83.55, extra="display:inline;color:#14a046", son="palomita")}</span></div>')
SEG = (bloc(TOP, [(['Nos vemos en', 'el próximo _Log_'], 82.2)], A, 82.05, nombre='hasta-luego.txt', hz=320)
       + win(140, 640, 800, 330, 'Perfil — Armando', PERFIL, A, 82.6, desde=(540, 1500), cu='gris', icono='compu', z=50)
       + win(90, 1040, 900, 240, 'Comentarios', '<div class="ps" style="font-size:36px;font-weight:700">¿Ya revisaste tu exchange?</div>'
             + f'<div class="vt" style="font-size:50px;margin-top:10px;color:#0a1f8f">› {tec("Voy corriendo", A, 84.0, .6)}</div>', A, 83.2, desde=(540, 1500), icono='archivo', z=51)
       + cur([(82.7, 1100, 1550), (83.3, 560, 900), (83.5, 560, 900, True), (84.3, 900, 1450)]))
PIEZAS.append(('seguir', S0, FIN, E.page(CSS, SEG, round(FIN - S0, 2), S0=S0, transparente=True)))

# ───────── mesa
A = E.at(0)
MESA = ''.join(E.icono(x, ICY, spr, nm, A, 0) for nm, x, spr in [('Cartera', ICX['Cartera'], 'carpeta'), ('Binance', ICX['Binance'], 'servidor'),
                                                                     ('FBI', ICX['FBI'], 'archivo'), ('Papelera', ICX['Papelera'], 'papelera')])
PIEZAS.insert(0, ('mesa', 0.0, FIN, E.page('', MESA, FIN, S0=0.0, mesa='noche', menu=False)))

# ───────── barra de menú + marquesina (la cinta de El Log)
CORRIDO = ['Binance: unos US$ 6,300 M robados el 29 de octubre', 'El FBI atribuye el robo a Corea del Norte (TraderTraitor)', 'El anterior récord era de unos US$ 1,500 M',
           'Binance promete cubrir las pérdidas', 'Los retiros regresan por partes', 'Activa la verificación en dos pasos', 'Usa direcciones de retiro de confianza']
CAPS = [(0.0, 'El robo'), (9.75, 'Es contigo'), (16.05, '10 redes'), (23.45, 'Récord'), (30.05, 'Antes'), (34.45, 'Quién'), (46.25, 'Binance'), (52.5, 'Tus llaves'), (61.35, 'Revisa'), (75.4, 'Tiempo'), (81.95, 'Cierre')]
CAPH = ''.join(ap(f'{i + 1:02d}/{len(CAPS):02d} · {n}', A, t, sale=CAPS[i + 1][0] if i + 1 < len(CAPS) else None,
                  extra='position:absolute;right:0;top:0;white-space:nowrap;background:#0a1f8f;color:#fff;padding:0 12px')
               for i, (t, n) in enumerate(CAPS))
TICK = ''.join(f'<span>⚠ {c}</span>' for c in CORRIDO)
BARRA = (f'<div class="barra"><span class="lg">{sprite("compu", 40)}LogOS</span><span style="font-weight:500">Archivo</span><span style="font-weight:500">Edición</span>'
         f'<span style="margin-left:auto;position:relative;width:440px;height:40px;font-size:26px">{CAPH}</span>'
         f'<span class="hr" style="margin-left:18px">21:42</span></div>'
         f'<div class="mq" style="top:64px"><span class="tg">⚠ ÚLTIMA HORA</span><div class="mv">{TICK}{TICK}</div></div>')
PIEZAS.append(('barra', 0.0, FIN, E.page('', BARRA, FIN, S0=0.0, transparente=True)))

if __name__ == '__main__':
    lista, ovs, total = [], [], 0
    for pid, a, b, html in PIEZAS:
        path = f'{WORK}/{pid}.html'
        open(path, 'w').write(html)
        d = round(min(b, FIN) - a, 2)
        lista.append([path, d, f'{OUT}/{PRE}{pid}.webm', 1])
        ovs.append({'file': f'{REL}/{PRE}{pid}.webm', 'html': f'{REL}/_html/{pid}.html', 'start': a, 'end': round(min(b, FIN), 2), 'trimIn': 0, 'scale': 1, 'position': 'center'})
        if pid not in ('mesa', 'barra'):
            total += len(re.findall(r'--d:', html))
    json.dump(lista, open(f'{OUT}/lista.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(sorted(sfx, key=lambda s: s['t']), open(f'{OUT}/efectos.json', 'w'), indent=0)
    print(f'{len(PIEZAS)} piezas · {total} elementos animados · {len(sfx)} efectos')
