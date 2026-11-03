"""Estilo «Depurador»: el video ES una sesión de depuración en un IDE oscuro y sobrio. La historia se cuenta como si
depuráramos al propio dev: código que se teclea línea por línea, la línea actual resaltada que avanza (step over),
breakpoints rojos que se encienden en cada golpe, panel WATCH con variables que cambian (con destello ámbar al cambiar),
CALL STACK, consola con logs/advertencias/errores, tooltips de valor con el cursor, diffs y barras de medición.
Paleta apagada (grafito), un acento ámbar y el rojo del breakpoint. JetBrains Mono para el código, IBM Plex Sans para los
titulares. Pensado para la serie «Debug» (temas serios de devs).

Nada se desvanece: cada página es opaca y entra «repintándose» de arriba abajo (los paneles se revelan detrás de una línea
de barrido ámbar); la barra de depuración de arriba es continua entre páginas (su estado usa tiempo GLOBAL).
Todo se calcula en __seek(t) (sin animaciones CSS/WAAPI), así que las capturas en paralelo no pierden piezas.
Tiempos: segundos del video final. Cada página fija su inicio con nueva(S0); los ayudantes convierten a tiempo local.

    nueva(S0)                                   empieza una página (¡antes de crear piezas!)
    el(html, x, y, i, o, fx, d, w, h)           pieza posicionada. fx: cut|type|wipe|split|up|pop (type: r letras/s)
    pane(x, y, w, h, titulo, i, body)           panel del IDE (los hijos van en coordenadas del panel, debajo del encabezado)
    bloque([(html, t), …], x, y, n0)            código tecleado con números de línea → (html, [y de cada línea])
    K/S/N/C/F/V(txt)                            resaltado de sintaxis (palabra clave, cadena, número, comentario, función, variable)
    resalte(keys, w) · bp(x, y, i, hits)        línea actual que salta [(t, y)] · breakpoint con pulso en cada `hits`
    watch(x, y, nombre, keys, w)                fila del WATCH: keys = [(t, 'valor', 'cls')] (cls: ok|mal|amb|dim)
    log(x, y, t, nivel, texto)                  línea de consola (info|warn|err|ok|in)
    titular(txt, x, y, size, i)                 titular grande (Plex Sans), entra con barrido
    numero(x, y, size, keys, …) · barra(x, y, w, h, keys)   contador y barra animados (keys = [(t, valor[, dur])])
    tooltip(x, y, html, i, o) · cursor(keys, clics)          valor al pasar el cursor · flecha del mouse [(t, x, y[, dur])]; STOP = (452, 178)
    stream(x, y, w, lineas, i, o, r, n)         código que la IA escribe sola (n filas visibles, r líneas/s)
    page(body, S0, dur, archivo, estados)       página opaca 1080×1920. estados = [(t global, 'run'|'pause'|'step'|'stop'|'exit', 'detalle')]
    subtitulos(G, dur) · tarjeta_final(t0, n)

Zonas: barra de depuración y 150–250 · contenido x 60–1000 / y 280–1300 · subtítulos y 1340–1520 · libre y > 1600.
"""
import html as H
import json

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700;800'
         '&family=IBM+Plex+Sans:wght@500;700&display=block" rel="stylesheet">')
AMB, ROJO, VERDE, GRIS = '#e0a84a', '#e5534b', '#7fae7a', '#6b7380'
_S0 = [0.0]
_ID = [0]


def nueva(S0):
    _S0[0] = S0


def L(t):
    return round(t - _S0[0], 3)


def _j(x):
    return H.escape(json.dumps(x, ensure_ascii=False), quote=True)


def el(html, x, y, i, o=None, fx='cut', d=.25, w=None, h=None, cls='', st='', r=None, extra=''):
    a = f'data-i="{L(i)}" data-fx="{fx}" data-d="{d}"' + (f' data-o="{L(o)}"' if o is not None else '') + (f' data-r="{r}"' if r else '')
    s = f'left:{x}px;top:{y}px;' + (f'width:{w}px;' if w else '') + (f'height:{h}px;' if h else '') + st
    return f'<div class="el {cls}" {a} {extra} style="{s}">{html}</div>'


