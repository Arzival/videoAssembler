"""Archivo #12 · El entierro de E.T. de Atari (1983) — estilo «Viñeta» (cómic animado; vineta.py + vineta.js).
Escribe en archivo/12/animaciones/ con prefijo «av12-»: 11 páginas, la capa de subtítulos, overlays.json, lote.json y efectos.json.

    SOLO_HTML=1 python3 cli/animaciones/ejemplos/archivo12-et-vineta.py [ids…]     # p. ej. p03 p07
    nice node cli/animaciones/foto.ts ~/Documents/Videos/archivo/12/animaciones/av12-p01-gancho.html /tmp/x.png 1.6   (t LOCAL)

Guion visual (cada página es una hoja de cómic que la cámara recorre de plana en plana):
 p01 gancho      camión de volteo vaciando cajas «E.T.» al hoyo + mezcladora echando concreto + «¡PLOF!» → se rebobina →
                 llegan los camiones, voltean la caja y las cajas caen al basurero · la mezcladora echa la capa de concreto
 p02 juego       «¿Y QUÉ ESTÁN ENTERRANDO?» el cartucho 3D «?» sale del concreto · SOLAMENTE 5 SEMANAS (calendario tachado) ·
                 «ERA EL JUEGO DE E.T.» cartucho 3D gigante
 p03 navidad     reloj, regalo y arbolito «PARA NAVIDAD» · 5 SEMANAS = una casa que se arma chueca en SÁB y DOM
 p04 millones    la casita chueca se cae «LA PRISA SE NOTA» · pila de 5 MILLONES vs pila chiquita de 1.5 MILLONES (DICIEMBRE)
 p05 atari       «ATARI» + «1983» con consola y palanca genéricas · la bodega y la trituradora · el desierto y el cartel NUEVO MÉXICO
 p06 concreto    «FÁCIL, ¿NO?» la losa de concreto tapa el hoyo · la mano «¡SHHH!» · «PUES NO.» a pantalla completa
 p07 leyenda     el periódico local con el sello «LO PUBLICA» · la ciudad de noche «LEYENDA URBANA» · corte del suelo con un mar
                 de cartuchos «MILLONES … BAJO TIERRA ?»
 p08 2014        «2014» la excavadora y la cámara de cine · los cartuchos 3D brotan del hoyo «¡SÍ! AHÍ ESTABAN»
 p09 728 mil     el exgerente (globo) · la cifra rueda hasta 728 «MIL» y se tacha «MILLONES»
 p10 hondo       la cuchara saca unos pocos «UNA PARTE» · corte profundo con la flecha «MÁS HONDO» bajo la línea de «PENSABAN»
 p11 lección     calendario con la fecha IMPOSIBLE · megáfono «¡DILO!» · el cartucho no se borra, se entierra → vuelve al gancho

Se basa en archivo10-pentium-vineta.py (pu(), revisa(), franja(), S()/sonido(), gancho()).
"""
import json, os, random, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import vineta as V
from vineta import el, en, pon, vineta, cam, W, INK, HUESO, PAPEL, ROJO, ROJO2, CIAN, CIAN2, AMA, GRIS

V.configura(12, sub='animaciones', pre='av12-')
FIN = 88.2
T = dict(camiones=W('camiones'), tiran=W('tiran'), cajas=W('cajas'), videojuegos=W('videojuegos'), basurero=W('basurero'),
         les=W('les'), echan=W('echan'), capa=W('capa'), concreto=W('concreto'),
         que=W('que', 7.3), enterrando=W('enterrando'), juego=W('juego'), hicieron=W('hicieron'), solamente=W('solamente'),
         cinco=W('5'), semanas=W('semanas'), era=W('era'), juego2=W('juego', 12.8), et=W('e.t.'),
         tenia=W('tenia'), salir=W('salir'), para=W('para', 15.8), navidad=W('navidad'),
         hacerlo=W('hacerlo'), cinco2=W('5', 17.5), semanas2=W('semanas', 18), como=W('como'), construir=W('construir'),
         casa=W('casa'), fin=W('fin'), semana=W('semana'),
         claro=W('claro'), prisa=W('prisa'), nota=W('nota'),
         fabricaron=W('fabricaron'), cinco3=W('5', 26), millones=W('millones'), cartuchos=W('cartuchos'), pero=W('pero'),
         diciembre=W('diciembre'), vendieron=W('vendieron'), solamente3=W('solamente', 30), un=W('un', 31), millon=W('millon'), medio=W('medio'),
         esto=W('esto'), atari=W('atari'), y1983=W('1983'),
         sobra=W('sobra'), bodega=W('bodega'), trituran=W('trituran'), y2=W('y', 39.9), entierran=W('entierran'), nuevo=W('nuevo'), mexico=W('mexico'),
         facil=W('facil'), echas=W('echas'), concreto2=W('concreto', 44), nadie=W('nadie'), entera=W('entera'),
         pues=W('pues'), no2=W('no', 46.6),
         periodico=W('periodico'), local=W('local'), publica=W('publica'),
         con=W('con', 50.3), anos=W('anos'), vuelve=W('vuelve'), leyenda=W('leyenda'), urbana=W('urbana'), dicen=W('dicen'),
         millones2=W('millones', 53.5), copias=W('copias'), et2=W('e.t.', 55), bajo=W('bajo'), tierra=W('tierra'),
         hasta=W('hasta'), y2014=W('2014'), excavan=W('excavan'), para2=W('para', 59), documental=W('documental'),
         si=W('si', 60.7), ahi=W('ahi'), estaban=W('estaban'),
         pero2=W('pero', 62.5), exgerente=W('exgerente'), cargo=W('cargo'), entierro=W('entierro'), dijo=W('dijo'), fueron=W('fueron'),
         solamente4=W('solamente', 65.5), n728=W('728'), mil=W('mil'), cartuchos2=W('cartuchos', 68.5),
         esos=W('esos'), sacaron=W('sacaron'), apenas=W('apenas'), parte=W('parte'),
         demas=W('demas'), mas=W('mas', 74.4), hondo=W('hondo'), pensaban=W('pensaban'),
         asi=W('asi'), si2=W('si', 77.5), fecha=W('fecha'), imposible=W('imposible'), dilo=W('dilo'), antes=W('antes'), empezar=W('empezar'),
         haces=W('haces'), prisa2=W('prisa', 82), no3=W('no', 82.7), borra=W('borra'), nomas=W('nomas'), entierra=W('entierra'),
         VOZ=W('entierra', fin=True), FIN=FIN)
P = [0.0, 7.1, 14.7, 22.3, 33.1, 42.75, 47.4, 56.9, 62.45, 70.15, 77.1, FIN]     # cortes entre páginas
SIG = 85.95                                                                         # «SÍGUEME»
BU = 87.1                                                                           # el bucle: la cámara salta al gancho
DER = .01
SFX, REG = [], []


def S(t, tipo, g=1, dur=None):
    """Un efecto de cli/efectos-reales.py en el segundo t: el tipo nombra lo que SE VE en ese instante."""
    SFX.append({'t': round(t, 3), 'tipo': tipo, 'g': g, **({'dur': round(dur, 3)} if dur else {})})


# ───────────────────────────────────────────────────────────── textos registrados (para revisar el sello)
def _reg(t, x, y, size, i, o, ancho):
    limpio = re.sub(r'<[^>]+>', ' ', t)
    REG.append(dict(x=V._E['X'] + x, y=V._E['Y'] + y, w=max(len(l) for l in limpio.split('  ') or ['']) * size * ancho,
                    i=i, o=1e9 if o is None else o, t=limpio.strip()))


def tit(t, x, y, size, i, o=None, **k):
    _reg(t, x, y, size, i, o, .5)
    return V.tit(t, x, y, size, i, o, **k)


def ono(t, x, y, size, i, o=None, **k):
    _reg(t, x, y, size, i, o, .5)
    return V.ono(t, x, y, size, i, o, **k)


def cart(t, x, y, i, o=None, size=44, **k):
    _reg(t, x, y, size, i, o, .6)
    return V.cart(t, x, y, i, o, size=size, **k)


def globo(t, x, y, i, o=None, size=56, **k):
    _reg(t, x, y, size, i, o, .6)
    return V.globo(t, x, y, i, o, size=size, **k)


# ───────────────────────────────────────────────────────────── cámara: punch seguro y revisión del sello
def pu(t, c, r, z=1.1, d=.18, dx=None, dy=None, rot=0.0):
    """Zoom-punch que no sube los titulares de y≈300 bajo el sello (dy ≤ 700/z − 660) ni corta los de x≈70 (dx = −450·(z−1))."""
    tope = 700 / (z * 1.04) - 660
    return cam(t, c, r, z, rot, d=d, ease='back', dx=-450 * (z - 1) if dx is None else dx, dy=min(tope, 0 if dy is None else dy))


def _ease(n, p):
    if n == 'lin':
        return p
    if n == 'out':
        return 1 - (1 - p) ** 3
    if n == 'io':
        return 4 * p ** 3 if p < .5 else 1 - (-2 * p + 2) ** 3 / 2
    if n == 'back':
        return 1 + 3.4 * (p - 1) ** 3 + 2.4 * (p - 1) ** 2
    return 16 * p ** 5 if p < .5 else 1 - (-2 * p + 2) ** 5 / 2


def _cam(K, t, der):
    """Copia en Python de camAt() de vineta.py (sin sacudidas)."""
    c, fin = K[0][1:5], K[0][0]
    dz = lambda k, hasta: k[3] * (1 + min(.09, der * max(0, hasta - (k[0] + (k[5] or 0)))))
    for j in range(1, len(K)):
        k = K[j]
        if t < k[0]:
            break
        a = K[j - 1]
        e = _ease(k[6], min(1, max(0, (t - k[0]) / k[5])))
        za = dz(a, k[0])
        c = [a[1] + (k[1] - a[1]) * e, a[2] + (k[2] - a[2]) * e, za + (k[3] - za) * e, a[4] + (k[4] - a[4]) * e]
        fin = k[0] + k[5]
    return c[0], c[1], c[2] * (1 + min(.09, der * max(0, t - fin)))


AVISOS = []


def revisa(n, K, S0, S1):
    """Simula la cámara a 30 cps y avisa de cada texto que entre al 12 % de arriba (y < 232), bajo el sello (x < 360)
    o cortado a la izquierda. Ignora los latigazos."""
    K = [list(k) for k in K]
    K[0][0], K[0][5] = S0, 0
    viajes = [(k[0], k[0] + k[5]) for a, k in zip(K, K[1:]) if k[6] == 'whip' and abs(k[1] - a[1]) + abs(k[2] - a[2]) > 700]
    malos, t = {}, S0
    while t < S1:
        t += 1 / 30
        if any(a <= t < b for a, b in viajes):
            continue
        x, y, z = _cam(K, t, DER)
        for e in REG:
            if e['i'] <= t < e['o']:
                sx, sy = 540 + (e['x'] - x) * z, 960 + (e['y'] - y) * z
                if -300 < sy < 232 and sx + e['w'] * z > 0 and sx < 1080:
                    malos.setdefault(e['t'][:34], (round(t, 2), round(sy), 'BAJO EL SELLO' if sx < 360 else 'zona alta'))
                elif -40 < sx < 12 and 232 <= sy < 1600:
                    malos.setdefault(e['t'][:34], (round(t, 2), round(sx), 'cortado a la izquierda'))
    for k, v in malos.items():
        AVISOS.append(k)
        print(f'  ⚠ p{n:02d} «{k}» t={v[0]} ({v[1]} px) {v[2]}')
    REG.clear()


def pag(n, hoja, sobre='', fijo='', camara=None, golpes=(), impactos=(), mundo=None, js=''):
    """Página n (1…11). El sonido NO sale de aquí: va todo junto en sonido(), al final del guion."""
    revisa(n, camara, P[n - 1], P[n])
    return V.pagina(P[n - 1], P[n], hoja, sobre, fijo, cam=camara, golpes=golpes, impactos=impactos, mundo=mundo, T=T, js=js, deriva=DER)


# ───────────────────────────────────────────────────────────── piezas de la plana
def pie(i, cont='', fondo=PAPEL, fx='corte', x=40, y=1570, w=1000, h=340, r=0, **k):
    """Viñeta de pie de plana (debajo de los subtítulos): solo dibujo, nunca texto importante."""
    return vineta(x, y, w, h, i, cont=cont, fondo=fondo, fx=fx, r=r, **k)


def ico(w=90, color=CIAN):
    """Silueta de cartucho (motivo de la franja y de los pies)."""
    return V.svg(w, round(w * 1.15), (f'<path d="M10 8 H190 V176 H166 V222 H34 V176 H10Z" fill="{color}" stroke="{INK}" stroke-width="14"/>'
                                      f'<rect x="38" y="60" width="124" height="90" fill="{PAPEL}" stroke="{INK}" stroke-width="10"/>'), vb='0 0 200 230')


def franja(i, fondo=INK, motivo=CIAN, trama=GRIS, r=0.0, o=None):
    """Franja de los subtítulos (y 1322–1558): viñeta propia de tinta con semitono y una fila de cartuchitos que corre a 12 cps."""
    S0 = V._E['S0']
    fila = ''.join(f'<div style="position:absolute;left:{j * 170}px;top:{(j % 2) * 30}px;transform:rotate({(j % 3 - 1) * 10}deg)">{ico(84, motivo)}</div>' for j in range(26))
    return vineta(40, 1322, 1000, 236, i, o, fondo=fondo, fx='corte', r=r, borde=10, sombra=12,
                  cont=pon(V.semitono(trama, 18, 'der', 7, 1000, 236), 0, 0) + pon(V.veloces(1000, 236, 14, 9, trama, 0, 8), 0, 0)
                  + en(f'<div style="position:relative;width:4400px;height:160px">{fila}</div>', -200, 40, -1, fx='corte',
                       tr={'x': [[S0, 0], [S0 + 15, -1020, 'lin']]}))


def caja(w, h, color=HUESO, borde=10, extra='', inner=''):
    return f'<div style="width:{w}px;height:{h}px;background:{color};border:{borde}px solid {INK};box-shadow:10px 10px 0 {INK};{extra}">{inner}</div>'


def letra(s, size, color=INK, fam='Anton', extra=''):
    f = f'400 {size}px/1.05 Anton,sans-serif' if fam == 'Anton' else f"700 {size}px/1.1 'Comic Neue',sans-serif"
    return f'<div style="font:{f};color:{color};white-space:nowrap;{extra}">{s}</div>'


def cartucho(w=200, etq='E.T.', fondo=AMA, cuerpo=GRIS):
    """Cartucho de videojuego genérico (viewBox 200×230) con etiqueta de texto."""
    fs = 62 if len(etq) <= 4 else 40
    return V.svg(w, round(w * 1.15), (
        f'<g stroke="{INK}" stroke-width="8"><path d="M10 8 H190 V176 H166 V222 H34 V176 H10Z" fill="{cuerpo}"/>'
        f'<path d="M152 8 H190 V176 H166 V222 H152Z" fill="url(#vp-k)" stroke="none"/>'
        f'<rect x="46" y="190" width="108" height="24" fill="{AMA}" stroke-width="5"/>'
        f'<path d="M26 22 H174 M26 36 H174" stroke="{HUESO}" stroke-width="5"/>'
        f'<rect x="30" y="52" width="140" height="110" fill="{fondo}" stroke-width="6"/>'
        f'<rect x="30" y="134" width="140" height="18" fill="{ROJO}" stroke-width="5"/></g>'
        f'<text x="100" y="{116 if len(etq) <= 4 else 108}" text-anchor="middle" font-family="Anton" font-size="{fs}" fill="{INK}">{etq}</text>'), vb='0 0 200 230')


def caja_et(w=200, etq='E.T.'):
    """Caja de cartón con la etiqueta «E.T.» (viewBox 200×180)."""
    return V.svg(w, round(w * .9), (
        f'<g stroke="{INK}" stroke-width="8"><polygon points="8,46 40,14 192,14 160,46" fill="{PAPEL}"/>'
        f'<polygon points="160,46 192,14 192,142 160,174" fill="{GRIS}"/><rect x="8" y="46" width="152" height="128" fill="{HUESO}"/>'
        f'<rect x="8" y="46" width="152" height="128" fill="url(#vp-a)" stroke="none"/>'
        f'<rect x="26" y="78" width="116" height="62" fill="{ROJO}" stroke-width="6"/></g>'
        f'<text x="84" y="127" text-anchor="middle" font-family="Anton" font-size="46" fill="#fff" stroke="{INK}" stroke-width="3" paint-order="stroke">{etq}</text>'), vb='0 0 200 180')


