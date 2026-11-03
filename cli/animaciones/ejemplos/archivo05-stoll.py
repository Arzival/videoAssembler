"""Archivo #05 · Clifford Stoll y los 75 centavos (1986) · edición «VHS + Maqueta» vertical (archivo_corto.py). Tema de espías: cinta de los 80.
Diorama: el laboratorio de Berkeley con su domo y la libreta de cuentas; el edificio con las llaves del súper usuario; el mapa con la línea
hasta Alemania Occidental; el departamento falso con su secretaria; la casa de Hess y la camioneta del correo; la KGB y la carta del agente.
La cinta: abre en 1987, ◀◀ REW a 1986 en «Esto fue», ❚❚ PAUSE en «Pues no», ▶▶ FF en «rastrea», ● REC en la lección.
Efectos en `SFX`, solo para lo que pasa en las animaciones → animaciones/efectos.json.
Uso: python3 cli/animaciones/ejemplos/archivo05-stoll.py [ids…]   (SOLO_HTML=1 solo escribe los HTML)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import archivo_corto as A
A.configura(5)
from archivo_corto import el, tt, nr, vt, num, caja, pin, cintillo, leccion, urgente, W, ROJO, ORO, CIAN, AMBAR

VOZ = json.load(open(os.path.join(A.C['VOZ'], 'palabras.json')))['words'][-1]['end']
FIN = round(VOZ + 2.6, 2)
T = dict(centavos=W('centavos'), parece=W('parece'), kgb=W('kgb'), error=W('error'), m75=W('75'), viene=W('viene'), alguien=W('alguien'), m9=W('9'), pago=W('pago'),
         esto=W('esto', 20), y1986=W('1986'), clifford=W('clifford'), administraba=W('administraba'), berkeley=W('berkeley'), facil=W('facil'), cierras=W('cierras'), ya=W('ya', 32),
         pues=W('pues'), porque=W('porque'), hueco=W('hueco'), emacs=W('emacs'), con=W('con', 38), super=W('super'), es=W('es', 41), llaves=W('llaves'), edificio=W('edificio'),
         rastrea=W('rastrea'), m10=W('10', 47), alemania=W('alemania'), para=W('para', 51), inventa=W('inventa'), departamento=W('departamento'), secretaria=W('secretaria'),
         servicio=W('servicio'), encuentra=W('encuentra'), casa=W('casa'), markus=W('markus'), llevaba=W('llevaba'), vendiendole=W('vendiendole'), kgb2=W('kgb', 62),
         entonces=W('entonces'), agente=W('agente'), escribe=W('escribe'), informacion=W('informacion'), hess2=W('hess', 74),
         asi=W('asi', 75), log=W('log'), dejes=W('dejes'), porque2=W('porque', 79), casi2=W('casi', 80), no2=W('no', 81), FIN=FIN)
REW0, REW1 = T['esto'] - .05, T['y1986'] + .35
PAU0, PAU1 = T['pues'] - .05, T['porque'] - .1
FF0, FF1 = T['rastrea'] - .1, T['m10'] + .5
CARD = W('cuadra', 81, fin=True) + .3
T.update(REW0=REW0, REW1=REW1, PAU0=PAU0, PAU1=PAU1, FF0=FF0, FF1=FF1, CARD=CARD)
MODOS = [(0, 'PLAY'), (REW0, 'REW'), (REW1, 'PLAY'), (PAU0, 'PAUSE'), (PAU1, 'PLAY'), (FF0, 'FF'), (FF1, 'PLAY'),
         (T['asi'] - .1, 'REC'), (T['asi'] + .9, 'PLAY'), (CARD - .05, 'STOP'), (CARD + .4, 'EJECT')]
FECHAS = [(0, '1987'), (REW0, '1986'), (FF1, '1987'), (T['entonces'] - .2, '1988')]
RELOJ = [(0, REW0, 22 * 3600, 22 * 3600 + 15 * 60), (REW1, FF0, 23 * 3600, 23 * 3600 + 40 * 60)]
WARPS = [(REW0, REW1, 'rew', 4), (PAU0, PAU1, 'pausa')]
TICKER = 'LAWRENCE BERKELEY  ·  $0.75 SIN COBRAR  ·  9 SEGUNDOS DE CÓMPUTO  ·  ALEMANIA OCCIDENTAL  ·  MARKUS HESS  ·  KGB  ·  ARCHIVO 05  ·  '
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
const pT=(s,f,y)=>{const p=P5(s,f);return [p[0],y,p[2]]};
add5(caja(240,.4,240,'#ddd6c8',0,-.4,0));
// ---------------- laboratorio: domo, escritorio, libreta de cuentas y terminal
const lab=de(en5(grupo(0,0,0,caja(8,.3,5.4,'#c9bfae'),caja(7.6,2.9,.3,'#efe9dc',0,.3,-2.4)),0,0));add5(lab);
const domo=new THREE.Mesh(new THREE.SphereGeometry(1.5,24,14,0,Math.PI*2,0,Math.PI/2),mat('#e6e2d8'));domo.position.set(-2,3.2,-2.2);lab.add(domo);
const tel=cil(.12,1.7,'#3a3d44',-2,3.6,-1.5,12);tel.rotation.x=.9;lab.add(tel);
const lLab=letrero('LAWRENCE BERKELEY LAB',{w:4.4,h:.45,bg:'#22252b',fg:'#f6f3ec',grosor:.06});lLab.position.set(1.3,2.55,-2.2);lab.add(lLab);
const mesa=grupo(.6,.3,-.3,caja(3.8,.8,1.7,'#a8865f'));lab.add(mesa);
const term=grupo(-1,.8,-.2,caja(.95,.72,.8,'#e6dcc6'));const scr=new THREE.Mesh(new THREE.BoxGeometry(.78,.5,.02),brillo('#7fe0a0',1));scr.position.set(0,.38,.41);term.add(scr);mesa.add(term);
const hoja=letrero('CUENTAS\n$ 2,387.00\n$ 2,386.25',{w:1.7,h:1.15,bg:'#fbf8f1',fg:'#22252b',grosor:.02});hoja.rotation.x=-Math.PI/2+.12;hoja.position.set(.8,.84,.1);mesa.add(hoja);
const circulo=new THREE.Mesh(new THREE.TorusGeometry(.72,.05,8,28),mat('#d9483b'));circulo.rotation.x=-Math.PI/2+.12;circulo.position.set(.8,.9,.1);circulo.userData.s=1;mesa.add(circulo);circulo.visible=false;
const stoll=persona('#7a93ad');stoll.position.set(.3,.3,1.1);lab.add(stoll);
const fantasma=persona('#22252b');fantasma.position.set(-2.1,.3,1);fantasma.userData.s=1;lab.add(fantasma);fantasma.visible=false;
const reloj9=grupo(-1.1,2,.8,letrero('9 s',{w:.95,h:.6,bg:'#22252b',fg:'#ffcf3a',grosor:.08}));reloj9.userData.s=1;lab.add(reloj9);reloj9.visible=false;
const monedas=[0,1,2].map(i=>{const m=cil(.3,.08,'#c9ced6',0,0,0,18);m.rotation.x=1.3;M.scene.add(sombra(m));m.visible=false;return m});
const CM=new THREE.Vector3(...P5(.6,-1.5,1.7));
// ---------------- candado que no sirve + el hueco en Emacs
const em=de(en5(grupo(0,0,0,letrero('GNU EMACS',{w:4.2,h:2.4,bg:'#22252b',fg:'#7fe0a0',grosor:.3})),8,-8,1.3));add5(em);
const grieta=letrero(' ',{w:.9,h:.7,bg:'#d9483b',fg:'#d9483b',grosor:.32});grieta.position.set(1,-.7,.02);grieta.userData.s=1;em.add(grieta);grieta.visible=false;
const lSu=letrero('root',{w:1.5,h:.55,bg:'#ffcf3a',fg:'#2a1600',grosor:.08});lSu.position.set(0,1.7,.1);lSu.userData.s=1;em.add(lSu);lSu.visible=false;
// ---------------- el edificio y la llave
const edi=de(en5(grupo(0,0,0,caja(4.4,6.2,2.2,'#a8a095')),10,9));add5(edi);
const VENT=[];for(let i=0;i<12;i++){const v=new THREE.Mesh(new THREE.BoxGeometry(.9,.8,.03),brillo('#2c2f35',.1));v.position.set(-1.25+(i%3)*1.25,.9+Math.floor(i/3)*1.35,1.12);edi.add(v);VENT.push(v)}
const llave=grupo(0,0,0,new THREE.Mesh(new THREE.TorusGeometry(.42,.13,10,24),mat('#ffcf3a')),caja(1.2,.16,.16,'#ffcf3a',1,-.08,0),caja(.18,.3,.16,'#ffcf3a',1.45,-.3,0));de(llave);en5(llave,7.2,10.5,2.6);add5(llave);llave.userData.s=1;llave.visible=false;
// ---------------- mapa: Berkeley → Alemania Occidental
const MF=20;const mapa=de(en5(grupo(0,0,0,caja(18,.12,6,'#6fa7c7')),3,MF));add5(mapa);
const usa=caja(6,.3,4.6,'#c9bfae',-5.5,.12,0);const ale=caja(3.2,.3,4,'#c9bfae',6.8,.12,0);mapa.add(usa,ale);
const lUs=letrero('BERKELEY',{w:2.2,h:.4,bg:'#22252b',fg:'#f6f3ec',grosor:.05});lUs.position.set(-5.5,1,0);mapa.add(lUs);
const lAl=letrero('ALEMANIA OCC.',{w:2.8,h:.42,bg:'#22252b',fg:'#ffcf3a',grosor:.05});lAl.position.set(6.8,1,0);lAl.userData.s=1;mapa.add(lAl);lAl.visible=false;
const ruta=cable([pT(-3,MF+1.6,.65),pT(1,MF+2.2,2.2),pT(6,MF+2,2.8),pT(10.4,MF+.8,.65)],.06,'#d9483b');add5(ruta);
const pul=bola(.24,'#ffcf3a',0,0,0,1);M.scene.add(pul);pul.visible=false;
const contador=grupo(0,0,0,letrero('10 MESES',{w:2.6,h:.65,bg:'#d9483b',fg:'#f6f3ec',grosor:.1}));en5(contador,3,MF-3.6,1.1);contador.rotation.y=Math.PI/4;contador.userData.s=1;add5(contador);contador.visible=false;
// ---------------- departamento falso
const dep=de(en5(grupo(0,0,0,caja(7,.3,5,'#d3cbbb'),caja(6.6,2.6,.25,'#efe9dc',0,.3,-2.2)),-13,6));add5(dep);
const lDe=letrero('SDINET\nDEPARTAMENTO',{w:3.4,h:1,bg:'#0a1f8f',fg:'#f6f3ec',grosor:.06});lDe.position.set(0,1.8,-2);dep.add(lDe);
const esc=caja(2.8,.75,1.2,'#a8865f',0,.3,0);dep.add(esc);
const tele=grupo(-.8,1.05,.1,caja(.7,.15,.42,'#d9483b'));dep.add(tele);
const secre=persona('#e1a8b8');secre.position.set(.4,.3,-.95);dep.add(secre);secre.userData.s=1;secre.visible=false;
const lIma=letrero('IMAGINARIA',{w:1.9,h:.42,bg:'#ffcf3a',fg:'#2a1600',grosor:.05});lIma.position.set(.4,1.6,-.9);lIma.userData.s=1;dep.add(lIma);lIma.visible=false;
const cajon=[0,1,2,3].map(i=>{const m=caja(.8,.8,.7,'#8e9197',-2.6,.3+i*.82,-1.6);dep.add(m);m.userData.s=1;m.visible=false;return m});
// ---------------- casa de Hess + correo
const casa=de(en5(grupo(0,0,0,caja(3.4,2.3,3,'#dacdb1')),25,5));add5(casa);
const tej=new THREE.Mesh(new THREE.ConeGeometry(2.8,1.5,4),mat('#a4553f'));tej.rotation.y=Math.PI/4;tej.position.y=3;casa.add(tej);
const van=de(en5(grupo(0,0,0,caja(2.5,1.25,1.25,'#f2c21d',0,.3,0),caja(.6,.55,1.1,'#2c2f35',1,.75,0)),22,1.5));add5(van);
for(const [x,z] of [[-.8,.62],[.8,.62],[-.8,-.62],[.8,-.62]]){const r=cil(.25,.14,'#22252b',x,.25,z,12);r.rotation.x=Math.PI/2;van.add(r)}
const lPo=letrero('CORREO ALEMÁN',{w:2,h:.34,bg:'#22252b',fg:'#f2c21d',grosor:.03});lPo.position.set(-.1,.95,.64);van.add(lPo);
const hess=en5(persona('#6b5e8f'),24.5,2.2);add5(hess);
const lHess=grupo(0,0,0,letrero('MARKUS HESS',{w:2.2,h:.42,bg:'#d9483b',fg:'#f6f3ec',grosor:.05}));en5(lHess,24.5,2.2,1.3);lHess.rotation.y=Math.PI/4;lHess.userData.s=1;add5(lHess);lHess.visible=false;
// ---------------- KGB + sobre
const kgb=de(en5(grupo(0,0,0,caja(5,3.8,2.5,'#6f4a44')),31,0));add5(kgb);
const lKg=letrero('KGB ★',{w:3,h:.7,bg:'#a52a22',fg:'#ffcf3a',grosor:.1});lKg.position.set(0,3,1.27);kgb.add(lKg);
const paq=caja(.75,.5,.55,'#c9a26b');M.scene.add(sombra(paq));paq.visible=false;
const sobre=caja(.75,.05,.5,'#f6f3ec');M.scene.add(sombra(sobre));sobre.visible=false;
const P0=new THREE.Vector3(...P5(24.5,2.2,1.1)),P1=new THREE.Vector3(...P5(30,1,1.3)),Q0=new THREE.Vector3(...P5(-3,5,4.4)),Q1=new THREE.Vector3(...P5(-13,6,1.25));
const agente=en5(persona('#3a4a3f'),-4,7);add5(agente);
// ---------------- lección: la hoja del log
const lg=de(en5(grupo(0,0,0,caja(6,.2,6,'#3a3d44')),25,-22));add5(lg);
const lt=letrero('LOG\n$ 2,387.00\n$ 2,386.25\n≠ $ 0.75',{w:4.4,h:3.8,bg:'#fbf8f1',fg:'#22252b',grosor:.1});lt.position.set(0,2.2,-1.2);lt.rotation.x=-.18;lg.add(lt);
const lupa=grupo(0,0,0,new THREE.Mesh(new THREE.TorusGeometry(.75,.12,10,28),mat('#d9483b')),caja(.22,1.2,.14,'#22252b',.9,-.95,0));lupa.position.set(1,1.5,-.3);lg.add(lupa);lupa.userData.s=1;lupa.visible=false;

const C=(s,f,Z,o={})=>{const [x,,z]=P5(s,f);return {x,y:o.y??1.4,z,Z,az:o.az??45,el:o.el??32,oy:o.oy??-.1}};
M.camara([[0,C(.6,.5,5.5,{y:1.3,el:36})],
 [T.parece-.2,C(30,3,7,{y:1.6})],
 [T.error-.25,C(.6,.5,5.5,{y:1.3,el:36}),1.1],
 [T.clifford-.2,C(-.2,1,8.5,{y:2.2,el:28}),1.1],
 [T.hueco-.3,C(8,-11,7,{y:1.3,el:26}),1.1],
 [T.es-.1,C(9.5,9,8.5,{y:2.5,el:22}),1.0],
 [T.rastrea-.25,C(3,24,17,{y:.8,el:44}),1.1],
 [T.para-.2,C(-13,4.5,7.5,{y:1.2,el:30}),1.1],
 [T.servicio-.2,C(24,5,7.5,{y:1,el:30}),1.1],
 [T.llevaba-.2,C(28,3.5,9,{y:1.6,el:28}),1.0],
 [T.entonces-.25,C(-8.5,5,11,{y:2,el:30}),1.1],
 [T.asi-.3,C(25,-26,8.5,{y:1.8,el:26}),1.1]]);

return t=>{
  // monedas: 75 centavos que se escapan
  monedas.forEach((m,i)=>{const a=T.m75+i*.22,u=k(t,a,.9);m.visible=t>=a&&t<T.viene;if(m.visible){m.position.set(CM.x+i*.45,CM.y-1.1*u*u+.5*Math.sin(u*3.14),CM.z);m.rotation.z=t*7}});
  circulo.visible=(t>=T.error&&t<T.y1986);if(circulo.visible)brota(circulo,t,T.error,.3);
  fantasma.visible=t>=T.alguien&&t<T.REW0;if(fantasma.visible)brota(fantasma,t,T.alguien,.3);
  reloj9.visible=t>=T.m9&&t<T.REW0;if(reloj9.visible)brota(reloj9,t,T.m9,.3);
  scr.material.emissiveIntensity=t>=T.alguien&&t<T.REW0&&Math.floor(t*3)%2?1.6:1;
  // Emacs
  em.visible=t<T.es;edi.visible=t<T.FF1;lab.visible=t<T.FF1;
  grieta.visible=t>=T.hueco+.25;if(grieta.visible)brota(grieta,t,T.hueco+.25,.3);
  lSu.visible=t>=T.super;if(lSu.visible)brota(lSu,t,T.super,.3);
  // llave: se abren todas las ventanas
  llave.visible=t>=T.es&&t<T.rastrea;if(llave.visible){brota(llave,t,T.es,.3);llave.rotation.y=Math.PI/4+Math.sin(t*2)*.2}
  VENT.forEach((v,i)=>{const on=t>=T.llaves+i*.14;v.material.color.set(on?'#ffdf7c':'#2c2f35');v.material.emissive.set(on?'#ffdf7c':'#2c2f35');v.material.emissiveIntensity=on?1.4:.1});
  // ruta
  {const u=k(t,T.rastrea,T.alemania-T.rastrea+.5);pul.visible=t>=T.rastrea&&t<T.para;if(pul.visible){const v=ruta.userData.curva.getPoint(eio(u));pul.position.set(v.x,v.y+.1,v.z)}
   ruta.visible=t>=T.rastrea;contador.visible=t>=T.m10&&t<T.para;if(contador.visible)brota(contador,t,T.m10,.3);lAl.visible=t>=T.alemania;if(lAl.visible)brota(lAl,t,T.alemania,.3)}
  // departamento falso
  cajon.forEach((c,i)=>{const a=T.departamento+.3+i*.15;c.visible=t>=a;if(c.visible)brota(c,t,a,.25)});
  secre.visible=t>=T.secretaria;if(secre.visible)brota(secre,t,T.secretaria,.3);
  lIma.visible=t>=T.secretaria+.8&&t<T.servicio;if(lIma.visible)brota(lIma,t,T.secretaria+.8,.3);
  tele.position.y=1.05+(t>=T.inventa&&t<T.servicio&&Math.floor(t*6)%2?.02:0);
  // correo y Hess
  {const q=eio(k(t,T.servicio,1.3));const [x0,,z0]=P5(17,1.5),[x1,,z1]=P5(22,1.5);van.position.x=x0+(x1-x0)*q;van.position.z=z0+(z1-z0)*q}
  hess.visible=t>=T.encuentra-.1;if(hess.visible)brota(hess,t,T.encuentra-.1,.3);
  lHess.visible=t>=T.markus&&t<T.llevaba;if(lHess.visible)brota(lHess,t,T.markus,.3);
  // paquetes a la KGB
  {const u=((t-T.vendiendole)*.65%1+1)%1;paq.visible=t>=T.vendiendole&&t<T.entonces;if(paq.visible){paq.position.lerpVectors(P0,P1,u);paq.position.y=P0.y+1.5*Math.sin(u*3.14)}}
  // la carta del agente al departamento que no existe
  {const u=eio(k(t,T.escribe,1.8));sobre.visible=t>=T.escribe&&u<1;if(sobre.visible){sobre.position.lerpVectors(Q0,Q1,u);sobre.rotation.y=t*2}}
  agente.visible=t>=T.agente-.1&&t<T.asi;if(agente.visible)brota(agente,t,T.agente-.1,.3);
  // lección
  vive(lg,t,T.asi-.5,1e9,.5);lupa.visible=t>=T.log;if(lupa.visible){brota(lupa,t,T.log,.3);lupa.position.x=1+.25*Math.sin(t*1.4)}
};
""".replace('__T__', json.dumps(T))


