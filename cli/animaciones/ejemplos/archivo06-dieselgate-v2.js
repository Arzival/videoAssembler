// Mundo de Archivo #06 v2 (lo incrusta archivo06-dieselgate-v2.py dentro del runtime de maqueta.js; __T__ = tiempos de la voz).
// Un solo pueblo de maqueta. Todo es función pura de t (segundos del video): la cinta puede pausar, adelantar o rebobinar el mundo.
const {caja,cil,cono,bola,grupo,letrero,pintura,arbol,cable,lienzo,k,eo,eio,eb,h,mat,brillo,sombra}=M;
const T=__T__,S=M.scene,PI=Math.PI;
await document.fonts.load('400 80px VT323');
const add=(...o)=>{for(const x of o)S.add(sombra(x));return o[0]};
const lerp=(a,b,p)=>a+(b-a)*p,cl=v=>Math.min(1,Math.max(0,v)),ss=p=>p*p*(3-2*p);
const kf=(K,t,e=eio)=>{if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0])return lerp(K[i-1][1],K[i][1],e((t-K[i-1][0])/(K[i][0]-K[i-1][0])));return K[K.length-1][1]};
const pop=(o,t,t0,t1=1e9,d=.35)=>{o.visible=t>=t0&&t<t1;if(o.visible){const s=(o.userData.s??1)*Math.max(.0001,eb(k(t,t0,d)));o.scale.set(s,s,s)}return o.visible};
const cae=(o,t,t0,y,alto=6,d=.45)=>{o.visible=t>=t0;if(!o.visible)return;const p=k(t,t0,d);const b=p<.6?1-Math.pow(p/.6,2):Math.abs(Math.sin((p-.6)/.4*PI))*.1*(1-p);o.position.y=y+b*alto};
const LUCES=[],FAROS=brillo('#ffe9b0',.2);

// ---------- figuras
const gente=(c='#e8e2d6',x=0,z=0,y=0,s=1)=>{const g=grupo(x,y,z,cil(.16,.62,c,0,0,0,8),bola(.16,'#e9c9a8',0,.8,0,1),caja(.2,.07,.07,'#22252b',0,.79,.13),caja(.08,.34,.1,c,.2,.22,0),caja(.08,.34,.1,c,-.2,.22,0));g.userData.y=y;g.userData.s=s;g.scale.setScalar(s);return add(g)};
const anda=(o,t,K)=>{let i=0;while(i<K.length-1&&t>=K[i+1][0])i++;const a=K[i],b=K[Math.min(i+1,K.length-1)];const p=b===a?1:cl((t-a[0])/(b[0]-a[0])),q=ss(p);
  const mv=b!==a&&p>0&&p<1&&(a[1]!==b[1]||a[2]!==b[2]);o.position.set(lerp(a[1],b[1],q),(o.userData.y||0)+(mv?Math.abs(Math.sin(t*11+a[1]))*.07:0),lerp(a[2],b[2],q));
  if(mv)o.rotation.y=Math.atan2(b[1]-a[1],b[2]-a[2]);return mv};
const salta=(o,t,f=7,a=.16)=>{o.position.y=(o.userData.y||0)+Math.abs(Math.sin(t*f))*a};
const AUTO=(c='#e8e4da')=>{const cu=grupo(0,0,0,caja(2.4,.46,1.1,c,0,.24,0),caja(1.3,.42,1,c,-.15,.7,0),caja(1.34,.28,.9,'#2c3a4a',-.15,.76,0),caja(1.1,.28,1.02,'#2c3a4a',-.15,.76,0),caja(.08,.14,1.14,'#3a3d44',1.2,.22,0),caja(.08,.14,1.14,'#3a3d44',-1.2,.22,0));
  const fm=brillo('#fff3c4',.25),tm=brillo('#d9483b',.3);
  for(const z of [-.36,.36]){const f=new THREE.Mesh(new THREE.BoxGeometry(.06,.15,.24),fm);f.position.set(1.21,.52,z);cu.add(f);const r=new THREE.Mesh(new THREE.BoxGeometry(.06,.12,.22),tm);r.position.set(-1.21,.52,z);cu.add(r)}
  const esc=cil(.055,.26,'#5b5e64',-1.3,.2,-.32,8);esc.rotation.z=PI/2;cu.add(esc);
  const ru=[];for(const [x,z] of [[-.78,.52],[.78,.52],[-.78,-.52],[.78,-.52]]){const ll=new THREE.Mesh(new THREE.CylinderGeometry(.27,.27,.2,14),mat('#22252b'));ll.rotation.x=PI/2;
    const r=grupo(x,.27,z,ll,new THREE.Mesh(new THREE.BoxGeometry(.36,.09,.22),mat('#c9ced6')),new THREE.Mesh(new THREE.BoxGeometry(.09,.36,.22),mat('#c9ced6')));ru.push(r)}
  const g=grupo(0,0,0,cu,...ru);g.userData={cu,ru,fm,tm};return add(g)};
const rueda=(a,dist,acc=0,vib=0,t=0)=>{for(const r of a.userData.ru)r.rotation.z=-dist/.27;const cu=a.userData.cu;cu.rotation.z=Math.max(-.08,Math.min(.06,acc*.016));cu.position.y=vib?Math.sin(t*47)*.007*vib:0};
// auto sencillo (estacionados, tráfico)
const autito=(c,x,z,ry=0)=>{const g=grupo(x,0,z,caja(2.2,.44,1,c,0,.2,0),caja(1.2,.36,.9,c,-.1,.64,0),caja(1.22,.24,.92,'#2c3a4a',-.1,.7,0),caja(.5,.4,1.06,'#22252b',-.7,0,0),caja(.5,.4,1.06,'#22252b',.7,0,0));g.rotation.y=ry;return add(g)};
// fachada con ventanas que se encienden de noche
const fach=(w,hh,c,cols,rows,sem=0)=>{const R=48,mk=em=>lienzo(Math.max(8,Math.round(w*R)),Math.max(8,Math.round(hh*R)),(g,W,H)=>{g.fillStyle=em?'#000':c;g.fillRect(0,0,W,H);const cw=W/cols,ch=H/rows;
    for(let i=0;i<cols;i++)for(let j=0;j<rows;j++){if(em&&h(i*7+j*13+sem)>.62)continue;g.fillStyle=em?'#fff':'#46566b';g.fillRect(i*cw+cw*.24,j*ch+ch*.24,cw*.52,ch*.5)}});
  const m=new THREE.MeshStandardMaterial({map:mk(0),emissiveMap:mk(1),emissive:'#ffd98a',emissiveIntensity:0,roughness:.85});LUCES.push(m);return m};
const edif=(x,z,w,d,hh,c,cols,rows,techo='#8e8a82')=>{const l=mat(c);const b=new THREE.Mesh(new THREE.BoxGeometry(w,hh,d).translate(0,hh/2,0),[fach(d,hh,c,Math.max(1,Math.round(cols*d/w)),rows,x),l,mat(techo),l,fach(w,hh,c,cols,rows,x+3),l]);
  b.position.set(x,0,z);b.castShadow=b.receiveShadow=true;S.add(b);add(caja(w*.3,.5,d*.3,'#9a958c',x-w*.2,hh,z-d*.15));return b};
// pantalla con lienzo vivo: draw(g,W,H,t)
const pantalla=(w,hh,draw,R=110)=>{const tex=lienzo(Math.round(w*R),Math.round(hh*R),()=>{});const mm=new THREE.MeshStandardMaterial({map:tex,emissiveMap:tex,emissive:'#fff',emissiveIntensity:.55,roughness:.6});
  const l=mat('#22252b');const m=new THREE.Mesh(new THREE.BoxGeometry(w,hh,.12).translate(0,hh/2,0),[l,l,l,l,mm,l]);m.castShadow=true;
  m.userData.pinta=t=>{const {g,c}=tex.userData;draw(g,c.width,c.height,t);tex.needsUpdate=true};return m};
// humo de partículas (bolas low-poly instanciadas; nacen, crecen y revientan, nada se desvanece)
const D=new THREE.Object3D(),COL=new THREE.Color();
const nube=(N)=>{const im=new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1,1),new THREE.MeshStandardMaterial({color:'#fff',roughness:1,flatShading:true}),N);im.castShadow=true;im.frustumCulled=false;S.add(im);
  for(let i=0;i<N;i++)im.setColorAt(i,COL.set('#888'));
  return {N,im,pon:(i,x,y,z,s,c)=>{D.position.set(x,y,z);D.scale.setScalar(Math.max(.0001,s));D.rotation.set(i,i*2,0);D.updateMatrix();im.setMatrixAt(i,D.matrix);if(c)im.setColorAt(i,COL.set(c))},
    fin:()=>{im.instanceMatrix.needsUpdate=true;im.instanceColor.needsUpdate=true}}};
const forma=a=>a<.12?a/.12:a>.86?Math.max(0,(1-a)/.14):1;   // 0→1 al nacer, 1→0 al reventar (a = edad 0–1)

