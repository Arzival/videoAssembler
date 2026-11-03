"""YouTube · Archivo #01 «5 errores de programación» · Nº 3 Ariane 5 (294.3–463.5 s). Estilo VHS + Maqueta horizontal.
Diorama a lo largo del pasillo (s): A) plataforma de lanzamiento con el Ariane 5 y el Ariane 4 (s≈0) · B) el laboratorio de
bits: caja de 64 bits y cajita de 16 donde el número no cabe, y una PC normal (s≈16–22) · C) el coche viejo y su odómetro
de 5 dígitos que pasa de 99,999 a 00000 (s≈30) · D) las 7 variables con 4 candados y los dos sistemas de navegación
gemelos que fallan a la vez (s≈45–49) · E) adelanto del siguiente caso (s≈60). La cinta rebobina al Ariane 4, se congela
en la autodestrucción, graba la lección (● REC) y adelanta al siguiente capítulo.
Uso: python3 cli/animaciones/ejemplos/yt-archivo01-c3-ariane.py [c3-01 …]
"""
import json, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import archivo_largo as A
from archivo_largo import el, tt, nr, num, caja, pin, cintillo, leccion, perdidas, capitulo, W, frase, ROJO, ORO, CIAN
from vhs import barra

CAP = 'c3-ariane'
S0C, S1C = 294.3, 463.5
T = dict(junio=W('junio', 297), europa=W('europa', 299), a5=W('airline', 302), grande=W('grande', 305), rapido=W('rapido', 306),
         a4=W('airline', 307), llevaba=W('llevaba', 308), cuatro=W('4', 308.5), satelites=W('satelites', 309), despega=W('despega', 311),
         s37=W('37', 312), desvia=W('desvia', 314), romperse=W('romperse', 316), autod=W('autodestruye', 317), error=W('error', 319),
         numero=W('numero', 320), ahorrar=W('ahorrar', 322), reutilizo=W('reutilizo', 324), navegacion=W('navegacion', 326),
         a4b=W('airline', 327), funcionado=W('funcionado', 329), problema=W('problema', 331), a5b=W('airline', 332), rapido2=W('rapido', 334),
         valor=W('valor', 335), horizontal=W('horizontal', 336), visto=W('visto', 340), ese=W('ese', 342), grande2=W('grande', 344),
         b64=W('64', 345), convertia=W('convertia', 349), chiquito=W('chiquito', 350), b16=W('16', 351), cabia=W('cabia', 353),
         desbordo=W('desbordo', 354), imagina=W('imagina', 357), odometro=W('odometro', 357), digitos=W('digitos', 360), llega=W('llega', 361),
         avanzas=W('avanzas', 364), uno=W('uno', 365), cero=W('cero', 366), coche=W('coche', 368), verdad=W('verdad', 370),
         desbordamiento=W('desbordamiento', 372), entero=W('entero', 373), m32=W('32', 378), numcoh=W('numero', 379), caja=W('caja', 383),
         en=W('en', 386), normal=W('normal', 387), raro=W('raro', 389), cohete3=W('cohete', 390), miles=W('miles', 391), desastre=W('desastre', 394),
         y_=W('y', 395), nadie=W('nadie', 395), protegieron=W('protegieron', 397), todas=W('todas', 401), cuatro2=W('4', 401), siete=W('7', 402),
         cargar=W('cargar', 405), cuando=W('cuando', 408), desbordo2=W('desbordo', 408), apago=W('apago', 409), aqui=W('aqui', 411),
         respaldo=W('respaldo', 413), identico2=W('identico', 415.5), fallo=W('fallo', 416), momento=W('momento', 419), sin=W('sin', 420),
         error2=W('error', 424), vuelo=W('vuelo', 426), giro=W('giro', 426), motores=W('motores', 427), giro2=W('giro', 429.5),
         rompio2=W('rompio', 430), destruyo=W('destruyo', 432), mas=W('mas', 433), m370=W('370', 434), segundos=W('segundos', 437),
         asi=W('asi', 439), pruebas=W('pruebas', 443), copia=W('copia', 447), hasta=W('hasta', 452), siguiente=W('siguiente', 455),
         m500=W('500', 457), m45=W('45', 460))
T['tE1'] = round(T['autod'] - .05, 2)          # primera autodestrucción
T['tE2'] = round(T['destruyo'] - .45, 2)       # segunda: la pausa congela la bola de fuego ya grande
REW0, REW1 = 322.0, 323.0
PAU0, PAU1 = T['destruyo'], 433.35
R2 = math.sqrt(.5)
P = lambda s, f, y=0: [round((s + f) * R2, 3), y, round((f - s) * R2, 3)]

MODOS = [(S0C, 'PLAY'), (REW0, 'REW'), (REW1, 'PLAY'), (331.0, 'FF'), (331.5, 'PLAY'), (PAU0, 'PAUSE'), (PAU1, 'PLAY'),
         (T['asi'], 'REC'), (452.4, 'PLAY'), (T['siguiente'], 'FF')]
FECHAS = ([(S0C, 'JUN. 04 1996')] + [(REW0 + k * .11, f'---. -- {1995 - k}') for k in range(8)] + [(REW1, '---. -- 1988'), (331.0, 'JUN. 04 1996'),
          (T['siguiente'], '---. -- 2012')])
WARPS = [(REW0, REW1, 'rew', 6), (PAU0, PAU1, 'pausa')]
GLITCH = A.g_capitulo(S0C, 297.25) + [(REW1 - .05, .3, .9), (420.0, .3, .9), (T['tE1'], .25, .6), (T['tE2'], .25, .7), (342.1, .2, .4), (395.2, .2, .4)]

