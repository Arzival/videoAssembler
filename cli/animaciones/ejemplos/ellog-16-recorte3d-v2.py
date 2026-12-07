"""El Log #16 · la puerta trasera de fábrica en TV Box con Android certificados · PROPUESTA v2 de «Recorte 3D» (siguiente nivel).
Mismos tiempos, datos y textos que ellog-16-recorte3d.py; cambia cómo se mueve:
  · la mesa de papel vive en 3D y la cámara se mueve en cada sección (dolly, travelling, órbita, sacudida en los golpes);
  · capas de papel a distintas alturas con sombra real y paralaje; el texto flota en un «cristal» que sigue a la cámara;
  · el 3D es el protagonista (objetos grandes, focos y luz roja de alarma en las hojas negras, recortes de prensa en 3D);
  · la hoja nueva ya no entra siempre igual: rasgada, desde arriba, volteada como página o azotada sobre la mesa,
    y el TV Box continúa de una escena a la otra;
  · la tipografía reacciona (la palabra «trasera» se abre como puerta, «seguro» se descuelga) y nada se queda quieto.
Escribe en una carpeta aparte (el log/16/recorte-v2); no toca las piezas aprobadas de recorte/.
Tiempos = el log/16/voz/voz-editada.wav (89.57 s).
Uso: python3 ejemplos/ellog-16-recorte3d-v2.py   (escribe HTML, lista.json, overlays.json y efectos.json; la captura va con granja.py)
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import recorte as K

OUT = os.path.expanduser('~/Documents/Videos/el log/16/recorte-v2')
REL = 'el log/16/recorte-v2'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 90.4
TOP = 330
PRE = 'ellr16v2-'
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

# ───────── 0:00 · Tu TV Box con Android puede traer una puerta trasera aunque esté certificado
S0 = 0.0; A = K.at(S0)
b = (titular(['Tu *TV Box*'], A, .1, top=TOP, size=170, seed=1, extra=f'animation:rxT .5s steps(6) {A(2.88)} both')
     + recorte(560, 560, 460, 120, caja('con Android', 76, 'text-align:center;white-space:nowrap'), A, .94, rot=3, seed=21, pad='22px 8px', cls='amarillo')
     + mano(80, 1290, 'puede traer…', A, 1.78, size=66)
     + sello(80, 1380, 'Puerta trasera', A, 2.41, size=104, rot=-5)
     + recorte(200, 1540, 760, 120, caja('aunque esté certificado', 70, 'text-align:center;white-space:nowrap;color:var(--rojo)'), A, 3.54, rot=-1.5, seed=22, pad='22px 8px'))
S(.2, 'aviso'); S(2.88, 'abre'); S(2.9, 'golpe'); S(4.1, 'sello')
escena('e00-tvbox', S0, 5.3, b, entra=False, seed=1,
       cam=[[0, 800, 1230, 26, 660, 1080], [.25, 540, 1000, 40, 540, 940, 1.3], [2.7, 800, 1100, 35, 620, 1030, .6], [3.7, 560, 980, 38, 540, 940, 1.3]], js3d=r"""
const c1=capa(780,480,'#e6dcc6',430,810,.1,-.05);const so=sol(310,16,'#ffd11a',660,1070,.3);
const tv=TELE(700);P.at(tv,430,800,P.u(70));tv.rotation.set(.04,.3,0);scene.add(tv);
const bo=TVBOX(400);P.at(bo,660,1080,P.u(260));bo.rotation.set(.45,-.55,0);scene.add(bo);
const se=SELLO(95);scene.add(se);const rl=new T.PointLight('#ff2a1a',0,16,1);P.at(rl,840,1060,P.u(320));scene.add(rl);
golpe(2.88,.9);golpe(4.12,.4);
return t=>{so.rotation.z=t*.3;so.scale.setScalar(1+.04*Math.sin(t*3));bo.rotation.y=-.55+.22*Math.sin(t*1.3);bo.position.y=P.u(960-1080)+.08*Math.sin(t*2.1);
 const ab=t>=2.88;bo.userData.pt.rotation.y=Math.PI/2+1.6*P.eb(P.k(t,2.88,.45));ledC(bo,ab?'#e3342a':'#3ce07a');
 tv.userData.pantalla.material.emissive.set(ab&&Math.sin(t*14)>0?'#e3342a':'#6ea8ff');rl.intensity=ab?26*(.6+.4*Math.sin(t*9)):0;
 se.visible=t>=3.75;if(se.visible){const q=P.eo(P.k(t,3.75,.4));se.position.set(P.u(870-540),P.u(960-770),15-11.4*q);se.rotation.set(0,(1-q)*5+.5*Math.sin(t*1.6),-.15)}}""")

# ───────── 0:05 · Así que si tienes uno en casa, ahora toca revisarlo  (el TV Box sigue desde la escena anterior y se mete a la casa)
S0 = 5.3; A = K.at(S0)
b = (titular(['¿Tienes uno', 'en *casa*?'], A, 5.45, top=TOP, size=140, seed=2)
     + mano(110, 1380, 'ahora toca…', A, 7.04, size=78)
     + sello(250, 1480, 'Revisarlo', A, 7.77, size=150, rot=-5))
S(6.3, 'abre'); S(7.1, 'cierra'); S(7.25, 'aviso')
escena('e01-casa', S0, 8.9, b, fondo='cuad', seed=2,
       cam=[[5.3, 560, 980, 38, 540, 940], [5.5, 330, 1100, 35, 500, 960, 1.6], [7.3, 720, 980, 36, 520, 960, 1.4]], js3d=r"""
const c0=capa(920,600,'#cfe0f5',540,990,.1,.03);const n1=disco(74,'#fbf8f1',200,760,1.6),n2=disco(54,'#fbf8f1',280,778,1.6),n3=disco(62,'#fbf8f1',880,820,2.4);
const c=CASA(470);P.at(c,470,1010,P.u(60));c.rotation.set(.1,.38,0);scene.add(P.sombra(c));
const bo=TVBOX(400);scene.add(bo);const lu=LUPA(150);scene.add(lu);
const p0=new T.Vector3(P.u(660-540),P.u(960-1080),P.u(260)),p1=new T.Vector3(P.u(400-540),P.u(960-1110),P.u(300));
return t=>{n1.position.x=P.u(200-540)+.5*Math.sin(t*.5);n2.position.x=P.u(280-540)+.5*Math.sin(t*.5);n3.position.x=P.u(880-540)-.4*Math.sin(t*.4);
 const q=P.eb(P.k(t,5.55,.5));c.visible=t>=5.55;c.scale.set(1,Math.max(.001,q),1);c.userData.puerta.rotation.y=-1.5*P.eo(P.k(t,6.2,.35))*(1-P.eo(P.k(t,7.1,.25)));
 const u=P.eio(P.k(t,6.3,.75));bo.visible=t<7.05;bo.position.lerpVectors(p0,p1,u);bo.position.y+=P.u(190)*Math.sin(u*Math.PI)+(u?0:.08*Math.sin(t*2.1));bo.scale.setScalar(1-.68*u);bo.rotation.set(.45,-.55+.22*Math.sin(t*1.3)+u*3,0);
 const w=c.children[2].material,al=t>=7.2&&Math.sin(t*12)>0;w.color.set(al?'#e3342a':'#ffd65a');w.emissive.set(al?'#e3342a':'#ffd65a');
 lu.visible=t>=7.5;if(lu.visible){const k=P.eo(P.k(t,7.5,.6));lu.position.set(P.u(940-330*k-540)+.25*Math.sin(t*3),P.u(960-(780+190*k))+.2*Math.cos(t*2.4),P.u(440))}}""")

# ───────── 0:09 · Primero ve qué marca y qué modelo tienes; los titulares todavía no dicen qué marcas; cuando las digan sabrás si es la tuya
S0 = 8.9; A = K.at(S0)
f1 = (numero(820, 290, '1', A, 9.14, size=300, color='var(--rojo)')
      + titular(['Ve *marca*', 'y _modelo_'], A, 9.5, x=11.5, top=TOP, size=128, seed=3)
      + ticket(120, 1240, 840, [('Ajustes › Sistema', 10.2, .3), ('Acerca de', 10.6, .25), ('Marca: ______', 10.95, .3), ('Modelo: ______', 11.15, .3)], A, rot=-1.5, sale=11.5, size=50))
f2 = (titular(['¿Qué marcas', 'están *afectadas*?'], A, 11.66, x=14.85, top=TOP, size=108, seed=4)
      + recorte(90, 570, 900, 160, caja('Aún no hay lista', 112, 'text-align:center;white-space:nowrap'), A, 12.71, rot=-2, seed=23, pad='20px 8px', cls='amarillo')
      + mano(150, 1390, 'de modelos oficial', A, 13.42, size=70)
      + sello(250, 1480, 'Marcas: ¿?', A, 14.23, size=110, rot=-4))
f3 = (titular(['Cuando la *digan*…'], A, 14.98, top=TOP, size=118, seed=5)
      + recorte(110, 1220, 860, 170, caja('¿Es la ' + rx('salta', 'tuya', A, 17.3) + '?', 140, 'text-align:center'), A, 16.61, rot=1.5, seed=24, pad='18px 8px', cls='amarillo')
      + palomita(800, 1150, 110, A, 17.43))
S(9.95, 'encima'); S(11.9, 'papel'); S(12.2, 'cae'); S(17.3, 'pop')
escena('e02-modelo', S0, 18.1, fase(f1, A, sale=11.5) + fase(f2, A, entra=11.6, sale=14.85) + fase(f3, A, entra=14.9), seed=3, entra='cae',
       cam=[[8.9, 540, 960, 40, 540, 940], [9.9, 600, 1010, 30, 570, 890, .9], [11.45, 540, 960, 40, 540, 940, .6], [12.0, 400, 1200, 37, 540, 1010, 2.4], [14.85, 300, 960, 37, 330, 930, .5],
            [15.4, 820, 980, 37, 780, 930, 1.7], [17.0, 620, 1000, 35, 640, 930, .9]], js3d=r"""
