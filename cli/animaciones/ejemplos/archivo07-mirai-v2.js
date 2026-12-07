// Mundo de Archivo #07 v2 · Mirai (lo incrusta archivo07-mirai-v2.py dentro del runtime de maqueta.js; __T__ = tiempos de la voz).
// Un solo pueblo de maqueta recorrido en continuo. Todo es función pura de t (segundos del video): la cinta puede pausar o adelantar el mundo.
// Zonas (x): servidor de Minecraft 0 · el atacante −13 · servidores chicos y la empresa que protege 12…22 · la casa de las ventanas 36 ·
// el barrio de cámaras y routers 58 · el pleito 86 · el ejército MIRAI 106 · el foro 128 · Dyn y los sitios 152 · el juzgado 182 · tu escritorio 204.
const {caja,cil,cono,bola,grupo,letrero,pintura,arbol,cable,lienzo,k,eo,eio,eb,h,mat,brillo,sombra}=M;
const T=__T__,S=M.scene,PI=Math.PI;
await document.fonts.load('400 80px VT323');
const add=(...o)=>{for(const x of o)S.add(sombra(x));return o[0]};
const lerp=(a,b,p)=>a+(b-a)*p,cl=v=>Math.min(1,Math.max(0,v)),ss=p=>p*p*(3-2*p);
const kf=(K,t,e=eio)=>{if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0])return lerp(K[i-1][1],K[i][1],e((t-K[i-1][0])/(K[i][0]-K[i-1][0])));return K[K.length-1][1]};
const pop=(o,t,t0,t1=1e9,d=.35)=>{o.visible=t>=t0&&t<t1;if(o.visible){const s=(o.userData.s??1)*Math.max(.0001,eb(k(t,t0,d)));o.scale.set(s,s,s)}return o.visible};
const cae=(o,t,t0,y,alto=6,d=.45)=>{o.visible=t>=t0;if(!o.visible)return;const p=k(t,t0,d);const b=p<.6?1-Math.pow(p/.6,2):Math.abs(Math.sin((p-.6)/.4*PI))*.1*(1-p);o.position.y=y+b*alto};
const D=new THREE.Object3D(),COL=new THREE.Color();

// ---------- figuras
const gente=(c='#e8e2d6',x=0,z=0,y=0,s=1)=>{const g=grupo(x,y,z,cil(.16,.62,c,0,0,0,8),bola(.16,'#e9c9a8',0,.8,0,1),caja(.08,.34,.1,c,.2,.22,0),caja(.08,.34,.1,c,-.2,.22,0));g.userData.y=y;g.userData.s=s;g.scale.setScalar(s);return add(g)};
// figura de bloques (jugador): cuerpo, cabeza cuadrada, brazos
const bloque=(c='#3b8fd9',x=0,z=0,y=0,s=1)=>{const g=grupo(x,y,z,caja(.34,.5,.2,c,0,.36,0),caja(.14,.36,.18,'#2c3a7a',-.09,0,0),caja(.14,.36,.18,'#2c3a7a',.09,0,0),caja(.32,.32,.32,'#e2b48c',0,.86,0),caja(.33,.1,.33,'#5a3a22',0,1.1,0));
  const br=caja(.1,.42,.1,'#e2b48c',.22,.44,0);br.geometry.translate(0,-.42,0);br.position.y=.86;g.add(br);g.userData={y,s,br};g.scale.setScalar(s);return add(g)};
const anda=(o,t,K)=>{let i=0;while(i<K.length-1&&t>=K[i+1][0])i++;const a=K[i],b=K[Math.min(i+1,K.length-1)];const p=b===a?1:cl((t-a[0])/(b[0]-a[0])),q=ss(p);
  const mv=b!==a&&p>0&&p<1&&(a[1]!==b[1]||a[2]!==b[2]);o.position.set(lerp(a[1],b[1],q),(o.userData.y||0)+(mv?Math.abs(Math.sin(t*11+a[1]))*.07:0),lerp(a[2],b[2],q));
  if(mv)o.rotation.y=Math.atan2(b[1]-a[1],b[2]-a[2]);return mv};
const salta=(o,t,f=7,a=.16)=>{o.position.y=(o.userData.y||0)+Math.abs(Math.sin(t*f))*a};
// pantalla con lienzo vivo: draw(g,W,H,t)
const pantalla=(w,hh,draw,R=110)=>{const tex=lienzo(Math.round(w*R),Math.round(hh*R),()=>{});const mm=new THREE.MeshStandardMaterial({map:tex,emissiveMap:tex,emissive:'#fff',emissiveIntensity:.55,roughness:.6});
  const l=mat('#22252b');const m=new THREE.Mesh(new THREE.BoxGeometry(w,hh,.12).translate(0,hh/2,0),[l,l,l,l,mm,l]);m.castShadow=true;
  m.userData.pinta=t=>{const {g,c}=tex.userData;draw(g,c.width,c.height,t);tex.needsUpdate=true};return m};
// humo de partículas (nacen, crecen y revientan; nada se desvanece)
const nube=(N)=>{const im=new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1,1),new THREE.MeshStandardMaterial({color:'#fff',roughness:1,flatShading:true}),N);im.castShadow=true;im.frustumCulled=false;S.add(im);
  for(let i=0;i<N;i++)im.setColorAt(i,COL.set('#888'));
  return {N,im,pon:(i,x,y,z,s,c)=>{D.position.set(x,y,z);D.scale.setScalar(Math.max(.0001,s));D.rotation.set(i,i*2,0);D.updateMatrix();im.setMatrixAt(i,D.matrix);if(c)im.setColorAt(i,COL.set(c))},
    fin:()=>{im.instanceMatrix.needsUpdate=true;im.instanceColor.needsUpdate=true}}};
const forma=a=>a<.12?a/.12:a>.86?Math.max(0,(1-a)/.14):1;
const humo=(H,t,x,y,z,on,L=2,c='#55565a',esc=1)=>{for(let i=0;i<H.N;i++){const a=((t/L+i/H.N)%1+1)%1,tb=t-a*L;if(!on(tb)){H.pon(i,0,-50,0,.0001);continue}
  H.pon(i,x+(h(i)-.5)*.6+a*.6,y+a*2.4*esc,z+(h(i+9)-.5)*.6-a*.3,(.18+.5*a)*esc*forma(a),c)}H.fin()};
// casita con techo de dos aguas, ventanas y puerta
const techo2=(w,d,y,c,alto=.7)=>{const L=Math.hypot(d/2+.15,alto),a=Math.atan2(alto,d/2+.15);const g=grupo(0,y,0);
  for(const s of [-1,1]){const t=new THREE.Mesh(new THREE.BoxGeometry(w+.3,.1,L).translate(0,0,s*L/2),mat(c));t.rotation.x=s*a;t.position.y=alto;t.castShadow=t.receiveShadow=true;g.add(t)}
  const sh=new THREE.Shape();sh.moveTo(-d/2,0);sh.lineTo(d/2,0);sh.lineTo(0,alto);const tri=new THREE.ExtrudeGeometry(sh,{depth:w-.02,bevelEnabled:false});tri.rotateY(PI/2);tri.translate(-(w-.02)/2,0,0);
  const m=new THREE.Mesh(tri,mat('#d8cbb4'));m.castShadow=m.receiveShadow=true;g.add(m);return g};
const casa=(x,z,c='#e9dcc4',techo='#b5654f',ry=0)=>{const g=grupo(x,0,z,caja(2.2,1.5,1.8,c),caja(.5,.9,.05,'#7a5a3a',.4,0,.92),caja(.5,.4,.05,'#9fd0f0',-.5,.7,.92),techo2(2.2,1.8,1.5,techo,.75));g.rotation.y=ry;return add(g)};
// cámara de seguridad en poste y router con antenas: los «aparatos tontos»; cada uno con su LED
const camara=(x,y,z,ry=0)=>{const led=new THREE.Mesh(new THREE.BoxGeometry(.1,.1,.05),brillo('#69ff7d',.6));const cu=grupo(0,0,0,caja(.56,.3,.3,'#f1ede4',0,0,0),cil(.11,.12,'#22252b',.3,.15,0,10));cu.children[1].rotation.z=PI/2;cu.children[1].position.set(.33,.15,0);
  led.position.set(.39,.15,0);cu.add(led);cu.position.y=.9;const g=grupo(x,y,z,cil(.04,.9,'#5b5e64'),cu);g.rotation.y=ry;g.userData={led,cu};return add(g)};
