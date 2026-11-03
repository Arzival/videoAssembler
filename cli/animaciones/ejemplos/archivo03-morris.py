"""Archivo #03 · El gusano de Morris (1988) · edición «VHS + Maqueta» vertical (archivo_corto.py).
Diorama: la red de 1988 (8 universidades y centros —MIT, Cornell, Harvard, RAND, Stanford, Berkeley, NASA Ames, Purdue—
con sus terminales, unidas por cables); el gusano viaja por los cables y apila copias sobre cada máquina hasta tumbarla.
Aparte: el cuarto de Morris en Cornell, la ruleta «1 de 7» (14 %), el juzgado y el entorno cerrado de la lección.
La cinta: abre en NOV. 03 1988 con la red caída, ◀◀ REW a NOV. 02 en «Pasó en 1988» (la infección se deshace),
❚❚ PAUSE en «ese por si acaso», ● REC en la lección y STOP/EJECT con la pantalla azul de la serie.
Uso: python3 cli/animaciones/ejemplos/archivo03-morris.py [ids…]   (SOLO_HTML=1 solo escribe los HTML)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import archivo_corto as A
A.configura(3)
from archivo_corto import el, tt, nr, vt, num, caja, pin, cintillo, leccion, urgente, W, ROJO, ORO, CIAN, AMBAR

FIN = 79.2
T = dict(infecto=W('infecto'), m2000=W('2000'), computadoras=W('computadoras'), m15=W('15'), horas=W('horas'),
         porque=W('por', 4.5), desastre=W('desastre'), regla=W('regla'), mismo=W('mismo'), nadie=W('nadie'), enganara=W('enganara'),
         llenaban=W('llenaban'), copias=W('copias'), servian=W('servian'), nada=W('nada'),
         redes=W('redes'), desconectaron=W('desconectaron'), limpiarse=W('limpiarse'), internet=W('internet'), partido=W('partido'), dias=W('dias'),
         paso=W('paso'), y1988=W('1988'), robert=W('robert'), morris=W('morris'), estudiante=W('estudiante', 28), posgrado=W('posgrado'),
         cornell=W('cornell'), amigo=W('amigo'), podia=W('podia'),
         programa=W('programa', 35), gusano=W('gusano'), copia=W('copia'), computadora=W('computadora', 39),
         antes=W('antes', 41), revisaba=W('revisaba'), maquina=W('maquina'), infectada=W('infectada'),
         morris2=W('morris', 46), administradores=W('administradores'), fingiendo=W('fingiendo'), existia=W('existia'), archivo=W('archivo'),
         entonces=W('entonces'), p14=W('14%'), veces=W('veces'), copiaba=W('copiaba'), modos=W('modos'),
         acaso=W('acaso'), tumbo=W('tumbo'), todo=W('todo', 61),
         morris3=W('morris', 62), condena=W('condena'), delito=W('delito'), ley=W('ley'), fraude=W('fraude'), unidos=W('unidos'),
         asi=W('asi', 69), copia2=W('copia', 71), repite=W('repite'), ponle=W('ponle'), limite=W('limite'),
         pruebalo=W('pruebalo'), entorno=W('entorno'), cerrado=W('cerrado'), soltarlo=W('soltarlo'), FIN=FIN)
REW0, REW1 = T['paso'] - .15, T['y1988'] + .35           # ◀◀ la infección se deshace
PAU0, PAU1 = W('ese', 57) - .05, T['tumbo'] - .1         # ❚❚ «ese por si acaso»
CARD = W('soltarlo', fin=True) + .45
T.update(REW0=REW0, REW1=REW1, PAU0=PAU0, PAU1=PAU1)
MODOS = [(0, 'PLAY'), (REW0, 'REW'), (REW1, 'PLAY'), (PAU0, 'PAUSE'), (PAU1, 'PLAY'),
         (T['asi'] - .1, 'REC'), (T['asi'] + .9, 'PLAY'), (CARD - .05, 'STOP'), (CARD + .7, 'EJECT')]
FECHAS = ([(0, 'NOV. 03 1988')] + [(REW0 + k * .1, f'NOV. 0{3 - (k % 2)} 1988') for k in range(7)] + [(REW1, 'NOV. 02 1988')])
RELOJ = [(0, REW0, 15 * 3600, 15 * 3600 + 20 * 60), (REW1, PAU0, 20 * 3600, 23 * 3600 + 40 * 60)]
WARPS = [(REW0, REW1, 'rew', 9), (PAU0, PAU1, 'pausa')]
TICKER = 'ARPANET  ·  2,000 MÁQUINAS · 15 HORAS  ·  CORNELL  ·  MIT  ·  BERKELEY  ·  NASA  ·  GUSANO EN LA RED  ·  ARCHIVO 03  ·  '
KW = dict(ticker_txt=TICKER, modos=MODOS, fechas=FECHAS, reloj=RELOJ, warps=WARPS, ticker_fin=CARD)
GL = lambda *ts: [(t, .28, .6) for t in ts]


def P(s, f, y=0.0):
    r = .70710678
    return [round((s + f) * r, 3), y, round((f - s) * r, 3)]


NODOS = [('MIT', -4, 5), ('CORNELL', 3.5, 9), ('HARVARD', -4.5, -2), ('RAND', 4, 1.5), ('STANFORD', -.5, 13.5),
         ('BERKELEY', 4.5, -7.5), ('NASA AMES', -4, -9.5), ('PURDUE', .5, -14.5)]
ND = {n: P(s, f, 1.6) for n, s, f in NODOS}
DESK, RUEDA, CORTE, CAJA = P(15, 8, 1.8), P(9.5, 1.5, 3.4), P(15, -6, 2.6), P(14, -16, 2.6)

MUNDO = r"""
const {caja,cil,cono,bola,grupo,letrero,persona,cuarto,cable,avanza,crece,hunde,vive,brota,cae,oscila,k,eo,eio,eb,h,mat,brillo,sombra}=M;
const T=__T__,NODOS=__NODOS__;
const R2=Math.SQRT1_2,P5=(s,f,y=0)=>[(s+f)*R2,y,(f-s)*R2];
const en5=(o,s,f,y=0)=>{const [x,yy,z]=P5(s,f,y);o.position.set(x,yy,z);return o};
const add5=(...os)=>{for(const o of os)M.scene.add(sombra(o));return os[0]};
// fase de la historia: A = la red ya caída (gancho), B = 1988 desde el principio (tras el rebobinado)
const B=t=>t>=T.REW0;
// ---------------- piso
add5(caja(220,.4,220,'#ddd6c8',0,-.4,0));
const mesa=en5(grupo(0,0,0,caja(34,.6,40,'#e3ddd0'),caja(34.3,.08,40.3,'#cfc7b8',0,.6,0)),5,-1);mesa.rotation.y=Math.PI/4;add5(mesa);
// ---------------- nodos: mesa + 3 terminales + letrero
const BEIGE='#e6dcc6',VERDE='#59b46e';
const nodos=NODOS.map(([nom,s,f],i)=>{
  const g=en5(grupo(0,0,0,caja(3.2,.35,2.2,'#c9bfae',0,.6,0)),s,f);g.rotation.y=Math.PI/4;
  const pcs=[-1,0,1].map(j=>{const p=grupo(j*1.0,.95,-.2,caja(.72,.55,.62,BEIGE),caja(.6,.08,.3,'#cfc6b0',0,0,.55));
    const sc=new THREE.Mesh(new THREE.BoxGeometry(.52,.36,.02),brillo('#7fd6ff',1.1));sc.position.set(0,.29,.32);p.add(sc);
    const pila=grupo(0,.56,0);p.add(pila);
    const copias=[...Array(9)].map((_,q)=>{const c=caja(.34,.13,.26,q%2?'#4f9c60':VERDE,(h(i*9+j*3+q)-.5)*.1,q*.14,(h(q+i)-.5)*.1);c.rotation.y=(h(q*7+j)-.5)*.6;pila.add(c);c.visible=false;return c});
    g.add(p);return {p,sc,copias,humo:null}});
  const l=letrero(nom,{w:2.4,h:.5,bg:'#22252b',fg:'#f6f3ec',grosor:.06});l.position.set(0,.6,1.12);g.add(l);
  add5(g);return {g,pcs,s,f,nom}});
