"""Estilo «Zoom»: plano secuencia de zoom infinito, vector neobrutalista (1080×1920, páginas opacas encadenadas).

Nunca hay un corte: la escena de cada sección vive DENTRO de un detalle pequeño de la anterior (un LED, el eje de un engrane,
el punto de «.timer», el cursor de la terminal…). Al terminar la sección la cámara acelera hacia ese detalle («portal») y el
detalle resulta ser la escena siguiente. El empalme es exacto por construcción: la página k dibuja dentro de su portal la
escena k+1 congelada en su segundo inicial (el mismo HTML, reducido con transform) y la cámara termina con el portal llenando
el cuadro; la página k+1 arranca con la cámara en identidad.

    import zoom as Z
    from zoom import *
    V = Z.Video(out, rel, 'rme8z-', fin=108.6, tab=('README.md', '#08', 'Tareas programadas'))
    e = V.escena('01-servidor', 0.0, 5.2, K, 'puntos', tinta='#262626')
    e += tit('<i>#</i> 2 tareas', 70, 260, 170, color=C, a=1.53, fx='sello')      # piezas: x, y en px del mundo; tiempos GLOBALES
    e += e.portal(540, 1210, d=64, rot=6, a=.4, fx='salta')                      # el detalle por el que se entra a la siguiente
    e.cam(x=[[0, 540], [3.5, 600, .6]], z=[[0, .6], [0, 1, .5, 'b']])            # paneos / empuje propios (si no, empuje 1→1.07)
    V.miga(.3, '# Mi servidor'); S(1.53, 'sello')                                # miga markdown de la pestaña y efectos de sonido
    V.escribe()                                                                  # .html + lista.json + overlays.json + efectos.json

Animación (todo es función pura del segundo `s`; nada de opacidad, relojes ni azar):
  a, b          aparece / desaparece (por corte si no hay fx / out)
  fx            entrada: salta · cae · desliza (dx, dy) · sello · gira · barre · barrey · crece · crecey · brota   (dur = duración)
  out           salida que TERMINA en b: encoge · vuela (ox, oy) · cae                                            (dout)
  tr            pistas {prop: [[t, v], [t, v, dur, curva], …]}: el cambio EMPIEZA en t y dura `dur` (0 = corte).
                props x y r s sx sy (transform) o cualquier propiedad CSS (números en px salvo u={prop: unidad}; textos = a pasos)
                curvas: o (frena) · i (acelera) · io · l (lineal) · b (se pasa y vuelve) · s (resorte) · r (rebota) · x (expo)
  osc           [[prop, amplitud, periodo, fase]] vaivén continuo · tiembla [[t, amp, dur]] · pulso [[t, amp]] · aplasta [[t, amp]]
  on            [[a, b, clase]] · tx [[t, html]] (texto a pasos) · n {k: pista, f: ''|'hm'|'2', pre, suf} (contador)
  r, s          giro (grados) y escala fijos de la pieza

Reglas del estilo: solo vector (SVG/CSS), contornos negros de 8 px, rellenos planos, sombras duras sin difuminar, Bricolage
Grotesque 800 para titulares y JetBrains Mono 800 para código. Las posiciones de las piezas se redondean a enteros: dentro de
una cámara a ×40 un medio pixel de maquetación se vuelve un salto visible en el empalme.
"""
import html as H
import json, math, os

K, Y, P, B, L, C, W = '#0A0A0A', '#FFD400', '#FF4D8D', '#2D5BFF', '#B6F500', '#FFF6E0', '#FFFFFF'
FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,800'
         '&family=JetBrains+Mono:wght@800&display=block" rel="stylesheet">')
