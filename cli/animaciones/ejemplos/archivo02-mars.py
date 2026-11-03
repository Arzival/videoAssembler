"""Archivo #02 · Mars Climate Orbiter (NASA, 1999) · edición «VHS + Maqueta» vertical (archivo_corto.py).
Diorama con dos mesas: el «espacio» (mesa oscura con la Tierra, la trayectoria y Marte con la órbita planeada de 226 km y
la real de 57 km) y la Tierra (plataforma con el Delta II, edificios de Lockheed Martin y NASA unidos por el cable de datos
con paquetes en libras, báscula libras/newtons y la sala de navegación con el formulario).
La cinta: abre en SEP. 23 1999, ◀◀ REW al lanzamiento (DIC. 11 1998) en «Esto ocurrió en 1999», ▶▶ FF de vuelta,
❚❚ PAUSE en «descartaron sus dudas», ● REC en la lección y STOP/EJECT con la pantalla azul de la serie.
Piezas 3D: maqueta_piezas/c5-mars.js (las mismas del capítulo largo de YouTube).
Uso: python3 cli/animaciones/ejemplos/archivo02-mars.py [ids…]   (SOLO_HTML=1 solo escribe los HTML)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import archivo_corto as A
A.configura(2)
from archivo_corto import el, tt, nr, vt, num, caja, pin, cintillo, leccion, urgente, W, frase, ROJO, ORO, CIAN, AMBAR

FIN = 71.9
T = dict(perdio=W('perdio'), sonda=W('sonda'), m327=W('327'), confundir=W('confundir'), unidades=W('unidades'),
         razon=W('razon'), programa=W('programa'), libras=W('libras'), otro=W('otro'), newtons=W('newtons'),
         sonda2=W('sonda', 10), marte=W('marte'), orbita=W('orbita'), detras=W('detras'), volvio=W('volvio'), senal=W('senal'),
         tenia=W('tenia'), s226=W('226'), superficie=W('superficie'), pero=W('pero', 20), s57=W('57'),
         esto=W('esto'), y1999=W('1999'), mars=W('mars'), nasa=W('nasa'),
         software=W('software'), lockheed=W('lockheed'), impulso=W('impulso'), propulsores=W('propulsores'), libras2=W('libras', 32),
         nasa2=W('nasa', 34), newtons2=W('newtons', 35),
         osea=W('o', 36.5), dato=W('dato'), cuatro=W('cuatro'), chico=W('chico'), real=W('real'),
         peor=W('peor'), dos=W('dos'), navegantes=W('navegantes'), notado=W('notado'), raro=W('raro'),
         descartaron=W('descartaron'), dudas=W('dudas'), llenado=W('llenado'), formulario=W('formulario'), solicitud=W('solicitud'),
         ojo=W('ojo'), culpo=W('culpo'), lockheed2=W('lockheed', 54), tampoco=W('tampoco'), pruebas=W('pruebas'), detectado=W('detectado'),
         asi=W('asi', 59), codigo=W('codigo'), datos=W('datos'), unidades2=W('unidades', 63), contrato=W('contrato'),
         ponlas=W('ponlas'), nombres=W('nombres'), tipo=W('tipo'), hecho=W('hecho'), FIN=FIN)
# la cinta
REW0, REW1 = T['esto'] - .15, T['esto'] + .75            # ◀◀ del espacio a la plataforma de lanzamiento
FF0, FF1 = T['software'] - .5, T['software'] - .05       # ▶▶ de 1998 a la investigación
PAU0, PAU1 = T['descartaron'] - .05, T['dudas'] + .75    # ❚❚ «descartaron sus dudas»
CARD = T['hecho'] + .75                                  # pantalla azul final
MODOS = [(0, 'PLAY'), (REW0, 'REW'), (REW1, 'PLAY'), (FF0, 'FF'), (FF1, 'PLAY'), (PAU0, 'PAUSE'), (PAU1, 'PLAY'),
         (T['asi'] - .1, 'REC'), (T['asi'] + .9, 'PLAY'), (CARD - .05, 'STOP'), (CARD + .7, 'EJECT')]
FECHAS = ([(0, 'SEP. 23 1999')] + [(REW0 + k * .1, f'---. -- {1999 - (k % 2)}') for k in range(9)] + [(REW1, 'DIC. 11 1998')]
          + [(FF0 + k * .06, f'---. -- {1998 + (k % 2)}') for k in range(7)] + [(FF1, 'SEP. 23 1999')])
WARPS = [(REW0, REW1, 'rew', 9), (PAU0, PAU1, 'pausa')]
TICKER = 'NASA · JPL  ·  MARS CLIMATE ORBITER  ·  $327 MILLONES  ·  LIBRAS ≠ NEWTONS  ·  SIN SEÑAL  ·  ARCHIVO 02  ·  '
KW = dict(piezas='c5-mars', modos=MODOS, fechas=FECHAS, warps=WARPS, ticker_txt=TICKER, ticker_fin=CARD)
GL = lambda *ts: [(t, .28, .6) for t in ts]


def P(s, f, y=0.0):
    r = .70710678
    return [round((s + f) * r, 3), y, round((f - s) * r, 3)]


K = .007
R_PLAN, R_REAL = 3 + 226 * K, 3 + 57 * K
CM = P(0, 0, 4.1)
A0 = [round(CM[0] + R_PLAN * .70710678, 3), 4.4, round(CM[2] + R_PLAN * .70710678, 3)]
LM, JPL, BAS, SALA, PAD = P(37.2, -2, 2.6), P(42.8, -2, 2.6), P(40, 6.5, 2.9), P(53, 3, 2.2), P(27, 2, 5)

MUNDO = r"""
const {caja,cil,cono,bola,grupo,letrero,persona,cuarto,cable,avanza,crece,hunde,vive,brota,cae,oscila,k,eo,eio,eb,h,mat,brillo,sombra}=M;
const T=__T__,REW0=__REW0__;
// ---------------- piso, mesa del espacio y mesa de la Tierra
add5(caja(220,.4,220,'#ddd6c8',0,-.4,0));
const mesa=en5(grupo(0,0,0,caja(34,.7,30,'#1b2140'),caja(34.3,.1,30.3,'#2e365e',0,.7,0)),0,0);mesa.rotation.y=Math.PI/4;add5(mesa);
const fondo=en5(grupo(0,0,0,caja(34,18,.5,'#141a36')),0,-15.2);fondo.rotation.y=Math.PI/4;add5(fondo);
const estrellas=[...Array(90)].map((_,i)=>{const e=new THREE.Mesh(new THREE.BoxGeometry(.09,.09,.09),brillo('#fff7e0',1.2+h(i)*1.4));
  en5(e,-16+h(i+3)*32,-14+h(i+7)*27,1.2+h(i+11)*10);M.scene.add(e);return e});