const POS=nodos.map(n=>P5(n.s,n.f));
// cables (árbol de la red); los marcados con 1 se cortan al «partir» internet
const ARISTAS=[[0,1,0],[0,2,1],[0,3,0],[1,4,0],[1,3,0],[0,4,0],[2,3,1],[2,6,0],[3,5,1],[6,7,0],[5,7,0]];
const cabs=ARISTAS.map(([a,b,c])=>{const A=POS[a],Bp=POS[b],m=[(A[0]+Bp[0])/2,1.0,(A[2]+Bp[2])/2];
  const cb=cable([[A[0],.75,A[2]],m,[Bp[0],.75,Bp[2]]],.07,'#2f3237');add5(cb);
  const x=letrero('✕',{w:.7,h:.7,bg:'#d9483b',fg:'#f6f3ec',grosor:.1});const xg=grupo(m[0],m[1]+.2,m[2],x);xg.rotation.y=Math.PI/4;xg.userData.s=1;add5(xg);xg.visible=false;
  return {cb,a,b,c,xg}});
// tiempos de infección por nodo (BFS desde el MIT)
const tA=[.6,1.6,1.9,2.5,3.0,3.9,3.4,4.6].map(x=>x+T.infecto);
const tB=[0,.5,.9,.7,1.0,1.5,1.4,2.0].map(x=>x+T.copia-.2);
const tB0=T.programa+.1;   // el MIT recibe el gusano en «su programa»
const tInf=(i,t)=>B(t)?(i===0?tB0:tB[i]):tA[i];
// gusanos: uno por arista del árbol (de a → b)
const ARBOL=[[0,1],[0,2],[0,3],[1,4],[3,5],[2,6],[6,7]];
const gusano=()=>{const g=grupo(0,0,0);for(let i=0;i<5;i++){const b=bola(.16-i*.015,i?VERDE:'#2f7a43',0,0,0,1);g.add(b)}M.scene.add(sombra(g));g.visible=false;return g};
const gus=ARBOL.map(()=>gusano());
const ponG=(g,curva,p,dir=1)=>{g.children.forEach((b,i)=>{const q=Math.min(1,Math.max(0,p-i*.035*dir));const v=curva.getPoint(dir>0?q:1-q);b.position.set(v.x,v.y+.14+Math.sin(p*40+i)*.03,v.z)})};
const curvaDe=(a,b)=>{for(const c of cabs){if(c.a===a&&c.b===b)return [c.cb.userData.curva,1];if(c.a===b&&c.b===a)return [c.cb.userData.curva,-1]}};
// humo de máquinas tumbadas
const humos=nodos.map((n,i)=>[0,1,2].map(j=>{const b=bola(.3,'#8d8a85',0,0,0,1);M.scene.add(b);b.visible=false;return b}));
// ---------------- cuarto de Morris en Cornell
const cuartoM=en5(cuarto(0,0,5,4.2,2.4,'#e9e1d2','#cdbfa8'),15,8,.6);cuartoM.rotation.y=Math.PI/4;add5(cuartoM);
const escM=en5(grupo(0,0,0,caja(1.6,.75,.8,'#a8865f'),caja(.7,.55,.6,BEIGE,0,.75,-.1)),15,7.2,.6);escM.rotation.y=Math.PI/4;add5(escM);
const scM=new THREE.Mesh(new THREE.BoxGeometry(.52,.36,.02),brillo('#7fe0a0',1.2));scM.position.set(0,1.03,.21);escM.add(scM);
const morris=en5(persona('#c9d3dc'),15.2,8.4,.6);add5(morris);
const band=en5(grupo(0,0,0,letrero('CORNELL',{w:1.6,h:.5,bg:'#b31b1b',fg:'#f6f3ec',grosor:.04})),13.2,7.6,2.0);band.rotation.y=Math.PI/4;add5(band);
const podre=grupo(0,0,0,letrero('¿PODRÉ?',{w:1.5,h:.55,bg:'#ffcf3a',fg:'#2a1600',grosor:.1}));en5(podre,15.2,8.4,2.1);podre.rotation.y=Math.PI/4;podre.userData.s=1;add5(podre);podre.visible=false;
const disq=en5(grupo(0,0,0,caja(.4,.04,.4,'#22252b'),caja(.2,.05,.12,'#b9bcc2',0,.0,.1)),15.6,7.6,1.38);disq.rotation.y=.3;add5(disq);
// ---------------- la pregunta: ¿infectada? (junto a RAND)
const pregunta=grupo(0,0,0,letrero('¿INFECTADA?',{w:1.9,h:.5,bg:'#f6f3ec',fg:'#22252b',grosor:.08}));pregunta.userData.s=1;pregunta.rotation.y=Math.PI/4;add5(pregunta);pregunta.visible=false;
const si=grupo(0,0,0,letrero('SÍ ✓',{w:1.1,h:.5,bg:'#3f8f5a',fg:'#f6f3ec',grosor:.08}));si.userData.s=1;si.rotation.y=Math.PI/4;add5(si);si.visible=false;
en5(si,4,1.5,2.75);
const admin=en5(persona('#4b6a88'),5.6,3.6,.6);add5(admin);
const falso=grupo(0,0,0,cil(.03,.9,'#6b6f76'),letrero('SÍ (FINGIDO)',{w:1.7,h:.48,bg:'#f6f3ec',fg:'#d9483b',grosor:.05,marco:'#d9483b'}));falso.children[1].position.y=.9;
en5(falso,5.9,3.6,1.1);falso.rotation.y=Math.PI/4;falso.userData.s=1;add5(falso);
// ---------------- ruleta 1 de 7 (14 %)
const rueda=grupo(0,0,0);const disco=grupo(0,0,0);
for(let i=0;i<7;i++){const s=new THREE.Mesh(new THREE.CircleGeometry(1.5,24,i/7*Math.PI*2,Math.PI*2/7),mat(i===0?'#d9483b':(i%2?'#f6f3ec':'#e3ddd0')));disco.add(s);
  const l=new THREE.Mesh(new THREE.BoxGeometry(.04,1.5,.02).translate(0,.75,0),mat('#22252b'));l.rotation.z=-i/7*Math.PI*2;l.position.z=.01;disco.add(l)}