const c1=capa(840,540,'#e9dfc8',560,900,.1,.04);
const bo=TVBOX(440);P.at(bo,560,890,P.u(240));scene.add(bo);
const et=rotulo(300,190,(g,w,h)=>{g.fillStyle='#fbf8f1';g.fillRect(0,0,w,h);txt(g,'MARCA: ____',20,60,'700 36px "JetBrains Mono"','#171513');txt(g,'MODELO: ____',20,112,'700 36px "JetBrains Mono"','#171513');for(let i=0;i<22;i++){g.fillStyle='#171513';g.fillRect(20+i*12,134,(i*7)%3?4:8,38)}});
et.position.y=-P.u(440*.115);et.rotation.x=Math.PI/2;bo.add(et);const lu=LUPA(120);P.at(lu,640,930,P.u(520));scene.add(lu);
const li=rotulo(520,640,(g,w,h)=>{rasgC(g,w,h,'#fbf8f1');g.fillStyle='#e3342a';g.fillRect(14,14,w-28,84);txt(g,'LISTA OFICIAL',w/2,78,'900 60px Archivo','#fff','center');for(let i=0;i<6;i++){g.fillStyle='#d9d2c2';g.fillRect(44,160+i*76,w-170,26);txt(g,'?',w-76,190+i*76,'900 64px Archivo','#e3342a','center')}},{alphaTest:.5});
scene.add(li);const qs=[0,1,2].map(i=>{const q=P.recorte(QM,120,'#e3342a',14);scene.add(q);return q});
const cs=[0,1,2,3,4].map(i=>{const o=TVBOX(150);P.at(o,130+i*205,930,P.u(140));o.rotation.set(.45,-.5,0);scene.add(o);return o});const l2=LUPA(150);scene.add(l2);const c3=capa(1000,300,'#e6dcc6',540,930,.1,-.02);
return t=>{c1.visible=t<11.5;entra(bo,t,9.25,.45);const fl=P.eio(P.k(t,9.9,.8));bo.rotation.set(.45-1.75*fl,-.5+.5*fl,.12*Math.sin(t*2));bo.position.z=P.u(240)+1.6*Math.sin(fl*Math.PI);sal(bo,t,11.5);
 lu.visible=t>=10.75&&t<12;if(lu.visible){lu.scale.setScalar(Math.max(.001,P.eb(P.k(t,10.75,.3))));lu.position.x=P.u(640-540)+.5*Math.sin(t*3.2);lu.position.y=P.u(960-930)+.3*Math.cos(t*2.6);P.barre(lu,t,11.5)}
 li.visible=t>=11.9&&t<15.35;if(li.visible){const q=P.eo(P.k(t,11.9,.45));li.position.set(0,P.u(960-1090),13-12.3*q+.05*Math.sin(t*2));li.rotation.set(0,(1-q)*.8,.5-.56*q+.02*Math.sin(t*1.7));P.barre(li,t,14.85)}
 qs.forEach((o,i)=>{o.visible=t>=12.9+i*.2&&t<15.35;if(o.visible){const a=t*1.1+i*2.1;o.scale.setScalar(Math.max(.001,P.eb(P.k(t,12.9+i*.2,.3))));o.position.set(4.2*Math.cos(a),P.u(960-1090)+3.4*Math.sin(a),2.2+i*.6);o.rotation.y=t*2+i;P.barre(o,t,14.85)}});
 c3.visible=t>=14.9;cs.forEach((o,i)=>{brota(o,t,14.95+i*.1);o.rotation.y=-.5+.3*Math.sin(t*2+i);o.position.y=P.u(960-930)+(i===3?1.1*Math.abs(Math.sin(P.k(t,17.3,.5)*Math.PI)):0)});
 l2.visible=t>=15.3;if(l2.visible){const u=P.eio(P.k(t,15.4,1.5)),v=P.eio(P.k(t,16.9,.5));l2.position.set(P.u(130+820*u-205*v-540),P.u(960-920)+.2*Math.sin(t*5),P.u(380));l2.scale.setScalar(Math.max(.001,P.eb(P.k(t,15.3,.3))))}}""")

# ───────── 0:18 · Lo que pasó: Google confirmó que un fabricante de estos aparatos metió esa puerta trasera; se habla de millones afectados
S0 = 18.1; A = K.at(S0)
f1 = (titular(['*Google*', 'confirmó'], A, 18.95, x=24.4, top=TOP, size=132, seed=6)
      + recorte(70, 1300, 560, 120, caja('Un fabricante', 92, 'text-align:center'), A, 20.48, rot=-2, seed=25, pad='16px 8px', cls='amarillo')
      + nota(650, 1280, '<b>Videostrong</b><br>Shenzhen, China', A, 21.3, rot=4, w=350, size=46)
      + sello(70, 1500, 'Metió la puerta', A, 22.16, size=96, rot=-4))
f2 = (titular(['TV Box', '*afectados*'], A, 24.59, top=TOP, size=140, seed=7)
      + numero(90, 640, N([(0, 0), (25.23, 1.3, .9)], f='1'), A, 25.23, size=300, color='var(--rojo)')
      + recorte(560, 720, 430, 130, caja('millones', 104, 'text-align:center'), A, 25.6, rot=3, seed=26, pad='14px 8px')
      + mano(140, 1565, 'certificados para Android TV', A, 26.5, size=62))
for i in range(0, 40, 5):
    S(25.3 + i * .035, 'pop')
for i in range(5):
    S(22.2 + i * .5, 'clunk')
escena('e03-fabrica', S0, 27.9, fase(f1, A, sale=24.4) + fase(f2, A, entra=24.5), seed=4, entra='voltea',
       cam=[[18.1, 540, 960, 40, 540, 940], [18.4, 360, 980, 37, 540, 960, 2.0], [21.5, 620, 1200, 33, 540, 1040, .9], [24.4, 540, 960, 40, 540, 940, .5], [25.0, 330, 1500, 33, 540, 1030, 2.6]], js3d=r"""
