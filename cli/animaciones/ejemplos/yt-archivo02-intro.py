"""YouTube · Archivo #02 «5 hackeos que cambiaron internet» · intro (0–32.25 s) + capa de subtítulos de todo el video.
Estilo VHS + Maqueta horizontal (archivo_largo.py). Diorama: la sala de archivo con las cinco piezas del caso
(maqueta_piezas/intro2.js): la red de 1988, el hospital con su ambulancia, la carta de amor, el perfil de MySpace y el
servidor con candado SSH. Cold open en la red de 1988 (NOV. 02 1988, 20:30): el gusano sale de MIT, se copia de terminal
en terminal y la red se parte; luego la cámara abre a las cinco piezas («5 historias»), visita la ambulancia que no dejan
llegar y cierra con «de cada una, una lección».
Uso: python3 cli/animaciones/ejemplos/yt-archivo02-intro.py [intro|sub]   (escribe _html/, overlays-intro.json, overlays-sub.json)
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ya2
from ya2 import A
from archivo_largo import el, tt, nr, vt, caja, pin, leccion, W, frase, ROJO, ORO, CIAN

S0I, S1I = ya2.CAPS['intro']
T = dict(ocho=W('8'), noviembre=W('noviembre'), y1988=W('1988'), estudiante=W('estudiante'), posgrado=W('posgrado'),
         red=W('red'), mit=W('mit'), suelta=W('suelta'), programa=W('programa'), copia=W('copia'), dias=W('dias'),
         internet=W('internet'), partido=W('partido'), ojo=W('ojo'), siquiera=W('siquiera'), mit2=W('mit', 16),
         estudiaba=W('estudiaba'), cornell=W('cornell'), primera=W('primera'), cinco=W('5'), historias=W('historias'),
         hackeos=W('hackeos'), cambiaron=W('cambiaron'), segunda=W('segunda'), ambulancia=W('ambulancia'), dejan=W('dejan'),
         hospital=W('hospital'), cada=W('cada'), leccion=W('leccion'), codigo=W('codigo', 30))
P1 = 14.8          # corte entre las dos páginas (pausa antes de «Y ojo»)
ANCHO = T['primera'] - .3

MUNDO = r"""
const T=__T__;
const Z=SALA2(M);const {S,P,red,ambulancia,k,eo}=Z;
const C=(s,f,Zm,o={})=>{const [x,,z]=P(s-(o.dx??0)*Zm,f);return {x,y:o.y??1.2,z,Z:Zm,az:45,el:o.el??30}};
M.camara([[0,C(S[0],0,2.5,{y:1.0,dx:.74,el:34})],
 [T.partido-.3,C(S[0],0,2.9,{y:1.0,dx:.7,el:38}),.8],
 [T.ojo-.2,C(S[0],0,2.6,{y:1.0,dx:.72,el:32}),1.0],
 [__ANCHO__,C(0,0,6.2,{y:3.3,el:30}),1.4],
 [T.segunda-.25,C(S[1],0,2.6,{y:1.1,dx:.72,el:30}),1.1],
 [T.cada-.35,C(0,0,6.2,{y:3.3,el:30}),1.3]]);
