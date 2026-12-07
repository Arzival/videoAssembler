"""Estilo «Mosaico»: retícula viva de losetas (bento) para noticias (1080×1920, una página opaca por sección).

La pantalla es un muro de datos plano y editorial: cada dato es una loseta (cifra con contador, barra, mini gráfica, logo,
palabra clave) y la retícula se rearma con cada frase: las losetas se parten, se fusionan, se deslizan y se voltean con
resortes. Entre secciones una loseta se voltea, enseña en miniatura la retícula siguiente y crece hasta llenar el cuadro
(la zambullida de zoom, en plano). El empalme es exacto por construcción: la miniatura son las mismas cajas de la página
siguiente en su segundo inicial, y esa página arranca con sus losetas vacías (solo color).

    import mosaico as M
    from mosaico import *
    V = M.Video(out, rel, 'ell20m-', fin=99.1, num=18, corrido=['…', '…'])
    s = V.seccion('e00-gancho', 0.0, 8.5, 'Go y Rust')            # id, inicio, fin, titular de la cinta
    h = s.loseta('h', LA, HUESO)                                   # id, color de fondo, color de tinta
    s.estado(0, h=(0, 0, 12, 9), go=(0, 9, 6, 5))                  # retícula 12 × 20: (col, fila, cols, filas[, lado de entrada])
    h.cara(.05, col(pal([('Laravel', .15), ('ahora', .58)], 190)))  # contenido desde t (se dibuja al tamaño de la loseta en t)
    s.estado(3.6, h=(0, 0, 12, 4), go=None)                        # lo no nombrado se queda; None = sale
    h.cara(3.6, …, voltea=True)                                    # otra cara (con volteo)
    s.portal('go')                                                 # la loseta por la que se entra a la sección siguiente
    S(4.32, 'golpe')                                               # efecto de sonido (tipos de cli/efectos-reales.py)
    V.escribe()                                                    # _html/*.html + lista.json + overlays.json + efectos.json

Todo es función pura del segundo (window.__seek): nada de opacidad, relojes ni azar. Tiempos GLOBALES (segundos del video).
Piezas (dentro de una cara): a/b = aparece/desaparece; fx = sube · baja · izq · der (reveladas por máscara) · pop · crece ·
crecey · gira · barre; d = duración; tr = pistas {prop: [[t, v], [t, v, dur, curva]…]} (x y s sx sy r = transform; lo demás
es CSS con unidad en u); n = contador; wf = celdas encendidas de una cuadrícula; on = [[a, b, clase]]; tx = [[t, html]].
"""
import html as H
import json, os, re

TINTA, CARBON, GRAFITO, HUESO = '#0d0d10', '#1b1b21', '#2b2b33', '#f2ebdc'
LA, GO, RU, PH, AMA, VERDE = '#ff2d20', '#00add8', '#c8501e', '#8085c9', '#ffd60a', '#17c37b'
FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Sofia+Sans+Extra+Condensed:wght@700;800;900'
         '&family=Sofia+Sans+Condensed:wght@600;700;800&family=Martian+Mono:wdth,wght@75..112.5,400..800&display=block" rel="stylesheet">')
X0, X1, Y0, Y1, G, COLS, FILAS, RAD = 18, 1062, 214, 1902, 12, 12, 20, 30
CW, RH = (X1 - X0 - (COLS - 1) * G) / COLS, (Y1 - Y0 - (FILAS - 1) * G) / FILAS
COLA = .1                 # cada página dura 0.1 s más que su tramo (queda debajo de la siguiente)
ZAMB, VOLT = .5, .28      # la zambullida dura 0.5 s y termina en el corte; antes, la loseta se voltea (0.28 s)
SFX = []


def S(t, tipo, dur=None, g=1.0):
    e = {'t': round(t, 3), 'tipo': tipo, 'g': g}
    if dur:
        e['dur'] = dur
    SFX.append(e)


def J(x):
    return json.dumps(x, ensure_ascii=False, separators=(',', ':')).replace("'", '&#39;')


def rect(c, r, cs, rs):
    x, y = round(X0 + c * (CW + G)), round(Y0 + r * (RH + G))
    return [x, y, round(X0 + (c + cs) * (CW + G) - G) - x, round(Y0 + (r + rs) * (RH + G) - G) - y]


# ------------------------------------------------------------------ piezas (HTML dentro de una cara)
def _m(k):
    return f" data-m='{J(k)}'" if k else ''


