"""Estilo «Galería»: la historia es una exposición de museo de arte contemporáneo, de noche y vacía (serie Debug, full 3D).
Cada idea de la voz es una INSTALACIÓN escultórica realista bajo su propio cenital: la vitrina con el escritorio de
madrugada, la cinta de peticiones sin fin y el reloj de muro, la silla de playa vacía de la promesa, el reloj de arena de
tokens, los 16 pedestales del estudio, los tres monolitos (con IA, sin IA y el fantasma de vidrio de lo que creían) y el
brazo robótico que no deja de teclear mientras el dev se duerme. La cámara camina por la sala entre piezas (dolly lento,
rack focus); los focos se encienden cuando se habla de cada pieza y al final se apagan uno a uno. Encima van placas
sobrias (Newsreader + Inter Tight + IBM Plex Mono) que se revelan con una máscara (sin desvanecidos).

Continuidad: el mundo y la cámara dependen del tiempo GLOBAL (segundos del video final) y de la configuración ESC del
episodio. Cada página construye la sala completa y renderiza solo su tramo: el corte entre páginas es invisible.

    page(S0, dur, capas, esc)          → HTML opaco 1080×1920 (contrato __seek / __listo de capturar.ts)
    placa(t0, t1, x, y, w, html)       → placa de texto (.et etiqueta, .gr cifra enorme, .md titular serif, .ch texto)
    linea(t0, t1, x, y, w)             → filete que se dibuja        N(keys) → contador animado
    pin(t0, t1, p, html)               → etiqueta clavada a un punto 3D (coordenadas de la sala)
    subtitulos(G, dur)                 → capa transparente de subtítulos     tarjeta_final(t0, n) → cédula «DEBUG #NN · SÍGUEME»
ESC: cam = [[t, [px,py,pz], [tx,ty,tz], fov, foco, apertura, dur]], focos = {A..G: llaves 0–1}, sala = llaves (luz
general), chat/codigo/vel/apaga (pantallas), tazas = [[t, x, z]], cabezaA/cabezaG/sueno = llaves 0–1, hora = llaves
(minutos, reloj de muro), cinta = llaves de velocidad (m/s), arena = llaves 0–1 (lo que ya cayó), mini = [t0, ritmo]
(pantallas de los 16), alto = {creian, sin, con: llaves 0–1}, filo = llaves (filo ámbar del monolito «con IA»),
robot = llaves 0–1 (0 = reposo).
Piezas (x, z de la sala): A vitrina (0, −2.6) · B cinta (5.2, −2.9) y reloj de muro (5.2, 3.5 alto, −5.5) · C silla
(10, −2.7) · D reloj de arena (14.6, −2.7) · E pedestales (20.3, −1.9) · F monolitos (15.2, 3.3) · G brazo (6.2, 3.4).
Zonas: texto principal x 60–1000 / y 280–1300; subtítulos y 1340–1520; libre abajo (y > 1600) y el borde derecho.
"""
import html as _html
import json, os

AQUI = os.path.dirname(os.path.abspath(__file__))
THREE = 'https://cdn.jsdelivr.net/npm/three@0.170.0'
RUNTIME = open(os.path.join(AQUI, 'galeria.js')).read()
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;500;600&family=IBM+Plex+Mono:wght@500;600&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,500'
         '&display=block" rel="stylesheet">')
