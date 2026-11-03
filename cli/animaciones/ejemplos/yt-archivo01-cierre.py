"""YouTube · Archivo #01 «5 errores de programación» · cierre (726.8–790.66 s). Estilo VHS + Maqueta horizontal.
Vuelve a la sala de archivo del intro (las cinco piezas del caso en sus pedestales): la cámara repasa los cinco errores
chiquitos, en el piso aparece el «proceso alrededor» que faltó (marcos rojos), caen bugs sobre las piezas y, cuando dice
«lo que pusiste alrededor para atraparlos», crecen vitrinas que los atrapan. Despedida con la pregunta para comentarios y
STOP/EJECT con la pantalla azul de la videocasetera; los últimos 10 s dejan libre la esquina inferior derecha (tarjetas de YouTube).
Uso: python3 cli/animaciones/ejemplos/yt-archivo01-cierre.py [ids…]
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import archivo_largo as A
from archivo_largo import el, tt, nr, vt, caja, pin, cintillo, W, ROJO, ORO, CIAN

S0C, S1C = 726.8, A.FIN
T = dict(ahora=W('ahora', 726), prometi=W('prometi', 726), comun=W('comun', 726), desastres=W('desastres', 726), fijate=W('fijate', 726),
         ninguno=W('ninguno', 726), malo=W('malo', 726), dato=W('dato', 734), tabla=W('tabla', 734), numero=W('numero', 734),
         servidor=W('servidor', 734), contador=W('contador', 734), errores=W('errores', 743), chiquitos=W('chiquitos', 743),
         todos=W('todos', 743), convirtio=W('convirtio', 746), codigo=W('codigo', 746), proceso=W('proceso', 750), alrededor=W('alrededor', 750),
         pruebas=W('pruebas', 753), avisos=W('avisos', 753), formulario=W('formulario', 753), respaldos=W('respaldos', 758),
         seguros=W('seguros', 758), software=W('software', 758), codigo2=W('codigo', 765), errores2=W('errores', 766),
         decide=W('decide', 768), anecdota=W('anecdota', 768), desastre=W('desastre', 770), pusiste=W('pusiste', 770),
         atraparlos=W('atraparlos', 770), gustaron=W('gustaron', 776), canal=W('canal', 776), comentarios=W('comentarios', 781),
         caro=W('caro', 781), trabajo=W('trabajo', 781), nos=W('nos', 787), video=W('video', 787))

MUNDO = r"""
const {caja,cil,cono,bola,grupo,letrero,persona,rack,led,cable,avanza,crece,hunde,vive,brota,cae,k,eo,eio,eb,h,mat,brillo,sombra}=M;
const T=__T__;
const add=(...os)=>{for(const o of os)M.scene.add(sombra(o));return os[0]};
const R2=Math.SQRT1_2, P=(s,f,y=0)=>[(s+f)*R2,y,(f-s)*R2];
const en=(o,s,f,y=0)=>{const [x,yy,z]=P(s,f,y);o.position.set(x,yy,z);return o};
// la sala de archivo del intro: cinco pedestales sobre la diagonal horizontal
add(caja(70,.4,70,'#ddd6c8',0,-.4,0));
const S=[-8.5,-4.25,0,4.25,8.5];
S.forEach(s=>{const g=grupo(0,0,0,caja(3,.7,3,'#ece7dd'),caja(3.2,.12,3.2,'#c9c0b0',0,.7,0));en(g,s,0);add(g)});
const nombres=['Nº5\nMARS ORBITER','Nº4\nPENTIUM','Nº3\nARIANE 5','Nº2\nKNIGHT CAPITAL','Nº1\nTHERAC-25'];
nombres.forEach((n,i)=>{const l=letrero(n,{w:2.4,h:.95,bg:'#22252b',fg:'#f6f3ec',grosor:.08});const g=grupo(0,0,0,l);en(g,S[i],2.1);g.rotation.y=Math.PI/4;add(g)});
const piezas=[];
// Nº5 Marte + sonda
const marte=grupo(0,0,0,bola(1.15,'#c8643a',0,1.15,0,2));en(marte,S[0],0,.82);add(marte);piezas.push(marte);
const orb=grupo(0,1.15,0);marte.add(orb);
orb.add(sombra(grupo(2.1,0,0,caja(.35,.35,.35,'#e9e3d6',0,-.17,0),caja(.9,.04,.3,'#3c5a88',-.62,0,0),caja(.9,.04,.3,'#3c5a88',.62,0,0))));
// Nº4 Pentium
const chip=grupo(0,0,0,caja(2,.22,2,'#2b2e35'),caja(1.1,.06,1.1,'#b9bcc2',0,.22,0));
for(let i=0;i<8;i++)for(const sx of [-1,1]){chip.add(caja(.08,.05,.18,'#d9a441',sx*1.05,.02,-.8+i*.23));chip.add(caja(.18,.05,.08,'#d9a441',-.8+i*.23,.02,sx*1.05))}
en(chip,S[1],0,.82);add(chip);piezas.push(chip);
// Nº3 Ariane 5 (entero: aquí es una pieza de museo)
const cohete=grupo(0,0,0,cil(.42,3.2,'#f2efe8',0,0,0,12),cono(.42,.9,'#f2efe8',0,3.2,0,12),cil(.2,2.1,'#e6e1d6',.62,0,0,8),cil(.2,2.1,'#e6e1d6',-.62,0,0,8),
  cono(.2,.4,'#e6e1d6',.62,2.1,0,8),cono(.2,.4,'#e6e1d6',-.62,2.1,0,8),caja(.5,.06,.06,'#d9483b',0,2.4,.42));
