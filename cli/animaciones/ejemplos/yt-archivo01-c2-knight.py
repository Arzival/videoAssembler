"""YouTube · Archivo #01 «5 errores de programación» · capítulo Nº 2: Knight Capital (463.5–559.6 s).
Estilo VHS + Maqueta horizontal (archivo_largo.py). Reutiliza el diorama de Archivo #01 vertical (ejemplos/archivo01-maqueta.py:
bolsa y torre de Knight, oficina con el interruptor, sótano de Power Peg, 8 racks, cintas de compra/venta, buzón de guardia,
plaza del dinero, grúa «BORRAR» y riel automático) con sus tiempos rehechos sobre la voz del video largo y la cámara
reencuadrada a 16:9 (sujeto a la derecha, texto a la izquierda). Nuevo: sirena de alerta (maqueta_piezas/c2-knight.js).
La cinta manda: REW en «años antes» (el diorama corre hacia atrás y salta al sótano de 2003), FF de vuelta a 2012,
PAUSE en «nadie los leyó», ● REC en «bórralo», FF en «automatízalo» y STOP al cerrar el capítulo.
Uso: python3 cli/animaciones/ejemplos/yt-archivo01-c2-knight.py [ids…]   (escribe _html/c2-*.html, overlays-c2-knight.json, lote-c2-knight.json)
"""
import importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import archivo_largo as A
from archivo_largo import el, tt, nr, vt, num, caja, pin, cintillo, leccion, perdidas, capitulo, W, ROJO, ORO, AMBAR

# el diorama vertical (MUNDO con __T__): se importa con sus rutas por defecto (archivo/1), sin la SALIDA del video largo
_env = os.environ.pop('SALIDA', None)
_spec = importlib.util.spec_from_file_location('archivo01_maqueta', os.path.join(HERE, 'archivo01-maqueta.py'))
MQ = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(MQ)
if _env is not None:
    os.environ['SALIDA'] = _env

CAP = 'c2-knight'
S_INI, S_FIN = 463.5, 559.6
CARD = 465.75

# ------------------------------------------------------------------ tiempos (segundos del video final)
T = dict(
    primero=W('primero', 465), knight=W('knight', 467), una=W('una', 468.5), ese=W('ese', 472), iban=W('iban', 472.5),
    sistema=W('sistema', 473.5), encenderlo=W('encenderlo', 475), interruptor=W('interruptor', 476), existia=W('existia', 477),
    problema=W('problema', 478.5), anos=W('anos', 480.5), prendia=W('prendia', 481), uno=W('uno', 483.4), powerpeg=W('powerpeg', 484),
    dejado=W('dejado', 486), d2003=W('2003', 487.5), apagaron0=W('apagaron', 488.5), pero1=W('pero', 489.5), borraron=W('borraron', 490.5),
    subieron=W('subieron', 491.5), ocho=W('8', 493), auno=W('a', 494.7), copiaron=W('copiaron', 495),
    abre=W('abre', 497.5), prende=W('prende', 498.5), siete=W('7', 500.5), arrancan=W('arrancan', 501.5),
    pero2=W('pero', 503.5), octavo=W('octavo', 503.8), viejo2=W('viejo', 504.8), despierta=W('despierta', 505.2),
    empieza=W('empieza', 507), mandar=W('mandar', 507.8), ordenes=W('ordenes', 508.3), sin=W('sin', 509.2),
    antes=W('antes', 510.6), mandado=W('mandado', 512.3), d97=W('97', 512.8), correos=W('correos', 514), avisando=W('avisando', 514.9),
    pero3=W('pero', 516.8), alertas=W('alertas', 517.8), eran=W('eran', 518.5), normales=W('normales', 519.5), nadie=W('nadie', 520.6),
    los=W('los', 521.1), leyo=W('leyo', 521.5),
    primeros=W('primeros', 522.5), m45=W('45', 523), servidor=W('servidor', 524.9), m4=W('4', 526.3), ordenes2=W('ordenes', 527.7),
    cuando=W('cuando', 528.6), pararon=W('pararon', 529.5), empresa=W('empresa', 530.4), perdido=W('perdido', 531.1),
    m460=W('460', 532), dolares=W('dolares', 533.8),
    meses=W('meses', 535.6), acepto=W('acepto', 536.4), compraran=W('compraran', 537.6),
    asi=W('asi', 538.9), codigo=W('codigo', 539.7), por=W('por', 541.3), borralo=W('borralo', 542.5),
    si2=W('si', 543.8), subes=W('subes', 544.2), mano=W('mano', 545.1), automatizalo=W('automatizalo', 545.5),
    y3=W('y', 547.2), alerta=W('alerta', 547.4), importante=W('importante', 548), suene=W('suene', 549.3), no3=W('no', 550.8),
    correo=W('correo', 551.9),
    llegamos=W('llegamos', 553), este=W('este', 554.9), dinero=W('dinero', 555.4), poreso=W('por', 556.6), final=W('final', 558.7),
)

