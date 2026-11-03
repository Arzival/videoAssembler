"""Estilo «Monólogo»: tipografía cinética brutalista/suiza en blanco y negro con UN acento rojo, como los títulos de un
documental de autor. Grotesca enorme y apretada (Inter Tight 900) que llena la retícula palabra por palabra al ritmo de la
voz, cifras gigantes en Anton, etiquetas en JetBrains Mono, reglas finas, palabras que se tachan con una línea roja,
máscaras que revelan el texto. Grano de película, viñeta y leve temblor de proyector. Cero ilustración figurativa: solo
símbolos de trazo (barra de progreso, cursor, reloj de líneas, cuadros de una retícula).

Corte entre páginas: duro, con una inversión de un cuadro (flash negativo) al entrar; dentro de la página el fondo puede
invertirse (negro ↔ hueso ↔ rojo) con `fondos=[(t, 'k'|'w'|'r')]` y todo el texto cambia de color con él (currentColor).

Todo se calcula en __seek (sin animaciones CSS/WAAPI). Tiempos: segundos del video final; cada página fija su inicio con
nueva(S0) y los ayudantes convierten a tiempo local.

    nueva(S0)
    el(html, x, y, i, o, fx, d, w, cls, st, r, fxo)   pieza; fx: cut|mask|maskl|slam|drop|type (r = letras/s); fxo: cut|masku
    G(txt, x, y, size, i, o, fit=w)                 grotesca 900 en mayúsculas; fit=w la escala para llenar exactamente w px
    A(txt, …)                                       cifra en Anton          M(txt, …)  etiqueta mono
    tache(txt, t, d)                                span que se tacha en rojo en t (dura d)
    num(keys, x, y, size, i, o, suf, dec)           contador: keys = [[t, v], [t, v, dur]]
    regla(x, y, w, i, d, o)                         línea fina que se dibuja      barra(x, y, w, h, keys, i, o)  barra (0–1)
    reloj(x, y, r, keys, i, o)                      reloj de trazo; keys = [[t, minutos del día], [t, min, dur]]
    retícula(x, y, n, cols, lado, gap, t0, paso, i, o, rojos)   cuadros que aparecen uno a uno
    cursor(x, y, h, i, o)                           bloque que parpadea
    page(body, dur, S0, fondos, seccion, numero)    página opaca 1080×1920
    subtitulos(G, dur, ocultar)                     capa transparente de subtítulos (y 1340–1520)
Zonas: cabecera (DEBUG/NN, sección, regla) y < 270 · texto x 60–1000, y 280–1300 · subtítulos 1340–1520 · libre y > 1600.
"""
import html as H
import json

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;600;800;900&family=Anton'
         '&family=JetBrains+Mono:wght@400;700&display=block" rel="stylesheet">')
ROJO = '#e3261d'
_S0 = [0.0]


def nueva(S0):
    _S0[0] = S0


def L(t):
    return round(t - _S0[0], 3)


def el(html, x, y, i, o=None, fx='cut', d=.35, w=None, cls='', st='', r=None, fxo='cut', fit=None):
    a = f'data-i="{L(i)}" data-fx="{fx}" data-d="{d}" data-fxo="{fxo}"' + (f' data-o="{L(o)}"' if o is not None else '')
    a += (f' data-r="{r}"' if r else '') + (f' data-fit="{fit}"' if fit else '')
    s = f'left:{x}px;top:{y}px;' + (f'width:{w}px;' if w else '') + st
    return f'<div class="el {cls}" {a} style="{s}">{html}</div>'


def G(txt, x, y, size, i, o=None, fx='mask', d=.35, fit=None, color=None, cls='', st='', fxo='cut', w=None):
    c = f'color:{color};' if color else ''
    return el(txt, x, y, i, o, fx, d, w, cls=f'g {cls}', st=f'font-size:{size}px;{c}{st}', fxo=fxo, fit=fit)


def A(txt, x, y, size, i, o=None, fx='slam', d=.3, fit=None, color=None, cls='', st='', fxo='cut'):
    c = f'color:{color};' if color else ''
    return el(txt, x, y, i, o, fx, d, None, cls=f'an {cls}', st=f'font-size:{size}px;{c}{st}', fxo=fxo, fit=fit)


def M(txt, x, y, size, i, o=None, fx='type', r=40, color=None, cls='', st='', w=None, fxo='cut'):
    c = f'color:{color};' if color else ''
    return el(txt, x, y, i, o, fx, .3, w, cls=f'mo {cls}', st=f'font-size:{size}px;{c}{st}', r=r, fxo=fxo)


