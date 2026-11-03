"""Estilo «Informe»: periodismo de datos sobre papel, como un reportaje largo de un diario serio (serie Debug).

Papel hueso con retícula de columnas apenas visible, titulares en serif (Newsreader), datos en sans (IBM Plex Sans) y
etiquetas en mono (IBM Plex Mono); tinta negra y UN solo acento rojo óxido. Las gráficas se trazan con precisión (barras
que crecen, líneas que se dibujan, flecha de brecha), las citas llevan comillas grandes, los subrayados son sobrios y las
notas al pie numeradas citan la fuente. La cabecera del diario queda fija arriba.

Movimiento: cada página es un tramo del documento; la cámara se desliza por él (cam) y entre páginas el documento hace
scroll: el contenido sale hacia arriba y el de la siguiente entra desde abajo sobre el mismo papel. Nada se desvanece.
Todo se calcula en __seek (sin animaciones CSS/WAAPI). Tiempos: segundos del video final; nueva(S0) fija el inicio.

    nueva(S0)
    el(html, x, y, i, o=None, fx='up', d=.35, w=None, st='')   pieza en coordenadas del documento
        fx: up (sube y se revela) | wipe (de izq. a der.) | type (r letras/s) | draw (trazos SVG con pathLength=1)
            grow (barra en x) | growy (barra en y) | num (contador, ver num()) | cut | dot | rot (agujas)
    titular, dek, dato, etiqueta, num, barra, regla, nota, cita, marca (span subrayado), reloj, svg
    page(body, S0, S1, cam=[(t, y, dur)], entra=True, sale=True, cabecera='…')  → HTML opaco 1080×1920
    subtitulos(G, dur)                                         → capa transparente (y 1340–1520)
Zonas: cabecera y < 250, texto principal x 60–1000 / y 280–1300 de pantalla, subtítulos 1340–1520, libre y > 1600.
"""
import html as H
import json

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;0,6..72,700;'
         '1,6..72,400;1,6..72,500&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=block" rel="stylesheet">')
PAPEL, TINTA, OXIDO, GRIS, LINEA = '#f1ece2', '#161513', '#a63d2a', '#8a8378', '#d9d1c2'
_S0 = [0.0]


def nueva(S0):
    _S0[0] = S0


def L(t):
    return round(t - _S0[0], 3)


def el(html, x, y, i, o=None, fx='up', d=.35, w=None, st='', cls='', extra=''):
    a = f'data-i="{L(i)}" data-fx="{fx}" data-d="{d}"' + (f' data-o="{L(o)}"' if o is not None else '')
    s = f'left:{x}px;top:{y}px;' + (f'width:{w}px;' if w else '') + st
    return f'<div class="el {cls}" {a} {extra} style="{s}">{html}</div>'


def titular(txt, x, y, size, i, o=None, w=940, fx='up', d=.45, color=TINTA, it=False, st=''):
    return el(txt, x, y, i, o, fx, d, w, f'font-size:{size}px;color:{color};{"font-style:italic;" if it else ""}{st}', 'ser')


def dek(txt, x, y, size, i, o=None, w=900, fx='up', d=.4, color='#3b3833', st=''):
    return el(txt, x, y, i, o, fx, d, w, f'font-size:{size}px;color:{color};{st}', 'ser it')


def dato(txt, x, y, size, i, o=None, w=None, fx='up', d=.35, color=TINTA, st=''):
    return el(txt, x, y, i, o, fx, d, w, f'font-size:{size}px;color:{color};{st}', 'san')


def etiqueta(txt, x, y, i, o=None, size=26, color=GRIS, fx='wipe', d=.35, w=None, st=''):
    return el(txt, x, y, i, o, fx, d, w, f'font-size:{size}px;color:{color};{st}', 'mon')


def num(v0, v1, x, y, size, i, d=1.0, dec=0, suf='', pref='', fmt='', color=TINTA, o=None, st=''):
    """Contador; fmt='hhmm' muestra minutos como hora (v = minutos desde las 00:00)."""
    ex = f'data-v="{json.dumps([v0, v1])}" data-dec="{dec}" data-suf="{H.escape(suf)}" data-pref="{H.escape(pref)}" data-fmt="{fmt}"'
    return el('', x, y, i, o, 'num', d, None, f'font-size:{size}px;color:{color};{st}', 'ser num', ex)


def barra(x, y, w, h, i, d=.8, color=TINTA, o=None, fx='grow', st=''):
    return el('', x, y, i, o, fx, d, w, f'height:{h}px;background:{color};{st}', 'bar')


def regla(x, y, w, i, d=.5, color=TINTA, grosor=2, o=None):
    return barra(x, y, w, grosor, i, d, color, o, 'wipe')


