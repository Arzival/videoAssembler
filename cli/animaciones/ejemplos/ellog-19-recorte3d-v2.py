"""El Log #19 · AWS sube a GitHub un emulador para correr AWS en tu computadora (y LocalStack compite contra el dueño de la nube).
Estilo Recorte 3D v2 (parte de la plantilla ellog-16-recorte3d-v2.py): mesa 3D con cámara por sección, capas de papel con sombra,
motas, entradas alternadas (rasga/arriba/voltea/cae) y utilería de cartón propia (nube, placa aws, laptop, auto y conos,
flechas de Hacker News, caja de LocalStack, gente, bote de basura).
Escribe en el log/19/recorte-v2 con prefijo ellr19v2-. Tiempos = el log/19/voz/voz-editada.wav (106.36 s).
Cada pieza encadenada dura 0.1 s más que su tramo (+COLA) para quedar debajo de la siguiente.
Uso: python3 ejemplos/ellog-19-recorte3d-v2.py   (escribe HTML, lista.json, overlays.json y efectos.json; captura con capturar.ts --lote)
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import recorte as K

OUT = os.path.expanduser('~/Documents/Videos/el log/19/recorte-v2')
REL = 'el log/19/recorte-v2'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 107.2
TOP = 330
PRE = 'ellr19v2-'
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
        end += K.COLA + .1   # +0.1 s: queda debajo de la siguiente (el render suelta la capa en su último cuadro)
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


# cartón de esta semana: nube, laptop, logo AWS, auto, conos, flechas de Hacker News, caja de LocalStack, gente, bote de basura
LIB3D = r"""
const T=THREE;const pa=(c,o)=>P.papel(c,o);const mal=(g,c,x=0,y=0,z=0)=>{const m=new T.Mesh(g,typeof c==='string'?pa(c):c);m.position.set(P.u(x),P.u(y),P.u(z));return m};
const bx=(w,h,d,c,x,y,z)=>mal(new T.BoxGeometry(P.u(w),P.u(h),P.u(d)),c,x,y,z);
const luz=(c,i=1.6)=>new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:i});
const entra=(o,t,t0,d=.5)=>{const q=P.eb(P.k(t,t0,d));o.visible=t>=t0;o.scale.setScalar(Math.max(.001,q));return q};
const brota=(o,t,t0,d=.3)=>{o.visible=t>=t0;if(o.visible)o.scale.setScalar(Math.max(.001,P.eb(P.k(t,t0,d))));return o.visible};
const equis=(l=150)=>{const G=new T.Group();G.add(bx(l,l*.2,l*.14,'#e3342a'),bx(l*.2,l,l*.14,'#e3342a'));G.rotation.z=.78;return P.sombra(G)};
const V3=(x,y,z=150)=>new T.Vector3(P.u(x-540),P.u(960-y),P.u(z));
// nube de papel inflado (userData.mat para teñirla)
const NUBE=(w=420,c='#fbf8f1')=>{const G=new T.Group(),m=pa(c);for(const [x,y,r] of [[-.3,-.02,.25],[-.05,.12,.33],[.27,.0,.26],[-.15,-.1,.22],[.12,-.1,.24],[.42,-.1,.15],[-.44,-.1,.15]]){const s=new T.Mesh(new T.SphereGeometry(P.u(w*r),24,18),m);s.position.set(P.u(w*x),P.u(w*y),0);s.scale.z=.55;G.add(s)}
 G.userData.mat=m;return P.sombra(G)};
// placa «aws» (fondo azul marino, letras blancas y sonrisa naranja)
const AWSP=(w=260)=>{const h=w*.56;const tx=(()=>{const c=document.createElement('canvas');c.width=w*2;c.height=h*2;const g=c.getContext('2d');g.scale(2,2);g.fillStyle='#232f3e';g.beginPath();g.roundRect(0,0,w,h,w*.08);g.fill();
  g.fillStyle='#fff';g.font=`900 ${w*.36}px Archivo`;g.textAlign='center';g.fillText('aws',w/2,h*.56);g.strokeStyle='#ff9900';g.lineWidth=w*.045;g.lineCap='round';g.beginPath();g.moveTo(w*.24,h*.7);g.quadraticCurveTo(w*.5,h*.9,w*.76,h*.68);g.stroke();
  g.beginPath();g.moveTo(w*.7,h*.62);g.lineTo(w*.78,h*.67);g.lineTo(w*.72,h*.76);g.stroke();const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t})();
 const G=new T.Group();G.add(bx(w,h,16,'#1a2330',0,0,-9));const f=new T.Mesh(new T.PlaneGeometry(P.u(w),P.u(h)),new T.MeshStandardMaterial({map:tx,roughness:.8}));G.add(f);return P.sombra(G)};
const CARRO=(w=230,c='#e3342a')=>{const G=new T.Group();G.add(bx(w,w*.24,w*.5,c,0,0,0),bx(w*.52,w*.2,w*.44,'#fbf8f1',-w*.04,w*.22,0),bx(w*.5,w*.16,w*.46,luz('#9fd0ff',.25),-w*.04,w*.22,0));
 const R=[];for(const [x,z] of [[-.3,.27],[.3,.27],[-.3,-.27],[.3,-.27]]){const r=mal(new T.CylinderGeometry(P.u(w*.11),P.u(w*.11),P.u(w*.08),18),'#171513',w*x,-w*.12,w*z);r.rotation.x=Math.PI/2;G.add(r);R.push(r)}
 G.add(bx(w*.05,w*.06,w*.12,luz('#ffe08a',1.4),w*.5,0,w*.16),bx(w*.05,w*.06,w*.12,luz('#ffe08a',1.4),w*.5,0,-w*.16));G.userData.R=R;return P.sombra(G)};
const CONO=(h=110)=>{const G=new T.Group();G.add(mal(new T.ConeGeometry(P.u(h*.32),P.u(h),18),'#ff7a1a',0,h*.5,0),mal(new T.CylinderGeometry(P.u(h*.2),P.u(h*.24),P.u(h*.14),18),'#fbf8f1',0,h*.48,0),bx(h*.8,h*.08,h*.8,'#ff7a1a',0,0,0));return P.sombra(G)};
const UPV=(s=90,c='#ff6600')=>{const m=mal(new T.ConeGeometry(P.u(s*.62),P.u(s*.8),3),c);m.rotation.y=Math.PI/2;const G=new T.Group();G.add(m);return P.sombra(G)};
const PEON=(h=120,c='#2457e6')=>{const G=new T.Group();G.add(mal(new T.CylinderGeometry(P.u(h*.16),P.u(h*.26),P.u(h*.62),16),c,0,h*.31,0),mal(new T.SphereGeometry(P.u(h*.17),16,12),'#efc6a0',0,h*.78,0));return P.sombra(G)};
const BOTE=(h=260)=>{const G=new T.Group();G.add(mal(new T.CylinderGeometry(P.u(h*.38),P.u(h*.3),P.u(h),24,1,true),pa('#8a8f96',{side:T.DoubleSide}),0,0,0));for(let i=0;i<4;i++)G.add(bx(h*.03,h*.9,h*.03,'#6d7177',Math.cos(i*1.57)*h*.35,0,Math.sin(i*1.57)*h*.35));
 const ta=bx(h*.86,h*.06,h*.86,'#6d7177',0,h*.53,0);G.add(ta);G.userData.tapa=ta;return P.sombra(G)};
