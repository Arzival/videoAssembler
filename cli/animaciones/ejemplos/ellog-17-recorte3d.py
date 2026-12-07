"""El Log #17 · Claude Fable 5.2: más barato y más rápido (y Mythos 5.2 solo para organizaciones verificadas) · «Recorte 3D» v2.
Estándar v2 (ver ellog-16-recorte3d-v2.py): la mesa vive en 3D y la cámara se mueve en cada sección (dolly, travelling, órbita,
sacudida en los golpes), capas de papel a distintas alturas con sombra real, motas de papel cayendo, hojas negras con foco,
entradas de hoja alternadas y objetos que siguen de una escena a otra (el bloque de Fable sale del cajón y aterriza sobre Opus,
los pedacitos de palabra entran a la escena de la respuesta, las etiquetas y el velocímetro vuelven en el resumen).
Escenas de acción: etiquetas de precio que se cortan con tijeras ($10→$8, $50→$40), la frase que se corta en tokens,
velocímetro del modo rápido y monedas que se duplican, carrera de barras de la prueba, Opus para el día a día y Fable para lo
difícil, Mythos detrás del cordón con candado y dos puertas (vida y ciberseguridad), la bolsa con campana y calendario.
No es noticia urgente: sin capa de alerta.
Tiempos = el log/17/voz/voz-editada.wav (108.12 s).
Uso: python3 ejemplos/ellog-17-recorte3d.py   (escribe HTML, lista.json, overlays.json y efectos.json; la captura va con granja.py)
"""
import json, os, random, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import recorte as K

OUT = os.path.expanduser('~/Documents/Videos/el log/17/recorte')
REL = 'el log/17/recorte'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 108.9
TOP = 330
PRE = 'ellr17-'
PIEZAS, sfx = [], []
N, fase = K.N, K.fase
_PAL = json.load(open(os.path.expanduser('~/Documents/Videos/el log/17/voz/palabras.json')))['words']


def W(palabra, cerca):
    """Inicio (s) de la palabra dicha más cerca de `cerca` (en voz-editada.wav)."""
    n = lambda x: re.sub(r'[^\wáéíóúñ$%.]', '', x.lower()).strip('.')
    c = [w for w in _PAL if n(w['word']) == n(palabra)]
    assert c, palabra
    return min(c, key=lambda w: abs(w['start'] - cerca))['start']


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


def tacha(x, y, w, A, t, **kw):
    S(t, 'lapiz', .25)
    return K.tacha(x, y, w, A, t, **kw)


def flecha(x1, y1, x2, y2, A, t, **kw):
    S(t, 'lapiz', .3)
    return K.flecha(x1, y1, x2, y2, A, t, **kw)


def rx(tipo, txt, A, t):
    """Palabra que reacciona a lo que pasa en el 3D: puerta (se abre con bisagra), cae (se descuelga), salta, tiembla."""
    return f'<span class="rx-{tipo}" style="--g:{A(t)}">{txt}</span>'


def fichas(partes, x, y, size, t, ts, A, seed=1, cols=('#fbf8f1', '#ffe14a', '#cfe0f5', '#ffd0c2')):
    """Una palabra hecha de pedacitos de papel (tokens): llega entera en t y se separa en ts."""
    r = random.Random(seed)
    n, h = len(partes), ''
    for i, p in enumerate(partes):
        h += (f'<span class="tok" style="--d:{A(t + i * .04)};--s:{A(ts + i * .05)};--tx:{(i - (n - 1) / 2) * 38:.0f}px;--ty:{r.uniform(-46, 46):.0f}px;'
              f'--rr:{r.uniform(-10, 10):.1f}deg;--r:{r.uniform(-5, 5):.1f}deg;background:{cols[i % len(cols)]}">{p}</span>')
    S(t, 'papel')
    for i in range(n):
        S(ts + i * .05, 'pop')
    return f'<div class="toks" style="left:{x}px;top:{y}px;font-size:{size}px">{h}</div>'


def escena(pid, start, end, body, fondo='papel', css='', ac='var(--rojo)', ac2=None, sigue=True, seed=1, js3d='return t=>{}', entra='rasga', cam=None, motas=None):
    if entra:
        S(start, 'hoja')
    if sigue:
        end += K.COLA
    cam = cam or [[start, 540, 960, 40, 540, 940]]
    mo = motas or (['#e3342a', '#3a3632', '#ffd11a'] if fondo == 'negra' else ['#fbf8f1', '#e3342a', '#ffd11a', '#171513'])
    js = (f'const FONDO="{fondo}",SEED={seed};' + LIB + f'const _cm=CAM({json.dumps(cam)});const _mo=motas(16,{json.dumps(mo)});'
          f'const _u=await (async()=>{{{js3d}}})();return t=>{{_cm(t);_mo(t);_u(t)}}')
    body = '<div class="vg"></div><div id="dom">' + body + '</div>'
    PIEZAS.append((pid, start, round(end, 2), K.page(CSS + css, body, round(end - start, 2), S0=start, fondo=fondo, seed=seed, ac=ac, ac2=ac2, entra=entra, js3d=js)))


def caja(txt, size=96, extra=''):
    return f'<div style="font-weight:900;font-stretch:62%;font-size:{size}px;line-height:.92;text-transform:uppercase;{extra}">{txt}</div>'


def ser(txt, size=48, extra=''):
    return f'<div class="ser" style="font-size:{size}px;line-height:1.05;{extra}">{txt}</div>'


CEN = 'text-align:center;white-space:nowrap'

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
.rx-cae{transform-origin:0 85%;animation:rxC .8s cubic-bezier(.3,1.7,.5,1) var(--g) both}
@keyframes rxC{from{transform:none}35%{transform:rotate(-5deg)}to{transform:rotate(13deg) translateY(.12em)}}
.rx-salta{animation:rxS .5s cubic-bezier(.3,1.6,.5,1) var(--g) both}
@keyframes rxS{from{transform:none}35%{transform:translateY(-.3em) rotate(-5deg) scale(1.12)}to{transform:none}}
.rx-tiembla{animation:rxT .5s steps(6) var(--g) both}
@keyframes rxT{0%{transform:none}20%{transform:translate(-9px,5px) rotate(-2deg)}40%{transform:translate(8px,-6px) rotate(2deg)}60%{transform:translate(-6px,-3px) rotate(-1deg)}80%{transform:translate(4px,3px)}to{transform:none}}
.rx-sube{animation:rxU .55s cubic-bezier(.3,1.6,.5,1) var(--g) both}
@keyframes rxU{from{transform:none}to{transform:translateY(-.16em) rotate(-3deg) scale(1.08)}}
/* tokens: pedacitos de papel que forman una palabra y luego se separan */
.toks{position:absolute;z-index:20;display:flex;white-space:nowrap}
.tok{display:inline-block;font-weight:900;font-stretch:62%;text-transform:uppercase;line-height:.9;padding:.1em .1em .02em;border-left:4px dashed rgba(23,21,19,.4);
  box-shadow:0 14px 18px -8px rgba(0,0,0,.35);animation:slam .4s cubic-bezier(.2,1.6,.4,1) var(--d) both,tokS .45s cubic-bezier(.3,1.6,.5,1) var(--s) forwards}
.tok:first-child{border-left:0}
@keyframes tokS{to{transform:translate(var(--tx),var(--ty)) rotate(var(--rr))}}
"""

# utilería base (misma que El Log #16 v2): material de papel, cajas, luces, entradas, puerta, líneas
LIB3D = r"""
const T=THREE;const pa=(c,o)=>P.papel(c,o);const mal=(g,c,x=0,y=0,z=0)=>{const m=new T.Mesh(g,typeof c==='string'?pa(c):c);m.position.set(P.u(x),P.u(y),P.u(z));return m};
const bx=(w,h,d,c,x,y,z)=>mal(new T.BoxGeometry(P.u(w),P.u(h),P.u(d)),c,x,y,z);
const luz=(c,i=1.6)=>new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:i});
const entra=(o,t,t0,d=.5)=>{const q=P.eb(P.k(t,t0,d));o.visible=t>=t0;o.scale.setScalar(Math.max(.001,q));return q};
const brota=(o,t,t0,d=.3)=>{o.visible=t>=t0;if(o.visible)o.scale.setScalar(Math.max(.001,P.eb(P.k(t,t0,d))));return o.visible};
const PUERTA=(w,h,c)=>{const G=new T.Group();const b=bx(w,h,14,c,w/2,h/2,0);G.add(b);G.add(bx(w*.68,h*.32,4,'#fbf8f1',w/2,h*.7,9));const m=mal(new T.SphereGeometry(P.u(w*.07),12,10),'#ffc21a',w*.84,h*.45,14);G.add(m);return P.sombra(G)};
const linea=(c='#171513')=>{const m=new T.Mesh(new T.CylinderGeometry(P.u(7),P.u(7),1,8),pa(c));scene.add(m);return (a,b)=>{const d=b.clone().sub(a);m.position.copy(a).add(b).multiplyScalar(.5);m.scale.y=Math.max(.001,d.length());m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.normalize())}};
const V3=(x,y,z=150)=>new T.Vector3(P.u(x-540),P.u(960-y),P.u(z));
"""

# v2: la mesa en 3D, cámara con claves, capas de papel, motas, rótulos y utilería (igual que El Log #16 v2)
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
const _gol=[];const golpe=(t0,a=1)=>_gol.push([t0,a]);
const CAM=K=>t=>{let v=K[0].slice(1,6);for(const k of K.slice(1)){const p=P.eio(P.k(t,k[0],k[6]||1.2));if(p<=0)continue;v=v.map((x,i)=>x+(k[i+1]-x)*p)}
 let sx=.13*Math.sin(t*.9+1)+.06*Math.sin(t*2.3),sy=.11*Math.cos(t*.7)+.05*Math.sin(t*1.9),sh=0;
 for(const [t0,a] of _gol){const d=t-t0;if(d>=0&&d<.5){const e=a*(1-d/.5);sx+=e*.42*Math.sin(d*70);sy+=e*.36*Math.cos(d*55);sh+=e}}
 cam.position.set((v[0]-540)/PX+sx,(960-v[1])/PX+sy,v[2]);cam.lookAt((v[3]-540)/PX,(960-v[4])/PX,0);cam.updateMatrixWorld();
 const o=new T.Vector3(0,0,0).project(cam);const cl=(x,m)=>Math.max(-m,Math.min(m,x));
 const dx=cl(o.x*540*.16,20)+sh*8*Math.sin(t*61),dy=cl(-o.y*960*.16,30)+sh*7*Math.cos(t*47),s=Math.min(1.03,Math.max(.98,1+.12*(40/cam.position.z-1)));
 DOM.style.transform=`translate(${dx.toFixed(1)}px,${dy.toFixed(1)}px) scale(${s.toFixed(4)})`};
const foco=(x,y,i=5,c='#ffe6bd',ang=.42)=>{const s=new T.SpotLight(c,i,0,ang,.8,0);s.position.set(P.u(x-540)-3,P.u(960-y)+7,24);s.target.position.set(P.u(x-540),P.u(960-y),0);scene.add(s,s.target);return s};
const rasg=(w,h,a=10,n=10)=>{const s=new T.Shape(),p=[],W=P.u(w),H=P.u(h),A=P.u(a);
 for(let i=0;i<=n;i++)p.push([-W/2+i/n*W,H/2-rnd()*A]);for(let i=1;i<=n;i++)p.push([W/2-rnd()*A,H/2-i/n*H]);for(let i=n-1;i>=0;i--)p.push([-W/2+i/n*W,-H/2+rnd()*A]);for(let i=n-1;i>0;i--)p.push([-W/2+rnd()*A,H/2-i/n*H]);
 s.moveTo(p[0][0],p[0][1]);p.slice(1).forEach(q=>s.lineTo(q[0],q[1]));return s};
const plano=(geo,c,x,y,z,rot=0)=>{const m=new T.Mesh(geo,pa(c,{side:T.DoubleSide}));P.at(m,x,y,z);m.rotation.z=rot;m.castShadow=m.receiveShadow=true;scene.add(m);return m};
const capa=(w,h,c,x,y,z=.12,rot=0)=>plano(new T.ShapeGeometry(rasg(w,h)),c,x,y,z,rot);
const disco=(r,c,x,y,z=.2)=>plano(new T.CircleGeometry(P.u(r),48),c,x,y,z);
const sol=(r,n,c,x,y,z=.2,k=.74)=>{const s=new T.Shape();for(let i=0;i<n*2;i++){const a=i/(n*2)*Math.PI*2,R=P.u(r)*(i%2?k:1);i?s.lineTo(Math.cos(a)*R,Math.sin(a)*R):s.moveTo(R,0)}return plano(new T.ShapeGeometry(s),c,x,y,z)};
const motas=(n,cols)=>{const M=[];for(let i=0;i<n;i++){const m=new T.Mesh(new T.PlaneGeometry(P.u(12+rnd()*16),P.u(8+rnd()*12)),pa(cols[i%cols.length],{side:T.DoubleSide}));m.castShadow=true;scene.add(m);M.push([m,rnd(),rnd(),rnd()])}
 return t=>M.forEach(([m,a,b,c],i)=>{const u=(t*.03*(1+b)+a)%1;m.position.set((a*2-1)*6.6+Math.sin(t*.6+i)*.5,12.5-25*u,1.6+c*6);m.rotation.set(t*(1+a),t*(.7+b),i)})};
const txt=(g,s,x,y,font,color,al='left')=>{g.font=font;g.fontStretch=/Archivo/.test(font)?'extra-condensed':'normal';g.fillStyle=color;g.textAlign=al;g.fillText(s,x,y)};
const rotulo=(w,h,draw,o={})=>{const tx=lienzo(w*2,h*2,g=>{g.scale(2,2);draw(g,w,h)});const m=new T.Mesh(new T.PlaneGeometry(P.u(w),P.u(h)),new T.MeshStandardMaterial({map:tx,roughness:.95,side:T.DoubleSide,...o}));m.castShadow=m.receiveShadow=true;return m};
const rasgC=(g,w,h,c,a=12,n=14)=>{g.beginPath();for(let i=0;i<=n;i++)g.lineTo(i/n*w,rnd()*a);for(let i=1;i<=n;i++)g.lineTo(w-rnd()*a,i/n*h);for(let i=n-1;i>=0;i--)g.lineTo(i/n*w,h-rnd()*a);for(let i=n-1;i>0;i--)g.lineTo(rnd()*a,i/n*h);g.closePath();g.fillStyle=c;g.fill();
 for(let i=0;i<60;i++){g.strokeStyle=`rgba(120,92,55,${rnd()*.12})`;g.beginPath();const x=rnd()*w,y=rnd()*h;g.moveTo(x,y);g.lineTo(x+rnd()*60-30,y+rnd()*8-4);g.stroke()}};
const QM='M12 2a7 7 0 0 1 7 7c0 3-2 4-4 5.5-1 .8-1.5 1.5-1.5 3h-3c0-2.5 1-3.6 2.6-4.8C15 11.4 16 10.6 16 9a4 4 0 0 0-8 0H5a7 7 0 0 1 7-7zm-1.5 17h3v3h-3z';
const CHECK=(r=60,c='#17a35a')=>{const G=new T.Group();const d=new T.Mesh(new T.CylinderGeometry(P.u(r),P.u(r),P.u(14),28),pa(c));d.rotation.x=Math.PI/2;G.add(d);
 const p1=bx(r*.5,r*.17,10,'#fbf8f1',-r*.22,-r*.14,10);p1.rotation.z=-.8;const p2=bx(r*.95,r*.17,10,'#fbf8f1',r*.14,r*.04,10);p2.rotation.z=.85;G.add(p1,p2);return P.sombra(G)};
const sal=(o,t,tx)=>{const u=o.userData;if(!u.b){u.b=o.position.clone();u.rz=o.rotation.z}if(t<tx)return;const q=Math.pow(P.k(t,tx,.5),2.2);o.position.set(u.b.x-1250/PX*q,u.b.y-260/PX*q,u.b.z);o.rotation.z=u.rz-.25*q;if(q>=1)o.visible=false};
"""