const router=(x,y,z,ry=0)=>{const led=new THREE.Mesh(new THREE.BoxGeometry(.08,.06,.04),brillo('#69ff7d',.6));led.position.set(.18,.1,.21);const g=grupo(x,y,z,caja(.7,.16,.42,'#2b2e34'),cil(.025,.5,'#2b2e34',-.25,.16,-.15,6),cil(.025,.5,'#2b2e34',.25,.16,-.15,6),led);g.rotation.y=ry;g.userData={led};return add(g)};
const ledC=(m,c,i)=>{m.material.color.set(c);m.material.emissive.set(c);m.material.emissiveIntensity=i};

// ---------- paquetes de tráfico falso: cubitos que viajan en arco (función pura de t)
const NP=1500,PK=new THREE.InstancedMesh(new THREE.BoxGeometry(.17,.17,.17),new THREE.MeshStandardMaterial({color:'#fff',roughness:.5,flatShading:true,emissive:'#3a0000',emissiveIntensity:1}),NP);
PK.frustumCulled=false;PK.castShadow=true;S.add(PK);
// RAF = [{a,b,src(j)→[x,y,z],dst(j)→[x,y,z],n,dur,alto,c,dens(t)}]
const RAF=[];
const rafagas=t=>{let i=0;for(const r of RAF){if(t<r.a-r.dur||t>r.b+r.dur){continue}
  for(let j=0;j<r.n&&i<NP;j++){const u=((t-r.a)/r.dur+j/r.n)%1,uu=u<0?u+1:u,tl=t-uu*r.dur;if(tl<r.a||tl>=r.b||h(j*3+r.n)>(r.dens?r.dens(tl):1))continue;
    const s=r.src(j),d=r.dst(j);D.position.set(lerp(s[0],d[0],uu),lerp(s[1],d[1],uu)+Math.sin(uu*PI)*r.alto,lerp(s[2],d[2],uu));D.rotation.set(t*3+j,t*2+j,0);D.scale.setScalar(1);D.updateMatrix();
    PK.setMatrixAt(i,D.matrix);PK.setColorAt(i,COL.set(r.c(j)));i++}}
  for(;i<NP;i++){D.position.set(0,-80,0);D.scale.setScalar(.0001);D.updateMatrix();PK.setMatrixAt(i,D.matrix)}PK.instanceMatrix.needsUpdate=true;if(PK.instanceColor)PK.instanceColor.needsUpdate=true};
const ROJOS=j=>['#ff3347','#ff6a3c','#ffcf3a','#ff3347'][j%4];

// =====================================================================================================================
// SUELO Y CAMINO
// =====================================================================================================================
add(caja(300,.4,120,'#d3ccbc',100,-.4,0));
add(caja(240,.06,2.4,'#4a4d54',100,0,9));
{const im=new THREE.InstancedMesh(new THREE.BoxGeometry(.9,.02,.12),mat('#f6f3ec'),120);for(let i=0;i<120;i++){D.position.set(-20+i*2,.07,9);D.scale.setScalar(1);D.rotation.set(0,0,0);D.updateMatrix();im.setMatrixAt(i,D.matrix)}S.add(im)}
for(let i=0;i<70;i++){const x=-24+i*3.4+h(i)*1.5,z=11.5+h(i+50)*9;add(arbol(x,z,['#8fa98b','#7f9c82','#a3b58f'][i%3],.9+h(i+9)*.7))}
for(let i=0;i<40;i++){const x=-24+i*6+h(i+3)*3,z=-9-h(i+60)*8;add(arbol(x,z,['#7f9c82','#6f8f77'][i%2],1+h(i+3)*.9))}

// =====================================================================================================================
// EL SERVIDOR DE MINECRAFT (x 0): cuarto de servidores y su mundo de bloques flotando encima
// =====================================================================================================================
add(M.cuarto(0,1,9,6,3.2,'#e4e0d8','#bfc4cc'));
{const l=letrero('SERVIDOR DE MINECRAFT',{w:4.6,h:.5,bg:'#22252b',fg:'#7fe0a0',grosor:.06});l.position.set(.4,2.6,-1.86);add(l)}
const RK=[-3,-1.9].map(x=>M.rack(x,-.9,2.4,.9));for(const r of RK)add(r.g);
const RKP=M.rack(2.9,-.9,2.4,1);add(RKP.g);
const srv=grupo(0,0,0);S.add(srv);
const rM=M.rack(0,0,2.6,1.2);srv.add(rM.g);srv.position.set(.5,0,.4);
{const l=letrero('MC',{w:.8,h:.4,bg:'#3f8f5a',fg:'#fff',grosor:.04});l.position.set(0,2.62,.2);srv.add(l)}
const monS=pantalla(2.2,1.3,(g,W,H,t)=>{const caido=t>=T.aguanta;g.fillStyle=caido?(Math.floor(t*4)%2?'#3a0a0a':'#1a0505'):'#0d1a12';g.fillRect(0,0,W,H);g.textBaseline='top';
  g.fillStyle=caido?'#ff5a4a':'#7fe0a0';g.font='400 '+H*.2+'px VT323';g.fillText(caido?'SERVIDOR CAÍDO':'JUGADORES',W*.06,H*.06);
  const n=Math.round(kf([[0,128],[T.cayendo,96],[T.alguien,61],[T.aguanta,0]],t,ss));if(!caido){g.font='400 '+H*.42+'px VT323';g.fillText(String(n),W*.06,H*.3)}
  const p=kf([[0,.25],[T.cayendo,.55],[T.manda,.8],[T.aguanta,1]],t,ss);g.fillStyle='#22252b';g.fillRect(W*.06,H*.8,W*.88,H*.1);g.fillStyle=p>.7?'#ff5a4a':'#ffcf3a';g.fillRect(W*.06,H*.8,W*.88*Math.min(1,p+.03*Math.sin(t*20)),H*.1);
  g.fillStyle='#b9bcc2';g.font='400 '+H*.1+'px VT323';g.fillText('CARGA',W*.06,H*.68)});monS.position.set(-2.1,1.15,1.6);monS.rotation.y=.5;S.add(monS);
// el mundo de bloques: 2 capas instanciadas (pasto arriba, tierra abajo) que se desmoronan
const ISL=[];for(let i=-4;i<=4;i++)for(let j=-3;j<=3;j++){const r=Math.hypot(i*.9,j);if(r>4.2)continue;ISL.push([i,0,j,'#6aa84f']);if(r<3.4)ISL.push([i,-1,j,'#8b5a2b']);if(r<2.2)ISL.push([i,-2,j,'#7a6a5a'])}
const BS=.5,IY=4.1,IX=.6,IZ=1.2;
const isl=new THREE.InstancedMesh(new THREE.BoxGeometry(BS*.98,BS*.98,BS*.98),new THREE.MeshStandardMaterial({color:'#fff',roughness:.9,flatShading:true}),ISL.length);isl.castShadow=isl.receiveShadow=true;isl.frustumCulled=false;S.add(isl);
ISL.forEach((b,i)=>isl.setColorAt(i,COL.set(b[3]).offsetHSL(0,0,(h(i)-.5)*.06)));
const tCae=i=>{const b=ISL[i],r=Math.hypot(b[0],b[2]);return h(i+3)<.1?T.cayendo+.2+h(i)*1.2:T.aguanta-.4+(4.2-r)*.08+h(i)*.5};
const arbolB=grupo(IX-1,IY+BS/2,IZ-.5,caja(.2,.8,.2,'#7a5a3a'),caja(.8,.6,.8,'#3f7f3a',0,.7,0));add(arbolB);
const JUG=[bloque('#3b8fd9',IX+.6,IZ+.4,IY+BS/2,.8),bloque('#d9483b',IX-.3,IZ+1.1,IY+BS/2,.8),bloque('#ffcf3a',IX+1.4,IZ-.6,IY+BS/2,.8)];
const HS=nube(26);