return t=>{
  red(t,T.suelta+.1,T.partido,1.0);
  ambulancia(t,T.segunda+.2,T.dejan);
  M.luz(1-.45*(1-k(t,__ANCHO__,1.2)));          // de noche en la red de 1988; se ilumina la sala al abrir
};
""".replace('__T__', json.dumps(T)).replace('__ANCHO__', f'{ANCHO:.2f}')

MODOS = [(S0I, 'PLAY'), (ANCHO - .1, 'FF'), (ANCHO + .8, 'PLAY')]
FECHAS = [(S0I, 'NOV. 02 1988'), (ANCHO + .8, 'ARCHIVO 02')]
KW = dict(cap='intro2', modos=MODOS, fechas=FECHAS)


def punto(i, lx, lz, y):
    """Punto 3D (x, y, z) de la pieza del pedestal i (0–4) en sus coordenadas locales (lx derecha, lz hacia la cámara)."""
    s = [-8.5, -4.25, 0, 4.25, 8.5][i] + lx
    return [round((s + lz) * .70711, 3), round(.82 + y, 3), round((lz - s) * .70711, 3)]


def nodo(n, y=.45, sep=0.0):
    """Punto 3D de la terminal n de la red de 1988 (pedestal 1); sep = cuánto se separó al partirse la red (.32)."""
    lx, lz = [[-1.1, -.75], [0, -1.0], [1.1, -.75], [-1.1, .6], [0, .85], [1.1, .6]][n]
    f = 1 + sep / ((lx * lx + lz * lz) ** .5 or 1)
    return punto(0, lx * f, lz * f, y)


def p1():
    S0, S1 = S0I, P1; A.nueva(S0)
    b = (tt('8:30 PM', 60, 170, 150, T['ocho'], T['estudiante'] - .25, color=ORO, cls='ol')
         + nr('2 DE NOVIEMBRE', 64, 340, 64, T['noviembre'] - .05, T['estudiante'] - .25, cls='ol')
         + tt('1988', 60, 420, 150, T['y1988'] - .05, T['estudiante'] - .25, cls='ol')
         + nr('UN ESTUDIANTE DE POSGRADO…', 64, 180, 58, T['estudiante'] - .1, T['dias'] - .25, color=ORO, cls='ol')
         + pin(T['mit'] - .1, T['partido'] - .1, nodo(3), 'MIT', 'la red', dx=-60, dy=140, ac=CIAN)
         + caja('SUELTA UN PROGRAMA<br>QUE SE COPIA SOLO', 60, 270, T['programa'] - .1, T['dias'] - .25, fx='flip', cls='tt',
                st='font-size:58px;line-height:1.05')
         + nr('EN UNOS DÍAS…', 64, 180, 58, T['dias'] - .1, S1, color=ORO, cls='ol')
         + tt('INTERNET', 60, 250, 130, T['internet'] - .05, S1, cls='ol')
         + caja('PARTIDO EN PEDAZOS', 60, 420, T['partido'] - .05, S1, fx='pop', cls='rojo tt', st='font-size:66px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=[(T['partido'] - .1, .3, .7)], entra=False, **KW)


def p2():
    S0, S1 = P1, S1I; A.nueva(S0)
    b = (nr('Y OJO…', 64, 180, 58, P1, T['cinco'] - .9, color=ORO, cls='ol')
         + caja('NI SIQUIERA ERA<br>ESTUDIANTE DEL MIT', 60, 270, T['siquiera'] - .1, T['cinco'] - .9, fx='flip', cls='tt',
                st='font-size:58px;line-height:1.05')
         + tt('ESTUDIABA EN CORNELL', 60, 470, 84, T['estudiaba'] - .05, T['cinco'] - .9, color=ORO, cls='ol')
         + pin(T['cornell'] - .1, T['cinco'] - .9, nodo(5, sep=.32), 'CORNELL', 'su universidad', dx=150, dy=-170)
         # las cinco historias
         + nr('ESTA ES LA PRIMERA DE…', 64, 180, 58, T['primera'] - .1, T['segunda'] - .25, color=ORO, cls='ol')
         + tt('5 HISTORIAS', 60, 250, 140, T['cinco'] - .05, T['segunda'] - .25, cls='ol')
         + caja('DE HACKEOS QUE<br>CAMBIARON INTERNET', 60, 420, T['hackeos'] - .1, T['segunda'] - .25, fx='flip', cls='rojo tt',
                st='font-size:56px;line-height:1.05')
         # la segunda: la ambulancia
         + nr('EN LA SEGUNDA…', 64, 180, 58, T['segunda'] - .1, T['cada'] - .4, color=ORO, cls='ol')
         + caja('A UNA AMBULANCIA<br>NO LA DEJAN LLEGAR<br>A SU HOSPITAL', 60, 270, T['ambulancia'] - .2, T['cada'] - .4, fx='flip', cls='tt',
                st='font-size:58px;line-height:1.05')
         + pin(T['hospital'] - .1, T['cada'] - .4, punto(1, -.5, -.55, 1.3),
               'HOSPITAL', 'urgencias', dx=170, dy=-160, ac=ROJO)
         # de cada una, una lección
         + leccion(T['cada'] - .05, S1, 'UNA LECCIÓN<br>PARA TU CÓDIGO', etiqueta='DE CADA UNA…', rec=False, w=820))
    return A.pagina(S0, S1, b, MUNDO, glitches=[(ANCHO - .1, .3, .6), (T['segunda'] - .3, .28, .5), (T['cada'] - .45, .28, .5)], **KW)


ESCENAS = [('intro-01', S0I, P1, p1), ('intro-02', P1, S1I, p2)]


def main():
    ids = sys.argv[1:]
    if not ids or any(i.startswith('intro') for i in ids):
        A.escribe('intro', ESCENAS, [i for i in ids if i.startswith('intro')] if ids and ids != ['intro'] else [])
    if not ids or 'sub' in ids:
        G = json.load(open(os.path.join(A.VOZ, 'grupos.json')))
        os.makedirs(A.WORK, exist_ok=True)
        ruta = os.path.join(A.WORK, 'sub.html')
        open(ruta, 'w').write(A.subtitulos(G, A.FIN))
        json.dump([dict(file=f'{A.REL}/{A.PRE}sub.webm', html=f'{A.REL}/_html/sub.html', start=0.0, end=A.FIN, trimIn=0, scale=1, position='center')],
                  open(os.path.join(A.OUT, 'overlays-sub.json'), 'w'), indent=2, ensure_ascii=False)
        json.dump([dict(html=ruta, dur=A.FIN, out=os.path.join(A.OUT, f'{A.PRE}sub.webm'), formato=A.FMT)],
                  open(os.path.join(A.OUT, 'lote-sub.json'), 'w'), indent=2, ensure_ascii=False)
        print('sub.html')


if __name__ == '__main__':
    main()