disco.add(cil(.16,.1,'#22252b',0,0,.02,12));disco.children[disco.children.length-1].rotation.x=Math.PI/2;
rueda.add(caja(.3,1.9,.3,'#5a5f68',0,-1.9,-.1),disco,cono(.2,.45,'#22252b',0,1.55,.08,4));rueda.children[2].rotation.z=Math.PI;
const lR=letrero('1 DE 7 ≈ 14 %',{w:2.6,h:.5,bg:'#22252b',fg:'#ffcf3a',grosor:.06});lR.position.set(0,-2.6,.12);rueda.add(lR);
en5(rueda,9.5,1.5,2.5);rueda.rotation.y=Math.PI/4;rueda.userData.s=1;add5(rueda);
// ---------------- juzgado
const corte=en5(grupo(0,0,0,caja(5.6,.3,4,'#b9a68a'),caja(3.4,1.4,1,'#7a5c3e',0,.3,-1),caja(3.6,.12,1.2,'#5e4630',0,1.7,-1)),15,-6,.6);corte.rotation.y=Math.PI/4;add5(corte);
const juez=persona('#22252b');juez.position.set(0,1.0,-1.8);juez.scale.setScalar(1.25);corte.add(juez);
const mazo=grupo(.9,1.82,-.9);const mz=grupo(0,0,0,cil(.035,.5,'#5e4630',0,0,0,6),cil(.1,.32,'#4a3626',0,.5,0,10));mz.children[1].rotation.z=Math.PI/2;mz.children[1].position.set(-.16,.5,0);mazo.add(mz);corte.add(mazo);
const acusado=persona('#c9d3dc');acusado.position.set(0,.3,1.2);corte.add(acusado);
const culpable=grupo(0,0,0,letrero('CULPABLE',{w:2.6,h:.6,bg:'#d9483b',fg:'#f6f3ec',grosor:.1}));culpable.position.set(0,2.4,-1);culpable.userData.s=1;corte.add(culpable);culpable.visible=false;
const ley=grupo(0,0,0,letrero('LEY DE FRAUDE\nINFORMÁTICO · 1986',{w:2.4,h:.9,bg:'#f6f3ec',fg:'#22252b',grosor:.06,marco:'#22252b'}));ley.position.set(-2.2,.3,.6);ley.rotation.x=-.5;ley.userData.s=1;corte.add(ley);ley.visible=false;
// ---------------- entorno cerrado (la lección)
const base=en5(grupo(0,0,0,caja(4.4,.3,3.4,'#22252b')),14,-16,.6);base.rotation.y=Math.PI/4;add5(base);
const vidrio=new THREE.Mesh(new THREE.BoxGeometry(4.2,2.6,3.2).translate(0,1.3,0),new THREE.MeshStandardMaterial({color:'#bfe6ff',transparent:true,opacity:.22,roughness:.1,depthWrite:false}));
vidrio.position.y=.3;base.add(vidrio);
const aristas=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(4.2,2.6,3.2).translate(0,1.3,0)),new THREE.LineBasicMaterial({color:'#7fd6ff'}));aristas.position.y=.3;base.add(aristas);
const pcC=grupo(0,.3,0,caja(1.4,.7,.9,'#c9bfae'),caja(.72,.55,.62,BEIGE,0,.7,-.1));const scC=new THREE.Mesh(new THREE.BoxGeometry(.52,.36,.02),brillo('#7fd6ff',1.1));scC.position.set(0,.99,.22);pcC.add(scC);base.add(pcC);
const copC=[0,1,2].map(q=>{const c=caja(.34,.13,.26,q%2?'#4f9c60':VERDE,0,1.26+q*.14,-.1);pcC.add(c);c.visible=false;return c});
const lCaja=letrero('ENTORNO CERRADO',{w:3.6,h:.5,bg:'#22252b',fg:'#7fd6ff',grosor:.06});lCaja.position.set(0,.02,1.72);base.add(lCaja);
const lLim=grupo(0,0,0,letrero('LÍMITE: 3',{w:1.6,h:.5,bg:'#ffcf3a',fg:'#2a1600',grosor:.08}));lLim.position.set(0,3.3,0);lLim.userData.s=1;base.add(lLim);lLim.visible=false;
const gC=gusano();

