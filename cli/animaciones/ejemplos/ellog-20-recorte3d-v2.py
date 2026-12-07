"""El Log #20 · Laravel ahora existe en Go y en Rust (beta), con el benchmark oficial de Laravel contra PHP.
Estilo Recorte 3D v2 (parte de ellog-19-recorte3d-v2.py): mesa 3D con cámara por sección, capas de papel con sombra, motas,
entradas alternadas y utilería de cartón propia (bloque Laravel, placa Go, engrane Rust, óvalo PHP, columnas de peticiones,
tanques de CPU, bichos, puertas de compilar/producción, estante de paquetes, cartel BETA con cinta, podio).
Escribe en el log/20/recorte-v2 con prefijo ellr20v2-. Tiempos = el log/20/voz/voz-editada.wav (98.28 s).
Cada pieza encadenada dura 0.1 s más que su tramo (+COLA) para quedar debajo de la siguiente.
Uso: python3 ejemplos/ellog-19-recorte3d-v2.py   (escribe HTML, lista.json, overlays.json y efectos.json; captura con capturar.ts --lote)
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import recorte as K

OUT = os.path.expanduser('~/Documents/Videos/el log/20/recorte-v2')
REL = 'el log/20/recorte-v2'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 99.1
TOP = 330
PRE = 'ellr20v2-'
PIEZAS, sfx = [], []
N, fase = K.N, K.fase


def S(t, tipo, dur=None):
    sfx.append({'t': round(t, 3), 'tipo': tipo, **({'dur': round(dur, 3)} if dur else {})})


def titular(lineas, A, t, x=None, **kw):
    k = sum(len(re.sub(r'<[^>]+>', ' ', l).split()) for l in lineas)
    for i in range(k):
        S(t + i * kw.get('step', .075), 'palabra')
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
        end += K.COLA + .1   # +0.1 s: queda debajo de la siguiente (el render suelta la capa en su último cuadro)
    cam = cam or [[start, 540, 960, 40, 540, 940]]
    cam = [[k[0], round(540 + (k[1] - 540) * .6), k[2], max(k[3], 36.5), round(540 + (k[4] - 540) * .5), k[5], *k[6:]] for k in cam]   # #20: encuadre más quieto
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


# cartón de esta semana: bloque Laravel, placa Go, engrane Rust, óvalo PHP, cubos de peticiones, tanques, bichos, puertas, estante, cinta BETA, podio
LIB3D = r"""
const T=THREE;const pa=(c,o)=>P.papel(c,o);const mal=(g,c,x=0,y=0,z=0)=>{const m=new T.Mesh(g,typeof c==='string'?pa(c):c);m.position.set(P.u(x),P.u(y),P.u(z));return m};
const bx=(w,h,d,c,x,y,z)=>mal(new T.BoxGeometry(P.u(w),P.u(h),P.u(d)),c,x,y,z);
const luz=(c,i=1.6)=>new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:i});
const entra=(o,t,t0,d=.5)=>{const q=P.eb(P.k(t,t0,d));o.visible=t>=t0;o.scale.setScalar(Math.max(.001,q));return q};
const brota=(o,t,t0,d=.3)=>{o.visible=t>=t0;if(o.visible)o.scale.setScalar(Math.max(.001,P.eb(P.k(t,t0,d))));return o.visible};
const equis=(l=150)=>{const G=new T.Group();G.add(bx(l,l*.2,l*.14,'#e3342a'),bx(l*.2,l,l*.14,'#e3342a'));G.rotation.z=.78;return P.sombra(G)};
const V3=(x,y,z=150)=>new T.Vector3(P.u(x-540),P.u(960-y),P.u(z));
const placa=(w,h,bg,s,fg,fs)=>{const tx=lienzo(w*2,h*2,(g,W,H)=>{g.fillStyle=bg;g.fillRect(0,0,W,H);g.font=`900 ${fs*2}px Archivo`;g.fontStretch='extra-condensed';g.fillStyle=fg;g.textAlign='center';g.fillText(s,W/2,H/2+fs*.7)});
 const m=new T.Mesh(new T.PlaneGeometry(P.u(w),P.u(h)),new T.MeshStandardMaterial({map:tx,roughness:.9,side:T.DoubleSide}));m.castShadow=true;return m};
const linea=(c='#171513')=>{const m=new T.Mesh(new T.CylinderGeometry(P.u(7),P.u(7),1,8),pa(c));scene.add(m);return (a,b)=>{const d=b.clone().sub(a);m.position.copy(a).add(b).multiplyScalar(.5);m.scale.y=Math.max(.001,d.length());m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.normalize())}};
const nada=()=>[V3(0,-900,0),V3(0,-901,0)];
const lap=(w,x,y,z,ry=-.3)=>{const l=P.laptop(w,'#d5d0c6','#2457e6');P.at(l,x,y,P.u(z));l.rotation.set(.42,ry,0);l.userData.tapa.rotation.x=-.25;scene.add(l);return l};
const pant=(l,c)=>{l.userData.pantalla.material.color.set(c);l.userData.pantalla.material.emissive.set(c)};
const GOC='#00add8',RUC='#b7410e',LAC='#ff2d20',PHC='#777bb4';
// bloque Laravel (rojo) con su nombre
const LARA=(w=260)=>{const G=new T.Group();G.add(bx(w,w*.6,w*.26,LAC,0,0,0));const p=placa(w*.9,w*.3,LAC,'LARAVEL','#fff',w*.2);p.position.z=P.u(w*.131);G.add(p);return P.sombra(G)};
// placa Go: tablilla cian con «GO» y tres rayas de velocidad
const GOB=(w=200)=>{const G=new T.Group();G.add(bx(w,w*.5,w*.14,GOC,0,0,0));const p=placa(w*.8,w*.42,GOC,'GO','#fff',w*.34);p.position.z=P.u(w*.071);G.add(p);
 for(let i=0;i<3;i++)G.add(bx(w*(.3-.07*i),w*.05,w*.05,GOC,-w*(.68+.05*i),w*(.13-.13*i),0));return P.sombra(G)};
// engrane Rust (óxido) con la «R» al centro; userData.g = el engrane que gira
const RUSTG=(r=110)=>{const s=new T.Shape(),n=12,R0=P.u(r);for(let i=0;i<n*4;i++){const a=i/(n*4)*Math.PI*2,R=R0*((i%4<2)?1:.8);i?s.lineTo(Math.cos(a)*R,Math.sin(a)*R):s.moveTo(R,0)}s.closePath();
 const g=new T.ExtrudeGeometry(s,{depth:P.u(r*.2),bevelEnabled:false});g.translate(0,0,-P.u(r*.1));const ge=new T.Mesh(g,pa(RUC));
 const G=new T.Group();G.add(ge);const c=mal(new T.CylinderGeometry(P.u(r*.52),P.u(r*.52),P.u(r*.26),32),'#171513');c.rotation.x=Math.PI/2;G.add(c);
 const p=placa(r*.66,r*.66,'#171513','R','#fbf8f1',r*.62);p.position.z=P.u(r*.135);G.add(p);G.userData.g=ge;return P.sombra(G)};
// óvalo PHP (morado) con «php»
const PHPB=(w=200)=>{const G=new T.Group();const e=mal(new T.CylinderGeometry(P.u(w*.5),P.u(w*.5),P.u(w*.12),40),PHC);e.rotation.x=Math.PI/2;e.scale.z=.56;G.add(e);
 const p=placa(w*.62,w*.3,PHC,'php','#fff',w*.24);p.position.z=P.u(w*.062);G.add(p);return P.sombra(G)};