# El Log #17: etiquetas de precio que se cortan, tijeras, velocímetro, bloques de modelo, cajón, calendario, monedas, sobres,
# globo de respuesta, engrane, robot, candado y cordón, ADN, escudo, campana, tablero de bolsa, ojo y corona
LIB17 = r"""
// etiqueta de precio colgada de un hilo (origen = el ojillo); se parte en dos mitades por la línea punteada (userData.a / .b)
const TAG=(w,h,top,big,bg='#ffd11a',fg='#171513',hl=150)=>{const G=new T.Group();
 const c=document.createElement('canvas');c.width=w*2;c.height=h*2;const g=c.getContext('2d');g.scale(2,2);
 g.fillStyle=bg;g.beginPath();g.moveTo(w*.24,0);g.lineTo(w*.76,0);g.lineTo(w,h*.18);g.lineTo(w,h);g.lineTo(0,h);g.lineTo(0,h*.18);g.closePath();g.fill();
 for(let i=0;i<50;i++){g.strokeStyle=`rgba(60,40,20,${rnd()*.16})`;g.lineWidth=1+rnd()*2;g.beginPath();const x=rnd()*w,y=h*.2+rnd()*h*.78;g.moveTo(x,y);g.lineTo(Math.min(w,x+rnd()*40),y+rnd()*6-3);g.stroke()}
 g.globalCompositeOperation='destination-out';g.beginPath();g.arc(w/2,h*.09,w*.055,0,7);g.fill();g.globalCompositeOperation='source-over';
 g.strokeStyle='#171513';g.lineWidth=5;g.beginPath();g.arc(w/2,h*.09,w*.055+3,0,7);g.stroke();
 txt(g,top,w/2,h*.38,`900 ${h*.14}px Archivo`,fg,'center');g.setLineDash([10,8]);g.strokeStyle=fg;g.globalAlpha=.55;g.lineWidth=3;g.beginPath();g.moveTo(6,h*.55);g.lineTo(w-6,h*.55);g.stroke();g.setLineDash([]);g.globalAlpha=1;
 txt(g,big,w/2,h*.9,`900 ${h*.36}px Archivo`,fg,'center');
 const mk=(y0,y1)=>{const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;tx.anisotropy=8;tx.repeat.set(1,y1-y0);tx.offset.set(0,1-y1);
  const m=new T.Mesh(new T.PlaneGeometry(P.u(w),P.u(h*(y1-y0))),new T.MeshStandardMaterial({map:tx,roughness:.9,side:T.DoubleSide,alphaTest:.5}));m.castShadow=m.receiveShadow=true;m.position.y=P.u(h*(.5-(y0+y1)/2)-h*.41);return m};
 const a=mk(0,.55),b=mk(.55,1);G.add(a,b);const hi=mal(new T.CylinderGeometry(P.u(3),P.u(3),P.u(hl),6),'#171513',0,hl/2,0);hi.castShadow=true;G.add(hi);G.userData.a=a;G.userData.b=b;return G};
// la mitad cortada se cae girando
const cae2=(o,t,t0)=>{const u=o.userData;if(u.y0===undefined){u.y0=o.position.y;u.x0=o.position.x}const d=Math.max(0,t-t0);o.position.y=u.y0-(9*d*d+.6*d);o.position.x=u.x0-1.4*d;o.rotation.z=-d*2.4;o.rotation.x=d*1.5;o.visible=d<1.4};
// tijeras de papelería: hojas hacia +x, pivote en el origen; userData.abre(ángulo)
const TIJERA=(s=1)=>{const G=new T.Group();const mt=new T.MeshStandardMaterial({color:'#c9ccd2',metalness:.8,roughness:.25});
 const hoja=sg=>{const H=new T.Group();const b=new T.Mesh(new T.BoxGeometry(P.u(230*s),P.u(24*s),P.u(6*s)),mt);b.position.set(P.u(115*s),sg*P.u(4*s),0);H.add(b);
  const r=new T.Mesh(new T.TorusGeometry(P.u(36*s),P.u(11*s),10,24),pa('#e3342a'));r.position.set(-P.u(66*s),sg*P.u(34*s),0);H.add(r);
  const br=new T.Mesh(new T.BoxGeometry(P.u(56*s),P.u(16*s),P.u(10*s)),pa('#e3342a'));br.position.set(-P.u(22*s),sg*P.u(14*s),0);br.rotation.z=sg*.55;H.add(br);return H};
 const a=hoja(1),b=hoja(-1);b.position.z=P.u(7*s);G.add(a,b,mal(new T.CylinderGeometry(P.u(9*s),P.u(9*s),P.u(22*s),12),'#171513',0,0,4*s).rotateX(Math.PI/2));
 G.userData.abre=v=>{a.rotation.z=v;b.rotation.z=-v};return P.sombra(G)};
// las tijeras cruzan la etiqueta por la línea y (px) entre los pivotes x0→x1, abriendo y cerrando
const corta=(ti,t,t0,t1,x0,x1,y,z=P.u(270))=>{ti.visible=t>=t0-.35&&t<t1+.5;if(!ti.visible)return;const u=P.eio(P.k(t,t0,t1-t0)),en=P.eo(P.k(t,t0-.35,.35)),sa=P.k(t,t1,.5);
 ti.position.set(P.u(x0-540)+P.u(x1-x0)*u+sa*sa*9-(1-en)*6,P.u(960-y)-sa*sa*2,z);ti.rotation.set(.15,-.25,0);ti.userData.abre(t<t1?.06+.34*Math.abs(Math.sin(t*15)):.38)};
// velocímetro de cartón; userData.aguja(v) con v de 0 (izquierda) a 1 (derecha)
const VELOC=(r=240)=>{const G=new T.Group();const W=r*2.3,H=r*1.32;
 const cara=rotulo(W,H,(g,w,h)=>{const cx=w/2,cy=h*.92;g.fillStyle='#171513';g.beginPath();g.arc(cx,cy,r*1.1,Math.PI,0);g.lineTo(cx+r*1.1,h);g.lineTo(cx-r*1.1,h);g.closePath();g.fill();
  g.fillStyle='#fbf8f1';g.beginPath();g.arc(cx,cy,r,Math.PI,0);g.closePath();g.fill();
  g.lineWidth=r*.13;g.strokeStyle='#ffd11a';g.beginPath();g.arc(cx,cy,r*.72,Math.PI,Math.PI*1.62);g.stroke();g.strokeStyle='#e3342a';g.beginPath();g.arc(cx,cy,r*.72,Math.PI*1.62,Math.PI*2);g.stroke();
  for(let i=0;i<=10;i++){const a=Math.PI+i/10*Math.PI;g.strokeStyle='#171513';g.lineWidth=i%5?4:9;g.beginPath();g.moveTo(cx+Math.cos(a)*r*.84,cy+Math.sin(a)*r*.84);g.lineTo(cx+Math.cos(a)*r*.97,cy+Math.sin(a)*r*.97);g.stroke()}
  txt(g,'VELOCIDAD',cx,cy-r*.3,`900 ${r*.17}px Archivo`,'#171513','center')},{alphaTest:.5});
 G.add(cara);const ag=new T.Group();ag.add(bx(r*.86,r*.07,10,'#e3342a',r*.4,0,0));const ej=mal(new T.CylinderGeometry(P.u(r*.09),P.u(r*.09),P.u(24),20),'#171513');ej.rotation.x=Math.PI/2;ag.add(ej);
 ag.position.set(0,P.u(H*(.5-.92)),P.u(10));G.add(ag);G.add(bx(r*2.3,r*.16,r*.6,'#171513',0,-H*.5,-r*.2));G.userData.aguja=v=>{ag.rotation.z=Math.PI*(1-v)};return P.sombra(G)};
// bloque de modelo (cartón grueso con su nombre al frente)
const BLOQUE=(w,h,d,c,lab,fg='#fff',sub='')=>{const G=new T.Group();G.add(bx(w,h,d,c,0,0,0));G.add(bx(w*1.004,h*.08,d*1.004,'#171513',0,-h*.46,0));
 const f=rotulo(w*.92,h*.84,(g,W_,H_)=>{txt(g,lab,W_/2,H_*(sub?.56:.7),`900 ${H_*(sub?.5:.62)}px Archivo`,fg,'center');if(sub)txt(g,sub,W_/2,H_*.92,`italic 400 ${H_*.34}px "Instrument Serif"`,fg,'center')},{transparent:true});
 f.position.z=P.u(d/2+1);G.add(f);P.sombra(G);f.castShadow=false;return G};
// cajón de cartón sin tapa con dos solapas (userData.abre(0..1))
const CAJON=(w,h,d,c='#c9a26b')=>{const G=new T.Group(),k=10;G.add(bx(w,k,d,c,0,-h/2,0),bx(w,h,k,c,0,0,d/2),bx(w,h,k,c,0,0,-d/2),bx(k,h,d,c,-w/2,0,0),bx(k,h,d,c,w/2,0,0));
 G.add(bx(w*1.01,h*.18,k*1.6,'#e9dfc8',0,0,d/2+2));
 const fl=[-1,1].map(s=>{const pv=new T.Group();pv.position.set(P.u(s*w/2),P.u(h/2),0);pv.add(bx(w/2,k,d,c,-s*w/4,0,0));G.add(pv);return pv});
 G.userData.abre=v=>{fl[0].rotation.z=v*2.3;fl[1].rotation.z=-v*2.3};return P.sombra(G)};
// calendario de escritorio: pags = [[mes, día, semana], ...] (la última queda encima); userData.pags = bisagras para voltearlas
const PAGINA=(w,h,mes,dia,sem,c='#e3342a')=>rotulo(w,h,(g,W_,H_)=>{g.fillStyle='#fbf8f1';g.fillRect(0,0,W_,H_);g.fillStyle=c;g.fillRect(0,0,W_,H_*.26);txt(g,mes,W_/2,H_*.2,`900 ${H_*.17}px Archivo`,'#fff','center');
 txt(g,dia,W_/2,H_*.76,`900 ${H_*.5}px Archivo`,'#171513','center');txt(g,sem,W_/2,H_*.93,`italic 400 ${H_*.13}px "Instrument Serif"`,c,'center')});
const CAL=(w,pags)=>{const G=new T.Group();const h=w*1.1;G.add(bx(w*1.06,h*1.04,30,'#171513',0,-4,-20));
 const L=pags.map(([m,d,s],i)=>{const pv=new T.Group();pv.position.set(0,P.u(h/2),P.u(i*1.6));const pg=PAGINA(w,h,m,d,s);pg.position.y=-P.u(h/2);pv.add(pg);G.add(pv);return pv});
 for(const x of [-.3,.3])G.add(mal(new T.TorusGeometry(P.u(18),P.u(5),8,16),'#c9ccd2',w*x,h/2,12));G.userData.pags=L;return P.sombra(G)};
// voltea la página i (bisagra arriba) en t0
const voltea=(pv,t,t0)=>{const q=P.eio(P.k(t,t0,.3));pv.rotation.x=-2.7*q;pv.visible=q<1};
const MON=(r=60)=>{const m=new T.Mesh(new T.CylinderGeometry(P.u(r),P.u(r),P.u(r*.3),28),new T.MeshStandardMaterial({color:'#e0ab1f',metalness:.7,roughness:.3}));m.castShadow=m.receiveShadow=true;scene.add(m);return m};
const SOBRE=(w=150)=>rotulo(w,w*.66,(g,W_,H_)=>{g.fillStyle='#fbf8f1';g.fillRect(0,0,W_,H_);g.strokeStyle='#171513';g.lineWidth=4;g.strokeRect(2,2,W_-4,H_-4);g.beginPath();g.moveTo(2,2);g.lineTo(W_/2,H_*.58);g.lineTo(W_-2,2);g.stroke();g.fillStyle='#e3342a';g.fillRect(W_*.68,H_*.62,W_*.22,H_*.24)});
const GLOBO=(w,h,c='#fbf8f1',lab='')=>rotulo(w,h,(g,W_,H_)=>{g.fillStyle='#171513';g.beginPath();g.roundRect(4,4,W_-8,H_-56,40);g.fill();g.beginPath();g.moveTo(W_*.22,H_-60);g.lineTo(W_*.12,H_-4);g.lineTo(W_*.42,H_-60);g.fill();
 g.fillStyle=c;g.beginPath();g.roundRect(13,13,W_-26,H_-74,32);g.fill();g.beginPath();g.moveTo(W_*.25,H_-66);g.lineTo(W_*.16,H_-18);g.lineTo(W_*.38,H_-66);g.fill();
 if(lab)txt(g,lab,W_/2,(H_-56)/2+H_*.1,`900 ${H_*.3}px Archivo`,'#171513','center')},{alphaTest:.5});
const pieza=(s,c,w=110,h=80)=>{const m=rotulo(w,h,(g,W_,H_)=>{rasgC(g,W_,H_,c,5,5);txt(g,s,W_/2,H_*.76,`900 ${H_*.7}px Archivo`,'#171513','center')},{alphaTest:.5});scene.add(m);return m};
const ENGRANE=(r=100,c='#2457e6')=>{const G=new T.Group();const d=mal(new T.CylinderGeometry(P.u(r),P.u(r),P.u(40),32),c);d.rotation.x=Math.PI/2;G.add(d);
 for(let i=0;i<10;i++){const a=i/10*Math.PI*2;const b=bx(r*.36,r*.34,40,c,Math.cos(a)*r*1.08,Math.sin(a)*r*1.08,0);b.rotation.z=a;G.add(b)}
 const h=mal(new T.CylinderGeometry(P.u(r*.32),P.u(r*.32),P.u(44),20),'#fbf8f1');h.rotation.x=Math.PI/2;G.add(h);return P.sombra(G)};
const ROBOT=(s=1)=>{const G=new T.Group();G.add(bx(170*s,150*s,110*s,'#d8d2c4',0,0,0),bx(130*s,100*s,100*s,'#d8d2c4',0,140*s,0));
 for(const x of [-30,30])G.add(bx(26*s,26*s,8,luz('#3ce07a',1.6),x*s,148*s,52*s));G.add(bx(60*s,10*s,8,'#171513',0,112*s,52*s),bx(90*s,40*s,8,'#e3342a',0,10*s,56*s));
 G.add(mal(new T.CylinderGeometry(P.u(5*s),P.u(5*s),P.u(50*s),8),'#171513',0,215*s,0),mal(new T.SphereGeometry(P.u(16*s),12,10),'#e3342a',0,245*s,0));
 const br=[-1,1].map(k=>{const pv=new T.Group();pv.position.set(P.u(k*100*s),P.u(55*s),0);pv.add(bx(28*s,120*s,28*s,'#e3342a',0,-50*s,0));G.add(pv);return pv});
 G.add(bx(40*s,60*s,40*s,'#171513',-45*s,-100*s,0),bx(40*s,60*s,40*s,'#171513',45*s,-100*s,0));G.userData.brazos=br;return P.sombra(G)};
const MATE=(w=220)=>rotulo(w,w*1.1,(g,W_,H_)=>{rasgC(g,W_,H_,'#ffd11a');txt(g,'π',W_*.3,H_*.5,`400 ${H_*.46}px "Instrument Serif"`,'#171513','center');txt(g,'∑',W_*.72,H_*.5,`900 ${H_*.38}px Archivo`,'#e3342a','center');
 txt(g,'x²+y²=r²',W_/2,H_*.84,`700 ${H_*.13}px "JetBrains Mono"`,'#171513','center')},{alphaTest:.5});
const TAZA=(r=60)=>{const G=new T.Group();G.add(mal(new T.CylinderGeometry(P.u(r),P.u(r*.88),P.u(r*1.6),24),'#fbf8f1'),mal(new T.CylinderGeometry(P.u(r*.9),P.u(r*.9),P.u(4),24),'#5a3a22',0,r*.79,0));
 G.add(mal(new T.TorusGeometry(P.u(r*.42),P.u(r*.12),8,16),'#fbf8f1',r*1.05,0,0),mal(new T.CylinderGeometry(P.u(r*1.01),P.u(r*.95),P.u(r*.36),24),'#2457e6',0,-r*.1,0));return P.sombra(G)};
const CANDADO=(s=1)=>{const G=new T.Group();const m=new T.MeshStandardMaterial({color:'#e0ab1f',metalness:.7,roughness:.3});G.add(new T.Mesh(new T.BoxGeometry(P.u(150*s),P.u(120*s),P.u(50*s)),m));
 const ar=new T.Mesh(new T.TorusGeometry(P.u(48*s),P.u(13*s),10,20,Math.PI),new T.MeshStandardMaterial({color:'#c9ccd2',metalness:.8,roughness:.25}));ar.position.y=P.u(60*s);G.add(ar);
 G.add(bx(22*s,44*s,6,'#171513',0,-6*s,26*s));G.userData.arco=ar;return P.sombra(G)};
const ORO=()=>new T.MeshStandardMaterial({color:'#e0ab1f',metalness:.7,roughness:.3});
const POSTE=(h=300)=>{const G=new T.Group(),m=ORO();const c=new T.Mesh(new T.CylinderGeometry(P.u(12),P.u(12),P.u(h),12),m);G.add(c);const b=new T.Mesh(new T.CylinderGeometry(P.u(50),P.u(60),P.u(20),20),m);b.position.y=-P.u(h/2);G.add(b);
 const s=new T.Mesh(new T.SphereGeometry(P.u(24),14,12),m);s.position.y=P.u(h/2+14);G.add(s);return P.sombra(G)};
const CUERDA=(a,b,caida,c='#b5121b')=>{const mid=a.clone().add(b).multiplyScalar(.5);mid.y-=P.u(caida);const m=new T.Mesh(new T.TubeGeometry(new T.QuadraticBezierCurve3(a,mid,b),30,P.u(14),8,false),pa(c));m.castShadow=true;scene.add(m);return m};
const ADN=(h=300)=>{const G=new T.Group();for(let i=0;i<12;i++){const y=-h/2+i*h/11,a=i*.62;for(const s of [0,Math.PI])G.add(mal(new T.SphereGeometry(P.u(16),10,8),s?'#17a35a':'#ffd11a',Math.cos(a+s)*60,y,Math.sin(a+s)*60));
 const b=bx(110,6,6,'#fbf8f1',0,y,0);b.rotation.y=-a;G.add(b)}return P.sombra(G)};
const ESC='M12 1L3 5v6c0 5.5 3.8 10.7 9 12 5.2-1.3 9-6.5 9-12V5z';
const CAMPANA=(r=110)=>{const pts=[];for(let i=0;i<=12;i++){const v=i/12;pts.push(new T.Vector2(P.u(r*(.35+.65*Math.pow(v,2.2))),P.u(r*1.2*(1-v))))}
 const m=new T.MeshStandardMaterial({color:'#e0ab1f',metalness:.75,roughness:.28,side:T.DoubleSide});const G=new T.Group();G.add(new T.Mesh(new T.LatheGeometry(pts,28),m));
 const p=new T.Mesh(new T.SphereGeometry(P.u(r*.16),12,10),m);p.position.y=P.u(r*1.25);G.add(p);const ba=mal(new T.SphereGeometry(P.u(r*.15),12,10),'#171513',0,-r*.05,0);G.add(ba);
 const pv=new T.Group();G.position.y=-P.u(r*1.35);pv.add(G);pv.userData.badajo=ba;return P.sombra(pv)};
// tablero de bolsa con letrero que corre (userData.tx.offset.x)
const TABLERO=(w,h,s)=>{const c=document.createElement('canvas');c.width=2048;c.height=128;const g=c.getContext('2d');g.fillStyle='#171513';g.fillRect(0,0,2048,128);g.font='700 70px "JetBrains Mono"';g.textBaseline='middle';
 let W0=0;for(const [a] of s)W0+=g.measureText(a).width+50;c.width=Math.ceil(W0);g.fillStyle='#171513';g.fillRect(0,0,c.width,128);g.font='700 70px "JetBrains Mono"';g.textBaseline='middle';
 let x=25;for(const [a,col] of s){g.fillStyle=col;g.fillText(a,x,68);x+=g.measureText(a).width+50}
 const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;tx.wrapS=T.RepeatWrapping;tx.repeat.set(w/h*128/c.width,1);const G=new T.Group();
 const m=new T.Mesh(new T.PlaneGeometry(P.u(w),P.u(h)),new T.MeshBasicMaterial({map:tx,toneMapped:false}));m.position.z=P.u(17);G.add(bx(w+34,h+34,30,'#2b2b30',0,0,0));P.sombra(G);G.add(m);G.userData.tx=tx;return G};
const OJO=(r=200)=>{const G=new T.Group();G.add(new T.Mesh(new T.CircleGeometry(P.u(r),48),pa('#fbf8f1')));const ir=new T.Group();
 ir.add(new T.Mesh(new T.CircleGeometry(P.u(r*.48),40),pa('#2457e6')),mal(new T.CircleGeometry(P.u(r*.24),32),'#171513',0,0,2),mal(new T.CircleGeometry(P.u(r*.08),16),'#fbf8f1',r*.08,r*.1,4));ir.position.z=P.u(3);G.add(ir);
 G.add(new T.Mesh(new T.TorusGeometry(P.u(r),P.u(r*.08),10,48),pa('#171513')));G.userData.iris=ir;return P.sombra(G)};
const CORONA=(r=80)=>{const G=new T.Group();const m=new T.MeshStandardMaterial({color:'#ffc21a',metalness:.6,roughness:.3,side:T.DoubleSide});G.add(new T.Mesh(new T.CylinderGeometry(P.u(r),P.u(r),P.u(r*.6),24,1,true),m));
 for(let i=0;i<5;i++){const a=i/5*Math.PI*2;const c=new T.Mesh(new T.ConeGeometry(P.u(r*.28),P.u(r*.6),8),m);c.position.set(Math.cos(a)*P.u(r*.85),P.u(r*.55),Math.sin(a)*P.u(r*.85));G.add(c)}return P.sombra(G)};
const TERM=(w=200)=>{const G=new T.Group();G.add(bx(w,w*.7,24,'#171513',0,0,0));const s=rotulo(w*.9,w*.6,(g,W_,H_)=>{g.fillStyle='#24221f';g.fillRect(0,0,W_,H_);txt(g,'> claude',12,H_*.36,`700 ${H_*.2}px "JetBrains Mono"`,'#3ce07a');txt(g,'█',12,H_*.72,`700 ${H_*.2}px "JetBrains Mono"`,'#3ce07a')});
 s.position.z=P.u(13);G.add(s);return P.sombra(G)};
const BANDERA=(s,bg='#e3342a',fg='#fff',w=300,h=110)=>{const G=new T.Group();const r=rotulo(w,h,(g,W_,H_)=>{g.fillStyle=bg;g.fillRect(0,0,W_,H_);txt(g,s,W_/2,H_*.78,`900 ${H_*.74}px Archivo`,fg,'center')});r.position.set(P.u(w/2),P.u(160),0);G.add(r,bx(10,280,10,'#fbf8f1',0,90,0));return P.sombra(G)};
const arco=(a,b,u,h)=>{const p=a.clone().lerp(b,u);p.y+=P.u(h)*Math.sin(u*Math.PI);return p};
const OCULTA=V3(0,-3000,0);
"""

