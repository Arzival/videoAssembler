"""Archivo #13 · Satoshi Nakamoto y Bitcoin (2008) — estilo «Cine» (cine.py + cine.js): documental 3D cinematográfico vertical, tono noir.
Escribe en archivo/13/animaciones/ con prefijo «av13-». El mundo 3D (planos con corte seco) vive en archivo13-satoshi-cine.js.

Gancho: noche de Halloween, una silueta encapuchada sin cara frente a un monitor CRT con un correo «31 OCT 2008» y una calabaza
encendida → de frente: la capucha vacía → el correo sale de la pantalla → llega a una pared de monitores (criptografía) → podio con
un «?» en lugar de cara → rueda de reconocimiento con 5 siluetas, NO PROBADO → el documento BITCOIN, 2008 → la firma SATOSHI
NAKAMOTO → enero 2009: una PC se enciende y sale el primer bloque → el cuaderno de cuentas copiado en muchas mesas → la primera hoja
con un recorte escondido → RESCATE A LOS BANCOS → 2011, el mensaje «ya me pasé a otra cosa» → la silueta sale por la puerta y se
apaga la luz → rastro de monedas hasta una bóveda → PUES NO. (la rueda se traba) → la bóveda con polvo y telarañas, 2010 → se
abre → montaña de monedas, 1 100 000 → noviembre 2021 → torres de billetes, 73 000 millones de dólares → pasa la carpeta CÓDIGO a
otra silueta → la cadena de bloques sigue → teclado → el manual que se escribe → la silla vacía, el código sigue → SÍGUEME →
vuelve al gancho (el último cuadro es el primero).

Uso: SOLO_HTML=1 python3 cli/animaciones/ejemplos/archivo13-satoshi-cine.py [ids…]   (sin SOLO_HTML captura los .webm: NO en la Mac de Armando)
"""
import json, os, sys
os.environ.setdefault('SALIDA', os.path.expanduser('~/Documents/Videos/archivo/13/animaciones'))
os.environ.setdefault('REL', 'archivo/13/animaciones')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import cine as C
from cine import rot, mono, chip, num, barra, W, AMBAR, ROJO, VERDE, CIAN

C.configura(13, 'b', pre='av13-')
FIN = 82.7                                   # voz (80.18) + cierre; el último cuadro repite el primero (bucle)
assert 2.2 < FIN - C.fin_voz() < 3.2, C.fin_voz()
CALABAZA = '#ff8a2a'

