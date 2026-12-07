"""El Log #18 · Nvidia cae por una acusación de espionaje (Alice Huang, la junta investiga, AMD sube) · Recorte 3D v2.
Parte de la plantilla v2 (ellog-16-recorte3d-v2.py): mesa 3D con cámara por sección, capas de papel con sombra y paralaje,
motas, hojas negras con luz roja, entradas alternadas y objetos de cartón (chips, peones, calendario, balanza, caja fuerte…).
Tiempos = el log/18/voz/voz-editada.wav (93.16 s). Salida en el log/18/recorte-v2 (prefijo ellr18v2-).
Uso: python3 ejemplos/ellog-18-recorte3d-v2.py   (escribe HTML, lote.json para capturar.ts --lote, overlays.json y efectos.json)
Cada escena (salvo la última) se captura y queda 0.1 s más larga que su tramo para quedar debajo de la siguiente.
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import recorte as K

OUT = os.path.expanduser('~/Documents/Videos/el log/18/recorte-v2')
REL = 'el log/18/recorte-v2'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 94.0
TOP = 330
PRE = 'ellr18v2-'
PIEZAS, sfx = [], []
N, fase = K.N, K.fase


def S(t, tipo, dur=None):
    sfx.append({'t': round(t, 3), 'tipo': tipo, **({'dur': round(dur, 3)} if dur else {})})


def titular(lineas, A, t, x=None, **kw):
    k = sum(len(re.sub(r'<[^>]+>', ' ', l).split()) for l in lineas)
    for i in range(k):
        S(t + i * .075, 'palabra')
    if any('_' in re.sub(r'<[^>]+>', '', l) for l in lineas):
        S(t + .4, 'marca')
    return K.titular(lineas, A, t, x=x, **kw)


def recorte(x, y, w, h, html, A, t, **kw):
    S(t, 'papel')
    return K.recorte(x, y, w, h, html, A, t, **kw)


def nota(x, y, html, A, t, **kw):
    S(t, 'papel')
    return K.nota(x, y, html, A, t, **kw)


def sello(x, y, txt, A, t, **kw):
    S(t, 'sello')
    return K.sello(x, y, txt, A, t, **kw)


def numero(x, y, html, A, t, **kw):
    S(t, 'golpe')
    return K.numero(x, y, html, A, t, **kw)


def mano(x, y, txt, A, t, **kw):
    S(t, 'lapiz', .3)
    return K.mano(x, y, txt, A, t, **kw)


def ticket(x, y, w, lineas, A, **kw):
    for _, t, d in lineas:
        S(t, 'teclas', d)
    return K.ticket(x, y, w, lineas, A, **kw)


def palomita(x, y, s, A, t, **kw):
    S(t, 'palomita')
    return K.palomita(x, y, s, A, t, **kw)


def rx(tipo, txt, A, t):
    """Palabra que reacciona a lo que pasa en el 3D: puerta (se abre con bisagra), cae (se descuelga), salta, tiembla."""
    return f'<span class="rx-{tipo}" style="--g:{A(t)}">{txt}</span>'


def escena(pid, start, end, body, fondo='papel', css='', ac='var(--rojo)', sigue=True, seed=1, js3d='return t=>{}', entra='rasga', cam=None, motas=None):
    if entra:
        S(start, 'hoja')
    if sigue:
        end += K.COLA
    cam = cam or [[start, 540, 960, 40, 540, 940]]
    mo = motas or (['#e3342a', '#3a3632', '#ffd11a'] if fondo == 'negra' else ['#fbf8f1', '#e3342a', '#ffd11a', '#171513'])
    js = (f'const FONDO="{fondo}",SEED={seed};' + LIB3D + LIB2 + f'const _cm=CAM({json.dumps(cam)});const _mo=motas(16,{json.dumps(mo)});'
          f'const _u=await (async()=>{{{js3d}}})();return t=>{{_cm(t);_mo(t);_u(t)}}')
    body = '<div class="vg"></div><div id="dom">' + body + '</div>'
    PIEZAS.append((pid, start, round(end, 2), K.page(CSS + css, body, round(end - start, 2), S0=start, fondo=fondo, seed=seed, ac=ac, entra=entra, js3d=js)))


def caja(txt, size=96, extra=''):
    return f'<div style="font-weight:900;font-stretch:62%;font-size:{size}px;line-height:.92;text-transform:uppercase;{extra}">{txt}</div>'


def ser(txt, size=48, extra=''):
    return f'<div class="ser" style="font-size:{size}px;line-height:1.05;{extra}">{txt}</div>'


CSS = """
#dom{position:absolute;inset:0;z-index:15;transform-origin:540px 960px}
.vg{position:absolute;inset:0;z-index:14;pointer-events:none;background:radial-gradient(120% 80% at 50% 40%,transparent 55%,rgba(60,40,20,.2))}
.negra .vg{background:radial-gradient(110% 75% at 50% 45%,transparent 45%,rgba(0,0,0,.55))}
/* nada se queda quieto: los papeles y los titulares «hierven» como animación hecha a mano */
.rc{animation:hier 1.5s steps(1) infinite}.tt .ln{animation:hier2 1.25s steps(1) infinite}
@keyframes hier{0%{transform:none}33%{transform:rotate(.45deg) translate(1px,-2px)}66%{transform:rotate(-.4deg) translate(-2px,1px)}}
@keyframes hier2{0%{transform:none}33%{transform:translate(-2px,1px) rotate(-.25deg)}66%{transform:translate(2px,-1px) rotate(.2deg)}}
/* palabras que reaccionan */
[class^="rx-"]{display:inline-block}
.rx-puerta{transform-origin:0 50%;animation:rxP .7s cubic-bezier(.3,1.5,.5,1) var(--g) both}
@keyframes rxP{from{transform:perspective(700px) rotateY(0)}to{transform:perspective(700px) rotateY(-42deg) skewY(-3deg)}}
.rx-cae{transform-origin:0 85%;animation:rxC .8s cubic-bezier(.3,1.7,.5,1) var(--g) both}
@keyframes rxC{from{transform:none}35%{transform:rotate(-5deg)}to{transform:rotate(13deg) translateY(.12em)}}
.rx-salta{animation:rxS .5s cubic-bezier(.3,1.6,.5,1) var(--g) both}
@keyframes rxS{from{transform:none}35%{transform:translateY(-.3em) rotate(-5deg) scale(1.12)}to{transform:none}}
.rx-tiembla{animation:rxT .5s steps(6) var(--g) both}
@keyframes rxT{0%{transform:none}20%{transform:translate(-9px,5px) rotate(-2deg)}40%{transform:translate(8px,-6px) rotate(2deg)}60%{transform:translate(-6px,-3px) rotate(-1deg)}80%{transform:translate(4px,3px)}to{transform:none}}
"""

# cartón de la sala: TV Box, tele, fábrica, casa, llave, servidor, sello de certificado y router; se reutilizan en varias escenas
LIB3D = r"""
const T=THREE;const pa=(c,o)=>P.papel(c,o);const mal=(g,c,x=0,y=0,z=0)=>{const m=new T.Mesh(g,typeof c==='string'?pa(c):c);m.position.set(P.u(x),P.u(y),P.u(z));return m};
const bx=(w,h,d,c,x,y,z)=>mal(new T.BoxGeometry(P.u(w),P.u(h),P.u(d)),c,x,y,z);
const luz=(c,i=1.6)=>new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:i});
const entra=(o,t,t0,d=.5)=>{const q=P.eb(P.k(t,t0,d));o.visible=t>=t0;o.scale.setScalar(Math.max(.001,q));return q};
const brota=(o,t,t0,d=.3)=>{o.visible=t>=t0;if(o.visible)o.scale.setScalar(Math.max(.001,P.eb(P.k(t,t0,d))));return o.visible};
const equis=(l=150)=>{const G=new T.Group();G.add(bx(l,l*.2,l*.14,'#e3342a'),bx(l*.2,l,l*.14,'#e3342a'));G.rotation.z=.78;return P.sombra(G)};
const PUERTA=(w,h,c)=>{const G=new T.Group();const b=bx(w,h,14,c,w/2,h/2,0);G.add(b);G.add(bx(w*.68,h*.32,4,'#fbf8f1',w/2,h*.7,9));const m=mal(new T.SphereGeometry(P.u(w*.07),12,10),'#ffc21a',w*.84,h*.45,14);G.add(m);return P.sombra(G)};
const LLAVE=(s=1,c='#e0ab1f')=>{const G=new T.Group(),m=new T.MeshStandardMaterial({color:c,metalness:.72,roughness:.3});const a=new T.Mesh(new T.TorusGeometry(P.u(48*s),P.u(15*s),12,28),m);a.position.y=P.u(78*s);G.add(a);
 const v=new T.Mesh(new T.CylinderGeometry(P.u(11*s),P.u(11*s),P.u(150*s),14),m);v.position.y=-P.u(5*s);G.add(v);for(const [y,l] of [[-65,38],[-36,28]]){const d=new T.Mesh(new T.BoxGeometry(P.u(l*s),P.u(14*s),P.u(14*s)),m);d.position.set(P.u(l*s/2),P.u(y*s),0);G.add(d)}return P.sombra(G)};
const CASA=(w=420)=>{const G=new T.Group();G.add(bx(w,w*.72,w*.68,'#f3ecdf',0,0,0));const te=new T.Mesh(new T.ConeGeometry(P.u(w*.84),P.u(w*.46),4),pa('#e3342a'));te.position.y=P.u(w*.58);te.rotation.y=Math.PI/4;G.add(te);
 G.add(bx(w*.26,w*.24,6,luz('#ffd65a',.9),w*.24,w*.08,w*.345));const fr=bx(w*.24,w*.46,6,new T.MeshBasicMaterial({color:'#2a2118'}),-w*.16,-w*.13,w*.345);G.add(fr);
 const pu=PUERTA(w*.24,w*.46,'#2457e6');pu.position.set(P.u(-w*.28),P.u(-w*.36),P.u(w*.355));G.add(pu);G.userData.puerta=pu;return G};
// TV Box: cajita negra con LED (userData.led) y puertita trasera roja que se abre (userData.pt)
const TVBOX=(w=300)=>{const G=new T.Group();const cu=new T.Mesh(new T.BoxGeometry(P.u(w),P.u(w*.22),P.u(w)),new T.MeshStandardMaterial({color:'#1d1d22',roughness:.45,metalness:.2}));G.add(cu);
 G.add(bx(w*.98,w*.03,w*.98,'#2f2f36',0,w*.125,0));const led=bx(w*.06,w*.04,6,luz('#3ce07a',2),w*.36,-w*.02,w*.5);G.add(led);
 const c=document.createElement('canvas');c.width=512;c.height=128;const x=c.getContext('2d');x.fillStyle='#1d1d22';x.fillRect(0,0,512,128);x.fillStyle='#e9e4da';x.font='bold 74px Helvetica,Arial,sans-serif';x.textAlign='center';x.fillText('TV BOX',256,92);
 const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;const fr=new T.Mesh(new T.PlaneGeometry(P.u(w*.55),P.u(w*.14)),new T.MeshBasicMaterial({map:tx}));fr.position.set(P.u(-w*.12),0,P.u(w*.502));G.add(fr);
 const pt=PUERTA(w*.2,w*.17,'#e3342a');pt.position.set(P.u(w*.5),P.u(-w*.085),P.u(w*.1));pt.rotation.y=Math.PI/2;G.add(pt);
 const hu=bx(w*.2,w*.17,4,luz('#ff5a3c',1.2),w*.503,0,0);hu.rotation.y=Math.PI/2;G.add(hu);G.userData.led=led;G.userData.pt=pt;return P.sombra(G)};
const TELE=(w=560)=>{const G=new T.Group();G.add(bx(w,w*.6,w*.05,'#171513',0,0,0));const sc=bx(w*.93,w*.52,4,luz('#6ea8ff',.45),0,0,w*.027);G.add(sc);
 G.add(bx(w*.06,w*.14,w*.06,'#171513',0,-w*.36,0),bx(w*.42,w*.03,w*.2,'#171513',0,-w*.43,0));G.userData.pantalla=sc;return P.sombra(G)};