LIB = LIB3D + LIB2 + LIB17

# ───────── 0:00 · El modelo más capaz que puedes usar de Claude ahora es 20 % más barato y 30 % más rápido que el anterior
S0 = 0.0; A = K.at(S0)
b = (titular(['El modelo', '*más capaz*'], A, .14, top=TOP, size=150, seed=1)
     + recorte(610, 640, 400, 110, caja('de Claude', 80, CEN), A, W('Claude', 2.3), rot=3, seed=21, pad='16px 8px', cls='amarillo')
     + numero(60, 1230, N([(0, 0), (3.11, 20, .6)], pre='−', suf='%'), A, 3.11, size=250, color='var(--rojo)')
     + recorte(560, 1270, 440, 120, caja('más barato', 84, CEN), A, W('barato', 4.1), rot=-2, seed=22, pad='16px 8px', cls='amarillo')
     + mano(75, 1440, 'hasta', A, 5.0, size=48)
     + numero(60, 1480, N([(0, 0), (5.06, 30, .6)], pre='+', suf='%'), A, 5.06, size=250)
     + recorte(560, 1510, 440, 120, caja('más rápido', 84, CEN), A, W('rápido', 6.2), rot=2, seed=23, pad='16px 8px')
     + mano(570, 1655, 'que el anterior', A, 6.88, size=56))
