"""Archivo #11 · Apolo 11, las alarmas 1202 (1969) — estilo «Cine» (cine.py + cine.js): documental 3D cinematográfico vertical.
Escribe en archivo/11/animaciones/ con prefijo «av11-». El mundo 3D (planos con corte seco) vive en archivo11-apolo-cine.js.

Gancho: el DSKY (la computadora de guía) con «1202» parpadeando en rojo sobre la luna que se acerca → el Eagle bajando con la
cuenta «3 MIN» → la alarma en el DSKY → códigos que salen disparados uno tras otro → 7 bandejas encendidas y la octava que no
cabe → el casco de Aldrin → el Eagle con «1969» en el horizonte → el botón ABORT («¿fácil, no?») → «PUES NO.»: la etapa de
ascenso se separa, sube y la luna se queda abajo → la pila de código de Margaret Hamilton (tan alta como ella) en el MIT → el
listado con BAILOUT circulado → las bandejas en rojo, el software suelta las que pueden esperar (caen) y reinicia solo las
importantes → la cocina en hora pico (postres a un lado, salen los platos fuertes) → control de misión → Jack Garman: GO →
siguen bajando, CONTACT LIGHT → la lección (la bandeja que se suelta primero) → el Eagle ya en la luna con las alarmas → la
huella → «no como tú con tu ex» (la bandeja TU EX que no sale) → BLOOPER: sala de cine, la película se pausa, aparece
«¿BORRAR ESTO?», el cursor le da a BORRAR, el chiste se va borrando, «no, mentira»: rebobina y le da a DÉJALO → vuelve al gancho
(el último cuadro es el primero).

Uso: SOLO_HTML=1 python3 cli/animaciones/ejemplos/archivo11-apolo-cine.py [ids…]   (sin SOLO_HTML captura los .webm: NO en la Mac de Armando)
"""
import json, os, sys
os.environ.setdefault('SALIDA', os.path.expanduser('~/Documents/Videos/archivo/11/animaciones'))
os.environ.setdefault('REL', 'archivo/11/animaciones')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import cine as C
from cine import rot, mono, chip, num, barra, W, AMBAR, ROJO, VERDE, CIAN

C.configura(11, 'b', pre='av11-')
FIN = 81.9                                   # voz (79.33) + cierre; el último cuadro repite el primero (bucle)
assert 2.2 < FIN - C.fin_voz() < 3.2, C.fin_voz()

# ------------------------------------------------------------------ palabras de la voz
T = dict(
    faltan=W('faltan'), tres=W('3'), minutos=W('minutos'), nave=W('nave'), toque=W('toque'), luna=W('luna'), computadora=W('computadora'), empieza=W('empieza'),
    lanzar=W('lanzar'), alarmas=W('alarmas'), una=W('una', 6), tras=W('tras'), otra=W('otra'),
    estaba=W('estaba'), siete=W('siete'), cosas=W('cosas'), vez=W('vez'), astronauta=W('astronauta'), pedir=W('pedir'), octava=W('octava'),
    ese=W('ese'), buzz=W('buzz'), aldrin=W('aldrin'), esa=W('esa'), apolo=W('apolo'), once=W('11'), y1969=W('1969'),
    facil=W('facil'), cancela=W('cancela'), aterrizaje=W('aterrizaje'), ya=W('ya'),
    pues=W('pues'), no2=W('no', 25.4), cancelar=W('cancelar'), regresar=W('regresar'), sin=W('sin'), pisar=W('pisar'), luna2=W('luna', 27.9),
    pero=W('pero'), software=W('software'), dirigio=W('dirigio'), margaret=W('margaret'), hamilton=W('hamilton'), mit=W('mit'), ysu=W('y', 33.3), equipo=W('equipo'),
    pensando=W('pensando'), algo=W('algo'), fallar=W('fallar'),
    cuando=W('cuando'), saturo=W('saturo'), software2=W('software', 40), solto=W('solto'), podia=W('podia'), esperar=W('esperar'), volvio=W('volvio'),
    arrancar=W('arrancar'), solamente=W('solamente'), importante=W('importante'),
    escomo=W('es', 46.9), cocina=W('cocina'), hora=W('hora'), deja=W('deja'), postres=W('postres'), despues=W('despues'), ysaca=W('y', 50.7), saca=W('saca'),
    primero=W('primero'), platos=W('platos'), fuertes=W('fuertes'),
    en_control=W('en', 54), control=W('control'), ingeniero=W('ingeniero'), jack=W('jack'), garman=W('garman'), entiende=W('entiende'), alarmas3=W('alarmas', 58),
    siguen=W('siguen'), bajando=W('bajando'), al=W('al', 60.4), final=W('final'), si2=W('si', 61), tocan=W('tocan'), luna3=W('luna', 62),
    asi=W('asi'), programas=W('programas'), importante2=W('importante', 64), decide=W('decide'), desde=W('desde'), que_s=W('que', 66.5), suelta=W('suelta'),
    no3=W('no', 68.7), porque=W('porque'), nada=W('nada'), fallara=W('fallara'), llegaron2=W('llegaron', 71), sabia=W('sabia'), soltar=W('soltar'),
    no4=W('no', 75.2), tu=W('tu'), ex=W('ex'), eh=W('eh'), no_eh=W('no', 76.7), cierto=W('cierto'), claude=W('claude'), borra=W('borra'), esto=W('esto'),
    no5=W('no', 78.3), mentira=W('mentira'), si3=W('si', 78.6), dejalo=W('dejalo'), FIN=FIN)

