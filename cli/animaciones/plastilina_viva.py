"""«Plastilina viva»: extensión opcional de plastilina.py (no cambia nada de lo que ya genera ese módulo).
La plastilina deja de ser tarjetas que aparecen y se aplastan a 12 cps: aquí es UNA masa que se mueve a 30 cps con resortes y
squash & stretch, se parte en dos, se funde (filtro «goo»: desenfoque + umbral de alfa, con relieve iluminado, canto y sombra),
rueda a otra zona y se vuelve la tarjeta siguiente. Encima van el texto, los íconos modelados (SVG con relieve) y los trazos de
plastilina (flechas, contornos, palomitas) que se extruyen para señalar cosas reales de la toma.

Todo es función del tiempo del video (window.__seek), sin animaciones CSS, sin azar y sin fundidos: lo que entra brota o cae,
lo que sale se aplasta, rueda o se lo traga la masa.

    M = Mundo()                                   # un mundo por video; todos los tiempos en segundos del video final
    m = M.cae(0.1, 300, 300, 520, 200, 'blanco')  # bola que cae de arriba y se aplana en tarjeta
    m.txt('Hola', 0.6, 4.0, size=80)              # texto pegado a la masa (brota y se aplasta)
    b = m.parte(1.8, x=800, y=300, w=300, h=160, c='rosa')   # se parte en dos
    M.flecha(1.0, 3.0, (300, 420), (480, 780))    # churro de plastilina que señala algo de la toma
    html = M.pagina(0.0, 5.4)                     # corta una pieza: lo que viva en ese tramo (la masa continúa en la siguiente)
Capas de cada página: masas (goo) → barro (íconos y trazos con relieve) → texto. `libre=True` saca un elemento del recorte
circular de las escenas a pantalla completa (para lo que sobrevive a la mancha).
"""
import json, math
import plastilina as P

PAS = P.PAS
FONDOS = P.FONDOS
TINTA = '#3b3340'


def rgb(c):
    c = PAS.get(c, c).lstrip('#')
    if len(c) == 3:
        c = ''.join(x * 2 for x in c)
    return [int(c[i:i + 2], 16) for i in (0, 2, 4)]


# ───────── curvas (idénticas a las del JS: Python las usa para saber dónde está una masa al partirla o fundirla)
_E = {
    's': lambda p: 1 - math.exp(-5 * p) * math.cos(9.5 * p) * (1 - p),      # resorte con rebote
    'g': lambda p: 1 - math.exp(-4 * p) * math.cos(14 * p) * (1 - p),       # gelatina (más rebotes)
    'e': lambda p: 4 * p * p * p if p < .5 else 1 - (-2 * p + 2) ** 3 / 2,
    'o': lambda p: 1 - (1 - p) ** 3,
    'i': lambda p: p * p * p,
    'q': lambda p: p * p,
    'l': lambda p: p,
}


def _v(k, t):
    v = k[0][1]
    for q in k[1:]:
        if t <= q[0]:
            break
        p = min(1.0, (t - q[0]) / (q[2] or .5))
        e = _E[q[3]](p)
        v = [a + (b - a) * e for a, b in zip(v, q[1])] if isinstance(v, list) else v + (q[1] - v) * e
    return v


class _El:
    def __init__(s, M, e):
        s.M, s.e = M, e
        M.E.append(e)

    def a(s, t, d=.6, e='s', **kw):
        """Lleva propiedades a un valor nuevo desde el segundo t (x, y, w, h, r, rot, c, sx, sy, p, q)."""
        for k, v in kw.items():
            if k == 'c':
                s.e['K'].setdefault('c', []).append([t, rgb(v), d, 'e'])
            else:
                if k not in s.e['K']:
                    s.e['K'][k] = [[s.e['a'], {'sx': 1, 'sy': 1}.get(k, 0)]]
                s.e['K'][k].append([t, v, d, e])
        return s

    def en(s, t):
        return {k: _v(v, t) for k, v in s.e['K'].items()}

    def fin(s, t):
        s.e['b'] = t
        return s