# tiempos que pide el diorama (mismas claves que en archivo01-maqueta.py; 9e9 = esa pieza no sale en este capítulo)
D = dict(MQ.T)
D.update(
    servidor=9e9,                                   # el rack de la plaza (gancho del corto) no sale
    paso=T['primero'], knight=T['knight'], una=T['una'],
    estrenar=T['iban'], sistema=T['sistema'], prenderlo=T['encenderlo'], interruptor=T['interruptor'],
    prendia=T['prendia'], viejo=T['uno'], d2003=T['d2003'],
    subieron=T['subieron'], ocho=T['ocho'], bueno=T['ocho'] + .6, uno=T['copiaron'] - .3,
    abre=T['abre'], prende=T['prende'], olvidado=T['octavo'], despierta=T['despierta'],
    comprar=T['empieza'], vender=T['mandar'], sin=T['sin'],
    peor=T['antes'] - .25, antes=T['antes'], mando=T['mandado'], avisando=T['avisando'], nadie2=T['nadie'],
    apagaron=T['pararon'],
    empresa=T['cuando'] + .3, perdio=T['perdido'], minutos=T['perdido'] + 3.2,   # plaza: el dinero se hunde mientras el reloj corre
    vendida=T['acepto'], asi=T['asi'], codigo=T['codigo'], acaso=T['por'] + .05, borralo=T['borralo'],
    hoy=T['automatizalo'] - .17, automatizarlo=T['automatizalo'], FIN=S_FIN,
)

R2 = 0.7071


def C(x, y, z, Z, d=None, el=32, az=45):
    """Cámara con el sujeto (x, y, z) corrido a la derecha del cuadro (d unidades; por defecto 0.6·Z) para dejar el texto a la izquierda."""
    d = .6 * Z if d is None else d
    return '{x:%.2f,y:%.2f,z:%.2f,Z:%.2f,az:%d,el:%d}' % (x - d * R2, y, z + d * R2, Z, az, el)