S(.5, 'encima'); S(.8, 'encima'); S(1.15, 'pop'); S(3.2, 'clic'); S(3.36, 'clic'); S(3.5, 'hoja'); S(3.62, 'cae'); S(5.06, 'sube', .6); S(5.2, 'golpe')
escena('e00-precio', S0, 8.1, b, entra=False, seed=1,
       cam=[[0, 330, 900, 26, 300, 900], [.3, 540, 980, 40, 540, 960, 1.5], [2.7, 360, 960, 32, 320, 920, .7], [4.6, 760, 1000, 31, 760, 980, .7], [6.5, 540, 1000, 40, 540, 980, 1.2]], js3d=r"""
const c1=capa(960,600,'#e6dcc6',540,980,.1,-.04);const so=sol(250,16,'#ffd11a',300,1000,.3);const d2=disco(250,'#cfe0f5',790,1000,.16);
const tg=TAG(290,370,'PRECIO','$$$');P.at(tg,300,740,P.u(220));scene.add(tg);const ti=TIJERA(1.1);scene.add(ti);
const ve=VELOC(220);P.at(ve,790,1010,P.u(150));ve.rotation.set(.12,-.22,0);scene.add(ve);
const ra=[0,1,2,3,4,5].map(i=>{const m=bx(260+i*30,10,4,i%2?'#171513':'#e3342a',0,0,0);scene.add(m);return m});
const c2=capa(820,380,'#fbf8f1',540,1480,.1,.03);const o1=BLOQUE(260,150,160,'#2457e6','OPUS','#fff','5.5');P.at(o1,330,1560,P.u(90));o1.rotation.set(.3,.2,0);scene.add(o1);
const f1=BLOQUE(300,170,180,'#e3342a','FABLE','#fff','5.2');P.at(f1,710,1420,P.u(140));f1.rotation.set(.3,-.2,0);scene.add(f1);const co=CORONA(60);P.at(co,710,1290,P.u(210));scene.add(co);
golpe(3.5,.6);golpe(5.15,.8);
return t=>{entra(o1,t,.5,.4);entra(f1,t,.8,.45);brota(co,t,1.15,.35);co.rotation.set(.3,t*1.5,0);f1.rotation.y=-.2+.15*Math.sin(t*1.6);c2.visible=t<3.5;if(t>=2.95){[o1,f1,co,c2].forEach(o=>sal(o,t,2.95))}
 so.rotation.z=t*.3;so.scale.setScalar(1+.04*Math.sin(t*3));entra(tg,t,.3,.5);const cu=t>2.9&&t<3.7;tg.rotation.z=.18*Math.sin(t*2.2)*(cu?.12:1);tg.rotation.y=.2*Math.sin(t*1.3);
 corta(ti,t,3.0,3.5,-90,300,740+.46*370);cae2(tg.userData.b,t,3.5);d2.rotation.z=-t*.2;
 entra(ve,t,.6,.5);const v=t<5.06?.3+.03*Math.sin(t*5):.3+.6*P.eb(P.k(t,5.06,.5))+.02*Math.sin(t*23);ve.userData.aguja(v);ve.rotation.y=-.22+.08*Math.sin(t*1.1);
 ra.forEach((m,i)=>{const u=((t-5.06)*1.6+i/6)%1;m.visible=t>=5.06;m.position.set(P.u(1150-1350*u-540),P.u(960-(880+i*48)),P.u(300)+i*.2)})}""")

# ───────── 0:08 · Y este es Fable 5.2 y salió hoy lunes 9 de noviembre para todos  (el bloque de Fable sale del cajón)
S0 = 8.1; A = K.at(S0)
b = (titular(['Este es', '*Fable 5.2*'], A, 8.2, top=TOP, size=150, seed=2)
     + recorte(80, 1300, 640, 130, caja('Nuevo modelo', 100, CEN), A, W('5.2', 9.29), rot=-2, seed=54, pad='14px 8px', cls='amarillo', sale=9.95)
     + recorte(160, 1460, 560, 100, ser('de Anthropic', 58, 'text-align:center'), A, 9.6, rot=2, seed=55, pad='14px 8px', sale=9.98)
     + sello(80, 1290, 'Salió hoy', A, W('salió', 10.4), size=96, rot=-5)
     + mano(690, 1320, 'para todos', A, W('todos.', 13.5), size=64)
     + recorte(60, 1440, 960, 130, caja('Lunes 9 de noviembre', 92, CEN), A, W('lunes', 11.2), rot=-1.5, seed=24, pad='16px 8px', cls='amarillo')
     + recorte(60, 1600, 210, 100, caja('Web', 64, CEN), A, 13.14, rot=-3, seed=25, pad='14px 8px')
     + recorte(290, 1600, 210, 100, caja('API', 64, CEN), A, 13.3, rot=2, seed=26, pad='14px 8px')
     + recorte(520, 1600, 440, 100, caja('Claude Code', 64, CEN), A, 13.46, rot=-2, seed=27, pad='14px 8px', cls='azul'))
S(8.8, 'abre'); S(8.95, 'sube', .5); S(11.24, 'carta'); S(11.5, 'carta'); S(11.74, 'carta')
for i in range(3):
    S(13.14 + i * .16, 'pop')
escena('e01-fable', S0, 14.75, b, fondo='cuad', seed=2, entra='rasga',
       cam=[[8.1, 540, 960, 40, 540, 940], [8.3, 420, 1080, 32, 400, 960, 1.4], [10.2, 800, 980, 32, 800, 920, 1.0], [12.9, 540, 1000, 40, 540, 980, 1.2]], js3d=r"""
const c0=capa(940,560,'#cfe0f5',540,980,.1,.03);const so=sol(300,18,'#ffd11a',380,860,.2);
const cj=CAJON(380,230,300);P.at(cj,380,1080,P.u(115));cj.rotation.set(.55,.25,0);scene.add(cj);
const fb=BLOQUE(360,210,220,'#e3342a','FABLE','#fff','5.2');scene.add(fb);
const ca=CAL(250,[['NOV','9','lunes'],['NOV','8','domingo'],['NOV','7','sábado'],['NOV','6','viernes']]);P.at(ca,820,910,P.u(140));ca.rotation.set(.15,-.3,0);scene.add(ca);
const eq=[P.laptop(200,'#d5d0c6','#e3342a'),TERM(190),P.laptop(200,'#2b2b30','#6ea8ff')];[[170,1200],[540,1215],[900,1200]].forEach(([x,y],i)=>{P.at(eq[i],x,y,P.u(120));eq[i].rotation.set(.42,(i-1)*-.3,0);if(eq[i].userData.tapa)eq[i].userData.tapa.rotation.x=-.25;scene.add(eq[i])});
golpe(8.95,.5);
return t=>{entra(cj,t,8.2,.4);cj.userData.abre(P.eb(P.k(t,8.75,.35)));cj.rotation.y=.25+.06*Math.sin(t*1.4);
 const u=P.eo(P.k(t,8.9,.6));fb.visible=t>=8.85;fb.position.set(P.u(380-540),P.u(960-(1060-200*u))+(u>=1?.1*Math.sin(t*2.2):0),P.u(115)+u*P.u(110));fb.rotation.set(.35*(1-u)+.15,Math.sin(t*1.1)*.35+(1-u)*3,0);fb.scale.setScalar(Math.max(.001,.4+.6*u));
 brota(so,t,9.1,.4);so.rotation.z=t*.3;
 entra(ca,t,10.42,.45);ca.rotation.y=-.3+.1*Math.sin(t*1.3);const fl=[11.24,11.5,11.74];ca.userData.pags.forEach((p,i)=>{if(i)voltea(p,t,fl[3-i])});
 eq.forEach((o,i)=>{brota(o,t,13.14+i*.16,.35);o.position.y=P.u(960-1200)+.1*Math.sin(t*3+i)})}""")

# ───────── 0:15 · Está arriba de Opus: si Opus ya no puede con tu problema, ahora le toca a Fable  (Fable aterriza sobre Opus; el problema aplasta a Opus; Fable lo saca volando)
S0 = 14.75; A = K.at(S0)
f1 = (titular(['Está *arriba*', 'de Opus'], A, 14.79, x=16.5, top=TOP, size=140, seed=3)
      + recorte(80, 1330, 900, 120, caja('Su modelo más potente', 84, CEN), A, 15.6, rot=-1.5, seed=28, pad='16px 8px', cls='amarillo')
      + mano(130, 1490, 'por encima de Opus 5.5', A, 16.0, size=64))
f2 = (titular(['¿Opus ya', '*no puede*?'], A, 16.61, x=18.7, top=TOP, size=140, seed=4)
      + sello(110, 1330, 'No puede', A, W('puede', 17.26), size=120, rot=-5)
      + mano(130, 1520, 'con tu problema…', A, W('problema,', 18.07), size=70))
f3 = (titular(['Le toca', 'a ' + rx('salta', '*Fable*', A, 19.3)], A, 18.77, top=TOP, size=150, seed=5)
      + recorte(80, 1340, 520, 120, caja('Fable 5.2', 90, CEN), A, 19.55, rot=-2, seed=29, pad='14px 8px', cls='amarillo')
      + palomita(650, 1310, 120, A, 19.7)
      + mano(130, 1520, 'para lo difícil', A, 19.85, size=70))
S(15.45, 'encima'); S(16.65, 'sube', .4); S(17.0, 'cae'); S(17.26, 'golpe'); S(19.22, 'golpe'); S(19.5, 'pop')
escena('e02-arriba', S0, 20.4, fase(f1, A, sale=16.5) + fase(f2, A, entra=16.6, sale=18.7) + fase(f3, A, entra=18.75), seed=3, entra='voltea',
       cam=[[14.75, 540, 960, 40, 540, 940], [14.9, 400, 1150, 33, 540, 1000, 1.6], [16.6, 640, 900, 34, 560, 960, .8], [17.2, 540, 1000, 33, 540, 980, .3], [18.7, 560, 1000, 36, 540, 960, .8], [19.6, 540, 960, 40, 540, 940, .8]], js3d=r"""
const c1=capa(900,640,'#e6dcc6',540,1010,.1,.03);const so=sol(260,16,'#ffd11a',540,900,.15);
const op=BLOQUE(420,220,250,'#2457e6','OPUS','#fff','5.5');P.at(op,540,1120,P.u(125));op.rotation.set(.35,-.15,0);scene.add(op);
const fb=BLOQUE(360,210,220,'#e3342a','FABLE','#fff','5.2');scene.add(fb);
const pr=P.bola(150,'#8f8a80',3);scene.add(pr);const et=rotulo(320,84,(g,w,h)=>{g.fillStyle='#171513';g.fillRect(0,0,w,h);txt(g,'TU PROBLEMA',w/2,64,'900 62px Archivo','#ffd11a','center')});scene.add(et);
const A0=V3(380,860,225),A1=V3(540,905,125),A2=V3(860,800,260),A3=V3(1000,900,260),R1=V3(540,870,200);
golpe(15.45,.4);golpe(17.26,1);golpe(19.22,.8);
return t=>{let p;if(t<15.08)p=A0.clone();else if(t<16.61)p=arco(A0,A1,P.eio(P.k(t,15.08,.37)),160);else if(t<18.77)p=arco(A1,A2,P.eio(P.k(t,16.61,.35)),180);
 else if(t<19.0)p=A2.clone().lerp(A3,P.eio(P.k(t,18.77,.23)));else p=A3.clone().lerp(A1,P.eio(P.k(t,19.0,.3)));
 fb.position.copy(p);if(t<15.08||t>19.5||(t>17&&t<18.77))fb.position.y+=.08*Math.sin(t*2.2);fb.rotation.set(.25,-.15+.2*Math.sin(t*1.3),t>=19.0&&t<19.3?-.3:0);
 pr.visible=t>=16.95&&t<20.2;let bp;const q=P.k(t,16.95,.31);
 if(t>=19.22){const v=P.k(t,19.22,.6);bp=R1.clone().lerp(V3(-260,520,500),v);bp.y+=P.u(260)*Math.sin(v*Math.PI)}else if(t>=17.26)bp=R1.clone().add(new T.Vector3(.04*Math.sin(t*9),0,0));else bp=V3(540,300+570*q*q,600-400*q*q);
 pr.position.copy(bp);pr.rotation.set(t*.5,t*.3+(t>=19.22?(t-19.22)*8:0),0);et.visible=pr.visible;et.position.copy(pr.position).add(new T.Vector3(0,P.u(-40),P.u(175)));et.rotation.z=.08*Math.sin(t*2)+(t>=19.22?(t-19.22)*3:0);
 const sq=t>=17.26&&t<19.22,d=t-17.26;op.scale.y=sq?.84+.03*Math.sin(t*6):1;op.rotation.z=sq?.05*Math.sin(d*30)*Math.exp(-d*4)+.02*Math.sin(t*5):0;
 so.visible=t>=19.4;if(so.visible){so.scale.setScalar(Math.max(.001,P.eb(P.k(t,19.4,.4))));so.rotation.z=t*.3}}""")

# ───────── 0:20 · Pero ojo, no lo ocupes para todo, porque sigue siendo el más caro  (hoja negra: el ojo se abre; torre de monedas)
S0 = 20.4; A = K.at(S0)
f1 = (titular(['*Ojo*'], A, 20.67, x=22.6, top=TOP, size=260, seed=6)
      + recorte(80, 1300, 920, 130, caja('No lo ocupes para todo', 92, CEN), A, 21.21, rot=-2, seed=30, pad='18px 8px', cls='amarillo')
      + recorte(40, 1490, 310, 100, ser('un correo', 52, 'text-align:center'), A, 21.55, rot=-3, seed=31, pad='18px 8px')
      + recorte(385, 1500, 310, 100, ser('un resumen', 52, 'text-align:center'), A, 21.7, rot=2, seed=32, pad='18px 8px')
      + recorte(730, 1490, 310, 100, ser('un saludo', 52, 'text-align:center'), A, 21.85, rot=-2, seed=33, pad='18px 8px')
      + tacha(60, 1560, 270, A, 22.19, seed=7) + tacha(405, 1570, 270, A, 22.27, seed=8) + tacha(750, 1560, 270, A, 22.35, seed=9))
f2 = (titular(['Sigue siendo', 'el más ' + rx('tiembla', '*caro*', A, 24.2)], A, 22.71, top=TOP, size=130, seed=7)
      + recorte(80, 1300, 920, 120, caja('$8 entrada · $40 salida', 76, CEN), A, W('siendo', 23.42), rot=-1.5, seed=56, pad='18px 8px')
      + sello(90, 1470, 'El más caro', A, W('caro.', 24.2), size=110, rot=-5)
      + mano(130, 1640, 'úsalo con cabeza', A, 24.45, size=64))
