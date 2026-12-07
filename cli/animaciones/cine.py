"""Estilo «Cine» de la serie Archivo: documental 3D cinematográfico vertical (1080×1920), tipo Zack D. Films / fern.

Cada frase de la voz es un PLANO de cine en three.js (cine.js): materiales físicos, luz clave cálida + contraluz frío sobre
fondo oscuro con niebla, partículas deterministas (fuego, humo, chispas, agua) y posproceso propio (profundidad de campo,
bloom, aberración cromática, viñeta, grano). La cámara nunca está quieta y entre planos hay CORTE SECO (nada se desvanece).
Encima va una capa DOM de rótulos (Anton + JetBrains Mono) que entran con golpe/barrido/tecleo y salen por corte.

    import cine as C
    C.configura(8)                                   # archivo/8 → animaciones-b/, prefijo «av8b-», voz/palabras.json
    T = dict(despega=C.W('despega'), …, FIN=FIN)     # tiempos (segundos de voz-editada.wav) que el mundo JS recibe como T
    MUNDO = open('…/archivo08-ariane-cine.js').read()   # declara planos con K.plano(id, a, b, opciones, (g, K) => update)
    def p1():
        b = C.rot('37 s', 70, 300, 380, 0, .55) + C.chip('PRIMER VUELO', 70, 760, 2.2, 4.5)
        return C.pagina(0, 4.55, b, MUNDO, T)
    C.escribe([('p1-gancho', 0, 4.55, p1), …], FIN)   # .html + overlays.json + lote.json (+ subtítulos «sub»)

Piezas DOM (x, y en px; t0/t1 en segundos del video final): rot (titular Anton), mono (dato), chip (etiqueta con fondo),
num (contador / cronómetro), barra (subrayado o tachón), sello (identidad «ARCHIVO NN», lo pone pagina()).
Zonas: sello y 236; rótulos x 60–920 / y 300–1290; subtítulos y 1350–1510; nada importante a la derecha de x 920.
"""
import html as H
import json, os, subprocess, sys, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
THREE = 'https://cdn.jsdelivr.net/npm/three@0.170.0'
RUNTIME = open(os.path.join(AQUI, 'cine.js')).read()
FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Anton&family=JetBrains+Mono:wght@700;800&display=block" rel="stylesheet">')
CAP = os.path.join(AQUI, 'capturar.ts')
COLA = .1