const placa=(w,h,bg,s,fg,fs)=>{const tx=lienzo(w*2,h*2,(g,W,H)=>{g.fillStyle=bg;g.fillRect(0,0,W,H);g.font=`900 ${fs*2}px Archivo`;g.fontStretch='extra-condensed';g.fillStyle=fg;g.textAlign='center';g.fillText(s,W/2,H/2+fs*.7)});
 const m=new T.Mesh(new T.PlaneGeometry(P.u(w),P.u(h)),new T.MeshStandardMaterial({map:tx,roughness:.9,side:T.DoubleSide}));m.castShadow=true;return m};
// caja de LocalStack: cubo morado con su letrero
const LSBOX=(w=240)=>{const G=new T.Group();G.add(bx(w,w*.72,w*.72,'#4b3bb8',0,0,0));const p=placa(w*.92,w*.24,'#fbf8f1','LOCALSTACK','#2a1f73',w*.15);p.position.set(0,0,P.u(w*.362));G.add(p);return P.sombra(G)};
const IGUAL=(w=200)=>{const G=new T.Group();G.add(bx(w,w*.18,w*.14,'#171513',0,w*.18,0),bx(w,w*.18,w*.14,'#171513',0,-w*.18,0));return P.sombra(G)};
const MONEDA=()=>{const m=mal(new T.CylinderGeometry(P.u(34),P.u(34),P.u(9),20),new T.MeshStandardMaterial({color:'#e0ab1f',metalness:.7,roughness:.3}));m.castShadow=true;return m};
const linea=(c='#171513')=>{const m=new T.Mesh(new T.CylinderGeometry(P.u(7),P.u(7),1,8),pa(c));scene.add(m);return (a,b)=>{const d=b.clone().sub(a);m.position.copy(a).add(b).multiplyScalar(.5);m.scale.y=Math.max(.001,d.length());m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.normalize())}};
const lap=(w,x,y,z,ry=-.3)=>{const l=P.laptop(w,'#d5d0c6','#2457e6');P.at(l,x,y,P.u(z));l.rotation.set(.42,ry,0);l.userData.tapa.rotation.x=-.25;scene.add(l);return l};
const pant=(l,c)=>{l.userData.pantalla.material.color.set(c);l.userData.pantalla.material.emissive.set(c)};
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


# ───────── 0:00 · Este es el repo que AWS acaba de subir para correr AWS en tu computadora  (la nube baja y se mete a la laptop)
S0 = 0.0; A = K.at(S0)
b = (titular(['El *repo*', 'de AWS'], A, .1, top=TOP, size=170, seed=1)
     + recorte(520, 690, 500, 120, caja('acaba de subir', 66, 'text-align:center;white-space:nowrap'), A, 1.95, rot=3, seed=21, pad='22px 8px', cls='amarillo')
     + mano(90, 1330, 'para correr AWS…', A, 2.75, size=72)
     + sello(90, 1440, 'En tu computadora', A, 4.35, size=82, rot=-4)
     + K.subraya(110, 1610, 620, A, 4.75))
S(.15, 'aviso'); S(3.62, 'sube', .8); S(4.4, 'golpe')
escena('e00-repo', S0, 6.0, b, entra=False, seed=1,
       cam=[[0, 800, 1230, 26, 640, 1060], [.25, 540, 1000, 40, 540, 940, 1.3], [3.4, 640, 1120, 33, 560, 1040, 1.2]], js3d=r"""
const so=sol(300,16,'#ffd11a',560,1080,.3);const c1=capa(820,520,'#e6dcc6',520,1020,.1,-.04);
const nu=NUBE(430);scene.add(nu);const aw=AWSP(170);nu.add(aw);aw.position.set(0,P.u(-10),P.u(80));
const l=lap(420,560,1110,120,-.25);const ck=CHECK(46);scene.add(ck);golpe(4.4,.7);
return t=>{so.rotation.z=t*.3;entra(nu,t,.35,.5);const q=P.eio(P.k(t,3.6,.8));nu.position.set(P.u(600-540)+.3*Math.sin(t*1.1),P.u(960-(860+190*q))+.15*Math.sin(t*2),P.u(380-200*q));nu.scale.multiplyScalar(1-.62*q);nu.rotation.y=.25*Math.sin(t*1.3);
 entra(l,t,1.0,.45);l.userData.tapa.rotation.x=-.25-.25*Math.sin(Math.min(1,P.k(t,1.0,.6))*Math.PI);pant(l,t>=4.4?'#ff9900':'#2457e6');l.rotation.y=-.25+.12*Math.sin(t*1.2);
 brota(ck,t,4.8);P.at(ck,760,980,P.u(330));ck.rotation.y=.5*Math.sin(t*2.4)}""")

# ───────── 0:06 · Así puedes probar tus aplicaciones sin tocar la nube
S0 = 6.0; A = K.at(S0)
b = (titular(['*Prueba*', 'tus apps'], A, 6.2, top=TOP, size=160, seed=2)
     + recorte(90, 1330, 900, 150, caja('sin tocar la nube', 112, 'text-align:center;white-space:nowrap'), A, 8.0, rot=-2, seed=22, pad='14px 8px', cls='amarillo')
     + K.subraya(150, 1520, 780, A, 8.7, doble=True))
for i in range(3):
    S(6.8 + i * .3, 'palomita')
S(8.6, 'error')
escena('e01-sin-nube', S0, 9.7, b, fondo='cuad', seed=2, entra='arriba',
       cam=[[6.0, 540, 960, 40, 540, 940], [6.2, 420, 1060, 34, 520, 960, 1.6], [7.9, 640, 940, 36, 560, 900, 1.2]], js3d=r"""
const c0=capa(900,560,'#cfe0f5',540,960,.1,.03);
const l=lap(380,380,1080,110,.25);const ck=[0,1,2].map(i=>{const o=CHECK(44);P.at(o,250+i*130,860,P.u(260));scene.add(o);return o});
const nu=NUBE(380);P.at(nu,780,800,P.u(330));scene.add(nu);const x=equis(170);P.at(x,780,800,P.u(470));scene.add(x);
const ln=linea('#e3342a');
return t=>{entra(l,t,6.1,.4);pant(l,'#2457e6');ck.forEach((o,i)=>{brota(o,t,6.8+i*.3);o.rotation.y=.5*Math.sin(t*2.4+i)});
 entra(nu,t,6.5,.5);nu.position.y=P.u(960-800)+.25*Math.sin(t*1.6);nu.rotation.y=.2*Math.sin(t);const cu=t>=8.6;
 nu.userData.mat.color.set(cu?'#d9d2c2':'#fbf8f1');brota(x,t,8.6);x.rotation.z=.78+.1*Math.sin(t*6);
 const a=V3(470,980,200),b=V3(720,860,330);if(t>=7.6&&t<8.6){ln(a,a.clone().lerp(b,P.k(t,7.6,.8)))}else if(t>=8.6){const g=a.clone().lerp(b,.45);ln(a,g.clone().add(new T.Vector3(0,-.6*P.eo(P.k(t,8.6,.4)),0)))}else ln(V3(0,-900,0),V3(0,-901,0))}""")

