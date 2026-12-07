"""Archivo #06 · Dieselgate: el auto que sabía que lo estaban examinando (2015) · edición «VHS + Maqueta» vertical (archivo_corto.py).
Diorama: el laboratorio con el auto sobre los rodillos y la pantalla «OK»; la calle con el mismo auto echando humo (40×); la computadora
del motor con su «if (examen)»; el salón con el alumno y el maestro; la carretera con la camioneta de la universidad que mide; la planta
de Volkswagen con filas de autos (11 millones); la pila de billetes; la celda del ingeniero; la hoja de código con tu nombre.
La cinta: ❚❚ PAUSE en «Pues no», ▶▶ FF cuando sacan el auto a la carretera, ● REC en la lección. Cifras = lo que dice el audio
(el costo de 33,300 millones es la cifra de la voz; Reuters da 31,300 millones de euros, ~34,700 millones de dólares).
Uso: python3 cli/animaciones/ejemplos/archivo06-dieselgate.py [ids…]   (SOLO_HTML=1 solo escribe los HTML)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import archivo_corto as A
A.configura(6)
from archivo_corto import el, tt, nr, vt, num, caja, pin, leccion, W, ROJO, ORO, CIAN, AMBAR

VOZ = json.load(open(os.path.join(A.C['VOZ'], 'palabras.json')))['words'][-1]['end']
FIN = round(VOZ + 2.6, 2)
T = dict(examen=W('examen'), laboratorio=W('laboratorio'), perfecto=W('perfecto'), cual=W('cual'), sabe=W('sabe'), examinando=W('examinando'),
         porque=W('porque'), calle=W('calle'), m40=W('40'), permitido=W('permitido'), no=W('no', 15), programa=W('programa'), prende=W('prende'),
         solamente=W('solamente'), es=W('es', 23), alumno=W('alumno'), maestro=W('maestro'), facil=W('facil'), mientras=W('mientras', 28.5),
         nadie=W('nadie'), pues=W('pues'), una=W('una', 33), universidad=W('universidad'), carretera=W('carretera'), mide=W('mide'),
         trampa=W('trampa'), ese=W('ese', 39), volkswagen=W('volkswagen'), y2015=W('2015'), estalla=W('estalla'), porque2=W('porque', 44),
         m11=W('11'), renuncia=W('renuncia'), y2020=W('2020'), costo=W('costo'), m33=W('$33,300'), y3=W('y', 57.5), ingeniero=W('ingeniero'),
         seguir=W('seguir'), prision=W('prision'), asi=W('asi', 62), nombre=W('nombre'), el=W('el', 67), tu=W('tu', 69.5), FIN=FIN)
PAU0, PAU1 = T['pues'] - .05, T['una'] - .1
FF0, FF1 = T['universidad'] + .4, T['carretera'] + .2
CARD = W('si', 70, fin=True) + .35
T.update(PAU0=PAU0, PAU1=PAU1, FF0=FF0, FF1=FF1, CARD=CARD)
MODOS = [(0, 'PLAY'), (PAU0, 'PAUSE'), (PAU1, 'PLAY'), (FF0, 'FF'), (FF1, 'PLAY'), (T['asi'] - .1, 'REC'), (T['asi'] + .9, 'PLAY'), (CARD - .05, 'STOP'), (CARD + .4, 'EJECT')]
FECHAS = [(0, '2014'), (T['y2015'] - .2, '2015'), (T['y2020'] - .2, '2020')]
RELOJ = [(0, PAU0, 10 * 3600, 10 * 3600 + 20 * 60), (PAU1, T['y2015'], 16 * 3600, 16 * 3600 + 8 * 60)]
WARPS = [(PAU0, PAU1, 'pausa')]
TICKER = 'DIESELGATE  ·  HASTA 40 VECES LO PERMITIDO  ·  11 MILLONES DE AUTOS  ·  2015  ·  RENUNCIA EL DIRECTOR  ·  ARCHIVO 06  ·  '
KW = dict(ticker_txt=TICKER, modos=MODOS, fechas=FECHAS, reloj=RELOJ, warps=WARPS, ticker_fin=CARD)
GL = lambda *ts: [(t, .28, .6) for t in ts]
SFX = []


def S(t, tipo, dur=None, g=1, f=None):
    SFX.append({'t': round(t, 3), 'tipo': tipo, 'g': g, **({'dur': round(dur, 3)} if dur else {}), **({'f': f} if f else {})})


def P(s, f, y=0.0):
    r = .70710678
    return [round((s + f) * r, 3), y, round((f - s) * r, 3)]


MUNDO = r"""
const {caja,cil,bola,grupo,letrero,persona,cable,vive,brota,k,eo,eio,eb,h,mat,brillo,sombra}=M;
const T=__T__;
const R2=Math.SQRT1_2,P5=(s,f,y=0)=>[(s+f)*R2,y,(f-s)*R2];
const en5=(o,s,f,y=0)=>{const [x,yy,z]=P5(s,f,y);o.position.set(x,yy,z);return o};
const add5=(...os)=>{for(const o of os)M.scene.add(sombra(o));return os[0]};
const de=o=>{o.rotation.y=Math.PI/4;return o};
const AUTO=(c='#e8e4da')=>{const g=grupo(0,0,0,caja(2.4,.55,1.1,c,0,.28,0),caja(1.3,.45,1,c,-.15,.83,0),caja(1.2,.36,1.02,'#2c3a4a',-.15,.87,0));
 for(const [x,z] of [[-.78,.56],[.78,.56],[-.78,-.56],[.78,-.56]]){const r=cil(.26,.16,'#22252b',x,.26,z,14);r.rotation.x=Math.PI/2;r.position.y=.26;g.add(r)}
 g.add(caja(.2,.12,.1,'#ffdf7c',1.2,.45,.35),caja(.2,.12,.1,'#ffdf7c',1.2,.45,-.35));const esc=cil(.06,.3,'#5b5e64',-1.25,.18,-.35,8);esc.rotation.z=Math.PI/2;g.add(esc);return g};
