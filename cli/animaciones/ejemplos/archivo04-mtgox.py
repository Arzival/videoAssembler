"""Archivo #04 · Mt. Gox (2014) · edición «VHS + Maqueta» vertical (archivo_corto.py).
Diorama: la casa de cambio con su ventanilla de retiros, fila, bóveda de monedas y una fuga por detrás; el escritorio de 2007 con cartas
y el dominio mtgox.com; las 10 torres (7 son de Mt. Gox); las letras M·T·G·O·X; la bancarrota con la cartera vieja; y la lección.
La cinta: abre en FEB. 24 2014, ◀◀ REW a 2007 en «En 2007», ▶▶ FF a la bancarrota, ❚❚ PAUSE en «199,999.99», ● REC en la lección.
Efectos por sección en `SFX` (cinta, bóveda, fila, compu vieja, sala de la bancarrota) → animaciones/efectos.json.
Uso: python3 cli/animaciones/ejemplos/archivo04-mtgox.py [ids…]   (SOLO_HTML=1 solo escribe los HTML)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import archivo_corto as A
A.configura(4)
from archivo_corto import el, tt, nr, vt, num, caja, pin, cintillo, leccion, urgente, W, ROJO, ORO, CIAN, AMBAR

VOZ = json.load(open(os.path.join(A.C['VOZ'], 'palabras.json')))['words'][-1]['end']
FIN = round(VOZ + 2.6, 2)
T = dict(magic=W('magic'), perdiendo=W('perdiendo'), b850=W('850'), razon=W('razon'), casi=W('casi'), robando=W('robando'), anos=W('anos'),
         dia=W('dia'), retiros=W('retiros'), poco=W('poco'), suspendio=W('suspendio'), blanco=W('blanco'),
         paso=W('paso'), y2014=W('2014'), gox=W('gox'), exchange=W('exchange'), cualquiera=W('cualquiera'), mas=W('mas', 20), m7=W('7', 20), m10=W('10'), operaciones=W('operaciones'),
         nombre=W('nombre'), magic2=W('magic', 28), gathering=W('gathering'), online=W('online'), exchange2=W('exchange', 30),
         en07=W('en', 33), y2007=W('2007'), jed=W('jed'), compro=W('compro'), dominio=W('dominio'), mtgox=W('mtgox.com'),
         queria=W('queria'), cartas=W('cartas', 38), acciones=W('acciones'), despues=W('despues', 40), libre=W('libre'), lanzo=W('lanzo'),
         y2011=W('2011'), vendio=W('vendio'), mark=W('mark'),
         al=W('al', 50), bancarrota=W('bancarrota'), faltaban=W('faltaban'), b850b=W('850', 52), semanas=W('semanas'), encontro=W('encontro'), c200=W('200'), cartera=W('cartera'),
         bueno=W('bueno'), exacto=W('199,999.99'), perdida=W('perdida'), bajo=W('bajo'), m650=W('a', W('bajo') + .1, fin=True),
         asi=W('asi', 68), juego=W('juego'), dinero=W('dinero'), redis=W('rediséñalo'), no=W('no', 74), seguridad=W('seguridad'), juguete=W('juguete'), FIN=FIN)
REW0, REW1 = T['en07'] - .05, T['y2007'] + .35
FF0, FF1 = T['al'] - .1, T['bancarrota'] + .1
PAU0, PAU1 = T['exacto'] - .1, T['perdida'] - .15
CARD = W('juguete', fin=True) + .25
T.update(REW0=REW0, REW1=REW1, FF0=FF0, FF1=FF1, PAU0=PAU0, PAU1=PAU1, CARD=CARD)
MODOS = [(0, 'PLAY'), (REW0, 'REW'), (REW1, 'PLAY'), (FF0, 'FF'), (FF1, 'PLAY'), (PAU0, 'PAUSE'), (PAU1, 'PLAY'),
         (T['asi'] - .1, 'REC'), (T['asi'] + .9, 'PLAY'), (CARD - .05, 'STOP'), (CARD + .4, 'EJECT')]
FECHAS = ([(0, 'FEB. 24 2014')] + [(REW0 + k * .12, f'{2014 - k}') for k in range(1, 7)]
          + [(REW1, '2007'), (T['lanzo'] - .3, '2010'), (T['y2011'] - .1, '2011'), (FF0, '2012'), (FF0 + .2, '2013'), (FF1, 'FEB. 28 2014'), (T['semanas'], 'MAR. 20 2014')])
RELOJ = [(0, REW0, 9 * 3600, 9 * 3600 + 30 * 60), (FF1, T['asi'], 11 * 3600, 12 * 3600)]
WARPS = [(REW0, REW1, 'rew', 7), (PAU0, PAU1, 'pausa')]
TICKER = 'MT. GOX  ·  RETIROS DETENIDOS  ·  850 MIL BITCOINS  ·  BANCARROTA  ·  CARTERA VIEJA: 199,999.99  ·  ARCHIVO 04  ·  '
KW = dict(ticker_txt=TICKER, modos=MODOS, fechas=FECHAS, reloj=RELOJ, warps=WARPS, ticker_fin=CARD)
GL = lambda *ts: [(t, .28, .6) for t in ts]
SFX = []


def S(t, tipo, dur=None, g=1, f=None):
    SFX.append({'t': round(t, 3), 'tipo': tipo, 'g': g, **({'dur': round(dur, 3)} if dur else {}), **({'f': f} if f else {})})


def P(s, f, y=0.0):
    r = .70710678
    return [round((s + f) * r, 3), y, round((f - s) * r, 3)]


MUNDO = r"""
const {caja,cil,bola,grupo,letrero,persona,cable,vive,brota,oscila,k,eo,eio,eb,h,mat,brillo,sombra}=M;
const T=__T__;
const R2=Math.SQRT1_2,P5=(s,f,y=0)=>[(s+f)*R2,y,(f-s)*R2];
const en5=(o,s,f,y=0)=>{const [x,yy,z]=P5(s,f,y);o.position.set(x,yy,z);return o};
const add5=(...os)=>{for(const o of os)M.scene.add(sombra(o));return os[0]};
const de=o=>{o.rotation.y=Math.PI/4;return o};
const ORO='#e8b84a',CAFE='#7a5c3e';
add5(caja(220,.4,220,'#ddd6c8',0,-.4,0));
const moneda=(c=ORO)=>cil(.32,.09,c,0,0,0,18);
// ---------------- la casa de cambio: fachada, ventanilla, fila, bóveda y fuga
const casa=de(en5(grupo(0,0,0,caja(7,.3,5.4,'#c9bfae'),caja(6.6,3.2,.35,'#efe9dc',0,.3,-1.6)),0,0));add5(casa);
const rot=letrero('MT. GOX',{w:3.6,h:.8,bg:'#22252b',fg:'#ffcf3a',grosor:.1});rot.position.set(0,3.7,-1.35);casa.add(rot);
const pant=letrero('EXCHANGE\nBTC / USD',{w:2.8,h:1.1,bg:'#22252b',fg:'#7fe0a0',grosor:.06});pant.position.set(-1.6,2.4,-1.4);casa.add(pant);
const blancoPant=letrero(' ',{w:2.8,h:1.1,bg:'#ffffff',fg:'#ffffff',grosor:.07});blancoPant.position.set(-1.6,2.4,-1.37);blancoPant.visible=false;casa.add(blancoPant);
const vent=grupo(1.5,.3,-1.4,caja(2.5,1.7,.1,'#2c2f35',0,.25,0));casa.add(vent);
const lRet=letrero('RETIROS',{w:2.2,h:.45,bg:'#3f8f5a',fg:'#f6f3ec',grosor:.06});lRet.position.set(0,2.2,.05);vent.add(lRet);
const persi=caja(2.5,1.7,.08,'#8e9197',0,0,.09);persi.position.set(0,1.95,.09);vent.add(persi);
const fila=[0,1,2,3,4,5].map(i=>{const p=persona(['#c9d3dc','#d9b38c','#b9c7a6','#d6a6a0','#9fb4c7','#e0d3a8'][i]);p.position.set(1.5+(i%2?.12:-.12),.3,-.5+i*.62);casa.add(p);return p});
const bov=de(en5(grupo(0,0,0,caja(5.6,.25,4,'#3a3d44')),-5,-1));add5(bov);
const pilas=[];for(let i=0;i<20;i++){const g=grupo(-2.3+(i%5)*1.15,.25,-1.2+Math.floor(i/5)*.82);for(let q=0;q<8;q++){const m=moneda(q%3?ORO:'#d9a437');m.position.y=.05+q*.1;g.add(m)}bov.add(g);pilas.push(g)}
const pT=(s,f,y)=>{const p=P5(s,f);return [p[0],y,p[2]]};
const tubo=cable([pT(-5,-3.2,.35),pT(-7,-5,.6),pT(-10,-8,.35)],.12,'#55585f');add5(tubo);
const ladron=en5(persona('#22252b'),-10.4,-8.4);add5(ladron);
const saco=en5(bola(.38,'#8c6f46',0,0,0,1),-10.9,-8);saco.position.y=.34;add5(saco);
const fuga=[0,1,2,3,4,5,6,7].map(()=>{const m=moneda();m.rotation.x=1.2;M.scene.add(sombra(m));m.visible=false;return m});
// ---------------- 7 de 10
const torres=[...Array(10)].map((_,i)=>{const es=i<7,x=P5(-14+(i%5)*2.1,13+Math.floor(i/5)*2.4);const g=grupo(x[0],0,x[2],caja(1.3,es?3.4:1,1.3,es?ORO:'#a8a59e'));add5(g);
 if(es){const l=letrero('GOX',{w:1,h:.36,bg:'#22252b',fg:'#ffcf3a',grosor:.04});l.position.set(0,1.7,.68);g.add(l)}g.rotation.y=Math.PI/4;return g});