// tanque de vidrio con nivel (userData.set(0..1))
const TANQ=(w=150,h=420,c='#e3342a')=>{const G=new T.Group();G.add(new T.Mesh(new T.CylinderGeometry(P.u(w/2),P.u(w/2),P.u(h),32,1,true),new T.MeshStandardMaterial({color:'#cfe6ff',transparent:true,opacity:.28,roughness:.1,side:T.DoubleSide})));
 const f=mal(new T.CylinderGeometry(P.u(w/2*.88),P.u(w/2*.88),P.u(h),32),c);f.castShadow=true;G.add(f);G.add(bx(w*1.12,h*.04,w*1.12,'#171513',0,-h*.52,0),bx(w*1.12,h*.025,w*1.12,'#171513',0,h*.51,0));
 G.userData.set=v=>{v=Math.max(.002,v);f.scale.y=v;f.position.y=P.u(-h/2+h*v/2)};G.userData.set(0);return G};
// bicho de papel (mira a +x); userData.L = patas
const BICHO=(s=60,c='#e3342a')=>{const G=new T.Group();const b=mal(new T.SphereGeometry(P.u(s*.5),18,12),c);b.scale.set(1,.7,.55);G.add(b);G.add(mal(new T.SphereGeometry(P.u(s*.24),14,10),'#171513',s*.55,0,0));
 G.add(bx(s*.05,s*.62,s*.05,'#171513',s*.1,0,s*.26));const L=[];for(let i=0;i<6;i++){const l=bx(s*.08,s*.5,s*.06,'#171513',(i%3-1)*s*.3,(i<3?1:-1)*s*.38,0);G.add(l);L.push(l)}G.userData.L=L;return P.sombra(G)};
// marco de puerta con letrero
const PUERTA=(w,h,s,bg)=>{const G=new T.Group();G.add(bx(w*.09,h,w*.1,'#171513',-w/2,0,0),bx(w*.09,h,w*.1,'#171513',w/2,0,0),bx(w*1.1,h*.05,w*.12,'#171513',0,h/2,0));
 const p=placa(w*1.1,h*.2,bg,s,'#fff',h*.12);p.position.set(0,P.u(h/2+h*.13),0);G.add(p);return P.sombra(G)};
const ESTANTE=(w=760,h=400,n=3)=>{const G=new T.Group();G.add(bx(24,h+18,150,'#8a5a32',-w/2,0,0),bx(24,h+18,150,'#8a5a32',w/2,0,0));for(let i=0;i<=n;i++)G.add(bx(w+24,18,160,'#a06a3c',0,-h/2+i*h/n,0));return P.sombra(G)};
const ESCALERA=(n=5,s=70,r=84)=>{const G=new T.Group();for(let i=0;i<n;i++)G.add(bx(s,r*(i+1),s*1.6,i%2?'#c9a26b':'#d8b67f',i*s+s/2,r*(i+1)/2,0));return P.sombra(G)};
const RELOJA=(h=220)=>{const G=new T.Group();G.add(bx(h*.72,h*.06,h*.72,'#8a5a32',0,h*.5,0),bx(h*.72,h*.06,h*.72,'#8a5a32',0,-h*.5,0));
 const vm=new T.MeshStandardMaterial({color:'#cfe6ff',transparent:true,opacity:.3,roughness:.1});const c1=new T.Mesh(new T.ConeGeometry(P.u(h*.3),P.u(h*.47),24,1,true),vm);c1.position.y=P.u(h*.235);c1.rotation.x=Math.PI;
 const c2=new T.Mesh(new T.ConeGeometry(P.u(h*.3),P.u(h*.47),24,1,true),vm);c2.position.y=-P.u(h*.235);G.add(c1,c2);
 const a1=mal(new T.ConeGeometry(P.u(h*.26),P.u(h*.4),24),'#e0b25a',0,h*.2,0);a1.rotation.x=Math.PI;const a2=mal(new T.ConeGeometry(P.u(h*.26),P.u(h*.4),24),'#e0b25a',0,-h*.27,0);G.add(a1,a2);G.userData.a1=a1;G.userData.a2=a2;return P.sombra(G)};
const CAL=(n,w=260)=>rotulo(w,w*1.15,(g,W,H)=>{g.fillStyle='#fbf8f1';g.fillRect(0,0,W,H);g.fillStyle='#e3342a';g.fillRect(0,0,W,H*.26);txt(g,'DIC',W/2,H*.19,`900 ${W*.2}px Archivo`,'#fff','center');
 txt(g,String(n),W/2,H*.88,`900 ${W*.62}px Archivo`,'#171513','center');g.fillStyle='#171513';for(let i=0;i<2;i++){g.beginPath();g.arc(W*(.3+.4*i),H*.05,W*.03,0,7);g.fill()}});
const CINTA=(l=1000,h=70)=>{const tx=lienzo(l*2,h*2,(g,W,H)=>{g.fillStyle='#ffd11a';g.fillRect(0,0,W,H);g.fillStyle='#171513';for(let x=-H;x<W+H;x+=H*1.4){g.beginPath();g.moveTo(x,0);g.lineTo(x+H*.6,0);g.lineTo(x-H*.1,H);g.lineTo(x-H*.7,H);g.fill()}
  for(let k=0;k<4;k++){const cx=W*(k+.5)/4;g.fillStyle='#ffd11a';g.fillRect(cx-H*1.5,H*.12,H*3,H*.76);txt(g,'BETA',cx,H*.76,`900 ${H*.72}px Archivo`,'#171513','center')}});
 const m=new T.Mesh(new T.PlaneGeometry(P.u(l),P.u(h)),new T.MeshStandardMaterial({map:tx,roughness:.9,side:T.DoubleSide}));m.castShadow=true;return m};
"""




# v2: mesa 3D, cámara con claves, capas de papel, motas, rótulos y utilería (igual que la plantilla v2)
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


GO, RU, LA, PH = '#00add8', '#b7410e', '#ff2d20', '#777bb4'


def cj(txt, size, color=None, extra=''):
    return caja(txt, size, 'text-align:center;white-space:nowrap;' + (f'color:{color};' if color else '') + extra)


# ───────── 0:00 · Laravel ahora existe en Go y en Rust; en las mismas pruebas aguantaron 13 y 18 veces más tráfico que el de PHP
S0 = 0.0; A = K.at(S0)
f1 = (titular(['Laravel ahora', 'existe en *Go*', 'y en *Rust*'], A, .15, x=2.95, top=TOP, size=128, seed=1, step=.28)
      + K.logo('laravel', 800, 1360, 170, A, .45, rot=6)
      + K.subraya(90, 720, 560, A, 2.3))
f2 = (mano(90, TOP, 'en las mismas pruebas…', A, 3.1, size=66)
      + titular(['Más *tráfico*'], A, 5.6, top=TOP + 100, size=150, seed=2, step=.15)
      + numero(110, 1400, N([(0, 0), (7.54, 1, .2)], suf='×'), A, 7.54, size=170, color=PH)
      + numero(415, 1400, N([(0, 0), (4.32, 13, .5)], suf='×'), A, 4.32, size=170, color=GO)
      + numero(760, 1400, N([(0, 0), (4.84, 18, .5)], suf='×'), A, 4.84, size=170, color=RU)
      + mano(60, 1010, 'que el de PHP', A, 6.75, size=68))
S(.15, 'aviso'); S(1.59, 'pop'); S(1.96, 'pop'); S(4.32, 'sube', .9); S(4.84, 'sube', 1.1); S(7.54, 'clunk')
for i in range(0, 13, 3):
    S(4.32 + i * .07, 'blip')
for i in range(0, 18, 3):
    S(4.84 + i * .06, 'blip')
escena('e00-gancho', S0, 8.35, fase(f1, A, sale=2.95) + fase(f2, A, entra=3.0), entra=False, seed=1,
       cam=[[0, 540, 960, 40, 540, 940], [.2, 540, 1000, 34, 540, 960, 1.6], [3.0, 540, 940, 38, 540, 920, 1.0], [4.3, 640, 960, 35, 620, 930, 2.6]], js3d=r"""