const est2=[...Array(70)].map((_,i)=>{const e=new THREE.Mesh(new THREE.BoxGeometry(.13,.13,.04),brillo('#fff7e0',1+h(i+40)*1.6));en5(e,-16.5+h(i+50)*33,-14.9,1+h(i+70)*16.5);e.rotation.y=Math.PI/4;M.scene.add(e);return e});
const tabla=en5(grupo(0,0,0,caja(40,.5,22,'#e3ddd0'),caja(40.3,.08,22.3,'#cfc7b8',0,.5,0)),40,2);tabla.rotation.y=Math.PI/4;add5(tabla);
// ---------------- Marte y órbitas
const CM=P5(0,0,4.1);
const marte=grupo(CM[0],0,CM[2],cil(.55,3.1,'#8e939b',0,.7,0,10),bola(3,'#c8643a',0,4.1,0,2));
{const cap=bola(1.25,'#f3eee6',0,6.55,0,1);cap.scale.y=.35;marte.add(cap);for(let i=0;i<7;i++){const c=bola(.35+h(i)*.4,'#a9512d',0,0,0,1);const a=h(i+3)*6.28,b=(h(i+9)-.5)*2.2;c.position.set(Math.cos(a)*2.75*Math.cos(b*.5),4.1+Math.sin(b*.5)*2.75,Math.sin(a)*2.75*Math.cos(b*.5));c.scale.setScalar(.6);marte.add(c)}}
add5(marte);
const K=.007,rPlan=3+226*K,rReal=3+57*K;
const A0=[CM[0]+Math.cos(Math.PI*.25)*rPlan,CM[1],CM[2]+Math.sin(Math.PI*.25)*rPlan];
const tierra=en5(grupo(0,0,0,cil(.25,.9,'#8e939b',0,0,0,8),bola(1.2,'#3d7cc9',0,2.1,0,2),bola(.5,'#69a35a',.55,2.6,.5,1),bola(.4,'#69a35a',-.5,1.6,.7,1)),-10,9,.7);add5(tierra);
const RP=[P5(-10,9,3.6),P5(-8,4,6.2),P5(-3,6.5,7),P5(1.5,6.4,6.2),[A0[0],A0[1]+1.8,A0[2]]];
const ruta=new THREE.CatmullRomCurve3(RP.map(p=>new THREE.Vector3(...p)));
const tray=cable(RP,.035,'#9fb3d9');tray.material.emissive.set('#9fb3d9');tray.material.emissiveIntensity=.5;M.scene.add(tray);
const orb=(r,c,g)=>{const o=grupo(CM[0],CM[1],CM[2],anillo5(r,c,g));o.userData.s=1;M.scene.add(o);return o};
const oPlan=orb(rPlan,'#ffffff',.05),oReal=orb(rReal,'#ff3347',.06);
const atm=new THREE.Mesh(new THREE.SphereGeometry(3.3,32,20),new THREE.MeshStandardMaterial({color:'#ffb27a',emissive:'#ff7a3a',emissiveIntensity:.25,transparent:true,opacity:.2,depthWrite:false}));
atm.position.set(...CM);M.scene.add(atm);
const sonda=sondaMCO();M.scene.add(sonda);
const motor=cono(.22,.9,'#ffb23a',0,0,0,8);motor.material=brillo('#ffb23a',2.6);M.scene.add(motor);motor.visible=false;
const fuego=bola(1,'#ff8a2a',0,0,0,1);fuego.material=brillo('#ff5a1a',1.1);M.scene.add(fuego);fuego.visible=false;
const restos=[...Array(9)].map((_,i)=>{const r=caja(.14+h(i)*.18,.08,.14,i%2?'#d9bf6a':'#2c4a7a');M.scene.add(r);r.visible=false;return r});
// ondas de radio de la sonda a la Tierra (se cortan al pasar detrás)
const ondas=[0,1,2,3].map(i=>{const r=new THREE.Mesh(new THREE.TorusGeometry(1,.04,6,40),brillo('#7fd6ff',1.4));M.scene.add(r);r.visible=false;return r});
// ---------------- plataforma de lanzamiento
const pad=en5(grupo(0,0,0,caja(3.2,.5,3.2,'#c7c0b3'),caja(.5,6.2,.5,'#d9483b',1.25,.5,-1.25),caja(1.1,.18,.18,'#d9483b',.8,4.6,-1.25)),27,2,.5);add5(pad);
const cohete=en5(delta5(),27,2,1);add5(cohete);
const llama=cono(.45,1.6,'#ff8a2a',0,0,0,10);llama.material=brillo('#ff8a2a',2.4);llama.rotation.x=Math.PI;M.scene.add(llama);
const humo=[...Array(7)].map(()=>{const b=bola(.8,'#e4dfd6',0,0,0,1);M.scene.add(b);b.visible=false;return b});
const lD=letrero('DELTA II · MCO',{w:2.6,h:.5,bg:'#22252b',fg:'#f6f3ec',grosor:.06});en5(lD,27,4.2,.55);lD.rotation.y=Math.PI/4;add5(lD);
// ---------------- Lockheed Martin y NASA unidos por el cable de datos
const lm=en5(edificio5('LOCKHEED MARTIN','#ece7dd',3.6,2.6,2.6),37.2,-2,.5);lm.rotation.y=Math.PI/4;add5(lm);
const jpl=en5(edificio5('NASA · JPL','#e3e9ef',3.6,2.6,2.6,'#f6f3ec','#1f3f8f'),42.8,-2,.5);jpl.rotation.y=Math.PI/4;add5(jpl);
const antena=en5(grupo(0,0,0,cil(.12,1.6,'#8e939b'),cil(.9,.12,'#efe9dc',0,1.6,0,16)),44.9,-3.6,.5);antena.children[1].rotation.x=-.6;add5(antena);
const cab=cable([P5(38.9,-1.6,1.6),P5(39.5,-1.6,3.4),P5(40.5,-1.6,3.5),P5(41.1,-1.6,1.6)],.08,'#2f3237');add5(cab);
const paq=[0,1,2].map(i=>{const g=grupo(0,0,0,letrero('lbf·s',{w:1.0,h:.44,bg:'#ffcf3a',fg:'#2a1600',grosor:.2}));g.userData.s=1;add5(g);g.visible=false;return g});
const espera=en5(grupo(0,0,0,letrero('ESPERA: N·s',{w:1.9,h:.5,bg:'#1f3f8f',fg:'#f6f3ec',grosor:.08})),42.8,-.2,3.8);espera.rotation.y=Math.PI/4;espera.userData.s=1;add5(espera);
const manda=en5(grupo(0,0,0,letrero('MANDA: lbf·s',{w:1.9,h:.5,bg:'#d9483b',fg:'#f6f3ec',grosor:.08})),37.2,-.2,3.8);manda.rotation.y=Math.PI/4;manda.userData.s=1;add5(manda);
const valida=en5(grupo(0,0,0,caja(.22,2.6,.22,'#3fa463',-1,0,0),caja(.22,2.6,.22,'#3fa463',1,0,0),caja(2.4,.3,.3,'#3fa463',0,2.6,0)),40,-1.6,.5);
const vl=letrero('VALIDA UNIDAD ✓',{w:2.6,h:.5,bg:'#1f6b3d',fg:'#f6f3ec',grosor:.08});vl.position.y=3.0;valida.add(vl);valida.rotation.y=-Math.PI/4;add5(valida);
// ---------------- báscula: libras contra newtons
const bas=bascula5();en5(bas.g,40,6.5,.5);bas.g.rotation.y=Math.PI/4;add5(bas.g);
const lbf=pesa5(1.15,'1 lbf·s','#d9483b');lbf.position.y=-1.04;bas.izq.add(lbf);
const nw=pesa5(.5,'1 N·s','#2f57c9');nw.position.y=-1.04;bas.der.add(nw);
const x445=en5(grupo(0,0,0,letrero('× 4.45',{w:1.6,h:.6,bg:'#22252b',fg:'#ffcf3a',grosor:.1})),40,6.5,4.1);x445.rotation.y=Math.PI/4;x445.userData.s=1;add5(x445);
// ---------------- sala de navegación
const sala=en5(cuarto(0,0,6,4.4,2.2),53,3,.5);sala.rotation.y=Math.PI/4;add5(sala);
const des=[[-1.6,-.6],[.4,-.6],[-1.6,1.2],[.4,1.2]].map(([x,z],i)=>{const d=escritorio5(i<2?'#f0d9a8':'#e8e2d6');d.position.set(x,.16,z);sala.add(d);return d});
const dudas=[0,1].map(i=>{const b=burbuja5('?','#ffcf3a');b.position.set(des[i].position.x,1.95,des[i].position.z);sala.add(b);b.visible=false;return b});
const alerta=[0,1].map(i=>{const b=burbuja5('!','#d9483b','#f6f3ec');b.position.set(des[i].position.x,1.95,des[i].position.z);sala.add(b);b.visible=false;return b});
const form=formulario5();form.position.set(2.2,.16,.3);form.rotation.y=-.3;sala.add(form);
const sello=letrero('RECHAZADO',{w:1.3,h:.36,bg:'#f6f3ec',fg:'#d9483b',grosor:.04,marco:'#d9483b'});sello.position.set(2.2,1.2,.5);sello.rotation.z=.25;sala.add(sello);sello.visible=false;sello.userData.s=1;