def tache(txt, t, d=.3):
    return f'<span class="tc" data-k="{json.dumps([L(t), d])}">{txt}</span>'


def num(keys, x, y, size, i, o=None, suf='', pre='', dec=0, color=None, cls='an', fx='cut', fit=None):
    k = json.dumps([[L(a[0])] + list(a[1:]) for a in keys])
    c = f'color:{color};' if color else ''
    return el(f"<span data-n='{k}' data-dec=\"{dec}\" data-suf=\"{H.escape(suf)}\" data-pre=\"{H.escape(pre)}\">{pre}0{suf}</span>",
              x, y, i, o, fx, .3, cls=cls, st=f'font-size:{size}px;{c}', fit=fit)


def regla(x, y, w, i, d=.4, o=None, grosor=3, color=None):
    c = f'background:{color};' if color else ''
    return el(f'<div class="rg" data-k="{json.dumps([L(i), d])}" style="height:{grosor}px;{c}"></div>', x, y, i, o, w=w)


def barra(x, y, w, h, keys, i, o=None, color=None, borde=True):
    k = json.dumps([[L(a[0])] + list(a[1:]) for a in keys])
    c = f'background:{color};' if color else ''
    b = 'outline:3px solid currentColor;outline-offset:6px;' if borde else ''
    return el(f"<div class='br' data-b='{k}' style='height:{h}px;{c}'></div>", x, y, i, o, w=w, st=b + f'height:{h}px;')


def reloj(x, y, r, keys, i, o=None, color=None):
    k = json.dumps([[L(a[0])] + list(a[1:]) for a in keys])
    marcas = ''.join(f'<line x1="0" y1="{-r + 4}" x2="0" y2="{-r + (22 if h % 3 == 0 else 12)}" transform="rotate({h * 30})"/>' for h in range(12))
    c = color or 'currentColor'
    svg = (f'<svg width="{2 * r + 8}" height="{2 * r + 8}" viewBox="{-r - 4} {-r - 4} {2 * r + 8} {2 * r + 8}" '
           f'stroke="{c}" stroke-linecap="square" fill="none"><circle r="{r}" stroke-width="4"/><g stroke-width="4">{marcas}</g>'
           f'<line class="hh" x1="0" y1="0" x2="0" y2="{-r * .5}" stroke-width="9"/><line class="mm" x1="0" y1="0" x2="0" y2="{-r * .8}" '
           f'stroke-width="5" stroke="{ROJO}"/></svg>')
    return el(f"<div data-reloj='{k}'>{svg}</div>", x, y, i, o)


