"""Estilo «Plastilina 3D» (propuesta v2b de Plastilina): la misma plastilina pastel, gordita y mate con huellas, pero TODO
modelado en three.js y moviéndose liso a 30 cps (resortes, squash & stretch, bamboleo al asentarse; sin temblor ni steps()).

- Placas gruesas con canto y bisel; el texto va en relieve (mapa de color + mapa de relieve del mismo lienzo): `C.placa`.
- Objetos modelados (teléfono, micrófono, laptops, engrane, tijeras, palomita, flecha, cronómetro, lupa, pesa, foco…): LIB.
- Integración con la toma: luz cálida de arriba (la barra del monitor) + relleno frío de pantallas, sombra sobre el video
  (`C.pared` = plano ShadowMaterial detrás, `C.repisa` = sombra de contacto sobre un borde real) y `C.tapa` (oclusor
  invisible: lo que cae «detrás del monitor» desaparece tras su borde y lo que entra sale de ahí).
- Entradas/salidas físicas: `C.cae`, `C.brota`, `C.pega` (lanzada contra el vidrio), `C.sube`/`C.hunde` (por detrás de
  un borde), `C.vuela`, `C.voltea`. Nada usa opacidad.
- Sets a pantalla completa: `C.set(color)` (piso + ciclorama) y cámara libre (`C.cam`), con `C.pon3` en unidades de mundo.

Contrato de captura: window.__seek(s), window.__listo (falla si falta una fuente o se pierde WebGL), window.__c3.
Todo es función de t (segundos del video final = S0 + s). No modifica plastilina.py: solo reusa su paleta y fuentes.

    html = pagina(js, dur, S0=inicio, T={'nombre': segundos}, lleno=None | {'color': '#cfe6ff', 'entra': (x, y), 'sale': (x, y)})
    js = cuerpo JS; recibe C, THREE, T y los modelos de LIB; devuelve t => {…} (t en segundos del video final).
"""
import json
import plastilina as P
import ellog_gloss as G

PAS = P.PAS
FONTS = P.FONTS
FPS = 30

IMP = """import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {SVGLoader} from 'three/addons/loaders/SVGLoader.js';
"""