const C=(s,f,Z,o={})=>{const [x,,z]=P5(s,f);return {x,y:o.y??1.4,z,Z,az:o.az??45,el:o.el??32,oy:o.oy??-.1}};
M.camara([[0,C(-4,5,3.6,{y:1.4})],
 [.2,C(-2,4,5.5,{y:1.4}),T.m2000-.1],
 [T.m2000,C(0,0,13,{y:1,el:48}),2.2],
 [T.regla-.3,C(-4,5,4.2,{y:1.6}),1.0],
 [T.llenaban-.3,C(0,5,7.6,{y:1.6,el:36}),1.0],
 [T.redes-.2,C(0,-.5,14,{y:1,el:58}),1.2],
 [T.REW1-.05,C(0,-.5,14,{y:1,el:58}),.01],
 [T.robert-.5,C(15,8,4.4,{y:1.5,el:30}),1.0],
 [T.programa-.4,C(-3,4,5.5,{y:1.6}),1.0],
 [T.copia,C(0,0,13,{y:1,el:48}),1.6],
 [T.antes-.2,C(3,2.5,4.4,{y:1.7}),1.1],
 [T.entonces-.4,C(7.5,2,5.6,{y:2.2}),1.0],
 [T.PAU1,C(0,-.5,14,{y:1,el:52}),1.0],
 [T.morris3-.3,C(15,-6,4.8,{y:1.6}),1.1],
 [T.asi-.3,C(14,-16,5.2,{y:1.8}),1.1],
 [T.soltarlo-.3,C(9,-3,19,{y:1.8,el:45}),1.6]]);