CAMARA = [
    (S_INI, C(-11.6, 2.2, -4.6, 6.4), None),            # bolsa + torre (detrás de la tarjeta)
    (CARD - .05, C(-11.2, 2.4, -4.8, 6.2), .8),
    (T['knight'] - .2, C(-8.6, 4.6, -6.0, 5.8), 1.1),   # torre de Knight
    (T['una'] + .3, C(-10.0, 2.2, -3.6, 6.6), 3.2),      # camiones de acciones
    (472.3, C(2.6, 1.0, -6.0, 5.0), 1.2),               # oficina, sistema nuevo
    (T['interruptor'] - .2, C(1.8, 1.4, -7.6, 3.8), 1.0),  # el interruptor
    (T['problema'] - .05, C(2.0, 1.2, -7.0, 4.2), 1.6),
    (481.55, C(1.6, -1.3, 5.0, 3.4, el=40), .9),         # tras el REW: sótano de 2003
    (T['powerpeg'], C(1.4, -1.5, 5.0, 2.9, el=40), 3.0),
    (T['d2003'], C(1.8, -1.2, 5.2, 3.6, el=40), 2.5),
    (491.9, C(13.0, 1.0, 4.4, 4.2), .6),                # tras el FF: cuarto de servidores
    (T['auno'] - .2, C(10.6, 1.3, 4.0, 3.0), .9),       # el servidor 8
    (497.95, C(-3.5, 1.5, -2.0, 9.0, d=4.5), .9),       # abre la bolsa: toma abierta
    (T['prende'] - .15, C(1.6, 1.4, -8.2, 3.0), .7),    # FLAG: ON
    (T['siete'] - .2, C(13.2, 1.0, 4.6, 4.2), .9),      # 7 servidores arrancan
    (T['pero2'] - .1, C(10.2, 1.3, 4.0, 3.0), .8),      # el octavo
    (T['despierta'] - .35, C(1.4, -1.3, 5.2, 3.2, el=41), .8),  # despierta Power Peg
    (T['empieza'] - .1, C(2.4, 0.2, 11.0, 5.0, el=36), 1.0),     # órdenes sin parar
    (510.7, C(13.4, 1.1, -6.2, 3.4), 1.1),              # buzón de guardia
    (T['avisando'], C(13.5, 1.1, -6.3, 2.9), 1.5),
    (T['nadie'] - .25, C(13.2, 0.8, -5.8, 2.7, az=50), 1.0),
    (522.3, C(6.0, 0.6, 7.0, 6.6), 1.1),                # 45 minutos: cintas y racks
    (T['cuando'] - .1, C(1.6, 1.4, -8.2, 3.0), .8),     # FLAG: OFF
    (T['empresa'] - .2, C(-12.0, 1.2, 11.6, 4.2), 1.0), # plaza: el dinero se hunde
    (535.7, C(-7.6, 5.2, -6.4, 4.6), 1.0),              # VENDIDA
    (538.95, C(-0.6, 0.2, 6.0, 4.4, el=36), 1.0),       # grúa y bote BORRAR
    (T['si2'] - .1, C(13.0, 1.6, 5.0, 4.2), 1.0),       # a mano → riel automático
    (547.2, C(13.6, 2.4, -8.0, 3.8), 1.0),              # sirena
    (552.9, C(0.0, 0.5, 0.0, 11.5, d=5.5, el=35), 1.6), # toma abierta de cierre
]
CAMJS = 'M.camara([' + ',\n '.join(f'[{t:.2f},{o}' + (f',{d}]' if d else ']') for t, o, d in CAMARA) + ']);'

SIRENA_ON, SIRENA_IN = T['suene'] - .1, T['alertas'] - .3
MUNDO = MQ.MUNDO
MUNDO, n = re.subn(r'M\.camara\(\[.*?\]\);', lambda m: CAMJS, MUNDO, count=1, flags=re.S)
assert n == 1
assert 'vive(placaS,t,72.5,1e9,.6);' in MUNDO
MUNDO = MUNDO.replace('vive(placaS,t,72.5,1e9,.6);', 'placaS.visible=false;')
MUNDO = MUNDO.replace('// ---------- cámara (global) ----------',
                      'const sirK=sirenaK(FX+.6,2.6,FZ-2.62);\n// ---------- cámara (global) ----------', 1)
cuerpo, cola = MUNDO.rsplit('\n};', 1)
MUNDO = cuerpo + f'\n vive(sirK.g,t,{SIRENA_IN});sirK.set(t,t>={SIRENA_ON});\n}};' + cola
MUNDO = MUNDO.replace('__T__', json.dumps(D))

# ------------------------------------------------------------------ la cinta
REW0, REW1 = T['anos'], 481.55
FF0, FF1 = 491.05, 491.9
PAU0, PAU1 = T['nadie'], 522.25
MODOS = [(S_INI, 'PLAY'), (REW0, 'REW'), (REW1, 'PLAY'), (FF0, 'FF'), (FF1, 'PLAY'), (PAU0, 'PAUSE'), (PAU1, 'PLAY'),
         (T['borralo'], 'REC'), (T['borralo'] + .95, 'PLAY'), (T['automatizalo'], 'FF'), (T['automatizalo'] + .8, 'PLAY'), (558.95, 'STOP')]
FECHAS = ([(S_INI, 'AGO. 01 2012')] + [(REW0 + k * .08, f'---. -- {2011 - k}') for k in range(8)] + [(REW1, '---. -- 2003')]
          + [(FF0 + k * .1, f'---. -- {2004 + k}') for k in range(8)] + [(FF1, 'AGO. 01 2012')])