RT = r"""
const _F=['700 80px Fredoka','600 80px Fredoka','900 80px Nunito','800 80px Nunito'];
await Promise.all(_F.map(f=>document.fonts.load(f)));await document.fonts.ready;
{const m=_F.filter(f=>!document.fonts.check(f));if(m.length)throw new Error('faltan fuentes: '+m)}
const el=document.getElementById('c3');
const ren=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});
ren.setPixelRatio(location.hash.includes('preview')?1:2);ren.setSize(1080,1920);ren.setClearColor(0,0);
ren.shadowMap.enabled=true;ren.shadowMap.type=THREE.PCFShadowMap;ren.toneMapping=THREE.NeutralToneMapping;
el.appendChild(ren.domElement);ren.domElement.addEventListener('webglcontextlost',()=>{window.__perdido=true});
const scene=new THREE.Scene();
const cam=new THREE.PerspectiveCamera(30,1080/1920,1,400);cam.position.set(0,0,40);
const PX=1920/(2*40*Math.tan(15*Math.PI/180)),u=p=>p/PX;
// luz del cuarto: cálida desde arriba-enfrente (barra de luz del monitor), contraluz ámbar y relleno frío de las pantallas
const hemi=new THREE.HemisphereLight('#fff1de','#8f9bd0',1.15);scene.add(hemi);
const sun=new THREE.DirectionalLight('#ffe3c2',2.5);sun.position.set(-7,20,24);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);
Object.assign(sun.shadow.camera,{left:-11,right:11,top:15,bottom:-15,near:1,far:120});sun.shadow.radius=9;sun.shadow.blurSamples=16;sun.shadow.bias=-.0006;sun.shadow.normalBias=.05;
scene.add(sun,sun.target);
const rim=new THREE.DirectionalLight('#ffcf94',1.0);rim.position.set(7,12,-12);scene.add(rim);
const fill=new THREE.DirectionalLight('#a9c8ff',.5);fill.position.set(5,-12,14);scene.add(fill);
// huellas de plastilina (relieve): manchas suaves y rayones de dedo
const _ruido=(n,seed)=>{const c=document.createElement('canvas');c.width=c.height=n;const g=c.getContext('2d');g.fillStyle='#808080';g.fillRect(0,0,n,n);
 let sd=seed;const rn=()=>(sd=(sd*16807)%2147483647)/2147483647;
 for(let i=0;i<260;i++){const x=rn()*n,y=rn()*n,r=(8+rn()*40)*n/512;const gr=g.createRadialGradient(x,y,0,x,y,r);const v=rn()<.5?96:156;
  gr.addColorStop(0,`rgba(${v},${v},${v},.38)`);gr.addColorStop(1,'rgba(128,128,128,0)');g.fillStyle=gr;g.beginPath();g.arc(x,y,r,0,7);g.fill()}
 g.strokeStyle='rgba(92,92,92,.28)';for(let i=0;i<80;i++){g.lineWidth=1+rn()*2;g.beginPath();const x=rn()*n,y=rn()*n;g.arc(x,y,(6+rn()*16)*n/512,rn()*6,rn()*6+1.5);g.stroke()}
 return c};
const RUIDO=_ruido(512,11);
const BUMP=new THREE.CanvasTexture(RUIDO);BUMP.wrapS=BUMP.wrapT=THREE.RepeatWrapping;
const BUMPX=new THREE.CanvasTexture(RUIDO);BUMPX.wrapS=BUMPX.wrapT=THREE.RepeatWrapping;BUMPX.repeat.set(.22,.22);   // extrusiones: UV en unidades de mundo
const FAM={F:'Fredoka',N:'Nunito'};
const _mc=document.createElement('canvas').getContext('2d');
const _norm=(l,o)=>{const q=typeof l==='string'?{t:l}:{...l};q.s=q.s||o.s||64;q.c=q.c||o.tc||'#3b3340';q.f=q.f||'F';q.w=q.w||(q.f==='N'?900:700);q.seg=q.seg||[[q.t,q.c]];q.m=q.m||0;return q};
const _font=(l,k=1)=>`${l.w} ${l.s*k}px ${FAM[l.f]}`;
const _ancho=l=>{_mc.font=_font(l);return l.seg.reduce((a,[t])=>a+_mc.measureText(t).width,0)};
const _alto=L=>L.reduce((a,l)=>a+l.s*1.14+l.m,0);
const _pinta=(cv,cb,w,h,L,o)=>{const K=2;cv.width=cb.width=w*K;cv.height=cb.height=h*K;const g=cv.getContext('2d'),b=cb.getContext('2d');
 g.fillStyle=o.c;g.fillRect(0,0,w*K,h*K);b.fillStyle='#707070';b.fillRect(0,0,w*K,h*K);b.globalAlpha=.8;b.fillStyle=b.createPattern(RUIDO,'repeat');b.fillRect(0,0,w*K,h*K);b.globalAlpha=1;
 let y=(h-_alto(L))/2;
 for(const l of L){y+=l.m;const aw=_ancho(l);let x=o.al==='center'?(w-aw)/2:o.al==='right'?w-o.pad-aw:o.pad;const by=y+l.s*.88;g.font=b.font=_font(l,K);_mc.font=_font(l);
  for(const [t,c] of l.seg){g.fillStyle='rgba(50,25,35,.2)';g.fillText(t,x*K,(by+l.s*.05)*K);g.fillStyle=c||l.c;g.fillText(t,x*K,by*K);
   b.filter=`blur(${Math.max(2,l.s*.045)}px)`;b.fillStyle='#ffffff';b.fillText(t,x*K,by*K);b.filter='none';x+=_mc.measureText(t).width}
  y+=l.s*1.14}};
const _ad=(d,k,v)=>{d[k]=(d[k]||0)+v};
const C={THREE,scene,cam,ren,PX,u,sun,hemi,rim,fill,
 k:(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d)),eo:p=>1-Math.pow(1-p,3),ei:p=>p*p*p,eio:p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,
 mix:(a,b,p)=>a+(b-a)*p,
 h:i=>{const x=Math.sin(i*12.9898+4.1)*43758.5453;return x-Math.floor(x)},
 // resorte subamortiguado 0→1 (f = Hz, z = amortiguamiento): se pasa y regresa
 sp:(t,t0,f=3,z=.42)=>{const x=t-t0;if(x<=0)return 0;const w=2*Math.PI*f,wd=w*Math.sqrt(1-z*z);return 1-Math.exp(-z*w*x)*(Math.cos(wd*x)+z*w/wd*Math.sin(wd*x))},
 barro:(c,o={})=>new THREE.MeshPhysicalMaterial({color:c,roughness:.8,metalness:0,bumpMap:BUMP,bumpScale:3,sheen:.45,sheenRoughness:.55,sheenColor:new THREE.Color('#fff1e0'),...o}),
 sombra:o=>{o.traverse(m=>{if(m.isMesh){m.castShadow=true;m.receiveShadow=true}});return o},
 grupo:()=>new THREE.Group(),
 bola:(r,c,o)=>C.sombra(new THREE.Mesh(new THREE.SphereGeometry(u(r),40,28),C.barro(c,o))),
 capsula:(r,l,c,o)=>C.sombra(new THREE.Mesh(new THREE.CapsuleGeometry(u(r),u(l),10,28),C.barro(c,o))),
 caja:(w,h,d,c,r,o)=>C.sombra(new THREE.Mesh(new RoundedBoxGeometry(u(w),u(h),u(d),6,u(Math.min(r??Math.min(w,h,d)*.3,Math.min(w,h,d)*.49))),C.barro(c,o))),
 dona:(r,g,c,o)=>C.sombra(new THREE.Mesh(new THREE.TorusGeometry(u(r),u(g),20,56),C.barro(c,o))),
 cil:(r,h,c,o)=>C.sombra(new THREE.Mesh(new THREE.CylinderGeometry(u(r),u(r),u(h),44),C.barro(c,o))),
 cono:(r,h,c,o)=>C.sombra(new THREE.Mesh(new THREE.ConeGeometry(u(r),u(h),36),C.barro(c,o))),
 // rectángulo redondeado (px) y extrusión con bisel gordito (d = grosor total, b = bisel)
 rrect:(w,h,r)=>{w=u(w);h=u(h);r=Math.min(u(r),w/2,h/2);const s=new THREE.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.quadraticCurveTo(x+w,y,x+w,y+r);s.lineTo(x+w,y+h-r);
  s.quadraticCurveTo(x+w,y+h,x+w-r,y+h);s.lineTo(x+r,y+h);s.quadraticCurveTo(x,y+h,x,y+h-r);s.lineTo(x,y+r);s.quadraticCurveTo(x,y,x+r,y);return s},
 poli:pts=>{const s=new THREE.Shape();pts.forEach(([x,y],i)=>i?s.lineTo(u(x),u(y)):s.moveTo(u(x),u(y)));s.closePath();return s},
 ext:(shape,d,b,c,o)=>{const g=new THREE.ExtrudeGeometry(shape,{depth:Math.max(.001,u(d-2*b)),bevelEnabled:b>0,bevelThickness:u(b),bevelSize:u(b),bevelSegments:5,curveSegments:14});
  g.translate(0,0,-u(d-2*b)/2);return C.sombra(new THREE.Mesh(g,C.barro(c,{bumpMap:BUMPX,...o})))},
 logo:(d,size,c,grosor=40)=>{const data=new SVGLoader().parse(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="${d}"/></svg>`);
  const shapes=data.paths.flatMap(p=>SVGLoader.createShapes(p));const g0=new THREE.ShapeGeometry(shapes);g0.computeBoundingBox();const bw=g0.boundingBox.max.x-g0.boundingBox.min.x;
  const k=bw/size;const g=new THREE.ExtrudeGeometry(shapes,{depth:grosor*k*.5,bevelEnabled:true,bevelThickness:grosor*k*.3,bevelSize:grosor*k*.14,bevelSegments:6,curveSegments:24});
  g.rotateX(Math.PI);g.center();const s=u(size)/bw;g.scale(s,s,s);return C.sombra(new THREE.Mesh(g,C.barro(c)))},
 mide:(lineas,o={})=>{const L=lineas.map(l=>_norm(l,o)),pad=o.pad??34;return {w:Math.ceil(Math.max(...L.map(_ancho))+pad*2),h:Math.ceil(_alto(L)+pad*1.7)}},
 // placa gruesa de plastilina con texto en relieve. lineas = ['texto' | {t|seg:[[txt,color]…], s, c, f:'F'|'N', m}]; atras = líneas del reverso
 placa:o=>{o={d:64,r:50,c:'#fff8ef',al:'left',pad:34,s:64,...o};const m=C.mide(o.lineas,o),w=o.w||m.w,h=o.h||m.h,b=o.d*.34,G=new THREE.Group();
  G.add(C.ext(C.rrect(w-2*b,h-2*b,o.r-b),o.d,b,o.c));
  const cara=(L,c,atras)=>{const cv=document.createElement('canvas'),cb=document.createElement('canvas'),tex=new THREE.CanvasTexture(cv),tb=new THREE.CanvasTexture(cb);
   tex.colorSpace=THREE.SRGBColorSpace;tex.anisotropy=8;tb.anisotropy=4;
   const sg=new THREE.ShapeGeometry(C.rrect(w-2*b+2,h-2*b+2,o.r-b),14),p=sg.attributes.position,uv=sg.attributes.uv;for(let i=0;i<p.count;i++)uv.setXY(i,p.getX(i)/u(w)+.5,p.getY(i)/u(h)+.5);
   const me=new THREE.Mesh(sg,C.barro('#ffffff',{map:tex,bumpMap:tb,bumpScale:o.relieve??7}));me.receiveShadow=true;me.position.z=u(o.d)/2+.003;if(atras){me.rotation.y=Math.PI;me.position.z*=-1}
   const pinta=LL=>{const key=JSON.stringify(LL);if(me.userData.key===key)return;me.userData.key=key;_pinta(cv,cb,w,h,LL.map(l=>_norm(l,o)),{...o,c});tex.needsUpdate=tb.needsUpdate=true};pinta(L);G.add(me);return pinta};
  G.userData.pinta=cara(o.lineas,o.c);if(o.atras)G.userData.pintaAtras=cara(o.atras,o.c2||o.c,true);
  G.userData.w=w;G.userData.h=h;G.userData.alto=h;return G},
 // ── integración con la toma
 at:(o,x,y,z=0)=>{const k=(40-z)/40;o.position.set((x-540)/PX*k,(960-y)/PX*k,z);return o},
 // pared invisible detrás (recibe sombras sobre el video)
 pared:(z=-.9,op=.17)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(60,80),new THREE.ShadowMaterial({opacity:op}));m.position.z=z;m.receiveShadow=true;scene.add(m);return m},
 // repisa invisible sobre un borde real (y en px): sombra de contacto de lo que se para encima. x0..x1 px, inclinación en rad (borde chueco)
 repisa:(y,x0=0,x1=1080,op=.5,rz=0)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(u(x1-x0),2.4),new THREE.ShadowMaterial({opacity:op}));m.rotation.set(-Math.PI/2+.5,0,0);m.position.set(0,-.3,.55);
  const g=new THREE.Group();g.add(m);C.at(g,(x0+x1)/2,y,.5);g.rotation.z=rz;m.receiveShadow=true;scene.add(g);return g},
 // oclusor invisible (px): tapa lo que pase por detrás (z < -1.5), p. ej. todo lo que queda bajo el borde del monitor
 tapa:(x0,y0,x1,y1,rz=0,z=-1.5)=>{const k=(40-z)/40,m=new THREE.Mesh(new THREE.PlaneGeometry(u(x1-x0)*k,u(y1-y0)*k),new THREE.MeshBasicMaterial({colorWrite:false}));
  C.at(m,(x0+x1)/2,(y0+y1)/2,z);m.renderOrder=-5;if(rz){const p=new THREE.Group();p.add(m);C.at(p,x0,y0,z);m.position.set(u(x1-x0)*k/2,-u(y1-y0)*k/2,0);p.rotation.z=rz;scene.add(p);return p}scene.add(m);return m},
 // luz cálida que sube desde la barra de luz real (px)
 barra:(x,y,i=30,c='#ffd9a6')=>{const l=new THREE.PointLight(c,i,14,1.6);C.at(l,x,y,3.2);scene.add(l);return l},
 // ── movimiento (todo se acumula en userData y lo aplica pon/posa/pon3)
 cae:(o,t,t0,H=760,T=.4)=>{const d=o.userData,x=t-t0;if(x<0){d.vis=false;return 0}
  if(x<T){const p=x/T;_ad(d,'dy',H*(1-p*p));d.sq=[1-.12*p,1+.18*p]}
  else{const v=x-T,w=Math.cos(v*2*Math.PI*3.3)*Math.exp(-6.5*v);_ad(d,'dy',H*.05*Math.abs(Math.sin(v*Math.PI/.27))*Math.exp(-5.5*v));d.sq=[1+.11*w,1-.17*w];
   _ad(d,'rz',.05*Math.sin(v*2*Math.PI*2.5)*Math.exp(-4.5*v))}
  return Math.min(1,x/T)},
 brota:(o,t,t0,f=3.1,z=.36)=>{const d=o.userData;if(t<t0){d.vis=false;return 0}d.sq=[Math.max(.001,C.sp(t,t0,f,z)),Math.max(.001,C.sp(t,t0,f*.8,z))];return C.k(t,t0,.5)},
 // lanzada desde la cámara: llega grande, se estampa y vibra (para lo que va «pegado» al vidrio del monitor)
 pega:(o,t,t0,dx=140,dy=-220)=>{const d=o.userData,x=t-t0;if(x<0){d.vis=false;return 0}const T=.24;
  if(x<T){const p=x/T,q=1-p*p;_ad(d,'dx',dx*q);_ad(d,'dy',dy*q);_ad(d,'dz',10*q);_ad(d,'rz',.5*q);_ad(d,'rx',-.6*q);const s=1+1.1*q;d.sq=[s,s]}
  else{const v=x-T,w=Math.cos(v*2*Math.PI*3.6)*Math.exp(-7*v);d.sq=[1+.13*w,1+.09*w,1-.4*w];_ad(d,'rz',.07*Math.sin(v*2*Math.PI*2.8)*Math.exp(-5*v))}
  return Math.min(1,x/T)},
 // sale volando (anticipación + aceleración). dx, dy en px (dy hacia arriba)
 vuela:(o,t,t0,dx=700,dy=0,T=.5)=>{const d=o.userData,x=t-t0;if(x<0)return 0;if(x>=T){d.vis=false;return 1}const a=.14;
  if(x<a){const p=Math.sin(x/a*Math.PI/2);_ad(d,'dx',-dx*.035*p);_ad(d,'dy',-dy*.035*p);d.sq=[(d.sq?.[0]??1)*(1+.1*p),(d.sq?.[1]??1)*(1-.12*p)]}
  else{const p=(x-a)/(T-a),e=p*p;_ad(d,'dx',dx*e-dx*.035*(1-p));_ad(d,'dy',dy*e-dy*.035*(1-p));_ad(d,'rz',-Math.sign(dx||.001)*e*.7);d.sq=[1-.06*e,1+.1*e]}
  return x/T},
 // se asoma por detrás de un borde (oclusor) y cae parada delante. H = px que sube desde abajo del borde
 sube:(o,t,t0,H=420)=>{const d=o.userData,x=t-t0;if(x<0){d.vis=false;return 0}const T=.34,hop=70;
  if(x<T){const p=x/T,e=1-(1-p)*(1-p);_ad(d,'dy',-H+(H+hop)*e);_ad(d,'dz',-3.2);d.sq=[1-.1*(1-p),1+.16*(1-p)]}
  else if(x<T+.16){const p=(x-T)/.16;_ad(d,'dy',hop*(1-p*p))}
  else{const v=x-T-.16,w=Math.cos(v*2*Math.PI*3.3)*Math.exp(-6.5*v);d.sq=[1+.1*w,1-.15*w];_ad(d,'rz',.045*Math.sin(v*2*Math.PI*2.5)*Math.exp(-4.5*v))}
  return Math.min(1,x/(T+.16))},
 // brinquito y se cae por detrás del borde
 hunde:(o,t,t0,H=460)=>{const d=o.userData,x=t-t0;if(x<0)return 0;const a=.12,b=.2,T=.36;if(x>=a+b+T){d.vis=false;return 1}
  if(x<a){const p=Math.sin(x/a*Math.PI/2);d.sq=[(d.sq?.[0]??1)*(1+.14*p),(d.sq?.[1]??1)*(1-.18*p)]}
  else if(x<a+b){const p=(x-a)/b;_ad(d,'dy',60*Math.sin(p*Math.PI/2));d.sq=[1-.08*p,1+.12*p]}
  else{const p=(x-a-b)/T;_ad(d,'dy',60-(H+60)*p*p);_ad(d,'dz',-3.2);_ad(d,'rz',.25*p);d.sq=[.94,1.1]}
  return x/(a+b+T)},
 // multiplica la escala acumulada (latidos, parpadeos)
 esc:(o,sx,sy=sx)=>{const d=o.userData,q=d.sq||[1,1];d.sq=[q[0]*sx,q[1]*sy,q[2]]},
 // aplastada por algo que le cae encima en t0 (se achata y regresa)
 golpe:(o,t,t0,a=.2)=>{const d=o.userData,v=t-t0;if(v<0)return;const w=Math.cos(v*2*Math.PI*3.3)*Math.exp(-6.5*v);const s=d.sq||[1,1];d.sq=[s[0]*(1+a*.8*w),s[1]*(1-a*w),s[2]]},
 // voltereta sobre su eje vertical con brinquito: devuelve el ángulo (0→π)
 voltea:(o,t,t0)=>{const d=o.userData,p=C.sp(t,t0,1.9,.55);const q=C.k(t,t0,.5);_ad(d,'dy',70*Math.sin(q*Math.PI));_ad(d,'ry',Math.PI*p);if(t>t0)C.golpe(o,t,t0+.5,.12);return p},
 // vida en reposo: respira y se mece apenas (liso, sin temblor)
 vive:(o,t,i=0,a=1)=>{const d=o.userData;_ad(d,'rz',.012*a*Math.sin(t*1.7+i*2.1));_ad(d,'ry',.06*a*Math.sin(t*1.15+i*1.3));_ad(d,'dy',2.5*a*Math.sin(t*2.2+i))},
 _alto:o=>{const d=o.userData;if(d.alto==null){const r=o.rotation.clone(),s=o.scale.clone(),p=o.position.clone();o.rotation.set(0,0,0);o.scale.set(1,1,1);o.position.set(0,0,0);o.updateMatrixWorld(true);
   const bx=new THREE.Box3().setFromObject(o);d.alto=(bx.max.y-bx.min.y)*PX;d.cy=(bx.max.y+bx.min.y)/2*PX;o.rotation.copy(r);o.scale.copy(s);o.position.copy(p)}return d.alto},
 // coloca en px de pantalla (centro) a profundidad z, con tamaño constante en pantalla; aplica y limpia lo acumulado. El squash deja fija la base
 pon:(o,x,y,z=0,r=[0,0,0],s=1)=>{const d=o.userData,q=d.sq||[1,1],al=C._alto(o),cy=d.cy||0,zz=z+(d.dz||0),k=(40-zz)/40;
  C.at(o,x+(d.dx||0),y+s*(al/2+q[1]*(cy-al/2))-(d.dy||0),zz);o.rotation.set(r[0]+(d.rx||0),r[1]+(d.ry||0),r[2]+(d.rz||0));o.scale.set(s*q[0]*k,s*q[1]*k,s*(q[2]??q[0])*k);
  o.visible=d.vis!==false;d.dx=d.dy=d.dz=d.rx=d.ry=d.rz=0;d.sq=[1,1];d.vis=true},
 // parada sobre un borde: y = px del borde donde apoya su base
 posa:(o,x,y,z=0,r=[0,0,0],s=1)=>C.pon(o,x,y-C._alto(o)*s/2,z,r,s),
 // en unidades de mundo (sets): la base del objeto apoya en Y (centro=true → Y es su centro)
 pon3:(o,X,Y,Z=0,r=[0,0,0],s=1,centro=false)=>{const d=o.userData,q=d.sq||[1,1],al=C._alto(o),cy=d.cy||0;
  o.position.set(X+u(d.dx||0),Y-(centro?u(al)*s/2:0)+u(d.dy||0)-q[1]*u(cy-al/2)*s,Z+(d.dz||0));o.rotation.set(r[0]+(d.rx||0),r[1]+(d.ry||0),r[2]+(d.rz||0));o.scale.set(s*q[0],s*q[1],s*(q[2]??q[0]));
  o.visible=d.vis!==false;d.dx=d.dy=d.dz=d.rx=d.ry=d.rz=0;d.sq=[1,1];d.vis=true},
 // set a pantalla completa: piso + ciclorama de plastilina del mismo color; la sombra cubre x0..x1
 set:(color,x0=-12,x1=12)=>{const m=C.barro(color,{bumpScale:.6,sheen:.2}),cx=(x0+x1)/2,w=x1-x0+60;
  const piso=new THREE.Mesh(new THREE.PlaneGeometry(w,90),m);piso.rotation.x=-Math.PI/2;piso.position.set(cx,0,20);piso.receiveShadow=true;scene.add(piso);
  const muro=new THREE.Mesh(new THREE.PlaneGeometry(w,70),m);muro.position.set(cx,30,-12);muro.receiveShadow=true;scene.add(muro);
  const cv=new THREE.Mesh(new THREE.CylinderGeometry(7,7,w,40,1,true,Math.PI,Math.PI/2),m.clone());cv.material.side=THREE.BackSide;cv.rotation.z=Math.PI/2;cv.position.set(cx,7,-5);cv.receiveShadow=true;scene.add(cv);
  sun.position.set(cx-10,34,30);sun.target.position.set(cx,4,0);const h=(x1-x0)/2+10;Object.assign(sun.shadow.camera,{left:-h,right:h,top:26,bottom:-22,near:1,far:140});sun.shadow.camera.updateProjectionMatrix();
  sun.shadow.mapSize.set(2048,2048);sun.shadow.radius=5;sun.shadow.normalBias=.08;sun.intensity=2.0;sun.color.set('#fff4e6');hemi.intensity=1.5;hemi.color.set('#ffffff');hemi.groundColor.set(color);rim.intensity=.5;return piso},
 // cámara libre: posición y punto de mira en mundo
 camara:(x,y,z,tx,ty,tz)=>{cam.position.set(x,y,z);cam.lookAt(tx,ty,tz)},
};
"""