const FABRICA=(w=520)=>{const G=new T.Group();G.add(bx(w,w*.42,w*.5,'#d8cbb2',0,0,0));for(let i=0;i<3;i++){const s=new T.Mesh(new T.ConeGeometry(P.u(w*.2),P.u(w*.18),4),pa('#a8452f'));s.position.set(P.u(-w*.32+i*w*.32),P.u(w*.3),0);s.rotation.y=Math.PI/4;G.add(s)}
 for(const x of [-.34,.08]){G.add(mal(new T.CylinderGeometry(P.u(w*.06),P.u(w*.07),P.u(w*.5),14),'#6a6a70',w*x,w*.45,-w*.12))}for(let i=0;i<4;i++)G.add(bx(w*.13,w*.11,6,luz('#ffd65a',.7),-w*.36+i*w*.24,0,w*.252));
 G.add(bx(w*.2,w*.2,6,'#2a2118',0,-w*.11,w*.252));return P.sombra(G)};
const humo=(n,x0,y0)=>{const H=[];for(let i=0;i<n;i++){const o=P.bola(34,'#d6d1c6',i+3);H.push(o);scene.add(o)}return (t,t0)=>H.forEach((o,i)=>{const u=((t-t0)*.35+i/n)%1;o.visible=t>=t0;o.position.set(P.u(x0-540+40*u),P.u(960-y0+260*u),P.u(40));o.scale.setScalar(.5+u)})};
const SERVIDOR=(w=240)=>{const G=new T.Group();G.add(bx(w,w*1.3,w*.7,'#171513',0,0,0));const L=[];for(let i=0;i<4;i++){G.add(bx(w*.84,w*.2,6,'#2b2b30',0,w*.45-i*w*.3,w*.355));const l=bx(w*.08,w*.06,6,luz('#e3342a',1.5),w*.3,w*.45-i*w*.3,w*.365);L.push(l);G.add(l)}G.userData.leds=L;return P.sombra(G)};
// sello de certificado: medalla con listones y palomita; userData.grietas aparecen cuando se cuartea
const SELLO=(r=150,c='#2c9a5a')=>{const G=new T.Group();const d=new T.Mesh(new T.CylinderGeometry(P.u(r),P.u(r),P.u(26),36),pa(c));d.rotation.x=Math.PI/2;G.add(d);
 const an=new T.Mesh(new T.TorusGeometry(P.u(r*.82),P.u(r*.05),8,40),pa('#fbf8f1'));an.position.z=P.u(14);G.add(an);
 for(const s of [-1,1]){const l=bx(r*.34,r*.95,10,c,s*r*.36,-r*1.05,-6);l.rotation.z=s*.32;G.add(l)}
 const p1=bx(r*.5,r*.14,14,'#fbf8f1',-r*.16,-r*.08,16);p1.rotation.z=-.8;const p2=bx(r*.9,r*.14,14,'#fbf8f1',r*.16,r*.06,16);p2.rotation.z=.85;G.add(p1,p2);
 const gr=new T.Group();for(const [x,y,l,a] of [[-.3,.2,.9,1.1],[.25,-.15,.8,-.6],[.05,.45,.6,.2],[-.1,-.45,.7,2.4]]){const g=bx(r*l,r*.05,30,'#171513',r*x,r*y,8);g.rotation.z=a;gr.add(g)}gr.visible=false;G.add(gr);G.userData.grietas=gr;return P.sombra(G)};
const ROUTER=(w=300,c='#fbf8f1')=>{const G=new T.Group();G.add(bx(w,w*.2,w*.6,c,0,0,0));const L=[];for(let i=0;i<5;i++){const l=bx(w*.06,w*.04,6,luz('#3ce07a',1.6),-w*.32+i*w*.16,0,w*.302);L.push(l);G.add(l)}
 for(const x of [-.38,.38]){const a=mal(new T.CylinderGeometry(P.u(w*.025),P.u(w*.025),P.u(w*.55),10),'#171513',w*x,w*.36,-w*.2);a.rotation.z=x*-.3;G.add(a)}G.userData.leds=L;return P.sombra(G)};
const TEL=(h=230,c='#2457e6')=>{const G=new T.Group();G.add(bx(h*.5,h,h*.08,'#171513',0,0,0));G.add(bx(h*.44,h*.86,4,luz(c,.5),0,0,h*.042));return P.sombra(G)};
const MURO=(w,h)=>{const G=new T.Group();for(let f=0;f*60<h;f++)for(let i=0;i*120<w+60;i++)G.add(bx(112,52,60,(i+f)%3?'#a8452f':'#b9573c',-w/2+i*120+(f%2)*60,f*60,0));return P.sombra(G)};
const linea=(c='#171513')=>{const m=new T.Mesh(new T.CylinderGeometry(P.u(7),P.u(7),1,8),pa(c));scene.add(m);return (a,b)=>{const d=b.clone().sub(a);m.position.copy(a).add(b).multiplyScalar(.5);m.scale.y=Math.max(.001,d.length());m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.normalize())}};
const V3=(x,y,z=150)=>new T.Vector3(P.u(x-540),P.u(960-y),P.u(z));
"""

# v2: la mesa en 3D (el papel/cuadrícula como piso que se mueve con la cámara), cámara con claves, capas de papel, motas, rótulos y utilería
LIB2 = r"""
await Promise.all(['900 100px Archivo','400 100px "Instrument Serif"','italic 400 100px "Instrument Serif"','700 100px Caveat','700 100px "JetBrains Mono"'].map(f=>document.fonts.load(f)));
const DOM=document.getElementById('dom');const hemi=scene.children.find(o=>o.isHemisphereLight);
let _s=SEED*7919+13;const rnd=()=>(_s=(_s*16807)%2147483647)/2147483647;
const lienzo=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
{const N_=FONDO==='negra';const tx=lienzo(960,960,(g,w,h)=>{g.fillStyle=N_?'#2b2825':FONDO==='cuad'?'#f2f0ea':'#f3ecdf';g.fillRect(0,0,w,h);
  if(FONDO==='cuad'){for(let i=0;i<20;i++){g.fillStyle='rgba(36,87,230,.08)';g.fillRect(i*48,0,2,h);g.fillRect(0,i*48,w,2)}for(let i=0;i<4;i++){g.fillStyle='rgba(36,87,230,.17)';g.fillRect(i*240,0,4,h);g.fillRect(0,i*240,w,4)}}
  for(let i=0;i<420;i++){g.strokeStyle=N_?`rgba(255,240,215,${rnd()*.08})`:`rgba(120,92,55,${rnd()*.14})`;g.lineWidth=1+rnd()*2;g.beginPath();const x=rnd()*w,y=rnd()*h;g.moveTo(x,y);g.lineTo(x+rnd()*90-45,y+rnd()*14-7);g.stroke()}
  for(let i=0;i<70;i++){g.fillStyle=N_?`rgba(255,240,215,${rnd()*.12})`:`rgba(90,70,40,${rnd()*.16})`;g.beginPath();g.arc(rnd()*w,rnd()*h,1+rnd()*3,0,7);g.fill()}});
 tx.wrapS=tx.wrapT=T.RepeatWrapping;tx.repeat.set(80*PX/480,120*PX/480);
 const m=new T.Mesh(new T.PlaneGeometry(80,120),N_?new T.MeshStandardMaterial({map:tx,roughness:1}):new T.MeshBasicMaterial({map:tx,toneMapped:false}));m.position.z=-.03;m.receiveShadow=N_;scene.add(m);
 if(N_){hemi.intensity=.42;sun.intensity=.9}}
// cámara: claves [t, x, y, z, miraX, miraY, dur] en px de la hoja (z en unidades; 40 = encuadre plano). Respira sola y se sacude en los golpes.
const _gol=[];const golpe=(t0,a=1)=>_gol.push([t0,a]);
const CAM=K=>t=>{let v=K[0].slice(1,6);for(const k of K.slice(1)){const p=P.eio(P.k(t,k[0],k[6]||1.2));if(p<=0)continue;v=v.map((x,i)=>x+(k[i+1]-x)*p)}
 let sx=.13*Math.sin(t*.9+1)+.06*Math.sin(t*2.3),sy=.11*Math.cos(t*.7)+.05*Math.sin(t*1.9),sh=0;
 for(const [t0,a] of _gol){const d=t-t0;if(d>=0&&d<.5){const e=a*(1-d/.5);sx+=e*.42*Math.sin(d*70);sy+=e*.36*Math.cos(d*55);sh+=e}}
 cam.position.set((v[0]-540)/PX+sx,(960-v[1])/PX+sy,v[2]);cam.lookAt((v[3]-540)/PX,(960-v[4])/PX,0);cam.updateMatrixWorld();
 const o=new T.Vector3(0,0,0).project(cam);const cl=(x,m)=>Math.max(-m,Math.min(m,x));
 const dx=cl(o.x*540*.16,20)+sh*8*Math.sin(t*61),dy=cl(-o.y*960*.16,30)+sh*7*Math.cos(t*47),s=Math.min(1.03,Math.max(.98,1+.12*(40/cam.position.z-1)));
 DOM.style.transform=`translate(${dx.toFixed(1)}px,${dy.toFixed(1)}px) scale(${s.toFixed(4)})`};
const foco=(x,y,i=5,c='#ffe6bd',ang=.42)=>{const s=new T.SpotLight(c,i,0,ang,.8,0);s.position.set(P.u(x-540)-3,P.u(960-y)+7,24);s.target.position.set(P.u(x-540),P.u(960-y),0);scene.add(s,s.target);return s};
// capas de papel sobre la mesa, a distintas alturas (z en unidades): proyectan sombra y hacen paralaje con la cámara
const rasg=(w,h,a=10,n=10)=>{const s=new T.Shape(),p=[],W=P.u(w),H=P.u(h),A=P.u(a);
 for(let i=0;i<=n;i++)p.push([-W/2+i/n*W,H/2-rnd()*A]);for(let i=1;i<=n;i++)p.push([W/2-rnd()*A,H/2-i/n*H]);for(let i=n-1;i>=0;i--)p.push([-W/2+i/n*W,-H/2+rnd()*A]);for(let i=n-1;i>0;i--)p.push([-W/2+rnd()*A,H/2-i/n*H]);
 s.moveTo(p[0][0],p[0][1]);p.slice(1).forEach(q=>s.lineTo(q[0],q[1]));return s};
const plano=(geo,c,x,y,z,rot=0)=>{const m=new T.Mesh(geo,pa(c,{side:T.DoubleSide}));P.at(m,x,y,z);m.rotation.z=rot;m.castShadow=m.receiveShadow=true;scene.add(m);return m};
const capa=(w,h,c,x,y,z=.12,rot=0)=>plano(new T.ShapeGeometry(rasg(w,h)),c,x,y,z,rot);
const disco=(r,c,x,y,z=.2)=>plano(new T.CircleGeometry(P.u(r),48),c,x,y,z);
const sol=(r,n,c,x,y,z=.2,k=.74)=>{const s=new T.Shape();for(let i=0;i<n*2;i++){const a=i/(n*2)*Math.PI*2,R=P.u(r)*(i%2?k:1);i?s.lineTo(Math.cos(a)*R,Math.sin(a)*R):s.moveTo(R,0)}return plano(new T.ShapeGeometry(s),c,x,y,z)};
// motas de papel que caen despacio entre la cámara y la mesa (movimiento constante con paralaje)
const motas=(n,cols)=>{const M=[];for(let i=0;i<n;i++){const m=new T.Mesh(new T.PlaneGeometry(P.u(12+rnd()*16),P.u(8+rnd()*12)),pa(cols[i%cols.length],{side:T.DoubleSide}));m.castShadow=true;scene.add(m);M.push([m,rnd(),rnd(),rnd()])}
 return t=>M.forEach(([m,a,b,c],i)=>{const u=(t*.03*(1+b)+a)%1;m.position.set((a*2-1)*6.6+Math.sin(t*.6+i)*.5,12.5-25*u,1.6+c*6);m.rotation.set(t*(1+a),t*(.7+b),i)})};