# ------------------------------------------------------------------ palabras de la voz
T = dict(
    halloween=W('halloween'), alguien=W('alguien'), sin=W('sin'), cara=W('cara'), manda=W('manda'), correo=W('correo'), expertos=W('expertos'),
    cripto=W('criptografia'), hoy=W('hoy'), persona=W('persona'), mas=W('mas', 7.7), ricas=W('ricas'), mundo=W('mundo'),
    senalado=W('senalado'), cinco=W('cinco'), personas=W('personas'), nadie=W('nadie'), podido=W('podido'), probar=W('probar'), quien=W('quien'), es_q=W('es', 14.1),
    ese=W('ese'), plan=W('plan'), bitcoin=W('bitcoin'), y2008=W('2008'), y_firma=W('y', 18.6), firma=W('firma'), tal=W('tal'), satoshi=W('satoshi'), nakamoto=W('nakamoto'),
    en_enero=W('en', 22.5), enero=W('enero'), y2009=W('2009'), lanza=W('lanza'), primera=W('primera', 24), version=W('version'),
    bitcoin2=W('bitcoin', 25.8), cuaderno=W('cuaderno'), cuentas=W('cuentas'), todos=W('todos'), comparten=W('comparten'),
    en_hoja=W('en', 29.6), primera2=W('primera', 29.8), hoja=W('hoja'), satoshi2=W('satoshi', 30.6), deja=W('deja'), escondida=W('escondida'), una=W('una', 31.9), noticia=W('noticia'),
    el_rescate=W('el', 33.2), rescate=W('rescate'), bancos=W('bancos'),
    en2011=W('en', 35.6), y2011=W('2011'), escribe=W('escribe'), ya=W('ya', 37.7), paso=W('paso', 37.9), otra=W('otra'), cosa=W('cosa'),
    y_nunca=W('y', 39.4), nunca=W('nunca'), supo=W('supo'), el_fin=W('el', 41.4),
    facil=W('facil'), sigues=W('sigues'), dinero=W('dinero'), encuentras=W('encuentras'), pues=W('pues'), no_pues=W('no', 45.6),
    su=W('su', 46.3), cartera=W('cartera'), movido=W('movido'), desde=W('desde'), y2010=W('2010'),
    en_esa=W('en', 50.2), esa=W('esa', 50.6), cartera2=W('cartera', 51), hay=W('hay'), millon=W('1.100.000'), bitcoins=W('bitcoins'),
    en_nov=W('en', 57.1), noviembre=W('noviembre'), y2021=W('2021'), eso=W('eso'), valido=W('valido'), unos=W('unos'), m73=W('73.000'), millones=W('millones'), dolares=W('dolares'),
    antes=W('antes'), irse=W('irse'), paso2=W('paso', 65.7), codigo=W('codigo'), otro=W('otro'), programador=W('programador'),
    y_bitcoin=W('y', 68.2), bitcoin3=W('bitcoin', 68.2), siguio=W('siguio'), funcionando=W('funcionando'), sin_el=W('sin', 70),
    asi=W('asi'), programas=W('programas'), algo=W('algo'), dejalo=W('dejalo'), documentado=W('documentado'), como=W('como', 74), manana=W('manana'), ya3=W('ya', 75),
    estar=W('estar'), satoshi3=W('satoshi', 76.9), fue=W('fue'), su2=W('su', 78.5), codigo2=W('codigo', 78.7), no_final=W('no', 79.7), FIN=FIN)

# ------------------------------------------------------------------ cortes entre planos (segundos del video final)
T.update(
    g2=T['alguien'] - .1, m=T['manda'] - .1, x=T['expertos'] - .1, r1=T['hoy'] - .1, c1=T['senalado'] - .13, b1=T['ese'] - .1, b2=T['y_firma'] - .1,
    v1=T['en_enero'] - .1, l1=T['bitcoin2'] - .1, n1=T['en_hoja'] - .1, n2=T['el_rescate'] - .1, s1=T['en2011'] - .1, s2=T['y_nunca'] - .1,
    d1=T['facil'] - .1, d2=T['pues'] - .08, w1=T['su'] - .1, w2=T['en_esa'] - .1, w3=T['hay'] - .1, m1=T['en_nov'] - .1, m2=T['eso'] - .1,
    k1=T['antes'] - .1, k2=T['y_bitcoin'] - .1, x1=T['asi'] - .1, x2=T['dejalo'] - .1, z1=T['satoshi3'] - .1, z2=T['su2'] - .1, zg=FIN - 1.2)
T = {k: round(v, 3) for k, v in T.items()}

MUNDO = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'archivo13-satoshi-cine.js')).read()
SFX = []


def S(tt, tipo, dur=None, g=1, f=None):
    SFX.append({'t': round(tt, 3), 'tipo': tipo, 'g': g, **({'dur': round(dur, 3)} if dur else {}), **({'f': f} if f else {})})


# el gancho: idéntico en el cuadro 0 y en el último (fx 'corte': sin animación de entrada)
def gancho(t0, t1):
    return chip('31 OCT 2008', 70, 320, t0, t1, bg=AMBAR, px=44, fx='corte') + rot('HALLOWEEN', 64, 400, 190, t0, t1, 'corte', color=CALABAZA)