# ------------------------------------------------------------------ cortes entre planos (segundos del video final)
T.update(
    e1=.42, a1=T['computadora'] - .3, a2=T['una'] - .1, s1=T['estaba'] - .1, s2=T['astronauta'] - .39, b1=T['ese'] - .1, b2=T['esa'] - .44,
    f1=T['facil'] - .1, f2=T['pues'] - .08, f3=T['sin'] - .1, h1=T['pero'] - .1, h2=T['ysu'] - .03, o1=T['cuando'] - .1, o2=T['software2'] - .3,
    o3=T['volvio'] - .23, k1=T['escomo'] - .1, k2=T['deja'] - .1, k3=T['ysaca'] - .06, j1=T['en_control'] - .1, j2=T['jack'] - .3, l1=T['siguen'] - .1,
    l2=T['al'] - .1, m1=T['asi'] - .12, m2=T['decide'] - .1, n1=T['no3'] - .1, n2=T['llegaron2'] - .1, x1=T['no4'] - .1, x2=T['eh'] - .08,
    z1=T['dejalo'] + .55, dlg0=T['claude'] - .08, dlg1=T['dejalo'] + .1)
T = {k: round(v, 3) for k, v in T.items()}

MUNDO = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'archivo11-apolo-cine.js')).read()
SFX = []


def S(tt, tipo, dur=None, g=1, f=None):
    SFX.append({'t': round(tt, 3), 'tipo': tipo, 'g': g, **({'dur': round(dur, 3)} if dur else {}), **({'f': f} if f else {})})


# el gancho: idéntico en el cuadro 0 y en el último (fx 'corte': sin animación de entrada)
def gancho(t0, t1):
    return chip('ALARMA DE PROGRAMA', 70, 320, t0, t1, bg=ROJO, px=44, fx='corte') + rot('1202', 64, 400, 300, t0, t1, 'corte', color=ROJO)


# ------------------------------------------------------------------ páginas
def p1():
    b = (gancho(0, T['e1'])
         + num([[T['e1'], 180], [T['a1'], 180 - (T['a1'] - T['e1']), 'l']], 70, 320, 58, T['e1'], T['a1'], f='t', pre='T− ', cls='mo', color=AMBAR)
         + rot('3 MIN', 64, 400, 300, T['tres'], T['a1'])
         + chip('PARA TOCAR LA LUNA', 70, 740, T['toque'] - .1, T['a1'], bg=CIAN, px=44)
         + chip('LA COMPUTADORA', 70, 320, T['computadora'], T['a2'], bg=CIAN, px=44)
         + chip('EMPIEZA A LANZAR', 70, 400, T['empieza'], T['a2'], bg=AMBAR, px=44, osc=True)
         + rot('ALARMAS', 64, 480, 200, T['alarmas'], T['a2'], color=ROJO)
         + rot('UNA', 64, 330, 200, T['una'], T['s1'])
         + rot('TRAS OTRA', 64, 540, 180, T['tras'], T['s1'], color=ROJO))
    return C.pagina(0, T['s1'], b, MUNDO, T)


