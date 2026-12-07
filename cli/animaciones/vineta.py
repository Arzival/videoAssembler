"""Estilo «Viñeta»: cómic animado (tipo Spider-Verse / novela gráfica) para la serie Archivo. Vertical 1080×1920.

Una HOJA de cómic gigante (papel hueso con trama) dividida en PLANAS de 1080×1920 separadas PX×PY px; la cámara salta de plana
en plana con latigazos, zoom-punch y sacudidas. En cada plana hay viñetas de marco grueso que entran a golpes, onomatopeyas
enormes, cartelas de narrador, y encima una capa 3D de tinta (vineta.js: three.js ortográfico en px de la hoja, 2 tonos +
semitonos + contorno) para los objetos estrella. Los objetos se mueven «en doses» (12 cps); la cámara, fluida (60 cps).
Nada se desvanece. Todo es función pura de t (contrato __seek/__listo de capturar.ts). Documentación: docs/estilos/archivo-vineta.md

    import vineta as V
    V.configura(8, sub='animaciones-a', pre='av8a-')
    def p1():
        V.nueva(0.0); V.plana(0, 0)
        hoja = V.vineta(40, 240, 1000, 1000, 0.0, cont=V.rayos(1000, 1000), fondo=V.ROJO) + …
        sobre = V.ono('¡BOOM!', 120, 500, 300, 0.2, fx='golpe')
        return V.pagina(0.0, 4.5, hoja, sobre, cam=[V.cam(0, 0, 0), V.cam(3.0, 0, -1)], golpes=[(0.2, 30, .5)], mundo=MUNDO_JS, T=T)
    V.escribe([('p01-gancho', 0.0, 4.5, p1), …], FIN)

Capas (de abajo a arriba): hoja (2D, sigue a la cámara) → 3D → sobre (2D, sigue a la cámara) → fijo (pegado a la pantalla).
Zonas seguras: texto importante en x 60–920, y 300–1290; subtítulos y 1350–1540; debajo de 1580 solo dibujo.
"""
import html as H, json, math, os, random, subprocess, sys, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
CAP = os.path.join(AQUI, 'capturar.ts')
THREE = 'https://cdn.jsdelivr.net/npm/three@0.170.0'
PX, PY = 1300, 2200            # separación entre planas de la hoja
COLA = .1
INK, HUESO, PAPEL, ROJO, ROJO2, CIAN, CIAN2, AMA, GRIS = '#0d0d12', '#f1e7d3', '#fffaf0', '#ff3d1f', '#a81a08', '#1cc4d8', '#0b6f85', '#ffd23a', '#4a4a58'
FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Bangers&family=Comic+Neue:wght@700&display=block" rel="stylesheet">')
_F = ['400 100px Bangers', '400 100px Anton', '700 100px "Comic Neue"']
C = dict(n=0, OUT='', REL='', VOZ='', PRE='', PAL=None)
_E = dict(S0=0.0, X=0, Y=0)


def configura(n, sub='animaciones', pre=None):
    """Rutas de archivo/<n>: salida en archivo/<n>/<sub>/ (SALIDA y REL las cambian), voz en archivo/<n>/voz, prefijo de archivos."""
    base = os.path.expanduser(f'~/Documents/Videos/archivo/{n}')
    C.update(n=n, OUT=os.path.abspath(os.environ.get('SALIDA', os.path.join(base, sub))), REL=os.environ.get('REL', f'archivo/{n}/{sub}'),
             VOZ=os.path.join(base, 'voz'), PRE=pre or f'av{n}-', PAL=None)


# ------------------------------------------------------------------ palabras de la voz
_norm = lambda s: unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode().strip('.,;:¿?¡!«»"…')


def _pal():
    if C['PAL'] is None:
        C['PAL'] = [(_norm(w['word']), w['start'], w['end']) for w in json.load(open(os.path.join(C['VOZ'], 'palabras.json')))['words']]
    return C['PAL']


def W(palabra, desde=0.0, fin=False):
    """Inicio (o fin con fin=True) de la primera palabra que coincide a partir del segundo `desde`."""
    for w, a, b in _pal():
        if a >= desde - .01 and w == _norm(palabra):
            return round(b if fin else a, 2)
    raise KeyError(f'{palabra} (desde {desde})')


# ------------------------------------------------------------------ elementos animados
def nueva(S0):
    """Empieza una página: S0 = segundo del video final en que arranca."""
    _E.update(S0=S0, X=0, Y=0)


def plana(c, r=0):
    """Las coordenadas de los siguientes el()/vineta()/ono()… son relativas a la plana (c, r) de la hoja."""
    _E.update(X=c * PX, Y=r * PY)


def el(html, x, y, i, o=None, fx='pop', d=.3, ox='corte', od=.2, w=None, h=None, r=0, cls='', st='', tr=None, vivo=None, amp=None,
       org=None, z=None, q=1, rel=False):
    """Elemento absoluto en (x, y) de la plana actual, visible de i a o (segundos del video final; o=None = hasta el final).
    fx (entrada, dura d): corte | pop | golpe | cae | izq | der | arriba | abajo | abanico | barrido | barridov | estira | gira
    ox (salida, los últimos od s antes de o): corte | izq | der | arriba | abajo | cae | encoge
    tr = pistas {'x'|'y'|'r'|'s'|'sx'|'sy'|'w'|'h'|'cr'|'ct': [[t, valor, ease], …]} (px, grados, factor, % de recorte).
    vivo = tiembla | vibra | late | flota (movimiento continuo; amp = fuerza). q=0 → movimiento liso en vez de 12 cps.
    rel=True (o usa en()) = coordenadas relativas al padre (dentro de una viñeta), sin sumar la plana."""
    a = dict(i=round(i, 3), fx=fx, d=d)
    if o is not None:
        a.update(o=round(o, 3))
        if ox != 'corte':
            a.update(ox=ox, od=od)
    if r:
        a['r'] = r
    if tr:
        a['tr'] = {k: [[round(p[0], 3), p[1]] + list(p[2:3]) for p in v] for k, v in tr.items()}
    if vivo:
        a['v'] = vivo
        if amp is not None:
            a['amp'] = amp
    if not q:
        a['q'] = 0
    X, Y = (0, 0) if rel else (_E['X'], _E['Y'])
    s = f'left:{x + X}px;top:{y + Y}px;'
    if w is not None:
        s += f'width:{w}px;'
    if h is not None:
        s += f'height:{h}px;'
    if z is not None:
        s += f'z-index:{z};'
    if org:
        s += f'transform-origin:{org};'
    return f"<div class='e {cls}' data-a='{json.dumps(a, separators=(',', ':'))}' style='{s}{st}'>{html}</div>"