class Masa(_El):
    def parte(s, t, d=.6, k=.55, libre=None, **kw):
        """Se parte: nace otra masa dentro de esta (más chica) y sale hacia donde digan kw (x, y, w, h, c…)."""
        st = s.en(t)
        c = st['c']
        m = Masa(s.M, dict(tipo='m', a=t, b=None, libre=s.e['libre'] if libre is None else libre,
                           K=dict(x=[[t, st['x']]], y=[[t, st['y']]], w=[[t, st['w'] * k]], h=[[t, st['h'] * k]], r=[[t, st['r']]], c=[[t, c]])))
        return m.a(t, d, **kw)

    def funde(s, t, otra, d=.4):
        """Se mete en otra masa y desaparece dentro de ella."""
        o = otra.en(t + d)
        s.a(t, d, 'e', x=o['x'], y=o['y'], w=min(o['w'], s.en(t)['w']) * .7, h=min(o['h'], s.en(t)['h']) * .7)
        s.e['K']['c'].append([t, o['c'], d, 'e'])
        return s.fin(t + d)

    def relevo(s, t, libre=False):
        """Esta masa termina en t y otra idéntica sigue en la otra capa (libre o no): sirve para que lo que se parta después quede
        encima con su propio relieve en vez de fundirse por dentro."""
        st = s.en(t)
        m = Masa(s.M, dict(tipo='m', a=t, b=None, libre=libre, K={k: [[t, v]] for k, v in st.items()}))
        s.fin(t)
        return m

    def bola(s, t, x=None, y=None, d=.45, tam=110, e='s', c=None):
        """Se recoge en bola (y de paso rueda a x, y)."""
        kw = dict(w=tam, h=tam)
        if x is not None:
            kw['x'] = x
        if y is not None:
            kw['y'] = y
        s.a(t, d, e, **kw)
        if c:
            s.a(t, d, c=c)
        return s

    def brinca(s, t, x, y, alto=160, d=.5):
        """Salto en arco hasta (x, y): sube y cae con gravedad, y se aplasta al tocar."""
        st = s.en(t)
        s.a(t, d, 'l', x=x)
        top = min(st['y'], y) - alto
        s.a(t, d * .5, 'o', y=top)
        s.a(t + d * .5, d * .5, 'q', y=y)
        return s

    def sale(s, t, lado='der', d=.5):
        """Se hace bola y rueda fuera del cuadro."""
        st = s.en(t)
        s.bola(t, d=.3)
        if lado == 'arriba':
            s.a(t + .12, d, 'i', y=-160)
        else:
            s.a(t + .12, d, 'i', x=1240 if lado == 'der' else -160)
        return s.fin(t + .12 + d)

    def txt(s, html, t0, t1=None, size=56, dx=0, dy=0, anc='c', cls='bt', extra='', **kw):
        """Texto pegado a la masa: brota en t0 y se aplasta en t1. anc: 'c' centro · 'tl' esquina de arriba a la izquierda · 'l' / 'r' = borde
        izquierdo / derecho a media altura (sigue al borde aunque la masa crezca)."""
        kw.setdefault('al', 'l' if anc == 'tl' else 'c')
        return s.M.nodo(f'<div class="{cls}" style="font-size:{size}px;{extra}">{html}</div>', t0, t1, dx, dy, sigue=s, anc=anc, **kw)

    def icono(s, svg, t0, t1=None, dx=0, dy=0, anc='c', **kw):
        return s.M.nodo(svg, t0, t1, dx, dy, sigue=s, anc=anc, capa='b', **kw)

    def palomita(s, t0, t1=None, dx=0, dy=0, tam=64, color='verde', anc='tl', d=.3):
        return s.M.palomita(t0, t1, dx, dy, tam, color, sigue=s, anc=anc, d=d)


class Nodo(_El):
    pass