const c1=capa(900,560,'#e6dcc6',540,940,.1,-.03);
const la=LARA(300);P.at(la,540,900,P.u(220));scene.add(la);
const go=GOB(120);scene.add(go);const ru=RUSTG(48);scene.add(ru);const ph=PHPB(130);P.at(ph,200,1245,P.u(170));scene.add(ph);
const l1=linea(GOC),l2=linea(RUC);
const CU=(n,x,c,t0,dt)=>[...Array(n)].map((_,i)=>{const o=bx(30,30,30,c,0,0,0);P.sombra(o);P.at(o,x,1172-i*32,P.u(140));scene.add(o);return [o,t0+i*dt]});
const C=[...CU(1,200,PHC,7.54,0),...CU(13,540,GOC,4.32,.07),...CU(18,880,RUC,4.84,.06)];
golpe(4.32,.4);golpe(4.84,.5);golpe(7.54,.3);
return t=>{c1.visible=t<3.5;sal(c1,t,2.95);entra(la,t,.2,.5);la.rotation.y=.3*Math.sin(t*1.2);sal(la,t,2.95);
 const m=P.eio(P.k(t,3.0,.9));
 go.visible=t>=1.59;if(go.visible){const q=P.eb(P.k(t,1.59,.4));go.position.lerpVectors(V3(290,1120,260),V3(540,1245,170),m);go.scale.setScalar(Math.max(.001,q*(1.9-.9*m)));go.rotation.y=.3*Math.sin(t*1.6)*(1-m)}
 ru.visible=t>=1.96;if(ru.visible){const q=P.eb(P.k(t,1.96,.4));ru.position.lerpVectors(V3(800,1120,260),V3(880,1245,170),m);ru.scale.setScalar(Math.max(.001,q*(1.9-.9*m)));ru.userData.g.rotation.z=-t*1.5}
 const a=V3(540,960,220);if(t>=1.59&&t<2.95)l1(a,a.clone().lerp(go.position,P.k(t,1.59,.3)));else l1(...nada());
 if(t>=1.96&&t<2.95)l2(a,a.clone().lerp(ru.position,P.k(t,1.96,.3)));else l2(...nada());
 brota(ph,t,7.54);
 C.forEach(([o,t0])=>{o.visible=t>=t0;if(o.visible){const q=P.k(t,t0,.18);o.position.z=P.u(140)+(1-q*q)*6;o.rotation.y=(1-q)*1.5}})}""")

# ───────── 0:08 · Si programas en Laravel, tu código en PHP no cambia. Y hoy mismo puedes probar cualquiera de los dos en un proyecto pequeño
S0 = 8.35; A = K.at(S0)
f1 = (mano(90, TOP, 'Si programas en Laravel…', A, 8.55, size=66)
      + titular(['Tu código', 'en *PHP*'], A, 10.1, x=11.9, top=TOP + 100, size=150, seed=3, step=.2)
      + ticket(90, 1230, 900, [("Route::get('/', fn () =>", 9.0, .5), ("    view('inicio'));", 9.6, .45)], A, rot=-1.5, size=46)
      + sello(140, 1450, 'No cambia', A, 10.95, size=120, rot=-4, color='var(--verde)'))
f2 = (titular(['Hoy *mismo*'], A, 12.03, top=TOP, size=170, seed=4, step=.1)
      + recorte(90, 1190, 520, 145, cj('Pruébalo', 96), A, 12.65, rot=-2, seed=21, pad='36px 8px', cls='amarillo')
      + recorte(90, 1360, 900, 120, cj('Cualquiera de los dos', 84), A, 13.04, rot=1.5, seed=22, pad='16px 8px')
      + mano(110, 1500, 'en un proyecto pequeño', A, 14.4, size=74)
      + K.subraya(130, 1600, 700, A, 15.0))
S(10.95, 'palomita'); S(13.04, 'pop'); S(13.3, 'pop'); S(14.46, 'abre'); S(14.75, 'cae'); S(14.9, 'cae')
escena('e01-codigo', S0, 15.85, fase(f1, A, sale=11.9) + fase(f2, A, entra=11.95), fondo='cuad', seed=2, entra='arriba',
       cam=[[8.35, 540, 960, 40, 540, 940], [8.5, 640, 1040, 34, 560, 960, 1.6], [11.9, 540, 960, 40, 540, 940, .5], [12.3, 540, 1000, 35, 540, 940, 2.4]], js3d=r"""
const c1=capa(860,480,'#cfe0f5',540,940,.1,.03);const l=lap(330,540,1030,120,-.2);const ck=CHECK(52);P.at(ck,760,860,P.u(330));scene.add(ck);
const bxp=P.caja(230,150,150,'#c9a26b');P.at(bxp,540,960,P.u(140));bxp.rotation.set(.45,-.35,0);scene.add(bxp);const pp=placa(220,56,'#171513','PEQUEÑO','#fff',40);P.at(pp,540,1090,P.u(240));scene.add(pp);
const go=GOB(150);scene.add(go);const ru=RUSTG(60);scene.add(ru);
const hop=(o,t,t0,x0,x1,tin)=>{o.visible=t>=t0;if(!o.visible)return;const q=P.eb(P.k(t,t0,.4)),u=P.eio(P.k(t,tin,.6));o.scale.setScalar(Math.max(.001,q*(1-.45*u)));
 o.position.set(P.u(x0+(x1-x0)*u-540),P.u(960-(820-90*Math.sin(u*Math.PI)+50*u))+.2*Math.sin(t*2.2)*(1-u),P.u(300-40*u))};
return t=>{const f1=t<12.4;c1.visible=f1;sal(c1,t,11.9);entra(l,t,8.5,.4);pant(l,t>=10.95?'#17a35a':LAC);sal(l,t,11.9);l.visible=l.visible&&f1;
 brota(ck,t,11.08);ck.rotation.y=.5*Math.sin(t*2.4);sal(ck,t,11.9);ck.visible=ck.visible&&f1;
 entra(bxp,t,14.46,.4);brota(pp,t,14.98);
 hop(go,t,13.04,270,470,14.7);hop(ru,t,13.3,810,610,14.85);ru.userData.g.rotation.z=-t*1.4;go.rotation.y=.3*Math.sin(t*1.5)}""")

# ───────── 0:16 · Laravel Rust salió en beta el 1 de diciembre y un día después, el 2, salió Laravel Go. Los dos son gratis y de código abierto
S0 = 15.85; A = K.at(S0)
b = (titular(['Salieron', 'en *beta*'], A, 16.9, top=TOP, size=160, seed=5, step=.35)
     + recorte(60, 1190, 460, 110, cj('Laravel Rust', 72, RU), A, 16.27, rot=-2, seed=23, pad='16px 8px')
     + recorte(560, 1190, 460, 110, cj('Laravel Go', 72, GO), A, 21.51, rot=2, seed=24, pad='16px 8px')
     + mano(330, 1325, 'un día después →', A, 19.24, size=64)
     + K.flecha(520, 1245, 570, 1245, A, 19.5)
     + sello(90, 1425, 'Gratis', A, 22.88, size=92, rot=-5, color='var(--verde)')
     + sello(330, 1545, 'Código abierto', A, 23.5, size=70, rot=3))
S(17.61, 'pop'); S(18.06, 'hoja'); S(20.24, 'hoja'); S(21.96, 'pop'); S(22.95, 'palomita'); S(23.1, 'palomita')
escena('e02-beta', S0, 24.9, b, seed=3, entra='cae',
       cam=[[15.85, 540, 960, 40, 540, 940], [16.0, 380, 980, 34, 420, 940, 1.8], [20.0, 700, 980, 34, 640, 940, 1.4], [22.6, 540, 1080, 36, 540, 990, 1.6]], js3d=r"""