def en(html, x, y, i, o=None, **k):
    """el() con coordenadas relativas al padre: para lo que va DENTRO de una viñeta u otro elemento."""
    return el(html, x, y, i, o, rel=True, **k)


def pon(html, x, y, **k):
    """Algo fijo dentro de una viñeta (sin animación de entrada): en() desde siempre y con corte."""
    return el(html, x, y, -1, None, fx='corte', rel=True, **k)


def vineta(x, y, w, h, i, o=None, cont='', fondo=None, fx='cae', d=.35, r=0, borde=12, sombra=16, st='', **k):
    """Viñeta: marco grueso inclinado r grados que recorta su contenido (cont = elementos hechos con en())."""
    return el(cont, x, y, i, o, fx=fx, d=d, w=w, h=h, r=r, cls='vn ' + k.pop('cls', ''),
              st=f'border-width:{borde}px;box-shadow:{sombra}px {sombra}px 0 {INK};background:{fondo or PAPEL};{st}', **k)


def ono(txt, x, y, size, i, o=None, color=ROJO, fx='golpe', d=.25, r=-4, borde=None, reg=CIAN, vivo='tiembla', st='', **k):
    """Onomatopeya / cifra gigante en Bangers con contorno de tinta, sombra dura y fuera de registro (reg = color del desfase)."""
    b = borde if borde is not None else max(8, round(size * .075))
    sh = max(5, round(size * .045))
    f = f'drop-shadow({-round(sh * .6)}px {-round(sh * .5)}px 0 {reg}) ' if reg else ''
    return el(txt, x, y, i, o, fx=fx, d=d, r=r, cls='ono', vivo=vivo,
              st=f'font-size:{size}px;color:{color};-webkit-text-stroke:{b}px {INK};filter:{f}drop-shadow({sh}px {sh}px 0 {INK});{st}', **k)


def tit(txt, x, y, size, i, o=None, color=INK, fondo=None, fx='izq', d=.25, r=0, st='', **k):
    """Titular en Anton. fondo = color de la tira detrás (etiqueta); sin fondo, texto con contorno si color no es tinta."""
    if fondo:
        s = f'background:{fondo};border:7px solid {INK};box-shadow:9px 9px 0 {INK};padding:{round(size * .1)}px {round(size * .28)}px {round(size * .14)}px;'
    else:
        s = '' if color == INK else f'-webkit-text-stroke:{max(8, round(size * .09))}px {INK};paint-order:stroke fill;filter:drop-shadow({max(4, round(size * .05))}px {max(4, round(size * .05))}px 0 {INK});'
    return el(txt, x, y, i, o, fx=fx, d=d, r=r, cls='tit', st=f'font-size:{size}px;color:{color};{s}{st}', **k)


def cart(txt, x, y, i, o=None, size=44, fondo=AMA, color=INK, fx='barrido', d=.25, r=0, w=None, st='', **k):
    """Cartela de narrador (Comic Neue, caja con borde): para datos y contexto."""
    return el(txt, x, y, i, o, fx=fx, d=d, r=r, w=w, cls='cart', st=f'font-size:{size}px;background:{fondo};color:{color};{st}', **k)


def globo(txt, x, y, i, o=None, size=56, w=None, fx='pop', d=.25, r=0, cola='izq', st='', **k):
    """Globo de diálogo con colita abajo (cola = izq | der | no)."""
    c = '' if cola == 'no' else f"<i class='cola {cola}'></i>"
    return el(f'{txt}{c}', x, y, i, o, fx=fx, d=d, r=r, w=w, cls='globo', st=f'font-size:{size}px;{st}', org='20% 100%' if cola == 'izq' else '80% 100%', **k)


def cuenta(claves, x, y, size, i, o=None, dec=0, pre='', suf='', color=ROJO, sep=' ', **k):
    """Número que rueda: claves = [[t, valor, dur], …] (llega a `valor` en dur s a partir de t; la primera es el valor inicial)."""
    n = json.dumps(dict(k=[[round(c[0], 3), c[1], c[2] if len(c) > 2 else .6] for c in claves], f=dec, pre=pre, suf=suf, sep=sep))
    return ono(f"<span data-n='{n}'></span>", x, y, size, i, o, color=color, **k)


# ------------------------------------------------------------------ dibujo (SVG / CSS). Todo devuelve HTML para meter en el()/en()
def svg(w, h, inner, vb=None, st=''):
    return (f'<svg width="{w}" height="{h}" viewBox="{vb or f"0 0 {w} {h}"}" style="display:block;overflow:visible;{st}" '
            f'stroke-linejoin="round" stroke-linecap="round">{inner}</svg>')


def semitono(color=INK, cel=20, hacia='abajo', n=9, w=1000, h=420, rmax=.62):
    """Degradado de semitonos (puntos que crecen hacia `hacia`: abajo | arriba | der | izq) de w×h px."""
    vert = hacia in ('abajo', 'arriba')
    L = h if vert else w
    paso = max(cel, round(L / n / cel) * cel)
    out = ''
    for j in range(math.ceil(L / paso)):
        k = (j + 1) / math.ceil(L / paso)
        if hacia in ('arriba', 'izq'):
            k = 1 - k + 1 / math.ceil(L / paso)
        rr = cel * rmax * k * .72
        pos = f'left:0;top:{j * paso}px;width:{w}px;height:{paso}px' if vert else f'top:0;left:{j * paso}px;height:{h}px;width:{paso}px'
        out += (f'<i style="position:absolute;{pos};background:radial-gradient(circle,{color} 0 {rr:.1f}px,transparent {rr + .8:.1f}px) 0 0/{cel}px {cel}px,'
                f'radial-gradient(circle,{color} 0 {rr:.1f}px,transparent {rr + .8:.1f}px) {cel / 2}px {cel / 2}px/{cel}px {cel}px"></i>')
    return f'<div style="position:absolute;left:0;top:0;width:{w}px;height:{h}px">{out}</div>'