// =====================================================================================================================
// EL ATACANTE (x −13): cuarto oscuro, capucha, monitores y su botón; el dinero que cobra
// =====================================================================================================================
add(M.cuarto(-9,1,5,5,3,'#6d7079','#4a4d54'));
add(grupo(-9,.16,.6,caja(3,.08,1.1,'#5b4630',0,.75,0),caja(.1,.75,1,'#3a2e22',-1.4,0,0),caja(.1,.75,1,'#3a2e22',1.4,0,0)));
const hack=gente('#22252b',-9,1.7,.16,1.15);hack.rotation.y=PI;hack.add(cono(.25,.4,'#22252b',0,.86,0,6));
const monH=pantalla(1.8,1.05,(g,W,H,t)=>{g.fillStyle='#0a0a0a';g.fillRect(0,0,W,H);g.textBaseline='top';g.font='400 '+H*.16+'px VT323';
  if(t<T.no){g.fillStyle='#ff5a4a';g.fillText('> ATACAR mc-server',W*.05,H*.06);const n=Math.floor(kf([[T.manda,0],[T.aguanta,9999]],t,x=>x));g.fillText('PAQUETES '+n,W*.05,H*.3);
    for(let i=0;i<6;i++){g.fillStyle=h(Math.floor(t*12)+i)>.4?'#ff3347':'#552222';g.fillRect(W*(.05+i*.15),H*.6,W*.12,H*.25)}}
  else{g.fillStyle='#ffcf3a';g.font='400 '+H*.2+'px VT323';g.fillText('PAGOS',W*.05,H*.06);const n=Math.floor(kf([[T.cobrar-.3,0],[T.cobrar+1.2,12]],t,eo));g.font='400 '+H*.42+'px VT323';g.fillText('$ '+n*250,W*.05,H*.36)}});
monH.position.set(-9,.99,.15);S.add(monH);
const boton=add(grupo(-8.1,.99,.85,cil(.22,.1,'#22252b',0,0,0,12),cil(.16,.1,'#d9483b',0,.08,0,12)));
const NM=36,mon=new THREE.InstancedMesh(new THREE.CylinderGeometry(.16,.16,.06,12),new THREE.MeshStandardMaterial({color:'#ffcf3a',roughness:.4,metalness:.3,flatShading:true}),NM);mon.castShadow=true;mon.frustumCulled=false;S.add(mon);
const lJug=letrero('NO ES JUEGO',{w:1.9,h:.42,bg:'#d9483b',fg:'#fff',grosor:.05});lJug.position.set(-10.2,.16,2.2);add(lJug);

// =====================================================================================================================
// SERVIDORES CHICOS (x 8…14) Y LA EMPRESA QUE LOS PROTEGE (x 21)
// =====================================================================================================================
const MINI=[8,10,12,14].map((x,i)=>{const r=M.rack(x,-1,1.6,.8);add(r.g);const b=add(caja(.8,.8,.8,'#6aa84f',x,1.6,-1));b.add(caja(.82,.5,.82,'#8b5a2b',0,0,0));return {r,b,x}});
add(caja(15,.06,5,'#c9c2b6',14,0,-.4));
const EX=21.5;
add(grupo(EX,0,-1.4,caja(4.4,3.2,3,'#9fb2c8'),caja(4.6,.25,3.2,'#d8d1c4',0,3.2,0)));
{const l=letrero('PROTECCIÓN\nANTI-ATAQUES',{w:3.6,h:.9,bg:'#0a1f8f',fg:'#fff',grosor:.08});l.position.set(EX,2.1,.12);add(l)}
for(const x of [-1.4,0,1.4])add(caja(.6,.9,.06,'#2c3a4a',EX+x,.8,.12));
const escudo=new THREE.Mesh(new THREE.SphereGeometry(3.6,18,10,0,PI*2,0,PI/2),new THREE.MeshStandardMaterial({color:'#7fd4ff',transparent:true,opacity:.28,roughness:.2,depthWrite:false,side:THREE.DoubleSide,flatShading:true,emissive:'#2a7fff',emissiveIntensity:.3}));
escudo.position.set(EX,0,-1.2);S.add(escudo);
const GR=[];for(let i=0;i<14;i++){const g=new THREE.Mesh(new THREE.BoxGeometry(.06,.9+h(i)*.8,.06),brillo('#ff3347',1.6));const a=h(i+4)*PI*.9+.1,b=h(i+8)*1.1+.2;g.position.set(EX+Math.cos(a)*3.4*Math.cos(b),3.4*Math.sin(b)+.2,-1.2+Math.sin(a)*3.4*Math.cos(b)*.5+1.4);g.rotation.set(h(i)*3,h(i+1)*3,h(i+2)*3);S.add(g);GR.push(g)}
const guard=gente('#0a1f8f',EX+1.6,1.1,0,1);

// =====================================================================================================================
// LA CASA DE LAS VENTANAS (x 36): el que rompe y luego cobra por cuidar
// =====================================================================================================================
const CX=36;
add(grupo(CX,0,-1,caja(4.2,2.6,3,'#efe6d2'),caja(.8,1.4,.06,'#7a5a3a',.2,0,1.52)));
{const r=techo2(4.2,3,2.6,'#b5654f',1.1);r.position.x=CX;r.position.z=-1;add(r)}
const VEN=[[-1.3,1.4],[1.4,1.4],[-1.3,.35]].map(([dx,y],i)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.9,.75,.05),new THREE.MeshStandardMaterial({color:'#9fd0f0',roughness:.2,emissive:'#9fd0f0',emissiveIntensity:.15,flatShading:true}));m.position.set(CX+dx,y+.38,.52);S.add(m);
  add(caja(1,.08,.08,'#f6f3ec',CX+dx,y,.53),caja(1,.08,.08,'#f6f3ec',CX+dx,y+.75,.53));
  const VD=[];for(let q=0;q<6;q++){const v=new THREE.Mesh(new THREE.BoxGeometry(.28,.24,.03),m.material);S.add(v);VD.push(v)}return {m,VD,dx,y}});
add(caja(7,.06,4,'#b9c4a0',CX,0,2.2));
const vandalo=gente('#4a4d54',CX+2.6,3.4,0,1.1);vandalo.add(cono(.24,.38,'#4a4d54',0,.86,0,6));
const PIE=[0,1,2].map(()=>add(bola(.12,'#8e9197')));
const factura=letrero('PROTECCIÓN: $',{w:1.7,h:.48,bg:'#fbf8f1',fg:'#d9483b',grosor:.04});add(factura);

// =====================================================================================================================
// EL BARRIO (x 48…68): casas con cámara y router, el ejército de aparatos; las contraseñas de fábrica
// =====================================================================================================================
const CASAS=[],APA=[];
for(let r=0;r<3;r++)for(let c=0;c<5;c++){const x=49+c*4.4+(r%2)*1.1,z=-6+r*4.2;CASAS.push(casa(x,z,['#e9dcc4','#d9c9b0','#c9d3dc','#e3cfc0'][(r+c)%4],['#b5654f','#8e6a5a','#6d86a0'][(r*2+c)%3]));
  APA.push({o:camara(x-1.4,0,z+1.2,-.4),tipo:'cam',x:x-1.4,z:z+1.2,y:1.05});APA.push({o:router(x+.5,1.5,z+1.15),tipo:'rt',x:x+.5,z:z+1.15,y:1.8})}