const c1=capa(900,520,'#e9dfc8',540,950,.1,-.02);
const k1=CAL(1,250),k2=CAL(2,250);P.at(k1,290,900,.35);P.at(k2,790,900,.35);k1.rotation.z=-.05;k2.rotation.z=.05;scene.add(k1,k2);
const ru=RUSTG(66);scene.add(ru);const go=GOB(170);scene.add(go);
const b1=placa(150,50,'#ffd11a','BETA','#171513',38),b2=placa(150,50,'#ffd11a','BETA','#171513',38);P.at(b1,380,760,P.u(220));P.at(b2,880,760,P.u(220));b1.rotation.z=.2;b2.rotation.z=.2;scene.add(b1,b2);
const ln=linea('#171513');const x1=CHECK(44),x2=CHECK(44);P.at(x1,170,1080,P.u(300));P.at(x2,670,1080,P.u(300));scene.add(x1,x2);
return t=>{ru.visible=t>=16.27;if(ru.visible){const q=P.eb(P.k(t,16.27,.45)),u=P.eio(P.k(t,17.9,.6));ru.scale.setScalar(Math.max(.001,q));ru.position.set(P.u(540-120*u-540),P.u(960-(900+150*u)),P.u(260+60*Math.sin(u*Math.PI)));ru.userData.g.rotation.z=-t*1.4}
 brota(k1,t,18.06,.4);brota(k2,t,20.24,.4);k1.rotation.y=.15*Math.sin(t*1.1);k2.rotation.y=-.15*Math.sin(t*1.1);
 go.visible=t>=21.51;if(go.visible){go.scale.setScalar(Math.max(.001,P.eb(P.k(t,21.51,.45))));go.position.set(P.u(905-540),P.u(960-1060),P.u(280));go.rotation.y=.3*Math.sin(t*1.5)}
 brota(b1,t,17.61);brota(b2,t,21.96);
 if(t>=19.24){const a=V3(430,800,220),b=V3(650,800,220);ln(a,a.clone().lerp(b,P.k(t,19.24,.4)))}else ln(...nada());
 brota(x1,t,22.88);brota(x2,t,23.05);x1.rotation.y=.5*Math.sin(t*2.4);x2.rotation.y=.5*Math.cos(t*2.4)}""")

# ───────── 0:25 · En la prueba de Laravel, con tráfico normal, los tres respondieron casi igual de rápido. La diferencia es en cuánto servidor gastan
S0 = 24.9; A = K.at(S0)
f1 = (mano(90, TOP, 'En la prueba de Laravel…', A, 25.5, size=64)
      + titular(['Con tráfico', '*normal*'], A, 26.66, x=30.45, top=TOP + 100, size=140, seed=6, step=.33)
      + mano(110, 1225, 'los tres respondieron…', A, 27.83, size=60)
      + recorte(70, 1330, 940, 140, cj('Casi igual de rápido', 96), A, 29.0, rot=-1.5, seed=25, pad='18px 8px', cls='amarillo'))
f2 = (titular(['La *diferencia*'], A, 30.6, top=TOP, size=140, seed=7, step=.12)
      + recorte(70, 1330, 940, 140, cj('Cuánto servidor gastan', 90), A, 31.44, rot=1.5, seed=26, pad='20px 8px')
      + K.subraya(250, 1500, 560, A, 32.64))
for i in range(6):
    S(27.9 + i * .3, 'tic')
S(29.65, 'palomita'); S(31.44, 'pop'); S(31.56, 'pop'); S(31.68, 'pop'); S(32.0, 'error')
escena('e03-prueba', S0, 33.55, fase(f1, A, sale=30.45) + fase(f2, A, entra=30.5), seed=4, entra='voltea',
       cam=[[24.9, 540, 960, 40, 540, 940], [25.1, 420, 1000, 34, 500, 940, 1.8], [27.8, 700, 940, 35, 640, 920, 2.0], [30.4, 540, 960, 40, 540, 940, .5], [30.8, 540, 1040, 35, 540, 980, 2.2]], js3d=r"""
const L=[760,920,1080].map((y,i)=>capa(880,120,i%2?'#efe5cf':'#e6dcc6',540,y,.1,0));
const me=placa(420,80,'#171513','META','#fff',56);P.at(me,925,920,P.u(30));me.rotation.z=Math.PI/2;scene.add(me);
const ph=PHPB(110),go=GOB(130),ru=RUSTG(46);scene.add(ph,go,ru);const R=[[ph,760,0],[go,920,.05],[ru,1080,.1]];
const X3=[230,540,850];const SV=X3.map(x=>{const s=MINI(190,false);P.at(s,x,1030,P.u(150));s.rotation.set(.5,0,0);scene.add(s);return s});
const T3=[PHPB(100),GOB(110),RUSTG(40)];T3.forEach((o,i)=>{P.at(o,X3[i],880,P.u(260));scene.add(o)});
const hl=new T.PointLight('#ff3a1a',0,10,1);P.at(hl,230,960,P.u(400));scene.add(hl);golpe(32.0,.5);
return t=>{const f1=t<30.95;L.forEach(c=>{c.visible=f1;sal(c,t,30.45)});me.visible=f1&&t>=25.6;sal(me,t,30.45);
 R.forEach(([o,y,d],i)=>{const t0=25.6+i*.15;o.visible=f1&&t>=t0;if(!o.visible)return;o.scale.setScalar(Math.max(.001,P.eb(P.k(t,t0,.35))));const u=P.eio(P.k(t,27.83+d,1.8));
  o.position.set(P.u(170+690*u-540),P.u(960-y)+(u>0&&u<1?Math.abs(Math.sin(t*9+i))*.25:0),P.u(160));o.rotation.z=0;P.barre(o,t,30.45)});
 ru.userData.g.rotation.z=-t*3;
 SV.forEach((s,i)=>{entra(s,t,31.44+i*.12,.4);const hot=i===0&&t>=32.0;ledC(s,hot&&Math.sin(t*12)>0?'#e3342a':'#3ce07a');s.position.x=P.u(X3[i]-540)+(hot?.06*Math.sin(t*50):0)});
 T3.forEach((o,i)=>{brota(o,t,31.6+i*.12);if(o.userData.g)o.userData.g.rotation.z=-t*1.5;else o.rotation.y=.3*Math.sin(t*1.5+i)});hl.intensity=t>=32.0?14*(.6+.4*Math.sin(t*6)):0}""")

# ───────── 0:34 · PHP usó casi la mitad del procesador, Go el 7 % y Rust solamente el 4 %
S0 = 33.55; A = K.at(S0)
b = (titular(['PHP usó', 'casi la *mitad*'], A, 33.89, top=TOP, size=130, seed=8, step=.2)
     + mano(560, 650, 'del procesador', A, 35.4, size=62, rot=3)
     + numero(90, 1320, N([(0, 0), (34.6, 52, .9)], suf=' %'), A, 34.6, size=130, color=PH)
     + numero(440, 1320, N([(0, 0), (37.0, 7, .5)], suf=' %'), A, 36.69, size=130, color=GO)
     + numero(770, 1320, N([(0, 0), (39.29, 4, .5)], suf=' %'), A, 37.54, size=130, color=RU)
     + mano(560, 1500, '¡solamente!', A, 38.16, size=72)
     + palomita(880, 1480, 90, A, 39.5))
S(34.6, 'sube', .9); S(37.0, 'sube', .4); S(39.29, 'sube', .3); S(36.69, 'pop'); S(37.54, 'pop')
escena('e04-cpu', S0, 40.55, b, fondo='cuad', seed=5, entra='rasga',
       cam=[[33.55, 540, 960, 40, 540, 940], [33.7, 440, 980, 37, 500, 950, 1.6], [36.4, 560, 990, 37, 540, 950, 1.6], [38.9, 640, 990, 37, 580, 950, 1.2]], js3d=r"""