def rayos(w, h, cx=.5, cy=.5, n=70, seed=1, color=INK, r0=.34, ancho=.028, var=.3):
    """Líneas de foco (manga): cuñas de tinta desde fuera hacia el punto (cx, cy), dejando libre un centro de radio r0."""
    R, rnd = math.hypot(w, h), random.Random(seed)
    X, Y, p = cx * w, cy * h, ''
    for _ in range(n):
        a, da, r1 = rnd.uniform(0, 6.2832), rnd.uniform(.25, 1) * ancho, rnd.uniform(r0, r0 + var) * R * .6
        p += (f'M{X + math.cos(a - da) * R:.0f} {Y + math.sin(a - da) * R:.0f}L{X + math.cos(a + da) * R:.0f} {Y + math.sin(a + da) * R:.0f}'
              f'L{X + math.cos(a) * r1:.0f} {Y + math.sin(a) * r1:.0f}Z')
    return svg(w, h, f'<path d="{p}" fill="{color}"/>', st='position:absolute;left:0;top:0;overflow:hidden')


def veloces(w, h, n=26, seed=2, color=INK, ang=0, gmax=14):
    """Líneas de velocidad paralelas (ang en grados) que llenan w×h."""
    rnd, p = random.Random(seed), ''
    for _ in range(n):
        y, x0, L, g = rnd.uniform(0, h), rnd.uniform(-.2, .7) * w, rnd.uniform(.25, .9) * w, rnd.uniform(3, gmax)
        p += f'M{x0:.0f} {y:.0f}L{x0 + L:.0f} {y - g / 2:.0f}L{x0 + L:.0f} {y + g / 2:.0f}Z'
    return svg(w, h, f'<path d="{p}" fill="{color}" transform="rotate({ang} {w / 2} {h / 2})"/>', st='position:absolute;left:0;top:0;overflow:hidden')


def estallido(w, h, puntas=16, seed=1, capas=((1, ROJO), (.72, AMA), (.42, '#ffffff')), grosor=10, hondo=(.5, .7)):
    """Estallido de cómic: estrellas concéntricas de picos irregulares con contorno de tinta."""
    rnd, cx, cy, out = random.Random(seed), w / 2, h / 2, ''
    for k, c in capas:
        pts = []
        for j in range(puntas * 2):
            a = 6.2832 * j / (puntas * 2) + rnd.uniform(-.05, .05)
            rr = k * (rnd.uniform(.78, 1) if j % 2 == 0 else rnd.uniform(*hondo))
            pts.append(f'{cx + math.cos(a) * rr * w / 2:.0f},{cy + math.sin(a) * rr * h / 2:.0f}')
        out += f'<polygon points="{" ".join(pts)}" fill="{c}" stroke="{INK}" stroke-width="{grosor}" stroke-linejoin="miter"/>'
    return svg(w, h, out)


def manchas(w, h, n=16, seed=4, color=INK, rmax=26):
    """Salpicadura de tinta."""
    rnd, out = random.Random(seed), ''
    for _ in range(n):
        out += f'<circle cx="{rnd.uniform(0, w):.0f}" cy="{rnd.uniform(0, h):.0f}" r="{rnd.uniform(3, rmax) * rnd.uniform(.3, 1):.0f}"/>'
    return svg(w, h, f'<g fill="{color}">{out}</g>')


def nube(w, h, n=7, seed=3, color=PAPEL, g=8):
    """Nube / humo plano de cómic."""
    rnd, cs = random.Random(seed), []
    for j in range(n):
        r = rnd.uniform(.3, .46) * h
        cs.append((r + (w - 2 * r) * j / max(1, n - 1), h - r - rnd.uniform(0, h * .3) * (1 if j % 2 else .3), r))
    cs.append((w / 2, h * .72, h * .3))
    a = ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" stroke="{INK}" stroke-width="{g * 2}" fill="{INK}"/>' for x, y, r in cs)
    b = ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{color}"/>' for x, y, r in cs)
    return svg(w, h, a + b + f'<rect x="{h * .3:.0f}" y="{h * .6:.0f}" width="{w - h * .6:.0f}" height="{h * .32:.0f}" fill="{color}"/>')


def compu(etq='SRI 1', viva=True, w=320, color=HUESO, lado=GRIS):
    """Computadora de a bordo (caja con pantalla). viva=False → pantalla negra «DETENIDO» y foco rojo."""
    if viva:
        pant = (f'<rect x="46" y="86" width="188" height="110" rx="8" fill="{CIAN}"/><circle cx="140" cy="141" r="38" fill="none" stroke="#fff" stroke-width="7"/>'
                f'<path d="M140 112 V170 M120 132 L140 112 L160 132" fill="none" stroke="#fff" stroke-width="9"/><path d="M60 141 H92 M188 141 H220" stroke="{INK}" stroke-width="6"/>')
        led = AMA
    else:
        pant = (f'<rect x="46" y="86" width="188" height="110" rx="8" fill="{INK}"/><path d="M62 128 H218" stroke="{ROJO}" stroke-width="8"/>'
                f'<text x="140" y="180" text-anchor="middle" font-family="Anton" font-size="38" fill="{ROJO}" stroke="none">DETENIDO</text>')
        led = ROJO
    return svg(w, round(w * 300 / 320), (
        f'<g stroke="{INK}" stroke-width="8"><polygon points="20,60 62,18 302,18 260,60" fill="{PAPEL}"/><polygon points="260,60 302,18 302,238 260,280" fill="{lado}"/>'
        f'<polygon points="260,60 302,18 302,238 260,280" fill="url(#vp-k)" stroke="none"/>'
        f'<rect x="20" y="60" width="240" height="220" rx="10" fill="{color}"/>{pant}'
        f'<path d="M48 222 H150 M48 240 H150 M48 258 H150" stroke-width="7"/><circle cx="222" cy="240" r="15" fill="{led}"/>'
        f'<rect x="170" y="212" width="0" height="0"/></g>'
        f'<rect x="150" y="26" width="120" height="0" fill="none"/>'
        f'<g transform="translate(34 4) rotate(-4)"><rect x="0" y="0" width="{22 * len(etq) + 26}" height="46" fill="{AMA}" stroke="{INK}" stroke-width="6"/>'
        f'<text x="13" y="36" font-family="Anton" font-size="34" fill="{INK}">{etq}</text></g>'), vb='0 0 320 300')