S(20.67, 'golpe')
for i in range(14):
    if i % 2 == 0:
        S(22.85 + i * .06, 'moneda')
S(24.2, 'golpe')
escena('e03-caro', S0, 25.2, fase(f1, A, sale=22.6) + fase(f2, A, entra=22.65), fondo='negra', seed=4, entra='arriba',
       cam=[[20.4, 540, 960, 40, 540, 940], [20.5, 540, 980, 30, 540, 920, .8], [22.0, 540, 960, 36, 540, 930, .6], [22.6, 560, 1180, 34, 540, 1120, .4], [22.9, 560, 1080, 32, 540, 1000, 1.3], [24.1, 560, 960, 35, 560, 900, .4]], js3d=r"""
foco(540,960,6);const d1=disco(380,'#3a3632',540,980,.08);
const oj=OJO(210);P.at(oj,540,930,P.u(160));scene.add(oj);
const cs=[...Array(14)].map(()=>MON(70)),cs2=[...Array(8)].map(()=>MON(55));
const ban=BANDERA('$ $ $');scene.add(ban);const rl=new T.PointLight('#ffb03a',0,18,1);P.at(rl,540,820,P.u(500));scene.add(rl);
golpe(20.67,.6);golpe(24.2,.9);
return t=>{oj.visible=t>=20.55&&t<23.2;const op=P.eb(P.k(t,20.6,.3))*(t>=22.19?1-.55*P.eo(P.k(t,22.19,.2)):1);oj.scale.set(1,Math.max(.03,.62*op),1);oj.userData.iris.position.x=P.u(80)*Math.sin(t*2.2);sal(oj,t,22.6);d1.rotation.z=t*.1;
 cs.forEach((m,i)=>{const t0=22.85+i*.06,k=P.k(t,t0,.2);m.visible=t>=t0;m.position.set(P.u(20)+(i%3-1)*.03,P.u(960-(1220-i*24))+(1-k*k)*4,P.u(150));m.rotation.set(.35,i*.7,0)});
 cs2.forEach((m,i)=>{const t0=23.1+i*.08,k=P.k(t,t0,.2);m.visible=t>=t0;m.position.set(P.u(300-540),P.u(960-(1230-i*20))+(1-k*k)*4,P.u(150));m.rotation.set(.35,i,0)});
 ban.visible=t>=24.05;const qq=P.k(t,24.05,.15);ban.position.set(P.u(20),P.u(960-(1220-13*24-30))+(1-qq)*6,P.u(150));ban.rotation.z=.06*Math.sin(t*4);
 rl.intensity=t>=24.2?30*Math.exp(-(t-24.2)*1.5)*(.7+.3*Math.sin(t*12)):0}""")

# ───────── 0:25 · Antes te cobraban 10 dólares por cada millón de tokens que le mandabas. Ahora, solamente 8  (las tijeras cortan la etiqueta)
S0 = 25.2; A = K.at(S0)
f1 = (titular(['*Antes*', 'te cobraban'], A, 25.24, x=30.1, top=TOP, size=140, seed=8)
      + numero(70, 1250, '$10', A, W('10', 26.07), size=260)
      + recorte(470, 1270, 540, 190, caja('por millón<br>de tokens', 84, 'text-align:center'), A, W('millón', 27.48), rot=2, seed=34, pad='14px 8px', cls='amarillo')
      + mano(110, 1500, 'que le mandabas (entrada)', A, W('mandabas', 29.0), size=64))
f2 = (titular(['*Ahora*', 'solamente'], A, 30.19, top=TOP, size=140, seed=9)
      + numero(70, 1240, N([(0, 10), (30.57, 8, .8)], pre='$'), A, 30.57, size=300, color='var(--rojo)')
      + sello(470, 1310, '−20 %', A, W('8,', 31.41), size=130, rot=-6)
      + mano(110, 1530, 'por millón de tokens que mandas', A, 31.55, size=58))
for i in range(4):
    S(26.6 + i * .45, 'carta')
S(29.95, 'clic'); S(30.1, 'clic'); S(30.19, 'hoja'); S(30.35, 'cae'); S(30.6, 'papel'); S(31.41, 'golpe')
escena('e04-entrada', S0, 32.05, fase(f1, A, sale=30.1) + fase(f2, A, entra=30.15), seed=5, entra='cae',
       cam=[[25.2, 540, 960, 40, 540, 940], [25.4, 380, 1000, 33, 420, 880, 1.6], [27.3, 700, 1000, 35, 620, 940, 1.5], [29.7, 380, 900, 30, 360, 880, .6], [31.2, 540, 980, 38, 540, 940, .8]], js3d=r"""
const c1=capa(940,560,'#e6dcc6',540,960,.1,-.03);
const fb=BLOQUE(260,150,170,'#e3342a','FABLE','#fff','5.2');P.at(fb,820,1010,P.u(110));fb.rotation.set(.3,-.3,0);scene.add(fb);
const tg=TAG(280,360,'ENTRADA','$10');P.at(tg,360,720,P.u(230));scene.add(tg);const tg2=TAG(280,360,'ENTRADA','$8','#17a35a','#fff');scene.add(tg2);
const ti=TIJERA(1.1);scene.add(ti);const so=[0,1,2,3,4].map(()=>{const s=SOBRE(130);scene.add(s);return s});
golpe(30.2,.5);golpe(31.41,.6);
return t=>{entra(fb,t,25.4,.4);fb.rotation.y=-.3+.15*Math.sin(t*1.4);fb.position.y=P.u(960-1010)+.06*Math.sin(t*2.6);
 entra(tg,t,25.6,.45);const cu=t>29.7&&t<30.6;tg.rotation.z=.16*Math.sin(t*2)*(cu?.1:1);tg.rotation.y=.15*Math.sin(t*1.2);tg.userData.a.visible=tg.children[2].visible=t<30.5;
 corta(ti,t,29.85,30.19,-90,290,720+.46*360);cae2(tg.userData.b,t,30.19);
 tg2.visible=t>=30.5;if(tg2.visible){const q=P.eb(P.k(t,30.5,.4));tg2.position.set(P.u(360-540),P.u(960-720)+(1-q)*9,P.u(230));tg2.rotation.z=.35*Math.sin((t-30.5)*5)*Math.exp(-(t-30.5)*1.2)}
 so.forEach((s,i)=>{const u=((t-26.4)*.55+i/5)%1;s.visible=t>=26.4&&t<30.3;if(s.visible){const p=arco(V3(60,1000,120),V3(800,1000,120),u,200);p.z+=.8*Math.sin(u*Math.PI);s.position.copy(p);s.rotation.set(.3,.2,Math.sin(u*6)*.3);s.scale.setScalar(Math.max(.001,1-Math.pow(u,6)))}})}""")

# ───────── 0:32 · Los tokens serían como pedacitos de palabras, por así decirlo  (la frase de papel se corta en pedacitos)
S0 = 32.05; A = K.at(S0)
b = (titular(['Los *tokens*'], A, 32.13, top=TOP, size=170, seed=10)
     + mano(90, 525, 'serían como…', A, W('como', 33.04), size=66)
     + fichas(['pe', 'da', 'ci', 'tos'], 90, 1180, 150, W('pedacitos', 33.28), 33.62, A, seed=11)
     + mano(110, 1372, 'de', A, W('de', 33.8), size=66)
     + fichas(['pa', 'la', 'bras'], 220, 1420, 150, W('palabras', 33.93), 34.28, A, seed=12)
     + mano(500, 1650, 'por así decirlo', A, W('por', 34.44), size=64))
for i in range(6):
    S(32.56 + i * .14, 'clic')
escena('e05-tokens', S0, 36.0, b, fondo='cuad', seed=6, entra='rasga',
       cam=[[32.05, 540, 960, 40, 540, 940], [32.2, 200, 930, 30, 300, 880, 1.0], [33.2, 860, 960, 31, 760, 900, 1.4], [34.9, 540, 1000, 40, 540, 960, .9]], js3d=r"""
const c1=capa(1000,320,'#fbf8f1',540,880,.1,-.02);const d1=disco(150,'#ffd11a',930,1080,.15);
const PZ=['HO','LA,','¿CÓ','MO','ES','TÁS?'],cols=['#fbf8f1','#ffe14a','#cfe0f5','#ffd0c2','#fbf8f1','#ffe14a'];
const pz=PZ.map((s,i)=>pieza(s,cols[i],140,130));const ti=TIJERA(.9);scene.add(ti);
return t=>{d1.scale.setScalar(1+.06*Math.sin(t*3));pz.forEach((m,i)=>{const x0=190+i*140,tc=32.6+i*.14,u=P.eb(P.k(t,tc,.35)),z=.3+(i%3)*1.2;brota(m,t,32.15+i*.04,.25);
  m.position.set(P.u(x0-540)+(i-2.5)*.4*u,P.u(960-880)+u*P.u(((i*53)%5-2)*40)+.08*Math.sin(t*2+i)*u,P.u(60)+z*u);m.rotation.set(0,.25*Math.sin(t*1.5+i)*u,u*(((i*37)%7)-3)*.05)});
 corta(ti,t,32.45,33.3,-60,800,880,P.u(320))}""")

# ───────── 0:36 · Y el millón de tokens que él te contesta bajó de 50 dólares a 40  (los pedacitos entran a Fable y salen en el globo; segunda etiqueta)
S0 = 36.0; A = K.at(S0)
b = (titular(['Lo que te', '*contesta*'], A, 36.09, top=TOP, size=140, seed=13)
     + ticket(80, 1380, 920, [('> Fable responde…', 37.2, .4), ('"Claro, aquí tienes…"', 37.65, .5)], A, rot=-1.5, sale=38.35, size=44)
     + numero(70, 1240, '$50', A, W('50', 38.51), size=250)
     + tacha(70, 1350, 360, A, 39.35, grosor=18, seed=13)
     + flecha(420, 1330, 540, 1330, A, 39.55, curva=-.3)
     + numero(580, 1240, '$40', A, W('40.', 39.75), size=250, color='var(--rojo)')
     + sello(110, 1480, '−20 %', A, 40.05, size=110, rot=-5)
     + mano(110, 1640, 'por millón de tokens de salida', A, 37.9, size=56))
S(36.1, 'encima'); S(37.4, 'pop'); S(39.2, 'clic'); S(39.33, 'clic'); S(39.4, 'hoja'); S(39.5, 'cae')
escena('e06-salida', S0, 41.2, b, seed=7, entra='voltea',
       cam=[[36.0, 540, 960, 40, 540, 940], [36.1, 330, 1000, 32, 330, 900, 1.4], [38.3, 760, 960, 35, 760, 900, .8], [40.2, 540, 980, 38, 540, 940, .8]], js3d=r"""
const c1=capa(920,580,'#e6dcc6',540,960,.1,.03);
const fb=BLOQUE(260,150,170,'#e3342a','FABLE','#fff','5.2');P.at(fb,300,1090,P.u(110));fb.rotation.set(.3,.25,0);scene.add(fb);
const gl=GLOBO(330,250,'#fbf8f1','…');P.at(gl,340,850,P.u(200));scene.add(gl);
const cols=['#ffe14a','#cfe0f5','#ffd0c2','#fbf8f1'];const tk=['RES','PUES','TA','LAR','GA'].map((s,i)=>pieza(s,cols[i%4]));const en=['HO','LA,','¿CÓ','MO'].map((s,i)=>pieza(s,cols[i%4]));
const tg=TAG(280,360,'SALIDA','$50');P.at(tg,800,700,P.u(230));scene.add(tg);const tg2=TAG(280,360,'SALIDA','$40','#17a35a','#fff');scene.add(tg2);const ti=TIJERA(1.1);scene.add(ti);
golpe(39.4,.5);golpe(39.75,.6);
return t=>{fb.position.y=P.u(960-1090)+.06*Math.sin(t*2.6);fb.rotation.y=.25+.15*Math.sin(t*1.3);const ab=P.k(t,36.6,.15);fb.scale.y=1-.15*Math.sin(ab*Math.PI);
 en.forEach((m,i)=>{const u=P.eio(P.k(t,36.0+i*.08,.6));m.visible=u<1;m.position.copy(arco(V3(160+i*120,560,420),V3(300,1060,200),u,120));m.rotation.set(0,u*3,i)});
 brota(gl,t,37.4,.3);gl.rotation.z=.05*Math.sin(t*3);gl.position.y=P.u(960-850)+.08*Math.sin(t*2);
 tk.forEach((m,i)=>{const u=((t-37.5)*.45+i/5)%1;m.visible=t>=37.5;if(m.visible){m.position.copy(arco(V3(470,840,180),V3(1050,1180,180),u,120));m.rotation.set(0,Math.sin(t*2+i)*.4,u*1.5)}});
 entra(tg,t,36.3,.45);const cu=t>39.0&&t<39.8;tg.rotation.z=.16*Math.sin(t*2)*(cu?.1:1);tg.rotation.y=.15*Math.sin(t*1.2);tg.userData.a.visible=tg.children[2].visible=t<39.7;
 corta(ti,t,39.05,39.4,330,730,700+.46*360);cae2(tg.userData.b,t,39.4);
 tg2.visible=t>=39.7;if(tg2.visible){const q=P.eb(P.k(t,39.7,.4));tg2.position.set(P.u(800-540),P.u(960-700)+(1-q)*9,P.u(230));tg2.rotation.z=.35*Math.sin((t-39.7)*5)*Math.exp(-(t-39.7)*1.2)}}""")