def camion(w=560, color=ROJO):
    """Chasis del camión de volteo, mira a la izquierda (viewBox 560×300; ruedas tocan y=294). La caja va aparte: volteo()."""
    rue = ''.join(f'<circle cx="{x}" cy="250" r="44" fill="{INK}"/><circle cx="{x}" cy="250" r="16" fill="{HUESO}"/>' for x in (96, 380, 474))
    return V.svg(w, round(w * 300 / 560), (
        f'<g stroke="{INK}" stroke-width="9"><rect x="20" y="196" width="524" height="36" fill="{GRIS}"/>'
        f'<path d="M14 236 V116 Q14 84 46 84 H158 V236Z" fill="{color}"/><path d="M110 84 H158 V236 H110Z" fill="url(#vp-k)" stroke="none"/>'
        f'<rect x="34" y="104" width="86" height="58" rx="6" fill="{CIAN}"/><rect x="4" y="206" width="26" height="34" fill="{INK}"/>{rue}</g>'
        f'<path d="M46 116 L70 112" stroke="#fff" stroke-width="8"/>'), vb='0 0 560 300')


def volteo(w=380, cajas=True):
    """Caja de volteo (viewBox 380×170) con cajas asomando; la bisagra es la esquina de abajo a la derecha."""
    tops = ''.join(f'<g transform="translate({28 + j * 112} -50) rotate({(j % 3 - 1) * 8} 50 40)"><rect width="100" height="74" fill="{HUESO}" stroke="{INK}" stroke-width="7"/>'
                   f'<rect x="16" y="20" width="68" height="32" fill="{ROJO}" stroke="{INK}" stroke-width="5"/></g>' for j in range(3)) if cajas else ''
    return V.svg(w, round(w * 170 / 380), tops + (
        f'<g stroke="{INK}" stroke-width="9"><path d="M6 20 H374 L362 166 H18Z" fill="{AMA}"/><path d="M6 20 H374 L362 166 H18Z" fill="url(#vp-r)" stroke="none"/>'
        f'<path d="M100 26 V160 M190 26 V160 M280 26 V160" stroke-width="7"/><rect x="0" y="10" width="380" height="20" fill="{ROJO2}"/></g>'), vb='0 0 380 170')


def camion_el(x, y, w, i, o=None, rot=None, trx=None, tr_extra=None, color=ROJO, cajas=True, enc=None):
    """Camión completo en (x, y) (y = arriba del chasis; las ruedas tocan y + 294·w/560). rot = pista de la caja de volteo."""
    s = w / 560
    tr = {}
    if trx:
        tr['x'] = trx
    if enc:
        tr.update(enc)
    trv = dict(tr)
    if rot:
        trv['r'] = rot
    return (el(camion(w, color), x, y, i, o, fx='corte', tr=tr or None)
            + el(volteo(round(380 * s), cajas), x + 160 * s, y + 26 * s, i, o, fx='corte', org='100% 100%', tr=trv or None))


def mezcladora(w=480):
    """Camión mezclador de concreto, mira a la derecha; la canaleta sale por la izquierda (punta en 6,250 del viewBox 480×320)."""
    rue = ''.join(f'<circle cx="{x}" cy="276" r="40" fill="{INK}"/><circle cx="{x}" cy="276" r="14" fill="{HUESO}"/>' for x in (130, 410))
    return V.svg(w, round(w * 320 / 480), (
        f'<g stroke="{INK}" stroke-width="9"><rect x="60" y="226" width="400" height="34" fill="{GRIS}"/>'
        f'<path d="M370 260 V140 Q370 110 400 110 H466 V260Z" fill="{CIAN2}"/><rect x="392" y="128" width="58" height="50" rx="6" fill="{CIAN}"/>'
        f'<g transform="rotate(-14 210 150)"><ellipse cx="210" cy="150" rx="160" ry="96" fill="{HUESO}"/>'
        f'<path d="M120 70 L170 236 M210 56 L260 244 M300 64 L330 214" stroke="{ROJO}" stroke-width="22"/>'
        f'<ellipse cx="210" cy="150" rx="160" ry="96" fill="none"/></g>'
        f'<path d="M80 196 L10 250" stroke-width="30"/><path d="M80 196 L10 250" stroke="{GRIS}" stroke-width="13"/>{rue}</g>'), vb='0 0 480 320')


def chorro(x, y, largo, t0, o=None, ancho=46, d=.3):
    """Chorro de concreto que cae desde (x, y): crece hacia abajo hasta `largo` px."""
    return el(f'<div style="width:100%;height:100%;background:{GRIS};border:7px solid {INK};border-top:none;'
              f'background-image:radial-gradient(circle,{INK} 0 3px,transparent 4px);background-size:14px 14px"></div>',
              x, y, t0, o, fx='corte', w=ancho, h=0, tr={'h': [[t0, 0], [t0 + d, largo, 'in']]}, vivo='vibra', amp=.25)


def losa(w, h, i, x, y, o=None, d=.8, fx='corte'):
    """Capa de concreto (gris con trama) que se llena de abajo hacia arriba en d s."""
    return el(f'<div style="width:{w}px;height:{h}px;background:{GRIS};border:9px solid {INK};box-shadow:0 10px 0 {INK};'
              f'background-image:radial-gradient(circle,{HUESO} 0 3px,transparent 4px),radial-gradient(circle,{INK} 0 3px,transparent 4px);'
              f'background-size:22px 22px,22px 22px;background-position:0 0,11px 11px"></div>',
              x, y, i, o, fx=fx, tr={'ct': [[i, 100], [i + d, 0, 'out']]} if d else None)


def suelo(w, h, hoyo=None, seed=3, basura=True):
    """Corte de terreno (arena con trama roja). hoyo = (x0, x1, x0_fondo, x1_fondo, profundidad): el hoyo negro con basura."""
    rnd = random.Random(seed)
    out = f'<rect x="0" y="0" width="{w}" height="{h}" fill="{AMA}"/><rect width="{w}" height="{h}" fill="url(#vp-r)"/><path d="M0 4 H{w}" stroke="{INK}" stroke-width="12"/>'
    if hoyo:
        a, b, c, d, p = hoyo
        out += f'<polygon points="{a},0 {b},0 {d},{p} {c},{p}" fill="{INK}" stroke="{INK}" stroke-width="12"/>'
        if basura:
            for _ in range(16):
                y_ = rnd.uniform(p * .35, p * .98)
                k = y_ / p
                x0, x1 = a + (c - a) * k + 30, b + (d - b) * k - 30
                cx, r_ = rnd.uniform(x0, max(x0 + 1, x1)), rnd.uniform(14, 40)
                out += f'<circle cx="{cx:.0f}" cy="{y_:.0f}" r="{r_:.0f}" fill="{(GRIS, HUESO, CIAN2)[rnd.randrange(3)]}" stroke="{INK}" stroke-width="6"/>'
    return V.svg(w, h, out, st='overflow:hidden')


def reloj(w=320):
    """Despertador sin manecillas (viewBox 200×210; centro en 100,112). Las manecillas van aparte (manecilla())."""
    marcas = ''.join(f'<rect x="96" y="40" width="8" height="18" fill="{INK}" transform="rotate({j * 30} 100 112)"/>' for j in range(12))
    return V.svg(w, round(w * 210 / 200), (
        f'<g stroke="{INK}" stroke-width="9"><circle cx="42" cy="34" r="24" fill="{AMA}"/><circle cx="158" cy="34" r="24" fill="{AMA}"/>'
        f'<path d="M50 190 L34 206 M150 190 L166 206" stroke-width="12"/><circle cx="100" cy="112" r="86" fill="{ROJO}"/><circle cx="100" cy="112" r="68" fill="{PAPEL}"/></g>'
        f'{marcas}<circle cx="100" cy="112" r="9" fill="{INK}"/>'), vb='0 0 200 210')


def manecilla(cx, cy, largo, grueso, i, vueltas, t1, o=None):
    """Manecilla que gira `vueltas` vueltas de i a t1 (anclada en su base)."""
    return el(f'<div style="width:{grueso}px;height:{largo}px;background:{INK};border-radius:{grueso}px"></div>', cx - grueso / 2, cy - largo, i, o,
              fx='corte', org='50% 100%', tr={'r': [[i, 0], [t1, 360 * vueltas, 'lin']]})


def regalo(w=300):
    return V.svg(w, w, (
        f'<g stroke="{INK}" stroke-width="9"><rect x="34" y="120" width="232" height="170" fill="{ROJO}"/><rect x="190" y="120" width="76" height="170" fill="url(#vp-k)" stroke="none"/>'
        f'<rect x="18" y="86" width="264" height="50" fill="{ROJO2}"/><rect x="128" y="86" width="44" height="204" fill="{AMA}"/>'
        f'<path d="M150 86 Q90 10 70 58 Q60 92 150 86 Q210 92 230 58 Q210 10 150 86Z" fill="{AMA}"/></g>'), vb='0 0 300 300')


def arbolito(w=380):
    """Arbolito de Navidad en cian (el verde solo existe en los billetes)."""
    bolas = ''.join(f'<circle cx="{x}" cy="{y}" r="16" fill="{(ROJO, AMA)[(x + y) % 2]}" stroke="{INK}" stroke-width="6"/>' for x, y in
                    ((150, 190), (240, 200), (110, 300), (200, 290), (280, 310), (90, 420), (180, 410), (290, 420)))
    return V.svg(w, round(w * 520 / 380), (
        f'<g stroke="{INK}" stroke-width="9"><rect x="160" y="440" width="60" height="70" fill="{GRIS}"/>'
        f'<polygon points="190,230 20,450 360,450" fill="{CIAN}"/><polygon points="190,140 40,330 340,330" fill="{CIAN}"/><polygon points="190,60 70,220 310,220" fill="{CIAN}"/>'
        f'<polygon points="190,60 310,220 190,220" fill="url(#vp-k)" stroke="none"/></g>{bolas}'
        f'<polygon points="190,10 202,44 238,44 209,64 220,98 190,78 160,98 171,64 142,44 178,44" fill="{AMA}" stroke="{INK}" stroke-width="7"/>'), vb='0 0 380 520')


def casa(x0, y0, ts, o=None, caida=None, tilt=None):
    """Casita de 6 piezas que se arma CHUECA: piso, pared, techo, chimenea, puerta, ventana (ts = cuándo entra cada una).
    caida = cuándo se cae cada una (ox='cae'); tilt = pista de inclinación común antes de caer."""
    piezas = [
        (f'<div style="width:560px;height:44px;background:{GRIS};border:9px solid {INK};box-shadow:8px 8px 0 {INK}"></div>', x0, y0, 0),
        (V.svg(440, 300, f'<rect x="5" y="5" width="430" height="290" fill="{HUESO}" stroke="{INK}" stroke-width="10"/><rect x="5" y="5" width="430" height="290" fill="url(#vp-a)"/>'
                         + ''.join(f'<path d="M5 {60 + j * 56} H435" stroke="{INK}" stroke-width="4"/>' for j in range(4))), x0 + 60, y0 - 296, 3),
        (V.svg(560, 220, f'<polygon points="280,8 552,212 8,212" fill="{ROJO}" stroke="{INK}" stroke-width="10"/><polygon points="280,8 552,212 280,212" fill="url(#vp-k)"/>'), x0, y0 - 500, -8),
        (f'<div style="width:66px;height:120px;background:{GRIS};border:9px solid {INK}"></div>', x0 + 380, y0 - 480, 12),
        (f'<div style="width:100px;height:160px;background:{CIAN2};border:9px solid {INK}"><i style="display:block;margin:70px 0 0 62px;width:16px;height:16px;border-radius:50%;background:{AMA}"></i></div>', x0 + 120, y0 - 166, -6),
        (f'<div style="width:120px;height:100px;background:{CIAN};border:9px solid {INK};background-image:linear-gradient({INK},{INK}),linear-gradient({INK},{INK});'
         f'background-size:8px 100%,100% 8px;background-position:center;background-repeat:no-repeat"></div>', x0 + 330, y0 - 250, 9),
    ]
    # derrumbe: (dy, giro final, aplasta (sy), origen) por pieza; se quedan tiradas en el piso
    cae_ = [(0, 0, 1, '50% 100%'), (0, 0, .14, '50% 100%'), (250, 10, 1, '50% 100%'), (330, 75, 1, '50% 50%'), (0, -82, 1, '0% 100%'), (220, -25, 1, '50% 50%')]
    out = ''
    for j, (h_, x, y, r) in enumerate(piezas):
        tr = None
        if caida:
            c = caida[j]
            dy, dr, sy, org = cae_[j]
            tr = {'y': [[c, 0], [c + .4, dy, 'bote']], 'r': (tilt or []) + [[c, 0], [c + .4, dr, 'bote']], 'sy': [[c, 1], [c + .3, sy, 'in']]}
        else:
            org = '50% 100%'
        out += el(h_, x, y, ts[j], o, fx='cae' if ts[j] > V._E['S0'] + .05 else 'corte', d=.3, r=r, tr=tr, org=org)
    return out


def calendario(mes, w=380, color=ROJO, marca=None, mcolor=AMA):
    """Hoja de calendario (viewBox 380×420; 5 semanas de 7 días); mes='' deja el encabezado vacío."""
    fs = 64 if len(mes) <= 7 else (54 if len(mes) <= 9 else 46)
    dias = ''.join(f'<rect x="{24 + (j % 7) * 48}" y="{150 + (j // 7) * 50}" width="40" height="42" fill="{PAPEL if j != marca else mcolor}" stroke="{INK}" stroke-width="4"/>' for j in range(35))
    return V.svg(w, round(w * 420 / 380), (
        f'<rect x="8" y="30" width="364" height="384" rx="10" fill="{HUESO}" stroke="{INK}" stroke-width="9"/><rect x="8" y="30" width="364" height="100" fill="{color}" stroke="{INK}" stroke-width="9"/>'
        f'<text x="190" y="{92 + fs * .36:.0f}" text-anchor="middle" font-family="Anton" font-size="{fs}" fill="#fff" stroke="{INK}" stroke-width="4" paint-order="stroke">{mes}</text>'
        + ''.join(f'<rect x="{62 + j * 80}" y="8" width="18" height="46" rx="9" fill="{GRIS}" stroke="{INK}" stroke-width="6"/>' for j in range(4)) + dias), vb='0 0 380 420')


def consola(w=620):
    """Consola de videojuegos genérica de los 80 (viewBox 620×300): cuerpo negro, ranura para el cartucho, interruptores."""
    sw = ''.join(f'<rect x="{60 + j * 70}" y="196" width="40" height="44" fill="{AMA}" stroke="{INK}" stroke-width="6"/>' for j in range(4))
    return V.svg(w, round(w * 300 / 620), (
        f'<g stroke="{INK}" stroke-width="9"><polygon points="10,130 70,50 610,50 610,130" fill="{GRIS}"/>'
        f'<rect x="10" y="130" width="600" height="150" fill="{INK}"/><rect x="10" y="150" width="600" height="20" fill="{ROJO2}"/>'
        f'<polygon points="250,60 430,60 418,92 262,92" fill="{INK}"/></g>'
        + ''.join(f'<path d="M{90 + j * 26} 64 L{70 + j * 26} 120" stroke="{HUESO}" stroke-width="6"/>' for j in range(6))
        + sw + f'<rect x="420" y="200" width="160" height="40" fill="{GRIS}" stroke="{HUESO}" stroke-width="5"/>'), vb='0 0 620 300')


def palanca(w=220):
    """Palanca de mando genérica (viewBox 220×300)."""
    return V.svg(w, round(w * 300 / 220), (
        f'<g stroke="{INK}" stroke-width="9"><rect x="96" y="50" width="28" height="140" fill="{GRIS}"/><circle cx="110" cy="50" r="30" fill="{INK}"/>'
        f'<rect x="16" y="170" width="188" height="118" rx="12" fill="{INK}"/><polygon points="16,170 40,150 180,150 204,170" fill="{GRIS}"/>'
        f'<circle cx="56" cy="166" r="22" fill="{ROJO}"/></g><path d="M100 36 Q104 26 116 26" stroke="#fff" stroke-width="7" fill="none"/>'), vb='0 0 220 300')