# ───────── 0:10 · Si pruebas tus apps en AWS, búscalo hoy en GitHub como «AWS Emulator»
S0 = 9.7; A = K.at(S0)
b = (mano(90, 330, 'Si pruebas tus apps en AWS…', A, 9.85, size=64)
     + titular(['*Búscalo*', 'hoy'], A, 11.45, top=TOP + 110, size=170, seed=3)
     + K.logo('github', 760, 470, 190, A, 12.85, rot=6)
     + ticket(110, 1290, 860, [('github.com › buscar', 12.9, .35), ('> AWS Emulator', 13.95, .5)], A, rot=-1.5, size=54)
     + K.circulo(380, 1458, 540, 92, A, 14.6)
     + palomita(860, 1420, 100, A, 15.0))
S(12.85, 'pop'); S(14.6, 'marca'); S(15.0, 'palomita')
escena('e02-github', S0, 15.9, b, seed=3, entra='cae',
       cam=[[9.7, 540, 960, 40, 540, 940], [9.9, 700, 1000, 35, 600, 930, 1.6], [12.6, 420, 1120, 33, 520, 1000, 2.2]], js3d=r"""
const c1=capa(860,420,'#e9dfc8',540,1000,.1,.03);
const F='700 34px "JetBrains Mono"';const card=(s,st,hl)=>rotulo(560,120,(g,w,h)=>{rasgC(g,w,h,hl?'#fff3c4':'#fbf8f1',6);txt(g,s,26,54,F,'#2457e6');txt(g,'★ '+st,26,98,'700 30px "JetBrains Mono"','#6b6359')},{alphaTest:.5});
const C=[card('aws-sdk','12k',0),card('aws-emulator','nuevo',1),card('aws-cli','15k',0)];C.forEach((c,i)=>{P.at(c,540,880+i*140,.3+i*.02);c.rotation.z=(i-1)*.03;scene.add(c)});
const lu=LUPA(120);scene.add(lu);const aw=AWSP(150);P.at(aw,840,1020,P.u(280));scene.add(aw);
return t=>{c1.visible=true;C.forEach((c,i)=>{brota(c,t,10.0+i*.15);c.position.z=.3+i*.02+(i===1&&t>=14.0?.6*P.eb(P.k(t,14.0,.4)):0)});
 entra(lu,t,10.6,.4);const u=P.eio(P.k(t,12.9,1.2));lu.position.set(P.u(300+260*u-540)+.4*Math.sin(t*3),P.u(960-(1160-140*u))+.3*Math.cos(t*2.4),P.u(420));
 entra(aw,t,11.2,.4);aw.rotation.y=.4*Math.sin(t*1.4);aw.position.y=P.u(960-1020)+.15*Math.sin(t*2)}""")

# ───────── 0:16 · Lo curioso: AWS vive de cobrarte de su nube, entonces ¿por qué te da una forma de no usarla?
S0 = 15.9; A = K.at(S0)
f1 = (titular(['Lo *curioso*'], A, 16.05, x=19.85, top=TOP, size=160, seed=4)
      + sello(90, 1330, 'Vive de cobrarte', A, 18.3, size=104, rot=-5)
      + mano(160, 1500, 'de su nube', A, 19.3, size=74))
f2 = (titular(['¿Por *qué*', 'te da…'], A, 20.4, top=TOP, size=150, seed=5)
      + K.circulo(440, 405, 260, 150, A, 20.9)
      + recorte(90, 1330, 900, 150, caja('una forma de no usarla?', 76, 'text-align:center;white-space:nowrap'), A, 21.4, rot=1.5, seed=23, pad='22px 8px', cls='amarillo'))
for i in range(8):
    S(17.9 + i * .22, 'moneda')
S(20.5, 'pop'); S(21.9, 'golpe')
escena('e03-curioso', S0, 23.1, fase(f1, A, sale=19.85) + fase(f2, A, entra=19.9), seed=4, entra='voltea',
       cam=[[15.9, 540, 960, 40, 540, 940], [16.1, 380, 1000, 35, 520, 930, 1.8], [19.8, 540, 960, 40, 540, 940, .5], [20.3, 700, 1080, 34, 560, 960, 2.4]], js3d=r"""
const c1=capa(880,520,'#e6dcc6',540,960,.1,-.03);
const nu=NUBE(460);P.at(nu,540,880,P.u(220));scene.add(nu);const aw=AWSP(150);nu.add(aw);aw.position.set(0,0,P.u(100));
const M=[0,1,2,3,4,5,6,7].map(()=>{const m=MONEDA();scene.add(m);return m});
const q=P.recorte(QM,330,'#e3342a',20);P.at(q,540,900,P.u(380));scene.add(q);const l=lap(300,300,1130,140,.3);
golpe(21.9,.6);
return t=>{entra(nu,t,16.2,.5);nu.rotation.y=.2*Math.sin(t*1.2);nu.position.y=P.u(960-880)+.2*Math.sin(t*1.8);
 M.forEach((m,i)=>{const t0=17.9+i*.22,u=P.k(t,t0,.5);m.visible=t>=t0&&u<1;m.position.set(P.u(200+i*90-540)*(1-u),P.u(960-(1500-620*u)),P.u(260)+2*Math.sin(u*Math.PI));m.rotation.set(t*6+i,t*3,0)});
 const sc=1+.08*Math.max(0,Math.sin(P.k(t,17.9,2)*Math.PI*8))*(t<19.8?1:0);nu.scale.multiplyScalar(sc);
 brota(q,t,20.5,.45);q.rotation.y=t*1.6;q.position.y=P.u(960-900)+.3*Math.sin(t*2.6);entra(l,t,21.5,.4);pant(l,'#2457e6');
 nu.visible=nu.visible&&t<20.5;c1.visible=t<20.6}""")

# ───────── 0:23 · Un emulador sería como una copia de AWS que corre en tu computadora (la nube se fotocopia a la laptop)
S0 = 23.1; A = K.at(S0)
b = (titular(['Emulador', '= *copia*'], A, 23.25, top=TOP, size=160, seed=6)
     + mano(90, 1300, 'una copia de AWS', A, 25.1, size=74)
     + sello(90, 1410, 'En tu computadora', A, 26.75, size=84, rot=-4)
     + mano(560, 1560, 'por así decirlo', A, 27.8, size=62, rot=3))
S(25.2, 'abre'); S(26.0, 'sube', .7); S(26.8, 'sello')
escena('e04-copia', S0, 29.1, b, fondo='cuad', seed=5, entra='rasga',
       cam=[[23.1, 540, 960, 40, 540, 940], [23.3, 360, 980, 35, 470, 930, 1.6], [25.6, 720, 1040, 34, 600, 960, 1.8]], js3d=r"""
const c0=capa(460,520,'#fbf8f1',300,960,.1,-.03),c2=capa(460,520,'#ffe98a',790,980,.1,.03);
const o=NUBE(330);P.at(o,300,880,P.u(220));scene.add(o);const aw=AWSP(120);o.add(aw);aw.position.set(0,0,P.u(80));
const cp=NUBE(330,'#ffd9a8');scene.add(cp);const aw2=AWSP(120);cp.add(aw2);aw2.position.set(0,0,P.u(80));
const l=lap(330,790,1090,120,-.3);const ra=[0,1,2,3,4].map(i=>{const m=bx(30,6,4,luz('#ffd11a',1.4),0,0,0);scene.add(m);return m});
const ori=placa(220,70,'#171513','ORIGINAL','#fbf8f1',44),cop=placa(220,70,'#e3342a','COPIA','#fff',44);P.at(ori,300,1150,P.u(160));P.at(cop,790,1220,P.u(170));scene.add(ori,cop);
return t=>{entra(o,t,23.4,.45);o.rotation.y=.3*Math.sin(t*1.2);brota(ori,t,23.7);entra(l,t,24.0,.4);
 const u=P.eio(P.k(t,25.2,1.4));cp.visible=t>=25.2;cp.position.set(P.u(300+490*u-540),P.u(960-(880+30*u))+1.4*Math.sin(u*Math.PI),P.u(220+80*Math.sin(u*Math.PI)));cp.scale.setScalar(Math.max(.001,.4+.45*u));cp.rotation.y=u*6.283;
 ra.forEach((m,i)=>{const w=((t-25.2)*1.6+i/5)%1;m.visible=t>=25.2&&t<26.7;m.position.lerpVectors(V3(300,880,240),V3(790,920,240),w)});
 pant(l,t>=26.6?'#ff9900':'#2457e6');brota(cop,t,26.75);cop.rotation.z=.05*Math.sin(t*3)}""")