// rótulo de papel con texto (lienzo a 2×); con bordes rasgados si se dibuja con rasgC y alphaTest
const txt=(g,s,x,y,font,color,al='left')=>{g.font=font;g.fontStretch=/Archivo/.test(font)?'extra-condensed':'normal';g.fillStyle=color;g.textAlign=al;g.fillText(s,x,y)};
const rotulo=(w,h,draw,o={})=>{const tx=lienzo(w*2,h*2,g=>{g.scale(2,2);draw(g,w,h)});const m=new T.Mesh(new T.PlaneGeometry(P.u(w),P.u(h)),new T.MeshStandardMaterial({map:tx,roughness:.95,side:T.DoubleSide,...o}));m.castShadow=m.receiveShadow=true;return m};
const rasgC=(g,w,h,c,a=12,n=14)=>{g.beginPath();for(let i=0;i<=n;i++)g.lineTo(i/n*w,rnd()*a);for(let i=1;i<=n;i++)g.lineTo(w-rnd()*a,i/n*h);for(let i=n-1;i>=0;i--)g.lineTo(i/n*w,h-rnd()*a);for(let i=n-1;i>0;i--)g.lineTo(rnd()*a,i/n*h);g.closePath();g.fillStyle=c;g.fill();
 for(let i=0;i<60;i++){g.strokeStyle=`rgba(120,92,55,${rnd()*.12})`;g.beginPath();const x=rnd()*w,y=rnd()*h;g.moveTo(x,y);g.lineTo(x+rnd()*60-30,y+rnd()*8-4);g.stroke()}};
const QM='M12 2a7 7 0 0 1 7 7c0 3-2 4-4 5.5-1 .8-1.5 1.5-1.5 3h-3c0-2.5 1-3.6 2.6-4.8C15 11.4 16 10.6 16 9a4 4 0 0 0-8 0H5a7 7 0 0 1 7-7zm-1.5 17h3v3h-3z';
const LUPA=(r=120)=>{const G=new T.Group();G.add(new T.Mesh(new T.TorusGeometry(P.u(r),P.u(r*.13),12,40),pa('#171513')));const v=new T.Mesh(new T.CircleGeometry(P.u(r),40),new T.MeshStandardMaterial({color:'#bfe3ff',transparent:true,opacity:.3,roughness:.1}));G.add(v);
 const mg=mal(new T.CylinderGeometry(P.u(r*.12),P.u(r*.12),P.u(r*1.2),12),'#e3342a',r*1.12,-r*1.12,0);mg.rotation.z=.78;G.add(mg);P.sombra(G);v.castShadow=false;return G};
const CHECK=(r=60,c='#17a35a')=>{const G=new T.Group();const d=new T.Mesh(new T.CylinderGeometry(P.u(r),P.u(r),P.u(14),28),pa(c));d.rotation.x=Math.PI/2;G.add(d);
 const p1=bx(r*.5,r*.17,10,'#fbf8f1',-r*.22,-r*.14,10);p1.rotation.z=-.8;const p2=bx(r*.95,r*.17,10,'#fbf8f1',r*.14,r*.04,10);p2.rotation.z=.85;G.add(p1,p2);return P.sombra(G)};
const MINI=(w,rojo)=>{const G=new T.Group();G.add(new T.Mesh(new T.BoxGeometry(P.u(w),P.u(w*.26),P.u(w)),new T.MeshStandardMaterial({color:'#1d1d22',roughness:.45,metalness:.2})));G.add(bx(w*.98,w*.04,w*.98,'#2f2f36',0,w*.145,0));
 const l=bx(w*.14,w*.08,6,luz(rojo?'#e3342a':'#3ce07a',2),w*.28,-w*.02,w*.5);G.add(l);if(rojo){const p=bx(6,w*.18,w*.26,luz('#ff5a3c',1.3),w*.5,-w*.02,w*.1);G.add(p)}G.userData.led=l;return P.sombra(G)};
