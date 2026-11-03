"""YouTube · Archivo #02 «5 hackeos que cambiaron internet» · capítulo Nº1: el gusano de Morris (32.25–162.35 s).
Estilo VHS + Maqueta horizontal (archivo_largo.py). Diorama heredado de archivo03-morris.py (la versión vertical de esta
historia): la red de 1988 (MIT, Cornell, Harvard, RAND, Stanford, Berkeley, NASA Ames, Purdue) unida por cables; el gusano
sale del MIT, entra por Sendmail, Finger y contraseñas débiles, pregunta «¿ya estás aquí?», la ruleta 1 de 7 lo deja entrar
igual y las copias se apilan hasta tumbar cada máquina. Aparte: el cuarto de Morris en Cornell, una casa que se llena de
invitados (fork bomb), el juzgado y el sandbox de la lección.
La cinta: NOV. 02 1988 a las 20:30, ❚❚ PAUSE en «esa regla fue el desastre», salta a NOV. 03 con Clifford Stoll
(15 horas después) y ● REC en la lección.
Uso: python3 cli/animaciones/ejemplos/yt-archivo02-c1-morris.py [c1-01 c1-02 …]
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ya2
from ya2 import A
from archivo_largo import el, tt, nr, vt, num, caja, pin, cintillo, leccion, capitulo, W, frase, ROJO, ORO, CIAN, AMBAR

CAP = 'c1-morris'
S_INI, S_FIN = ya2.CAPS['c1_morris']
VERDE = '#7fe0a0'
T = dict(tappan=W('tappan', 32), morris=W('morris', 34), suelta=W('suelta', 36), gusano=W('gusano', 36), gusano2=W('gusano', 37.9),
         copia=W('copia', 39), computadora=W('computadora', 40), nadie=W('nadie', 43), clic=W('clic', 44), para=W('para', 45),
         amigo=W('amigo', 46), podia=W('podia', 47.5), solto=W('solto', 49.5), mit=W('mit', 50.5), rastrearan=W('rastrearan', 51.5),
         cornell=W('cornell', 53), experimento=W('experimento', 55), curioso=W('curioso', 56.5), problema=W('problema', 58.5),
         huecos=W('huecos', 60.5), sendmail=W('sendmail', 62), correo=W('correo', 63.5), finger=W('finger', 64.5),
         conectado=W('conectado', 67), contrasenas=W('contrasenas', 69), debiles=W('debiles', 70), morris2=W('morris', 70.5),
         enganar=W('enganar', 73), aqui=W('aqui', 76), estoy=W('estoy', 76.5), entrara=W('entrara', 77.5), entonces=W('entonces', 78.5),
         regla=W('regla', 80), siete=W('siete', 81.5), copiaba=W('copiaba', 82.8), infectada=W('infectada', 86.5),
         desastre=W('desastre', 88.5), infectaban=W('infectaban', 90.5), vez=W('vez', 92), comia=W('comia', 93.5),
         nada=W('nada', 97.5), mas=W('mas', 97.8), programacion=W('programacion', 99), fork=W('fork bomb', 100.5),
         proceso=W('proceso', 102), llenar=W('llenar', 104), casa=W('casa', 106.9), invitado=W('invitado', 107.6), otro=W('otro', 108.8),
         otro2=W('otro', 109.3), cabes=W('cabes', 110.9), clifford=W('clifford', 112), m2000=W('2000', 114.7), m15=W('15', 116.4),
         horas=W('horas', 116.8), m6=W('6', 119.5), redes=W('redes', 121.5), desconectaron=W('desconectaron', 122.7),
         internet=W('internet', 124), partido=W('partido', 124.9), morris3=W('morris', 127), condenado=W('condenado', 128.6),
         grave=W('grave', 130), ley=W('ley', 130.9), fraude=W('fraude', 131.2), unidos=W('unidos', 133), tres=W('3', 135),
         condicional=W('condicional', 136.5), m400=W('400', 138.3), comunitario=W('comunitario', 140.3), multa=W('multa', 141.4),
         m10=W('10', 142.3), dolares=W('dolares', 143), si=W('si', 144.5), repite=W('repite', 145.6), reintento=W('reintento', 146.8),
         lanza=W('lanza', 148.3), cuida=W('cuida', 149.6), acaso=W('acaso', 150.0), numero=W('numero', 151.8), colocado=W('colocado', 152.6),
         catastrofe=W('catastrofe', 155.1), pruebalo=W('pruebalo', 156.6), sandbox=W('sandbox', 158), cerrado=W('cerrado', 159.4),
         escapar=W('escapar', 161), FIN=S_FIN)
CARD1 = round(T['tappan'] - .1, 2)                         # fin de la tarjeta de capítulo
PAU0, PAU1 = round(T['desastre'] - .45, 2), round(T['infectaban'] - .55, 2)
T.update(CARD1=CARD1, PAU0=PAU0, PAU1=PAU1)
MODOS = [(S_INI, 'PLAY'), (PAU0, 'PAUSE'), (PAU1, 'PLAY'), (T['si'] - .1, 'REC'), (T['si'] + 1.0, 'PLAY')]
FECHAS = [(S_INI, 'NOV. 02 1988'), (T['clifford'] - .1, 'NOV. 03 1988')]
RELOJ = [(S_INI, T['clifford'] - .1, 20 * 3600 + 30 * 60, 23 * 3600 + 50 * 60), (T['clifford'] - .1, S_FIN, 11 * 3600 + 30 * 60, 12 * 3600 + 10 * 60)]
WARPS = [(PAU0, PAU1, 'pausa')]
KW = dict(cap=CAP, modos=MODOS, fechas=FECHAS, reloj=RELOJ, warps=WARPS)
GL = lambda *ts: [(t, .28, .6) for t in ts]


def P(s, f, y=0.0):
    r = .70710678
    return [round((s + f) * r, 3), y, round((f - s) * r, 3)]


NODOS = [('MIT', -4, 5), ('CORNELL', 3.5, 9), ('HARVARD', -4.5, -2), ('RAND', 4, 1.5), ('STANFORD', -.5, 13.5),
         ('BERKELEY', 4.5, -7.5), ('NASA AMES', -4, -9.5), ('PURDUE', .5, -14.5)]
CASA = (21, 1)

MUNDO = r"""
const {caja,cil,cono,bola,grupo,letrero,persona,cuarto,cable,avanza,crece,hunde,vive,brota,cae,oscila,k,eo,eio,eb,h,mat,brillo,sombra}=M;
const T=__T__,NODOS=__NODOS__,CASA=__CASA__;
const R2=Math.SQRT1_2,P5=(s,f,y=0)=>[(s+f)*R2,y,(f-s)*R2];
const en5=(o,s,f,y=0)=>{const [x,yy,z]=P5(s,f,y);o.position.set(x,yy,z);return o};
const add5=(...os)=>{for(const o of os)M.scene.add(sombra(o));return os[0]};
// ---------------- piso
add5(caja(220,.4,220,'#ddd6c8',0,-.4,0));
const mesa=en5(grupo(0,0,0,caja(40,.6,42,'#e3ddd0'),caja(40.3,.08,42.3,'#cfc7b8',0,.6,0)),8,-1);mesa.rotation.y=Math.PI/4;add5(mesa);
// ---------------- nodos: mesa + 3 terminales + letrero
const BEIGE='#e6dcc6',VERDE='#59b46e';
const nodos=NODOS.map(([nom,s,f],i)=>{
  const g=en5(grupo(0,0,0,caja(3.2,.35,2.2,'#c9bfae',0,.6,0)),s,f);g.rotation.y=Math.PI/4;
  const pcs=[-1,0,1].map(j=>{const p=grupo(j*1.0,.95,-.2,caja(.72,.55,.62,BEIGE),caja(.6,.08,.3,'#cfc6b0',0,0,.55));
    const sc=new THREE.Mesh(new THREE.BoxGeometry(.52,.36,.02),brillo('#7fd6ff',1.1));sc.position.set(0,.29,.32);p.add(sc);
    const pila=grupo(0,.56,0);p.add(pila);
    const copias=[...Array(12)].map((_,q)=>{const c=caja(.34,.13,.26,q%2?'#4f9c60':VERDE,(h(i*9+j*3+q)-.5)*.1,q*.14,(h(q+i)-.5)*.1);c.rotation.y=(h(q*7+j)-.5)*.6;pila.add(c);c.visible=false;return c});
    g.add(p);return {p,sc,copias}});
  const l=letrero(nom,{w:2.4,h:.5,bg:'#22252b',fg:'#f6f3ec',grosor:.06});l.position.set(0,.6,1.12);g.add(l);
  add5(g);return {g,pcs,s,f,nom}});