# ------------------------------------------------------------------ sintaxis
K = lambda s: f'<span class=k>{s}</span>'
S = lambda s: f'<span class=s>{s}</span>'
N = lambda s: f'<span class=n>{s}</span>'
C = lambda s: f'<span class=c>{s}</span>'
F = lambda s: f'<span class=f>{s}</span>'
V = lambda s: f'<span class=v>{s}</span>'


def pane(x, y, w, h, titulo, i, body='', o=None, cls='', extra_tit=''):
    """Panel con encabezado; `body` en coordenadas del panel (0,0 = esquina bajo el encabezado)."""
    head = f'<div class="ph"><span>{titulo}</span>{extra_tit}</div>'
    return el(f'{head}<div class="pb">{body}</div>', x, y, i, o, 'split', .22, w, h, cls=f'pane {cls}')


def bloque(lineas, x=0, y=20, n0=1, lh=52, r=46, gutter=True):
    """lineas = [(html, t)]; t=None → línea vacía (solo número). Devuelve (html, ys)."""
    out, ys = [], []
    t_prev = None
    for k, (src, t) in enumerate(lineas):
        yy = y + k * lh
        ys.append(yy)
        tt = t if t is not None else (t_prev if t_prev is not None else 0)
        t_prev = tt
        if gutter:
            out.append(el(str(n0 + k), x, yy, tt, cls='gut', w=56))
        if src:
            out.append(el(src, x + 84, yy, tt, fx='type', r=r, cls='code'))
    return ''.join(out), ys


def resalte(keys, w=900, x=0, lh=52, i=None):
    """Barra de «línea actual» que salta de línea en línea: keys = [(t, y)]."""
    k = [[L(t), x, y - 6, .09] for t, y in keys]
    return el('', 0, 0, i if i is not None else keys[0][0], cls='hl mv', st=f'width:{w}px;height:{lh}px;', extra=f'data-k="{_j(k)}"')


def bp(x, y, i, hits=()):
    """Breakpoint (punto rojo en el canal) que pulsa en cada tiempo de `hits`."""
    return el('<i class=dot></i><i class="ring hit" data-k="' + _j([L(t) for t in hits]) + '"></i>', x, y + 10, i, fx='pop', d=.2, cls='bp')


def watch(x, y, nombre, keys, w=880, i=None):
    k = [[L(t), v, c] for t, v, c in keys]
    t0 = i if i is not None else keys[0][0]
    return el(f'<span class=wn>{nombre}</span><span class=eq> = </span><span class="wv" data-k="{_j(k)}"></span>', x, y, t0,
              fx='wipe', d=.2, cls='wrow', w=w)


_NIV = {'info': ('›', 'li'), 'warn': ('▲', 'lw'), 'err': ('✕', 'le'), 'ok': ('✓', 'lo'), 'in': ('❯', 'lin')}


def log(x, y, t, nivel, texto, w=880, r=60):
    s, c = _NIV[nivel]
    return el(f'<b>{s}</b> <span>{texto}</span>', x, y, t, fx='type', r=r, cls=f'log {c}', w=w)


def titular(txt, x, y, size, i, o=None, color='#eef0f3', w=None, fx='wipe', d=.3, st=''):
    return el(txt, x, y, i, o, fx, d, w, cls='tit', st=f'font-size:{size}px;color:{color};{"white-space:normal;" if w else ""}{st}')


def numero(x, y, size, keys, i=None, dec=0, pre='', suf='', color='#eef0f3', fam='sans', o=None):
    k = [[L(t), v] + ([dd] if dd else []) for t, v, *rest in keys for dd in [rest[0] if rest else None]]
    t0 = i if i is not None else keys[0][0]
    inner = f'<span class="num" data-k="{_j(k)}" data-dec="{dec}" data-pre="{H.escape(pre)}" data-suf="{H.escape(suf)}"></span>'
    return el(inner, x, y, t0, o, fx='cut', cls=f'nm {fam}', st=f'font-size:{size}px;color:{color};')