# ───────── 0:29 · Es como practicar en un estacionamiento vacío antes de salir a la autopista. Si chocas ahí, no pasa nada
S0 = 29.1; A = K.at(S0)
f1 = (titular(['Estacionamiento', '*vacío*'], A, 29.3, x=33.95, top=TOP, size=118, seed=7)
      + mano(80, 1500, 'antes de salir a la autopista', A, 32.25, size=64))
f2 = (titular(['Si *chocas*…'], A, 34.4, top=TOP, size=150, seed=8)
      + sello(110, 1430, 'No pasa nada', A, 35.3, size=120, rot=-4, color='var(--verde)'))
S(29.6, 'motor', 1.4); S(32.3, 'pop'); S(34.55, 'golpe'); S(34.6, 'clunk'); S(35.35, 'sello')
escena('e05-estacionamiento', S0, 36.0, fase(f1, A, sale=33.95) + fase(f2, A, entra=34.0), fondo='negra', seed=6, entra='arriba',
       cam=[[29.1, 540, 960, 40, 540, 940], [29.3, 540, 1240, 30, 540, 980, 2.0], [32.0, 820, 1100, 33, 700, 980, 1.2], [34.2, 460, 1060, 30, 520, 1000, .6]], js3d=r"""
foco(540,1000,6);const lo=capa(940,720,'#4a4642',540,1010,.08,.02);
const ra=[];for(let i=0;i<5;i++){const m=plano(new T.PlaneGeometry(P.u(10),P.u(200)),'#fbf8f1',200+i*170,820,.12);ra.push(m)}for(let i=0;i<5;i++){const m=plano(new T.PlaneGeometry(P.u(10),P.u(200)),'#fbf8f1',200+i*170,1200,.12);ra.push(m)}
const co=[[300,1010],[540,1010],[780,1010]].map(([x,y])=>{const c=CONO(100);P.at(c,x,y,P.u(60));c.rotation.x=.45;scene.add(c);return c});
const ca=CARRO(220);scene.add(ca);
const se=new T.Group();const sp=placa(340,120,'#1f7a3a','AUTOPISTA →','#fff',58);sp.position.y=P.u(150);se.add(sp,bx(16,260,12,'#9a9a9a',0,0,-4));P.at(se,770,1290,P.u(300));scene.add(P.sombra(se));
golpe(34.55,1);
return t=>{ra.forEach((m,i)=>{m.visible=t>=29.3+i*.05});
 let x,y,rz;if(t<34.0){const u=((t-29.4)*.22)%1,a=u*6.283;x=540+330*Math.cos(a);y=1010+150*Math.sin(a);rz=Math.atan2(-150*Math.cos(a),-330*Math.sin(a))}else{const k=P.eio(P.k(t,34.0,.5));x=200+260*k;y=1010;rz=0}
 ca.visible=t>=29.4;ca.position.set(P.u(x-540),P.u(960-y),P.u(120));ca.rotation.set(.45,0,rz);ca.userData.R.forEach(r=>r.rotation.y=t*14);
 co.forEach((c,i)=>{brota(c,t,29.5+i*.1);if(i===1){const f=P.eo(P.k(t,34.55,.4));c.rotation.z=-1.4*f;c.position.x=P.u(540-540)+P.u(60)*f}});
 brota(se,t,32.3);se.rotation.z=.06*Math.sin(t*3)}""")

# ───────── 0:36 · Este emulador lo subió AWS a GitHub oficial. En Hacker News, un foro de programadores, ya lleva 284 puntos
S0 = 36.0; A = K.at(S0)
f1 = (titular(['Lo subió', '*AWS*'], A, 36.1, x=39.95, top=TOP, size=160, seed=9)
      + K.logo('github', 110, 1300, 170, A, 38.45, rot=-6)
      + recorte(330, 1310, 500, 130, caja('GitHub oficial', 74, 'text-align:center;white-space:nowrap'), A, 38.5, rot=2, seed=24, pad='16px 8px', cls='amarillo')
      + sello(380, 1480, 'Oficial ✓', A, 39.05, size=96, rot=-5, color='var(--verde)'))
f2 = (K.logo('ycombinator', 110, 330, 170, A, 40.2, rot=-6)
      + titular(['Hacker', '*News*'], A, 40.25, top=TOP, x=None, size=150, seed=10, extra='padding-left:200px')
      + mano(110, 690, 'un foro de programadores', A, 41.1, size=66)
      + numero(110, 1250, N([(0, 0), (42.7, 284, 1.0)]), A, 42.7, size=280, color='#ff6600')
      + recorte(600, 1390, 380, 130, caja('puntos', 104, 'text-align:center'), A, 43.95, rot=3, seed=25, pad='12px 8px'))
for i in range(12):
    S(42.75 + i * .08, 'tic')
S(38.45, 'pop'); S(39.05, 'sello'); S(40.2, 'pop'); S(43.95, 'papel')
escena('e06-github-hn', S0, 45.6, fase(f1, A, sale=39.95) + fase(f2, A, entra=40.0), seed=7, entra='voltea',
       cam=[[36.0, 540, 960, 40, 540, 940], [36.2, 700, 1000, 34, 580, 930, 2.0], [39.9, 540, 960, 40, 540, 940, .5], [40.4, 380, 1100, 34, 540, 980, 2.4], [43.0, 700, 1080, 33, 600, 980, 2.0]], js3d=r"""
const c1=capa(760,560,'#fbf8f1',540,960,.1,.03);
const aw=AWSP(300);P.at(aw,540,900,P.u(200));scene.add(aw);const ck=CHECK(70,'#2457e6');scene.add(ck);
const F='700 36px "JetBrains Mono"';const rp=rotulo(520,150,(g,w,h)=>{rasgC(g,w,h,'#fbf8f1',6);txt(g,'aws / aws-emulator',24,62,F,'#2457e6');txt(g,'Public · Official',24,116,'700 32px "JetBrains Mono"','#17a35a')},{alphaTest:.5});P.at(rp,540,1110,.5);scene.add(rp);
const c2=disco(380,'#ffe2c7',540,1000,.12);
const U=[];for(let i=0;i<18;i++){const o=UPV(70);P.at(o,170+(i%6)*148,860+Math.floor(i/6)*150,P.u(110));o.rotation.x=.4;scene.add(o);U.push(o)}
golpe(39.05,.5);golpe(43.7,.5);
return t=>{const f1=t<40.5;c1.visible=f1;sal(c1,t,39.95);entra(aw,t,36.2,.5);aw.rotation.y=.35*Math.sin(t*1.3);sal(aw,t,39.95);aw.visible=aw.visible&&f1;
 brota(rp,t,38.4);rp.visible=rp.visible&&f1;sal(rp,t,39.95);ck.visible=t>=38.75&&f1;if(ck.visible){const q=P.k(t,38.75,.3);ck.position.set(P.u(760-540),P.u(960-760),P.u(320)+(1-q*q)*10);ck.rotation.y=.5*Math.sin(t*2)}sal(ck,t,39.95);
 c2.visible=t>=40.1;c2.scale.setScalar(Math.max(.001,P.eb(P.k(t,40.1,.4))));
 U.forEach((o,i)=>{const t0=42.75+i*.055;o.visible=t>=t0;if(o.visible){o.scale.setScalar(Math.max(.001,P.eb(P.k(t,t0,.3))));o.position.z=P.u(110)+.4*Math.max(0,Math.sin(t*3.2-(i%6)*.6-Math.floor(i/6)*.5))}})}""")

