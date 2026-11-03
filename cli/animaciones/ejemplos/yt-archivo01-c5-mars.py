"""YouTube · Archivo #01 «5 errores de programación» · capítulo Nº5: Mars Climate Orbiter (29.4–167.5 s).
Estilo VHS + Maqueta horizontal (archivo_largo.py). Diorama con dos mesas: la Tierra (plataforma de lanzamiento, edificios
de Lockheed Martin y NASA unidos por un cable de datos, báscula libras/newtons, sala de navegación) y una mesa de «espacio»
oscura con la Tierra, la trayectoria de 9 meses y Marte con sus órbitas (plan 226 km, límite 80 km, real 57 km).
La cinta: abre en SEP. 23 1999, REW al lanzamiento (DIC. 11 1998), FF los 9 meses, PAUSE cuando se pierde la señal,
● REC en la lección y FF al siguiente capítulo (adelanto del Pentium).
Piezas 3D propias: cli/animaciones/maqueta_piezas/c5-mars.js.
Uso: python3 cli/animaciones/ejemplos/yt-archivo01-c5-mars.py [c5-01 c5-02 …]
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import archivo_largo as A
from archivo_largo import el, tt, nr, vt, num, caja, pin, cintillo, leccion, perdidas, capitulo, W, ROJO, ORO, CIAN, AMBAR

CAP, S_INI, S_FIN = 'c5-mars', 29.4, 167.5
T = dict(diciembre=W('diciembre', 32), lanza=W('lanza', 35), mars=W('mars', 36), estudiar=W('estudiar', 38), viaja=W('viaja', 41),
         bien=W('bien', 42.5), d23=W('23', 44), clave=W('clave', 47), encender=W('encender', 49), orbita=W('orbita', 52),
         detras=W('detras', 55), pierde=W('pierde', 57), planeado=W('planeado', 59), pero=W('pero', 60), s49=W('49', 61),
         nunca=W('nunca', 65), aparecer=W('aparecer', 66), quepaso=W('que', 67.5), programa=W('programa', 68), luke=W('luke', 70),
         empuje=W('empuje', 72), ingles=W('ingles', 74.5), libras=W('libras', 76), nasa2=W('nasa', 78), metrico=W('metrico', 81),
         newtons=W('newtons', 83), nadie=W('nadie', 84), numero=W('numero', 86), usaba=W('usaba', 88), creia=W('creia', 90),
         cuatro=W('4', 93), menos=W('menos', 94.5), s226=W('226', 99), posteriores=W('posteriores', 104), s57=W('57', 106),
         s80=W('80', 108), destruyo=W('destruyo', 111), duele=W('duele', 115), dos=W('dos', 117), navegacion=W('navegacion', 119),
         cuadraba=W('cuadraba', 120.5), descartaron=W('descartaron', 123), formulario=W('formulario', 126), reconocio=W('reconocio', 127.5),
         lukehead=W('lukehead', 130), pruebas=W('pruebas', 133), revisiones=W('revisiones', 134), costo=W('costo', 139), m327=W('327', 139.5),
         asi=W('asi', 142.5), ponle=W('ponle', 149), variable=W('variable', 151), validalo=W('validalo', 153), alguien=W('alguien', 155),
         esto=W('esto', 156.8), mandes=W('mandes', 158), absurda=W('absurda', 162), procesador=W('procesador', 164), dividir=W('dividir', 165))
T['card1'] = 32.75   # fin de la tarjeta de capítulo


def P(s, f, y=0.0):
    r = .70710678
    return [round((s + f) * r, 3), y, round((f - s) * r, 3)]


MUNDO = r"""
const {caja,cil,cono,bola,grupo,letrero,persona,cuarto,cable,avanza,crece,hunde,vive,brota,cae,oscila,k,eo,eio,eb,h,mat,brillo,sombra}=M;
const T=__T__;
// ---------------- piso y mesas
add5(caja(120,.4,120,'#ddd6c8',0,-.4,0));
const mesa=en5(grupo(0,0,0,caja(40,.7,34,'#1b2140'),caja(40.3,.1,34.3,'#2e365e',0,.7,0)),38,-4);mesa.rotation.y=Math.PI/4;add5(mesa);
const fondo=en5(grupo(0,0,0,caja(40,16,.5,'#141a36')),38,-21.2);fondo.rotation.y=Math.PI/4;add5(fondo);
const estrellas=[...Array(70)].map((_,i)=>{const e=new THREE.Mesh(new THREE.BoxGeometry(.09,.09,.09),brillo('#fff7e0',1.2+h(i)*1.4));
  en5(e,19+h(i+3)*38,-19+h(i+7)*30,1.2+h(i+11)*8);M.scene.add(e);return e});