MUNDO = r"""
const {caja,cil,cono,bola,grupo,letrero,persona,cable,crece,hunde,vive,brota,cae,k,eo,eio,eb,h,mat,brillo,sombra}=M;
const T=__T__, REW1=__REW1__;
const add=add3, P=P3, en=en3;
add(caja(160,.4,160,'#ddd6c8',0,-.4,0));
// ---------------- A) plataforma de lanzamiento (s=0) y Ariane 4 (s=-3.2)
const pad=add(en(plataforma3(3,5.6),0,0));
const pad4=add(en(plataforma3(2.2,2.4),3.6,.2));
const a5=ariane5(1);const piv=grupo(0,0,0,a5.g);add(piv);
const a4=ariane4(.82);add(en(a4,3.6,.2,.5));a4.userData.s=1;
const sats=[0,1,2,3].map(i=>{const s=satelite3();add(s);s.userData.s=1;const a=i*Math.PI/2+.6;en(s,Math.cos(a)*.95,Math.sin(a)*.95,4.6+(i%2)*.35);return s});
const nubes=[[-7,-1,8.2,1.3],[-1.5,-3,9.6,1],[2.6,1,11.6,1.2],[-5,2,11.2,.9],[3.5,-2,7.6,1.1],[-8.5,0,12.4,1]].map(([s,f,y,z])=>add(en(nube3(z),s,f,y)));
nubes.forEach(n=>n.traverse(m=>{if(m.isMesh)m.castShadow=false}));
// caja de navegación que se copia del Ariane 4 al 5
const nav4=add(caja(.55,.38,.45,'#d9a441',0,0,0));en(nav4,3.6,.2,3.9);nav4.userData.s=1;
const nav5=add(caja(.55,.38,.45,'#ffcf3a',0,0,0,{emissive:'#ffcf3a',emissiveIntensity:.35}));nav5.userData.s=1;
// explosiones (1: primer vuelo, 2: segundo)
const boomKit=()=>{const f=grupo(0,0,0,bola(1,'#ffb03a',0,0,0,1),bola(.62,'#fff1a8',0,0,0,1));f.children[0].material=brillo('#ff9a2a',.9);f.children[1].material=brillo('#fff1a8',1.2);add(f);f.visible=false;
  const r=[...Array(14)].map((_,i)=>{const o=caja(.22+h(i)*.3,.2+h(i+9)*.45,.2,i%3?'#f2efe8':(i%2?'#d9483b':'#2b4fa8'));add(o);o.visible=false;return o});
  const hu=[...Array(7)].map((_,i)=>{const b=bola(.75,'#9a948c',0,0,0,1);add(b);b.visible=false;return b});return {f,r,hu}};
const B1=boomKit(),B2=boomKit();
const boom=(K,t,tE,c,fin)=>{const d=t-tE,on=d>0&&t<fin;
  K.f.visible=on&&d<1.5;if(K.f.visible){K.f.position.set(c[0],c[1],c[2]);const p=eo(k(t,tE,.45));K.f.scale.setScalar(Math.max(.01,(.3+p*2.6)*(1-k(t,tE+1.0,.5))))}
  K.r.forEach((o,i)=>{o.visible=on;if(!on)return;const a=h(i)*6.283,v=1.6+h(i+3)*2.4,dd=Math.min(d,4);
    const y=Math.max(.2,c[1]+(1.8+h(i+7)*2.4)*dd-1.9*dd*dd);o.position.set(c[0]+Math.cos(a)*v*dd,y,c[2]+Math.sin(a)*v*dd);o.rotation.set(d*3+i,d*2.2,d*1.4)});
  K.hu.forEach((b,i)=>{const dd=d-.2-.12*i;b.visible=on&&dd>0;if(!b.visible)return;b.position.set(c[0]+(h(i)-.5)*2.2,c[1]+dd*.5,c[2]+(h(i+5)-.5)*2.2);b.scale.setScalar(Math.min(1.8,.4+dd*.55))})};
// ---------------- B) laboratorio de bits (s≈15.5 y 19) + PC normal (s=22.5)
const B64=bandeja3(8);add(en(B64.g,15.5,0));
const B16=bandeja3(4);add(en(B16.g,19,0));
const l64=letrero('64 BITS',{w:2.4,h:.55,bg:'#22252b',fg:'#f6f3ec',grosor:.08});const g64=grupo(0,0,0,l64);en(g64,15.5,1.9);g64.rotation.y=Math.PI/4;g64.userData.s=1;add(g64);
const l16=letrero('16 BITS',{w:1.6,h:.5,bg:'#22252b',fg:'#7fd6ff',grosor:.08});const g16=grupo(0,0,0,l16);en(g16,19,1.3);g16.rotation.y=Math.PI/4;g16.userData.s=1;add(g16);
const NB=22;
const bits=[...Array(NB)].map((_,i)=>{const b=caja(.27,.22,.27,'#ffcf3a',0,0,0,{emissive:'#ffb000',emissiveIntensity:.45});b.rotation.y=Math.PI/4;add(b);return b});
const pos64=i=>{const [ss,ff]=B64.celdas[i];return P(15.5+ss,ff,.2)};
const pos16=i=>{if(i<16){const [ss,ff]=B16.celdas[i];return P(19+ss,ff,.2)}const j=i-16;return P(18.6+(j%3)*.4,-.2+Math.floor(j/3)*.4,.45)};
const suelo=i=>{const j=i-16;return P(19.9+(j%3)*.55+h(j)*.3,1.0+Math.floor(j/3)*.7+h(j+4)*.4,.11)};
const pc=grupo(0,0,0,caja(1.8,.75,.9,'#c9b79c'),caja(.9,.62,.08,'#2b2e35',0,.75,-.15),caja(.2,.12,.2,'#2b2e35',0,.75,-.15),persona('#e8e2d6',0,.75));
const pant=letrero('-21,436',{w:.8,h:.5,bg:'#0b1a10',fg:'#69d17c',grosor:.02,fam:'Manrope',peso:800});pant.position.set(0,.84,-.1);pc.add(pant);
const pcg=grupo(0,0,0,pc);pc.rotation.y=Math.PI/4;pc.position.set(0,0,0);pcg.position.set(...P(22.5,0));pcg.userData.s=1;add(pcg);
// ---------------- C) coche viejo y odómetro (s≈30–34)
const car=coche3();car.g.rotation.y=Math.PI/4;add(car.g);car.g.userData.s=1;
const caseta=grupo(0,0,0,caja(4.9,1.7,.6,'#2b2e35',0,.5,0),caja(.2,.5,.3,'#5a5e66',-2.0,0,0),caja(.2,.5,.3,'#5a5e66',2.0,0,0),caja(4.5,.34,.16,'#2b2e35',0,1.5,.36),caja(4.5,.34,.16,'#2b2e35',0,.86,.36));
const kms=letrero('KM',{w:.7,h:.38,bg:'#2b2e35',fg:'#ffcf3a',grosor:.04});kms.position.set(1.95,2.22,.1);caseta.add(kms);
const tit=letrero('ODÓMETRO',{w:2.2,h:.36,bg:'#2b2e35',fg:'#f6f3ec',grosor:.04});tit.position.set(-1.0,2.22,.1);caseta.add(tit);
const tambores=[...Array(5)].map((_,i)=>{const d=tambor3(.42,.66,.27);d.g.position.set(-1.64+i*.82,1.35,0);caseta.add(d.g);return d});
const odo=grupo(0,0,0,caseta);en(odo,33.6,-.6);odo.rotation.y=Math.PI/4;odo.userData.s=1.15;add(odo);
const perdido=letrero('1',{w:.6,h:.34,bg:'#d9483b',fg:'#f6f3ec',grosor:.05,fam:'Manrope',peso:800});const gp=grupo(0,0,0,perdido);gp.rotation.y=Math.PI/4;add(gp);gp.visible=false;
const camino=add(caja(10,.03,1.6,'#b8b1a5',0,0,0));en(camino,30,1.8,.0);camino.rotation.y=Math.PI/4;
// ---------------- D) 7 variables, candados, navegación gemela (s≈45–51)
const slots=[...Array(7)].map((_,i)=>{const g=grupo(0,0,0,caja(.72,.45,.72,i===6?'#f0d9cf':'#e9e3d6',0,0,0,{emissive:'#000'}));
  const l=letrero(i===6?'VEL.H':'V'+(i+1),{w:.62,h:.22,bg:'#22252b',fg:i===6?'#ff8a7a':'#f6f3ec',grosor:.03});l.position.set(0,.1,.37);g.add(l);
  en(g,45.2+i*.92,1.3);g.rotation.y=Math.PI/4;g.userData.s=1;add(g);return g});
const locks=[0,1,2,3].map(i=>{const c=candado3();c.rotation.y=Math.PI/4;add(c);c.userData.s=1;return c});
const sri1=compu3('SRI 1 · NAVEGACIÓN',1.7),sri2=compu3('SRI 2 · RESPALDO',1.7),obc=compu3('COMPUTADORA',1.5,1.0,1.0,'#b9c3cc');
[[sri1,46.6],[sri2,48.8],[obc,51.0]].forEach(([c,s])=>{en(c.g,s,-2.4);c.g.rotation.y=Math.PI/4;c.g.userData.s=1;add(c.g)});
const cab=[cable([P(46.6,-1.6,.25),P(47.6,-.6,.08),P(48.8,-.6,.08),P(51.0,-1.6,.25)],.05,'#2f3237'),cable([P(48.8,-1.6,.25),P(49.9,-1.2,.08),P(51.0,-1.6,.25)],.05,'#2f3237')];
cab.forEach(c=>add(c));
// ---------------- E) adelanto: la bolsa y un reloj (s≈61)
const bolsa=grupo(0,0,0,caja(3.2,.3,2,'#e6e1d6'),caja(3.0,.25,1.8,'#d6d1c6',0,1.9,0));
for(let i=0;i<6;i++)bolsa.add(cil(.12,1.6,'#f2efe8',-1.25+i*.5,.3,.7,8));
const lb=letrero('BOLSA',{w:1.8,h:.4,bg:'#22252b',fg:'#f6f3ec',grosor:.05});lb.position.set(0,2.15,.92);bolsa.add(lb);
en(bolsa,61.6,-.4);bolsa.rotation.y=Math.PI/4;bolsa.userData.s=1;add(bolsa);
const rl=M.reloj(.6);const poste=grupo(0,0,0,cil(.06,2.0,'#5a5e66'),rl.g);rl.g.position.y=2.4;en(poste,59.3,1.0);poste.rotation.y=Math.PI/4;poste.userData.s=1;add(poste);

// estado del Ariane 5 en el tiempo t (global)
const posA5=t=>{
  if(t>=T.sin-.06&&t<T.tE2+.02)return 10;
  if(t>=T.despega&&t<T.tE1+.02){const d=t-T.despega;return .5+.55*d*d/(1+.1*d)}
  return .5};
const Q=new THREE.Quaternion();
return t=>{
  // --- Ariane 5
  const vuelo1=t>=T.despega&&t<T.tE1, vuelo2=t>=T.sin-.06&&t<T.tE2;
  const destruido=(t>=T.tE1&&t<REW1)||t>=T.tE2;
  piv.visible=!destruido;
  const y=posA5(t);en(piv,0,0,y);
  let ang=0;
  if(vuelo1)ang=-.42*eio(k(t,T.desvia,1.6))-.5*eio(k(t,T.romperse,1.2));
  if(vuelo2)ang=-1.15*eio(k(t,T.giro2,.9));
  piv.quaternion.copy(Q.setFromAxisAngle(EJE_F3,ang));
  const roto=vuelo1?k(t,T.romperse,1.1):vuelo2?k(t,T.rompio2,1.0):0;
  a5.bL.position.set(.72+roto*1.6,-roto*.8,0);a5.bL.rotation.z=-roto*1.1;a5.bR.position.set(-.72-roto*1.6,-roto*.8,0);a5.bR.rotation.z=roto*1.1;
  a5.tob.rotation.z=vuelo2?.55*eio(k(t,T.giro,.7)):0;
  // satélites (solo antes del despegue)
  sats.forEach((s,i)=>vive(s,t,T.cuatro+.15*i,T.despega-.1,.35));
  // Ariane 4 y su plataforma (aparecen al compararlos)
  vive(a4,t,T.grande-.2);
  // caja de navegación: aparece en el Ariane 4 y su copia vuela al 5
  vive(nav4,t,T.reutilizo-.1,342.5,.35);
  const pv=k(t,T.navegacion,1.4),q0=P(3.6,.2,3.9),q1=P(0,0,3.3);
  nav5.visible=t>=T.navegacion&&t<342.5;nav5.position.set(q0[0]+(q1[0]-q0[0])*eio(pv),q0[1]+(q1[1]-q0[1])*eio(pv)+Math.sin(Math.PI*pv)*1.6,q0[2]+(q1[2]-q0[2])*eio(pv));
  nav5.rotation.y=Math.PI/4+pv*Math.PI*2;
  // explosiones
  const c1=P(0,0,posA5(T.tE1-.02)+2.2),c2=P(0,0,posA5(T.tE2-.02)+2.2);
  boom(B1,t,T.tE1,c1,REW1);boom(B2,t,T.tE2,c2,1e9);
  // --- B) bits: 22 cubos que pasan de la caja grande a la chica; 6 no caben y caen al piso
  vive(g64,t,T.b64-.3);vive(g16,t,T.b16-.2);
  bits.forEach((b,i)=>{
    const a=pos64(i),z=pos16(i),tv=T.convertia+.25+i*.07,p=eio(k(t,tv,.5));
    let x=a[0]+(z[0]-a[0])*p,yy=a[1]+(z[1]-a[1])*p+Math.sin(Math.PI*p)*1.4,zz=a[2]+(z[2]-a[2])*p;
    if(i>=16){const q=k(t,T.cabia+.1+(i-16)*.09,.6),s=suelo(i);if(q>0){x=z[0]+(s[0]-z[0])*q;zz=z[2]+(s[2]-z[2])*q;yy=Math.max(s[1],z[1]+1.2*q-2.4*q*q)}
      // brincan como queriendo entrar otra vez
      if(t>=T.numcoh&&t<T.en)yy+=Math.abs(Math.sin((t-T.numcoh)*6+i))*.35;
      b.material.color.set(q>0?'#d9483b':'#ffcf3a');b.material.emissive.set(q>0?'#d9483b':'#ffb000')}
    b.position.set(x,yy,zz);b.rotation.x=i>=16?k(t,T.cabia+.1+(i-16)*.09,.6)*2.4:0;b.visible=t>=T.ese-.4;
    const s0=k(t,T.ese-.4+i*.03,.3);b.scale.setScalar(Math.max(.001,eb(s0)))});
  const fl=t>=T.desbordo&&t<T.desbordo+2.2?(Math.sin((t-T.desbordo)*14)>0?1.2:.2):(t>=T.desbordo+2.2&&t<T.imagina?.5:0);
  B16.base.material.emissive.set('#d9483b');B16.base.material.emissiveIntensity=fl;
  vive(pcg,t,T.en-.5,T.cohete3+.5);
  // --- C) coche y odómetro
  const sc=26.8+eio(k(t,T.imagina-.4,4.2))*3.0+eio(k(t,T.avanzas,1.2))*.4;
  en(car.g,sc,1.8);car.ruedas.forEach(w=>{w.rotation.y=-sc*2.6});
  vive(car.g,t,T.imagina-.6);vive(odo,t,T.odometro-.2);
  let R=99990+9*eio(k(t,T.odometro+.4,T.llega+.3-(T.odometro+.4)));
  R+= eio(k(t,T.uno,T.cero-T.uno+.15));
  const D=[];for(let i=0;i<5;i++){const p10=Math.pow(10,i);let v=Math.floor(R/p10)%10;const low=R%p10;if(i===0)v=R%10;else v+=Math.max(0,low-(p10-1));D.push(v)}
  tambores.forEach((d,i)=>d.pon(D[4-i]));
  // el «1» que no cabe se cae del odómetro
  const qp=k(t,T.cero-.05,.9);gp.visible=t>=T.cero-.05&&t<T.entero;const g0=P(31.2,-.3,2.4),g1=P(30.6,.6,.05);
  gp.position.set(g0[0]+(g1[0]-g0[0])*qp,Math.max(g1[1],g0[1]+1.2*qp-3.6*qp*qp),g0[2]+(g1[2]-g0[2])*qp);gp.rotation.z=qp*1.6;
  // --- D) variables, candados y navegación gemela
  locks.forEach((c,i)=>{const s=P(45.2+i*.92,1.3);c.position.x=s[0];c.position.z=s[2];cae(c,t,T.protegieron+.35*i,.45,3);c.visible=t>=T.protegieron+.35*i});
  const vh=slots[6].children[0].material;vh.emissive.set('#d9483b');vh.emissiveIntensity=t>=T.todas&&t<T.sin?(Math.sin(t*9)>0?.8:.15):0;
  M.led(sri1.led,t>=T.apago?'#ff3347':'#69d17c',t>=T.apago?(Math.sin(t*8)>0?2.2:.4):1.2);
  vive(sri2.g,t,T.respaldo-.2);
  M.led(sri2.led,t>=T.fallo?'#ff3347':'#69d17c',t>=T.fallo?(Math.sin(t*8)>0?2.2:.4):1.2);
  M.led(obc.led,t>=T.cargar-.2&&t<T.apago?'#ffcf3a':(t>=T.apago?'#ff3347':'#69d17c'),1.4);
  cab.forEach(c=>{c.material.emissive.set('#d9483b');c.material.emissiveIntensity=t>=T.desbordo2&&t<T.sin?.4+.4*Math.sin(t*10):0});
  // --- E) adelanto
  vive(bolsa,t,T.siguiente+1.0);vive(poste,t,T.siguiente+1.4);
  const mins=k(t,T.m45-.4,1.4)*45;rl.hora(9,30+mins);
};
""".replace('__T__', json.dumps(T)).replace('__REW1__', str(REW1))


