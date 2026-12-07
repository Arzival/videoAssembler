"""Estilo «Directo» (propuesta para El Log): transmisión en vivo desde un plató virtual de noticiero en 3D (1080×1920).

El mundo (directo.js) es UN solo plató con tres sets (I, C, D), cada uno con su pantalla LED vertical 9:16; los gráficos de
realidad aumentada salen del piso pulido (se reflejan) y la cámara es una grúa en plano secuencia. Todas las páginas dibujan
el mismo mundo en función del segundo global, así que los empalmes son exactos por construcción. Dos transiciones, sin
fundidos: barrido de grúa de un set a otro (claves de cámara) y ZAMBULLIDA a la pantalla del set, que muestra el primer cuadro
de la sección siguiente y al llenar el cuadro ya es esa sección.
Encima va el paquete gráfico del canal en DOM nítido: cinta («● EL LOG», N.º, EN VIVO, titular en curso, texto corrido
«ÚLTIMO»), titulares cinéticos, tercios inferiores con barra de color, sellos y contadores (algunos clavados a un punto 3D).

    import directo as D
    D.configura('~/Documents/Videos/el log/20/directo', 'el log/20/directo', 'ell20d-', fin=99.1, num=18)
    D.seccion('e00-gancho', 0.0, 8.35, 'C', '#ff2d20', 'GO|RUST')            # id, inicio, fin, set, acento, palabra de la pantalla
    D.cam(0.0, 'C', (0.6, 2.6, 11), (0, 1.15, 0), 40)                         # clave de grúa: t, set, posición y mira (x relativo al set), fov
    D.zambullida(15.85, 'D')                                                 # la sección que termina en 15.85 sale por la pantalla del set D
    D.tit(['Laravel ahora', 'existe en *Go*'], [.15, .58, .96, 1.44, 1.59], b=2.9)    # titular: una hora por palabra
    D.tercio('1 · Simple y fácil de aprender', 1300, 43.35, 52.6)            # tercio inferior con barra de acento
    D.S(4.32, 'whoosh', .5)                                                   # efecto de sonido (tipos de cli/efectos-reales.py)
    D.escribe(MUNDO_JS, CAPS, CORRIDO, T)                                     # .html por sección + lista.json + overlays.json + efectos.json

Zonas en pantalla: cinta y 0–236 · titulares y 290–700 · gráficos AR al centro · tercios y 1250–1640 · nada importante abajo de 1650.
"""
import html as H
import json, os, re, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
THREE = 'https://cdn.jsdelivr.net/npm/three@0.170.0'
RUNTIME = open(os.path.join(AQUI, 'directo.js')).read()
FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Barlow+Condensed:wght@600;700;800&family=Instrument+Serif:ital@0;1'
         '&family=JetBrains+Mono:wght@700&display=block" rel="stylesheet">')