const est2=[...Array(60)].map((_,i)=>{const e=new THREE.Mesh(new THREE.BoxGeometry(.12,.12,.04),brillo('#fff7e0',1+h(i+40)*1.6));en5(e,18.5+h(i+50)*39,-20.9,1+h(i+70)*14.5);e.rotation.y=Math.PI/4;M.scene.add(e);return e});
// ---------------- plataforma de lanzamiento
const pad=en5(grupo(0,0,0,caja(3.2,.5,3.2,'#c7c0b3'),caja(.5,6.2,.5,'#d9483b',1.25,.5,-1.25),caja(1.1,.18,.18,'#d9483b',.8,4.6,-1.25)),-5,1);add5(pad);
const cohete=en5(delta5(),-5,1,.5);add5(cohete);
const llama=cono(.45,1.6,'#ff8a2a',0,0,0,10);llama.material=brillo('#ff8a2a',2.4);llama.rotation.x=Math.PI;M.scene.add(llama);
const humo=[...Array(6)].map((_,i)=>{const b=bola(.8,'#e4dfd6',0,0,0,1);M.scene.add(b);b.visible=false;return b});
// ---------------- Lockheed Martin y NASA unidos por el cable de datos
const lm=en5(edificio5('LOCKHEED MARTIN','#ece7dd',3.4,2.4,2.4),2,-2);lm.rotation.y=Math.PI/4;add5(lm);
const jpl=en5(edificio5('NASA · JPL','#e3e9ef',3.4,2.4,2.4,'#f6f3ec','#1f3f8f'),9.5,-2);jpl.rotation.y=Math.PI/4;add5(jpl);
const cab=cable([P5(3.9,-2,1.2),P5(5.2,-2,2.6),P5(6.6,-2,2.8),P5(7.8,-2,1.2)],.07,'#2f3237');add5(cab);
const paq=[0,1,2].map(i=>{const g=grupo(0,0,0,letrero('lbf·s',{w:.95,h:.42,bg:'#ffcf3a',fg:'#2a1600',grosor:.2}));g.userData.s=1;add5(g);g.visible=false;return g});
const conv=en5(grupo(0,0,0,letrero('CONVERSIÓN\n— vacía —',{w:1.6,h:.8,bg:'#f6f3ec',fg:'#d9483b',grosor:.06,marco:'#d9483b'})),5.9,-1.2,.2);conv.rotation.y=Math.PI/4;conv.userData.s=1;add5(conv);
const valida=en5(grupo(0,0,0,caja(.22,2.4,.22,'#3fa463',-1,0,0),caja(.22,2.4,.22,'#3fa463',1,0,0),caja(2.4,.3,.3,'#3fa463',0,2.4,0)),6,-2);
const vl=letrero('VALIDA UNIDAD ✓',{w:2.6,h:.5,bg:'#1f6b3d',fg:'#f6f3ec',grosor:.08});vl.position.y=2.75;valida.add(vl);valida.rotation.y=-Math.PI/4;add5(valida);
// ---------------- báscula: libras contra newtons
const bas=bascula5();en5(bas.g,15,2);bas.g.rotation.y=Math.PI/4;add5(bas.g);
const lbf=pesa5(1.15,'1 lbf·s','#d9483b');lbf.position.y=-1.04;bas.izq.add(lbf);
const nw=pesa5(.5,'1 N·s','#2f57c9');nw.position.y=-1.04;bas.der.add(nw);
// ---------------- sala de navegación
const sala=en5(cuarto(0,0,6,4.2,2.2),5.5,7.2);sala.rotation.y=Math.PI/4;add5(sala);
const des=[[-1.6,-.6],[.2,-.6],[-1.6,1.1],[.2,1.1]].map(([x,z],i)=>{const d=escritorio5(i<2?'#f0d9a8':'#e8e2d6');d.position.set(x,.16,z);sala.add(d);return d});
const dudas=[0,1].map(i=>{const b=burbuja5('?','#ffcf3a');b.position.set(des[i].position.x,1.9,des[i].position.z);sala.add(b);b.visible=false;return b});
const form=formulario5();form.position.set(2.2,.16,.2);form.rotation.y=-.3;sala.add(form);
const alerta=burbuja5('!','#d9483b','#f6f3ec');alerta.position.set(des[0].position.x,1.9,des[0].position.z);sala.add(alerta);alerta.visible=false;
const ok=burbuja5('✓','#3fa463','#f6f3ec');ok.position.set(des[0].position.x,1.9,des[0].position.z);sala.add(ok);ok.visible=false;
// ---------------- espacio: Tierra, trayectoria, Marte y órbitas
const tierra=en5(grupo(0,0,0,cil(.25,.9,'#8e939b',0,0,0,8),bola(1.2,'#3d7cc9',0,2.1,0,2),bola(.5,'#69a35a',.55,2.6,.5,1),bola(.4,'#69a35a',-.5,1.6,.7,1)),27,1,.7);add5(tierra);
const CM=P5(38,0,4.1);
const marte=grupo(CM[0],0,CM[2],cil(.55,3.1-.0,'#8e939b',0,.7,0,10),bola(3,'#c8643a',0,4.1,0,2));
{const cap=bola(1.25,'#f3eee6',0,6.55,0,1);cap.scale.y=.35;marte.add(cap)}
add5(marte);
const K=.007,rPlan=3+226*K,rLim=3+80*K,rReal=3+57*K;
const A0=[CM[0]+Math.cos(Math.PI*.25)*rPlan,CM[1],CM[2]+Math.sin(Math.PI*.25)*rPlan];   // inicio de la órbita (frente)
const RP=[P5(27,1,3.4),P5(30.5,-1.4,6.6),P5(34.5,-1.2,7.6),[A0[0],A0[1]+1.8,A0[2]]];
const ruta=new THREE.CatmullRomCurve3(RP.map(p=>new THREE.Vector3(...p)));
const tray=cable(RP,.035,'#9fb3d9');tray.material.emissive.set('#9fb3d9');tray.material.emissiveIntensity=.5;M.scene.add(tray);
const orb=r=>{const a=anillo5(r,'#fff'),g=grupo(CM[0],CM[1],CM[2],a);M.scene.add(g);g.userData.s=1;return g};
const oPlan=orb(rPlan);
const oLim=grupo(CM[0],CM[1],CM[2],anillo5(rLim,'#ffb23a',.04));oLim.userData.s=1;M.scene.add(oLim);
const oReal=grupo(CM[0],CM[1],CM[2],anillo5(rReal,'#ff3347',.05));oReal.userData.s=1;M.scene.add(oReal);
const atm=new THREE.Mesh(new THREE.SphereGeometry(rLim,32,20),new THREE.MeshStandardMaterial({color:'#ffb27a',emissive:'#ff7a3a',emissiveIntensity:.25,transparent:true,opacity:.22,depthWrite:false}));
atm.position.set(...CM);M.scene.add(atm);
const sonda=sondaMCO();M.scene.add(sonda);
const fuego=bola(1,'#ff8a2a',0,0,0,1);fuego.material=brillo('#ff5a1a',1.1);fuego.material.depthTest=false;fuego.renderOrder=20;M.scene.add(fuego);fuego.visible=false;
const motor=cono(.22,.9,'#ffb23a',0,0,0,8);motor.material=brillo('#ffb23a',2.6);M.scene.add(motor);motor.visible=false;
const restos=[...Array(8)].map((_,i)=>{const r=caja(.14+h(i)*.18,.08,.14,i%2?'#d9bf6a':'#2c4a7a');M.scene.add(r);r.visible=false;return r});
// ---------------- adelanto: el chip del siguiente capítulo
const ped=en5(grupo(0,0,0,caja(3,.8,3,'#ece7dd'),caja(3.2,.12,3.2,'#c9c0b0',0,.8,0)),62,0);ped.userData.s=1;add5(ped);
const chip=en5(chip5(),62,0,.92);add5(chip);