const POS=nodos.map(n=>P5(n.s,n.f));
// cables; los marcados con 1 se cortan cuando las redes se desconectan
const ARISTAS=[[0,1,0],[0,2,1],[0,3,0],[1,4,0],[1,3,0],[0,4,0],[2,3,1],[2,6,0],[3,5,1],[6,7,0],[5,7,0]];
const cabs=ARISTAS.map(([a,b,c])=>{const A=POS[a],Bp=POS[b],m=[(A[0]+Bp[0])/2,1.0,(A[2]+Bp[2])/2];
  const cb=cable([[A[0],.75,A[2]],m,[Bp[0],.75,Bp[2]]],.07,'#2f3237');add5(cb);
  const x=letrero('✕',{w:.7,h:.7,bg:'#d9483b',fg:'#f6f3ec',grosor:.1});const xg=grupo(m[0],m[1]+.2,m[2],x);xg.rotation.y=Math.PI/4;xg.userData.s=1;add5(xg);xg.visible=false;
  return {cb,a,b,c,xg}});
// infección: el MIT al soltarlo; el resto mientras entra por los huecos (BFS desde el MIT)
const tInf=[T.mit+.3,T.huecos+.2,T.sendmail+.4,T.finger-.2,T.correo+.4,T.conectado-.3,T.conectado+.5,T.debiles+.2];
const ARBOL=[[0,1],[0,2],[0,3],[1,4],[3,5],[2,6],[6,7]];
const gusano=()=>{const g=grupo(0,0,0);for(let i=0;i<5;i++){const b=bola(.16-i*.015,i?VERDE:'#2f7a43',0,0,0,1);g.add(b)}M.scene.add(sombra(g));g.visible=false;return g};
const gus=ARBOL.map(()=>gusano());
const ponG=(g,curva,p)=>{g.children.forEach((b,i)=>{const q=Math.min(1,Math.max(0,p-i*.035));const v=curva.getPoint(q);b.position.set(v.x,v.y+.14+Math.sin(p*40+i)*.03,v.z)})};
const curvaDe=(a,b)=>{for(const c of cabs){if(c.a===a&&c.b===b||c.a===b&&c.b===a)return c.cb.userData.curva}};
const humos=nodos.map(()=>[0,1,2].map(()=>{const b=bola(.3,'#8d8a85',0,0,0,1);M.scene.add(b);b.visible=false;return b}));
// los tres huecos sobre las terminales del MIT
const HUECOS=[['SENDMAIL',T.sendmail],['FINGER',T.finger],['CONTRASEÑAS',T.contrasenas]];
const huecos=HUECOS.map(([n,t0],j)=>{const g=grupo(0,0,0,letrero(n,{w:n.length>9?2.3:1.7,h:.5,bg:'#d9483b',fg:'#f6f3ec',grosor:.08}));
  const [x,,z]=P5(-4+(j-1)*.71,5+(j-1)*.71);g.position.set(x,2.7+j*1.0,z);g.rotation.y=Math.PI/4;g.userData.s=1;add5(g);g.visible=false;return [g,t0]});