def C(s, f, Z, y=1.2, e=30):
    x, _, z = P(s, f)
    return dict(x=x, y=y, z=z, Z=Z, az=45, el=e)


CAMARA = [[S0C, C(-2.8, .4, 5.6, 3.4)],
          [297.0, C(-2.6, .3, 5.0, 3.3), 1.4],
          [T['europa'], C(-2.6, .3, 4.8, 3.3), 1.2],
          [T['grande'] - .1, C(-1.8, .3, 5.0, 3.1), 1.0],
          [T['llevaba'], C(-1.9, 0, 3.2, 4.4), 1.0],
          [T['despega'] - .3, C(-2.6, 0, 5.0, 3.3), .5],
          [T['despega'] + .4, C(-2.6, 0, 5.6, 6.0), 3.0], [315.3, C(-2.6, 0, 6.0, 10.0), 2.4],
          [T['tE1'] - .1, C(-2.8, 0, 6.4, 10.6), 1.0],
          [REW1, C(-1.8, .3, 5.0, 3.1), .05],
          [T['problema'], C(-1.8, .3, 4.8, 3.0), 1.0],
          [T['ese'], C(13.4, 0, 4.0, .6, 50), 1.1],
          [T['imagina'] - .3, C(29.2, .4, 4.8, 2.0), 1.1],
          [T['llega'] - .3, C(30.6, -.6, 3.6, 2.0), .9],
          [T['coche'] - .1, C(29.2, .4, 4.8, 2.0), .9],
          [T['entero'] - .2, C(14.6, 0, 3.4, 1.0, 50), 1.1],
          [T['en'] - .2, C(20.3, 0, 3.0, .9), 1.0],
          [T['cohete3'] - .2, C(-2.4, 0, 4.6, 3.1), .8],
          [T['y_'] - .1, C(46.2, 1.0, 3.0, .3), 1.2],
          [T['cuando'] - .1, C(45.8, -2.4, 2.6, 1.0), 1.0],
          [T['sin'] - .06, C(-2.6, 0, 4.8, 12.0), .05],
          [T['giro'] - .2, C(-2.0, 0, 3.6, 12.0), .8],
          [T['giro2'] - .3, C(-2.8, 0, 5.4, 12.4), .6],
          [433.4, C(-2.8, 0, 6.4, 12.0), 1.2],
          [T['asi'] - .1, C(44.7, -1.4, 4.2, 1.3), 1.2],
          [T['copia'] - .1, C(46.1, -2.2, 2.9, 1.2), 1.0],
          [T['hasta'] - .1, C(24.0, .5, 15.0, 2.0, 34), 2.0],
          [T['siguiente'], C(56.6, .6, 4.6, 2.8), 7.0]]
