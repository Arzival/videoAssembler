"""Archivo #06 · Dieselgate — PROPUESTA v2 «maqueta viva» (VHS + Maqueta vertical, archivo_corto.py). No pisa la versión aprobada:
escribe en archivo/6/animaciones/v2/ con prefijo «av6v2-». Mismos tiempos de voz y mismos datos en pantalla que archivo06-dieselgate.py.

Qué sube de nivel:
- Un solo pueblo de maqueta recorrido en continuo: laboratorio → calle → (corte de cinta) la computadora del motor → salón → laboratorio
  de noche → carretera (en ▶▶ FF, siguiendo al auto) → planta de Volkswagen → oficina del director → pila de billetes → celda → tu escritorio.
- Vida: el auto rueda, cabecea al frenar y echa humo de partículas; ingenieros, peatones, alumnos, obreros y reporteros se mueven;
  las ventanas y los faroles se encienden al anochecer; sirenas y papeles cuando «le estalla todo».
- El «if (examen)» es una vía con palanca dentro de la computadora del motor: con el inspector presente el gas pasa por el FILTRO; sin él, al ESCAPE.
- Las cifras son objetos: torre de 40 bloques junto al bloque del límite, estacionamiento que se llena de autos (11 millones),
  torre de fajos de billetes con su etiqueta ($33,300 millones, la cifra de la voz) y los años 2015/2020 como bloques que caen.
- La cinta cuenta la historia: ❚❚ PAUSE congela el sello de «aprobado» en el aire («Pues no»), ▶▶ FF es el viaje a la carretera,
  el cuadro rueda (pierde el vertical) cuando estalla el escándalo y en los saltos de año, ● REC en la lección y ◀◀ REW al final:
  la cinta regresa al auto en pleno examen para «El auto no sabe que es trampa. Tú sí.».
Uso: python3 cli/animaciones/ejemplos/archivo06-dieselgate-v2.py [ids…]   (SOLO_HTML=1 solo escribe los HTML; la captura va con granja.py)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import archivo_corto as A
A.configura(6, sub='v2', pre='av6v2-')
from archivo_corto import el, tt, nr, vt, num, caja, leccion, W, ROJO, ORO, CIAN, AMBAR

VOZ = json.load(open(os.path.join(A.C['VOZ'], 'palabras.json')))['words'][-1]['end']
FIN = round(VOZ + 2.6, 2)
T = dict(examen=W('examen'), laboratorio=W('laboratorio'), perfecto=W('perfecto'), cual=W('cual'), sabe=W('sabe'), examinando=W('examinando'),
         porque=W('porque'), calle=W('calle'), m40=W('40'), permitido=W('permitido'), no=W('no', 15), programa=W('programa'), prende=W('prende'),
         solamente=W('solamente'), examen2=W('examen', 21), es=W('es', 23), alumno=W('alumno'), porta=W('porta'), maestro=W('maestro'), facil=W('facil'),
         mientras=W('mientras', 28.5), nadie=W('nadie'), pues=W('pues'), una=W('una', 33), universidad=W('universidad'), carretera=W('carretera'),
         mide=W('mide'), trampa=W('trampa'), ese=W('ese', 39), volkswagen=W('volkswagen'), y2015=W('2015'), estalla=W('estalla'),
         porque2=W('porque', 44), m11=W('11'), renuncia=W('renuncia'), y2020=W('2020'), costo=W('costo'), m33=W('$33,300'), y3=W('y', 57.5),
         ingeniero=W('ingeniero'), seguir=W('seguir'), prision=W('prision'), asi=W('asi', 62), piden=W('piden'), nombre=W('nombre'), el=W('el', 67),
         tu=W('tu', 69.5), FIN=FIN)
PAU0, PAU1 = T['pues'] - .05, T['una'] - .1
FF0, FF1 = T['universidad'] + .4, T['carretera'] + .2
CARD = W('si', 70, fin=True) + .35
RW0, RW1 = round(T['el'] - .62, 2), round(T['el'] - .06, 2)      # ◀◀ REW: la cinta regresa al laboratorio
VUELVE = round(T['cual'] + .3, 2)                                # segundo del mundo al que regresa (el auto «sabe» otra vez)
T.update(PAU0=PAU0, PAU1=PAU1, FF0=FF0, FF1=FF1, CARD=CARD, RW0=RW0, RW1=RW1)
MODOS = [(0, 'PLAY'), (PAU0, 'PAUSE'), (PAU1, 'PLAY'), (FF0, 'FF'), (FF1, 'PLAY'), (T['asi'] - .1, 'REC'), (T['asi'] + .9, 'PLAY'),
         (RW0, 'REW'), (RW1, 'PLAY'), (CARD - .05, 'STOP'), (CARD + .4, 'EJECT')]
FECHAS = [(0, '2014'), (T['y2015'] - .2, '2015'), (T['y2020'] - .2, '2020'), (RW1, '2014')]
RELOJ = [(0, PAU0, 10 * 3600, 10 * 3600 + 20 * 60), (PAU1, T['y2015'], 16 * 3600, 16 * 3600 + 8 * 60), (RW1, CARD, 10 * 3600 + 3 * 60, 10 * 3600 + 5 * 60)]
WARPS = [(PAU0, PAU1, 'pausa'), (RW0, RW1, 'rew', round((RW0 - VUELVE) / (RW1 - RW0), 3)), (RW1, FIN + 1, 'desde', VUELVE)]
TICKER = 'DIESELGATE  ·  HASTA 40 VECES LO PERMITIDO  ·  11 MILLONES DE AUTOS  ·  2015  ·  RENUNCIA EL DIRECTOR  ·  ARCHIVO 06  ·  '
# golpes de cinta: el cuadro rueda (pierde el vertical) o destella en los golpes de la historia
HITS = [(T['y2015'] - .2, .34, 'roll'), (T['estalla'], .5, 'roll'), (T['estalla'], .3, 'flash'), (T['y2020'] - .2, .34, 'roll'),
        (T['prision'], .22, 'flash'), (RW1 - .04, .3, 'roll')]
GL = lambda *ts: [(t, .28, .6) for t in ts]
SFX = []


def S(t, tipo, dur=None, g=1, f=None):
    SFX.append({'t': round(t, 3), 'tipo': tipo, 'g': g, **({'dur': round(dur, 3)} if dur else {}), **({'f': f} if f else {})})


# ------------------------------------------------------------------ posproceso: la cinta de archivo_corto + tilt-shift + rodado vertical + destello
def _post():
    p = A.POST
    for a, b in [
        ('uniforms:{tD:{value:RT.texture},uT:{value:0},uA:{value:0},uB:{value:0},uP:{value:0}}',
         'uniforms:{tD:{value:RT.texture},uT:{value:0},uA:{value:0},uB:{value:0},uP:{value:0},uR:{value:0},uF:{value:0}}'),
        ('uniform float uT,uA,uB,uP;', 'uniform float uT,uA,uB,uP,uR,uF;'),
        ('vec2 uv=vUv;float fr=', 'vec2 uv=vUv;uv.y=fract(uv.y+uR);float fr='),
        # tilt-shift de maqueta: desenfoque que crece hacia arriba y hacia abajo del plano de foco
        ('vec4 s0=tp(uv);', 'float bl=smoothstep(.13,.5,abs(uv.y-.43))*.0065;vec4 s0=tp(uv);'
                            'for(int i=0;i<6;i++){float an=float(i)*1.0472+.4;s0+=tp(uv+vec2(cos(an)*.5625,sin(an))*bl);}s0/=7.;'),
        ('r+=tp(uv+vec2(ca+o,tb*float(i)*.5)).r;b+=tp(uv-vec2(ca-o,-tb*float(i)*.5)).b;',
         'r+=tp(uv+vec2(ca+o,(tb+bl)*float(i)*.5)).r;b+=tp(uv-vec2(ca-o,-(tb+bl)*float(i)*.5)).b;'),
        ('float g=(s0.g*2.+tp(uv+vec2(0.,tb)).g+tp(uv-vec2(0.,tb)).g)/4.;', 'float g=(s0.g*2.+tp(uv+vec2(0.,tb+bl)).g+tp(uv-vec2(0.,tb+bl)).g)/4.;'),
        ('gl_FragColor=vec4(c,1.);', 'c*=1.-.92*step(.0001,uR)*step(fract(vUv.y+uR),.04);c+=uF*.3;gl_FragColor=vec4(c,1.);'),
        ("U.uP.value=m==='PAUSE'?1:0;", "U.uP.value=m==='PAUSE'?1:0;let rr=0,ff=0;for(const [h0,d,ty] of HITS){if(TT>=h0&&TT<h0+d){const q=(TT-h0)/d;"
                                        "if(ty==='roll')rr=(q*2)%1;else ff=Math.max(ff,1-q)}}U.uR.value=rr;U.uF.value=ff;"),
    ]:
        assert p.count(a) == 1, a
        p = p.replace(a, b)
    return f'const HITS={json.dumps(HITS)};' + p


POST2 = _post()
KW = dict(ticker_txt=TICKER, modos=MODOS, fechas=FECHAS, reloj=RELOJ, warps=WARPS, ticker_fin=CARD, post=POST2)

MUNDO = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'archivo06-dieselgate-v2.js')).read().replace('__T__', json.dumps(T))


def fechon(t, txt):
    """El año como fechador de cámara, grande, en el salto de cinta."""
    return el(txt, 600, 1150, t - .2, t + 1.5, 'blink', cls='vt amb', st='font-size:170px;background:rgba(0,0,0,.75);padding:0 22px;line-height:1')


def p1():
    S0, S1 = 0.0, T['cual'] - .3; A.nueva(S0)
    b = (nr('UN AUTO EN PLENO', 70, 320, 58, 0.1, S1, cls='ol')
         + tt('EXAMEN', 70, 400, 190, T['examen'], S1, color=ORO, cls='ol')
         + caja('EN UN LABORATORIO', 70, 610, T['laboratorio'], S1, fx='flip', cls='tt', st='font-size:58px')
         + tt('PERFECTO ✓', 70, 740, 104, T['perfecto'], S1, color='#7fe0a0', cls='ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['perfecto'] - .1), entra=False, **KW)


def p2():
    S0, S1 = T['cual'] - .3, T['porque'] - .3; A.nueva(S0)
    b = (tt('¿EL PROBLEMA?', 70, 320, 112, T['cual'], T['sabe'] - .2, color='#fff', cls='ol')
         + nr('EL AUTO', 70, 320, 66, T['sabe'] - .4, S1, cls='ol')
         + tt('SABE', 70, 400, 230, T['sabe'], S1, color=ROJO, cls='ol')
         + caja('QUE LO ESTÁN EXAMINANDO', 70, 660, T['examinando'] - .3, S1, fx='flip', cls='oro tt', st='font-size:54px;color:#2a1600'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['sabe'] - .1), **KW)


def p3():
    S0, S1 = T['porque'] - .3, T['no'] - .3; A.nueva(S0)
    b = (nr('AFUERA, EN LA CALLE', 70, 320, 60, T['porque'] + .2, S1, cls='ol')
         + nr('CONTAMINA HASTA', 70, 400, 56, T['calle'] + .4, S1, color=ORO, cls='ol')
         + num([[0, 1], [T['m40'], 40, .7]], 70, 470, 240, T['m40'], S1, f='', suf='×', color=ROJO)
         + caja('MÁS DE LO PERMITIDO', 70, 740, T['permitido'] - .6, S1, fx='flip', cls='rojo tt', st='font-size:48px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['m40'] - .1), **KW)


def p4():
    S0, S1 = T['no'] - .3, T['es'] - .3; A.nueva(S0)
    b = (tt('NO ES UNA FALLA', 70, 320, 104, T['no'], T['programa'] - .1, color='#fff', cls='ol')
         + nr('ES UN', 70, 320, 66, T['programa'] - .3, S1, cls='ol')
         + tt('PROGRAMA', 70, 400, 150, T['programa'], S1, color=ORO, cls='ol')
         + caja('PRENDE LOS CONTROLES<br>DE CONTAMINACIÓN', 70, 600, T['prende'], T['solamente'] - .05, fx='flip', cls='tt', st='font-size:46px')
         + tt('SOLO EN<br>EL EXAMEN', 70, 596, 104, T['solamente'], S1, color=ROJO, cls='ol', st='line-height:1'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['programa'] - .1, T['solamente'] + .8), **KW)


def p5():
    S0, S1 = T['es'] - .3, T['mientras'] - .3; A.nueva(S0)
    b = (nr('COMO UN ALUMNO QUE', 70, 320, 58, T['alumno'] - .3, T['facil'] - .1, cls='ol')
         + tt('SE PORTA BIEN', 70, 400, 120, T['alumno'] + .7, T['facil'] - .1, color=ORO, cls='ol')
         + caja('MIENTRAS EL MAESTRO LO VE', 70, 580, T['maestro'] - .4, T['facil'] - .1, fx='flip', cls='tt', st='font-size:52px')
         + tt('¿FÁCIL, NO?', 70, 320, 130, T['facil'], S1, color='#fff', cls='ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['facil'] - .1), **KW)


def p6():
    S0, S1 = T['mientras'] - .3, FF0 - .1; A.nueva(S0)
    b = (nr('MIENTRAS SEA EN EL LABORATORIO…', 70, 320, 48, T['mientras'], PAU0 - .05, cls='ol', w=940)
         + tt('NADIE SE<br>ENTERA', 70, 400, 140, T['nadie'], PAU0 - .05, color=ORO, cls='ol', st='line-height:1')
         + tt('PUES NO', 70, 340, 190, PAU0 + .02, S1, color=ROJO, cls='ol')
         + el('❚❚ PUES NO', 70, 560, PAU0 + .05, PAU1, 'blink', cls='vt amb', st='font-size:84px;background:#000;padding:0 18px')
         + nr('UNA UNIVERSIDAD SACA EL AUTO', 70, 560, 50, T['una'], S1, cls='ol', w=940))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(PAU1 - .05), **KW)


def p7():
    S0, S1 = FF0 - .1, T['ese'] - .3; A.nueva(S0)
    b = (nr('A LA CARRETERA', 70, 320, 66, FF0, S1, cls='ol')
         + caja('WEST VIRGINIA UNIVERSITY', 70, 420, FF1, S1, fx='flip', cls='tt', st='font-size:46px')
         + nr('LO MIDE Y DESCUBRE', 70, 540, 56, T['mide'], S1, color=ORO, cls='ol')
         + tt('LA TRAMPA', 70, 620, 146, T['trampa'], S1, color=ROJO, cls='ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(FF1 - .05, T['trampa'] - .05), **KW)


def p8():
    S0, S1 = T['ese'] - .3, T['renuncia'] - .3; A.nueva(S0)
    b = (nr('ESE AUTO ES UN', 70, 320, 58, T['ese'], T['porque2'] - .1, cls='ol')
         + tt('VOLKSWAGEN', 70, 400, 116, T['volkswagen'], T['porque2'] - .1, color=CIAN, cls='ol')
         + caja('2015: LE ESTALLA TODO', 70, 590, T['y2015'], T['porque2'] - .1, fx='flip', cls='rojo tt', st='font-size:58px')
         + fechon(T['y2015'], '2015')
         + nr('EL PROGRAMA ESTÁ EN UNOS', 70, 320, 52, T['porque2'], S1, cls='ol')
         + num([[0, 0], [T['m11'], 11, .8]], 70, 400, 260, T['m11'], S1, f='', color=ORO)
         + caja('MILLONES DE AUTOS', 70, 680, T['m11'] + .5, S1, fx='flip', cls='tt', st='font-size:62px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['estalla'] - .05, T['porque2'] - .1), **KW)


def p9():
    S0, S1 = T['renuncia'] - .3, T['y3'] - .3; A.nueva(S0)
    b = (tt('RENUNCIA<br>EL DIRECTOR', 70, 320, 112, T['renuncia'], T['y2020'] - .2, color='#fff', cls='ol', st='line-height:1')
         + fechon(T['y2020'], '2020')
         + nr('PARA 2020 YA COSTABA', 70, 320, 58, T['y2020'] - .1, S1, cls='ol')
         + num([[0, 0], [T['m33'], 33300, 1.4]], 70, 400, 170, T['m33'], S1, f='c', pre='$', color=ROJO)
         + caja('MILLONES DE DÓLARES', 70, 620, T['m33'] + 1.6, S1, fx='flip', cls='oro tt', st='font-size:60px;color:#2a1600'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['y2020'] - .15), **KW)


def p10():
    S0, S1 = T['y3'] - .3, T['asi'] - .3; A.nueva(S0)
    b = (nr('Y A UN INGENIERO…', 70, 320, 62, T['ingeniero'] - .1, S1, cls='ol')
         + caja('SEGUIR ÓRDENES NO LO SALVÓ', 70, 410, T['seguir'], S1, fx='flip', cls='tt', st='font-size:50px')
         + tt('PRISIÓN', 70, 540, 150, T['prision'], S1, color=ROJO, cls='ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['prision'] - .1), **KW)


def p11():
    S0, S1 = T['asi'] - .3, FIN; A.nueva(S0)
    b = (leccion(T['asi'], T['el'] - .1, 'SI TE PIDEN PROGRAMAR UNA TRAMPA, TU NOMBRE TAMBIÉN VA EN ESE CÓDIGO')
         + leccion(T['el'] - .08, CARD, 'EL AUTO NO SABE QUE ES TRAMPA. TÚ SÍ.', fx='cut')
         + A.tarjeta_final(CARD, 6, 'EL AUTO QUE SABÍA'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(RW0, T['el'] - .1, CARD - .05), sale=False, **KW)


PAGINAS = [('p1-gancho', 0.0, T['cual'] - .3, p1), ('p2-sabe', T['cual'] - .3, T['porque'] - .3, p2), ('p3-calle', T['porque'] - .3, T['no'] - .3, p3),
           ('p4-programa', T['no'] - .3, T['es'] - .3, p4), ('p5-alumno', T['es'] - .3, T['mientras'] - .3, p5), ('p6-pues-no', T['mientras'] - .3, FF0 - .1, p6),
           ('p7-carretera', FF0 - .1, T['ese'] - .3, p7), ('p8-volkswagen', T['ese'] - .3, T['renuncia'] - .3, p8), ('p9-costo', T['renuncia'] - .3, T['y3'] - .3, p9),
           ('p10-ingeniero', T['y3'] - .3, T['asi'] - .3, p10), ('p11-leccion', T['asi'] - .3, FIN, p11)]

# ───────── efectos solo para las animaciones: nada de sonidos de fondo continuos (Armando, 2 nov 2026)
S(.05, 'clunk', g=.5); S(T['examen'], 'sub', g=.6); S(T['perfecto'], 'palomita', g=.5)
S(T['sabe'], 'sub', g=.8); S(T['sabe'] + .05, 'clic', g=.5)
S(T['porque'], 'motor', 2.0, g=.45); S(T['m40'], 'sello', g=.6)
for i in range(0, 40, 8):
    S(T['m40'] + i * .0175, 'clic', g=.3)
S(T['programa'], 'teletipo', .8, g=.45); S(T['prende'], 'clic', g=.5); S(T['solamente'] + .8, 'clunk', g=.5); S(T['examen2'] + .05, 'clic', g=.5)
S(T['porta'], 'palomita', g=.4); S(T['facil'], 'papel', g=.5)
S(PAU0, 'clunk', g=.6); S(PAU0 + .02, 'sub', g=.7); S(PAU1, 'clunk', g=.6)
S(FF0, 'clunk', g=.6); S(FF0 + .03, 'rew', FF1 - FF0, g=.5); S(FF1, 'clunk', g=.6); S(T['mide'], 'modem', g=.3); S(T['trampa'], 'sello', g=.7)
S(T['y2015'] - .2, 'clunk', g=.5); S(T['estalla'], 'sub', g=.9); S(T['estalla'] + .1, 'papel', g=.5)
for i in range(0, 6):
    S(T['m11'] - .2 + i * .2, 'clic', g=.35)
S(T['renuncia'], 'papel', g=.5); S(T['y2020'] - .2, 'clunk', g=.5)
for i in range(0, 6):
    S(T['m33'] + i * .27, 'papel', g=.35)
S(T['m33'] + 1.65, 'sello', g=.5)
S(T['seguir'], 'papel', g=.4)
for i in range(0, 4):
    S(T['prision'] - .25 + i * .15, 'clunk', g=.4)
S(T['asi'] - .1, 'clunk', g=.6); S(T['piden'], 'teletipo', 1.2, g=.4); S(T['nombre'] + .3, 'marca', g=.4)
S(RW0, 'clunk', g=.6); S(RW0 + .03, 'rew', RW1 - RW0, g=.5); S(RW1, 'clunk', g=.6); S(T['el'] + .45, 'sub', g=.5)
S(CARD - .05, 'clunk', g=.6); S(CARD + .4, 'clunk', g=.5)

if __name__ == '__main__':
    os.makedirs(A.C['OUT'], exist_ok=True)
    ovs = A.escribe(PAGINAS, FIN, ocultar=[(CARD, FIN + 1)])
    if len(sys.argv) < 2:
        json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(A.C['OUT'], 'efectos.json'), 'w'), indent=0)
        lote = json.load(open(os.path.join(A.C['OUT'], 'lote.json')))
        json.dump([[r['html'], r['dur'], r['out'], 1 if r['html'].endswith('/sub.html') else 3] for r in lote],
                  open(os.path.join(A.C['OUT'], 'lista.json'), 'w'), indent=1)
    print(f'FIN {FIN} · {len(SFX)} efectos')