# ───────── 0:46 · Hasta ahora se usaban opciones como LocalStack; no es de AWS, es de otra empresa, y dependías de que su copia se pareciera a la de verdad
S0 = 45.6; A = K.at(S0)
f1 = (titular(['Hasta *ahora*…'], A, 45.7, x=52.15, top=TOP, size=140, seed=11)
      + recorte(110, 560, 860, 170, caja('LocalStack', 150, 'text-align:center;white-space:nowrap;color:#4b3bb8'), A, 48.45, rot=-2, seed=26, pad='14px 8px')
      + sello(90, 1330, 'No es de AWS', A, 50.1, size=108, rot=-5)
      + mano(150, 1500, 'es de otra empresa', A, 51.4, size=74))
f2 = (titular(['Dependías', 'de su *copia*'], A, 52.35, top=TOP, size=140, seed=12)
      + recorte(70, 1330, 940, 140, caja('¿Se parece a la de verdad?', 84, 'text-align:center;white-space:nowrap'), A, 53.95, rot=-1.5, seed=27, pad='22px 8px', cls='amarillo')
      + K.subraya(560, 1490, 420, A, 54.8))
S(48.5, 'papel'); S(48.7, 'cae'); S(50.12, 'sello'); S(51.5, 'abre'); S(54.0, 'papel'); S(54.8, 'marca'); S(55.1, 'blip')
escena('e07-localstack', S0, 56.0, fase(f1, A, sale=52.15) + fase(f2, A, entra=52.2), seed=8, entra='rasga',
       cam=[[45.6, 540, 960, 40, 540, 940], [45.8, 700, 1060, 35, 580, 990, 2.2], [52.1, 540, 960, 40, 540, 940, .5], [52.5, 380, 1040, 34, 540, 960, 2.6]], js3d=r"""
const c1=capa(880,460,'#e6dcc6',540,1060,.1,-.03);
const ls=LSBOX(260);P.at(ls,330,1040,P.u(140));scene.add(ls);const nu=NUBE(300);P.at(nu,790,990,P.u(200));scene.add(nu);const aw=AWSP(110);nu.add(aw);aw.position.set(0,0,P.u(70));
const x=equis(120);P.at(x,560,1010,P.u(320));scene.add(x);const of=new T.Group();of.add(bx(160,200,120,'#cfc6b5',0,0,0));for(let i=0;i<6;i++)of.add(bx(30,30,6,luz('#ffd65a',.7),-40+(i%3)*40,60-Math.floor(i/3)*60,62));P.at(of,170,1180,P.u(120));of.rotation.set(.35,.3,0);scene.add(P.sombra(of));
const vd=NUBE(320);P.at(vd,300,960,P.u(220));scene.add(vd);const cp=NUBE(320,'#d9c9f5');P.at(cp,780,960,P.u(220));scene.add(cp);const lu=LUPA(110);scene.add(lu);
const p1=placa(260,70,'#171513','DE VERDAD','#fbf8f1',42),p2=placa(260,70,'#4b3bb8','SU COPIA','#fff',42);P.at(p1,300,1160,P.u(160));P.at(p2,780,1160,P.u(160));scene.add(p1,p2);
golpe(50.12,.6);
return t=>{const f1=t<52.7,f2=t>=52.2;c1.visible=f1;sal(c1,t,52.15);entra(ls,t,48.5,.5);ls.rotation.set(.4,-.4+.3*Math.sin(t*1.4),0);sal(ls,t,52.15);ls.visible=ls.visible&&f1;
 entra(nu,t,46.0,.5);nu.rotation.y=.2*Math.sin(t);sal(nu,t,52.15);nu.visible=nu.visible&&f1;brota(x,t,50.12);x.rotation.z=.78+.1*Math.sin(t*6);sal(x,t,52.15);x.visible=x.visible&&f1;
 brota(of,t,51.45);sal(of,t,52.15);of.visible=of.visible&&f1;
 entra(vd,t,52.4,.45);entra(cp,t,52.65,.45);vd.visible=vd.visible&&f2;cp.visible=cp.visible&&f2;cp.rotation.z=.12*Math.sin(t*2.2);cp.scale.x*=1+.12*Math.sin(t*1.7);vd.rotation.y=.2*Math.sin(t);
 brota(p1,t,52.9);brota(p2,t,53.1);entra(lu,t,54.0,.4);const s=Math.sin((t-54)*1.6);lu.position.set(P.u(540-540)+3.4*s,P.u(960-950)+.3*Math.cos(t*3),P.u(420))}""")

# ───────── 0:56 · Y aquí viene lo importante: ahora la copia hace lo mismo que hizo el original
S0 = 56.0; A = K.at(S0)
b = (titular(['Lo ' + rx('tiembla', '*importante*', A, 56.7)], A, 56.1, top=TOP, size=130, seed=13)
     + recorte(70, 1300, 940, 150, caja('La copia hace lo mismo', 84, 'text-align:center;white-space:nowrap'), A, 57.95, rot=-1.5, seed=28, pad='18px 8px', cls='amarillo')
     + mano(160, 1480, 'que hizo el original', A, 59.9, size=78)
     + K.subraya(160, 1580, 620, A, 60.4, doble=True))