def trituradora(w=420):
    """Trituradora (viewBox 420×460): tolva arriba, dientes, engrane y salida abajo."""
    dientes = ' '.join(f'{70 + j * 28},{150 if j % 2 == 0 else 190}' for j in range(11))
    return V.svg(w, round(w * 460 / 420), (
        f'<g stroke="{INK}" stroke-width="10"><polygon points="20,20 400,20 340,140 80,140" fill="{GRIS}"/><polygon points="20,20 400,20 340,140 80,140" fill="url(#vp-k)" stroke="none"/>'
        f'<rect x="60" y="140" width="300" height="230" fill="{ROJO}"/><rect x="260" y="140" width="100" height="230" fill="url(#vp-k)" stroke="none"/>'
        f'<polyline points="{dientes}" fill="none" stroke="{HUESO}" stroke-width="12"/><polyline points="{dientes}" fill="none" stroke-width="4"/>'
        f'<rect x="150" y="370" width="120" height="80" fill="{INK}"/><circle cx="300" cy="290" r="42" fill="{AMA}"/>'
        f'<path d="M300 248 V332 M258 290 H342" stroke-width="10"/><circle cx="300" cy="290" r="12" fill="{INK}"/></g>'), vb='0 0 420 460')


def pedazo(w=60, seed=1, color=GRIS):
    rnd = random.Random(seed)
    pts = ' '.join(f'{30 + rnd.uniform(14, 28) * __import__("math").cos(j * 1.2566):.0f},{30 + rnd.uniform(14, 28) * __import__("math").sin(j * 1.2566):.0f}' for j in range(5))
    return V.svg(w, w, f'<polygon points="{pts}" fill="{color}" stroke="{INK}" stroke-width="6"/>', vb='0 0 60 60')


def cartel(w=380, l1='NUEVO', l2='MÉXICO'):
    """Letrero de carretera (viewBox 380×380)."""
    return V.svg(w, w, (
        f'<g stroke="{INK}" stroke-width="9"><rect x="176" y="200" width="28" height="170" fill="{GRIS}"/>'
        f'<rect x="10" y="4" width="360" height="200" rx="14" fill="{CIAN2}"/><rect x="24" y="18" width="332" height="172" rx="8" fill="none" stroke="#fff" stroke-width="6"/></g>'
        f'<text x="190" y="92" text-anchor="middle" font-family="Anton" font-size="58" fill="#fff">{l1}</text>'
        f'<text x="190" y="172" text-anchor="middle" font-family="Anton" font-size="58" fill="#fff">{l2}</text>'), vb='0 0 380 380')


def mesas(w=1000, h=300):
    """Mesetas del desierto en el horizonte."""
    return V.svg(w, h, (f'<g stroke="{INK}" stroke-width="10"><polygon points="0,{h} 0,120 60,120 90,60 300,60 340,140 420,140 440,{h}" fill="{ROJO2}"/>'
                        f'<polygon points="560,{h} 600,150 680,150 700,90 900,90 940,170 1000,170 1000,{h}" fill="{ROJO2}"/></g>'
                        f'<polygon points="90,60 300,60 340,140 420,140 440,{h} 200,{h}" fill="url(#vp-k)"/><polygon points="700,90 900,90 940,170 1000,170 1000,{h} 820,{h}" fill="url(#vp-k)"/>'), st='overflow:visible')


def mano(w=200):
    """Mano con el índice arriba («¡shhh!»), viewBox 200×320."""
    return V.svg(w, round(w * 1.6), (
        f'<g stroke="{INK}" stroke-width="9" fill="{HUESO}"><rect x="78" y="8" width="46" height="180" rx="23"/>'
        f'<rect x="26" y="150" width="150" height="160" rx="44"/><path d="M60 196 Q70 186 82 196 M60 236 Q70 226 82 236 M60 272 Q70 262 82 272" fill="none" stroke-width="6"/>'
        f'<path d="M124 150 Q150 150 152 178" fill="none" stroke-width="6"/></g><path d="M92 30 V120" stroke="#fff" stroke-width="8"/>'), vb='0 0 200 320')


def shh(w=300):
    """Carita que pide silencio: ojos entrecerrados y el índice sobre los labios (viewBox 300×340)."""
    return V.svg(w, round(w * 340 / 300), (
        f'<g stroke="{INK}" stroke-width="10"><circle cx="150" cy="150" r="124" fill="{HUESO}"/><path d="M150 26 A124 124 0 0 1 150 274Z" fill="url(#vp-k)" stroke="none"/>'
        f'<path d="M82 128 Q104 112 126 128 M174 128 Q196 112 218 128" fill="none"/><ellipse cx="150" cy="210" rx="40" ry="16" fill="{ROJO2}"/>'
        f'<rect x="114" y="262" width="80" height="74" rx="26" fill="{HUESO}"/><rect x="136" y="150" width="30" height="130" rx="15" fill="{HUESO}"/></g>'
        f'<path d="M146 168 V230" stroke="#fff" stroke-width="7"/>'), vb='0 0 300 340')


def periodico(titular, w=620, seed=1, foto=CIAN):
    """Primera plana de un periódico local de cómic (viewBox 620×470)."""
    rnd = random.Random(seed)
    lin = ''.join(f'<rect x="{230 + (j // 7) * 190}" y="{250 + (j % 7) * 26}" width="{rnd.randint(110, 170)}" height="10" fill="{INK}"/>' for j in range(14))
    fs = 72 if len(titular) <= 14 else 56
    return V.svg(w, round(w * 470 / 620), (
        f'<rect x="6" y="6" width="608" height="458" fill="{PAPEL}" stroke="{INK}" stroke-width="9"/>'
        f'<text x="310" y="74" text-anchor="middle" font-family="Anton" font-size="62" fill="{INK}">EL DIARIO</text>'
        f'<path d="M24 92 H596 M24 118 H596" stroke="{INK}" stroke-width="5"/><text x="310" y="112" text-anchor="middle" font-family="Comic Neue" font-weight="700" font-size="18" fill="{INK}">NOTICIAS LOCALES</text>'
        f'<text x="310" y="{150 + fs * .55:.0f}" text-anchor="middle" font-family="Anton" font-size="{fs}" fill="{ROJO}" stroke="{INK}" stroke-width="3" paint-order="stroke">{titular}</text>'
        f'<rect x="30" y="246" width="180" height="186" fill="{foto}" stroke="{INK}" stroke-width="6"/>'
        f'<polygon points="40,420 90,330 140,380 170,340 200,420" fill="{AMA}" stroke="{INK}" stroke-width="5"/>{lin}'), vb='0 0 620 470')


def ciudad(w=1000, h=460, seed=5):
    """Ciudad de noche (edificios de tinta con ventanas)."""
    rnd, out, x = random.Random(seed), '', 0
    while x < w:
        bw, bh = rnd.randint(90, 170), rnd.randint(180, h - 20)
        out += f'<rect x="{x}" y="{h - bh}" width="{bw}" height="{bh + 10}" fill="{INK}" stroke="{GRIS}" stroke-width="6"/>'
        for fy in range(h - bh + 24, h - 20, 44):
            for fx_ in range(x + 16, x + bw - 30, 36):
                if rnd.random() < .45:
                    out += f'<rect x="{fx_}" y="{fy}" width="20" height="24" fill="{(AMA, CIAN)[rnd.randrange(2)]}"/>'
        x += bw + rnd.randint(-10, 14)
    return V.svg(w, h, out, st='overflow:hidden')