const c1=capa(940,560,'#e9dfc8',540,960,.1,.02);
const X3=[230,540,850],CL=[PHC,GOC,RUC],LV=[[34.6,.524,.9],[37.0,.072,.5],[39.29,.042,.5]];
const TQ=X3.map((x,i)=>{const q=TANQ(170,380,CL[i]);P.at(q,x,960,P.u(130));q.rotation.x=.18;scene.add(q);return q});
const mi=bx(200,8,200,'#171513',0,0,0);P.at(mi,230,960,P.u(130));scene.add(mi);
const BG=[PHPB(110),GOB(120),RUSTG(42)];BG.forEach((o,i)=>{P.at(o,X3[i],1195,P.u(260));scene.add(o)});const TB=[33.89,36.69,37.54];
golpe(34.83,.4);
return t=>{TQ.forEach((q,i)=>{entra(q,t,33.7+i*.12,.45);const [a,v,d]=LV[i];q.userData.set(v*P.eo(P.k(t,a,d)))});brota(mi,t,34.83);mi.rotation.x=.18;
 BG.forEach((o,i)=>{brota(o,t,TB[i]);if(o.userData.g)o.userData.g.rotation.z=-t*1.5;else o.rotation.y=.3*Math.sin(t*1.5+i)})}""")

# ───────── 0:41 · Go tiene tres ventajas: simple y fácil de aprender, compila muy rápido y es muy bueno cuando tu app espera muchas llamadas a otras APIs o a la IA
S0 = 40.55; A = K.at(S0)
b = (titular(['*Go*: tres', 'ventajas'], A, 40.89, top=TOP, size=150, seed=9, step=.25)
     + recorte(70, 1150, 860, 130, cj('1 · Simple y fácil de aprender', 66), A, 43.35, rot=-1.5, seed=27, pad='32px 8px')
     + recorte(70, 1300, 860, 130, cj('2 · Compila muy rápido', 80), A, 45.78, rot=1.2, seed=28, pad='26px 8px', cls='amarillo')
     + recorte(70, 1450, 860, 140, cj('3 · Muchas llamadas a APIs o IA', 64), A, 49.66, rot=-1, seed=29, pad='38px 8px')
     + palomita(945, 1175, 80, A, 44.5) + palomita(945, 1325, 80, A, 46.6) + palomita(945, 1475, 80, A, 52.3))
S(42.72, 'pop'); S(45.31, 'pop'); S(46.48, 'sube', .3); S(46.78, 'blip'); S(47.04, 'pop'); S(51.25, 'pop'); S(51.95, 'pop')
for i in range(10):
    S(49.66 + i * .1, 'blip')
escena('e05-go', S0, 52.85, b, seed=6, entra='voltea',
       cam=[[40.55, 540, 960, 40, 540, 940], [40.7, 420, 960, 34, 420, 900, 1.6], [43.2, 640, 960, 35, 600, 920, 1.6], [48.6, 640, 920, 35, 620, 900, 1.6]], js3d=r"""
const c1=capa(900,520,'#cfe0f5',540,890,.1,.03);const go=GOB(240);P.at(go,290,870,P.u(220));scene.add(go);
const D=[1,2,3].map(i=>{const d=placa(84,84,'#171513',String(i),'#fff',62);scene.add(d);return d});
const ab=placa(300,120,'#fbf8f1','A B C','#171513',90);P.at(ab,770,880,P.u(240));scene.add(ab);
const pb0=bx(380,50,30,'#fbf8f1',0,0,0);P.at(pb0,770,900,P.u(200));scene.add(P.sombra(pb0));const pb=bx(370,40,34,GOC,0,0,0);scene.add(pb);
const ra=sol(110,8,'#ffd11a',770,760,.3);
const api=new T.Group();api.add(bx(220,130,90,'#fbf8f1',0,0,0));const q1=placa(200,90,'#fbf8f1','API','#2457e6',72);q1.position.z=P.u(46);api.add(q1);P.at(api,800,740,P.u(180));scene.add(P.sombra(api));
const ia=new T.Group();ia.add(bx(220,130,90,'#171513',0,0,0));const q2=placa(200,90,'#171513','IA','#ffd11a',72);q2.position.z=P.u(46);ia.add(q2);P.at(ia,800,1020,P.u(180));scene.add(P.sombra(ia));
const PU=[...Array(10)].map(()=>{const o=bx(22,22,22,GOC,0,0,0);scene.add(o);return o});
return t=>{entra(go,t,40.7,.5);go.rotation.y=.25*Math.sin(t*1.3);const win=(a,b)=>t>=a&&t<b;
 D.forEach((d,i)=>{const a=[42.72,45.31,47.04][i],b=[45.31,47.04,99][i];d.visible=win(a,b);if(d.visible){d.scale.setScalar(Math.max(.001,P.eb(P.k(t,a,.3))));P.at(d,290,1010,P.u(300));d.rotation.z=.1*Math.sin(t*3)}});
 ab.visible=win(43.35,45.31);if(ab.visible){ab.scale.setScalar(Math.max(.001,P.eb(P.k(t,43.35,.35))));ab.rotation.y=.25*Math.sin(t*1.6)}
 pb0.visible=pb.visible=win(45.6,47.04);const q=Math.max(.001,P.eo(P.k(t,46.48,.3)));pb.scale.x=q;pb.position.set(P.u(770-540-185*(1-q)),P.u(960-900),P.u(205));
 ra.visible=win(46.78,47.04);ra.rotation.z=t*2;
 api.visible=t>=51.25;if(api.visible)api.scale.setScalar(Math.max(.001,P.eb(P.k(t,51.25,.35))));ia.visible=t>=51.95;if(ia.visible)ia.scale.setScalar(Math.max(.001,P.eb(P.k(t,51.95,.35))));
 PU.forEach((o,i)=>{const t0=49.66+i*.1;o.visible=t>=t0;if(!o.visible)return;const u=((t-t0)*.9)%1,tg=i%2?V3(800,1020,200):V3(800,740,200),a=V3(400,870,240),w=u<.5?u*2:2-u*2;
  o.position.lerpVectors(a,tg,w);o.rotation.set(t*3,t*2,0);o.material.color.set(u<.5?GOC:'#ffd11a')})}""")

# ───────── 0:53 · Lo malo, frente a Rust: algunos errores no los ves al compilar sino hasta que lo pruebas
S0 = 52.85; A = K.at(S0)
b = (titular(['Lo *malo*'], A, 53.13, top=TOP, size=180, seed=10, step=.1)
     + mano(110, 540, 'frente a Rust…', A, 54.13, size=64)
     + recorte(70, 1230, 660, 130, cj('Algunos errores', 80), A, 54.74, rot=-2, seed=30, pad='24px 8px', cls='amarillo')
     + ticket(90, 1400, 900, [('al compilar ...... ✓', 56.5, .4), ('al probar ........ ✗', 58.3, .4)], A, rot=-1.2, size=52)
     + K.circulo(735, 1560, 130, 90, A, 58.7))
for i in range(5):
    S(54.8 + i * .55, 'tic')
S(56.56, 'palomita'); S(58.34, 'error'); S(58.6, 'golpe')
escena('e06-go-malo', S0, 59.7, b, fondo='cuad', seed=7, entra='rasga',
       cam=[[52.85, 540, 960, 40, 540, 940], [53.0, 380, 1000, 34, 420, 960, 2.0], [56.4, 640, 1000, 34, 640, 960, 1.8]], js3d=r"""