class Mundo:
    def __init__(s):
        s.E = []
        s.FX = []

    # ── sonido: golpes puntuales atados a la animación (cli/efectos-sonido.py)
    def corta(s, t, menos=()):
        """Fin de un tramo: todo lo que siga vivo (salvo `menos`) termina en t."""
        ids = {id(m.e) for m in menos}
        for e in s.E:
            if e['b'] is None and id(e) not in ids and e['a'] < t:
                e['b'] = t

    def fx(s, t, tipo, **kw):
        s.FX.append(dict(t=round(t, 2), tipo=tipo, **kw))

    # ── masas
    def masa(s, t, x, y, w, h, c='blanco', r=60, libre=False):
        return Masa(s, dict(tipo='m', a=t, b=None, libre=libre,
                            K=dict(x=[[t, x]], y=[[t, y]], w=[[t, w]], h=[[t, h]], r=[[t, r]], c=[[t, rgb(c)]])))

    def cae(s, t, x, y, w, h, c='blanco', d=.4, tam=120, x0=None):
        """Bola que cae desde arriba del cuadro, pega en (x, y) aplastándose y se abre como tarjeta de w×h."""
        m = s.masa(t, x if x0 is None else x0, -140, tam, tam, c)
        m.a(t, d, 'q', y=y)
        if x0 is not None:
            m.a(t, d, 'l', x=x)
        m.a(t + d, .1, 'o', w=tam * 1.5, h=tam * .6)
        m.a(t + d + .08, .6, 's', w=w, h=h)
        return m

    # ── nodos (texto, íconos, trazos)
    def nodo(s, html, t0, t1=None, x=0, y=0, sigue=None, anc='c', al='c', capa='t', pop=.45, libre=None, rot=0, spin=0, bob=None,
             entra='brota', sale='aplasta', w=None, z=None):
        K = dict(x=[[t0, x]], y=[[t0, y]], rot=[[t0, rot]])
        if entra == 'brota':
            K['sx'] = [[t0, .3], [t0, 1, pop, 's']]
            K['sy'] = [[t0, 0], [t0, 1, pop, 's']]
        elif entra == 'cae':        # cae desde arriba de su sitio y se asienta
            K['y'] = [[t0, y - 150], [t0, y, .3, 'q']]
            K['sx'] = [[t0, .8], [t0 + .3, 1.25, .08, 'o'], [t0 + .36, 1, .4, 's']]
            K['sy'] = [[t0, 1.2], [t0 + .3, .7, .08, 'o'], [t0 + .36, 1, .4, 's']]
        else:
            K['sx'] = [[t0, 1]]
            K['sy'] = [[t0, 1]]
        if t1 is not None and sale == 'aplasta':
            K['sx'].append([t1 - .16, 1.3, .16, 'i'])
            K['sy'].append([t1 - .16, 0, .16, 'i'])
        e = dict(tipo='n', a=t0, b=t1, K=K, html=html, capa=capa, al=al, anc=anc,
                 libre=(sigue.e['libre'] if sigue is not None else False) if libre is None else libre)
        if sigue is not None:
            e['f'] = sigue.e
        if spin:
            e['spin'] = spin
        if bob:
            e['bob'] = list(bob)
        if w:
            e['w'] = w
        if z is not None:
            e['z'] = z
        return Nodo(s, e)

    def texto(s, html, t0, t1=None, x=540, y=300, size=120, cls='T', extra='', **kw):
        """Titular suelto (escenas a pantalla completa): letras gorditas con canto."""
        return s.nodo(f'<div class="{cls}" style="font-size:{size}px;{extra}">{html}</div>', t0, t1, x, y, **kw)

    def palabras(s, lineas, t0, t1=None, x=70, y=260, size=130, paso=.08, alto=1.02, extra='', libre=None):
        """Titular palabra por palabra (cada una cae y se asienta). *palabra* = acento."""
        k = 0
        out = []
        for i, ln in enumerate(lineas):
            cx = x
            for w in ln.split(' '):
                ac = w.startswith('*')
                w = w.strip('*')
                n = s.nodo(f'<div class="T{" ac" if ac else ""}" style="font-size:{size}px;{extra}">{w}</div>', t0 + k * paso,
                           None if t1 is None else t1 + k * .03, cx, y + i * size * alto, al='l', entra='cae', libre=libre)
                out.append(n)
                cx += _ancho(w, size) + size * .26
                k += 1
        return out

    def palomita(s, t0, t1=None, x=0, y=0, tam=64, color='verde', sigue=None, anc='tl', d=.3, libre=None):
        svg = (f'<svg width="{tam}" height="{tam}" viewBox="0 0 100 100" style="overflow:visible"><path class="tz" d="M14 54 L40 80 L88 22" fill="none" '
               f'stroke="{PAS.get(color, color)}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/></svg>')
        n = s.nodo(svg, t0, t1, x, y, sigue=sigue, anc=anc, capa='b', entra=None, libre=libre)
        n.e['K']['p'] = [[t0, 0], [t0, 1, d, 'o']]
        n.e['K']['sx'] += [[t0 + d * .8, 1.3, .08, 'o'], [t0 + d * .8 + .08, 1, .35, 's']]
        n.e['K']['sy'] += [[t0 + d * .8, 1.3, .08, 'o'], [t0 + d * .8 + .08, 1, .35, 's']]
        return n

    def trazo(s, d, t0, t1=None, color='rojo', ancho=22, dur=.5, punta=False, libre=False, sale=.3, e='e'):
        """Churro de plastilina que se extruye a lo largo del camino SVG `d` (coordenadas del cuadro) y al salir se recoge hacia la punta."""
        col = PAS.get(color, color)
        hd = (f'<g class="hd"><path d="M-30 -30 L16 0 L-30 30" fill="none" stroke="{col}" stroke-width="{ancho}" stroke-linecap="round" stroke-linejoin="round"/></g>'
              if punta else '')
        svg = (f'<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="overflow:visible;display:block"><path class="tz" d="{d}" fill="none" stroke="{col}" '
               f'stroke-width="{ancho}" stroke-linecap="round" stroke-linejoin="round"/>{hd}</svg>')
        n = s.nodo(svg, t0, t1, 0, 0, capa='b', al='l', anc='c', entra=None, sale=None, libre=libre)
        n.e['K']['p'] = [[t0, 0], [t0, 1, dur, e]]
        if t1 is not None:
            n.e['K']['q'] = [[t0, 0], [t1 - sale, 1, sale, 'i']]
        if punta:
            n.e['hd'] = 1
        return n

    def flecha(s, t0, t1, a, b, color='rojo', curva=.22, ancho=22, dur=.45, **kw):
        """Flecha de plastilina de a → b (se curva hacia un lado); la punta brota al llegar."""
        (x0, y0), (x1, y1) = a, b
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        cx, cy = mx - (y1 - y0) * curva, my + (x1 - x0) * curva
        return s.trazo(f'M{x0} {y0} Q{cx:.0f} {cy:.0f} {x1} {y1}', t0, t1, color, ancho, dur, punta=True, **kw)

    def contorno(s, t0, t1, x, y, w, h, color='limon', r=34, ancho=18, dur=.7, **kw):
        """Churro que rodea un rectángulo de la toma (x, y = esquina de arriba a la izquierda)."""
        d = (f'M{x + r} {y} H{x + w - r} Q{x + w} {y} {x + w} {y + r} V{y + h - r} Q{x + w} {y + h} {x + w - r} {y + h} H{x + r} Q{x} {y + h} {x} {y + h - r} '
             f'V{y + r} Q{x} {y} {x + r + 6} {y - 4}')
        return s.trazo(d, t0, t1, color, ancho, dur, **kw)

    def subraya(s, t0, t1, x, y, w, color='rojo', ancho=18, dur=.35, **kw):
        n = max(2, round(w / 90))
        seg = w / n
        d = f'M{x} {y}' + ''.join(f' q{seg / 2:.1f} {(-14 if i % 2 else 14)} {seg:.1f} 0' for i in range(n))
        return s.trazo(d, t0, t1, color, ancho, dur, **kw)

    # ── página
    def pagina(s, S, E, fondo=None, clip=None, ac='#ff6b6b', ruido=True):
        """Pieza [S, E): todo lo que viva en ese tramo. fondo = nombre de FONDOS (escena opaca); clip = dict(x, y, r=[[t, R], [t, R, d, e]…])
        recorta la escena con un círculo (la mancha que crece o se recoge)."""
        viv = [e for e in s.E if e['a'] < E - 1e-6 and (e['b'] is None or e['b'] > S + 1e-6)]
        # los seguidos deben ir en la página aunque ya no se vean (dan la posición)
        for e in list(viv):
            f = e.get('f')
            while f is not None and not any(f is v for v in viv):
                viv.append(f)
                f = f.get('f')
        idx = {id(e): i for i, e in enumerate(viv)}
        specs, capas = [], {(g, c): [] for g in (0, 1) for c in 'gbt'}
        for i, e in enumerate(viv):
            sp = dict(tipo=e['tipo'], a=round(e['a'], 3), b=None if e['b'] is None else round(e['b'], 3),
                      K={k: [v[0]] + sorted(v[1:], key=lambda q: q[0]) for k, v in e['K'].items()})
            for k in ('al', 'anc', 'spin', 'bob', 'hd', 'osc'):
                if k in e:
                    sp[k] = e[k]
            if 'f' in e:
                sp['f'] = idx[id(e['f'])]
            specs.append(sp)
            g = 1 if e['libre'] else 0
            if e['tipo'] == 'm':
                capas[(g, 'g')].append(f'<div class="m" id="n{i}"></div>')
            else:
                st = (f'width:{e["w"]}px;' if e.get('w') else '') + (f'z-index:{e["z"]};' if e.get('z') is not None else '')
                capas[(g, e['capa'])].append(f'<div class="n {"nc" if e["al"] == "c" else "nl"}" id="n{i}" style="{st}">{e["html"]}</div>')

        def grupo(g):
            return ''.join(f'<div class="{cls}">{"".join(capas[(g, c)])}</div>' for c, cls in (('g', 'goo'), ('b', 'bar'), ('t', 'txt')) if capas[(g, c)])
        f1, f2 = FONDOS[fondo] if fondo else ('', '')
        mesa = (f'<div class="mesa2" style="--f1:{f1};--f2:{f2}"></div>' if fondo else '')
        body = f'<div id="W" style="--ac:{ac}">{mesa}{grupo(0)}</div><div id="L" style="--ac:{ac}">{grupo(1)}</div>'
        datos = json.dumps(dict(S0=S, dur=round(E - S, 3), E=specs, clip=clip), ensure_ascii=False, separators=(',', ':'))
        return (f'<!doctype html><html><head><meta charset="utf-8">{P.FONTS}<style>{CSS}</style></head><body>{FILTROS}{body}'
                f'<script>const DATA={datos};{JS}</script></body></html>')