def nota(n, txt, x, y, i, w=900, o=None):
    """Nota al pie numerada (regla corta encima)."""
    return (regla(x, y, 160, i, .3, GRIS, 1, o) +
            el(f'<sup>{n}</sup> {txt}', x, y + 14, i + .15, o, 'up', .35, w, 'font-size:25px;color:#55504a;line-height:1.35', 'san'))


def cita(txt, x, y, size, i, o=None, w=900, color=TINTA):
    """Cita con comilla grande en óxido."""
    return (el('“', x - 10, y - size * .55, i, o, 'cut', .2, None, f'font-size:{size * 2.4}px;color:{OXIDO};line-height:1', 'ser') +
            titular(txt, x + size * .9, y, size, i + .12, o, w - int(size * .9), it=True))


def marca(txt, i, color=OXIDO, sub=False):
    """Span para meter en un titular: subrayado de marcatextos sobrio que se traza en i (sub=True: solo línea fina)."""
    return f'<span class="mk{" sub" if sub else ""}" data-i="{L(i)}" data-fx="mark" data-d=".45" style="--mk:{color}">{txt}</span>'


def color_en(txt, i, color=OXIDO):
    """Span que cambia a `color` en i."""
    return f'<span class="ce" data-i="{L(i)}" data-fx="col" data-d=".2" style="--ce:{color}">{txt}</span>'


def svg(cuerpo, x, y, w, h, i, d=.8, o=None, fx='draw', vb=None):
    """SVG en el documento; los trazos con pathLength="1" se dibujan (fx draw)."""
    vb = vb or f'0 0 {w} {h}'
    return el(f'<svg width="{w}" height="{h}" viewBox="{vb}" overflow="visible">{cuerpo}</svg>', x, y, i, o, fx, d)


def reloj(x, y, r, i, horas, o=None):
    """Reloj analógico de línea fina. horas = [(t, hora_decimal)] (p. ej. (0, 2.75) = 2:45); las agujas giran entre llaves."""
    hh = json.dumps([[L(t), (h % 12) * 30] for t, h in horas])
    mm = json.dumps([[L(t), h * 360] for t, h in horas])
    ticks = ''.join(f'<line x1="{r}" y1="{6 if k % 3 else 0}" x2="{r}" y2="{18 if k % 3 else 26}" stroke="{TINTA}" stroke-width="{2 if k % 3 else 4}" '
                    f'transform="rotate({k * 30} {r} {r})"/>' for k in range(12))
    cara = (f'<svg width="{2 * r}" height="{2 * r}" overflow="visible"><circle cx="{r}" cy="{r}" r="{r - 1}" fill="none" stroke="{TINTA}" '
            f'stroke-width="2" pathLength="1" class="tr"/>{ticks}</svg>')
    aguja = lambda largo, gros, col, rot: (f'<div class="ag" data-i="{L(i)}" data-fx="rot" data-rot=\'{rot}\' style="left:{r - gros / 2}px;'
                                          f'top:{r - largo}px;width:{gros}px;height:{largo}px;background:{col};transform-origin:50% 100%"></div>')
    return el(cara + aguja(r * .52, 6, TINTA, hh) + aguja(r * .8, 3, OXIDO, mm) +
              f'<div style="position:absolute;left:{r - 7}px;top:{r - 7}px;width:14px;height:14px;border-radius:50%;background:{TINTA}"></div>',
              x, y, i, o, 'draw', .6, 2 * r, f'height:{2 * r}px')


CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{PAPEL}}}
#pp{{position:absolute;inset:0;background:{PAPEL};overflow:hidden}}
#gr{{position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0 59px,rgba(60,45,20,.055) 59px 60px,transparent 60px 220px,rgba(60,45,20,.055) 220px 221px,transparent 221px 180px);}}
#gr i{{position:absolute;top:0;bottom:0;width:1px;background:rgba(60,45,20,.06)}}
#grano{{position:absolute;inset:0;opacity:.32;mix-blend-mode:multiply}}
#doc{{position:absolute;left:0;top:0;width:1080px;height:1920px;will-change:transform}}
.el{{position:absolute;visibility:hidden;line-height:1.08}}
.ser{{font-family:'Newsreader',serif;font-weight:600;letter-spacing:-.01em;font-optical-sizing:auto}}
.ser.it,.it{{font-style:italic;font-weight:400}}
.san{{font-family:'IBM Plex Sans',sans-serif;font-weight:500;line-height:1.25}}
.mon{{font-family:'IBM Plex Mono',monospace;font-weight:500;letter-spacing:.08em;text-transform:uppercase;line-height:1.2}}
.num{{font-variant-numeric:lining-nums tabular-nums;font-weight:600;white-space:nowrap}}
.bar{{transform-origin:0 50%}}
.mk{{background:linear-gradient(var(--mk),var(--mk)) 0 88%/0% 22% no-repeat;padding:0 .04em}}
.mk.sub{{background-size:0% 5px;background-position:0 96%}}
.ce{{transition:none}}
svg .tr,svg [pathLength]{{stroke-dasharray:1;stroke-dashoffset:1}}
.ag{{position:absolute}}
#cabf{{position:absolute;left:0;right:0;top:0;height:236px;background:{PAPEL}}}
#cab{{position:absolute;left:60px;right:80px;top:96px;height:150px}}
#cab .t{{position:absolute;left:0;top:0;font-family:'Newsreader',serif;font-weight:700;font-size:64px;letter-spacing:.02em;color:{TINTA}}}
#cab .t b{{color:{OXIDO};font-weight:700}}
#cab .s{{position:absolute;right:0;top:20px;font-family:'IBM Plex Mono',monospace;font-size:24px;letter-spacing:.12em;color:{GRIS};text-transform:uppercase;text-align:right;line-height:1.5}}
#cab .r1{{position:absolute;left:0;right:0;top:92px;height:3px;background:{TINTA}}}
#cab .r2{{position:absolute;left:0;right:0;top:100px;height:1px;background:{TINTA}}}
sup{{font-size:.6em;color:{OXIDO};font-weight:600}}
"""

JS = r"""
const E=[...document.querySelectorAll('[data-i]')].map(e=>{const d=e.dataset;return{e,i:+d.i,o:d.o!=null?+d.o:1e9,fx:d.fx||'up',d:+(d.d||.35),
 r:+(d.r||30),txt:d.fx==='type'?e.innerHTML:null,v:d.v?JSON.parse(d.v):null,dec:+(d.dec||0),suf:d.suf||'',pref:d.pref||'',fmt:d.fmt||'',
 rot:d.rot?JSON.parse(d.rot):null,tr:d.fx==='draw'?[...e.querySelectorAll('[pathLength]')]:null}});
const ez=x=>x<=0?0:x>=1?1:1-Math.pow(1-x,3),ei=x=>x<=0?0:x>=1?1:x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,
 ein=x=>x<=0?0:x>=1?1:x*x*x;
const doc=document.getElementById('doc');
function cam(T){let y=0;for(const[t,y1,d]of CAM){if(T<t)break;y=y+(y1-y)*ei((T-t)/d)}return y}
function lerpK(K,T){if(T<=K[0][0])return K[0][1];for(let k=1;k<K.length;k++)if(T<K[k][0]){const[a,va]=K[k-1],[b,vb]=K[k];return va+(vb-va)*ei((T-a)/(b-a))}return K[K.length-1][1]}
const hhmm=m=>{m=Math.floor(m);const h=Math.floor(m/60)%24,mi=m%60;return String(h).padStart(2,'0')+':'+String(mi).padStart(2,'0')};
window.__seek=T=>{
 let off=-cam(T);
 if(ENTRA)off+=SCROLL*(1-ez(T/.42));
 if(SALE)off-=SCROLL*ein((T-(DUR-.38))/.38);
 doc.style.transform=`translateY(${off.toFixed(1)}px)`;
 for(const x of E){const e=x.e,vis=T>=x.i&&T<x.o;
  if(x.fx==='mark'||x.fx==='col'){const p=vis?ez((T-x.i)/x.d):0;
   if(x.fx==='mark')e.style.backgroundSize=e.classList.contains('sub')?`${p*100}% 5px`:`${p*100}% 22%`;else e.style.color=p>=.5?'var(--ce)':'';continue}
  if(!vis){e.style.visibility='hidden';continue}
  e.style.visibility='visible';const p=ez((T-x.i)/x.d);
  switch(x.fx){
   case 'up':e.style.transform=`translateY(${(36*(1-p)).toFixed(1)}px)`;e.style.clipPath=p<1?`inset(${((1-p)*100).toFixed(1)}% -20% -20% -20%)`:'none';break;
   case 'wipe':e.style.clipPath=p<1?`inset(-20% ${((1-p)*100).toFixed(1)}% -20% -2%)`:'none';break;
   case 'grow':e.style.transform=`scaleX(${p})`;break;
   case 'growy':e.style.transformOrigin='50% 100%';e.style.transform=`scaleY(${p})`;break;
   case 'dot':e.style.transform=`scale(${p})`;break;
   case 'type':{const n=Math.floor((T-x.i)*x.r);const plain=x.txt;e.innerHTML=plain.slice(0,Math.min(plain.length,n));break}
   case 'num':{const v=x.v[0]+(x.v[1]-x.v[0])*ei((T-x.i)/x.d);e.textContent=x.pref+(x.fmt==='hhmm'?hhmm(v):v.toFixed(x.dec))+x.suf;break}
   case 'draw':{const q=ei((T-x.i)/x.d);for(const s of x.tr)s.style.strokeDashoffset=(1-q).toFixed(4);break}
   case 'rot':{e.style.transform=`rotate(${lerpK(x.rot,T).toFixed(2)}deg)`;break}
  }}
};
window.__listo=Promise.all(['600 60px Newsreader','italic 400 60px Newsreader','500 30px "IBM Plex Sans"','500 30px "IBM Plex Mono"']
 .map(f=>document.fonts.load(f))).then(()=>document.fonts.ready).then(()=>{if(!document.fonts.check('600 60px Newsreader'))throw new Error('falta Newsreader')});