const c1=capa(900,520,'#e6dcc6',540,960,.1,-.02);const pu=PUERTA(280,340,'COMPILAR',GOC);P.at(pu,430,940,P.u(120));scene.add(pu);
const l=lap(300,830,1040,120,-.3);const ck=CHECK(48);P.at(ck,600,760,P.u(330));scene.add(ck);
const B=[0,1,2].map(()=>{const b=BICHO(56);scene.add(b);return b});const bg=BICHO(120);P.at(bg,830,860,P.u(380));scene.add(bg);const x=equis(130);P.at(x,830,860,P.u(470));scene.add(x);
golpe(58.34,.7);
return t=>{entra(pu,t,53.3,.45);entra(l,t,53.5,.4);pant(l,t>=58.34&&Math.sin(t*12)>0?'#e3342a':GOC);
 B.forEach((b,i)=>{const t0=54.74+i*.25;b.visible=t>=t0&&t<58.4;if(!b.visible)return;const u=P.k(t,t0,3.3);b.position.set(P.u(110+700*u-540),P.u(960-(940+i*45))+.08*Math.sin(t*20+i),P.u(150));b.userData.L.forEach((q,j)=>q.rotation.z=.4*Math.sin(t*22+j))});
 brota(ck,t,56.56);ck.rotation.y=.5*Math.sin(t*2.4);
 bg.visible=t>=58.34;if(bg.visible){bg.scale.setScalar(Math.max(.001,P.eb(P.k(t,58.34,.35))));bg.rotation.z=.2*Math.sin(t*8);bg.userData.L.forEach((q,j)=>q.rotation.z=.4*Math.sin(t*22+j))}
 brota(x,t,58.6);x.rotation.z=.78+.1*Math.sin(t*6)}""")

# ───────── 1:00 · Rust es el que más tráfico aguanta y el que menos servidor gasta; su compilador atrapa muchos errores antes de subir tu aplicación
S0 = 59.7; A = K.at(S0)
f1 = (titular(['*Rust*'], A, 60.03, x=63.85, top=TOP, size=240, seed=11)
      + recorte(580, 370, 430, 145, cj('Más tráfico', 80), A, 60.95, rot=3, seed=31, pad='40px 8px', cls='amarillo')
      + K.subraya(600, 535, 380, A, 61.6)
      + recorte(70, 1300, 720, 130, cj('Menos servidor', 96), A, 62.49, rot=-2, seed=32, pad='14px 8px')
      + palomita(830, 1300, 110, A, 63.48))
f2 = (titular(['Su *compilador*'], A, 64.06, top=TOP, size=130, seed=12, step=.2)
      + sello(90, 1300, 'Atrapa errores', A, 65.12, size=100, rot=-5)
      + mano(110, 1470, 'antes de subir tu aplicación', A, 66.6, size=66))
for i in range(8):
    S(60.67 + i * .24, 'tic')
S(62.49, 'pop'); S(63.48, 'palomita'); S(64.1, 'abre')
for i in range(3):
    S(65.12 + i * .25, 'clunk')
escena('e07-rust', S0, 68.3, fase(f1, A, sale=63.85) + fase(f2, A, entra=63.9), seed=8, entra='arriba',
       cam=[[59.7, 540, 960, 40, 540, 940], [59.9, 380, 980, 34, 420, 940, 1.6], [62.3, 700, 1000, 35, 640, 960, 1.4], [63.9, 540, 960, 40, 540, 940, .5], [64.2, 560, 980, 35, 560, 940, 2.4]], js3d=r"""
const c1=capa(900,520,'#f0d9c8',540,940,.1,.03);
const ge=RUSTG(150);P.at(ge,320,900,P.u(200));scene.add(ge);
const Q=[...Array(16)].map(()=>{const o=bx(26,26,26,'#fbf8f1',0,0,0);scene.add(P.sombra(o));return o});
const sv=MINI(200,false);P.at(sv,790,1010,P.u(140));sv.rotation.x=.5;scene.add(sv);const tq=TANQ(90,220,RUC);P.at(tq,800,800,P.u(180));tq.rotation.x=.2;scene.add(tq);
const pu=PUERTA(260,320,'PRODUCCIÓN','#17a35a');P.at(pu,840,930,P.u(120));scene.add(pu);const lu=LUPA(100);scene.add(lu);
const B=[0,1,2].map(()=>{const b=BICHO(52);scene.add(b);return b});const X=[0,1,2].map(()=>{const x=equis(70);scene.add(x);return x});
golpe(65.12,.6);
return t=>{const f1=t<64.3,f2=t>=63.9;
 entra(ge,t,60.0,.5);ge.userData.g.rotation.z=-t*(t>=60.67&&t<63.9?4:1.2);sal(ge,t,63.85);ge.visible=ge.visible&&f1;
 Q.forEach((o,i)=>{const t0=60.67+i*.12,u=(t-t0)*.9;o.visible=f1&&t>=t0&&u<1;if(o.visible){o.position.lerpVectors(V3(40,820+(i%4)*50,200),V3(700,960,200),u);o.rotation.set(t*4,t*3,0)}});
 entra(sv,t,62.49,.4);sv.visible=sv.visible&&f1;sal(sv,t,63.85);entra(tq,t,62.8,.4);tq.userData.set(.042*P.eo(P.k(t,63.0,.5)));tq.visible=tq.visible&&f1;sal(tq,t,63.85);
 entra(pu,t,64.1,.45);pu.visible=pu.visible&&f2;lu.visible=f2&&t>=64.3;if(lu.visible){lu.scale.setScalar(Math.max(.001,P.eb(P.k(t,64.3,.4))));P.at(lu,580,900+30*Math.sin(t*2),P.u(380))}
 B.forEach((b,i)=>{const t0=64.3+i*.3,stop=65.12+i*.25;b.visible=f2&&t>=t0;if(!b.visible)return;const u=P.k(Math.min(t,stop),t0,1.2);let x=100+380*u,y=900+(i-1)*70;
  if(t>stop){const d=t-stop;y+=d*d*900}b.position.set(P.u(x-540),P.u(960-y),P.u(150));b.rotation.z=t>stop?(t-stop)*3:0;b.visible=y<1500;
  b.userData.L.forEach((q,j)=>q.rotation.z=t<stop?.4*Math.sin(t*22+j):.6);
  const xx=X[i];xx.visible=t>=stop&&t<stop+.6;if(xx.visible){P.at(xx,x,900+(i-1)*70,P.u(330));xx.scale.setScalar(Math.max(.001,P.eb(P.k(t,stop,.25))))}});
 X.forEach((xx,i)=>{if(t<65.12+i*.25)xx.visible=false})}""")

# ───────── 1:08 · Lo malo: es un poco difícil de aprender y compila lento
S0 = 68.3; A = K.at(S0)
b = (titular(['Lo *malo*'], A, 68.6, top=TOP, size=180, seed=13, step=.1)
     + recorte(70, 1240, 760, 130, cj('Difícil de aprender', 92), A, 69.18, rot=-2, seed=33, pad='16px 8px')
     + recorte(240, 1400, 700, 130, cj('Compila lento', 104), A, 70.59, rot=2, seed=34, pad='12px 8px', cls='amarillo')
     + K.circulo(775, 1465, 300, 130, A, 71.2))
for i in range(3):
    S(69.3 + i * .9, 'clunk')
S(70.59, 'pop'); S(70.9, 'tic'); S(71.5, 'tic')
escena('e08-rust-malo', S0, 72.3, b, seed=9, entra='cae',
       cam=[[68.3, 540, 960, 40, 540, 940], [68.5, 400, 1000, 35, 420, 960, 1.4], [70.4, 700, 960, 35, 680, 940, 1.2]], js3d=r"""