def p2():
    b = (chip('ESTABA HECHA PARA', 70, 320, T['estaba'], T['s2'], bg=CIAN, px=44)
         + rot('7 COSAS', 64, 400, 220, T['siete'], T['s2'], color=VERDE)
         + rot('A LA VEZ', 64, 620, 150, T['vez'] - .14, T['s2'])
         + chip('UN ASTRONAUTA LE PIDE', 70, 320, T['astronauta'], T['b1'], bg=AMBAR, px=42)
         + rot('LA OCTAVA', 64, 400, 190, T['octava'], T['b1'], color=ROJO)
         + chip('ESE ASTRONAUTA ES', 70, 320, T['ese'], T['b2'], bg=AMBAR, px=44)
         + rot('BUZZ', 64, 400, 230, T['buzz'], T['b2'])
         + rot('ALDRIN', 64, 620, 230, T['aldrin'], T['b2'], color=AMBAR)
         + chip('ESA NAVE ES EL', 70, 320, T['esa'], T['f1'], bg=CIAN, px=44)
         + rot('APOLO 11', 64, 400, 210, T['apolo'], T['f1'])
         + chip('MÓDULO LUNAR «EAGLE»', 70, 620, T['once'] + .2, T['f1'], bg=AMBAR, px=40, osc=True)
         + rot('EN 1969', 64, 1060, 220, T['y1969'] - .15, T['f1'], color=AMBAR))
    return C.pagina(T['s1'], T['f1'], b, MUNDO, T)


def p3():
    b = (rot('¿FÁCIL, NO?', 64, 330, 180, T['facil'], T['f2'])
         + chip('SE CANCELA EL ATERRIZAJE', 70, 540, T['cancela'], T['f2'], bg=ROJO, px=40)
         + rot('Y YA.', 64, 620, 180, T['ya'] - .1, T['f2'], color=AMBAR)
         + rot('PUES NO.', 64, 330, 210, T['pues'], T['f3'], color=ROJO)
         + chip('CANCELAR ERA REGRESAR', 70, 560, T['cancelar'], T['f3'], bg=AMBAR, px=44)
         + rot('SIN PISAR', 64, 330, 190, T['sin'], T['h1'])
         + rot('LA LUNA', 64, 520, 190, T['luna2'] - .1, T['h1'], color=CIAN))
    return C.pagina(T['f1'], T['h1'], b, MUNDO, T)


def p4():
    b = (chip('EL SOFTWARE LO DIRIGIÓ', 70, 320, T['software'], T['h2'], bg=AMBAR, px=42)
         + rot('MARGARET', 64, 400, 170, T['margaret'], T['h2'])
         + rot('HAMILTON', 64, 560, 170, T['hamilton'], T['h2'], color=AMBAR)
         + chip('EN EL MIT', 70, 760, T['mit'] - .2, T['h2'], bg=CIAN, px=50)
         + chip('Y SU EQUIPO LO HIZO', 70, 320, T['ysu'], T['o1'], bg=AMBAR, px=44)
         + rot('PENSANDO QUE', 64, 400, 130, T['pensando'], T['o1'])
         + rot('ALGO IBA A', 64, 530, 150, T['algo'], T['o1'])
         + rot('FALLAR', 64, 690, 220, T['fallar'] - .05, T['o1'], color=ROJO))
    return C.pagina(T['h1'], T['o1'], b, MUNDO, T)


def p5():
    b = (chip('CUANDO LA COMPUTADORA', 70, 320, T['cuando'], T['o2'], bg=CIAN, px=42)
         + rot('SE SATURÓ', 64, 400, 190, T['saturo'], T['o2'], color=ROJO)
         + chip('EL SOFTWARE', 70, 320, T['software2'], T['o3'], bg=AMBAR, px=44)
         + rot('SOLTÓ', 64, 400, 230, T['solto'], T['o3'])
         + chip('LO QUE PODÍA ESPERAR', 70, 640, T['podia'] - .3, T['o3'], bg=AMBAR, px=44, osc=True)
         + chip('VOLVIÓ A ARRANCAR', 70, 320, T['volvio'], T['k1'], bg=VERDE, px=44)
         + rot('SOLO LO', 64, 400, 170, T['solamente'], T['k1'])
         + rot('IMPORTANTE', 64, 570, 170, T['importante'], T['k1'], color=VERDE))
    return C.pagina(T['o1'], T['k1'], b, MUNDO, T)