// ---------------- cuarto de Morris en Cornell
const cuartoM=en5(cuarto(0,0,5,4.2,2.4,'#e9e1d2','#cdbfa8'),15,8,.6);cuartoM.rotation.y=Math.PI/4;add5(cuartoM);
const escM=en5(grupo(0,0,0,caja(1.6,.75,.8,'#a8865f'),caja(.7,.55,.6,BEIGE,0,.75,-.1)),15,7.2,.6);escM.rotation.y=Math.PI/4;add5(escM);
const scM=new THREE.Mesh(new THREE.BoxGeometry(.52,.36,.02),brillo('#7fe0a0',1.2));scM.position.set(0,1.03,.21);escM.add(scM);
const morris=en5(persona('#c9d3dc'),15.2,8.4,.6);add5(morris);
const band=en5(grupo(0,0,0,letrero('CORNELL',{w:1.6,h:.5,bg:'#b31b1b',fg:'#f6f3ec',grosor:.04})),13.2,7.6,2.0);band.rotation.y=Math.PI/4;add5(band);
const podre=grupo(0,0,0,letrero('¿PODRÉ?',{w:1.5,h:.55,bg:'#ffcf3a',fg:'#2a1600',grosor:.1}));en5(podre,15.2,8.4,2.1);podre.rotation.y=Math.PI/4;podre.userData.s=1;add5(podre);podre.visible=false;
// el viaje de Cornell al MIT (lo suelta desde allá para que no lo rastreen)
const viaje=cable([P5(15,8,1.4),P5(8,9,4.2),P5(1,7.5,4.6),P5(-4,5,1.8)],.05,'#ffcf3a');viaje.material.emissive.set('#ffcf3a');viaje.material.emissiveIntensity=.7;add5(viaje);
// ---------------- la pregunta: ¿ya estás aquí? (MIT → RAND)
const pregunta=grupo(0,0,0,letrero('¿YA ESTÁS AQUÍ?',{w:3.6,h:.8,bg:'#f6f3ec',fg:'#22252b',grosor:.08}));pregunta.userData.s=1;pregunta.rotation.y=Math.PI/4;add5(pregunta);pregunta.visible=false;
const si=grupo(0,0,0,letrero('AQUÍ YA ESTOY',{w:3.4,h:.8,bg:'#3f8f5a',fg:'#f6f3ec',grosor:.08}));si.userData.s=1;si.rotation.y=Math.PI/4;add5(si);si.visible=false;
en5(si,4,1.5,3.0);
const gC=gusano();
// ---------------- ruleta 1 de 7
const rueda=grupo(0,0,0);const disco=grupo(0,0,0);
for(let i=0;i<7;i++){const s=new THREE.Mesh(new THREE.CircleGeometry(1.5,24,i/7*Math.PI*2,Math.PI*2/7),mat(i===0?'#d9483b':(i%2?'#f6f3ec':'#e3ddd0')));disco.add(s);
  const l=new THREE.Mesh(new THREE.BoxGeometry(.04,1.5,.02).translate(0,.75,0),mat('#22252b'));l.rotation.z=-i/7*Math.PI*2;l.position.z=.01;disco.add(l)}