# ------------------------------------------------------------------ páginas
def p1():
    b = (gancho(0, T['g2'])
         + chip('ALGUIEN', 70, 320, T['alguien'], T['m'], bg=AMBAR, px=46)
         + rot('SIN CARA', 64, 400, 200, T['sin'], T['m'])
         + chip('MANDA UN CORREO', 70, 320, T['manda'], T['x'], bg=AMBAR, px=46)
         + chip('A EXPERTOS EN', 70, 320, T['expertos'], T['r1'], bg=CIAN, px=46)
         + rot('CRIPTOGRAFÍA', 64, 400, 140, T['cripto'], T['r1'], color=CIAN)
         + rot('HOY,', 64, 330, 200, T['hoy'], T['mas'] - .05)
         + chip('ESA PERSONA PODRÍA SER', 70, 560, T['persona'], T['mas'] - .05, bg=AMBAR, px=42)
         + rot('LAS MÁS RICAS', 64, 330, 135, T['mas'] - .05, T['c1'])
         + rot('DEL MUNDO', 64, 480, 150, T['mundo'] - .1, T['c1'], color=AMBAR)
         + chip('HAN SEÑALADO A', 70, 320, T['senalado'], T['nadie'] - .05, bg=AMBAR, px=46)
         + rot('5 PERSONAS', 64, 400, 175, T['cinco'], T['nadie'] - .05)
         + rot('NADIE HA PODIDO', 64, 330, 120, T['nadie'], T['b1'])
         + rot('PROBAR QUIÉN ES', 64, 470, 120, T['probar'] - .1, T['b1'], color=ROJO)
         + chip('NO PROBADO', 70, 640, T['es_q'] - .05, T['b1'], bg=ROJO, px=56, parpadea=(.1, .4)))
    return C.pagina(0, T['b1'], b, MUNDO, T)


def p2():
    b = (chip('ESE CORREO ES', 70, 320, T['ese'], T['b2'], bg=AMBAR, px=46)
         + rot('EL PLAN DE', 64, 400, 150, T['plan'] - .1, T['b2'])
         + rot('BITCOIN', 64, 560, 200, T['bitcoin'], T['b2'], color=AMBAR)
         + chip('ES EL 2008', 70, 800, T['y2008'] - .1, T['b2'], bg=CIAN, px=50)
         + chip('LO FIRMA UN TAL', 70, 320, T['firma'] - .1, T['v1'], bg=AMBAR, px=46)
         + rot('SATOSHI', 64, 400, 200, T['satoshi'], T['v1'])
         + rot('NAKAMOTO', 64, 600, 200, T['nakamoto'], T['v1'], color=AMBAR)
         + chip('EN ENERO DEL', 70, 320, T['enero'] - .1, T['l1'], bg=CIAN, px=46)
         + rot('2009', 64, 400, 230, T['y2009'], T['l1'], color=AMBAR)
         + chip('LANZA LA PRIMERA VERSIÓN', 70, 660, T['lanza'], T['l1'], bg=VERDE, px=40)
         + chip('BITCOIN ES COMO', 70, 320, T['bitcoin2'], T['n1'], bg=AMBAR, px=46)
         + rot('UN CUADERNO', 64, 400, 150, T['cuaderno'] - .15, T['n1'])
         + rot('DE CUENTAS', 64, 560, 150, T['cuentas'] - .1, T['n1'], color=AMBAR)
         + chip('QUE TODOS COMPARTEN', 70, 760, T['todos'] - .1, T['n1'], bg=CIAN, px=44))
    return C.pagina(T['b1'], T['n1'], b, MUNDO, T)


def p3():
    b = (chip('EN LA PRIMERA HOJA', 70, 320, T['primera2'] - .1, T['n2'], bg=AMBAR, px=46)
         + rot('SATOSHI DEJA', 64, 400, 140, T['satoshi2'], T['n2'])
         + rot('ESCONDIDA', 64, 550, 150, T['escondida'], T['n2'], color=AMBAR)
         + chip('UNA NOTICIA', 70, 730, T['una'], T['n2'], bg=CIAN, px=48)
         + rot('EL RESCATE', 64, 330, 170, T['rescate'] - .1, T['s1'])
         + rot('A LOS BANCOS', 64, 510, 150, T['bancos'] - .2, T['s1'], color=ROJO)
         + chip('EN EL', 70, 320, T['en2011'], T['s2'], bg=AMBAR, px=46)
         + rot('2011', 64, 400, 230, T['y2011'], T['s2'], color=AMBAR)
         + chip('ESCRIBE QUE YA PASÓ', 70, 660, T['escribe'], T['s2'], bg=CIAN, px=42)
         + rot('A OTRA COSA', 64, 740, 150, T['otra'], T['s2'])
         + rot('Y NUNCA MÁS', 64, 330, 160, T['nunca'], T['d1'])
         + rot('SE SUPO DE ÉL', 64, 500, 140, T['supo'] - .2, T['d1'], color=ROJO))
    return C.pagina(T['n1'], T['d1'], b, MUNDO, T)