// =====================================================================================================================
// SUELO, CALLE Y PUEBLO
// =====================================================================================================================
add(caja(560,.4,320,'#d3ccbc',60,-.4,0));
add(caja(116,.06,3.6,'#4a4d54',14,0,7));
add(caja(116,.11,.9,'#e4ddd0',14,0,4.75),caja(116,.11,.9,'#e4ddd0',14,0,9.25));
add(caja(108,.05,34,'#b9c4a0',10,0,26.7));                       // pasto del lado de la cámara
add(caja(42,.05,30,'#aebb94',49,0,-10.7));                       // colinas de la carretera
{const im=new THREE.InstancedMesh(new THREE.BoxGeometry(.9,.02,.12),mat('#f6f3ec'),58);for(let i=0;i<58;i++){D.position.set(-43+i*2,.07,7);D.scale.setScalar(1);D.rotation.set(0,0,0);D.updateMatrix();im.setMatrixAt(i,D.matrix)}im.receiveShadow=true;S.add(im)}
// faroles
const FOCOS=brillo('#ffe2a0',.2);
for(let i=0;i<12;i++){const x=-38+i*6;add(grupo(x,0,9.5,cil(.05,2,'#3a3d44'),caja(.5,.06,.06,'#3a3d44',-.2,1.96,0)));const f=new THREE.Mesh(new THREE.BoxGeometry(.26,.1,.16),FOCOS);f.position.set(x-.4,1.9,9.5);S.add(f)}
// árboles (pueblo y carretera)
for(let i=0;i<34;i++){const x=-40+i*3.1+h(i)*1.6,z=11.2+h(i+50)*13;if(x>63)continue;add(arbol(x,z,['#8fa98b','#7f9c82','#a3b58f'][i%3],.9+h(i+9)*.7))}
for(let i=0;i<30;i++){const x=29+h(i+70)*39,z=-1-h(i+90)*17;if(Math.abs(x-51)<5.2&&z>-5)continue;add(arbol(x,z,['#7f9c82','#6f8f77'][i%2],1+h(i+3)*.9))}
for(const [x,z,r] of [[33,-9,6],[43,-13,8],[58,-11,7],[66,-15,9],[38,-20,7]]){const b=bola(r,'#9db089',x,-r*.25,z,1);b.scale.y=.5;add(b)}
for(const [x,z,r,hh] of [[30,-24,7,8],[47,-26,9,11],[62,-25,8,9]])add(cono(r,hh,'#8fa27f',x,0,z,6));
// edificios: fila de la calle (lado lejano) y segunda fila
edif(-34,2.1,5,4.4,6,'#c8b8a8',4,4);edif(-27.5,2.1,5.4,4.4,4.4,'#d9c9b0',4,3);edif(-9,2.1,4.6,4.4,4.4,'#d9c9b0',4,3);
edif(11.6,2.1,4,4.4,5,'#c8b8a8',4,4);edif(22,2.1,4.2,4.4,6.6,'#b8c4cf',4,5);edif(26.6,2.3,4,4,3.8,'#d9b9a0',3,3);
edif(-30,-5,6,4,8,'#b8c4cf',5,6);edif(-20,-6,6,4,9,'#c9ced6',5,7);edif(-8.5,-5.5,5.4,4,7.6,'#c2b6c9',4,6);edif(2.5,-6,6.4,4,9.5,'#c9ced6',5,7);
edif(12,-5.5,5,4,8.4,'#d2c3a8',4,6);edif(19.5,-6,5,4,10.5,'#b5c2b0',4,8);edif(26.5,-5.5,5,4,7.4,'#c9b3a6',4,5);
// estacionados, bancas y un kiosco del lado de la cámara
autito('#9fb2c8',-3,10.9);autito('#d9a441',4.2,10.9);autito('#8fa98b',20.5,10.9);autito('#c9ced6',-24,10.9);
for(const x of [-7,10.5,24])add(grupo(x,0,10.2,caja(1.1,.1,.34,'#a8865f',0,.3,0),caja(.1,.3,.3,'#5b5e64',-.4,0,0),caja(.1,.3,.3,'#5b5e64',.4,0,0)));
add(grupo(15.5,0,12.2,caja(1.6,1.2,1.2,'#d9483b'),caja(2,.12,1.6,'#f6f3ec',0,1.2,0)));

// =====================================================================================================================
// LABORATORIO  (piso x −5…5, z −1.5…4.5)
// =====================================================================================================================
add(M.cuarto(0,1.5,10,6,3.6,'#ece7dd','#c9c4b8'));
add(caja(5.4,.06,6.4,'#5a5d64',7.7,0,1.4));                      // rampa de salida a la calle
{const l=letrero('LABORATORIO DE EMISIONES',{w:4.4,h:.5,bg:'#22252b',fg:'#f6f3ec',grosor:.06});l.position.set(2.4,2.85,-1.26);add(l)}
add(caja(3.2,.05,1.7,'#3a3d44',0,.16,1.6));
const ROD=[];for(const x of [-.98,-.58,.58,.98]){const r=new THREE.Mesh(new THREE.CylinderGeometry(.15,.15,1.5,10),mat('#8a8e96'));r.rotation.x=PI/2;r.position.set(x,.2,1.6);
  const m=new THREE.Mesh(new THREE.BoxGeometry(.06,1.5,.32),mat('#5b5e64'));r.add(m);add(r);ROD.push(r)}
// analizador con aguja y manguera al escape
add(grupo(-3.4,.16,3.1,caja(1.1,1.5,.7,'#6d86a0'),caja(.9,.5,.04,'#22252b',0,.85,.36),caja(.14,.14,.04,'#69ff7d',-.3,.4,.36),caja(.14,.14,.04,'#ffcf3a',0,.4,.36),caja(.14,.14,.04,'#d9483b',.3,.4,.36)));
const aguja=new THREE.Mesh(new THREE.BoxGeometry(.04,.36,.03).translate(0,.18,0),mat('#ff5a4a'));aguja.position.set(-3.4,1.06,3.49);S.add(aguja);
const manguera=add(cable([[-1.32,.47,1.28],[-2,.24,1.8],[-2.7,.24,2.6],[-3.0,.5,3.0],[-3.1,.9,3.1]],.05,'#2f3237'));
// monitor de la pared: barras de NOx bajo el límite y «OK ✓»
const monLab=pantalla(3.2,1.6,(g,W,H,t)=>{g.fillStyle='#0d1a12';g.fillRect(0,0,W,H);g.fillStyle='#7fe0a0';g.font='700 '+H*.17+'px "Space Grotesk"';g.textBaseline='top';g.fillText('NOx',W*.05,H*.06);
  g.strokeStyle='#ff5a4a';g.lineWidth=H*.015;g.setLineDash([H*.05,H*.04]);g.beginPath();g.moveTo(W*.05,H*.36);g.lineTo(W*.62,H*.36);g.stroke();g.setLineDash([]);
  for(let i=0;i<7;i++){const v=.16+.1*Math.sin(t*3+i*1.7)+.05*Math.sin(t*7+i);g.fillRect(W*(.06+i*.08),H*(.9-v*.9),W*.055,H*v*.9)}
  if(t>=T.perfecto){g.font='700 '+H*.36+'px "Space Grotesk"';g.fillText('OK ✓',W*.64,H*.3)}});monLab.position.set(-2.6,1.2,-1.24);S.add(monLab);