def p6():
    b = (chip('ES COMO…', 70, 320, T['escomo'], T['k2'], bg=AMBAR, px=46, osc=True)
         + rot('UNA COCINA', 64, 400, 150, T['cocina'], T['k2'])
         + rot('EN HORA PICO', 64, 550, 140, T['hora'], T['k2'], color=AMBAR)
         + rot('LOS POSTRES', 64, 330, 150, T['postres'] - .15, T['k3'])
         + chip('PARA DESPUÉS', 70, 490, T['despues'], T['k3'], bg=CIAN, px=48)
         + rot('PRIMERO', 64, 330, 200, T['primero'], T['j1'], color=VERDE)
         + rot('PLATOS FUERTES', 64, 540, 120, T['platos'], T['j1'])
         + chip('CONTROL DE MISIÓN', 70, 320, T['control'], T['j2'], bg=CIAN, px=46)
         + chip('EL INGENIERO', 70, 320, T['ingeniero'], T['l1'], bg=AMBAR, px=44)
         + rot('JACK', 64, 400, 200, T['jack'], T['l1'])
         + rot('GARMAN', 64, 590, 200, T['garman'], T['l1'], color=AMBAR)
         + chip('ENTIENDE ESAS ALARMAS', 70, 810, T['entiende'], T['l1'], bg=VERDE, px=40))
    return C.pagina(T['k1'], T['l1'], b, MUNDO, T)


def p7():
    b = (rot('SIGUEN', 64, 330, 200, T['siguen'], T['l2'])
         + rot('BAJANDO', 64, 530, 200, T['bajando'], T['l2'], color=AMBAR)
         + chip('AL FINAL', 70, 320, T['final'] - .1, T['m1'], bg=AMBAR, px=44)
         + rot('SÍ TOCAN', 64, 400, 190, T['si2'], T['m1'])
         + rot('LA LUNA', 64, 590, 190, T['luna3'] - .1, T['m1'], color=CIAN)
         + chip('CONTACT LIGHT', 70, 810, T['tocan'], T['m1'], bg=CIAN, px=44, parpadea=(.12, .6))
         + chip('ASÍ QUE…', 70, 320, T['asi'], T['m2'], bg=AMBAR, px=46)
         + rot('SI PROGRAMAS', 64, 400, 140, T['programas'] - .1, T['m2'])
         + rot('ALGO IMPORTANTE', 64, 540, 112, T['importante2'] - .2, T['m2'], color=AMBAR)
         + rot('DECIDE', 64, 330, 200, T['decide'], T['n1'])
         + rot('DESDE HOY', 64, 530, 160, T['desde'], T['n1'], color=AMBAR)
         + chip('QUÉ SE SUELTA PRIMERO', 70, 720, T['que_s'], T['n1'], bg=AMBAR, px=42))
    return C.pagina(T['l1'], T['n1'], b, MUNDO, T)


# diálogo del blooper y cursor: los mueve el mundo JS (función blooper) cuadro a cuadro; no llevan la clase .r
DLG = ('<style>#dlg{position:absolute;left:110px;top:900px;width:760px;visibility:hidden;transform-origin:50% 60%;background:#07080c;border:6px solid #ffb21e;'
       'box-shadow:12px 14px 0 #000;padding:30px 34px 34px}#dlg h1{font:400 92px/1 Anton,sans-serif;color:#fff;text-transform:uppercase;letter-spacing:.01em}'
       '#dlg p{font:800 30px/1.2 "JetBrains Mono",monospace;color:#ffb21e;margin:12px 0 26px}#dlg .bt{display:flex;gap:40px}'
       '#dlg .bt div{flex:1;text-align:center;font:800 46px/1 "JetBrains Mono",monospace;padding:22px 0;transition:none}'
       '#bB{background:#ff3b2f;color:#07080c}#bD{background:#07080c;color:#3dff9a;border:5px solid #3dff9a}'
       '#dlg .bt div.on{outline:6px solid #fff;transform:scale(1.07)}'
       '#cur{position:absolute;left:0;top:0;width:78px;height:96px;visibility:hidden;transform-origin:0 0;z-index:9}</style>'
       '<div id="dlg"><h1>¿Borrar esto?</h1><p>«NO COMO TÚ CON TU EX.»</p><div class="bt"><div id="bB">BORRAR</div><div id="bD">DÉJALO</div></div></div>'
       '<svg id="cur" viewBox="0 0 26 32"><path d="M2 2 L2 26 L8 20 L12 30 L16 28 L12 18 L21 18 Z" fill="#fff" stroke="#07080c" stroke-width="2.4" stroke-linejoin="round"/></svg>')