def p4():
    b = (rot('¿FÁCIL, NO?', 64, 330, 170, T['facil'], T['d2'])
         + chip('SIGUES EL DINERO', 70, 540, T['sigues'], T['d2'], bg=AMBAR, px=46)
         + chip('Y LO ENCUENTRAS', 70, 625, T['encuentras'] - .1, T['d2'], bg=VERDE, px=46)
         + rot('PUES NO.', 64, 330, 210, T['pues'], T['w1'], color=ROJO)
         + chip('SU CARTERA', 70, 320, T['cartera'] - .1, T['w2'], bg=AMBAR, px=46)
         + rot('NO SE HA MOVIDO', 64, 400, 120, T['movido'] - .3, T['w2'])
         + rot('DESDE EL 2010', 64, 540, 140, T['desde'], T['w2'], color=AMBAR)
         + chip('EN ESA CARTERA', 70, 320, T['en_esa'], T['w3'], bg=AMBAR, px=46)
         + chip('EN ESA CARTERA HAY', 70, 320, T['hay'] - .1, T['m1'], bg=AMBAR, px=46)
         + num([[T['millon'], 0], [T['bitcoins'] - .1, 1100000, 'o']], 64, 400, 190, T['millon'] - .05, T['m1'] + .2, f='e', color=AMBAR)
         + rot('BITCOINS', 64, 610, 190, T['bitcoins'], T['m1']))
    return C.pagina(T['d1'], T['m1'], b, MUNDO, T)


def p5():
    b = (chip('EN NOVIEMBRE DE', 70, 320, T['noviembre'] - .1, T['m2'], bg=CIAN, px=46)
         + rot('2021', 64, 400, 230, T['y2021'], T['m2'], color=CIAN)
         + chip('ESO HABRÍA VALIDO UNOS', 70, 320, T['eso'], T['k1'], bg=AMBAR, px=40)
         + num([[T['m73'], 0], [T['millones'] - .15, 73000, 'o']], 64, 400, 230, T['m73'] - .05, T['k1'], f='e', color=VERDE)
         + rot('MILLONES', 64, 650, 170, T['millones'], T['k1'])
         + rot('DE DÓLARES', 64, 830, 150, T['dolares'] - .2, T['k1'], color=VERDE)
         + chip('ANTES DE IRSE', 70, 320, T['antes'], T['k2'], bg=AMBAR, px=46)
         + rot('PASÓ EL CÓDIGO', 64, 400, 130, T['paso2'], T['k2'])
         + chip('A OTRO PROGRAMADOR', 70, 560, T['otro'] - .1, T['k2'], bg=CIAN, px=44)
         + chip('Y BITCOIN', 70, 320, T['bitcoin3'], T['x1'], bg=AMBAR, px=46)
         + rot('SIGUIÓ', 64, 400, 200, T['siguio'], T['x1'], color=VERDE)
         + rot('FUNCIONANDO', 64, 600, 140, T['funcionando'], T['x1'])
         + rot('SIN ÉL', 64, 790, 190, T['sin_el'], T['x1'], color=AMBAR))
    return C.pagina(T['m1'], T['x1'], b, MUNDO, T)