const c1=capa(880,500,'#e6dcc6',540,990,.1,-.03);
const f=FABRICA(450);P.at(f,540,1000,P.u(40));f.rotation.set(.14,-.3,0);scene.add(f);
const ban=bx(1400,26,170,'#2b2b30',0,0,0);P.at(ban,540,1185,P.u(150));ban.rotation.set(.4,0,0);scene.add(P.sombra(ban));
const cs=[0,1,2,3,4].map(i=>{const o=TVBOX(125);scene.add(o);return o});
const pr=new T.Group();pr.add(bx(140,110,150,'#e3342a',0,0,0),bx(40,130,40,'#6a6a70',0,115,0));scene.add(P.sombra(pr));
const ms=[];for(let i=0;i<40;i++){const o=MINI(74,(i*7)%3>0);P.at(o,150+(i%8)*112,1120+Math.floor(i/8)*84,P.u(50));o.rotation.set(.5,-.5,0);scene.add(o);ms.push(o)}
for(let i=0;i<5;i++)golpe(22.2+i*.5,.5);
return t=>{const on=t<24.9;entra(f,t,18.35,.55);f.visible=f.visible&&on;sal(f,t,24.4);c1.visible=t<24.4;ban.visible=t>=19.0&&on;sal(ban,t,24.4);
 const fr=((t-19.2)*2)%1,act=t>=21.95,d=act?Math.max(0,1-Math.min(fr,1-fr)*6):0;pr.visible=t>=19.3&&on;pr.position.set(0,P.u(960-(985+100*d))+(act?0:.1*Math.sin(t*3)),P.u(215));P.barre(pr,t,24.4);
 cs.forEach((o,i)=>{const u=(((t-19.2)*.4+i/5)%1+1)%1;o.visible=t>=19.3&&on;const inf=u>=.5&&(t-(u-.5)/.4)>=21.9;o.position.set(P.u(60+960*u-540),P.u(960-1137),P.u(215));o.rotation.set(.45,-.5,0);
  ledC(o,inf?'#e3342a':'#3ce07a');o.userData.pt.rotation.y=Math.PI/2+(inf?1.1:0);P.barre(o,t,24.4)});
 ms.forEach((o,i)=>{o.visible=t>=25.3+i*.035;if(o.visible){o.scale.setScalar(Math.max(.001,P.eb(P.k(t,25.3+i*.035,.3))));o.position.z=P.u(50)+.3*Math.max(0,Math.sin(t*3-(i%8)*.6-Math.floor(i/8)*.5))}})}""")

# ───────── 0:28 · Así lo publicaron 9to5Google y The Verge  (los recortes de prensa caen en 3D sobre la mesa)
S0 = 27.9; A = K.at(S0)
b = (titular(['Así lo', '*publicaron*'], A, 28.2, top=TOP, size=140, seed=8)
     + mano(110, 1500, 'y Google', A, 31.1, size=70)
     + K.logo('google', 380, 1470, 130, A, 31.15, rot=-8))
S(29.28, 'papel'); S(29.6, 'encima'); S(30.54, 'papel'); S(30.86, 'encima'); S(31.15, 'pop')
escena('e04-fuentes', S0, 31.9, b, fondo='cuad', seed=5, entra='rasga',
       cam=[[27.9, 540, 960, 40, 540, 940], [28.2, 320, 1140, 34, 540, 1000, 3.4]], js3d=r"""
const hs=[0,1,2].map(i=>{const h=P.hoja(330,430,i%2?'#f3ecdf':'#fbf8f1');P.at(h,830-i*36,1400+i*14,P.u(30+i*16));h.rotation.set(0,0,.3-i*.25);scene.add(h);return h});
const F='italic 400 42px "Instrument Serif"';
const a1=rotulo(660,340,(g,w,h)=>{rasgC(g,w,h,'#fbf8f1');txt(g,'2 nov 2026',40,78,F,'#e3342a');txt(g,'9TO5GOOGLE',36,186,'900 124px Archivo','#171513');txt(g,'Google acusa a un fabricante',40,244,F,'#171513');txt(g,'de TV Box',40,292,F,'#171513')},{alphaTest:.5});
const a2=rotulo(660,310,(g,w,h)=>{rasgC(g,w,h,'#f6efdf');txt(g,'Tecnología',40,76,F,'#e3342a');txt(g,'THE VERGE',36,190,'900 136px Archivo','#171513');txt(g,'backdoor de fábrica',40,252,F,'#171513')},{alphaTest:.5});
scene.add(a1,a2);const ci=[a1,a2].map(a=>{const c=new T.Mesh(new T.PlaneGeometry(P.u(190),P.u(54)),new T.MeshStandardMaterial({color:'#ece2c4',transparent:true,opacity:.85,roughness:.6}));c.position.set(0,P.u(160),.03);c.rotation.z=.06;a.add(c);return c});
const lz=new T.Group();const cu=mal(new T.CylinderGeometry(P.u(15),P.u(15),P.u(430),8),'#ffc21a',0,0,0);const pu=mal(new T.ConeGeometry(P.u(15),P.u(50),8),'#e9dfc8',0,240,0);const go=mal(new T.CylinderGeometry(P.u(16),P.u(16),P.u(36),8),'#e3342a',0,-232,0);lz.add(cu,pu,go);lz.rotation.z=1.25;P.at(lz,300,1390,P.u(20));scene.add(P.sombra(lz));
golpe(29.62,.35);golpe(30.88,.35);
const cae=(o,t,t0,x,y,rz,z1)=>{o.visible=t>=t0;if(!o.visible)return;const q=P.k(t,t0,.34),e=q*q;o.position.set(P.u(x-540),P.u(960-y),15-(15-z1)*e+(q>=1?.04*Math.sin(t*2+x):0));o.rotation.set((1-e)*.9,(1-e)*-.5,rz+(1-e)*.6+(q>=1?.012*Math.sin(t*1.6+y):0))};
return t=>{cae(a1,t,29.28,400,850,-.055,.45);cae(a2,t,30.54,600,1170,.05,.8);hs.forEach((h,i)=>{entra(h,t,28.3+i*.12,.4);h.rotation.z=.3-i*.25+.03*Math.sin(t*1.5+i)});
 entra(lz,t,28.5,.4);lz.position.x=P.u(300-540)+.35*Math.sin(t*.9);lz.rotation.y=t*.8}""")

# ───────── 0:32 · Una puerta trasera o backdoor es una entrada escondida para meter malware  (la cámara rodea el aparato hasta su puerta)
S0 = 31.9; A = K.at(S0)
b = (titular(['Puerta ' + rx('puerta', '*trasera*', A, 34.48)], A, 32.11, top=TOP, size=140, seed=9)
     + recorte(620, 520, 380, 120, caja('backdoor', 90, 'text-align:center'), A, 33.17, rot=3, seed=29, pad='16px 8px', cls='amarillo')
     + mano(80, 1330, 'una entrada escondida', A, 34.04, size=72)
     + sello(80, 1440, 'Para meter malware', A, 35.36, size=74, rot=-4))
S(34.48, 'abre'); S(34.5, 'golpe')
for i in range(4):
    S(35.4 + i * .23, 'blip')
escena('e05-backdoor', S0, 36.5, b, fondo='negra', seed=6, entra='arriba',
       cam=[[31.9, 540, 960, 40, 540, 940], [32.3, 840, 1060, 34, 560, 940, 2.0], [34.35, 930, 990, 32, 600, 940, .6]], js3d=r"""