def maleta(txt='CÓDIGO', w=320, color=ROJO, pegatina='ARIANE 4'):
    """La maleta heredada (el código que se reutiliza)."""
    peg = (f'<g transform="translate(196 150) rotate(-9)"><rect width="104" height="40" fill="{PAPEL}" stroke="{INK}" stroke-width="5"/>'
           f'<text x="52" y="30" text-anchor="middle" font-family="Anton" font-size="25" fill="{INK}">{pegatina}</text></g>') if pegatina else ''
    return svg(w, round(w * 250 / 320), (
        f'<g stroke="{INK}" stroke-width="9"><path d="M112 56 V30 Q112 12 130 12 H190 Q208 12 208 30 V56" fill="none" stroke-width="15"/>'
        f'<rect x="14" y="52" width="292" height="186" rx="20" fill="{color}"/><path d="M14 172 H306 V218 Q306 238 286 238 H34 Q14 238 14 218Z" fill="{ROJO2}"/>'
        f'<path d="M14 172 H306 V218 Q306 238 286 238 H34 Q14 238 14 218Z" fill="url(#vp-k)" stroke="none"/>'
        f'<rect x="56" y="52" width="26" height="186" fill="{INK}"/><rect x="238" y="52" width="26" height="186" fill="{INK}"/>'
        f'<rect x="98" y="82" width="124" height="64" fill="{PAPEL}"/></g>'
        f'<text x="160" y="130" text-anchor="middle" font-family="Anton" font-size="{44 if len(txt) < 7 else 34}" fill="{INK}">{txt}</text>{peg}'), vb='0 0 320 250')


def garrafon(w=300):
    """Garrafón de agua de 20 litros."""
    return svg(w, round(w * 470 / 300), (
        f'<g stroke="{INK}" stroke-width="9"><rect x="112" y="8" width="76" height="40" rx="8" fill="{CIAN2}"/><path d="M122 48 H178 V84 Q250 100 262 160 V420 Q262 458 224 458 H76 Q38 458 38 420 V160 Q50 100 122 84Z" fill="{CIAN}"/>'
        f'<path d="M178 84 Q250 100 262 160 V420 Q262 458 224 458 H190 V84Z" fill="url(#vp-c2)" stroke="none"/>'
        f'<path d="M38 210 H262 M38 290 H262 M38 370 H262" fill="none" stroke-width="7"/><path d="M70 150 V400" stroke="#fff" stroke-width="16"/></g>'
        f'<g transform="translate(96 232)"><rect width="108" height="50" fill="{PAPEL}" stroke="{INK}" stroke-width="6"/><text x="54" y="38" text-anchor="middle" font-family="Anton" font-size="34" fill="{INK}">20 L</text></g>'),
        vb='0 0 300 470')


def vaso(w=150):
    """Vasito de vidrio vacío (el agua se pone aparte para poder animarla)."""
    return svg(w, round(w * 180 / 150), (
        f'<path d="M14 10 H136 L120 170 H30Z" fill="{PAPEL}" stroke="{INK}" stroke-width="9"/><path d="M40 30 L48 140" stroke="{CIAN}" stroke-width="10"/>'), vb='0 0 150 180')


def gota(w=60, color=CIAN):
    return svg(w, round(w * 1.3), f'<path d="M30 4 Q56 44 50 58 A22 22 0 1 1 10 58 Q4 44 30 4Z" fill="{color}" stroke="{INK}" stroke-width="7"/>', vb='0 0 60 78')


def escudo(w=120, color=CIAN, marca=True):
    """Escudo (variable protegida)."""
    m = f'<path d="M34 62 L52 82 L88 40" fill="none" stroke="{INK}" stroke-width="13"/>' if marca else ''
    return svg(w, round(w * 1.2), (f'<path d="M60 6 L112 24 V66 C112 104 86 128 60 140 C34 128 8 104 8 66 V24Z" fill="{color}" stroke="{INK}" stroke-width="9"/>'
                                   f'<path d="M60 6 L112 24 V66 C112 104 86 128 60 140Z" fill="url(#vp-k)"/>{m}'), vb='0 0 120 146')


def billete(w=220, color='#7fd68a'):
    """Billete de dólar (verde: único uso del verde, para que se lea «dinero»)."""
    return svg(w, round(w * .5), (f'<rect x="5" y="5" width="210" height="100" rx="6" fill="{color}" stroke="{INK}" stroke-width="8"/>'
                                  f'<rect x="20" y="20" width="180" height="70" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="110" cy="55" r="27" fill="{PAPEL}" stroke="{INK}" stroke-width="6"/>'
                                  f'<text x="110" y="72" text-anchor="middle" font-family="Anton" font-size="44" fill="{INK}">$</text>'), vb='0 0 220 110')


def hojita(w=200, titulo='ERROR', color=ROJO, filas=5, seed=7):
    """Hoja de papel con encabezado y renglones (el mensaje de error / los datos de vuelo)."""
    rnd = random.Random(seed)
    ren = ''.join(f'<rect x="22" y="{96 + j * 30}" width="{rnd.randint(70, 150)}" height="12" fill="{INK}"/>' for j in range(filas))
    return svg(w, round(w * 1.3), (f'<path d="M6 6 H150 L194 50 V254 H6Z" fill="{PAPEL}" stroke="{INK}" stroke-width="8"/><path d="M150 6 V50 H194" fill="{HUESO}" stroke="{INK}" stroke-width="8"/>'
                                   f'<rect x="18" y="26" width="{26 + 23 * len(titulo)}" height="48" fill="{color}" stroke="{INK}" stroke-width="5"/>'
                                   f'<text x="30" y="64" font-family="Anton" font-size="38" fill="#fff">{titulo}</text>{ren}'), vb='0 0 200 260')


def palomita(w=120, color=CIAN):
    return svg(w, w, f'<path d="M18 64 L48 94 L104 26" fill="none" stroke="{INK}" stroke-width="34"/><path d="M18 64 L48 94 L104 26" fill="none" stroke="{color}" stroke-width="18"/>', vb='0 0 120 120')