S(56.7, 'golpe'); S(58.0, 'papel'); S(59.3, 'sube', .6); S(60.35, 'golpe'); S(60.6, 'palomita')
escena('e08-importante', S0, 61.8, b, fondo='cuad', seed=9, entra='cae',
       cam=[[56.0, 540, 960, 40, 540, 940], [56.2, 540, 1220, 33, 540, 940, 1.2], [58.2, 540, 1000, 36, 540, 930, 2.0]], js3d=r"""
const so=sol(330,18,'#ffd11a',540,930,.2);
const o=NUBE(320);P.at(o,290,920,P.u(220));scene.add(o);const a1=AWSP(110);o.add(a1);a1.position.set(0,0,P.u(70));
const cp=NUBE(320,'#d9c9f5');P.at(cp,790,920,P.u(220));scene.add(cp);const a2=AWSP(110);cp.add(a2);a2.position.set(0,0,P.u(70));
const ig=IGUAL(130);scene.add(ig);const k1=CHECK(46),k2=CHECK(46);P.at(k1,290,740,P.u(330));P.at(k2,790,740,P.u(330));scene.add(k1,k2);
const c=new T.Color('#d9c9f5'),w=new T.Color('#fbf8f1');golpe(56.7,.7);golpe(60.35,.8);
return t=>{so.rotation.z=t*.25;brota(so,t,56.3);entra(o,t,56.4,.45);entra(cp,t,56.6,.45);const m=P.eio(P.k(t,59.2,.9));
 cp.userData.mat.color.copy(c).lerp(w,m);a2.visible=t>=59.6;cp.rotation.z=.15*(1-m)*Math.sin(t*2.4);o.rotation.y=.3*Math.sin(t*1.2);cp.rotation.y=-.3*Math.sin(t*1.2);
 ig.visible=t>=60.2;if(ig.visible){const q=P.k(t,60.2,.25);P.at(ig,540,920,P.u(240)+(1-q*q)*12);ig.rotation.y=.2*Math.sin(t*2)}brota(k1,t,60.6);brota(k2,t,60.75);k1.rotation.y=.5*Math.sin(t*2.4);k2.rotation.y=.5*Math.cos(t*2.4)}""")

# ───────── 1:02 · La verdad es que a AWS le conviene: si se vuelve más fácil probarlo, más gente se va a quedar con él  (la gente sube a la nube)
S0 = 61.8; A = K.at(S0)
b = (titular(['A AWS le', '*conviene*'], A, 61.9, top=TOP, size=150, seed=14)
     + recorte(60, 1250, 580, 130, caja('Más fácil probarlo', 68, 'text-align:center;white-space:nowrap'), A, 65.6, rot=-2, seed=29, pad='18px 8px', cls='amarillo')
     + recorte(640, 1260, 360, 130, caja('+ gente', 96, 'text-align:center;white-space:nowrap;color:var(--rojo)'), A, 66.9, rot=3, seed=30, pad='12px 8px')
     + mano(150, 1440, 'se va a quedar con él', A, 67.7, size=78)
     + K.flecha(560, 1330, 650, 1320, A, 66.7))
for i in range(10):
    S(66.95 + i * .12, 'pop')
S(63.5, 'moneda'); S(65.6, 'papel')
escena('e09-conviene', S0, 69.2, b, seed=10, entra='voltea',
       cam=[[61.8, 540, 960, 40, 540, 940], [62.0, 380, 1000, 35, 520, 930, 2.0], [65.5, 700, 1080, 34, 580, 960, 2.4]], js3d=r"""
const c1=capa(900,520,'#e6dcc6',540,980,.1,.03);
const nu=NUBE(380);P.at(nu,760,860,P.u(240));scene.add(nu);const aw=AWSP(130);nu.add(aw);aw.position.set(0,0,P.u(80));
const l=lap(300,260,1090,120,.3);const C=['#2457e6','#e3342a','#17a35a','#ffd11a','#4b3bb8'];
const G=[];for(let i=0;i<10;i++){const p=PEON(100,C[i%5]);p.rotation.x=.4;scene.add(p);G.push(p)}
const M=[0,1,2].map(()=>{const m=MONEDA();scene.add(m);return m});
return t=>{entra(nu,t,62.0,.5);nu.rotation.y=.2*Math.sin(t*1.1);entra(l,t,62.3,.4);pant(l,t>=65.6?'#17a35a':'#2457e6');
 M.forEach((m,i)=>{const u=((t-63.5)*.6+i/3)%1;m.visible=t>=63.5;m.position.set(P.u(760-540)+(i-1)*1.4,P.u(960-860)+2.4+u*1.5,P.u(260));m.rotation.set(t*4+i,t*2,0);m.scale.setScalar(Math.sin(u*Math.PI)+.001)});
 G.forEach((p,i)=>{const t0=66.95+i*.12;p.visible=t>=t0;if(!p.visible)return;const u=Math.min(1,(t-t0)*.45);const a=V3(260+(i%5)*20,1110,160),b=V3(640+(i%5)*55,880+Math.floor(i/5)*60,250);p.position.lerpVectors(a,b,P.eio(u));p.position.y+=Math.abs(Math.sin((t-t0)*9))*.35;p.scale.setScalar(Math.max(.001,P.eb(P.k(t,t0,.3))))})}""")

# ───────── 1:09 · El que podría perder es LocalStack: ahora compite contra el dueño de la nube  (caja chiquita contra nube gigante)
S0 = 69.2; A = K.at(S0)
b = (titular(['Podría', '*perder*'], A, 69.35, top=TOP, size=160, seed=15)
     + sello(580, 380, 'LocalStack', A, 70.65, size=60, rot=6, color='#4b3bb8')
     + titular(['Compite contra', 'el *dueño*', 'de la nube'], A, 72.3, top=1240, size=104, seed=16)
     + K.subraya(110, 610, 520, A, 70.3))
S(70.65, 'sello'); S(73.4, 'golpe'); S(73.5, 'sube', .7)
escena('e10-compite', S0, 75.1, b, fondo='negra', seed=11, entra='arriba',
       cam=[[69.2, 540, 960, 40, 540, 940], [69.4, 360, 1000, 34, 480, 960, 1.6], [72.2, 620, 900, 37, 560, 900, 1.6]], js3d=r"""
foco(540,930,6);const d1=disco(400,'#3a3632',540,960,.08);
const ls=LSBOX(170);P.at(ls,300,1050,P.u(120));scene.add(ls);const nu=NUBE(360);P.at(nu,760,920,P.u(240));scene.add(nu);const aw=AWSP(130);nu.add(aw);aw.position.set(0,0,P.u(80));
const vs=placa(150,110,'#e3342a','VS','#fff',80);P.at(vs,530,960,P.u(300));scene.add(vs);const rl=new T.PointLight('#ff2a1a',0,18,1);P.at(rl,300,1000,P.u(400));scene.add(rl);
golpe(73.4,.9);
return t=>{d1.rotation.z=t*.1;entra(ls,t,69.5,.45);ls.rotation.set(.4,-.4+.25*Math.sin(t*1.5),t>=73.4?.08*Math.sin(t*30)*Math.exp(-(t-73.4)*2):0);
 entra(nu,t,70.0,.5);const g=P.eb(P.k(t,73.4,.6));nu.scale.multiplyScalar(1+.65*g);nu.position.x=P.u(760-540)+P.u(40)*g;nu.rotation.y=.2*Math.sin(t);
 brota(vs,t,72.3);vs.rotation.z=.1*Math.sin(t*5);rl.intensity=t>=73.4?20*(.6+.4*Math.sin(t*8)):0}""")

# ───────── 1:15 · Pero ojo: apenas salió; que un servicio aparezca no significa que funcione igual que en la nube. Si ya usas LocalStack, no lo borres todavía
S0 = 75.1; A = K.at(S0)
f1 = (titular(['*Ojo*'], A, 75.35, x=84.05, top=TOP, size=260, seed=17)
      + sello(440, 400, 'Apenas salió', A, 76.3, size=70, rot=6)
      + ticket(90, 1250, 900, [('servicio en el emulador: ✓', 78.5, .5), ('¿funciona igual?  ··· ?', 80.9, .5)], A, rot=-1.5, size=46)
      + mano(130, 1470, '…igual que en la nube', A, 83.4, size=72)
      + K.circulo(540, 1352, 860, 92, A, 81.4))