foco(560,930,6);const d1=disco(360,'#3a3632',540,960,.08);
const bo=TVBOX(480);P.at(bo,540,950,P.u(130));scene.add(bo);const rl=new T.PointLight('#ff2a1a',0,18,1);scene.add(rl);
const B=[0,1,2,3,4,5,6,7].map(()=>bicho(30));const dp=new T.Vector3();golpe(34.48,.8);
return t=>{entra(bo,t,32.15,.5);bo.rotation.set(.38,-.5-.6*P.eio(P.k(t,32.6,1.8))+.06*Math.sin(t*1.7),0);bo.position.y=P.u(960-950)+.07*Math.sin(t*2);
 const ab=t>=34.48;bo.userData.pt.rotation.y=Math.PI/2+1.7*P.eb(P.k(t,34.48,.45));ledC(bo,ab?'#e3342a':'#3ce07a');bo.updateMatrixWorld(true);bo.userData.pt.getWorldPosition(dp);
 rl.position.set(dp.x+.8,dp.y+.3,dp.z+1.2);rl.intensity=ab?34*(.65+.35*Math.sin(t*10)):0;d1.rotation.z=t*.1;
 B.forEach((o,i)=>{const u=((t-35.3)*.55+i/8)%1;o.visible=t>=35.3;if(o.visible){o.position.set(7.2+(dp.x-7.2)*P.eio(u),5.2-(i%3)*1.3+(dp.y-5.2+(i%3)*1.3)*P.eio(u)+Math.sin(u*Math.PI)*1.3,4+(dp.z-4)*u);o.scale.setScalar(1-.6*u);o.rotation.set(t*3+i,t*2,0)}})}""")

# ───────── 0:36 · Es como si el que te vendió tu casa se quedara con una llave  (la cámara sigue la llave)
S0 = 36.5; A = K.at(S0)
b = (titular(['El que te *vendió*', 'tu casa…'], A, 36.66, top=TOP, size=112, seed=10)
     + titular(['…se quedó', 'una ' + rx('salta', '_llave_', A, 39.45)], A, 38.27, top=1380, size=124, seed=11))
S(37.0, 'sello'); S(37.4, 'moneda'); S(38.6, 'sube', .7); S(39.33, 'sello')
escena('e06-llave', S0, 40.4, b, fondo='negra', seed=7, entra='rasga',
       cam=[[36.5, 540, 960, 40, 540, 940], [36.7, 420, 1100, 36, 480, 980, 1.4], [38.6, 760, 1120, 32, 650, 1000, 1.3]], js3d=r"""
foco(430,950,5.5);const fk=foco(800,960,0,'#ffd27a',.3);const d1=capa(760,560,'#3a3632',420,960,.08,.04);
const c=CASA(470);P.at(c,390,960,P.u(50));c.rotation.set(.1,.32,0);scene.add(P.sombra(c));
const le=new T.Group();const cu=mal(new T.CylinderGeometry(P.u(66),P.u(84),P.u(200),20),'#2457e6',0,-44,0);const ca=mal(new T.SphereGeometry(P.u(70),20,16),'#efc6a0',0,112,0);
const so=mal(new T.CylinderGeometry(P.u(100),P.u(100),P.u(11),24),'#171513',0,166,0);const co=mal(new T.CylinderGeometry(P.u(58),P.u(66),P.u(66),20),'#171513',0,200,0);le.add(cu,ca,so,co);scene.add(P.sombra(le));
const k=LLAVE(1.0,'#ffc21a');scene.add(k);
const ve=new T.Group();const vr=rotulo(250,130,(g,w,h)=>{g.fillStyle='#e3342a';g.fillRect(0,0,w,h);txt(g,'VENDIDA',w/2,92,'900 62px Archivo','#fff','center')});vr.position.y=P.u(150);ve.add(vr,bx(18,240,12,'#c9a26b',0,0,-4));scene.add(P.sombra(ve));
return t=>{entra(c,t,36.6,.45);d1.rotation.z=.04+.01*Math.sin(t);ve.visible=t>=37.0;if(ve.visible){const q=P.eb(P.k(t,37.0,.35));ve.position.set(P.u(190-540),P.u(960-1190),P.u(430));ve.scale.set(1,Math.max(.001,q),1);ve.rotation.z=-.1+.05*Math.sin(t*4)}
 le.visible=t>=37.0;const sa=P.eio(P.k(t,37.2,.8));le.position.set(P.u(640+170*sa-540),P.u(960-1080+14*Math.abs(Math.sin(sa*9))),P.u(200));le.rotation.z=.05*Math.sin(t*7);
 k.visible=t>=38.6;const q=P.eio(P.k(t,38.6,.7)),g=P.eb(P.k(t,39.3,.4));k.position.set(P.u(330+470*q-540),P.u(960-(1080-150*Math.sin(q*3.14))+170*g),P.u(280)+g*1.5);k.rotation.z=(1-q)*6+.4;k.rotation.y=t*2;k.scale.setScalar(1+.55*g);
 fk.intensity=7*g;c.userData.puerta.rotation.y=-1.5*P.eo(P.k(t,36.9,.3))*(1-P.eo(P.k(t,37.9,.25)))}""")

# ───────── 0:40 · Google ya cerró esa puerta (en pantalla: tumbó sus servidores) y dice que vienen mejoras para todo el ecosistema
S0 = 40.4; A = K.at(S0)
f1 = (titular(['*Google*', 'reaccionó'], A, 40.6, x=42.55, top=TOP, size=150, seed=12, extra=f'animation:rxT .5s steps(6) {A(41.12)} both')
      + sello(90, 1250, 'Tumbó sus servidores', A, 40.99, size=80, rot=-4)
      + recorte(140, 1420, 800, 120, caja('Vetó a Videostrong', 92, 'text-align:center;white-space:nowrap'), A, 41.6, rot=1.5, seed=30, pad='16px 8px', cls='amarillo'))
f2 = (titular(['Vienen *mejoras*', 'de seguridad'], A, 42.66, top=TOP, size=118, seed=13)
      + recorte(90, 1290, 900, 140, caja('Para todo el ecosistema', 76, 'text-align:center;white-space:nowrap'), A, 43.92, rot=-1.5, seed=31, pad='22px 8px')
      + mano(170, 1470, 'revisión del firmware', A, 44.4, size=66))
for i in range(3):
    S(41.1 + i * .16, 'cae'); S(41.42 + i * .16, 'golpe')
escena('e07-google', S0, 45.8, fase(f1, A, sale=42.55) + fase(f2, A, entra=42.65), seed=8, entra='cae',
       cam=[[40.4, 540, 960, 40, 540, 940], [40.6, 540, 1280, 33, 540, 880, .9], [42.5, 540, 960, 40, 540, 940, .5], [42.9, 370, 1060, 35, 540, 900, 2.6]], js3d=r"""