const c1=capa(900,520,'#e6dcc6',540,960,.1,.02);
const es=ESCALERA(5,70,84);P.at(es,180,1150,P.u(60));scene.add(es);const ru=RUSTG(44);scene.add(ru);
const rj=RELOJA(240);P.at(rj,810,880,P.u(200));scene.add(rj);
const pb0=bx(300,40,24,'#fbf8f1',0,0,0);P.at(pb0,810,1090,P.u(160));scene.add(P.sombra(pb0));const pb=bx(290,30,28,RUC,0,0,0);scene.add(pb);
return t=>{entra(es,t,68.8,.45);
 const p=Math.max(0,Math.min(4,(t-69.18)*1.1)),n=Math.floor(p),f=p-n;ru.visible=t>=68.9;ru.scale.setScalar(Math.max(.001,P.eb(P.k(t,68.9,.3))));
 ru.position.set(P.u(215+70*(n+f)-540),P.u(960-(1150-84*(n+1)-44-84*f-60*Math.sin(f*Math.PI))),P.u(140));ru.userData.g.rotation.z=-t*3;
 entra(rj,t,70.59,.45);rj.rotation.y=.3*Math.sin(t*1.2);const sa=P.k(t,70.59,8);rj.userData.a1.scale.setScalar(Math.max(.001,1-sa*.7));rj.userData.a2.scale.setScalar(Math.max(.001,.15+sa*.7));
 pb0.visible=pb.visible=t>=70.8;const q=.05+.15*P.k(t,70.8,1.6);pb.scale.x=q;pb.position.set(P.u(810-540-145*(1-q)),P.u(960-1090),P.u(165))}""")

# ───────── 1:12 · Y PHP no necesita compilar, es el más maduro y el que más paquetes tiene, pero es el que más servidor gasta
S0 = 72.3; A = K.at(S0)
b = (titular(['Y *PHP*'], A, 72.6, top=TOP, size=200, seed=14, step=.1)
     + K.logo('php', 760, TOP + 10, 190, A, 72.75, rot=6)
     + recorte(70, 1170, 940, 120, cj('No necesita compilar', 88), A, 73.15, rot=-1.5, seed=35, pad='16px 8px')
     + sello(90, 1300, 'El más maduro', A, 75.37, size=88, rot=-4, color='var(--verde)')
     + recorte(60, 1480, 500, 130, cj('Más paquetes', 80), A, 76.52, rot=2, seed=36, pad='22px 8px', cls='amarillo')
     + recorte(590, 1480, 430, 130, cj('Más servidor', 74, 'var(--rojo)'), A, 78.79, rot=-2, seed=37, pad='24px 8px'))
S(72.75, 'pop'); S(73.3, 'error'); S(78.79, 'error')
for i in range(0, 27, 3):
    S(76.52 + i * .045, 'pop')
escena('e09-php', S0, 79.75, b, fondo='cuad', seed=10, entra='voltea',
       cam=[[72.3, 540, 960, 40, 540, 940], [72.5, 440, 920, 36, 470, 900, 1.6], [76.2, 540, 980, 35, 540, 940, 1.6], [78.5, 680, 900, 36, 640, 880, 1.0]], js3d=r"""
const c1=capa(900,560,'#e2dcef',540,870,.1,-.02);const es=ESTANTE(760,400,3);P.at(es,540,870,P.u(90));scene.add(es);
const cp=placa(280,70,'#8a8f96','COMPILAR','#fff',46);P.at(cp,770,600,P.u(220));scene.add(cp);const x=equis(100);P.at(x,770,600,P.u(320));scene.add(x);
const C=['#e3342a','#2457e6','#17a35a','#ffd11a','#777bb4','#c9a26b'];const PK=[];
for(let r=0;r<3;r++)for(let i=0;i<9;i++){const b=P.caja(68,64,68,C[(r*9+i)%6],false);P.at(b,200+i*85,[1070,937,803][r]-9-32,P.u(170));b.rotation.set(.3,.2*((i%3)-1),0);scene.add(b);PK.push([b,76.52+(r*9+i)*.045])}
const sv=MINI(200,true);P.at(sv,780,600,P.u(200));sv.rotation.x=.5;scene.add(sv);const rl=new T.PointLight('#ff3a1a',0,10,1);P.at(rl,780,640,P.u(400));scene.add(rl);
const ph=PHPB(150);P.at(ph,300,600,P.u(240));scene.add(ph);
golpe(78.79,.6);
return t=>{entra(es,t,72.5,.5);entra(ph,t,72.7,.45);ph.rotation.y=.3*Math.sin(t*1.3);
 brota(cp,t,72.95);brota(x,t,73.3);cp.visible=cp.visible&&t<78.6;x.visible=x.visible&&t<78.6;x.rotation.z=.78+.08*Math.sin(t*6);
 PK.forEach(([b,t0])=>{b.visible=t>=t0;if(b.visible){const q=P.k(t,t0,.25);b.position.z=P.u(170)+(1-q*q)*6}});
 entra(sv,t,78.79,.4);sv.position.x=P.u(780-540)+(t>=78.79?.06*Math.sin(t*50):0);rl.intensity=t>=78.79?14*(.6+.4*Math.sin(t*6)):0}""")

# ───────── 1:20 · Y ojo: Go y Rust siguen en beta, así que todavía pueden cambiar
S0 = 79.75; A = K.at(S0)
b = (titular(['*Ojo*'], A, 80.0, top=TOP, size=260, seed=15)
     + mano(520, TOP + 70, 'Go y Rust…', A, 80.09, size=80, rot=3)
     + recorte(70, 1260, 940, 140, cj('Siguen en beta', 120), A, 81.28, rot=-1.5, seed=38, pad='6px 8px', cls='amarillo')
     + mano(150, 1460, 'todavía pueden cambiar', A, 82.3, size=76)
     + K.subraya(150, 1560, 700, A, 83.2))
S(80.0, 'aviso'); S(80.63, 'golpe'); S(80.75, 'papel'); S(80.85, 'papel'); S(82.98, 'sube', .7)
escena('e10-beta', S0, 84.6, b, fondo='negra', seed=11, entra='arriba',
       cam=[[79.75, 540, 960, 40, 540, 940], [79.9, 540, 1000, 33, 540, 960, 1.2], [82.6, 540, 960, 36, 540, 940, 1.6]], js3d=r"""
foco(540,920,6);const lo=capa(900,640,'#4a4642',540,950,.08,.02);
const t1=CINTA(1100,70),t2=CINTA(1100,70);P.at(t1,540,900,P.u(120));P.at(t2,540,900,P.u(130));t1.rotation.z=.32;t2.rotation.z=-.32;scene.add(t1,t2);
const ca=new T.Group();ca.add(bx(540,220,30,'#171513',0,0,-16));ca.add(placa(520,200,'#ffd11a','BETA','#171513',170));P.at(ca,540,900,P.u(240));scene.add(P.sombra(ca));
const go=GOB(170),ru=RUSTG(66);scene.add(go,ru);golpe(80.63,.7);
return t=>{brota(t1,t,80.75);brota(t2,t,80.85);
 ca.visible=t>=80.63;if(ca.visible){ca.scale.setScalar(Math.max(.001,P.eb(P.k(t,80.63,.45))));ca.rotation.z=.04*Math.sin(t*3);ca.rotation.y=.12*Math.sin(t*1.4)}
 const s=P.eio(P.k(t,82.98,.7));go.visible=t>=80.09;ru.visible=t>=80.33;
 go.position.set(P.u(250+560*s-540),P.u(960-(1110+35*Math.sin(s*Math.PI))),P.u(300));ru.position.set(P.u(830-560*s-540),P.u(960-(1110-35*Math.sin(s*Math.PI))),P.u(380));
 go.scale.setScalar(Math.max(.001,P.eb(P.k(t,80.09,.35))));ru.scale.setScalar(Math.max(.001,P.eb(P.k(t,80.33,.35))));go.rotation.y=s*6.283;ru.userData.g.rotation.z=-t*2}""")

# ───────── 1:25 · Para la mayoría de los proyectos PHP sigue alcanzando muy bien; si necesitas velocidad y algo fácil, Go; si necesitas lo máximo y que el compilador te cuide, Rust
S0 = 84.6; A = K.at(S0)
f1 = (titular(['Para la', '*mayoría*'], A, 84.91, x=88.95, top=TOP, size=150, seed=16, step=.11)
      + recorte(70, 1300, 940, 130, cj('PHP sigue alcanzando', 92, PH), A, 86.51, rot=-1.5, seed=39, pad='16px 8px')
      + mano(560, 1470, 'muy bien', A, 88.12, size=80)
      + palomita(890, 1460, 90, A, 88.39))
f2 = (titular(['¿Velocidad', 'y algo *fácil*?'], A, 89.6, x=91.95, top=TOP, size=140, seed=17, step=.25)
      + recorte(250, 1300, 580, 170, cj('→ Go', 150, GO), A, 91.18, rot=2, seed=40, pad='8px 8px', cls='amarillo'))
f3 = (titular(['¿Lo *máximo*?'], A, 92.86, top=TOP, size=150, seed=18, step=.15)
      + mano(90, 1230, 'y que el compilador te cuide', A, 94.0, size=64)
      + K.subraya(90, 1320, 780, A, 94.9)
      + recorte(250, 1360, 580, 170, cj('→ Rust', 150, RU), A, 95.46, rot=-2, seed=41, pad='8px 8px'))
for t_ in (86.51, 91.18, 95.46):
    S(t_ - .35, 'cae'); S(t_, 'golpe'); S(t_ + .3, 'palomita')
escena('e11-veredicto', S0, 95.9, fase(f1, A, sale=88.95) + fase(f2, A, entra=89.0, sale=91.95) + fase(f3, A, entra=92.0), seed=12, entra='rasga',
       cam=[[84.6, 540, 960, 40, 540, 940], [84.8, 330, 1000, 35, 340, 960, 1.6], [88.9, 560, 1000, 35, 560, 960, 1.6], [92.0, 780, 1000, 35, 740, 960, 1.6]], js3d=r"""