add5(caja(240,.4,240,'#ddd6c8',0,-.4,0));
// ---------------- laboratorio: rodillos, auto examinado, pantalla OK e inspector
const lab=de(en5(grupo(0,0,0,caja(8,.3,5.4,'#c9bfae'),caja(7.6,2.9,.3,'#efe9dc',0,.3,-2.4)),0,0));add5(lab);
const lLab=letrero('LABORATORIO DE EMISIONES',{w:4.6,h:.45,bg:'#22252b',fg:'#f6f3ec',grosor:.06});lLab.position.set(0,2.55,-2.2);lab.add(lLab);
for(const x of [-.78,.78]){const r=cil(.22,1.6,'#6a6e76',x,.3,0,14);r.rotation.x=Math.PI/2;r.position.set(x,.32,.8);lab.add(r)}
const auto1=AUTO('#e8e4da');auto1.position.set(0,.36,0);lab.add(auto1);
const pan=grupo(-2.6,.3,-1.6,caja(.12,1.6,.12,'#3a3d44'),letrero('NOx  OK ✓',{w:1.7,h:.8,bg:'#173d22',fg:'#7fe0a0',grosor:.08}));pan.children[1].position.y=1.9;lab.add(pan);
const insp=persona('#7a93ad');insp.position.set(2.4,.3,1.3);lab.add(insp);
const ojo=grupo(0,1.7,0,letrero('👁 ¿EXAMEN?',{w:1.9,h:.5,bg:'#ffcf3a',fg:'#2a1600',grosor:.06}));ojo.userData.s=1;lab.add(ojo);ojo.visible=false;
// ---------------- la calle: el mismo auto echando humo (40×)
const calle=de(en5(grupo(0,0,0,caja(16,.12,3.2,'#4a4d54'),caja(16,.14,.16,'#f6f3ec',0,0,0)),12,0));add5(calle);
const auto2=AUTO('#e8e4da');calle.add(auto2);auto2.position.set(-5,.12,.7);
const HUMO=[];for(let i=0;i<9;i++){const b=bola(.32,'#5a5c60',0,0,0,1);M.scene.add(b);b.visible=false;HUMO.push(b)}
const l40=grupo(0,0,0,letrero('40×',{w:2.2,h:1.1,bg:'#d9483b',fg:'#f6f3ec',grosor:.14}));en5(l40,13,-3.2,2.4);l40.rotation.y=Math.PI/4;l40.userData.s=1;add5(l40);l40.visible=false;
// ---------------- la computadora del motor: if (examen)
const ecu=de(en5(grupo(0,0,0,caja(4.4,.5,3,'#3a3d44'),letrero('if (examen) {\n  limpio()\n} else {\n  contamina()\n}',{w:4,h:2.6,bg:'#0d1a12',fg:'#7fe0a0',grosor:.2,fam:'"VT323"',align:'left'})),0,-11));
ecu.children[1].position.set(0,1.8,-.6);add5(ecu);
const chip=grupo(0,0,0,caja(1.4,.3,1.4,'#22252b'),caja(.9,.32,.9,'#c9a227'));en5(chip,1.6,-9.4,.3);chip.userData.s=1;add5(chip);chip.visible=false;
// ---------------- el salón: alumno se porta bien mientras el maestro mira
const aula=de(en5(grupo(0,0,0,caja(7,.3,5,'#d3cbbb'),caja(6.6,2.6,.25,'#3b5b46',0,.3,-2.2)),-12,6));add5(aula);
const banca=caja(1.4,.6,.8,'#a8865f',.6,.3,.4);aula.add(banca);const alumno=persona('#e1a8b8');alumno.position.set(.6,.3,1.1);aula.add(alumno);
const maestro=persona('#6b5e8f');maestro.position.set(-2,.3,-1);aula.add(maestro);
const lOk=letrero('10 ✓',{w:1,h:.5,bg:'#fbf8f1',fg:'#14a046',grosor:.04});lOk.position.set(.6,1.6,1.1);lOk.userData.s=1;aula.add(lOk);lOk.visible=false;
// ---------------- la carretera: la universidad mide
const ruta=de(en5(grupo(0,0,0,caja(20,.12,3.2,'#4a4d54'),caja(20,.14,.16,'#ffcf3a',0,0,0)),12,10));add5(ruta);
const auto3=AUTO('#e8e4da');ruta.add(auto3);auto3.position.set(-4,.12,.7);
const tubo=caja(.9,.5,.6,'#d9483b',-1.7,.62,.0);auto3.add(tubo);tubo.userData.s=1;tubo.visible=false;
const lUni=grupo(0,0,0,letrero('UNIVERSIDAD',{w:2.6,h:.5,bg:'#0a1f8f',fg:'#f6f3ec',grosor:.06}));en5(lUni,12,7.8,2.2);lUni.rotation.y=Math.PI/4;lUni.userData.s=1;add5(lUni);lUni.visible=false;
const lTr=grupo(0,0,0,letrero('TRAMPA',{w:2.4,h:.8,bg:'#d9483b',fg:'#f6f3ec',grosor:.12}));en5(lTr,13,10,3);lTr.rotation.y=Math.PI/4;lTr.userData.s=1;add5(lTr);lTr.visible=false;
// ---------------- la planta de Volkswagen y los 11 millones
const vw=de(en5(grupo(0,0,0,caja(6,3.4,3,'#a8b4c4')),26,4));add5(vw);
const lVw=letrero('VOLKSWAGEN',{w:4.4,h:.7,bg:'#0a1f8f',fg:'#f6f3ec',grosor:.1});lVw.position.set(0,2.7,1.52);vw.add(lVw);
const FILA=[];for(let i=0;i<24;i++){const a=AUTO(['#e8e4da','#c9ced6','#9fb2c8','#d9483b'][i%4]);a.scale.setScalar(.55);en5(a,22+(i%6)*1.6,-.5-Math.floor(i/6)*1.1);a.rotation.y=Math.PI/4;add5(a);a.userData.s=.55;a.visible=false;FILA.push(a)}
const bum=bola(1.6,'#ff8a3c',0,0,0,1);en5(bum,26,4,2.5);bum.material=brillo('#ff8a3c',1.4);M.scene.add(bum);bum.visible=false;
// ---------------- renuncia + dinero
const silla=grupo(0,0,0,caja(1,.5,1,'#22252b'),caja(1,1.2,.15,'#22252b',0,.5,-.45));en5(silla,30,-6);silla.rotation.y=Math.PI/4;add5(silla);
const dir=persona('#3a4a3f');en5(dir,30,-6,.5);add5(dir);
const BILL=[];for(let i=0;i<14;i++){const b=caja(1.1,.22,.55,'#6fae6a');en5(b,33+(i%3)*.4,-8.5+(i%2)*.3,0);b.position.y=Math.floor(i/3)*.24;b.rotation.y=Math.PI/4+(h(i)-.5)*.3;add5(b);b.userData.s=1;b.visible=false;BILL.push(b)}
// ---------------- la celda del ingeniero
const celda=de(en5(grupo(0,0,0,caja(4,.3,4,'#8e9197')),14,-15));add5(celda);
const ing=persona('#c9a26b');ing.position.set(0,.3,0);celda.add(ing);
const REJ=[];for(let i=0;i<7;i++){const r=cil(.06,2.6,'#22252b',-1.5+i*.5,.3,1.8,8);r.userData.s=1;r.visible=false;celda.add(r);REJ.push(r)}
const lOrd=letrero('SEGUÍA ÓRDENES',{w:2.6,h:.5,bg:'#fbf8f1',fg:'#22252b',grosor:.05});lOrd.position.set(0,2.2,0);lOrd.userData.s=1;celda.add(lOrd);lOrd.visible=false;
// ---------------- lección: tu nombre en el código
const lg=de(en5(grupo(0,0,0,caja(6,.2,6,'#3a3d44')),25,-22));add5(lg);
const lt=letrero('// autor: TÚ\nif (examen) {\n  limpio()\n}',{w:4.4,h:3.4,bg:'#fbf8f1',fg:'#22252b',grosor:.1,fam:'"VT323"',align:'left'});lt.position.set(0,2.1,-1.2);lt.rotation.x=-.18;lg.add(lt);
const marca=new THREE.Mesh(new THREE.TorusGeometry(.9,.07,8,28),mat('#d9483b'));marca.position.set(-.9,3.4,-1.1);marca.scale.set(1.5,.5,1);marca.userData.s=1;lg.add(marca);marca.visible=false;