const c1=capa(940,500,'#e6dcc6',540,880,.1,.03);const d2=disco(370,'#cfe0f5',540,900,.16);
const sv=[0,1,2].map(i=>{const o=P.bisagra(SERVIDOR(210),273);P.at(o,230+i*310,1010,P.u(90));o.rotation.set(.16,-.25,0);scene.add(o);return o});
const xs=sv.map((o,i)=>{const x=equis(150);P.at(x,230+i*310,790,P.u(330));scene.add(x);return x});
const es=SELLO(170,'#2457e6');P.at(es,540,900,P.u(160));scene.add(es);const an=[0,1,2,3,4,5].map(i=>{const o=MINI(96,false);scene.add(o);return o});
for(let i=0;i<3;i++)golpe(41.42+i*.16,.6);
return t=>{c1.visible=t<42.55;d2.visible=t>=42.7;d2.scale.setScalar(Math.max(.001,P.eb(P.k(t,42.7,.4))));
 sv.forEach((o,i)=>{entra(o,t,40.65+i*.1,.35);const c=P.k(t,41.1+i*.16,.34);o.rotation.z=-1.42*c*c+(c>=1?.03*Math.sin((t-41.44-i*.16)*30)*Math.exp(-(t-41.44-i*.16)*6):0);o.userData.o.userData.leds.forEach(l=>l.material.emissiveIntensity=c>=1?.08:1.5+.8*Math.sin(t*12+i));sal(o,t,42.55)});
 xs.forEach((x,i)=>{brota(x,t,41.45+i*.16);x.rotation.z=.78+.1*Math.sin(t*6+i);sal(x,t,42.55)});
 entra(es,t,42.8,.5);es.rotation.y=Math.sin(t*1.6)*.6;es.position.y=P.u(960-900)+.1*Math.sin(t*2.2);
 an.forEach((o,i)=>{o.visible=t>=43.3+i*.1;if(o.visible){const a=t*.9+i*Math.PI/3;o.scale.setScalar(Math.max(.001,P.eb(P.k(t,43.3+i*.1,.3))));o.position.set(4.6*Math.cos(a),P.u(960-900)+3.1*Math.sin(a),P.u(160)+1.4*Math.sin(a));o.rotation.set(.5,a,0)}})}""")

# ───────── 0:46 · Pero aquí viene lo importante: estaban certificados, tenían el sello que te hace confiar  (el sello cae de golpe sobre el aparato)
S0 = 45.8; A = K.at(S0)
b = (titular(['Lo *importante*'], A, 46.05, top=TOP, size=150, seed=14, extra=f'animation:rxT .5s steps(6) {A(49.0)} both')
     + sello(90, 1330, 'Certificados', A, 48.83, size=112, rot=-5, color='var(--verde)')
     + mano(110, 1520, 'el sello que te hace confiar', A, 50.53, size=70))
S(49.0, 'golpe'); S(50.5, 'palomita'); S(51.2, 'palomita')
escena('e08-sello', S0, 52.4, b, fondo='cuad', seed=9, entra='voltea',
       cam=[[45.8, 540, 960, 40, 540, 940], [46.0, 690, 1130, 31, 540, 980, 2.3], [48.5, 540, 980, 38, 540, 920, .5], [50.3, 410, 1030, 34, 540, 920, 2.0]], js3d=r"""
const c1=capa(760,720,'#fbf8f1',540,930,.1,.05);const so=sol(390,18,'#17a35a',540,900,.22);
const bo=TVBOX(440);P.at(bo,540,1020,P.u(120));scene.add(bo);const se=SELLO(190);scene.add(se);const ch=[0,1,2,3,4,5].map(()=>{const o=CHECK(46);scene.add(o);return o});
golpe(49.0,.9);
return t=>{entra(bo,t,45.95,.45);bo.rotation.set(.45,-.5+.3*Math.sin(t*1.2),0);const ap=P.k(t,49.0,.12);bo.scale.y=bo.scale.x*(1-.25*Math.sin(ap*Math.PI));
 so.visible=t>=49.0;so.rotation.z=t*.35;so.scale.setScalar(Math.max(.001,P.eb(P.k(t,49.0,.4))));
 se.visible=t>=48.6;const q=P.k(t,48.6,.4);se.position.set(0,P.u(960-790)+(q>=1?.12*Math.sin(t*2.2):0),18-14.6*q*q);se.rotation.set(0,q>=1?.45*Math.sin(t*1.4):0,(1-q)*-1.2);
 ch.forEach((o,i)=>{const u=((t-50.5)*.32+i/6)%1;o.visible=t>=50.5;if(o.visible){o.position.set(P.u(140+i*160-540)+.3*Math.sin(t*2+i),P.u(960-1300)+u*10,2+(i%3));o.rotation.y=Math.sin(t*2+i)*.6;o.scale.setScalar(Math.sin(u*Math.PI)*1.2+.001)}})}""")

# ───────── 0:52 · Pero ojo: no todos traen esa puerta; y si el tuyo la traía, seguramente sigue en la misma red que tus demás dispositivos
S0 = 52.4; A = K.at(S0)
f1 = (titular(['*Ojo*'], A, 52.57, x=55.5, top=TOP, size=260, seed=15)
      + recorte(80, 1180, 920, 140, caja('No todos la traen', 120, 'text-align:center;white-space:nowrap'), A, 53.1, rot=-2, seed=32, pad='14px 8px', cls='amarillo')
      + mano(150, 1350, 'solo los de ese fabricante', A, 54.4, size=64))
f2 = (titular(['Si el *tuyo*', 'la traía…'], A, 57.42, top=TOP, size=130, seed=16)
      + recorte(90, 1330, 640, 120, ser('el código vive en el firmware', 48, 'text-align:center'), A, 56.12, rot=-1.5, seed=33, pad='26px 14px')
      + sello(140, 1480, 'Sigue en tu red', A, 59.28, size=88, rot=-4))
for i in range(4):
    S(53.15 + i * .12, 'palomita')
S(53.7, 'error'); S(59.3, 'aviso'); S(59.5, 'blip'); S(60.3, 'blip'); S(61.1, 'blip')
escena('e09-red', S0, 62.4, fase(f1, A, sale=55.5) + fase(f2, A, entra=55.6), seed=10, entra='rasga',
       cam=[[52.4, 540, 960, 40, 540, 940], [52.6, 300, 1010, 36, 340, 900, .8], [53.0, 780, 1010, 36, 740, 900, 2.2], [55.5, 540, 960, 40, 540, 940, .5], [55.9, 300, 1200, 34, 540, 930, 3.0], [59.2, 640, 1060, 33, 520, 930, 2.6]], js3d=r"""