// ---------------- letras M·T·G·O·X
const letras=['M','T','G','O','X'].map((c,i)=>{const l=letrero(c,{w:1.5,h:1.5,bg:'#22252b',fg:'#ffcf3a',grosor:.5});const g=grupo(0,0,0,l);l.position.y=.8;en5(g,6.6+i*1.7,-6);g.rotation.y=Math.PI/4;add5(g);return g});
// ---------------- 2007: escritorio con cartas y dominio
const mesa=de(en5(grupo(0,0,0,caja(5.2,.9,3.1,'#a8865f')),16,9));add5(mesa);
const comp=grupo(-1.2,.9,-.7,caja(1.25,.85,.8,'#e6dcc6'),caja(1,.08,.5,'#cfc6b0',0,0,.68));mesa.add(comp);
const sc=new THREE.Mesh(new THREE.BoxGeometry(1,.58,.02),brillo('#ffffff',.6));sc.position.set(0,.43,.41);comp.add(sc);
const dom=letrero('mtgox.com',{w:1.05,h:.3,bg:'#ffffff',fg:'#0a1f8f',grosor:.03});dom.position.set(0,.5,.42);comp.add(dom);
const jed=en5(persona('#6e8aa5'),15.4,10.5);add5(jed);
const carta=(i,x,z,c)=>{const g=letrero(i,{w:.82,h:1.15,bg:c,fg:'#f6f3ec',grosor:.03});g.rotation.x=-Math.PI/2+.05;g.position.set(x,.94,z);g.userData.s=1;mesa.add(g);return g};
const cartas=[['★','#8c3c33',.5,-.5],['♦','#2e5d8c',1.5,-.3],['♠','#3b7048',.8,.65],['♥','#8a6d2a',1.9,.8]].map(([i,c,x,z])=>carta(i,x,z,c));
const pc=grupo(0,0,0,letrero('CARTA  $ 4.20 ▲\nCARTA  $ 1.15 ▼',{w:2.6,h:.8,bg:'#22252b',fg:'#7fe0a0',grosor:.04}));en5(pc,17.6,8,1.6);pc.rotation.y=Math.PI/4;pc.userData.s=1;add5(pc);pc.visible=false;
const coinsM=[0,1,2,3,4].map(i=>{const m=moneda();m.position.set(.4+i*.42,.98,.1);m.userData.s=1;mesa.add(m);m.visible=false;return m});
const mark=en5(persona('#d7cdbb'),18.7,11.2);add5(mark);
const llave=grupo(0,0,0,letrero('LLAVES DEL SITIO',{w:2.2,h:.45,bg:'#ffcf3a',fg:'#2a1600',grosor:.05}));llave.rotation.y=Math.PI/4;llave.userData.s=1;add5(llave);llave.visible=false;
const LL0=new THREE.Vector3(...P5(15.6,10.6,1.55)),LL1=new THREE.Vector3(...P5(18.6,11.2,1.55));
// ---------------- la bancarrota: 85 lingotes (850 mil) y la cartera vieja
const hoyo=de(en5(grupo(0,0,0,caja(8.5,.2,6,'#efe9dc')),16,-7));add5(hoyo);
const LOTE=[...Array(85)].map((_,i)=>{const m=caja(.72,.32,.72,ORO,-3.5+(i%10)*.76,.2+.33*Math.floor(i/30),-2.2+(Math.floor(i/10)%3)*.8);hoyo.add(m);return m});
const gB=grupo(1,2.1,1.5,letrero('BANCARROTA',{w:3.4,h:.65,bg:'#d9483b',fg:'#f6f3ec',grosor:.1}));gB.userData.s=1;hoyo.add(gB);gB.visible=false;
const faltan=letrero('FALTAN',{w:1.7,h:.5,bg:'#22252b',fg:'#ffcf3a',grosor:.06});faltan.position.set(-2.4,.72,1.8);faltan.userData.s=1;hoyo.add(faltan);faltan.visible=false;
const cartera=de(en5(grupo(0,0,0,caja(2.6,.9,1.7,CAFE),caja(2.7,.13,1.8,'#5e4630',0,.9,0)),10.5,-12.5));add5(cartera);
const lCart=letrero('CARTERA VIEJA',{w:2.2,h:.35,bg:'#f6f3ec',fg:'#22252b',grosor:.04});lCart.position.set(0,.48,.88);cartera.add(lCart);
const tapa=cartera.children[1];
const cart20=[...Array(20)].map((_,i)=>{const m=caja(.5,.22,.5,ORO,(i%5-2)*.5,1.1+.23*Math.floor(i/5),0);cartera.add(m);m.userData.s=1;m.visible=false;return m});
// ---------------- lección: el juguete que ya mueve dinero
const base=de(en5(grupo(0,0,0,caja(6,.25,4.4,'#d9c79b')),22,-22));add5(base);
const jug=grupo(0,.25,0);['#d9483b','#3f6fb0','#e8b84a','#3f8f5a','#e8b84a','#d9483b'].forEach((c,i)=>{jug.add(caja(.85,.85,.85,c,-.9+(i%3)*.9,.85*Math.floor(i/3),.1))});base.add(jug);
const techo=new THREE.Mesh(new THREE.ConeGeometry(1.8,1.1,4),mat('#3f6fb0'));techo.position.set(0,2.25,.1);techo.rotation.y=Math.PI/4;jug.add(techo);
const din=[0,1,2,3,4,5,6,7].map(i=>{const m=moneda();m.position.set(-2.1+(i%4)*.25+(i>3?3.1:0),.3+.11*(i%4),1.4);base.add(m);m.userData.s=1;m.visible=false;return m});
const boveN=grupo(0,.25,0,caja(3.2,2.8,2.6,'#555a63'));const pta=new THREE.Mesh(new THREE.CylinderGeometry(.9,.9,.18,28),mat('#c8ccd2'));pta.rotation.x=Math.PI/2;pta.position.set(0,1.4,1.34);boveN.add(pta);
const lRe=letrero('REDISEÑADO',{w:2.6,h:.45,bg:'#3f8f5a',fg:'#f6f3ec',grosor:.05});lRe.position.set(0,3.2,1);boveN.add(lRe);base.add(boveN);boveN.visible=false;