COLA = .1
ZX = dict(I=-13.0, C=0.0, D=13.0)
ROJO, AZUL, TINTA, HUESO, VERDE, AMBAR = '#ff2d20', '#2f6bff', '#060a18', '#f4f1ea', '#27e08a', '#ffb21e'
C = dict(OUT='', REL='', PRE='', FIN=0.0, NUM=0, PAL=None, VOZ='')
SECS, CAMK, DIVES, SFX, DOM = [], [], [], [], {}

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#02030a;-webkit-font-smoothing:antialiased;font-synthesis:none}
#c3{position:absolute;inset:0}#c3 canvas{display:block}
#ui{position:absolute;inset:0;z-index:5;pointer-events:none;font-family:'Barlow Condensed',sans-serif;color:#fff}
.r{position:absolute;left:0;top:0;visibility:hidden;white-space:nowrap;transform-origin:0 60%;will-change:transform,clip-path}
.r[data-pin]{transform-origin:50% 100%}
/* titular: Anton con contorno; la palabra clave va en placa del acento */
.tl{position:relative;display:flex;gap:.2em;align-items:flex-end}
.tw{position:relative;transform-origin:50% 60%;font-family:Anton,sans-serif;text-transform:uppercase;line-height:1;color:#fff;letter-spacing:.005em;-webkit-text-stroke:16px #060a18;paint-order:stroke fill;text-shadow:0 10px 0 #060a18}
.tw.k{-webkit-text-stroke:0;text-shadow:none;color:var(--kc,#fff);background:var(--ac,#ff2d20);padding:.02em .14em .06em;box-shadow:0 10px 0 #060a18,inset 0 -8px 0 rgba(0,0,0,.18)}
/* rótulo corto (antetítulo) */
.ch{font-weight:800;font-size:46px;line-height:1;text-transform:uppercase;letter-spacing:.04em;color:#060a18;background:#f4f1ea;padding:10px 18px 12px;border-left:14px solid var(--ac,#ff2d20);box-shadow:0 8px 0 rgba(6,10,24,.85)}
.ch.osc{color:#fff;background:#060a18}
/* tercio inferior: barra de acento + placa */
.t3{display:flex;align-items:stretch;box-shadow:0 10px 0 rgba(2,3,10,.8)}
.t3 i{display:block;width:22px;background:var(--ac,#ff2d20)}
.t3 b{display:block;font-weight:800;font-size:var(--px,64px);line-height:1;text-transform:uppercase;letter-spacing:.01em;color:#fff;background:#0a1230;padding:18px 26px 22px;border-top:3px solid rgba(255,255,255,.22)}
.t3.cl b{background:#f4f1ea;color:#060a18;border-top-color:#fff}
.t3 u{text-decoration:none;display:flex;align-items:center;font-family:Anton;font-size:calc(var(--px,64px)*.86);padding:0 20px 4px;background:var(--ac,#ff2d20);color:var(--kc,#fff)}
/* número grande (contador) y su etiqueta */
.nm{font-family:Anton,sans-serif;line-height:.9;color:var(--c,#fff);-webkit-text-stroke:14px #060a18;paint-order:stroke fill;text-shadow:0 8px 0 #060a18;text-align:center}
.et{font-weight:800;font-size:44px;line-height:1;text-transform:uppercase;letter-spacing:.05em;background:#060a18;color:#fff;padding:8px 14px 10px;border-bottom:6px solid var(--c,#fff);text-align:center}
/* sello y marcas */
.se{font-family:Anton,sans-serif;text-transform:uppercase;line-height:1;color:var(--c,#27e08a);border:9px solid var(--c,#27e08a);padding:.08em .26em .12em;background:#060a18;box-shadow:0 10px 0 rgba(2,3,10,.8);letter-spacing:.02em}
.ok{width:var(--px,92px);height:var(--px,92px);border-radius:50%;background:var(--c,#27e08a);color:#060a18;font:400 calc(var(--px,92px)*.72)/var(--px,92px) Anton;text-align:center;box-shadow:0 8px 0 #060a18,0 0 0 7px #060a18}
.mo{font-family:'JetBrains Mono',monospace;font-weight:700;font-size:44px;line-height:1.3;color:#d8e6ff;background:#060a18;border:3px solid #2a3a6e;border-left:14px solid var(--ac,#ff2d20);padding:14px 22px 16px;white-space:pre}
/* cinta del canal */
.cinta{position:absolute;left:0;right:0;top:0;height:236px;z-index:20}
.cinta .a{position:absolute;left:0;right:0;top:0;height:118px;background:linear-gradient(#0b1434,#070d24);border-bottom:4px solid #ff2d20}
.cinta .lg{position:absolute;left:0;top:0;height:118px;display:flex;align-items:center;gap:16px;background:#ff2d20;padding:0 30px 0 34px;font-family:Anton;font-size:74px;letter-spacing:.01em;color:#fff;clip-path:polygon(0 0,100% 0,calc(100% - 26px) 100%,0 100%)}
.cinta .lg s{display:block;width:26px;height:26px;border-radius:50%;background:#fff;text-decoration:none}
.cinta .nu{position:absolute;left:356px;top:18px;font-weight:800;font-size:40px;letter-spacing:.06em;color:#9fb6e8;text-transform:uppercase}
.cinta .vivo{position:absolute;left:356px;top:64px;display:flex;align-items:center;gap:10px;font-weight:800;font-size:40px;letter-spacing:.07em;color:#fff}
.cinta .vivo i{display:block;width:20px;height:20px;border-radius:50%;background:#ff2d20;box-shadow:0 0 0 4px rgba(255,45,32,.35)}
.cinta .cp{position:absolute;right:34px;top:20px;height:80px;display:flex;align-items:center;font-family:Anton;font-size:62px;text-transform:uppercase;color:#fff;visibility:hidden}
.cinta .b{position:absolute;left:0;right:0;top:122px;height:58px;background:#f4f1ea;display:flex;align-items:center;overflow:hidden}
.cinta .ul{position:relative;z-index:2;height:100%;display:flex;align-items:center;padding:0 22px 0 34px;background:#060a18;color:#fff;font-weight:800;font-size:38px;letter-spacing:.08em;clip-path:polygon(0 0,100% 0,calc(100% - 16px) 100%,0 100%)}
.cinta .tick{position:absolute;left:0;right:0;top:0;bottom:0;display:flex;align-items:center}
.cinta .mv{display:flex;gap:44px;white-space:nowrap;padding-left:1080px;font-weight:700;font-size:40px;color:#060a18;text-transform:uppercase;will-change:transform}
.cinta .mv em{font-style:normal;color:#ff2d20}
"""


def configura(out, rel, pre, fin, num, voz=None):
    C.update(OUT=os.path.expanduser(out), REL=rel, PRE=pre, FIN=fin, NUM=num, VOZ=os.path.expanduser(voz) if voz else '', PAL=None)
    del SECS[:], CAMK[:], DIVES[:], SFX[:]
    DOM.clear()


# ------------------------------------------------------------------ palabras de la voz
_norm = lambda s: unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode().strip('.,;:¿?¡!«»"…%')


def W(palabra, desde=0.0, fin=False):
    """Inicio (o fin) de la primera palabra de la voz que coincide a partir de `desde`."""
    if C['PAL'] is None:
        C['PAL'] = [(_norm(w['word']), w['start'], w['end']) for w in json.load(open(os.path.join(C['VOZ'], 'palabras.json')))['words']]
    for w, a, b in C['PAL']:
        if a >= desde - .01 and w == _norm(palabra):
            return round(b if fin else a, 2)
    raise KeyError(f'{palabra} (desde {desde})')


# ------------------------------------------------------------------ secciones, cámara, sonido
def seccion(pid, a, b, z, ac, kw, sal=None, alerta=False, **kw2):
    """Sección [a, b) en el set z. ac = acento; kw = palabra de la pantalla del set ('A|B' = dos líneas).
    sal = segundo en que los gráficos AR se guardan en el piso (lo pone solo zambullida())."""
    SECS.append(dict(id=pid, a=a, b=b, z=z, ac=ac, kw=kw, sal=sal, alerta=alerta, **kw2))
    DOM[pid] = []
    C['sec'] = SECS[-1]
    return SECS[-1]


def cam(t, z, pos, mira, fov=40, curva='io'):
    CAMK.append([round(t, 3), [ZX[z] + pos[0], pos[1], pos[2]], [ZX[z] + mira[0], mira[1], mira[2]], fov, curva])


def zambullida(tc, z, d=.7, s0=.5):
    """La sección que termina en tc sale por la pantalla del set z: .55 s para cuadrarse + d de zambullida."""
    DIVES.append(dict(tc=tc, z=z, d=d, s0=s0))
    s = next(s for s in SECS if abs(s['b'] - tc) < 1e-6)
    s['post'] = 0
    S(tc - d - .5, 'riser', d + .5, .7); S(tc - d, 'whoosh', d, 1); S(tc - .03, 'bum', g=.9)
    return round(tc - d, 3)          # hasta aquí pueden quedarse los rótulos de la sección


def barrido(tc, d=.6):
    """Sonido del barrido de grúa entre sets (el movimiento lo dan las claves de cámara)."""
    S(tc - d / 2, 'whoosh', d, .9)


def S(t, tipo, dur=None, g=None):
    SFX.append({'t': round(t, 3), 'tipo': tipo, **({'dur': round(dur, 3)} if dur else {}), **({'g': g} if g else {})})


# ------------------------------------------------------------------ rótulos DOM (se añaden a la sección en curso)
def _r(inner, a, b, fx='golpe', st='', d=None, pin=None, tr=None, cls=''):
    b = (C['FIN'] + 1 if C['sec']['b'] >= C['FIN'] - 1e-3 else C['sec']['b'] - .1) if b is None else b      # la última sección se queda hasta el final
    h = (f'<div class="r {cls}" data-a="{a:.3f}" data-b="{b:.3f}" data-fx="{fx}"' + (f' data-d="{d}"' if d else '') + (f' data-pin="{pin}"' if pin else '')
         + (f' data-tr="{tr}"' if tr else '') + f' style="{st}">{inner}</div>')
    DOM[C['sec']['id']].append(h)
    return h


def _pos(x, y):
    return f'translate({x}px,{y}px)'


def tit(lineas, tiempos, b=None, y=300, px=150, x=54, kc='#fff', son='pop'):
    """Titular cinético: una hora por palabra (lista) o (t0, paso). *palabra* = placa del acento. Cada palabra cuenta como elemento."""
    pal = [w for l in lineas for w in l.split()]
    if isinstance(tiempos, tuple):
        tiempos = [round(tiempos[0] + i * tiempos[1], 3) for i in range(len(pal))]
    assert len(tiempos) == len(pal), f'{len(pal)} palabras y {len(tiempos)} tiempos en {lineas}'
    i = 0
    for n, l in enumerate(lineas):
        ws = l.split()
        for j, w in enumerate(ws):
            cls = lambda q: 'tw k' if q.startswith('*') else 'tw'
            # cada palabra es un .r propio; las anteriores de su línea van ocultas para darle su sitio
            fant = ''.join(f'<span class="{cls(q)}" style="visibility:hidden">{H.escape(q.replace("*", ""))}</span>' for q in ws[:j])
            _r(f'<div class="tl" style="font-size:{px}px;--kc:{kc}">{fant}<span class="{cls(w)}">{H.escape(w.replace("*", ""))}</span></div>', tiempos[i], b,
               'golpe', st='transform-origin:100% 60%', tr=_pos(x, round(y + n * px * 1.18)), d=.16)
            S(tiempos[i], son if w.startswith('*') else 'tic', g=.8 if w.startswith('*') else .5)
            i += 1


def chip(txt, x, y, a, b=None, osc=False, px=46):
    S(a, 'clic', g=.6)
    return _r(f'<div class="ch{" osc" if osc else ""}" style="font-size:{px}px">{H.escape(txt)}</div>', a, b, 'barre', tr=_pos(x, y), d=.22)


def tercio(txt, y, a, b=None, x=54, px=64, claro=False, marca=None, kc='#fff'):
    """Tercio inferior: barra del acento + placa; marca = texto corto en caja del acento a la derecha."""
    S(a, 'whoosh', .25, .55)
    m = f'<u style="--kc:{kc}">{H.escape(marca)}</u>' if marca else ''
    return _r(f'<div class="t3{" cl" if claro else ""}" style="--px:{px}px"><i></i><b>{txt}</b>{m}</div>', a, b, 'barre', tr=_pos(x, y), d=.28)


def num(keys, x=None, y=None, a=0, b=None, px=150, color='#fff', suf='', pre='', pin=None, son=True):
    """Contador grande. keys = [(t, v), …]. Con pin = nombre de un ancla 3D, queda clavado a ese punto (centrado, encima)."""
    if son and len(keys) > 1:
        S(keys[1][0] if keys[0][1] == keys[1][1] else keys[0][0], 'riser', max(.3, keys[-1][0] - keys[0][0]), .5)
    k = json.dumps([[round(t, 3), v] for t, v in keys])
    return _r(f"<div class=\"nm\" style=\"font-size:{px}px;--c:{color}\" data-n='{k}' data-pre=\"{pre}\" data-suf=\"{suf}\"></div>", a, b, 'golpe', pin=pin,
              tr=None if pin else _pos(x, y), d=.2)


def etiqueta(txt, a, b=None, pin=None, x=None, y=None, color='#fff', px=44):
    return _r(f'<div class="et" style="--c:{color};font-size:{px}px">{H.escape(txt)}</div>', a, b, 'golpe', pin=pin, tr=None if pin else _pos(x, y), d=.18)


def sello(txt, x, y, a, b=None, px=96, color=VERDE, rot=-4):
    S(a, 'sello')
    return _r(f'<div class="se" style="font-size:{px}px;--c:{color}">{H.escape(txt)}</div>', a, b, 'golpe', tr=f'{_pos(x, y)} rotate({rot}deg)', d=.2)


def palomita(x=None, y=None, a=0, b=None, px=92, color=VERDE, marca='✓', pin=None):
    S(a, 'check' if marca == '✓' else 'tachon')
    return _r(f'<div class="ok" style="--px:{px}px;--c:{color}">{marca}</div>', a, b, 'golpe', pin=pin, tr=None if pin else _pos(x, y), d=.2, st='transform-origin:50% 50%')


def codigo(lineas, x, y, b=None, px=44):
    """Bloque de código: [(texto, t)], cada línea entra tecleada (barrido)."""
    for i, (tx, t) in enumerate(lineas):
        S(t, 'teclado'); S(t + .15, 'teclado'); S(t + .3, 'teclado')
        _r(f'<div class="mo" style="font-size:{px}px">{H.escape(tx)}</div>', t, b, 'barre', tr=_pos(x, round(y + i * px * 1.95)), d=.45)


def libre(html, a, b=None, fx='golpe', x=0, y=0, **kw):
    return _r(html, a, b, fx, tr=_pos(x, y), **kw)


# ------------------------------------------------------------------ cinta del canal
def cinta(caps, corrido):
    cp = ''.join(f'<span class="cp" data-a="{t}" data-b="{caps[i + 1][0] if i + 1 < len(caps) else 1e9}">{H.escape(n)}</span>' for i, (t, n) in enumerate(caps))
    tk = '<em>●</em>'.join(f'<span>{H.escape(c)}</span>' for c in corrido)
    return (f'<div class="cinta"><div class="a"></div><div class="lg"><s></s>EL LOG</div><div class="nu">N.º {C["NUM"]}</div>'
            f'<div class="vivo"><i></i>EN VIVO</div>{cp}'
            f'<div class="b"><div class="tick"><div class="mv">{tk}<em>●</em>{tk}<em>●</em>{tk}</div></div><div class="ul">ÚLTIMO</div></div></div>')


# ------------------------------------------------------------------ páginas
def _claves():
    ks = sorted(CAMK, key=lambda k: k[0])
    for d in DIVES:
        ant = [k for k in ks if k[0] < d['tc'] - 1e-6]
        if ant:
            ks.append([round(d['tc'] - .001, 3)] + ant[-1][1:])
    return sorted(ks, key=lambda k: k[0])


def pagina(S0, S1, body, mundo, T=None, todo=False):
    rt = RUNTIME.replace('__MUNDO__', mundo)
    cfg = json.dumps(dict(S0=S0, S1=S1, FIN=C['FIN'], NUM=C['NUM'], ZX=ZX, SECS=SECS, CAM=_claves(), DIVES=DIVES, T=T or {}, TODO=todo), ensure_ascii=False)
    pre = ('<script>window.__DIR=' + cfg + ';window.__c3=new Promise((ok,no)=>{window.__c3ok=ok;'
           "addEventListener('error',e=>no(new Error('directo: '+(e.message||e.error))));addEventListener('unhandledrejection',e=>no(e.reason))});"
           'window.__listo=window.__c3;</script>')
    imap = f'<script type="importmap">{{"imports":{{"three":"{THREE}/build/three.module.js","three/addons/":"{THREE}/examples/jsm/"}}}}</script>'
    return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style>{pre}{imap}</head><body>'
            f'<div id="c3"></div><div id="ui">{body}</div>\n<script type="module">{rt}</script></body></html>')


def escribe(mundo, caps, corrido, T=None, extra_dom=''):
    """Una página opaca por sección (con la cinta y los rótulos de TODO el video: son función del tiempo), lista.json para la
    granja ([html, dur, webm, peso]), overlays.json y efectos.json. Devuelve (páginas, elementos DOM)."""
    os.makedirs(C['OUT'], exist_ok=True)
    SECS.sort(key=lambda s: s['a'])
    for s, n in zip(SECS, SECS[1:]):
        assert abs(s['b'] - n['a']) < 1e-6, f"hueco entre {s['id']} y {n['id']}"
    assert abs(SECS[0]['a']) < 1e-6 and abs(SECS[-1]['b'] - C['FIN']) < 1e-6
    ci = cinta(caps, corrido)
    lista, ovs, ndom = [], [], 0
    for s in SECS:
        # la página lleva sus rótulos y los de las vecinas (por si asoman en la cola)
        vec = [q for q in SECS if q['b'] > s['a'] - .5 and q['a'] < s['b'] + .5]
        body = ci + ''.join(''.join(DOM[q['id']]) for q in vec) + extra_dom
        ndom += len(DOM[s['id']])
        fn = s['b'] if s['b'] >= C['FIN'] - 1e-3 else round(s['b'] + COLA, 2)
        nombre = f"{C['PRE']}{s['id']}"
        ruta = os.path.join(C['OUT'], f'{nombre}.html')
        open(ruta, 'w').write(pagina(s['a'], s['b'], body, mundo, T))
        lista.append([ruta, round(fn - s['a'], 2), os.path.join(C['OUT'], f'{nombre}.webm'), 3])
        ovs.append(dict(file=f"{C['REL']}/{nombre}.webm", html=f"{C['REL']}/{nombre}.html", start=round(s['a'], 2), end=round(min(fn, C['FIN']), 2), trimIn=0, scale=1, position='center'))
    # página de servicio con todo el mundo construido (para contar elementos 3D y revisar)
    open(os.path.join(C['OUT'], '_todo.html'), 'w').write(pagina(0.0, C['FIN'], ci + ''.join(''.join(v) for v in DOM.values()), mundo, T, todo=True))
    json.dump(lista, open(os.path.join(C['OUT'], 'lista.json'), 'w'), indent=1, ensure_ascii=False)
    json.dump(ovs, open(os.path.join(C['OUT'], 'overlays.json'), 'w'), indent=1, ensure_ascii=False)
    json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(C['OUT'], 'efectos.json'), 'w'), indent=0)
    return len(lista), ndom