const C=(s,f,Z,o={})=>{const [x,,z]=P5(s,f);return {x,y:o.y??1.4,z,Z,az:o.az??45,el:o.el??32,oy:o.oy??-.1}};
M.camara([[0,C(0,0,6,{y:1.1,el:30})],
 [T.cual-.2,C(0,0,4.2,{y:1.2,el:24})],
 [T.porque-.25,C(12,0,8,{y:.8,el:30}),1.1],
 [T.no-.25,C(0,-11,6.5,{y:1.6,el:28}),1.1],
 [T.es-.25,C(-12,6,7,{y:1,el:32}),1.1],
 [T.mientras-.2,C(0,0,7,{y:1,el:34}),1.1],
 [T.FF0,C(12,10,9,{y:.8,el:30}),1.0],
 [T.ese-.25,C(25,2.5,11,{y:1.4,el:30}),1.1],
 [T.renuncia-.25,C(31.5,-7.2,7.5,{y:1,el:30}),1.1],
 [T.y3-.25,C(14,-15,6,{y:1.2,el:26}),1.1],
 [T.asi-.3,C(25,-22,8.5,{y:1.8,el:26}),1.1]]);

return t=>{
  // laboratorio
  ojo.visible=t>=T.sabe&&t<T.porque;if(ojo.visible){brota(ojo,t,T.sabe,.3);ojo.position.y=1.7+.06*Math.sin(t*4)}
  for(const r of auto1.children)if(r.geometry&&r.geometry.type==='CylinderGeometry'&&r.position.y<.3)r.rotation.y=t*8;
  // calle: avanza y echa humo
  {const u=k(t,T.porque,6);auto2.position.x=-5+9*u;const src=auto2.getWorldPosition(new THREE.Vector3());
   HUMO.forEach((b,i)=>{const v=((t-T.calle)*.8+i/9)%1;b.visible=t>=T.calle&&t<T.no+.4;if(b.visible){b.position.set(src.x-.9-1.6*v,src.y+.3+1.2*v,src.z+.9*v);b.scale.setScalar(.5+v*(t>=T.m40?2.2:.9))}})}
  l40.visible=t>=T.m40&&t<T.no+.4;if(l40.visible)brota(l40,t,T.m40,.3);
  chip.visible=t>=T.programa;if(chip.visible)brota(chip,t,T.programa,.3);
  // salón
  maestro.rotation.y=t>=T.maestro?0:Math.PI;lOk.visible=t>=T.maestro+.4;if(lOk.visible)brota(lOk,t,T.maestro+.4,.3);
  // carretera
  {const u=eio(k(t,T.FF0,4.2));auto3.position.x=-4+7*u}
  tubo.visible=t>=T.FF1-.2;if(tubo.visible)brota(tubo,t,T.FF1-.2,.3);
  lUni.visible=t>=T.universidad&&t<T.ese;if(lUni.visible)brota(lUni,t,T.universidad,.3);
  lTr.visible=t>=T.trampa&&t<T.ese;if(lTr.visible)brota(lTr,t,T.trampa,.3);
  // Volkswagen: estalla y aparecen los 11 millones
  bum.visible=t>=T.estalla&&t<T.estalla+.7;if(bum.visible){const q=k(t,T.estalla,.7);bum.scale.setScalar(.2+2*q)}
  FILA.forEach((a,i)=>{const a0=T.m11-.2+i*.05;a.visible=t>=a0;if(a.visible)brota(a,t,a0,.25)});
  // renuncia: la silla queda vacía; billetes
  dir.visible=t<T.renuncia+.6;if(t>=T.renuncia){const q=k(t,T.renuncia,.6);dir.position.y=.5+q*3}
  BILL.forEach((b,i)=>{const a0=T.m33+i*.09;b.visible=t>=a0;if(b.visible)brota(b,t,a0,.2)});
  // celda
  REJ.forEach((r,i)=>{const a0=T.prision-.2+i*.05;r.visible=t>=a0;if(r.visible)brota(r,t,a0,.2)});
  lOrd.visible=t>=T.seguir;if(lOrd.visible)brota(lOrd,t,T.seguir,.3);
  // lección
  marca.visible=t>=T.nombre;if(marca.visible)brota(marca,t,T.nombre,.3);
};
""".replace('__T__', json.dumps(T))


def p1():
    S0, S1 = 0.0, T['cual'] - .3; A.nueva(S0)
    b = (nr('UN AUTO EN PLENO', 70, 320, 58, 0.1, S1, cls='ol')
         + tt('EXAMEN', 70, 400, 190, T['examen'], S1, color=ORO, cls='ol')
         + caja('EN UN LABORATORIO', 70, 610, T['laboratorio'], S1, fx='flip', cls='tt', st='font-size:58px')
         + tt('PERFECTO ✓', 70, 1040, 120, T['perfecto'], S1, color='#7fe0a0', cls='ol'))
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
         + num([[0, 1], [T['m40'], 40, .7]], 70, 470, 260, T['m40'], S1, f='', suf='×', color=ROJO)
         + caja('MÁS DE LO PERMITIDO', 70, 760, T['permitido'] - .6, S1, fx='flip', cls='rojo tt', st='font-size:58px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['m40'] - .1), **KW)


def p4():
    S0, S1 = T['no'] - .3, T['es'] - .3; A.nueva(S0)
    b = (tt('NO ES UNA FALLA', 70, 320, 104, T['no'], T['programa'] - .1, color='#fff', cls='ol')
         + nr('ES UN', 70, 320, 66, T['programa'] - .3, S1, cls='ol')
         + tt('PROGRAMA', 70, 400, 170, T['programa'], S1, color=ORO, cls='ol')
         + caja('PRENDE LOS CONTROLES<br>DE CONTAMINACIÓN', 70, 610, T['prende'], S1, fx='flip', cls='tt', st='font-size:46px')
         + tt('SOLO EN<br>EL EXAMEN', 70, 1000, 120, T['solamente'], S1, color=ROJO, cls='ol', st='line-height:1'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['programa'] - .1), **KW)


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
         + el('❚❚ PUES NO', 70, 1010, PAU0 + .05, PAU1, 'blink', cls='vt amb', st='font-size:84px;background:#000;padding:0 18px')
         + nr('UNA UNIVERSIDAD SACA EL AUTO', 70, 560, 50, T['una'], S1, cls='ol', w=940))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(PAU1 - .05), **KW)


def p7():
    S0, S1 = FF0 - .1, T['ese'] - .3; A.nueva(S0)
    b = (nr('A LA CARRETERA', 70, 320, 66, FF0, S1, cls='ol')
         + caja('WEST VIRGINIA UNIVERSITY', 70, 420, FF1, S1, fx='flip', cls='tt', st='font-size:46px')
         + nr('LO MIDE Y DESCUBRE', 70, 540, 56, T['mide'], S1, color=ORO, cls='ol')
         + tt('LA TRAMPA', 70, 620, 170, T['trampa'], S1, color=ROJO, cls='ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(FF1 - .05), **KW)


def p8():
    S0, S1 = T['ese'] - .3, T['renuncia'] - .3; A.nueva(S0)
    b = (nr('ESE AUTO ES UN', 70, 320, 58, T['ese'], T['porque2'] - .1, cls='ol')
         + tt('VOLKSWAGEN', 70, 400, 140, T['volkswagen'], T['porque2'] - .1, color=CIAN, cls='ol')
         + caja('2015: LE ESTALLA TODO', 70, 590, T['y2015'], T['porque2'] - .1, fx='flip', cls='rojo tt', st='font-size:58px')
         + nr('EL PROGRAMA ESTÁ EN UNOS', 70, 320, 52, T['porque2'], S1, cls='ol')
         + num([[0, 0], [T['m11'], 11, .8]], 70, 400, 260, T['m11'], S1, f='', color=ORO)
         + caja('MILLONES DE AUTOS', 70, 680, T['m11'] + .5, S1, fx='flip', cls='tt', st='font-size:62px'))
    S(T['estalla'], 'sub', g=.9)
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['estalla'] - .05, T['porque2'] - .1), **KW)


def p9():
    S0, S1 = T['renuncia'] - .3, T['y3'] - .3; A.nueva(S0)
    b = (tt('RENUNCIA<br>EL DIRECTOR', 70, 320, 112, T['renuncia'], T['y2020'] - .2, color='#fff', cls='ol', st='line-height:1')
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
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['el'] - .1, CARD - .05), sale=False, **KW)


PAGINAS = [('p1-gancho', 0.0, T['cual'] - .3, p1), ('p2-sabe', T['cual'] - .3, T['porque'] - .3, p2), ('p3-calle', T['porque'] - .3, T['no'] - .3, p3),
           ('p4-programa', T['no'] - .3, T['es'] - .3, p4), ('p5-alumno', T['es'] - .3, T['mientras'] - .3, p5), ('p6-pues-no', T['mientras'] - .3, FF0 - .1, p6),
           ('p7-carretera', FF0 - .1, T['ese'] - .3, p7), ('p8-volkswagen', T['ese'] - .3, T['renuncia'] - .3, p8), ('p9-costo', T['renuncia'] - .3, T['y3'] - .3, p9),
           ('p10-ingeniero', T['y3'] - .3, T['asi'] - .3, p10), ('p11-leccion', T['asi'] - .3, FIN, p11)]

# ───────── efectos solo para las animaciones: nada de sonidos de fondo continuos (Armando, 2 nov 2026)
S(.05, 'clunk', g=.5); S(T['examen'], 'sub', g=.6); S(T['perfecto'], 'palomita', g=.5)
S(T['sabe'], 'sub', g=.8)
S(T['porque'], 'motor', 2.5, g=.45); S(T['m40'], 'sello', g=.6)
S(T['programa'], 'teletipo', 1.2, g=.45); S(T['solamente'], 'clic', g=.5)
S(T['maestro'] + .4, 'lapiz', .4, g=.5)
S(PAU0, 'clunk', g=.6); S(PAU0 + .02, 'sub', g=.7); S(PAU1, 'clunk', g=.6)
S(FF0, 'clunk', g=.6); S(FF0 + .03, 'rew', FF1 - FF0, g=.5); S(FF1, 'clunk', g=.6); S(T['mide'], 'modem', g=.3); S(T['trampa'], 'sello', g=.7)
for i in range(0, 24, 4):
    S(T['m11'] - .2 + i * .05, 'clic', g=.35)
S(T['renuncia'], 'papel', g=.5)
for i in range(0, 14, 3):
    S(T['m33'] + i * .09, 'papel', g=.35)
for i in range(0, 7, 2):
    S(T['prision'] - .2 + i * .05, 'clunk', g=.4)
S(T['asi'] - .1, 'clunk', g=.6); S(T['nombre'], 'marca', g=.4); S(T['el'], 'sub', g=.5)
S(CARD - .05, 'clunk', g=.6); S(CARD + .4, 'clunk', g=.5)

if __name__ == '__main__':
    os.makedirs(A.C['OUT'], exist_ok=True)
    A.escribe(PAGINAS, FIN, ocultar=[(CARD, FIN + 1)])
    json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(A.C['OUT'], 'efectos.json'), 'w'), indent=0)
    print(f'FIN {FIN} · {len(SFX)} efectos')