def tache(w=120, color=ROJO):
    return svg(w, w, (f'<path d="M22 22 L98 98 M98 22 L22 98" fill="none" stroke="{INK}" stroke-width="36"/>'
                      f'<path d="M22 22 L98 98 M98 22 L22 98" fill="none" stroke="{color}" stroke-width="20"/>'), vb='0 0 120 120')


def torre(w=260, h=900):
    """Torre de lanzamiento de celosía (para la plataforma)."""
    n, out = 9, ''
    for j in range(n):
        y0, y1 = h - 40 - j * (h - 120) / n, h - 40 - (j + 1) * (h - 120) / n
        out += f'<path d="M60 {y0:.0f} L200 {y1:.0f} M200 {y0:.0f} L60 {y1:.0f} M60 {y1:.0f} H200"/>'
    return svg(w, h, (f'<g fill="none" stroke="{INK}" stroke-width="10"><path d="M60 {h - 40} V80 M200 {h - 40} V80 M60 80 H200 M130 80 V14"/>{out}'
                      f'<path d="M200 300 H250 M200 520 H250" stroke-width="16"/></g><rect x="20" y="{h - 44}" width="220" height="40" fill="{GRIS}" stroke="{INK}" stroke-width="9"/>'))


def flecha(largo, g=46, color=ROJO, punta=None):
    """Flecha horizontal hacia la derecha (cuerpo elástico: anima su ancho con tr={'w': …} y la punta la sigue)."""
    p = punta or round(g * 2.2)
    return (f'<div style="position:absolute;left:0;top:{-g / 2}px;right:{p * .55:.0f}px;height:{g}px;background:{color};border:8px solid {INK};border-right:none"></div>'
            f'<svg width="{p}" height="{p * 1.3:.0f}" viewBox="0 0 100 130" style="position:absolute;right:0;top:{-p * .65:.0f}px;overflow:visible">'
            f'<polygon points="4,6 96,65 4,124" fill="{color}" stroke="{INK}" stroke-width="{800 / p:.1f}" stroke-linejoin="round"/></svg>')


def casillas(n=16, cel=52, alto=84, llenas=None, color=PAPEL):
    """Fila de n casillas (bits). llenas = texto por casilla (cadena de n caracteres) o None."""
    return ('<div style="display:flex;border:8px solid %s;background:%s;box-shadow:8px 8px 0 %s">' % (INK, INK, INK)
            + ''.join(f'<i style="display:block;width:{cel}px;height:{alto}px;margin-right:{0 if j == n - 1 else 4}px;background:{color};font:400 {round(alto * .7)}px/{alto}px Anton;text-align:center;font-style:normal;color:{INK}">'
                      f'{(llenas[j] if llenas else "")}</i>' for j in range(n)) + '</div>')


# ------------------------------------------------------------------ página
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:__HUESO__}
:root{--k:__INK__;--h:__HUESO__;--p:__PAPEL__;--r:__ROJO__;--c:__CIAN__;--a:__AMA__}
#esc{position:absolute;inset:0;overflow:hidden}
#hoja,#sobre{position:absolute;left:0;top:0;width:0;height:0;transform-origin:0 0}
#papel{position:absolute;left:-5000px;top:-7000px;width:16000px;height:20000px;background-color:__HUESO__;
 background-image:radial-gradient(circle,rgba(13,13,18,.13) 0 2.2px,transparent 3px),radial-gradient(circle,rgba(13,13,18,.13) 0 2.2px,transparent 3px);
 background-size:18px 18px;background-position:0 0,9px 9px}