def mar_cartuchos(w, h, cel=86, seed=7):
    """Muchos cartuchitos amontonados (rellena w×h)."""
    rnd, out = random.Random(seed), ''
    for fy in range(-20, h, int(cel * .78)):
        for fx_ in range(-20 + (fy // 10) % 40, w, int(cel * .82)):
            out += (f'<div style="position:absolute;left:{fx_ + rnd.randint(-8, 8)}px;top:{fy + rnd.randint(-6, 6)}px;transform:rotate({rnd.randint(-40, 40)}deg)">'
                    f'{cartucho(cel, "E.T.", (AMA, PAPEL, CIAN)[rnd.randrange(3)])}</div>')
    return f'<div style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;overflow:hidden">{out}</div>'


def excavadora(w=560):
    """Cuerpo de la excavadora, mira a la izquierda (viewBox 560×380). El brazo va aparte (brazo()); su pivote es (200,190)."""
    rue = ''.join(f'<circle cx="{x}" cy="336" r="20" fill="{HUESO}" stroke="{INK}" stroke-width="6"/>' for x in (200, 280, 360, 440, 500))
    return V.svg(w, round(w * 380 / 560), (
        f'<g stroke="{INK}" stroke-width="9"><rect x="150" y="296" width="390" height="78" rx="38" fill="{INK}"/>{rue}'
        f'<rect x="170" y="170" width="350" height="126" fill="{AMA}"/><rect x="420" y="170" width="100" height="126" fill="url(#vp-r)" stroke="none"/>'
        f'<rect x="360" y="70" width="140" height="110" fill="{AMA}"/><rect x="380" y="88" width="80" height="64" fill="{CIAN}"/>'
        f'<circle cx="200" cy="190" r="24" fill="{GRIS}"/></g>'), vb='0 0 560 380')


def brazo(w=440):
    """Brazo de la excavadora con su cuchara (viewBox 440×320); pivote en (420,300) = esquina abajo-derecha."""
    return V.svg(w, round(w * 320 / 440), (
        f'<path d="M420 300 L200 50 L70 190" fill="none" stroke="{INK}" stroke-width="58" stroke-linejoin="round"/>'
        f'<path d="M420 300 L200 50 L70 190" fill="none" stroke="{AMA}" stroke-width="36" stroke-linejoin="round"/>'
        f'<polygon points="20,170 120,170 110,250 40,290" fill="{GRIS}" stroke="{INK}" stroke-width="10"/>'
        f'<path d="M40 290 L28 312 M62 278 L52 304 M84 266 L78 292" stroke="{INK}" stroke-width="10"/>'
        f'<circle cx="200" cy="50" r="16" fill="{GRIS}" stroke="{INK}" stroke-width="7"/>'), vb='0 0 440 320')


def camara_cine(w=300):
    """Cámara de cine en tripié (viewBox 300×380); los dos rollos van aparte (rollo())."""
    return V.svg(w, round(w * 380 / 300), (
        f'<g stroke="{INK}" stroke-width="10"><path d="M140 240 L60 370 M140 240 V372 M140 240 L220 370" stroke="{GRIS}" stroke-width="14"/>'
        f'<path d="M140 240 L60 370 M140 240 V372 M140 240 L220 370" fill="none" stroke-width="4"/>'
        f'<rect x="40" y="120" width="200" height="120" rx="8" fill="{INK}"/><rect x="40" y="120" width="200" height="40" fill="{GRIS}"/>'
        f'<polygon points="240,150 296,124 296,232 240,206" fill="{GRIS}"/><circle cx="90" cy="196" r="14" fill="{ROJO}"/></g>'), vb='0 0 300 380')


def rollo(w=120):
    return V.svg(w, w, (f'<circle cx="60" cy="60" r="54" fill="{PAPEL}" stroke="{INK}" stroke-width="9"/>'
                        + ''.join(f'<circle cx="{60 + 26 * __import__("math").cos(j * 2.094):.0f}" cy="{60 + 26 * __import__("math").sin(j * 2.094):.0f}" r="13" fill="{INK}"/>' for j in range(3))
                        + f'<circle cx="60" cy="60" r="8" fill="{GRIS}"/>'), vb='0 0 120 120')


def senor(w=420):
    """El exgerente: señor genérico de frente con lentes, bigote, saco y corbata (viewBox 400×520)."""
    return V.svg(w, round(w * 1.3), (
        f'<g stroke="{INK}" stroke-width="9"><path d="M40 520 Q40 360 110 320 L200 300 L290 320 Q360 360 360 520Z" fill="{CIAN2}"/>'
        f'<path d="M200 300 L290 320 Q360 360 360 520 H250Z" fill="url(#vp-k)" stroke="none"/>'
        f'<polygon points="150,310 200,300 250,310 230,420 170,420" fill="{PAPEL}"/><polygon points="186,320 214,320 222,470 200,500 178,470" fill="{ROJO}"/>'
        f'<rect x="168" y="250" width="64" height="62" fill="{HUESO}"/>'
        f'<ellipse cx="200" cy="170" rx="96" ry="112" fill="{HUESO}"/><path d="M200 58 Q296 64 296 170 Q292 262 200 282Z" fill="url(#vp-k)" stroke="none"/>'
        f'<path d="M104 150 Q100 60 200 56 Q300 60 296 150 Q270 96 200 100 Q130 96 104 150Z" fill="{GRIS}"/>'
        f'<ellipse cx="102" cy="176" rx="16" ry="26" fill="{HUESO}"/><ellipse cx="298" cy="176" rx="16" ry="26" fill="{HUESO}"/>'
        f'<circle cx="160" cy="166" r="30" fill="#fff"/><circle cx="240" cy="166" r="30" fill="#fff"/><path d="M190 166 H210"/></g>'
        f'<circle cx="164" cy="168" r="10" fill="{INK}"/><circle cx="244" cy="168" r="10" fill="{INK}"/>'
        f'<path d="M140 226 Q170 206 200 220 Q230 206 260 226 Q230 236 200 230 Q170 236 140 226Z" fill="{INK}"/>'
        f'<ellipse cx="200" cy="252" rx="26" ry="16" fill="{ROJO2}" stroke="{INK}" stroke-width="7"/>'), vb='0 0 400 520')


def pala(w=160):
    return V.svg(w, round(w * 2.4), (f'<g stroke="{INK}" stroke-width="9"><rect x="70" y="10" width="20" height="250" fill="{HUESO}"/><rect x="50" y="6" width="60" height="22" rx="10" fill="{GRIS}"/>'
                                     f'<path d="M30 250 H130 V320 Q80 380 30 320Z" fill="{GRIS}"/></g>'), vb='0 0 160 384')


def megafono(w=520):
    return V.svg(w, round(w * 300 / 420), (
        f'<g stroke="{INK}" stroke-width="10"><path d="M60 120 H130 L330 30 V270 L130 180 H60Z" fill="{ROJO}"/><path d="M130 120 L330 30 V150 H130Z" fill="url(#vp-w)" stroke="none"/>'
        f'<ellipse cx="330" cy="150" rx="34" ry="120" fill="{HUESO}"/><rect x="24" y="112" width="44" height="76" rx="12" fill="{GRIS}"/>'
        f'<path d="M150 180 L130 256 H178 L196 196" fill="{GRIS}"/></g>'
        f'<g fill="none" stroke="{INK}" stroke-width="12"><path d="M376 90 Q402 150 376 210"/><path d="M398 60 Q440 150 398 240"/></g>'), vb='0 0 420 300')


def bandera(w=260):
    """Bandera a cuadros (la salida)."""
    cu = ''.join(f'<rect x="{40 + c * 40}" y="{20 + r * 40}" width="40" height="40" fill="{INK if (r + c) % 2 else PAPEL}"/>' for r in range(4) for c in range(5))
    return V.svg(w, round(w * 1.4), (f'<rect x="18" y="10" width="20" height="340" fill="{GRIS}" stroke="{INK}" stroke-width="8"/>{cu}'
                                     f'<rect x="40" y="20" width="200" height="160" fill="none" stroke="{INK}" stroke-width="9"/>'), vb='0 0 260 364')


def goma(w=260):
    """Goma de borrar."""
    return V.svg(w, round(w * .5), (f'<g stroke="{INK}" stroke-width="9"><rect x="8" y="14" width="244" height="100" rx="16" fill="{PAPEL}"/>'
                                    f'<rect x="8" y="14" width="120" height="100" rx="16" fill="{ROJO}"/><rect x="100" y="14" width="40" height="100" fill="{CIAN}"/></g>'), vb='0 0 260 130')


def estrella(w=160, color=AMA):
    import math
    pts = ' '.join(f'{100 + math.cos(-1.5708 + j * .6283) * (92 if j % 2 == 0 else 40):.0f},{100 + math.sin(-1.5708 + j * .6283) * (92 if j % 2 == 0 else 40):.0f}' for j in range(10))
    return V.svg(w, w, f'<polygon points="{pts}" fill="{color}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>', vb='0 0 200 200')


def barra(w, color=ROJO, g=26):
    """Tachadura: barra roja con contorno (se anima con fx='barrido')."""
    return f'<div style="width:{w}px;height:{g}px;background:{color};border:7px solid {INK};box-shadow:6px 6px 0 {INK}"></div>'


def aro(w=200, color=ROJO):
    return V.svg(w, w, f'<ellipse cx="{w / 2}" cy="{w / 2}" rx="{w / 2 - 14}" ry="{w / 2 - 20}" fill="none" stroke="{INK}" stroke-width="26"/>'
                       f'<ellipse cx="{w / 2}" cy="{w / 2}" rx="{w / 2 - 14}" ry="{w / 2 - 20}" fill="none" stroke="{color}" stroke-width="13"/>')


def fila(n, w, paso, colores=(AMA, PAPEL, CIAN), etq='E.T.'):
    """Fila de n cartuchitos parados (para las pilas)."""
    return f'<div style="position:relative;width:{paso * n}px;height:{round(w * 1.15)}px">' + ''.join(
        f'<div style="position:absolute;left:{j * paso}px;top:0">{cartucho(w, etq, colores[j % len(colores)])}</div>' for j in range(n)) + '</div>'


def rebobina(w=300):
    return V.svg(w, round(w * .5), f'<g fill="#fff" stroke="{INK}" stroke-width="10"><polygon points="140,10 140,140 10,75"/><polygon points="290,10 290,140 160,75"/></g>', vb='0 0 300 150')


# ───────────────────────────────────────────────────────────── 3D: el cartucho de tinta
MUNDO0 = r"""
const {THREE,scene,tinta,pon,q12,h,c01,T,C}=V3,K=window.__tk,E=window.__E;
const GC=new Map(),MT=new Map(),NEG=new THREE.MeshBasicMaterial({color:C.INK,side:THREE.BackSide});
const bx=(w,a,d)=>{const k=w+'|'+a+'|'+d;if(!GC.has(k))GC.set(k,new THREE.BoxGeometry(w,a,d));return GC.get(k)};
const mt=(c,o)=>{const k=c+JSON.stringify(o);if(!MT.has(k))MT.set(k,tinta(c,o));return MT.get(k)};
/* caja de tinta con contorno = copia más grande por dentro (las aristas no se abren) */
function caja(w,a,d,c,o={}){const m=new THREE.Mesh(bx(w,a,d),mt(c,o));const g=o.g??6;if(g)m.add(new THREE.Mesh(bx(w+2*g,a+2*g,d+2*g),NEG));return m}
const ETQ=[];
function etiqueta(txt,w,a,fondo){const cv=document.createElement('canvas');cv.width=512;cv.height=Math.round(512*a/w);const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;
 const m=new THREE.Mesh(new THREE.PlaneGeometry(w,a),new THREE.MeshBasicMaterial({map:tx}));ETQ.push({cv,tx,txt,fondo,ok:0});return m}
function pinta(){for(const e of ETQ){if(e.ok)continue;const x=e.cv.getContext('2d'),W=e.cv.width,H=e.cv.height;
 x.fillStyle=e.fondo||'#ffd23a';x.fillRect(0,0,W,H);x.fillStyle='#ff3d1f';x.fillRect(0,H*.72,W,H*.14);x.fillStyle='#0d0d12';x.fillRect(0,H*.7,W,8);x.fillRect(0,H*.86,W,8);
 x.fillRect(0,0,W,16);x.fillRect(0,H-16,W,16);x.fillRect(0,0,16,H);x.fillRect(W-16,0,16,H);
 x.font=`400 ${Math.round(H*.5)}px Anton`;x.textAlign='center';x.textBaseline='middle';x.fillText(e.txt,W/2,H*.38);e.tx.needsUpdate=true;e.ok=1}}
/** Cartucho de tinta (~300×420 px a escala 1, centrado): cuerpo gris, estrías, conector dorado y etiqueta al frente. */
function cartucho(etq,fondo){const g=new THREE.Group();
 g.add(caja(300,300,56,C.GRIS,{sombra:C.INK}));
 const pie=caja(220,64,44,C.GRIS,{sombra:C.INK});pie.position.y=-180;g.add(pie);
 const pin=caja(180,24,48,C.AMA,{sombra:C.ROJO2,g:3});pin.position.y=-204;g.add(pin);
 for(let j=0;j<3;j++){const r=caja(270,8,64,C.HUESO,{g:3,sombra:C.GRIS});r.position.y=130-j*20;g.add(r)}
 if(etq){const e=etiqueta(etq,224,168,fondo);e.position.set(0,-14,28.6);g.add(e)}
 return g}
/** El cartucho del gancho: gira en el aire entre el camión y el hoyo; con rb se encoge (rebobinado) de t0+.42 a t0+.75.
 *  tref = segundo en que su giro vale lo mismo que en el cuadro 0 (al final: FIN, para que el bucle empate). */
function gancho3(g,X,t,t0,rb,tref){const q=q12(t);g.visible=t>=t0&&(!rb||t<t0+.75);if(!g.visible)return;
 pon(g,X+650,720,0);g.scale.setScalar(Math.max(.001,rb?K([[t0,.62],[t0+.42,.62],[t0+.75,0,'in']],q):.62));
 g.rotation.set(.3,.5+(q-(tref??t0))*1.1,.55);}
"""


# ───────────────────────────────────────────────────────────── el gancho (cuadro 0; se repite al final para el bucle)
def gancho(i, o, rebobina_=True, tq=None):
    """Plana completa: cielo cian con rayos, camión de volteo vaciando cajas «E.T.» al hoyo del basurero, la mezcladora echando
    concreto y el estallido de la salpicadura. «¡PLOF!» arriba. rebobina_=False: se queda fijo (final); tq = cuándo cae el «¡PLOF!»."""
    tq = i if tq is None else tq
    enc = {'s': [[i + .42, 1], [i + .75, 0, 'in']]} if rebobina_ else None
    dentro = ''.join(el(caja_et(150), x, y, i, o, fx='corte', r=r, tr=enc) for x, y, r in ((480, 1180, 18), (620, 1240, -12), (740, 1170, 30), (540, 1380, -28), (690, 1420, 8)))
    aire = ''.join(el(caja_et(140), x, y, i, o, fx='corte', r=r, tr=enc) for x, y, r in ((440, 640, 24), (380, 800, 52), (520, 880, -20)))
    hoja = (vineta(-60, -60, 1200, 2040, i, o, fondo=CIAN, fx='corte', borde=0, sombra=0,
                   cont=pon(V.rayos(1200, 2040, cx=.5, cy=.42, n=110, seed=5, color=CIAN2, r0=.4, var=.35), 0, 0)
                   + pon(V.semitono(CIAN2, 22, 'arriba', 6, 1200, 460), 0, 0))
            + el(suelo(1080, 920, (420, 940, 480, 880, 900), seed=2, basura=False), 0, 1000, i, o, fx='corte')
            + dentro
            + losa(500, 130, i, 432, 1010, o, d=0)
            + el(V.estallido(700, 400, 18, 2, ((1, '#fff'), (.62, HUESO), (.34, GRIS))), 330, 830, i, o, fx='corte', tr=enc)
            + chorro(684, 930, 110, i - 1, o, d=.01)
            + el(mezcladora(460), 700, 697, i, o, fx='corte', tr=enc)
            + camion_el(-40, 738, 500, i, o, enc=enc, rot=[[i, 30]])
            + aire
            + el(V.manchas(700, 300, 20, 8, GRIS), 240, 760, i, o, fx='corte', tr=enc))
    sobre = ono('¡PLOF!', 80, 330, 300, tq, i + .56 if rebobina_ else o, color='#fff', reg=AMA, fx='corte' if rebobina_ else 'golpe', d=.16, r=-8,
                ox='encoge' if rebobina_ else 'corte', od=.14, vivo=None)
    return hoja, sobre


# ───────────────────────────────────────────────────────────── p01 · 0 – 7.1
def p1():
    V.nueva(P[0]); V.plana(0, 0)
    t = T
    h0, s0 = gancho(0, .75)
    cielo = (pon(V.rayos(1000, 1060, cx=.2, cy=.3, n=50, seed=12, color='#fff', r0=.5), 0, 0) + pon(V.nube(300, 110, 5, 3), 560, 120, vivo='flota')
             + pon(suelo(1000, 360, (420, 1000, 480, 1000, 360), seed=4), 0, 700)
             + pon(camion(300, CIAN2), -150, 541) + pon(volteo(204), -150 + 160 * 300 / 560, 541 + 26 * 300 / 560))
    tr_in = [[.75, -760], [1.05, 0, 'out']]
    cajas = ''
    for j, (fx_, fy_, r) in enumerate(((520, 1010, 14), (660, 1050, -20), (800, 1000, 26), (580, 1150, -8), (740, 1170, 34))):
        t0 = t['cajas'] + j * .14
        cajas += el(caja_et(130), fx_, fy_, t0, fx='corte', r=r,
                    tr={'x': [[t0, 430 - fx_], [t0 + .5, 0, 'lin']], 'y': [[t0, 690 - fy_], [t0 + .5, 0, 'in']], 'r': [[t0, -30 - r], [t0 + .5, 0, 'lin']]})
    hoja = (h0 + vineta(40, 250, 1000, 1060, .75, cont=cielo, fondo=CIAN, fx='corte')
            + camion_el(60, 719, 440, .75, trx=tr_in, rot=[[t['tiran'], 0], [t['tiran'] + .4, 30, 'out']])
            + cajas
            + el(V.estallido(420, 260, 14, 9, ((1, AMA), (.6, '#fff'))), 540, 900, t['cajas'] + .55, fx='pop', d=.15, o=t['cajas'] + 1.3)
            + pie(.75, fondo=INK, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + pon(V.nube(1000, 200, 9, 17, GRIS), 0, 170) + ''.join(
                en(caja_et(150), 30 + j * 190, 60 + (j % 2) * 30, t['basurero'] + j * .08, fx='cae', d=.25, r=(j % 3 - 1) * 10) for j in range(5)))
            + franja(.75))
    sobre = (s0 + tit('UNOS CAMIONES', 70, 300, 92, .78, None, fondo=AMA, fx='izq', r=-3)
             + cart('TIRAN CAJAS', 74, 418, t['tiran'], None, size=52, fondo=PAPEL, r=2)
             + cart('DE VIDEOJUEGOS', 74, 500, t['videojuegos'], None, size=52, fondo=CIAN, r=-1)
             + ono('¡PLAF!', 560, 600, 150, t['cajas'] + .6, None, color=AMA, reg=ROJO, r=6)
             + tit('EN UN BASURERO', 70, 1180, 92, t['basurero'], None, color='#fff', fondo=ROJO, fx='golpe', r=-2))
    # la capa de concreto
    V.plana(1, 0)
    terreno = (pon(V.rayos(1000, 1060, cx=.8, cy=.2, n=50, seed=13, color='#fff', r0=.5), 0, 0)
               + pon(suelo(1000, 560, (380, 1000, 440, 1000, 560), seed=6, basura=False), 0, 500)
               + ''.join(pon(caja_et(130), 450 + (j % 4) * 130, 780 + (j // 4) * 110 + (j % 2) * 20, r=(j * 37) % 60 - 30) for j in range(8)))
    hoja += (vineta(40, 250, 1000, 1060, t['les'] - .3, fondo=CIAN, fx='corte', r=1, cont=terreno)
             + el(f'<div style="transform:scaleX(-1)">{mezcladora(400)}</div>', 40, 487, t['les'] - .3, fx='izq', d=.3, vivo='vibra', amp=.35)
             + chorro(410, 690, 260, t['echan'])
             + losa(600, 150, t['capa'], 438, 900, d=.9)
             + el(V.estallido(520, 300, 14, 21, ((1, '#fff'), (.6, HUESO), (.3, GRIS))), 430, 760, t['concreto'] + .1, fx='pop', d=.15, o=t['concreto'] + 1.2)
             + pie(t['les'] - .3, fondo=GRIS, cont=pon(V.semitono(INK, 20, 'abajo', 5, 1000, 340), 0, 0) + pon(V.nube(420, 160, 6, 14, GRIS), 60, 120) + pon(V.nube(380, 140, 6, 18, HUESO), 540, 150))
             + franja(t['les'] - .3, fondo=GRIS, motivo=PAPEL, trama=INK, r=.6))
    sobre += (tit('LES ECHAN', 70, 300, 100, t['les'], None, color='#fff', fondo=INK, fx='izq', r=-3)
              + tit('UNA CAPA DE CONCRETO', 70, 1180, 78, t['capa'], None, fondo=PAPEL, fx='izq', r=-2)
              + ono('¡PLOF!', 500, 480, 150, t['concreto'] + .1, None, color='#fff', reg=AMA, r=-6))
    mundo = MUNDO0 + r"""
const g=cartucho('E.T.');scene.add(g);
return t=>{pinta();gancho3(g,0,t,0,1);}"""
    return pag(1, hoja, sobre, camara=[cam(0, 0, 0, 1.0), cam(.75, 0, 0, 1.0, d=.01, ease='lin'), pu(t['tiran'], 0, 0, 1.05),
                                       cam(t['cajas'] + .5, 0, 0, 1.0, d=.4, ease='io'), pu(t['basurero'], 0, 0, 1.1),
                                       cam(t['les'] - .32, 1, 0, 1.0, d=.38), pu(t['concreto'] + .1, 1, 0, 1.12)],
               golpes=[(0, 24, .45), (.75, 10, .3), (t['tiran'] + .4, 12, .3), (t['cajas'] + .6, 26, .5), (t['basurero'], 18, .4), (t['concreto'] + .1, 30, .6)],
               impactos=[(.75, '#fff'), (t['cajas'] + .6, AMA), (t['concreto'] + .1, GRIS)], mundo=mundo)


# ───────────────────────────────────────────────────────────── p02 · 7.1 – 14.7
def p2():
    V.nueva(P[1]); V.plana(0, 0)
    t = T
    terreno = (pon(V.rayos(1000, 1060, cx=.5, cy=.55, n=80, seed=21, color=CIAN2, r0=.45), 0, 0)
               + pon(suelo(1000, 480, None, seed=8), 0, 600)
               + pon(f'<div style="width:1000px;height:90px;background:{GRIS};border-top:10px solid {INK};border-bottom:10px solid {INK};'
                     f'background-image:radial-gradient(circle,{HUESO} 0 3px,transparent 4px);background-size:22px 22px"></div>', 0, 520))
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=INK, fx='corte', r=-1, cont=terreno)
            + el(V.estallido(560, 380, 16, 23, ((1, AMA), (.6, '#fff'))), 260, 640, t['juego'] - .05, fx='pop', d=.2, vivo='tiembla')
            + pie(0, fondo=AMA, cont=pon(V.semitono(ROJO, 20, 'abajo', 6, 1000, 340), 0, 0) + ''.join(pon(ico(110, PAPEL), 50 + j * 190, 80 + (j % 2) * 40, r=(j % 3 - 1) * 10) for j in range(5)))
            + franja(0, motivo=AMA))
    sobre = (tit('¿Y QUÉ ESTÁN', 70, 300, 92, t['que'], None, fondo=PAPEL, fx='izq', r=-3)
             + tit('ENTERRANDO?', 70, 414, 100, t['enterrando'], None, color='#fff', fondo=ROJO, fx='golpe', r=-2)
             + ono('?', 760, 300, 300, t['enterrando'] + .25, None, color=AMA, reg=ROJO, r=10, vivo='vibra', amp=.4)
             + cart('UN JUEGO…', 74, 1180, t['juego'], t['hicieron'], size=56, fondo=AMA, r=-2)
             + cart('QUE HICIERON EN…', 74, 1180, t['hicieron'], None, size=56, fondo=PAPEL, r=1.5))
    # solamente 5 semanas
    V.plana(1, 0)
    cx_, cy_, cw = 220, 560, 600
    s_ = cw / 380
    tachas = ''.join(el(barra(round(330 * s_)), cx_ + 22 * s_, cy_ + (171 + 50 * r) * s_ - 20, t['semanas'] + .1 + r * .26, fx='barrido', d=.14, r=-2 + r) for r in range(5))
    hoja += (vineta(40, 250, 1000, 1060, t['solamente'] - .3, fondo=AMA, fx='corte', r=1, cont=pon(V.rayos(1000, 1060, cy=.6, n=70, seed=22, color=ROJO, r0=.5), 0, 0))
             + el(calendario('', cw, color=CIAN2), cx_, cy_, t['solamente'] - .2, fx='cae', d=.3, r=-1.5)
             + tachas
             + pie(t['solamente'] - .3, fondo=INK, cont=pon(V.semitono(CIAN2, 20, 'izq', 6, 1000, 340), 0, 0) + ''.join(pon(calendario('', 140), 40 + j * 190, 70 + (j % 2) * 24, r=(j % 3 - 1) * 8) for j in range(5)))
             + franja(t['solamente'] - .3, fondo=CIAN2, motivo=AMA, trama=INK, r=-.6))
    sobre += (cart('SOLAMENTE', 74, 300, t['solamente'], None, size=60, fondo=PAPEL, r=-2)
              + ono('5', 560, 300, 300, t['cinco'], None, color=ROJO, reg=AMA, r=6)
              + tit('SEMANAS', 300, 600, 100, t['semanas'], None, color='#fff', fondo=INK, fx='golpe', r=-2))
    # era el juego de E.T.
    V.plana(1, 1)
    hoja += (vineta(40, 250, 1000, 1060, t['era'] - .3, fondo=ROJO, fx='corte', r=-1, cont=pon(V.rayos(1000, 1060, cy=.5, n=90, seed=23, r0=.42, var=.35), 0, 0) + pon(V.semitono(INK, 22, 'abajo', 7, 1000, 500), 0, 560))
             + el(V.estallido(980, 900, 20, 24, ((1, AMA), (.66, '#fff'))), 50, 330, t['et'] - .03, fx='pop', d=.2, vivo='tiembla', amp=1.5)
             + pie(t['era'] - .3, fondo=AMA, cont=pon(V.semitono(ROJO, 20, 'abajo', 5, 1000, 340), 0, 0) + ''.join(pon(cartucho(110, 'E.T.', PAPEL), 40 + j * 160, 70 + (j % 2) * 30, r=(j % 3 - 1) * 10) for j in range(6)))
             + franja(t['era'] - .3, motivo=AMA))
    sobre += (cart('ERA EL JUEGO DE…', 74, 300, t['era'], None, size=56, fondo=PAPEL, r=-2)
              + ono('E.T.', 90, 1020, 250, t['et'], None, color=AMA, reg=CIAN, r=-6))
    mundo = MUNDO0 + r"""
const a=cartucho('?','#fffaf0');scene.add(a);const b=cartucho('E.T.');scene.add(b);
return t=>{pinta();const q=q12(t);
 a.visible=t>=T.juego-.1&&t<T.solamente+.2;
 if(a.visible){pon(a,540,K([[T.juego-.1,1350],[T.juego+.3,840,'back']],q),0);a.scale.setScalar(1.0);a.rotation.set(.12,K([[T.juego-.1,-.9],[T.juego+.4,.35,'out'],[T.solamente+.2,.9,'lin']],q),(h(q*6)-.5)*.06);}
 b.visible=t>=T.era-.2;
 if(b.visible){pon(b,1300+540,2200+K([[T.era-.2,-500],[T.era+.2,780,'bote']],q),0);b.scale.setScalar(K([[T.era-.2,1.05],[T.et-.05,1.05],[T.et+.15,1.3,'back']],q));
  b.rotation.set(.14,K([[T.era-.2,-.6],[T.et-.05,.2],[T.et+.3,6.48,'out'],[14.8,6.8,'lin']],q),-.08);}
}"""
    return pag(2, hoja, sobre, camara=[cam(0, 0, 0, 1.0), pu(t['enterrando'], 0, 0, 1.08), pu(t['juego'] + .1, 0, 0, 1.12, dy=-60),
                                       cam(t['hicieron'] + .2, 0, 0, 1.0, d=.4, ease='io'),
                                       cam(t['solamente'] - .32, 1, 0, 1.0, d=.38), pu(t['cinco'], 1, 0, 1.12), cam(t['semanas'] + .4, 1, 0, 1.0, d=.4, ease='io'),
                                       cam(t['era'] - .32, 1, 1, 1.0, d=.38), pu(t['et'], 1, 1, 1.14)],
               golpes=[(t['enterrando'], 16, .4), (t['juego'] + .1, 26, .5), (t['cinco'], 30, .6), (t['semanas'], 14, .3), (t['era'] + .2, 16, .35), (t['et'], 36, .7)],
               impactos=[(t['juego'] + .1, AMA), (t['cinco'], ROJO), (t['et'], AMA)], mundo=mundo)


# ───────────────────────────────────────────────────────────── p03 · 14.7 – 22.3
CASA = (240, 1220)     # x, y del piso de la casita


def p3():
    V.nueva(P[2]); V.plana(0, 0)
    t = T
    nieve = pon(V.manchas(1000, 1060, 60, 31, '#fff', 12), 0, 0)
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=CIAN2, fx='corte', r=-1, cont=pon(V.semitono(INK, 22, 'arriba', 6, 1000, 400), 0, 0) + nieve
                   + pon(f'<div style="width:1000px;height:150px;background:#fff;border-top:10px solid {INK}"></div>', 0, 910))
            + el(reloj(320), 90, 440, t['tenia'], fx='pop', d=.2, vivo='vibra', amp=.3)
            + manecilla(90 + 160, 440 + 112 * 1.6, 92, 14, t['tenia'], 1, t['para'] + .9)
            + manecilla(90 + 160, 440 + 112 * 1.6, 70, 18, t['tenia'], 6, t['para'] + .9)
            + el(regalo(300), 120, 880, t['salir'], fx='cae', d=.3, r=-5)
            + el(arbolito(400), 560, 600, t['navidad'], fx='pop', d=.25)
            + pie(0, fondo=ROJO, cont=pon(V.semitono(INK, 20, 'abajo', 5, 1000, 340), 0, 0) + ''.join(pon(regalo(140), 40 + j * 190, 90 + (j % 2) * 30, r=(j % 3 - 1) * 8) for j in range(5)))
            + franja(0, motivo=PAPEL))
    sobre = (tit('TENÍA QUE SALIR', 70, 300, 92, t['tenia'], None, color='#fff', fondo=INK, fx='izq', r=-3)
             + ono('¡TIC TAC!', 440, 440, 110, t['salir'] + .1, None, color=AMA, reg=ROJO, r=8, vivo='vibra', amp=.4)
             + tit('PARA NAVIDAD', 70, 1180, 100, t['navidad'], None, color='#fff', fondo=ROJO, fx='golpe', r=-3))
    # 5 semanas = una casa en un fin de semana
    V.plana(1, 0)
    x0, y0 = CASA
    ts = [t['construir'], t['construir'] + .25, t['casa'], t['casa'] + .3, t['fin'] - .05, t['semana'] + .1]
    hoja += (vineta(40, 250, 1000, 1060, t['hacerlo'] - .3, fondo=CIAN, fx='corte', r=1, cont=pon(V.rayos(1000, 1060, cx=.85, cy=.2, n=60, seed=31, color='#fff', r0=.45), 0, 0)
                    + pon(f'<div style="width:1000px;height:110px;background:{AMA};border-top:10px solid {INK}"></div>', 0, 950))
             + el(f'<div style="width:150px;height:150px;border-radius:50%;background:{AMA};border:10px solid {INK}"></div>', 820, 300, t['hacerlo'] - .3, fx='corte', vivo='late')
             + casa(x0, y0, ts)
             + el(calendario('SÁB', 200, color=ROJO), 60, 560, t['fin'], fx='cae', d=.25, r=-8)
             + el(calendario('DOM', 200, color=ROJO), 740, 620, t['semana'], fx='cae', d=.25, r=7)
             + pie(t['hacerlo'] - .3, fondo=INK, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + ''.join(
                 pon(f'<div style="width:150px;height:70px;background:{(ROJO, HUESO, GRIS)[j % 3]};border:8px solid {PAPEL}"></div>', 40 + j * 160, 120 + (j % 2) * 40, r=(j % 3 - 1) * 9) for j in range(6)))
             + franja(t['hacerlo'] - .3, fondo=CIAN2, motivo=PAPEL, trama=INK, r=-.6))
    sobre += (cart('HACERLO EN', 74, 300, t['hacerlo'], t['como'], size=56, fondo=PAPEL, r=-2)
              + ono('5 SEMANAS', 70, 390, 150, t['cinco2'], t['como'], color=ROJO, reg=AMA, r=-4, ox='izq', od=.15)
              + cart('ES COMO…', 74, 300, t['como'], None, size=56, fondo=AMA, r=-2)
              + tit('CONSTRUIR UNA CASA', 70, 400, 80, t['construir'], None, color='#fff', fondo=INK, fx='izq', r=-2)
              + ono('¡TOC TOC!', 600, 520, 100, t['construir'] + .15, t['fin'], color=AMA, reg=ROJO, r=6, vivo='vibra', amp=.4)
              + tit('EN UN FIN DE SEMANA', 70, 1180, 84, t['fin'], None, color='#fff', fondo=ROJO, fx='golpe', r=-2))
    return pag(3, hoja, sobre, camara=[cam(0, 0, 0, 1.0), pu(t['salir'] + .1, 0, 0, 1.06), pu(t['navidad'], 0, 0, 1.12), cam(t['navidad'] + .5, 0, 0, 1.0, d=.4, ease='io'),
                                       cam(t['hacerlo'] - .32, 1, 0, 1.0, d=.38), pu(t['cinco2'], 1, 0, 1.08), cam(t['como'], 1, 0, 1.0, d=.4, ease='io'),
                                       pu(t['casa'], 1, 0, 1.06), pu(t['fin'], 1, 0, 1.12)],
               golpes=[(t['tenia'], 12, .3), (t['salir'] + .3, 14, .3), (t['navidad'], 26, .5), (t['cinco2'], 22, .45), (t['construir'] + .3, 12, .3),
                       (t['casa'] + .3, 18, .4), (t['fin'], 24, .5), (t['semana'] + .25, 14, .3)],
               impactos=[(t['navidad'], ROJO), (t['fin'], AMA)])


# ───────────────────────────────────────────────────────────── p04 · 22.3 – 33.1
def p4():
    V.nueva(P[3]); V.plana(0, 0)
    t = T
    x0, y0 = CASA
    pr, nt = t['prisa'], t['nota']
    caida = [nt + .5, nt + .2, nt, nt + .35, nt + .1, nt + .25]
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=CIAN, fx='corte', r=-1, cont=pon(V.rayos(1000, 1060, cx=.5, cy=.6, n=60, seed=41, color='#fff', r0=.45), 0, 0)
                   + pon(f'<div style="width:1000px;height:110px;background:{AMA};border-top:10px solid {INK}"></div>', 0, 950))
            + casa(x0, y0, [-1] * 6, caida=caida, tilt=[[pr, 0], [pr + .15, 3], [pr + .3, -3], [pr + .45, 2], [pr + .6, 0]])
            + el(V.nube(620, 220, 7, 43, HUESO), 220, 1010, nt + .45, fx='pop', d=.2, vivo='tiembla', amp=2)
            + ''.join(el(pedazo(70, 60 + j, (ROJO, HUESO, GRIS, CIAN)[j % 4]), 330 + j * 70, 1000, nt + .05 + j * .04, P[4], fx='corte', r=j * 50,
                         tr={'y': [[nt + .05 + j * .04, 0], [nt + .4 + j * .04, -420 - (j % 3) * 90, 'out'], [nt + .9 + j * .04, 180, 'in']],
                             'x': [[nt + .05 + j * .04, 0], [nt + .9 + j * .04, (j - 3.5) * 90, 'lin']], 'r': [[nt, 0], [nt + 1, (-1) ** j * 300, 'lin']]}) for j in range(8))
            + pie(0, fondo=INK, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + ''.join(
                en(f'<div style="width:150px;height:60px;background:{(ROJO, HUESO, GRIS)[j % 3]};border:8px solid {PAPEL}"></div>', 40 + j * 160, 130 + (j % 2) * 40, nt + .3 + j * .06, fx='cae', d=.25, r=(j % 3 - 1) * 25) for j in range(6)))
            + franja(0, motivo=ROJO))
    sobre = (tit('Y CLARO…', 70, 300, 100, t['claro'], None, fondo=PAPEL, fx='golpe', r=-3)
             + tit('LA PRISA', 70, 420, 100, pr, None, color='#fff', fondo=ROJO, fx='izq', r=-2)
             + ono('¡CRAC!', 400, 600, 150, nt, None, color=AMA, reg=ROJO, r=8)
             + tit('SE NOTA', 70, 1180, 110, nt, None, color='#fff', fondo=INK, fx='golpe', r=-3))
    # 5 millones fabricados vs 1.5 millones vendidos
    V.plana(0, 1)
    gr = ''
    for r_ in range(8):
        t0 = t['fabricaron'] + .25 + r_ * .23
        gr += el(fila(5, 76, 82), 90 + (r_ % 2) * 10, 1180 - r_ * 80, t0, fx='cae', d=.25)
    ch = (el(fila(5, 70, 76), 610, 1186, t['millon'], fx='cae', d=.25) + el(fila(5, 70, 76), 618, 1106, t['millon'] + .3, fx='cae', d=.25)
          + el(fila(2, 70, 76), 610, 1026, t['medio'], fx='cae', d=.25))
    hoja += (vineta(40, 250, 1000, 1060, t['fabricaron'] - .3, fondo=PAPEL, fx='corte', r=1, cont=pon(V.semitono(CIAN, 22, 'abajo', 7, 1000, 520), 0, 540)
                    + pon(f'<div style="width:1000px;height:60px;background:{GRIS};border-top:10px solid {INK}"></div>', 0, 1010))
             + gr + ch
             + el(calendario('DICIEMBRE', 300, color=CIAN2, marca=24), 650, 440, t['diciembre'], t['millon'] - .2, fx='cae', d=.3, r=5, ox='der', od=.2)
             + pie(t['fabricaron'] - .3, fondo=AMA, cont=pon(V.semitono(ROJO, 20, 'abajo', 5, 1000, 340), 0, 0) + ''.join(pon(ico(100, PAPEL), 40 + j * 140, 80 + (j % 2) * 40, r=(j % 3 - 1) * 12) for j in range(7)))
             + franja(t['fabricaron'] - .3, fondo=CIAN2, motivo=AMA, trama=INK, r=.6))
    sobre += (tit('FABRICARON', 70, 300, 84, t['fabricaron'], None, color='#fff', fondo=INK, fx='izq', r=-3)
              + ono('5', 80, 400, 230, t['cinco3'], None, color=ROJO, reg=AMA, r=-5)
              + ono('MILLONES', 210, 470, 110, t['millones'], None, color=AMA, reg=ROJO, r=-3)
              + cart('DE CARTUCHOS', 560, 600, t['cartuchos'], t['pero'], size=48, fondo=PAPEL, r=2, ox='der', od=.15)
              + tit('PERO…', 600, 300, 96, t['pero'], t['vendieron'], color='#fff', fondo=ROJO, fx='golpe', r=-3)
              + tit('VENDIERON', 580, 300, 84, t['vendieron'], None, color='#fff', fondo=CIAN2, fx='der', r=2)
              + cart('SOLAMENTE', 650, 430, t['solamente3'], None, size=50, fondo=PAPEL, r=-2)
              + ono('1.5', 640, 620, 210, t['un'], None, color=CIAN, reg=ROJO, r=4)
              + ono('MILLONES', 600, 840, 100, t['millon'], None, color=AMA, reg=ROJO, r=-3))
    return pag(4, hoja, sobre, camara=[cam(0, 0, 0, 1.0), pu(pr, 0, 0, 1.06), pu(nt, 0, 0, 1.14), cam(nt + .6, 0, 0, 1.0, d=.5, ease='io'),
                                       cam(t['fabricaron'] - .32, 0, 1, 1.0, d=.38), pu(t['cinco3'], 0, 1, 1.1), pu(t['millones'], 0, 1, 1.16),
                                       cam(t['cartuchos'], 0, 1, 1.0, d=.5, ease='io'), pu(t['pero'], 0, 1, 1.06, dx=0), cam(t['diciembre'] + .3, 0, 1, 1.0, d=.4, ease='io'),
                                       pu(t['un'], 0, 1, 1.1, dx=0), cam(t['medio'] + .3, 0, 1, 1.0, d=.5, ease='io')],
               golpes=[(t['claro'], 12, .3), (pr, 14, .3), (nt, 36, .8), (t['cinco3'], 26, .5), (t['millones'], 32, .6), (t['pero'], 18, .4),
                       (t['diciembre'] + .25, 14, .3), (t['un'], 26, .5), (t['medio'] + .2, 12, .3)],
               impactos=[(nt, INK), (t['millones'], AMA), (t['pero'], ROJO), (t['un'], CIAN)])