const C=(s,f,Z,o={})=>{const [x,,z]=P5(s,f);return {x,y:o.y??1.4,z,Z,az:o.az??45,el:o.el??32,oy:o.oy??-.1}};
M.camara([[0,C(16,10,5.5,{y:1.3})],
 [T.perdiendo-.2,C(-5,-1,4.6,{y:1,el:38}),1.2],
 [T.casi-.1,C(-7,-4,6,{y:1,el:42}),1.2],
 [T.dia-.25,C(0,2.5,8,{y:1.7}),1.2],
 [T.suspendio-.1,C(-.8,.5,6.5,{y:2.4}),.9],
 [T.mas-.3,C(-10,17,10,{y:1.6,el:30}),1.1],
 [T.nombre-.2,C(10,-5,8,{y:1.2,el:26}),1.1],
 [T.REW1-.1,C(16,10.5,5.5,{y:1.3}),.5],
 [T.lanzo-.4,C(0,1,6,{y:1.5,el:34}),1.1],
 [T.y2011-.3,C(17,11.5,6,{y:1.2}),1],
 [T.FF1-.2,C(16,-5,9,{y:1.2,el:36}),1.0],
 [T.encontro-.3,C(11,-10.5,5.5,{y:1.2,el:34}),1.0],
 [T.perdida-.1,C(16,-5,9,{y:1.2,el:36}),1.0],
 [T.asi-.3,C(22,-20.5,6.5,{y:1.5,el:30}),1.1]]);