COLA = .1            # cada página dura 0.1 s más que su tramo (queda debajo de la siguiente)
CAE, SELLO = .27, .15   # segundos entre `a` y el golpe de una pieza con fx='cae' / fx='sello' (para cuadrar el golpe con la palabra)
TOKEN = '\x00PORTAL\x00'
SFX = []
_AN = {'a', 'b', 'fx', 'dur', 'out', 'dout', 'dx', 'dy', 'ox', 'oy', 'tr', 'osc', 'on', 'tiembla', 'pulso', 'aplasta', 'r', 's', 'tx', 'n', 'u'}

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--sm:#0A0A0A}
html,body{width:1080px;height:1920px;overflow:hidden;-webkit-font-smoothing:antialiased;font-synthesis:none}
#cam{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0}
#cab{position:absolute;left:0;top:0;width:1080px;height:0;z-index:50}
.esc{position:absolute;left:0;top:0;width:1080px;height:1920px}
.fondo{position:absolute;left:-6000px;top:-6000px;width:13080px;height:13920px}
.z{position:absolute}
.fuera{visibility:hidden!important}
.gr{font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-stretch:80%;font-optical-sizing:auto;line-height:.94;letter-spacing:-.012em;white-space:nowrap;color:#0A0A0A}
.gr b{display:inline-block;font-weight:800;background:var(--hl,#FFD400);color:var(--hlc,#0A0A0A);border:.055em solid #0A0A0A;padding:.02em .14em .06em;margin:0 .02em;box-shadow:.07em .07em 0 var(--sm);transform:rotate(-2deg)}
.gr i{font-style:normal;font-family:'JetBrains Mono',monospace;font-weight:800;font-size:.6em;color:var(--md,#FF4D8D);vertical-align:.2em;margin-right:.22em;letter-spacing:-.04em}
.mo{font-family:'JetBrains Mono',monospace;font-weight:800;line-height:1.12;white-space:pre;color:#0A0A0A}
.th{visibility:hidden}
.peg{display:inline-block;border:6px solid #0A0A0A;box-shadow:8px 8px 0 var(--sm);padding:.16em .42em .2em;line-height:1;white-space:nowrap}
.sel{display:inline-block;border:10px solid currentColor;outline:4px solid currentColor;outline-offset:8px;padding:.08em .3em .12em;line-height:1;white-space:nowrap;background:#FFF6E0;text-transform:uppercase;letter-spacing:.01em}
.tira{display:inline-block;background:#0A0A0A;border:8px solid #0A0A0A;box-shadow:12px 12px 0 var(--sm);padding:.2em .42em .24em;white-space:pre}
.sh *{fill:var(--sm)!important;stroke:var(--sm)!important}
svg{display:block;overflow:visible}
.pt{position:absolute;overflow:hidden}
.pin{position:absolute;width:0;height:0}
.pq{position:absolute;left:1000px;top:0;width:0;height:0}
.pe{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0}
"""

# El motor: recorre las piezas [data-z] y las coloca para el segundo s. Las escenas congeladas (dentro de un portal) se colocan
# una sola vez en su segundo inicial; la viva, la cabecera y la cámara en cada cuadro.
JS = r"""
(()=>{
const CFG=__CFG__, S0=CFG.S0, D=CFG.dive, CAM=CFG.cam;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const E={l:p=>p,o:p=>1-Math.pow(1-p,3),i:p=>p*p*p,io:p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,
  b:p=>1+2.70158*Math.pow(p-1,3)+1.70158*Math.pow(p-1,2),
  s:p=>p>=1?1:1-Math.exp(-6.5*p)*Math.cos(11*p),
  x:p=>p<=0?0:Math.pow(2,10*(p-1)),
  r:p=>{const n=7.5625,d=2.75;if(p<1/d)return n*p*p;if(p<2/d)return n*(p-=1.5/d)*p+.75;if(p<2.5/d)return n*(p-=2.25/d)*p+.9375;return n*(p-=2.625/d)*p+.984375}};
const DUR={salta:.45,cae:.6,desliza:.5,sello:.42,gira:.55,barre:.35,barrey:.35,crece:.4,crecey:.4,brota:.5};
function pista(Q,s){let v=Q[0][1];for(let i=1;i<Q.length;i++){const k=Q[i];if(s<k[0])break;const pv=Q[i-1][1];
  if(typeof k[1]!=='number'||typeof pv!=='number'){v=k[1];continue}
  const p=k[2]>0?cl((s-k[0])/k[2]):1;v=pv+(k[1]-pv)*E[k[3]||'o'](p)}return v}
const f3=v=>(Math.round(v*1000)/1000).toString();
function hm(v){v=((Math.round(v)%1440)+1440)%1440;return String(Math.floor(v/60)).padStart(2,'0')+':'+String(v%60).padStart(2,'0')}
function aplica(o,s){
  const k=o.k,el=o.el,a=k.a??-1e9,b=k.b??1e9;
  if(s<a||s>=b){if(o.oc!==1){el.style.visibility='hidden';o.oc=1}return}
  if(o.oc!==0){el.style.visibility='';o.oc=0}
  let x=0,y=0,r=k.r||0,sx=k.s??1,sy=sx,clip='',mov=o.mov;
  if(k.tr)for(const p in k.tr){const v=pista(k.tr[p],s);
    if(p==='x')x+=v;else if(p==='y')y+=v;else if(p==='r')r+=v;else if(p==='s'){sx*=v;sy*=v}else if(p==='sx')sx*=v;else if(p==='sy')sy*=v;
    else if(p[0]==='-')el.style.setProperty(p,typeof v==='number'?f3(v)+((k.u&&k.u[p])??''):v);
    else el.style[p]=typeof v==='number'?f3(v)+((k.u&&k.u[p])??'px'):v}
  if(k.fx&&k.a!=null){const d=k.d||DUR[k.fx]||.45,p=(s-a)/d;if(p<1){const fx=k.fx;
    if(fx==='salta'){const c=E.s(p);sx*=c;sy*=c}
    else if(fx==='cae'){if(p<.45){const q=p/.45;y+=(k.dy??-1300)*(1-q*q)}else{const u=(p-.45)/.55,w=Math.exp(-4.5*u)*Math.cos(11*u)*(1-u);
        const fy=1-.26*w;sy*=fy;sx*=1+.17*w;y+=o.h*(1-fy)/2}}
    else if(fx==='desliza'){const c=1-E.s(p);x+=(k.dx??-700)*c;y+=(k.dy??0)*c}
    else if(fx==='sello'){if(p<.36){const q=p/.36,c=3-2*q*q*q;sx*=c;sy*=c;r+=(1-q)*-12}else{const u=(p-.36)/.64,c=1-.12*Math.exp(-5*u)*Math.cos(15*u)*(1-u);sx*=c;sy*=c}}
    else if(fx==='gira'){const c=E.s(p);sx*=c;sy*=c;r+=-150*(1-c)}
    else if(fx==='barre')clip=`inset(-40px ${f3((1-E.o(p))*100)}% -40px -40px)`;
    else if(fx==='barrey')clip=`inset(-40px -40px ${f3((1-E.o(p))*100)}% -40px)`;
    else if(fx==='crece')sx*=E.b(p);
    else if(fx==='crecey'||fx==='brota')sy*=E.s(p)}}
  if(k.out&&k.b!=null){const d=k.dout||.25,q=(s-(b-d))/d;if(q>0){
    if(k.out==='encoge'){const c=Math.max(0,1-q*q*(2.7*q-1.7));sx*=c;sy*=c}
    else if(k.out==='vuela'){const c=E.i(q);x+=(k.ox??0)*c;y+=(k.oy??-1500)*c}
    else if(k.out==='cae'){y+=2400*q*q;r+=(k.ox??22)*q}}}
  if(k.osc)for(const[p,am,per,fa]of k.osc){const v=am*Math.sin(2*Math.PI*(s/per+(fa||0)));if(p==='x')x+=v;else if(p==='y')y+=v;else if(p==='r')r+=v;else{sx*=1+v;sy*=1+v}}
  if(k.tiembla)for(const[t,am,du]of k.tiembla){const u=(s-t)/du;if(u>0&&u<1){const w=am*(1-u)*(1-u);x+=w*Math.sin((s-t)*107);y+=.6*w*Math.cos((s-t)*141)}}
  if(k.pulso)for(const[t,am]of k.pulso){const u=s-t;if(u>=0&&u<.7){const c=1+am*Math.exp(-7*u)*Math.cos(18*u)*(1-u/.7);sx*=c;sy*=c}}
  if(k.aplasta)for(const[t,am]of k.aplasta){const u=s-t;if(u>=0&&u<.7){const w=am*Math.exp(-6*u)*Math.cos(16*u)*(1-u/.7),fy=1-w;sy*=fy;sx*=1+.7*w;y+=o.h*(1-fy)/2}}
  if(mov||x||y||r||sx!==1||sy!==1){el.style.transform=`translate(${f3(x)}px,${f3(y)}px) rotate(${f3(r)}deg) scale(${f3(sx)},${f3(sy)})`;o.mov=1}
  if(clip!==o.clip){el.style.clipPath=clip;o.clip=clip}
  if(k.tecla){const n=cl(Math.floor((s-k.tecla[0])*k.tecla[1]+1e-6),0,k.txt.length);if(n!==o.n){o.n=n;el.firstChild.textContent=k.txt.slice(0,n);el.lastChild.textContent=k.txt.slice(n)}}
  if(k.n){const v=pista(k.n.k,s),t=(k.n.pre||'')+(k.n.f==='hm'?hm(v):k.n.f==='2'?String(Math.round(v)).padStart(2,'0'):String(Math.round(v)))+(k.n.suf||'');if(t!==o.t){o.t=t;el.textContent=t}}
  if(k.tx){let t=k.tx[0][1];for(const q of k.tx)if(s>=q[0])t=q[1];if(t!==o.t){o.t=t;el.innerHTML=t}}
  if(k.on)for(const[a2,b2,c]of k.on)el.classList.toggle(c,s>=a2&&(b2==null||s<b2));
}
const cam=document.getElementById('cam'),viva=cam.firstElementChild,pin=viva.querySelector('.pin'),pq=pin&&pin.querySelector('.pq');
const vivos=[],quietos=[];
function arma(){
  document.querySelectorAll('[data-z]').forEach(el=>{const root=el.closest('.esc'),o={el,k:JSON.parse(el.dataset.z),h:el.offsetHeight,oc:-1,clip:''};
    if(!root||root===viva)vivos.push(o);else quietos.push([o,Number(root.dataset.s0)])});
  for(const[o,t]of quietos)aplica(o,t);
  if(D&&!pin)throw new Error('zoom: la escena no tiene portal');
}
const base=s=>[pista(CAM.x,s),pista(CAM.y,s),pista(CAM.z,s),pista(CAM.r,s)];
function camara(s){
  let[cx,cy,z,r]=base(s);const u=s-S0;let env=cl(u/.8)*CFG.resp;if(D)env*=cl((D.t0-s)/.5);
  if(env>0){cx+=env*8*Math.sin(u*1.31);cy+=env*10*Math.sin(u*.93);r+=env*.4*Math.sin(u*.71);z*=1+env*.01*Math.sin(u*1.13)}
  if(D&&s>D.t0){
    const p=cl((s-D.t0)/(D.t1-D.t0)),[x0,y0,z0,r0]=base(D.t0);
    // dónde está el portal en el mundo, con qué giro y a qué escala (lo mueven las piezas que lo llevan dentro)
    cam.style.transform='none';const q=pin.getBoundingClientRect(),q2=pq.getBoundingClientRect(),Px=q.left,Py=q.top;
    const vx=q2.left-Px,vy=q2.top-Py,rot=Math.atan2(vy,vx)*180/Math.PI,z1=1000/(D.f*Math.hypot(vx,vy));
    const ez=Math.pow(p,D.pot)-.02*Math.sin(Math.PI*cl(p/.3));
    z=p>=1?z1:Math.exp(Math.log(z0)+(Math.log(z1)-Math.log(z0))*ez);
    r=p>=1?-rot:r0+(-rot-r0)*E.io(p);
    const a0=r0*Math.PI/180,dx=(Px-x0)*z0,dy=(Py-y0)*z0,k=1-E.o(cl(p/.7));              // el detalle se va al centro del cuadro
    const sx=(Math.cos(a0)*dx-Math.sin(a0)*dy)*k,sy=(Math.sin(a0)*dx+Math.cos(a0)*dy)*k;
    const a=-r*Math.PI/180;cx=Px-(Math.cos(a)*sx-Math.sin(a)*sy)/z;cy=Py-(Math.sin(a)*sx+Math.cos(a)*sy)/z;
  }
  cam.style.transform=`translate(540px,960px) rotate(${r}deg) scale(${z}) translate(${-cx}px,${-cy}px)`;
  return z;
}
// A escalas enormes se oculta lo que queda fuera de cuadro (menos la pieza que lleva el portal).
let tops=null,podado=0;
function poda(z){
  if(!tops)tops=[...viva.children].filter(c=>!c.classList.contains('fondo')&&!(pin&&c.contains(pin)));
  if(z<2.5){if(podado){tops.forEach(c=>c.classList.remove('fuera'));podado=0}return}
  podado=1;const m=260*z;
  for(const c of tops){c.classList.remove('fuera');const q=c.getBoundingClientRect();
    if(q.right<-m||q.left>1080+m||q.bottom<-m||q.top>1920+m)c.classList.add('fuera')}
}
window.__seek=sl=>{const s=S0+sl;for(const o of vivos)aplica(o,s);poda(camara(s))};
const F=__FUENTES__;
window.__listo=Promise.all(F.map(f=>document.fonts.load(f))).then(()=>document.fonts.ready).then(()=>{
  for(const f of F)if(!document.fonts.check(f))throw new Error('zoom: falta la fuente '+f);
  arma();window.__seek(0)});
})();
"""
FUENTES = ["800 100px 'Bricolage Grotesque'", "condensed 800 100px 'Bricolage Grotesque'", "800 60px 'JetBrains Mono'"]


def S(t, tipo, dur=None, g=1.0):
    """Efecto de sonido (tipos de cli/efectos-reales.py) en el segundo t del video."""
    e = dict(t=round(t, 3), tipo=tipo)
    if dur:
        e['dur'] = round(dur, 3)
    if g != 1:
        e['g'] = g
    SFX.append(e)


# ------------------------------------------------------------------ piezas
def _attr(d):
    return " data-z='" + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('&', '&amp;').replace("'", '&#39;') + "'"


def pz(inner='', x=0, y=0, w=None, h=None, st='', cls='', og=None, zi=None, tag='div', **an):
    """Pieza: caja absoluta en (x, y) del mundo (o de su pieza madre) con su animación (ver el encabezado del módulo)."""
    assert not set(an) - _AN, set(an) - _AN
    if 'dur' in an:
        an['d'] = an.pop('dur')
    css = f'left:{round(x)}px;top:{round(y)}px;'
    if w is not None:
        css += f'width:{round(w)}px;'
    if h is not None:
        css += f'height:{round(h)}px;'
    if og:
        css += f'transform-origin:{og};'
    if zi is not None:
        css += f'z-index:{zi};'
    return f'<{tag} class="z{" " + cls if cls else ""}"{_attr(an) if an else ""} style="{css}{st}">{inner}</{tag}>'


def tit(txt, x, y, px=130, color=K, ancho=80, hl=Y, md=P, hlc=K, og='0 50%', st='', **an):
    """Titular grotesco. <i>##</i> = prefijo markdown (mono, color md) · <b>palabra</b> = bloque resaltado (color hl; hb() lo hace entrar a su tiempo)."""
    return pz(txt, x, y, cls='gr', og=og, st=f'font-size:{px}px;color:{color};font-stretch:{ancho}%;--hl:{hl};--md:{md};--hlc:{hlc};{st}', **an)


def hb(txt, t, fx='salta', **an):
    """Palabra resaltada DENTRO de un titular (en vez de <b>) que entra en su segundo t; su hueco está reservado desde antes."""
    return f'<b{_attr(dict(a=round(t, 3), fx=fx, r=-2, **an))}>{txt}</b>'


def tecla(txt, t, cps=22):
    """Texto mono que se teclea desde t (va DENTRO de mono(), tira() o cualquier pieza)."""
    return f'<span{_attr(dict(tecla=[round(t, 3), cps], txt=txt))}><span></span><span class="th">{H.escape(txt)}</span></span>'


def mono(txt, x, y, px=60, color=K, og='0 50%', st='', **an):
    return pz(txt, x, y, cls='mo', og=og, st=f'font-size:{px}px;color:{color};{st}', **an)


def tira(txt, x, y, px=90, color=C, pre='$ ', prec=L, og='0 50%', st='', **an):
    """Tira de terminal: caja negra con texto mono (txt puede ser tecla(...))."""
    p = f'<span style="color:{prec}">{pre}</span>' if pre else ''
    return pz(p + txt, x, y, cls='mo tira', og=og, st=f'font-size:{px}px;color:{color};{st}', **an)


def peg(txt, x, y, bg=Y, px=50, color=K, gr=False, og='50% 50%', st='', **an):
    """Calcomanía: etiqueta con borde y sombra dura (r = giro). gr=True la pone en grotesca en vez de mono."""
    return pz(txt, x, y, cls=('gr' if gr else 'mo') + ' peg', og=og, st=f'font-size:{px}px;background:{bg};color:{color};{st}', **an)


def sello(txt, x, y, color=P, px=90, og='50% 50%', st='', **an):
    """Sello de goma: doble borde del color del texto, sobre crema. Entra estampado (fx='sello' por defecto)."""
    an.setdefault('fx', 'sello')
    an.setdefault('r', -7)
    return pz(txt, x, y, cls='gr sel', og=og, st=f'font-size:{px}px;color:{color};{st}', **an)


def caja(x, y, w, h, bg=C, inner='', so=12, bo=8, radio=0, st='', **an):
    """Caja neobrutalista: borde negro, relleno plano y sombra dura desplazada."""
    return pz(inner, x, y, w, h, st=f'background:{bg};border:{bo}px solid {K};box-shadow:{so}px {so}px 0 var(--sm);' + (f'border-radius:{radio}px;' if radio else '') + st, **an)


def disco(x, y, d, bg=C, inner='', so=10, bo=8, st='', **an):
    """Círculo con borde y sombra dura; x, y = centro."""
    return pz(inner, x - d / 2, y - d / 2, d, d, st=f'background:{bg};border:{bo}px solid {K};border-radius:50%;box-shadow:{so}px {so}px 0 var(--sm);{st}', **an)


def barra(x, y, w, h, bg=K, st='', **an):
    """Rectángulo plano sin borde (líneas, cables, subrayados, tachones)."""
    return pz('', x, y, w, h, st=f'background:{bg};{st}', **an)


def svg(inner, w, h, vb=None, st=''):
    return f'<svg width="{w}" height="{h}" viewBox="{vb or f"0 0 {w} {h}"}" style="{st}">{inner}</svg>'


def sombra(inner, dx=10, dy=10):
    """Duplica un dibujo SVG en negro, desplazado: la sombra dura de las figuras que no son cajas."""
    return f'<g class="sh" transform="translate({dx} {dy})">{inner}</g>{inner}'


def _dientes(n, R, r, ancho=.5):
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        for da, rr in ((-.5 * ancho, r), (-.3 * ancho, R), (.3 * ancho, R), (.5 * ancho, r)):
            b = a + da * 2 * math.pi / n
            pts.append(f'{R + 4 + rr * math.cos(b):.1f},{R + 4 + rr * math.sin(b):.1f}')
    return ' '.join(pts)


def engrane(x, y, d, bg=Y, n=10, eje=K, so=10, dentro='', **an):
    """Engrane (x, y = centro). Para que gire: tr={'r': [[0, 0], [t, grados, dur, 'l']]}. eje=None lo deja sin eje (va un portal encima, en
    `dentro`, con el centro en (d/2 + 4, d/2 + 4))."""
    R = d / 2
    poly = f'<polygon points="{_dientes(n, R, R * .78)}" fill="{bg}" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>'
    hoyo = f'<circle cx="{R + 4}" cy="{R + 4}" r="{R * .26:.1f}" fill="{eje}" stroke="{K}" stroke-width="8"/>' if eje else ''
    cuerpo = svg(f'<g class="sh" transform="translate({so} {so})">{poly}</g>' if so else '', d + 8, d + 8, st='position:absolute;left:0;top:0')
    # la sombra no gira con el engrane: va en una capa fija y el dibujo en otra que rota
    tr = dict(an.pop('tr', {}))
    giro = dict(tr={'r': tr.pop('r')}) if 'r' in tr else {}
    if tr:
        an['tr'] = tr
    return pz(cuerpo + pz(svg(poly + hoyo, d + 8, d + 8), 0, 0, d + 8, d + 8, og='50% 50%', **giro) + dentro, round(x - R - 4), round(y - R - 4), d + 8, d + 8, og='50% 50%', **an)


def reloj(x, y, d, horas, cara=C, eje=K, marcas=K, so=12, ag=K, dentro='', **an):
    """Reloj de manecillas (x, y = centro). horas = pista de la hora decimal: [[0, 22], [14.99, 28, .9, 'io']] (28 = 04:00 del día
    siguiente; las manecillas dan las vueltas). eje=None deja el centro libre para un portal (en `dentro`, centro en (d/2, d/2)).
    cara puede ser una pista de colores a pasos: [[0, C], [15.2, P]]."""
    R = d / 2
    tics = ''.join(f'<line x1="{R}" y1="{14 if i % 3 else 10}" x2="{R}" y2="{R * (.2 if i % 3 else .28):.0f}" stroke="{marcas}" stroke-width="{8 if i % 3 else 14}" transform="rotate({i * 30} {R} {R})"/>'
                   for i in range(12))
    est = f'border-radius:50%;border:8px solid {K};box-shadow:{so}px {so}px 0 var(--sm);'
    cara_ = ((pz('', 0, 0, d, d, st=est, tr={'background': cara}) if isinstance(cara, list) else pz('', 0, 0, d, d, st=est + f'background:{cara};'))
             + svg(tics, d, d, st='position:absolute;left:0;top:0'))
    hk = [[k[0], k[1] * 30] + list(k[2:]) for k in horas]
    mk = [[k[0], k[1] * 360] + list(k[2:]) for k in horas]
    wh, wm = max(14, round(d * .06 / 2) * 2), max(10, round(d * .04 / 2) * 2)
    lh, lm = round(R * .5), round(R * .78)
    manos = (pz('', R - wh / 2, R - lh, wh, lh, og='50% 100%', st=f'background:{ag};', tr={'r': hk})
             + pz('', R - wm / 2, R - lm, wm, lm, og='50% 100%', st=f'background:{ag};', tr={'r': mk}))
    hub = f'<div style="position:absolute;left:{R - 17:.0f}px;top:{R - 17:.0f}px;width:34px;height:34px;border-radius:50%;background:{eje};border:6px solid {K}"></div>' if eje else ''
    return pz(cara_ + manos + hub + dentro, x - R, y - R, d, d, og='50% 50%', **an)


def marca(x, y, d, ok=True, bg=None, **an):
    """Palomita (ok) o tache dentro de un disco; x, y = centro."""
    bg = bg or (L if ok else P)
    q = d / 100
    tr = (f'<path d="M{24 * q:.1f} {52 * q:.1f} L{43 * q:.1f} {70 * q:.1f} L{77 * q:.1f} {32 * q:.1f}" fill="none" stroke="{K}" stroke-width="{13 * q:.1f}" stroke-linecap="square"/>' if ok else
          f'<path d="M{30 * q:.1f} {30 * q:.1f} L{70 * q:.1f} {70 * q:.1f} M{70 * q:.1f} {30 * q:.1f} L{30 * q:.1f} {70 * q:.1f}" fill="none" stroke="{K}" stroke-width="{13 * q:.1f}" stroke-linecap="square"/>')
    bo = 8 if d >= 90 else 6
    return pz(f'<div style="position:absolute;inset:0;border-radius:50%;background:{bg};border:{bo}px solid {K};box-shadow:{bo}px {bo}px 0 var(--sm)"></div>'
              + svg(tr, d, d, st='position:absolute;left:0;top:0'), x - d / 2, y - d / 2, d, d, og='50% 50%', **an)


def servidor(x, y, w=560, h=760, bg=C, bahias=3, leds=(L, P, Y), dentro='', **an):
    """Torre de servidor: caja con bahías (ranuras de ventilación + LED). leds = color de cada bahía (None = sin LED: ahí va
    un portal o una pieza propia). dentro = HTML extra en coordenadas de la torre."""
    hb = (h - 16 - 30) / bahias
    cu = ''
    for i in range(bahias):
        ty = round(15 + i * hb)
        cu += f'<div style="position:absolute;left:22px;right:22px;top:{ty}px;height:{round(hb - 18)}px;border:6px solid {K};background:{bg}"></div>'
        cu += ''.join(f'<div style="position:absolute;left:{52 + j * 34}px;top:{ty + round(hb * .5) - 30}px;width:14px;height:44px;background:{K}"></div>' for j in range(5))
        if leds[i % len(leds)]:
            cu += f'<div style="position:absolute;right:58px;top:{ty + round(hb * .5) - 38}px;width:60px;height:60px;border-radius:50%;background:{leds[i % len(leds)]};border:6px solid {K}"></div>'
    pies = ''.join(f'<div style="position:absolute;left:{px_}px;top:{h - 8}px;width:70px;height:30px;background:{K}"></div>' for px_ in (40, w - 126))
    return pz(pies + f'<div style="position:absolute;inset:0;background:{bg};border:8px solid {K};box-shadow:14px 14px 0 var(--sm)"></div>' + cu + dentro, x, y, w, h, og='50% 100%', **an)


def hoja(x, y, w, h, bg=C, inner='', dobla=60, **an):
    """Hoja de archivo con la esquina doblada."""
    f = dobla
    p = f'<path d="M4 4 H{w - f} L{w - 4} {f} V{h - 4} H4 Z" fill="{bg}" stroke="{K}" stroke-width="8" stroke-linejoin="miter"/>'
    d = f'<path d="M{w - f} 4 V{f} H{w - 4} Z" fill="{K}" stroke="{K}" stroke-width="8" stroke-linejoin="miter"/>'
    return pz(svg(sombra(p, 12, 12) + d, w, h, st='position:absolute;left:0;top:0') + inner, x, y, w, h, **an)


def flecha(x, y, largo, color=K, grosor=14, **an):
    """Flecha horizontal hacia la derecha (r la gira); x, y = cola."""
    g = grosor
    return pz(svg(f'<path d="M0 {g * 1.5} H{largo - g * 2}" stroke="{color}" stroke-width="{g}" fill="none"/><path d="M{largo - g * 2.4} 0 L{largo} {g * 1.5} L{largo - g * 2.4} {g * 3} Z" fill="{color}"/>',
                  largo, g * 3), x, y - g * 1.5, largo, g * 3, og='0 50%', **an)


def bucle(x, y, d, color=K, grosor=18, **an):
    """Flecha circular (reintento / cada cierto tiempo); x, y = centro. Gira con tr={'r': …}."""
    R = d / 2 - grosor
    c = d / 2
    a0, a1 = math.radians(-50), math.radians(230)
    p0 = (c + R * math.cos(a0), c + R * math.sin(a0))
    p1 = (c + R * math.cos(a1), c + R * math.sin(a1))
    arco = f'<path d="M{p0[0]:.1f} {p0[1]:.1f} A{R:.1f} {R:.1f} 0 1 1 {p1[0]:.1f} {p1[1]:.1f}" fill="none" stroke="{color}" stroke-width="{grosor}"/>'
    t = grosor * 1.7
    punta = f'<polygon points="{-t:.1f},{-t * .2:.1f} {t:.1f},{-t * .2:.1f} 0,{t * 1.3:.1f}" fill="{color}" transform="translate({p0[0]:.1f} {p0[1]:.1f}) rotate({-50 + 180})"/>'
    return pz(svg(arco + punta, d, d), x - d / 2, y - d / 2, d, d, og='50% 50%', **an)


def icono(nombre, x, y, d, bg=C, **an):
    """Íconos sueltos del estilo (x, y = centro, d = tamaño): luna, campana, candado, foco, cursor, rayo."""
    s = f'stroke="{K}" stroke-width="8" stroke-linejoin="round"'
    D = {
        'luna': f'<path d="M62 8 A44 44 0 1 0 92 70 A36 36 0 0 1 62 8 Z" fill="{bg}" {s}/>',
        'campana': (f'<path d="M50 10 C28 10 22 30 22 50 L22 62 L10 78 H90 L78 62 V50 C78 30 72 10 50 10 Z" fill="{bg}" {s}/>'
                    f'<path d="M40 82 A10 10 0 0 0 60 82 Z" fill="{K}" {s}/>'),
        'candado': (f'<path d="M30 46 V30 A20 20 0 0 1 70 30 V46" fill="none" stroke="{K}" stroke-width="12"/>'
                    f'<rect x="14" y="44" width="72" height="50" fill="{bg}" {s}/>'),
        'foco': (f'<path d="M50 8 A30 30 0 0 0 32 62 V72 H68 V62 A30 30 0 0 0 50 8 Z" fill="{bg}" {s}/>'
                 f'<rect x="36" y="76" width="28" height="14" fill="{K}" {s}/>'),
        'cursor': f'<path d="M20 8 L20 78 L38 62 L50 92 L64 86 L52 58 L78 58 Z" fill="{bg}" {s}/>',
        'rayo': f'<path d="M58 6 L22 56 H46 L40 94 L78 42 H54 Z" fill="{bg}" {s}/>',
    }[nombre]
    return pz(svg(sombra(D, 6, 6), d, d, vb='0 0 100 100'), x - d / 2, y - d / 2, d, d, og='50% 50%', **an)


# ------------------------------------------------------------------ fondos (solo degradados CSS de corte duro: nítidos a cualquier escala)
def fondo(color, patron='puntos', tinta=None):
    t = tinta or K
    if patron == 'puntos':
        bg = f'radial-gradient(circle,{t} 0 7px,transparent 7.5px) 0 0/60px 60px,{color}'
    elif patron == 'cuadricula':
        bg = (f'linear-gradient({t} 0 6px,transparent 6px) 0 0/360px 360px,linear-gradient(90deg,{t} 0 6px,transparent 6px) 0 0/360px 360px,'
              f'linear-gradient({t} 0 2px,transparent 2px) 0 0/72px 72px,linear-gradient(90deg,{t} 0 2px,transparent 2px) 0 0/72px 72px,{color}')
    elif patron == 'circuito':
        bg = (f'radial-gradient(circle,{color} 0 9px,{t} 9.5px 19px,transparent 19.5px) 0 0/240px 300px,'
              f'radial-gradient(circle,{color} 0 9px,{t} 9.5px 19px,transparent 19.5px) 120px 150px/240px 300px,'
              f'linear-gradient(90deg,transparent 116px,{t} 116px 124px,transparent 124px) 0 0/240px 300px,'
              f'linear-gradient(transparent 146px,{t} 146px 154px,transparent 154px) 0 0/240px 300px,{color}')
    elif patron == 'rayas':
        bg = f'repeating-linear-gradient(135deg,{t} 0 14px,transparent 14px 84px),{color}'
    else:
        bg = color
    return f'<div class="fondo" style="background:{bg}"></div>'


# ------------------------------------------------------------------ escenas y video
class Escena:
    def __init__(s, pid, S0, S1, color, patron, tinta, zambullida, sombra):
        s.id, s.S0, s.S1, s.color, s.sombra = pid, S0, S1, color, sombra
        s.fondo = fondo(color, patron, tinta)
        s.partes, s.P = [], None
        s.t_z = round(S1 - zambullida, 3)       # segundo en que empieza la zambullida al portal
        s.C = dict(x=[[S0, 540]], y=[[S0, 960]], z=None, r=[[S0, 0]])
        s.resp = 1

    def __iadd__(s, h):
        s.partes.append(h)
        return s

    def cam(s, x=None, y=None, z=None, r=None, resp=None):
        """Pistas de la cámara: x, y = punto del mundo al centro del cuadro; z = escala; r = giro. En las escenas a las que se
        entra por un portal todas deben valer 540 / 960 / 1 / 0 en S0 (identidad). resp = cuánto «respira» sola (0–1)."""
        for k, v in (('x', x), ('y', y), ('z', z), ('r', r)):
            if v is not None:
                s.C[k] = v
        if resp is not None:
            s.resp = resp

    def portal(s, x, y, d=None, w=None, rot=0, bo=8, so=8, pot=2.3, **an):
        """El detalle por el que se entra a la escena siguiente. Devuelve la pieza (se puede meter dentro de otra pieza: la
        cámara mide en cada cuadro dónde quedó, con qué giro y a qué escala). x, y = centro (enteros).
        d = diámetro interior de un portal redondo (dentro cabe el cuadro 9:16 girado `rot` grados) ·
        w = ancho interior de un portal rectangular 9:16. La escala final de la cámara es 1/f."""
        assert s.P is None, 'una escena solo tiene un portal'
        assert x == round(x) and y == round(y)
        if d:
            assert d % 2 == 0
            f = d * .985 * 9 / math.hypot(9, 16) / 1080
            ww = hh = d
            radio = 'border-radius:50%;'
        else:
            assert w % 2 == 0 and (w * 16 / 9) % 2 == 0, 'ancho par y alto par (w múltiplo de 18)'
            f = w / 1080
            ww, hh = w + 4, round(w * 16 / 9) + 4      # la ventana es 2 px más grande por lado: su orilla nunca cae justo en la del cuadro
            radio = ''
            if rot:                                    # un portal rectangular gira entero (ventana y contenido)
                an['r'] = an.get('r', 0) + rot
                rot = 0
        s.P = dict(f=f, pot=pot)
        dentro = (f'<div class="pt" style="left:{bo}px;top:{bo}px;width:{ww}px;height:{hh}px;{radio}">'
                  f'<div class="pin" style="left:{ww // 2}px;top:{hh // 2}px;transform:rotate({rot}deg)">'
                  f'<i class="pq"></i><div class="pe" style="transform:translate({-540 * f:.6f}px,{-960 * f:.6f}px) scale({f:.8f})">{TOKEN}</div></div></div>')
        return pz(dentro, x - ww // 2 - bo, y - hh // 2 - bo, ww + 2 * bo, hh + 2 * bo, og='50% 50%',
                  st=f'background:{K};{radio}' + (f'box-shadow:{so}px {so}px 0 var(--sm);' if so else ''), **an)


class Video:
    """Un video Zoom: lista de escenas contiguas de 0 a fin, miga de la pestaña y salida a disco."""

    def __init__(s, out, rel, pre, fin, tab, prof=2):
        s.out, s.rel, s.pre, s.fin, s.tab, s.prof = os.path.abspath(out), rel, pre, fin, tab, prof
        s.E, s.migas = [], []
        del SFX[:]

    def escena(s, pid, S0, S1, color, patron='puntos', tinta=None, zambullida=.75, sombra=K):
        """Escena de S0 a S1 con su color dominante. zambullida = segundos que dura la entrada al portal; sombra = color de las
        sombras duras (en fondos negros conviene un gris)."""
        e = Escena(pid, S0, S1, color, patron, tinta, zambullida, sombra)
        s.E.append(e)
        return e

    def miga(s, t, txt):
        s.migas.append((t, txt))

    def cabecera(s):
        """Pestaña fija (no hace zoom): archivo · número · tema, y debajo la miga markdown de la sección. Es función del tiempo
        global, así que es idéntica en las dos páginas de cada empalme."""
        a, n, tema = s.tab
        seg = 'display:inline-block;border:6px solid #0A0A0A;padding:12px 18px 13px;margin-right:-6px;line-height:1;'
        fila = (f'<span class="mo" style="{seg}background:{K};color:{C};font-size:38px">{a}</span>'
                f'<span class="mo" style="{seg}background:{Y};font-size:38px">{n}</span>'
                f'<span class="gr" style="{seg}background:{C};font-size:40px;font-stretch:86%;padding-top:10px;padding-bottom:11px">{tema}</span>')
        h = pz(fila, 40, 44, st=f'white-space:nowrap;box-shadow:8px 8px 0 var(--sm);display:flex;align-items:stretch')
        M = sorted(s.migas)
        for i, (t, txt) in enumerate(M):
            fin = M[i + 1][0] if i + 1 < len(M) else None
            an = dict(a=t, fx='desliza', dx=-520, dur=.4, r=-2)
            if fin is not None:
                an['b'] = fin
            h += peg(txt, 44, 136, bg=C, px=44, og='0 50%', **an)
        return h

    def _esc(s, k, prof, viva=False):
        e = s.E[k]
        cu = ''.join(e.partes)
        if e.P:
            assert k + 1 < len(s.E), f'{e.id}: portal sin escena siguiente'
            sig = s.E[k + 1]
            dentro = s._esc(k + 1, prof - 1) if prof > 0 else f'<div class="esc" style="--sm:{sig.sombra}">{sig.fondo}</div>'
            assert cu.count(TOKEN) == 1, f'{e.id}: el portal debe agregarse una vez a la escena'
            cu = cu.replace(TOKEN, dentro)
        else:
            assert k == len(s.E) - 1, f'{e.id}: falta el portal'
        return f'<div class="esc" data-s0="{e.S0}" style="--sm:{e.sombra}">{e.fondo}{cu}</div>'

    def pagina(s, k):
        e = s.E[k]
        cam = dict(e.C)
        if cam['z'] is None:      # empuje por defecto: aterriza (1 → 1.035 frenando) y sigue lento hasta la zambullida
            cam['z'] = [[e.S0, 1], [e.S0, 1.035, .6, 'o'], [e.S0 + .6, 1.07, max(.1, e.t_z - e.S0 - .6), 'l']]
        cfg = dict(S0=e.S0, cam=cam, resp=e.resp, dive=dict(t0=e.t_z, t1=e.S1, **e.P) if e.P else None)
        js = JS.replace('__CFG__', json.dumps(cfg)).replace('__FUENTES__', json.dumps(FUENTES))
        return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body style="background:{e.color}">'
                f'<div id="cam">{s._esc(k, s.prof, True)}</div><div id="cab">{s.cabecera()}</div>\n<script>{js}</script></body></html>')

    def escribe(s, ids=None):
        """Escribe las páginas <pre><id>.html, lista.json ([[html, dur, webm, 2], …] para la captura), overlays.json y efectos.json."""
        os.makedirs(s.out, exist_ok=True)
        E = s.E
        assert abs(E[0].S0) < 1e-6 and abs(E[-1].S1 - s.fin) < 1e-6, 'las escenas deben cubrir 0 → fin'
        for a, b in zip(E, E[1:]):
            assert abs(a.S1 - b.S0) < 1e-6, f'hueco entre {a.id} y {b.id}'
            assert abs(b.S0 * 10 - round(b.S0 * 10)) < 1e-6, f'{b.id}: los cortes van en décimas de segundo (caen en un cuadro a 30 y 60 cps)'
            for p, v in (('x', 540), ('y', 960), ('r', 0)):
                assert b.C[p][0][1] == v, f'{b.id}: la cámara debe empezar en identidad ({p})'
            assert b.C['z'] is None or b.C['z'][0][1] == 1, f'{b.id}: la cámara debe empezar en z = 1'
        sfx = list(SFX)
        for e in E[:-1]:           # el sonido de cada zambullida: tensión que sube y golpe al aterrizar
            sfx.append(dict(t=e.t_z, tipo='riser', dur=round(e.S1 - e.t_z, 3), g=.55))
            sfx.append(dict(t=e.S1, tipo='bum', g=.8))
        lista, ovs = [], []
        for k, e in enumerate(E):
            fin = s.fin if k == len(E) - 1 else round(e.S1 + COLA, 2)
            nombre = f'{s.pre}{e.id}'
            ruta = os.path.join(s.out, nombre + '.html')
            if not ids or any(e.id.startswith(i) for i in ids):
                open(ruta, 'w').write(s.pagina(k))
            lista.append([ruta, round(fin - e.S0, 2), os.path.join(s.out, nombre + '.webm'), 2])
            ovs.append(dict(file=f'{s.rel}/{nombre}.webm', html=f'{s.rel}/{nombre}.html', start=round(e.S0, 2), end=round(fin, 2), trimIn=0, scale=1, position='center'))
        json.dump(lista, open(os.path.join(s.out, 'lista.json'), 'w'), indent=1, ensure_ascii=False)
        json.dump(ovs, open(os.path.join(s.out, 'overlays.json'), 'w'), indent=1, ensure_ascii=False)
        json.dump(sorted(sfx, key=lambda q: q['t']), open(os.path.join(s.out, 'efectos.json'), 'w'), indent=0, ensure_ascii=False)
        print(f'{len(E)} páginas · {len(sfx)} efectos · {s.out}')
        return ovs