const C=(s,f,Z,o={})=>{const [x,,z]=P5(s,f);return {x,y:o.y??1.4,z,Z,az:o.az??45,el:o.el??30,oy:o.oy??-.12}};
M.camara([[0,C(2,6,6.2,{y:5.6})],
 [.1,C(.5,3,8.6,{y:4.6}),4.6],
 [T.razon-.15,C(40,-1,7.0,{y:2.4,oy:-.08}),1.0],
 [T.sonda2-.25,C(1.4,4.4,7.6,{y:5.2}),1.0],
 [T.orbita+.2,C(0,0,9.6,{y:4.2}),1.4],
 [T.tenia-.2,C(0,0,8.4,{y:4.2,el:52}),1.2],
 [T.s57-.2,C(1,1,6.4,{y:4.2,el:44}),1.0],
 [REW0+.9,C(27,2,9.6,{y:5.4,oy:-.05}),.5],
 [T.mars,C(27,2,13.5,{y:11,oy:.05}),2.4],
 [__FF1__,C(40,-1,7.0,{y:2.4,oy:-.08}),.9],
 [T.cuatro-.9,C(40,6.5,5.2,{y:2.6,oy:-.1}),1.1],
 [T.peor-.3,C(53,3,4.8,{y:1.5,el:34,oy:-.1}),1.1],
 [T.ojo-.25,C(40,-1,7.0,{y:2.4,oy:-.08}),1.0],
 [T.asi-.15,C(40,-1,6.2,{y:2.4,oy:-.08}),1.0],
 [T.ponlas-.4,C(40,-1.6,5.0,{y:2.6,oy:-.1}),1.2],
 [T.hecho-.6,C(25,2,26,{y:3,oy:0}),1.4]]);