# (sin reloj en el OSD: se queda 60 s después de su tramo y pisa los títulos de arriba)
RELOJ_NO_USADO = [(T['abre'], 509.9, 9.5 * 3600, 9.5 * 3600 + 38), (T['antes'], 522.2, 8 * 3600 + 60, 8 * 3600 + 100),
         (T['primeros'], T['pararon'], 9.5 * 3600, 10.25 * 3600)]
WARPS = [(REW0, REW1, 'rew', 13), (PAU0, PAU1, 'pausa')]
GLITCHES = A.g_capitulo(S_INI, CARD) + [
    (472.35, .28, .6), (T['problema'] - .05, .25, .5), (REW1 - .05, .32, .9), (FF1 - .05, .3, .8), (497.98, .3, .8),
    (T['pero2'] - .05, .25, .5), (510.75, .3, .8), (PAU0, .2, .5), (PAU1 - .05, .32, .8), (T['cuando'] - .1, .28, .6),
    (535.65, .3, .7), (538.9, .28, .6), (T['borralo'], .25, .5), (547.15, .28, .6), (552.85, .3, .7)]
TICKER_K = 'KCG ▼  ·  NYSE ABRE 9:30  ·  ARCHIVO 01  ·  ÓRDENES ▲▲▲  ·  WALL ST. EN VIVO  ·  NASA  ·  INTEL  ·  ESA  ·  '
TICKER_O = 'COMPRA ▲  ·  VENDE ▼  ·  COMPRA ▲  ·  VENDE ▼  ·  KCG ▼▼  ·  '
ANTES, DESPUES = A.ACUM[CAP]