# ── Modelos de plastilina (medidas en px a z = 0). Cada uno devuelve un THREE.Group con sombras.
LIB = r"""
const u=C.u,PI=Math.PI;
const laptop=(w,cuerpo='#d9d4dc',pant='#9fd3ff',tecla='#3b3340')=>{const G=C.grupo(),d=w*.66;G.add(C.caja(w,w*.075,d,cuerpo,w*.03));
 const tk=C.caja(w*.84,w*.02,d*.46,tecla,w*.01);tk.position.set(0,u(w*.035),u(-d*.12));G.add(tk);const tp=C.caja(w*.3,w*.02,d*.22,tecla,w*.01);tp.position.set(0,u(w*.033),u(d*.3));G.add(tp);
 const tapa=C.grupo();tapa.position.set(0,u(w*.04),u(-d/2));G.add(tapa);const lid=C.caja(w,d*.96,w*.055,cuerpo,w*.025);lid.position.y=u(d*.48);tapa.add(lid);
 const sc=C.caja(w*.88,d*.8,w*.02,pant,w*.02,{emissive:pant,emissiveIntensity:.32});sc.position.set(0,u(d*.48),u(w*.03));tapa.add(sc);
 G.userData.tapa=tapa;G.userData.sc=sc;tapa.rotation.x=1.5;return G};
const abre=(lp,p)=>{lp.userData.tapa.rotation.x=1.5*(1-p)-.26*p};
const telefono=(h)=>{const G=C.grupo();G.add(C.caja(h*.5,h,h*.085,'#3b3340',h*.07));const s=C.caja(h*.43,h*.9,h*.03,'#9fd3ff',h*.05,{emissive:'#9fd3ff',emissiveIntensity:.3});s.position.z=u(h*.035);G.add(s);
 const r=C.bola(h*.05,'#ff6b6b',{emissive:'#ff6b6b',emissiveIntensity:.4});r.position.set(0,u(h*.3),u(h*.07));G.add(r);const b=C.dona(h*.075,h*.02,'#fff8ef');b.position.set(0,u(-h*.3),u(h*.06));G.add(b);
 G.userData.rec=r;return G};
const micro=(h,c='#c9b6ff')=>{const G=C.grupo(),r=h*.17;const cab=C.capsula(r,h*.2,c);cab.position.y=u(h*.66);G.add(cab);
 for(const y of[.58,.66,.74]){const a=C.dona(r*1.02,h*.014,'#9b6bff');a.rotation.x=PI/2;a.position.y=u(h*y);G.add(a)}
 const arco=C.sombra(new THREE.Mesh(new THREE.TorusGeometry(u(r*1.45),u(h*.028),14,40,PI),C.barro('#3b3340')));arco.rotation.z=PI;arco.position.y=u(h*.56);G.add(arco);
 const pie=C.cil(h*.03,h*.3,'#3b3340');pie.position.y=u(h*.16);G.add(pie);const base=C.cil(h*.2,h*.07,'#3b3340');base.position.y=u(h*.035);G.add(base);return G};
const engrane=(r,c,n=8)=>{const s=new THREE.Shape(),m=n*4;for(let i=0;i<m;i++){const a=(i+.5)/m*2*PI,rr=(i%4<2)?r:r*.76;const x=u(Math.cos(a)*rr),y=u(Math.sin(a)*rr);i?s.lineTo(x,y):s.moveTo(x,y)}s.closePath();
 const h=new THREE.Path();h.absarc(0,0,u(r*.3),0,2*PI,true);s.holes.push(h);const G=C.grupo();G.add(C.ext(s,r*.42,r*.07,c));return G};
const tijeras=(L)=>{const G=C.grupo(),A=[];for(const sg of[1,-1]){const a=C.grupo();const hoja=C.ext(C.poli([[0,-L*.035],[L*.62,-L*.012],[L*.66,L*.01],[0,L*.06]]),L*.05,L*.012,'#e4e0ea');hoja.position.z=u(sg*L*.02);a.add(hoja);
  const br=C.capsula(L*.03,L*.2,'#ff6b6b');br.rotation.z=PI/2+.5;br.position.set(u(-L*.13),u(-L*.07),0);a.add(br);const an=C.dona(L*.1,L*.032,'#ff6b6b');an.position.set(u(-L*.3),u(-L*.16),0);a.add(an);
  if(sg<0)a.scale.y=-1;G.add(a);A.push(a)}
 const p=C.bola(L*.035,'#3b3340');p.position.z=u(L*.05);G.add(p);G.userData.abre=a=>{A[0].rotation.z=a;A[1].rotation.z=-a};G.userData.abre(.3);return G};
const palomita=(s,c='#4cc38a')=>{const G=C.grupo();G.add(C.ext(C.poli([[-s*.5,0],[-s*.3,s*.2],[-s*.12,.02*s],[s*.32,s*.46],[s*.5,s*.28],[-s*.12,-s*.36]]),s*.26,s*.07,c));return G};
const flecha=(L,c='#ff9f43')=>{const G=C.grupo(),a=L*.16;G.add(C.ext(C.poli([[-L/2,-a*.5],[L*.12,-a*.5],[L*.12,-a*1.25],[L/2,0],[L*.12,a*1.25],[L*.12,a*.5],[-L/2,a*.5]]),L*.2,L*.05,c));return G};
const foco=(s)=>{const G=C.grupo();const b=C.bola(s*.36,'#ffe066',{emissive:'#ffd23d',emissiveIntensity:.0});b.position.y=u(s*.6);G.add(b);const c=C.cil(s*.2,s*.26,'#b9a9b5');c.position.y=u(s*.2);G.add(c);
 const p=C.cil(s*.12,s*.1,'#3b3340');p.position.y=u(s*.04);G.add(p);G.userData.b=b;return G};
const cronometro=(r,c='#ff9f43')=>{const G=C.grupo();const cu=C.cil(r,r*.34,c);cu.rotation.x=PI/2;G.add(cu);const ca=C.cil(r*.82,r*.36,'#fff8ef');ca.rotation.x=PI/2;ca.position.z=u(r*.02);G.add(ca);
 for(let i=0;i<12;i++){const m=C.caja(r*.05,r*(i%3?.1:.18),r*.05,'#3b3340',r*.02);const a=i/12*2*PI;m.position.set(u(Math.sin(a)*r*.66),u(Math.cos(a)*r*.66),u(r*.2));m.rotation.z=-a;G.add(m)}
 const ag=C.grupo();const m=C.caja(r*.09,r*.62,r*.07,'#ff6b6b',r*.035);m.position.y=u(r*.26);ag.add(m);ag.position.z=u(r*.25);G.add(ag);const ce=C.bola(r*.1,'#3b3340');ce.position.z=u(r*.26);G.add(ce);
 const bt=C.cil(r*.16,r*.26,'#3b3340');bt.position.y=u(r*1.1);G.add(bt);const bt2=C.cil(r*.26,r*.12,c);bt2.position.y=u(r*1.26);G.add(bt2);G.userData.aguja=ag;G.userData.bt=bt2;return G};
const pesa=(w)=>{const G=C.grupo();const b=C.cil(w*.045,w*.9,'#b9a9b5');b.rotation.z=PI/2;G.add(b);for(const s of[-1,1]){const d=C.cil(w*.24,w*.14,'#3b3340');d.rotation.z=PI/2;d.position.x=u(s*w*.33);G.add(d);
  const e=C.cil(w*.17,w*.1,'#5b5160');e.rotation.z=PI/2;e.position.x=u(s*w*.45);G.add(e)}return G};
const lupa=(r)=>{const G=C.grupo();G.add(C.dona(r,r*.16,'#ff9f43'));const v=new THREE.Mesh(new THREE.CircleGeometry(u(r*.9),40),new THREE.MeshPhysicalMaterial({color:'#cfe9ff',transparent:true,opacity:.3,roughness:.1}));G.add(v);
 const m=C.capsula(r*.14,r*.9,'#3b3340');m.rotation.z=PI/4;m.position.set(u(r*1.2),u(-r*1.2),0);G.add(m);return G};
const ojos=(r)=>{const G=C.grupo(),P=[];for(const s of[-1,1]){const o=C.bola(r,'#fff8ef');o.position.x=u(s*r*1.05);G.add(o);const p=C.bola(r*.42,'#3b3340');p.position.set(u(s*r*1.05),0,u(r*.72));G.add(p);P.push([p,s])}
 G.userData.mira=(x,y)=>P.forEach(([p,s])=>p.position.set(u(s*r*1.05+x*r*.5),u(y*r*.5),u(r*.72)));return G};
const camara=(w)=>{const G=C.grupo();G.add(C.caja(w,w*.66,w*.42,'#3b3340'));const l=C.cil(w*.26,w*.3,'#9fd3ff');l.rotation.x=PI/2;l.position.z=u(w*.3);G.add(l);const l2=C.cil(w*.15,w*.32,'#3b3340');l2.rotation.x=PI/2;l2.position.z=u(w*.31);G.add(l2);
 const f=C.caja(w*.3,w*.14,w*.24,'#5b5160');f.position.set(u(-w*.2),u(w*.38),0);G.add(f);const r=C.bola(w*.07,'#ff6b6b',{emissive:'#ff3b3b',emissiveIntensity:.6});r.position.set(u(w*.34),u(w*.2),u(w*.22));G.add(r);G.userData.rec=r;return G};
// ventana de navegador: barra con tres botones, pastilla de dirección y cuerpo con texto
const ventana=(w,h,url,lineas,o={})=>{const G=C.placa({w,h,c:'#fff8ef',lineas:[{t:' ',s:58},...lineas],...o});const b=C.caja(w-30,62,(o.d||64)+14,'#3b3340',24);b.position.set(0,u(h/2-48),0);G.add(b);
 ['#ff6b6b','#ffd36b','#4cc38a'].forEach((c,i)=>{const d=C.bola(11,c);d.position.set(u(-w/2+56+i*32),u(h/2-48),u((o.d||64)/2+8));G.add(d)});
 const p=C.placa({lineas:[{t:url,s:26,f:'N',c:'#fff3e3'}],c:'#5b5160',d:14,r:22,pad:16});p.position.set(u(60),u(h/2-48),u((o.d||64)/2+10));G.add(p);return G};
// tambor de tres caras (los datos que cambian): gira sobre su eje horizontal
const tambor=(w,h,caras,o={})=>{const G=C.grupo(),ap=h/(2*Math.tan(PI/3));caras.forEach((L,i)=>{const p=C.placa({w,h,lineas:L,d:16,r:18,al:'center',...o,c:o.cs?o.cs[i]:(o.c||'#fff8ef')});const q=C.grupo();p.position.z=u(ap+8);q.add(p);q.rotation.x=i*2*PI/3;G.add(q)});
 for(const s of[-1,1]){const t=C.cil(h*.5,26,'#3b3340');t.rotation.z=PI/2;t.position.x=u(s*(w/2+8));G.add(t)}G.userData.alto=h*1.16;G.userData.cy=0;return G};
// marco con hueco de verdad (la transparencia: por el hueco se ve la toma)
const marco=(w,h,g,c)=>{const s=C.rrect(w-20,h-20,36);const a=C.rrect(w-2*g,h-2*g,22);s.holes.push(new THREE.Path(a.getPoints(10).reverse()));const G=C.grupo();G.add(C.ext(s,40,10,c));return G};
const tableta=(w,c)=>{const G=C.grupo();G.add(C.caja(w,w*1.7,w*.16,'#3b3340',w*.12));const s=C.caja(w*.84,w*1.52,w*.06,c,w*.08,{emissive:c,emissiveIntensity:.25});s.position.z=u(w*.07);G.add(s);
 const b=C.caja(w*.5,w*.14,w*.05,'#3b3340',w*.05);b.position.set(u(-w*.1),u(w*.42),u(w*.11));G.add(b);const d=C.bola(w*.16,'#fff8ef');d.position.set(u(w*.12),u(-w*.2),u(w*.1));G.add(d);return G};
// letrero/pizarrón parado en el piso: placa (centro a Y unidades) sobre dos postes
const letrero=(o,Y,esc=1,sep=2.4)=>{const G=C.grupo(),p=C.placa(o);p.scale.setScalar(esc);p.position.y=Y;G.add(p);
 for(const s of[-1,1]){const k=C.cil(15,Y*C.PX,'#b9a9b5');k.position.set(s*sep,Y/2,-u(o.d||64)*esc/2-.2);G.add(k)}G.userData.p=p;return G};
const tache=(s,c='#ff6b6b')=>{const G=C.grupo();for(const a of[.78,-.78]){const k=C.capsula(s*.1,s*.9,c);k.rotation.z=a;G.add(k)}return G};
const moneda=(svg,r,c='#ff6b6b',cl='#fff8ef')=>{const G=C.grupo();const d=C.cil(r,r*.38,c);d.rotation.x=PI/2;G.add(d);for(const s of[1,-1]){const l=C.logo(svg,r*1.25,cl,r*.25);l.position.z=u(s*r*.25);if(s<0)l.rotation.y=PI;G.add(l)}return G};
"""