MUNDO = MUNDO.replace('return t=>{', f'M.camara({json.dumps(CAMARA)});\nreturn t=>{{', 1)

ACU0, ACU1 = A.ACUM[CAP]
X = []          # (i, o, fn) — todo con tiempos del video final; cada página incluye lo que se cruza con su rango


def it(i, o, f):
    X.append((i, o, f))


TT = T
# --- tarjeta de capítulo + fecha + lanzamiento
it(S0C, 297.25, lambda: capitulo(S0C, 297.25, 3, 'El cohete que explotó por un número'))
it(TT['junio'] - .1, TT['grande'] - .3, lambda: tt('4 DE JUNIO, 1996', 60, 180, 96, TT['junio'] - .1, TT['grande'] - .3, cls='ol'))
it(TT['europa'], TT['grande'] - .3, lambda: cintillo('ESA · EUROPA', 'PRIMER LANZAMIENTO DEL ARIANE 5', TT['europa'], TT['grande'] - .3))
it(TT['a5'], TT['despega'] - .3, lambda: pin(TT['a5'], TT['despega'] - .3, P(0, 0, 3.0), 'ARIANE 5', 'nuevo', dx=-430, dy=-30))
it(TT['grande'] - .1, TT['despega'] - .3, lambda: tt('MÁS GRANDE', 60, 180, 96, TT['grande'] - .1, TT['despega'] - .3, cls='ol')
   + tt('MÁS RÁPIDO', 60, 290, 96, TT['rapido'] - .1, TT['despega'] - .3, color=ORO, cls='ol'))