APA.forEach((a,i)=>a.d=h(i*7)*.6);
// el router de primer plano con su candado y la lista de contraseñas
const RX=60,RZ=5.6;
add(grupo(RX,0,RZ,caja(2.4,.8,1.2,'#a8865f'),caja(2.6,.08,1.4,'#7a5a3a',0,.8,0)));
const rGrande=add(grupo(RX,.88,RZ,caja(1.6,.34,.9,'#2b2e34'),cil(.05,1,'#2b2e34',-.6,.34,-.3,6),cil(.05,1,'#2b2e34',.6,.34,-.3,6)));
const rLeds=[0,1,2,3].map(i=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.12,.08,.04),brillo('#69ff7d',.6));m.position.set(-.45+i*.3,.2,.46);rGrande.add(m);return m});
const cand=grupo(RX+1.2,.88,RZ+.3,caja(.5,.44,.22,'#d9a441'),new THREE.Mesh(new THREE.TorusGeometry(.17,.05,6,14,PI),mat('#9a9c9f')));cand.children[1].position.y=.44;add(cand);
const llave=add(grupo(0,0,0,new THREE.Mesh(new THREE.TorusGeometry(.14,.05,6,12),mat('#ffcf3a')),caja(.4,.06,.06,'#ffcf3a',.32,-.03,0)));
const CLAVES=['admin / admin','root / 12345','root / xc3511','admin / 1234','root / vizxv','user / user','root / default','support / support','root / 888888','admin / password'];
const lista=pantalla(3.4,4.2,(g,W,H,t)=>{g.fillStyle='#fbf8f1';g.fillRect(0,0,W,H);g.textBaseline='top';g.fillStyle='#22252b';g.font='400 '+H*.07+'px VT323';g.fillText('CONTRASEÑAS DE FÁBRICA',W*.06,H*.03);
  const n=Math.floor(cl((t-T.lista)/1.6)*CLAVES.length+.0001);const px=H*.066;
  CLAVES.forEach((c,i)=>{if(t<T.prueba+i*.32&&i>=n)return;const ok=i===2&&t>=T.prueba+1.1;g.fillStyle=ok?'#14a046':'#5a5d63';g.font='400 '+px+'px VT323';g.fillText((ok?'✓ ':'✗ ')+c,W*.08,H*.14+i*px*1.12)});
  if(t>=T.m60){g.fillStyle='#d9483b';g.font='400 '+H*.1+'px VT323';g.fillText('… +60',W*.55,H*.86)}},90);
lista.position.set(RX-3.4,.2,RZ-.4);lista.rotation.y=.35;S.add(lista);
const NOTAS=[];for(let i=0;i<8;i++){const n=letrero('admin',{w:.7,h:.36,bg:'#ffe27a',fg:'#22252b',grosor:.02,fam:'VT323',peso:400});add(n);NOTAS.push(n)}

// =====================================================================================================================
// EL PLEITO (x 86): un bloque gigante de pasto y dos jugadores que se pelean
// =====================================================================================================================
const PX=86;
const gTex=lienzo(64,64,(g,W,H)=>{for(let i=0;i<8;i++)for(let j=0;j<8;j++){g.fillStyle=j<2?(h(i+j*8)>.5?'#6aa84f':'#5c9a44'):(h(i*3+j*5)>.5?'#8b5a2b':'#7a4e25');g.fillRect(i*8,j*8,8,8)}});gTex.magFilter=THREE.NearestFilter;
const gTop=lienzo(64,64,(g)=>{for(let i=0;i<8;i++)for(let j=0;j<8;j++){g.fillStyle=h(i*8+j)>.5?'#6aa84f':'#5c9a44';g.fillRect(i*8,j*8,8,8)}});gTop.magFilter=THREE.NearestFilter;
const mS=new THREE.MeshStandardMaterial({map:gTex,roughness:.9}),mT=new THREE.MeshStandardMaterial({map:gTop,roughness:.9});
const bGig=new THREE.Mesh(new THREE.BoxGeometry(3.4,3.4,3.4).translate(0,1.7,0),[mS,mS,mT,mS,mS,mS]);bGig.position.set(PX,0,0);bGig.castShadow=bGig.receiveShadow=true;S.add(bGig);
const P1=bloque('#3b8fd9',PX-.6,0,3.4,.9),P2=bloque('#d9483b',PX+.6,0,3.4,.9);P1.rotation.y=PI/2;P2.rotation.y=-PI/2;
for(const p of [P1,P2]){p.userData.br.add(caja(.08,.7,.08,'#c9ced6',0,-.95,0))}


// =====================================================================================================================
// EL EJÉRCITO MIRAI (x 106): cientos de aparatos en formación y las letras que caen
// =====================================================================================================================
const AX=106;
const NA=24*16,arA=new THREE.InstancedMesh(new THREE.BoxGeometry(.5,.22,.32).translate(0,.11,0),new THREE.MeshStandardMaterial({color:'#fff',roughness:.8,flatShading:true}),NA),
  arL=new THREE.InstancedMesh(new THREE.BoxGeometry(.1,.08,.04),new THREE.MeshStandardMaterial({color:'#ff3347',emissive:'#ff3347',emissiveIntensity:2.4}),NA);
for(const m of [arA,arL]){m.castShadow=true;m.frustumCulled=false;S.add(m)}
const ARM=[];for(let j=0;j<16;j++)for(let i=0;i<24;i++){const x=AX-7+i*.62,z=-9+j*.58;ARM.push([x,z,Math.hypot(x-AX,z+4)*.05+h(i*16+j)*.15]);arA.setColorAt(ARM.length-1,COL.set(h(i+j*24)>.5?'#f1ede4':'#3a3d44'))}
const LET=[...'MIRAI'].map((c,i)=>{const l=letrero(c,{w:1.3,h:1.6,bg:'#d9483b',fg:'#fff',grosor:.4,fam:'"Archivo Black"',peso:400});l.position.set(AX-2.8+i*1.4,0,.6);add(l);return l});
const MINI2=[0,1,2].map(i=>{const g=grupo(AX+4+i*1.4,0,3.2,caja(.7,1.1,.6,'#4a5059'),caja(.7,.5,.6,'#6aa84f',0,1.1,0));add(g);return g});

// =====================================================================================================================
// EL FORO (x 128): un tablero de corcho donde se publica el código; las copias vuelan a cualquiera
// =====================================================================================================================
const FX=128;
add(grupo(FX,0,-1.8,caja(5,3.4,.4,'#7a5a3a'),caja(4.6,3,.1,'#c9a26b',0,.2,.25)));
{const l=letrero('FORO DE HACKERS',{w:4,h:.55,bg:'#22252b',fg:'#69ff7d',grosor:.08});l.position.set(FX,3.45,-1.6);add(l)}
for(let i=0;i<5;i++){const n=caja(.8,.6,.03,['#fbf8f1','#ffe27a','#c9ced6'][i%3],FX-1.8+i*.9-.0,1.9-(i%2)*1.1,-1.48);n.rotation.z=(h(i)-.5)*.3;add(n)}
const hoja=letrero('mirai.zip\nCÓDIGO',{w:1.3,h:1.1,bg:'#fbf8f1',fg:'#d9483b',grosor:.03,fam:'VT323',peso:400});hoja.position.set(FX+.2,1,-1.45);add(hoja);
const NDK=10,DESKS=[];for(let i=0;i<NDK;i++){const a=-1.2+i/(NDK-1)*2.4,R=5.4+(i%2)*1.6,x=FX+Math.sin(a)*R,z=-1.4+Math.cos(a)*R*.62;
  const g=grupo(x,0,z,caja(1,.55,.6,'#a8865f'),caja(.5,.34,.05,'#22252b',0,.55,-.1));add(g);const p=gente(['#d9a441','#9fb2c8','#c2b6c9','#8fa98b','#e8843c'][i%5],x,z+.55,0,.8);p.rotation.y=PI;
  const pc=new THREE.Mesh(new THREE.BoxGeometry(.42,.26,.02),brillo('#69ff7d',.2));pc.position.set(x,.72,z-.07);S.add(pc);DESKS.push({x,z,pc,p})}
const COP=DESKS.map(()=>{const c=caja(.5,.03,.36,'#fbf8f1');add(c);return c});