#c3{position:absolute;left:0;top:0;width:1080px;height:1920px;pointer-events:none}
.e{position:absolute;visibility:hidden}
.e i{font-style:normal}
.vn{border:12px solid var(--k);overflow:hidden}
.ono{font-family:Bangers,sans-serif;line-height:.92;white-space:nowrap;letter-spacing:.03em;paint-order:stroke fill}
.tit{font-family:Anton,sans-serif;text-transform:uppercase;line-height:1.02;white-space:nowrap}
.cart{font-family:'Comic Neue',sans-serif;font-weight:700;text-transform:uppercase;line-height:1.1;border:6px solid var(--k);box-shadow:8px 8px 0 var(--k);padding:10px 20px 8px;white-space:nowrap}
.globo{font-family:'Comic Neue',sans-serif;font-weight:700;text-transform:uppercase;line-height:1.08;background:#fff;border:8px solid var(--k);border-radius:56px;padding:22px 34px;text-align:center;color:var(--k);white-space:nowrap;box-shadow:8px 8px 0 var(--k)}
.globo .cola{position:absolute;bottom:-27px;width:46px;height:46px;background:#fff;border-right:8px solid var(--k);border-bottom:8px solid var(--k);transform:skewX(28deg) rotate(45deg)}
.globo .cola.izq{left:74px}.globo .cola.der{right:74px;transform:skewX(-28deg) rotate(45deg)}
#zip{position:absolute;left:-600px;top:-200px;width:2280px;height:2320px;visibility:hidden;pointer-events:none;
 background:repeating-linear-gradient(0deg,transparent 0 38px,var(--k) 38px 43px,transparent 43px 97px,var(--k) 97px 99px,transparent 99px 151px,#fff 151px 157px,transparent 157px 223px,var(--k) 223px 232px,transparent 232px 290px)}
#imp{position:absolute;inset:0;visibility:hidden;overflow:hidden}
#sello{position:absolute;left:54px;top:148px;transform:rotate(-4deg);display:flex;align-items:stretch;border:6px solid var(--k);box-shadow:6px 6px 0 var(--k);font:400 34px/1 Anton,sans-serif;letter-spacing:.03em;z-index:5}
#sello b{font-weight:400;background:var(--p);color:var(--k);padding:8px 12px 9px}#sello i{font-style:normal;background:var(--r);color:#fff;padding:8px 12px 9px;border-left:6px solid var(--k)}
#grano{position:absolute;left:-64px;top:-64px;width:1208px;height:2048px;pointer-events:none;mix-blend-mode:multiply;opacity:.5;
 background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='256' height='256'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' seed='4'/%3E%3CfeColorMatrix values='0 0 0 0 .5  0 0 0 0 .45  0 0 0 0 .38  0 0 0 -1.5 1.25'/%3E%3C/filter%3E%3Crect width='256' height='256' filter='url(%23n)'/%3E%3C/svg%3E")}
"""

DEFS = ('<svg width="0" height="0" style="position:absolute"><defs>'
        + ''.join(f'<pattern id="vp-{n}" width="13" height="13" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="6.5" cy="6.5" r="{r}" fill="{c}"/></pattern>'
                  for n, c, r in (('k', INK, 3.3), ('r', ROJO, 3.6), ('c', CIAN, 3.6), ('c2', CIAN2, 3.6), ('w', '#fff', 3.3), ('a', AMA, 3.6)))
        + '</defs></svg>')

JS = r"""
const CFG=window.__VCFG,S0=CFG.S0;
const c01=x=>x<0?0:x>1?1:x,lerp=(a,b,p)=>a+(b-a)*p;
const h=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const E={lin:p=>p,out:p=>1-Math.pow(1-p,3),in:p=>p*p*p,io:p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,
 whip:p=>p<.5?16*p*p*p*p*p:1-Math.pow(-2*p+2,5)/2,
 back:p=>{const c=2.4;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)},
 bote:p=>{const n=7.5625,d=2.75;if(p<1/d)return n*p*p;if(p<2/d)return n*(p-=1.5/d)*p+.75;if(p<2.5/d)return n*(p-=2.25/d)*p+.9375;return n*(p-=2.625/d)*p+.984375},
 elas:p=>p<=0?0:p>=1?1:Math.pow(2,-9*p)*Math.sin((p*9-.75)*2.0944)+1,paso:p=>p<1?0:1};
window.__E=E;
const q12=t=>Math.floor(t*12+1e-6)/12;
const tk=(K,t)=>{if(t<=K[0][0])return K[0][1];for(let j=1;j<K.length;j++)if(t<K[j][0]){const a=K[j-1],b=K[j];return lerp(a[1],b[1],(E[b[2]]||E.io)((t-a[0])/(b[0]-a[0])))}return K[K.length-1][1]};
window.__tk=tk;
const ELS=[...document.querySelectorAll('[data-a]')].map((e,n)=>Object.assign(JSON.parse(e.dataset.a),{e,n}));
const NUM=[...document.querySelectorAll('[data-n]')].map(e=>Object.assign(JSON.parse(e.dataset.n),{e}));
const TZ=[...document.querySelectorAll('[data-tz]')].map(e=>{e.setAttribute('pathLength','1');e.style.strokeDasharray='1';return {e,a:JSON.parse(e.dataset.tz)}});
const fmt=(v,f,sep)=>{const s=v.toFixed(f).split('.');s[0]=s[0].replace(/\B(?=(\d{3})+(?!\d))/g,sep);return s.join('.')};
function els(T){
 const Tg=q12(T);
 for(const a of ELS){const e=a.e;
  if(T<a.i||(a.o!=null&&T>=a.o)){if(a.vis!==0){e.style.visibility='hidden';a.vis=0}continue}
  if(a.vis!==1){e.style.visibility='inherit';a.vis=1}
  const t=a.q===0?T:Math.max(a.i,Tg+1/12),p=c01((t-a.i)/a.d);
  let tx=0,ty=0,ro=a.r||0,sc=1,sx=1,sy=1,cl=null;
  switch(a.fx){
   case'pop':sc=Math.max(0,E.back(p));break;
   case'golpe':if(p<1){sc=1+2.4*(1-E.out(p));ro+=-10*(1-p)}else{const k=c01((t-a.i-a.d)/.17);sc=1+.09*Math.sin(k*3.1416)}break;
   case'cae':ty=-1700*(1-E.bote(p));break;
   case'izq':if(p<1)tx=-1500*(1-Math.min(1.04,E.back(p)));break;
   case'der':if(p<1)tx=1500*(1-Math.min(1.04,E.back(p)));break;
   case'arriba':if(p<1)ty=-1900*(1-Math.min(1.03,E.back(p)));break;
   case'abajo':if(p<1)ty=1900*(1-Math.min(1.03,E.back(p)));break;
   case'abanico':ro+=-95*(1-E.back(p));break;
   case'gira':ro+=-200*(1-E.out(p));sc=E.out(p);break;
   case'barrido':if(p<1)cl=`inset(-40px ${(100-100*p).toFixed(1)}% -40px -40px)`;break;
   case'barridov':if(p<1)cl=`inset(${(100-100*p).toFixed(1)}% -40px -40px -40px)`;break;
   case'estira':sx=Math.max(0,E.back(p));break;
  }
  if(a.ox&&T>=a.o-a.od){const pe=E.in(c01((t-(a.o-a.od))/a.od));
   if(a.ox==='izq')tx-=1600*pe;else if(a.ox==='der')tx+=1600*pe;else if(a.ox==='arriba')ty-=2000*pe;else if(a.ox==='abajo')ty+=2000*pe;
   else if(a.ox==='cae'){ty+=2100*pe;ro+=28*pe}else if(a.ox==='encoge')sc*=1-pe}
  if(a.tr){const R=a.tr;
   if(R.x)tx+=tk(R.x,t);if(R.y)ty+=tk(R.y,t);if(R.r)ro+=tk(R.r,t);if(R.s)sc*=tk(R.s,t);if(R.sx)sx*=tk(R.sx,t);if(R.sy)sy*=tk(R.sy,t);
   if(R.w)e.style.width=tk(R.w,t).toFixed(1)+'px';if(R.h)e.style.height=tk(R.h,t).toFixed(1)+'px';
   if(R.cr||R.ct)cl=`inset(${R.ct?tk(R.ct,t).toFixed(1):-5}% ${R.cr?tk(R.cr,t).toFixed(1):-5}% -5% -5%)`}
  if(a.v){const k=Math.floor(T*6+1e-6),m=a.amp==null?1:a.amp;
   if(a.v==='tiembla'){tx+=(h(a.n*3.1+k)-.5)*5*m;ty+=(h(a.n*5.7+k*1.3)-.5)*5*m;ro+=(h(a.n+k*2.1)-.5)*1.4*m}
   else if(a.v==='vibra'){const k2=Math.floor(T*12+1e-6);tx+=(h(a.n*3.1+k2)-.5)*16*m;ty+=(h(a.n*5.7+k2*1.3)-.5)*12*m;ro+=(h(a.n+k2*2.1)-.5)*3*m}
   else if(a.v==='late')sc*=1+.05*m*Math.sin(t*9+a.n);
   else if(a.v==='flota'){ty+=Math.sin(t*2.2+a.n)*10*m;ro+=Math.sin(t*1.4+a.n*2)*1.6*m}}
  e.style.transform=`translate(${tx.toFixed(1)}px,${ty.toFixed(1)}px) rotate(${ro.toFixed(2)}deg) scale(${(sc*sx).toFixed(4)},${(sc*sy).toFixed(4)})`;
  e.style.clipPath=cl||'none';
 }
 for(const n of NUM){let v=n.k[0][1];for(let j=1;j<n.k.length;j++){const k=n.k[j];if(T>=k[0])v=lerp(v,k[1],E.out(c01((Tg+1/12-k[0])/k[2])))}
  const s=n.pre+fmt(v,n.f,n.sep)+n.suf;if(n.s!==s){n.e.textContent=s;n.s=s}}
 for(const z of TZ)z.e.style.strokeDashoffset=(1-c01((T-z.a[0])/z.a[1])).toFixed(4);
}
function camAt(T){const K=CFG.CAM;let c=K[0].slice(1,5),fin=K[0][0],zip=0,ang=0;
 const dz=(k,hasta)=>k[3]*(1+Math.min(.09,CFG.DER*Math.max(0,hasta-(k[0]+(k[5]||0)))));
 for(let j=1;j<K.length;j++){const k=K[j];if(T<k[0])break;const a=K[j-1],p=c01((T-k[0])/k[5]),e=(E[k[6]]||E.whip)(p);
  c=[lerp(a[1],k[1],e),lerp(a[2],k[2],e),lerp(dz(a,k[0]),k[3],e),lerp(a[4],k[4],e)];fin=k[0]+k[5];
  if(p>.1&&p<.9&&Math.hypot(k[1]-a[1],k[2]-a[2])>700){zip=1;ang=Math.atan2(k[2]-a[2],k[1]-a[1])}}
 let [x,y,z,r]=c;z*=1+Math.min(.09,CFG.DER*Math.max(0,T-fin));
 x+=Math.sin(T*1.3)*6;y+=Math.cos(T*.9)*8;r+=Math.sin(T*.7)*.22;
 for(const [t0,amp,dur] of CFG.GOL)if(T>=t0&&T<t0+dur){const a=amp*Math.pow(1-(T-t0)/dur,2),f=Math.floor(T*30+1e-6);
  x+=(h(f*1.37+t0)-.5)*2*a;y+=(h(f*2.11+t0*3)-.5)*2*a;r+=(h(f*.71+t0)-.5)*a*.035}
 return {x,y,z,r,zip,ang}}
const $h=document.getElementById('hoja'),$s=document.getElementById('sobre'),$z=document.getElementById('zip'),$i=document.getElementById('imp'),$e=document.getElementById('esc'),$g=document.getElementById('grano');
window.__seek=s=>{const T=S0+s;window.__T=T;const C=camAt(T);
 const tf=`translate(540px,960px) rotate(${C.r.toFixed(3)}deg) scale(${C.z.toFixed(5)}) translate(${(-C.x).toFixed(2)}px,${(-C.y).toFixed(2)}px)`;
 $h.style.transform=tf;$s.style.transform=tf;
 $z.style.visibility=C.zip?'visible':'hidden';if(C.zip)$z.style.transform=`rotate(${C.ang.toFixed(3)}rad) translateX(${((T*2600)%290).toFixed(0)}px)`;
 let inv=0,col=null;for(const [t0,c] of CFG.IMP){if(T>=t0&&T<t0+.05)inv=1;else if(T>=t0+.05&&T<t0+.134)col=c}
 $e.style.filter=inv?'invert(1) hue-rotate(180deg)':'none';
 $i.style.visibility=col?'visible':'hidden';if(col)$i.style.background=col;
 const g=Math.floor(T*6+1e-6);$g.style.transform=`translate(${Math.floor(h(g)*60)}px,${Math.floor(h(g*1.7)*60)}px)`;
 els(T);window.__esc&&window.__esc(T,q12(T));window.__u3&&window.__u3(T,C)};
window.__listo=Promise.all(CFG.F.map(f=>document.fonts.load(f))).then(()=>document.fonts.ready)
 .then(()=>{const m=CFG.F.filter(f=>!document.fonts.check(f));if(m.length)throw new Error('faltan fuentes: '+m)}).then(()=>window.__c3).then(()=>window.__seek(0));
"""


def cam(t, c=0, r=0, z=1.0, rot=0.0, d=.4, ease='whip', dx=0, dy=0):
    """Clave de cámara: en el segundo t (video final) SALE hacia la plana (c, r) y llega en d s. z = zoom, rot = grados,
    dx/dy = desplazamiento del centro en px. ease: whip (latigazo) | out | io | back (punch con rebote) | lin."""
    return [round(t, 3), c * PX + 540 + dx, r * PY + 960 + dy, z, rot, d, ease]


def pagina(S0, S1, hoja='', sobre='', fijo='', cam=None, golpes=(), impactos=(), mundo=None, T=None, js='', deriva=.012, sello=True):
    """Página opaca 1080×1920. hoja/sobre = elementos bajo/sobre el 3D (siguen a la cámara); fijo = pegados a la pantalla.
    cam = [cam(...)…] (la primera es la posición inicial); golpes = [(t, amplitud px, dur)] sacudidas;
    impactos = [(t, color)] cuadro de impacto (3 cuadros en negativo + 5 de color liso con rayos);
    mundo = JS de la escena 3D: recibe V3 (ver vineta.js) y devuelve T=>{…}; T = dict de tiempos que el mundo lee como V3.T;
    js = JS extra de la página (puede definir window.__esc=(T,Tq)=>{…} para animación a medida)."""
    cfg = dict(S0=S0, DUR=round(S1 - S0, 3), CAM=cam or [[S0, 540, 960, 1, 0, 0, 'lin']], GOL=[list(g) for g in golpes], IMP=[list(i) for i in impactos],
               DER=deriva, F=_F, T=T or {}, PX=PX, PY=PY)
    cfg['CAM'][0][5] = 0
    cfg['CAM'][0][0] = S0
    css = CSS
    for k, v in dict(HUESO=HUESO, INK=INK, PAPEL=PAPEL, ROJO=ROJO, CIAN=CIAN, AMA=AMA).items():
        css = css.replace(f'__{k}__', v)
    m3 = ''
    if mundo:
        m3 = (f'<script type="importmap">{{"imports":{{"three":"{THREE}/build/three.module.js"}}}}</script>'
              f'<script type="module">{open(os.path.join(AQUI, "vineta.js")).read().replace("/*__MUNDO__*/", mundo)}</script>')
    c3 = 'window.__c3=new Promise(r=>window.__c3ok=r);' if mundo else 'window.__c3=Promise.resolve();'
    sl = f'<div id="sello"><b>ARCHIVO</b><i>Nº {C["n"]:02d}</i></div>' if sello else ''
    return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{css}</style></head><body>{DEFS}'
            f'<div id="esc"><div id="hoja"><div id="papel"></div>{hoja}</div><canvas id="c3" width="1080" height="1920"></canvas><div id="sobre">{sobre}</div></div>'
            f'<div id="zip"></div><div id="imp">{rayos(1080, 1920, n=90, seed=11, r0=.5, var=.5)}</div><div id="fijo">{fijo}{sl}</div><div id="grano"></div>'
            f'<script>window.__VCFG={json.dumps(cfg, ensure_ascii=False)};{c3}{JS}{js}</script>{m3}</body></html>')


def subtitulos(G, dur, ocultar=()):
    """Capa transparente de subtítulos en el estilo: cartela blanca de marco grueso, Anton, la palabra dicha en rojo. 12 cps."""
    data = json.dumps([dict(i=round(g['ini'], 2), f=round(g['fin'], 2), w=[[H.escape(w), round(a, 2), round(b, 2)] for w, a, b in g['w']]) for g in G], ensure_ascii=False)
    css = ("*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:transparent}"
           "#s{position:absolute;left:60px;width:860px;top:1350px;height:190px;display:flex;align-items:center;justify-content:center}"
           f"#b{{font:400 72px/1.16 Anton,sans-serif;text-transform:uppercase;color:{INK};background:{PAPEL};border:8px solid {INK};box-shadow:10px 10px 0 {INK};"
           "padding:8px 22px 12px;text-align:center;max-width:840px;letter-spacing:.01em}"
           f"#b i{{font-style:normal;display:inline-block;padding:0 9px;margin:0 5px}}#b i.on{{background:{ROJO};color:#fff;transform:rotate(-2deg) scale(1.03)}}#b i.ya{{color:{INK}}}")
    js = (f"const G={data},O={json.dumps([list(r) for r in ocultar])};const s0=document.getElementById('s'),b=document.getElementById('b');window.__cps=12;let ult='';"
          "window.__seek=s=>{s=Math.floor(s*12+1e-6)/12+1/24;const k=O.some(([a,c])=>s>=a&&s<c)?-1:G.findIndex(g=>s>=g.i-.04&&s<g.f);"
          "if(k<0){if(ult!=='x'){b.style.visibility='hidden';ult='x'}return}"
          "const g=G[k];let on=0;g.w.forEach(([w,a],j)=>{if(s>=a-.04)on=j});const key=k+'.'+on;"
          "const p=Math.min(1,(s-g.i+.05)/.17);b.style.transform=`rotate(${k%2?1.2:-1.5}deg) scale(${(1+.16*(1-p)*(1-p)).toFixed(3)})`;"
          "if(key!==ult){b.style.visibility='visible';b.innerHTML=g.w.map(([w],j)=>`<i class=\"${j===on?'on':j<on?'ya':''}\">${w}</i>`).join('');ult=key}};"
          "window.__listo=document.fonts.load('400 72px Anton').then(()=>document.fonts.ready).then(()=>{if(!document.fonts.check('400 72px Anton'))throw new Error('falta Anton')}).then(()=>window.__seek(0));")
    return f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{css}</style></head><body><div id="s"><div id="b"></div></div><script>{js}</script></body></html>'


def escribe(paginas, fin, ocultar=(), ids=None):
    """paginas = [(id, S0, S1, f)] contiguas (f() → html). Escribe <PRE><id>.html en la carpeta de salida, la capa de subtítulos
    (<PRE>sub.html), overlays.json y lote.json. ids (o argv) = regenerar solo esas páginas (no toca overlays.json).
    SOLO_HTML=1 no captura (en la Mac de Armando SIEMPRE con SOLO_HTML=1; las capturas van a otra máquina)."""
    os.makedirs(C['OUT'], exist_ok=True)
    ids = list(ids if ids is not None else sys.argv[1:])
    G = json.load(open(os.path.join(C['VOZ'], 'grupos.json')))
    todas = list(paginas) + [('sub', 0.0, fin, lambda: subtitulos(G, fin, ocultar=ocultar))]
    lote, ovs = [], []
    for pid, a, b, f in todas:
        fn = b if b >= fin - .001 else round(b + COLA, 2)
        ruta = os.path.join(C['OUT'], f"{C['PRE']}{pid}.html")
        if not ids or any(pid.startswith(i) for i in ids):
            open(ruta, 'w').write(f())
        lote.append(dict(html=ruta, dur=round(fn - a, 3), out=os.path.join(C['OUT'], f"{C['PRE']}{pid}.webm")))
        ovs.append(dict(file=f"{C['REL']}/{C['PRE']}{pid}.webm", html=f"{C['REL']}/{C['PRE']}{pid}.html", start=round(a, 2),
                        end=round(min(fn, fin), 2), trimIn=0, scale=1, position='center'))
    if not ids:
        json.dump(ovs, open(os.path.join(C['OUT'], 'overlays.json'), 'w'), indent=2, ensure_ascii=False)
        json.dump(lote, open(os.path.join(C['OUT'], 'lote.json'), 'w'), indent=2, ensure_ascii=False)
    print(f"{len(todas) if not ids else len(ids)} páginas en {C['OUT']}")
    if not os.environ.get('SOLO_HTML'):
        subprocess.run(['node', CAP, '--lote', os.path.join(C['OUT'], 'lote.json')], check=True)
    return ovs