it(TT['a4'], TT['llevaba'], lambda: pin(TT['a4'], TT['llevaba'], P(3.6, .2, 2.2), 'ARIANE 4', 'el anterior', dx=120, dy=90))
it(TT['llevaba'], TT['despega'] - .3, lambda: caja('LLEVABA 4 SATÉLITES CIENTÍFICOS', 60, 430, TT['llevaba'], TT['despega'] - .3, cls='tt', st='font-size:50px'))
# --- vuelo 1
it(TT['despega'] - .1, TT['error'] - .2, lambda: caja(
    f'<div class="vt" style="font-size:34px;color:{ORO}">DESPEGUE</div>'
    f'<div class="vt" style="font-size:96px;line-height:.9">T+<span data-n=\'[[{TT["despega"]},0],[{TT["despega"] + .05},37,{TT["s37"] - TT["despega"]}]]\' data-f="ms">00:00</span></div>',
    60, 180, TT['despega'] - .1, TT['error'] - .2, w=380, fx='flip'))
it(TT['desvia'] - .05, TT['romperse'] - .1, lambda: tt('SE DESVÍA', 60, 420, 100, TT['desvia'] - .05, TT['romperse'] - .1, color=ORO, cls='ol', sk=4))
it(TT['romperse'] - .05, TT['autod'] - .1, lambda: tt('SE ROMPE', 60, 420, 100, TT['romperse'] - .05, TT['autod'] - .1, color=ROJO, cls='ol', sk=6))
it(TT['autod'] - .05, TT['error'] - .2, lambda: tt('¡AUTODESTRUCCIÓN!', 60, 420, 100, TT['autod'] - .05, TT['error'] - .2, color=ROJO, fx='zoom', cls='ol', sk=8))
it(TT['error'] - .1, REW0, lambda: tt('EL ERROR:', 60, 200, 80, TT['error'] - .1, REW0, cls='ol')
   + tt('UN NÚMERO', 60, 300, 150, TT['numero'], REW0, color=ROJO, fx='zoom', cls='ol'))