const c1=capa(1040,330,'#e6dcc6',540,880,.1,-.02);
const cs=[0,1,2,3,4].map(i=>{const o=TVBOX(145);P.at(o,150+i*195,890,P.u(140));o.rotation.set(.45,-.5,0);scene.add(o);return o});
const ck=[0,1,3,4].map(i=>{const o=CHECK(58);P.at(o,150+i*195,730,P.u(260));scene.add(o);return o});const xm=equis(130);P.at(xm,540,730,P.u(260));scene.add(xm);
const c2=disco(430,'#e9dfc8',540,930,.1);
const ro=ROUTER(320);P.at(ro,540,910,P.u(90));ro.rotation.set(.35,-.3,0);scene.add(ro);
const bo=TVBOX(230);P.at(bo,210,1110,P.u(150));bo.rotation.set(.45,-.5,0);scene.add(bo);const lp=P.laptop(270,'#d5d0c6','#2457e6');P.at(lp,830,1120,P.u(130));lp.rotation.set(.42,-.3,0);lp.userData.tapa.rotation.x=-.25;scene.add(lp);
const te=TEL(220);P.at(te,820,700,P.u(130));te.rotation.set(.1,-.3,0);scene.add(te);const tv=TELE(300);P.at(tv,220,720,P.u(110));tv.rotation.set(.05,.3,0);scene.add(tv);
const L=[linea('#e3342a'),linea(),linea(),linea()];const B=[0,1,2,3,4,5].map(()=>bicho(20));const rl=new T.PointLight('#ff2a1a',0,22,1);P.at(rl,540,900,P.u(520));scene.add(rl);
const r=V3(540,910),pb=V3(210,1110),D=[V3(830,1120),V3(820,700),V3(220,720)];
return t=>{const f1=t<56.1,on=t>=55.6;c1.visible=f1;sal(c1,t,55.5);cs.forEach((o,i)=>{brota(o,t,52.75+i*.08);o.visible=o.visible&&f1;o.rotation.y=-.5+.25*Math.sin(t*2+i);if(i===2){const ab=t>=53.6;ledC(o,ab?'#e3342a':'#3ce07a');o.userData.pt.rotation.y=Math.PI/2+1.6*P.eb(P.k(t,53.6,.4))}sal(o,t,55.5)});
 ck.forEach((o,i)=>{brota(o,t,53.15+i*.12);o.visible=o.visible&&f1;o.rotation.y=.5*Math.sin(t*2.4+i);sal(o,t,55.5)});brota(xm,t,53.7);xm.visible=xm.visible&&f1;xm.rotation.z=.78+.12*Math.sin(t*7);sal(xm,t,55.5);
 c2.visible=on;c2.scale.setScalar(Math.max(.001,P.eb(P.k(t,55.65,.4))));[ro,bo,lp,te,tv].forEach((o,i)=>{entra(o,t,55.8+i*.22,.4);o.visible=on&&o.visible});ro.userData.leds.forEach((l,i)=>l.material.emissiveIntensity=1+1.2*Math.sin(t*9+i*1.7));
 if(t>=56.9){L[0](pb,r);D.forEach((d,i)=>L[i+1](r,d))}else L.forEach(f=>f(V3(0,-900,0),V3(0,-901,0)));ledC(bo,'#e3342a');bo.rotation.y=-.5+.2*Math.sin(t*1.5);
 B.forEach((o,i)=>{const u=((t-59.4)*.5+i/6)%1;o.visible=t>=59.4;if(o.visible){const de=D[i%3];if(u<.5)o.position.lerpVectors(pb,r,u*2);else o.position.lerpVectors(r,de,(u-.5)*2);o.position.z+=.6;o.rotation.y=t*3}});
 const al=t>=60.6&&Math.sin(t*10)>0;lp.userData.pantalla.material.emissive.set(al?'#e3342a':'#2457e6');tv.userData.pantalla.material.emissive.set(al?'#e3342a':'#6ea8ff');te.children[1].material.emissive.set(al?'#e3342a':'#2457e6');
 rl.intensity=t>=59.28?17*(.5+.5*Math.sin(t*8)):0}""")

# ───────── 1:02 · La segunda cosa: pasa tu TV Box a una red de invitados; así queda separada de tu computadora, tu teléfono, etc.  (el muro se levanta ladrillo por ladrillo)
S0 = 62.4; A = K.at(S0)
f1 = (numero(820, 290, '2', A, 63.22, size=300, color='var(--rojo)')
      + titular(['Red de', '*invitados*'], A, 64.5, x=66.85, top=TOP, size=140, seed=17)
      + ticket(110, 1290, 860, [('Wi-Fi › Red de invitados', 65.5, .4), ('Casa-Invitados  ← TV Box', 65.95, .45), ('Casa  ← compu y teléfono', 66.35, .4)], A, rot=-1.5, sale=66.85, size=46))
f2 = (titular(['Queda', rx('tiembla', '*separada*', A, 67.63)], A, 66.97, top=TOP, size=150, seed=18)
      + recorte(60, 1350, 450, 120, caja('tu compu', 80, 'text-align:center;white-space:nowrap'), A, 70.45, rot=-3, seed=34, pad='16px 8px', cls='amarillo')
      + recorte(530, 1350, 490, 120, caja('tu teléfono', 80, 'text-align:center;white-space:nowrap'), A, 71.3, rot=2, seed=35, pad='16px 8px', cls='amarillo')
      + mano(440, 1500, 'etc.', A, 71.93, size=90))
S(66.0, 'sube', .9); S(67.63, 'golpe')
for i in range(6):
    S(67.5 + i * .09, 'clunk')
S(68.6, 'tic'); S(69.5, 'tic'); S(70.6, 'palomita'); S(71.4, 'palomita')
escena('e10-invitados', S0, 72.9, fase(f1, A, sale=66.85) + fase(f2, A, entra=66.95), fondo='cuad', seed=11, entra='arriba',
       cam=[[62.4, 540, 960, 40, 540, 940], [63.4, 540, 1200, 35, 540, 900, 2.0], [65.9, 660, 1060, 35, 580, 950, 1.0], [67.35, 540, 1340, 32, 540, 980, 1.4], [69.8, 350, 1140, 34, 480, 970, 2.4]], js3d=r"""
const ca=capa(450,640,'#fbf8f1',255,960,.1,-.02),cb=capa(450,640,'#ffe98a',790,960,.1,.02);
const r1=ROUTER(250);P.at(r1,255,910,P.u(80));r1.rotation.set(.35,.2,0);scene.add(r1);const r2=ROUTER(250,'#ffd11a');P.at(r2,790,910,P.u(80));r2.rotation.set(.35,-.2,0);scene.add(r2);
const ban=(s,bg,fg)=>rotulo(280,90,(g,w,h)=>{g.fillStyle=bg;g.fillRect(0,0,w,h);txt(g,s,w/2,68,'900 68px Archivo',fg,'center')});
const b1=ban('CASA','#171513','#fbf8f1');P.at(b1,255,775,P.u(200));scene.add(b1);const b2=ban('INVITADOS','#e3342a','#fff');P.at(b2,790,775,P.u(200));scene.add(b2);
const bo=TVBOX(190);scene.add(bo);const mu=MURO(150,480);P.at(mu,525,1270,P.u(30));mu.scale.z=2.6;scene.add(mu);mu.children.forEach((b,i)=>b.userData.y=b.position.y);
const lp=P.laptop(230,'#d5d0c6','#2457e6');P.at(lp,170,1110,P.u(140));lp.rotation.set(.42,.3,0);lp.userData.tapa.rotation.x=-.25;scene.add(lp);const te=TEL(190);P.at(te,385,1080,P.u(150));te.rotation.set(.1,.25,0);scene.add(te);
const k1=CHECK(44);P.at(k1,170,960,P.u(300));scene.add(k1);const k2=CHECK(44);P.at(k2,385,930,P.u(300));scene.add(k2);
const L=[linea('#e3342a'),linea('#17a35a'),linea('#17a35a')];const B=[0,1,2].map(()=>bicho(20));golpe(67.63,.9);
const pa0=V3(255,1090,170),pb0=V3(790,1090,170);
return t=>{brota(ca,t,63.5);brota(cb,t,63.9);entra(r1,t,63.6,.4);entra(r2,t,64.0,.4);brota(b1,t,63.85);brota(b2,t,64.45);b1.rotation.z=.04*Math.sin(t*2);b2.rotation.z=-.04*Math.sin(t*2.2);
 const u=P.eio(P.k(t,66.0,.9));bo.visible=t>=63.8;bo.scale.setScalar(Math.max(.001,P.eb(P.k(t,63.8,.35))));bo.position.lerpVectors(pa0,pb0,u);bo.position.y+=P.u(210)*Math.sin(u*Math.PI);bo.position.z+=1.6*Math.sin(u*Math.PI);bo.rotation.set(.45,-.5+u*6.283+.2*Math.sin(t*1.5),0);
 mu.visible=t>=67.5;mu.children.forEach((b,i)=>{const q=P.k(t,67.5+i*.012,.16);b.visible=q>0;b.position.y=b.userData.y+(1-q*q)*9});
 if(t>=66.95)L[0](pb0,V3(790,910));else L[0](V3(0,-900,0),V3(0,-901,0));brota(lp,t,70.3);brota(te,t,71.1);brota(k1,t,70.6);brota(k2,t,71.4);k1.rotation.y=.5*Math.sin(t*2.4);k2.rotation.y=.5*Math.cos(t*2.4);
 if(t>=70.5)L[1](V3(170,1110),V3(255,910));else L[1](V3(0,-900,0),V3(0,-901,0));if(t>=71.3)L[2](V3(385,1080),V3(255,910));else L[2](V3(0,-900,0),V3(0,-901,0));
 B.forEach((o,i)=>{const w=((t-68.3)*.9+i/3)%1;o.visible=t>=68.3;if(o.visible){const d=Math.abs(Math.sin(w*Math.PI));o.position.set(P.u(790-170*d-540),P.u(960-1090-i*40)+.5*Math.sin(w*6.283),P.u(260));o.rotation.y=t*4}})}""")

# ───────── 1:13 · Y por último: desconfía de los TV Box muy baratos, de una marca que nadie conoce  (caen al montón de ofertas)
S0 = 72.9; A = K.at(S0)
b = (numero(840, 290, '3', A, 73.35, size=300, color='var(--rojo)')
     + titular(['*Desconfía*'], A, 73.99, top=TOP + 50, x=None, size=150, seed=19)
     + recorte(590, 1250, 400, 190, caja('Muy baratos', 92, 'text-align:center;color:var(--rojo)') + '<div style="font-weight:900;font-size:66px;text-align:center">$</div>', A, 75.6, rot=4, seed=36, pad='16px 8px', cls='amarillo')
     + recorte(80, 1450, 640, 130, caja('Marca: ???', 110, 'text-align:center'), A, 76.74, rot=-2.5, seed=37, pad='12px 8px')
     + mano(160, 1590, 'que nadie conoce', A, 77.42, size=70))
for i in range(5):
    S(73.9 + i * .2, 'cae')
for i in range(3):
    S(75.6 + i * .15, 'moneda')
escena('e11-baratos', S0, 78.6, b, seed=12, entra='cae',
       cam=[[72.9, 540, 960, 40, 540, 940], [73.2, 720, 1240, 35, 470, 1010, 2.2], [76.5, 420, 1100, 37, 500, 1010, 1.8]], js3d=r"""