def p8():
    b = (rot('NO LLEGARON', 64, 330, 150, T['no3'], T['n2'])
         + rot('PORQUE NADA', 64, 480, 140, T['porque'], T['n2'])
         + rot('FALLARA', 64, 630, 190, T['fallara'], T['n2'], color=ROJO)
         + barra(50, 720, 700, 30, T['fallara'] + .45, T['n2'], bg=ROJO, d=.12)
         + rot('LLEGARON', 64, 330, 190, T['llegaron2'], T['x1'], color=VERDE)
         + rot('PORQUE SABÍA', 64, 520, 140, T['sabia'] - .3, T['x1'])
         + rot('QUÉ SOLTAR', 64, 660, 180, T['soltar'] - .1, T['x1'], color=AMBAR)
         + rot('NO COMO TÚ', 64, 330, 170, T['no4'], T['x2'])
         + rot('CON TU EX.', 64, 510, 170, T['tu'], T['x2'], color=ROJO)
         + rot('SE QUEDA.', 64, 330, 200, T['dejalo'] + .12, T['z1'], color=VERDE)
         + chip('SÍGUEME PARA MÁS ARCHIVOS', 70, 320, T['z1'] + .1, FIN - .95, bg=AMBAR, px=42)
         + gancho(FIN - .95, FIN + 1)
         + DLG)
    return C.pagina(T['n1'], FIN, b, MUNDO, T)


PAGINAS = [('p01-gancho', 0.0, T['s1'], p1), ('p02-octava', T['s1'], T['f1'], p2), ('p03-abortar', T['f1'], T['h1'], p3), ('p04-hamilton', T['h1'], T['o1'], p4),
           ('p05-soltar', T['o1'], T['k1'], p5), ('p06-cocina', T['k1'], T['l1'], p6), ('p07-contacto', T['l1'], T['n1'], p7), ('p08-final', T['n1'], FIN, p8)]