# ───────────────────────────────────────────────────────────── p05 · 33.1 – 42.75
def p5():
    V.nueva(P[4]); V.plana(0, 0)
    t = T
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=ROJO, fx='corte', r=-1, cont=pon(V.rayos(1000, 1060, cy=.5, n=90, seed=51, r0=.42, var=.35), 0, 0) + pon(V.semitono(INK, 22, 'abajo', 7, 1000, 520), 0, 540))
            + el(V.estallido(980, 760, 20, 53, ((1, AMA), (.66, '#fff'))), 50, 480, t['atari'] - .03, fx='pop', d=.2, vivo='tiembla', amp=1.5)
            + el(consola(680), 160, 700, t['atari'], fx='cae', d=.3, r=-2)
            + el(cartucho(150), 452, 560, 35.9, fx='corte', o=37.4, tr={'y': [[35.9, -500], [36.25, 0, 'in']]})
            + el(palanca(190), 50, 960, 35.4, fx='pop', d=.2, r=8, tr={'r': [[35.7, 0], [35.85, -14], [36.0, 10], [36.15, -8], [36.3, 0]]}, org='50% 100%')
            + pie(0, fondo=INK, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + ''.join(
                pon(palanca(110) if j % 2 else cartucho(110, 'E.T.', PAPEL), 60 + j * 160, 50 + (j % 2) * 20, r=(j % 3 - 1) * 8) for j in range(6)))
            + franja(0, motivo=AMA))
    sobre = (cart('ESTO ES…', 74, 300, t['esto'], None, size=56, fondo=PAPEL, r=-2)
             + ono('ATARI', 70, 380, 230, t['atari'], None, color='#fff', reg=AMA, r=-5)
             + ono('1983', 520, 1040, 220, t['y1983'], None, color=AMA, reg=CIAN, r=5))
    # lo que sobra en una bodega lo trituran
    V.plana(1, 0)
    est = ''
    for f_ in range(3):
        est += pon(f'<div style="width:470px;height:22px;background:{GRIS};border:7px solid {INK}"></div>', 20, 410 + f_ * 220)
        est += ''.join(pon(caja_et(130), 30 + c_ * 140, 410 + f_ * 220 - 116, r=(f_ + c_) % 3 * 3 - 3) for c_ in range(3))
    hoja += (vineta(40, 250, 1000, 1060, t['sobra'] - .5, fondo=CIAN2, fx='corte', r=1, cont=pon(V.semitono(INK, 22, 'abajo', 6, 1000, 500), 0, 560) + est)
             + el(trituradora(400), 580, 560, t['trituran'] - .15, fx='der', d=.25, vivo='vibra', amp=.5)
             + ''.join(el(caja_et(120), 720, 560, t['trituran'] + .1 + j * .22, t['trituran'] + .45 + j * .22, fx='corte', r=(j % 2) * 30 - 15,
                          tr={'y': [[t['trituran'] + .1 + j * .22, -420], [t['trituran'] + .45 + j * .22, 0, 'in']]}) for j in range(3))
             + ''.join(el(pedazo(56, j, (GRIS, AMA, ROJO, HUESO)[j % 4]), 700 + (j % 5) * 30, 1020, t['trituran'] + .5 + j * .09, fx='corte', r=j * 40,
                          tr={'y': [[t['trituran'] + .5 + j * .09, 0], [t['trituran'] + 1.1 + j * .09, 260, 'in']], 'x': [[t['trituran'] + .5 + j * .09, 0], [t['trituran'] + 1.1 + j * .09, (j % 3 - 1) * 70, 'out']]}) for j in range(12))
             + pie(t['sobra'] - .5, fondo=GRIS, cont=pon(V.semitono(INK, 20, 'abajo', 5, 1000, 340), 0, 0) + ''.join(pon(pedazo(80, 20 + j, (AMA, ROJO, HUESO)[j % 3]), 30 + j * 90, 100 + (j % 3) * 50) for j in range(11)))
             + franja(t['sobra'] - .5, fondo=ROJO2, motivo=PAPEL, trama=INK, r=-.6))
    sobre += (tit('LO QUE SOBRA', 70, 300, 100, t['sobra'], None, color='#fff', fondo=INK, fx='izq', r=-3)
              + cart('EN UNA BODEGA', 74, 420, t['bodega'], None, size=52, fondo=AMA, r=2)
              + ono('¡CRUNCH!', 470, 440, 120, t['trituran'] + .45, None, color=AMA, reg=ROJO, r=-6, vivo='vibra', amp=.5)
              + tit('LO TRITURAN', 70, 1180, 92, t['trituran'], None, color='#fff', fondo=ROJO, fx='golpe', r=-2))
    # y lo entierran en Nuevo México
    V.plana(1, 1)
    hoja += (vineta(40, 250, 1000, 1060, t['y2'] - .25, fondo=AMA, fx='corte', r=-1, cont=pon(V.rayos(1000, 1060, cx=.75, cy=.25, n=70, seed=55, color=ROJO, r0=.4), 0, 0)
                    + pon(f'<div style="width:220px;height:220px;border-radius:50%;background:#fff;border:12px solid {INK}"></div>', 640, 160)
                    + pon(mesas(1000, 300), 0, 480) + pon(suelo(1000, 290, (300, 700, 360, 640, 290), seed=57, basura=False), 0, 770))
             + ''.join(el(pedazo(60, 30 + j, (GRIS, AMA, ROJO, HUESO)[j % 4]), 420 + (j % 4) * 50, 1000, t['entierran'] + j * .1, t['entierran'] + .5 + j * .1, fx='corte', r=j * 33,
                          tr={'y': [[t['entierran'] + j * .1, -520], [t['entierran'] + .5 + j * .1, 40, 'in']]}) for j in range(8))
             + el(pon(f'<div style="width:340px;height:60px;background:{AMA};border:9px solid {INK};border-radius:50% 50% 0 0"></div>', 0, 0), 370, 990, t['entierran'] + 1.1, fx='abajo', d=.2)
             + el(cartel(360), 80, 470, t['nuevo'], fx='cae', d=.3, r=-5)
             + pie(t['y2'] - .25, fondo=ROJO, cont=pon(V.semitono(INK, 20, 'abajo', 5, 1000, 340), 0, 0) + pon(mesas(1000, 260), 0, 80))
             + franja(t['y2'] - .25, motivo=AMA))
    sobre += (tit('Y LO ENTIERRAN', 70, 300, 100, t['entierran'], None, color='#fff', fondo=INK, fx='izq', r=-3)
              + tit('EN NUEVO MÉXICO', 70, 1180, 92, t['nuevo'], None, color='#fff', fondo=CIAN2, fx='golpe', r=-2))
    return pag(5, hoja, sobre, camara=[cam(0, 0, 0, 1.0), pu(t['atari'], 0, 0, 1.14), pu(t['y1983'], 0, 0, 1.08), cam(t['y1983'] + .6, 0, 0, 1.0, d=.5, ease='io'),
                                       cam(t['sobra'] - .52, 1, 0, 1.0, d=.38), pu(t['trituran'], 1, 0, 1.08), cam(t['trituran'] + 1.0, 1, 0, 1.0, d=.4, ease='io'),
                                       cam(t['y2'] - .27, 1, 1, 1.0, d=.38), pu(t['entierran'] + .5, 1, 1, 1.06), pu(t['mexico'], 1, 1, 1.12)],
               golpes=[(t['atari'], 36, .7), (t['y1983'], 30, .6), (36.25, 14, .3), (t['bodega'], 10, .3), (t['trituran'] + .45, 24, .9),
                       (t['entierran'] + .6, 16, .4), (t['nuevo'] + .25, 20, .4), (t['mexico'], 18, .4)],
               impactos=[(t['atari'], AMA), (t['y1983'], CIAN), (t['trituran'] + .45, ROJO)])