window.__seek(0);
"""

GRANO = ('<svg id="grano" width="1080" height="1920"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7"/>'
         '<feColorMatrix values="0 0 0 0 .35 0 0 0 0 .3 0 0 0 0 .22 0 0 0 .55 0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>')


def page(body, S0, S1, cam=(), entra=True, sale=True, cabecera='Informe · Nº 01<br>IA y productividad', scroll=1500):
    """Página opaca: S0–S1 en segundos del video final (la cola de 0.1 s bajo la siguiente queda en papel limpio).
    cam = [(t, y, dur)]: la cámara baja a y (px del documento) desde t en dur s."""
    dur = round(S1 - S0, 3)
    cfg = (f'const DUR={dur},ENTRA={str(entra).lower()},SALE={str(sale).lower()},SCROLL={scroll},'
           f'CAM={json.dumps([[L(t), y, d] for t, y, d in cam])};')
    cols = ''.join(f'<i style="left:{60 + k * 192}px"></i>' for k in range(6))
    cab = (f'<div id="cabf"></div><div id="cab"><div class="t">DEBUG<b>.</b></div><div class="s">{cabecera}</div><div class="r1"></div><div class="r2"></div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>'
            f'<div id="pp"><div id="gr" style="background:none">{cols}</div>{GRANO}<div id="doc">{body}</div>{cab}</div>'
            f'<script>{cfg}{JS}</script></body></html>')


def subtitulos(G, dur, ocultar=()):
    """Capa transparente: texto de pie de foto en sans oscuro sobre una franja de papel con filete; palabra activa en óxido."""
    data = json.dumps([dict(i=round(g['ini'], 2), f=round(g['fin'], 2), w=[[H.escape(w), round(a, 2), round(b, 2)] for w, a, b in g['w']]) for g in G],
                      ensure_ascii=False)
    css = ("*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:transparent}"
           "#s{position:absolute;left:60px;right:140px;top:1360px;height:150px;display:flex;align-items:center;justify-content:center;text-align:center}"
           f"#s span.l{{display:inline-block;font-family:'IBM Plex Sans',sans-serif;font-weight:600;font-size:60px;line-height:1.2;color:{TINTA};"
           f"background:{PAPEL};padding:10px 26px 14px;border-top:3px solid {TINTA};border-bottom:1px solid {TINTA}}}"
           f"#s i{{font-style:normal}}#s i.on{{color:{OXIDO}}}")
    js = (f"const G={data},O={json.dumps([list(r) for r in ocultar])};const el=document.getElementById('s');window.__cps=10;"
          "window.__seek=s=>{s=Math.floor(s*10+1e-6)/10;if(O.some(([a,b])=>s>=a&&s<b)){el.innerHTML='';return}"
          "const k=G.findIndex(g=>s>=g.i&&s<g.f);if(k<0){el.innerHTML='';return}"
          "const g=G[k];let on=-1;g.w.forEach(([w,a],j)=>{if(s>=a-.05)on=j});"
          "el.innerHTML='<span class=l>'+g.w.map(([w],j)=>`<i class=\"${j===on?'on':''}\">${w}</i>`).join(' ')+'</span>'};"
          "window.__listo=document.fonts.load('600 60px \"IBM Plex Sans\"').then(()=>document.fonts.ready).then(()=>{if(!document.fonts.check('600 60px \"IBM Plex Sans\"'))throw new Error('falta IBM Plex Sans')});"
          "window.__seek(0);")
    return (f"<!doctype html><html><head><meta charset=utf-8>{FONTS}<style>{css}</style></head><body><div id=s></div><script>{js}</script></body></html>")