const c1=capa(980,420,'#e6dcc6',540,1080,.1,0);
const X3=[230,540,850],LB=['MAYORÍA','VELOCIDAD','LO MÁXIMO'],CL=[PHC,GOC,RUC];
const PD=X3.map((x,i)=>{const G=new T.Group();G.add(bx(250,170,170,'#fbf8f1',0,0,0));const p=placa(236,60,CL[i],LB[i],'#fff',40);p.position.z=P.u(86);G.add(p);P.at(G,x,1080,P.u(85));G.rotation.x=.25;scene.add(P.sombra(G));return G});
const BG=[PHPB(170),GOB(200),RUSTG(70)];BG.forEach(o=>scene.add(o));const TL=[86.51,91.18,95.46];
const CK=[CHECK(40),CHECK(40),CHECK(40)];CK.forEach(c=>scene.add(c));
TL.forEach(x=>golpe(x,.5));
return t=>{PD.forEach((g,i)=>{entra(g,t,85.2+i*.12,.4);g.position.z=P.u(85)+(t>=TL[i]?P.u(40)*Math.sin(P.k(t,TL[i],.4)*Math.PI):0)});
 BG.forEach((o,i)=>{const t0=TL[i]-.35;o.visible=t>=t0;if(!o.visible)return;const u=P.k(t,t0,.35);o.position.set(P.u(X3[i]-540),P.u(960-(930-(1-u*u)*600)),P.u(260));
  if(o.userData.g)o.userData.g.rotation.z=-t*1.5;else o.rotation.y=.25*Math.sin(t*1.4+i)});
 CK.forEach((c,i)=>{brota(c,t,TL[i]+.3);P.at(c,X3[i]+110,870,P.u(330));c.rotation.y=.5*Math.sin(t*2.4+i)})}""")

# ───────── 1:36 · Nos vemos en el próximo Log (y «Sígueme» encima)
S0 = 95.9; A = K.at(S0)
b = titular(['Nos vemos', 'en el próximo', '*Log*'], A, 96.12, top=TOP, size=130, seed=19, step=.3)
escena('e12-cierre', S0, FIN, b, seed=13, sigue=False, entra='cae',
       cam=[[95.9, 540, 960, 40, 540, 940], [96.1, 430, 1230, 34, 470, 1160, 2.4]], js3d=r"""
const so=sol(280,16,'#ffd11a',300,1260,.2);const ph=PHPB(150),go=GOB(170),ru=RUSTG(60);P.at(ph,230,1150,P.u(240));P.at(go,390,1300,P.u(260));P.at(ru,250,1440,P.u(260));scene.add(ph,go,ru);
return t=>{so.rotation.z=t*.3;brota(so,t,96.2);brota(ph,t,96.3);brota(go,t,96.45);brota(ru,t,96.6);ph.rotation.y=.35*Math.sin(t*1.4);go.rotation.y=.35*Math.sin(t*1.4+1);ru.userData.g.rotation.z=-t*1.5}""")
SEG_INI = 96.3
S0 = SEG_INI; A = K.at(S0)
SEG = (K.nota(560, 960, '<div style="font-size:44px">Sígueme</div><div style="font-family:Archivo;font-weight:900;font-stretch:62%;font-size:84px;line-height:.9;text-transform:uppercase">El Log</div>'
              '<div style="font-size:40px;margin-top:6px">cada semana · Armando</div>', A, 96.4, rot=5, w=430, size=60)
       + sello(620, 1310, 'Seguir ✓', A, 97.4, size=60, rot=-4, color='var(--verde)'))
S(96.4, 'papel'); S(97.4, 'sello')
PIEZAS.append(('seguir', SEG_INI, FIN, K.page('', SEG, round(FIN - SEG_INI, 2), S0=SEG_INI, transparente=True)))

# ───────── cabecera de periódico + cintillo rojo (la cinta de El Log), encima de todo
CORRIDO = ['Laravel ahora existe en Go y en Rust', 'Laravel Rust: beta desde el 1 de diciembre', 'Laravel Go: beta desde el 2 de diciembre',
           'Los dos son gratis y de código abierto', 'Ojo: siguen en beta y todavía pueden cambiar']
CAPS = [(0.0, 'Go y Rust'), (8.35, 'Tu código'), (15.85, 'Beta'), (24.9, 'La prueba'), (33.55, 'Procesador'), (40.55, 'Go'), (52.85, 'Lo malo de Go'),
        (59.7, 'Rust'), (68.3, 'Lo malo de Rust'), (72.3, 'PHP'), (79.75, 'Ojo'), (84.6, '¿Cuál elijo?'), (95.9, 'Cierre')]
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
CABE = (f'<div class="cab"><div class="mh"><div class="lg">El <i>Log</i></div><div class="ed"><b>Edición del día</b>N.º 18 · Laravel en Go y Rust</div></div>'
        f'<span class="ul">● Último</span>{CAPH}<div class="tick"><div class="mv">{TICK}<span>⚠</span>{TICK}</div></div></div>')
PIEZAS.append(('cabecera', 0.0, FIN, K.page(CABE_CSS, CABE, FIN, S0=0.0, transparente=True)))

if __name__ == '__main__':
    lista, ovs, total = [], [], 0
    for pid, a, b_, html in PIEZAS:
        path = f'{WORK}/{pid}.html'
        open(path, 'w').write(html)
        d = round(min(b_, FIN) - a, 2)
        lista.append([path, d, f'{OUT}/{PRE}{pid}.webm', 3 if '<div id="p3">' in html else 2 if pid not in ('cabecera', 'seguir') else 1])
        ovs.append({'file': f'{REL}/{PRE}{pid}.webm', 'html': f'{REL}/_html/{pid}.html', 'start': a, 'end': round(min(b_, FIN), 2), 'trimIn': 0, 'scale': 1, 'position': 'center'})
        if pid not in ('cabecera', 'alerta'):
            total += len(re.findall(r'--d:', html))
    json.dump(lista, open(f'{OUT}/lista.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(sorted(sfx, key=lambda s: s['t']), open(f'{OUT}/efectos.json', 'w'), indent=0)
    print(f'{len(PIEZAS)} piezas · {total} elementos animados · {len(sfx)} efectos')