def barra(x, y, w, h, keys, color=AMB, i=None, o=None, fondo='#20242b', etiqueta='', cls=''):
    k = [[L(t), v] + ([rest[0]] if rest else []) for t, v, *rest in keys]
    t0 = i if i is not None else keys[0][0]
    inner = f'<div class="bt" style="background:{fondo}"></div><div class="bf" data-k="{_j(k)}" style="background:{color}"></div>'
    return el(inner + (f'<div class="bl">{etiqueta}</div>' if etiqueta else ''), x, y, t0, o, 'wipe', .2, w, h, cls=f'bar {cls}')


def tooltip(x, y, html, i, o=None, w=None):
    return el(html, x, y, i, o, 'pop', .16, w, cls='tip')


def cursor(keys, clics=()):
    k = [[L(t), x, y] + ([rest[0]] if rest else []) for t, x, y, *rest in keys]
    svg = ('<svg width="44" height="56" viewBox="0 0 22 28"><path d="M1 1 L1 22 L6.5 17 L10.5 26 L14 24.5 L10 15.8 L17 15.8 Z" '
           'fill="#f1f2f4" stroke="#0d0f12" stroke-width="1.6" stroke-linejoin="round"/></svg>')
    ring = f'<i class="cring hit" data-k="{_j([L(t) for t in clics])}"></i>'
    return el(ring + svg, 0, 0, keys[0][0], cls='cur mv', extra=f'data-k="{_j(k)}"')


def stream(x, y, w, lineas, i, o=None, r=7.0, n=8, lh=44):
    return el('', x, y, i, o, 'cut', cls='stream', w=w, h=n * lh,
              extra=f'data-l="{_j(lineas)}" data-n="{n}" data-sr="{r}" data-lh="{lh}"')