def el(inner='', a=None, b=None, fx=None, d=.45, st='', cls='', tag='div', **k):
    """Pieza suelta. a/b/fx/d y lo demás (tr, n, wf, on, tx, e, o, od, og) van al motor."""
    if a is not None:
        k['a'] = round(a, 3)
    if b is not None:
        k['b'] = round(b, 3)
    if fx:
        k['fx'], k['d'] = fx, d
    return f'<{tag} class="{cls}" style="{st}"{_m(k)}>{inner}</{tag}>'


def _fam(f):
    return {'x': 'fx', 'c': 'fc', 'm': 'fm'}[f]


def t(txt, px, a=None, f='x', color=None, fx='sube', d=.5, st='', b=None, **k):
    """Renglón de texto. Con fx de máscara (sube/baja/izq/der) entra deslizándose dentro de su caja."""
    st0 = f'font-size:{px}px;' + (f'color:{color};' if color else '')
    if a is None:
        return f'<div class="{_fam(f)}" style="{st0}{st}">{txt}</div>'
    if fx in ('sube', 'baja', 'izq', 'der'):
        return f'<div class="{_fam(f)} mk" style="{st0}{st}">' + el(txt, a, b, fx, d, cls='mv', tag='span', **k) + '</div>'
    return el(txt, a, b, fx, d, st=st0 + st, cls=_fam(f), **k)


def pal(words, px, f='x', color=None, d=.42, st='', sep=.2, b=None):
    """Tipografía cinética: [(palabra, t[, color])…]; '/' como palabra = salto de renglón. Cada palabra sube en su segundo."""
    out = []
    for w in words:
        if w == '/':
            out.append('<br>')
            continue
        c = f'color:{w[2]};' if len(w) > 2 and w[2] else ''
        out.append(f'<span class="mk" style="margin-right:{sep}em;{c}">' + el(w[0], w[1], b, 'sube', d, cls='mv', tag='span') + '</span>')
    return f'<div class="{_fam(f)}" style="font-size:{px}px;{f"color:{color};" if color else ""}{st}">{"".join(out)}</div>'


def num(keys, px, suf='', pre='', f='x', color=None, a=None, fmt='', st='', **k):
    """Contador: keys [(t, v[, dur])…] (arranca en el primer valor)."""
    k['n'] = {'k': [list(x) for x in keys], 'f': fmt, 'suf': suf, 'pre': pre}
    return el('', a, st=f'font-size:{px}px;{f"color:{color};" if color else ""}font-variant-numeric:tabular-nums;white-space:nowrap;{st}', cls=_fam(f), **k)


def col(*h, jc='space-between', ai='flex-start', pad=30, gap=0, st=''):
    return f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:{jc};align-items:{ai};padding:{pad}px;gap:{gap}px;{st}">{"".join(h)}</div>'


def fila(*h, jc='flex-start', ai='center', gap=20, st=''):
    return f'<div style="display:flex;justify-content:{jc};align-items:{ai};gap:{gap}px;{st}">{"".join(h)}</div>'


def etq(txt, color=None, a=None, px=40, st='', **k):
    """Etiqueta de dato en mono (mayúsculas)."""
    return t(txt, px, a, 'm', color, st='text-transform:uppercase;' + st, **k)


def chip(txt, bg, fg=TINTA, px=48, a=None, fx='pop', f='x', st='', **k):
    return el(txt, a, fx=fx if a is not None else None, d=.35, cls=_fam(f) + ' chip', st=f'font-size:{px}px;background:{bg};color:{fg};{st}', **k)


def barra(keys, color, h=44, fondo='rgba(255,255,255,.16)', st='', radio=None):
    """Barra horizontal: keys [(t, %[, dur, curva])…]."""
    r = h / 2 if radio is None else radio
    return (f'<div style="height:{h}px;border-radius:{r}px;background:{fondo};overflow:hidden;align-self:stretch;{st}">'
            + el('', st=f'height:100%;width:0;background:{color};border-radius:{r}px', tr={'width': [list(k) for k in keys]}, u={'width': '%'}) + '</div>')


def columna(keys, color, w=120, h=600, fondo='rgba(255,255,255,.12)', st=''):
    """Barra vertical que crece desde abajo: keys [(t, %[, dur, curva])…]."""
    return (f'<div style="position:relative;width:{w}px;height:{h}px;background:{fondo};border-radius:14px;overflow:hidden;flex:none;{st}">'
            + el('', st=f'position:absolute;left:0;right:0;bottom:0;height:0;background:{color}', tr={'height': [list(k) for k in keys]}, u={'height': '%'}) + '</div>')