def p6():
    b = (chip('ASÍ QUE…', 70, 320, T['asi'], T['x2'], bg=AMBAR, px=46)
         + rot('SI PROGRAMAS', 64, 400, 140, T['programas'] - .1, T['x2'])
         + rot('ALGO', 64, 550, 200, T['algo'], T['x2'], color=AMBAR)
         + rot('DÉJALO', 64, 330, 200, T['dejalo'], T['z1'], color=VERDE)
         + rot('DOCUMENTADO', 64, 530, 150, T['documentado'], T['z1'])
         + chip('COMO SI MAÑANA', 70, 730, T['como'], T['z1'], bg=AMBAR, px=44)
         + chip('YA NO FUERAS A ESTAR', 70, 810, T['ya3'] - .1, T['z1'], bg=ROJO, px=44)
         + rot('SATOSHI', 64, 330, 200, T['satoshi3'], T['z2'])
         + rot('SE FUE.', 64, 530, 200, T['fue'] - .1, T['z2'], color=ROJO)
         + rot('SU CÓDIGO', 64, 330, 190, T['su2'], T['zg'])
         + rot('NO.', 64, 530, 240, T['no_final'], T['zg'], color=VERDE)
         + chip('SÍGUEME PARA MÁS ARCHIVOS', 70, 830, T['no_final'] + .55, T['zg'], bg=AMBAR, px=42)
         + gancho(T['zg'], FIN + 1))
    return C.pagina(T['x1'], FIN, b, MUNDO, T)


PAGINAS = [('p01-gancho', 0.0, T['b1'], p1), ('p02-plan', T['b1'], T['n1'], p2), ('p03-noticia', T['n1'], T['d1'], p3),
           ('p04-boveda', T['d1'], T['m1'], p4), ('p05-millones', T['m1'], T['x1'], p5), ('p06-final', T['x1'], FIN, p6)]