const C=(s,f,Z,o={})=>{const [x,,z]=P5(s,f);return {x,y:o.y??1.4,z,Z,az:45,el:o.el??30}};
M.camara([[0,C(-5,1,4.2,{y:2.6})],
 [T.lanza-.1,C(-5,1,5.6,{y:7.2,el:26}),2.6],
 [T.estudiar-.5,C(32.6,-.4,6.2,{y:4.2}),1.4],
 [T.d23-.25,C(37.4,.6,5.4,{y:4.6}),1.0],
 [T.encender-.2,{x:A0[0]-1.2,y:4.8,z:A0[2]+.2,Z:4.4,az:45,el:30},1.0],
 [T.orbita+.4,C(38,.4,5.4,{y:4.3}),1.4],
 [T.quepaso+.1,C(3.6,-2,4.0,{y:1.6}),1.4],
 [T.nasa2-.4,C(6,-2,4.8,{y:1.6}),1.0],
 [T.nadie-.2,C(5.9,-1.6,3.2,{y:1.8}),.9],
 [T.creia-.4,C(15,2,3.6,{y:1.8}),1.2],
 [T.s226-.8,C(35.4,0,5.8,{y:4.2}),1.4],
 [T.posteriores-.2,C(35.8,0,4.8,{y:4.1}),1.0],
 [T.duele-.5,C(5.5,7.2,3.8,{y:1.4,el:32}),1.4],
 [T.descartaron-.3,C(6.3,7.2,2.7,{y:1.2,el:32}),.9],
 [T.reconocio-.2,C(5,1.6,6.2,{y:1.6}),1.2],
 [T.costo-.4,C(22,-1,11.5,{y:3}),1.4],
 [T.ponle-.3,C(5.9,-1.8,4.4,{y:1.6}),1.2],
 [T.alguien-.4,C(5.5,7.2,3.4,{y:1.4,el:32}),1.1],
 [T.absurda,C(59.2,0,3.6,{y:1.4}),2.2]]);