// =====================================================================================================================
// DYN (x 152) Y LOS SITIOS (x 158…170): la agenda de internet; sin ella nadie llega
// =====================================================================================================================
const DX=152;
add(grupo(DX,0,-1.2,caja(4,4.2,3.4,'#c9ced6'),caja(4.2,.25,3.6,'#8e9197',0,4.2,0)));
{const l=letrero('DYN',{w:2.4,h:.9,bg:'#22252b',fg:'#ffcf3a',grosor:.12});l.position.set(DX,3,.52);add(l)}
for(let i=0;i<3;i++)for(let j=0;j<2;j++)add(caja(.7,.6,.06,'#2c3a4a',DX-1.2+i*1.2,.6+j*1.1,.52));
// la agenda: libro abierto sobre el edificio
const LIB=grupo(DX,4.45,-1.2);S.add(LIB);
const tapa=caja(3.2,.12,2.2,'#0a1f8f');LIB.add(sombra(tapa));
const pagI=pantalla(1.5,2,(g,W,H,t)=>{g.fillStyle='#fbf8f1';g.fillRect(0,0,W,H);g.textBaseline='top';const rot=t>=T.sin;const sites=['twitter.com','netflix.com','github.com','reddit.com'];
  g.font='400 '+H*.09+'px VT323';g.fillStyle='#0a1f8f';g.fillText('AGENDA',W*.08,H*.04);
  sites.forEach((s,i)=>{g.fillStyle=rot&&h(i+Math.floor(t*6))>.3?'#d9483b':'#22252b';g.font='400 '+H*.075+'px VT323';g.fillText(rot?'??? ???':s,W*.08,H*(.2+i*.18));g.fillStyle='#8e9197';g.fillText(rot?'':'→ 104.'+(i*37+12),W*.08,H*(.28+i*.18))})},80);
pagI.rotation.x=-PI/2+.25;pagI.position.set(-.8,.14,1);LIB.add(pagI);
const pagD=pantalla(1.5,2,(g,W,H,t)=>{g.fillStyle='#fbf8f1';g.fillRect(0,0,W,H);g.strokeStyle='#c9ced6';g.lineWidth=2;for(let i=0;i<9;i++){g.beginPath();g.moveTo(W*.08,H*(.15+i*.09));g.lineTo(W*.92,H*(.15+i*.09));g.stroke()}},80);
pagD.rotation.x=-PI/2+.25;pagD.position.set(.8,.14,1);LIB.add(pagD);
const SIT=[['TWITTER','#1d9bf0',157.6,-4],['NETFLIX','#e50914',161.2,-3.4],['GITHUB','#24292f',164.8,-4],['REDDIT','#ff4500',168.4,-3.4]].map(([n,c,x,z])=>{
  add(grupo(x,0,z,caja(2.8,2.6+h(x)*1.2,2.4,'#e8e4da'),caja(3,.2,2.6,'#8e9197',0,2.6+h(x)*1.2,0)));const l=letrero(n,{w:2.4,h:.6,bg:c,fg:'#fff',grosor:.1});l.position.set(x,1.4,z+1.24);add(l);
  const no=letrero('✗ NO ABRE',{w:2.1,h:.5,bg:'#22252b',fg:'#ff5a4a',grosor:.06});no.position.set(x,2.3,z+1.4);add(no);
  const fila=[0,1,2].map(q=>gente(['#d9a441','#9fb2c8','#c2b6c9'][q],x-.8+q*.8,z+3.4,0,.85));return {l,no,fila,x,z}});
add(caja(28,.05,1.2,'#e6dfd2',164,0,1.2));

// =====================================================================================================================
// EL JUZGADO (x 182): tres culpables, ninguno a la cárcel, la multa de 8.6 millones
// =====================================================================================================================
const JX=182;
add(caja(9,.3,6,'#e9e2d3',JX,0,-1));
add(grupo(JX,.3,-3,caja(7,.3,2,'#d8d1c4',0,3.2,0)));
{const sh=new THREE.Shape();sh.moveTo(-3.6,0);sh.lineTo(3.6,0);sh.lineTo(0,1.1);const tri=new THREE.Mesh(new THREE.ExtrudeGeometry(sh,{depth:2,bevelEnabled:false}),mat('#e9e2d3'));tri.position.set(JX,3.8,-4);add(tri)}
for(let i=0;i<6;i++)add(cil(.22,3.2,'#f1ede4',JX-2.8+i*1.12,.3,-2.3,12));
{const l=letrero('JUZGADO',{w:2.8,h:.5,bg:'#22252b',fg:'#f1ede4',grosor:.06});l.position.set(JX,3.5,-1.95);add(l)}
const ACU=[0,1,2].map(i=>gente(['#c9a26b','#9fb2c8','#8fa98b'][i],JX-1.4+i*1.4,.6,.3,1));
const CUL=ACU.map((a,i)=>{const l=letrero('CULPABLE',{w:1.3,h:.32,bg:'#d9483b',fg:'#fff',grosor:.04});add(l);return l});
// la celda vacía
const CEX=JX+5.4;add(caja(3,.3,3,'#8e9197',CEX,0,0));
const REJ=[];for(let i=0;i<7;i++){REJ.push(add(cil(.05,2.4,'#22252b',CEX-1.4+i*.46,.3,-1.4,8)))}for(let i=1;i<7;i++)REJ.push(add(cil(.05,2.4,'#22252b',CEX-1.4,.3,-1.4+i*.46,8)));
const puerta=grupo(CEX+1.4,.3,-1.4);for(let i=0;i<6;i++)puerta.add(cil(.05,2.4,'#22252b',0,0,i*.46,8));S.add(sombra(puerta));
add(caja(3,.12,3,'#22252b',CEX,2.7,0));
const vacia=letrero('VACÍA',{w:1.6,h:.5,bg:'#fbf8f1',fg:'#22252b',grosor:.05});vacia.position.set(CEX,.3,1.7);add(vacia);
// la multa: torre de fajos con etiqueta
const MX=JX-5.4,NB=60,fajo=new THREE.InstancedMesh(new THREE.BoxGeometry(1.06,.22,.52).translate(0,.11,0),new THREE.MeshStandardMaterial({color:'#fff',roughness:.85,flatShading:true}),NB);
fajo.castShadow=fajo.receiveShadow=true;fajo.frustumCulled=false;S.add(fajo);
const FAJ=[];for(let n=0;n<NB;n++){const cp=Math.floor(n/6),q=n%6,gi=cp%2;const a=(q%2-.5)*1.12,b=(Math.floor(q/2)-1)*.57;FAJ.push([MX+(gi?b:a),.3+cp*.23,(gi?a:b),gi?PI/2:0]);fajo.setColorAt(n,COL.set(n%6===3?'#f1ede4':n%2?'#6fae6a':'#5c9a58'))}
const TOPF=.3+Math.ceil(NB/6)*.23;
const etq=letrero('$8.6 MILLONES',{w:3.4,h:.8,bg:'#ffcf3a',fg:'#2a1600',grosor:.1});etq.position.set(MX,TOPF,0);add(etq);
const otros=letrero('POR OTROS ATAQUES',{w:3.2,h:.55,bg:'#22252b',fg:'#ff9a8a',grosor:.06});otros.position.set(MX,0,1.9);add(otros);

// =====================================================================================================================
// LA LECCIÓN (x 204): tu escritorio, el router y la cámara; cambias la contraseña de fábrica
// =====================================================================================================================
const LX=204;
add(caja(8,.3,6.6,'#3a3d44',LX,0,0));add(M.cuarto(LX,0,8,6.6,3.4,'#b9b1a4','#3a3d44'));
add(grupo(LX,.3,.4,caja(3.6,.1,1.4,'#7a5a3a',0,.7,0),caja(.12,.7,1.3,'#5b4630',-1.7,0,0),caja(.12,.7,1.3,'#5b4630',1.7,0,0),caja(1.1,.07,.4,'#c9ced6',0,.8,.3)));
const monL=pantalla(3.4,2.3,(g,W,H,t)=>{g.fillStyle='#f1ede4';g.fillRect(0,0,W,H);g.textBaseline='top';g.fillStyle='#0a1f8f';g.fillRect(0,0,W,H*.16);g.fillStyle='#fff';g.font='400 '+H*.12+'px VT323';g.fillText('ROUTER · CONFIGURACIÓN',W*.04,H*.02);
  g.fillStyle='#22252b';g.font='400 '+H*.12+'px VT323';g.fillText('CONTRASEÑA:',W*.06,H*.26);
  g.strokeStyle='#22252b';g.lineWidth=H*.012;g.strokeRect(W*.06,H*.42,W*.88,H*.2);
  const borra=cl((t-T.cambiar)/.5),nueva=Math.max(0,Math.floor((t-T.cambiar-.55)*14));let txt='admin'.slice(0,Math.round(5*(1-borra)));if(borra>=1)txt='•'.repeat(Math.min(14,nueva));
  g.fillStyle=borra<1?'#d9483b':'#22252b';g.font='400 '+H*.16+'px VT323';g.fillText(txt+(Math.floor(t*3)%2?'▌':''),W*.09,H*.44);
  if(nueva>=14){g.fillStyle='#14a046';g.fillRect(W*.06,H*.72,W*.5,H*.17);g.fillStyle='#fff';g.font='400 '+H*.13+'px VT323';g.fillText('GUARDADO ✓',W*.09,H*.73)}},90);