def pagina(js, dur, S0=0.0, T=None, lleno=None, lib=''):
    """Página 1080×1920 con un solo renderer WebGL. lleno=None → capa transparente sobre la cámara (cámara fija, px de pantalla).
    lleno={'entra': (x, y) | None, 'sale': (x, y) | None} → escena opaca: entra/sale con un círculo que se abre/cierra (sin fundido)."""
    clip = ''
    if lleno:
        e, s = lleno.get('entra'), lleno.get('sale')
        clip = ('const _cl=s=>{let r=2400,x=540,y=960;'
                + (f'if(s<.6){{const p=s/.6;r=2400*(1-Math.pow(1-p,3))*(1+.08*Math.sin(p*Math.PI));x={e[0]};y={e[1]}}}' if e else '')
                + (f'if(s>{dur - .45:.3f}){{const p=Math.min(1,(s-{dur - .45:.3f})/.43);r=2300*Math.pow(1-p,2.2);x={s[0]};y={s[1]}}}' if s else '')
                + 'el.style.clipPath=`circle(${r.toFixed(1)}px at ${x}px ${y}px)`};')
    return f"""<!doctype html><html><head><meta charset="utf-8">{FONTS}
<style>*{{margin:0;padding:0}}html,body{{width:1080px;height:1920px;overflow:hidden;background:transparent}}#c3{{position:absolute;inset:0}}#c3 canvas{{display:block}}</style>
<script>window.__c3=new Promise((ok,no)=>{{window.__c3ok=ok;window.__c3no=no}});window.__listo=window.__c3;window.__seek=s=>{{window.__s=s;window.__sk&&window.__sk(s)}};</script>
<script type="importmap">{{"imports":{{"three":"{G.THREE}/build/three.module.js","three/addons/":"{G.THREE}/examples/jsm/"}}}}</script>
</head><body><div id="c3"></div>
<script type="module">
{IMP}try{{
{RT}
const S0={S0},DUR={dur},T={json.dumps(T or {})};
const update=await (async(C,THREE,T)=>{{{LIB}{lib}
{js}
}})(C,THREE,T);
{clip}
window.__sk=s=>{{if(window.__perdido||ren.getContext().isContextLost())throw new Error('contexto WebGL perdido');s=Math.round(s*{FPS})/{FPS};{'_cl(s);' if clip else ''}update(S0+s);ren.render(scene,cam)}};
window.__sk(window.__s||0);window.__c3ok();
}}catch(e){{console.error(e);window.__c3no(e)}}
</script></body></html>"""