def _ancho(w, size):
    """Ancho aproximado de una palabra en Fredoka 700 (para acomodar titulares palabra por palabra)."""
    a = 0
    for ch in w:
        a += .30 if ch in 'iljI.,:;!¡\'|' else .40 if ch in 'frt1()' else .86 if ch in 'mwMW' else .66 if ch.isupper() else .57
    return a * size


def N(keys, f='', suf='', pre=''):
    """Contador (misma forma que plastilina.N): keys [(0, v0), (t, v, dur)…] en segundos del video."""
    keys = [list(k) + (['e'] if i and len(k) == 3 else []) for i, k in enumerate(keys)]      # los contadores no rebotan
    return (f"<b data-n='{json.dumps(keys)}'" + (f' data-f="{f}"' if f else '') + (f' data-suf="{suf}"' if suf else '')
            + (f' data-pre="{pre}"' if pre else '') + ' style="font-weight:inherit">0</b>')


# ───────── íconos modelados (SVG plano; el relieve, el canto y la sombra los pone el filtro «barro»)
def _svg(inner, tam, vb='0 0 100 100'):
    return f'<svg width="{tam}" height="{tam}" viewBox="{vb}" style="overflow:visible;display:block">{inner}</svg>'


def i_laptop(tam=200, cuerpo='#d9d4dc', pant='#9fd3ff', extra=''):
    return _svg(f'<rect x="14" y="14" width="72" height="50" rx="9" fill="{cuerpo}"/><rect x="21" y="21" width="58" height="36" rx="5" fill="{pant}"/>{extra}'
                f'<path d="M4 70 Q4 64 12 64 H88 Q96 64 96 70 L98 78 Q98 84 90 84 H10 Q2 84 2 78 Z" fill="{cuerpo}"/><rect x="40" y="70" width="20" height="5" rx="2.5" fill="rgba(0,0,0,.18)"/>', tam)