en(cohete,S[2],0,.82);add(cohete);piezas.push(cohete);
// Nº2 racks de Knight (el tercero en rojo)
const kg=grupo(0,0,0);const rk=[0,1,2].map(i=>{const r=rack((i-1)*.95,0,2.2,.8);kg.add(r.g);return r});
rk[2].leds.forEach(l=>led(l,'#ff3347',1.4));rk[0].leds.forEach(l=>led(l,'#69d17c',.9));rk[1].leds.forEach(l=>led(l,'#69d17c',.9));
en(kg,S[3],0,.82);kg.rotation.y=Math.PI/4;add(kg);piezas.push(kg);
// Nº1 Therac-25
const th=grupo(0,0,0,caja(.9,2.4,.9,'#e8e4dc',-.9,0,0),caja(1.3,.55,.9,'#d6d1c6',-.5,1.9,0),caja(2.2,.4,.8,'#b9c3cc',.45,.35,0),
  caja(.12,.35,.12,'#8e939b',1.2,0,0),caja(.12,.35,.12,'#8e939b',-.3,0,0));
en(th,S[4],0,.82);th.rotation.y=Math.PI/4;add(th);piezas.push(th);
// «el proceso alrededor»: marcos rojos en el piso (lo que faltó) …
const marcos=S.map(s=>{const g=grupo(0,0,0,caja(3.9,.05,.12,'#d9483b',0,0,1.9),caja(3.9,.05,.12,'#d9483b',0,0,-1.9),caja(.12,.05,3.9,'#d9483b',1.9,0,0),caja(.12,.05,3.9,'#d9483b',-1.9,0,0));
  g.traverse(m=>{if(m.isMesh)m.material=brillo('#d9483b',.5)});en(g,s,0,.02);g.rotation.y=Math.PI/4;g.userData.s=1;add(g);return g});
// … y vitrinas que atrapan los bugs (vidrio + aristas)
const vidrio=new M.THREE.MeshStandardMaterial({color:'#cfe8ff',transparent:true,opacity:.22,roughness:.1,metalness:0,depthWrite:false});
const vitrinas=S.map(s=>{const g=grupo(0,0,0);const v=new M.THREE.Mesh(new M.THREE.BoxGeometry(3.3,3.6,3.3).translate(0,1.8,0),vidrio);g.add(v);
  for(const [x,z] of [[-1.65,-1.65],[1.65,-1.65],[-1.65,1.65],[1.65,1.65]])g.add(caja(.07,3.6,.07,'#9aa7b3',x,0,z));
  g.add(caja(3.4,.08,3.4,'#9aa7b3',0,3.6,0));en(g,s,0,.82);g.rotation.y=Math.PI/4;g.userData.s=1;M.scene.add(g);return g});