const bicho=(r=28)=>{const o=new T.Mesh(new T.OctahedronGeometry(P.u(r)),luz('#e3342a',.7));o.castShadow=true;scene.add(o);return o};
// sale barrido igual que las fases del DOM (objetos que no se mueven solos)
const sal=(o,t,tx)=>{const u=o.userData;if(!u.b){u.b=o.position.clone();u.rz=o.rotation.z}if(t<tx)return;const q=Math.pow(P.k(t,tx,.5),2.2);o.position.set(u.b.x-1250/PX*q,u.b.y-260/PX*q,u.b.z);o.rotation.z=u.rz-.25*q;if(q>=1)o.visible=false};
const ledC=(bo,c)=>{bo.userData.led.material.color.set(c);bo.userData.led.material.emissive.set(c)};
"""

CABE_CSS_BASE = """
.cab{position:absolute;left:0;right:0;top:0;height:250px;z-index:90;background:#f3ecdf;box-shadow:0 10px 24px rgba(0,0,0,.35);animation:cabIn .45s cubic-bezier(.2,1.3,.4,1) both}
.cab:before{content:'';position:absolute;inset:0;background:url("FIBRA");opacity:.45}
@keyframes cabIn{from{transform:translateY(-260px)}to{transform:none}}
.cab .mh{position:absolute;left:44px;right:44px;top:22px;height:108px;display:flex;align-items:flex-end;justify-content:space-between;border-bottom:5px double #171513;padding-bottom:6px}
.cab .lg{font-family:'Instrument Serif',serif;font-size:112px;line-height:.8;letter-spacing:-.02em}
.cab .lg i{color:var(--rojo)}
.cab .ed{text-align:right;font-weight:800;font-stretch:75%;text-transform:uppercase;font-size:24px;letter-spacing:.08em;line-height:1.3}
.cab .ed b{display:block;font-size:30px;color:var(--rojo)}
.cab .cp{position:absolute;right:44px;top:142px;font-weight:900;font-stretch:62%;font-size:40px;text-transform:uppercase;opacity:0;animation:capIn .3s steps(2) var(--d) forwards}
.cab .cp[style*="--x"]{animation:capIn .3s steps(2) var(--d) forwards,capOut .01s linear var(--x) forwards}
@keyframes capIn{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:none}}@keyframes capOut{to{opacity:0}}
.cab .ul{position:absolute;left:44px;top:146px;font-weight:900;font-stretch:62%;font-size:36px;text-transform:uppercase;color:#fff;background:var(--rojo);padding:2px 16px;
  animation:lat 1s steps(1) infinite}
@keyframes lat{50%{background:#171513}}
.tick{position:absolute;left:0;right:0;top:196px;height:54px;background:var(--rojo);overflow:hidden;display:flex;align-items:center}
.tick .mv{display:flex;gap:30px;white-space:nowrap;font-weight:800;font-stretch:80%;font-size:30px;color:#fff;text-transform:uppercase;animation:mv 70s linear infinite;padding-left:1080px}
@keyframes mv{to{transform:translateX(-100%)}}
""".replace('FIBRA', K.FIBRA)

# ───────── utilería nueva del #18 (chips, peones, calendario, carpeta, sobre, nube, escudo, diana, balanza, caja fuerte, columnas de bolsa, banderas)
LIB2 += r"""
const CHIP=(w=300,lab='GPU',c='#1d1d22',lc='#9be15d')=>{const G=new T.Group();G.add(bx(w,w,w*.08,'#2c7a46',0,0,0));
 const die=new T.Mesh(new T.BoxGeometry(P.u(w*.66),P.u(w*.66),P.u(w*.08)),new T.MeshStandardMaterial({color:c,roughness:.35,metalness:.4}));die.position.z=P.u(w*.07);G.add(die);
 const pin=new T.MeshStandardMaterial({color:'#e0ab1f',metalness:.8,roughness:.3});
 for(let i=0;i<7;i++)for(const s of [-1,1]){const a=new T.Mesh(new T.BoxGeometry(P.u(w*.05),P.u(w*.12),P.u(w*.03)),pin);a.position.set(P.u(-w*.33+i*w*.11),s*P.u(w*.53),0);G.add(a);const b=a.clone();b.rotation.z=Math.PI/2;b.position.set(s*P.u(w*.53),P.u(-w*.33+i*w*.11),0);G.add(b)}
 const et=rotulo(w*.6,w*.22,(g,W,H)=>{g.fillStyle=c;g.fillRect(0,0,W,H);txt(g,lab,W/2,H*.8,`900 ${Math.round(H*.86)}px Archivo`,lc,'center')});et.position.z=P.u(w*.115);G.add(et);return P.sombra(G)};
const PEON=(c='#171513',h=260,piel='#efc6a0')=>{const G=new T.Group();G.add(mal(new T.CylinderGeometry(P.u(h*.2),P.u(h*.3),P.u(h*.62),20),c,0,h*.31,0));G.add(mal(new T.SphereGeometry(P.u(h*.17),20,16),piel,0,h*.8,0));
 G.add(mal(new T.CylinderGeometry(P.u(h*.34),P.u(h*.34),P.u(h*.05),24),c,0,h*.025,0));return P.sombra(G)};
const TAG=(s,w=300,bg='#171513',fg='#fbf8f1',h=90)=>{const m=rotulo(w,h,(g,W,H)=>{g.fillStyle=bg;g.fillRect(0,0,W,H);txt(g,s,W/2,H*.78,`900 ${Math.round(H*.74)}px Archivo`,fg,'center')});scene.add(m);return m};
const CAL=(dow,d,m,w=260)=>{const G=new T.Group();G.add(rotulo(w,w*1.1,(g,W,H)=>{g.fillStyle='#fbf8f1';g.fillRect(0,0,W,H);g.fillStyle='#e3342a';g.fillRect(0,0,W,H*.26);
  txt(g,m,W/2,H*.2,`900 ${Math.round(H*.17)}px Archivo`,'#fff','center');txt(g,d,W/2,H*.76,`900 ${Math.round(H*.5)}px Archivo`,'#171513','center');txt(g,dow,W/2,H*.93,`700 ${Math.round(H*.1)}px "JetBrains Mono"`,'#e3342a','center')}));
 G.add(bx(w*.9,w*.06,24,'#171513',0,w*.56,-8));return P.sombra(G)};
const CARPETA=(s,w=420,c='#e9c46a')=>{const G=new T.Group();G.add(bx(w,w*.72,10,c,0,0,0),bx(w*.4,w*.1,10,c,-w*.3,w*.4,0));const fr=bx(w,w*.66,8,'#f0d48a',0,-w*.03,12);G.add(fr);
 const et=rotulo(w*.8,w*.17,(g,W,H)=>{g.fillStyle='#f0d48a';g.fillRect(0,0,W,H);g.strokeStyle='#e3342a';g.lineWidth=6;g.strokeRect(4,4,W-8,H-8);txt(g,s,W/2,H*.75,`900 ${Math.round(H*.62)}px Archivo`,'#e3342a','center')});
 et.position.z=P.u(18);et.rotation.z=-.08;G.add(et);return P.sombra(G)};
const SOBRE=(w=200)=>{const G=new T.Group();G.add(bx(w,w*.62,6,'#fbf8f1',0,0,0));const f=rotulo(w,w*.62,(g,W,H)=>{g.fillStyle='#fbf8f1';g.fillRect(0,0,W,H);g.strokeStyle='#a89a86';g.lineWidth=4;g.beginPath();g.moveTo(4,4);g.lineTo(W/2,H*.6);g.lineTo(W-4,4);g.stroke()});
 f.position.z=P.u(4);G.add(f);const se=mal(new T.CylinderGeometry(P.u(w*.09),P.u(w*.09),P.u(6),16),'#e3342a',0,-w*.02,8);se.rotation.x=Math.PI/2;G.add(se);return P.sombra(G)};
const NUBE=(w=420,c='#fbf8f1')=>{const G=new T.Group();for(const [x,y,r] of [[-.3,0,.22],[0,.1,.3],[.3,0,.22],[-.12,-.1,.2],[.15,-.1,.2]])G.add(mal(new T.SphereGeometry(P.u(w*r),24,16),c,w*x,w*y,0));return P.sombra(G)};
const ESC='M12 2L20 5v6c0 5.5-3.5 9.5-8 11-4.5-1.5-8-5.5-8-11V5z',FLE='M12 2l9 10h-6v10H9V12H3z',OJO='M12 5C6 5 2 12 2 12s4 7 10 7 10-7 10-7-4-7-10-7zm0 11a4 4 0 1 1 0-8 4 4 0 0 1 0 8z';
const DIANA=(r=220)=>{const G=new T.Group();[1,.78,.56,.34,.14].forEach((k,i)=>{const d=new T.Mesh(new T.CylinderGeometry(P.u(r*k),P.u(r*k),P.u(10),40),pa(i%2?'#fbf8f1':'#e3342a'));d.rotation.x=Math.PI/2;d.position.z=P.u(i*6);G.add(d)});return P.sombra(G)};
const BALANZA=(w=520)=>{const G=new T.Group();const m=new T.MeshStandardMaterial({color:'#e0ab1f',metalness:.7,roughness:.3});const pie=new T.Mesh(new T.CylinderGeometry(P.u(10),P.u(14),P.u(w*.7),12),m);pie.position.y=P.u(w*.35);G.add(pie);
 const ba=new T.Mesh(new T.CylinderGeometry(P.u(w*.18),P.u(w*.22),P.u(24),24),m);G.add(ba);const vi=new T.Group();vi.position.y=P.u(w*.7);G.add(vi);vi.add(new T.Mesh(new T.BoxGeometry(P.u(w),P.u(14),P.u(14)),m));const pl=[];
 for(const s of [-1,1]){const p=new T.Group();p.position.x=P.u(s*w*.48);vi.add(p);const h=new T.Mesh(new T.CylinderGeometry(P.u(3),P.u(3),P.u(w*.3),6),m);h.position.y=-P.u(w*.15);p.add(h);const pt=new T.Mesh(new T.CylinderGeometry(P.u(w*.16),P.u(w*.1),P.u(20),24),m);pt.position.y=-P.u(w*.3);p.add(pt);pl.push(p)}
 G.userData.vi=vi;G.userData.pl=pl;return P.sombra(G)};
const CAJAF=(w=300)=>{const G=new T.Group();G.add(new T.Mesh(new T.BoxGeometry(P.u(w),P.u(w),P.u(w*.8)),new T.MeshStandardMaterial({color:'#5a5f66',metalness:.5,roughness:.4})));G.add(bx(w*.84,w*.84,10,'#6f757d',0,0,w*.41));
 const di=mal(new T.CylinderGeometry(P.u(w*.15),P.u(w*.15),P.u(16),24),'#e0ab1f',0,0,w*.43);di.rotation.x=Math.PI/2;G.add(di);G.add(bx(w*.05,w*.13,8,'#171513',0,w*.1,w*.45));G.userData.dial=di;return P.sombra(G)};
const COL=(w,c)=>{const g=new T.BoxGeometry(P.u(w),P.u(1),P.u(w*.6));g.translate(0,P.u(.5),0);const m=new T.Mesh(g,pa(c));m.castShadow=m.receiveShadow=true;scene.add(m);return m};
const estrella=(g,x,y,r)=>{g.beginPath();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,R=i%2?r*.4:r;g.lineTo(x+Math.cos(a)*R,y+Math.sin(a)*R)}g.closePath();g.fill()};
const BAND=(pais,w=300)=>{const G=new T.Group();const r=rotulo(w,w*.66,(g,W,H)=>{if(pais==='cn'){g.fillStyle='#de2910';g.fillRect(0,0,W,H);g.fillStyle='#ffde00';estrella(g,W*.17,H*.27,H*.17);for(const [x,y] of [[.33,.1],[.4,.2],[.4,.35],[.33,.45]])estrella(g,W*x,H*y,H*.055)}
  else{for(let i=0;i<13;i++){g.fillStyle=i%2?'#fbf8f1':'#b22234';g.fillRect(0,i*H/13,W,H/13+1)}g.fillStyle='#3c3b6e';g.fillRect(0,0,W*.4,H*7/13);g.fillStyle='#fbf8f1';for(let i=0;i<5;i++)for(let j=0;j<4;j++){g.beginPath();g.arc(W*.04+i*W*.08,H*.07+j*H*.12,3,0,7);g.fill()}}});
 r.position.set(P.u(w/2),P.u(w*.33+w*.42),0);G.add(r);G.add(mal(new T.CylinderGeometry(P.u(7),P.u(7),P.u(w*1.1),8),'#171513',0,w*.55,-4));G.userData.tela=r;return P.sombra(G)};
const BURB=(c,w=250)=>rotulo(w,w*.8,(g,W,H)=>{g.fillStyle=c;g.beginPath();g.roundRect(8,8,W-16,H-66,40);g.fill();g.beginPath();g.moveTo(60,H-64);g.lineTo(50,H-8);g.lineTo(120,H-64);g.fill();g.fillStyle='#171513';for(let i=0;i<3;i++){g.beginPath();g.arc(W/2-50+i*50,(H-58)/2+4,15,0,7);g.fill()}},{alphaTest:.5});
const nada=V3(0,-900,0),nada2=V3(0,-901,0);
"""

# ───────── 0:00 · Nvidia cayó más de 4 % en un solo día y su competencia se disparó
S0 = 0.0; A = K.at(S0)
b = (titular(['*Nvidia*', rx('cae', 'cayó', A, .63)], A, .2, top=TOP, size=190, seed=1)
     + mano(600, 420, 'más de', A, 1.52, size=72)
     + numero(560, 480, N([(0, 0), (1.6, 4, .5)], pre='−', suf='%'), A, 1.6, size=230, color='var(--rojo)')
     + recorte(80, 1290, 620, 120, caja('en un solo día', 92, 'text-align:center;white-space:nowrap'), A, 2.41, rot=-2, seed=21, pad='16px 8px', cls='amarillo')
     + recorte(80, 1470, 560, 120, caja('su competencia', 84, 'text-align:center;white-space:nowrap'), A, 3.55, rot=1.5, seed=22, pad='18px 8px')
     + sello(300, 1600, 'Se disparó', A, 4.72, size=84, rot=-6, color='var(--verde)')
     + K.logo('nvidia', 850, 300, 140, A, .28, rot=6)
     + K.logo('amd', 780, 1270, 140, A, 3.7, rot=-5))
S(.2, 'aviso'); S(.63, 'cae'); S(.9, 'golpe'); S(4.72, 'sube', .6)
escena('e00-caida', S0, 5.6, b, entra=False, seed=1,
       cam=[[0, 760, 1180, 27, 600, 1010], [.3, 540, 1000, 40, 540, 940, 1.3], [2.3, 380, 1100, 35, 480, 1000, 1.2], [4.4, 720, 1060, 34, 640, 980, 1.0]], js3d=r"""
const c1=capa(900,520,'#e6dcc6',540,1000,.1,-.03);const so=sol(250,16,'#ffd11a',820,880,.25);
const H=[300,340,320,380,360,420,400,150],cs=H.map((h,i)=>{const o=COL(70,i===7?'#e3342a':'#171513');P.at(o,170+i*80,1180,P.u(60));return o});
const ch=CHIP(230,'NVIDIA');P.at(ch,820,880,P.u(250));scene.add(ch);
const fl=P.recorte(FLE,170,'#e3342a',20);fl.rotation.z=Math.PI;scene.add(fl);
const ar=[0,1,2].map(i=>{const o=P.recorte(FLE,110,'#17a35a',16);scene.add(o);return o});
golpe(.63,.9);
return t=>{so.rotation.z=t*.3;cs.forEach((o,i)=>{const q=P.eb(P.k(t,.2+i*.05,.35));o.visible=t>=.2+i*.05;const h=i===7?H[7]+(420-H[7])*(1-P.eo(P.k(t,.63,.5))):H[i];o.scale.y=Math.max(.001,q*h)});
 entra(ch,t,.3,.45);ch.rotation.set(.35+.1*Math.sin(t*1.4),-.4+.25*Math.sin(t*1.1),.05*Math.sin(t*2));ch.position.y=P.u(960-880)-(t>=.63?1.4*P.eo(P.k(t,.63,.6)):0)+.08*Math.sin(t*2.2);
 fl.visible=t>=.6;if(fl.visible){const q=P.k(t,.6,.35);fl.position.set(P.u(830-540),P.u(960-560)-6*q*q+(q>=1?.12*Math.sin(t*3):0),P.u(380));fl.rotation.y=.4*Math.sin(t*2)}
 ar.forEach((o,i)=>{o.visible=t>=4.72+i*.12;if(o.visible){const q=P.eo(P.k(t,4.72+i*.12,.5));o.position.set(P.u(700+i*120-540),P.u(960-1560)+2.2*q,P.u(300+i*20));o.rotation.y=t*2+i}})}""")

# ───────── 0:06 · Y no fue por un chip, fue por una acusación de espionaje
S0 = 5.6; A = K.at(S0)
f1 = (titular(['No fue', 'por un *chip*'], A, 5.94, x=7.2, top=TOP, size=160, seed=2)
      + sello(140, 1450, 'No fue eso', A, 6.75, size=96, rot=-5))
f2 = (titular(['Fue por', rx('tiembla', '*espionaje*', A, 8.5)], A, 7.27, top=TOP, size=150, seed=3)
      + recorte(110, 1380, 860, 130, caja('Una acusación', 110, 'text-align:center;white-space:nowrap'), A, 7.62, rot=-2, seed=23, pad='14px 8px', cls='amarillo'))
S(6.63, 'golpe'); S(6.8, 'error'); S(8.44, 'golpe'); S(8.6, 'aviso')
escena('e01-espionaje', S0, 9.9, fase(f1, A, sale=7.2) + fase(f2, A, entra=7.25), fondo='negra', seed=2, entra='arriba',
       cam=[[5.6, 540, 960, 40, 540, 940], [5.8, 700, 1050, 33, 560, 960, 1.3], [7.2, 540, 960, 40, 540, 940, .4], [7.5, 380, 1050, 33, 540, 960, 2.2]], js3d=r"""
foco(540,950,6);const d1=disco(340,'#3a3632',540,960,.08);
const ch=CHIP(330,'GPU');P.at(ch,540,960,P.u(160));scene.add(ch);const xx=equis(330);P.at(xx,540,960,P.u(330));scene.add(xx);
const oj=P.recorte(OJO,380,'#fbf8f1',22);P.at(oj,540,930,P.u(200));scene.add(oj);const pu=mal(new T.SphereGeometry(P.u(70),20,16),luz('#e3342a',1.4),0,0,0);scene.add(pu);
const lu=LUPA(130);scene.add(lu);const rl=new T.PointLight('#ff2a1a',0,18,1);P.at(rl,540,900,P.u(420));scene.add(rl);golpe(6.63,.8);golpe(8.44,.9);
return t=>{d1.rotation.z=t*.1;entra(ch,t,5.95,.45);ch.rotation.set(.3,.5*Math.sin(t*1.2),.06*Math.sin(t*2));sal(ch,t,7.2);brota(xx,t,6.63);xx.rotation.z=.78+.1*Math.sin(t*6);sal(xx,t,7.2);
 const on=t>=7.3;entra(oj,t,7.35,.5);oj.visible=oj.visible&&on;oj.rotation.y=.25*Math.sin(t*1.3);pu.visible=t>=7.5;const mx=Math.sin(t*1.7)*.9;pu.position.set(P.u(0)+mx,P.u(960-930),P.u(240));
 lu.visible=t>=8.0;if(lu.visible){lu.scale.setScalar(Math.max(.001,P.eb(P.k(t,8.0,.3))));lu.position.set(P.u(760-540)+.8*Math.sin(t*2.4),P.u(960-1150)+.5*Math.cos(t*2),P.u(450))}
 rl.intensity=t>=8.44?30*(.6+.4*Math.sin(t*10)):0}""")

# ───────── 0:10 · Según inteligencia de EE. UU., le pasaba información a China; se llama Alice Huang, ejecutiva de una empresa de nube que le compraba chips de IA a Nvidia
S0 = 9.9; A = K.at(S0)
f1 = (titular(['Inteligencia', 'de *EE. UU.*'], A, 10.29, x=15.1, top=TOP, size=140, seed=4)
      + mano(110, 680, 'según sus agencias', A, 10.47, size=64)
      + recorte(70, 1300, 940, 120, caja('le pasaba información', 80, 'text-align:center;white-space:nowrap'), A, 13.23, rot=-1.5, seed=24, pad='18px 8px', cls='amarillo')
      + sello(560, 1460, 'a China', A, 14.6, size=104, rot=-5))
f2 = (mano(110, 330, 'se llama…', A, 15.24, size=74)
      + titular(['*Alice Huang*'], A, 15.6, top=TOP + 80, size=150, seed=5)
      + recorte(90, 600, 470, 110, caja('ejecutiva', 90, 'text-align:center'), A, 16.83, rot=-3, seed=25, pad='12px 8px', cls='amarillo')
      + nota(80, 1370, '<b>Megaspeed</b><br>empresa de nube<br>(Singapur)', A, 17.86, rot=-3, w=360, size=46)
      + mano(500, 1420, 'le compraba chips<br>de IA a Nvidia', A, 19.19, size=62))
S(10.6, 'papel'); S(13.4, 'carta'); S(13.8, 'carta'); S(14.2, 'carta')
for i in range(4):
    S(19.2 + i * .25, 'pop')
escena('e02-alice', S0, 21.2, fase(f1, A, sale=15.1) + fase(f2, A, entra=15.15), fondo='cuad', seed=3, entra='voltea',
       cam=[[9.9, 540, 960, 40, 540, 940], [10.2, 380, 1050, 35, 520, 960, 2.4], [13.0, 720, 1030, 35, 600, 960, 1.6], [15.1, 540, 960, 40, 540, 940, .5], [15.5, 760, 1000, 35, 600, 960, 2.0], [18.6, 460, 1150, 34, 520, 1000, 2.0]], js3d=r"""
const c1=capa(860,560,'#e6dcc6',540,960,.1,.03);
const us=BAND('us',300);P.at(us,170,1150,P.u(60));scene.add(us);const cn=BAND('cn',260);P.at(cn,730,1150,P.u(60));scene.add(cn);
const ca=CARPETA('CONFIDENCIAL',420);P.at(ca,480,930,P.u(140));ca.rotation.set(.25,-.15,.05);scene.add(ca);
const so=[0,1,2].map(()=>{const o=SOBRE(150);scene.add(o);return o});
const pe=PEON('#e3342a',380);P.at(pe,300,1170,P.u(120));pe.rotation.set(.12,.3,0);scene.add(pe);
const nu=NUBE(360);P.at(nu,740,880,P.u(110));scene.add(nu);const tn=TAG('NUBE',200,'#2457e6','#fff',70);
const nv=CHIP(170,'NVIDIA');P.at(nv,740,1230,P.u(160));scene.add(nv);const cp=[0,1,2,3].map(()=>{const o=CHIP(80,'IA');scene.add(o);return o});
return t=>{const f1=t<15.6;c1.visible=f1;sal(c1,t,15.1);
 [us,cn].forEach((o,i)=>{entra(o,t,10.4+i*3.9,.45);o.userData.tela.rotation.y=.18*Math.sin(t*3+i);sal(o,t,15.1)});entra(ca,t,10.9,.45);ca.rotation.z=.05+.03*Math.sin(t*1.5);sal(ca,t,15.1);
 so.forEach((o,i)=>{const t0=13.4+i*.4,u=P.eio(P.k(t,t0,1.0));o.visible=t>=t0&&t<15.6;o.position.set(P.u(480+400*u-540),P.u(960-930-120*Math.sin(u*Math.PI)+250*u),P.u(300+i*10));o.rotation.set(.3,u*6,.2*Math.sin(t*3));P.barre(o,t,15.1)});
 const on=t>=15.2;entra(pe,t,15.3,.45);pe.visible=pe.visible&&on;pe.rotation.y=.3+.25*Math.sin(t*1.3);
 entra(nu,t,17.8,.5);nu.visible=nu.visible&&on;nu.position.y=P.u(960-900)+.15*Math.sin(t*1.8);tn.visible=t>=18.3;if(tn.visible){P.at(tn,740,1010,P.u(220));tn.scale.setScalar(Math.max(.001,P.eb(P.k(t,18.3,.3))))}
 entra(nv,t,19.0,.45);nv.visible=nv.visible&&on;nv.rotation.set(.4,.3*Math.sin(t*1.5),0);
 cp.forEach((o,i)=>{const u=(((t-19.3)*.6+i/4)%1+1)%1;o.visible=t>=19.3;if(o.visible){o.position.set(P.u(740-540)+.8*Math.sin(u*Math.PI),P.u(960-1230)+u*P.u(300),P.u(220));o.rotation.set(t*2+i,t,0);o.scale.setScalar(Math.sin(u*Math.PI)*1.1+.001)}})}""")

# ───────── 0:21 · Dicen que buscó acercarse al CEO Jensen Huang como parte de una operación de espionaje
S0 = 21.2; A = K.at(S0)
b = (titular(['Buscó', rx('salta', '*acercarse*', A, 22.7)], A, 21.5, top=TOP, size=160, seed=6)
     + recorte(100, 680, 620, 110, caja('al CEO de Nvidia', 82, 'text-align:center;white-space:nowrap'), A, 23.38, rot=-2, seed=26, pad='14px 8px', cls='amarillo')
     + nota(640, 1250, '<b>Jensen Huang</b><br>CEO', A, 23.81, rot=4, w=330, size=50)
     + K.logo('nvidia', 760, 670, 120, A, 23.5, rot=5)
     + sello(90, 1600, 'Operación de espionaje', A, 25.42, size=72, rot=-4))
S(22.1, 'sube', .6); S(23.8, 'papel'); S(25.42, 'sello'); S(25.6, 'golpe')
escena('e03-acercarse', S0, 27.2, b, seed=4, entra='rasga',
       cam=[[21.2, 540, 960, 40, 540, 940], [21.4, 300, 1120, 34, 480, 1010, 2.4], [24.0, 740, 1080, 34, 600, 1010, 1.4]], js3d=r"""
const c1=capa(940,480,'#e9dfc8',540,1060,.1,-.03);
const je=PEON('#171513',420);P.at(je,700,1220,P.u(100));je.rotation.set(.12,-.3,0);scene.add(je);const tj=TAG('JENSEN',260,'#171513','#fbf8f1',76);
const al=PEON('#e3342a',360);scene.add(al);const ta=TAG('ALICE',200,'#e3342a','#fff',70);
const pa1=[0,1,2,3,4,5].map(i=>{const o=mal(new T.CylinderGeometry(P.u(16),P.u(16),P.u(6),12),'#171513',0,0,0);o.rotation.x=Math.PI/2;scene.add(o);return o});
const oj=P.recorte(OJO,200,'#e3342a',18);P.at(oj,880,900,P.u(380));scene.add(oj);golpe(25.5,.6);
return t=>{c1.rotation.z=-.03+.01*Math.sin(t);entra(je,t,21.4,.45);je.rotation.y=-.3+.15*Math.sin(t*1.2);tj.visible=t>=23.81;if(tj.visible){P.at(tj,700,1100,P.u(400));tj.scale.setScalar(Math.max(.001,P.eb(P.k(t,23.81,.3))))}
 const u=P.eio(P.k(t,22.1,2.0));entra(al,t,21.6,.4);P.at(al,180+330*u,1240,P.u(110));al.position.y+=.25*Math.abs(Math.sin(u*Math.PI*6));al.rotation.set(.12,.4,0);ta.visible=t>=21.9;if(ta.visible)P.at(ta,180+330*u,1160,P.u(330));
 pa1.forEach((o,i)=>{o.visible=t>=22.3+i*.3;P.at(o,200+i*55,1265+(i%2)*14,P.u(30))});
 entra(oj,t,25.42,.45);oj.rotation.y=.3*Math.sin(t*1.5);oj.position.y=P.u(960-900)+.12*Math.sin(t*2)}""")

# ───────── 0:27 · Los dos tuvieron una relación; Jensen ya lo reconoció ante sus empleados. ¿Se filtró algo?
S0 = 27.2; A = K.at(S0)
f1 = (titular(['Tuvieron una', '*relación*'], A, 27.43, x=32.3, top=TOP, size=150, seed=7)
      + ticket(90, 1280, 900, [('De: Jensen Huang', 29.06, .35), ('Para: empleados de Nvidia', 30.4, .45), ('Lo reconoció ✓', 30.95, .35)], A, rot=-1.5, sale=32.3, size=48)
      + palomita(850, 1440, 90, A, 31.1))
f2 = (titular(['¿Se *filtró*', 'algo?'], A, 32.41, top=TOP, size=170, seed=8)
      + mano(110, 1480, 'pero entonces…', A, 32.41, size=72))
S(28.3, 'pop'); S(30.9, 'carta'); S(31.2, 'encima'); S(33.48, 'pop'); S(33.8, 'pop')
escena('e04-relacion', S0, 34.4, fase(f1, A, sale=32.3) + fase(f2, A, entra=32.35), seed=5, entra='cae',
       cam=[[27.2, 540, 960, 40, 540, 940], [27.4, 540, 1100, 34, 540, 960, 1.6], [29.2, 760, 1060, 35, 620, 980, 1.8], [32.3, 540, 960, 40, 540, 940, .4], [32.6, 420, 1060, 34, 540, 980, 1.8]], js3d=r"""
const c1=capa(900,520,'#e6dcc6',540,980,.1,.03);
const je=PEON('#171513',330);P.at(je,420,1080,P.u(100));scene.add(je);const al=PEON('#e3342a',290);P.at(al,640,1080,P.u(100));scene.add(al);const hi=linea('#e3342a');
const so=SOBRE(200);scene.add(so);const em=[0,1,2,3,4].map(i=>{const o=PEON(['#2457e6','#17a35a','#ffd11a','#a8452f','#6a6a70'][i],170);P.at(o,560+i*90,1170+(i%2)*30,P.u(80));o.rotation.x=.12;scene.add(o);return o});
const ca=CARPETA('NVIDIA',440,'#9be15d');P.at(ca,540,960,P.u(150));ca.rotation.set(.3,0,.04);scene.add(ca);
const ho=[0,1,2,3].map(i=>{const h=P.hoja(220,280,'#fbf8f1');scene.add(h);return h});const q=P.recorte(QM,240,'#e3342a',18);scene.add(q);
return t=>{const f1=t<32.8,on=t>=32.35;c1.visible=f1;sal(c1,t,32.3);
 entra(je,t,27.5,.4);entra(al,t,27.7,.4);[je,al].forEach((o,i)=>{o.rotation.set(.12,(i?-.4:.4)+.1*Math.sin(t*1.5+i),0);sal(o,t,32.3)});
 if(t>=28.3&&f1){const k=P.eo(P.k(t,28.3,.4));hi(V3(470,1000,220),V3(470+130*k,1000-10*k,220))}else hi(nada,nada2);
 const u=P.eio(P.k(t,30.4,.8));so.visible=t>=29.8&&f1;so.position.set(P.u(420+330*u-540),P.u(960-(900-200*Math.sin(u*Math.PI)+200*u)),P.u(330));so.rotation.set(.2,u*4,.1);so.scale.setScalar(Math.max(.001,P.eb(P.k(t,29.8,.3))));P.barre(so,t,32.3);
 em.forEach((o,i)=>{brota(o,t,30.5+i*.07);o.visible=o.visible&&f1;o.position.y=P.u(960-1170-(i%2)*30)+(t>=31&&t<31.6?.4*Math.abs(Math.sin((t-31)*12+i)):0);P.barre(o,t,32.3)});
 entra(ca,t,32.4,.45);ca.visible=ca.visible&&on;ca.rotation.z=.04+.03*Math.sin(t*1.6);
 ho.forEach((h,i)=>{const k=P.eo(P.k(t,32.9+i*.25,.6));h.visible=t>=32.9+i*.25;P.at(h,540+(i-1.5)*120*k,960+40-260*k-i*30*k,P.u(170)+i*.05);h.rotation.set(-.2,0,(i-1.5)*.4*k+.04*Math.sin(t*2+i))});
 q.visible=t>=33.48;if(q.visible){q.scale.setScalar(Math.max(.001,P.eb(P.k(t,33.48,.35))));P.at(q,740,1200+20*Math.sin(t*2.5),P.u(420));q.rotation.y=t*1.6}}""")

# ───────── 0:34 · Hasta ahorita son solamente acusaciones; China dice que la historia no tiene sustento
S0 = 34.4; A = K.at(S0)
f1 = (mano(110, 330, 'hasta ahorita…', A, 34.58, size=74)
      + titular(['Solo son', '*acusaciones*'], A, 35.2, x=36.95, top=TOP + 80, size=140, seed=9))
f2 = (titular(['*China*:', '«no tiene', 'sustento»'], A, 37.16, top=TOP, size=130, seed=10)
      + sello(110, 1480, 'Lo niega', A, 38.6, size=120, rot=-5))
S(35.5, 'sube', .5); S(37.2, 'papel'); S(38.6, 'sello'); S(38.7, 'golpe')
escena('e05-acusaciones', S0, 39.9, fase(f1, A, sale=36.95) + fase(f2, A, entra=37.0), fondo='negra', seed=6, entra='rasga',
       cam=[[34.4, 540, 960, 40, 540, 940], [34.6, 540, 1150, 35, 540, 1040, 2.0], [36.95, 540, 960, 40, 540, 940, .4], [37.3, 380, 1100, 34, 520, 1020, 2.4]], js3d=r"""
foco(540,1040,6);const d1=disco(380,'#3a3632',540,1060,.08);
const ba=BALANZA(560);P.at(ba,540,1300,P.u(80));ba.rotation.x=.1;scene.add(ba);
const tA=TAG('ACUSACIÓN',300,'#e3342a','#fff',72),tP=TAG('PRUEBAS ?',300,'#fbf8f1','#171513',72);
const cn=BAND('cn',360);P.at(cn,330,1300,P.u(60));scene.add(cn);const hi=P.hoja(380,480,'#fbf8f1');P.at(hi,690,1080,P.u(120));hi.rotation.z=.08;scene.add(hi);
const xx=equis(300);P.at(xx,690,1100,P.u(260));scene.add(xx);const hr=rotulo(320,90,(g,W,H)=>{g.fillStyle='#fbf8f1';g.fillRect(0,0,W,H);txt(g,'LA HISTORIA',W/2,68,'900 64px Archivo','#171513','center')});P.at(hr,690,920,P.u(140));scene.add(hr);
return t=>{d1.rotation.z=t*.1;const f1=t<37.4;entra(ba,t,34.6,.5);const a=-.32*P.eb(P.k(t,35.6,.6))+.03*Math.sin(t*2);ba.userData.vi.rotation.z=a;ba.userData.pl.forEach(p=>p.rotation.z=-a);sal(ba,t,36.95);
 [tA,tP].forEach((o,i)=>{o.visible=t>=35.0+i*.4&&f1;if(o.visible){o.updateMatrixWorld();ba.updateMatrixWorld(true);const w=new T.Vector3();ba.userData.pl[i].getWorldPosition(w);o.position.set(w.x,w.y-P.u(150)+(i?0:0),w.z+1.2);o.scale.setScalar(Math.max(.001,P.eb(P.k(t,35.0+i*.4,.3))));P.barre(o,t,36.95)}});
 const on=t>=37.0;entra(cn,t,37.1,.45);cn.visible=cn.visible&&on;cn.userData.tela.rotation.y=.2*Math.sin(t*3);entra(hi,t,37.6,.4);hi.visible=hi.visible&&on;hr.visible=hi.visible;
 brota(xx,t,38.9);xx.visible=xx.visible&&on;xx.rotation.z=.78+.08*Math.sin(t*6)}""")

# ───────── 0:40 · El domingo 8 de noviembre la junta de Nvidia abrió una investigación independiente; no cree que se filtraran secretos; Jensen va a cooperar
S0 = 39.9; A = K.at(S0)
f1 = (mano(560, 330, 'domingo 8 nov', A, 40.18, size=70)
      + titular(['La *junta*', 'de Nvidia'], A, 41.48, x=45.5, top=TOP + 80, size=140, seed=11)
      + recorte(80, 1330, 900, 130, caja('Investigación independiente', 68, 'text-align:center;white-space:nowrap'), A, 42.86, rot=-1.5, seed=27, pad='20px 8px', cls='amarillo')
      + sello(170, 1500, 'Abierta', A, 44.0, size=90, rot=-4)
      + palomita(640, 1490, 90, A, 44.3))
f2 = (titular(['¿Secretos', '*filtrados*?'], A, 45.72, top=TOP, size=140, seed=12)
      + recorte(80, 680, 700, 110, caja('la junta cree que no', 80, 'text-align:center;white-space:nowrap'), A, 46.6, rot=-2, seed=28, pad='14px 8px')
      + nota(560, 1330, 'Jensen va<br>a <b>cooperar</b>', A, 48.76, rot=4, w=380, size=56)
      + palomita(860, 640, 110, A, 48.13))
S(40.2, 'cae'); S(40.5, 'golpe'); S(42.9, 'papel'); S(44.0, 'sello'); S(46.8, 'clunk'); S(48.13, 'palomita'); S(49.4, 'pop'); S(50.0, 'pop')
escena('e06-junta', S0, 51.6, fase(f1, A, sale=45.5) + fase(f2, A, entra=45.55), fondo='cuad', seed=7, entra='arriba',
       cam=[[39.9, 540, 960, 40, 540, 940], [40.1, 760, 820, 33, 700, 900, 1.0], [41.2, 480, 1150, 35, 540, 1010, 2.2], [45.5, 540, 960, 40, 540, 940, .4], [45.9, 700, 1080, 34, 580, 1000, 2.2], [48.5, 380, 1150, 34, 500, 1050, 2.0]], js3d=r"""
const c1=capa(940,560,'#e6dcc6',540,1030,.1,-.02);
const ca=CAL('DOMINGO','8','NOV',250);scene.add(ca);
const me=new T.Group();me.add(bx(620,40,320,'#a8452f',0,0,0));for(const x of [-260,260])me.add(bx(30,170,30,'#7a3020',x,-100,0));P.at(me,540,1080,P.u(60));me.rotation.x=.55;scene.add(P.sombra(me));
const PS=[[330,960],[460,945],[620,945],[750,960],[330,1180],[750,1180]],js=PS.map((p,i)=>{const o=PEON(i===1?'#171513':['#2457e6','#6a6a70','#17a35a','#ffd11a','#a8452f','#6a6a70'][i],200);P.at(o,p[0],p[1],P.u(i<4?40:200));o.rotation.x=.15;scene.add(o);return o});
const cp=CARPETA('INVESTIGACIÓN',330,'#e9c46a');scene.add(cp);
const cf=CAJAF(330);P.at(cf,780,960,P.u(120));cf.rotation.set(.2,-.35,0);scene.add(cf);const tc=TAG('SECRETOS',260,'#171513','#ffd11a',70);
const ck=CHECK(70);P.at(ck,920,820,P.u(360));scene.add(ck);const je=PEON('#171513',300);P.at(je,300,1300,P.u(120));je.rotation.set(.12,.35,0);scene.add(je);const tj=TAG('JENSEN',240,'#171513','#fbf8f1',70);
const mn=P.recorte('M7 11V7a5 5 0 0 1 10 0v4h1a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-7a2 2 0 0 1 2-2zm2 0h6V7a3 3 0 0 0-6 0z',140,'#ffd11a',16);scene.add(mn);
golpe(40.45,.6);
return t=>{const f1=t<45.9,on=t>=45.55;c1.visible=f1;sal(c1,t,45.5);
 ca.visible=t>=40.1&&f1;if(ca.visible){const q=P.k(t,40.1,.35);P.at(ca,800,830,P.u(150)+(1-q*q)*14);ca.rotation.set(.15,(1-q)*1.5,-.08+.03*Math.sin(t*1.7));P.barre(ca,t,45.5)}
 entra(me,t,41.3,.45);me.visible=me.visible&&f1;sal(me,t,45.5);js.forEach((o,i)=>{brota(o,t,41.5+i*.08);o.visible=o.visible&&f1;o.rotation.y=.25*Math.sin(t*1.5+i);sal(o,t,45.5)});
 cp.visible=t>=42.6&&f1;if(cp.visible){const q=P.eo(P.k(t,42.6,.45));P.at(cp,540,1060-60*q,P.u(140)+(1-q)*8);cp.rotation.set(.4,0,.06+(1-q)*.8);P.barre(cp,t,45.5)}
 entra(cf,t,45.8,.45);cf.visible=cf.visible&&on;cf.userData.dial.rotation.y=t*1.2;tc.visible=t>=46.2;if(tc.visible){P.at(tc,780,1180,P.u(240));tc.scale.setScalar(Math.max(.001,P.eb(P.k(t,46.2,.3))))}
 brota(mn,t,46.8);mn.visible=mn.visible&&on;if(mn.visible){P.at(mn,780,1300,P.u(380));mn.rotation.y=.4*Math.sin(t*2)}brota(ck,t,48.13);ck.visible=ck.visible&&on;ck.rotation.y=.5*Math.sin(t*2.4);
 entra(je,t,48.76,.45);je.visible=je.visible&&on;je.rotation.x=.12+(t>=49.4&&t<50.4?.25*Math.abs(Math.sin((t-49.4)*6)):0);tj.visible=t>=48.9;if(tj.visible){P.at(tj,300,1180,P.u(330));tj.scale.setScalar(Math.max(.001,P.eb(P.k(t,48.9,.3))))}}""")

# ───────── 0:52 · La bolsa no esperó: el lunes 9 de noviembre Nvidia cayó y AMD subió más de 13 %
S0 = 51.6; A = K.at(S0)
b = (titular(['La bolsa', '*no esperó*'], A, 51.88, top=TOP, size=140, seed=13)
     + ticket(90, 1330, 520, [('NVDA  ▼ cae', 55.46, .35), ('AMD   ▲ sube', 57.41, .35)], A, rot=-1.5, size=50)
     + mano(560, 1290, 'AMD subió más de', A, 57.5, size=56, color='#171513')
     + numero(560, 1370, N([(0, 0), (58.32, 13, .6)], pre='+', suf='%'), A, 58.08, size=200, color='var(--verde)')
     + K.logo('nvidia', 830, 300, 130, A, 55.46, rot=6)
     + K.logo('amd', 830, 470, 130, A, 57.41, rot=-5))
S(52.86, 'golpe'); S(53.7, 'hoja'); S(55.46, 'cae'); S(55.7, 'error'); S(57.41, 'sube', .7); S(58.6, 'moneda')
escena('e07-bolsa', S0, 60.4, b, fondo='cuad', seed=8, entra='voltea',
       cam=[[51.6, 540, 960, 40, 540, 940], [51.8, 540, 1150, 34, 540, 960, 1.6], [55.2, 380, 1080, 33, 420, 980, 1.4], [57.2, 720, 1060, 33, 650, 980, 1.4]], js3d=r"""
const c1=capa(940,600,'#fbf8f1',540,1000,.1,.02);
const ca=CAL('LUNES','9','NOV',220);P.at(ca,200,820,P.u(200));scene.add(ca);
const cN=COL(170,'#171513'),cA=COL(170,'#e3342a');P.at(cN,330,1290,P.u(60));P.at(cA,750,1290,P.u(60));cN.rotation.x=.25;cA.rotation.x=.25;
const lN=CHIP(170,'NVIDIA');scene.add(lN);const lA=CHIP(170,'AMD','#1d1d22','#ff6a5a');scene.add(lA);
const fd=P.recorte(FLE,150,'#e3342a',18);fd.rotation.z=Math.PI;scene.add(fd);const fu=P.recorte(FLE,150,'#17a35a',18);scene.add(fu);
const mo=[0,1,2,3,4,5].map(i=>{const m=mal(new T.CylinderGeometry(P.u(30),P.u(30),P.u(9),20),new T.MeshStandardMaterial({color:'#e0ab1f',metalness:.7,roughness:.3}));m.castShadow=true;scene.add(m);return m});
golpe(52.86,.7);golpe(55.5,.5);
return t=>{entra(ca,t,53.65,.4);ca.rotation.z=-.06+.03*Math.sin(t*1.8);
 const hN=Math.max(.001,P.eb(P.k(t,52.0,.5))*(300-160*P.eo(P.k(t,55.46,.7))));const hA=Math.max(.001,P.eb(P.k(t,52.2,.5))*(200+190*P.eo(P.k(t,57.41,.9))));cN.scale.y=hN;cA.scale.y=hA;
 lN.visible=t>=52.0;lN.position.set(P.u(330-540),P.u(960-1290)+P.u(hN)*Math.cos(.25)+P.u(100),P.u(180));lN.rotation.set(.3,.3*Math.sin(t*1.4),.05*Math.sin(t*2));
 lA.visible=t>=52.2;lA.position.set(P.u(750-540),P.u(960-1290)+P.u(hA)*Math.cos(.25)+P.u(100),P.u(180));lA.rotation.set(.3,-.3*Math.sin(t*1.3),.05*Math.sin(t*2.2));
 fd.visible=t>=55.46;if(fd.visible){const q=P.k(t,55.46,.35);fd.position.set(P.u(140-540),P.u(960-880)-4*q*q,P.u(380));fd.rotation.y=.4*Math.sin(t*2)}
 fu.visible=t>=57.41;if(fu.visible){const q=P.eo(P.k(t,57.41,.5));fu.position.set(P.u(930-540),P.u(960-1250)+5*q,P.u(380));fu.rotation.y=.4*Math.sin(t*2)}
 mo.forEach((m,i)=>{const u=((t-58.3)*.55+i/6)%1;m.visible=t>=58.3;m.position.set(P.u(680+i*40-540),P.u(960-600)-u*4,3+(i%3));m.rotation.set(t*5+i,t*3,0)})}""")

# ───────── 1:00 · Y eso que hasta Trump salió a defender a Jensen, y Elon Musk también
S0 = 60.4; A = K.at(S0)
b = (titular(['Hasta *Trump*', 'lo defendió'], A, 61.03, top=TOP, size=150, seed=14)
     + recorte(80, 1440, 920, 130, caja('y Elon Musk también', 86, 'text-align:center;white-space:nowrap'), A, 63.54, rot=-2, seed=30, pad='16px 8px', cls='amarillo')
     + mano(120, 640, 'a Jensen', A, 62.84, size=74))
S(61.45, 'golpe'); S(62.26, 'clunk'); S(63.87, 'clunk'); S(64.0, 'golpe')
escena('e08-defensa', S0, 65.3, b, fondo='papel', seed=9, entra='cae',
       cam=[[60.4, 540, 960, 40, 540, 940], [60.6, 540, 1150, 33, 540, 1010, 1.4], [62.1, 360, 1060, 34, 480, 1000, 1.3], [63.5, 620, 1060, 35, 560, 1000, 1.3]], js3d=r"""
const so=sol(320,18,'#ffd11a',540,1010,.2);const je=PEON('#171513',380);P.at(je,540,1140,P.u(90));je.rotation.set(.12,0,0);scene.add(je);const tj=TAG('JENSEN',260,'#171513','#fbf8f1',76);
const e1=P.recorte(ESC,260,'#2457e6',24);scene.add(e1);const e2=P.recorte(ESC,260,'#e3342a',24);scene.add(e2);
const t1=TAG('TRUMP',220,'#fbf8f1','#171513',70),t2=TAG('MUSK',220,'#fbf8f1','#171513',70);
const fl=[0,1,2,3,4].map(i=>{const o=P.recorte(FLE,70,'#171513',10);scene.add(o);return o});golpe(62.3,.6);golpe(63.9,.6);
return t=>{so.rotation.z=t*.3;entra(je,t,60.6,.45);je.rotation.y=.3*Math.sin(t*1.2);tj.visible=t>=60.8;if(tj.visible){P.at(tj,540,1300,P.u(260));tj.scale.setScalar(Math.max(.001,P.eb(P.k(t,60.8,.3))))}
 [[e1,t1,62.2,350],[e2,t2,63.8,730]].forEach(([e,g,t0,x])=>{e.visible=t>=t0;if(e.visible){const q=P.k(t,t0,.3);e.position.set(P.u(x-540),P.u(960-1010)+(q>=1?.1*Math.sin(t*2.4+x):0),12-(12-P.u(330))*q*q);e.rotation.set(0,(1-q)*3+.2*Math.sin(t*1.4),0)}
  g.visible=t>=t0+.15;if(g.visible){P.at(g,x,1210,P.u(380));g.scale.setScalar(Math.max(.001,P.eb(P.k(t,t0+.15,.3))))}});
 fl.forEach((o,i)=>{const u=((t-61.5)*.6+i/5)%1;o.visible=t>=61.5;if(o.visible){const a=i/5*6.283+t*.4;o.position.set(Math.cos(a)*(8-4*u),P.u(960-1010)+Math.sin(a)*(8-4*u),2.5);o.rotation.z=a+Math.PI/2;o.scale.setScalar(Math.sin(u*Math.PI)+.001)}})}""")

# ───────── 1:05 · Un analista: Nvidia va 2 o 3 años adelante de China en chips de IA; por eso valen tanto que se vuelven un blanco de espionaje
S0 = 65.3; A = K.at(S0)
f1 = (mano(110, 330, 'según un analista…', A, 65.54, size=70)
      + K.logo('nvidia', 850, 290, 130, A, 66.48, rot=6)
      + titular(['*2 o 3 años*', 'adelante'], A, 67.15, x=71.1, top=TOP + 80, size=150, seed=15)
      + recorte(90, 1400, 560, 110, caja('de China', 90, 'text-align:center;white-space:nowrap'), A, 68.96, rot=-2, seed=31, pad='12px 8px')
      + nota(660, 1380, 'en chips<br>de <b>IA</b>', A, 69.69, rot=4, w=300, size=56))
f2 = (titular(['Valen', '*tanto*…'], A, 71.42, top=TOP, size=160, seed=16)
      + recorte(90, 1380, 900, 130, caja('…que son un blanco', 96, 'text-align:center;white-space:nowrap'), A, 73.18, rot=-1.5, seed=32, pad='16px 8px', cls='amarillo')
      + sello(250, 1540, 'De espionaje', A, 74.49, size=96, rot=-4))
S(66.48, 'sube', .8); S(67.2, 'golpe'); S(69.0, 'papel'); S(72.4, 'moneda'); S(72.6, 'moneda'); S(73.97, 'golpe'); S(74.5, 'sello')
escena('e09-ventaja', S0, 76.0, fase(f1, A, sale=71.1) + fase(f2, A, entra=71.15), fondo='cuad', seed=10, entra='rasga',
       cam=[[65.3, 540, 960, 40, 540, 940], [65.5, 300, 1050, 34, 480, 1000, 1.6], [67.2, 760, 1050, 34, 600, 1000, 2.6], [71.1, 540, 960, 40, 540, 940, .4], [71.5, 540, 1100, 33, 540, 980, 2.6]], js3d=r"""
const pi=new T.Group();for(let i=0;i<2;i++)pi.add(bx(1100,150,20,i?'#3a3632':'#171513',0,-i*170,0));for(let i=0;i<12;i++)pi.add(bx(60,10,24,'#fbf8f1',-500+i*95,-85,4));P.at(pi,540,1000,P.u(30));scene.add(P.sombra(pi));
const ch=CHIP(160,'NVIDIA');scene.add(ch);const cc=CHIP(130,'CHINA','#7a1b14','#ffde00');scene.add(cc);const me=bx(14,330,14,'#e3342a',0,0,0);scene.add(me);
const br=rotulo(330,100,(g,W,H)=>{g.fillStyle='#ffd11a';g.fillRect(0,0,W,H);txt(g,'2–3 AÑOS',W/2,76,'900 74px Archivo','#171513','center')});scene.add(br);
const di=DIANA(260);P.at(di,540,980,P.u(80));scene.add(di);const cg=CHIP(200,'IA');P.at(cg,540,980,P.u(200));scene.add(cg);
const da=[0,1,2].map(()=>{const G=new T.Group();G.add(mal(new T.CylinderGeometry(P.u(8),P.u(8),P.u(170),8),'#171513',0,0,0),mal(new T.ConeGeometry(P.u(20),P.u(50),4),'#e3342a',0,-100,0));G.rotation.x=-Math.PI/2;scene.add(P.sombra(G));return G});
const mo=[0,1,2,3,4,5,6,7].map(i=>{const m=mal(new T.CylinderGeometry(P.u(30),P.u(30),P.u(9),20),new T.MeshStandardMaterial({color:'#e0ab1f',metalness:.7,roughness:.3}));m.castShadow=true;scene.add(m);return m});
const oj=P.recorte(OJO,220,'#171513',18);scene.add(oj);golpe(73.97,.8);
return t=>{const f1=t<71.6,on=t>=71.15;entra(pi,t,65.6,.45);pi.visible=pi.visible&&f1;sal(pi,t,71.1);
 const r=P.eio(P.k(t,66.4,1.6));ch.visible=t>=65.8&&f1;P.at(ch,120+600*r,940,P.u(180)+.15*Math.abs(Math.sin(t*9)));ch.rotation.set(.3,0,.12*Math.sin(t*9));P.barre(ch,t,71.1);
 cc.visible=t>=65.9&&f1;P.at(cc,110+330*r,1110,P.u(170)+.15*Math.abs(Math.sin(t*9+1)));cc.rotation.set(.3,0,.12*Math.sin(t*9+1));P.barre(cc,t,71.1);
 me.visible=t>=67.0&&f1;P.at(me,740,1020,P.u(60));me.scale.y=Math.max(.001,P.eb(P.k(t,67.0,.3)));P.barre(me,t,71.1);
 br.visible=t>=67.3&&f1;if(br.visible){br.scale.setScalar(Math.max(.001,P.eb(P.k(t,67.3,.3))));P.at(br,760,780,P.u(300));br.rotation.z=-.04;P.barre(br,t,71.1)}
 entra(di,t,71.3,.5);di.visible=di.visible&&on;entra(cg,t,71.5,.45);cg.visible=cg.visible&&on;cg.rotation.set(.2,.4*Math.sin(t*1.5),0);
 mo.forEach((m,i)=>{const t0=72.2+i*.1;m.visible=t>=t0&&on;if(m.visible){const q=P.eo(P.k(t,t0,.4)),a=i/8*6.283+t*.5;m.position.set(Math.cos(a)*5.2*q,P.u(960-980)+Math.sin(a)*4.4*q,1.5+(i%3)*.4);m.rotation.set(t*3+i,t*2,0)}});
 da.forEach((d,i)=>{const t0=73.9+i*.25;d.visible=t>=t0;if(d.visible){const q=P.k(t,t0,.22);const a=[[-.9,.6],[.8,.3],[-.2,-.9]][i];d.position.set(a[0]*P.u(110),P.u(960-980)+a[1]*P.u(110),P.u(260)+(1-q)*12)}});
 brota(oj,t,74.5);oj.visible=oj.visible&&on;if(oj.visible){P.at(oj,820,770,P.u(420));oj.rotation.y=.4*Math.sin(t*1.6)}}""")

# ───────── 1:16 · Lo que sigue: el 17 de noviembre Nvidia presenta resultados
S0 = 76.0; A = K.at(S0)
b = (titular(['Lo que', '*sigue*'], A, 76.29, top=TOP, size=160, seed=17)
     + recorte(80, 1460, 920, 130, caja('Nvidia presenta resultados', 72, 'text-align:center;white-space:nowrap'), A, 78.92, rot=-1.5, seed=33, pad='20px 8px', cls='amarillo')
     + numero(80, 650, '17', A, 77.29, size=230, color='var(--rojo)')
     + mano(340, 770, 'de noviembre', A, 77.72, size=62))
S(77.29, 'golpe'); S(77.6, 'lapiz', .4); S(79.0, 'papel'); S(79.6, 'sube', .6)
escena('e10-resultados', S0, 81.3, b, fondo='papel', seed=11, entra='arriba',
       cam=[[76.0, 540, 960, 40, 540, 940], [76.2, 700, 1000, 33, 640, 960, 1.4], [78.6, 380, 1100, 34, 480, 1020, 1.8]], js3d=r"""
const c1=capa(860,560,'#e6dcc6',540,1000,.1,.03);
const ca=CAL('MARTES','17','NOV',300);scene.add(ca);const ar=new T.Mesh(new T.TorusGeometry(P.u(190),P.u(9),8,48),pa('#e3342a'));scene.add(ar);
const re=P.hoja(380,480,'#fbf8f1');P.at(re,330,1180,P.u(80));re.rotation.z=-.06;scene.add(re);const tr=rotulo(300,80,(g,W,H)=>{g.fillStyle='#171513';g.fillRect(0,0,W,H);txt(g,'RESULTADOS',W/2,62,'900 58px Archivo','#ffd11a','center')});P.at(tr,330,1000,P.u(140));scene.add(tr);
const bs=[150,240,200,330].map((h,i)=>{const o=COL(50,i===3?'#17a35a':'#171513');P.at(o,230+i*70,1360,P.u(100));o.userData.h=h;return o});
const q=P.recorte(QM,180,'#e3342a',16);scene.add(q);const lu=LUPA(120);scene.add(lu);golpe(77.3,.6);
return t=>{ca.visible=t>=76.4;if(ca.visible){const k=P.k(t,76.4,.35);P.at(ca,830,960,P.u(170)+(1-k*k)*14);ca.rotation.set(.1,(1-k)*1.6,.06+.03*Math.sin(t*1.5))}
 ar.visible=t>=77.4;if(ar.visible){const k=P.eo(P.k(t,77.4,.5));P.at(ar,830,1010,P.u(330));ar.scale.set(k*.95+.001,k*1.1+.001,1);ar.rotation.z=t*.4}
 entra(re,t,78.7,.45);tr.visible=t>=78.92;if(tr.visible)tr.scale.setScalar(Math.max(.001,P.eb(P.k(t,78.92,.3))));
 bs.forEach((o,i)=>{const k=P.eb(P.k(t,79.2+i*.15,.4));o.visible=t>=79.2+i*.15;o.scale.y=Math.max(.001,k*o.userData.h)});
 brota(q,t,79.9);if(q.visible){P.at(q,700,1330+15*Math.sin(t*2.6),P.u(380));q.rotation.y=t*1.5}
 lu.visible=t>=80.2;if(lu.visible){lu.scale.setScalar(Math.max(.001,P.eb(P.k(t,80.2,.3))));P.at(lu,520+60*Math.sin(t*2),1250+40*Math.cos(t*1.7),P.u(420))}}""")

# ───────── 1:21 · Si programas con IA, esto sí te toca: casi toda la IA corre en chips de Nvidia; de chisme a seguridad nacional
S0 = 81.3; A = K.at(S0)
f1 = (titular(['¿Programas', 'con *IA*?'], A, 81.66, x=87.2, top=TOP, size=150, seed=18)
      + sello(600, 700, 'Te toca', A, 82.91, size=96, rot=-6)
      + recorte(80, 1300, 920, 130, caja('Casi toda la IA que usas', 84, 'text-align:center;white-space:nowrap'), A, 84.1, rot=-1.5, seed=34, pad='20px 8px', cls='amarillo')
      + mano(120, 1470, 'corre con chips de Nvidia', A, 85.6, size=70)
      + K.logo('nvidia', 850, 1140, 130, A, 86.35, rot=6))
f2 = (titular(['De *chisme*…'], A, 87.62, top=TOP, size=160, seed=19)
      + titular(['…a seguridad', rx('tiembla', '*nacional*', A, 90.2)], A, 88.95, top=1300, size=124, seed=20))
S(82.91, 'sello'); S(84.2, 'teclas', .8); S(85.9, 'pop'); S(86.2, 'pop'); S(86.5, 'pop'); S(87.8, 'pop'); S(88.1, 'pop'); S(89.6, 'golpe'); S(89.8, 'aviso')
escena('e11-tetoca', S0, 90.9, fase(f1, A, sale=87.2) + fase(f2, A, entra=87.25), fondo='cuad', seed=12, entra='voltea',
       cam=[[81.3, 540, 960, 40, 540, 940], [81.5, 600, 1040, 35, 560, 980, 1.6], [84.0, 380, 1080, 34, 500, 990, 2.4], [87.2, 540, 960, 40, 540, 940, .4], [87.5, 620, 1080, 34, 560, 1000, 2.6]], js3d=r"""
const c1=capa(900,520,'#e6dcc6',540,1000,.1,-.02);
const lp=P.laptop(420,'#d5d0c6','#171513');P.at(lp,360,1020,P.u(120));lp.rotation.set(.45,.25,0);lp.userData.tapa.rotation.x=-.2;scene.add(lp);
const co=rotulo(330,210,(g,W,H)=>{g.fillStyle='#171513';g.fillRect(0,0,W,H);const L=[['ai.chat(','#9be15d'],['  prompt','#fbf8f1'],[')','#9be15d'],['// GPU ✓','#ffd11a']];L.forEach(([s,c],i)=>txt(g,s,14,40+i*46,'700 34px "JetBrains Mono"',c))});co.position.set(0,P.u(420*.68*.5),P.u(420*.022));lp.userData.tapa.add(co);
const cs=[0,1,2,3,4,5].map(i=>{const o=CHIP(120,'NVIDIA');P.at(o,610+(i%3)*130,930+Math.floor(i/3)*150,P.u(110));o.rotation.set(.35,-.2,0);scene.add(o);return o});
const B=[['#fbf8f1',260,1150],['#ffd11a',800,1000],['#fbf8f1',380,880]].map(([c,x,y])=>{const m=BURB(c);P.at(m,x,y,P.u(180));scene.add(m);return m});
const es=P.recorte(ESC,340,'#2457e6',26);scene.add(es);const ca=P.recorte('M7 11V7a5 5 0 0 1 10 0v4h1a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-7a2 2 0 0 1 2-2zm2 0h6V7a3 3 0 0 0-6 0z',140,'#ffd11a',16);scene.add(ca);
const rl=new T.PointLight('#ff2a1a',0,22,1);P.at(rl,540,980,P.u(520));scene.add(rl);golpe(89.63,.8);
return t=>{const f1=t<87.6,on=t>=87.25;c1.visible=f1;sal(c1,t,87.2);entra(lp,t,81.6,.45);lp.visible=lp.visible&&f1;sal(lp,t,87.2);
 cs.forEach((o,i)=>{brota(o,t,84.2+i*.12);o.visible=o.visible&&f1;o.rotation.y=-.2+.25*Math.sin(t*2+i);o.userData.c=1;sal(o,t,87.2)});
 B.forEach((m,i)=>{const t0=87.7+i*.3;m.visible=t>=t0&&t<89.7;if(m.visible){m.scale.setScalar(Math.max(.001,P.eb(P.k(t,t0,.3))*(t>89.35?1-P.k(t,89.35,.35):1)));m.rotation.z=.08*Math.sin(t*3+i*2)}});
 es.visible=t>=89.5;if(es.visible){const q=P.k(t,89.5,.3);es.position.set(0,P.u(960-1000)+(q>=1?.1*Math.sin(t*2.2):0),14-(14-P.u(250))*q*q);es.rotation.set(0,(1-q)*3+.25*Math.sin(t*1.4),0)}
 brota(ca,t,89.9);if(ca.visible){P.at(ca,540,1000,P.u(420));ca.rotation.y=.3*Math.sin(t*2)}rl.intensity=t>=89.63?18*(.5+.5*Math.sin(t*8)):0}""")

# ───────── 1:31 · Nos vemos en el próximo Log (y «Sígueme» encima)
S0 = 90.9; A = K.at(S0)
b = titular(['Nos vemos', 'en el próximo', '*Log*'], A, 91.24, top=TOP, size=130, seed=21)
escena('e12-cierre', S0, FIN, b, seed=13, sigue=False, entra='cae',
       cam=[[90.9, 540, 960, 40, 540, 940], [91.1, 430, 1230, 34, 470, 1160, 2.4]], js3d=r"""
const so=sol(280,16,'#ffd11a',280,1190,.2);const ch=CHIP(260,'NVIDIA');P.at(ch,280,1190,P.u(170));scene.add(ch);const ca=CAL('MARTES','17','NOV',190);P.at(ca,330,1500,P.u(150));scene.add(ca);
return t=>{so.rotation.z=t*.3;brota(so,t,91.2);entra(ch,t,91.2);ch.rotation.set(.3,t*1.2,0);entra(ca,t,91.5,.4);ca.rotation.z=-.05+.04*Math.sin(t*1.4)}""")
SEG_INI = 91.3
S0 = SEG_INI; A = K.at(S0)
SEG = (K.nota(560, 960, '<div style="font-size:44px">Sígueme</div><div style="font-family:Archivo;font-weight:900;font-stretch:62%;font-size:84px;line-height:.9;text-transform:uppercase">El Log</div>'
              '<div style="font-size:40px;margin-top:6px">cada semana · Armando</div>', A, 91.4, rot=5, w=430, size=60)
       + sello(620, 1310, 'Seguir ✓', A, 92.4, size=60, rot=-4, color='var(--verde)'))
S(91.4, 'papel'); S(92.4, 'sello')
PIEZAS.append(('seguir', SEG_INI, FIN, K.page('', SEG, round(FIN - SEG_INI, 2), S0=SEG_INI, transparente=True)))

# ───────── cabecera de periódico + cintillo rojo (la cinta de El Log), encima de todo
CORRIDO = ['Nvidia cae más de 4 % en un día por una acusación de espionaje', 'Alice Huang, ejecutiva de Megaspeed, señalada por inteligencia de EE. UU.',
           'La junta de Nvidia abrió una investigación independiente', 'AMD sube más de 13 %', 'Nvidia presenta resultados el 17 de noviembre']
CAPS = [(0.0, 'Nvidia cae'), (5.6, 'Espionaje'), (9.9, 'Quién es'), (21.2, 'El acercamiento'), (27.2, 'La relación'), (34.4, 'Acusaciones'), (39.9, 'La junta'),
        (51.6, 'La bolsa'), (60.4, 'Lo defienden'), (65.3, 'La ventaja'), (76.0, 'Lo que sigue'), (81.3, 'Te toca'), (90.9, 'Cierre')]
A = K.at(0)
CAPH = ''.join(f'<span class="cp" style="--d:{A(t)};{f"--x:{A(CAPS[i + 1][0])};" if i + 1 < len(CAPS) else ""}">{n}</span>' for i, (t, n) in enumerate(CAPS))
TICK = '<span>⚠</span>'.join(f'<span>{c}</span>' for c in CORRIDO)
CABE_CSS = CABE_CSS_BASE
CABE = (f'<div class="cab"><div class="mh"><div class="lg">El <i>Log</i></div><div class="ed"><b>Edición del día</b>N.º 18 · Nvidia bajo la lupa</div></div>'
        f'<span class="ul">⚠ Última hora</span>{CAPH}<div class="tick"><div class="mv">{TICK}<span>⚠</span>{TICK}</div></div></div>')
PIEZAS.append(('cabecera', 0.0, FIN, K.page(CABE_CSS, CABE, FIN, S0=0.0, transparente=True)))

EXTRA = 0.1   # cada pieza se captura y se deja 0.1 s más para quedar debajo de la siguiente (el render suelta la capa en su último cuadro)

if __name__ == '__main__':
    lote, ovs, total = [], [], 0
    ultima = [p for p in PIEZAS if p[0].startswith('e')][-1][0]
    for pid, a, b_, html in PIEZAS:
        path = f'{WORK}/{pid}.html'
        open(path, 'w').write(html)
        fin = round(min(b_, FIN), 2)
        if pid.startswith('e') and pid != ultima:
            fin = round(fin + EXTRA, 2)
        lote.append({'html': path, 'dur': round(fin - a, 2), 'out': f'{OUT}/{PRE}{pid}.webm'})
        ovs.append({'file': f'{REL}/{PRE}{pid}.webm', 'html': f'{REL}/_html/{pid}.html', 'start': a, 'end': fin, 'trimIn': 0, 'scale': 1, 'position': 'center'})
        if pid not in ('cabecera', 'alerta'):
            total += len(re.findall(r'--d:', html))
    json.dump(lote, open(f'{OUT}/lote.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(sorted(sfx, key=lambda s: s['t']), open(f'{OUT}/efectos.json', 'w'), indent=0)
    print(f'{len(PIEZAS)} piezas · {total} elementos animados · {len(sfx)} efectos')