# --- rebobinado al Ariane 4
it(TT['ahorrar'], 331.0, lambda: nr('PARA AHORRAR TIEMPO…', 60, 180, 60, TT['ahorrar'], 331.0, color=ORO, cls='ol')
   + tt('REUTILIZARON<br>EL CÓDIGO', 60, 250, 100, TT['reutilizo'] - .1, 331.0, cls='ol', st='line-height:1'))
it(TT['navegacion'] - .2, 331.0, lambda: cintillo('NAVEGACIÓN', 'DEL ARIANE 4 AL ARIANE 5', TT['navegacion'] - .2, 331.0))
it(TT['funcionado'] - .3, 331.0, lambda: caja('✓ YA HABÍA FUNCIONADO MUY BIEN', 60, 500, TT['funcionado'] - .3, 331.0, cls='oro tt', st='font-size:44px'))
it(TT['reutilizo'] + .2, TT['navegacion'] + .4, lambda: pin(TT['reutilizo'] + .2, TT['navegacion'] + .2, P(3.6, .2, 4.1), 'NAVEGACIÓN', 'ariane 4', dx=90, dy=-60))


def barras():
    fila = lambda nom, w, c, x: (f'<div style="display:flex;align-items:center;gap:20px;margin:14px 0"><div class="vt" style="font-size:44px;width:230px">{nom}</div>'
                                 f'<div class="el" data-i="{A.V.L(x)}" data-fx="wipe" data-d="1.1" style="position:relative;left:0;top:0;height:54px;width:{w}px;'
                                 f'background:repeating-linear-gradient(90deg,{c} 0 26px,transparent 26px 32px)"></div></div>')
    return el('<div class="vt" style="font-size:38px;color:#ffcf3a">VELOCIDAD HORIZONTAL</div>'
              + fila('ARIANE 4', 470, '#7fd6ff', TT['valor'] + .2) + fila('ARIANE 5', 860, ROJO, TT['horizontal'])
              + f'<div class="el" data-i="{A.V.L(TT["visto"] - .3)}" data-fx="cut" style="position:absolute;left:720px;top:40px;height:170px;border-left:6px dashed #fff"></div>'
              f'<div class="el vt" data-i="{A.V.L(TT["visto"] - .3)}" data-fx="wipe" style="position:absolute;left:740px;top:206px;font-size:34px;white-space:nowrap">MÁXIMO VISTO EN EL ARIANE 4</div>',
              60, 420, TT['valor'] - .1, TT['ese'] - .2, 'wipe', .3, w=1200, cls='cj', st='padding:18px 28px;height:300px')


it(TT['problema'] - .1, TT['ese'] - .2, lambda: tt('EL PROBLEMA:', 60, 180, 70, TT['problema'] - .1, TT['ese'] - .2, color=ORO, cls='ol')
   + tt('EL ARIANE 5 IBA MÁS RÁPIDO', 60, 270, 84, TT['a5b'], TT['ese'] - .2, cls='ol'))
it(TT['valor'] - .1, TT['ese'] - .2, barras)
# --- 64 → 16 bits
it(TT['ese'] - .1, TT['convertia'] - .1, lambda: nr('ESE NÚMERO SE GUARDABA EN', 60, 180, 56, TT['ese'] - .1, TT['convertia'] - .1, cls='ol')
   + tt('64 BITS', 60, 250, 150, TT['b64'] - .1, TT['convertia'] - .1, fx='zoom', cls='ol')
   + caja('FORMATO GRANDE', 60, 450, TT['grande2'] - .1, TT['convertia'] - .1, cls='tt', st='font-size:46px'))