// bugs: cubitos rojos que caen (1.ª ola sobre las piezas, 2.ª ola sobre las vitrinas)
const bug=()=>{const b=grupo(0,0,0,caja(.36,.36,.36,'#d9483b'),caja(.42,.06,.08,'#22252b',0,.18,0),caja(.08,.06,.42,'#22252b',0,.18,0));b.userData.s=1;return add(b)};
const ola1=S.map(()=>bug()),ola2=S.map(()=>bug());
const alto=[2.4,1.1,4.1,2.2,2.8];   // altura de cada pieza (base del pedestal en .82)

const C=(s,f,Z,o={})=>{const [x,,z]=P(s-(o.dx??.55)*Z,f);return {x,y:o.y??1.4,z,Z,az:45,el:o.el??30}};
M.camara([[0,C(0,0,6.6,{y:2.2})],
 [T.dato-.3,C(S[0],0,3.4,{y:1.8,dx:.8}),.8],
 [T.tabla-.25,C(S[1],0,3.4,{y:1.6,dx:.8}),.7],
 [T.numero-.3,C(S[2],0,3.6,{y:2.4,dx:.8}),.7],
 [T.servidor-.3,C(S[3],0,3.4,{y:1.8,dx:.8}),.7],
 [T.contador-.3,C(S[4],0,3.4,{y:1.8,dx:.8}),.7],
 [T.errores-.1,C(0,0,7.2,{y:2.0,dx:.42}),1.4],
 [T.proceso-.2,C(0,.5,7.6,{y:1.6,dx:.42,el:36}),1.2],
 [T.codigo2-.4,C(0,0,7.0,{y:2.6,dx:.42}),1.2],
 [T.gustaron-.2,C(0,0,8.2,{y:2.2,dx:.2}),3.0]]);

