"""Archivo #09 · Therac-25 (1985–1987) — estilo «Cine» (cine.py + cine.js): documental 3D cinematográfico vertical.
Escribe en archivo/9/animaciones/ con prefijo «av9-». El mundo 3D (32 planos con corte seco) vive en archivo09-therac-cine.js.

Historia TRÁGICA: tono sobrio, paleta de hospital fría y el rojo solo para la radiación y los golpes. Los pacientes nunca se
ven de frente (silueta bajo la sábana, la camilla vacía, el monitor del circuito cerrado).

Gancho: la consola con «MALFUNCTION 54» y, en el monitor del circuito cerrado, el haz rojo sobre el paciente → la operadora de
espaldas → el paciente bajo el cabezal → tecleo: X se corrige a E y el cronómetro no llega a 8 s → el haz se enciende →
SOBREDOSIS → tres expedientes que se abren → calendario 1985 → 1987 (seis hojas) → la máquina → la placa AECL · Canadá →
expediente 01 → el plato giratorio que se queda a medias → la comanda que cambias con la hamburguesa ya en la sartén → el haz
pasa sin el filtro (fantasma cian) → «CORREGIDO» → PUES NO. → el odómetro que sube, topa en 255 y vuelve a 000 → el haz otra
vez → expediente 03 → el cerrojo de acero de las máquinas de antes bloquea el botón → la empresa lo quita y cae al piso → solo
queda un cable a un `if` → 1 cubo normal contra una torre de 250 → seis camillas vacías, seis luces; se apagan tres → la línea
de código sobre el paciente → el cerrojo regresa → «if» que parpadea contra un candado que cierra → vuelve al cuadro del gancho.

Uso: SOLO_HTML=1 python3 cli/animaciones/ejemplos/archivo09-therac-cine.py [ids…]   (sin SOLO_HTML captura los .webm: NO en la Mac de Armando)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
os.environ.setdefault('SALIDA', os.path.expanduser('~/Documents/Videos/archivo/9/animaciones'))
os.environ.setdefault('REL', 'archivo/9/animaciones')
import cine as C
from cine import rot, mono, chip, num, barra, W, AMBAR, ROJO, VERDE, CIAN, HUESO

C.configura(9, '', pre='av9-')
FIN = 85.7                                   # voz (83.19) + cierre; el último cuadro repite el primero (bucle)
assert 2.2 < FIN - C.fin_voz() < 3.2, C.fin_voz()

# ------------------------------------------------------------------ palabras de la voz
T = dict(
    hospital=W('hospital'), operadora=W('operadora'), paciente=W('paciente'), cancer=W('cancer'), corrige=W('corrige'), dato=W('dato'),
    menos=W('menos'), m8=W('8'), segundos=W('segundos'), maquina=W('maquina'), da=W('da'), sobredosis=W('sobredosis'), radiacion1=W('radiacion'),
    nofue=W('no', 9.5), error=W('error'), fueron=W('fueron'), tres=W('tres'), paso=W('paso'), y85=W('1985'), y87=W('1987'), therac=W('therac-25'),
    una=W('una', 18.5), empresa=W('empresa'), canada=W('canada'), primero=W('primero'), cambio=W('cambio'), rapido=W('rapido'), quedaba=W('quedaba'),
    medias=W('medias'), escomo=W('es', 25.9), cambiar=W('cambiar'), pedido=W('pedido'), cocina=W('cocina'), preparando=W('preparando'),
    radiacion=W('radiacion', 30), salia=W('salia'), sin=W('sin'), pieza=W('pieza'), enfrente=W('enfrente'), empresa2=W('empresa', 35),
    corrige2=W('corrige', 35), falla=W('falla'), ya=W('ya', 36.5), pues=W('pues'), no=W('no', 37.8), segundo=W('segundo', 38.5), contador=W('contador'),
    fijo=W('fijo'), sumando=W('sumando'), llegaba=W('llegaba'), tope=W('tope'), regresaba=W('regresaba'), cero=W('cero'), falla2=W('falla', 45),
    volvia=W('volvia'), tercero=W('tercero'), peor=W('peor'), maquinas=W('maquinas'), antes=W('antes'), seguro=W('seguro'), fisico=W('fisico'),
    algo=W('algo'), mal=W('mal'), nodejaba=W('no', 53.9), disparar=W('disparar'), esta=W('esta', 55.5), empresa3=W('empresa', 56), quito=W('quito'),
    todo=W('todo', 58.5), manos=W('manos'), software=W('software'), dosis=W('dosis'), n250=W('250'), veces=W('veces'), normal=W('normal'),
    hubo=W('hubo'), n6=W('6'), sobredosis2=W('sobredosis', 67), n3=W('3', 69), casos=W('casos'), murieron=W('murieron'), asi=W('asi', 72.5),
    codigo=W('codigo', 73), unico=W('unico'), cuida=W('cuida'), persona=W('persona'), ponle=W('ponle'), seguro2=W('seguro', 76.5), nosea=W('no', 77.5),
    codigo2=W('codigo', 78.5), un=W('un', 80), iff=W('if'), no3=W('no', 81), candado=W('candado'), FIN=FIN)

# ------------------------------------------------------------------ cortes entre planos (segundos del video final)
T.update(
    g2=W('una', 1.0) - .1, g3=T['paciente'] - .12, g4=T['corrige'] - .1, g5=W('y', 5.8) - .1, g6=T['sobredosis'] - .1,
    e1=W('y', 9.5) - .1, e2=T['fueron'] - .1, d1=T['paso'] - .1, d2=W('con', 16) - .1, d3=T['una'] - .1,
    f1=W('el', 22) - .1, f2=W('con', 22.5) - .1, f3=T['escomo'] - .1, f4=W('y', 30.2) - .1,
    r1=W('la', 35.2) - .1, r2=T['pues'] - .1, r3=W('el', 38.5) - .1, r4=T['llegaba'] - .1, r4b=W('y', 44.8) - .1,
    s0=W('y', 47.5) - .1, s1=W('las', 49.6) - .1, s2=W('si', 52.5) - .1, s3=W('en', 55.7) - .1, s4=W('y', 58.5) - .1,
    x1=W('las', 61.7) - .1, x2=T['hubo'] - .1, x3=W('y', 68.7) - .1,
    l1=T['asi'] - .1, l2=T['ponle'] - .1, l3=T['un'] - .1, l4=83.4)
T = {k: round(v, 3) for k, v in T.items()}

MUNDO = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'archivo09-therac-cine.js')).read()
SFX = []


def S(tt, tipo, dur=None, g=1, f=None):
    SFX.append({'t': round(tt, 3), 'tipo': tipo, 'g': g, **({'dur': round(dur, 3)} if dur else {}), **({'f': f} if f else {})})


SOBRE = lambda t0, t1, fx='corte': rot('SOBREDOSIS', 60, 300, 172, t0, t1, fx, color=ROJO)


# ------------------------------------------------------------------ páginas
def p1():
    b = (SOBRE(0, T['g2'])
         + chip('EN UN HOSPITAL', 70, 1210, T['hospital'], T['g2'], bg=CIAN, px=44)
         + chip('UNA OPERADORA', 70, 320, T['operadora'] - .05, T['g3'], bg=CIAN, px=46)
         + chip('UN PACIENTE', 70, 1060, T['paciente'], T['g4'], bg=HUESO, px=46)
         + rot('CON CÁNCER', 64, 1140, 140, T['cancer'] - .05, T['g4'])
         + chip('CORRIGE UN DATO', 70, 320, T['corrige'], T['g5'], bg=AMBAR, px=46)
         + mono('BEAM TYPE: X → E', 70, 1200, 54, T['dato'] + .05, T['g5'], 'tecla', color=AMBAR, cps=40)
         + num([[T['g4'] + .2, 0], [T['g5'] - .25, 7.62, 'o']], 64, 396, 150, T['menos'] - .2, T['g5'], f='t', cls='mo', color='#fff')
         + rot('MENOS DE 8 S', 64, 590, 120, T['menos'], T['g5'], st='text-transform:none')
         + chip('Y LA MÁQUINA LE DA', 70, 320, T['maquina'] - .1, T['g6'], bg=HUESO, px=46)
         + rot('UNA', 64, 380, 110, T['sobredosis'] - .1, T['e1'])
         + rot('SOBREDOSIS', 64, 480, 172, T['sobredosis'], T['e1'], color=ROJO)
         + chip('DE RADIACIÓN', 70, 690, T['radiacion1'] - .05, T['e1'], bg=ROJO, px=54))
    return C.pagina(0, T['e1'], b, MUNDO, T)


def p2():
    b = (rot('NO FUE SOLO', 64, 330, 124, T['nofue'], T['e2'])
         + rot('UN ERROR', 64, 460, 176, T['error'] - .05, T['e2'], color=AMBAR)
         + rot('FUERON', 64, 330, 130, T['fueron'], T['d1'])
         + rot('TRES', 64, 460, 300, T['tres'], T['d1'], color=ROJO)
         + chip('PASÓ ENTRE', 70, 320, T['paso'], T['d2'], bg=CIAN, px=46)
         + rot('1985', 64, 1110, 200, T['y85'], T['d2'])
         + rot('— 1987', 470, 1110, 200, T['y87'], T['d2'], color=AMBAR)
         + chip('CON EL', 70, 320, T['d2'] + .1, T['d3'], bg=CIAN, px=46)
         + rot('THERAC-25', 64, 396, 190, T['therac'], T['d3'])
         + chip('UNA MÁQUINA DE UNA EMPRESA DE', 70, 320, T['una'], T['f1'], bg=CIAN, px=38)
         + rot('CANADÁ', 64, 1060, 220, T['canada'] - .05, T['f1'], color=AMBAR))
    return C.pagina(T['e1'], T['f1'], b, MUNDO, T)


def p3():
    b = (rot('EL PRIMERO', 64, 330, 170, T['primero'] - .05, T['f2'])
         + chip('UN CAMBIO TAN RÁPIDO', 70, 320, T['cambio'] - .1, T['f3'], bg=AMBAR, px=44)
         + rot('SE QUEDABA', 64, 400, 120, T['quedaba'] - .05, T['f3'])
         + rot('A MEDIAS', 64, 520, 170, T['medias'], T['f3'], color=AMBAR)
         + chip('ES COMO…', 70, 320, T['escomo'], T['f4'], bg=AMBAR, px=46, osc=True)
         + rot('CAMBIAR', 64, 396, 150, T['cambiar'], T['cocina'] - .3)
         + rot('TU PEDIDO', 64, 540, 150, T['pedido'] - .05, T['cocina'] - .3, color=AMBAR)
         + chip('CUANDO LA COCINA YA LO ESTÁ', 70, 396, T['cocina'] - .3, T['f4'], bg=HUESO, px=40)
         + rot('PREPARANDO', 64, 470, 150, T['preparando'] - .1, T['f4'], color=AMBAR)
         + chip('LA RADIACIÓN SALÍA', 70, 320, T['radiacion'], T['r1'], bg=ROJO, px=46)
         + rot('SIN LA PIEZA', 64, 396, 150, T['sin'], T['r1'])
         + chip('QUE DEBÍA IR ENFRENTE', 70, 1180, T['pieza'] + .4, T['r1'], bg=CIAN, px=44))
    return C.pagina(T['f1'], T['r1'], b, MUNDO, T)


def p4():
    b = (chip('LA EMPRESA CORRIGE ESA FALLA', 70, 320, T['empresa2'], T['r2'], bg=HUESO, px=38)
         + rot('Y YA.', 64, 1080, 200, T['ya'] - .05, T['r2'], color=VERDE)
         + rot('PUES NO.', 64, 330, 230, T['no'] - .05, T['r3'], color=ROJO)
         + rot('EL SEGUNDO', 64, 330, 150, T['segundo'] - .05, T['contador'] - .1)
         + chip('UN CONTADOR', 70, 320, T['contador'] - .05, T['r4'], bg=AMBAR, px=46)
         + chip('DEBÍA QUEDARSE FIJO', 70, 396, T['fijo'] - .3, T['sumando'] - .1, bg=CIAN, px=44)
         + rot('IBA SUMANDO', 64, 396, 140, T['sumando'] - .05, T['r4'], color=AMBAR)
         + rot('LLEGABA A SU TOPE', 64, 330, 112, T['llegaba'], T['regresaba'] - .1)
         + chip('TOPE: 255', 70, 470, T['tope'] + .05, T['regresaba'] - .1, bg=ROJO, px=50)
         + rot('REGRESABA', 64, 330, 130, T['regresaba'] - .05, T['r4b'])
         + rot('A CERO', 64, 460, 200, T['cero'] - .05, T['r4b'], color=AMBAR)
         + rot('Y LA FALLA', 64, 330, 130, T['r4b'] + .05, T['s0'])
         + rot('VOLVÍA', 64, 460, 220, T['volvia'] - .05, T['s0'], color=ROJO))
    return C.pagina(T['r1'], T['s0'], b, MUNDO, T)


def p5():
    b = (rot('Y EL TERCERO', 64, 330, 140, T['tercero'] - .15, T['s1'])
         + rot('EL PEOR', 64, 470, 230, T['peor'] - .1, T['s1'], color=ROJO)
         + chip('LAS MÁQUINAS DE ANTES', 70, 320, T['maquinas'] - .05, T['s2'], bg=CIAN, px=44)
         + chip('TENÍAN UN', 70, 396, T['seguro'] - .25, T['s2'], bg=HUESO, px=40, osc=True)
         + rot('SEGURO FÍSICO', 64, 466, 130, T['seguro'], T['s2'], color=VERDE)
         + chip('SI ALGO ESTABA MAL', 70, 320, T['algo'] - .1, T['s3'], bg=AMBAR, px=44)
         + rot('NO DEJABA', 64, 1000, 130, T['nodejaba'] - .05, T['s3'])
         + rot('DISPARAR', 64, 1130, 170, T['disparar'] - .05, T['s3'], color=ROJO)
         + chip('EN ESTA, LA EMPRESA', 70, 320, T['esta'] - .05, T['s4'], bg=HUESO, px=44)
         + rot('LO QUITÓ', 64, 396, 200, T['quito'] - .05, T['s4'], color=ROJO)
         + rot('TODO QUEDÓ', 64, 330, 120, T['todo'], T['x1'])
         + rot('EN MANOS DEL', 64, 450, 112, T['manos'] - .2, T['x1'])
         + rot('SOFTWARE', 64, 564, 190, T['software'] - .05, T['x1'], color=CIAN))
    return C.pagina(T['s0'], T['x1'], b, MUNDO, T)


def p6():
    b = (chip('LAS DOSIS LLEGARON A SER', 70, 320, T['dosis'] - .1, T['x2'], bg=HUESO, px=42)
         + chip('HASTA', 70, 396, T['n250'] - .4, T['x2'], bg=AMBAR, px=42, osc=True)
         + num([[T['n250'] - .05, 1], [T['n250'] + .95, 250, 'o']], 64, 466, 260, T['n250'] - .05, T['x2'], pre='×', color=ROJO)
         + rot('VECES', 600, 600, 110, T['veces'], T['x2'], color=ROJO)
         + chip('MÁS DE LO NORMAL', 70, 1200, T['normal'] - .3, T['x2'], bg=VERDE, px=46)
         + chip('HUBO AL MENOS', 70, 320, T['hubo'], T['x3'], bg=HUESO, px=44)
         + rot('6 SOBREDOSIS', 64, 396, 130, T['n6'], T['x3'])
         + rot('EN 3 CASOS', 64, 330, 130, T['n3'] - .05, T['l1'])
         + chip('LOS PACIENTES MURIERON', 70, 470, T['murieron'] - .5, T['l1'], bg=HUESO, px=44))
    return C.pagina(T['x1'], T['l1'], b, MUNDO, T)


def p7():
    b = (chip('ASÍ QUE…', 70, 320, T['asi'], T['l2'], bg=AMBAR, px=46, osc=True)
         + rot('SI TU CÓDIGO ES', 64, 396, 110, T['codigo'] - .2, T['l2'])
         + rot('LO ÚNICO', 64, 510, 170, T['unico'] - .05, T['l2'], color=AMBAR)
         + chip('QUE CUIDA A UNA PERSONA', 70, 1180, T['cuida'] - .1, T['l2'], bg=CIAN, px=42)
         + rot('PONLE UN SEGURO', 64, 330, 112, T['ponle'], T['l3'])
         + rot('QUE NO SEA', 64, 1020, 120, T['nosea'] - .3, T['l3'])
         + rot('CÓDIGO', 64, 1140, 170, T['codigo2'] - .05, T['l3'], color=VERDE)
         + rot('UN IF', 64, 330, 200, T['iff'] - .2, T['no3'] - .05, color=CIAN, st='text-transform:none')
         + rot('NO ES UN', 64, 1000, 130, T['no3'] - .05, T['l4'])
         + rot('CANDADO', 64, 1120, 190, T['candado'] - .05, T['l4'], color=AMBAR)
         + chip('SÍGUEME PARA MÁS ARCHIVOS', 70, 1210, T['l4'] + .05, T['l4'] + 1.4, bg=AMBAR, px=40)
         + SOBRE(T['l4'] + 1.4, T['FIN'] + 1, 'golpe'))
    return C.pagina(T['l1'], T['FIN'], b, MUNDO, T)


PAGINAS = [('p01-gancho', 0.0, T['e1'], p1), ('p02-tres', T['e1'], T['f1'], p2), ('p03-pieza', T['f1'], T['r1'], p3), ('p04-contador', T['r1'], T['s0'], p4),
           ('p05-seguro', T['s0'], T['x1'], p5), ('p06-dosis', T['x1'], T['l1'], p6), ('p07-candado', T['l1'], T['FIN'], p7)]


# ───────── efectos ligados a lo que se ve (vocabulario de cli/efectos-reales.py): sobrios, nada de fondo continuo
def efectos():
    # gancho: el haz encendido en el monitor y la falla en la consola
    S(0, 'bum', g=.8); S(0, 'zumbido', .95, g=.45); S(.05, 'alarma', .9, g=.3)
    S(T['g2'], 'whoosh', .35, g=.35); S(T['g2'] + .5, 'teclado', g=.3)
    S(T['g3'], 'whoosh', .4, g=.35)
    # tecleo: X → E y ENTER a toda velocidad (mismas pulsaciones que el .js)
    S(T['g4'] + .15, 'teclado', g=.55); S(T['g4'] + .35, 'teclado', g=.5)
    TE = T['dato'] + .05
    S(TE - .08, 'teclado', g=.7); S(TE + .02, 'clic', g=.8)
    for i in range(0, 9, 2):
        S(TE + .3 + i * .135, 'teclado', g=.5 + .03 * (i % 3))
    S(T['g5'] - .25, 'tic', g=.7)
    # la máquina dispara
    S(T['g5'], 'whoosh', .3, g=.35); S(T['da'] - .25, 'riser', .25, g=.6); S(T['da'], 'bum', g=1); S(T['da'] + .02, 'zumbido', T['e1'] - T['da'], g=.5)
    S(T['g6'], 'golpe', g=.9); S(T['radiacion1'] + .1, 'alarma', 1.2, g=.35)
    # tres expedientes
    S(T['e1'], 'hoja', g=.5); S(T['error'] + .05, 'papel', g=.7); S(T['error'] + .25, 'sello', g=.9)
    S(T['tres'] + .05, 'papel', g=.6); S(T['tres'] + .25, 'sello', g=.9); S(T['tres'] + .5, 'sello', g=.9)
    # calendario y la máquina
    for tt in (T['y85'] + .32, T['y87'] - .5, T['y87'] - .12):
        S(tt, 'hoja', g=.6)
    S(T['y87'] + .02, 'golpe', g=.6)
    S(T['d2'], 'zumbido', 2.3, g=.3); S(T['therac'], 'bum', g=.7)
    S(T['canada'], 'metal', g=.6)
    # el primero: el plato a medias
    S(T['f1'], 'papel', g=.6); S(T['primero'] + .4, 'sello', g=.8)
    S(T['cambio'] + .1, 'riser', T['medias'] - .3 - T['cambio'], g=.5); S(T['medias'] - .2, 'metal', g=.9)
    # cocina
    S(T['f3'], 'fuego', T['f4'] - T['f3'], g=.35); S(T['cambiar'] + .3, 'hoja', g=.7); S(T['cambiar'] + .45, 'tachon', g=.8); S(T['pedido'] + .1, 'tinta', g=.6)
    # sin la pieza
    S(T['radiacion'], 'bum', g=1); S(T['radiacion'] + .02, 'zumbido', T['r1'] - T['radiacion'], g=.5); S(T['radiacion'] + .05, 'chispa', 1.0, g=.4)
    S(T['pieza'] - .1, 'enciende', g=.6)
    # y ya / PUES NO.
    S(T['r1'], 'hoja', g=.5); S(T['corrige2'] - .1, 'papel', g=.6); S(T['corrige2'] + .47, 'sello', g=1); S(T['ya'], 'check', g=.7)
    S(T['no'] - .05, 'golpe', g=1); S(T['no'] - .04, 'bum', g=1); S(T['no'] - .03, 'enciende', g=.7)
    # el contador
    for i in range(6):
        S(T['contador'] + .1 + i * (T['r4'] - T['contador'] - .2) / 6, 'tic', g=.45 + .02 * (i % 3))
    for i in range(3):
        S(T['r4'] + .1 + i * .2, 'tic', g=.5)
    S(T['tope'] + .05, 'metal', g=1); S(T['tope'] + .06, 'golpe', g=.7)
    S(T['regresaba'], 'rebobina', T['cero'] + .05 - T['regresaba'], g=.6); S(T['cero'] + .05, 'golpe', g=1); S(T['cero'] + .2, 'alarma', 1.0, g=.4)
    S(T['falla2'], 'bum', g=1); S(T['falla2'] + .02, 'zumbido', T['s0'] - T['falla2'], g=.45); S(T['falla2'] + .05, 'chispa', .8, g=.4)
    # el tercero: el seguro físico
    S(T['s0'], 'hoja', g=.5); S(T['peor'] - .1, 'papel', g=.7); S(T['peor'] + .1, 'bum', g=.9)
    S(T['seguro'], 'metal', g=.6)
    for te in (T['mal'] - .05, T['disparar']):
        S(te + .1, 'metal', g=1); S(te + .12, 'chispa', .4, g=.6)
    S(T['quito'] - .25, 'metal', g=.7); S(T['quito'] - .2, 'whoosh', .45, g=.6)
    tc = T['quito'] - .25 + .45 + (2.85 / 9) ** .5
    S(tc, 'metal', g=1); S(tc + .03, 'golpe', g=.8)
    S(T['s4'], 'zumbido', T['x1'] - T['s4'], g=.3); S(T['manos'], 'enciende', g=.6); S(T['software'], 'clic', g=.7)
    # 250 veces
    S(T['dosis'] + .2, 'enciende', g=.5); S(T['n250'] - .2, 'riser', .2, g=.5)
    for i in range(0, 10, 2):
        S(T['n250'] - .05 + i * .085 + .18, 'golpe', g=.45 + .04 * i)
    S(T['n250'] + 1.05, 'bum', g=.9); S(T['normal'], 'zumbido', T['x2'] - T['normal'], g=.25)
    # 6 sobredosis · 3 murieron: sobrio
    for i in range(6):
        S(T['n6'] - .05 + i * .14, 'enciende', g=.55)
    for i, dt in enumerate((.05, .4, .75)):
        S(T['n3'] + dt, 'apagon', g=.7 - i * .05)
    # lección
    S(T['l1'], 'zumbido', 1.5, g=.25); S(T['unico'], 'enciende', g=.5)
    S(T['seguro2'] + .08, 'whoosh', .25, g=.6); S(T['seguro2'] + .28, 'metal', g=1); S(T['seguro2'] + .3, 'golpe', g=.9); S(T['seguro2'] + .5, 'check', g=.8)
    S(T['l3'], 'zumbido', .5, g=.35); S(T['iff'] + .1, 'chispa', .3, g=.35); S(T['no3'] - .25, 'whoosh', .6, g=.45); S(T['candado'] + .1, 'metal', g=1); S(T['candado'] + .12, 'bum', g=.8)
    # bucle: vuelve el haz
    S(T['l4'], 'whoosh', .4, g=.4); S(T['l4'] + .25, 'bum', g=.9); S(T['l4'] + .27, 'zumbido', FIN - T['l4'] - .3, g=.4); S(T['l4'] + 1.4, 'golpe', g=.9); S(T['l4'] + .3, 'alarma', 1.0, g=.3)


if __name__ == '__main__':
    efectos()
    ovs = C.escribe(PAGINAS, FIN)
    if len(sys.argv) < 2:
        json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(C.C['OUT'], 'efectos.json'), 'w'), indent=0, ensure_ascii=False)
    print(f'FIN {FIN} · {len(PAGINAS)} páginas · {len(SFX)} efectos')