disco.add(cil(.16,.1,'#22252b',0,0,.02,12));disco.children[disco.children.length-1].rotation.x=Math.PI/2;
rueda.add(caja(.3,1.9,.3,'#5a5f68',0,-1.9,-.1),disco,cono(.2,.45,'#22252b',0,1.55,.08,4));rueda.children[2].rotation.z=Math.PI;
const lR=letrero('1 DE CADA 7',{w:2.6,h:.5,bg:'#22252b',fg:'#ffcf3a',grosor:.06});lR.position.set(0,-2.6,.12);rueda.add(lR);
en5(rueda,9.5,1.5,2.5);rueda.rotation.y=Math.PI/4;rueda.userData.s=1;add5(rueda);
// ---------------- la casa que se llena de invitados (fork bomb)
const casa=en5(cuarto(0,0,4.4,3.6,1.6,'#efe6d6','#d3c4ab'),CASA[0],CASA[1],.6);casa.rotation.y=Math.PI/4;add5(casa);
const duenio=persona('#ffcf3a');casa.add(duenio);duenio.position.set(0,0,.3);
const COLS=['#c9d3dc','#e8b9a0','#a9c4a0','#d6c27e','#b9a9d6','#e0a9b9'];
const invitados=[...Array(14)].map((_,i)=>{const p=persona(COLS[i%6]);casa.add(sombra(p));p.position.set(-1.7+(i%5)*.85,0,-1.3+Math.floor(i/5)*.9);p.visible=false;return p});
const tInv=[T.invitado,T.otro,T.otro2,...[...Array(11)].map((_,i)=>T.otro2+.25+i*.12)];
// ---------------- juzgado
const corte=en5(grupo(0,0,0,caja(5.6,.3,4,'#b9a68a'),caja(3.4,1.4,1,'#7a5c3e',0,.3,-1),caja(3.6,.12,1.2,'#5e4630',0,1.7,-1)),15,-6,.6);corte.rotation.y=Math.PI/4;add5(corte);
const juez=persona('#22252b');juez.position.set(0,1.0,-1.8);juez.scale.setScalar(1.25);corte.add(juez);
const mazo=grupo(.9,1.82,-.9);const mz=grupo(0,0,0,cil(.035,.5,'#5e4630',0,0,0,6),cil(.1,.32,'#4a3626',0,.5,0,10));mz.children[1].rotation.z=Math.PI/2;mz.children[1].position.set(-.16,.5,0);mazo.add(mz);corte.add(mazo);
const acusado=persona('#c9d3dc');acusado.position.set(0,.3,1.2);corte.add(acusado);
const culpable=grupo(0,0,0,letrero('CULPABLE',{w:2.6,h:.6,bg:'#d9483b',fg:'#f6f3ec',grosor:.1}));culpable.position.set(0,2.4,-1);culpable.userData.s=1;corte.add(culpable);culpable.visible=false;
const ley=grupo(0,0,0,letrero('LEY DE FRAUDE\nINFORMÁTICO · EE. UU.',{w:2.6,h:.9,bg:'#f6f3ec',fg:'#22252b',grosor:.06,marco:'#22252b'}));ley.position.set(-2.2,.3,.6);ley.rotation.x=-.5;ley.userData.s=1;corte.add(ley);ley.visible=false;
// ---------------- sandbox (la lección)
const base=en5(grupo(0,0,0,caja(4.4,.3,3.4,'#22252b')),14,-16,.6);base.rotation.y=Math.PI/4;add5(base);
const vidrio=new THREE.Mesh(new THREE.BoxGeometry(4.2,2.6,3.2).translate(0,1.3,0),new THREE.MeshStandardMaterial({color:'#bfe6ff',transparent:true,opacity:.22,roughness:.1,depthWrite:false}));
vidrio.position.y=.3;base.add(vidrio);
const aristas=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(4.2,2.6,3.2).translate(0,1.3,0)),new THREE.LineBasicMaterial({color:'#7fd6ff'}));aristas.position.y=.3;base.add(aristas);
const pcC=grupo(0,.3,0,caja(1.4,.7,.9,'#c9bfae'),caja(.72,.55,.62,BEIGE,0,.7,-.1));const scC=new THREE.Mesh(new THREE.BoxGeometry(.52,.36,.02),brillo('#7fd6ff',1.1));scC.position.set(0,.99,.22);pcC.add(scC);base.add(pcC);
const copC=[...Array(8)].map((_,q)=>{const c=caja(.34,.13,.26,q%2?'#4f9c60':VERDE,0,1.26+q*.14,-.1);c.rotation.y=(h(q*5)-.5)*.6;pcC.add(c);c.visible=false;return c});
const lCaja=letrero('SANDBOX',{w:3.6,h:.5,bg:'#22252b',fg:'#7fd6ff',grosor:.06});lCaja.position.set(0,.02,1.72);base.add(lCaja);
const gS=gusano();

const C=(s,f,Z,o={})=>{const [x,,z]=P5(s,f);return {x,y:o.y??1.4,z,Z,az:o.az??45,el:o.el??32,oy:o.oy??-.1}};
M.camara([[0,C(13.2,8,4.4,{y:1.5,el:30})],
 [T.suelta-.3,C(13,8,5.6,{y:1.6,el:32}),1.0],
 [T.copia-.3,C(1,6,10,{y:1.2,el:42}),1.4],
 [T.para-.2,C(13.4,8,4.0,{y:1.6,el:28}),1.0],
 [T.solto-.2,C(-5.5,7,15,{y:1.4,el:44}),1.2],
 [T.experimento-.3,C(13,8,4.6,{y:1.5,el:30}),1.0],
 [T.problema-.3,C(-6.6,5,4.4,{y:2.2,el:30}),1.0],
 [T.contrasenas-.4,C(-5,4,7.5,{y:1.8,el:36}),1.0],
 [T.morris2-.2,C(-1.5,3.4,5.6,{y:1.7,el:32}),1.0],
 [T.entonces-.4,C(7.5,1.5,5.8,{y:2.2}),1.0],
 [T.copiaba-.3,C(2,1.5,4.0,{y:1.8}),.9],
 [T.desastre-.6,C(-3.5,0,13,{y:1,el:48}),1.2],
 [T.comia-.3,C(1.8,1.5,3.6,{y:2.2,el:30}),1.0],
 [T.programacion-.3,C(2.2,1.5,3.0,{y:2.4,el:26}),1.0],
 [T.casa-.4,C(CASA[0]-2.2,CASA[1],4.4,{y:1.3,el:40}),1.0],
 [T.clifford-.3,C(-4.5,-.5,14,{y:1,el:52}),1.2],
 [T.redes-.3,C(-4,-.5,12.5,{y:1,el:58}),1.0],
 [T.morris3-.4,C(12.4,-6,4.8,{y:1.6}),1.1],
 [T.si-.4,C(11.6,-16,5.2,{y:1.8}),1.1],
 [T.numero-.3,C(11.8,-16,4.2,{y:2.0,el:28}),1.0],
 [T.pruebalo-.3,C(11.4,-16,5.0,{y:1.9,el:32}),1.2]]);