return t=>{
  orb.rotation.y=t*.6;
  marcos.forEach((m,i)=>{brota(m,t,T.proceso+.1+i*.12);if(t>=T.pusiste)hunde(m,t,T.pusiste)});
  vitrinas.forEach((v,i)=>{v.visible=t>=T.pusiste+i*.1;if(v.visible)crece(v,t,T.pusiste+i*.1,.6)});
  S.forEach((s,i)=>{
    // 1.ª ola: el código siempre va a tener errores → caen sobre las piezas
    const a=ola1[i],t1=T.errores2-.6+i*.15;a.visible=t>=t1&&t<T.pusiste;
    if(a.visible){const [x,,z]=P(s,0);a.position.set(x+.4,0,z+.4);cae(a,t,t1,.82+alto[i],5,.6);a.rotation.y=h(i)*3}
    // 2.ª ola: las vitrinas los atrapan arriba
    const b=ola2[i],t2=T.atraparlos-.7+i*.12;b.visible=t>=t2;
    if(b.visible){const [x,,z]=P(s,0);b.position.set(x,0,z);cae(b,t,t2,.82+3.68,5,.6);b.rotation.y=h(i+7)*3}
  });
  // la pieza golpeada tiembla un instante
  piezas.forEach((p,i)=>{const t1=T.errores2-.6+i*.15+.33;p.rotation.z=t>t1&&t<t1+.4?Math.sin((t-t1)*40)*.04*(1-(t-t1)/.4):0});
};
""".replace('__T__', json.dumps(T))

MODOS = [(S0C, 'PLAY'), (T['pusiste'] - .1, 'REC'), (T['gustaron'] - .2, 'PLAY'), (T['nos'] - .1, 'STOP'), (T['video'] - .3, 'EJECT')]
FECHAS = [(S0C, 'ARCHIVO 01')]
OSC = '--c1:#3a3d48;--c2:#14151b'
LISTA = [('dato', 'UN DATO SIN UNIDAD', 'Nº5'), ('tabla', 'UNA TABLA CON 5 CELDAS VACÍAS', 'Nº4'), ('numero', 'UN NÚMERO QUE NO CABÍA', 'Nº3'),
         ('servidor', 'UN SERVIDOR OLVIDADO', 'Nº2'), ('contador', 'UN CONTADOR QUE SE DESBORDABA', 'Nº1')]
FALLAS = [('pruebas', 'PRUEBAS QUE NO SE HICIERON'), ('avisos', 'AVISOS QUE NADIE LEYÓ (O UN FORMULARIO)'),
          ('respaldos', 'RESPALDOS QUE COPIABAN EL MISMO ERROR'), ('seguros', 'SEGUROS FÍSICOS QUE SE QUITARON')]


def pag(S0, S1, body, glitches=(), **kw):
    A.nueva(S0)
    return A.pagina(S0, S1, body() if callable(body) else body, MUNDO, cap='cierre', glitches=list(glitches),
                    modos=MODOS, fechas=FECHAS, **kw)


def lista(o):
    """Los cinco errores chiquitos, uno por renglón, en una caja de terminal."""
    filas = ''.join(el(f'{n} · {txt}', 0, 54 * j, T[k] - .1, o, 'type', .3, cls='vt',
                       st='position:absolute;font-size:44px;color:#fff;white-space:nowrap', r=46)
                    for j, (k, txt, n) in enumerate(LISTA))
    return el(f'<div style="position:relative;height:{54 * 5}px">{filas}</div>', 60, 400, T['dato'] - .3, o, 'wipe', .3, w=900,
              st='background:rgba(5,10,40,.82);padding:18px 24px')


def p1():
    return pag(S0C, 743.4, lambda: (
        nr('AHORA SÍ, LO QUE TE PROMETÍ…', 64, 180, 56, T['ahora'], T['comun'] - .3, color=ORO, cls='ol')
        + tt('¿QUÉ TIENEN EN COMÚN<br>ESTOS 5 DESASTRES?', 60, 180, 92, T['comun'] - .4, T['ninguno'] - .2, cls='ol', st='line-height:1.02')
        + nr('EN NINGUNO HUBO…', 64, 180, 56, T['ninguno'] - .1, 743.3, color=ORO, cls='ol')
        + caja('…UN PROGRAMADOR MALO ✗', 60, 260, T['malo'] - .5, 743.3, fx='flip', cls='rojo tt', st='font-size:56px')
        + lista(743.3)),
        glitches=[(T['comun'] - .45, .3, .6)], entra=True)


def p2():
    return pag(743.4, 758.6, lambda: (
        tt('ERRORES CHIQUITOS', 60, 180, 104, T['errores'] - .1, T['convirtio'] - .3, cls='ol')
        + nr('DE ESOS QUE TODOS COMETEMOS', 64, 310, 56, T['todos'] - .5, T['convirtio'] - .3, color=ORO, cls='ol')
        + nr('LO QUE LOS CONVIRTIÓ EN UN DESASTRE…', 64, 180, 52, T['convirtio'] - .2, 758.5, color=ORO, cls='ol')
        + tt('NO FUE EL CÓDIGO', 60, 250, 96, T['codigo'] - .4, 758.5, cls='ol')
        + caja('FUE EL PROCESO ALREDEDOR', 64, 380, T['proceso'] - .2, 758.5, fx='pop', cls='rojo tt', st='font-size:58px')
        + fallas(758.5, desde=0)),
        glitches=[(T['convirtio'] - .35, .28, .5)])


def fallas(o, desde=0):
    filas = ''.join(el(f'✗ {txt}', 0, 54 * j, T[k] - .15, o, 'type', .3, cls='vt',
                       st='position:absolute;font-size:44px;color:#fff;white-space:nowrap', r=48)
                    for j, (k, txt) in enumerate(FALLAS))
    return el(f'<div class="vt" style="font-size:30px;color:#ffcf3a;margin-bottom:10px">FALLAS DEL PROCESO</div>'
              f'<div style="position:relative;height:{54 * 4}px">{filas}</div>', 60, 520, T['pruebas'] - .3, o, 'wipe', .3, w=1000,
              st='background:rgba(5,10,40,.82);padding:16px 24px')


def p3():
    return pag(758.6, 776.3, lambda: (
        nr('FUE EL PROCESO ALREDEDOR', 64, 180, 56, 758.6, T['codigo2'] - .3, color=ORO, cls='ol')
        + fallas(T['codigo2'] - .3)
        + tt('EL CÓDIGO SIEMPRE VA<br>A TENER ERRORES', 60, 180, 92, T['codigo2'] - .2, T['decide'] - .3, cls='ol', st='line-height:1.02')
        + nr('LO QUE DECIDE SI ES…', 64, 180, 56, T['decide'] - .2, 776.2, color=ORO, cls='ol')
        + caja('UNA ANÉCDOTA', 64, 260, T['anecdota'] - .1, 776.2, fx='flip', cls='oro tt', st='font-size:56px')
        + nr('O', 660, 268, 64, T['desastre'] - .4, 776.2, color='#fff', cls='ol')
        + caja('UN DESASTRE', 730, 260, T['desastre'] - .1, 776.2, fx='flip', cls='rojo tt', st='font-size:56px')
        + caja('…ES LO QUE PUSISTE ALREDEDOR<br>PARA ATRAPARLOS', 60, 400, T['pusiste'] - .3, 776.2, fx='wipe', cls='tt', st='font-size:54px;line-height:1.05')),
        glitches=[(T['codigo2'] - .35, .3, .6)])


def p4():
    fin = A.FIN
    azul = T['video'] - .2   # EJECT → pantalla azul de la videocasetera
    return pag(776.3, fin, lambda: (
        nr('SI TE GUSTARON ESTAS HISTORIAS…', 64, 180, 56, T['gustaron'] - .1, T['comentarios'] - .5, color=ORO, cls='ol')
        + tt('SE VIENEN MÁS<br>EN ESTE CANAL', 60, 260, 100, T['canal'] - .8, T['comentarios'] - .5, cls='ol', st='line-height:1.02')
        + nr('CUÉNTAME EN LOS COMENTARIOS', 64, 180, 56, T['comentarios'] - .2, azul, color=ORO, cls='ol')
        + caja('¿CUÁL FUE EL ERROR MÁS CARO<br>QUE TE HA TOCADO VER<br>EN TU TRABAJO?', 60, 260, T['caro'] - .9, azul, fx='flip', cls='tt',
               st='font-size:60px;line-height:1.06')
        # pantalla azul final (STOP/EJECT): todo a la izquierda y arriba; esquina inferior derecha libre
        + el('<div class="cap"></div>', 0, 0, azul, None, w=A.ANCHO, h=A.ALTO)
        + tt('ARCHIVO', 110, 220, 210, azul + .15, None, color=ORO, fx='zoom', d=.3, cls='ol')
        + nr('#01 · 5 ERRORES DE PROGRAMACIÓN', 120, 450, 54, azul + .4, None, color='#fff')
        + caja('SUSCRÍBETE', 120, 560, azul + .7, None, fx='pop', cls='rojo tt', st='font-size:64px')
        + vt('NOS VEMOS EN LA PRÓXIMA CINTA', 124, 720, 50, azul + 1.0, None, r=30)),
        glitches=[(T['comentarios'] - .55, .28, .5), (azul - .1, .35, .9)], ticker_fin=780.3)


PAGINAS = [('ci-01', S0C, 743.4, p1), ('ci-02', 743.4, 758.6, p2), ('ci-03', 758.6, 776.3, p3), ('ci-04', 776.3, S1C, p4)]

if __name__ == '__main__':
    A.escribe('cierre', PAGINAS)
