"""YouTube · Archivo #02 «5 hackeos que cambiaron internet» · cierre (729.9–765.9 s). Estilo VHS + Maqueta horizontal.
Vuelve a la sala de archivo del intro (maqueta_piezas/intro2.js). La cámara abre a las cinco piezas y cada una recibe su
etiqueta y su anillo rojo cuando la nombra («un estudiante curioso, un dominio…»); luego el detalle chico de cada historia
(el gusano vuelve a correr por la red, la ambulancia se da la vuelta, el corazón late, el servidor se pone lento), ● REC con
«el detalle chico casi nunca es chico» mientras un hilo rojo une las cinco, la pregunta para comentarios y STOP/EJECT con la
pantalla azul; los últimos ~5 s dejan libre la esquina inferior derecha (pantalla final de YouTube).
Uso: python3 cli/animaciones/ejemplos/yt-archivo02-cierre.py [ids…]
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ya2
from ya2 import A
from archivo_largo import el, tt, nr, vt, caja, pin, leccion, W, ROJO, ORO, CIAN

S0C, S1C = ya2.CAPS['cierre']
T = dict(hackeos=W('hackeos', 729), estudiante=W('estudiante', 731), dominio=W('dominio', 732), carta=W('carta', 733),
         amigo=W('amigo', 733), ayudante=W('ayudante', 735), cinco=W('cinco', 737.5), todo=W('todo', 738.5), detalle=W('detalle', 739),
         numero=W('numero', 741.5), parche=W('parche', 743), extension=W('extension', 744), codigo=W('codigo', 746), programa=W('programa', 747.5),
         asi=W('asi', 750), casi=W('casi', 752.5), chico=W('chico', 754), cuentame=W('cuentame', 755), cual=W('cual', 755.5),
         gusto=W('gusto', 758.5), tengo=W('tengo', 759), asi2=W('asi', 761), nos=W('nos', 761.5), commit=W('commit', 763.5))
P1, P2 = 741.65, 755.35
AZUL = W('videos', 759.5, fin=True) + .1        # STOP → pantalla azul; de aquí al final, esquina inferior derecha libre
T.update(AZUL=AZUL)
NOMBRA = ['estudiante', 'dominio', 'carta', 'amigo', 'ayudante']
DETALLE = ['numero', 'parche', 'extension', 'codigo', 'programa']

MUNDO = r"""
const T=__T__;
const Z=SALA2(M);const {S,P,red,ambulancia,anillos,hilo,piezas,rack5,k,eo,eio,brota}=Z;
const C=(s,f,Zm,o={})=>{const [x,,z]=P(s-(o.dx??0)*Zm,f);return {x,y:o.y??1.2,z,Z:Zm,az:45,el:o.el??30}};
M.camara([[0,C(0,0,6.6,{y:3.3,el:30})],
 [T.hackeos,C(0,0,6.2,{y:3.3,el:30}),2.0],
 [T.cinco-.2,C(0,.2,6.0,{y:3.1,el:28}),2.6],
 [T.numero-.4,C(0,0,6.2,{y:3.3,el:30}),1.0],
 [T.asi-.2,C(0,0,6.5,{y:3.0,el:32}),1.6],
 [T.cuentame,C(0,.3,6.0,{y:3.2,el:28}),4.0]]);