AMBAR, ROJO, VERDE, CIAN, HUESO, TINTA = '#ffb21e', '#ff3b2f', '#3dff9a', '#5fd4ff', '#f4efe6', '#07080c'
C = dict(n=0, OUT='', REL='', VOZ='', PRE='', PAL=None)

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#000;-webkit-font-smoothing:antialiased;font-synthesis:none}
#c3{position:absolute;inset:0}#c3 canvas{display:block}
#ui{position:absolute;inset:0;z-index:5;pointer-events:none}
.r{position:absolute;visibility:hidden;white-space:nowrap;transform-origin:0 60%;will-change:transform,clip-path}
.an{font-family:Anton,sans-serif;font-weight:400;text-transform:uppercase;line-height:.98;color:#fff;letter-spacing:.005em;
  -webkit-text-stroke:14px #07080c;paint-order:stroke fill;text-shadow:7px 9px 0 #07080c}
.mo{font-family:'JetBrains Mono',monospace;font-weight:800;line-height:1.1;color:#fff;-webkit-text-stroke:9px #07080c;paint-order:stroke fill}
.ch{font-family:'JetBrains Mono',monospace;font-weight:800;line-height:1;text-transform:uppercase;color:#07080c;background:var(--bg,#ffb21e);
  padding:12px 18px 13px;letter-spacing:.02em;box-shadow:6px 7px 0 #07080c}
.ch.osc{color:#fff;background:#07080c;border:3px solid var(--bg,#ffb21e);box-shadow:none}
.ba{background:var(--bg,#ff3b2f);box-shadow:5px 6px 0 #07080c}
/* sello de la serie: claqueta mínima */
.sello{position:absolute;left:60px;top:236px;display:flex;align-items:stretch;font:800 26px/1 'JetBrains Mono',monospace;letter-spacing:.14em;color:#fff}
.sello b{background:#ffb21e;color:#07080c;padding:9px 12px 10px;font-weight:800}
.sello i{font-style:normal;background:#07080c;padding:9px 12px 10px;border:3px solid #ffb21e;border-left:0}
"""


def configura(n, letra='b', pre=None):
    """Rutas de archivo/<n>: salida en animaciones-<letra>/ (SALIDA y REL las cambian), prefijo «av<n><letra>-»."""
    C['n'] = n
    C['OUT'] = os.path.abspath(os.environ.get('SALIDA', os.path.expanduser(f'~/Documents/Videos/archivo/{n}/animaciones-{letra}')))
    C['REL'] = os.environ.get('REL', f'archivo/{n}/animaciones-{letra}')
    C['VOZ'] = os.environ.get('VOZ', os.path.expanduser(f'~/Documents/Videos/archivo/{n}/voz'))
    C['PRE'] = pre or f'av{n}{letra}-'
    C['PAL'] = None


# ------------------------------------------------------------------ palabras de la voz
_norm = lambda s: unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode().strip('.,;:¿?¡!«»"…')


def _pal():
    if C.get('PAL') is None:
        C['PAL'] = [(_norm(w['word']), w['start'], w['end']) for w in json.load(open(os.path.join(C['VOZ'], 'palabras.json')))['words']]
    return C['PAL']


def W(palabra, desde=0.0, fin=False):
    """Inicio (o fin con fin=True) de la primera palabra que coincide a partir de `desde` (segundos de voz-editada.wav)."""
    for w, a, b in _pal():
        if a >= desde - .01 and w == _norm(palabra):
            return round(b if fin else a, 2)
    raise KeyError(f'{palabra} (desde {desde})')


def fin_voz():
    return _pal()[-1][2]


# ------------------------------------------------------------------ rótulos DOM
def _r(cls, inner, x, y, t0, t1, fx, st='', d=None, extra=''):
    return (f'<div class="r {cls}" data-a="{t0:.3f}" data-b="{t1:.3f}" data-fx="{fx}"' + (f' data-d="{d}"' if d else '') + extra
            + f' style="left:{x}px;top:{y}px;{st}">{inner}</div>')


def rot(txt, x, y, px, t0, t1, fx='golpe', color='#fff', st='', d=None):
    """Titular Anton en mayúsculas con contorno negro. fx: golpe (cae de grande a su tamaño), barre, sube, corte."""
    return _r('an', txt, x, y, t0, t1, fx, f'font-size:{px}px;color:{color};{st}', d)


def mono(txt, x, y, px, t0, t1, fx='barre', color='#fff', st='', d=None, cps=None):
    """Dato en JetBrains Mono. fx='tecla' lo escribe letra por letra (cps = caracteres por segundo)."""
    return _r('mo', txt, x, y, t0, t1, fx, f'font-size:{px}px;color:{color};{st}', d, f' data-cps="{cps}"' if cps else '')


def chip(txt, x, y, t0, t1, bg=AMBAR, px=44, fx='barre', osc=False, st='', d=None, parpadea=None):
    """Etiqueta mono con fondo de color (osc=True: negra con borde). parpadea=(periodo, hasta) parpadea al entrar."""
    return _r('ch' + (' osc' if osc else ''), txt, x, y, t0, t1, fx, f'font-size:{px}px;--bg:{bg};{st}', d,
              f' data-bk="{parpadea[0]},{parpadea[1]}"' if parpadea else '')


def num(keys, x, y, px, t0, t1, f='', pre='', suf='', color='#fff', cls='an', fx='corte', st=''):
    """Contador: keys = [[t, valor], [t, valor, 'l'|'o'|''], …] (segundos globales; 'l' lineal, 'o' frena al final).
    f: '' entero · 'e' con espacios de millar · '1' un decimal · 't' cronómetro mm:ss.cc"""
    k = json.dumps([list(q) for q in keys])
    inner = f"<span data-n='{k}'" + (f' data-f="{f}"' if f else '') + (f' data-pre="{pre}"' if pre else '') + (f' data-suf="{suf}"' if suf else '') + '>0</span>'
    return _r(cls, inner, x, y, t0, t1, fx, f'font-size:{px}px;color:{color};{st}')


def barra(x, y, w, h, t0, t1, bg=ROJO, fx='barre', st='', d=None):
    """Barra sólida (subrayado, tachón): entra barriendo."""
    return _r('ba', '', x, y, t0, t1, fx, f'width:{w}px;height:{h}px;--bg:{bg};{st}', d)


def sello(n):
    return f'<div class="sello"><b>ARCHIVO</b><i>{n:02d}</i></div>'


# ------------------------------------------------------------------ página
def pagina(S0, S1, body, mundo, T=None, con_sello=True):
    """Página opaca vertical: lienzo 3D (#c3) + rótulos (#ui). mundo = JS que declara planos con K.plano (ve K, THREE, T).
    Solo se construyen los planos que tocan [S0, S1]; el último se sigue dibujando 0.1 s más (la cola bajo la página siguiente)."""
    rt = RUNTIME.replace('__MUNDO__', mundo)
    cfg = json.dumps(dict(S0=S0, S1=S1, T=T or {}))
    pre = ('<script>window.__CINE=' + cfg + ';window.__c3=new Promise((ok,no)=>{window.__c3ok=ok;'
           "addEventListener('error',e=>no(new Error('cine: '+(e.message||e.error))));addEventListener('unhandledrejection',e=>no(e.reason))});"
           'window.__listo=window.__c3;</script>')
    imap = f'<script type="importmap">{{"imports":{{"three":"{THREE}/build/three.module.js","three/addons/":"{THREE}/examples/jsm/"}}}}</script>'
    return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style>{pre}{imap}</head><body>'
            f'<div id="c3"></div><div id="ui">{sello(C["n"]) if con_sello else ""}{body}</div>\n<script type="module">{rt}</script></body></html>')


def subtitulos(G, fin, ocultar=(), top=1350):
    """Capa transparente de subtítulos en estilo Cine: Anton en mayúsculas con contorno negro, palabra por palabra;
    la palabra activa va en ámbar y un poco más grande. El grupo entra con un golpe (sin desvanecer)."""
    data = json.dumps([dict(i=round(g['ini'], 2), f=round(g['fin'], 2), w=[[H.escape(w), round(a, 2), round(b, 2)] for w, a, b in g['w']]) for g in G],
                      ensure_ascii=False)
    css = ("*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:transparent}"
           f"#s{{position:absolute;left:60px;right:160px;top:{top}px;height:170px;display:flex;align-items:center;justify-content:center;text-align:center}}"
           "#s .l{display:inline-block;font-family:Anton,sans-serif;font-size:82px;line-height:1.04;text-transform:uppercase;color:#fff;letter-spacing:.01em;"
           "-webkit-text-stroke:14px #07080c;paint-order:stroke fill;text-shadow:6px 8px 0 #07080c;transform-origin:50% 60%}"
           "#s i{font-style:normal;display:inline-block;transform-origin:50% 70%}#s i.on{color:#ffb21e}")
    js = (f"const G={data},O={json.dumps([list(r) for r in ocultar])};const el=document.getElementById('s');"
          "const eo=p=>1-Math.pow(1-p,3);"
          "window.__seek=s=>{if(O.some(([a,b])=>s>=a&&s<b)){el.innerHTML='';return}"
          "const k=G.findIndex(g=>s>=g.i-.001&&s<g.f);if(k<0){el.innerHTML='';return}"
          "const g=G[k];let on=-1;g.w.forEach(([w,a],j)=>{if(s>=a-.04)on=j});"
          "const p=Math.min(1,Math.max(0,(s-g.i)/.1));const sc=1+(1-eo(p))*.22;"
          "el.innerHTML=`<span class=l style=\"transform:scale(${sc.toFixed(3)})\">`+g.w.map(([w,a],j)=>{"
          "const q=j===on?Math.min(1,Math.max(0,(s-a+.04)/.1)):1;const z=j===on?1.1+(1-eo(q))*.14:1;"
          "return `<i class=\"${j===on?'on':''}\" style=\"transform:scale(${z.toFixed(3)})\">${w}</i>`}).join(' ')+'</span>'};"
          "window.__listo=document.fonts.load('400 82px Anton').then(()=>document.fonts.ready).then(()=>{if(!document.fonts.check('400 82px Anton'))throw new Error('falta Anton')}).then(()=>window.__seek(0));")
    return (f'<!doctype html><html><head><meta charset=utf-8>{FONTS}<style>{css}</style></head><body><div id=s></div><script>{js}</script></body></html>')


def escribe(paginas, fin, ocultar=(), ids=None, subs=True):
    """paginas = [(id, S0, S1, f)] contiguas de 0 a fin; f() → html. Escribe <PRE><id>.html en la carpeta de salida (+ la capa
    «sub»), overlays.json y lote.json. ids (o argv) = solo regenerar esas páginas (no toca overlays). SOLO_HTML=1 no captura."""
    os.makedirs(C['OUT'], exist_ok=True)
    ids = list(ids if ids is not None else sys.argv[1:])
    todas = list(paginas)
    for (_, _, b, _), (_, a2, _, _) in zip(todas, todas[1:]):
        assert abs(b - a2) < 1e-6, f'hueco entre páginas en {b} / {a2}'
    assert abs(todas[0][1]) < 1e-6 and abs(todas[-1][2] - fin) < 1e-6, 'las páginas deben cubrir 0 → fin'
    if subs:
        G = json.load(open(os.path.join(C['VOZ'], 'grupos.json')))
        todas.append(('sub', 0.0, fin, lambda: subtitulos(G, fin, ocultar=ocultar)))
    lote, ovs = [], []
    for pid, a, b, f in todas:
        if pid != 'sub':
            assert b - a <= 15.5, f'{pid} dura {b - a:.1f} s (máx. ~15 s por pieza)'
        fn = b if b >= fin - .001 else round(b + COLA, 2)
        nombre = f"{C['PRE']}{pid}"
        ruta = os.path.join(C['OUT'], f'{nombre}.html')
        if not ids or any(pid.startswith(i) for i in ids):
            open(ruta, 'w').write(f())
            lote.append(dict(html=ruta, dur=round(fn - a, 3), out=os.path.join(C['OUT'], f'{nombre}.webm')))
        ovs.append(dict(file=f"{C['REL']}/{nombre}.webm", html=f"{C['REL']}/{nombre}.html", start=round(a, 2), end=round(min(fn, fin), 2),
                        trimIn=0, scale=1, position='center'))
    if not ids:
        json.dump(ovs, open(os.path.join(C['OUT'], 'overlays.json'), 'w'), indent=2, ensure_ascii=False)
    ruta_lote = os.path.join(C['OUT'], 'lote.json' if not ids else 'lote-parcial.json')
    json.dump(lote, open(ruta_lote, 'w'), indent=2, ensure_ascii=False)
    print(f"{len(lote)} páginas en {C['OUT']}")
    if not os.environ.get('SOLO_HTML'):
        subprocess.run(['node', CAP, '--lote', ruta_lote], check=True)
    return ovs