// luces de trabajo, llantas, conos, estante, escritorio del certificado y el sello
for(const [x,z] of [[4.3,-.7],[-4.2,4.0]]){add(grupo(x,.16,z,cil(.04,1.8,'#3a3d44'),caja(.5,.06,.5,'#3a3d44')));const f=new THREE.Mesh(new THREE.BoxGeometry(.5,.34,.12),FAROS);f.position.set(x,2.05,z);S.add(f)}
add(grupo(4.2,.16,.9,cil(.32,.22,'#22252b',0,0,0,12),cil(.32,.22,'#2b2d31',0,.22,0,12),cil(.32,.22,'#22252b',0,.44,0,12)));
for(const [x,z] of [[1.9,4.1],[-1.7,4.1],[-4.2,1.2]])add(cono(.16,.42,'#e8843c',x,.16,z,8));
add(grupo(1,.16,-.95,caja(2.4,.08,.5,'#a8865f',0,.9,0),caja(.08,.9,.5,'#5b5e64',-1.1,0,0),caja(.08,.9,.5,'#5b5e64',1.1,0,0),caja(.5,.3,.4,'#d9483b',-.6,.98,0),caja(.4,.4,.4,'#6d86a0',.1,.98,0),caja(.6,.2,.4,'#d9a441',.7,.98,0)));
add(grupo(3.5,.16,3.5,caja(1.5,.7,.8,'#a8865f'),caja(.8,.03,.55,'#fbf8f1',0,.7,0)));
const sello=add(grupo(3.5,0,3.5,cil(.09,.5,'#7a5a3a',0,.16,0,8),bola(.13,'#7a5a3a',0,.7,0,1),caja(.56,.16,.36,'#3f8f5a')));
const aprob=letrero('APROBADO ✓',{w:1.5,h:.4,bg:'#173d22',fg:'#7fe0a0',grosor:.05});aprob.position.set(3.5,1.9,3.5);add(aprob);
const ing1=gente('#7a93ad',0,0,.16),ing2=gente('#f1ede4',0,0,.16),insp=gente('#5c6f86',0,0,.16);
// el auto (el mismo en laboratorio, calle y carretera) con su letrero de modo
const car=AUTO('#e8e4da');
const mEx=letrero('MODO EXAMEN',{w:1.9,h:.4,bg:'#173d22',fg:'#7fe0a0',grosor:.06}),mCa=letrero('MODO CALLE',{w:1.9,h:.4,bg:'#4a1414',fg:'#ff9a8a',grosor:.06});
const palo=cil(.035,.55,'#3a3d44',-.15,1.12,0,6);car.add(palo);for(const m of [mEx,mCa]){m.position.set(-.15,1.6,0);car.add(sombra(m))}
const haz=new THREE.Mesh(new THREE.CircleGeometry(3.4,14,-.42,.84),new THREE.MeshBasicMaterial({color:'#ffe27a',transparent:true,opacity:.3,depthWrite:false,side:THREE.DoubleSide}));haz.rotation.x=-PI/2;
const hazP=grupo(1.2,.4,0,haz);car.add(hazP);
const pems=grupo(-.95,.7,0,caja(.5,.34,.8,'#d9483b'),cil(.03,.7,'#22252b',0,.34,.2,6));car.add(sombra(pems));
// trayectoria: sale del laboratorio, dobla a la calle y sigue hasta la carretera
const RUTA=new THREE.CatmullRomCurve3([[0,1.6],[3.2,1.6],[6.2,2.6],[8.3,5.4],[10.6,7.6],[14.5,7.8],[22,7.8],[34,7.8],[46,7.8],[58,7.8],[66,7.8]].map(([x,z])=>new THREE.Vector3(x,0,z)),false,'catmullrom',.3);
const LR=RUTA.getLength(),uX=x=>{let a=0,b=1;for(let i=0;i<22;i++){const m=(a+b)/2;RUTA.getPointAt(m).x<x?a=m:b=m}return a*LR};
const dA=uX(14.5),dF0=uX(11),dF1=uX(43.5),dTr=uX(56),dFin=uX(60.5);
const tA0=T.porque-.1,tA1=T.calle+1.25,tB0=T.una+.15,tVu=T.mientras-1.2;
const dist=t=>{ if(t<tA0)return null; if(t<tVu)return dA*eio(cl((t-tA0)/(tA1-tA0))); if(t<tB0)return null;
  if(t<T.FF0)return dF0*Math.pow((t-tB0)/(T.FF0-tB0),2); if(t<T.FF1)return lerp(dF0,dF1,(t-T.FF0)/(T.FF1-T.FF0));
  if(t<T.trampa)return lerp(dF1,dTr,(t-T.FF1)/(T.trampa-T.FF1)); return lerp(dTr,dFin,eo(cl((t-T.trampa)/1.6)))};
const P0=new THREE.Vector3(),TG=new THREE.Vector3();
const carEn=t=>{const d=dist(t);if(d===null)return {x:0,y:.26,z:1.6,ry:0,d:t*7,lab:true};RUTA.getPointAt(cl(d/LR),P0);RUTA.getTangentAt(cl(d/LR),TG);return {x:P0.x,y:.26*(1-cl((P0.x-4.2)/1.2)),z:P0.z,ry:-Math.atan2(TG.z,TG.x),d,lab:false}};
// la camioneta de la universidad que lo sigue y mide
const van=add(grupo(0,0,7.8,caja(2.6,1.05,1.15,'#f1ede4',0,.24,0),caja(.7,.5,1.17,'#2c3a4a',.86,.72,0),caja(1.5,.18,1.17,'#0a1f8f',-.4,.5,0),caja(.5,.44,1.2,'#22252b',-.8,0,0),caja(.5,.44,1.2,'#22252b',.8,0,0)));
{const l=letrero('WVU',{w:1,h:.36,bg:'#0a1f8f',fg:'#ffcf3a',grosor:.03});l.position.set(-.4,.82,.59);van.add(l)}
const plato=grupo(-.5,1.29,0,cil(.04,.3,'#3a3d44',0,0,0,6),caja(.6,.3,.06,'#c9ced6',0,.3,0));van.add(sombra(plato));
const HC=nube(64);
const humoI=t=>{const c=dist(t);if(c===null)return 0;if(t<tVu)return t<T.calle-.3?0:t<T.m40-.25?.55:lerp(.55,1.7,cl((t-T.m40+.25)/.5));return t<T.FF1-.4?0:t<T.mide?.7:lerp(.7,1.5,cl((t-T.mide)/1.2))};

// =====================================================================================================================
// LA CALLE: plaza con la torre de 40 bloques junto al bloque del límite, peatones y tráfico
// =====================================================================================================================
add(caja(5.8,.06,4.6,'#e6dfd2',16.7,0,2.2));
add(caja(.9,.16,.9,'#3f8f5a',15.2,.06,2.6));
{const l=letrero('LÍMITE',{w:1.1,h:.34,bg:'#173d22',fg:'#7fe0a0',grosor:.05});l.position.set(15.2,.06,3.4);add(l)}
const BLO=[];for(let i=0;i<40;i++){const b=add(caja(.9,.15,.9,i%2?'#d9483b':'#c23a2e',17.4,0,2.6));BLO.push(b)}
const l40=letrero('40×',{w:1.5,h:.75,bg:'#22252b',fg:'#ffcf3a',grosor:.2});l40.position.set(17.4,0,2.6);add(l40);
const PEA=[gente('#d9a441'),gente('#9fb2c8'),gente('#c2b6c9'),gente('#8fa98b')];
const trafico=autito('#9fb2c8',0,6.2,PI);

// =====================================================================================================================
// LA COMPUTADORA DEL MOTOR (lejos del pueblo; se llega por un corte de cinta): el «if (examen)» es una vía con palanca
// =====================================================================================================================
const EZ=-90,E=grupo(0,0,EZ);S.add(E);const ea=(...o)=>{for(const x of o)E.add(sombra(x));return o[0]};
ea(caja(22,.3,26,'#1d4a38',0,0,0));
for(let i=0;i<26;i++){const hz=h(i)>.5,len=1.5+h(i+5)*4,x=(h(i+11)-.5)*19,z=(h(i+17)-.5)*23;if(Math.abs(x)<4.4&&z>-6.6&&z<7.4)continue;ea(caja(hz?len:.1,.02,hz?.1:len,'#c9a227',x,.3,z))}
for(let i=0;i<16;i++){const x=(h(i+31)-.5)*19,z=(h(i+37)-.5)*23;if(Math.abs(x)<4.6&&z>-6.8&&z<7.6)continue;ea(i%3===0?cil(.26,.7,'#3b5bbf',x,.3,z,10):i%3===1?caja(1.3,.26,.7,'#22252b',x,.3,z):caja(.7,.2,.3,'#d9c9a0',x,.3,z))}
const Y0=.3;
// motor (arriba), cruce con palanca (centro), FILTRO (derecha, abajo) y ESCAPE (izquierda, abajo)
const motor=ea(grupo(-.6,Y0,-4.7,caja(2,1,1.3,'#6a6e76'),caja(1.6,.24,1,'#4a5059',0,1,0)));
const PIS=[];for(const x of [-.5,0,.5]){const p=cil(.17,.5,'#c9ced6',x,1.2,0,8);motor.add(sombra(p));PIS.push(p)}
{const l=letrero('MOTOR',{w:1.4,h:.36,bg:'#22252b',fg:'#f6f3ec',grosor:.04});l.position.set(0,.3,.67);motor.add(l)}
const J=[-.6,Y0+.12,-1.2];
const vMain=[[-.6,Y0+.12,-4.0],J],
  cA=new THREE.CatmullRomCurve3([J,[.3,Y0+.12,-.2],[1.8,Y0+.12,.5],[2.2,Y0+.12,1.7],[2.2,Y0+.12,3.3]].map(p=>new THREE.Vector3(...p)),false,'catmullrom',.3),
  cB=new THREE.CatmullRomCurve3([J,[-1.5,Y0+.12,-.2],[-2.5,Y0+.12,.7],[-2.6,Y0+.12,1.6]].map(p=>new THREE.Vector3(...p)),false,'catmullrom',.3);
ea(cable(vMain,.07,'#c9a227'),cable(cA.getPoints(20).map(p=>[p.x,p.y-.04,p.z]),.07,'#c9a227'),cable(cB.getPoints(14).map(p=>[p.x,p.y-.04,p.z]),.07,'#c9a227'));
const LM=2.8,LA=cA.getLength(),LB=cB.getLength(),VT=4.6,NT=12,LT=LM+LA;
const palBase=ea(caja(.7,.2,.7,'#22252b',J[0],Y0,J[2]+.0));const pal=grupo(J[0],Y0+.2,J[2],caja(.12,1.1,.12,'#f6f3ec'),bola(.17,'#d9483b',0,1.15,0,1));ea(pal);
const filtro=ea(grupo(2.2,Y0,1.7,caja(1.7,1.2,1.5,'#8fa98b'),caja(1.3,.1,1.1,'#5f7d63',0,1.2,0)));
const fan=grupo(0,1.34,0,caja(1.1,.05,.16,'#f6f3ec'),caja(.16,.05,1.1,'#f6f3ec'));filtro.add(fan);
const fLuz=new THREE.Mesh(new THREE.BoxGeometry(.3,.3,.06),brillo('#69ff7d',.2));fLuz.position.set(.5,.75,.78);filtro.add(fLuz);
{const l=letrero('FILTRO',{w:1.1,h:.34,bg:'#173d22',fg:'#7fe0a0',grosor:.04});l.position.set(-.2,.5,.77);filtro.add(l)}