monL.position.set(LX-.3,1.1,-.15);S.add(monL);
const tuR=router(LX+1.3,1.1,.7,-.3),tuC=camara(LX-2.6,.3,1.9,.6);
const tu=gente('#e8e2d6',LX,1.6,.3,1.2);tu.rotation.y=PI;
const lampL=new THREE.Mesh(new THREE.BoxGeometry(.4,.2,.4),brillo('#ffe9b0',1.6));lampL.position.set(LX-1.5,1.9,.3);S.add(lampL);add(cil(.035,.8,'#3a3d44',LX-1.5,1.1,.3,6));
const lTon=letrero('NINGÚN APARATO ES DEMASIADO TONTO',{w:4.6,h:.5,bg:'#d9483b',fg:'#fff',grosor:.06});lTon.position.set(LX,0,2.9);add(lTon);

// =====================================================================================================================
// RÁFAGAS DE TRÁFICO
// =====================================================================================================================
const SRVP=[.5,2,.6];
// el atacante → el servidor
RAF.push({a:T.manda-.3,b:T.aguanta+.6,n:220,dur:1.3,alto:2.2,c:ROJOS,src:j=>[-8.4,1.4,.9],dst:j=>[.5+(h(j)-.5)*1.2,1+h(j+1)*1.8,.9+(h(j+2)-.5)*.8],dens:t=>.25+.75*cl((t-T.manda)/(T.aguanta-T.manda))});
// a los servidores chicos y al escudo de la empresa
RAF.push({a:T.ataca-.2,b:T.es,n:160,dur:1.1,alto:2.6,c:ROJOS,src:j=>[2+h(j)*3,3+h(j+1)*2,4],dst:j=>{const m=MINI[j%4];return [m.x,1.2+h(j)*1.4,-.6]}});
RAF.push({a:T.tambien,b:T.es,n:200,dur:1.2,alto:3,c:ROJOS,src:j=>[13+h(j)*3,5,5],dst:j=>{const a=h(j+5)*PI;return [EX+Math.cos(a)*3.3,.6+h(j)*2.8,-1.2+Math.sin(a)*1.6+1.2]}});
// el barrio: cada aparato dispara hacia el servidor (fuera de cuadro, a la izquierda)
RAF.push({a:T.todos-.1,b:T.facil-.3,n:420,dur:1.6,alto:3.5,c:ROJOS,src:j=>{const a=APA[j%APA.length];return [a.x,a.y,a.z]},dst:j=>[40+h(j)*2,9+h(j+1)*3,-2+h(j+2)*4],dens:t=>.2+.8*cl((t-T.todos)/1.2)});
// el ejército MIRAI contra los servidores chicos
RAF.push({a:T.tumbar-.3,b:T.luego2,n:220,dur:1,alto:2.4,c:ROJOS,src:j=>{const a=ARM[(j*37)%NA];return [a[0],.4,a[1]]},dst:j=>[AX+4+(j%3)*1.4,1+h(j)*.8,3.2]});
// MIRAI contra Dyn
RAF.push({a:T.ataques-.2,b:T.tres-.3,n:420,dur:1.5,alto:4,c:ROJOS,src:j=>[DX-11+h(j)*4,.4,-6+h(j+1)*8],dst:j=>[DX+(h(j)-.5)*3.6,.6+h(j+1)*3.6,.6],dens:t=>.3+.7*cl((t-T.ataques)/1)});
// las copias del código
const tPub=T.cualquiera-.15;

// =====================================================================================================================
// LUZ
// =====================================================================================================================
const foco=new THREE.PointLight('#ff3030',0,16,1.6);S.add(foco);
const noche=t=>kf([[0,0],[T.cayendo,.15],[T.aguanta,.35],[T.no-.3,.45],[T.ataca-.2,.45],[T.ataca+.6,.2],[T.es-.3,0],[T.todos-.3,0],[T.todos+.6,.55],[T.facil-.3,.55],[T.facil+.4,0],
  [T.este-.3,0],[T.este+.6,.8],[T.luego2-.3,.8],[T.luego2+.5,.3],[T.el21-.3,.3],[T.ataques,.75],[T.tres-.3,.75],[T.tres+.5,0],[T.asi-.3,0],[T.asi+.6,.45]],t);
const CD=new THREE.Color('#fff2df'),CN=new THREE.Color('#9fb4e8');

// =====================================================================================================================
// CÁMARA
// =====================================================================================================================
const C=(x,z,Z,o={})=>({x,z,Z,y:o.y??1.4,az:o.az??30,el:o.el??30,oy:o.oy??-.25});
const KC=[[0,C(.6,1.2,4.6,{y:4,az:26,el:24})],[.2,{Z:5.6,y:3.2},T.cayendo+.8],[T.como-.1,{Z:6.4,y:2.4,az:34},2.6],
 [T.alguien-.3,C(-4.2,.8,7.6,{y:1.8,az:24,el:28}),1.2],[T.manda,{x:-3.8,Z:7.4},3],[T.aguanta-.3,C(.4,1,6.8,{y:2.6,az:34}),1],
 [T.no-.3,C(-9,1,4.4,{y:1.4,az:20,el:26}),1.2],[T.cobrar,{Z:4,az:28},2],
 [T.ataca-.25,C(11.2,-.6,5.6,{y:1.6,az:26}),1.1],[T.tambien-.2,C(20.4,0,6.6,{y:1.8,az:30}),1.1],
 [T.es-.3,C(CX+.6,.8,6.4,{y:1.5,az:24,el:22}),1.2],[T.luego-.2,{x:CX+.4,Z:5.8,az:30},1.6],
 [T.y1-.3,C(58,-1,9.4,{y:1,az:30,el:36}),1.3],[T.camaras-.3,{Z:8.2},1.6],[T.casas,{Z:9.6,az:34,el:40},1.6],
 [T.todos-.25,C(56,-1.5,11,{y:2,az:30,el:34}),1],[T.entrar-.2,C(RX-.6,RZ-.4,4.3,{y:1,az:24,el:26}),1.1],[T.lista-.4,C(RX-2,RZ-.4,5.6,{y:1.6,az:30,el:22}),1.1],
 [T.claro-.2,C(56,-1,9.6,{y:1,az:36,el:38}),1.3],
 [T.facil-.3,C(PX,0,5.4,{y:3,az:30}),1.2],[T.pues-.05,{Z:5.2},.01],
 [T.este-.3,C(AX,-2,9.2,{y:.6,az:30,el:30}),1.2],[T.mirai-.3,C(AX-1.4,.4,8.6,{y:1.6,az:20,el:20,oy:-.1}),1],[T.empezo-.2,C(AX+2.6,0,7.4,{y:1.2,az:32,el:30}),1.1],
 [T.luego2-.3,C(FX,0,5.6,{y:1.8,az:28,el:22}),.9],[T.cualquiera-.4,{Z:8,el:34,az:32,y:1},1.4],
 [T.y2-.3,C(DX-2,-1,7.6,{y:2,az:30,el:28}),1.2],[T.ataques-.2,{Z:8.2,x:DX-3},2],
 [T.dyn2-.3,C(DX,-1.2,4.8,{y:4.2,az:30,el:46}),1.2],[T.sin-.2,C(162.6,-1.2,9.4,{y:1.6,az:24,el:30}),1.4],
 [T.tres-.3,C(JX,-.6,5.4,{y:1.8,az:28,el:26}),1.2],[T.ninguno-.25,C(CEX,0,4.6,{y:1.4,az:30}),1],[T.uno-.2,C(MX+.6,.2,5.4,{y:2.2,az:32}),1],[T.otros-.2,{y:1.2,Z:4.8},1],
 [T.asi-.3,C(LX,.4,4.6,{y:1.6,az:24,el:24}),1.2],[T.cambiar-.4,{x:LX-.3,Z:3.4,y:1.9,az:14,el:16},1.2],[T.aparato-.2,C(LX-.6,.8,4.8,{y:1.4,az:30,el:24}),1.4]];