f2 = (titular(['¿Ya usas', '*LocalStack*?'], A, 84.3, top=TOP, size=130, seed=18)
      + sello(120, 1330, 'No lo borres', A, 86.55, size=124, rot=-5)
      + mano(380, 1520, 'todavía', A, 87.2, size=96))
S(76.3, 'sello'); S(78.6, 'palomita'); S(80.9, 'error'); S(83.5, 'aviso'); S(85.2, 'abre'); S(86.6, 'golpe'); S(87.0, 'sube', .6)
escena('e11-ojo', S0, 88.0, fase(f1, A, sale=84.05) + fase(f2, A, entra=84.1), seed=12, entra='rasga',
       cam=[[75.1, 540, 960, 40, 540, 940], [75.3, 300, 980, 34, 360, 900, .8], [77.6, 640, 1000, 35, 560, 950, 2.4], [84.0, 540, 960, 40, 540, 940, .5], [84.4, 540, 1180, 33, 540, 1000, 2.2]], js3d=r"""
const c1=capa(900,460,'#e9dfc8',540,960,.1,-.02);const l=lap(360,540,1020,110,-.15);
const nv=placa(240,90,'#ffd11a','NUEVO','#171513',64);P.at(nv,820,800,P.u(320));scene.add(nv);
const sv=[0,1,2,3].map(i=>{const o=bx(80,80,80,['#2457e6','#17a35a','#ff9900','#e3342a'][i],0,0,0);P.sombra(o);P.at(o,330+i*140,830,P.u(260));scene.add(o);return o});
const ck=CHECK(40);P.at(ck,330,720,P.u(340));scene.add(ck);const q=P.recorte(QM,120,'#e3342a',14);P.at(q,610,700,P.u(360));scene.add(q);
const bo=BOTE(260);P.at(bo,540,1130,P.u(150));bo.rotation.x=.35;scene.add(bo);const ls=LSBOX(170);scene.add(ls);const x=equis(130);P.at(x,770,1000,P.u(380));scene.add(x);
golpe(86.6,.8);
return t=>{const f1=t<84.5,f2=t>=84.1;c1.visible=f1;sal(c1,t,84.05);entra(l,t,75.5,.4);pant(l,t>=80.9&&Math.sin(t*10)>0?'#e3342a':'#2457e6');sal(l,t,84.05);l.visible=l.visible&&f1;
 brota(nv,t,76.3);nv.rotation.z=.1*Math.sin(t*4);sal(nv,t,84.05);nv.visible=nv.visible&&f1;
 sv.forEach((o,i)=>{brota(o,t,77.8+i*.15);o.rotation.set(t*.6+i,t*.8,0);if(i===2&&t>=80.9)o.position.x=P.u(610-540)+.12*Math.sin(t*40)*(t<81.6?1:0);sal(o,t,84.05);o.visible=o.visible&&f1});
 brota(ck,t,78.6);ck.rotation.y=.5*Math.sin(t*2.4);sal(ck,t,84.05);ck.visible=ck.visible&&f1;brota(q,t,80.9);q.rotation.y=t*2;sal(q,t,84.05);q.visible=q.visible&&f1;
 entra(bo,t,84.4,.4);bo.visible=bo.visible&&f2;bo.userData.tapa.rotation.z=t<86.6?.9*P.eo(P.k(t,85.0,.3)):.9*(1-P.eo(P.k(t,86.6,.3)));
 ls.visible=t>=84.6;if(ls.visible){const d=P.eio(P.k(t,85.2,1.2)),r=P.eb(P.k(t,86.6,.6));ls.position.set(P.u(540-540)+P.u(180)*r,P.u(960-(760+260*d))+P.u(180)*r,P.u(360));ls.rotation.set(.4,t*.8,0)}
 brota(x,t,86.6);x.visible=x.visible&&f2;x.rotation.z=.78+.1*Math.sin(t*6)}""")

# ───────── 1:28 · Aunque yo sí le daría un chance al de AWS con un proyecto más chico
S0 = 88.0; A = K.at(S0)
b = (titular(['Dale un', '*chance*'], A, 88.2, top=TOP, size=160, seed=19)
     + recorte(580, 690, 420, 120, caja('al de AWS', 90, 'text-align:center;white-space:nowrap'), A, 90.0, rot=3, seed=31, pad='14px 8px', cls='amarillo')
     + mano(110, 1400, 'con un proyecto más chico', A, 91.4, size=74)
     + K.subraya(130, 1500, 720, A, 92.0)
     + palomita(800, 1290, 110, A, 92.3))
S(90.0, 'papel'); S(91.5, 'cae'); S(92.3, 'palomita')
escena('e12-chance', S0, 93.4, b, fondo='cuad', seed=13, entra='voltea',
       cam=[[88.0, 540, 960, 40, 540, 940], [88.2, 680, 1060, 35, 580, 980, 1.8], [91.2, 420, 1100, 33, 520, 1020, 1.6]], js3d=r"""
const so=sol(300,14,'#ffd11a',520,1060,.2);const l=lap(380,520,1080,120,-.2);
const gr=P.caja(300,200,200,'#c9a26b');P.at(gr,830,1000,P.u(160));gr.rotation.set(.45,-.4,0);scene.add(gr);
const ch=P.caja(110,80,80,'#c9a26b');scene.add(ch);const pc=placa(110,40,'#171513','chico','#fff',30);pc.position.z=P.u(42);ch.add(pc);
const aw=AWSP(130);P.at(aw,260,900,P.u(260));scene.add(aw);
return t=>{so.rotation.z=t*.3;entra(l,t,88.3,.4);pant(l,t>=92.1?'#ff9900':'#2457e6');entra(gr,t,88.8,.4);gr.rotation.y=-.4+.2*Math.sin(t*1.3);gr.visible=gr.visible&&t<91.5;
 entra(aw,t,90.0,.4);aw.rotation.y=.4*Math.sin(t*1.5);
 ch.visible=t>=91.4;if(ch.visible){const u=P.eio(P.k(t,91.5,.7));ch.position.set(P.u(830-310*u-540),P.u(960-(1000+20*u))+1.6*Math.sin(u*Math.PI),P.u(160+60*Math.sin(u*Math.PI)));ch.rotation.set(.45,u*6.283,0)}}""")

# ───────── 1:33 · O sea: AWS vive de cobrarte la nube y ahora te ayuda a no tocarla para que al final te quedes con ella
S0 = 93.4; A = K.at(S0)
b = (titular(['O *sea*'], A, 93.45, top=TOP, size=200, seed=20)
     + recorte(70, 1220, 620, 120, caja('Te cobra la nube', 86, 'text-align:center;white-space:nowrap'), A, 94.8, rot=-2, seed=32, pad='16px 8px')
     + recorte(290, 1370, 730, 120, caja('Te ayuda a no tocarla', 72, 'text-align:center;white-space:nowrap'), A, 97.0, rot=1.5, seed=33, pad='18px 8px', cls='amarillo')
     + recorte(90, 1520, 700, 130, caja('Al final te quedas', 92, 'text-align:center;white-space:nowrap;color:var(--rojo)'), A, 98.95, rot=-1.5, seed=34, pad='14px 8px')
     + K.flecha(700, 1290, 760, 1370, A, 96.8) + K.flecha(380, 1495, 330, 1525, A, 98.7)
     + palomita(830, 1500, 110, A, 99.5))