const chim=ea(grupo(-2.6,Y0,1.7,cil(.42,2.3,'#5b5e64',0,0,0,10),cil(.5,.16,'#3a3d44',0,2.3,0,10)));
{const l=letrero('ESCAPE',{w:1.3,h:.36,bg:'#4a1414',fg:'#ff9a8a',grosor:.04});l.position.set(-2.6,Y0,2.4);ea(l)}
const eLuz=new THREE.Mesh(new THREE.BoxGeometry(.3,.3,.06),brillo('#ff3347',.2));eLuz.position.set(-2.6,Y0+1.2,2.16);ea(eLuz);
// serigrafía: el código pintado sobre la tarjeta
const tinta=(txt,w,hh,c,x,z,ry=0)=>{const p=pintura(txt,w,hh,c,'"VT323"',400);p.position.set(x,Y0+.02,z);p.rotation.z=ry;ea(p);return p};
tinta('if (examen)',3.6,.95,'#ffe27a',-3.0,-2.6);tinta('limpio() ✓',3.2,.85,'#9ff0b8',3.2,3.7);tinta('else contamina()',4,.8,'#ffb0a0',-2.2,3.5);
// bandera de «EXAMEN» y el inspector que va y viene
ea(cil(.05,2.4,'#c9ced6',2.9,Y0,-1.3,6));const band=letrero('EXAMEN',{w:1.5,h:.5,bg:'#ffcf3a',fg:'#2a1600',grosor:.05});ea(band);
const eInsp=gente('#7a93ad',0,0,Y0,1.25);S.remove(eInsp);E.add(eInsp);
const chipE=ea(grupo(1.8,Y0,-4.3,caja(2,.28,2,'#22252b'),caja(1.3,.07,1.3,'#c9a227',0,.28,0)));chipE.userData.s=.8;
{const p=pintura('ECU',1.1,.5,'#22252b');p.position.set(0,.37,0);chipE.add(p)}
for(let i=0;i<5;i++)for(const s of [-1,1]){chipE.add(caja(.12,.1,.3,'#c9ced6',-.8+i*.4,0,s*1.1),caja(.3,.1,.12,'#c9ced6',s*1.1,0,-.8+i*.4))}
const TOK=[];for(let i=0;i<NT;i++){const b=bola(.24,'#4a4c50',0,0,0,1,{});b.castShadow=true;E.add(b);TOK.push(b)}
const HE=nube(22);
const tSi=T.prende-.25,tNo=T.solamente+.85,tSi2=T.examen2+.05;
const exam=t=>t<tNo||t>=tSi2;

// =====================================================================================================================
// EL SALÓN  (x −21.5…−12.5)
// =====================================================================================================================
add(M.cuarto(-17,1.3,9,6,3.2,'#efe6d2','#d8c9a8'));
add(caja(5.2,1.7,.1,'#2f4f3c',-16.8,1.0,-1.5));{const l=letrero('EXAMEN',{w:2.2,h:.6,bg:'#2f4f3c',fg:'#f1ede4',grosor:.04});l.position.set(-17.6,1.9,-1.44);add(l)}
const relojA=M.reloj(.42);relojA.g.position.set(-13.6,2.5,-1.42);S.add(relojA.g);
const BAN=[];for(const z of [.9,2.7])for(const x of [-19.2,-17.1,-15])BAN.push([x,z]);
for(const [x,z] of BAN)add(grupo(x,.16,z,caja(1.1,.07,.6,'#a8865f',0,.5,0),caja(.07,.5,.5,'#7a5a3a',-.48,0,0),caja(.07,.5,.5,'#7a5a3a',.48,0,0)));
const ALU=BAN.slice(0,5).map(([x,z],i)=>{const a=gente(['#9fb2c8','#d9a441','#8fa98b','#c2b6c9','#c9a26b'][i],x,z-.55,.16,.85);return a});
const heroe=gente('#e1708f',-15,2.15,.16,.9);
const lOk=letrero('10 ✓',{w:1,h:.5,bg:'#fbf8f1',fg:'#14a046',grosor:.05});lOk.position.set(-15,1.75,2.15);add(lOk);
const maestro=gente('#6b5e8f',0,0,.16,1.15);
const mira=new THREE.Mesh(new THREE.CircleGeometry(5.2,14,-.36,.72),new THREE.MeshBasicMaterial({color:'#ffe27a',transparent:true,opacity:.26,depthWrite:false,side:THREE.DoubleSide}));
mira.rotation.x=-PI/2;const miraP=grupo(0,.75,0,mira);miraP.rotation.y=-PI/2;maestro.add(miraP);
const avion=add(grupo(0,0,0,cono(.13,.5,'#fbf8f1',0,0,0,4)));avion.children[0].rotation.z=-PI/2;
const BOL=[0,1,2].map(()=>add(bola(.1,'#fbf8f1')));

// =====================================================================================================================
// LA CARRETERA: la universidad y el tablero que mide
// =====================================================================================================================
add(grupo(51,0,-1.6,caja(7.4,2.7,3.6,'#b5654f'),caja(7.8,.3,4,'#e9e2d3',0,2.7,0),caja(7.8,.2,1.2,'#d8d1c4',0,0,2.3),caja(3.4,.9,3.8,'#e9e2d3',0,3,0)));
for(let i=0;i<6;i++)add(cil(.17,2.5,'#f1ede4',48+i*1.2,.2,.5,10));
{const l=letrero('WEST VIRGINIA UNIVERSITY',{w:6.6,h:.5,bg:'#0a1f8f',fg:'#ffcf3a',grosor:.08});l.position.set(51,3.05,.62);add(l)}
add(cil(.05,4.6,'#c9ced6',46.4,0,1.6,6));const bandU=add(caja(1.1,.6,.04,'#0a1f8f',47,3.9,1.6));
const UNI=[gente('#0a1f8f',49.4,2.6,.2),gente('#ffcf3a',50.6,2.9,.2),gente('#3b5bbf',52,2.7,.2),gente('#f1ede4',53.2,3,.2)];
add(caja(40,.3,.12,'#c9ced6',50,.2,5));for(let i=0;i<14;i++)add(caja(.12,.5,.12,'#8e9197',31+i*3,0,5));
add(cil(.07,2.2,'#3a3d44',56.2,0,3.6,6),cil(.07,2.2,'#3a3d44',58.8,0,3.6,6));
const tabl=pantalla(3.8,2.5,(g,W,H,t)=>{const p=cl((t-T.mide)/1.3),rojo=t>=T.trampa,par=rojo&&Math.floor(t*5)%2;g.fillStyle=par?'#3a0a0a':'#101418';g.fillRect(0,0,W,H);
  g.fillStyle='#f6f3ec';g.font='700 '+H*.13+'px "Space Grotesk"';g.textBaseline='top';g.fillText('NOx',W*.06,H*.05);
  const b=H*.9,lim=H*.72;g.fillStyle='#7fe0a0';g.fillRect(W*.14,b-H*.1,W*.24,H*.1);g.fillStyle=p>.2?'#ff5a4a':'#7fe0a0';const hh=H*(.1+.62*eo(p));g.fillRect(W*.58,b-hh,W*.24,hh);
  g.strokeStyle='#ffcf3a';g.lineWidth=H*.012;g.setLineDash([H*.04,H*.03]);g.beginPath();g.moveTo(W*.05,lim);g.lineTo(W*.95,lim);g.stroke();g.setLineDash([]);
  g.fillStyle='#ffcf3a';g.font='700 '+H*.085+'px "Space Grotesk"';g.fillText('LÍMITE',W*.06,lim-H*.11);g.fillStyle='#b9bcc2';g.fillText('LAB',W*.18,b+H*.005);g.fillText('CALLE',W*.585,b+H*.005)});
tabl.position.set(57.5,1.5,3.6);S.add(tabl);
const lTr=letrero('TRAMPA',{w:2.6,h:.8,bg:'#d9483b',fg:'#f6f3ec',grosor:.16});lTr.position.set(57.5,4.02,3.6);add(lTr);

// =====================================================================================================================
// VOLKSWAGEN: planta, torre, estacionamiento de 11 millones, oficina del director y los billetes
// =====================================================================================================================
add(caja(40,.05,36,'#62656c',84,0,27.6));                         // estacionamiento
add(caja(34,.06,5.4,'#d8d1c4',87,0,7.2));                         // explanada
add(grupo(70,0,7,caja(.4,2.6,.4,'#22252b',0,0,-2.2),caja(.4,2.6,.4,'#22252b',0,0,2.2),caja(.5,.5,5,'#0a1f8f',0,2.6,0)));
edif(82,.6,14,6.4,3.4,'#a8b4c4',10,2,'#7f8a99');
{const sh=new THREE.Shape();sh.moveTo(0,0);sh.lineTo(2.33,0);sh.lineTo(0,1.1);const g=new THREE.ExtrudeGeometry(sh,{depth:6.4,bevelEnabled:false});
  for(let i=0;i<6;i++){const m=new THREE.Mesh(g,mat('#8996a6'));m.position.set(75+i*2.33,3.4,-2.6);add(m)}}