# ───────────────────────────────────────────────────────────── p06 · 42.75 – 47.4
def p6():
    V.nueva(P[5]); V.plana(0, 0)
    t = T
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=AMA, fx='corte', r=1, cont=pon(V.rayos(1000, 1060, cx=.6, cy=.3, n=60, seed=61, color='#fff', r0=.45), 0, 0)
                   + pon(mesas(1000, 260), 0, 380) + pon(suelo(1000, 420, (240, 760, 300, 700, 420), seed=63), 0, 640))
            + el(f'<div style="transform:scaleX(-1)">{mezcladora(380)}</div>', 40, 646 + 250 - 316 * 380 / 480, t['echas'] - .35, fx='izq', d=.3, vivo='vibra', amp=.35)
            + chorro(40 + 380 - 12, 646 + 250 - 316 * 380 / 480 + 250 * 380 / 480 - 8, 120, t['echas'])
            + losa(520, 130, t['concreto2'], 280, 888, d=.6)
            + el(shh(240), 640, 540, t['entera'] - .1, fx='pop', d=.25, r=6)
            + pie(0, fondo=GRIS, cont=pon(V.semitono(INK, 20, 'abajo', 5, 1000, 340), 0, 0) + pon(losa(900, 120, -1, 40, 110, d=0), 0, 0))
            + franja(0, fondo=GRIS, motivo=PAPEL, trama=INK))
    sobre = (globo('FÁCIL, ¿NO?', 70, 320, t['facil'], t['nadie'], size=90, cola='der', r=-3)
             + tit('LE ECHAS CONCRETO', 70, 1180, 84, t['echas'], None, color='#fff', fondo=INK, fx='izq', r=-2)
             + cart('Y NADIE SE ENTERA', 74, 320, t['nadie'], None, size=56, fondo=PAPEL, r=-2)
             + ono('¡SHHH!', 120, 480, 180, t['entera'], None, color=CIAN, reg=ROJO, r=-8))
    V.plana(0, 0)
    fijo = (el(f'<div style="position:absolute;inset:0;background:{INK}"></div>{V.rayos(1080, 1920, cy=.42, n=120, seed=21, color=ROJO, r0=.5, var=.4)}', 0, 0, t['pues'] - .03, None, fx='corte', w=1080, h=1920)
            + V.ono('PUES', 110, 500, 330, t['pues'], None, color='#fff', reg=CIAN, r=-6, d=.14)
            + V.ono('NO.', 90, 800, 560, t['no2'], None, color=ROJO, reg=AMA, r=-4, d=.14, vivo='vibra', amp=.4))
    return pag(6, hoja, sobre, fijo, camara=[cam(0, 0, 0, 1.0), pu(t['facil'], 0, 0, 1.06), cam(t['echas'], 0, 0, 1.0, d=.4, ease='io'),
                                             pu(t['concreto2'] + .2, 0, 0, 1.08), pu(t['entera'], 0, 0, 1.14)],
               golpes=[(t['facil'], 12, .3), (t['concreto2'] + .3, 22, .5), (t['entera'], 20, .45), (t['pues'], 20, .3), (t['no2'], 40, .5)],
               impactos=[(t['concreto2'] + .3, GRIS), (t['pues'] - .03, '#fff')])


# ───────────────────────────────────────────────────────────── p07 · 47.4 – 56.9
def p7():
    V.nueva(P[6]); V.plana(0, 0)
    t = T
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=ROJO, fx='corte', r=-1, cont=pon(V.rayos(1000, 1060, cy=.55, n=80, seed=71, r0=.45), 0, 0) + pon(V.semitono(INK, 22, 'abajo', 7, 1000, 520), 0, 540))
            + el(periodico('¡ENTIERRAN JUEGOS!', 560, 4, AMA), 420, 420, t['local'], fx='abanico', d=.3, r=8)
            + el(periodico('¡ENTIERRAN JUEGOS!', 760, 3, CIAN), 120, 470, t['periodico'], fx='cae', d=.3, r=-4)
            + el(f'<div style="width:470px;height:120px;border:14px solid {ROJO};font:400 80px/92px Anton;color:{ROJO};text-align:center;background:{PAPEL};box-shadow:10px 10px 0 {INK}">LO PUBLICA</div>',
                 380, 1010, t['publica'], fx='golpe', d=.18, r=-10)
            + pie(0, fondo=PAPEL, cont=pon(V.semitono(GRIS, 20, 'abajo', 5, 1000, 340), 0, 0) + ''.join(pon(periodico('¡E.T.!', 260, 9 + j), 20 + j * 250, 80 + (j % 2) * 30, r=(j % 3 - 1) * 7) for j in range(4)))
            + franja(0, motivo=PAPEL))
    sobre = tit('EL PERIÓDICO LOCAL', 70, 300, 84, t['periodico'], None, color='#fff', fondo=INK, fx='izq', r=-3)
    # con los años, leyenda urbana
    V.plana(1, 0)
    hojas = ''.join(en(calendario('', 150, color=(ROJO, CIAN2, AMA)[j % 3]), 1020, 80 + j * 110, t['anos'] + j * .15, t['anos'] + 1.6 + j * .15, fx='corte', r=j * 20,
                       tr={'x': [[t['anos'] + j * .15, 0], [t['anos'] + 1.6 + j * .15, -1300, 'lin']], 'r': [[t['anos'] + j * .15, 0], [t['anos'] + 1.6 + j * .15, -200, 'lin']]}) for j in range(6))
    hoja += (vineta(40, 250, 1000, 1060, t['con'] - .3, fondo=INK, fx='corte', r=1, cont=pon(V.semitono(CIAN2, 22, 'arriba', 6, 1000, 500), 0, 0)
                    + pon(f'<div style="width:170px;height:170px;border-radius:50%;background:{AMA};border:10px solid {GRIS}"></div>', 760, 70) + pon(ciudad(1000, 440), 0, 620) + hojas)
             + el(cartucho(260, '?', PAPEL), 560, 500, t['leyenda'] - .1, fx='pop', d=.25, r=8, vivo='flota', amp=2)
             + pie(t['con'] - .3, fondo=INK, cont=pon(ciudad(1000, 340, 9), 0, 0))
             + franja(t['con'] - .3, fondo=CIAN2, motivo=PAPEL, trama=INK, r=-.6))
    sobre += (cart('CON LOS AÑOS…', 74, 300, t['con'], None, size=56, fondo=PAPEL, r=-2)
              + cart('SE VUELVE UNA', 74, 400, t['vuelve'], None, size=50, fondo=AMA, r=1.5)
              + ono('LEYENDA', 70, 840, 190, t['leyenda'], None, color=AMA, reg=CIAN, r=-5)
              + ono('URBANA', 220, 1040, 170, t['urbana'], None, color='#fff', reg=ROJO, r=-3))
    # dicen que hay millones bajo tierra
    V.plana(1, 1)
    corte = (pon(suelo(1000, 1060, None, seed=73), 0, 0) + pon(f'<div style="width:1000px;height:14px;background:{INK}"></div>', 0, 330)
             + pon(f'<div style="width:1000px;height:140px;background:{CIAN};border-bottom:10px solid {INK}"></div>', 0, 0))
    hoja += (vineta(40, 250, 1000, 1060, t['dicen'] - .3, fondo=AMA, fx='corte', r=-1, cont=corte)
             + el(f'<div style="width:1000px;height:640px;border-top:10px solid {INK}">{mar_cartuchos(1000, 640)}</div>', 40, 670, t['millones2'], fx='barridov', d=.4)
             + pie(t['dicen'] - .3, fondo=INK, cont=pon(mar_cartuchos(1000, 340, 80, 9), 0, 0))
             + franja(t['dicen'] - .3, motivo=AMA))
    sobre += (globo('DICEN QUE…', 70, 330, t['dicen'], None, size=80, cola='izq', r=-3)
              + ono('MILLONES', 70, 470, 170, t['millones2'], None, color=AMA, reg=ROJO, r=-4)
              + cart('DE COPIAS DE E.T.', 74, 700, t['copias'], None, size=52, fondo=PAPEL, r=2)
              + tit('BAJO TIERRA', 70, 1180, 100, t['bajo'], None, color='#fff', fondo=INK, fx='golpe', r=-3)
              + ono('?', 760, 330, 330, t['tierra'], None, color=ROJO, reg=AMA, r=12, vivo='vibra', amp=.4))
    return pag(7, hoja, sobre, camara=[cam(0, 0, 0, 1.0), pu(t['periodico'] + .2, 0, 0, 1.06), pu(t['publica'], 0, 0, 1.12), cam(t['publica'] + .5, 0, 0, 1.0, d=.5, ease='io'),
                                       cam(t['con'] - .32, 1, 0, 1.0, d=.38), pu(t['leyenda'], 1, 0, 1.08), pu(t['urbana'], 1, 0, 1.12),
                                       cam(t['dicen'] - .32, 1, 1, 1.0, d=.38), pu(t['millones2'], 1, 1, 1.1), cam(t['copias'], 1, 1, 1.0, d=.4, ease='io'), pu(t['tierra'], 1, 1, 1.12)],
               golpes=[(t['periodico'] + .2, 16, .4), (t['local'] + .2, 10, .3), (t['publica'], 30, .6), (t['leyenda'], 22, .45), (t['urbana'], 18, .4),
                       (t['millones2'], 28, .55), (t['bajo'], 16, .35), (t['tierra'], 26, .5)],
               impactos=[(t['publica'], ROJO), (t['leyenda'], CIAN), (t['millones2'], AMA)])