const NOM=[T.estudiante,T.dominio,T.carta,T.amigo,T.ayudante],DET=[T.numero,T.parche,T.extension,T.codigo,T.programa];
return t=>{
  red(t,T.numero+.1,1e9,.55);                     // el número en el loop: el gusano vuelve a correr por la red
  ambulancia(t,-100,T.parche+.1);                  // el parche sin instalar: la ambulancia se da la vuelta
  anillos.forEach((r,i)=>{brota(r,t,NOM[i]-.05,.4);const d=t-DET[i];r.material.emissiveIntensity=d>0&&d<.9?1.4+2.4*Math.sin(d/.9*Math.PI):1.4});
  piezas.forEach((p,i)=>{const d=k(t,DET[i]-.05,.6);p.scale.setScalar(1+.14*Math.sin(Math.PI*d))});
  rack5.leds.forEach((l,j)=>{const lento=t>=T.programa;M.led(l,lento?'#ffb02e':'#69d17c',lento?(Math.sin(t*3+j)>0?1.6:.3):.9)});
  if(t>=T.asi)avanza(hilo,eio(k(t,T.asi+.1,2.4)));else hilo.visible=false;
};
""".replace('__T__', json.dumps(T)).replace('avanza(', 'M.avanza(')

MODOS = [(S0C, 'PLAY'), (T['asi'] - .1, 'REC'), (P2, 'PLAY'), (T['asi2'] - .1, 'STOP'), (T['commit'] - .2, 'EJECT')]
FECHAS = [(S0C, 'ARCHIVO 02')]
KW = dict(cap='intro2', modos=MODOS, fechas=FECHAS)
ALTO_PIEZA = [.45, 1.3, 1.3, 1.75, 2.0]


def punto(i, lx, lz, y):
    s = [-8.5, -4.25, 0, 4.25, 8.5][i] + lx
    return [round((s + lz) * .70711, 3), round(.82 + y, 3), round((lz - s) * .70711, 3)]


def etiquetas(claves, textos, o):
    """Una etiqueta por pieza, clavada arriba de ella cuando la nombra; alternan altura para no encimarse."""
    return ''.join(pin(T[c] - .05, o, punto(i, 0, 0, ALTO_PIEZA[i]), txt, sub, dx=-90, dy=-150 if i % 2 else -260,
                       ac=ROJO if i % 2 else ORO)
                   for i, (c, (sub, txt)) in enumerate(zip(claves, textos)))


def p1():
    S0, S1 = S0C, P1; A.nueva(S0)
    b = (tt('5 HACKEOS', 60, 170, 120, T['hackeos'] - .3, T['cinco'] - .25, cls='ol')
         + etiquetas(NOMBRA, [('UN ESTUDIANTE', 'CURIOSO'), ('UN', 'DOMINIO'), ('UNA CARTA', 'DE AMOR'), ('UN AMIGO', 'DE UN MILLÓN'),
                              ('UN AYUDANTE', 'MUY PACIENTE')], T['cinco'] - .25)
         + nr('EN LOS CINCO…', 64, 180, 58, T['cinco'] - .15, S1, color=ORO, cls='ol')
         + caja('TODO DEPENDIÓ DE<br>UN DETALLE CHICO', 60, 270, T['todo'] - .1, S1, fx='flip', cls='rojo tt', st='font-size:60px;line-height:1.05'))
    return A.pagina(S0, S1, b, MUNDO, glitches=[(T['cinco'] - .3, .28, .5)], **KW)


def p2():
    S0, S1 = P1, P2; A.nueva(S0)
    b = (nr('EL DETALLE CHICO DE CADA UNO', 64, 180, 58, P1, T['asi'] - .2, color=ORO, cls='ol')
         + etiquetas(DETALLE, [('UN NÚMERO', 'EN UN LOOP'), ('UN PARCHE', 'SIN INSTALAR'), ('UNA EXTENSIÓN', 'ESCONDIDA'),
                               ('UN CÓDIGO', 'QUE NADIE LIMPIÓ'), ('UN PROGRAMA', 'UN POQUITO LENTO')], T['asi'] - .2)
         + leccion(T['asi'] - .05, S1, 'EL DETALLE CHICO<br>CASI NUNCA ES CHICO', etiqueta='ASÍ QUE SI PROGRAMAS…', w=900))
    return A.pagina(S0, S1, b, MUNDO, glitches=[(T['asi'] - .25, .28, .5)], **KW)


def p3():
    S0, S1 = P2, S1C; A.nueva(S0)
    b = (nr('PERO CUÉNTAME…', 64, 180, 58, T['cuentame'] - .1, T['gusto'] - .25, color=ORO, cls='ol')
         + caja('¿CUÁL DE ESOS DETALLES<br>YA TE TOCÓ VER<br>EN TU TRABAJO?', 60, 270, T['cual'] - .2, T['gusto'] - .25, fx='flip', cls='tt',
                st='font-size:60px;line-height:1.06')
         + nr('SI TE GUSTÓ…', 64, 180, 58, T['gusto'] - .1, AZUL, color=ORO, cls='ol')
         + tt('TENGO OTROS VIDEOS', 60, 260, 100, T['tengo'] - .05, AZUL, cls='ol')
         # pantalla azul final (STOP/EJECT): todo a la izquierda y arriba; esquina inferior derecha libre
         + el('<div class="cap"></div>', 0, 0, AZUL, None, w=A.ANCHO, h=A.ALTO)
         + tt('ARCHIVO', 110, 200, 210, AZUL + .15, None, color=ORO, fx='zoom', d=.3, cls='ol')
         + nr('#02 · 5 HACKEOS QUE CAMBIARON INTERNET', 120, 430, 54, AZUL + .4, None, color='#fff')
         + vt('NOS VEMOS EN UN PRÓXIMO COMMIT', 124, 540, 54, T['nos'] - .1, None, r=30))
    return A.pagina(S0, S1, b, MUNDO, glitches=[(T['gusto'] - .3, .28, .5), (AZUL - .1, .35, .9)], ticker_fin=AZUL, **KW)


PAGINAS = [('ci-01', S0C, P1, p1), ('ci-02', P1, P2, p2), ('ci-03', P2, S1C, p3)]

if __name__ == '__main__':
    A.escribe('cierre', PAGINAS)