for(const x of [77.5,81,84.5])add(caja(1.8,1.7,.08,'#3a3d44',x,0,3.82));
const CHI=[[77,-1.2],[79.4,-1.9]];for(const [x,z] of CHI)add(grupo(x,0,z,cil(.5,7,'#b9bcc2',0,0,0,10),cil(.58,.3,'#d9483b',0,6.4,0,10)));
const rotP=grupo(75.2,4.5,3.7);S.add(rotP);const lVw=letrero('VOLKSWAGEN',{w:7,h:1,bg:'#0a1f8f',fg:'#f6f3ec',grosor:.16});lVw.position.set(3.5,-.5,0);rotP.add(sombra(lVw));
add(cil(.07,1.1,'#3a3d44',76,3.4,3.7,6),cil(.07,1.1,'#3a3d44',81.4,3.4,3.7,6));
const SIR=[76.5,82,87.5].map(x=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.4,.3,.4),brillo('#ff3347',.1));m.position.set(x,3.6,3.2);S.add(m);return m});
const onda=new THREE.Mesh(new THREE.TorusGeometry(1,.06,6,40),mat('#ff8a3c'));onda.rotation.x=PI/2;onda.position.set(82,.12,6);S.add(onda);
const PAP=[];for(let i=0;i<16;i++)PAP.push(add(caja(.5,.02,.36,'#fbf8f1')));
const OBR=[0,1,2,3,4].map(i=>gente(['#d9a441','#e8843c','#d9a441','#9fb2c8','#e8843c'][i]));
const cam1=add(M.camion('#0a1f8f')),cam2=add(M.camion('#d9483b',78.6,5.2));cam2.rotation.y=-PI/2;
const a15=letrero('2015',{w:2.6,h:1.2,bg:'#22252b',fg:'#ffcf3a',grosor:.5});a15.position.set(78.2,0,9.2);add(a15);
const HF=nube(20);
// 11 millones: el estacionamiento se llena en oleada desde la puerta
const NC=28,NF=40,NL=NC*NF,lotA=new THREE.InstancedMesh(new THREE.BoxGeometry(1.02,.22,.5).translate(0,.2,0),new THREE.MeshStandardMaterial({color:'#fff',roughness:.8,flatShading:true}),NL),
  lotB=new THREE.InstancedMesh(new THREE.BoxGeometry(.54,.2,.44).translate(-.05,.41,0),new THREE.MeshStandardMaterial({color:'#fff',roughness:.8,flatShading:true}),NL);
for(const m of [lotA,lotB]){m.castShadow=m.receiveShadow=true;m.frustumCulled=false;S.add(m)}
let lotF=-1;const LOT=[];for(let j=0;j<NF;j++)for(let i=0;i<NC;i++){const x=66.6+i*1.25,z=10.7+j*.74;LOT.push([x,z,Math.hypot(x-82,z-10)*.036]);const c=['#e8e4da','#c9ced6','#9fb2c8','#d9483b','#3a4a5c','#d9a441'][Math.floor(h(i*31+j*17)*6)];lotA.setColorAt(LOT.length-1,COL.set(c));lotB.setColorAt(LOT.length-1,COL.set('#2c3a4a'))}
// torre con la oficina del director en la azotea
edif(93.5,.2,4.6,4.6,9,'#9fb2c8',5,9,'#d8d1c4');
add(caja(4.6,1.5,.15,'#ece7dd',93.5,9,-2.02),caja(.15,1.5,4.6,'#ece7dd',91.28,9,.2),caja(1.7,.62,.8,'#7a5a3a',94,9,.5),caja(1,1.8,1,'#6a6e76',92.2,9,-1.3),caja(.7,1.5,.06,'#3a3d44',92.2,9,-.78),
  grupo(95.3,9,-1.4,cil(.2,.3,'#a8865f',0,0,0,8),cono(.34,.9,'#7f9c82',0,.3,0,7)));
const silla=add(grupo(94,9,-.35,caja(.6,.45,.6,'#22252b'),caja(.6,.8,.12,'#22252b',0,.45,-.26)));
const placa=letrero('DIRECTOR',{w:1.2,h:.3,bg:'#c9a227',fg:'#22252b',grosor:.06});const placaP=grupo(94,9.62,.82,placa);add(placaP);
const lampD=new THREE.Mesh(new THREE.BoxGeometry(.3,.16,.3),brillo('#ffe9b0',1.4));lampD.position.set(93.4,9.8,.5);S.add(lampD);add(cil(.03,.2,'#3a3d44',93.4,9.62,.5,6));
const dir=gente('#2f3a36',94,-.35,9,1.1);dir.add(caja(.08,.26,.03,'#d9483b',0,.3,.165));
const REP=[0,1,2,3,4].map(i=>gente(['#c2b6c9','#d9a441','#9fb2c8','#e8e2d6','#8fa98b'][i]));
const FLA=REP.map(()=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.16,.12,.1),brillo('#fff',0));S.add(m);return m});
const a20=letrero('2020',{w:2.6,h:1.2,bg:'#22252b',fg:'#ffcf3a',grosor:.5});a20.position.set(91.6,0,9.4);add(a20);
// $33,300 millones: torre de fajos que cae del cielo, con su etiqueta
const NB=168,fajo=new THREE.InstancedMesh(new THREE.BoxGeometry(1.06,.22,.52).translate(0,.11,0),new THREE.MeshStandardMaterial({color:'#fff',roughness:.85,flatShading:true}),NB);
fajo.castShadow=fajo.receiveShadow=true;fajo.frustumCulled=false;S.add(fajo);
const FAJ=[];for(let n=0;n<NB;n++){const cp=Math.floor(n/6),q=n%6,gi=cp%2;const a=(q%2-.5)*1.12,b=(Math.floor(q/2)-1)*.57;FAJ.push([96.6+(gi?b*1.0:a),.06+cp*.23,8+(gi?a*1.0:b),gi?PI/2:0]);fajo.setColorAt(n,COL.set(n%6===3?'#f1ede4':n%2?'#6fae6a':'#5c9a58'))}
const TOPF=.06+Math.ceil(NB/6)*.23;
const etq=letrero('$33,300 MILLONES',{w:4.4,h:.9,bg:'#ffcf3a',fg:'#2a1600',grosor:.1});etq.position.set(96.6,TOPF,8);add(etq);

// =====================================================================================================================
// LA CELDA
// =====================================================================================================================
add(caja(6.4,.3,6.4,'#8e9197',108,0,6.4));edif(108,-.6,9,4.4,6,'#cfc6b4',6,4);edif(101.5,1,4.4,4,5,'#c8b8a8',4,4);edif(114.6,.6,4.4,4.4,7,'#b8c4cf',4,6);
add(grupo(108,.3,6.4,caja(1.3,.07,.7,'#a8865f',0,.55,0),caja(.07,.55,.6,'#7a5a3a',-.56,0,0),caja(.07,.55,.6,'#7a5a3a',.56,0,0),caja(.62,.46,.1,'#22252b',0,.62,-.1)));
const pcI=new THREE.Mesh(new THREE.BoxGeometry(.5,.34,.02),brillo('#7fe0a0',1.2));pcI.position.set(108,1.15,6.26);S.add(pcI);
const ing=gente('#c9a26b',108,5.75,.3,1.05);ing.rotation.y=0;
add(caja(1.1,.8,1.1,'#5b5e64',105.9,.3,4.4));const jefe=gente('#2f3a36',105.9,4.4,1.1,1.3);const brazo=caja(.1,.1,.6,'#2f3a36',.2,.44,.3);jefe.add(brazo);
const memo=letrero('ÓRDENES',{w:1.25,h:.42,bg:'#fbf8f1',fg:'#d9483b',grosor:.03});add(memo);
const REJ=[];for(let s=0;s<4;s++)for(let i=0;i<7;i++){const u=-1.5+i*.5,x=s===0?u:s===1?1.5:s===2?-u:-1.5,z=s===0?-1.5:s===1?u:s===2?1.5:-u;if(s>0&&i===0)continue;REJ.push(add(cil(.06,2.7,'#22252b',108+x,.3,6.4+z,8)))}
const techoC=add(grupo(108,3,6.4,caja(3.4,.16,.2,'#22252b',0,0,-1.6),caja(3.4,.16,.2,'#22252b',0,0,1.6),caja(.2,.16,3.4,'#22252b',-1.6,0,0),caja(.2,.16,3.4,'#22252b',1.6,0,0),caja(.2,.14,3.2,'#22252b'),caja(3.2,.14,.2,'#22252b')));