def waffle(keys, color, lado=300, cols=10, n=100, apagado='rgba(255,255,255,.16)', st=''):
    """Cuadrícula de n celdas; se encienden las primeras v: keys [(t, v[, dur])…]."""
    g = max(3, round(lado / cols * .16))
    c = (lado - (cols - 1) * g) / cols
    cel = ''.join(f'<i style="width:{c:.2f}px;height:{c:.2f}px"></i>' for _ in range(n))
    return el(cel, cls='wf', st=f'width:{lado}px;gap:{g}px;--on:{color};--off:{apagado};{st}', wf=[list(k) for k in keys])


def trazo(d, a, dur=.5, color=HUESO, grosor=10, w=100, h=100, vb=None, st='', e='o', relleno='none'):
    """Trazo SVG que se dibuja de a a a+dur."""
    return (f'<svg width="{w}" height="{h}" viewBox="{vb or f"0 0 {w} {h}"}" style="display:block;overflow:visible;flex:none;{st}">'
            f'<path d="{d}" fill="{relleno}" stroke="{color}" stroke-width="{grosor}" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"'
            + _m({'a': round(a, 3), 'tr': {'strokeDashoffset': [[0, 1], [round(a, 3), 0, dur, e]]}, 'u': {'strokeDashoffset': ''}}) + '/></svg>')


def check(px, a, color=VERDE, grosor=None, st=''):
    return trazo('M14 54 L40 80 L88 22', a, .35, color, grosor or 16, px, px, '0 0 100 100', st)


def equis(px, a, color=LA, grosor=None, st=''):
    g = grosor or 16
    return (f'<div style="position:relative;width:{px}px;height:{px}px;flex:none;{st}">'
            + trazo('M18 18 L82 82', a, .2, color, g, px, px, '0 0 100 100', 'position:absolute;left:0;top:0')
            + trazo('M82 18 L18 82', a + .14, .2, color, g, px, px, '0 0 100 100', 'position:absolute;left:0;top:0') + '</div>')


def logo(nombre, px, color=None, color2=None, st=''):
    """Marcas recreadas en vector simple (no el arte oficial)."""
    if nombre == 'go':        # «GO» inclinado con líneas de velocidad
        c = color or HUESO
        return (f'<svg width="{px * 1.7:.0f}" height="{px}" viewBox="0 0 170 100" style="display:block;flex:none;{st}">'
                f'<g stroke="{c}" stroke-width="9" stroke-linecap="round"><path d="M8 34H42M0 52H36M12 70H40"/></g>'
                f'<text x="52" y="82" font-family="Sofia Sans Extra Condensed" font-weight="900" font-size="96" font-style="italic" fill="{c}" transform="skewX(-10) translate(14 0)">GO</text></svg>')
    if nombre == 'rust':      # engrane con R
        c, c2 = color or HUESO, color2 or RU
        dientes = ''.join(f'<rect x="44" y="-2" width="12" height="18" rx="2" transform="rotate({i * 30} 50 50)"/>' for i in range(12))
        return (f'<svg width="{px}" height="{px}" viewBox="0 0 100 100" style="display:block;flex:none;{st}"><g fill="{c}">{dientes}<circle cx="50" cy="50" r="38"/></g>'
                f'<circle cx="50" cy="50" r="27" fill="{c2}"/><text x="50" y="67" text-anchor="middle" font-family="Sofia Sans Extra Condensed" font-weight="900" font-size="50" fill="{c}">R</text></svg>')
    if nombre == 'php':       # óvalo con php
        c, c2 = color or HUESO, color2 or PH
        return (f'<svg width="{px * 1.8:.0f}" height="{px}" viewBox="0 0 180 100" style="display:block;flex:none;{st}"><ellipse cx="90" cy="50" rx="88" ry="48" fill="{c}"/>'
                f'<text x="90" y="72" text-anchor="middle" font-family="Sofia Sans Condensed" font-weight="800" font-style="italic" font-size="70" fill="{c2}">php</text></svg>')
    if nombre == 'laravel':   # tres rombos apilados (sugerencia del cubo)
        c = color or HUESO
        return (f'<svg width="{px}" height="{px}" viewBox="0 0 100 100" style="display:block;flex:none;{st}"><g fill="none" stroke="{c}" stroke-width="8" stroke-linejoin="round">'
                f'<path d="M50 8 L86 28 L50 48 L14 28 Z"/><path d="M14 28 V68 L50 90 V48"/><path d="M86 28 V68 L50 90"/></g></svg>')
    raise KeyError(nombre)