it(TT['convertia'] - .1, TT['imagina'] - .3, lambda: nr('EL CÓDIGO LO CONVERTÍA A', 60, 180, 56, TT['convertia'] - .1, TT['imagina'] - .3, cls='ol')
   + tt('16 BITS', 60, 250, 150, TT['b16'] - .1, TT['imagina'] - .3, color='#7fd6ff', fx='zoom', cls='ol')
   + caja('NO CABÍA', 60, 450, TT['cabia'] - .1, TT['imagina'] - .3, cls='rojo tt', st='font-size:60px')
   + tt('¡SE DESBORDÓ!', 60, 580, 100, TT['desbordo'] - .05, TT['imagina'] - .3, color=ROJO, cls='ol', sk=6))
# --- odómetro
it(TT['imagina'] - .2, TT['coche'] - .2, lambda: nr('PARA QUE LO VEAS FÁCIL…', 60, 180, 56, TT['imagina'] - .2, TT['coche'] - .2, color=ORO, cls='ol')
   + tt('EL ODÓMETRO<br>DE UN COCHE VIEJO', 60, 250, 90, TT['odometro'] - .1, TT['coche'] - .2, cls='ol', st='line-height:1')
   + caja('5 DÍGITOS', 60, 470, TT['digitos'] - .3, TT['coche'] - .2, cls='tt', st='font-size:48px')
   + tt('+1 KM', 60, 590, 110, TT['avanzas'] - .05, TT['coche'] - .2, color=ORO, fx='pop', cls='ol'))
it(TT['coche'] - .1, TT['entero'] - .2, lambda: caja('✓ EL COCHE ESTÁ BIEN', 60, 180, TT['coche'] - .1, TT['entero'] - .2, cls='tt', st='font-size:50px')
   + caja('✗ EL NÚMERO YA NO DICE LA VERDAD', 60, 290, TT['verdad'] - .5, TT['entero'] - .2, cls='rojo tt', st='font-size:50px')
   + tt('ESO ES UN<br>DESBORDAMIENTO', 60, 420, 100, TT['desbordamiento'] - .1, TT['entero'] - .2, color=ORO, cls='ol', st='line-height:1'))
# --- 32,767 y la caja donde no cabe
it(TT['entero'] - .1, TT['en'] - .2, lambda: nr('UN ENTERO DE 16 BITS GUARDA HASTA', 60, 180, 56, TT['entero'] - .1, TT['en'] - .2, cls='ol')
   + num([[TT['entero'] + .3, 0], [TT['entero'] + .35, 32767, TT['m32'] + .4 - TT['entero'] - .35]], 60, 250, 150, TT['entero'] + .2, TT['en'] - .2, f='c', color='#7fd6ff', cls='tt ca ol'))
it(TT['numcoh'] - .1, TT['en'] - .2, lambda: tt('EL DEL COHETE<br>ERA MÁS GRANDE', 60, 430, 70, TT['numcoh'] - .1, TT['en'] - .2, cls='ol')
   + caja('NO CABÍA EN LA CAJA', 60, 600, TT['caja'] - .3, TT['en'] - .2, cls='rojo tt', st='font-size:54px'))
it(TT['en'] - .05, TT['cohete3'] - .2, lambda: caja('EN UNA COMPUTADORA NORMAL', 60, 180, TT['en'] - .05, TT['cohete3'] - .2, cls='tt', st='font-size:50px')
   + tt('→ UN DATO RARO', 60, 300, 90, TT['raro'] - .1, TT['cohete3'] - .2, color=ORO, cls='ol'))
it(TT['normal'], TT['cohete3'] - .2, lambda: pin(TT['normal'], TT['cohete3'] - .2, P(22.5, -.2, 1.25), '-21,436', '¿y eso?', dx=-300, dy=-150))
it(TT['cohete3'] - .05, TT['y_'] - .2, lambda: caja('EN UN COHETE A MILES DE KM/H', 60, 180, TT['cohete3'] - .05, TT['y_'] - .2, cls='tt', st='font-size:50px')
   + tt('→ UN DESASTRE', 60, 300, 120, TT['desastre'] - .05, TT['y_'] - .2, color=ROJO, fx='zoom', cls='ol', sk=6))
# --- variables protegidas
it(TT['y_'], TT['cuando'] - .2, lambda: nr('¿Y POR QUÉ NADIE LO PROTEGIÓ?', 60, 180, 60, TT['y_'], TT['cuando'] - .2, color=ORO, cls='ol')
   + caja('PROTEGIERON ALGUNAS VARIABLES…<br>NO TODAS', 60, 270, TT['protegieron'] - .1, TT['cuando'] - .2, cls='tt', st='font-size:44px;line-height:1.1')
   + tt('4 DE 7', 60, 430, 160, TT['cuatro2'] - .05, TT['cuando'] - .2, color=ORO, fx='zoom', cls='ol')
   + caja('PARA NO CARGAR DE MÁS LA COMPUTADORA', 60, 640, TT['cargar'] - .5, TT['cuando'] - .2, cls='oro tt', st='font-size:40px')
   + barra([[TT['cargar'] - .3, .55], [TT['cargar'] - .1, .9, 1.0]], 60, 760, 640, TT['cargar'] - .3, TT['cuando'] - .2, color=ORO))