const c1=capa(820,560,'#ffe98a',420,1085,.1,.04);
const ce=P.caja(560,230,330,'#c9a26b',false);P.at(ce,400,1215,P.u(170));ce.rotation.set(.5,-.28,0);scene.add(ce);
const fr=rotulo(420,150,(g,w,h)=>{g.fillStyle='#e3342a';g.fillRect(0,0,w,h);txt(g,'OFERTA',w/2,112,'900 104px Archivo','#fff','center')});fr.position.set(0,-P.u(10),P.u(167));ce.add(fr);
const PO=[[250,1040,.3],[520,1030,-.4],[390,950,.1],[300,900,-.6],[500,880,.5]];const cs=PO.map(()=>{const o=TVBOX(190);scene.add(o);return o});
const et=new T.Group();const er=rotulo(170,110,(g,w,h)=>{g.fillStyle='#ffd11a';g.fillRect(0,0,w,h);txt(g,'$',w/2,88,'900 96px Archivo','#171513','center')});er.position.y=-P.u(120);et.add(er,bx(6,120,6,'#171513',0,-40,0));P.at(et,830,790,P.u(330));scene.add(P.sombra(et));
const q=P.recorte(QM,190,'#e3342a',14);P.at(q,880,1030,P.u(240));scene.add(q);
const mo=[0,1,2,3,4,5].map(i=>{const m=mal(new T.CylinderGeometry(P.u(34),P.u(34),P.u(9),20),new T.MeshStandardMaterial({color:'#e0ab1f',metalness:.7,roughness:.3}));m.castShadow=true;scene.add(m);return m});
for(let i=0;i<5;i++)golpe(74.12+i*.2,.3);
return t=>{entra(ce,t,73.25,.45);c1.rotation.z=.04+.01*Math.sin(t*1.3);
 cs.forEach((o,i)=>{const t0=73.9+i*.2,p=PO[i],k=P.k(t,t0,.24);o.visible=t>=t0;const bo=k>=1?.35*Math.abs(Math.sin((t-t0-.24)*9))*Math.exp(-(t-t0-.24)*5):0;o.position.set(P.u(p[0]-540),P.u(960-p[1])+bo,P.u(300+i*30)+(1-k*k)*14);o.rotation.set(.45+p[2]*.4+(1-k)*2,-.5+p[2]*1.4,p[2]*.5+.03*Math.sin(t*2+i))});
 brota(et,t,75.4);et.rotation.z=.3*Math.sin(t*4.2);brota(q,t,77.0);q.rotation.y=t*1.8;q.position.y=P.u(960-1030)+.25*Math.sin(t*2.5);
 mo.forEach((m,i)=>{const u=((t-75.6)*.5+i/6)%1;m.visible=t>=75.6;m.position.set(P.u(640+i*66-540),P.u(960-700)-u*8,3+(i%3));m.rotation.set(t*5+i,t*3,0)})}""")

# ───────── 1:19 · Aunque yo ya no confiaría solamente en un sello: certificado no siempre significa seguro  (el sello se cuartea y suelta pedazos)
S0 = 78.6; A = K.at(S0)
f1 = titular(['Yo no confiaría', '*solo* en un sello'], A, 79.25, x=81.95, top=TOP, size=110, seed=20)
f2 = (sello(110, 330, 'Certificado', A, 82.1, size=130, rot=-4, color='var(--verde)')
      + titular(['no siempre', 'es ' + rx('cae', '*seguro*', A, 83.62)], A, 83.02, top=1300, size=140, seed=21))
S(83.3, 'chicharra'); S(83.6, 'golpe')
escena('e12-certificado', S0, 85.1, fase(f1, A, sale=81.95) + fase(f2, A, entra=82.0), fondo='negra', seed=13, entra='voltea',
       cam=[[78.6, 540, 960, 40, 540, 940], [78.9, 580, 1040, 31, 540, 900, 3.2], [83.45, 540, 960, 35, 540, 910, .35]], js3d=r"""
foco(540,880,6.5);const d1=disco(380,'#3a3632',540,890,.08);const so=sol(330,20,'#1f5a3a',540,890,.2);
const se=SELLO(230);P.at(se,540,880,P.u(150));scene.add(se);const rl=new T.PointLight('#ff2a1a',0,22,1);P.at(rl,540,880,P.u(520));scene.add(rl);
const tr=[];for(let i=0;i<12;i++){const o=new T.Mesh(new T.TetrahedronGeometry(P.u(26+rnd()*30)),pa(i%4?'#2c9a5a':'#fbf8f1',{flatShading:true}));o.castShadow=true;scene.add(o);tr.push([o,rnd()*6.283,2.5+rnd()*5])}
golpe(83.6,1.2);
return t=>{entra(se,t,79.6,.55);const ro=t>=83.6,d=Math.max(0,t-83.6);so.rotation.z=-t*.25;so.visible=!ro&&t>=79.9;d1.rotation.z=t*.1;
 se.rotation.y=.45*Math.sin(t*1.3)*(ro?.15:1);se.userData.grietas.visible=ro;se.rotation.z=ro?.32*P.eb(P.k(t,83.6,.4))+.05*Math.sin(d*30)*Math.exp(-d*3):0;se.position.y=P.u(960-880)-(ro?.9*P.eo(P.k(t,83.6,.5)):0)+(ro?0:.1*Math.sin(t*2));
 tr.forEach(([o,a,v],i)=>{o.visible=ro;if(ro){const e=1-Math.exp(-d*2.2);o.position.set(Math.cos(a)*v*e,P.u(960-880)+Math.sin(a)*v*e-1.1*d*d,2+2*e+(i%3));o.rotation.set(d*4+i,d*3,i)}});
 rl.intensity=ro?46*Math.exp(-d*1.6)*(.6+.4*Math.sin(t*14)):0}""")

# ───────── 1:25 · Y cuéntame, ¿tienes un TV Box en tu casa?
S0 = 85.1; A = K.at(S0)
b = (mano(110, 330, 'Y cuéntame…', A, 85.28, size=86)
     + titular(['¿Tienes un', '*TV Box*', 'en casa?'], A, 85.87, top=TOP + 140, size=140, seed=22))
S(86.0, 'pop'); S(86.3, 'pop'); S(86.6, 'pop')
escena('e13-cuentame', S0, 87.4, b, fondo='cuad', seed=14, entra='rasga',
       cam=[[85.1, 540, 960, 40, 540, 940], [85.3, 660, 1280, 34, 580, 1120, 2.0]], js3d=r"""