# ------------------------------------------------------------------ página
BASE = r"""
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#0d0f12}
.pg{position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 30%,#14171c,#0b0d10 75%);overflow:hidden}
.pg:before{content:'';position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.012) 0 1px,transparent 1px 3px);pointer-events:none}
.el{position:absolute;white-space:nowrap}
#bar{position:absolute;left:60px;top:150px;width:940px;height:96px;border:1px solid #262b33;background:#121418;border-radius:10px}
#bar .lg{position:absolute;left:24px;top:22px;font:800 34px 'JetBrains Mono',monospace;color:#eef0f3;letter-spacing:2px}
#bar .lg b{color:#e0a84a}
#bar .ic{position:absolute;left:226px;top:24px;font:400 34px 'JetBrains Mono',monospace;color:#56606c}
#bar .ic i{font-style:normal;display:inline-block;width:40px;text-align:center}#bar .ic i.on{color:#e0a84a}
#st{position:absolute;right:22px;top:26px;font:700 24px 'JetBrains Mono',monospace;color:#9aa3ae;padding:6px 14px;border-radius:6px;background:#1a1d23;letter-spacing:1px}
#st.run{color:#7fae7a}#st.pause{color:#0d0f12;background:#e5534b}#st.step{color:#0d0f12;background:#e0a84a}#st.stop{color:#eef0f3;background:#3a3f48}#st.exit{color:#7fae7a}
#tab{position:absolute;left:60px;top:258px;font:400 22px 'JetBrains Mono',monospace;color:#6b7380;letter-spacing:1px}
#tab b{color:#c9d1d9;font-weight:400;border-bottom:2px solid #e0a84a;padding-bottom:4px}
#rd{position:absolute;left:0;width:1080px;height:3px;background:#e0a84a;box-shadow:0 0 18px 2px rgba(224,168,74,.55);display:none;z-index:50}
.pane{border:1px solid #262b33;background:#13161a;border-radius:10px;overflow:hidden}
.pane .ph{height:48px;border-bottom:1px solid #22262d;padding:0 22px;display:flex;align-items:center;justify-content:space-between;
 font:700 21px 'JetBrains Mono',monospace;color:#6b7380;letter-spacing:3px;text-transform:uppercase;background:#111317}
.pane .pb{position:absolute;left:0;top:48px;right:0;bottom:0}
.pane.focus{border-color:#e0a84a}
.gut{font:400 30px/52px 'JetBrains Mono',monospace;color:#3d444e;text-align:right}
.code{font:400 32px/52px 'JetBrains Mono',monospace;color:#c9d1d9;white-space:pre}
.k{color:#8fa1b3}.s{color:#a3be8c}.n{color:#d08770}.c{color:#5c6370;font-style:italic}.f{color:#e0a84a}.v{color:#c9d1d9}
.typing:after{content:'';display:inline-block;width:.55em;height:1em;background:#e0a84a;vertical-align:-.12em;margin-left:2px}
.hl{background:rgba(224,168,74,.09);border-left:4px solid #e0a84a}
.bp .dot{position:absolute;left:0;top:0;width:28px;height:28px;border-radius:50%;background:#e5534b;box-shadow:0 0 0 3px #13161a}
.bp .ring{position:absolute;left:14px;top:14px;width:28px;height:28px;margin:-14px 0 0 -14px;border-radius:50%;border:3px solid #e5534b;display:none}
.wrow{font:400 31px/56px 'JetBrains Mono',monospace;color:#c9d1d9;overflow:hidden}
.wn{color:#8fa1b3}.eq{color:#4b525c}
.wv{padding:2px 8px;border-radius:5px}
.wv.ok{color:#7fae7a}.wv.mal{color:#e5534b}.wv.amb{color:#e0a84a}.wv.dim{color:#6b7380}
.wv.chg{background:rgba(224,168,74,.22)}
.log{font:400 28px/46px 'JetBrains Mono',monospace;color:#aab2bd;overflow:hidden}
.log b{font-weight:700;display:inline-block;width:30px}
.li b{color:#6b7380}.lw{color:#e0c07a}.lw b{color:#e0a84a}.le{color:#f08a84}.le b{color:#e5534b}.lo b{color:#7fae7a}.lin b{color:#e0a84a}
.tit{font-family:'IBM Plex Sans',sans-serif;font-weight:700;line-height:1.02;letter-spacing:-1px}
.nm.sans{font-family:'IBM Plex Sans',sans-serif;font-weight:700;letter-spacing:-2px;line-height:1}
.nm.mono{font-family:'JetBrains Mono',monospace;font-weight:800;line-height:1}
.bar{border-radius:6px;overflow:hidden}
.bar .bt,.bar .bf{position:absolute;left:0;top:0;bottom:0}.bar .bt{right:0}
.bar .bl{position:absolute;left:18px;top:50%;transform:translateY(-50%);font:700 26px 'JetBrains Mono',monospace;color:#0d0f12}
.tip{font:400 27px/1.35 'JetBrains Mono',monospace;color:#d6dbe1;background:#1d2128;border:1px solid #3a404a;border-radius:8px;padding:12px 18px;
 box-shadow:0 14px 30px rgba(0,0,0,.45)}
.tip b{color:#e0a84a;font-weight:700}
.cur{z-index:40}.cur svg{position:absolute;left:0;top:0;filter:drop-shadow(0 4px 6px rgba(0,0,0,.5))}
.cring{position:absolute;left:4px;top:4px;width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;border:3px solid #e0a84a;display:none}
.stream{overflow:hidden;font:400 26px 'JetBrains Mono',monospace;color:#7d8794}
.stream div{position:absolute;left:0;white-space:nowrap}
.sq{width:96px;height:96px;border:1px solid #2c323b;border-radius:8px;background:#171a1f;font:700 22px 'JetBrains Mono',monospace;color:#6b7380;
 display:flex;align-items:flex-end;padding:8px 10px}
.sq:before{content:'';position:absolute;left:10px;top:12px;width:30px;height:5px;background:#e0a84a;border-radius:2px;box-shadow:0 12px 0 #3a404a,0 24px 0 #3a404a}
.tag{font:700 24px 'JetBrains Mono',monospace;padding:8px 16px;border-radius:6px;border:1px solid #3a404a;color:#c9d1d9;background:#181b20}
.tag.amb{border-color:#e0a84a;color:#e0a84a}.tag.mal{border-color:#e5534b;color:#e5534b}
.dl{font:400 30px/50px 'JetBrains Mono',monospace;padding-left:16px;border-radius:4px}
.dl.add{background:rgba(127,174,122,.12);color:#a9cfa4}.dl.del{background:rgba(229,83,75,.12);color:#f08a84;text-decoration:line-through;text-decoration-color:rgba(240,138,132,.6)}
.squig{background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='6'%3E%3Cpath d='M0 5 Q3 0 6 5 T12 5' fill='none' stroke='%23e0a84a' stroke-width='1.6'/%3E%3C/svg%3E") repeat-x bottom;padding-bottom:6px}
.rule{height:1px;background:#262b33}
"""