// =====================================================================================================================
// LA LECCIÓN: tu escritorio, tu nombre en el código y la cámara grabando
// =====================================================================================================================
add(caja(8,.3,6.6,'#3a3d44',121,0,6));edif(121,-1.4,10,4,7,'#b9b1a4',6,5);edif(128.5,1,4.4,4,5.4,'#c8b8a8',4,4);
add(grupo(121,.3,6.3,caja(3.2,.1,1.3,'#7a5a3a',0,.7,0),caja(.12,.7,1.2,'#5b4630',-1.5,0,0),caja(.12,.7,1.2,'#5b4630',1.5,0,0),caja(1.1,.07,.4,'#c9ced6',0,.8,.25),cil(.11,.24,'#d9483b',1.1,.8,.2,8)));
const CODE=['if (examen) {','  limpio()','} else {','  contamina()','}'];
const monL=pantalla(4.6,3.1,(g,W,H,t)=>{g.fillStyle='#fbf8f1';g.fillRect(0,0,W,H);const px=H*.125;g.font='400 '+px+'px VT323';g.textBaseline='top';
  let n=Math.max(0,Math.floor((t-T.piden)*30));g.fillStyle='#22252b';CODE.forEach((l,i)=>{const s=l.slice(0,n);n=Math.max(0,n-l.length);g.fillText(s,W*.07,H*.3+i*px*1.02)});
  const m=Math.max(0,Math.floor((t-T.nombre+.35)*26));const a='// autor: ';g.fillStyle='#5a5d63';g.fillText(a.slice(0,m),W*.07,H*.08);
  if(m>a.length){g.fillStyle='#d9483b';g.font='400 '+px*1.5+'px VT323';g.fillText('TÚ'.slice(0,m-a.length),W*.07+px*4.1,H*.045)}
  const r=cl((t-T.nombre-.15)/.4);if(r>0){g.strokeStyle='#d9483b';g.lineWidth=H*.022;g.beginPath();g.ellipse(W*.07+px*4.75,H*.135,px*1.25,px*.95,-.08,-.5,-.5+r*6.6);g.stroke()}},90);
monL.position.set(121,1.25,4.6);monL.rotation.x=-.1;S.add(monL);add(caja(.5,.5,.3,'#22252b',121,.8,4.6),caja(1.6,.1,.8,'#22252b',121,.8,4.7));
const tu=gente('#e8e2d6',123.3,6.1,.3,1.25);tu.rotation.y=-2.2;
add(grupo(123.9,.3,6.5,caja(.7,.5,.7,'#22252b'),caja(.12,.9,.7,'#22252b',.3,.5,0)));
const lampL=new THREE.Mesh(new THREE.BoxGeometry(.4,.2,.4),brillo('#ffe9b0',1.6));lampL.position.set(119.7,1.9,6.2);S.add(lampL);add(cil(.035,.8,'#3a3d44',119.7,1.1,6.2,6));
const camR=add(grupo(118.3,.3,7.4,cil(.035,1.5,'#3a3d44',0,0,0,6),caja(.7,.44,.4,'#22252b',-.1,1.5,0),cil(.14,.3,'#3a3d44',-.6,1.6,0,10)));camR.children[2].rotation.z=PI/2;camR.rotation.y=PI+.5;
const recL=new THREE.Mesh(new THREE.BoxGeometry(.12,.12,.06),brillo('#ff3347',2));recL.position.set(.1,1.86,-.2);camR.add(recL);

// =====================================================================================================================
// LUZ
// =====================================================================================================================
const foco=new THREE.PointLight('#ffd9a0',0,16,1.6);S.add(foco);
const noche=t=>kf([[28.7,0],[30,.85],[T.FF0,.85],[T.FF0+.9,0],[T.y2020-.4,0],[T.y2020+1,.3],[T.y3-.3,.3],[T.y3+1.1,.78]],t);
const CD=new THREE.Color('#fff2df'),CA=new THREE.Color('#ffb98a'),CN=new THREE.Color('#9fb4e8');

// =====================================================================================================================
// CÁMARA (procedural: recorrido por claves + seguimiento del auto)
// =====================================================================================================================
const C=(x,z,Z,o={})=>({x,z,Z,y:o.y??1.1,az:o.az??30,el:o.el??30,oy:o.oy??-.2});
const KC=[[0,C(-.5,1.7,7.2,{az:34})],[.3,{Z:6.3,az:28},5],
 [T.cual-.2,C(.3,1.9,4.6,{az:22,el:27}),1.1],[T.sabe,{Z:3.9,az:15},2.2],
 [T.porque-.25,C(6.5,4.6,7.6),1.2],[T.calle-.1,C(15.9,5.4,8.6),1.5],[T.m40+.3,{Z:8.1,az:26},2.2],
 [T.no-1.02,{x:15.3,y:.7,z:7.8,Z:1.5,el:34},.72],
 [T.no-.3,C(-.6,EZ-4.2,1.7,{az:4,el:40,y:.6}),.01],[T.no-.28,C(0,EZ-.4,9.4,{az:4,el:40,y:.4,oy:-.1}),1.4],[T.prende,{az:8,Z:9},3],
 [T.es-.3,C(-16.3,1.2,4.5,{az:30,el:34}),.01],[T.es-.28,{Z:5.1,az:25},4.4],
 [T.mientras-.2,C(.4,2.1,6.9),1.3],[T.nadie-.35,C(2.5,3.1,4.3,{az:22,y:1.2}),1.2],
 [T.FF0,C(11,7,8.2,{az:28}),.5],[T.FF0+.4,C(44,6.4,8.4,{az:28}),T.FF1-T.FF0],[T.FF1,C(57,5.8,8.2,{az:28}),T.trampa-T.FF1],
 [T.ese-.25,C(80.2,5.2,10,{y:1.6}),1.2],[T.y2015,{Z:9.2},1.6],
 [T.porque2-.2,C(83,14,12.5,{el:40,az:34,y:.6}),1.6],[T.m11-.25,C(83.4,21,18,{el:47,az:36,y:.4}),1.9],
 [T.renuncia-.25,C(93.5,0,4.7,{y:9.7,az:32}),1.2],
 [T.y2020-.25,C(94.6,8.4,9.4,{y:1.5}),1.3],[T.m33-.1,{y:3.3,Z:11.6,x:95.4},1.8],
 [T.y3-.25,C(108,6.4,5.9,{y:1.2,az:34}),1.2],[T.seguir,{az:22,Z:5.3},3.2],
 [T.asi-.3,C(121.2,6.3,6.9,{y:2,az:24,el:26,oy:-.2}),1.2],[T.asi+1,{Z:6.4,az:18},4]];
const camKF=t=>{const v={...KC[0][1]};for(const [a,o,d] of KC.slice(1)){const p=eio(k(t,a,d??1.2));if(p<=0)continue;for(const q in o)v[q]=v[q]+(o[q]-v[q])*p}return v};