const camKF=t=>{const v={...KC[0][1]};for(const [a,o,d] of KC.slice(1)){const p=eio(k(t,a,d??1.2));if(p<=0)continue;for(const q in o)v[q]=v[q]+(o[q]-v[q])*p}return v};

return t=>{
  const n=noche(t);
  M.luz(1-.75*n);M.sun.color.copy(CD).lerp(CN,n);
  // ---- servidor de Minecraft
  {const ataque=t>=T.manda-.3,caido=t>=T.aguanta;
   srv.position.x=.5+(t>T.cayendo&&t<T.aguanta+.5?Math.sin(t*53)*.02*(1+3*cl((t-T.manda)/3)):0);
   rM.leds.forEach((l,i)=>ledC(l,caido?'#ff3347':ataque||t>T.cayendo?(Math.floor(t*8+i)%2?'#ff3347':'#ffcf3a'):'#69ff7d',caido?(Math.floor(t*3)%2?2.6:.3):1.8));
   for(const r of [...RK,RKP])r.leds.forEach((l,i)=>ledC(l,h(i+Math.floor(t*4))>.3?'#69ff7d':'#2a5a30',1.4));
   if(t<T.no+1)monS.userData.pinta(t);
   const sh=t>T.cayendo?.04*Math.sin(t*41)*(1+2*cl((t-T.manda)/2)):0;
   for(let i=0;i<ISL.length;i++){const b=ISL[i],tc=tCae(i);let y=IY+b[1]*BS,rx=0,dx=0;if(t>=tc){const d=t-tc;y-=7*d*d;rx=d*(2+h(i)*3);dx=(h(i+1)-.5)*d*1.5}
     D.position.set(IX+b[0]*BS+dx+sh,y,IZ+b[2]*BS);D.rotation.set(rx,0,rx*.6);D.scale.setScalar(y<-3?.0001:1);D.updateMatrix();isl.setMatrixAt(i,D.matrix)}isl.instanceMatrix.needsUpdate=true;
   const tA=T.aguanta-.3;arbolB.visible=t<tA+1.4;if(t>=tA){const d=t-tA;arbolB.position.y=IY+BS/2-7*d*d;arbolB.rotation.z=d*2}else arbolB.position.y=IY+BS/2;
   JUG.forEach((j,i)=>{const tf=T.aguanta-.2+i*.15;if(t<tf){j.position.y=IY+BS/2+Math.abs(Math.sin(t*6+i*2))*.25;j.rotation.y=t*1.5+i*2;j.userData.br.rotation.x=Math.sin(t*8+i)*.6;
     if(t>T.cayendo&&i===2&&t<T.cayendo+1.2){j.position.y=IY+BS/2-6*(t-T.cayendo)**2}}else{const d=t-tf;j.position.y=IY+BS/2-7*d*d;j.rotation.z=d*3;j.userData.br.rotation.x=-2.6}
     j.visible=j.position.y>-3&&!(i===2&&t>T.cayendo+1.2&&t<tf)});
   humo(HS,t,.5,2.6,.4,tb=>tb>T.aguanta-.2&&tb<T.no+1,2,'#55565a',1)}
  // ---- el atacante
  {pop(lJug,t,T.jugar-.2,1e9,.3);
   boton.children[1].position.y=t>=T.manda-.35&&t<T.manda-.1?.02:.08;hack.position.y=.16+(t>T.manda&&t<T.aguanta?.012*Math.sin(t*18):0);
   if(t>T.alguien-1&&t<T.ataca+.5)monH.userData.pinta(t);
   for(let i=0;i<NM;i++){const ti=T.cobrar-.25+i*.04,p=k(t,ti,.3),b=p<.6?1-Math.pow(p/.6,2):0;D.position.set(-9.8+(i%3)*.36+(h(i)-.5)*.06,1.0+Math.floor(i/3)*.065+b*2.5,.75+(Math.floor(i/12)%2)*.3);
     D.rotation.set(0,0,0);D.scale.setScalar(t<ti?.0001:1);D.updateMatrix();mon.setMatrixAt(i,D.matrix)}mon.instanceMatrix.needsUpdate=true;
   if(t>=T.cobrar){hack.rotation.y=PI+.6*Math.sin((t-T.cobrar)*2)}}
  // ---- servidores chicos y empresa
  {MINI.forEach((m,i)=>{const tf=T.minecraft2-.4+i*.25;m.r.leds.forEach((l,q)=>ledC(l,t>=tf?(Math.floor(t*6+q)%2?'#ff3347':'#551111'):'#69ff7d',1.8));const d=t-tf-.3;m.b.visible=true;
     if(d>0){m.b.position.y=Math.max(-.2,1.6-5*d*d);m.b.rotation.z=Math.min(1.2,d*2)*(i%2?1:-1);m.b.position.x=m.x+(i%2?1:-1)*Math.min(1,d)*.8}else{m.b.position.y=1.6;m.b.rotation.z=0;m.b.position.x=m.x}});
   const hit=t>=T.tambien+.4;escudo.material.emissiveIntensity=hit?(Math.floor(t*10)%2?1.4:.4):.3;escudo.scale.setScalar(1+(hit?.03*Math.sin(t*30):0));
   GR.forEach((g,i)=>{g.visible=t>=T.protegen+i*.12});guard.position.y=hit?Math.abs(Math.sin(t*9))*.15:0;if(hit)guard.rotation.y=Math.sin(t*4)}
  // ---- la casa de las ventanas
  {anda(vandalo,t,[[T.es-1,CX+3.4,3.6],[T.rompe-.1,CX+.9,2.6],[T.luego,CX+.9,2.6],[T.cobrar2-.2,CX+.6,1.25]]);
   VEN.forEach((v,i)=>{const tr=T.rompe+.15+i*.33;const pi=PIE[i];const q=cl((t-(tr-.35))/.35);pi.visible=q>0&&q<1;if(pi.visible)pi.position.set(lerp(CX+1,CX+v.dx,q),lerp(1.4,v.y+.38,q)+Math.sin(q*PI)*.8,lerp(2.5,.55,q));
     v.m.visible=t<tr;v.VD.forEach((d,q2)=>{const dt=t-tr;d.visible=dt>=0&&dt<1.6;if(!d.visible)return;const ox=((q2%3)-1)*.3,oy=(Math.floor(q2/3)-.5)*.3;d.position.set(CX+v.dx+ox+ox*dt,Math.max(.05,v.y+.38+oy+2*dt-6*dt*dt),.55+dt*(1+h(q2)));d.rotation.set(dt*6+q2,dt*4,0)})});
   pop(factura,t,T.cobrar2-.1,1e9,.3);factura.position.set(vandalo.position.x-.2,1.25+.04*Math.sin(t*5),vandalo.position.z+.3)}
  // ---- el barrio
  {const tC=T.camaras,tR=T.routers;
   APA.forEach((a,i)=>{const t0=(a.tipo==='cam'?tC:tR)+a.d*.6,on=t>=t0,inf=t>=T.todos-.1;ledC(a.o.userData.led,on?'#ff3347':'#69ff7d',on?(inf?(Math.floor(t*8+i)%2?3:1):2.2):.6);
     if(a.tipo==='cam'){a.o.userData.cu.rotation.y=on?Math.sin(t*2+i)*.5:.3*Math.sin(t*.8+i)}
     const s=1+(t>=t0&&t<t0+.3?.4*Math.sin((t-t0)/.3*PI):0);a.o.scale.setScalar(s)});
   // llave que prueba contraseñas en el candado
   const tp=T.prueba,ab=tp+1.1;{const q=t<tp?0:(t-tp)*3;llave.visible=t>=T.entrar-.2&&t<T.lista;llave.position.set(RX+1.2+.55-.12*Math.abs(Math.sin(q*PI)),1.1,RZ+.42);llave.rotation.set(0,0,t<ab?Math.sin(q*PI*2)*.4:0)}
   cand.children[1].position.y=.44+(t>=ab?.2*eb(k(t,ab,.3)):0);cand.children[1].rotation.y=t>=ab?.9*eb(k(t,ab,.3)):0;
   rLeds.forEach((l,i)=>ledC(l,t>=ab?'#ff3347':'#69ff7d',t>=ab?(Math.floor(t*6+i)%2?2.6:.6):1.4));
   lista.visible=t>=T.entrar-.6;if(t>T.entrar-1&&t<T.facil+.5)lista.userData.pinta(t);
   NOTAS.forEach((nn,i)=>{const a=APA[i*3%APA.length];const t0=T.gente-.2+i*.12;pop(nn,t,t0,1e9,.3);nn.position.set(a.x,a.y+(a.tipo==='cam'?.6:.55),a.z+.25)})}
  // ---- el pleito
  {const fr=t>=T.PAU0&&t<T.PAU1?T.PAU0:t;
   P1.userData.br.rotation.x=-1.2+Math.sin(fr*9)*1.1;P2.userData.br.rotation.x=-1.2+Math.sin(fr*9+PI)*1.1;P1.position.x=PX-.6+Math.sin(fr*4.5)*.12;P2.position.x=PX+.6+Math.sin(fr*4.5+1)*.12;
   P1.position.y=3.4+Math.abs(Math.sin(fr*4.5))*.15;P2.position.y=3.4+Math.abs(Math.sin(fr*4.5+1))*.15}
  // ---- el ejército MIRAI
  {const t0=T.ejercito2-.25;const f=t<t0?0:t>t0+1.5?2:1;
   for(let i=0;i<NA;i++){const [x,z,dl]=ARM[i],s=eb(k(t,t0+dl,.25));D.position.set(x,.05,z);D.rotation.set(0,0,0);D.scale.setScalar(t<t0+dl?.0001:Math.max(.0001,s));D.updateMatrix();arA.setMatrixAt(i,D.matrix);
     D.position.set(x+.15,.15,z+.17);D.updateMatrix();arL.setMatrixAt(i,D.matrix)}arA.instanceMatrix.needsUpdate=arL.instanceMatrix.needsUpdate=true;
   arL.material.emissiveIntensity=1.5+1.5*(Math.floor(t*6)%2);
   LET.forEach((l,i)=>cae(l,t,T.mirai-.15+i*.09,0,6,.42));
   MINI2.forEach((m,i)=>{const tf=T.tumbar+.2+i*.3,d=t-tf;m.rotation.z=d>0?-Math.min(PI/2,d*d*6):0;m.position.y=0})}
  // ---- el foro
  {const tP=T.publica;hoja.position.y=t<tP?1+(1-eb(k(t,tP-.6,.4)))*0:1;hoja.visible=t>=tP-.1;if(hoja.visible){const s=Math.max(.0001,eb(k(t,tP-.1,.35)));hoja.scale.set(s,s,s)}
   DESKS.forEach((d,i)=>{const ti=tPub+i*.12,q=cl((t-ti)/.6);const c=COP[i];c.visible=q>0;if(c.visible){c.position.set(lerp(FX+.2,d.x,q),lerp(1.6,.6,q)+Math.sin(q*PI)*2.2,lerp(-1.3,d.z,q));c.rotation.set(0,q*6,q<1?q*3:0)}
     d.pc.material.emissiveIntensity=q>=1?(Math.floor(t*5+i)%2?2:1):.2;if(q>=1)salta(d.p,t+i,10,.08)})}
  // ---- Dyn y los sitios
  {const hit=t>=T.ataques,caida=t>=T.sin+.2;
   LIB.rotation.z=hit?Math.sin(t*37)*.03:0;tapa.position.y=0;
   if(t>T.y2-1&&t<T.tres+.5){pagI.userData.pinta(t);pagD.userData.pinta(t)}
   SIT.forEach((s,i)=>{const tn={0:T.twitter,1:T.netflix,2:T.github,3:T.reddit}[i];pop(s.no,t,tn,1e9,.3);
     s.l.material[4].emissive?.set(caida&&t>=tn?'#000':'#000');
     s.fila.forEach((p,q)=>{if(t<tn)anda(p,t,[[T.sin-.5,s.x-.8+q*.8,s.z+5],[T.sin+.6,s.x-.8+q*.8,s.z+3.2]]);else{p.position.set(s.x-.8+q*.8,0,s.z+3.2);p.rotation.y=PI+Math.sin(t*3+q)*.6;if(t<tn+1.2)salta(p,t+q,9,.12)}})})}
  // ---- el juzgado
  {ACU.forEach((a,i)=>{pop(a,t,T.tres+i*.18,1e9,.3);a.position.y=.3;a.rotation.y=0;const l=CUL[i];pop(l,t,T.culpables+i*.15,1e9,.3);l.position.set(JX-1.4+i*1.4,1.4+.03*Math.sin(t*4+i),.7)});
   puerta.rotation.y=t>=T.ninguno?-1.9*eb(k(t,T.ninguno,.5)):0;pop(vacia,t,T.carcel-.1,1e9,.3);
   const t0=T.m86-.2,dt=1.2/NB;for(let i=0;i<NB;i++){const [x,y,z,ry]=FAJ[i],ti=t0+i*dt,p=k(t,ti,.3);const b=p<.6?1-Math.pow(p/.6,2):Math.abs(Math.sin((p-.6)/.4*PI))*.06*(1-p);
     D.position.set(x,y+b*7,z);D.rotation.set(0,ry+(h(i)-.5)*.16,0);D.scale.setScalar(t<ti?.0001:1);D.updateMatrix();fajo.setMatrixAt(i,D.matrix)}fajo.instanceMatrix.needsUpdate=true;
   cae(etq,t,T.dolares,TOPF,5,.42);cae(otros,t,T.otros-.1,0,4,.4)}
  // ---- la lección
  {if(t>T.asi-1.5)monL.userData.pinta(t);ledC(tuR.userData.led,t>=T.cambiar+1.6?'#69ff7d':'#ff3347',2);ledC(tuC.userData.led,t>=T.tonto?(Math.floor(t*4)%2?'#ff3347':'#551111'):'#69ff7d',2.4);
   tuC.userData.cu.rotation.y=t>=T.aparato?Math.sin(t*1.6)*.5:0;tu.position.y=.3+(t>T.programas&&t<T.fabrica3+.6?.014*Math.sin(t*18):0);cae(lTon,t,T.tonto-.2,0,4,.4);lampL.material.emissiveIntensity=1.2+n*2}
  rafagas(t);
  // ---- foco rojo en los golpes
  if(t>=T.aguanta-.3&&t<T.no){foco.color.set('#ff3030');foco.position.set(.5,3.6,2.4);foco.intensity=(Math.floor(t*6)%2?1:.35)*50;foco.distance=12}
  else if(t>=T.este-.3&&t<T.luego2){foco.color.set('#ff3030');foco.position.set(AX,3,0);foco.intensity=40;foco.distance=16}
  else if(t>=T.ataques&&t<T.tres){foco.color.set('#ff3030');foco.position.set(DX,6,2);foco.intensity=(Math.floor(t*5)%2?1:.4)*60;foco.distance=18}
  else if(t>=T.asi-.3){foco.color.set('#ffd9a0');foco.position.set(LX-1.4,3,1.5);foco.intensity=30;foco.distance=10}
  else foco.intensity=0;
  // ---- cámara
  const v=camKF(t);
  if(t>=T.aguanta&&t<T.aguanta+.6){const a=(1-(t-T.aguanta)/.6)*.2;v.x+=Math.sin(t*61)*a;v.y+=Math.cos(t*53)*a}
  if(t>=T.mirai&&t<T.mirai+.7){v.y+=Math.sin(t*70)*.08*(1-(t-T.mirai)/.7)}
  if(t>=T.ataques&&t<T.ataques+.6){const a=(1-(t-T.ataques)/.6)*.16;v.x+=Math.sin(t*61)*a}
  M.camara([[0,v]]);
};