JS = r"""
const E=[...document.querySelectorAll('.el')].map(n=>{const d=n.dataset,o={n,i:+d.i,o:d.o!==undefined?+d.o:null,fx:d.fx,d:+d.d||.25,r:+d.r||40};
 if(o.fx==='type'){o.tx=[];const w=document.createTreeWalker(n,NodeFilter.SHOW_TEXT);let x;while(x=w.nextNode())o.tx.push([x,x.data]);o.len=o.tx.reduce((a,b)=>a+b[1].length,0)}
 return o});
const parseK=n=>JSON.parse(n.dataset.k);
const MV=[...document.querySelectorAll('.mv')].map(n=>({n,k:parseK(n)}));
const NUM=[...document.querySelectorAll('.num')].map(n=>({n,k:parseK(n),dec:+n.dataset.dec,pre:n.dataset.pre,suf:n.dataset.suf}));
const BF=[...document.querySelectorAll('.bf')].map(n=>({n,k:parseK(n)}));
const WV=[...document.querySelectorAll('.wv')].map(n=>({n,k:parseK(n),c:-2}));
const HIT=[...document.querySelectorAll('.hit')].map(n=>({n,k:parseK(n)}));
const ST=[...document.querySelectorAll('.stream')].map(n=>({n,l:JSON.parse(n.dataset.l),N:+n.dataset.n,r:+n.dataset.sr,lh:+n.dataset.lh}));
const eo=p=>1-Math.pow(1-Math.max(0,Math.min(1,p)),3);
const STATUS=window.ESTADOS||[];const stEl=document.getElementById('st');
const LBL={run:'▶ EJECUTANDO',pause:'❚❚ PAUSADO',step:'⤼ PASO A PASO',stop:'■ DETENIDO',exit:'✓ TERMINADO'};
const IC=document.querySelectorAll('#bar .ic i');
const RD=document.getElementById('rd');
window.__seek=t=>{
 for(const o of E){const n=o.n;const on=t>=o.i-1e-6&&(o.o===null||t<o.o);n.style.display=on?'':'none';if(!on)continue;
  const p=Math.max(0,Math.min(1,(t-o.i)/o.d)),e=eo(p);
  if(o.fx==='type'){let b=Math.floor((t-o.i)*o.r+1e-6);for(const [x,s] of o.tx){const c=Math.max(0,Math.min(s.length,b));x.data=s.slice(0,c);b-=s.length}
   n.classList.toggle('typing',Math.floor((t-o.i)*o.r)<o.len)}
  else if(o.fx==='wipe')n.style.clipPath=p<1?`inset(-10px ${(1-e)*100}% -10px -10px)`:'';
  else if(o.fx==='split')n.style.clipPath=p<1?`inset(0 0 ${(1-e)*100}% 0)`:'';
  else if(o.fx==='up'){n.style.clipPath=p<1?`inset(${(1-e)*100}% -20px -20px -20px)`:'';n.style.transform=`translateY(${(1-e)*36}px)`}
  else if(o.fx==='pop')n.style.transform=`scale(${p<1?.6+.4*e+Math.sin(p*Math.PI)*.12:1})`}
 for(const m of MV){const k=m.k;let x=k[0][1],y=k[0][2];
  for(let j=1;j<k.length;j++){const [kt,nx,ny,dd]=k[j];if(t<kt)break;const p=eo((t-kt)/(dd||.35));x=x+(nx-x)*p;y=y+(ny-y)*p}
  m.n.style.transform=`translate(${x}px,${y}px)`}
 for(const u of NUM){const k=u.k;let v=k[0][1];for(let j=1;j<k.length;j++){const [kt,nv,dd]=k[j];if(t<kt)break;v=v+(nv-v)*eo((t-kt)/(dd||.6))}
  u.n.textContent=u.pre+v.toFixed(u.dec)+u.suf}
 for(const b of BF){const k=b.k;let v=k[0][1];for(let j=1;j<k.length;j++){const [kt,nv,dd]=k[j];if(t<kt)break;v=v+(nv-v)*eo((t-kt)/(dd||.6))}
  b.n.style.width=(v*100)+'%'}
 for(const w of WV){let c=-1;for(let j=0;j<w.k.length;j++)if(t>=w.k[j][0]-1e-6)c=j;
  if(c!==w.c){w.c=c;w.n.innerHTML=c<0?'':w.k[c][1];w.n.className='wv '+(c<0?'':w.k[c][2]||'')}
  w.n.classList.toggle('chg',c>0&&t-w.k[c][0]<.5)}
 for(const h of HIT){let a=-1;for(const kt of h.k)if(t>=kt&&t-kt<.55)a=t-kt;
  if(a<0){h.n.style.display='none';continue}h.n.style.display='block';const p=a/.55;h.n.style.transform=`scale(${1+p*1.8})`;h.n.style.borderWidth=(3*(1-p)+.5)+'px'}
 for(const s of ST){const k=Math.max(0,Math.floor((t-+s.n.dataset.i)*s.r));let h='';
  for(let j=0;j<s.N;j++){const idx=k-s.N+1+j;if(idx<0)continue;const line=s.l[idx%s.l.length];h+=`<div style="top:${j*s.lh}px">${line}</div>`}
  s.n.innerHTML=h}
 let cs=null;for(const s of STATUS)if(t>=s[0]-1e-6)cs=s;
 if(cs&&stEl){const txt=LBL[cs[1]]+(cs[2]?' · '+cs[2]:'');if(stEl.textContent!==txt)stEl.textContent=txt;stEl.className=cs[1];
  IC.forEach((n,j)=>n.classList.toggle('on',(cs[1]==='run'&&j===0)||(cs[1]==='pause'&&j===0)||(cs[1]==='step'&&j===1)||(cs[1]==='stop'&&j===4)))}
 if(RD){const p=t/.24;if(window.ENTRA&&p<1){RD.style.display='block';RD.style.top=(240+eo(p)*1180)+'px'}else RD.style.display='none'}
};
window.__listo=Promise.all(['400 30px "JetBrains Mono"','700 30px "JetBrains Mono"','800 30px "JetBrains Mono"','700 60px "IBM Plex Sans"'].map(f=>document.fonts.load(f)))
 .then(()=>document.fonts.ready).then(()=>{if(!document.fonts.check('400 30px "JetBrains Mono"'))throw new Error('falta JetBrains Mono');window.__seek(0)});
"""