return t=>{
  const fb=B(t);
  // nodos: pantalla y copias
  nodos.forEach((n,i)=>{const ti=tInf(i,t),inf=t>=ti;
    // cuántas copias: 1 al infectarse; se llenan en «se llenaban»/«copiaba de todos modos»; tope al tumbar
    let nc=inf?1+Math.floor((t-ti)*.6):0;
    if(!fb){nc=Math.max(nc,inf?Math.floor(1+8*eio(k(t,T.llenaban-.2+i*.08,2.4))):0)}
    else{nc=Math.min(nc,2);if(t>=T.copiaba)nc=Math.max(nc,Math.floor(1+8*eio(k(t,T.copiaba+i*.1,T.tumbo-T.copiaba+.6))))}
    const muerto=!fb?t>=T.servian+i*.06:t>=T.tumbo+i*.05;
    n.pcs.forEach((pc,j)=>{const m=Math.max(0,Math.min(9,nc-(j===1?0:1)));pc.copias.forEach((c,q)=>{c.visible=q<m;if(c.visible)c.scale.setScalar(Math.max(.01,eb(k(t,ti+.12+q*.18,.3))))});
      const col=muerto?'#2f2c29':inf?'#ff3b2b':'#7fd6ff';pc.sc.material.color.set(col);pc.sc.material.emissive.set(col);pc.sc.material.emissiveIntensity=muerto?.1:inf&&Math.floor(t*4+j)%2?2:1.1;
      pc.p.rotation.z=muerto?0:inf&&nc>4?Math.sin(t*30+j)*.03:0});
    humos[i].forEach((b,j)=>{const t0=(!fb?T.servian:T.tumbo)+i*.06+j*.25,d=t-t0;b.visible=muerto&&d>0&&(fb||t<T.REW0);if(!b.visible)return;const u=(d*.5+j/3)%1;
      b.position.set(POS[i][0]+(h(i+j)-.5)*1.4,1.9+u*2.4,POS[i][2]+(h(j*3+i)-.5)*1.4);b.scale.setScalar(.4+u*.9)})});
  // gusanos viajando por el árbol
  ARBOL.forEach(([a,b],e)=>{const g=gus[e];const t0=tInf(a,t),t1=tInf(b,t);const [cv,d]=curvaDe(a,b);const p=k(t,t0,t1-t0);
    g.visible=p>0&&p<1;if(g.visible)ponG(g,cv,p,1)});
  // el gusano que pregunta (MIT → RAND): llega, pregunta, espera la respuesta… y entra igual con la ruleta
  {const [cv]=curvaDe(0,3);const g=gC;const a=T.antes,b=T.revisaba+.4;let p=null;
   if(t>=a&&t<T.copiaba+.3)p=.86*eio(k(t,a,b-a));
   if(t>=T.copiaba+.3&&t<T.copiaba+1.1)p=.86+.14*k(t,T.copiaba+.3,.8);
   g.visible=p!=null&&p<1;if(g.visible)ponG(g,cv,p,1);
   pregunta.visible=t>=T.revisaba&&t<T.entonces;if(pregunta.visible){const v=g.children[0].position;pregunta.position.set(v.x,v.y+.55,v.z);brota(pregunta,t,T.revisaba,.35)}
   si.visible=t>=T.infectada-.2&&t<T.morris2;if(si.visible)brota(si,t,T.infectada-.2,.35)}
  vive(admin,t,T.administradores-.3,T.entonces);falso.visible=t>=T.fingiendo&&t<T.entonces;if(falso.visible)brota(falso,t,T.fingiendo);
  // cables cortados al partir internet (y reconectados en 1988)
  cabs.forEach(c=>{const cut=!!c.c&&!fb&&t>=T.desconectaron+.2;c.cb.visible=!cut||t<T.desconectaron+.2;if(c.c&&!fb&&t>=T.desconectaron+.2)c.cb.visible=false;
    c.xg.visible=cut;if(cut)brota(c.xg,t,T.desconectaron+.2+c.a*.08,.35)});
  // cuarto de Morris
  for(const o of [cuartoM,escM,band,disq])vive(o,t,T.REW1-.1,1e9,.4);vive(morris,t,T.robert-.1,1e9,.45);
  podre.visible=t>=T.amigo+.2&&t<T.programa;if(podre.visible){brota(podre,t,T.amigo+.2);podre.rotation.z=Math.sin(t*3)*.06}
  // ruleta
  vive(rueda,t,T.entonces-.4,T.tumbo+.3);
  {const ang=t<T.p14?0:(t<T.copiaba?eo(k(t,T.p14,T.copiaba-T.p14))*(Math.PI*2*5):Math.PI*2*5);disco.rotation.z=ang}
  // juzgado
  vive(corte,t,T.morris3-.5,1e9,.5);
  mazo.rotation.z=t>=T.condena-.25&&t<T.condena+.25?-1.1*Math.sin(Math.PI*k(t,T.condena-.25,.5)):0;
  culpable.visible=t>=T.condena+.1;if(culpable.visible)brota(culpable,t,T.condena+.1);
  ley.visible=t>=T.ley-.1;if(ley.visible)brota(ley,t,T.ley-.1);
  // entorno cerrado
  vive(base,t,T.asi-.6,1e9,.5);
  {const nq=t>=T.limite?Math.min(3,1+Math.floor((t-T.limite)*2.2)):0;copC.forEach((c,q)=>{c.visible=q<nq;if(c.visible)c.scale.setScalar(Math.max(.01,eb(k(t,T.limite+q/2.2,.3))))})}
  lLim.visible=t>=T.limite;if(lLim.visible)brota(lLim,t,T.limite);
  {const p0=T.copia2,p=k(t,p0,1.6);gC.visible=t>=p0&&t<T.soltarlo;if(gC.visible){const [x,,z]=P5(14,-16);gC.children.forEach((b,i)=>{const a=(p*6.28*1.2)-i*.3;b.position.set(x+Math.cos(a)*1.3,1.0+.1*Math.sin(t*8+i),z+Math.sin(a)*1.0)})}}
  // luz: la red caída es más oscura
  M.luz(1-.32*(!fb?k(t,T.servian,.6):k(t,T.tumbo,.6)*(1-k(t,T.morris3-.5,.6))));
};
""".replace('__T__', json.dumps(T)).replace('__NODOS__', json.dumps(NODOS))


def p1():
    S0, S1 = 0.0, T['llenaban'] - .35; A.nueva(S0)
    b = (urgente(0.0, T['porque'] - .1, y=300)
         + caja('UN ESTUDIANTE INFECTÓ', 70, 400, T['infecto'] - .2, T['porque'] - .1, fx='wipe', cls='nr', st='font-size:52px;padding:14px 28px')
         + num([[T['m2000'], 0], [T['m2000'] + .02, 2000, .9]], 60, 500, 170, T['m2000'], T['porque'] - .1, f='c', color=ROJO, cls='tt ca ol')
         + nr('COMPUTADORAS', 70, 690, 70, T['computadoras'], T['porque'] - .1, color=ORO, cls='ol')
         + caja(f'<div class="nr" style="font-size:34px;color:{ORO}">EN SOLO</div><div class="vt" style="font-size:120px;line-height:.9">'
                f'<span data-n=\'[[{T["m15"]},0],[{T["m15"] + .02},15,0.6]]\' data-f="i">0</span> H</div>', 640, 1000, T['m15'] - .1, T['porque'] - .1, w=300)
         + tt('¿Y POR QUÉ<br>FUE UN DESASTRE?', 70, 320, 84, T['porque'], T['regla'] - .1, cls='ol', st='line-height:1')
         + caja('POR UNA REGLA', 70, 320, T['regla'] - .1, S1, fx='pop', cls='tt', st='font-size:96px')
         + nr('QUE ÉL MISMO LE PUSO', 70, 460, 62, T['mismo'] - .1, S1, color=ORO, cls='ol')
         + vt('si ya_infectada:<br>&nbsp;&nbsp;no_copiar()', 70, 820, 66, T['nadie'] - .2, S1, color='#7fe0a0', r=40, st='background:rgba(0,0,0,.8);padding:14px 22px')
         + pin(T['infecto'] + .3, T['m2000'] - .1, P(-4, 4.8, 2.2), 'TERMINAL', 'infectada', dx=120, dy=-250, ac=ROJO)
         + cintillo('EL CASO', 'PARA QUE NADIE LO ENGAÑARA', T['nadie'] - .1, S1))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['porque'] - .2, T['regla'] - .3), entra=False, **KW)


def p2():
    S0, S1 = T['llenaban'] - .35, REW0; A.nueva(S0)
    b = (nr('SE LLENABAN DE', 70, 320, 62, T['llenaban'], T['redes'] - .1, cls='ol')
         + tt('COPIAS', 70, 400, 150, T['copias'], T['redes'] - .1, color='#7fe0a0', cls='ol')
         + nr('DEL MISMO PROGRAMA', 70, 570, 60, T['copias'] + .5, T['redes'] - .1, cls='ol')
         + pin(T['copias'] + .2, T['servian'], P(0, 9, 2.6), 'COPIA × 8', 'una sobre otra', dx=-260, dy=-200, ac='#7fe0a0')
         + caja('YA NO SERVÍAN PARA NADA', 70, 1010, T['servian'], T['redes'] - .1, fx='flip', cls='rojo tt', st='font-size:52px')
         + nr('LAS REDES SE', 70, 320, 62, T['redes'], S1, cls='ol')
         + tt('DESCONECTARON', 70, 400, 104, T['desconectaron'], S1, color=ROJO, cls='ol')
         + nr('PARA LIMPIARSE', 70, 530, 60, T['limpiarse'], S1, color=ORO, cls='ol')
         + caja('INTERNET, PARTIDO', 70, 1000, T['partido'] - .2, S1, fx='flip', cls='tt', st='font-size:66px')
         + caja('POR VARIOS DÍAS', 70, 1120, T['dias'] - .2, S1, fx='flip', cls='rojo tt', st='font-size:50px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['redes'] - .25), **KW)


def p3():
    S0, S1 = REW0, T['programa'] - .45; A.nueva(S0)
    b = (tt('1988', 70, 320, 200, T['y1988'], T['robert'] - .1, color=ORO, cls='ol')
         + nr('ROBERT TAPPAN', 70, 320, 66, T['robert'], S1, cls='ol')
         + tt('MORRIS', 70, 400, 150, T['morris'], S1, color=ORO, cls='ol')
         + caja('ESTUDIANTE DE POSGRADO', 70, 580, T['posgrado'] - .3, S1, fx='flip', cls='tt', st='font-size:48px')
         + caja('CORNELL', 70, 690, T['cornell'] - .1, S1, fx='flip', cls='rojo tt', st='font-size:60px')
         + pin(T['morris'] + .3, S1, P(15.2, 8.4, 1.1), 'R. T. MORRIS', 'estudiante', dx=120, dy=260, ac=ORO)
         + vt('«SOLO PARA VER<br>SI PODÍA»', 70, 1000, 76, T['amigo'] + .2, S1, color='#fff', r=34, st='background:rgba(0,0,0,.8);padding:12px 22px')
         + nr('— SEGÚN UN AMIGO', 70, 1190, 44, T['amigo'] + .4, S1, color=ORO, cls='ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(REW1 - .05, T['robert'] - .55), **KW)


def p4():
    S0, S1 = T['programa'] - .45, T['morris2'] - .4; A.nueva(S0)
    b = (nr('SU PROGRAMA ERA UN', 70, 320, 60, T['programa'], T['antes'] - .3, cls='ol')
         + tt('GUSANO', 70, 400, 170, T['gusano'], T['antes'] - .3, color='#7fe0a0', cls='ol')
         + caja('SE COPIA SOLO', 70, 600, T['copia'] - .2, T['antes'] - .3, fx='flip', cls='tt', st='font-size:66px')
         + vt('COMPUTADORA → COMPUTADORA', 70, 1010, 56, T['computadora'], T['antes'] - .3, color='#fff', r=40, st='background:rgba(0,0,0,.8);padding:10px 20px')
         + pin(T['gusano'] + .3, T['copia'] - .3, P(-2.4, 4.6, 1.2), 'GUSANO', 'se copia solo', dx=120, dy=-250, ac='#7fe0a0')
         + nr('ANTES DE COPIARSE, REVISABA:', 70, 320, 54, T['antes'], S1, cls='ol', w=940)
         + caja('¿ESTA MÁQUINA YA ESTÁ INFECTADA?', 70, 400, T['revisaba'] + .2, S1, fx='flip', cls='tt', st='font-size:46px')
         + vt('if ya_infectada: NO COPIAR', 70, 1010, 58, T['infectada'], S1, color='#7fe0a0', r=40, st='background:rgba(0,0,0,.8);padding:10px 20px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['antes'] - .35), **KW)


def p5():
    S0, S1 = T['morris2'] - .4, T['entonces'] - .45; A.nueva(S0)
    b = (nr('PERO MORRIS NO QUERÍA QUE', 70, 320, 58, T['morris2'], S1, cls='ol')
         + tt('LOS ADMINS', 70, 400, 130, T['administradores'], S1, color=ORO, cls='ol')
         + nr('LO ENGAÑARAN', 70, 550, 70, W('enganaran'), S1, color=ROJO, cls='ol')
         + pin(T['administradores'] + .2, S1, P(5.6, 3.6, 1.1), 'ADMINISTRADOR', 'de la red', dx=120, dy=260, ac=CIAN)
         + caja('FINGIENDO QUE YA EXISTÍA<br>EL ARCHIVO', 70, 1000, T['fingiendo'], S1, fx='flip', cls='rojo tt', st='font-size:50px;line-height:1.04'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['morris2'] - .35), **KW)


def p6():
    S0, S1 = T['entonces'] - .45, T['morris3'] - .55; A.nueva(S0)
    b = (nr('ENTONCES, EL', 70, 320, 60, T['entonces'], PAU0, cls='ol')
         + num([[T['p14'], 0], [T['p14'] + .02, 14, .6]], 60, 400, 190, T['p14'], PAU0, f='i', suf='%', color=ROJO, cls='tt ca ol')
         + nr('DE LAS VECES', 70, 610, 60, T['veces'], PAU0, color=ORO, cls='ol')
         + caja('SE COPIABA DE TODOS MODOS', 70, 1000, T['copiaba'], PAU0, fx='flip', cls='rojo tt', st='font-size:50px')
         + pin(T['p14'] + .2, PAU0, P(9.5, 1.5, 3.9), '1 DE 7', 'la regla', dx=-420, dy=330, ac=ROJO)
         + tt('«POR SI ACASO»', 70, 320, 110, PAU0 + .05, S1, color=ORO, cls='ol')
         + el('❚❚ POR SI ACASO', 70, 1010, PAU0 + .05, PAU1, 'blink', cls='vt amb', st='font-size:84px;background:#000;padding:0 18px')
         + tt('TUMBÓ TODO', 70, 470, 118, T['tumbo'], S1, color=ROJO, cls='ol')
         + caja('LA RED, CAÍDA', 70, 1010, T['todo'], S1, fx='flip', cls='tt', st='font-size:66px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['entonces'] - .4, PAU1 - .05), **KW)


def p7():
    S0, S1 = T['morris3'] - .55, T['asi'] - .3; A.nueva(S0)
    b = (nr('Y A MORRIS LE TOCÓ', 70, 320, 62, T['morris3'], S1, cls='ol')
         + tt('LA PRIMERA<br>CONDENA', 70, 400, 120, T['condena'] - .5, S1, color=ROJO, cls='ol', st='line-height:1')
         + caja('POR DELITO GRAVE', 70, 660, T['delito'] - .1, S1, fx='flip', cls='tt', st='font-size:56px')
         + pin(T['condena'] + .2, S1, P(15, -6, 3.4), 'CULPABLE', 'Morris', dx=80, dy=260, ac=ROJO)
         + caja('LEY DE FRAUDE<br>INFORMÁTICO · EE. UU.', 70, 1000, T['fraude'] - .1, S1, fx='flip', cls='oro tt', st='font-size:52px;line-height:1.04;color:#2a1600'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['morris3'] - .5), **KW)


def p8():
    S0, S1 = T['asi'] - .3, FIN; A.nueva(S0)
    b = (leccion(T['asi'], T['ponle'] - .3, '¿TU PROGRAMA SE COPIA O SE REPITE SOLO?')
         + leccion(T['ponle'] - .25, CARD, 'PONLE UN LÍMITE', fx='cut')
         + vt('max_copias = 3', 70, 560, 66, T['limite'], CARD, color='#7fe0a0', r=40, st='background:rgba(0,0,0,.8);padding:12px 22px')
         + caja('Y PRUÉBALO EN UN<br>ENTORNO CERRADO', 70, 1000, T['pruebalo'] - .1, CARD, fx='flip', cls='oro tt', st='font-size:56px;line-height:1.04;color:#2a1600')
         + pin(T['cerrado'] - .2, CARD, P(14, -16, 3.6), 'SANDBOX', 'antes de soltarlo', dx=120, dy=230, ac=CIAN)
         + A.tarjeta_final(CARD, 3, 'EL GUSANO DE MORRIS'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['ponle'] - .3, CARD - .05), sale=False, **KW)


PAGINAS = [('p1-gancho', 0.0, T['llenaban'] - .35, p1), ('p2-copias', T['llenaban'] - .35, REW0, p2), ('p3-morris', REW0, T['programa'] - .45, p3),
           ('p4-gusano', T['programa'] - .45, T['morris2'] - .4, p4), ('p5-engano', T['morris2'] - .4, T['entonces'] - .45, p5),
           ('p6-acaso', T['entonces'] - .45, T['morris3'] - .55, p6), ('p7-condena', T['morris3'] - .55, T['asi'] - .3, p7),
           ('p8-leccion', T['asi'] - .3, FIN, p8)]

if __name__ == '__main__':
    A.escribe(PAGINAS, FIN, ocultar=[(CARD, FIN + 1)])