def puntos(n, color, px=26, sep=14, a=None, paso=.05, st='', on=None):
    """Fila de n puntos que aparecen uno tras otro desde a (on = cuántos van en color pleno)."""
    out = ''.join(el('', None if a is None else a + i * paso, fx='pop' if a is not None else None, d=.25,
                     st=f'width:{px}px;height:{px}px;border-radius:{px * .28:.0f}px;background:{color if on is None or i < on else "rgba(255,255,255,.18)"};flex:none')
                  for i in range(n))
    return f'<div style="display:flex;flex-wrap:wrap;gap:{sep}px;{st}">{out}</div>'


# ------------------------------------------------------------------ losetas, secciones y video
class Loseta:
    def __init__(s, sec, id_, color, tinta):
        s.sec, s.id, s.color, s.tinta, s.segs, s.rects, s.caras, s.volt, s.z = sec, id_, color, tinta, [], [], [], [], 10

    def rect_en(s, t_):
        r = None
        for a, rc in s.rects:
            if a <= t_ + 1e-6:
                r = rc
        return r

    def cara(s, a, html, color=None, tinta=None, voltea=False, anc='c'):
        """Contenido desde `a` (se maqueta al tamaño que tiene la loseta en `a`). voltea = la loseta gira al cambiar."""
        r = s.rect_en(a)
        assert r, f'{s.sec.pid}/{s.id}: no hay loseta en {a}'
        assert a >= s.sec.S0 + .015, f'{s.sec.pid}/{s.id}: la página debe arrancar vacía (cara en {a})'
        s.caras.append({'a': round(a, 3), 'rw': r[2], 'rh': r[3], 'anc': anc, 'html': html, 'bg': color or s.color, 'tinta': tinta or s.tinta})
        if voltea:
            s.volt.append([round(a - VOLT / 2, 3), VOLT])
            S(a - VOLT / 2, 'hoja', g=.7)
        return s


class Seccion:
    def __init__(s, V, pid, S0, S1, titular, fondo):
        s.V, s.pid, s.S0, s.S1, s.titular, s.fondo, s.los, s.orden, s.vivo, s.port, s.estados = V, pid, S0, S1, titular, fondo, {}, [], {}, None, 0

    def loseta(s, id_, color=CARBON, tinta=HUESO):
        s.los[id_] = Loseta(s, id_, color, tinta)
        s.orden.append(id_)
        return s.los[id_]

    def estado(s, t_, dur=.55, e='s', son=True, **kw):
        """Retícula desde t_: id=(col, fila, cols, filas[, lado]); lo no nombrado se queda; id=None sale."""
        viejo = dict(s.vivo)
        nuevo = dict(viejo)
        lado = {}
        for k, v in kw.items():
            assert k in s.los, f'{s.pid}: loseta {k} sin declarar'
            if v is None:
                nuevo.pop(k, None)
            else:
                nuevo[k] = rect(*v[:4])
                if len(v) > 4:
                    lado[k] = v[4]
        cen = lambda r: (r[0] + r[2] / 2, r[1] + r[3] / 2)
        dentro = lambda r, p: r[0] <= p[0] <= r[0] + r[2] and r[1] <= p[1] <= r[1] + r[3]

        def colapsa(r, hacia):
            x, y, w, h = r
            return {'izq': [x, y, 0, h], 'der': [x + w, y, 0, h], 'arr': [x, y, w, 0], 'aba': [x, y + h, w, 0], 'cen': [x + w / 2, y + h / 2, 0, 0]}[hacia]

        def opuesto(r, otro):
            """Lado de r más lejano del centro de `otro` (la loseta con la que se parte o se fusiona)."""
            (ax, ay), (bx, by) = cen(r), cen(otro)
            if abs(ax - bx) / 1080 > abs(ay - by) / 1920:
                return 'der' if bx < ax else 'izq'
            return 'aba' if by < ay else 'arr'

        primero = s.estados == 0
        for k in s.orden:
            a, b = viejo.get(k), nuevo.get(k)
            L = s.los[k]
            if a == b:
                continue
            if a and b:
                L.segs.append([t_, *a, *b, dur, e, 1])
            elif b:        # entra
                if primero:
                    L.segs.append([t_, *b, *b, 0, 'l', 1])
                else:
                    P = next((p for p, r in viejo.items() if dentro(r, cen(b))), None)
                    hacia = lado.get(k) or ('aba' if P is None or P not in nuevo else opuesto(b, nuevo[P]))
                    L.segs.append([t_, *colapsa(b, hacia), *b, dur, e, 1])
            else:          # sale
                Q = next((q for q, r in nuevo.items() if dentro(r, cen(a))), None)
                hacia = 'arr' if Q is None or Q not in viejo else opuesto(a, viejo[Q])
                L.segs.append([t_, *a, *colapsa(a, hacia), dur * .8, 'o', 0])
            L.rects.append((t_, b))
        s.vivo = nuevo
        s.estados += 1
        if son and not primero:
            S(t_, 'whoosh', .3, .45)
            S(t_ + dur * .55, 'clic', g=.8)
        return s

    def portal(s, id_):
        s.port = id_


CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;-webkit-font-smoothing:antialiased;font-synthesis:none}
#mu{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden}
.fx{font-family:'Sofia Sans Extra Condensed',sans-serif;font-weight:900;text-transform:uppercase;line-height:.86;letter-spacing:-.005em}
.fc{font-family:'Sofia Sans Condensed',sans-serif;font-weight:700;line-height:1.02}
.fm{font-family:'Martian Mono',monospace;font-weight:600;font-stretch:80%;line-height:1.15;letter-spacing:-.01em}
.mk{display:inline-block;overflow:hidden;vertical-align:top;padding:.14em .04em .06em;margin:-.14em -.04em -.06em}
div.mk{display:block}
.mv{display:inline-block;white-space:nowrap}
.ls{position:absolute;overflow:hidden;visibility:hidden;border-radius:30px;background:var(--c)}
.cara{position:absolute;inset:0;visibility:hidden;background:var(--bg);color:var(--tx)}
.cz{position:absolute;left:0;top:0;transform-origin:0 0}
.rep{position:absolute;inset:0;visibility:hidden}
.rep i{position:absolute;display:block}
.chip{display:inline-block;padding:.08em .34em .1em;border-radius:.24em;line-height:1;white-space:nowrap}
.wf{display:flex;flex-wrap:wrap;flex:none}.wf i{display:block;background:var(--off);border-radius:18%}.wf i.on{background:var(--on)}
.tach{text-decoration:line-through;text-decoration-thickness:.09em}
.cn{position:absolute;z-index:90;overflow:hidden;border-radius:20px;display:flex;align-items:center}
.cn .fx{white-space:nowrap}
.mq{position:absolute;left:0;top:0;height:100%;display:flex;align-items:center;white-space:nowrap}
.mq span{padding:0 22px}.mq b{color:#ffd60a;font-weight:800}
.dot{display:inline-block;width:.42em;height:.42em;border-radius:50%;background:#fff;margin-right:.22em;vertical-align:.08em}
"""

JS = r"""
(()=>{
const S0=__S0__,RAD=__RAD__;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const E={l:p=>p,o:p=>1-Math.pow(1-p,3),i:p=>p*p*p,io:p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,q:p=>1-(1-p)*(1-p),
 b:p=>1+2.2*Math.pow(p-1,3)+1.2*Math.pow(p-1,2),
 s:p=>p>=1?1:1-Math.exp(-6.5*p)*Math.cos(9*p)*(1-p),
 x:p=>p<=0?0:p>=1?1:p<.5?Math.pow(2,16*p-8)/2:(2-Math.pow(2,-16*p+8))/2};
const Q=(s,k)=>[...document.querySelectorAll(s)].map(e=>[e,JSON.parse(e.dataset[k])]);
const LS=Q('.ls[data-t]','t').map(([e,K])=>({e,K,v:e.dataset.v?JSON.parse(e.dataset.v):[],p:e.dataset.p?+e.dataset.p:null,
  C:[...e.querySelectorAll(':scope>.cara')].map(c=>({c,z:c.querySelector('.cz'),f:JSON.parse(c.dataset.f)})),
  R:[...e.querySelectorAll(':scope>.rep>i')].map(i=>[i,JSON.parse(i.dataset.r)]),rep:e.querySelector(':scope>.rep')}));
const MS=Q('[data-m]','m');
for(const [e,m] of MS)if(m.wf)e._c=[...e.children];
const TR={x:1,y:1,s:1,sx:1,sy:1,r:1};
const pista=(K,t)=>{let v=K[0][1];for(let i=1;i<K.length;i++){const k=K[i];if(t<k[0])break;const p=k[2]?cl((t-k[0])/k[2]):1;const n=k[1];
  v=typeof n==='number'?v+(n-v)*E[k[3]||'o'](p):n}return v};
const fmt=(v,f)=>f==='c'?Math.round(v).toLocaleString('en-US'):f==='1'?v.toFixed(1):String(Math.round(v));
const MQ=[...document.querySelectorAll('.mq')];let MW=0;
const BL=[...document.querySelectorAll('.dot')];
const TW=[...document.querySelectorAll('.tw')],MU=document.getElementById('mu'),FP=__FP__,BG=__BG__;
window.__seek=s=>{const t=Math.round((s+S0)*1000)/1000;
 // en el corte la página queda EXACTAMENTE como arranca la siguiente: fondo nuevo + sus losetas vacías (gemelas)
 const fin=FP!=null&&t>=FP;MU.style.background=BG[fin?1:0];for(const e of TW)e.style.display=fin?'block':'none';
 for(const L of LS){let g=null;for(const k of L.K)if(t>=k[0])g=k;const e=L.e;
  e.style.display=fin?'none':'';if(fin)continue;
  if(!g){e.style.visibility='hidden';continue}
  const p=g[9]?cl((t-g[0])/g[9]):1,q=E[g[10]](p);
  if(p>=1&&!g[11]){e.style.visibility='hidden';continue}
  let x=g[1]+(g[5]-g[1])*q,y=g[2]+(g[6]-g[2])*q,w=Math.max(0,g[3]+(g[7]-g[3])*q),h=Math.max(0,g[4]+(g[8]-g[4])*q);
  if(p>=1){x=Math.round(x);y=Math.round(y);w=Math.round(w);h=Math.round(h)}
  e.style.visibility='visible';e.style.left=x+'px';e.style.top=y+'px';e.style.width=w+'px';e.style.height=h+'px';
  let rad=RAD,zi=e.dataset.z;if(L.p!=null&&t>=L.p){rad=RAD*(1-q);zi=60}
  e.style.borderRadius=Math.min(rad,w/2,h/2)+'px';e.style.zIndex=zi;
  let T='';for(const [a,d] of L.v){if(t>=a&&t<a+d){const u=(t-a)/d;T=`perspective(1400px) rotateX(${u<.5?u*180:(u-1)*180}deg)`}}
  e.style.transform=T;
  let act=null;for(const c of L.C)if(t>=c.f.a)act=c;
  const rp=L.rep&&L.p!=null&&t>=L.p-__VOLT__/2;
  for(const c of L.C){const on=c===act&&!rp;c.c.style.visibility=on?'visible':'hidden';
   if(on){const f=c.f,sc=Math.min(w/f.rw,h/f.rh);const ax=f.anc.includes('l')?0:f.anc.includes('r')?1:.5,ay=f.anc.includes('t')?0:f.anc.includes('b')?1:.5;
    c.z.style.transform=`translate(${(w-f.rw*sc)*ax}px,${(h-f.rh*sc)*ay}px) scale(${sc})`}}
  if(L.rep){L.rep.style.visibility=rp?'visible':'hidden';
   if(rp){const sx=w/1080,sy=h/1920,r=RAD*Math.min(sx,sy);for(const [i,R] of L.R){i.style.left=R[0]*sx+'px';i.style.top=R[1]*sy+'px';i.style.width=R[2]*sx+'px';i.style.height=R[3]*sy+'px';i.style.borderRadius=r+'px'}}}
 }
 for(const [e,m] of MS){
  const vis=(m.a==null||t>=m.a)&&(m.b==null||t<m.b);e.style.visibility=vis?'':'hidden';if(!vis)continue;
  let T='';
  if(m.fx){const p=m.d?cl((t-m.a)/m.d):1,q=E[m.e||'o'](p);
   if(m.fx==='sube')T=`translateY(${(1-q)*112}%)`;else if(m.fx==='baja')T=`translateY(${(q-1)*112}%)`;
   else if(m.fx==='izq')T=`translateX(${(1-q)*104}%)`;else if(m.fx==='der')T=`translateX(${(q-1)*104}%)`;
   else if(m.fx==='pop')T=`scale(${Math.max(0,E.b(p))})`;else if(m.fx==='crece')T=`scaleX(${q})`;else if(m.fx==='crecey')T=`scaleY(${q})`;
   else if(m.fx==='gira')T=`rotate(${(1-q)*-120}deg) scale(${q})`;else if(m.fx==='barre')e.style.clipPath=`inset(0 ${(1-q)*100}% 0 0)`}
  if(m.o&&m.b!=null){const p=cl((t-(m.b-m.od))/m.od);if(p>0)T=`translateY(${-E.i(p)*112}%)`}
  if(m.tr)for(const k in m.tr){const v=pista(m.tr[k],t);
   if(TR[k])T+=k==='x'?` translateX(${v}px)`:k==='y'?` translateY(${v}px)`:k==='s'?` scale(${v})`:k==='sx'?` scaleX(${v})`:k==='sy'?` scaleY(${v})`:` rotate(${v}deg)`;
   else e.style[k]=v+(m.u&&m.u[k]!=null?m.u[k]:'px')}
  if(m.fx||m.o||m.tr)e.style.transform=T;
  if(m.n)e.textContent=(m.n.pre||'')+fmt(pista(m.n.k,t),m.n.f)+(m.n.suf||'');
  if(m.wf){const n=Math.round(pista(m.wf,t));e._c.forEach((c,i)=>c.classList.toggle('on',i<n))}
  if(m.on)for(const c of new Set(m.on.map(o=>o[2])))e.classList.toggle(c,m.on.some(o=>o[2]===c&&t>=o[0]&&(o[1]==null||t<o[1])));
  if(m.tx){let h=null;for(const k of m.tx)if(t>=k[0])h=k[1];if(h!=null&&e._h!==h){e.innerHTML=h;e._h=h}}
 }
 if(MW)for(const q of MQ)q.style.transform=`translateX(${-Math.round((t*96)%MW)}px)`;
 for(const d of BL)d.style.visibility=Math.floor(t*2)%2?'hidden':'visible';
};
const F=['900 100px "Sofia Sans Extra Condensed"','700 100px "Sofia Sans Condensed"','600 100px "Martian Mono"'];
window.__listo=Promise.all(F.map(f=>document.fonts.load(f))).then(()=>document.fonts.ready).then(()=>{
 const m=F.filter(f=>!document.fonts.check(f));if(m.length)throw new Error('faltan fuentes: '+m);
 if(MQ[0])MW=MQ[0].firstElementChild.getBoundingClientRect().width;window.__seek(0)});
window.__seek(0);
})();
"""


class Video:
    def __init__(s, out, rel, pre, fin, num, corrido):
        s.out, s.rel, s.pre, s.fin, s.num, s.corrido, s.secs = out, rel, pre, fin, num, corrido, []

    def seccion(s, pid, S0, S1, titular, fondo=TINTA):
        sec = Seccion(s, pid, S0, min(S1, s.fin), titular, fondo)
        s.secs.append(sec)
        return sec

    def cinta(s, k):
        """Fila fija de arriba: «● EL LOG» + titular de la noticia en curso + N.º, y debajo «ÚLTIMO» + texto corrido."""
        sec = s.secs[k]
        ant = s.secs[k - 1].titular if k else None
        cam = round(sec.S0 + .12, 3)
        tit = ''
        if ant:
            tit += '<div class="fx mk" style="position:absolute;left:26px;top:20px;font-size:62px">' + el(ant, None, cam, cls='mv', tag='span', o='sube', od=.12) + '</div>'
        tit += '<div class="fx mk" style="position:absolute;left:26px;top:20px;font-size:62px">' + el(sec.titular, cam if ant else None, None, 'sube' if ant else None, .3, cls='mv', tag='span') + '</div>'
        co = ''.join(f'<span>{H.escape(c)}</span><b>●</b>' for c in s.corrido)
        return (f'<div class="cn" style="left:18px;top:18px;width:292px;height:96px;background:{LA};color:#fff;justify-content:center"><div class="fx" style="font-size:66px"><i class="dot"></i>El Log</div></div>'
                f'<div class="cn" style="left:322px;top:18px;width:558px;height:96px;background:{CARBON};color:{HUESO}">{tit}</div>'
                f'<div class="cn" style="left:892px;top:18px;width:170px;height:96px;background:{HUESO};color:{TINTA};justify-content:center"><div class="fx" style="font-size:62px">N.º {s.num}</div></div>'
                f'<div class="cn" style="left:18px;top:126px;width:196px;height:76px;background:{AMA};color:{TINTA};justify-content:center"><div class="fx" style="font-size:54px">Último</div></div>'
                f'<div class="cn" style="left:226px;top:126px;width:836px;height:76px;background:{GRAFITO};color:{HUESO}"><div class="mq fc" style="font-size:44px"><div style="display:flex;align-items:center">{co}</div>'
                f'<div style="display:flex;align-items:center">{co}</div><div style="display:flex;align-items:center">{co}</div></div></div>')

    def pagina(s, k):
        sec = s.secs[k]
        sig = s.secs[k + 1] if k + 1 < len(s.secs) else None
        if sig:
            assert sec.port, f'{sec.pid}: falta portal()'
            L = sec.los[sec.port]
            r = sec.vivo[sec.port]
            L.segs.append([round(sec.S1 - ZAMB, 3), *r, 0, 0, 1080, 1920, ZAMB, 'x', 1])
            L.volt.append([round(sec.S1 - ZAMB - VOLT, 3), VOLT])
            S(sec.S1 - ZAMB - VOLT, 'hoja', g=.8)
            S(sec.S1 - ZAMB, 'whoosh', ZAMB + .1, 1.0)
            S(sec.S1, 'bum', g=.55)
        cuerpo = ''
        for id_ in sec.orden:
            L = sec.los[id_]
            if not L.segs:
                continue
            caras = ''.join(f'<div class="cara" style="--bg:{c["bg"]};--tx:{c["tinta"]}" data-f=\'{J({"a": c["a"], "rw": c["rw"], "rh": c["rh"], "anc": c["anc"]})}\'>'
                            f'<div class="cz" style="width:{c["rw"]}px;height:{c["rh"]}px">{c["html"]}</div></div>' for c in sorted(L.caras, key=lambda c: c['a']))
            rep, p = '', ''
            if sig and id_ == sec.port:
                ini = [(sig.los[i].color, sig.los[i].segs[0]) for i in sig.orden if sig.los[i].segs and abs(sig.los[i].segs[0][0] - sig.S0) < 1e-6]
                rep = (f'<div class="rep" style="background:{sig.fondo}">' + ''.join(f'<i style="background:{c}" data-r=\'{J(g[5:9])}\'></i>' for c, g in ini) + '</div>')
                p = f' data-p="{round(sec.S1 - ZAMB, 3)}"'
            cuerpo += (f'<div class="ls" id="l-{id_}" style="--c:{L.color}" data-z="{L.z}" data-t=\'{J([[round(g[0], 3), *g[1:]] for g in L.segs])}\''
                       + (f" data-v='{J(L.volt)}'" if L.volt else '') + p + f'>{caras}{rep}</div>')
        gem = ''
        if sig:
            gem = ''.join(f'<div class="ls tw" style="--c:{sig.los[i].color};visibility:visible;display:none;left:{g[5]}px;top:{g[6]}px;width:{g[7]}px;height:{g[8]}px;border-radius:{RAD}px;z-index:{sig.los[i].z}"></div>'
                          for i in sig.orden for g in sig.los[i].segs[:1] if abs(g[0] - sig.S0) < 1e-6)
        cuerpo += gem
        js = (JS.replace('__S0__', str(sec.S0)).replace('__RAD__', str(RAD)).replace('__VOLT__', str(VOLT))
              .replace('__FP__', str(sec.S1) if sig else 'null').replace('__BG__', J([sec.fondo, sig.fondo if sig else sec.fondo])))
        return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>'
                f'<div id="mu" style="background:{sec.fondo}">{s.cinta(k)}{cuerpo}</div><script>{js}</script></body></html>')

    def escribe(s):
        work = os.path.join(s.out, '_html')
        os.makedirs(work, exist_ok=True)
        lista, ovs, total = [], [], 0
        for k, sec in enumerate(s.secs):
            html = s.pagina(k)
            ultimo = k + 1 == len(s.secs)
            fin = s.fin if ultimo else round(sec.S1 + COLA, 2)
            path = f'{work}/{sec.pid}.html'
            open(path, 'w').write(html)
            lista.append([path, round(fin - sec.S0, 2), f'{s.out}/{s.pre}{sec.pid}.webm', 2])
            ovs.append({'file': f'{s.rel}/{s.pre}{sec.pid}.webm', 'html': f'{s.rel}/_html/{sec.pid}.html', 'start': sec.S0, 'end': fin, 'trimIn': 0, 'scale': 1, 'position': 'center'})
            n = len(re.findall(r'data-m=', html)) - len(re.findall(r'data-m=', s.cinta(k)))
            total += n + sum(1 for L in sec.los.values() if L.segs)
        json.dump(lista, open(f'{s.out}/lista.json', 'w'), indent=1, ensure_ascii=False)
        json.dump(ovs, open(f'{s.out}/overlays.json', 'w'), indent=1, ensure_ascii=False)
        json.dump(sorted(SFX, key=lambda e: e['t']), open(f'{s.out}/efectos.json', 'w'), indent=0)
        print(f'{len(s.secs)} páginas · {total} elementos animados · {len(SFX)} efectos')
        return total