def page(body, S0, dur, archivo='sesion.js', estados=((0, 'run', ''),), entra=True, otras=()):
    """Página opaca. estados en tiempo GLOBAL: [(t, 'run'|'pause'|'step'|'stop'|'exit', 'detalle')]."""
    est = [[L(t), m, d] for t, m, d in estados]
    tabs = ' &nbsp; '.join([f'<b>{H.escape(archivo)}</b>'] + [H.escape(x) for x in otras])
    chrome = ('<div id="bar"><div class="lg">DEBUG<b>_</b></div><div class="ic"><i>▶</i><i>⤼</i><i>⤓</i><i>⤒</i><i>■</i></div>'
              '<div id="st"></div></div>' f'<div id="tab">{tabs}</div><div id="rd"></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{BASE}</style></head><body>'
            f'<div class="pg">{chrome}{body}</div>'
            f'<script>window.ESTADOS={json.dumps(est, ensure_ascii=False)};window.ENTRA={str(bool(entra)).lower()};</script>'
            f'<script>{JS}</script></body></html>')


def tarjeta_final(t0, n):
    """Cierre: «Process finished with exit code 0» y la ficha DEBUG #NN · SÍGUEME."""
    return (log(60, 300, t0, 'ok', 'proceso terminado con código 0', r=70)
            + el('', 60, 380, t0 + .45, fx='wipe', d=.3, w=940, cls='rule')
            + titular('DEBUG', 60, 470, 210, t0 + .5, fx='wipe', d=.35)
            + titular(f'#{n:02d}', 64, 700, 120, t0 + .75, color=AMB, fx='wipe')
            + el('una serie sobre lo que los devs<br>vivimos y casi no decimos', 66, 870, t0 + 1.0, fx='type', r=70, cls='code',
                 st='color:#9aa3ae;font-size:34px;line-height:50px;white-space:normal;width:900px')
            + el('SÍGUEME', 60, 1060, t0 + 1.5, fx='pop', d=.22, cls='tag amb', st='font-size:44px;padding:16px 30px'))