def reticula(x, y, n, cols, lado, gap, t0, paso, i, o=None, rojos=(), hueco=False):
    out = ''
    for k in range(n):
        cx, cy = x + (k % cols) * (lado + gap), y + (k // cols) * (lado + gap)
        st = (f'width:{lado}px;height:{lado}px;' + (f'background:{ROJO};' if k in rojos else
              ('border:4px solid currentColor;' if hueco else 'background:currentColor;')))
        out += el('', cx, cy, t0 + k * paso, o, 'cut', st=st)
    return out


def cursor(x, y, h, i, o=None, color=None):
    c = f'background:{color};' if color else ''
    return el(f'<div class="cu" style="width:{int(h * .55)}px;height:{h}px;{c}"></div>', x, y, i, o)


CSS = """*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden}
body{--bg:#0b0b0b;--fg:#f1eee6;background:var(--bg);color:var(--fg)}
body.w{--bg:#f1eee6;--fg:#0b0b0b}body.r{--bg:#e3261d;--fg:#f1eee6}
#st{position:absolute;inset:0;background:var(--bg);color:var(--fg)}
.el{position:absolute;white-space:nowrap;will-change:transform,clip-path}
.g{font-family:'Inter Tight',sans-serif;font-weight:900;text-transform:uppercase;letter-spacing:-.045em;line-height:.86}
.an{font-family:'Anton',sans-serif;line-height:.9;letter-spacing:-.01em}
.mo{font-family:'JetBrains Mono',monospace;font-weight:400;letter-spacing:.02em;line-height:1.3;white-space:pre}
.rj{color:#e3261d}body.r .rj{color:#0b0b0b}
.tc{position:relative;display:inline-block}
.tc::after{content:'';position:absolute;left:-2%;top:50%;height:.11em;width:calc(var(--k,0)*104%);background:#e3261d;transform:translateY(-50%)}
body.r .tc::after{background:#0b0b0b}
.rg{width:calc(var(--k,0)*100%);background:currentColor}
.br{background:currentColor;width:0}
.cu{background:currentColor}
#hd{position:absolute;left:60px;right:80px;top:170px;height:70px;font-family:'JetBrains Mono',monospace;font-size:26px;letter-spacing:.12em;text-transform:uppercase;display:flex;justify-content:space-between;align-items:flex-end}
#hd::after{content:'';position:absolute;left:0;right:0;bottom:-18px;height:2px;background:currentColor;opacity:.55}
#hd b{font-weight:700}#hd .s{opacity:.75}
#nz{position:absolute;inset:0;width:1080px;height:1920px;pointer-events:none;opacity:.10;mix-blend-mode:overlay}
#vg{position:absolute;inset:0;pointer-events:none;background:radial-gradient(120% 75% at 50% 45%,transparent 55%,rgba(0,0,0,.45))}
#fl{position:absolute;inset:0;pointer-events:none;background:#000;opacity:0}
#iv{position:absolute;inset:0;pointer-events:none;background:#fff;mix-blend-mode:difference;display:none}
"""

JS = r"""
const els=[...document.querySelectorAll('.el')].map(e=>({e,i:+e.dataset.i,o:e.dataset.o!=null?+e.dataset.o:null,fx:e.dataset.fx,
 d:+e.dataset.d,fxo:e.dataset.fxo,r:+(e.dataset.r||0),txt:e.dataset.fx==='type'?e.innerHTML:null}));
const ks=[...document.querySelectorAll('[data-k]')].map(e=>({e,k:JSON.parse(e.dataset.k)}));
const ns=[...document.querySelectorAll('[data-n]')].map(e=>({e,k:JSON.parse(e.dataset.n),dec:+e.dataset.dec,suf:e.dataset.suf,pre:e.dataset.pre}));
const bs=[...document.querySelectorAll('[data-b]')].map(e=>({e,k:JSON.parse(e.dataset.b)}));
const rs=[...document.querySelectorAll('[data-reloj]')].map(e=>({e,k:JSON.parse(e.dataset.reloj),h:e.querySelector('.hh'),m:e.querySelector('.mm')}));
const cus=[...document.querySelectorAll('.cu')];
const ex=p=>p<=0?0:p>=1?1:1-Math.pow(2,-10*p);
const cl=p=>Math.max(0,Math.min(1,p));
const kv=(K,t)=>{let v=K[0][1];for(let j=0;j<K.length;j++){const [a,b,d]=K[j];if(t<a)break;const pv=j?K[j-1][1]:b;v=d?pv+(b-pv)*ex(cl((t-a)/d)):b}return v};
const hs=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const st=document.getElementById('st'),nz=document.getElementById('nz'),cx=nz.getContext('2d'),fl=document.getElementById('fl'),iv=document.getElementById('iv');
const img=cx.createImageData(270,480);
function grano(f){const d=img.data;let s=f*9301+49297;for(let p=0;p<d.length;p+=4){s=(s*1103515245+12345)&0x7fffffff;const v=(s>>16)&255;d[p]=d[p+1]=d[p+2]=v;d[p+3]=255}cx.putImageData(img,0,0)}
window.__seek=t=>{
 const f=Math.floor(t*30+1e-6);
 let bg='k';for(const [a,c] of FONDOS){if(t>=a)bg=c}document.body.className=bg;
 for(const x of els){const s=x.e.style;let vis=t>=x.i,p=ex(cl((t-x.i)/x.d));
  let out=0;if(x.o!=null&&t>=x.o){if(x.fxo==='masku'){out=ex(cl((t-x.o)/.25));if(out>=1)vis=false}else vis=false}
  s.display=vis?'':'none';if(!vis)continue;
  let tr='',cp='none';
  if(x.fx==='mask'){cp=p>=1?'none':`inset(calc(${(1-p)*130}% - .35em) -20% -20% -20%)`;tr=`translateY(${(1-p)*.35}em)`}
  else if(x.fx==='maskl'){cp=p>=1?'none':`inset(-.4em ${(1-p)*100}% -20% -20%)`}
  else if(x.fx==='slam'){tr=`scale(${1+.35*(1-p)})`}
  else if(x.fx==='drop'){cp=p>=1?'none':`inset(-.4em -20% ${(1-p)*100}% -20%)`;tr=`translateY(${-(1-p)*.3}em)`}
  else if(x.fx==='type'){const n=Math.floor((t-x.i)*x.r);x.e.innerHTML=x.txt.slice(0,n)}
  if(out>0)cp=`inset(-.4em -20% ${out*100}% -20%)`;
  s.clipPath=cp;s.transform=tr}
 for(const x of ks){x.e.style.setProperty('--k',ex(cl((t-x.k[0])/x.k[1])))}
 for(const x of ns){const v=kv(x.k,t);x.e.textContent=x.pre+v.toFixed(x.dec)+x.suf}
 for(const x of bs){x.e.style.width=(kv(x.k,t)*100)+'%'}
 for(const x of rs){const m=kv(x.k,t);x.m.setAttribute('transform',`rotate(${m*6})`);x.h.setAttribute('transform',`rotate(${m*.5})`)}
 for(const c of cus){c.style.visibility=Math.floor(t*1.8)%2?'hidden':'visible'}
 // proyector: temblor de cuadro, parpadeo y grano
 const j=Math.floor(t*24);st.style.transform=`translate(${(hs(j)-.5)*2.4}px,${(hs(j+7)-.5)*2.4+(hs(Math.floor(t*3))>.93?3:0)}px)`;
 fl.style.opacity=(hs(j*3)*.035).toFixed(3);grano(f);
 iv.style.display=(ENTRA&&t<.067)?'block':'none'};
window.__listo=document.fonts.load('900 100px "Inter Tight"').then(()=>Promise.all([document.fonts.load('400 100px Anton'),
 document.fonts.load('400 30px "JetBrains Mono"'),document.fonts.load('700 30px "JetBrains Mono"')])).then(()=>document.fonts.ready).then(()=>{
 if(!document.fonts.check('900 100px "Inter Tight"')||!document.fonts.check('400 100px Anton'))throw new Error('faltan fuentes');
 for(const e of document.querySelectorAll('[data-fit]')){e.style.display='';const w=+e.dataset.fit,fs=parseFloat(e.style.fontSize);
  e.style.fontSize=(fs*w/e.scrollWidth).toFixed(2)+'px'}
 window.__seek(0)});
"""


def page(body, dur, S0, fondos=((0, 'k'),), seccion='', numero='01', entra=True):
    fd = json.dumps([[L(a) if a else 0, c] for a, c in fondos])
    hd = f'<div id="hd"><span><b>DEBUG</b>/{numero}</span><span class="s">{seccion}</span></div>'
    return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body class="{fondos[0][1]}">'
            f'<div id="st">{hd}{body}</div><canvas id="nz" width="270" height="480"></canvas><div id="vg"></div><div id="fl"></div>'
            f'<div id="iv"></div><script>const FONDOS={fd},DUR={dur},ENTRA={str(entra).lower()};{JS}</script></body></html>')