# ───────────────────────────────────────────────────────────── p08 · 56.9 – 62.45
def p8():
    V.nueva(P[7]); V.plana(0, 0)
    t = T
    ex, ey, ew = 470, 600, 540
    s = ew / 560
    ax, ay = ex + 200 * s - 420 * s * 440 / 440, ey + 190 * s - 300 * s
    dg = t['excavan']
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=CIAN, fx='corte', r=-1, cont=pon(V.rayos(1000, 1060, cx=.6, cy=.3, n=60, seed=81, color='#fff', r0=.45), 0, 0)
                   + pon(suelo(1000, 340, (120, 520, 170, 470, 340), seed=83, basura=False), 0, 720))
            + el(brazo(round(440 * s)), ax, ay, dg - .1, fx='corte', org='95.5% 93.8%', tr={'x': [[dg - .1, 700], [dg + .25, 0, 'out']], 'r': [[dg - .1, -30], [dg + .3, -30], [dg + .6, -48, 'io'], [dg + 1.0, -30, 'io'], [dg + 1.4, -48, 'io'], [dg + 1.8, -30, 'io']]})
            + el(excavadora(ew), ex, ey, dg - .1, fx='corte', tr={'x': [[dg - .1, 700], [dg + .25, 0, 'out']]}, vivo='vibra', amp=.3)
            + ''.join(el(pedazo(50, 40 + j, AMA), 300 + j * 40, 940, dg + .6 + j * .2, dg + 1.3 + j * .2, fx='corte',
                         tr={'y': [[dg + .6 + j * .2, 0], [dg + .95 + j * .2, -200, 'out'], [dg + 1.3 + j * .2, 0, 'in']], 'x': [[dg + .6 + j * .2, 0], [dg + 1.3 + j * .2, -120 + j * 30, 'lin']]}) for j in range(6))
            + el(camara_cine(240), 720, 300, t['documental'] - .1, fx='der', d=.25)
            + el(rollo(92), 720 + 90 * .8 - 46, 300 + 80 * .8 - 46, t['documental'] - .1, fx='der', d=.25, tr={'r': [[t['documental'], 0], [P[8], 900, 'lin']]})
            + el(rollo(92), 720 + 190 * .8 - 46, 300 + 66 * .8 - 46, t['documental'] - .1, fx='der', d=.25, tr={'r': [[t['documental'], 0], [P[8], 900, 'lin']]})
            + pie(0, fondo=INK, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + ''.join(pon(rollo(120), 40 + j * 170, 100 + (j % 2) * 40) for j in range(6)))
            + franja(0, motivo=AMA))
    sobre = (cart('HASTA QUE EN EL', 74, 300, t['hasta'], None, size=56, fondo=PAPEL, r=-2)
             + ono('2014', 70, 380, 240, t['y2014'], None, color=ROJO, reg=AMA, r=-5)
             + tit('EXCAVAN', 70, 1180, 100, t['excavan'], t['para2'], color='#fff', fondo=INK, fx='golpe', r=-3)
             + tit('PARA UN DOCUMENTAL', 70, 1180, 84, t['para2'], None, fondo=AMA, fx='izq', r=-2))
    # y sí, ahí estaban
    V.plana(1, 0)
    hoja += (vineta(40, 250, 1000, 1060, t['si'] - .3, fondo=AMA, fx='corte', r=1, cont=pon(V.rayos(1000, 1060, cx=.5, cy=.75, n=90, seed=85, color=ROJO, r0=.35), 0, 0)
                    + pon(suelo(1000, 260, (260, 740, 320, 680, 260), seed=87, basura=False), 0, 800))
             + ''.join(el(cartucho(120, 'E.T.', (PAPEL, CIAN, AMA)[j % 3]), (90, 230, 720, 860)[j], 960 + (j % 2) * 30, t['estaban'] + j * .1, fx='cae', d=.25, r=(j % 2) * 40 - 20) for j in range(4))
             + pie(t['si'] - .3, fondo=ROJO, cont=pon(V.semitono(INK, 20, 'abajo', 5, 1000, 340), 0, 0) + ''.join(pon(cartucho(110, 'E.T.', (PAPEL, AMA)[j % 2]), 30 + j * 165, 60 + (j % 2) * 40, r=(j * 41) % 70 - 35) for j in range(6)))
             + franja(t['si'] - .3, fondo=ROJO2, motivo=AMA, trama=INK, r=-.6))
    sobre += (ono('¡SÍ!', 70, 380, 280, t['si'], None, color=CIAN, reg=ROJO, r=-8)
              + tit('AHÍ ESTABAN', 70, 1180, 104, t['ahi'] + .1, None, color='#fff', fondo=INK, fx='golpe', r=-3))
    mundo = MUNDO0 + r"""
const L=[];for(let i=0;i<14;i++){const c=cartucho('E.T.',['#ffd23a','#fffaf0','#1cc4d8'][i%3]);c.visible=false;scene.add(c);L.push(c)}
return t=>{pinta();const q=q12(t);
 L.forEach((c,i)=>{const t0=T.si+i*.06;c.visible=q>=t0;if(!c.visible)return;
  const vx=(h(i*3.1)-.5)*900,vy=1700+500*h(i*1.7),g=1700,pl=(vy+(60+40*h(i*5))*2)/g*0.5+vy/g*.5,p=Math.min(q-t0,vy/g*1.55);
  const x=1300+540+vx*p,y=1060-vy*p+g*p*p;
  pon(c,x,Math.min(y,1060+40*h(i)),40*i);c.scale.setScalar(.3);c.rotation.set(1+i,2*i+(q-t0)*7*(p<vy/g*1.55?1:0),i*.7+(q-t0)*4*(p<vy/g*1.55?1:0))});
}"""
    return pag(8, hoja, sobre, camara=[cam(0, 0, 0, 1.0), pu(t['y2014'], 0, 0, 1.12), cam(t['y2014'] + .5, 0, 0, 1.0, d=.4, ease='io'),
                                       pu(t['excavan'] + .25, 0, 0, 1.06), pu(t['documental'], 0, 0, 1.08),
                                       cam(t['si'] - .32, 1, 0, 1.0, d=.38), pu(t['si'] + .05, 1, 0, 1.12), cam(t['estaban'], 1, 0, 1.0, d=.4, ease='io')],
               golpes=[(t['y2014'], 32, .6), (t['excavan'] + .25, 16, .9), (t['documental'], 12, .3), (t['si'], 34, .7), (t['estaban'] + .2, 14, .3)],
               impactos=[(t['y2014'], AMA), (t['si'], CIAN)], mundo=mundo)


# ───────────────────────────────────────────────────────────── p09 · 62.45 – 70.15
def p9():
    V.nueva(P[8]); V.plana(0, 0)
    t = T
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=CIAN2, fx='corte', r=1, cont=pon(V.rayos(1000, 1060, cx=.7, cy=.45, n=70, seed=91, color=CIAN, r0=.45), 0, 0) + pon(V.semitono(INK, 22, 'abajo', 6, 1000, 400), 0, 660))
            + el(senor(420), 560, 500, t['exgerente'] - .05, fx='cae', d=.3, tr={'r': [[t['dijo'], 0], [t['dijo'] + .2, -3, 'back']]}, org='50% 100%')
            + el(pala(150), 420, 640, t['entierro'], fx='izq', d=.25, r=-18)
            + el(caja_et(140), 380, 1040, t['entierro'] + .15, fx='cae', d=.25, r=10)
            + pie(0, fondo=AMA, cont=pon(V.semitono(ROJO, 20, 'abajo', 5, 1000, 340), 0, 0) + ''.join(pon(pala(70), 50 + j * 130, 20, r=(j % 2) * 20 - 10) for j in range(8)))
            + franja(0, motivo=CIAN))
    sobre = (tit('PERO…', 70, 300, 100, t['pero2'], t['exgerente'], color='#fff', fondo=ROJO, fx='golpe', r=-3)
             + tit('EL EXGERENTE', 70, 300, 92, t['exgerente'], None, color='#fff', fondo=INK, fx='izq', r=-3)
             + cart('A CARGO DEL ENTIERRO', 74, 420, t['cargo'], None, size=44, fondo=AMA, r=1.5)
             + globo('FUERON…', 70, 620, t['fueron'], None, size=80, cola='der', r=-3)
             + tit('SOLAMENTE', 70, 1180, 100, t['solamente4'], None, fondo=PAPEL, fx='golpe', r=-2))
    # 728 mil
    V.plana(0, 1)
    hoja += (vineta(40, 250, 1000, 1060, t['n728'] - .3, fondo=AMA, fx='corte', r=-1, cont=pon(V.rayos(1000, 1060, cy=.4, n=80, seed=93, color='#fff', r0=.45), 0, 0) + pon(V.semitono(ROJO, 22, 'abajo', 6, 1000, 400), 0, 660))
             + pie(t['n728'] - .3, fondo=INK, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + pon(fila(10, 90, 96), 20, 80) + pon(fila(10, 90, 96, (PAPEL, AMA)), -20, 190))
             + franja(t['n728'] - .3, fondo=ROJO2, motivo=AMA, trama=INK, r=.6))
    sobre += (V.cuenta([[0, 0], [t['n728'], 728, 1.3]], 70, 380, 300, t['n728'], None, color=ROJO, reg=AMA, r=-4, st='font-family:Anton,sans-serif;letter-spacing:0')
              + ono('MIL', 600, 420, 230, t['mil'], None, color='#fff', reg=ROJO, r=5)
              + tit('CARTUCHOS', 70, 760, 120, t['cartuchos2'], None, color='#fff', fondo=INK, fx='izq', r=-3)
              + tit('MILLONES', 90, 1000, 110, t['n728'] + .2, None, color=GRIS, fondo=PAPEL, fx='izq', r=-3)
              + el(barra(600, ROJO, 34), 70, 1070, t['mil'] + .05, fx='barrido', d=.18, r=-6))
    _reg('728', 70, 380, 330, t['n728'], None, .5)
    return pag(9, hoja, sobre, camara=[cam(0, 0, 0, 1.0), pu(t['pero2'], 0, 0, 1.06), cam(t['exgerente'], 0, 0, 1.0, d=.4, ease='io'), pu(t['dijo'], 0, 0, 1.06),
                                       pu(t['solamente4'], 0, 0, 1.1), cam(t['n728'] - .32, 0, 1, 1.0, d=.38), pu(t['n728'] + 1.3, 0, 1, 1.08), pu(t['mil'], 0, 1, 1.14),
                                       cam(t['cartuchos2'] + .3, 0, 1, 1.0, d=.5, ease='io')],
               golpes=[(t['pero2'], 18, .4), (t['exgerente'] + .25, 14, .3), (t['dijo'], 12, .3), (t['solamente4'], 20, .4), (t['n728'] + 1.3, 26, .5),
                       (t['mil'], 34, .7), (t['cartuchos2'], 16, .35)],
               impactos=[(t['pero2'], ROJO), (t['mil'], INK)])