return t=>{
  const n=noche(t),c=carEn(t);
  // ---- luz general, ventanas y faroles
  M.luz(1-.8*n);M.sun.color.copy(CD).lerp(n<.4?CA:CN,n<.4?n/.4:1);
  for(const m of LUCES)m.emissiveIntensity=n*1.5;FOCOS.emissiveIntensity=.2+n*4;FAROS.emissiveIntensity=.3+n*4;
  // ---- el auto
  const d1=carEn(t+.04),d0=carEn(t-.04);const acc=c.lab||d1.lab||d0.lab?0:((d1.d-c.d)-(c.d-d0.d))/.0016;
  const freno=t>tA1&&t<tA1+1?Math.sin((t-tA1)*15)*Math.exp(-(t-tA1)*5)*1.6:0;
  car.position.set(c.x,c.y,c.z);car.rotation.y=c.ry;rueda(car,c.d,acc+freno,c.lab?1:.3,t);
  const sabe=t>=T.sabe,enCalle=!c.lab&&(t>=T.calle-.2);
  car.userData.fm.emissiveIntensity=sabe&&t<T.sabe+1.1?(Math.floor((t-T.sabe)*6)%2?.2:3.2):(sabe||n>.3?2.6:.25);
  car.userData.tm.emissiveIntensity=(!c.lab&&acc<-2)||freno?3:.4;
  palo.visible=sabe;pop(mEx,t,T.sabe,1e9,.3);mEx.visible=mEx.visible&&!enCalle;pop(mCa,t,t<tVu?T.calle-.2:tB0,1e9,.3);mCa.visible=mCa.visible&&enCalle;
  hazP.visible=t>=T.sabe&&t<T.porque-.4;hazP.rotation.y=Math.sin((t-T.sabe)*4.2)*.75;haz.scale.setScalar(Math.max(.001,eo(k(t,T.sabe,.4))));
  pems.visible=t>=tB0;manguera.visible=c.lab;
  for(const r of ROD)r.rotation.y=c.lab?t*7/.15:0;
  aguja.rotation.z=c.lab?.9+.12*Math.sin(t*9):1.3;
  // ---- gente del laboratorio
  anda(ing1,t,[[0,-2.6,3.9],[1.2,-2.6,3.9],[3.0,-2.2,.1],[4.4,-2.2,.1],[5.4,-1.2,3.4],[28,-1.2,3.4],[29.6,-2.6,3.9],[31,-2.2,.1]]);if(t<1.2||t>31)ing1.rotation.y=PI;
  anda(ing2,t,[[0,2.3,3.2],[2.2,2.3,3.2],[4.2,1.9,.4],[7,1.9,.4],[8.6,2.6,3.9],[T.una,2.6,3.9],[T.una+.6,4.2,.6]]);
  anda(insp,t,[[0,4.4,3.9],[29.4,4.4,3.9],[30.6,3.5,2.75]]);insp.rotation.y=t>30.6?0:-.6;
  if(t>=T.perfecto&&t<T.perfecto+1){salta(ing1,t,12,.12);salta(ing2,t+.3,12,.12)}
  // el sello de «aprobado» baja… y la cinta lo congela en el aire
  {const p=Math.min(.56,cl((t-(T.PAU0-.28))/.5));const ret=cl((t-T.PAU1)/.25);sello.visible=t>=T.nadie-.2&&t<T.PAU1+.25;sello.position.y=.9+1.5*(1-p*p)+ret*2.2+(t<T.PAU0-.28?.06*Math.sin(t*5):0);
   pop(aprob,t,T.nadie,T.PAU1,.3);aprob.position.y=sello.position.y+.95}
  if(t<T.porque+.6||(t>28&&t<T.FF0+.6))monLab.userData.pinta(t);
  // ---- humo del escape (sigue al auto: cada bola nace donde iba el auto)
  {const L=2.3;for(let i=0;i<HC.N;i++){const a=((t/L+i/HC.N)%1+1)%1,age=a*L,tb=t-age,I=humoI(tb);if(I<=0){HC.pon(i,0,-9,0,.0001);continue}
     const e=carEn(tb),cs=Math.cos(e.ry),sn=Math.sin(e.ry),hx=h(i)-.5,hz=h(i+40)-.5;
     HC.pon(i,e.x-1.35*cs+.32*sn*-1+age*(.25+hx*.5)+age*.2,.3+age*(.7+.55*I)+hx*.2,e.z+1.35*sn-.32*cs+age*(-.45+hz*.5),(.14+.42*Math.pow(a,.7)*I)*forma(a),I>1.1?'#3f4044':I>.6?'#6a6c70':'#9a9c9f')}HC.fin()}
  // ---- la calle
  BLO.forEach((b,i)=>cae(b,t,T.m40+i*.0175,.06+i*.15,3.2,.22));cae(l40,t,T.m40+.78,.06+40*.15,4,.4);
  trafico.position.x=lerp(30,-10,cl((t-(T.porque+.2))/5.2));
  PEA.forEach((p,i)=>{const x0=[9.5,13.4,19.8,23][i],dx=[1,-1,1,-1][i];anda(p,t,[[T.porque-2,x0-dx*3,9.25],[T.m40-.2,x0,9.25],[T.m40+.4,x0,9.25],[T.m40+1.2,x0+dx*.4,10.3]]);if(t>=T.m40+1.2&&t<T.no){salta(p,t+i,13,.1);p.rotation.y=PI}});
  // ---- la computadora del motor
  if(t>T.no-1.2&&t<T.es){
   PIS.forEach((p,i)=>p.position.y=1.2+.16*Math.sin(t*14+i*2.1));
   const ej=exam(t)&&t>=tSi-.05;const pl=t<tSi?0:kf([[tSi,0],[tSi+.25,1],[tNo,1],[tNo+.22,-1],[tSi2,-1],[tSi2+.22,1]],t,eo);pal.rotation.x=pl*.62;
   band.position.set(2.9+.8,Y0+kf([[tSi-.2,.25],[tSi+.2,1.95],[tNo-.05,1.95],[tNo+.2,.25],[tSi2-.1,.25],[tSi2+.2,1.95]],t,eo),-1.3);
   anda(eInsp,t,[[tSi-1.1,7.5,1],[tSi-.1,4,.3],[T.solamente+.15,4,.3],[tNo-.05,7.5,1],[tSi2-.75,7.5,1],[tSi2,4,.3]]);eInsp.visible=t>=tSi-1.1;if(t>=tSi-.1&&t<T.solamente+.15||t>=tSi2)eInsp.rotation.y=-1.9;
   chipE.visible=t>=T.programa;if(chipE.visible)chipE.scale.setScalar(.8*Math.max(.001,eb(k(t,T.programa,.35))));
   const T0=tSi-.5;TOK.forEach((b,i)=>{const ph=(t-T0)*VT+i*LT/NT,s=((ph%LT)+LT)%LT,te=t-s/VT;if(te<T0){b.visible=false;return}b.visible=true;
     if(s<LM){b.position.set(J[0],J[1]+.14,lerp(-4.0,J[2],s/LM));b.scale.setScalar(1);b.material.color.set('#4a4c50');return}
     const tj=t-(s-LM)/VT,A_=exam(tj),u=(s-LM)/(A_?LA:LB);if(u>=1){b.visible=false;return}const p=(A_?cA:cB).getPointAt(u);b.position.set(p.x,p.y+.14,p.z);
     const lim=A_&&u>.86;b.scale.setScalar(lim?.6:1);b.material.color.set(lim?'#bfe8c8':'#4a4c50');if(A_&&u>.6&&u<=.86)b.visible=false});
   fan.rotation.y=t*(exam(t-.4)?16:1.5);fLuz.material.emissiveIntensity=exam(t-.45)&&t>tSi+.3?2.6:.15;
   const suc=!exam(t-LB/VT)&&t-LB/VT>tSi;eLuz.material.emissiveIntensity=suc?(Math.floor(t*6)%2?3:.8):.15;
   for(let i=0;i<HE.N;i++){const a=((t/1.5+i/HE.N)%1+1)%1,tb=t-a*1.5;const on=!exam(tb-LB/VT)&&tb-LB/VT>tSi;if(!on){HE.pon(i,0,-9,0,.0001);continue}
     HE.pon(i,-2.6+(h(i)-.5)*.5+a*.5,Y0+2.4+a*2.6,EZ+1.7+(h(i+9)-.5)*.5-a*.4,(.2+.55*a)*forma(a),'#3f4044')}HE.fin();
  }else if(t<=T.no-1.2||t>=T.es){for(let i=0;i<HE.N;i++)HE.pon(i,0,-9,0,.0001);HE.fin()}
  // ---- el salón
  {const mir=t<T.facil-.45;anda(maestro,t,[[T.es-1,-19.6,-.5],[T.maestro-.3,-17.4,-.5],[T.facil-.45,-17.4,-.5],[T.facil-.05,-17.9,-.95]]);
   maestro.rotation.y=mir?kf([[T.es-.5,.25],[T.alumno+.6,.75],[T.maestro,.55],[T.maestro+.9,.62]],t):PI;miraP.visible=mir;mira.scale.setScalar(t>=T.maestro?1+.06*Math.sin((t-T.maestro)*9):1);
   const tr=t>=T.facil;heroe.userData.y=tr?.74:.16;heroe.position.set(-15,tr?.74+Math.abs(Math.sin((t-T.facil)*9))*.34:.16+.012*Math.sin(t*9),tr?2.7:2.15);heroe.rotation.y=tr?(t-T.facil)*7:PI+.05*Math.sin(t*3);
   pop(lOk,t,T.porta,T.facil,.3);lOk.position.y=1.75+.05*Math.sin(t*4);
   ALU.forEach((a,i)=>{a.rotation.y=PI;a.position.y=.16+.01*Math.sin(t*8+i*2);if(tr&&i===2){a.rotation.y=PI+.9*cl((t-T.facil-.3)/.3)}});
   const q=cl((t-T.facil-.25)/.9);avion.visible=q>0&&q<1;if(avion.visible){avion.position.set(lerp(-15,-17.8,q),1.5+1.3*Math.sin(q*PI),lerp(2.6,-.8,q));avion.rotation.y=PI*.75;avion.rotation.z=.3-q*.7}
   BOL.forEach((b,i)=>{const u=cl((t-T.facil-.1-i*.28)/.7);b.visible=u>0&&u<1;if(b.visible)b.position.set(lerp(-15,-17.2-i*.9,u),1.3+1.6*Math.sin(u*PI),lerp(2.6,.2+i*.3,u))});
   relojA.hora(10,(t*1.5)%60)}
  // ---- la carretera
  {const vx=Math.max(kf([[T.PAU1-.05,-14],[T.universidad+.45,3.4]],t,eo),c.lab||t<tB0?-99:c.x-4.6);van.visible=t>=T.PAU1-.05;van.position.x=vx;plato.rotation.y=t*5;
   bandU.rotation.y=.25*Math.sin(t*5);bandU.position.x=47+.02*Math.sin(t*5);
   if(t>T.FF0-.5&&t<T.ese+1.5)tabl.userData.pinta(t);
   cae(lTr,t,T.trampa,4.02,5,.4);
   UNI.forEach((u,i)=>{if(t>=T.trampa)salta(u,t+i*.4,10,.22);else u.position.y=.2})}
  // ---- Volkswagen
  {const bo=t>=T.estalla,te=t-T.estalla;
   rotP.rotation.z=bo?-.2*(1-Math.exp(-te*6))+Math.sin(te*13)*.07*Math.exp(-te*2.2):0;rotP.position.y=4.5;
   for(const [i,s] of SIR.entries()){s.material.emissiveIntensity=bo?(Math.floor(t*7+i)%2?4:.4):.1;s.rotation.y=t*6}
   onda.visible=bo&&te<.8;if(onda.visible){const r=.5+eo(te/.8)*13;onda.scale.set(r,r,1)}
   PAP.forEach((p,i)=>{p.visible=bo;if(!bo)return;const vx=(h(i)-.5)*9,vz=1.5+h(i+7)*6,vy=5+h(i+3)*4,tt=te*1.25,y=4+vy*tt-6*tt*tt;const tl=(vy+Math.sqrt(vy*vy+4*6*3.94))/12,tq=Math.min(tt,tl);
     p.position.set(78+i*.55+vx*tq,Math.max(.07,4+vy*tq-6*tq*tq),3.6+vz*tq);p.rotation.set(tt<tl?tt*7+i:0,i,tt<tl?tt*5:0)});
   OBR.forEach((o,i)=>{const x0=76+i*2.6,z0=5.6+(i%2)*1.6;anda(o,t,[[T.ese-1,x0-2.4,z0],[T.ese+2.2,x0,z0],[T.estalla,x0,z0],[T.estalla+1.3,x0+(i-2)*2.2,z0+3.2]]);if(bo&&te>1.3)salta(o,t+i,12,.12)});
   cam1.position.set(lerp(79,54,cl((t-(T.ese+.4))/4.6)),0,6.2);cam1.rotation.y=PI;
   cae(a15,t,T.y2015,0,7,.42);
   for(let i=0;i<HF.N;i++){const a=((t/2.6+i/HF.N)%1+1)%1,[cx,cz]=CHI[i%2];const s=(t>T.ese-3&&t<T.renuncia)?(.3+.6*a)*forma(a):.0001;HF.pon(i,cx+a*1.6+(h(i)-.5)*.3,7+a*3.6,cz-a*.5,s,bo?'#55565a':'#eeeae2')}HF.fin();
   // estacionamiento en oleada
   {const t0=T.m11-.25,f=t<t0?0:t>t0+1.8?2:1;if(f===1||f!==lotF){lotF=f;for(let i=0;i<NL;i++){const [x,z,dl]=LOT[i],s=eb(k(t,t0+dl,.25));D.position.set(x,.05,z);D.rotation.set(0,0,0);D.scale.setScalar(t<t0+dl?.0001:Math.max(.0001,s));D.updateMatrix();lotA.setMatrixAt(i,D.matrix);lotB.setMatrixAt(i,D.matrix)}lotA.instanceMatrix.needsUpdate=lotB.instanceMatrix.needsUpdate=true}}}
  // ---- renuncia y dinero
  {anda(dir,t,[[T.renuncia-.05,94,-.35],[T.renuncia+.35,95.1,-.3],[T.renuncia+.9,94.6,-1.4],[T.renuncia+1.35,92.9,-1.25]]);const hu=cl((t-T.renuncia-1.35)/.3);dir.visible=hu<1;dir.scale.set(1.1,1.1*Math.max(.001,1-hu),1.1);
   if(t<T.renuncia-.05){dir.rotation.y=0;dir.position.y=9+.012*Math.sin(t*7)}
   silla.rotation.y=t>=T.renuncia?(1-Math.exp(-(t-T.renuncia)*1.6))*9:0;
   {const q=cl((t-T.renuncia-.5)/.35);placaP.rotation.x=(q<.7?eio(q/.7):1+.12*Math.sin((q-.7)/.3*PI))*(PI/2)}
   lampD.material.emissiveIntensity=t<T.renuncia+1.5?1.4+n*2:.05;
   REP.forEach((r,i)=>{const x0=93.2+i*.9,z0=5.6+(i%2)*.8;anda(r,t,[[T.renuncia-.6,x0+7+i,z0+5],[T.renuncia+.8,x0,z0]]);r.visible=t>=T.renuncia-.6;if(t>=T.renuncia+.8&&t<T.y2020+1){salta(r,t+i*.5,9,.1);r.rotation.y=PI}
     else if(t>=T.y2020+1)anda(r,t,[[T.y2020+1,x0,z0],[T.y2020+2,x0-1.6-(i%2),z0+1.9+i*.25]]);if(t>=T.m33)r.rotation.y=.9;
     const f=FLA[i];f.visible=r.visible;f.position.set(r.position.x,r.position.y+.62,r.position.z-.2);f.material.emissiveIntensity=t>=T.renuncia+.8&&t<T.y2020+1&&h(Math.floor(t*9)+i*5)>.6?6:0});
   cae(a20,t,T.y2020,0,7,.42);
   {const t0=T.m33-.1,dt=1.5/NB;for(let i=0;i<NB;i++){const [x,y,z,ry]=FAJ[i],ti=t0+i*dt,p=k(t,ti,.3);const b=p<.6?1-Math.pow(p/.6,2):Math.abs(Math.sin((p-.6)/.4*PI))*.06*(1-p);
       D.position.set(x,y+b*7,z);D.rotation.set(0,ry+(h(i)-.5)*.16,0);D.scale.setScalar(t<ti?.0001:1);D.updateMatrix();fajo.setMatrixAt(i,D.matrix)}fajo.instanceMatrix.needsUpdate=true}
   cae(etq,t,T.m33+1.62,TOPF,5,.42);etq.rotation.z=t>T.m33+1.9?Math.sin((t-T.m33-1.9)*9)*.07*Math.exp(-(t-T.m33-1.9)*1.6):0}
  // ---- la celda
  {const tp=T.prision-.25;ing.position.y=.3+(t<T.prision?.012*Math.sin(t*16):0);ing.rotation.y=t<T.seguir?0:t<T.prision?-.9*ss(cl((t-T.seguir)/.4)):.0;
   pcI.material.emissiveIntensity=t<T.prision?1.2+.5*Math.sin(t*20):.1;
   anda(jefe,t,[[T.prision+.1,105.9,4.4],[T.prision+1,101.4,7.6]]);jefe.userData.y=t<T.prision+.1?1.1:lerp(1.1,0,cl((t-T.prision-.1)/.25));if(t<T.prision+.1){jefe.rotation.y=1;jefe.position.y=1.1}
   brazo.visible=t>=T.ingeniero-.2&&t<T.prision;
   {const q=eo(cl((t-T.seguir)/.55));memo.visible=t>=T.seguir;memo.position.set(lerp(106.3,108,q),lerp(1.9,.3,q)+1.1*Math.sin(q*PI),lerp(4.7,6.82,q));memo.rotation.z=(1-q)*2;memo.rotation.x=-.12*q}
   REJ.forEach((r,i)=>cae(r,t,tp+i*.022,.3,6,.3));cae(techoC,t,T.prision+.42,3,5,.34)}
  // ---- la lección
  if(t>T.asi-1.5)monL.userData.pinta(t);
  tu.position.y=.3+(t>T.piden&&t<T.nombre+.6?.014*Math.sin(t*18):0);recL.material.emissiveIntensity=t>=T.asi-.1&&Math.floor(t*2.5)%2?3:.1;lampL.material.emissiveIntensity=1.2+n*2;
  // ---- foco puntual (lámpara del laboratorio, sirena de la planta, reflector de la celda, lámpara del escritorio)
  if(t>28.7&&t<T.FF0+.6){foco.color.set('#ffd9a0');foco.position.set(.5,3.4,2.4);foco.intensity=n*46;foco.distance=13}
  else if(t>=T.estalla&&t<T.renuncia){foco.color.set('#ff3030');foco.position.set(82,5,6.5);foco.intensity=(Math.floor(t*7)%2?1:.25)*55*cl(1.6-(t-T.estalla)*.25);foco.distance=22}
  else if(t>=T.y3&&t<T.asi-.3){foco.color.set('#fff6e0');foco.position.set(108.6,5.4,7.6);foco.intensity=cl((t-T.prision-.3)/.2)*70;foco.distance=13}
  else if(t>=T.asi-.3){foco.color.set('#ffd9a0');foco.position.set(120.3,3,6.8);foco.intensity=40;foco.distance=12}
  else foco.intensity=0;
  // ---- cámara
  const v=camKF(t);
  {const w=ss(cl((t-(T.porque-.1))/.7))*(1-ss(cl((t-(T.calle+.9))/.8)));if(w>0&&!c.lab){v.x=lerp(v.x,c.x+1.7,w);v.z=lerp(v.z,c.z-1.9,w)}}
  {const w=ss(cl((t-T.FF0)/.35))*(1-ss(cl((t-(T.ese-.25))/.5)));if(w>0&&!c.lab){const zo=ss(cl((t-T.FF1)/1.2));v.x=lerp(v.x,c.x+lerp(1.6,-.6,zo),w);v.z=lerp(v.z,c.z-lerp(1.4,3.4,zo),w)}}
  if(t>=T.estalla&&t<T.estalla+.6){const a=(1-(t-T.estalla)/.6)*.22;v.x+=Math.sin(t*61)*a;v.y+=Math.cos(t*53)*a}
  if(t>=T.prision+.42&&t<T.prision+.7){v.y+=Math.sin(t*70)*.06}
  M.camara([[0,v]]);
};