def i_micro(tam=120, c='#ff6b6b'):
    return _svg(f'<path d="M24 46 Q24 74 50 74 Q76 74 76 46" fill="none" stroke="{TINTA}" stroke-width="8" stroke-linecap="round"/>'
                f'<rect x="46" y="72" width="8" height="18" fill="{TINTA}"/><rect x="30" y="86" width="40" height="9" rx="4.5" fill="{TINTA}"/>'
                f'<rect x="34" y="6" width="32" height="56" rx="16" fill="{c}"/><rect x="40" y="20" width="20" height="5" rx="2.5" fill="rgba(255,255,255,.5)"/>'
                f'<rect x="40" y="31" width="20" height="5" rx="2.5" fill="rgba(255,255,255,.5)"/>', tam)


def i_camara(tam=120, c='#5b8cff'):
    return _svg(f'<path d="M68 40 L94 24 Q98 22 98 28 V72 Q98 78 94 76 L68 60 Z" fill="{TINTA}"/><rect x="4" y="20" width="68" height="60" rx="14" fill="{c}"/>'
                f'<circle cx="38" cy="50" r="18" fill="#fff8ef"/><circle cx="38" cy="50" r="9" fill="{TINTA}"/><circle cx="60" cy="31" r="4" fill="#ff6b6b"/>', tam)


def i_engrane(tam=120, c='#9b6bff', dientes=8):
    t = ''.join(f'<rect x="41" y="0" width="18" height="30" rx="6" fill="{c}" transform="rotate({i * 360 / dientes} 50 50)"/>' for i in range(dientes))
    return _svg(f'{t}<circle cx="50" cy="50" r="36" fill="{c}"/><circle cx="50" cy="50" r="13" fill="#fff8ef"/>', tam)


def i_lupa(tam=140, c='#ff9f43'):
    return _svg(f'<rect x="60" y="56" width="16" height="44" rx="8" fill="{TINTA}" transform="rotate(-45 68 64)"/>'
                f'<circle cx="42" cy="42" r="34" fill="{c}"/><circle cx="42" cy="42" r="21" fill="#e1f1ff"/><path d="M30 36 Q34 28 42 28" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>', tam)


def i_foco(tam=110, c='#ffd36b'):
    return _svg(f'<rect x="38" y="68" width="24" height="10" rx="4" fill="{TINTA}"/><rect x="41" y="80" width="18" height="9" rx="4" fill="{TINTA}"/>'
                f'<path d="M50 6 Q80 6 80 36 Q80 52 66 62 V70 H34 V62 Q20 52 20 36 Q20 6 50 6Z" fill="{c}"/><path d="M36 30 Q38 20 48 18" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>', tam)


def i_rayo(tam=100, c='#ffd36b'):
    return _svg(f'<path d="M58 4 L18 56 H44 L36 96 L82 40 H54 Z" fill="{c}" stroke="{c}" stroke-width="8" stroke-linejoin="round"/>', tam)


def i_candado(tam=100, c='#ffd36b'):
    return _svg(f'<path d="M30 46 V32 Q30 12 50 12 Q70 12 70 32 V46" fill="none" stroke="{TINTA}" stroke-width="11" stroke-linecap="round"/>'
                f'<rect x="16" y="42" width="68" height="50" rx="13" fill="{c}"/><circle cx="50" cy="63" r="7" fill="{TINTA}"/><rect x="47" y="64" width="6" height="15" rx="3" fill="{TINTA}"/>', tam)


def i_reloj(tam=130, c='#fff8ef', aro='#5b8cff'):
    return _svg(f'<rect x="43" y="0" width="14" height="14" rx="4" fill="{TINTA}"/><circle cx="50" cy="56" r="42" fill="{aro}"/><circle cx="50" cy="56" r="31" fill="{c}"/>'
                f'<circle cx="50" cy="56" r="5" fill="{TINTA}"/>', tam)


def i_manecilla(tam=130, c='#ff6b6b'):
    """Va encima de i_reloj con el mismo tamaño; gira con rot/spin (el eje es el centro de la carátula)."""
    return f'<div style="width:{tam}px;height:{tam}px;transform:translateY({tam * .06:.1f}px)">' + _svg(f'<rect x="46.5" y="22" width="7" height="30" rx="3.5" fill="{c}"/>', tam) + '</div>'