const so=sol(300,14,'#ffd11a',700,1290,.2);const bo=TVBOX(330);P.at(bo,700,1290,P.u(170));bo.rotation.set(.45,-.5,0);scene.add(bo);
const gl=(c,x,y,z)=>{const m=rotulo(250,200,(g,w,h)=>{g.fillStyle=c;g.beginPath();g.roundRect(8,8,w-16,h-66,40);g.fill();g.beginPath();g.moveTo(60,h-64);g.lineTo(50,h-8);g.lineTo(120,h-64);g.fill();g.fillStyle='#171513';for(let i=0;i<3;i++){g.beginPath();g.arc(75+i*50,72,15,0,7);g.fill()}},{alphaTest:.5});P.at(m,x,y,z);scene.add(m);return m};
const G=[gl('#fbf8f1',250,1150,2.6),gl('#ffd11a',330,1470,3.4),gl('#fbf8f1',900,1010,3)];
return t=>{so.rotation.z=t*.3;entra(bo,t,85.25,.4);bo.rotation.y=-.5+t*.9;bo.position.y=P.u(960-1290)+.1*Math.sin(t*2.4);G.forEach((g,i)=>{brota(g,t,86.0+i*.3);g.rotation.z=.08*Math.sin(t*3+i*2);g.position.y+=0})}""")

# ───────── 1:27 · Nos vemos en el próximo Log (y «Sígueme» encima)
S0 = 87.4; A = K.at(S0)
b = titular(['Nos vemos', 'en el próximo', '*Log*'], A, 87.5, top=TOP, size=130, seed=23)
escena('e14-cierre', S0, FIN, b, seed=15, sigue=False, entra='cae',
       cam=[[87.4, 540, 960, 40, 540, 940], [87.6, 430, 1230, 34, 470, 1160, 2.6]], js3d=r"""
const so=sol(280,16,'#ffd11a',280,1190,.2);const k=LLAVE(1.6,'#e0ab1f');P.at(k,280,1190,P.u(170));scene.add(k);const bo=TVBOX(250);P.at(bo,300,1510,P.u(130));bo.rotation.set(.45,-.5,0);scene.add(bo);
return t=>{so.rotation.z=t*.3;brota(so,t,87.75);so.rotation.z=t*.3;entra(k,t,87.7);k.rotation.y=t*1.6;k.rotation.z=.5;entra(bo,t,88.0,.4);bo.rotation.y=-.5+.4*Math.sin(t*1.4)}""")
SEG_INI = 87.8
S0 = SEG_INI; A = K.at(S0)
SEG = (K.nota(560, 960, '<div style="font-size:44px">Sígueme</div><div style="font-family:Archivo;font-weight:900;font-stretch:62%;font-size:84px;line-height:.9;text-transform:uppercase">El Log</div>'
              '<div style="font-size:40px;margin-top:6px">cada semana · Armando</div>', A, 87.9, rot=5, w=430, size=60)
       + sello(620, 1310, 'Seguir ✓', A, 88.9, size=60, rot=-4, color='var(--verde)'))
S(87.9, 'papel')
PIEZAS.append(('seguir', SEG_INI, FIN, K.page('', SEG, round(FIN - SEG_INI, 2), S0=SEG_INI, transparente=True)))

# ───────── alerta (noticia urgente): bordes rojos que laten y cinta amarilla de precaución abajo
AL_CSS = """
.alb{position:absolute;inset:0;z-index:80;box-shadow:inset 0 0 0 22px #e3342a,inset 0 0 90px 36px rgba(227,52,42,.5);animation:latA 1s steps(2) infinite}
@keyframes latA{50%{box-shadow:inset 0 0 0 10px #e3342a,inset 0 0 40px 10px rgba(227,52,42,.2)}}
.cpr{position:absolute;left:-40px;right:-40px;top:1690px;height:84px;z-index:81;transform:rotate(-1.5deg);overflow:hidden;background:repeating-linear-gradient(-45deg,#ffd11a 0 46px,#171513 46px 92px);box-shadow:0 8px 20px rgba(0,0,0,.35)}
.cpr b{position:absolute;left:0;top:10px;height:64px;line-height:64px;padding-left:1080px;background:#ffd11a;white-space:nowrap;font-weight:900;font-stretch:62%;font-size:48px;text-transform:uppercase;animation:cprM 34s linear infinite}
@keyframes cprM{to{transform:translateX(-100%)}}
"""
ALTXT = ' ⚠ '.join(['Alerta de seguridad', 'Revisa marca y modelo', 'Red de invitados', 'Certificado no es seguro'] * 4)
PIEZAS.append(('alerta', 0.0, FIN, K.page(AL_CSS, f'<div class="alb"></div><div class="cpr"><b>{ALTXT}</b></div>', FIN, S0=0.0, transparente=True)))

# ───────── cabecera de periódico + cintillo rojo (la cinta de El Log), encima de todo
CORRIDO = ['Google: Videostrong metió una puerta trasera en TV Box con Android', 'Cerca de 1.3 millones de aparatos certificados', 'Google tumbó sus servidores y vetó al fabricante',
           'Aún no hay lista oficial de modelos', 'Pasa tu TV Box a la red de invitados']
CAPS = [(0.0, 'Tu TV Box'), (5.3, 'En casa'), (8.9, 'Marca y modelo'), (18.1, 'Qué pasó'), (27.9, 'Las fuentes'), (31.9, 'Backdoor'), (36.5, 'La llave'), (40.4, 'Google responde'),
        (45.8, 'El sello'), (52.4, 'Tu red'), (62.4, 'Invitados'), (72.9, 'Desconfía'), (78.6, 'La lección'), (85.1, 'Cuéntame'), (87.4, 'Cierre')]
A = K.at(0)
CAPH = ''.join(f'<span class="cp" style="--d:{A(t)};{f"--x:{A(CAPS[i + 1][0])};" if i + 1 < len(CAPS) else ""}">{n}</span>' for i, (t, n) in enumerate(CAPS))
TICK = '<span>⚠</span>'.join(f'<span>{c}</span>' for c in CORRIDO)
CABE_CSS = """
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
CABE = (f'<div class="cab"><div class="mh"><div class="lg">El <i>Log</i></div><div class="ed"><b>Edición del día</b>N.º 16 · Alerta en tu sala</div></div>'
        f'<span class="ul">⚠ Última hora</span>{CAPH}<div class="tick"><div class="mv">{TICK}<span>⚠</span>{TICK}</div></div></div>')
PIEZAS.append(('cabecera', 0.0, FIN, K.page(CABE_CSS, CABE, FIN, S0=0.0, transparente=True)))

if __name__ == '__main__':
    lista, ovs, total = [], [], 0
    for pid, a, b_, html in PIEZAS:
        path = f'{WORK}/{pid}.html'
        open(path, 'w').write(html)
        d = round(min(b_, FIN) - a, 2)
        lista.append([path, d, f'{OUT}/{PRE}{pid}.webm', 3 if '<div id="p3">' in html else 2 if pid not in ('cabecera', 'seguir', 'alerta') else 1])
        ovs.append({'file': f'{REL}/{PRE}{pid}.webm', 'html': f'{REL}/_html/{pid}.html', 'start': a, 'end': round(min(b_, FIN), 2), 'trimIn': 0, 'scale': 1, 'position': 'center'})
        if pid not in ('cabecera', 'alerta'):
            total += len(re.findall(r'--d:', html))
    json.dump(lista, open(f'{OUT}/lista.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(sorted(sfx, key=lambda s: s['t']), open(f'{OUT}/efectos.json', 'w'), indent=0)
    print(f'{len(PIEZAS)} piezas · {total} elementos animados · {len(sfx)} efectos')