# ───────── efectos ligados a lo que se ve (vocabulario de cli/efectos-reales.py): realistas, nada de fondo continuo
def efectos():
    # gancho: la noche, el teclado y el correo
    S(0, 'bum', g=.6); S(.05, 'teclado', g=.5)
    S(T['g2'], 'whoosh', .4, g=.4); S(T['sin'], 'riser', T['cara'] + .3 - T['sin'], g=.45); S(T['cara'] + .3, 'golpe', g=.7)
    S(T['m'], 'clic', g=.9); S(T['correo'] - .15, 'papel', g=.7); S(T['correo'] - .1, 'whoosh', .6, g=.6)
    for i in range(3):
        S(T['x'] + .15 + i * .6, 'whoosh', .35, g=.35); S(T['x'] + .45 + i * .6, 'enciende', g=.4)
    S(T['cripto'], 'golpe', g=.6)
    # podio
    S(T['r1'], 'whoosh', .5, g=.4); S(T['hoy'] + .05, 'bum', g=.7)
    for i in range(3):
        S(T['r1'] + .5 + i * 1.1, 'metal', g=.3)
    S(T['ricas'], 'riser', .6, g=.4); S(T['mundo'] - .05, 'golpe', g=.8)
    # rueda de reconocimiento: cinco reflectores
    for i in range(5):
        S(T['cinco'] - .05 + i * .13, 'clic', g=.8)
    S(T['es_q'] - .05, 'sello', g=1); S(T['es_q'] - .03, 'golpe', g=.8)
    # el plan de Bitcoin y la firma
    S(T['b1'], 'papel', g=.7); S(T['y2008'], 'bum', g=.8)
    S(T['firma'], 'tinta', g=.8); S(T['tal'] + .1, 'tinta', g=.5)
    for i in range(2):
        S(T['satoshi'] + .1 + i * .8, 'teclado', g=.4)
    S(T['nakamoto'] + .8, 'sello', g=.8)
    # enero 2009: la PC se enciende y sale el primer bloque
    S(T['lanza'] - .05, 'clic', g=1); S(T['lanza'], 'enciende', g=.9)
    S(T['version'] - .2, 'riser', .5, g=.5); S(T['version'] + .3, 'metal', g=.8); S(T['version'] + .32, 'bum', g=.6)
    # el cuaderno compartido
    S(T['l1'], 'hoja', g=.7); S(T['cuentas'] + .3, 'whoosh', 1.0, g=.4)
    S(T['todos'], 'enciende', g=.6)
    # la primera hoja y la noticia escondida
    S(T['n1'], 'hoja', g=.8); S(T['escondida'], 'papel', g=.8)
    S(T['n2'], 'whoosh', .4, g=.4); S(T['rescate'], 'golpe', g=.6); S(T['bancos'] + .1, 'tachon', g=.8)
    # 2011: el mensaje, y se va
    S(T['s1'], 'whoosh', .4, g=.35); S(T['y2011'], 'golpe', g=.7)
    for i in range(3):
        S(T['escribe'] + .1 + i * .7, 'teclado', g=.5)
    S(T['cosa'] + .2, 'clic', g=.8)
    S(T['nunca'] + .1, 'viento', 1.4, g=.3)
    S(T['supo'] - .05, 'golpe', g=.9); S(T['supo'] + .35, 'apagon', g=1)
    # el rastro del dinero
    S(T['d1'], 'whoosh', .5, g=.4)
    for i in range(3):
        S(T['d1'] + .5 + i * .7, 'tic', g=.4)
    S(T['encuentras'] - .1, 'enciende', g=.6); S(T['encuentras'] + .1, 'bum', g=.5)
    S(T['pues'] - .04, 'metal', g=.9); S(T['no_pues'], 'golpe', g=1); S(T['no_pues'] + .02, 'bum', g=.9)
    # la cartera dormida
    S(T['w1'], 'viento', 2.5, g=.3); S(T['y2010'], 'enciende', g=.5)
    S(T['hay'] - .9, 'metal', g=.6); S(T['hay'] - .55, 'clic', g=.9); S(T['hay'] - .45, 'riser', .5, g=.5)
    S(T['hay'] - .1, 'bum', g=.8)
    for i in range(4):
        S(T['millon'] + i * .5, 'metal', g=.35 + .05 * (i % 3))
    S(T['bitcoins'], 'golpe', g=.8)
    # noviembre 2021 y los millones
    S(T['m1'], 'whoosh', .4, g=.4); S(T['noviembre'], 'hoja', g=.9); S(T['y2021'], 'golpe', g=.7)
    S(T['m2'], 'billete', g=.6)
    for i in range(3):
        S(T['m2'] + .4 + i * .5, 'billete', g=.4)
    S(T['m73'], 'riser', T['millones'] - T['m73'], g=.5); S(T['millones'], 'bum', g=.9); S(T['dolares'], 'billete', g=.6)
    # pasa el código
    S(T['k1'], 'whoosh', .4, g=.35); S(T['paso2'], 'papel', g=.7); S(T['codigo'], 'whoosh', .5, g=.4); S(T['programador'], 'clic', g=.8)
    S(T['k2'], 'whoosh', .4, g=.35)
    for i in range(4):
        S(T['k2'] + .25 + i * .42, 'metal', g=.45)
    S(T['sin_el'], 'golpe', g=.6)
    # la lección
    for i in range(2):
        S(T['x1'] + .15 + i * .6, 'teclado', g=.55)
    for i in range(3):
        S(T['dejalo'] + .2 + i * 1.3, 'tinta', g=.5)
    # se fue, su código no; bucle
    S(T['z1'], 'viento', 1.6, g=.3); S(T['fue'], 'golpe', g=.6)
    S(T['z2'], 'teclado', g=.4); S(T['no_final'], 'bum', g=.8); S(T['no_final'] + .55, 'pop', g=.6)
    S(T['zg'], 'rebobina', .4, g=.8)


if __name__ == '__main__':
    efectos()
    ovs = C.escribe(PAGINAS, FIN)
    if len(sys.argv) < 2:
        json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(C.C['OUT'], 'efectos.json'), 'w'), indent=0, ensure_ascii=False)
    print(f'FIN {FIN} · {len(PAGINAS)} páginas · {len(SFX)} efectos')