# ───────── 0:41 · Si tienes prisa, trae un modo rápido: contesta 2.5 veces más rápido, pero cuesta el doble que el normal
S0 = 41.2; A = K.at(S0)
f1 = (titular(['¿Tienes', '*prisa*?'], A, 41.24, x=46.35, top=TOP, size=150, seed=14)
      + recorte(80, 1290, 560, 130, caja('Modo rápido', 100, CEN), A, W('modo', 42.76), rot=-2, seed=35, pad='16px 8px', cls='amarillo')
      + numero(60, 1450, N([(0, 1), (44.48, 2.5, .9)], f='1', suf='×'), A, W('dos', 44.48), size=230, color='var(--rojo)')
      + recorte(590, 1470, 420, 120, caja('más rápido', 84, CEN), A, W('rápido,', 45.78), rot=-2, seed=36, pad='16px 8px')
      + mano(600, 1620, 'dos veces y media', A, 44.7, size=58))
f2 = (titular(['Pero cuesta', 'el ' + rx('salta', '*doble*', A, 47.4)], A, 46.44, top=TOP, size=140, seed=15)
      + numero(800, 340, '×2', A, W('doble', 47.35), size=220, color='var(--rojo)')
      + ticket(80, 1330, 920, [('normal  $8 / $40', 47.5, .35), ('rápido  $16 / $80', 47.95, .35)], A, rot=-1.5, size=46)
      + mano(110, 1580, 'por millón de tokens · el doble que el normal', A, 48.34, size=50))
S(43.9, 'sube', .8); S(44.55, 'golpe')
for i in range(5):
    S(46.6 + i * .06, 'moneda'); S(47.35 + i * .06, 'moneda')
escena('e07-rapido', S0, 49.4, fase(f1, A, sale=46.35) + fase(f2, A, entra=46.4), fondo='cuad', seed=8, entra='arriba',
       cam=[[41.2, 540, 960, 40, 540, 940], [41.3, 540, 1060, 34, 540, 920, 1.4], [43.85, 540, 940, 27, 540, 900, .4], [45.0, 540, 980, 36, 540, 930, 1.2], [46.3, 540, 960, 40, 540, 940, .5],
            [46.7, 640, 1120, 33, 560, 1020, 1.6]], js3d=r"""
const c1=capa(960,560,'#cfe0f5',540,940,.1,.02);
const ve=VELOC(270);P.at(ve,540,960,P.u(140));ve.rotation.set(.1,0,0);scene.add(ve);
const ra=[...Array(8)].map((_,i)=>{const m=bx(300+i*25,10,4,i%2?'#171513':'#e3342a',0,0,0);scene.add(m);return m});
const cA=[...Array(5)].map(()=>MON(70)),cB=[...Array(10)].map(()=>MON(70));
const lab=(s,bg)=>{const r=rotulo(260,80,(g,w,h)=>{g.fillStyle=bg;g.fillRect(0,0,w,h);txt(g,s,w/2,64,'900 64px Archivo','#fff','center')});scene.add(r);return r};const lA=lab('NORMAL','#171513'),lB=lab('RÁPIDO','#e3342a');
const c2=capa(820,420,'#fbf8f1',540,1100,.1,-.02);c2.visible=false;
golpe(44.5,.9);golpe(47.35,.7);
return t=>{const f1=t<46.9;entra(ve,t,41.3,.5);ve.visible=ve.visible&&f1;let v=.25+.03*Math.sin(t*4);if(t>=43.9)v=.25+.72*P.eb(P.k(t,43.9,.6))+.015*Math.sin(t*31);ve.userData.aguja(Math.min(1.02,v));ve.rotation.y=.08*Math.sin(t*1.1);sal(ve,t,46.35);
 ra.forEach((m,i)=>{const u=((t-43.9)*1.8+i/8)%1;m.visible=t>=43.9&&t<46.4;m.position.set(P.u(1200-1500*u-540),P.u(960-(760+i*70)),P.u(320)+(i%3)*.4)});
 c2.visible=t>=46.5;
 cA.forEach((m,i)=>{const t0=46.6+i*.06,k=P.k(t,t0,.18);m.visible=t>=t0;m.position.set(P.u(330-540),P.u(960-(1170-i*24))+(1-k*k)*7,P.u(140));m.rotation.set(.35,i,0)});
 cB.forEach((m,i)=>{const t0=(i<5?46.75:47.35)+(i%5)*.06,k=P.k(t,t0,.18);m.visible=t>=t0;m.position.set(P.u(750-540),P.u(960-(1170-i*24))+(1-k*k)*7,P.u(140));m.rotation.set(.35,i,0)});
 P.at(lA,330,1245,P.u(160));P.at(lB,750,1245,P.u(160));brota(lA,t,46.65);brota(lB,t,46.8);lA.rotation.z=.04*Math.sin(t*2);lB.rotation.z=-.04*Math.sin(t*2.3)+(t>=47.35?.08*Math.sin((t-47.35)*20)*Math.exp(-(t-47.35)*4):0)}""")

# ───────── 0:49 · Prueba de programación: Fable 5.2 49.1 %, Opus 5.5 45.5 %, Fable 5.1 32.4 %  (carrera de barras; la cámara recorre cada una)
S0 = 49.4; A = K.at(S0)
BAR = [(200, 'Fable 5.2', 49.1, 51.79, 53.33, 'amarillo'), (540, 'Opus 5.5', 45.5, 55.88, 57.86, 'azul'), (880, 'Fable 5.1', 32.4, 59.63, 62.8, '')]
b = (titular(['Prueba de', '*programación*'], A, 49.46, top=TOP, size=120, seed=16)
     + recorte(610, 335, 420, 92, caja('FrontierCode 2.0', 60, CEN), A, W('programación,', 50.47), rot=3, seed=37, pad='14px 8px'))
for i, (x, nom, v, t0, t1, cl) in enumerate(BAR):
    b += (numero(x - 150, 1320, N([(0, 0), (t0, v, t1 - t0)], f='1', suf='%'), A, t0, size=120, color='var(--rojo)' if i == 0 else None)
          + recorte(x - 145, 1445, 290, 100, caja(nom, 62, CEN), A, t0, rot=(-2, 2, -1)[i], seed=38 + i, pad='14px 8px', cls=cl))
    S(t0, 'sube', t1 - t0); S(t1, 'golpe')
b += (sello(70, 1585, 'Primero', A, 53.9, size=80, rot=-5)
      + mano(730, 1575, 'solamente', A, W('solamente', 62.02), size=62)
      + mano(390, 1665, 'programación agéntica', A, 57.0, size=50))
S(53.4, 'pop'); S(53.5, 'pop')
escena('e08-prueba', S0, 64.85, b, seed=9, entra='cae',
       cam=[[49.4, 540, 960, 40, 540, 940], [49.6, 540, 1150, 36, 540, 1000, 1.6], [51.6, 220, 1000, 31, 200, 920, 1.2], [55.6, 540, 1020, 31, 540, 940, 1.4], [59.4, 860, 1060, 31, 880, 1000, 1.4],
            [63.3, 540, 1020, 40, 540, 960, 1.3]], js3d=r"""
const c1=capa(1060,720,'#e9dfc8',540,1000,.1,.02);
const base=bx(1040,30,220,'#8a6a45',0,0,0);P.at(base,540,1235,P.u(60));base.rotation.x=.3;scene.add(P.sombra(base));
const B=[[200,'#e3342a',49.1,51.79,53.33],[540,'#2457e6',45.5,55.88,57.86],[880,'#6a6a70',32.4,59.63,62.8]].map(([x,c,v,t0,t1])=>{const G=new T.Group();const g=new T.BoxGeometry(P.u(230),P.u(1),P.u(180));g.translate(0,P.u(.5),0);
 const m=new T.Mesh(g,pa(c));m.castShadow=m.receiveShadow=true;G.add(m);P.at(G,x,1215,P.u(70));G.rotation.x=.3;scene.add(G);return [G,m,v/49.1*400,t0,t1]});
const co=CORONA(55);scene.add(co);const cf=[...Array(16)].map((_,i)=>{const m=new T.Mesh(new T.PlaneGeometry(P.u(18),P.u(12)),pa(['#e3342a','#ffd11a','#2457e6','#fbf8f1'][i%4],{side:T.DoubleSide}));m.castShadow=true;scene.add(m);return [m,rnd()*6.28,3+rnd()*4]});
golpe(53.33,.6);golpe(57.86,.5);golpe(62.8,.5);
return t=>{B.forEach(([G,m,H,t0,t1],i)=>{const q=P.eio(P.k(t,t0,t1-t0));m.scale.y=Math.max(.001,H*q)+(q>=1?2*Math.sin(t*3+i):0);G.visible=t>=t0;G.rotation.z=i===2&&t>=62.02&&t<62.8?.04*Math.sin(t*28):0});
 const top=V3(200,1215-400,70);co.visible=t>=53.6;if(co.visible){const q=P.k(t,53.6,.35);co.position.set(top.x,top.y+P.u(60),P.u(200)+(1-q*q)*14);co.rotation.set(.3,t*1.4,0)}
 cf.forEach(([m,a,v],i)=>{const d=t-53.33;m.visible=d>=0&&d<2.2;if(m.visible){m.position.set(top.x+Math.cos(a)*v*.5*d,top.y+P.u(60)+Math.sin(a)*v*.4*d+2.5*d-3*d*d,P.u(260)+i*.05);m.rotation.set(d*6+i,d*4,i)}})}""")

# ───────── 1:05 · Aún así, Anthropic recomienda Opus para el día a día. Fable es para lo difícil: ingeniería, matemáticas o robótica
S0 = 64.85; A = K.at(S0)
f1 = (titular(['Anthropic', 'recomienda *Opus*'], A, 64.91, x=68.8, top=TOP, size=120, seed=17)
      + sello(80, 1290, 'Recomendado', A, W('recomienda', 66.17), size=96, rot=-5, color='var(--verde)')
      + recorte(80, 1440, 920, 130, caja('para el día a día', 100, CEN), A, W('para', 67.24), rot=-1.5, seed=41, pad='16px 8px', cls='amarillo')
      + mano(120, 1610, 'la mayoría de tus tareas', A, W('día.', 67.92), size=62)
      + palomita(840, 1570, 100, A, 68.1))
f2 = (titular(['Fable: para', 'lo ' + rx('tiembla', '*difícil*', A, 69.7)], A, 68.9, top=TOP, size=140, seed=18)
      + recorte(50, 1300, 330, 110, caja('Ingeniería', 74, CEN), A, W('ingeniería,', 70.81), rot=-3, seed=42, pad='16px 8px')
      + recorte(340, 1420, 430, 110, caja('Matemáticas', 74, CEN), A, W('matemáticas', 71.63), rot=2, seed=43, pad='16px 8px', cls='amarillo')
      + recorte(690, 1540, 330, 110, caja('Robótica', 74, CEN), A, W('robótica.', 72.49), rot=-2, seed=44, pad='16px 8px', cls='azul'))
for i, t in enumerate([65.6, 66.1, 66.6, 67.1, 67.6]):
    S(t, 'carta')
S(69.65, 'golpe'); S(70.81, 'pop'); S(71.63, 'pop'); S(72.49, 'pop')
escena('e09-cual', S0, 74.1, fase(f1, A, sale=68.8) + fase(f2, A, entra=68.85), fondo='cuad', seed=10, entra='rasga',
       cam=[[64.85, 540, 960, 40, 540, 940], [65.0, 380, 1050, 33, 480, 960, 1.8], [67.2, 700, 1000, 34, 600, 950, 1.4], [68.8, 540, 960, 40, 540, 940, .5], [69.5, 540, 1100, 34, 540, 1000, .4],
            [70.6, 260, 960, 33, 270, 920, .6], [71.45, 540, 900, 33, 540, 860, .6], [72.3, 830, 960, 33, 830, 920, .6], [73.2, 540, 980, 39, 540, 940, .7]], js3d=r"""
const c1=capa(980,560,'#fbf8f1',540,1000,.1,.02);
const op=BLOQUE(380,200,230,'#2457e6','OPUS','#fff','5.5');P.at(op,540,1040,P.u(115));op.rotation.set(.35,-.12,0);scene.add(op);
const tz=TAZA(62);P.at(tz,220,1090,P.u(120));tz.rotation.set(.35,.4,0);scene.add(tz);const hu=[0,1,2].map(i=>{const o=P.bola(26,'#e6e1d6',i+5);scene.add(o);return o});
const ca=CAL(220,[['NOV','20','vie'],['NOV','19','jue'],['NOV','18','mié'],['NOV','17','mar'],['NOV','16','lun'],['NOV','15','dom']]);P.at(ca,850,980,P.u(140));ca.rotation.set(.15,-.3,0);scene.add(ca);
const ck=CHECK(60);P.at(ck,540,860,P.u(300));scene.add(ck);
const fb=BLOQUE(360,210,220,'#e3342a','FABLE','#fff','5.2');scene.add(fb);
const en=ENGRANE(95);P.at(en,230,880,P.u(200));scene.add(en);const ma=MATE(210);P.at(ma,540,780,P.u(220));scene.add(ma);const ro=ROBOT(.85);P.at(ro,850,900,P.u(160));ro.rotation.set(.2,-.3,0);scene.add(ro);
const L=[linea('#e3342a'),linea('#e3342a'),linea('#e3342a')];golpe(69.65,1);
return t=>{const f1=t<69.3;[op,tz,ca].forEach((o,i)=>{entra(o,t,65.0+i*.15,.4);o.visible=o.visible&&f1;sal(o,t,68.8)});op.rotation.y=-.12+.12*Math.sin(t*1.3);
 hu.forEach((o,i)=>{const u=((t-65.2)*.5+i/3)%1;o.visible=t>=65.2&&t<68.8;o.position.set(P.u(220-540)+.3*Math.sin(t*2+i),P.u(960-1010)+u*2.4,P.u(160));o.scale.setScalar(.5+u)});
 [65.6,66.1,66.6,67.1,67.6].forEach((t0,k)=>voltea(ca.userData.pags[5-k],t,t0));
 brota(ck,t,67.92);ck.visible=ck.visible&&f1;ck.rotation.y=.5*Math.sin(t*2.4);sal(ck,t,68.8);
 fb.visible=t>=69.3;const q=P.k(t,69.3,.35);fb.position.set(0,P.u(960-1080)+(1-q*q)*10,P.u(115));fb.rotation.set(.35,-.12+.12*Math.sin(t*1.2),0);const ap=P.k(t,69.65,.15);fb.scale.y=1-.2*Math.sin(ap*Math.PI);
 brota(en,t,70.81);en.rotation.z=t*1.5;brota(ma,t,71.63);ma.rotation.z=.08*Math.sin(t*2);ma.rotation.y=.3*Math.sin(t*1.4);
 brota(ro,t,72.49);ro.userData.brazos[1].rotation.z=2.4+.5*Math.sin(t*8);ro.userData.brazos[0].rotation.z=-.2*Math.sin(t*3);
 const de=V3(540,980,230);[[70.85,en],[71.67,ma],[72.53,ro]].forEach(([t0,o],i)=>{if(t>=t0){const a=o.position.clone();L[i](de,de.clone().lerp(a,P.eo(P.k(t,t0,.3))))}else L[i](OCULTA,OCULTA.clone().setY(OCULTA.y-.01))})}""")