# ───────── efectos ligados a lo que se ve (vocabulario de cli/efectos-reales.py): pocos y con peso, nada de fondo continuo
def efectos():
    # gancho y descenso
    S(0, 'alarma', .42, g=.5); S(0, 'bum', g=.7); S(T['e1'], 'whoosh', .4, g=.5); S(T['tres'], 'golpe', g=.9); S(T['e1'] + .1, 'cohete', T['a1'] - T['e1'] - .2, g=.35)
    S(T['a1'], 'whoosh', .4, g=.4); S(T['computadora'] + .1, 'teclado', g=.6); S(T['computadora'] + .5, 'teclado', g=.5); S(T['empieza'] + .1, 'clic', g=.6)
    S(T['alarmas'] - .05, 'alarma', 1.0, g=.6); S(T['alarmas'] - .05, 'golpe', g=.9)
    for i in (0, 2, 4):
        S(T['a2'] + i * .34, 'alarma', .3, g=.45)
    # siete y la octava
    S(T['s1'], 'zumbido', 1.2, g=.3)
    for i in (0, 3, 6):
        S(T['siete'] + i * .09, 'clic', g=.8)
    S(T['vez'], 'enciende', g=.6); S(T['pedir'] - .2, 'riser', T['octava'] + .05 - T['pedir'] + .2, g=.7); S(T['octava'] + .05, 'metal', g=1)
    S(T['octava'] + .07, 'golpe', g=.9); S(T['octava'] + .1, 'chispa', .6, g=.6); S(T['octava'] + .2, 'alarma', .9, g=.4)
    S(T['b1'], 'whoosh', .5, g=.4); S(T['aldrin'], 'golpe', g=.7)
    S(T['b2'], 'whoosh', .6, g=.5); S(T['b2'] + .1, 'cohete', T['f1'] - T['b2'] - .3, g=.3); S(T['y1969'], 'bum', g=1); S(T['y1969'] + .02, 'golpe', g=.8)
    # abortar
    S(T['f1'], 'whoosh', .4, g=.4); S(T['facil'], 'pop', g=.5); S(T['cancela'], 'metal', g=.8); S(T['cancela'] + .05, 'clic', g=.7); S(T['ya'], 'clic', g=1); S(T['ya'] + .02, 'enciende', g=.7)
    S(T['pues'] - .04, 'golpe', g=1); S(T['no2'], 'bum', g=1); S(T['cancelar'], 'explosion', g=.5); S(T['cancelar'] + .05, 'cohete', T['h1'] - T['cancelar'], g=.8)
    S(T['f3'], 'whoosh', .8, g=.6); S(T['luna2'], 'viento', 1.2, g=.35)
    # Margaret Hamilton
    S(T['h1'], 'papel', g=.6); S(T['margaret'] + .25, 'riser', .5, g=.4); S(T['hamilton'], 'golpe', g=.7)
    S(T['h2'], 'hoja', g=.7); S(T['pensando'] + .3, 'papel', g=.5); S(T['algo'] + .2, 'tinta', g=.7); S(T['fallar'], 'golpe', g=.8)
    # se satura, suelta, reinicia
    S(T['o1'], 'zumbido', T['o2'] - T['o1'], g=.4); S(T['saturo'] - .1, 'chispa', 1.2, g=.6); S(T['saturo'], 'alarma', 1.4, g=.5); S(T['saturo'] + .02, 'golpe', g=.8)
    for i, tt in enumerate([T['solto'], T['solto'] + .45, T['podia'] + .1, T['esperar'] + .05]):
        S(tt + .2, 'whoosh', .5, g=.45); S(tt + .7, 'metal', g=.35)
    S(T['volvio'], 'apagon', g=1); S(T['arrancar'], 'enciende', g=.9)
    for i in (0, 3):
        S(T['arrancar'] + .12 + i * .16, 'clic', g=.7)
    S(T['importante'], 'check', g=1)
    # cocina
    S(T['k1'], 'whoosh', .4, g=.4); S(T['cocina'], 'fuego', 2.0, g=.35)
    for i in range(2):
        S(T['k1'] + .3 + i * .9, 'papel', g=.45)
    S(T['postres'] - .1, 'whoosh', .6, g=.45)
    S(T['platos'] - .25, 'whoosh', .6, g=.45)
    S(T['primero'], 'tic', g=1); S(T['primero'] + .03, 'metal', g=.4)
    # control de misión
    S(T['j1'], 'whoosh', .6, g=.4); S(T['control'] + .5, 'teclado', g=.4)
    S(T['j2'], 'whoosh', .4, g=.4); S(T['j2'] + .3, 'alarma', 1.2, g=.35); S(T['garman'], 'golpe', g=.6); S(T['entiende'], 'check', g=1); S(T['entiende'] + .03, 'bum', g=.6)
    # contacto
    S(T['l1'], 'cohete', T['l2'] - T['l1'] + .3, g=.5); S(T['l1'] + .3, 'viento', 1.2, g=.35)
    S(T['l2'], 'cohete', T['tocan'] + .25 - T['l2'], g=.6); S(T['tocan'], 'golpe', g=1); S(T['tocan'] + .02, 'enciende', g=.8); S(T['tocan'] + .25, 'apagon', g=.5); S(T['tocan'] + .3, 'escombros', 1.0, g=.4)
    S(T['luna3'], 'bum', g=.8)
    # lección
    S(T['m1'], 'whoosh', .5, g=.4); S(T['programas'], 'teclado', g=.5)
    S(T['m2'], 'whoosh', .4, g=.4); S(T['decide'], 'golpe', g=.7); S(T['suelta'], 'clic', g=.9); S(T['suelta'] + .05, 'whoosh', .45, g=.5)
    # final
    S(T['n1'], 'whoosh', .6, g=.4); S(T['n1'] + .2, 'alarma', 1.0, g=.25); S(T['fallara'] + .45, 'tachon', g=.9)
    S(T['n2'], 'viento', 1.4, g=.3); S(T['llegaron2'], 'bum', g=.7); S(T['sabia'], 'enciende', g=.5); S(T['soltar'], 'check', g=.9)
    S(T['x1'], 'whoosh', .4, g=.5); S(T['ex'], 'metal', g=.7); S(T['ex'] + .35, 'golpe', g=.6); S(T['ex'] + .7, 'metal', g=.4)
    S(T['x2'], 'whoosh', .4, g=.4); S(T['no_eh'], 'tic', g=.8); S(T['dlg0'], 'pop', g=.9); S(T['esto'], 'clic', g=1); S(T['esto'] + .05, 'tachon', g=.6)
    S(T['no5'], 'golpe', g=.6); S(T['mentira'], 'rebobina', .35, g=.8); S(T['dejalo'], 'clic', g=1); S(T['dejalo'] + .12, 'sello', g=1)
    S(T['z1'], 'whoosh', .5, g=.5); S(FIN - .95, 'alarma', .9, g=.45); S(FIN - .95, 'bum', g=.6)


if __name__ == '__main__':
    efectos()
    ovs = C.escribe(PAGINAS, FIN)
    if len(sys.argv) < 2:
        json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(C.C['OUT'], 'efectos.json'), 'w'), indent=0, ensure_ascii=False)
    print(f'FIN {FIN} · {len(PAGINAS)} páginas · {len(SFX)} efectos')