def subtitulos(G, dur, ocultar=()):
    """Capa transparente: Inter Tight 800 en caja negra, palabra activa subrayada en rojo."""
    data = json.dumps([dict(i=round(g['ini'], 2), f=round(g['fin'], 2), w=[[H.escape(w), round(a, 2), round(b, 2)] for w, a, b in g['w']])
                       for g in G], ensure_ascii=False)
    css = ("*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:transparent}"
           "#s{position:absolute;left:70px;right:150px;top:1350px;height:170px;display:flex;align-items:center;justify-content:center;text-align:center}"
           "#s span.l{display:inline;font-family:'Inter Tight',sans-serif;font-weight:800;font-size:62px;line-height:1.3;color:#f1eee6;"
           "background:#0b0b0b;padding:4px 18px;box-decoration-break:clone;-webkit-box-decoration-break:clone;letter-spacing:-.02em}"
           "#s i{font-style:normal;padding-bottom:2px}#s i.on{box-shadow:inset 0 -8px 0 #e3261d}")
    js = (f"const G={data},O={json.dumps([list(r) for r in ocultar])};const el=document.getElementById('s');window.__cps=10;"
          "window.__seek=s=>{s=Math.floor(s*10+1e-6)/10;if(O.some(([a,b])=>s>=a&&s<b)){el.innerHTML='';return}"
          "const k=G.findIndex(g=>s>=g.i&&s<g.f);if(k<0){el.innerHTML='';return}"
          "const g=G[k];let on=-1;g.w.forEach(([w,a],j)=>{if(s>=a-.05)on=j});"
          "el.innerHTML='<span class=l>'+g.w.map(([w],j)=>`<i class=\"${j===on?'on':''}\">${w}</i>`).join(' ')+'</span>'};"
          "window.__listo=document.fonts.load('800 60px \"Inter Tight\"').then(()=>document.fonts.ready).then(()=>{if(!document.fonts.check('800 60px \"Inter Tight\"'))throw new Error('falta Inter Tight')});"
          "window.__seek(0);")
    return f'<!doctype html><html><head><meta charset=utf-8>{FONTS}<style>{css}</style></head><body><div id=s></div><script>{js}</script></body></html>'