def capas():
    """Todo el grafismo del capítulo (tiempos globales); cada página muestra lo que cae en su tramo."""
    t = T
    b = capitulo(S_INI, CARD, 2, 'Knight Capital', 'NUEVA YORK · 2012')
    b += perdidas([[CARD, ANTES], [t['m460'], ANTES], [t['m460'] + .02, DESPUES, 1.4]], CARD + .3, S_FIN + 1)
    # 1 de agosto de 2012 · Knight Capital
    b += (caja(f'<div class="vt" style="font-size:44px;color:{ORO}">1 AGO.</div><div class="tt" style="font-size:120px;line-height:1">2012</div>',
               60, 180, t['primero'], 472.3)
          + caja('KNIGHT CAPITAL', 60, 420, t['knight'], 472.3, fx='slider', cls='oro tt', st='font-size:64px')
          + pin(t['primero'] + .5, 472.3, [-14.0, 4.4, -3.5], 'BOLSA DE NUEVA YORK', 'wall street', dx=60, dy=170)
          + cintillo('PERFIL', 'UNA DE LAS EMPRESAS QUE MÁS ACCIONES MOVÍAN EN EE.UU.', t['una'], 472.3))
    # sistema nuevo + interruptor
    fin2 = t['problema'] - .1
    b += (nr('ESE DÍA…', 60, 180, 54, t['ese'], fin2, color=ORO, cls='ol')
          + caja('SISTEMA NUEVO', 60, 260, t['sistema'], fin2, cls='tt', st='font-size:60px')
          + el('ESTRENO', 900, 276, t['sistema'] + .3, fin2, 'blink', cls='cj rojo nr', st='font-size:38px;padding:8px 18px')
          + pin(t['interruptor'], fin2, [1.4, 2.2, -8.8], 'INTERRUPTOR', 'para encenderlo', dx=-430, dy=130, ac=ROJO)
          + el('', 60, 420, t['existia'] - .1, fin2, 'zoom', .3, w=640, h=200, cls='crt')
          + vt('if (FLAG == ON) {<br>&nbsp;&nbsp;arranca(NUEVO);<br>}', 96, 452, 46, t['existia'], fin2, color=AMBAR, r=28, cls='amb')
          + cintillo('EL PLAN', 'UN INTERRUPTOR QUE YA EXISTÍA EN SU CÓDIGO', t['existia'], fin2))
    # el problema · años antes (REW) · Power Peg
    b += (tt('EL PROBLEMA', 60, 180, 110, t['problema'], t['prendia'] - .05, color=ROJO, cls='ol')
          + nr('AÑOS ANTES…', 60, 330, 64, t['anos'], t['prendia'] - .05, color=ORO, cls='ol')
          + caja('PRENDÍA OTRO PROGRAMA', 60, 180, t['prendia'], t['powerpeg'] - .1, cls='tt', st='font-size:56px')
          + pin(t['powerpeg'], FF0, [0.9, -0.6, 4.6], 'POWER PEG', 'programa viejo', dx=200, dy=160, ac=ORO)
          + caja('<div class="tt" style="font-size:76px">POWER PEG</div><div class="vt" style="font-size:40px;color:#ddd">UNO LLAMADO…</div>',
                 60, 180, t['powerpeg'], t['dejado'] - .1, fx='flip', st='--c1:#8a8f9e;--c2:#3c404c')
          + nr('LO DEJARON DE USAR EN', 60, 180, 54, t['dejado'], FF0, cls='ol')
          + tt('2003', 60, 240, 150, t['d2003'], FF0, color=ORO, cls='ol')
          + caja('LO APAGARON…', 60, 440, t['apagaron0'], FF0, cls='tt', st='font-size:52px')
          + caja('…PERO NUNCA LO BORRARON', 60, 540, t['pero1'], FF0, fx='flip', cls='rojo tt', st='font-size:52px'))
    # 8 servidores · a uno no le copiaron el código
    fin3 = 497.95
    b += (caja('ACTUALIZACIÓN', 60, 180, t['subieron'], fin3, cls='tt', st='font-size:56px')
          + num([[t['ocho'], 0], [t['ocho'] + .02, 8, .5]], 60, 280, 150, t['ocho'], fin3, f='i', cls='tt ca ol')
          + nr('SERVIDORES', 170, 330, 60, t['ocho'] + .1, fin3, cls='ol')
          + caja('A UNO NO LE COPIARON<br>EL CÓDIGO NUEVO', 60, 470, t['auno'], fin3, fx='flip', cls='rojo tt', st='font-size:48px;line-height:1.05')
          + pin(t['copiaron'], fin3, [9.6, 2.3, 4.0], 'SERVIDOR #8', 'código viejo', dx=120, dy=200, ac=ROJO))
    # abre la bolsa · los 7 · el octavo despierta a Power Peg · órdenes sin parar
    b += (tt('9:30 AM', 60, 180, 130, t['abre'], t['siete'] - .25, color=ORO, cls='ol')
          + nr('ABRE LA BOLSA', 60, 330, 60, t['abre'] + .15, t['siete'] - .25, cls='ol')
          + pin(t['prende'], t['siete'] - .25, [1.4, 2.0, -8.7], 'FLAG: ON', 'interruptor', dx=-430, dy=130, ac='#69ff7d')
          + caja('7 SERVIDORES:<br>SISTEMA NUEVO ▲', 60, 180, t['siete'], t['pero2'] - .1, cls='tt', st='font-size:56px;line-height:1.05')
          + tt('PERO EL OCTAVO…', 60, 180, 96, t['pero2'], t['despierta'] - .1, color=ROJO, cls='ol')
          + pin(t['viejo2'], t['despierta'] - .3, [9.6, 2.3, 4.0], 'EL VIEJO', 'servidor #8', dx=120, dy=200, ac=ROJO)
          + caja('¡DESPIERTA POWER PEG!', 60, 180, t['despierta'], t['empieza'] - .1, fx='pop', cls='rojo tt', st='font-size:62px')
          + pin(t['despierta'] + .2, t['empieza'] - .1, [0.9, -0.3, 4.6], '¡DESPIERTA!', 'power peg', dx=200, dy=170, ac=ROJO)
          + caja('MANDA ÓRDENES', 60, 180, t['mandar'], 510.75, cls='tt', st='font-size:58px')
          + caja('COMPRA ▲', 60, 300, t['ordenes'], 510.75, fx='pop', cls='rojo tt', st='font-size:50px')
          + caja('VENDE ▼', 440, 300, t['ordenes'] + .3, 510.75, fx='pop', cls='tt', st='font-size:50px')
          + tt('SIN PARAR', 60, 420, 110, t['sin'], 510.75, color=ROJO, sk=10, cls='ol'))
    # 97 correos que no eran alertas · nadie los leyó (PAUSE)
    fin5 = PAU0 - .05
    b += (caja('ANTES DE ABRIR · 8:01 AM', 60, 180, t['antes'], fin5, fx='wipe', cls='vt', st='font-size:50px;padding:8px 22px')
          + el(f'<span data-n=\'[[{t["d97"]},0],[{t["d97"] + .03},97,1.2]]\' data-f="i">0</span><span style="font-size:.45em"> CORREOS</span>',
               60, 290, t['d97'], fin5, 'pop', cls='tt',
               st=f'font-size:110px;color:#fff;background:{ROJO};border-radius:90px;padding:6px 38px;box-shadow:0 0 0 6px #fff,0 12px 0 rgba(0,0,0,.4)')
          + pin(t['avisando'], fin5, [13.8, 1.3, -6.4], 'POWER PEG DISABLED', 'asunto', dx=140, dy=170, ac=ROJO)
          + caja('AVISANDO QUE ALGO ESTABA MAL', 60, 470, t['avisando'], t['pero3'] - .1, cls='tt', st='font-size:44px')
          + caja('PERO NO ERAN ALERTAS', 60, 470, t['pero3'], fin5, fx='flip', cls='rojo tt', st='font-size:50px')
          + nr('ERAN CORREOS NORMALES', 60, 580, 54, t['eran'], fin5, color=ORO, cls='ol')
          + tt('NADIE', 60, 190, 190, t['nadie'], PAU1, cls='ol')
          + tt('LOS LEYÓ.', 60, 400, 110, t['los'], PAU1, color=ORO, cls='ol')
          + el('97 NO LEÍDOS', 60, 560, t['leyo'], PAU1, 'blink', cls='vt amb', st='font-size:70px;background:#000;padding:0 16px'))
    # 45 minutos · 4 millones de órdenes · lo pararon · 460 millones
    fin6 = t['meses'] - .1
    b += (caja('LOS PRIMEROS 45 MINUTOS', 60, 180, t['primeros'] - .15, t['cuando'] - .1, cls='tt', st='font-size:54px')
          + nr('ESE SERVIDOR MANDÓ', 60, 290, 54, t['servidor'], t['cuando'] - .1, color=ORO, cls='ol')
          + num([[t['servidor'], 0], [t['servidor'] + .02, 4_000_000, t['ordenes2'] + .3 - t['servidor']]], 60, 350, 130, t['servidor'],
                t['cuando'] - .1, f='c', pre='+', cls='tt ca ol')
          + nr('ÓRDENES', 60, 500, 60, t['m4'], t['cuando'] - .1, cls='ol')
          + nr('CUANDO POR FIN…', 60, 180, 60, t['cuando'], fin6, color=ORO, cls='ol')
          + caja('LO PARARON', 60, 260, t['pararon'], t['perdido'] - .1, cls='tt', st='font-size:60px')
          + pin(t['pararon'], t['empresa'] - .2, [1.4, 2.0, -8.7], 'FLAG: OFF', 'por fin', dx=-430, dy=130, ac=ROJO)
          + nr('LA EMPRESA HABÍA PERDIDO MÁS DE', 60, 260, 50, t['perdido'], fin6, cls='ol')
          + num([[t['m460'], 0], [t['m460'] + .02, 460_000_000, 1.2]], 52, 320, 130, t['m460'], fin6, f='m', color=ROJO, cls='tt ca ol')
          + nr('DE DÓLARES', 60, 480, 56, t['dolares'], fin6, color=ORO, cls='ol'))
    # meses después · lecciones (bórralo ● REC · automatízalo ▶▶ · que una alerta suene)
    b += (nr('MESES DESPUÉS…', 60, 180, 60, t['meses'], t['asi'] - .1, color=ORO, cls='ol')
          + caja('ACEPTÓ QUE LA COMPRARAN', 60, 270, t['acepto'], t['asi'] - .1, fx='flip', cls='rojo tt', st='font-size:56px')
          + leccion(t['asi'], t['si2'] - .1, 'SI TIENES CÓDIGO VIEJO APAGADO «POR SI ACASO»…', w=860)
          + pin(t['codigo'] + .2, t['por'], [0.9, -0.3, 4.6], 'CÓDIGO VIEJO', 'power peg', dx=200, dy=170, ac=ORO)
          + caja('<span class="led r on" style="display:inline-block;width:30px;height:30px;margin-right:18px"></span>BÓRRALO', 60, 400,
                 t['borralo'], t['si2'] - .1, fx='pop', cls='rojo tt', st='font-size:84px')
          + leccion(t['si2'], 547.15, 'SI TODAVÍA SUBES CAMBIOS A MANO…', w=860, rec=False)
          + caja('<div class="vt" style="font-size:40px;color:#cfd6ff">DEPLOY MANUAL</div>'
                 f'<div style="width:520px;height:40px;border:3px solid #fff;padding:4px;background:#000;margin:8px 0">'
                 f'<div data-pr=\'[[{t["subes"]},0],[{t["automatizalo"]},0.25,{t["automatizalo"] - t["subes"]}],[{t["automatizalo"] + .1},1,0.5]]\' '
                 'style="height:100%;width:0;background:repeating-linear-gradient(90deg,#46e6ff 0 18px,transparent 18px 24px)"></div></div>'
                 f'<div class="vt" style="font-size:46px"><span data-n=\'[[{t["subes"]},0],[{t["automatizalo"]},2,{t["automatizalo"] - t["subes"]}],[{t["automatizalo"] + .1},8,0.5]]\' data-f="i">0</span> / 8 SERVIDORES</div>',
                 60, 400, t['subes'], t['automatizalo'] - .05, w=600, fx='wipe')
          + caja('AUTOMATÍZALO ▶▶', 60, 400, t['automatizalo'], 547.15, fx='pop', cls='oro tt', st='font-size:76px')
          + leccion(t['y3'], 552.85, 'SI UNA ALERTA ES IMPORTANTE…', w=860, rec=False)
          + caja('<span class="led r" data-bk=".25,99" style="display:inline-block;width:30px;height:30px;margin-right:18px"></span>QUE SUENE COMO ALERTA',
                 60, 400, t['suene'] - .1, 552.85, fx='pop', cls='rojo tt', st='font-size:60px')
          + nr('NO COMO UN CORREO MÁS', 60, 530, 58, t['no3'], 552.85, color=ORO, cls='ol')
          + pin(t['suene'] + .2, 552.85, [13.6, 3.2, -8.6], 'ALERTA', 'que suene', dx=160, dy=190, ac=ROJO))
    # puente al último
    b += (tt('Y LLEGAMOS AL ÚLTIMO…', 60, 180, 90, t['llegamos'], S_FIN + 1, cls='ol')
          + caja('ESTE NO ES DINERO', 60, 330, t['este'], S_FIN + 1, fx='flip', cls='rojo tt', st='font-size:66px')
          + nr('POR ESO LO DEJÉ HASTA EL FINAL', 60, 460, 56, t['poreso'], S_FIN + 1, color=ORO, cls='ol'))
    return b


def pagina(S0, S1, ticker=TICKER_K, vel=150, **kw):
    return lambda: A.pagina(S0, S1, capas, MUNDO, cap=CAP, glitches=GLITCHES, modos=MODOS, fechas=FECHAS, warps=WARPS,
                            ticker_txt=ticker, ticker_vel=vel, **kw)


PAGINAS = [('c2-01', 463.5, 472.4, pagina(463.5, 472.4, entra=False)),
           ('c2-02', 472.4, 484.4, pagina(472.4, 484.4)),
           ('c2-03', 484.4, 498.0, pagina(484.4, 498.0)),
           ('c2-04', 498.0, 510.8, pagina(498.0, 510.8)),
           ('c2-05', 510.8, 522.25, pagina(510.8, 522.25)),
           ('c2-06', 522.25, 535.7, pagina(522.25, 535.7, ticker=TICKER_O, vel=600)),
           ('c2-07', 535.7, 547.2, pagina(535.7, 547.2)),
           ('c2-08', 547.2, S_FIN, pagina(547.2, S_FIN))]

if __name__ == '__main__':
    A.escribe(CAP, PAGINAS)