def i_pesa(tam=150, c='#3b3340', b='#b9a9b5'):
    return _svg(f'<rect x="20" y="44" width="60" height="12" rx="5" fill="{b}"/>'
                + ''.join(f'<rect x="{x}" y="{y}" width="14" height="{h}" rx="6" fill="{c}"/>' for x, y, h in ((4, 30, 40), (18, 20, 60), (68, 20, 60), (82, 30, 40))), tam)


def i_eslabon(tam=110, c='#5b8cff'):
    return _svg(f'<rect x="6" y="34" width="52" height="32" rx="16" fill="none" stroke="{c}" stroke-width="12" transform="rotate(-35 32 50)"/>'
                f'<rect x="42" y="34" width="52" height="32" rx="16" fill="none" stroke="{TINTA}" stroke-width="12" transform="rotate(-35 68 50)"/>', tam)


def i_ojo(tam=110, c='#5b8cff'):
    return _svg(f'<path d="M4 50 Q50 2 96 50 Q50 98 4 50Z" fill="#fff8ef"/><circle cx="50" cy="50" r="20" fill="{c}"/><circle cx="50" cy="50" r="9" fill="{TINTA}"/>'
                '<circle cx="57" cy="43" r="4" fill="#fff"/>', tam)


def i_chispa(tam=80, c='#ffd36b'):
    return _svg(f'<path d="M50 2 Q56 40 98 50 Q56 60 50 98 Q44 60 2 50 Q44 40 50 2Z" fill="{c}"/>', tam)


def i_punto(tam=40, c='#ff6b6b'):
    return _svg(f'<circle cx="50" cy="50" r="46" fill="{c}"/>', tam)


def i_hoja_tijera(tam=150, c='#ff6b6b', espejo=False):
    """Media tijera (ojo + hoja); dos de estas, una en espejo, giran sobre el mismo eje (el centro del SVG)."""
    g = (f'<path d="M50 50 L50 -30" stroke="#d9d4dc" stroke-width="13" stroke-linecap="round"/><path d="M50 50 L62 72" stroke="{c}" stroke-width="12" stroke-linecap="round"/>'
         f'<circle cx="68" cy="86" r="16" fill="none" stroke="{c}" stroke-width="11"/>')
    return _svg(f'<g transform="{"translate(100 0) scale(-1 1)" if espejo else ""}">{g}</g><circle cx="50" cy="50" r="5" fill="{TINTA}"/>', tam)


def i_arc(d, tam=170, c='#ff6b6b'):
    """Logo de Arc (path de viewBox 24) sobre una ficha redonda."""
    return _svg(f'<circle cx="50" cy="50" r="48" fill="{c}"/><g transform="translate(19 19) scale(2.6)"><path d="{d}" fill="#fff8ef"/></g>', tam)


def i_ventana(w=400, h=230, titulo='escena.html', cuerpo=''):
    """Ventanita de navegador (HTML, capa de texto, encima de una masa blanca)."""
    return (f'<div style="width:{w}px;height:{h}px;border-radius:40px;overflow:hidden;display:flex;flex-direction:column">'
            f'<div style="display:flex;gap:10px;align-items:center;padding:14px 20px;background:{TINTA}"><i class="sem" style="background:#ff6b6b"></i><i class="sem" style="background:#ffd36b"></i>'
            f'<i class="sem" style="background:#4cc38a"></i><b style="margin-left:8px;flex:1;background:#5b5160;color:#fff3e3;border-radius:99px;padding:2px 16px;font:800 26px Nunito">{titulo}</b></div>'
            f'<div style="flex:1;position:relative">{cuerpo}</div></div>')


# ───────── filtros: «masa» (goo con relieve) y «barro» (relieve sin fundir, para íconos y trazos)
def _relieve(src, esc, canto, sombra, tex=.1):
    return (f'<feGaussianBlur in="{src}" stdDeviation="{esc}" result="hb"/>'
            '<feTurbulence type="fractalNoise" baseFrequency=".03 .04" numOctaves="2" seed="7" result="n"/>'
            f'<feComposite in="hb" in2="n" operator="arithmetic" k2="1" k3="{tex}" result="h"/>'
            f'<feDiffuseLighting in="h" surfaceScale="{esc * 1.1:.1f}" diffuseConstant="1.22" lighting-color="#fff" result="dl"><feDistantLight azimuth="235" elevation="56"/></feDiffuseLighting>'
            f'<feComposite in="dl" in2="{src}" operator="in" result="dl2"/><feBlend in="{src}" in2="dl2" mode="multiply" result="lit"/>'
            f'<feSpecularLighting in="h" surfaceScale="{esc * 1.1:.1f}" specularConstant=".38" specularExponent="14" lighting-color="#fff" result="sp"><feDistantLight azimuth="235" elevation="48"/></feSpecularLighting>'
            f'<feComposite in="sp" in2="{src}" operator="in" result="sp2"/><feComposite in="lit" in2="sp2" operator="arithmetic" k2="1" k3="1" result="body"/>'
            f'<feOffset in="{src}" dy="{canto}" result="o"/><feColorMatrix in="o" values=".74 0 0 0 0 0 .66 0 0 0 0 0 .68 0 0 0 0 0 1 0" result="lado"/>'
            f'<feGaussianBlur in="{src}" stdDeviation="{sombra}"/><feOffset dy="{canto + sombra}" result="s0"/><feColorMatrix in="s0" values="0 0 0 0 .16 0 0 0 0 .08 0 0 0 0 .1 0 0 0 .34 0" result="som"/>'
            '<feMerge><feMergeNode in="som"/><feMergeNode in="lado"/><feMergeNode in="body"/></feMerge>')


