"""Archivo #07 · Mirai (2016) — VHS + Maqueta vertical v2 (archivo_corto.py), partiendo de la plantilla archivo06-dieselgate-v2.
Escribe en archivo/7/animaciones/ con prefijo «av7v2-». Mundo 3D en archivo07-mirai-v2.js.

Un solo pueblo de maqueta recorrido en continuo: el servidor de Minecraft con su mundo de bloques flotando (se desmorona cuando
«ya no aguanta») → el atacante con capucha, su botón y las monedas que cobra → servidores chicos que caen y la empresa que protege
con su escudo agrietado → la casa a la que le rompen las ventanas y luego le cobran «protección» → el barrio: cada casa con su cámara
y su router, los LED se ponen rojos y todos disparan a la vez; la llave que prueba contraseñas de fábrica en el candado del router, la
lista de contraseñas (+60) y los post-its «admin» → el pleito de Minecraft sobre un bloque gigante (❚❚ PAUSE en «Pues no») → el ejército
MIRAI en formación con sus letras que caen → ▶▶ FF al foro de hackers, el código se publica y vuela a cualquiera → Dyn como agenda de
internet sobre su edificio; Twitter, Netflix, GitHub y Reddit «no abren» → el juzgado: tres culpables, la celda vacía, la torre de
$8.6 millones «por otros ataques» → ● REC: tu escritorio, borras «admin» y guardas una contraseña nueva; la cámara «tonta» con el LED rojo.
Uso: python3 cli/animaciones/ejemplos/archivo07-mirai-v2.py [ids…]   (SOLO_HTML=1 solo escribe los HTML)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import archivo_corto as A
A.configura(7, pre='av7v2-')
from archivo_corto import el, tt, nr, vt, num, caja, leccion, W, ROJO, ORO, CIAN, AMBAR

VOZ = json.load(open(os.path.join(A.C['VOZ'], 'palabras.json')))['words'][-1]['end']
FIN = round(VOZ + 2.6, 2)
T = dict(servidor=W('servidor'), cayendo=W('cayendo'), como=W('como'), personas=W('personas'), cambian=W('cambian'), alguien=W('alguien'),
         manda=W('manda'), trafico=W('trafico'), aguanta=W('aguanta'), no=W('no', 12.5), jugar=W('jugar'), cobrar=W('cobrar'), ataca=W('ataca'),
         minecraft2=W('minecraft', 17), tambien=W('tambien'), empresas=W('empresas'), protegen=W('protegen'), es=W('es', 23), rompe=W('rompe'),
         ventanas=W('ventanas'), luego=W('luego', 25), cobrar2=W('cobrar', 25.5), casa=W('casa'), y1=W('y', 28), saca=W('saca'),
         ejercito=W('ejercito'), camaras=W('camaras'), routers=W('routers'), casas=W('casas'), todos=W('todos'), entrar=W('entrar'),
         prueba=W('prueba'), contrasenas=W('contrasenas'), tiene=W('tiene', 43), lista=W('lista'), m60=W('60'), claro=W('claro'), gente=W('gente'),
         cambia=W('cambia'), facil=W('facil'), pleito=W('pleito'), pues=W('pues'), este=W('este', 54.5), ejercito2=W('ejercito', 55),
         botnet=W('botnet'), mirai=W('mirai'), y2016=W('2016'), empezo=W('empezo'), tumbar=W('tumbar'), luego2=W('luego', 62), codigo=W('codigo'),
         publica=W('publica'), foro=W('foro'), cualquiera=W('cualquiera'), copiarlo=W('copiarlo'), y2=W('y', 69), solo=W('solo', 69), el21=W('21'),
         octubre=W('octubre'), ataques=W('ataques', 73), dyn=W('dyn'), dyn2=W('dyn', 76.5), agenda=W('agenda'), sin=W('sin'), twitter=W('twitter'),
         netflix=W('netflix'), github=W('github'), reddit=W('reddit'), dejan=W('dejan'), tres=W('tres'), culpables=W('culpables'),
         ninguno=W('ninguno'), carcel=W('carcel'), uno=W('uno', 92), m86=W('8.6'), dolares=W('dolares'), otros=W('otros'), asi=W('asi', 99),
         programas=W('programas'), cambiar=W('cambiar', 101), fabrica3=W('fabrica', 102.5), aparato=W('aparato'), tonto=W('tonto'),
         peligroso=W('peligroso'), FIN=FIN)
PAU0, PAU1 = T['pues'] - .05, T['este'] - .1
FF0, FF1 = T['luego2'] - .35, T['luego2'] + .55
CARD = W('peligroso', 107, fin=True) + .35
T.update(PAU0=PAU0, PAU1=PAU1, FF0=FF0, FF1=FF1, CARD=CARD)
MODOS = [(0, 'PLAY'), (PAU0, 'PAUSE'), (PAU1, 'PLAY'), (FF0, 'FF'), (FF1, 'PLAY'), (T['asi'] - .1, 'REC'), (T['asi'] + .9, 'PLAY'),
         (CARD - .05, 'STOP'), (CARD + .4, 'EJECT')]
FECHAS = [(0, '2016'), (T['el21'] - .2, 'OCT. 21 2016'), (T['tres'] - .2, '')]
WARPS = [(PAU0, PAU1, 'pausa')]
TICKER = 'MIRAI  ·  UN EJÉRCITO DE CÁMARAS Y ROUTERS  ·  MÁS DE 60 CONTRASEÑAS DE FÁBRICA  ·  DYN  ·  ARCHIVO 07  ·  '
HITS = [(T['aguanta'], .4, 'roll'), (T['aguanta'], .3, 'flash'), (T['mirai'] - .1, .34, 'roll'), (T['el21'] - .2, .34, 'roll'),
        (T['ataques'], .3, 'flash'), (T['sin'], .3, 'roll'), (T['carcel'], .22, 'flash')]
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
KW = dict(ticker_txt=TICKER, modos=MODOS, fechas=FECHAS, warps=WARPS, ticker_fin=CARD, post=POST2)

MUNDO = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'archivo07-mirai-v2.js')).read().replace('__T__', json.dumps(T))


def fechon(t, txt, y=1150, size=150):
    """La fecha como fechador de cámara, grande, en el salto de cinta."""
    return el(txt, 60, y, t - .2, t + 1.5, 'blink', cls='vt amb', st=f'font-size:{size}px;background:rgba(0,0,0,.75);padding:0 22px;line-height:1')


def p1():
    S0, S1 = 0.0, T['alguien'] - .3; A.nueva(S0)
    b = (nr('UN SERVIDOR DE', 70, 320, 62, 0.1, S1, cls='ol')
         + tt('MINECRAFT', 70, 400, 134, T['servidor'] + .3, S1, color='#7fe0a0', cls='ol')
         + caja('SE ESTÁ CAYENDO', 70, 580, T['cayendo'], T['como'] - .1, fx='flip', cls='rojo tt', st='font-size:58px')
         + tt('¿CÓMO PASÓ?', 70, 580, 104, T['como'], S1, color='#fff', cls='ol')
         + caja('ALGO QUE MUCHAS PERSONAS<br>NUNCA CAMBIAN', 70, 720, T['personas'] - .3, S1, fx='flip', cls='oro tt', st='font-size:46px;color:#2a1600'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['cayendo'] - .1), entra=False, **KW)


def p2():
    S0, S1 = T['alguien'] - .3, T['no'] - .3; A.nueva(S0)
    b = (nr('ALGUIEN LO TIRA', 70, 320, 66, T['alguien'], S1, cls='ol')
         + tt('A PROPÓSITO', 70, 400, 124, T['alguien'] + .7, S1, color=ROJO, cls='ol')
         + caja('TRÁFICO FALSO', 70, 570, T['trafico'], S1, fx='flip', cls='tt', st='font-size:58px')
         + tt('YA NO AGUANTA', 70, 680, 100, T['aguanta'], S1, color=ORO, cls='ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['manda'] - .1, T['aguanta'] - .05), **KW)


def p3():
    S0, S1 = T['no'] - .3, T['es'] - .3; A.nueva(S0)
    b = (nr('NO LO HACE PARA JUGAR', 70, 320, 62, T['no'], T['ataca'] - .2, cls='ol')
         + tt('LO HACE PARA<br>COBRAR', 70, 400, 120, T['cobrar'] - .4, T['ataca'] - .2, color=ORO, cls='ol', st='line-height:1')
         + nr('ATACA A SERVIDORES', 70, 320, 62, T['ataca'], T['tambien'] - .2, cls='ol')
         + tt('DE MINECRAFT', 70, 400, 116, T['minecraft2'] - .2, T['tambien'] - .2, color='#7fe0a0', cls='ol')
         + nr('Y A LAS EMPRESAS', 70, 320, 62, T['tambien'], S1, cls='ol')
         + tt('QUE LOS<br>PROTEGEN', 70, 400, 120, T['protegen'] - .3, S1, color=CIAN, cls='ol', st='line-height:1')
         + caja('DE ESTOS MISMOS ATAQUES', 70, 650, T['protegen'] + .6, S1, fx='flip', cls='rojo tt', st='font-size:48px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['ataca'] - .1, T['tambien'] - .1), **KW)


def p4():
    S0, S1 = T['es'] - .3, T['y1'] - .3; A.nueva(S0)
    b = (nr('ES COMO EL QUE', 70, 320, 62, T['es'], S1, cls='ol')
         + tt('ROMPE TUS<br>VENTANAS', 70, 400, 120, T['rompe'], S1, color=ROJO, cls='ol', st='line-height:1')
         + caja('Y LUEGO TE COBRA<br>POR CUIDAR TU CASA', 70, 650, T['luego'], S1, fx='flip', cls='oro tt', st='font-size:50px;color:#2a1600'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['rompe'] + .1), **KW)


def p5():
    S0, S1 = T['y1'] - .3, T['todos'] - .3; A.nueva(S0)
    b = (tt('¿DE DÓNDE SACA<br>TANTO TRÁFICO?', 70, 320, 96, T['y1'], T['ejercito'] - .2, color='#fff', cls='ol', st='line-height:1')
         + nr('UN EJÉRCITO DE', 70, 320, 62, T['ejercito'] - .2, S1, cls='ol')
         + tt('CÁMARAS', 70, 400, 140, T['camaras'], S1, color=ORO, cls='ol')
         + tt('Y ROUTERS', 70, 550, 140, T['routers'], S1, color=CIAN, cls='ol')
         + caja('DE MÚLTIPLES CASAS', 70, 720, T['casas'] - .3, S1, fx='flip', cls='tt', st='font-size:54px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['camaras'] - .1), **KW)


def p6():
    S0, S1 = T['todos'] - .3, T['facil'] - .3; A.nueva(S0)
    b = (tt('TODOS ATACAN<br>AL MISMO TIEMPO', 70, 320, 96, T['todos'], T['entrar'] - .3, color=ROJO, cls='ol', st='line-height:1')
         + nr('PARA ENTRAR SOLO PRUEBA', 70, 320, 54, T['entrar'] - .2, T['lista'] - .3, cls='ol', w=940)
         + caja('CONTRASEÑAS DE FÁBRICA', 70, 400, T['contrasenas'] - .3, T['lista'] - .3, fx='flip', cls='oro tt', st='font-size:56px;color:#2a1600')
         + nr('UNA LISTA DE MÁS DE', 70, 320, 60, T['lista'] - .2, T['claro'] - .2, cls='ol')
         + num([[0, 0], [T['m60'], 60, .6]], 70, 400, 220, T['m60'] - .1, T['claro'] - .2, f='', color=ORO)
         + caja('CONTRASEÑAS', 70, 650, T['m60'] + .4, T['claro'] - .2, fx='flip', cls='tt', st='font-size:58px')
         + nr('Y MUCHA GENTE', 70, 320, 62, T['claro'], S1, cls='ol')
         + tt('NO LAS CAMBIA', 70, 400, 120, T['gente'], S1, color=ROJO, cls='ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['todos'] - .1, T['m60'] - .05), **KW)


def p7():
    S0, S1 = T['facil'] - .3, T['este'] - .3; A.nueva(S0)
    b = (tt('¿FÁCIL, NO?', 70, 320, 130, T['facil'], PAU0 - .05, color='#fff', cls='ol')
         + caja('UN PLEITO DE MINECRAFT Y YA', 70, 490, T['pleito'] - .3, PAU0 - .05, fx='flip', cls='tt', st='font-size:50px')
         + tt('PUES NO', 70, 340, 168, PAU0 + .02, S1, color=ROJO, cls='ol')
         + el('❚❚ PUES NO', 70, 560, PAU0 + .05, S1, 'blink', cls='vt amb', st='font-size:84px;background:#000;padding:0 18px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(PAU0 - .05), **KW)


def p8():
    S0, S1 = T['este'] - .3, FF0 - .1; A.nueva(S0)
    b = (nr('ES UN EJÉRCITO: UNA BOTNET', 70, 320, 56, T['ejercito2'] - .3, S1, cls='ol', w=940)
         + tt('MIRAI', 70, 400, 220, T['mirai'], S1, color=ROJO, cls='ol')
         + fechon(T['y2016'], '2016')
         + caja('EMPIEZA A TUMBAR<br>SERVIDORES DE MINECRAFT', 70, 660, T['empezo'], S1, fx='flip', cls='tt', st='font-size:48px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['mirai'] - .1, T['y2016'] - .1), **KW)


def p9():
    S0, S1 = FF0 - .1, T['y2'] - .3; A.nueva(S0)
    b = (nr('LUEGO SU CÓDIGO SE PUBLICA', 70, 320, 54, FF0 + .1, S1, cls='ol', w=940)
         + caja('EN UN FORO DE HACKERS', 70, 410, T['foro'] - .2, S1, fx='flip', cls='rojo tt', st='font-size:52px')
         + tt('CUALQUIERA<br>PUEDE COPIARLO', 70, 540, 104, T['cualquiera'], S1, color=ORO, cls='ol', st='line-height:1'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(FF1 - .05, T['cualquiera'] - .05), **KW)


def p10():
    S0, S1 = T['y2'] - .3, T['dyn2'] - .3; A.nueva(S0)
    b = (tt('YA NO SOLO ES<br>MINECRAFT', 70, 320, 104, T['y2'], T['el21'] - .3, color='#fff', cls='ol', st='line-height:1')
         + fechon(T['el21'], '21 OCT. 2016', y=1110, size=130)
         + nr('21 DE OCTUBRE · ATAQUE CONTRA', 70, 320, 50, T['el21'], S1, cls='ol', w=940)
         + tt('DYN', 70, 400, 240, T['dyn'] - .1, S1, color=ORO, cls='ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['el21'] - .3, T['ataques']), **KW)


def p11():
    S0, S1 = T['dyn2'] - .3, T['tres'] - .3; A.nueva(S0)
    b = (nr('DYN ES COMO', 70, 320, 62, T['dyn2'], T['sin'] - .2, cls='ol')
         + tt('LA AGENDA DE<br>INTERNET', 70, 400, 116, T['agenda'] - .2, T['sin'] - .2, color=ORO, cls='ol', st='line-height:1')
         + caja('SIN ELLA, NADIE ENCUENTRA LOS SITIOS', 70, 320, T['sin'], S1, fx='flip', cls='rojo tt', st='font-size:42px')
         + tt('TWITTER', 70, 420, 76, T['twitter'], S1, color='#5cc3ff', cls='ol', fx='zoom')
         + tt('NETFLIX', 520, 420, 76, T['netflix'], S1, color='#ff4a52', cls='ol', fx='zoom')
         + tt('GITHUB', 70, 520, 76, T['github'], S1, color='#fff', cls='ol', fx='zoom')
         + tt('REDDIT', 520, 520, 76, T['reddit'], S1, color='#ff7a3c', cls='ol', fx='zoom')
         + tt('DEJAN DE ABRIR', 70, 640, 96, T['dejan'], S1, color=ROJO, cls='ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['sin'] - .1, T['dejan'] - .1), **KW)


def p12():
    S0, S1 = T['tres'] - .3, T['asi'] - .3; A.nueva(S0)
    b = (tt('3 CULPABLES', 70, 320, 130, T['tres'], T['ninguno'] - .2, color='#fff', cls='ol')
         + nr('SE DECLARARON CULPABLES POR MIRAI', 70, 480, 44, T['culpables'] - .2, T['ninguno'] - .2, cls='ol', w=940)
         + tt('NINGUNO PISA<br>LA CÁRCEL', 70, 320, 112, T['ninguno'], T['uno'] - .2, color=ORO, cls='ol', st='line-height:1')
         + nr('UNO TIENE QUE PAGAR', 70, 320, 60, T['uno'], S1, cls='ol')
         + num([[0, 0], [T['m86'], 8.6, 1.0]], 70, 400, 180, T['m86'] - .1, S1, f='1', pre='$', color=ROJO)
         + caja('MILLONES DE DÓLARES', 70, 600, T['m86'] + .7, S1, fx='flip', cls='oro tt', st='font-size:58px;color:#2a1600')
         + caja('…POR OTROS ATAQUES', 70, 720, T['otros'] - .1, S1, fx='flip', cls='tt', st='font-size:54px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['ninguno'] - .1, T['otros'] - .2), **KW)


def p13():
    S0, S1 = T['asi'] - .3, FIN; A.nueva(S0)
    b = (leccion(T['asi'], T['aparato'] - .4, 'SI PROGRAMAS, CAMBIA LAS CONTRASEÑAS DE FÁBRICA')
         + leccion(T['aparato'] - .38, CARD, 'NINGÚN APARATO ES DEMASIADO TONTO PARA SER PELIGROSO', fx='cut')
         + A.tarjeta_final(CARD, 7, 'EL EJÉRCITO DE CÁMARAS'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['aparato'] - .4, CARD - .05), sale=False, **KW)


PAGINAS = [('p1-gancho', 0.0, T['alguien'] - .3, p1), ('p2-ataque', T['alguien'] - .3, T['no'] - .3, p2), ('p3-cobrar', T['no'] - .3, T['es'] - .3, p3),
           ('p4-ventanas', T['es'] - .3, T['y1'] - .3, p4), ('p5-ejercito', T['y1'] - .3, T['todos'] - .3, p5), ('p6-contrasenas', T['todos'] - .3, T['facil'] - .3, p6),
           ('p7-pues-no', T['facil'] - .3, T['este'] - .3, p7), ('p8-mirai', T['este'] - .3, FF0 - .1, p8), ('p9-foro', FF0 - .1, T['y2'] - .3, p9),
           ('p10-dyn', T['y2'] - .3, T['dyn2'] - .3, p10), ('p11-agenda', T['dyn2'] - .3, T['tres'] - .3, p11), ('p12-juicio', T['tres'] - .3, T['asi'] - .3, p12),
           ('p13-leccion', T['asi'] - .3, FIN, p13)]

# ───────── efectos solo para las animaciones: nada de sonidos de fondo continuos (Armando, 2 nov 2026)
S(.05, 'clunk', g=.5); S(T['servidor'] + .3, 'sub', g=.6)
for i in range(4):
    S(T['cayendo'] + .2 + i * .3, 'clic', g=.3)
S(T['como'], 'papel', g=.4); S(T['personas'] - .3, 'marca', g=.4)
S(T['manda'] - .3, 'clic', g=.6); S(T['manda'], 'teletipo', 1.6, g=.35)
S(T['aguanta'], 'sub', g=.9); S(T['aguanta'] + .1, 'clunk', g=.6)
for i in range(6):
    S(T['aguanta'] + .2 + i * .14, 'clic', g=.3)
S(T['jugar'] - .2, 'sello', g=.5)
for i in range(0, 12, 3):
    S(T['cobrar'] - .25 + i * .04 * 3, 'moneda', g=.4)
for i in range(4):
    S(T['minecraft2'] - .1 + i * .25, 'clunk', g=.35)
S(T['protegen'], 'sub', g=.5); S(T['protegen'] + .1, 'papel', g=.4)
for i in range(3):
    S(T['rompe'] + .15 + i * .33, 'papel', g=.55); S(T['rompe'] + .17 + i * .33, 'clic', g=.5)
S(T['cobrar2'] - .1, 'sello', g=.5)
S(T['y1'], 'papel', g=.4); S(T['camaras'], 'palomita', g=.35); S(T['routers'], 'palomita', g=.35)
S(T['todos'], 'sub', g=.7); S(T['todos'] + .05, 'teletipo', 1.4, g=.35)
for i in range(4):
    S(T['prueba'] + i * .33, 'llave' if i == 0 else 'clic', g=.45)
S(T['prueba'] + 1.1, 'clunk', g=.6); S(T['lista'], 'teletipo', 1.6, g=.4); S(T['m60'], 'sello', g=.6)
for i in range(0, 8, 2):
    S(T['gente'] - .2 + i * .12, 'papel', g=.35)
S(T['facil'], 'papel', g=.4); S(T['pleito'], 'clic', g=.4)
S(PAU0, 'clunk', g=.6); S(PAU0 + .02, 'sub', g=.7); S(PAU1, 'clunk', g=.6)
S(T['ejercito2'] - .2, 'teletipo', 1.2, g=.3); S(T['mirai'] - .15, 'sub', g=.8)
for i in range(5):
    S(T['mirai'] - .15 + i * .09 + .25, 'clunk', g=.4)
S(T['y2016'] - .2, 'clunk', g=.5)
for i in range(3):
    S(T['tumbar'] + .2 + i * .3 + .3, 'clunk', g=.4)
S(FF0, 'clunk', g=.6); S(FF0 + .03, 'rew', FF1 - FF0, g=.5); S(FF1, 'clunk', g=.6)
S(T['publica'], 'sello', g=.5)
for i in range(0, 10, 2):
    S(T['cualquiera'] - .15 + i * .12, 'papel', g=.35)
S(T['el21'] - .2, 'clunk', g=.5); S(T['ataques'], 'sub', g=.9); S(T['ataques'] + .05, 'teletipo', 1.2, g=.35)
S(T['agenda'] - .2, 'papel', g=.45); S(T['sin'], 'sub', g=.6)
for k in ('twitter', 'netflix', 'github', 'reddit'):
    S(T[k], 'clic', g=.45)
S(T['dejan'], 'clunk', g=.5)
for i in range(3):
    S(T['tres'] + i * .18, 'clic', g=.4); S(T['culpables'] + i * .15, 'sello', g=.35)
S(T['ninguno'], 'clunk', g=.5); S(T['carcel'] - .1, 'marca', g=.4)
for i in range(0, 60, 12):
    S(T['m86'] - .2 + i * .02, 'papel', g=.35)
S(T['dolares'], 'sello', g=.5); S(T['otros'] - .1, 'papel', g=.4)
S(T['asi'] - .1, 'clunk', g=.6); S(T['cambiar'], 'teletipo', 1.6, g=.4); S(T['cambiar'] + 1.6, 'palomita', g=.45); S(T['tonto'] - .2, 'marca', g=.4)
S(CARD - .05, 'clunk', g=.6); S(CARD + .4, 'clunk', g=.5)

if __name__ == '__main__':
    os.makedirs(A.C['OUT'], exist_ok=True)
    ovs = A.escribe(PAGINAS, FIN, ocultar=[(CARD, FIN + 1)])
    if len(sys.argv) < 2:
        json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(A.C['OUT'], 'efectos.json'), 'w'), indent=0)
    print(f'FIN {FIN} · {len(SFX)} efectos')