# ───────── 1:14 · Lo curioso: ese mismo día salió otro modelo, el Mythos 5.2  (hoja negra: Mythos baja al foco junto a Fable)
S0 = 74.1; A = K.at(S0)
f1 = (titular(['Lo *curioso*…'], A, 74.18, x=76.7, top=TOP, size=160, seed=19)
      + sello(70, 1330, 'Ese mismo día', A, W('ese', 75.26), size=96, rot=-5)
      + recorte(90, 1490, 640, 120, caja('Lunes 9 de nov.', 84, CEN), A, W('día', 75.95), rot=2, seed=45, pad='16px 8px', cls='amarillo'))
f2 = (titular(['Otro modelo:', '*Mythos 5.2*'], A, 76.8, top=TOP, size=130, seed=20)
      + mano(110, 1340, 'mismo modelo de fondo', A, 78.95, size=62)
      + nota(650, 1300, 'salieron<br>juntos', A, 79.3, rot=4, w=300, size=62))
S(77.3, 'golpe'); S(77.4, 'cae')
escena('e10-mythos', S0, 80.25, fase(f1, A, sale=76.7) + fase(f2, A, entra=76.75), fondo='negra', seed=11, entra='voltea', ac2='#c9b6ff',
       cam=[[74.1, 540, 960, 40, 540, 940], [74.2, 330, 1050, 31, 330, 960, 1.2], [75.4, 540, 980, 34, 540, 900, .8], [76.9, 700, 1000, 30, 680, 930, .8], [78.3, 540, 1000, 37, 540, 950, 1.6]],
       motas=['#8c7cf0', '#3a3632', '#ffd11a'], js3d=r"""
foco(320,980,5);const fm=foco(720,960,0,'#c9b6ff',.4);const d1=disco(300,'#3a3632',320,1000,.08),d2=disco(320,'#2e2a3a',720,990,.08);
const fb=BLOQUE(300,180,190,'#e3342a','FABLE','#fff','5.2');P.at(fb,320,1010,P.u(120));fb.rotation.set(.3,.3,0);scene.add(fb);
const my=BLOQUE(340,200,210,'#2a2140','MYTHOS','#ffc21a','5.2');scene.add(my);
const ca=CAL(200,[['NOV','9','lunes']]);P.at(ca,540,790,P.u(200));scene.add(ca);
const pl=new T.PointLight('#8c6cff',0,16,1);P.at(pl,720,900,P.u(450));scene.add(pl);const L1=linea('#ffd11a'),L2=linea('#ffd11a');golpe(77.3,.8);
return t=>{entra(fb,t,74.2,.4);fb.rotation.y=.3+.15*Math.sin(t*1.2);d1.rotation.z=t*.1;d2.rotation.z=-t*.1;entra(ca,t,75.5,.4);ca.rotation.z=.05*Math.sin(t*2);
 my.visible=t>=76.9;const q=P.k(t,76.9,.4);my.position.set(P.u(720-540),P.u(960-990),P.u(130)+(1-q*q)*16);my.rotation.set(.3,-.3+.12*Math.sin(t*1.1),0);
 fm.intensity=t>=77.0?6*(.85+.15*Math.sin(t*3)):0;pl.intensity=t>=77.3?20*(.6+.4*Math.sin(t*4)):0;
 if(t>=75.9)L1(V3(540,900,200),V3(330,930,200));else L1(OCULTA,OCULTA.clone().setY(OCULTA.y-.01));if(t>=77.4)L2(V3(540,900,200),V3(720,900,200));else L2(OCULTA,OCULTA.clone().setY(OCULTA.y-.01))}""")

# ───────── 1:20 · Pero ese no lo puede usar cualquiera: solo organizaciones verificadas, por los programas de Ciencias de la Vida y de Ciberseguridad
S0 = 80.25; A = K.at(S0)
f1 = (titular(['No lo usa', '*cualquiera*'], A, 80.54, x=85.75, top=TOP, size=140, seed=21)
      + sello(80, 1290, 'Acceso restringido', A, W('cualquiera,', 81.97), size=84, rot=-4)
      + recorte(80, 1470, 920, 190, caja('Solo organizaciones<br>verificadas', 84, 'text-align:center'), A, W('organizaciones', 83.6), rot=-1.5, seed=46, pad='18px 8px', cls='amarillo'))
f2 = (titular(['Solo con', '*programas*'], A, 86.15, top=TOP, size=140, seed=22)
      + recorte(50, 1290, 440, 190, caja('Ciencias<br>de la vida', 78, 'text-align:center'), A, W('Ciencias', 89.16), rot=-2, seed=47, pad='18px 8px')
      + recorte(540, 1300, 480, 120, caja('Ciberseguridad', 70, CEN), A, W('Ciberseguridad.', 90.75), rot=2, seed=48, pad='18px 8px', cls='azul')
      + mano(110, 1530, 'programas de verificación de Anthropic', A, W('programas', 87.36), size=54))
S(81.97, 'golpe'); S(82.05, 'llave'); S(83.6, 'pop'); S(89.2, 'cofre'); S(90.8, 'cofre')
escena('e11-acceso', S0, 92.4, fase(f1, A, sale=85.75) + fase(f2, A, entra=85.8), fondo='negra', seed=12, entra='arriba', ac2='#c9b6ff',
       cam=[[80.25, 540, 960, 40, 540, 940], [80.4, 540, 1150, 32, 540, 990, 1.4], [81.8, 540, 1080, 33, 540, 1000, .4], [83.4, 700, 960, 33, 680, 900, .8], [85.75, 540, 960, 40, 540, 940, .5],
            [86.2, 540, 1050, 36, 540, 980, 1.2], [88.9, 330, 1000, 31, 330, 960, .7], [90.5, 750, 1000, 31, 750, 960, .7], [91.6, 540, 1000, 38, 540, 960, .6]],
       motas=['#8c7cf0', '#3a3632', '#ffd11a'], js3d=r"""
foco(540,960,6,'#e8dcff');const d1=disco(360,'#2e2a3a',540,1000,.08);
const pe=bx(260,200,200,'#3a3632',0,0,0);P.at(pe,540,1060,P.u(100));pe.rotation.x=.3;scene.add(P.sombra(pe));
const my=BLOQUE(320,190,200,'#2a2140','MYTHOS','#ffc21a','5.2');P.at(my,540,880,P.u(150));scene.add(my);
const p1=POSTE(300),p2=POSTE(300);P.at(p1,200,1180,P.u(260));P.at(p2,880,1180,P.u(260));scene.add(p1,p2);
const cu=CUERDA(V3(200,1040,260),V3(880,1040,260),90);const ca=CANDADO(.9);scene.add(ca);
const ve=rotulo(420,110,(g,w,h)=>{g.fillStyle='#17a35a';g.fillRect(0,0,w,h);txt(g,'VERIFICADA ✓',w/2,80,'900 66px Archivo','#fff','center')});P.at(ve,800,700,P.u(380));scene.add(ve);
const pl=new T.PointLight('#8c6cff',0,16,1);P.at(pl,540,860,P.u(420));scene.add(pl);
const dA=PUERTA(220,380,'#17a35a'),dB=PUERTA(220,380,'#2457e6');P.at(dA,190,1200,P.u(60));P.at(dB,650,1200,P.u(60));scene.add(dA,dB);
const hA=bx(220,380,6,luz('#ffe9a8',1.3),0,0,0),hB=bx(220,380,6,luz('#bfe3ff',1.3),0,0,0);P.at(hA,300,1010,P.u(52));P.at(hB,760,1010,P.u(52));scene.add(hA,hB);
const sg=(s,c)=>{const r=rotulo(220,80,(g,w,h)=>{g.fillStyle=c;g.fillRect(0,0,w,h);txt(g,s,w/2,62,'900 62px Archivo','#fff','center')});scene.add(r);return r};const sA=sg('VIDA','#17a35a'),sB=sg('CIBER','#2457e6');
const dn=ADN(260);scene.add(dn);const es=P.recorte(ESC,200,'#2457e6',22);scene.add(es);const m2=BLOQUE(170,100,110,'#2a2140','MYTHOS','#ffc21a');scene.add(m2);
golpe(81.97,.8);
return t=>{const f1=t<86.3,f2=t>=85.8;d1.rotation.z=t*.08;
 [pe,my,p1,p2].forEach((o,i)=>{entra(o,t,80.3+i*.1,.4);o.visible=o.visible&&f1});my.rotation.y=.25*Math.sin(t*1.1);my.position.y=P.u(960-880)+.08*Math.sin(t*2);if(t>=85.75)[pe,my,p1,p2].forEach(o=>sal(o,t,85.75));
 cu.visible=t>=80.54&&f1;cu.scale.x=Math.max(.001,P.eo(P.k(t,80.54,.35)));sal(cu,t,85.75);
 ca.visible=t>=81.7&&f1;if(ca.visible){const q=P.k(t,81.7,.27);ca.position.set(0,P.u(960-1120)+(1-q*q)*9,P.u(285));ca.rotation.z=t>=81.97?.12*Math.sin((t-81.97)*9)*Math.exp(-(t-81.97)*1.5):0;if(t>=85.75)sal(ca,t,85.75)}
 brota(ve,t,83.6);ve.visible=ve.visible&&f1;ve.rotation.z=.06*Math.sin(t*2.5);sal(ve,t,85.75);pl.intensity=f1&&t>=80.4?14*(.6+.4*Math.sin(t*3)):0;
 [dA,dB].forEach((o,i)=>{entra(o,t,86.0+i*.15,.4);o.visible=o.visible&&f2;o.rotation.y=-1.7*P.eb(P.k(t,[89.16,90.75][i],.45))});[hA,hB].forEach((o,i)=>{o.visible=t>=86.0&&f2;o.material.emissiveIntensity=t>=[89.16,90.75][i]?1.6:.05});
 [sA,sB].forEach((o,i)=>{brota(o,t,86.4+i*.15);o.visible=o.visible&&f2;P.at(o,[300,760][i],760,P.u(120));o.rotation.z=.05*Math.sin(t*2+i)});
 dn.visible=t>=89.4;if(dn.visible){const q=P.eo(P.k(t,89.4,.6));dn.position.set(P.u(300-540),P.u(960-(1060-120*q)),P.u(140)+q*1.5);dn.rotation.y=t*2;dn.scale.setScalar(Math.max(.001,q))}
 es.visible=t>=91.0;if(es.visible){const q=P.eo(P.k(t,91.0,.6));es.position.set(P.u(760-540),P.u(960-(1060-120*q)),P.u(140)+q*1.5);es.rotation.y=Math.sin(t*2)*.5;es.scale.setScalar(Math.max(.001,q))}
 m2.visible=t>=86.6&&f2;if(m2.visible){let p=V3(530,1090,180);if(t>=89.16)p=p.lerp(V3(400,1110,180),P.eio(P.k(t,89.16,.4)));if(t>=90.75)p=V3(400,1110,180).lerp(V3(660,1110,180),P.eio(P.k(t,90.75,.4)));m2.position.copy(p);m2.rotation.set(.3,.3*Math.sin(t*1.5),0);m2.scale.setScalar(Math.max(.001,P.eb(P.k(t,86.6,.3))))}}""")

# ───────── 1:32 · Y todo esto llega justo antes de que Anthropic pueda salir a la bolsa. Podría ser la próxima semana  (tablero, gráfica, campana y calendario)
S0 = 92.4; A = K.at(S0)
f1 = (titular(['Antes de salir', 'a la *bolsa*'], A, 93.38, x=96.9, top=TOP, size=130, seed=23)
      + recorte(80, 1300, 500, 120, caja('Anthropic', 90, CEN), A, W('Antropic', 94.45), rot=-2, seed=49, pad='16px 8px', cls='amarillo')
      + sello(650, 1300, 'IPO', A, W('salir', 95.38), size=110, rot=-6)
      + mano(110, 1470, 'vender acciones al público', A, W('bolsa.', 95.95), size=62))
f2 = (titular(['¿La próxima', '*semana*?'], A, 97.01, top=TOP, size=140, seed=24)
      + sello(80, 1300, 'Podría ser', A, W('Podría', 97.01), size=110, rot=-5)
      + mano(110, 1460, 'según CNBC · Anthropic no comentó', A, W('semana.', 98.41), size=56)
      + recorte(80, 1560, 680, 100, caja('Fecha sin confirmar', 70, CEN), A, 98.9, rot=-1.5, seed=50, pad='14px 8px'))