return t=>{
  const presente=t<T.REW0,era07=t>=T.REW1&&t<T.lanzo-.45;
  casa.visible=!era07;bov.visible=!era07;tubo.visible=!era07&&t<T.REW1;ladron.visible=presente;saco.visible=presente;
  casa.scale.setScalar(t>=T.lanzo-.45&&t<T.y2011?Math.max(.01,eb(k(t,T.lanzo-.45,.5))):1);
  // bóveda: se va vaciando; el rebobinado la rellena
  const vac=presente?Math.max(eio(k(t,T.perdiendo-.1,2.2))*.35,eio(k(t,T.casi,5))):1-k(t,T.REW0,T.REW1-T.REW0);
  pilas.forEach((g,i)=>{const n=Math.max(0,8-Math.floor(vac*8+h(i)*2*vac));g.children.forEach((m,q)=>m.visible=q<n)});
  fuga.forEach((m,i)=>{const u=((t*.8+i/8)%1+1)%1;const v=tubo.userData.curva.getPoint(u);m.position.set(v.x,v.y+.1,v.z);m.rotation.z=t*5+i;m.visible=t>=T.perdiendo&&presente});
  if(presente){ladron.rotation.y=Math.sin(t*2)*.3;saco.scale.setScalar(.7+eio(k(t,T.casi,5))*1.2)}
  // retiros: la persiana baja y la fila se queda
  const cerr=presente?eio(k(t,T.retiros-.1,.45)):0;persi.position.y=1.95-1.7*cerr;lRet.visible=!presente||t<T.retiros;
  fila.forEach((p,i)=>{p.position.y=.3+Math.max(0,Math.sin(t*(4+i)+i))*(cerr>.5?.1:0)});
  // página en blanco
  const bl=t>=T.blanco-.1&&t<T.paso-.1;blancoPant.visible=bl;pant.visible=!bl;rot.visible=!bl;
  torres.forEach((g,i)=>vive(g,t,T.mas+i*.14,T.nombre-.1,.35));
  letras.forEach((g,i)=>vive(g,t,[T.magic2,T.magic2+.25,T.gathering,T.online,T.exchange2][i],T.REW0+.3,.3));
  // escritorio
  jed.visible=t<T.perdiendo||(t>=T.jed-.1&&t<T.mark+1.3);
  cartas.forEach((c,i)=>{const a=t<T.perdiendo?.3+i*.2:T.queria+i*.12;c.visible=t<T.perdiendo||(t>=a&&t<T.lanzo+.4);if(c.visible)brota(c,t,a,.25)});
  pc.visible=t>=T.acciones-.2&&t<T.lanzo;if(pc.visible)brota(pc,t,T.acciones-.2,.3);
  coinsM.forEach((m,i)=>{const a=T.lanzo+.3+i*.1;m.visible=t>=a&&t<T.FF0;if(m.visible)brota(m,t,a,.25)});
  vive(mark,t,T.y2011-.2,T.FF0,.4);
  llave.visible=t>=T.vendio&&t<T.FF0;if(llave.visible){brota(llave,t,T.vendio,.3);llave.position.lerpVectors(LL0,LL1,eio(k(t,T.vendio+.2,.7)))}
  // bancarrota: los lingotes se van; 20 regresan con la cartera
  vive(hoyo,t,T.FF1-.5,T.asi+.2,.4);vive(cartera,t,T.FF1-.5,T.asi+.2,.4);
  gB.visible=t>=T.bancarrota&&t<T.asi;if(gB.visible)brota(gB,t,T.bancarrota,.28);
  faltan.visible=t>=T.faltaban&&t<T.asi;if(faltan.visible)brota(faltan,t,T.faltaban,.28);
  LOTE.forEach((m,i)=>{const a=T.b850b+.1+i*.017,tr=T.perdida-.1+(i-65)*.03,ida=eio(k(t,a,.3)),vu=i>=65?eio(k(t,tr,.3)):0;m.visible=ida<1||vu>0;m.scale.setScalar(Math.max(.01,1-ida+vu))});
  tapa.position.y=.9+.5*eio(k(t,T.encontro,.5));tapa.rotation.x=-.6*eio(k(t,T.encontro,.5));
  cart20.forEach((m,i)=>{const a=T.c200+i*.04;m.visible=t>=a&&t<T.perdida+.2;if(m.visible)brota(m,t,a,.2)});
  // lección
  vive(base,t,T.asi-.5,1e9,.5);
  din.forEach((m,i)=>{const a=T.dinero+i*.07;m.visible=t>=a&&t<T.redis;if(m.visible)brota(m,t,a,.2)});
  const r=t>=T.redis;jug.visible=!r;boveN.visible=r;if(r)boveN.scale.setScalar(Math.max(.01,eb(k(t,T.redis,.45))));
  if(!r&&t>=T.dinero)jug.rotation.z=Math.sin(t*14)*.012*k(t,T.dinero,.6);
  M.luz(1-.28*k(t,T.suspendio,.5)*(1-k(t,T.REW0,.3))-.22*k(t,T.FF1,.4)*(1-k(t,T.asi-.3,.4)));
};
""".replace('__T__', json.dumps(T))


def p1():
    S0, S1 = 0.0, T['dia'] - .3; A.nueva(S0)
    b = (nr('UNA PÁGINA PARA CAMBIAR', 70, 320, 58, 0.05, T['perdiendo'] - .15, cls='ol')
         + tt('CARTAS<br>DE MAGIC', 70, 400, 112, T['magic'] - .35, T['perdiendo'] - .15, color=ORO, cls='ol', st='line-height:1')
         + nr('TERMINÓ PERDIENDO', 70, 320, 62, T['perdiendo'], T['razon'] - .1, cls='ol')
         + num([[T['b850'], 0], [T['b850'] + .02, 850000, .9]], 60, 400, 150, T['b850'], T['razon'] - .1, f='c', color=ROJO, cls='tt ca ol')
         + caja('BITCOINS', 70, 570, T['b850'] + .95, T['razon'] - .1, fx='flip', cls='oro tt', st='font-size:72px;color:#2a1600')
         + pin(T['b850'] + .3, T['razon'] - .1, P(-5, -1, 1), 'LA BÓVEDA', 'se vacía', dx=90, dy=-260, ac=ROJO)
         + tt('¿LA RAZÓN?', 70, 320, 100, T['razon'], T['casi'] - .05, cls='ol')
         + nr('CASI TODOS SE LOS', 70, 320, 62, T['casi'], S1, cls='ol')
         + tt('VENÍAN<br>ROBANDO', 70, 400, 118, T['robando'], S1, color=ROJO, cls='ol', st='line-height:1')
         + caja('DESDE HACÍA AÑOS', 70, 650, T['anos'] - .3, S1, fx='flip', cls='tt', st='font-size:64px')
         + pin(T['robando'] + .1, S1, P(-10.4, -8.4, .7), 'LA FUGA', 'nadie la vio', dx=120, dy=-230, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['razon'] - .1), entra=False, **KW)


def p2():
    S0, S1 = T['dia'] - .3, T['nombre'] - .4; A.nueva(S0)
    b = (urgente(T['dia'], T['paso'] - .1, y=300)
         + caja('DETUVO LOS RETIROS', 70, 400, T['retiros'] - .3, T['suspendio'] - .1, fx='wipe', cls='nr', st='font-size:64px;padding:14px 28px')
         + tt('SUSPENDIÓ<br>TODO', 70, 400, 112, T['suspendio'], T['blanco'] - .05, color=ROJO, cls='ol', st='line-height:1')
         + tt('EN BLANCO', 70, 400, 128, T['blanco'], T['paso'] - .1, color='#ffffff', cls='ol')
         + pin(T['retiros'], T['blanco'] - .05, P(1, 2.2, 1.2), 'RETIROS', 'cerrados', dx=90, dy=260, ac=ROJO)
         + tt('2014', 70, 320, 190, T['y2014'], T['cualquiera'] - .1, color=ORO, cls='ol')
         + caja('MT. GOX', 70, 540, T['gox'] - .35, T['cualquiera'] - .1, fx='pop', cls='rojo tt', st='font-size:104px')
         + vt('EXCHANGE DE BITCOIN', 70, 700, 66, T['exchange'], T['cualquiera'] - .1, color='#fff', r=40, st='background:rgba(0,0,0,.8);padding:10px 20px')
         + nr('MOVÍA MÁS DE', 70, 320, 62, T['mas'], S1, cls='ol')
         + tt('7 DE CADA 10', 70, 400, 100, T['m7'], S1, color=ORO, cls='ol')
         + caja('OPERACIONES DE BITCOIN EN EL MUNDO', 70, 1090, T['operaciones'], S1, fx='flip', cls='tt', st='font-size:38px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['y2014'] - .3, T['mas'] - .15), **KW)


def p3():
    S0, S1 = T['nombre'] - .4, REW0; A.nueva(S0)
    b = (nr('SU NOMBRE VIENE DE', 70, 320, 60, T['nombre'], S1, cls='ol')
         + tt('<b style="color:#ffcf3a">M</b>AGIC <b style="color:#ffcf3a">T</b>HE<br><b style="color:#ffcf3a">G</b>ATHERING<br><b style="color:#ffcf3a">O</b>NLINE<br>E<b style="color:#ffcf3a">X</b>CHANGE',
              70, 400, 112, T['magic2'], S1, cls='ol', st='line-height:1'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['nombre'] - .35), **KW)


def p4():
    S0, S1 = REW0, T['despues'] - .35; A.nueva(S0)
    b = (tt('2007', 70, 320, 200, T['y2007'], T['jed'] - .05, color=ORO, cls='ol')
         + nr('JED', 70, 320, 66, T['jed'], T['queria'] - .1, cls='ol')
         + tt('McCALEB', 70, 390, 136, T['jed'] + .3, T['queria'] - .1, color=ORO, cls='ol')
         + caja('COMPRÓ EL DOMINIO', 70, 570, T['compro'], T['queria'] - .1, fx='flip', cls='tt', st='font-size:54px')
         + vt('mtgox.com', 70, 690, 110, T['mtgox'] - .1, T['queria'] - .1, color='#7fe0a0', r=40, st='background:rgba(0,0,0,.8);padding:6px 24px')
         + pin(T['jed'] + .4, T['queria'] - .1, P(15.4, 10.5, 1), 'JED McCALEB', '2007', dx=-260, dy=240, ac=ORO)
         + nr('QUERÍA CAMBIAR CARTAS', 70, 320, 58, T['queria'], S1, cls='ol')
         + tt('COMO SI<br>FUERAN<br>ACCIONES', 70, 400, 104, T['cartas'] + .3, S1, color=ORO, cls='ol', st='line-height:1'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(REW1 - .05), **KW)


def p5():
    S0, S1 = T['despues'] - .35, FF0; A.nueva(S0)
    b = (nr('AÑOS DESPUÉS, EL DOMINIO', 70, 320, 54, T['despues'], T['lanzo'] - .1, cls='ol')
         + tt('SEGUÍA LIBRE', 70, 400, 96, T['libre'] - .35, T['lanzo'] - .1, color='#7fe0a0', cls='ol')
         + nr('AHÍ MISMO LANZÓ', 70, 320, 62, T['lanzo'] - .1, T['y2011'] - .15, cls='ol')
         + caja('EL EXCHANGE DE BITCOIN', 70, 400, T['lanzo'] + .25, T['y2011'] - .15, fx='flip', cls='oro tt', st='font-size:62px;color:#2a1600')
         + tt('2011', 70, 320, 190, T['y2011'], T['mark'] - .1, color=ORO, cls='ol')
         + nr('SE LO VENDIÓ A', 70, 320, 62, T['vendio'], S1, cls='ol')
         + tt('MARK<br>KARPELÈS', 70, 400, 136, T['mark'], S1, color=ORO, cls='ol', st='line-height:1')
         + pin(T['mark'] + .2, S1, P(18.7, 11.2, 1), 'NUEVO DUEÑO', '2011', dx=-340, dy=240, ac=ORO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['lanzo'] - .4, T['y2011'] - .3), **KW)


def p6():
    S0, S1 = FF0, T['asi'] - .3; A.nueva(S0)
    b = (caja('BANCARROTA', 70, 320, T['bancarrota'], T['semanas'] - .1, fx='pop', cls='rojo tt', st='font-size:96px')
         + nr('LE FALTABAN UNOS', 70, 480, 60, T['faltaban'], T['semanas'] - .1, cls='ol')
         + num([[T['b850b'], 0], [T['b850b'] + .02, 850000, .8]], 60, 550, 140, T['b850b'], T['semanas'] - .1, f='c', color=ROJO, cls='tt ca ol')
         + nr('BITCOINS', 70, 710, 66, T['b850b'] + .9, T['semanas'] - .1, color=ORO, cls='ol')
         + nr('SEMANAS DESPUÉS ENCONTRÓ', 70, 320, 52, T['semanas'], T['bueno'] - .1, cls='ol')
         + tt('CASI 200 MIL', 70, 400, 98, T['c200'] - .2, T['bueno'] - .1, color=ORO, cls='ol')
         + caja('EN UNA CARTERA VIEJA', 70, 560, T['cartera'] - .3, T['bueno'] - .1, fx='flip', cls='tt', st='font-size:58px')
         + pin(T['cartera'], T['bueno'] - .1, P(10.5, -12.5, 1.1), '¿Y ESTO?', 'cartera olvidada', dx=-180, dy=240, ac=ORO)
         + tt('BUENO…', 70, 320, 120, T['bueno'], PAU0 - .05, color='#fff', cls='ol')
         + tt('199,999.99', 70, 400, 116, PAU0 + .02, PAU1, color=ORO, cls='ol')
         + el('❚❚ CON TODO Y DECIMALES', 70, 1010, PAU0 + .05, PAU1, 'blink', cls='vt amb', st='font-size:62px;background:#000;padding:0 18px')
         + nr('Y LA PÉRDIDA BAJÓ A', 70, 320, 60, T['perdida'], S1, cls='ol')
         + num([[T['m650'], 850000], [T['m650'] + .02, 650000, .7]], 60, 400, 150, T['m650'], S1, f='c', color=ROJO, cls='tt ca ol')
         + caja('BITCOINS', 70, 570, T['m650'] + .8, S1, fx='flip', cls='oro tt', st='font-size:72px;color:#2a1600'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(FF1 - .05, PAU1 - .05), **KW)


def p7():
    S0, S1 = T['asi'] - .3, FIN; A.nueva(S0)
    b = (leccion(T['asi'], T['redis'] - .1, '¿TU PROYECTO EMPEZÓ COMO UN JUEGO Y YA MUEVE DINERO DE VERDAD?')
         + leccion(T['redis'] - .08, CARD, 'REDISÉÑALO', fx='cut')
         + caja('NO LO DEJES CON LA SEGURIDAD<br>DE CUANDO ERA UN JUGUETE', 70, 1000, T['no'] - .1, CARD, fx='flip', cls='oro tt', st='font-size:46px;line-height:1.04;color:#2a1600')
         + pin(T['dinero'], T['redis'] - .1, P(22, -22, 2), 'SIGUE SIENDO UN JUGUETE', 'ya con dinero adentro', dx=-420, dy=260, ac=ROJO)
         + A.tarjeta_final(CARD, 4, 'MT. GOX'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['redis'] - .1, CARD - .05), sale=False, **KW)


PAGINAS = [('p1-gancho', 0.0, T['dia'] - .3, p1), ('p2-caida', T['dia'] - .3, T['nombre'] - .4, p2), ('p3-nombre', T['nombre'] - .4, REW0, p3),
           ('p4-cartas', REW0, T['despues'] - .35, p4), ('p5-venta', T['despues'] - .35, FF0, p5), ('p6-bancarrota', FF0, T['asi'] - .3, p6), ('p7-leccion', T['asi'] - .3, FIN, p7)]

# ───────── efectos por sección: siseo de cinta todo el video + el sonido de cada lugar de la historia
S(0, 'cinta', FIN, g=.3)
# gancho: cartas sobre la mesa; luego la bóveda, una fuga lenta y la tensión que sube
S(.05, 'clunk', g=.5)
for i in range(4):
    S(.3 + i * .2, 'carta', g=.55)
S(T['perdiendo'] - .2, 'dron', T['dia'] - T['perdiendo'], f=55, g=.4)
for i in range(11):
    S(T['perdiendo'] + i * .65, 'moneda', g=.3)
S(T['robando'], 'sub', g=.8)
# la caída: la fila que se inquieta, la persiana y el silencio de la página en blanco
S(T['dia'] - .2, 'gente', T['blanco'] - T['dia'] + .4, g=.45)
S(T['retiros'] - .1, 'persiana', .45, g=.8)
S(T['suspendio'], 'sub', g=.7); S(T['blanco'], 'cierra', g=.4)
S(T['y2014'], 'clunk', g=.5)
S(T['mas'] - .2, 'pc', T['nombre'] - T['mas'], g=.4)
S(T['m7'], 'sub', g=.5)
# el nombre: cada letra se estampa
for t_ in (T['magic2'], T['magic2'] + .25, T['gathering'], T['online'], T['exchange2']):
    S(t_, 'sello', g=.5)
# 2007: la cinta rebobina a un cuarto con una compu vieja, teclas y cartas
S(REW0, 'clunk', g=.6); S(REW0 + .03, 'rew', REW1 - REW0, g=.6); S(REW1, 'clunk', g=.6)
S(REW1, 'pc', T['y2011'] - REW1, g=.5)
S(T['compro'], 'maquina', .9, g=.5); S(T['mtgox'] - .1, 'maquina', .5, g=.5)
for i in range(4):
    S(T['queria'] + i * .12, 'carta', g=.55)
# la venta: monedas de verdad y el trato
S(T['lanzo'] + .3, 'moneda', g=.5); S(T['lanzo'] + .5, 'moneda', g=.5); S(T['lanzo'] + .7, 'moneda', g=.5)
S(T['vendio'] + .2, 'llave', g=.6); S(T['mark'], 'sello', g=.6)
# bancarrota: sala vacía, sello y la tensión; el cofre viejo y la lluvia de monedas
S(FF0, 'clunk', g=.6); S(FF0 + .03, 'rew', FF1 - FF0, g=.5); S(FF1, 'clunk', g=.6)
S(FF1, 'dron', T['asi'] - FF1, f=49, g=.5)
S(T['bancarrota'], 'sello', g=.9); S(T['b850b'] + .1, 'sub', g=.8)
S(T['encontro'], 'cofre', g=.8)
for i in range(12):
    S(T['c200'] + i * .06, 'moneda', g=.4)
S(PAU0, 'clunk', g=.6); S(PAU1, 'clunk', g=.6)
for i in range(5):
    S(T['perdida'] - .1 + i * .12, 'moneda', g=.35)
S(T['m650'], 'sub', g=.7)
# lección: la casetera graba y todo se calma
S(T['asi'] - .1, 'clunk', g=.6); S(T['asi'], 'pad', T['redis'] - T['asi'] + 1, f=110, g=.45)
S(T['redis'], 'sub', g=.6); S(CARD - .05, 'clunk', g=.6); S(CARD + .4, 'clunk', g=.5)

if __name__ == '__main__':
    os.makedirs(A.C['OUT'], exist_ok=True)
    json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(A.C['OUT'], 'efectos.json'), 'w'), indent=0)
    A.escribe(PAGINAS, FIN, ocultar=[(CARD, FIN + 1)])
    print(f'FIN {FIN} · {len(SFX)} efectos')