def p1():
    S0, S1 = 0.0, T['error'] - .3; A.nueva(S0)
    b = (nr('UN ASTRÓNOMO REVISA LAS CUENTAS', 70, 320, 44, 0.05, T['parece'] - .1, cls='ol', w=940)
         + tt('UNOS CENTAVOS<br>NO CUADRAN', 70, 390, 92, T['centavos'] - .3, T['parece'] - .1, color=ORO, cls='ol', st='line-height:1')
         + nr('PARECE UNA TONTERÍA…', 70, 320, 56, T['parece'], S1, cls='ol')
         + nr('PERO VA A TERMINAR EN LA', 70, 400, 52, T['parece'] + 1.1, S1, cls='ol')
         + tt('KGB', 70, 470, 220, T['kgb'], S1, color=ROJO, cls='ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['parece'] - .1), entra=False, **KW)


def p2():
    S0, S1 = T['error'] - .3, REW0; A.nueva(S0)
    b = (nr('EL ERROR ES DE SOLAMENTE', 70, 320, 54, T['error'], T['viene'] - .1, cls='ol')
         + tt('$0.75', 70, 400, 210, T['m75'], T['viene'] - .1, color=ORO, cls='ol')
         + nr('ALGUIEN', 70, 320, 62, T['alguien'] - .1, S1, cls='ol')
         + tt('SIN PERMISO', 70, 390, 112, T['alguien'] + .5, S1, color=ROJO, cls='ol')
         + caja('9 SEGUNDOS DE CÓMPUTO', 70, 560, T['m9'], S1, fx='flip', cls='tt', st='font-size:58px')
         + caja('Y NO LOS PAGÓ', 70, 680, T['pago'] - .2, S1, fx='flip', cls='rojo tt', st='font-size:58px')
         + pin(T['alguien'] + .2, S1, [-.6, 1.3, 1.5], 'INTRUSO', '¿quién es?', dx=-200, dy=260, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['alguien'] - .15), **KW)


def p3():
    S0, S1 = REW0, T['hueco'] - .35; A.nueva(S0)
    b = (tt('1986', 70, 320, 200, T['y1986'], T['clifford'] - .3, color=ORO, cls='ol')
         + nr('EL ASTRÓNOMO:', 70, 320, 62, T['clifford'] - .3, T['facil'] - .1, cls='ol')
         + tt('CLIFFORD<br>STOLL', 70, 390, 130, T['clifford'], T['facil'] - .1, color=ORO, cls='ol', st='line-height:1')
         + caja('ADMINISTRABA LAS COMPUTADORAS', 70, 680, T['administraba'], T['facil'] - .1, fx='flip', cls='tt', st='font-size:44px')
         + vt('LAB. DE BERKELEY', 70, 790, 62, T['berkeley'], T['facil'] - .1, color='#fff', r=40, st='background:rgba(0,0,0,.8);padding:10px 20px')
         + tt('¿FÁCIL, NO?', 70, 320, 112, T['facil'], PAU0 - .05, color='#fff', cls='ol')
         + caja('LE CIERRAS LA CUENTA Y YA', 70, 480, T['cierras'], PAU0 - .05, fx='flip', cls='tt', st='font-size:54px')
         + tt('PUES NO', 70, 340, 180, PAU0 + .02, S1, color=ROJO, cls='ol')
         + el('❚❚ PUES NO', 70, 1010, PAU0 + .05, PAU1, 'blink', cls='vt amb', st='font-size:84px;background:#000;padding:0 18px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(REW1 - .05, PAU1 - .05), **KW)


def p4():
    S0, S1 = T['hueco'] - .35, FF0; A.nueva(S0)
    b = (nr('APROVECHÓ UN HUECO EN', 70, 320, 58, T['hueco'], T['es'] - .1, cls='ol')
         + tt('EMACS', 70, 400, 190, T['emacs'], T['con'] - .1, color='#7fe0a0', cls='ol')
         + nr('EL EDITOR DE TEXTO', 70, 600, 58, T['emacs'] + .7, T['con'] - .1, color=ORO, cls='ol')
         + tt('SÚPER<br>USUARIO', 70, 400, 140, T['super'] - .3, T['es'] - .1, color=ORO, cls='ol', st='line-height:1')
         + nr('COMO TENER', 70, 320, 62, T['es'], S1, cls='ol')
         + tt('LAS LLAVES', 70, 390, 132, T['llaves'], S1, color=ORO, cls='ol')
         + caja('DE TODO EL EDIFICIO', 70, 560, T['edificio'] - .6, S1, fx='flip', cls='tt', st='font-size:58px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['es'] - .15), **KW)


def p5():
    S0, S1 = FF0, T['servicio'] - .35; A.nueva(S0)
    b = (nr('STOLL RASTREA AL HACKER', 70, 320, 54, T['rastrea'], T['para'] - .1, cls='ol')
         + tt('10 MESES', 70, 400, 140, T['m10'], T['para'] - .1, color=ROJO, cls='ol')
         + caja('HASTA ALEMANIA OCCIDENTAL', 70, 580, T['alemania'] - .4, T['para'] - .1, fx='flip', cls='oro tt', st='font-size:50px;color:#2a1600')
         + nr('PARA TRAERLO, INVENTA UN', 70, 320, 54, T['para'], S1, cls='ol')
         + tt('DEPARTAMENTO<br>FALSO', 70, 390, 100, T['departamento'], S1, color=ORO, cls='ol', st='line-height:1')
         + caja('CON SECRETARIA IMAGINARIA', 70, 640, T['secretaria'], S1, fx='flip', cls='tt', st='font-size:50px')
         + pin(T['secretaria'] + .1, S1, P(-13, 5.3, 1), 'LA SECRETARIA', 'no existe', dx=120, dy=260, ac=ORO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(FF1 - .05, T['para'] - .2), **KW)


def p6():
    S0, S1 = T['servicio'] - .35, T['entonces'] - .35; A.nueva(S0)
    b = (nr('EL SERVICIO POSTAL ALEMÁN', 70, 320, 54, T['servicio'], T['llevaba'] - .1, cls='ol')
         + tt('ENCUENTRA<br>AL HACKER', 70, 390, 108, T['encuentra'], T['markus'] - .1, color=ORO, cls='ol', st='line-height:1')
         + tt('MARKUS<br>HESS', 70, 390, 150, T['markus'], T['llevaba'] - .1, color=ROJO, cls='ol', st='line-height:1')
         + nr('LLEVABA AÑOS VENDIÉNDOLE A LA', 70, 320, 44, T['llevaba'], S1, cls='ol', w=940)
         + tt('KGB', 70, 390, 200, T['kgb2'], S1, color=ROJO, cls='ol')
         + caja('LO QUE SACABA', 70, 620, T['kgb2'] + .6, S1, fx='flip', cls='tt', st='font-size:64px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['llevaba'] - .15), **KW)


def p7():
    S0, S1 = T['entonces'] - .35, T['asi'] - .3; A.nueva(S0)
    b = (nr('UN AGENTE HÚNGARO LE ESCRIBE', 70, 320, 46, T['agente'], S1, cls='ol', w=940)
         + tt('AL DEPARTAMENTO<br>QUE NO EXISTE', 70, 400, 88, T['escribe'] + .3, S1, color=ORO, cls='ol', st='line-height:1')
         + caja('CON INFO QUE SOLO PODÍA VENIR DE HESS', 70, 640, T['informacion'], S1, fx='flip', cls='rojo tt', st='font-size:38px')
         + pin(T['agente'] + .1, T['informacion'], P(-4, 7, 1), 'AGENTE', 'húngaro', dx=-240, dy=250, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['entonces'] - .3), **KW)


def p8():
    S0, S1 = T['asi'] - .3, FIN; A.nueva(S0)
    b = (leccion(T['asi'], T['porque2'] - .1, 'SI UN LOG CASI NO TE CUADRA, NO LO DEJES PASAR')
         + leccion(T['porque2'] - .08, CARD, 'LO QUE CASI CUADRA, NO CUADRA', fx='cut')
         + A.tarjeta_final(CARD, 5, 'LOS 75 CENTAVOS'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['porque2'] - .1, CARD - .05), sale=False, **KW)


PAGINAS = [('p1-gancho', 0.0, T['error'] - .3, p1), ('p2-centavos', T['error'] - .3, REW0, p2), ('p3-stoll', REW0, T['hueco'] - .35, p3), ('p4-llaves', T['hueco'] - .35, FF0, p4),
           ('p5-falso', FF0, T['servicio'] - .35, p5), ('p6-hess', T['servicio'] - .35, T['entonces'] - .35, p6), ('p7-carta', T['entonces'] - .35, T['asi'] - .3, p7), ('p8-leccion', T['asi'] - .3, FIN, p8)]

# ───────── efectos solo para las animaciones: nada de sonidos de fondo continuos (Armando, 2 nov 2026)
# gancho: oficina de noche, la hoja de cuentas y la sombra de la KGB
S(.05, 'clunk', g=.5); S(.4, 'papel', g=.5)
S(T['kgb'], 'sub', g=.9)
# 75 centavos: lápiz sobre la hoja y la terminal que imprime los 9 segundos
S(T['error'], 'lapiz', .5, g=.6)
for i in range(3):
    S(T['m75'] + i * .22, 'moneda', g=.35)
S(T['m9'], 'teletipo', 1.6, g=.5); S(T['pago'] - .2, 'sello', g=.5)
# 1986: el laboratorio, computadoras prendidas
S(REW0, 'clunk', g=.6); S(REW0 + .03, 'rew', REW1 - REW0, g=.6); S(REW1, 'clunk', g=.6)
S(T['administraba'], 'teletipo', 1.1, g=.4); S(T['cierras'], 'clic', g=.5)
S(PAU0, 'clunk', g=.6); S(PAU0 + .02, 'sub', g=.7); S(PAU1, 'clunk', g=.6)
# el hueco y las llaves: terminal, intruso entrando y un llavero
S(T['emacs'], 'teletipo', .9, g=.45); S(T['super'], 'sub', g=.6)
S(T['llaves'] - .2, 'llave', g=.7)
for i in range(4):
    S(T['llaves'] + i * .42, 'clic', g=.35)
# el rastreo: línea de larga distancia y módem; el departamento falso con su máquina de escribir y teléfono
S(FF0, 'clunk', g=.6); S(FF0 + .03, 'rew', FF1 - FF0, g=.5); S(FF1, 'clunk', g=.6)
S(T['rastrea'] + .1, 'modem', g=.35); S(T['m10'] + .2, 'sub', g=.5)
S(T['inventa'], 'maquina', 2, g=.5); S(T['secretaria'], 'timbre', g=.35)
# Alemania: la camioneta del correo, los toquidos y la sombra de la KGB
S(T['servicio'] - .2, 'motor', T['encuentra'] - T['servicio'] + .5, g=.55); S(T['encuentra'] + .4, 'toque', g=.8); S(T['markus'], 'sello', g=.6)
S(T['kgb2'], 'sub', g=.8)
for i in range(3):
    S(T['vendiendole'] + i * 1.5, 'papel', g=.4)
# la carta: papel, máquina y el dron que se queda
S(T['escribe'], 'hoja', g=.5); S(T['escribe'] + 1.8, 'papel', g=.5); S(T['informacion'] + .2, 'maquina', 1.2, g=.45)
# lección: se resuelve con una nota sostenida
S(T['asi'] - .1, 'clunk', g=.6); S(T['log'], 'marca', g=.4); S(T['porque2'], 'sub', g=.5)
S(CARD - .05, 'clunk', g=.6); S(CARD + .4, 'clunk', g=.5)

if __name__ == '__main__':
    os.makedirs(A.C['OUT'], exist_ok=True)
    json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(A.C['OUT'], 'efectos.json'), 'w'), indent=0)
    A.escribe(PAGINAS, FIN, ocultar=[(CARD, FIN + 1)])
    print(f'FIN {FIN} · {len(SFX)} efectos')