S(93.4, 'sube', 2.4)
for i in range(3):
    S(95.95 + i * .2, 'moneda')
S(95.95, 'golpe'); S(97.85, 'carta'); S(98.0, 'lapiz', .3)
escena('e12-bolsa', S0, 99.7, fase(f1, A, sale=96.9) + fase(f2, A, entra=96.95), seed=13, entra='cae',
       cam=[[92.4, 540, 960, 40, 540, 940], [92.6, 540, 880, 34, 540, 860, 1.0], [93.6, 320, 1060, 32, 420, 990, 2.2], [95.8, 760, 1000, 34, 760, 960, .5], [96.9, 540, 960, 40, 540, 940, .5],
            [97.4, 540, 1000, 33, 540, 960, 1.2]], js3d=r"""
const c1=capa(980,640,'#e6dcc6',540,1000,.1,-.02);
const tb=TABLERO(900,110,[['ANTHROPIC','#ffd11a'],['▲ IPO','#3ce07a'],['BOLSA','#fbf8f1'],['▲','#3ce07a'],['¿PRÓXIMA SEMANA?','#ff6a5a']]);P.at(tb,540,720,P.u(160));scene.add(tb);
const ax=[bx(12,420,12,'#171513',0,0,0),bx(600,12,12,'#171513',0,0,0)];P.at(ax[0],140,1030,P.u(80));P.at(ax[1],440,1240,P.u(80));ax.forEach(o=>scene.add(P.sombra(o)));
const PT=[[160,1200],[230,1150],[300,1170],[370,1080],[440,1100],[510,1000],[580,960],[660,870]].map(([x,y])=>V3(x,y,120));const L=PT.slice(1).map(()=>linea('#17a35a'));
const fl=mal(new T.ConeGeometry(P.u(26),P.u(56),12),'#17a35a');scene.add(P.sombra(fl));
const ve=PT.slice(1).map((p,i)=>{const g=new T.BoxGeometry(P.u(34),P.u(1),P.u(34));g.translate(0,P.u(.5),0);const m=new T.Mesh(g,pa(i===2?'#e3342a':'#17a35a'));m.castShadow=true;P.at(m,160+(i+1)*70,1235,P.u(70));scene.add(m);return [m,1235-(960-p.y*PX)-30]});
const so=bx(200,24,40,'#171513',0,0,0);P.at(so,860,820,P.u(160));scene.add(P.sombra(so));const cp=CAMPANA(110);P.at(cp,860,830,P.u(160));scene.add(cp);
const ca=CAL(250,[['NOV','16','¿la próxima?'],['NOV','9','lunes']]);P.at(ca,540,960,P.u(160));scene.add(ca);const ar=new T.Mesh(new T.TorusGeometry(P.u(200),P.u(10),8,48),pa('#e3342a'));scene.add(ar);
const qs=[0,1,2].map(()=>{const q=P.recorte(QM,90,'#e3342a',12);scene.add(q);return q});
golpe(95.95,.7);golpe(97.85,.5);
return t=>{const f1=t<97.4;entra(tb,t,92.5,.4);tb.userData.tx.offset.x=t*.06;tb.rotation.z=.01*Math.sin(t*1.5);
 ax.forEach(o=>{brota(o,t,93.1,.3);o.visible=o.visible&&f1;sal(o,t,96.9)});
 const u=P.k(t,93.4,2.4)*(PT.length-1),fv=t<96.95;L.forEach((f,i)=>{if(u>i&&fv){const a=PT[i],b=PT[i+1];f(a,a.clone().lerp(b,Math.min(1,u-i)))}else f(OCULTA,OCULTA.clone().setY(OCULTA.y-.01))});
 fl.visible=u>0&&fv;if(fl.visible){const i=Math.min(PT.length-2,Math.floor(u)),a=PT[i],b=PT[i+1],p=a.clone().lerp(b,Math.min(1,u-i));fl.position.copy(p);fl.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),b.clone().sub(a).normalize())}
 ve.forEach(([m,h],i)=>{const q=P.eb(P.k(t,93.5+i*.3,.3));m.visible=t>=93.5+i*.3&&f1;m.scale.y=Math.max(.001,h*q*.6+8*Math.sin(t*3+i));sal(m,t,96.9)});
 so.visible=t>=94.6&&f1;cp.visible=so.visible;if(cp.visible){cp.scale.setScalar(Math.max(.001,P.eb(P.k(t,94.6,.35))));const d=t-95.95;cp.rotation.z=d>0?.5*Math.sin(d*11)*Math.exp(-d*1.4):.03*Math.sin(t*2);sal(cp,t,96.9);sal(so,t,96.9)}
 entra(ca,t,97.0,.45);ca.rotation.y=.12*Math.sin(t*1.3);voltea(ca.userData.pags[1],t,97.85);ar.visible=t>=98.0;if(ar.visible){const q=P.eo(P.k(t,98.0,.35));ar.position.set(0,P.u(960-940),P.u(300));ar.scale.set(Math.max(.001,q),Math.max(.001,q*1.15),1);ar.rotation.z=t*.4}
 qs.forEach((q,i)=>{q.visible=t>=98.3+i*.15;if(q.visible){const a=t*1.1+i*2.1;q.scale.setScalar(Math.max(.001,P.eb(P.k(t,98.3+i*.15,.3))));q.position.set(3.6*Math.cos(a),P.u(960-940)+2.6*Math.sin(a),2.6+i*.4);q.rotation.y=t*2+i}})}""")

# ───────── 1:40 · Así que sí: es más barato y más rápido, pero úsalo solamente cuando Opus ya no pueda  (vuelven las etiquetas, el velocímetro y los bloques)
S0 = 99.7; A = K.at(S0)
b = (titular(['Así que ' + rx('salta', '*sí*', A, 100.25)], A, 99.74, top=TOP, size=170, seed=25)
     + recorte(60, 1280, 440, 120, caja('Más barato', 84, CEN), A, W('barato', 101.09), rot=-2, seed=51, pad='16px 8px', cls='amarillo')
     + palomita(390, 1165, 90, A, 101.4)
     + recorte(540, 1280, 420, 120, caja('Más rápido', 84, CEN), A, W('rápido,', 101.94), rot=2, seed=52, pad='16px 8px', cls='amarillo')
     + palomita(870, 1165, 90, A, 102.25)
     + recorte(60, 1440, 960, 120, caja('Úsalo solo cuando…', 92, CEN), A, W('úsalo', 102.91), rot=-1, seed=53, pad='14px 8px')
     + sello(140, 1590, 'Opus ya no pueda', A, W('Opus', 104.7), size=86, rot=-4))
S(101.1, 'pop'); S(101.95, 'sube', .5); S(105.0, 'golpe')
escena('e13-resumen', S0, 106.1, b, fondo='cuad', seed=14, entra='rasga',
       cam=[[99.7, 540, 960, 40, 540, 940], [99.8, 330, 960, 34, 330, 880, 1.0], [101.8, 760, 960, 34, 760, 900, .6], [102.8, 540, 1000, 37, 540, 950, 1.0], [104.6, 540, 1000, 36, 540, 950, .4],
            [105.3, 540, 980, 40, 540, 940, .6]], js3d=r"""
const c1=capa(1000,560,'#fbf8f1',540,900,.1,.02);
const t8=TAG(220,290,'ENTRADA','$8','#17a35a','#fff',90);P.at(t8,190,640,P.u(220));scene.add(t8);const t40=TAG(220,290,'SALIDA','$40','#17a35a','#fff',90);P.at(t40,430,660,P.u(220));scene.add(t40);
const ve=VELOC(170);P.at(ve,800,880,P.u(150));scene.add(ve);
const op=BLOQUE(380,200,230,'#2457e6','OPUS','#fff','5.5');P.at(op,540,1070,P.u(115));op.rotation.set(.35,-.12,0);scene.add(op);
const fb=BLOQUE(330,190,210,'#e3342a','FABLE','#fff','5.2');scene.add(fb);golpe(105.0,.7);
return t=>{entra(t8,t,99.95,.4);entra(t40,t,100.15,.4);t8.rotation.z=.2*Math.sin(t*2.2);t40.rotation.z=-.2*Math.sin(t*2.0+1);
 entra(ve,t,100.4,.4);ve.userData.aguja(t<102.0?.2:.2+.75*P.eb(P.k(t,102.0,.5))+.015*Math.sin(t*29));ve.rotation.y=-.15+.08*Math.sin(t*1.2);
 entra(op,t,102.91,.4);const sq=t>=104.7,d=t-104.7;op.rotation.z=sq?.06*Math.sin(d*28)*Math.exp(-d*3):0;op.scale.y=op.scale.x*(sq&&t<105.0?.85:1);
 fb.visible=t>=104.75;const q=P.k(t,104.75,.25);fb.position.set(0,P.u(960-(1070-195)),P.u(115)+(1-q*q)*14);fb.rotation.set(.35,-.12+.15*Math.sin(t*1.2),0)}""")

# ───────── 1:46 · Nos vemos en un próximo Log (y «Sígueme» encima)
S0 = 106.1; A = K.at(S0)
b = titular(['Nos vemos', 'en el próximo', '*Log*'], A, 106.13, top=TOP, size=130, seed=26)
escena('e14-cierre', S0, FIN, b, seed=15, sigue=False, entra='voltea',
       cam=[[106.1, 540, 960, 40, 540, 940], [106.3, 430, 1260, 34, 450, 1200, 2.4]], js3d=r"""
const so=sol(240,16,'#ffd11a',290,1170,.2);const fb=BLOQUE(330,190,210,'#e3342a','FABLE','#fff','5.2');P.at(fb,290,1170,P.u(140));scene.add(fb);
const tg=TAG(200,260,'ENTRADA','$8','#17a35a','#fff');P.at(tg,300,1390,P.u(200));scene.add(tg);
return t=>{brota(so,t,106.3);so.rotation.z=t*.3;entra(fb,t,106.2,.4);fb.rotation.set(.3,-.3+.45*Math.sin(t*1.3),0);entra(tg,t,106.5,.4);tg.rotation.z=.2*Math.sin(t*2.4)}""")
SEG_INI = 106.5
S0 = SEG_INI; A = K.at(S0)
SEG = (K.nota(560, 960, '<div style="font-size:44px">Sígueme</div><div style="font-family:Archivo;font-weight:900;font-stretch:62%;font-size:84px;line-height:.9;text-transform:uppercase">El Log</div>'
              '<div style="font-size:40px;margin-top:6px">cada semana · Armando</div>', A, 106.6, rot=5, w=430, size=60)
       + sello(620, 1310, 'Seguir ✓', A, 107.5, size=60, rot=-4, color='var(--verde)'))
S(106.6, 'papel')
PIEZAS.append(('seguir', SEG_INI, FIN, K.page('', SEG, round(FIN - SEG_INI, 2), S0=SEG_INI, transparente=True)))

# ───────── cabecera de periódico + cintillo rojo (la cinta de El Log), encima de todo
CORRIDO = ['Fable 5.2: $8 de entrada y $40 de salida por millón de tokens', 'Hasta 30 % más rápido que Fable 5.1', 'Modo rápido: 2.5× más rápido, al doble de precio',
           'FrontierCode 2.0: Fable 5.2 49.1 % · Opus 5.5 45.5 % · Fable 5.1 32.4 %', 'Mythos 5.2: solo organizaciones verificadas', 'Salida a bolsa de Anthropic: podría ser la próxima semana (CNBC)']
CAPS = [(0.0, 'Fable 5.2'), (8.1, 'Salió hoy'), (14.75, 'Arriba de Opus'), (20.4, 'Ojo'), (25.2, 'Entrada'), (32.05, 'Tokens'), (36.0, 'Salida'), (41.2, 'Modo rápido'),
        (49.4, 'La prueba'), (64.85, '¿Cuál usar?'), (74.1, 'Mythos 5.2'), (80.25, 'Acceso'), (92.4, 'La bolsa'), (99.7, 'Resumen'), (106.1, 'Cierre')]
A = K.at(0)
CAPH = ''.join(f'<span class="cp" style="--d:{A(t)};{f"--x:{A(CAPS[i + 1][0])};" if i + 1 < len(CAPS) else ""}">{n}</span>' for i, (t, n) in enumerate(CAPS))
TICK = '<span>●</span>'.join(f'<span>{c}</span>' for c in CORRIDO)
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
CABE = (f'<div class="cab"><div class="mh"><div class="lg">El <i>Log</i></div><div class="ed"><b>Edición del día</b>N.º 17 · Fable 5.2, más barato</div></div>'
        f'<span class="ul">● Lanzamiento</span>{CAPH}<div class="tick"><div class="mv">{TICK}<span>●</span>{TICK}</div></div></div>')
PIEZAS.append(('cabecera', 0.0, FIN, K.page(CABE_CSS, CABE, FIN, S0=0.0, transparente=True)))

if __name__ == '__main__':
    lista, ovs, total = [], [], 0
    for pid, a, b_, html in PIEZAS:
        path = f'{WORK}/{pid}.html'
        open(path, 'w').write(html)
        d = round(min(b_, FIN) - a, 2)
        lista.append([path, d, f'{OUT}/{PRE}{pid}.webm', 3 if '<div id="p3">' in html else 2 if pid not in ('cabecera', 'seguir') else 1])
        ovs.append({'file': f'{REL}/{PRE}{pid}.webm', 'html': f'{REL}/_html/{pid}.html', 'start': a, 'end': round(min(b_, FIN), 2), 'trimIn': 0, 'scale': 1, 'position': 'center'})
        if pid != 'cabecera':
            total += len(re.findall(r'--d:', html))
    json.dump(lista, open(f'{OUT}/lista.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(sorted(sfx, key=lambda s: s['t']), open(f'{OUT}/efectos.json', 'w'), indent=0)
    print(f'{len(PIEZAS)} piezas · {total} elementos animados · {len(sfx)} efectos')