const pos=(o,p)=>o.position.set(p[0],p[1],p[2]);
return t=>{
  // lanzamiento
  vive(pad,t,-1,T.quepaso);const pl=k(t,T.lanza,3.2);cohete.position.y=.5+eio(pl)*pl*16;cohete.visible=pl<1;
  const [cx,,cz]=P5(-5,1);llama.visible=t>=T.lanza&&pl<1;llama.position.set(cx,cohete.position.y+.05,cz);llama.scale.set(1,1+Math.sin(t*40)*.2,1);
  humo.forEach((b,i)=>{const d=t-T.lanza-.12*i;b.visible=d>0&&d<6;if(!b.visible)return;b.position.set(cx+(h(i)-.5)*3*Math.min(1,d),.4+d*.2,cz+(h(i+5)-.5)*3*Math.min(1,d));b.scale.setScalar(Math.min(1.5,.4+d*.6))});
  // la trayectoria se dibuja en FF (9 meses)
  avanza(tray,eio(k(t,T.viaja,1.7)));tray.visible=tray.visible&&t<T.d23-.2;brota(tierra,t,T.estudiar-.6);
  // sonda: ruta → aproximación → órbita (se pierde detrás) → reaparece en la ruta real y se quema
  let sv=false;
  if(t>=T.estudiar-.3&&t<T.viaja+1.75){sv=true;pos(sonda,ruta.getPoint(eio(k(t,T.viaja,1.7))).toArray())}
  else if(t>=T.viaja+1.75&&t<T.orbita){sv=true;sonda.position.set(A0[0],A0[1]+1.8*(1-eio(k(t,T.encender,T.orbita-T.encender))),A0[2])}
  else if(t>=T.orbita&&t<T.pierde){sv=true;const a=Math.PI*.25+eio(k(t,T.orbita,T.pierde-T.orbita))*Math.PI*.98;sonda.position.set(CM[0]+Math.cos(a)*rPlan,CM[1],CM[2]+Math.sin(a)*rPlan)}
  else if(t>=T.posteriores&&t<T.destruyo+.15){sv=true;const a=-Math.PI*.15+k(t,T.posteriores,T.destruyo-T.posteriores)*Math.PI*.38;sonda.position.set(CM[0]+Math.cos(a)*rReal,CM[1],CM[2]+Math.sin(a)*rReal)}
  sonda.visible=sv&&!(t>=T.nunca-.5&&t<T.posteriores);sonda.rotation.y=t*.3;
  motor.visible=t>=T.encender&&t<T.orbita+1.2;if(motor.visible){motor.position.set(sonda.position.x,sonda.position.y+.35,sonda.position.z);motor.scale.set(1,1+Math.sin(t*30)*.25,1)}
  // órbitas: plan (blanca), real (roja) y límite + atmósfera (ámbar)
  oPlan.visible=t>=T.orbita;if(oPlan.visible)brota(oPlan,t,T.orbita,.6);
  oReal.visible=t>=T.s57-.1;if(oReal.visible)brota(oReal,t,T.s57-.1,.6);
  oLim.visible=t>=T.s80-.1;if(oLim.visible)brota(oLim,t,T.s80-.1,.6);
  atm.visible=t>=T.s80-.1;atm.material.opacity=.22*k(t,T.s80-.1,.6)+(t>=T.destruyo?.12*Math.max(0,Math.sin((t-T.destruyo)*8)):0);
  // se quema en la atmósfera
  const pf=k(t,T.destruyo,1.1),aD=Math.PI*.23,sp=new THREE.Vector3(CM[0]+Math.cos(aD)*rReal,CM[1],CM[2]+Math.sin(aD)*rReal);  // punto fijo: no depende del cuadro anterior
  fuego.visible=t>=T.destruyo&&pf<1;fuego.position.copy(sp);fuego.scale.setScalar(.25+eo(pf)*2.0*(1-pf*.45));
  restos.forEach((r,i)=>{const d=t-T.destruyo-.15;r.visible=d>0&&d<3;if(!r.visible)return;const a=i/8*6.28;r.position.set(sp.x+Math.cos(a)*d*.9,sp.y-d*.5+Math.sin(a)*d*.4,sp.z+Math.sin(a)*d*.9);r.rotation.set(d*6+i,d*4,d*3)});
  // edificios, cable y paquetes en libras
  vive(lm,t,T.luke-.25);vive(jpl,t,T.nasa2-.1);
  avanza(cab,eio(k(t,T.nasa2+.2,1.0)));
  const pk=t>=T.nasa2+1.2&&t<T.creia+.5||t>=T.ponle-.3&&t<T.alguien;
  paq.forEach((g,i)=>{g.visible=pk;if(!pk)return;const u=((t-T.nasa2)/2.4+i/3)%1;const p=cab.userData.curva.getPoint(u);g.position.set(p.x,p.y+.18,p.z);g.rotation.y=Math.PI/4;
    const vale=t>=T.validalo&&u>.5;g.children[0].material[4].color.set(vale?'#7fe0a0':'#fff');g.scale.setScalar(1)});
  conv.visible=t>=T.nadie&&t<T.ponle-.3;if(conv.visible){brota(conv,t,T.nadie,.4);conv.position.y=.2+Math.sin(t*3)*.05}
  vive(valida,t,T.validalo-.15);
  // báscula: la pesa en libras pesa ×4.45
  crece(bas.g,t,T.creia-.6);bas.ang(eb(k(t,T.cuatro-.3,.8))*.22);
  // sala de navegación
  vive(sala,t,T.duele-.6);dudas.forEach((b,i)=>{b.visible=t>=T.cuadraba-.6+i*.15&&t<T.descartaron;if(b.visible){brota(b,t,T.cuadraba-.6+i*.15);b.rotation.y=Math.sin(t*2+i)*.2}});
  form.visible=t>=T.descartaron-.2&&t<T.mandes;if(form.visible){cae(form,t,T.descartaron-.2,.16,3);if(t>=T.mandes-.4)hunde(form,t,T.mandes-.4)}
  alerta.visible=t>=T.esto-.2&&t<T.mandes+.2;if(alerta.visible){brota(alerta,t,T.esto-.2);alerta.rotation.y=Math.sin(t*3)*.25}
  ok.visible=t>=T.mandes+.2;if(ok.visible)brota(ok,t,T.mandes+.2);
  // adelanto
  vive(ped,t,T.absurda+.3);vive(chip,t,T.procesador-.3);chip.rotation.y=t*.6;
  // la luz baja cuando se pierde la señal
  M.luz(1-.35*k(t,T.nunca,.4)*(1-k(t,T.quepaso,.4)));
};
""".replace('__T__', json.dumps(T))

MODOS = [(S_INI, 'PLAY'), (T['diciembre'] - .1, 'REW'), (T['diciembre'] + .9, 'PLAY'), (T['viaja'], 'FF'), (T['bien'], 'PLAY'),
         (T['nunca'], 'PAUSE'), (T['quepaso'] - .05, 'PLAY'), (T['asi'] - .1, 'REC'), (T['absurda'], 'FF')]
FECHAS = [(S_INI, 'SEP. 23 1999'), (T['diciembre'] + .2, 'DIC. 11 1998'), (T['viaja'] + .4, '... 1999'), (T['d23'], 'SEP. 23 1999')]
WARPS = [(T['nunca'], T['quepaso'] - .05, 'pausa')]
KW = dict(cap=CAP, modos=MODOS, fechas=FECHAS, warps=WARPS)
GL = lambda *ts: [(t, .28, .6) for t in ts]
PER = A.ACUM[CAP]
MARC = lambda i, o=None: perdidas([[T['m327'], PER[0]], [T['m327'] + .05, PER[1], 1.4]], i, o)

# coordenadas 3D para las etiquetas
LM, JPL, BAS, MAR = P(2, -2, 2.6), P(9.5, -2, 2.6), P(15, 2, 2.8), P(31, 0, 7.2)
SALA = P(5.5, 7.2, 2.2)
CM = P(38, 0, 4.1)
RPLAN = 3 + 226 * .007
A0 = [round(CM[0] + RPLAN * .70710678, 3), 4.1, round(CM[2] + RPLAN * .70710678, 3)]
DERECHA = lambda r: [round(CM[0] + r * .70710678, 3), 4.1, round(CM[2] - r * .70710678, 3)]
FRENTE = lambda r, giro=0.0: [round(CM[0] + r * .70710678 * (1 - giro), 3), 4.1, round(CM[2] + r * .70710678 * (1 + giro), 3)]


def alt_tabla(t_plan, t_57, t_80, o):
    """Barras de altitud: plan 226, real 57, límite 80 (proporcionales)."""
    fila = lambda nom, km, col, t, sub: el(
        f'<div class="nr" style="font-size:30px;color:{col}">{nom}</div>'
        f'<div style="display:flex;align-items:center;gap:18px"><div data-pr=\'{json.dumps([[t, 0], [round(t + .02, 2), 1, 0.6]])}\' style="height:34px;width:{km * 3.4:.0f}px;'
        f'background:{col};box-shadow:0 4px 0 rgba(0,0,0,.45)"></div><span class="vt" style="font-size:58px;color:#fff;white-space:nowrap">{km} km</span></div>'
        f'<div class="vt" style="font-size:30px;color:#cfd6ff">{sub}</div>', 70, 0, t, o, 'wipe', .3, w=1200)
    return (fila('PLAN', 226, '#ffffff', t_plan, 'altura sobre la superficie').replace('top:0px', 'top:260px')
            + fila('REAL', 57, ROJO, t_57, 'según los cálculos posteriores').replace('top:0px', 'top:440px')
            + fila('LÍMITE', 80, AMBAR, t_80, 'por debajo, no aguanta').replace('top:0px', 'top:620px'))


def p01():
    S0, S1 = S_INI, 42.0; A.nueva(S0)
    b = (capitulo(S_INI, T['card1'], 5, 'La sonda que se perdió por pulgadas', 'NASA · 1999')
         + tt('DIC. 1998', 60, 180, 110, T['diciembre'] + .2, T['viaja'] - .1, color=ORO, cls='ol')
         + nr('LA NASA LANZA', 66, 310, 56, T['lanza'] - .1, T['viaja'] - .1, cls='ol')
         + tt('MARS CLIMATE<br>ORBITER', 60, 380, 104, T['mars'], T['viaja'] - .1, cls='ol', st='line-height:1')
         + cintillo('MISIÓN', 'UNA SONDA PARA ESTUDIAR EL CLIMA DE MARTE', T['estudiar'] - .1, T['viaja'] - .1)
         + pin(T['estudiar'] + .3, T['viaja'] - .1, P(27, 1, 3.4), 'TIERRA', 'salida', dx=230, dy=-20, ac=CIAN))
    return A.pagina(S0, S1, b, MUNDO, glitches=A.g_capitulo(S_INI, T['card1']) + GL(T['estudiar'] - .55), **KW)


def p02():
    S0, S1 = 42.0, 54.9; A.nueva(S0)
    b = (el(f'<div class="vt" style="font-size:40px;color:{ORO}">VIAJE</div><div class="vt" style="font-size:120px;line-height:.9">'
            '9 MESES</div>', 60, 180, S0, T['d23'] - .1, 'cut', w=700)
         + caja('TODO VA BIEN ✓', 64, 360, T['bien'], T['d23'] - .1, fx='flip', cls='tt', st='font-size:52px;--c1:#2f9b55;--c2:#0d5a2a')
         + tt('23 · SEP · 1999', 60, 180, 104, T['d23'], T['encender'] - .1, color=ORO, cls='ol')
         + nr('EL MOMENTO CLAVE', 66, 310, 60, T['clave'] - .2, T['encender'] - .1, cls='ol')
         + tt('ENCENDER MOTORES', 60, 180, 96, T['encender'], S1, cls='ol')
         + cintillo('MANIOBRA', 'QUEDAR EN ÓRBITA ALREDEDOR DE MARTE', T['orbita'] - .2, S1)
         + pin(T['encender'] + .5, T['orbita'] - .2, [A0[0], 5.0, A0[2]], 'SONDA', 'motor encendido', dx=240, dy=-60, ac=AMBAR)
         + pin(T['orbita'] + .3, S1, FRENTE(3 + 226 * .007), 'ÓRBITA PLANEADA', '', dx=200, dy=-90, ac=CIAN))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['d23'] - .3), **KW)


def senal(i, o, cae_t):
    return el(f'<div class="vt" style="font-size:34px;color:{ORO}">SEÑAL · RED DE ESPACIO PROFUNDO</div>'
              f'<div style="width:520px;height:46px;border:3px solid #fff;padding:5px;background:#000;margin-top:8px">'
              f'<div data-pr=\'{json.dumps([[i, 1], [cae_t, 1], [round(cae_t + .02, 2), 0, 0.25]])}\' style="height:100%;width:100%;background:repeating-linear-gradient(90deg,{CIAN} 0 22px,transparent 22px 30px)"></div></div>',
              1330, 300, i, o, 'wipe', .3, w=540)


def p03():
    S0, S1 = 54.9, T['quepaso'] - .05; A.nueva(S0)
    b = (senal(S0, S1, T['pierde'] + .3)
         + tt('DETRÁS DEL PLANETA', 60, 180, 92, T['detras'] - .2, T['pero'] - .1, cls='ol')
         + caja('PIERDE LA SEÑAL · PLANEADO', 64, 310, T['pierde'], T['pero'] - .1, fx='flip', cls='tt', st='font-size:46px')
         + nr('PERO LA SEÑAL SE PIERDE', 66, 180, 58, T['pero'], S1, cls='ol')
         + num([[T['s49'], 0], [T['s49'] + .02, 49, .7]], 56, 250, 230, T['s49'], S1, f='i', suf=' S', color=ROJO, cls='tt ca ol')
         + nr('ANTES DE LO ESPERADO', 66, 500, 58, W('antes', 63) - .05, S1, color=ORO, cls='ol')
         + caja('Y NUNCA VOLVIÓ', 64, 600, T['nunca'], S1, fx='flip', cls='rojo tt', st='font-size:60px')
         + vt('SIN SEÑAL', 1340, 440, 80, T['nunca'] + .2, S1, color=ROJO, fx='blink'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['detras'] - .65), **KW)


def p04():
    S0, S1 = T['quepaso'] - .05, 77.5; A.nueva(S0)
    b = (tt('¿QUÉ PASÓ?', 60, 180, 120, T['quepaso'], T['luke'] - .1, cls='ol')
         + nr('UN PROGRAMA DE TIERRA, HECHO POR', 66, 180, 54, T['programa'], T['empuje'] - .2, cls='ol')
         + tt('LOCKHEED MARTIN', 60, 250, 100, T['luke'], T['empuje'] - .2, color=ORO, cls='ol')
         + pin(T['luke'] + .3, S1, LM, 'LOCKHEED MARTIN', 'programa de tierra', dx=260, dy=-170, ac=ORO)
         + nr('CALCULABA EL EMPUJE EN', 66, 180, 56, T['empuje'], S1, cls='ol')
         + tt('SISTEMA INGLÉS', 60, 250, 96, T['ingles'] - .1, S1, cls='ol')
         + caja('O SEA: LIBRAS', 64, 380, T['libras'] - .1, S1, fx='flip', cls='rojo tt', st='font-size:66px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['quepaso'] + .05), **KW)


def p05():
    S0, S1 = 77.5, T['creia'] - .45; A.nueva(S0)
    b = (nr('Y EL PROGRAMA DE LA NASA LO ESPERABA EN', 66, 180, 54, S0, T['nadie'] - .1, cls='ol', w=1240)
         + tt('SISTEMA MÉTRICO', 60, 250, 96, T['metrico'] - .2, T['nadie'] - .1, cls='ol')
         + caja('O SEA: NEWTONS', 64, 380, T['newtons'] - .1, T['nadie'] - .1, fx='flip', cls='tt', st='font-size:66px')
         + pin(T['nasa2'] + .2, S1, JPL, 'NASA', 'espera newtons', dx=60, dy=-230, ac=CIAN)
         + tt('NADIE CONVIRTIÓ NADA', 60, 180, 92, T['nadie'], S1, color=ROJO, cls='ol')
         + vt('ENVIADO:&nbsp; 1 lbf·s<br>USADO:&nbsp;&nbsp;&nbsp; 1 N·s&nbsp;&nbsp;← TAL CUAL', 66, 300, 64, T['numero'], S1, color='#fff', r=40)
         + cintillo('EL ERROR', 'EL NÚMERO LLEGABA Y SE USABA TAL CUAL', T['usaba'] - .3, S1))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['nasa2'] - .45, T['nadie'] - .25), **KW)


def p06():
    S0, S1 = T['creia'] - .45, T['s226'] - .85; A.nueva(S0)
    b = (nr('LA NASA CREÍA QUE LOS PROPULSORES EMPUJABAN', 66, 180, 50, T['creia'], S1, cls='ol', w=1240)
         + tt('CASI 4½ VECES MENOS', 60, 250, 100, T['cuatro'] - .1, S1, color=ORO, cls='ol')
         + tt('×4.45', 56, 380, 170, T['menos'], S1, color=ROJO, cls='ol')
         + vt('1 lbf·s = 4.45 N·s', 66, 600, 66, T['menos'] + .6, S1, color='#fff', r=30)
         + pin(T['cuatro'], S1, P(15, 2, 2.3), 'LIBRAS', 'lo que mandaban', dx=-260, dy=230, ac=ROJO)
         + pin(T['menos'] + .3, S1, P(17.9, 2, 2.0), 'NEWTONS', 'lo que creían', dx=60, dy=240, ac=CIAN))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['creia'] - .4), **KW)


def p07():
    S0, S1 = T['s226'] - .85, T['duele'] - .55; A.nueva(S0)
    b = (nr('ALTURA AL PASAR POR MARTE', 66, 180, 54, S0, T['destruyo'] - .15, cls='ol')
         + alt_tabla(T['s226'], T['s57'], T['s80'], T['destruyo'] - .15)
         + pin(T['s226'] + .2, T['destruyo'] - .15, DERECHA(3 + 226 * .007), 'PLAN · 226 KM', '', dx=110, dy=-90, ac='#ffffff')
         + pin(T['s57'] + .2, T['destruyo'] - .15, DERECHA(3 + 57 * .007), 'REAL · 57 KM', '', dx=150, dy=110, ac=ROJO)
         + tt('SE DESTRUYÓ', 60, 180, 120, T['destruyo'], S1, color=ROJO, cls='ol')
         + caja('EN LA ATMÓSFERA DE MARTE', 64, 330, W('atmosfera', 112) - .1, S1, fx='flip', cls='rojo tt', st='font-size:56px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['s226'] - .85, T['destruyo'] - .6), **KW)


def p08():
    S0, S1 = T['duele'] - .55, T['reconocio'] - .25; A.nueva(S0)
    b = (tt('LO QUE MÁS DUELE', 60, 180, 110, T['duele'] - .3, T['dos'] - .1, color=ORO, cls='ol')
         + nr('EQUIPO DE NAVEGACIÓN', 66, 180, 56, T['dos'] - .1, S1, cls='ol')
         + tt('2 PERSONAS', 60, 250, 120, T['dos'], T['descartaron'] - .1, cls='ol')
         + caja('NOTARON QUE ALGO NO CUADRABA', 64, 400, T['cuadraba'] - .5, T['descartaron'] - .1, fx='flip', cls='tt', st='font-size:48px')
         + pin(T['cuadraba'] - .3, T['descartaron'] - .1, P(5.5 - 1.6 * .707 + .6 * .707, 7.2 - 1.6 * .707 - .6 * .707, 2.3), '¿Y ESTO?', 'navegación', dx=440, dy=40, ac=ORO)
         + tt('DESCARTADAS', 60, 250, 120, T['descartaron'], S1, color=ROJO, cls='ol')
         + caja('POR NO LLENAR BIEN UN FORMULARIO', 64, 400, T['formulario'] - .7, S1, fx='flip', cls='rojo tt', st='font-size:48px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['duele'] - .55), **KW)


def p09():
    S0, S1 = T['reconocio'] - .25, T['costo'] - .45; A.nueva(S0)
    b = (nr('LA PROPIA NASA RECONOCIÓ:', 66, 180, 56, T['reconocio'], S1, cls='ol')
         + tt('NO FUE SOLO<br>CULPA DE LOCKHEED', 60, 250, 92, T['lukehead'] - .9, S1, cls='ol', st='line-height:1')
         + vt('[✗] PRUEBAS', 66, 480, 76, T['pruebas'] - .1, S1, color=ROJO, r=40, st='background:rgba(0,0,0,.8);padding:8px 18px')
         + vt('[✗] REVISIONES', 66, 590, 76, T['revisiones'] - .1, S1, color=ROJO, r=40, st='background:rgba(0,0,0,.8);padding:8px 18px')
         + pin(T['lukehead'] - .5, S1, LM, 'LOCKHEED', 'libras', dx=40, dy=200, ac=ORO)
         + pin(T['pruebas'], S1, JPL, 'NASA', 'tampoco probó', dx=60, dy=210, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['reconocio'] - .2), **KW)


def p10():
    S0, S1 = T['costo'] - .45, T['ponle'] - .35; A.nueva(S0)
    b = (MARC(T['costo'] - .2)
         + nr('LA MISIÓN COSTÓ', 66, 180, 60, T['costo'], T['asi'] - .15, cls='ol')
         + num([[T['m327'], 0], [T['m327'] + .02, 327, 1.0]], 52, 250, 170, T['m327'], T['asi'] - .15, f='c', pre='$', suf=' MILLONES', color=ROJO, cls='tt ca ol')
         + nr('DE DÓLARES', 66, 440, 58, W('dolares', 141) - .1, T['asi'] - .15, color=ORO, cls='ol')
         + leccion(T['asi'], S1, 'SI TU SISTEMA RECIBE DATOS DE OTRO SISTEMA, NO CONFÍES EN QUE VIENEN EN LA UNIDAD CORRECTA'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['costo'] - .4), **KW)


def p11():
    S0, S1 = T['ponle'] - .35, T['absurda'] - .45; A.nueva(S0)
    b = (MARC(S0)
         + leccion(S0, T['alguien'] - .35, 'PONLE LA UNIDAD AL NOMBRE DE LA VARIABLE…', fx='cut')
         + vt('empuje_lbf_s = 1.0<br>empuje_n_s&nbsp;&nbsp; = empuje_lbf_s * 4.448', 66, 400, 58, T['variable'] - .4, T['alguien'] - .35, color='#7fe0a0', r=45,
              st='background:rgba(0,0,0,.78);padding:14px 22px')
         + caja('O MEJOR: VALÍDALA ✓', 64, 560, T['validalo'] - .2, T['alguien'] - .35, fx='flip', cls='tt', st='font-size:56px;--c1:#2f9b55;--c2:#0d5a2a')
         + pin(T['validalo'], T['alguien'] - .35, P(6, -2, 3.4), 'VALIDA UNIDAD', 'antes de usar el dato', dx=180, dy=-170, ac='#7fe0a0')
         + leccion(T['alguien'] - .3, S1, 'Y SI ALGUIEN DE TU EQUIPO TE DICE «ESTO NO CUADRA»…', fx='cut')
         + caja('NO LO MANDES A LLENAR UN FORMULARIO', 64, 420, T['mandes'] - .35, S1, fx='flip', cls='rojo tt', st='font-size:54px')
         + pin(T['esto'], S1, SALA, '«ESTO NO CUADRA»', 'escúchalo', dx=580, dy=-30, ac=ORO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['alguien'] - .45), **KW)


def p12():
    S0, S1 = T['absurda'] - .45, S_FIN; A.nueva(S0)
    b = (MARC(S0, T['absurda'] + 1.2)
         + nr('SI ESTA TE PARECIÓ ABSURDA…', 66, 180, 60, T['absurda'] - .3, S1, cls='ol')
         + caja('SIGUIENTE CINTA ▶▶', 64, 270, T['absurda'] + .6, S1, fx='flip', cls='oro tt', st='font-size:46px;color:#2a1600')
         + tt('UN PROCESADOR QUE<br>NO SABÍA DIVIDIR', 60, 380, 100, T['procesador'] - .1, S1, cls='ol', st='line-height:1')
         + pin(T['procesador'] + .2, S1, P(62, 0, 1.3), 'Nº 4', 'próximamente', dx=170, dy=150, ac=ORO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['absurda'] - .4), **KW)


PAGINAS = [('c5-01', S_INI, 42.0, p01), ('c5-02', 42.0, 54.9, p02), ('c5-03', 54.9, T['quepaso'] - .05, p03),
           ('c5-04', T['quepaso'] - .05, 77.5, p04), ('c5-05', 77.5, T['creia'] - .45, p05), ('c5-06', T['creia'] - .45, T['s226'] - .85, p06),
           ('c5-07', T['s226'] - .85, T['duele'] - .55, p07), ('c5-08', T['duele'] - .55, T['reconocio'] - .25, p08),
           ('c5-09', T['reconocio'] - .25, T['costo'] - .45, p09), ('c5-10', T['costo'] - .45, T['ponle'] - .35, p10),
           ('c5-11', T['ponle'] - .35, T['absurda'] - .45, p11), ('c5-12', T['absurda'] - .45, S_FIN, p12)]

if __name__ == '__main__':
    A.escribe(CAP, PAGINAS)