FILTROS = ('<svg width="0" height="0" style="position:absolute"><defs>'
           '<filter id="masa" x="-80" y="-80" width="1240" height="2080" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">'
           '<feGaussianBlur in="SourceGraphic" stdDeviation="13" result="b"/><feColorMatrix in="b" values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 20 -8.6" result="g"/>'
           + _relieve('g', 9, 14, 15) + '</filter>'
           '<filter id="barro" x="-80" y="-80" width="1240" height="2080" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">'
           + _relieve('SourceGraphic', 3.2, 7, 9, .05) + '</filter></defs></svg>')

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:transparent;font-family:'Fredoka',sans-serif;color:#3b3340;-webkit-font-smoothing:antialiased;font-synthesis:none}
#W,#L{position:absolute;inset:0;overflow:hidden}#L{pointer-events:none}
.mesa2{position:absolute;inset:0;background:radial-gradient(1200px 1500px at 50% 35%,var(--f1),var(--f2))}
.mesa2:after{content:'';position:absolute;inset:0;opacity:.3;mix-blend-mode:multiply;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='240'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.7' numOctaves='2'/%3E%3CfeColorMatrix values='0 0 0 0 .4 0 0 0 0 .3 0 0 0 0 .3 0 0 0 .35 0'/%3E%3C/filter%3E%3Crect width='240' height='240' filter='url(%23n)'/%3E%3C/svg%3E")}
.goo,.bar,.txt{position:absolute;inset:0}
.goo{filter:url(#masa)}.bar{filter:url(#barro)}
.m{position:absolute;left:0;top:0;will-change:transform}
.n{position:absolute;left:0;top:0;white-space:nowrap}
.nc{transform-origin:50% 50%;text-align:center}.nl{transform-origin:0 50%}
.bt{font-weight:700;line-height:1;letter-spacing:-.01em}
.sb{font-family:Nunito;font-weight:800;line-height:1.1;opacity:.72}
.code{font-family:Nunito;font-weight:900;line-height:1.2}.code b{color:#e0457b}.code i{font-style:normal;color:#3f6fe0}
.T{font-weight:700;line-height:1;letter-spacing:-.01em;color:#3b3340;
  text-shadow:0 .025em 0 rgba(0,0,0,.25),0 .05em 0 rgba(0,0,0,.25),0 .075em 0 rgba(0,0,0,.25),0 .14em .12em rgba(60,30,30,.25)}
.T.ac,.T em{font-style:normal;color:var(--ac)}
.cl{color:#fff8ef;text-shadow:0 .03em 0 rgba(0,0,0,.28),0 .06em 0 rgba(0,0,0,.28)}
.sem{display:block;width:20px;height:20px;border-radius:50%}
.hd{visibility:hidden}
"""

JS = r"""
const S0=DATA.S0,ELS=DATA.E,CL=DATA.clip;
const E={s:p=>1-Math.exp(-5*p)*Math.cos(9.5*p)*(1-p),g:p=>1-Math.exp(-4*p)*Math.cos(14*p)*(1-p),e:p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,o:p=>1-Math.pow(1-p,3),i:p=>p*p*p,q:p=>p*p,l:p=>p};
const V=(k,t)=>{let v=k[0][1];for(let i=1;i<k.length;i++){const q=k[i];if(t<=q[0])break;v+=(q[1]-v)*E[q[3]||'s'](Math.min(1,(t-q[0])/(q[2]||.5)))}return v};
const VC=(k,t)=>{const v=k[0][1].slice();for(let i=1;i<k.length;i++){const q=k[i];if(t<=q[0])break;const p=E[q[3]||'e'](Math.min(1,(t-q[0])/(q[2]||.5)));for(let j=0;j<3;j++)v[j]+=(q[1][j]-v[j])*p}return v};
const _f=(v,f)=>f==='c'?Math.round(v).toLocaleString('en-US'):f==='1'?v.toFixed(1):f==='p'?Math.round(v)+'%':Math.round(v);
const D=ELS.map((e,i)=>document.getElementById('n'+i));
const TZ=D.map(d=>d?[...d.querySelectorAll('.tz')].map(p=>[p,p.getTotalLength()]):[]);
const HD=D.map(d=>d?d.querySelector('.hd'):null);
const NN=[...document.querySelectorAll('[data-n]')].map(e=>[e,JSON.parse(e.dataset.n)]);
const W=document.getElementById('W');
const pos=(i,t)=>{const e=ELS[i],K=e.K;let x=V(K.x,t),y=V(K.y,t);if(e.bob)y+=e.bob[0]*Math.sin((t-e.a)*e.bob[1]+(e.bob[2]||0));
 if(e.f!=null){const m=ELS[e.f],p=pos(e.f,t);if(m.tipo==='m'&&e.anc==='tl'){x+=p[0]-V(m.K.w,t)/2;y+=p[1]-V(m.K.h,t)/2}else if(m.tipo==='m'&&e.anc==='r'){x+=p[0]+V(m.K.w,t)/2;y+=p[1]}else if(m.tipo==='m'&&e.anc==='l'){x+=p[0]-V(m.K.w,t)/2;y+=p[1]}else{x+=p[0];y+=p[1]}}return [x,y]};
const alto=(e,t)=>{let h=V(e.K.h,t);if(e.osc){const o=e.osc,k=Math.min(1,Math.max(0,(t-o[3])/.25))*Math.min(1,Math.max(0,(o[4]-t)/.25));
 h+=o[0]*k*(.55+.45*Math.sin(t*o[1]+o[2]))*(.6+.4*Math.sin(t*o[1]*.37+o[2]*2.3))}return h};
const r2=v=>Math.round(v*100)/100;
window.__seek=s=>{const t=S0+s;
 for(let i=0;i<ELS.length;i++){const e=ELS[i],d=D[i],K=e.K;const on=t>=e.a-1e-6&&(e.b==null||t<e.b-1e-6);d.style.display=on?'':'none';if(!on)continue;
  const [x,y]=pos(i,t);
  if(e.tipo==='m'){const w=Math.max(2,V(K.w,t)),h=Math.max(2,alto(e,t));const p0=pos(i,t-1/60);const ax=Math.min(.3,Math.abs(x-p0[0])*60/4200),ay=Math.min(.3,Math.abs(y-p0[1])*60/4200);
   const br=1+.011*Math.sin(t*2.3+i*1.7);const kx=(1+ax-ay*.5)*br,ky=(1+ay-ax*.5)/br;const c=VC(K.c,t);
   d.style.width=r2(w)+'px';d.style.height=r2(h)+'px';d.style.borderRadius=r2(Math.max(0,Math.min(V(K.r,t),w/2,h/2)))+'px';d.style.background=`rgb(${c.map(Math.round).join(',')})`;
   d.style.transform=`translate(${r2(x-w/2)}px,${r2(y-h/2)}px) rotate(${r2(K.rot?V(K.rot,t):0)}deg) scale(${kx.toFixed(4)},${ky.toFixed(4)})`}
  else{const sx=V(K.sx,t),sy=V(K.sy,t),rot=V(K.rot,t)+(e.spin||0)*(t-e.a);
   d.style.transform=`translate(${r2(x)}px,${r2(y)}px) ${e.al==='c'?'translate(-50%,-50%) ':''}rotate(${r2(rot)}deg) scale(${Math.max(0,sx).toFixed(4)},${Math.max(0,sy).toFixed(4)})`;
   if(K.p){const p=V(K.p,t),q=K.q?V(K.q,t):0,vis=p-q>.004;for(const [pa,L] of TZ[i]){pa.style.strokeDasharray=`0 ${r2(q*L)} ${r2(Math.max(0,p-q)*L)} ${r2(L*3)}`;pa.style.visibility=vis?'visible':'hidden'}
    if(e.hd&&HD[i]){const [pa,L]=TZ[i][0];const a=pa.getPointAtLength(Math.max(0,p*L-6)),b=pa.getPointAtLength(Math.min(L,p*L+2));const k=Math.min(1,Math.max(0,(p-q)*5))*(p>.12?1:p/.12);
     HD[i].style.visibility=vis&&k>.02?'visible':'hidden';HD[i].setAttribute('transform',`translate(${r2(b.x)} ${r2(b.y)}) rotate(${r2(Math.atan2(b.y-a.y,b.x-a.x)*57.2958)}) scale(${k.toFixed(3)})`)}}}}
 for(const [el,k] of NN)el.textContent=(el.dataset.pre||'')+_f(V(k,t),el.dataset.f)+(el.dataset.suf||'');
 if(CL){const R=V(CL.r,t);W.style.clipPath=R>=2200?'none':`circle(${r2(Math.max(0,R))}px at ${r2(CL.x.length?V(CL.x,t):CL.x)}px ${r2(CL.y.length?V(CL.y,t):CL.y)}px)`}};
const _F=['700 100px Fredoka','900 100px Nunito','800 100px Nunito'];
window.__liso=[[0,DATA.dur]];
window.__listo=Promise.all(_F.map(f=>document.fonts.load(f))).then(()=>document.fonts.ready).then(()=>{const m=_F.filter(f=>!document.fonts.check(f));if(m.length)throw new Error('faltan fuentes: '+m)});
window.__seek(0);
"""
