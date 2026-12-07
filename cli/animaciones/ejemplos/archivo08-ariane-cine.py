"""Archivo #08 · Ariane 5 (1996) — estilo «Cine» (cine.py + cine.js): documental 3D cinematográfico vertical. PROPUESTA B.
Escribe en archivo/8/animaciones-b/ con prefijo «av8b-». El mundo 3D (34 planos con corte seco) vive en archivo08-ariane-cine.js.

Gancho: el primer cuadro es la bola de fuego en cámara lenta con «37 s»; en menos de 1 s se REBOBINA al cohete entero en la
plataforma → despegue → «todo va perfecto» → dolly-zoom con el cronómetro hasta 37 → estalla y se congela → radar («no fue un
ataque») → la columna de 64 bits que no cabe en la ranura de 16 → hangar: el cartucho «CÓDIGO · ARIANE 4» sale del Ariane 4 y se
enchufa en el 5 → «PROBADO» → los dos cohetes en vuelo y el vector de velocidad horizontal que crece hacia la cámara → el medidor
que revienta su tubo («más grande de lo esperado») → la computadora de guía por dentro → 64 bits contra 16 → el garrafón que
desborda el vaso → el SRI se apaga → la segunda computadora con su interruptor de cuchilla → «PUES NO.» en neón → mismo cartucho,
se apaga igual → el paquete ERROR viaja por el cable → el lector lo marca «DATOS DE VUELO» → las toberas giran de golpe → se
autodestruye → «1996» cae del cielo → el Ariane 5 en su plataforma → la montaña de fajos que arde con «370» → 7 variables, 4 escudos
→ el medidor de carga que no deja proteger las otras → lección: el número que sí cabe → mismo cartucho, otro cohete → despega otra
vez y el último cuadro vuelve a ser la bola de fuego del primero (bucle).

Uso: SOLO_HTML=1 python3 cli/animaciones/ejemplos/archivo08-ariane-cine.py [ids…]   (sin SOLO_HTML captura los .webm: NO en la Mac de Armando)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import cine as C
from cine import rot, mono, chip, num, barra, W, AMBAR, ROJO, VERDE, CIAN

C.configura(8, 'b')
FIN = 90.2                                   # voz (87.53) + cierre; el último cuadro repite el primero (bucle)
assert 2.2 < FIN - C.fin_voz() < 3.2, C.fin_voz()

# ------------------------------------------------------------------ palabras de la voz
T = dict(
    despega=W('despega'), primer=W('primer'), todo=W('todo'), perfecto=W('perfecto'), pero=W('pero'), m37=W('37'), segundos=W('segundos'),
    rompe=W('rompe'), aire=W('aire'), nofue=W('no', 7.4), ataque=W('ataque'), fue2=W('fue', 8.5), numero=W('numero'), queno=W('que', 9.5), cabia=W('cabia'),
    ese=W('ese'), traia=W('traia'), codigo=W('codigo'), version=W('version'), anterior=W('anterior'), uncodigo=W('codigo', 14), probado=W('probado'),
    funcionaba=W('funcionaba'), pero2=W('pero', 17), nuevo=W('nuevo'), mas=W('mas', 18), rapido=W('rapido'), horizontal=W('horizontal'), queel=W('que', 20),
    anterior2=W('anterior', 20), por=W('por', 21), numero2=W('numero', 22), salio=W('salio'), mas2=W('mas', 23), grande=W('grande'), delo=W('de', 23.9),
    esperado=W('esperado'), computadora=W('computadora'), quiso=W('quiso'), meter=W('meter'), numero3=W('numero', 27), grande2=W('grande', 27.5),
    espacio=W('espacio'), pequeno=W('pequeno'), escomo=W('es', 30), vaciar=W('vaciar'), garrafon=W('garrafon'), enun=W('en', 31.5), vaso=W('vaso'),
    desborda=W('desborda'), sistema=W('sistema'), guia=W('guia'), detuvo=W('detuvo'), facil=W('facil'), elcohete=W('el', 38), segunda=W('segunda'),
    porsi=W('por', 40), fallaba=W('fallaba'), primera=W('primera'), pues=W('pues'), no=W('no', 42.3), esa=W('esa'), tenia=W('tenia'), codigo3=W('codigo', 44),
    sedetuvo=W('se', 44.5), igual=W('igual'), ylo=W('y', 47), peor=W('peor'), detenido=W('detenido'), mando=W('mando'), mensaje=W('mensaje'), error=W('error'),
    yel=W('y', 50.3), leyo=W('leyo'), como=W('como', 51.5), datos=W('datos'), vuelo2=W('vuelo', 53), asi=W('asi'), giro=W('giro'), golpe=W('golpe'),
    autodes=W('autodestruyo'), paso=W('paso'), y1996=W('1996'), enel=W('en', 59.5), primer2=W('primer', 60), ariane=W('ariane'), cinco=W('5', 62),
    perdida=W('perdida'), masde=W('mas', 64), m370=W('370'), millones=W('millones'), dolares=W('dolares'), loque=W('lo', 68), duele=W('duele'),
    programadores=W('programadores'), solo=W('solo'), protegido=W('protegido'), cuatro=W('4'), siete=W('7'), variables=W('variables'), contra=W('contra'),
    desastre=W('desastre'), dejaron=W('dejaron'), otras=W('otras'), sin=W('sin'), proteger=W('proteger'), para=W('para'), cargar=W('cargar'),
    computadora3=W('computadora', 78), asi2=W('asi', 80), si=W('si', 80.4), reutilizas=W('reutilizas'), codigo4=W('codigo', 81), revisa=W('revisa'),
    numeros=W('numeros'), todavia=W('todavia'), quepan=W('quepan'), elcodigo=W('el', 84.5), mismo=W('mismo'), pero3=W('pero', 86), cohete9=W('cohete', 86),
    no9=W('no', 86.9), FIN=FIN)

# ------------------------------------------------------------------ cortes entre planos (segundos del video final)
T.update(
    g2a=.95, g2b=T['despega'] - .02, g3=T['primer'] + .34, c1=T['pero'] - .11, c2=T['rompe'] - .04, c3=T['nofue'] - .05, c4=T['fue2'] - .04,
    k1=T['ese'] - .12, k2=T['uncodigo'] - .09, v1=T['pero2'] - .1, v2=T['horizontal'] - .2, n1=T['por'] - .11, m1=T['computadora'] - .15,
    m2=T['numero3'] - .08, a1=T['escomo'] - .12, a2=T['sistema'] - .2, s1=T['facil'] - .11, s2=T['pues'] - .08, s3=T['esa'] - .04,
    e1=T['ylo'] - .09, e2=T['yel'] - .03, e3=T['asi'] - .09, e4=T['autodes'] - .29, h1=T['paso'] - .17, h2=T['enel'] - .06, d1=T['perdida'] - .22,
    p1=T['loque'] - .25, p2=T['dejaron'] - .16, l1=T['asi2'] - .24, l1b=T['revisa'] - .12, l2=T['elcodigo'] - .18, l3=87.8, l3b=89.3)
T = {k: round(v, 3) for k, v in T.items()}
t = lambda k: T[k]

MUNDO = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'archivo08-ariane-cine.js')).read()
SFX = []


def S(tt, tipo, dur=None, g=1, f=None):
    SFX.append({'t': round(tt, 3), 'tipo': tipo, 'g': g, **({'dur': round(dur, 3)} if dur else {}), **({'f': f} if f else {})})


def crono(keys, t0, t1, x=70, y=300, px=58):
    """Cronómetro de misión (HUD mono): T+ mm:ss.cc"""
    return num(keys, x, y, px, t0, t1, f='t', pre='T+ ', cls='mo', color=AMBAR)


TREINTA7 = lambda t0, t1, fx='corte': rot('37 s', 64, 380, 430, t0, t1, fx, st='letter-spacing:-.01em;text-transform:none')


# ------------------------------------------------------------------ páginas
def p1():
    b = (crono([[0, 37], [.55, 37.12, 'l'], [T['g2a'], 0]], 0, T['g2a'])
         + TREINTA7(0, .55)
         + chip('◀◀ REBOBINANDO', 70, 400, .55, T['g2a'], bg=ROJO, fx='corte', parpadea=(.1, 9))
         + chip('NUEVECITO', 70, 320, T['g2a'] + .05, T['g2b'], bg=AMBAR, px=52)
         + crono([[T['g2b'] + .45, 0], [T['c2'], 37, 'l']], T['g2b'], T['c1'])
         + rot('DESPEGA', 64, 1090, 190, T['despega'], T['g3'], color=AMBAR)
         + chip('PRIMER VUELO', 70, 390, T['primer'], T['c1'], bg=AMBAR)
         + mono('MOTORES ..... OK', 70, 480, 42, T['todo'] - .1, T['c1'], 'tecla', color=VERDE, cps=60)
         + mono('RUMBO ....... OK', 70, 536, 42, T['todo'] + .25, T['c1'], 'tecla', color=VERDE, cps=60)
         + mono('GUIADO ...... OK', 70, 592, 42, T['todo'] + .6, T['c1'], 'tecla', color=VERDE, cps=60)
         + rot('TODO VA', 64, 990, 140, T['todo'], T['c1'])
         + rot('PERFECTO', 64, 1130, 160, T['perfecto'], T['c1'], color=VERDE))
    return C.pagina(0, T['c1'], b, MUNDO, T)


def p2():
    b = (crono([[T['g2b'] + .45, 0], [T['c2'], 37, 'l']], T['c1'], T['c3'])
         + num([[T['g2b'] + .45, 0], [T['c2'], 37, 'l']], 64, 380, 430, T['c1'], T['c2'], color='#fff')
         + rot('SEGUNDOS', 70, 820, 120, T['segundos'], T['c2'], 'barre', color=AMBAR)
         + rot('37 s', 64, 380, 430, T['c2'], T['c3'], 'golpe', color=ROJO, st='letter-spacing:-.01em;text-transform:none')
         + rot('SE ROMPE', 64, 1010, 170, T['rompe'], T['c3'])
         + chip('EN EL AIRE', 70, 1200, T['aire'] - .16, T['c3'], bg=ROJO, px=54)
         + rot('NO FUE UN', 64, 330, 120, T['nofue'], T['c4'])
         + rot('ATAQUE', 64, 460, 230, T['ataque'], T['c4'], color=VERDE)
         + barra(50, 560, 720, 34, T['ataque'] + .22, T['c4'], bg=ROJO, d=.12)
         + rot('FUE UN NÚMERO', 64, 330, 128, T['fue2'], T['k1'])
         + rot('QUE NO CABÍA', 64, 470, 150, T['queno'] + .2, T['k1'], color=AMBAR))
    return C.pagina(T['c1'], T['k1'], b, MUNDO, T)


def p3():
    b = (chip('CÓDIGO', 70, 320, T['codigo'], T['k2'], bg=AMBAR, px=56)
         + rot('DE LA VERSIÓN', 64, 410, 120, T['version'] - .16, T['k2'])
         + rot('ANTERIOR', 64, 530, 160, T['anterior'], T['k2'], color=AMBAR)
         + chip('UN CÓDIGO', 70, 320, T['uncodigo'], T['v1'], bg=AMBAR, px=50)
         + rot('PROBADO', 64, 1010, 200, T['probado'], T['v1'], color=VERDE)
         + chip('YA FUNCIONABA', 70, 1215, T['funcionaba'] - .23, T['v1'], bg=VERDE, px=54))
    return C.pagina(T['k1'], T['v1'], b, MUNDO, T)


def p4():
    b = (rot('PERO…', 64, 330, 130, T['pero2'], T['mas'] - .05)
         + rot('MÁS RÁPIDO', 64, 330, 170, T['mas'], T['v2'], color=AMBAR)
         + rot('EN HORIZONTAL', 64, 330, 144, T['v2'] + .06, T['n1'], color=AMBAR)
         + chip('QUE EL ANTERIOR', 70, 500, T['queel'], T['n1'], bg=CIAN, px=50)
         + rot('UN NÚMERO SALIÓ', 64, 330, 112, T['numero2'] - .15, T['m1'])
         + rot('MÁS GRANDE', 64, 448, 176, T['mas2'], T['m1'], color=AMBAR)
         + chip('DE LO ESPERADO', 70, 640, T['delo'], T['m1'], bg=ROJO, px=54))
    return C.pagina(T['v1'], T['m1'], b, MUNDO, T)


def p5():
    b = (chip('LA COMPUTADORA DE GUÍA', 70, 320, T['computadora'], T['m2'], bg=CIAN, px=46)
         + rot('QUISO METER', 64, 1130, 150, T['quiso'], T['m2'])
         + rot('ESE NÚMERO GRANDE', 64, 330, 112, T['numero3'] - .2, T['espacio'] - .25, color=AMBAR)
         + rot('EN UN ESPACIO', 64, 330, 112, T['espacio'] - .22, T['a1'])
         + rot('MÁS PEQUEÑO', 64, 448, 160, T['espacio'] + .5, T['a1'], color=CIAN)
         + chip('NO CABE', 70, 640, T['pequeno'] + .1, T['a1'], bg=ROJO, px=64, fx='corte', parpadea=(.12, .6)))
    return C.pagina(T['m1'], T['a1'], b, MUNDO, T)


def p6():
    b = (chip('ES COMO…', 70, 320, T['escomo'], T['a2'], bg=AMBAR, px=46, osc=True)
         + rot('VACIAR UN', 64, 400, 112, T['vaciar'], T['enun'])
         + rot('GARRAFÓN', 64, 516, 176, T['garrafon'], T['enun'], color=AMBAR)
         + rot('EN UN VASO', 64, 400, 150, T['enun'], T['desborda'] - .1, color=CIAN)
         + rot('SE DESBORDA', 64, 400, 164, T['desborda'] - .08, T['a2'])
         + chip('EL SISTEMA QUE GUÍA EL COHETE', 70, 320, T['sistema'], T['s1'], bg=CIAN, px=38)
         + rot('SE DETUVO', 64, 1090, 200, T['detuvo'], T['s1'], color=ROJO))
    return C.pagina(T['a1'], T['s1'], b, MUNDO, T)


def p7():
    b = (rot('¿FÁCIL, NO?', 64, 330, 200, T['facil'], T['elcohete'] - .05)
         + chip('TRAÍA UNA', 70, 320, T['elcohete'], T['s2'], bg=VERDE, px=44, osc=True)
         + rot('SEGUNDA', 64, 396, 150, T['segunda'], T['s2'], color=VERDE)
         + rot('COMPUTADORA', 64, 540, 124, T['segunda'] + .4, T['s2'], color=VERDE)
         + chip('POR SI FALLABA LA PRIMERA', 70, 690, T['porsi'], T['s2'], bg=AMBAR, px=40)
         + chip('TENÍA', 70, 320, T['tenia'], T['sedetuvo'] + .25, bg=AMBAR, px=44, osc=True)
         + rot('EL MISMO CÓDIGO', 64, 396, 128, T['tenia'] + .35, T['sedetuvo'] + .25, color=AMBAR)
         + rot('SE DETUVO', 64, 330, 190, T['sedetuvo'] + .26, T['e1'], color=ROJO)
         + rot('IGUAL', 64, 520, 190, T['igual'], T['e1'], color=ROJO))
    return C.pagina(T['s1'], T['e1'], b, MUNDO, T)


def p8():
    b = (rot('Y LO PEOR', 64, 330, 200, T['ylo'], T['detenido'] - .25, color=ROJO)
         + chip('EL SISTEMA DETENIDO MANDÓ', 70, 320, T['detenido'] - .2, T['e2'], bg=ROJO, px=40)
         + rot('UN MENSAJE', 64, 396, 130, T['mensaje'] - .1, T['e2'])
         + rot('DE ERROR', 64, 530, 170, T['error'] - .1, T['e2'], color=ROJO)
         + chip('EL COHETE LO LEYÓ COMO', 70, 320, T['leyo'] - .1, T['e3'], bg=AMBAR, px=42)
         + rot('DATOS', 64, 1040, 130, T['datos'], T['e3'], color=VERDE)
         + rot('DE VUELO', 64, 1160, 130, T['datos'] + .36, T['e3'], color=VERDE)
         + rot('GIRÓ', 64, 330, 220, T['giro'], T['e4'], color=AMBAR)
         + rot('DE GOLPE', 64, 550, 150, T['golpe'] - .18, T['e4'])
         + rot('SE AUTODESTRUYÓ', 64, 330, 120, T['autodes'], T['h1'], color=ROJO))
    return C.pagina(T['e1'], T['h1'], b, MUNDO, T)


def p9():
    b = (chip('PASÓ EN', 70, 320, T['paso'], T['h2'], bg=AMBAR, px=46)
         + chip('4 JUN · KOUROU · VUELO 501', 70, 1230, T['y1996'] + 1.0, T['h2'], bg=AMBAR, px=40, osc=True)
         + chip('EN EL PRIMER VUELO DEL', 70, 320, T['enel'], T['d1'], bg=AMBAR, px=42)
         + rot('ARIANE 5', 64, 396, 230, T['ariane'], T['d1'])
         + chip('LA PÉRDIDA', 70, 320, T['perdida'], T['p1'], bg=ROJO, px=46)
         + chip('MÁS DE', 70, 392, T['masde'], T['p1'], bg=AMBAR, px=46)
         + rot('DE DÓLARES', 64, 1150, 140, T['dolares'] - .16, T['p1'], color=VERDE))
    return C.pagina(T['h1'], T['p1'], b, MUNDO, T)


def p10():
    b = (rot('LO QUE DUELE', 64, 1130, 150, T['loque'], T['programadores'] - .05, color=ROJO)
         + chip('LOS PROGRAMADORES', 70, 320, T['programadores'], T['p2'], bg=AMBAR, px=42)
         + rot('SOLO PROTEGIERON', 64, 1150, 110, T['solo'], T['cuatro'] - .04)
         + rot(f'<span style="color:{VERDE}">4</span> DE 7', 64, 392, 230, T['cuatro'] - .03, T['p2'])
         + chip('VARIABLES', 70, 640, T['variables'], T['p2'], bg=VERDE, px=54)
         + chip('CONTRA ESE DESASTRE', 70, 1230, T['contra'], T['p2'], bg=ROJO, px=44)
         + rot('LAS OTRAS', 64, 1040, 120, T['otras'] - .2, T['para'] - .1)
         + rot('SIN PROTEGER', 64, 1150, 140, T['sin'], T['para'] - .1, color=ROJO)
         + chip('PARA NO CARGAR MÁS', 70, 320, T['para'], T['l1'], bg=AMBAR, px=46)
         + rot('LA COMPUTADORA', 64, 396, 124, T['computadora3'] - .2, T['l1']))
    return C.pagina(T['p1'], T['l1'], b, MUNDO, T)


def p11():
    b = (chip('ASÍ QUE…', 70, 320, T['asi2'], T['l2'], bg=AMBAR, px=50)
         + rot('SI REUTILIZAS', 64, 400, 130, T['si'], T['l1b'])
         + rot('CÓDIGO', 64, 530, 190, T['codigo4'], T['l1b'], color=AMBAR)
         + rot('REVISA QUE', 64, 400, 130, T['revisa'], T['l2'])
         + rot('TUS NÚMEROS', 64, 530, 130, T['numeros'] - .25, T['l2'], color=AMBAR)
         + rot('TODAVÍA QUEPAN', 64, 660, 130, T['todavia'], T['l2'], color=VERDE)
         + rot('EL CÓDIGO ERA', 64, 330, 112, T['elcodigo'], T['pero3'] - .1)
         + rot('EL MISMO', 64, 448, 190, T['mismo'] - .2, T['pero3'] - .1, color=AMBAR)
         + rot('PERO EL COHETE', 64, 330, 112, T['pero3'] - .08, T['l3'])
         + rot('NO.', 64, 448, 300, T['no9'], T['l3'], color=ROJO)
         + crono([[T['l3'] + .3, 0], [T['l3b'], 37, 'l']], T['l3'], T['FIN'] + 1)
         + chip('SÍGUEME PARA MÁS ARCHIVOS', 70, 390, T['l3'] + .1, T['l3b'], bg=AMBAR, px=42)
         + TREINTA7(T['l3b'], T['FIN'] + 1, 'golpe'))
    return C.pagina(T['l1'], T['FIN'], b, MUNDO, T)


PAGINAS = [('p01-gancho', 0.0, T['c1'], p1), ('p02-37s', T['c1'], T['k1'], p2), ('p03-codigo', T['k1'], T['v1'], p3), ('p04-rapido', T['v1'], T['m1'], p4),
           ('p05-ranura', T['m1'], T['a1'], p5), ('p06-garrafon', T['a1'], T['s1'], p6), ('p07-segunda', T['s1'], T['e1'], p7), ('p08-error', T['e1'], T['h1'], p8),
           ('p09-1996', T['h1'], T['p1'], p9), ('p10-variables', T['p1'], T['l1'], p10), ('p11-leccion', T['l1'], T['FIN'], p11)]

# ───────── efectos ligados a lo que se ve (vocabulario de cli/efectos-reales.py): pocos y con peso, nada de fondo continuo
def efectos():
    S(0, 'explosion', g=.8); S(.55, 'rebobina', T['g2a'] - .55, g=.8); S(T['g2a'], 'whoosh', .4, g=.5)
    S(T['g2b'], 'cohete', 3.0, g=.9); S(T['g2b'] + .02, 'bum', g=.8)
    S(T['c1'], 'riser', T['c2'] - T['c1'], g=.8)
    S(T['c2'], 'explosion', g=1); S(T['c2'] + .2, 'escombros', .9, g=.6)
    S(T['c3'], 'whoosh', .3, g=.5); S(T['ataque'] + .22, 'tachon', g=.8)
    S(T['c4'], 'zumbido', 1.4, g=.35); S(T['cabia'] + .12, 'golpe', g=1); S(T['cabia'] + .46, 'golpe', g=.7); S(T['cabia'] + .14, 'chispa', .6, g=.6); S(T['cabia'] + .72, 'metal', g=.6)
    S(T['k1'], 'whoosh', .5, g=.45); S(T['traia'] - .1, 'metal', g=.6); S(T['codigo'] + .25, 'whoosh', 1.2, g=.5); S(T['k2'] - .28, 'clic', g=1); S(T['k2'] - .26, 'chispa', .4, g=.5)
    S(T['k2'], 'zumbido', .6, g=.3); S(T['probado'], 'check', g=1); S(T['probado'] + .05, 'enciende', g=.6); S(T['funcionaba'], 'pop', g=.5)
    S(T['v1'], 'cohete', 2.2, g=.5); S(T['mas'], 'whoosh', .6, g=.6)
    S(T['v2'], 'whoosh', .3, g=.5); S(T['horizontal'], 'whoosh', .7, g=.8); S(T['queel'], 'pop', g=.5)
    S(T['n1'], 'zumbido', 1.2, g=.3); S(T['salio'], 'riser', T['delo'] + .12 - T['salio'], g=.8); S(T['delo'] + .12, 'vidrio', g=1); S(T['delo'] + .14, 'bum', g=.7)
    S(T['m1'], 'whoosh', .6, g=.5); S(T['m1'] + .3, 'zumbido', 1.2, g=.3)
    S(T['m2'], 'riser', T['pequeno'] + .05 - T['m2'], g=.8); S(T['pequeno'] + .05, 'golpe', g=1); S(T['pequeno'] + .39, 'golpe', g=.7); S(T['pequeno'] + .08, 'chispa', .6, g=.6); S(T['pequeno'] + .65, 'metal', g=.6)
    S(T['vaciar'] - .1, 'whoosh', .4, g=.4); S(T['garrafon'] - .1, 'agua', T['a2'] - T['garrafon'], g=.9)
    for i in range(3):
        S(T['desborda'] + .15 + i * .28, 'gota', g=.6)
    S(T['a2'], 'zumbido', T['detuvo'] - T['a2'], g=.35); S(T['detuvo'] + .05, 'apagon', g=1); S(T['detuvo'] + .07, 'chispa', .4, g=.5)
    S(T['facil'], 'pop', g=.5); S(T['segunda'] - .05, 'enciende', g=.8); S(T['porsi'] + .35, 'clic', g=1); S(T['porsi'] + .37, 'chispa', .3, g=.5)
    S(T['s2'], 'bum', g=1); S(T['no'] - .04, 'golpe', g=1)
    S(T['s3'], 'whoosh', .7, g=.5); S(T['sedetuvo'] + .3, 'apagon', g=1)
    S(T['e1'], 'bum', g=.8); S(T['e1'] + .2, 'alarma', 1.2, g=.4); S(T['mando'], 'whoosh', 1.2, g=.8); S(T['mando'] + .05, 'chispa', 1.0, g=.5)
    S(T['e2'], 'whoosh', .4, g=.5); S(T['leyo'] + .2, 'zumbido', .5, g=.5); S(T['vuelo2'] + .1, 'check', g=.9); S(T['vuelo2'] + .12, 'clic', g=.7)
    S(T['e3'], 'cohete', T['e4'] - T['e3'] + .3, g=.6); S(T['giro'], 'metal', g=1); S(T['giro'] + .02, 'golpe', g=.8)
    S(T['autodes'] + .06, 'explosion', g=1); S(T['autodes'] + .3, 'escombros', 1.4, g=.7)
    S(T['h1'], 'viento', 2.2, g=.5)
    for i in range(4):
        S(T['y1996'] + .04 + i * .33, 'golpe', g=.7)
    S(T['h2'], 'whoosh', .8, g=.5); S(T['ariane'], 'bum', g=.8)
    S(T['d1'], 'fuego', T['p1'] - T['d1'], g=.6); S(T['m370'], 'golpe', g=1); S(T['millones'], 'golpe', g=.7)
    for tt in (T['d1'] + .4, T['masde'] - .1, T['dolares'] + .1, T['dolares'] + .8):
        S(tt, 'billete', g=.5)
    S(T['p1'], 'whoosh', .6, g=.5)
    for i in range(4):
        S(T['protegido'] + .2 + i * .22, 'clic', g=.8)
    S(T['cuatro'], 'bum', g=.6); S(T['contra'], 'alarma', 1.6, g=.45); S(T['desastre'] - .1, 'chispa', .8, g=.5)
    S(T['p2'], 'whoosh', .5, g=.4); S(T['cargar'] - .1, 'riser', .7, g=.6); S(T['cargar'] + .6, 'golpe', g=.6); S(T['cargar'] + .65, 'alarma', .9, g=.4); S(T['computadora3'] + .55, 'pop', g=.5)
    S(T['l1'], 'whoosh', .6, g=.5); S(T['reutilizas'] + .55, 'clic', g=1); S(T['reutilizas'] + .57, 'chispa', .3, g=.4)
    S(T['l1b'], 'riser', T['quepan'] + .1 - T['l1b'], g=.7); S(T['quepan'] + .1, 'check', g=1); S(T['quepan'] + .14, 'enciende', g=.6)
    S(T['l2'], 'whoosh', .5, g=.4); S(T['pero3'] - .12, 'whoosh', .8, g=.6); S(T['no9'], 'bum', g=1)
    S(T['l3'] + .03, 'cohete', T['l3b'] - T['l3'], g=.9); S(T['l3b'], 'explosion', g=1); S(T['l3b'] + .2, 'escombros', .7, g=.6)


if __name__ == '__main__':
    efectos()
    ovs = C.escribe(PAGINAS, FIN)
    if len(sys.argv) < 2:
        json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(C.C['OUT'], 'efectos.json'), 'w'), indent=0, ensure_ascii=False)
    print(f'FIN {FIN} · {len(PAGINAS)} páginas · {len(SFX)} efectos')