it(TT['todas'] - .1, TT['cuando'] - .2, lambda: pin(TT['todas'] - .1, TT['cuando'] - .2, P(45.2 + 6 * .92, 1.3, .5), 'VELOCIDAD H.', 'sin protección', dx=-260, dy=150, ac=ROJO))
# --- navegación gemela
it(TT['apago'] - .1, TT['respaldo'] - .3, lambda: tt('SE APAGÓ LA<br>NAVEGACIÓN', 60, 180, 96, TT['apago'] - .1, TT['respaldo'] - .3, color=ROJO, cls='ol', st='line-height:1')
   + nr('Y AQUÍ VIENE LO PEOR…', 60, 420, 60, TT['aqui'] - .1, TT['respaldo'] - .3, color=ORO, cls='ol'))
it(TT['respaldo'] - .1, TT['sin'] - .1, lambda: caja('RESPALDO IDÉNTICO', 60, 180, TT['respaldo'] - .1, TT['sin'] - .1, cls='tt', st='font-size:56px')
   + tt('MISMO CÓDIGO<br>MISMO ERROR', 60, 310, 100, TT['fallo'] - .1, TT['sin'] - .1, color=ROJO, cls='ol', st='line-height:1')
   + caja('EN EL MISMO MOMENTO', 60, 560, TT['momento'] - .5, TT['sin'] - .1, cls='rojo tt', st='font-size:48px'))
# --- vuelo 2
it(TT['sin'] - .05, PAU0, lambda: caja('SIN NAVEGACIÓN', 60, 180, TT['sin'] - .05, PAU0, cls='rojo tt', st='font-size:52px')
   + caja('UN MENSAJE DE ERROR…', 60, 290, TT['error2'] - .2, PAU0, cls='tt', st='font-size:44px')
   + caja('…LEÍDO COMO DATOS DE VUELO', 60, 390, TT['vuelo'] - .5, PAU0, cls='oro tt', st='font-size:44px')
   + tt('GIRA LOS MOTORES', 60, 520, 84, TT['giro'] - .05, PAU0, color=ORO, cls='ol')
   + tt('SE ROMPE', 60, 640, 84, TT['rompio2'] - .05, PAU0, color=ROJO, cls='ol', sk=6))
it(TT['giro'] - .05, TT['giro2'] + .3, lambda: pin(TT['giro'] - .05, TT['giro2'] + .2, P(0, 0, 9.75), 'MOTORES', 'giran a un lado', dx=160, dy=60, ac=ROJO))
it(PAU0, TT['mas'] - .05, lambda: tt('¡AUTODESTRUCCIÓN!', 60, 200, 110, PAU0, TT['mas'] - .05, color=ROJO, fx='zoom', cls='ol', sk=6))
it(TT['mas'] - .05, TT['asi'] - .2, lambda: tt('MÁS DE', 60, 180, 70, TT['mas'] - .05, TT['asi'] - .2, cls='ol')
   + num([[TT['m370'] - .3, 0], [TT['m370'] - .25, 370, 1.0]], 60, 260, 130, TT['m370'] - .3, TT['asi'] - .2, f='c', pre='$', suf=' MILLONES', color=ROJO, cls='tt ca ol')
   + nr('EN SEGUNDOS', 60, 430, 70, TT['segundos'] - .1, TT['asi'] - .2, color=ORO, cls='ol'))
# --- lección
it(TT['asi'], TT['copia'] - .1, lambda: leccion(TT['asi'], TT['copia'] - .1, 'Si reutilizas código, reutiliza también las pruebas: con datos nuevos algo puede cambiar.'))
it(TT['copia'] - .05, 452.4, lambda: leccion(TT['copia'] - .05, 452.4, 'Una copia exacta no te protege de un error de código: falla igual.', etiqueta='Y ADEMÁS…'))
# --- puente al siguiente
it(TT['hasta'] - .05, TT['siguiente'] - .2, lambda: tt('HASTA AQUÍ: COHETES<br>Y PROCESADORES', 60, 180, 80, TT['hasta'] - .05, TT['siguiente'] - .2, cls='ol', st='line-height:1'))
it(TT['siguiente'] - .1, S1C + .1, lambda: caja('SIGUIENTE CINTA ▶▶', 60, 180, TT['siguiente'] - .1, None, cls='oro tt', st='font-size:50px')
   + nr('UNA EMPRESA QUE PERDIÓ CASI', 60, 300, 56, TT['siguiente'] + .6, None, cls='ol')
   + num([[TT['m500'] - .1, 0], [TT['m500'], 500, .8]], 60, 370, 130, TT['m500'] - .2, None, f='c', pre='$', suf=' MILLONES', color=ROJO, cls='tt ca ol')
   + tt('EN 45 MINUTOS', 60, 540, 90, TT['m45'] - .1, None, color=ORO, cls='ol'))
# marcador de pérdidas de todo el capítulo
it(297.3, S1C + .1, lambda: perdidas([[297.3, ACU0], [TT['m370'] - .25, ACU1, 1.2]], 297.3, None))


def pagina(S0, S1):
    def cuerpo():
        return ''.join(f() for i, o, f in X if i < S1 and (o is None or o > S0))
    return lambda: A.pagina(S0, S1, cuerpo, MUNDO, cap=CAP, glitches=GLITCH, modos=MODOS, fechas=FECHAS, warps=WARPS)


CORTES = [S0C, 303.9, 319.4, 331.1, 345.8, 356.3, 368.0, 379.2, 395.15, 407.95, 420.0, 433.3, 447.5, S1C]
PAGINAS = [(f'c3-{n + 1:02d}', a, b, pagina(a, b)) for n, (a, b) in enumerate(zip(CORTES, CORTES[1:]))]

if __name__ == '__main__':
    A.escribe(CAP, PAGINAS)