PR = 1
FRIO, AMBAR, HUESO, CALIDO = '#a9c8ff', '#e0a04a', '#f1eee8', '#f3dcb2'

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#070707;font-family:'Inter Tight',sans-serif;color:#eef1f6;-webkit-font-smoothing:antialiased;font-synthesis:none}
#c3{position:absolute;inset:0}
.cp{position:absolute;z-index:10;visibility:hidden}
.cp>.in{will-change:transform}
.et{font:600 24px/1 'IBM Plex Mono';letter-spacing:.22em;text-transform:uppercase;color:#f3dcb2;display:flex;align-items:center;gap:16px}
.et:before{content:'';width:34px;height:2px;background:currentColor}
.gr{font:400 250px/.9 'Newsreader';letter-spacing:-.04em;margin-top:18px}
.gr small{font-size:.42em;letter-spacing:-.02em;margin-left:.06em}
.md{font:400 82px/1.02 'Newsreader';letter-spacing:-.02em;margin-top:16px}
.md i{font-style:italic}
.ch{font:300 40px/1.28 'Inter Tight';margin-top:16px;color:#c5ccd8}
.ch b,.md b{font-weight:600;color:#fff}
.ac{color:var(--ac,#e0a04a)}
.cp.velo>.in{background:rgba(8,8,8,.84);padding:30px 36px 34px;border-left:3px solid #f3dcb2}
.cp.ced>.in{background:#efece6;color:#1a1a1a;padding:44px 48px 48px;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.cp.ced .et{color:#6b6862}.cp.ced .et:before{background:#6b6862}.cp.ced .ch{color:#3a3936}.cp.ced .ch b,.cp.ced .md b{color:#000}
.cp.sombra{text-shadow:0 2px 30px rgba(0,0,0,.85),0 0 2px rgba(0,0,0,.6)}
.ln{position:absolute;z-index:10;height:2px;background:#f3dcb2;transform-origin:0 50%;transform:scaleX(0)}
.pts{position:absolute;z-index:10;display:grid;gap:var(--g)}
.pts i{width:var(--d);height:var(--d);border-radius:50%;border:2px solid rgba(169,200,255,.35);transform:scale(0)}
.pts i.on{background:#a9c8ff;border-color:#a9c8ff;box-shadow:0 0 18px rgba(169,200,255,.7)}
.pin{position:absolute;z-index:9;left:0;top:0;width:0;height:0;visibility:hidden}
.pin .pt{position:absolute;left:-9px;top:-9px;width:18px;height:18px;border-radius:50%;border:2px solid #eef1f6}
.pin .l2{position:absolute;left:0;top:-1px;height:2px;background:#eef1f6;transform-origin:0 50%}
.pin .tx{position:absolute;white-space:nowrap;font:500 34px/1.1 'Inter Tight';padding:0 0 10px;text-shadow:0 2px 20px #000}
.pin .tx small{display:block;font:600 20px/1 'IBM Plex Mono';letter-spacing:.2em;color:#f3dcb2;margin-bottom:8px}
.marca{position:absolute;z-index:11;left:60px;top:96px;font:600 22px/1 'IBM Plex Mono';letter-spacing:.3em;color:rgba(238,241,246,.8)}
.marca i{font-style:normal;color:#f3dcb2}
.fin{position:absolute;z-index:12;left:0;right:0;top:0;bottom:0;background:#070707;visibility:hidden}
"""

JS = r"""
const _eo=p=>1-Math.pow(1-p,3),_eio=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,_k=(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d));
const _v=(k,t)=>{let v=k[0][1];for(const [a,b,d] of k.slice(1)){const p=_k(t,a,d||.8);v=v+(b-v)*_eio(p)}return v};
const _f=(v,f)=>f==='c'?Math.round(v).toLocaleString('es-MX'):f==='1'?v.toFixed(1):Math.round(v);
const _N=[...document.querySelectorAll('[data-n]')].map(e=>[e,JSON.parse(e.dataset.n)]);
const _MX=[...document.querySelectorAll('[data-mx]')].map(e=>[e,JSON.parse(e.dataset.mx)]);
const _CP=[...document.querySelectorAll('.cp')].map(e=>[e,+e.dataset.a,+e.dataset.b,e.firstElementChild]);
const _LN=[...document.querySelectorAll('.ln')].map(e=>[e,+e.dataset.a,+e.dataset.b]);
const _PT=[...document.querySelectorAll('.pts')].map(e=>[e,+e.dataset.a,+e.dataset.b,+e.dataset.r,+e.dataset.on,[...e.children]]);
const _PIN=[...document.querySelectorAll('.pin')].map(e=>[e,+e.dataset.a,+e.dataset.b,JSON.parse(e.dataset.p),+e.dataset.dx,+e.dataset.dy]);
const _FIN=[...document.querySelectorAll('.fin')].map(e=>[e,+e.dataset.a]);
const _capas=t=>{
 for(const [e,k] of _N)e.textContent=(e.dataset.pre||'')+_f(_v(k,t),e.dataset.f)+(e.dataset.suf||'');
 for(const [e,k] of _MX)e.style.transform=`translateX(${_v(k,t)}px)`;
 // placas: la máscara sube desde la base (entra) y baja (sale); el contenido sube 40 px con ella
 for(const [e,a,b,inn] of _CP){if(t<a||t>b+.5){e.style.visibility='hidden';continue}e.style.visibility='visible';
  const pi=_eo(_k(t,a,.55)),po=_eio(_k(t,b,.45)),q=1-pi+po;
  e.style.clipPath=`inset(-30px -80px ${q*100}% -80px)`;inn.style.transform=`translateY(${q*40}px)`}
 for(const [e,a,b] of _LN){const p=_eo(_k(t,a,.6))*(1-_eio(_k(t,b,.4)));e.style.transform=`scaleX(${p})`;e.style.transformOrigin=t>b?'100% 50%':'0 50%'}
 for(const [e,a,b,r,on,P] of _PT){P.forEach((i,j)=>{const ta=a+j*r,s=_eo(_k(t,ta,.25))*(1-_eio(_k(t,b+j*.02,.3)));i.style.transform=`scale(${s})`;i.className=(j<on&&t>=ta+.15)?'on':''})}
 for(const [e,a,b,p,dx,dy] of _PIN){if(t<a||t>b+.4||!window.__proy){e.style.visibility='hidden';continue}e.style.visibility='visible';
  const [x,y]=window.__proy(p);e.style.transform=`translate(${x}px,${y}px)`;
  const [pt,ln,tx]=e.children,L=Math.hypot(dx,dy),pi=_k(t,a,.5),po=_eio(_k(t,b,.35)),pl=_eo(_k(pi,.1,.6))*(1-po);
  pt.style.transform=`scale(${_eo(Math.min(1,pi/.3))*(1-po)})`;ln.style.width=L+'px';ln.style.transform=`rotate(${Math.atan2(dy,dx)}rad) scaleX(${pl})`;
  tx.style.left=dx+'px';tx.style.top=(dy-tx.offsetHeight)+'px';tx.style.clipPath=`inset(0 ${100-100*_eo(_k(pi,.5,.5))*(1-po)}% 0 0)`}
 for(const [e,a] of _FIN)e.style.visibility=t>=a?'visible':'hidden';
};
window.__seek=s=>{const t=S0+s;window.__u3&&window.__u3(t);_capas(t)};
const _FU=['300 100px "Inter Tight"','500 100px "Inter Tight"','600 100px "Inter Tight"','600 40px "IBM Plex Mono"','400 100px Newsreader','italic 500 100px Newsreader'];
window.__listo=Promise.all(_FU.map(f=>document.fonts.load(f))).then(()=>document.fonts.ready)
 .then(()=>{const m=_FU.filter(f=>!document.fonts.check(f));if(m.length)throw new Error('faltan fuentes: '+m)}).then(()=>window.__c3).then(()=>window.__seek(0));
"""


def placa(t0, t1, x, y, w, html, cls='sombra', ac=AMBAR, extra=''):
    """Placa de texto (x, y = esquina superior izquierda). Se revela con una máscara que sube desde su base."""
    return (f'<div class="cp {cls}" data-a="{t0:.2f}" data-b="{t1:.2f}" style="left:{x}px;top:{y}px;width:{w}px;--ac:{ac};{extra}">'
            f'<div class="in">{html}</div></div>')


def et(txt):
    return f'<div class="et">{txt}</div>'


def linea(t0, t1, x, y, w, color=CALIDO, alto=2):
    return f'<div class="ln" data-a="{t0:.2f}" data-b="{t1:.2f}" style="left:{x}px;top:{y}px;width:{w}px;height:{alto}px;background:{color}"></div>'


def N(keys, f='', suf='', pre=''):
    return (f"<span data-n='{json.dumps([list(k) for k in keys])}'" + (f' data-f="{f}"' if f else '') + (f' data-suf="{suf}"' if suf else '')
            + (f' data-pre="{pre}"' if pre else '') + '>0</span>')


def mov(keys):
    """Atributo para desplazar una pieza en x: keys = [[t, px], [t, px, dur], …]."""
    return f"data-mx='{json.dumps([list(k) for k in keys])}'"


def pin(t0, t1, p, html, dx=120, dy=-140):
    return (f'<div class="pin" data-a="{t0:.2f}" data-b="{t1:.2f}" data-p="{json.dumps(p)}" data-dx="{dx}" data-dy="{dy}">'
            f'<i class="pt"></i><i class="l2"></i><div class="tx">{html}</div></div>')


def tarjeta_final(t0, n, titulo='DEBUG'):
    """Cierre: la última pieza de la sala es la propia serie; su cédula dice «Sígueme» (placa, sin fundido)."""
    return placa(t0 + .1, 99, 110, 560, 860, f'{et(f"{titulo} · #{n:02d}")}<div class="md" style="font-size:132px;margin-top:22px"><i>Sígueme</i></div>'
                 f'<div class="ch" style="font-size:36px">para la próxima sala de <b>Debug</b>.</div>', cls='ced')


def page(S0, dur, capas, esc, marca=('DEBUG', '#01'), pr=PR):
    mc = f'<div class="marca">{marca[0]} <i>{marca[1]}</i></div>' if marca else ''
    rt = RUNTIME
    cfg = json.dumps(dict(S0=S0, PR=pr, ESC=esc), ensure_ascii=False)
    tres = (f'<script>window.GAL={cfg};window.__c3=new Promise(r=>window.__c3ok=r);</script>'
            f'<script type="importmap">{{"imports":{{"three":"{THREE}/build/three.module.js","three/addons/":"{THREE}/examples/jsm/"}}}}</script>'
            f'<script type="module">{rt}</script>')
    return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style>{tres}</head><body>'
            f'<div id="c3"></div>{mc}{"".join(capas)}<script>const S0={S0};{JS}</script></body></html>')


def subtitulos(G, dur, ocultar=(), top=1350):
    """Subtítulos de documental: Inter Tight blanca con sombra, sin caja; la palabra activa en luz cálida con filete debajo.
    Cada grupo entra con una máscara que sube (sin desvanecido)."""
    data = json.dumps([dict(i=round(g['ini'], 2), f=round(g['fin'], 2), w=[[_html.escape(w), round(a, 2), round(b, 2)] for w, a, b in g['w']]) for g in G],
                      ensure_ascii=False)
    css = ("*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:transparent}"
           f"#s{{position:absolute;left:70px;right:150px;top:{top}px;height:160px;display:flex;align-items:flex-end;justify-content:center}}"
           "#s .l{display:inline-block;font:600 60px/1.12 'Inter Tight',sans-serif;letter-spacing:-.015em;color:#fff;text-align:center;"
           "text-shadow:0 3px 22px rgba(0,0,0,.95),0 0 3px rgba(0,0,0,.9);padding-bottom:10px}"
           "#s i{font-style:normal;padding:0 .04em;background:linear-gradient(transparent 92%,var(--c,transparent) 92%)}#s i.on{color:#f3dcb2;--c:#f3dcb2}")
    js = (f"const G={data},O={json.dumps([list(r) for r in ocultar])};const el=document.getElementById('s');"
          "window.__seek=s=>{if(O.some(([a,b])=>s>=a&&s<b)){el.innerHTML='';return}"
          "const k=G.findIndex(g=>s>=g.i&&s<g.f);if(k<0){el.innerHTML='';return}"
          "const g=G[k];let on=-1;g.w.forEach(([w,a],j)=>{if(s>=a-.05)on=j});"
          "const p=Math.min(1,(s-g.i)/.2),q=1-(1-Math.pow(1-p,3));"
          "el.innerHTML=`<span class=l style=\"clip-path:inset(-20px -40px ${q*100}% -40px);transform:translateY(${q*24}px)\">`+g.w.map(([w],j)=>`<i class=\"${j===on?'on':''}\">${w}</i>`).join(' ')+'</span>'};"
          "window.__listo=document.fonts.load(\"600 60px 'Inter Tight'\").then(()=>document.fonts.ready).then(()=>{if(!document.fonts.check(\"600 60px 'Inter Tight'\"))throw new Error('falta Inter Tight')});window.__seek(0);")
    return (f"<!doctype html><html><head><meta charset=utf-8><link href=\"https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600&display=block\" rel=stylesheet>"
            f"<style>{css}</style></head><body><div id=s></div><script>{js}</script></body></html>")