def subtitulos(G, dur, ocultar=()):
    """Capa transparente: línea de comentario de código; la palabra activa en ámbar, las dichas en claro, las que vienen en gris."""
    data = json.dumps([dict(i=round(g['ini'], 2), f=round(g['fin'], 2), w=[[H.escape(w), round(a, 2), round(b, 2)] for w, a, b in g['w']]) for g in G],
                      ensure_ascii=False)
    css = ("*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:transparent}"
           "#s{position:absolute;left:60px;right:140px;top:1350px;height:170px;display:flex;align-items:center;justify-content:center;text-align:center}"
           "#s span.l{display:inline;font:700 60px/1.3 'JetBrains Mono',monospace;color:#eef0f3;background:rgba(13,15,18,.92);padding:6px 20px;"
           "border-left:6px solid #e0a84a;box-decoration-break:clone;-webkit-box-decoration-break:clone}"
           "#s i{font-style:normal}#s i.on{color:#e0a84a}#s i.fut{color:#7d8794}")
    js = (f"const G={data},O={json.dumps([list(r) for r in ocultar])};const el=document.getElementById('s');window.__cps=10;"
          "window.__seek=s=>{s=Math.floor(s*10+1e-6)/10;if(O.some(([a,b])=>s>=a&&s<b)){el.innerHTML='';return}"
          "const k=G.findIndex(g=>s>=g.i&&s<g.f);if(k<0){el.innerHTML='';return}"
          "const g=G[k];let on=-1;g.w.forEach(([w,a],j)=>{if(s>=a-.05)on=j});"
          "el.innerHTML='<span class=l>'+g.w.map(([w],j)=>`<i class=\"${j===on?'on':(j>on?'fut':'')}\">${w}</i>`).join(' ')+'</span>'};"
          "window.__listo=document.fonts.load('700 60px \"JetBrains Mono\"').then(()=>document.fonts.ready).then(()=>{if(!document.fonts.check('700 60px \"JetBrains Mono\"'))throw new Error('falta JetBrains Mono')});"
          "window.__seek(0);")
    return f"<!doctype html><html><head><meta charset=utf-8>{FONTS}<style>{css}</style></head><body><div id=s></div><script>{js}</script></body></html>"