S(94.8, 'moneda'); S(95.0, 'moneda'); S(97.0, 'papel'); S(98.95, 'golpe'); S(99.2, 'palomita')
escena('e13-o-sea', S0, 100.6, b, seed=14, entra='cae',
       cam=[[93.4, 540, 960, 40, 540, 940], [93.6, 540, 880, 34, 540, 880, 1.6], [96.8, 600, 940, 36, 560, 900, 2.6]], js3d=r"""
const c1=disco(330,'#e6dcc6',540,880,.1);
const nu=NUBE(300);P.at(nu,540,720,P.u(240));scene.add(nu);const aw=AWSP(110);nu.add(aw);aw.position.set(0,0,P.u(70));
const l=lap(260,540,1000,130,0);const M=[0,1,2,3].map(()=>{const m=MONEDA();scene.add(m);return m});
const cad=new T.Mesh(new T.TorusGeometry(P.u(250),P.u(12),10,64),pa('#e3342a'));P.at(cad,540,860,P.u(120));scene.add(cad);
const ck=CHECK(52);P.at(ck,800,1000,P.u(320));scene.add(ck);golpe(98.95,.7);
return t=>{brota(c1,t,93.5);entra(nu,t,93.6,.45);nu.rotation.y=.2*Math.sin(t);entra(l,t,93.8,.4);pant(l,t>=97?'#ff9900':'#2457e6');
 M.forEach((m,i)=>{const u=((t-94.8)*.7+i/4)%1;m.visible=t>=94.8&&t<96.9;m.position.lerpVectors(V3(540,960,240),V3(540,760,280),u);m.position.x+=(i-1.5)*.8;m.rotation.set(t*5+i,t*3,0)});
 const q=P.k(t,98.95,.6);cad.visible=t>=98.95;cad.scale.setScalar(Math.max(.001,1.6-.6*P.eb(q)));cad.rotation.z=t*.8;brota(ck,t,99.2);ck.rotation.y=.5*Math.sin(t*2.4)}""")

# ───────── 1:41 · Pero cuéntame, ¿tú dónde pruebas tus aplicaciones antes de subirlas?
S0 = 100.6; A = K.at(S0)
b = (mano(110, 330, 'Pero cuéntame…', A, 100.75, size=86)
     + titular(['¿Tú dónde', '*pruebas*', 'tus apps?'], A, 101.4, top=TOP + 140, size=140, seed=21)
     + mano(110, 1480, 'antes de subirlas', A, 103.0, size=78)
     + K.subraya(110, 1590, 560, A, 103.6))
S(101.9, 'pop'); S(102.2, 'pop'); S(102.5, 'pop')
escena('e14-cuentame', S0, 104.3, b, fondo='cuad', seed=15, entra='rasga',
       cam=[[100.6, 540, 960, 40, 540, 940], [100.8, 660, 1240, 34, 600, 1120, 2.0]], js3d=r"""
const so=sol(280,14,'#ffd11a',740,1270,.2);const l=lap(300,740,1290,150,-.3);const nu=NUBE(220);P.at(nu,820,1060,P.u(300));scene.add(nu);
const gl=(c,x,y,z)=>{const m=rotulo(250,200,(g,w,h)=>{g.fillStyle=c;g.beginPath();g.roundRect(8,8,w-16,h-66,40);g.fill();g.beginPath();g.moveTo(60,h-64);g.lineTo(50,h-8);g.lineTo(120,h-64);g.fill();g.fillStyle='#171513';for(let i=0;i<3;i++){g.beginPath();g.arc(75+i*50,72,15,0,7);g.fill()}},{alphaTest:.5});P.at(m,x,y,z);scene.add(m);return m};
const G=[gl('#fbf8f1',250,1180,2.6),gl('#ffd11a',380,1360,3.4),gl('#fbf8f1',920,1420,3)];
return t=>{so.rotation.z=t*.3;entra(l,t,100.7,.4);pant(l,'#2457e6');entra(nu,t,101.0,.4);nu.position.y=P.u(960-1060)+.3*Math.sin(t*2);G.forEach((g,i)=>{brota(g,t,101.9+i*.3);g.rotation.z=.08*Math.sin(t*3+i*2)})}""")

# ───────── 1:44 · Nos vemos en el próximo Log (y «Sígueme» encima)
S0 = 104.3; A = K.at(S0)
b = titular(['Nos vemos', 'en el próximo', '*Log*'], A, 104.4, top=TOP, size=130, seed=23)
escena('e15-cierre', S0, FIN, b, seed=16, sigue=False, entra='cae',
       cam=[[104.3, 540, 960, 40, 540, 940], [104.5, 430, 1230, 34, 470, 1160, 2.4]], js3d=r"""
const so=sol(280,16,'#ffd11a',300,1200,.2);const nu=NUBE(300);P.at(nu,300,1190,P.u(220));scene.add(nu);const aw=AWSP(110);nu.add(aw);aw.position.set(0,0,P.u(70));const l=lap(260,320,1500,130,.3);
return t=>{so.rotation.z=t*.3;brota(so,t,104.6);entra(nu,t,104.6,.45);nu.rotation.y=.4*Math.sin(t*1.4);entra(l,t,104.9,.4);pant(l,'#ff9900')}""")
SEG_INI = 104.7
S0 = SEG_INI; A = K.at(S0)
SEG = (K.nota(560, 960, '<div style="font-size:44px">Sígueme</div><div style="font-family:Archivo;font-weight:900;font-stretch:62%;font-size:84px;line-height:.9;text-transform:uppercase">El Log</div>'
              '<div style="font-size:40px;margin-top:6px">cada semana · Armando</div>', A, 104.8, rot=5, w=430, size=60)
       + sello(620, 1310, 'Seguir ✓', A, 105.8, size=60, rot=-4, color='var(--verde)'))
S(104.8, 'papel'); S(105.8, 'sello')
PIEZAS.append(('seguir', SEG_INI, FIN, K.page('', SEG, round(FIN - SEG_INI, 2), S0=SEG_INI, transparente=True)))

# ───────── cabecera de periódico + cintillo rojo (la cinta de El Log), encima de todo
CORRIDO = ['AWS subió a GitHub un emulador para correr AWS en tu computadora', 'Búscalo como AWS Emulator', 'En Hacker News ya lleva 284 puntos',
           'LocalStack ahora compite contra el dueño de la nube', 'Apenas salió: si usas LocalStack, no lo borres todavía']
CAPS = [(0.0, 'El repo'), (6.0, 'Sin la nube'), (9.7, 'Búscalo'), (15.9, 'Lo curioso'), (23.1, 'El emulador'), (29.1, 'Estacionamiento'), (36.0, 'GitHub y HN'),
        (45.6, 'LocalStack'), (56.0, 'Lo importante'), (61.8, 'Le conviene'), (69.2, 'Quién pierde'), (75.1, 'Ojo'), (88.0, 'Dale un chance'), (93.4, 'O sea'), (100.6, 'Cuéntame'), (104.3, 'Cierre')]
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
CABE = (f'<div class="cab"><div class="mh"><div class="lg">El <i>Log</i></div><div class="ed"><b>Edición del día</b>N.º 19 · La nube en tu compu</div></div>'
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