const pos=(o,p)=>o.position.set(p[0],p[1],p[2]);
return t=>{
  // espacio: la sonda llega (gancho), se pierde detrás, la órbita real la quema
  avanza(tray,t<REW0?1:0);brota(tierra,t,-1);
  let sv=false;const orbA=a=>[CM[0]+Math.cos(a)*rPlan,CM[1],CM[2]+Math.sin(a)*rPlan];
  if(t<T.razon){sv=true;pos(sonda,ruta.getPoint(.45+.4*eio(k(t,0,T.razon))).toArray())}
  else if(t<T.sonda2+.1){sv=true;pos(sonda,ruta.getPoint(.85).toArray())}
  else if(t<T.orbita){sv=true;pos(sonda,ruta.getPoint(.85+.15*eio(k(t,T.sonda2+.1,T.orbita-T.sonda2-.1))).toArray())}
  else if(t<T.volvio){sv=true;const a=Math.PI*.25+eio(k(t,T.orbita,T.volvio-T.orbita))*Math.PI*.95;pos(sonda,orbA(a))}
  else if(t>=T.s57+.1&&t<T.s57+.75){sv=true;const a=-Math.PI*.1+k(t,T.s57+.1,.65)*Math.PI*.33;sonda.position.set(CM[0]+Math.cos(a)*rReal,CM[1],CM[2]+Math.sin(a)*rReal)}
  sonda.visible=sv&&t<REW0;sonda.rotation.y=t*.3;
  motor.visible=t>=T.orbita-.6&&t<T.orbita+1.3;if(motor.visible){motor.position.set(sonda.position.x,sonda.position.y+.35,sonda.position.z);motor.scale.set(1,1+Math.sin(t*30)*.25,1)}
  ondas.forEach((r,i)=>{const on=t<T.detras+.4;const u=((t*1.3+i/4)%1);r.visible=on&&sonda.visible;if(!r.visible)return;r.position.copy(sonda.position);r.lookAt(P5(-10,9,3)[0],3,P5(-10,9,3)[2]);r.scale.setScalar(.3+u*1.8);r.material.emissiveIntensity=1.6*(1-u)});
  oPlan.visible=t>=T.s226-.1&&t<REW0;if(oPlan.visible)brota(oPlan,t,T.s226-.1,.6);
  oReal.visible=t>=T.s57-.1&&t<REW0;if(oReal.visible)brota(oReal,t,T.s57-.1,.6);
  atm.material.opacity=.14+.16*k(t,T.s57-.1,.5)*(t<REW0?1:0)+(t>=T.s57+.75&&t<REW0?.14*Math.max(0,Math.sin((t-T.s57)*9)):0);
  {const t0=T.s57+.75,pf=k(t,t0,1.0),a=-Math.PI*.1+Math.PI*.33,sp=new THREE.Vector3(CM[0]+Math.cos(a)*rReal,CM[1],CM[2]+Math.sin(a)*rReal);
   fuego.visible=t>=t0&&pf<1&&t<REW0;fuego.position.copy(sp);fuego.scale.setScalar(.25+eo(pf)*1.6*(1-pf*.45));
   restos.forEach((r,i)=>{const d=t-t0-.12;r.visible=d>0&&d<2.5&&t<REW0;if(!r.visible)return;const q=i/9*6.28;r.position.set(sp.x+Math.cos(q)*d*.9,sp.y-d*.4+Math.sin(q)*d*.4,sp.z+Math.sin(q)*d*.9);r.rotation.set(d*6+i,d*4,d*3)})}
  // lanzamiento (tras el rebobinado)
  const pl=k(t,T.mars-.2,3.0);const [cx,,cz]=P5(27,2);cohete.position.y=1+eio(pl)*pl*18;cohete.visible=pl<1;
  llama.visible=t>=T.mars-.2&&pl<1;llama.position.set(cx,cohete.position.y+.05,cz);llama.scale.set(1,1+Math.sin(t*40)*.2,1);
  humo.forEach((b,i)=>{const d=t-T.mars-.1*i;b.visible=d>0&&d<5;if(!b.visible)return;b.position.set(cx+(h(i)-.5)*3.2*Math.min(1,d),.9+d*.25,cz+(h(i+5)-.5)*3.2*Math.min(1,d));b.scale.setScalar(Math.min(1.6,.4+d*.6))});
  // edificios, cable y paquetes en libras
  const pk=(t>=T.programa-.1&&t<T.sonda2)||(t>=T.impulso-.2&&t<T.osea+.4)||(t>=T.asi+.2);
  paq.forEach((g,i)=>{g.visible=pk;if(!pk)return;const u=(((t-T.programa)/2.2+i/3)%1+1)%1;const p=cab.userData.curva.getPoint(u);g.position.set(p.x,p.y+.2,p.z);g.rotation.y=Math.PI/4;
    const ok=t>=T.ponlas+.3&&u>.5;g.children[0].material[4].color.set(ok?'#7fe0a0':'#fff')});
  brota(manda,t,T.libras-.1);manda.visible=t>=T.libras-.1&&t<T.sonda2||t>=T.libras2-.1&&t<T.osea+.4;
  brota(espera,t,T.newtons-.1);espera.visible=t>=T.newtons-.1&&t<T.sonda2||t>=T.newtons2-.1&&t<T.osea+.4;
  if(t>=T.libras2-.1&&t<T.osea+.4)brota(manda,t,T.libras2-.1);if(t>=T.newtons2-.1&&t<T.osea+.4)brota(espera,t,T.newtons2-.1);
  vive(valida,t,T.ponlas-.15);
  // báscula: la pesa en libras pesa ×4.45
  bas.ang(eb(k(t,T.cuatro-.2,.8))*.22);brota(x445,t,T.cuatro);x445.visible=t>=T.cuatro&&t<T.peor;
  // sala de navegación
  dudas.forEach((b,i)=>{const t0=T.navegantes+i*.25;b.visible=t>=t0&&t<T.notado;if(b.visible){brota(b,t,t0);b.rotation.y=Math.sin(t*2+i)*.2}});
  alerta.forEach((b,i)=>{const t0=T.notado+i*.15;b.visible=t>=t0&&t<T.descartaron;if(b.visible){brota(b,t,t0);b.rotation.y=Math.sin(t*3+i)*.25}});
  form.visible=t>=T.llenado-.3;if(form.visible)cae(form,t,T.llenado-.3,.16,3);
  sello.visible=t>=T.solicitud;if(sello.visible)brota(sello,t,T.solicitud,.35);
  // la luz baja cuando se pierde la señal
  M.luz(1-.35*k(t,T.volvio,.4)*(1-k(t,T.tenia,.5)));
};
""".replace('__T__', json.dumps(T)).replace('__REW0__', str(REW0)).replace('__FF1__', str(FF1))


def alturas(t_plan, t_57, o):
    fila = lambda nom, km, col, t, sub, y: el(
        f'<div class="nr" style="font-size:36px;color:{col}">{nom}</div>'
        f'<div style="display:flex;align-items:center;gap:20px"><div data-pr=\'{json.dumps([[t, 0], [round(t + .02, 2), 1, 0.6]])}\' style="height:40px;width:{km * 2.6:.0f}px;'
        f'background:{col};box-shadow:0 5px 0 rgba(0,0,0,.45)"></div><span class="vt" style="font-size:72px;color:#fff;white-space:nowrap">{km} KM</span></div>'
        f'<div class="vt" style="font-size:38px;color:#cfd6ff">{sub}</div>', 70, y, t, o, 'wipe', .3, w=940)
    return fila('PLAN', 226, '#ffffff', t_plan, 'sobre la superficie', 440) + fila('REAL', 57, ROJO, t_57, 'demasiado cerca', 640)


def p1():
    S0, S1 = 0.0, T['sonda2'] - .3; A.nueva(S0)
    b = (urgente(0.0, T['razon'] - .1, y=300)
         + caja('SE PERDIÓ UNA SONDA DE', 70, 400, T['perdio'] - .1, T['razon'] - .1, fx='wipe', cls='nr', st='font-size:52px;padding:14px 28px')
         + num([[T['m327'], 0], [T['m327'] + .02, 327, 1.0]], 60, 500, 150, T['m327'], T['razon'] - .1, f='c', pre='$', color=ROJO, cls='tt ca ol')
         + nr('MILLONES DE DÓLARES', 70, 670, 64, T['m327'] + .6, T['razon'] - .1, color=ORO, cls='ol')
         + cintillo('EN VIVO', 'SE PIERDE POR CONFUNDIR UNIDADES', T['confundir'] - .1, T['razon'] - .1)
         + pin(T['sonda'] + .2, T['razon'] - .1, [3.0, 6.8, 6.6], 'MARS CLIMATE ORBITER', 'la sonda', dx=-380, dy=260, ac=ROJO)
         # ¿la razón?
         + caja('¿LA RAZÓN?', 70, 320, T['razon'], S1, fx='pop', cls='tt', st='font-size:110px')
         + pin(T['libras'] - .1, S1, LM, 'LIBRAS', 'un programa manda', dx=-160, dy=-260, ac=ROJO)
         + pin(T['newtons'] - .1, S1, JPL, 'NEWTONS', 'el otro espera', dx=60, dy=-150, ac=CIAN)
         + caja('LIBRAS ≠ NEWTONS', 70, 1010, T['newtons'] + .2, S1, fx='flip', cls='rojo tt', st='font-size:64px')
         + cintillo('LA CAUSA', 'NADIE CONVIRTIÓ LAS UNIDADES', T['otro'], S1))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['razon'] - .2), entra=False, **KW)


def p2():
    S0, S1 = T['sonda2'] - .3, REW0; A.nueva(S0)
    b = (caja('LLEGA A MARTE', 70, 320, T['marte'] - .1, T['orbita'] - .1, cls='tt', st='font-size:84px')
         + caja('ENTRA EN ÓRBITA', 70, 320, T['orbita'], T['detras'] - .1, cls='tt', st='font-size:84px')
         + pin(T['orbita'] + .3, T['detras'], A0, 'SONDA', 'motor encendido', dx=120, dy=-260, ac=AMBAR)
         + tt('PASA DETRÁS', 70, 320, 110, T['detras'] - .05, T['tenia'] - .1, cls='ol')
         + nr('DEL PLANETA…', 70, 450, 70, T['detras'] + .5, T['tenia'] - .1, color=ORO, cls='ol')
         + el('SIN SEÑAL', 70, 1000, T['volvio'], T['tenia'] - .1, 'blink', cls='vt', st=f'font-size:120px;color:{ROJO};background:#000;padding:0 22px')
         + nr('TENÍA QUE PASAR A', 70, 320, 60, T['tenia'], S1, cls='ol')
         + alturas(T['s226'], T['s57'], S1)
         + pin(T['s226'] + .3, T['pero'], [round(CM[0] + R_PLAN * .70710678, 3), 4.1, round(CM[2] - R_PLAN * .70710678, 3)], '226 KM', 'plan', dx=60, dy=200, ac='#ffffff')
         + pin(T['s57'] + .3, S1, [round(CM[0] + R_REAL * .70710678, 3), 4.1, round(CM[2] + R_REAL * .70710678, 3)], '57 KM', 'real', dx=120, dy=260, ac=ROJO)
         + caja('PERO PASÓ A 57', 70, 1010, T['pero'] + .2, S1, fx='flip', cls='rojo tt', st='font-size:64px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['detras'] - .2, T['tenia'] - .25), **KW)


def p3():
    S0, S1 = REW0, FF0; A.nueva(S0)
    b = (tt('1999', 70, 320, 200, T['y1999'] - .05, S1, color=ORO, cls='ol')
         + nr('ESTO OCURRIÓ EN', 70, 540, 56, REW1, S1, cls='ol')
         + tt('MARS CLIMATE<br>ORBITER', 70, 620, 100, T['mars'], S1, cls='ol', st='line-height:1')
         + caja('NASA', 70, 1010, T['nasa'] - .1, S1, fx='flip', cls='tt', st=f'font-size:72px;--c1:#2445c9;--c2:#0b1f78')
         + pin(T['mars'] + .4, S1, PAD, 'DELTA II', 'despegue', dx=140, dy=-60, ac=ORO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(REW1 - .05), **KW)


def p4():
    S0, S1 = FF0, T['osea'] - .35; A.nueva(S0)
    b = (nr('UN SOFTWARE DE', 70, 320, 58, T['software'], S1, cls='ol')
         + tt('LOCKHEED MARTIN', 70, 390, 86, T['lockheed'], S1, color=ORO, cls='ol')
         + pin(T['lockheed'] + .3, S1, LM, 'LOCKHEED MARTIN', 'programa de tierra', dx=-200, dy=230, ac=ORO)
         + caja('IMPULSO EN LIBRAS', 70, 540, T['libras2'] - .2, S1, fx='flip', cls='rojo tt', st='font-size:58px')
         + pin(T['nasa2'] + .1, S1, JPL, 'NASA', 'lo espera en newtons', dx=40, dy=-150, ac=CIAN)
         + caja('LA NASA: NEWTONS', 70, 660, T['newtons2'] - .1, S1, fx='flip', cls='tt', st=f'font-size:58px;--c1:#2445c9;--c2:#0b1f78')
         + vt('ENVIADO: 1 lbf·s<br>USADO:&nbsp;&nbsp; 1 N·s', 70, 1060, 62, T['impulso'], S1, color='#fff', r=40, st='background:rgba(0,0,0,.78);padding:12px 22px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(FF1 - .05), **KW)


def p5():
    S0, S1 = T['osea'] - .35, T['peor'] - .4; A.nueva(S0)
    b = (nr('O SEA, CADA DATO VENÍA', 70, 320, 60, T['osea'], S1, cls='ol')
         + tt('4½ VECES', 70, 400, 150, T['cuatro'] - .05, S1, color=ORO, cls='ol')
         + tt('MÁS CHICO', 70, 560, 110, T['chico'] - .05, S1, color=ROJO, cls='ol')
         + vt('1 lbf·s = 4.45 N·s', 70, 1010, 70, T['chico'] + .4, S1, color='#fff', r=30, st='background:rgba(0,0,0,.78);padding:8px 20px')
         + pin(T['cuatro'], S1, P(38.8, 6.5, 1.6), 'LIBRAS', 'lo real', dx=-300, dy=260, ac=ROJO)
         + pin(T['dato'] + .6, S1, P(41.2, 6.5, 2.4), 'NEWTONS', 'lo que creían', dx=80, dy=330, ac=CIAN))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['osea'] - .3), **KW)


def p6():
    S0, S1 = T['peor'] - .4, T['ojo'] - .3; A.nueva(S0)
    b = (tt('Y LO PEOR…', 70, 320, 110, T['peor'] - .1, PAU0, color=ORO, cls='ol')
         + num([[T['dos'], 0], [T['dos'] + .02, 2, .4]], 70, 450, 180, T['dos'], PAU0, f='i', cls='tt ca ol')
         + nr('NAVEGANTES', 260, 500, 80, T['navegantes'], PAU0, cls='ol')
         + caja('NOTARON ALGO RARO', 70, 660, T['notado'] - .1, PAU0, fx='flip', cls='tt', st='font-size:60px')
         + pin(T['navegantes'] + .2, PAU0, P(51.4, 2.4, 2.2), '¿Y ESTO?', 'navegación', dx=-120, dy=-300, ac=ORO)
         + tt('DESCARTADAS', 70, 320, 120, T['descartaron'], S1, color=ROJO, cls='ol')
         + nr('SUS DUDAS', 70, 460, 70, T['dudas'], S1, cls='ol')
         + el('❚❚ SUS DUDAS', 70, 1010, PAU0 + .05, PAU1, 'blink', cls='vt amb', st='font-size:84px;background:#000;padding:0 18px')
         + caja('NO LLENARON BIEN<br>UN FORMULARIO', 70, 1000, T['formulario'] - .3, S1, fx='flip', cls='rojo tt', st='font-size:58px;line-height:1.04')
         + pin(T['formulario'], S1, P(55.2, 3.3, 1.9), 'FORMULARIO', 'de solicitud', dx=-420, dy=-240, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['peor'] - .35, PAU1 - .05), **KW)


def p7():
    S0, S1 = T['ojo'] - .3, T['asi'] - .25; A.nueva(S0)
    b = (tt('OJO', 70, 320, 150, T['ojo'], S1, color=ORO, cls='ol')
         + nr('LA NASA NO CULPÓ SOLO A LOCKHEED', 70, 490, 54, T['culpo'], S1, cls='ol', w=940)
         + pin(T['lockheed2'] + .2, S1, LM, 'LOCKHEED', 'libras', dx=-160, dy=-260, ac=ORO)
         + pin(T['tampoco'] + .1, S1, JPL, 'NASA', 'tampoco probó', dx=60, dy=-170, ac=ROJO)
         + vt('[✗] PRUEBAS', 70, 1000, 84, T['pruebas'] - .1, S1, color=ROJO, r=40, st='background:rgba(0,0,0,.82);padding:8px 20px')
         + caja('LO HABRÍAN DETECTADO', 70, 1120, T['detectado'] - .2, S1, fx='flip', cls='tt', st='font-size:54px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['ojo'] - .25), **KW)


def p8():
    S0, S1 = T['asi'] - .25, FIN; A.nueva(S0)
    b = (leccion(T['asi'], T['ponlas'] - .3, '¿TU CÓDIGO RECIBE DATOS DE OTRO SISTEMA?')
         + caja('LAS UNIDADES SON<br>PARTE DEL CONTRATO', 70, 1000, T['unidades2'] - .1, T['ponlas'] - .3, fx='flip', cls='oro tt', st='font-size:60px;line-height:1.04;color:#2a1600')
         + leccion(T['ponlas'] - .25, CARD, 'PONLAS EN EL NOMBRE O EN EL TIPO', fx='cut')
         + vt('impulso_lbf_s = 1.0<br>impulso_n_s = Newtons(…)', 70, 1000, 60, T['nombres'] - .1, T['hecho'] - .95, color='#7fe0a0', r=45, st='background:rgba(0,0,0,.8);padding:14px 22px')
         + pin(T['ponlas'] + .1, CARD, P(40, -2, 3.5), 'VALIDA UNIDAD', 'antes de usarla', dx=60, dy=-200, ac='#7fe0a0')
         + caja('NO LO DES POR HECHO', 70, 1010, T['hecho'] - .9, CARD, fx='pop', cls='rojo tt', st='font-size:70px')
         + A.tarjeta_final(CARD, 2, 'MARS CLIMATE ORBITER'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['ponlas'] - .3, CARD - .05), sale=False, **KW)


PAGINAS = [('p1-gancho', 0.0, T['sonda2'] - .3, p1), ('p2-orbita', T['sonda2'] - .3, REW0, p2), ('p3-1999', REW0, FF0, p3),
           ('p4-libras', FF0, T['osea'] - .35, p4), ('p5-veces', T['osea'] - .35, T['peor'] - .4, p5),
           ('p6-formulario', T['peor'] - .4, T['ojo'] - .3, p6), ('p7-pruebas', T['ojo'] - .3, T['asi'] - .25, p7),
           ('p8-leccion', T['asi'] - .25, FIN, p8)]

if __name__ == '__main__':
    A.escribe(PAGINAS, FIN, ocultar=[(CARD, FIN + 1)])