return t=>{
  // nodos: pantalla y copias
  nodos.forEach((n,i)=>{const ti=tInf[i],inf=t>=ti;
    let nc=inf?1:0;
    if(i===3&&t>=T.copiaba+.9)nc=2;                                 // RAND: la ruleta lo deja entrar otra vez
    if(inf&&t>=T.infectaban-.3)nc=Math.max(nc,Math.floor(1+11*eio(k(t,T.infectaban-.3+i*.12,T.nada-T.infectaban+.3))));
    const muerto=t>=T.nada+i*.06;
    n.pcs.forEach((pc,j)=>{const m=Math.max(0,Math.min(12,nc-(j===1?0:1)));pc.copias.forEach((c,q)=>{c.visible=q<m;if(c.visible)c.scale.setScalar(Math.max(.01,eb(k(t,ti+.12+q*.18,.3))))});
      const col=muerto?'#2f2c29':inf?'#ff3b2b':'#7fd6ff';pc.sc.material.color.set(col);pc.sc.material.emissive.set(col);pc.sc.material.emissiveIntensity=muerto?.1:inf&&Math.floor(t*4+j)%2?2:1.1;
      pc.p.rotation.z=muerto?0:inf&&nc>4?Math.sin(t*30+j)*.03:0});
    humos[i].forEach((b,j)=>{const t0=T.nada+i*.06+j*.25,d=t-t0;b.visible=muerto&&d>0&&t<T.morris3;if(!b.visible)return;const u=((d*.5+j/3)%1+1)%1;
      b.position.set(POS[i][0]+(h(i+j)-.5)*1.4,1.9+u*2.4,POS[i][2]+(h(j*3+i)-.5)*1.4);b.scale.setScalar(.4+u*.9)})});
  // gusanos viajando por la red
  ARBOL.forEach(([a,b],e)=>{const g=gus[e];const t0=tInf[a],t1=tInf[b];const p=k(t,t0,Math.max(.3,t1-t0));g.visible=p>0&&p<1;if(g.visible)ponG(g,curvaDe(a,b),p)});
  huecos.forEach(([g,t0])=>{g.visible=t>=t0&&t<T.morris2;if(g.visible){brota(g,t,t0,.35);g.rotation.z=Math.sin(t*3+t0)*.05}});
  // Cornell → MIT
  avanza(viaje,t>=T.solto&&t<T.experimento-.3?eio(k(t,T.solto,1.3)):0);
  // el gusano que pregunta (MIT → RAND): llega, pregunta, le dicen «aquí ya estoy»… y la ruleta lo deja entrar igual
  {const cv=curvaDe(0,3);const a=T.morris2,b=T.aqui-.2;let p=null;
   if(t>=a&&t<T.copiaba+.1)p=.86*eio(k(t,a,b-a));
   if(t>=T.copiaba+.1&&t<T.copiaba+.9)p=.86+.14*k(t,T.copiaba+.1,.8);
   gC.visible=p!=null&&p<1;if(gC.visible)ponG(gC,cv,p);
   pregunta.visible=t>=T.enganar-.3&&t<T.entonces;if(pregunta.visible){const v=gC.children[0].position;pregunta.position.set(v.x,v.y+.75,v.z);brota(pregunta,t,T.enganar-.3,.35)}
   si.visible=t>=T.aqui-.1&&t<T.copiaba+.6;if(si.visible)brota(si,t,T.aqui-.1,.35)}
  // cables cortados al desconectarse las redes
  cabs.forEach(c=>{const cut=!!c.c&&t>=T.desconectaron+.2&&t<T.morris3;c.cb.visible=!cut;c.xg.visible=cut;if(cut)brota(c.xg,t,T.desconectaron+.2+c.a*.08,.35)});
  // cuarto de Morris
  podre.visible=t>=T.amigo+.2&&t<T.solto;if(podre.visible){brota(podre,t,T.amigo+.2);podre.rotation.z=Math.sin(t*3)*.06}
  scM.material.emissiveIntensity=1.2+(t<T.solto?.6*Math.sin(t*6):0);
  // ruleta
  vive(rueda,t,T.entonces-.4,T.desastre);
  {const ang=t<T.regla?0:(t<T.copiaba?eo(k(t,T.regla,T.copiaba-T.regla))*(Math.PI*2*5):Math.PI*2*5);disco.rotation.z=ang}
  // casa con invitados
  invitados.forEach((p,i)=>{p.visible=t>=tInv[i];if(p.visible)brota(p,t,tInv[i],.3)});
  duenio.visible=true;{const fuera=k(t,T.cabes,.6);duenio.position.set(0,0,.3+eio(fuera)*2.6)}
  // juzgado
  mazo.rotation.z=t>=T.condenado-.25&&t<T.condenado+.25?-1.1*Math.sin(Math.PI*k(t,T.condenado-.25,.5)):0;
  culpable.visible=t>=T.condenado+.1;if(culpable.visible)brota(culpable,t,T.condenado+.1);
  ley.visible=t>=T.ley-.1;if(ley.visible)brota(ley,t,T.ley-.1);
  // sandbox: se copia adentro, pero no sale
  {const nq=t>=T.repite?Math.min(8,1+Math.floor((t-T.repite)*1.4)):0;copC.forEach((c,q)=>{c.visible=q<nq;if(c.visible)c.scale.setScalar(Math.max(.01,eb(k(t,T.repite+q/1.4,.3))))})}
  {gS.visible=t>=T.si;if(gS.visible){const [x,,z]=P5(14,-16);const p=(t-T.si)*.7;gS.children.forEach((b,i)=>{const a=(p*6.28)-i*.3;b.position.set(x+Math.cos(a)*1.3,1.0+.1*Math.sin(t*8+i),z+Math.sin(a)*1.0)})}}
  scC.material.emissiveIntensity=t>=T.catastrofe&&t<T.pruebalo?1.1+Math.sin(t*16):1.1;
  // luz: la red caída es más oscura
  M.luz(1-.32*k(t,T.nada,.6)*(1-k(t,T.morris3-.5,.6)));
};
""".replace('__T__', json.dumps(T)).replace('__NODOS__', json.dumps(NODOS)).replace('__CASA__', json.dumps(CASA))

MIT, RAND, CORNELL_ND = P(-4, 5, 1.8), P(4, 1.5, 1.8), P(3.5, 9, 1.8)
CUARTO = P(15.2, 8.4, 1.1)


def p01():
    S0, S1 = S_INI, T['para'] - .2; A.nueva(S0)
    b = (capitulo(S_INI, CARD1, 1, 'El gusano de Morris', 'MIT · CORNELL · 1988')
         + nr('EL ESTUDIANTE', 66, 180, 56, CARD1, T['gusano2'] - .1, cls='ol')
         + tt('ROBERT TAPPAN<br>MORRIS', 60, 250, 110, T['tappan'], T['gusano2'] - .1, color=ORO, cls='ol', st='line-height:1')
         + pin(T['morris'] + .3, T['copia'] - .3, CUARTO, 'R. T. MORRIS', 'estudiante de posgrado', dx=140, dy=-260, ac=ORO)
         + caja('LO QUE SUELTA: UN GUSANO', 64, 500, T['suelta'], T['gusano2'] - .1, fx='flip', cls='tt', st='font-size:56px')
         + tt('GUSANO', 60, 180, 150, T['gusano2'], S1, color=VERDE, cls='ol')
         + caja('SE COPIA SOLO', 64, 370, T['copia'] - .2, S1, fx='flip', cls='tt', st='font-size:66px')
         + vt('COMPUTADORA → COMPUTADORA', 66, 500, 60, T['computadora'], S1, color='#fff', r=40, st='background:rgba(0,0,0,.8);padding:10px 20px')
         + caja('NADIE LE TIENE QUE DAR CLIC', 64, 640, T['nadie'], S1, fx='flip', cls='rojo tt', st='font-size:52px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=A.g_capitulo(S_INI, CARD1) + GL(T['copia'] - .45), **KW)


def p02():
    S0, S1 = T['para'] - .2, T['problema'] - .55; A.nueva(S0)
    b = (tt('¿Y PARA QUÉ?', 60, 180, 110, T['para'], T['solto'] - .2, cls='ol')
         + vt('«SOLO PARA VER<br>SI PODÍA»', 66, 330, 80, T['amigo'] + .3, T['solto'] - .2, color='#fff', r=34, st='background:rgba(0,0,0,.8);padding:12px 22px')
         + nr('— SEGÚN SU AMIGO', 70, 520, 46, T['amigo'] + .5, T['solto'] - .2, color=ORO, cls='ol')
         + nr('LO SOLTÓ DESDE EL', 66, 180, 58, T['solto'], T['experimento'] - .4, cls='ol')
         + tt('MIT', 60, 250, 170, T['mit'], T['experimento'] - .4, color=ROJO, cls='ol')
         + caja('PARA QUE NO LO RASTREARAN<br>HASTA CORNELL', 64, 470, T['rastrearan'] - .3, T['experimento'] - .4, fx='flip', cls='tt', st='font-size:50px;line-height:1.04')
         + pin(T['mit'] + .3, T['experimento'] - .4, MIT, 'MIT', 'desde aquí', dx=160, dy=-240, ac=ROJO)
         + pin(T['cornell'], T['experimento'] - .4, CORNELL_ND, 'CORNELL', 'donde estudiaba', dx=160, dy=-200, ac=ORO)
         + nr('HASTA AQUÍ SUENA A…', 66, 180, 58, T['experimento'] - .3, S1, cls='ol')
         + tt('UN EXPERIMENTO', 60, 250, 110, T['experimento'], S1, color=ORO, cls='ol')
         + cintillo('1988', 'UN ESTUDIANTE CURIOSO PROBANDO ALGO', T['curioso'] - .5, S1))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['solto'] - .45, T['experimento'] - .55), **KW)


def p03():
    S0, S1 = T['problema'] - .55, T['morris2'] - .3; A.nueva(S0)
    b = (tt('EL PROBLEMA', 60, 180, 120, T['problema'] - .2, T['huecos'] - .1, color=ROJO, cls='ol')
         + nr('ENTRABA POR VARIOS HUECOS', 66, 180, 58, T['huecos'] - .5, S1, cls='ol')
         + caja('<b style="color:#ffcf3a">1</b> · SENDMAIL <span style="font-size:.6em;opacity:.8">· PROGRAMA DE CORREO</span>', 64, 270,
                T['sendmail'], S1, fx='flip', cls='tt', st='font-size:54px')
         + caja('<b style="color:#ffcf3a">2</b> · FINGER <span style="font-size:.6em;opacity:.8">· ¿QUIÉN ESTÁ CONECTADO?</span>', 64, 380,
                T['finger'], S1, fx='flip', cls='tt', st='font-size:54px')
         + caja('<b style="color:#ffcf3a">3</b> · CONTRASEÑAS DÉBILES', 64, 490, T['contrasenas'] - .2, S1, fx='flip', cls='rojo tt', st='font-size:54px')
         + vt('$ finger @mit.edu<br>$ mail -v ...<br>password: 123456', 66, 620, 52, T['sendmail'] + .4, S1, color=VERDE, r=40, st='background:rgba(0,0,0,.8);padding:12px 22px')
         + pin(T['huecos'], T['sendmail'] - .1, MIT, 'MIT', 'primera máquina', dx=260, dy=-170, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['problema'] - .5, T['contrasenas'] - .55), **KW)


def p04():
    S0, S1 = T['morris2'] - .3, T['infectada'] - 1.95; A.nueva(S0)
    b = (nr('MORRIS SABÍA QUE A SU GUSANO', 66, 180, 54, T['morris2'], T['entonces'] - .2, cls='ol')
         + tt('LO PODÍAN ENGAÑAR', 60, 250, 100, T['enganar'] - .3, T['entonces'] - .2, color=ORO, cls='ol')
         + vt('«AQUÍ YA ESTOY»', 66, 400, 80, T['aqui'], T['entonces'] - .2, color=VERDE, r=34, st='background:rgba(0,0,0,.8);padding:12px 22px')
         + caja('Y YA NO ENTRABA', 64, 540, T['entrara'] - .2, T['entonces'] - .2, fx='flip', cls='tt', st='font-size:56px')
         + pin(T['aqui'] + .1, T['entonces'] - .2, RAND, 'RAND', 'máquina ya infectada', dx=200, dy=-260, ac=VERDE)
         + nr('ENTONCES LE PUSO UNA REGLA', 66, 180, 56, T['entonces'], S1, cls='ol')
         + tt('1 DE CADA 7', 60, 250, 140, T['siete'] - .4, S1, color=ROJO, cls='ol')
         + caja('SE COPIABA IGUAL', 64, 450, T['copiaba'] - .1, S1, fx='flip', cls='rojo tt', st='font-size:62px')
         + vt('if random(7) == 0:<br>&nbsp;&nbsp;copiar_igual()', 66, 580, 56, T['regla'] + .2, S1, color=VERDE, r=40, st='background:rgba(0,0,0,.8);padding:12px 22px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['entonces'] - .45), **KW)


def p05():
    S0, S1 = T['infectada'] - 1.95, T['programacion'] - .5; A.nueva(S0)
    b = (caja('AUNQUE YA ESTUVIERA INFECTADA', 64, 180, S0 + .05, PAU0, fx='flip', cls='tt', st='font-size:56px')
         + tt('EL DESASTRE', 60, 180, 140, T['desastre'] - .3, T['comia'] - .2, color=ROJO, cls='ol')
         + el('❚❚ ESA REGLA', 64, 360, PAU0 + .05, PAU1, 'blink', cls='vt amb', st='font-size:84px;background:#000;padding:0 18px')
         + caja('SE INFECTABAN UNA Y OTRA VEZ', 64, 360, T['infectaban'] - .3, T['comia'] - .2, fx='flip', cls='rojo tt', st='font-size:54px')
         + nr('CADA COPIA SE COMÍA UN POQUITO', 66, 180, 56, T['comia'] - .2, S1, cls='ol')
         + num([[T['comia'], 0], [T['comia'] + .02, 100, round(T['nada'] - T['comia'], 2)]], 60, 260, 150, T['comia'], S1, f='i', pre='CPU ', suf='%', color=ROJO, cls='tt ca ol')
         + caja('HASTA QUE YA NO PODÍA HACER NADA', 64, 470, T['nada'] - .4, S1, fx='flip', cls='tt', st='font-size:50px')
         + pin(T['comia'] + .3, S1, P(4, 1.5, 3.4), 'COPIAS', 'una sobre otra', dx=230, dy=-180, ac=VERDE))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['desastre'] - .7, PAU1 - .05, T['comia'] - .45), **KW)


def p06():
    S0, S1 = T['programacion'] - .5, T['clifford'] - .45; A.nueva(S0)
    b = (nr('EN PROGRAMACIÓN SE PARECE A UN', 66, 180, 54, T['programacion'], T['casa'] - .6, cls='ol')
         + tt('FORK BOMB', 60, 250, 150, T['fork'], T['casa'] - .6, color=ROJO, cls='ol')
         + vt(':(){ :|:&amp; };:', 66, 450, 72, T['fork'] + .5, T['casa'] - .6, color=VERDE, r=30, st='background:rgba(0,0,0,.8);padding:10px 22px')
         + caja('UN PROCESO QUE SE COPIA Y SE COPIA<br>HASTA LLENAR LA COMPUTADORA', 64, 580, T['proceso'] - .2, T['casa'] - .6, fx='flip', cls='tt',
                st='font-size:44px;line-height:1.06')
         + nr('COMO SI A TU CASA LLEGARA…', 66, 180, 58, T['casa'] - .5, S1, cls='ol')
         + tt('UN INVITADO', 60, 250, 104, T['invitado'] - .1, S1, color=ORO, cls='ol')
         + tt('+ OTRO', 64, 380, 90, T['otro'], S1, color='#fff', cls='ol')
         + tt('+ OTRO', 64, 480, 90, T['otro2'], S1, color='#fff', cls='ol')
         + caja('YA NO CABES NI TÚ', 64, 610, T['cabes'] - .2, S1, fx='flip', cls='rojo tt', st='font-size:60px')
         + pin(T['cabes'], S1, P(CASA[0], CASA[1] + 1.8, 1.4), 'TÚ', 'afuera', dx=200, dy=-120, ac=ORO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['casa'] - .65), **KW)


def p07():
    S0, S1 = T['clifford'] - .45, T['morris3'] - .45; A.nueva(S0)
    b = (nr('CLIFFORD STOLL ESCRIBIÓ:', 66, 180, 56, T['clifford'], T['redes'] - .3, cls='ol')
         + num([[T['m2000'], 0], [T['m2000'] + .02, 2000, .9]], 56, 250, 170, T['m2000'], T['redes'] - .3, f='c', color=ROJO, cls='tt ca ol')
         + nr('COMPUTADORAS INFECTADAS', 66, 440, 56, T['m2000'] + .6, T['redes'] - .3, color=ORO, cls='ol')
         + caja(f'<div class="nr" style="font-size:30px;color:{ORO}">EN</div><div class="vt" style="font-size:110px;line-height:.9">'
                f'<span data-n=\'[[{T["m15"]},0],[{T["m15"] + .02},15,0.6]]\' data-f="i">0</span> HORAS</div>', 1360, 300, T['m15'] - .1, T['redes'] - .3, w=440)
         + caja('SE DICE QUE AL FINAL: ~6 MIL', 64, 540, T['m6'] - .3, T['redes'] - .3, fx='flip', cls='rojo tt', st='font-size:54px')
         + nr('PARA LIMPIARSE, LAS REDES REGIONALES', 66, 180, 52, T['redes'] - .25, S1, cls='ol', w=1240)
         + tt('SE DESCONECTARON', 60, 250, 110, T['desconectaron'], S1, color=ROJO, cls='ol')
         + caja('INTERNET, PARTIDO', 64, 400, T['partido'] - .3, S1, fx='flip', cls='tt', st='font-size:66px')
         + caja('POR VARIOS DÍAS', 64, 510, T['partido'] + .6, S1, fx='flip', cls='rojo tt', st='font-size:50px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['clifford'] - .4, T['redes'] - .55), **KW)


def p08():
    S0, S1 = T['morris3'] - .45, T['tres'] - .65; A.nueva(S0)
    b = (nr('Y MORRIS FUE EL', 66, 180, 58, T['morris3'], S1, cls='ol')
         + tt('PRIMER<br>CONDENADO', 60, 250, 120, T['condenado'] - .4, S1, color=ROJO, cls='ol', st='line-height:1')
         + caja('POR UN DELITO GRAVE', 64, 510, T['grave'] - .4, S1, fx='flip', cls='tt', st='font-size:54px')
         + caja('LEY DE FRAUDE INFORMÁTICO · EE. UU.', 64, 620, T['ley'] - .1, S1, fx='flip', cls='oro tt', st='font-size:48px;color:#2a1600')
         + pin(T['condenado'] + .3, S1, P(15, -6, 3.2), 'CULPABLE', 'Morris', dx=120, dy=-190, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['morris3'] - .4), **KW)


def fila(txt, val, y, t, o, col='#fff'):
    return el(f'<div class="vt" style="font-size:34px;color:{ORO}">{txt}</div><div class="vt" style="font-size:92px;line-height:.95;color:{col}">{val}</div>',
              66, y, t, o, 'wipe', .3, w=1100, cls='cj', st='padding:10px 26px')


def p09():
    S0, S1 = T['tres'] - .65, T['si'] - .35; A.nueva(S0)
    b = (tt('LA CONDENA', 60, 190, 90, S0 + .1, S1, color=ORO, cls='ol')
         + fila('LIBERTAD CONDICIONAL', '3 AÑOS', 320, T['tres'] - .1, S1)
         + fila('SERVICIO COMUNITARIO', '400 HORAS', 500, T['m400'] - .1, S1)
         + fila('MULTA', 'UNOS $10 MIL DÓLARES', 680, T['multa'], S1, col=ROJO)
         + pin(T['tres'], S1, P(15, -6, 1.2), 'R. T. MORRIS', 'acusado', dx=160, dy=-200, ac=ORO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['tres'] - .6), **KW)


def p10():
    S0, S1 = T['si'] - .35, T['numero'] - .45; A.nueva(S0)
    b = (leccion(T['si'], T['cuida'] - .3, 'SI PROGRAMAS ALGO QUE SE REPITE SOLO…', etiqueta='LECCIÓN', y=200)
         + vt('reintento()<br>proceso.lanza(otro)', 66, 440, 60, T['reintento'] - .1, T['cuida'] - .3, color=VERDE, r=40, st='background:rgba(0,0,0,.8);padding:12px 22px')
         + leccion(T['cuida'] - .25, S1, 'CUIDA TU «POR SI ACASO»', etiqueta='LECCIÓN', fx='cut', y=200)
         + pin(T['repite'], S1, P(14, -16, 3.2), 'SE REPITE SOLO', 'adentro de la caja', dx=230, dy=-200, ac=VERDE))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['si'] - .3), **KW)


def p11():
    S0, S1 = T['numero'] - .45, S_FIN; A.nueva(S0)
    b = (nr('UN NÚMERO MAL COLOCADO', 66, 180, 60, T['numero'], T['pruebalo'] - .3, cls='ol')
         + vt('if random(7) == 0', 66, 260, 72, T['colocado'], T['pruebalo'] - .3, color=VERDE, r=30, st='background:rgba(0,0,0,.8);padding:10px 22px')
         + nr('CONVIERTE UN EXPERIMENTO EN UNA', 66, 400, 52, T['catastrofe'] - 1.4, T['pruebalo'] - .3, cls='ol', w=1240)
         + tt('CATÁSTROFE', 60, 470, 130, T['catastrofe'], T['pruebalo'] - .3, color=ROJO, cls='ol')
         + leccion(T['pruebalo'] - .1, S1, 'PRUÉBALO PRIMERO EN UN SANDBOX', etiqueta='LECCIÓN', fx='cut', y=200)
         + caja('UN ESPACIO CERRADO DE DONDE NO SE PUEDE ESCAPAR', 64, 780, T['cerrado'] - .4, S1, fx='flip', cls='tt', st='font-size:44px')
         + pin(T['sandbox'], S1, P(14, -16, 3.4), 'SANDBOX', 'nada sale', dx=200, dy=-210, ac=CIAN))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['pruebalo'] - .4), **KW)


B = [S_INI, T['para'] - .2, T['problema'] - .55, T['morris2'] - .3, T['infectada'] - 1.95, T['programacion'] - .5, T['clifford'] - .45,
     T['morris3'] - .45, T['tres'] - .65, T['si'] - .35, T['numero'] - .45, S_FIN]
FS = [p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11]
PAGINAS = [(f'c1-{i + 1:02d}', round(B[i], 2), round(B[i + 1], 2), f) for i, f in enumerate(FS)]

if __name__ == '__main__':
    A.escribe(CAP, PAGINAS)