# ───────────────────────────────────────────────────────────── p10 · 70.15 – 77.1
def p10():
    V.nueva(P[9]); V.plana(0, 0)
    t = T
    ex, ey, ew = 470, 470, 520
    s = ew / 560
    ax, ay = ex + 200 * s - 420 * s, ey + 190 * s - 300 * s
    sc = t['sacaron']
    capa = ''.join(pon(cartucho(90, 'E.T.', (AMA, PAPEL, CIAN)[j % 3]), 40 + (j % 10) * 95, 200 + (j // 10) * 90, r=(j * 37) % 70 - 35) for j in range(20))
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=CIAN, fx='corte', r=-1, cont=pon(V.rayos(1000, 1060, cx=.6, cy=.2, n=50, seed=101, color='#fff', r0=.45), 0, 0)
                   + pon(f'<div style="position:relative;width:1000px;height:560px">{suelo(1000, 560, None, seed=103)}<div style="position:absolute;left:0;top:0">{capa}</div></div>', 0, 500))
            + el(excavadora(ew), ex, ey, 0, fx='corte', vivo='vibra', amp=.25)
            + el(brazo(round(440 * s)), ax, ay, 0, fx='corte', org='95.5% 93.8%', tr={'r': [[sc - .1, -14], [sc + .5, 12, 'io']]})
            + ''.join(el(cartucho(70, 'E.T.', (AMA, PAPEL, CIAN)[j]), ax + 30 + j * 30, ay + 190 * s - 20 - j * 10, sc + .3, fx='pop', d=.15, r=(j - 1) * 20,
                         tr={'y': [[sc + .3, 180], [sc + .6, 0, 'out']]}) for j in range(3))
            + el(aro(240), ax - 10, ay + 80, t['parte'], fx='pop', d=.2, vivo='late')
            + pie(0, fondo=INK, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + pon(fila(3, 100, 110), 60, 100) + pon(fila(5, 70, 76, (GRIS,), ''), 480, 140))
            + franja(0, motivo=AMA))
    sobre = (tit('Y DE ESOS', 70, 300, 100, t['esos'], t['sacaron'], fondo=PAPEL, fx='golpe', r=-3)
             + tit('SACARON', 70, 300, 100, t['sacaron'], None, color='#fff', fondo=INK, fx='izq', r=-3)
             + cart('APENAS', 74, 1080, t['apenas'], None, size=56, fondo=AMA, r=2)
             + tit('UNA PARTE', 70, 1180, 104, t['parte'], None, color='#fff', fondo=ROJO, fx='golpe', r=-3))
    # lo demás estaba más hondo
    V.plana(0, 1)
    arriba = ''.join(pon(cartucho(90, 'E.T.', PAPEL), 600 + j * 110, 190, r=(j - 1) * 25) for j in range(3))
    corte = (pon(suelo(1000, 1060, None, seed=105), 0, 0) + pon(f'<div style="width:1000px;height:30px;background:{CIAN}"></div>', 0, 0) + arriba
             + ''.join(pon(f'<div style="width:1000px;height:6px;background:{ROJO2}"></div>', 0, 160 + j * 120) for j in range(6)))
    hoja += (vineta(40, 250, 1000, 1060, t['demas'] - .3, fondo=AMA, fx='corte', r=1, cont=corte)
             + el(f'<div style="width:1000px;height:300px;border-top:10px solid {INK}">{mar_cartuchos(1000, 300, 80, 11)}</div>', 40, 1010, t['hondo'] - .1, fx='barridov', d=.35)
             + el(f'<div style="width:720px;border-top:10px dashed {INK}"></div>', 280, 560, t['pensaban'] - .1, fx='barrido', d=.25)
             + el(V.flecha(100, 46, ROJO), 180, 400, t['mas'], fx='corte', w=40, h=0, r=90, org='0 0', tr={'w': [[t['mas'], 40], [t['hondo'] + .4, 640, 'out']]})
             + pie(t['demas'] - .3, fondo=INK, cont=pon(mar_cartuchos(1000, 340, 80, 13), 0, 0))
             + franja(t['demas'] - .3, fondo=CIAN2, motivo=AMA, trama=INK, r=-.6))
    sobre += (tit('LO DEMÁS ESTABA', 70, 300, 92, t['demas'], None, color='#fff', fondo=INK, fx='izq', r=-3)
              + ono('MÁS HONDO', 250, 760, 160, t['hondo'], None, color=ROJO, reg=AMA, r=-4)
              + cart('DE LO QUE PENSABAN', 300, 590, t['pensaban'], None, size=46, fondo=PAPEL, r=2))
    return pag(10, hoja, sobre, camara=[cam(0, 0, 0, 1.0), pu(t['esos'], 0, 0, 1.06), pu(sc + .4, 0, 0, 1.1), cam(t['apenas'] + .2, 0, 0, 1.0, d=.4, ease='io'),
                                        pu(t['parte'], 0, 0, 1.12), cam(t['demas'] - .32, 0, 1, 1.0, d=.38), pu(t['hondo'], 0, 1, 1.1),
                                        cam(t['hondo'] + .6, 0, 1, 1.0, d=.5, ease='io'), pu(t['pensaban'], 0, 1, 1.06)],
               golpes=[(t['esos'], 12, .3), (sc + .4, 18, .4), (t['parte'], 26, .5), (t['demas'], 12, .3), (t['hondo'], 32, .6), (t['pensaban'], 14, .3)],
               impactos=[(t['parte'], ROJO), (t['hondo'], INK)])


# ───────────────────────────────────────────────────────────── p11 · 77.1 – 88.2
def p11():
    V.nueva(P[10]); V.plana(0, 0)
    t = T
    cx_, cy_, cw = 220, 520, 640
    s_ = cw / 380
    marca = 11
    mx, my = cx_ + (24 + (marca % 7) * 48 + 20) * s_, cy_ + (150 + (marca // 7) * 50 + 21) * s_
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=PAPEL, fx='corte', r=1, cont=pon(V.rayos(1000, 1060, cy=.55, n=60, seed=111, color=HUESO, r0=.5), 0, 0) + pon(V.semitono(CIAN, 22, 'abajo', 7, 1000, 500), 0, 560))
            + el(calendario('FECHA', cw, color=CIAN2, marca=marca, mcolor=ROJO), cx_, cy_, t['fecha'] - .1, fx='cae', d=.3, r=-1)
            + el(aro(200), mx - 100, my - 100, t['imposible'], fx='pop', d=.2, vivo='late', amp=1.5)
            + pie(0, fondo=INK, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + ''.join(pon(calendario('', 140, marca=j * 5, mcolor=ROJO), 40 + j * 160, 70 + (j % 2) * 24, r=(j % 3 - 1) * 8) for j in range(6)))
            + franja(0, motivo=ROJO))
    sobre = (tit('ASÍ QUE…', 70, 300, 100, t['asi'], t['si2'], fondo=AMA, fx='golpe', r=-3)
             + tit('SI TE DAN UNA FECHA', 70, 300, 84, t['si2'], None, color='#fff', fondo=INK, fx='izq', r=-2)
             + ono('IMPOSIBLE', 70, 1060, 170, t['imposible'], None, color=ROJO, reg=AMA, r=-4))
    # dilo antes de empezar
    V.plana(1, 0)
    hoja += (vineta(40, 250, 1000, 1060, t['dilo'] - .3, fondo=ROJO, fx='corte', r=-1, cont=pon(V.rayos(1000, 1060, cx=.6, cy=.6, n=90, seed=112, color=AMA, r0=.4), 0, 0) + pon(V.semitono(INK, 22, 'abajo', 6, 1000, 400), 0, 660))
             + el(megafono(620), 60, 600, t['dilo'] - .2, fx='izq', d=.3, r=-8, vivo='vibra', amp=.3)
             + el(bandera(240), 740, 700, t['empezar'], fx='pop', d=.2, r=6)
             + pie(t['dilo'] - .3, fondo=AMA, cont=pon(V.semitono(ROJO, 20, 'izq', 6, 1000, 340), 0, 0) + ''.join(en(megafono(200), 40 + j * 240, 70, t['antes'] + j * .08, fx='pop', d=.15, r=(j % 2) * 12 - 6) for j in range(4)))
             + franja(t['dilo'] - .3, motivo=AMA, r=.6))
    sobre += (globo('¡DILO!', 70, 330, t['dilo'], None, size=150, cola='izq', r=-3)
              + tit('ANTES DE EMPEZAR', 70, 1180, 92, t['antes'], None, color='#fff', fondo=INK, fx='izq', r=-2))
    # no se borra, nomás se entierra
    V.plana(1, 1)
    nm, en_ = t['nomas'], t['entierra']
    hoja += (vineta(40, 250, 1000, 1060, t['haces'] - .55, fondo=CIAN, fx='corte', r=1, cont=pon(V.rayos(1000, 1060, cx=.5, cy=.45, n=60, seed=113, color='#fff', r0=.45), 0, 0))
             + el(f'<div style="width:420px;height:70px;border-radius:50%;background:{INK};border:8px solid {INK}"></div>', 330, 1000, nm, fx='estira', d=.2)
             + el(cartucho(340), 370, 560, t['haces'] - .3, fx='cae', d=.3, r=-4, tr={'x': [[t['borra'] - .1, 0], [t['borra'] + .05, -10], [t['borra'] + .2, 12], [t['borra'] + .35, -10], [t['borra'] + .5, 0]],
                                                                                  'y': [[en_, 0], [en_ + .35, 480, 'in']]})
             + el(goma(240), 640, 600, t['borra'] - .15, nm, fx='der', d=.2, r=-20, ox='der', od=.2,
                  tr={'x': [[t['borra'] + .05, 0], [t['borra'] + .2, -120], [t['borra'] + .35, 0], [t['borra'] + .5, -120], [t['borra'] + .65, 0]],
                      'y': [[t['borra'] + .05, 0], [t['borra'] + .2, 60], [t['borra'] + .35, 0], [t['borra'] + .5, 60], [t['borra'] + .65, 0]]})
             + el(suelo(1000, 280, None, seed=115), 40, 1030, t['haces'] - .55, fx='corte')
             + el(f'<div style="width:360px;height:90px;background:{AMA};border:9px solid {INK};border-radius:50% 50% 0 0;background-image:radial-gradient(circle,{ROJO} 0 3px,transparent 4px);background-size:14px 14px"></div>',
                  360, 960, en_ + .4, fx='abajo', d=.2)
             + pie(t['haces'] - .55, fondo=INK, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + ''.join(pon(goma(150), 40 + j * 190, 120 + (j % 2) * 40, r=(j % 3 - 1) * 12) for j in range(5)))
             + franja(t['haces'] - .55, fondo=CIAN2, motivo=PAPEL, trama=INK))
    sobre += (tit('LO QUE HACES', 70, 300, 96, t['haces'], SIG, color='#fff', fondo=INK, fx='izq', r=-3, ox='izq')
              + tit('CON PRISA', 70, 414, 104, t['prisa2'], SIG, color='#fff', fondo=ROJO, fx='golpe', r=-2, ox='izq')
              + cart('NO SE BORRA…', 74, 1180, t['no3'], nm, size=60, fondo=PAPEL, r=-2)
              + tit('NOMÁS SE ENTIERRA', 70, 1180, 92, nm, SIG, fondo=AMA, fx='golpe', r=-2, ox='der')
              + tit('SÍGUEME', 70, 400, 170, SIG, BU + .2, fondo=AMA, fx='golpe', r=-3)
              + cart('MÁS HISTORIAS EN ARCHIVO', 74, 640, SIG + .25, BU + .2, size=50, fondo=PAPEL, r=2))
    V.plana(2, 0)
    h2, s2 = gancho(BU, None, rebobina_=False, tq=BU + .42)
    mundo = MUNDO0 + r"""
const g=cartucho('E.T.');scene.add(g);const BU=__BU__;
return t=>{pinta();gancho3(g,2600,t,BU,0,__FIN__);}""".replace('__BU__', str(BU)).replace('__FIN__', str(FIN))
    return pag(11, hoja + h2, sobre + s2, camara=[cam(0, 0, 0, 1.0), pu(t['fecha'], 0, 0, 1.06), pu(t['imposible'], 0, 0, 1.14), cam(t['imposible'] + .5, 0, 0, 1.0, d=.4, ease='io'),
                                                  cam(t['dilo'] - .32, 1, 0, 1.0, d=.38), pu(t['dilo'] + .05, 1, 0, 1.12), cam(t['antes'] + .3, 1, 0, 1.0, d=.4, ease='io'),
                                                  cam(t['haces'] - .57, 1, 1, 1.0, d=.38), pu(t['prisa2'], 1, 1, 1.08), pu(t['borra'], 1, 1, 1.06), pu(en_, 1, 1, 1.12),
                                                  cam(SIG - .1, 1, 1, 1.0, d=.4, ease='io'), cam(BU, 2, 0, 1.0, d=.4)],
               golpes=[(t['asi'], 14, .3), (t['imposible'], 30, .6), (t['dilo'], 30, .6), (t['empezar'], 14, .3), (t['prisa2'], 16, .35),
                       (t['borra'] + .05, 10, .6), (en_ + .35, 26, .5), (SIG, 18, .4), (BU + .42, 24, .45)],
               impactos=[(t['imposible'], ROJO), (t['dilo'], AMA), (en_ + .35, INK), (BU + .4, '#fff')], mundo=mundo)


PAGINAS = [('p01-gancho', P[0], P[1], p1), ('p02-juego', P[1], P[2], p2), ('p03-navidad', P[2], P[3], p3), ('p04-millones', P[3], P[4], p4),
           ('p05-atari', P[4], P[5], p5), ('p06-concreto', P[5], P[6], p6), ('p07-leyenda', P[6], P[7], p7), ('p08-2014', P[7], P[8], p8),
           ('p09-728-mil', P[8], P[9], p9), ('p10-hondo', P[9], P[10], p10), ('p11-leccion', P[10], P[11], p11)]


def sonido():
    """Efectos para cli/efectos-reales.py (solo su vocabulario). ~110 eventos, cada uno es algo que se ve; antes de cada golpe
    grande, un riser corto; latigazo de cámara = whoosh; nada de ráfagas ni fondos continuos."""
    t = T
    W_ = lambda tt: S(tt, 'whoosh', .8, .38)                      # latigazo de cámara a otra plana
    # p01: gancho (cajas al hoyo + concreto + ¡PLOF!) → rebobina → camión, volteo, cajas al basurero; la capa de concreto
    S(0, 'bum', .9); S(0, 'escombros', .6, .5); S(.42, 'rebobina', .7, .33)
    S(t['tiran'], 'metal', .7); S(t['cajas'], 'escombros', .7, .9); S(t['cajas'] + .6, 'golpe', .9); S(t['basurero'], 'sello', .7)
    W_(t['les'] - .32); S(t['echan'], 'agua', .6, 1.4); S(t['concreto'] + .1, 'golpe', .9)
    # p02: ¿qué están enterrando? · el cartucho sale del concreto · 5 semanas tachadas · E.T.
    S(t['enterrando'] + .25, 'pop', .7); S(t['juego'] - .3, 'riser', .6, .3); S(t['juego'] + .05, 'escombros', .6, .6)
    W_(t['solamente'] - .32); S(t['cinco'], 'bum', .8); S(t['semanas'], 'sello', .8); S(t['semanas'] + .1, 'tachon', .6)
    W_(t['era'] - .32); S(t['et'] - .35, 'riser', .8, .35); S(t['et'], 'bum', 1)
    # p03: reloj, regalo, arbolito; la casita que se arma chueca
    S(t['tenia'] + .1, 'tic', .7); S(t['salir'] + .3, 'golpe', .6); S(t['navidad'], 'sello', .9)
    W_(t['hacerlo'] - .32); S(t['cinco2'], 'sello', .8); S(t['construir'] + .3, 'golpe', .6); S(t['casa'] + .3, 'golpe', .8); S(t['fin'], 'papel', .7)
    # p04: la casita se cae · 5 millones vs 1.5 millones
    S(t['claro'], 'golpe', .6); S(t['nota'] - .3, 'riser', .7, .3); S(t['nota'], 'escombros', .9, 1.0); S(t['nota'] + .05, 'golpe', 1)
    W_(t['fabricaron'] - .32); S(t['fabricaron'] + .5, 'golpe', .5); S(t['cinco3'], 'bum', .8); S(t['millones'], 'sello', .9)
    S(t['pero'], 'golpe', .8); S(t['diciembre'] + .2, 'hoja', .8); S(t['un'] - .3, 'riser', .6, .3); S(t['un'], 'bum', .7)
    # p05: ATARI 1983 · bodega y trituradora · Nuevo México
    S(t['atari'] - .4, 'riser', .8, .4); S(t['atari'], 'bum', 1); S(t['y1983'], 'sello', 1); S(36.25, 'clic', .9)
    W_(t['sobra'] - .52); S(t['trituran'], 'zumbido', .5, 1.4); S(t['trituran'] + .45, 'metal', .9); S(t['trituran'] + .5, 'escombros', .6, .9)
    W_(t['y2'] - .27); S(t['entierran'], 'escombros', .6, .9); S(t['nuevo'] + .25, 'golpe', .8)
    # p06: fácil · concreto · ¡shhh! · PUES NO.
    S(t['facil'], 'pop', .6); S(t['echas'], 'agua', .6, 1.3); S(t['concreto2'] + .3, 'golpe', .8); S(t['entera'], 'viento', .5, .8)
    S(t['pues'] - .35, 'riser', .8, .35); S(t['pues'], 'golpe', .9); S(t['no2'], 'bum', 1)
    # p07: el periódico · leyenda urbana · millones bajo tierra
    S(t['periodico'] + .2, 'hoja', .8); S(t['publica'], 'sello', 1)
    W_(t['con'] - .32); S(t['leyenda'], 'sello', .8); S(t['urbana'], 'golpe', .7)
    W_(t['dicen'] - .32); S(t['millones2'] - .3, 'riser', .7, .3); S(t['millones2'], 'escombros', .6, .7); S(t['millones2'] + .05, 'bum', .8); S(t['tierra'], 'pop', .8)
    # p08: 2014, la excavadora y la cámara · ¡SÍ!
    S(t['y2014'] - .35, 'riser', .7, .35); S(t['y2014'], 'bum', .9); S(t['excavan'], 'zumbido', .5, 1.9); S(t['excavan'] + .6, 'escombros', .7, .8)
    S(t['documental'] - .1, 'clic', .8); W_(t['si'] - .32); S(t['si'], 'bum', 1); S(t['si'] + .05, 'escombros', .7, .9)
    # p09: el exgerente · 728 MIL · se tacha MILLONES
    S(t['pero2'], 'golpe', .8); S(t['exgerente'] + .25, 'golpe', .7); S(t['fueron'], 'pop', .7); S(t['solamente4'], 'sello', .7)
    W_(t['n728'] - .32); S(t['n728'], 'riser', .6, 1.3); S(t['n728'] + 1.3, 'bum', .9); S(t['mil'], 'sello', 1); S(t['mil'] + .05, 'tachon', .9); S(t['cartuchos2'], 'sello', .7)
    # p10: sacan una parte · más hondo
    S(t['esos'], 'golpe', .6); S(t['sacaron'] - .1, 'zumbido', .4, 1.0); S(t['sacaron'] + .3, 'escombros', .6, .6); S(t['parte'], 'pop', .8)
    W_(t['demas'] - .32); S(t['mas'], 'riser', .6, .5); S(t['hondo'], 'bum', .9); S(t['pensaban'] - .1, 'tinta', .6)
    # p11: fecha imposible · ¡DILO! · no se borra, se entierra · bucle
    S(t['fecha'] - .1, 'hoja', .8); S(t['imposible'] - .3, 'riser', .6, .3); S(t['imposible'], 'alarma', .4, .5)
    W_(t['dilo'] - .32); S(t['dilo'], 'bum', .9); S(t['empezar'], 'pop', .6)
    W_(t['haces'] - .57); S(t['borra'] + .05, 'papel', .6); S(t['entierra'], 'whoosh', .5, .35); S(t['entierra'] + .35, 'golpe', .9); S(t['entierra'] + .4, 'escombros', .6, .6)
    S(SIG, 'sello', .9); S(BU, 'whoosh', .8, .4); S(BU + .42, 'bum', .9)


if __name__ == '__main__':
    sonido()
    ovs = V.escribe(PAGINAS, FIN, ocultar=[(T['pues'] - .05, P[6]), (T['VOZ'] + .05, FIN + 1)])
    if len(sys.argv) < 2:
        json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(V.C['OUT'], 'efectos.json'), 'w'), indent=0)
    print(f'FIN {FIN} · {len(SFX)} efectos · {len(AVISOS)} avisos')
