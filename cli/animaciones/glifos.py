"""Estilo «Glifos»: el README cobra vida como un mundo 3D hecho de caracteres (1080×1920, páginas opacas).

Una escena three.js real (glifos.js) se dibuja a baja resolución y un sombreador la pinta como rejilla de caracteres
monoespaciados: el glifo de cada celda se elige por FORMA (6 muestras por celda) dentro del alfabeto del objeto (un «5» hecho
de cincos, la pieza `.timer` hecha de las letras de «timer»), con el color de la escena reforzado. La rejilla cambia de
resolución como recurso dramático (lo nuevo llega en celdas de 72 px y se resuelve a 18 px; en los golpes engorda un instante).
Encima va una capa de texto nítido ajustada a la misma rejilla: titulares que se decodifican palabra por palabra a tiempo con
la voz, palabras clave en bloque invertido y comandos que se teclean con cursor de bloque. Arriba, una línea de estado fija
tipo vim (`README.md │ #08 │ Tema`) y la miga markdown de la sección. Las secciones cambian con una OLA de revoltura que es
función del tiempo global: en el corte las dos páginas pintan lo mismo y el empalme no se nota. Mientras la ola cubre el
cuadro se ve pasar el propio README (los renglones `readme=[…]` de cada página) hasta el título de la sección que llega.
Nada se desvanece.

    import glifos as G
    G.configura('readme', 8, pre='rme8g-', estado=['README.md', '#08', 'Tareas programadas'])
    p = G.Pag('01-gancho', 0, 5.05, '# Tareas programadas', readme=['Mi servidor ejecuta', '2 tareas solo, cada noche.'])
    p.tit([[('Mi servidor', .14)], [('ejecuta ', .84), ('2 tareas', 1.53, 'V')]], b=3.4)   # (texto, t[, estilo[, t2, estilo2[, t3, estilo3]]])
    p.cmd('systemctl list-timers', 72, 1392, t=.35)                                        # se teclea con cursor de bloque
    p.L(0, 48, 90, [('22:00', 14.2)], anc='ctu', al='c')                                   # pegada a un punto 3D (K.ancla)
    p.Z(1.53, 'pop')                                                                       # efecto de sonido (efectos-reales.py)
    G.escribe([p, …], FIN, MUNDO, T, olas=[(tipo, color), …])     # .html + lista.json + overlays.json + efectos.json

Texto: x, y en px (se ajustan a la rejilla de 18×24); tamaños 45, 60, 90, 120 o 150 px (avance = 0.6·px → 1.5, 2, 3, 4 o 5
celdas). Estilos: '' casi blanco · v a c r m g = letra verde/ámbar/cian/roja/magenta/gris · V A C R M B = bloque invertido.
`anc='nombre'` pega la línea a un punto 3D que el mundo declara con K.ancla(nombre, objeto) (x, y pasan a ser el desfase).
El mundo (JS) declara escenas con K.escena(id, a, b, {polvo}, (g, K) => (t, u, p) => {…}); ver glifos.js para las primitivas
(servidor, luna, reloj, globo, engrane, rotulo, archivo, pieza, boton, cubo, suelo, enlace) y K.llega / K.golpe / K.foco.
Las páginas NO se capturan aquí: la captura se hace aparte con lista.json (capturar.ts / granja.py).
"""
import json, os, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
THREE = 'https://cdn.jsdelivr.net/npm/three@0.170.0'
FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&display=block" rel="stylesheet">')
COLA = .1
BH = {45: 48, 60: 72, 90: 120, 120: 144, 150: 192}          # alto de la caja de cada tamaño de letra
VERDE, AMBAR, CIAN, ROJO, MAGENTA, BLANCO = '#3DFF8A', '#FFB000', '#49d6ff', '#ff3b5c', '#ff3df0', '#e9eff3'
C = dict(OUT='', REL='', VOZ='', PRE='', PAL=None, ESTADO=[])

CSS = ("*{margin:0;padding:0;box-sizing:border-box}"
       "html,body{width:1080px;height:1920px;overflow:hidden;background:#05070a;-webkit-font-smoothing:antialiased;font-synthesis:none}"
       "#c3{position:absolute;inset:0}#c3 canvas{display:block}")


def configura(serie, n, sub='glifos', pre=None, estado=None):
    """Rutas de <serie>/<nn>: salida en <sub>/, prefijo de archivo y partes de la línea de estado."""
    base = os.path.expanduser(f'~/Documents/Videos/{serie}/{n:02d}')
    C['OUT'] = os.path.abspath(os.environ.get('SALIDA', os.path.join(base, sub)))
    C['REL'] = os.environ.get('REL', f'{serie}/{n:02d}/{sub}')
    C['VOZ'] = os.environ.get('VOZ', os.path.join(base, 'voz'))
    C['PRE'] = pre or f'{serie[:3]}{n}g-'
    C['ESTADO'] = estado or ['README.md', f'#{n:02d}']
    C['PAL'] = None


# ------------------------------------------------------------------ palabras de la voz
_norm = lambda s: unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode().strip('.,;:¿?¡!«»"…')


def _pal():
    if C.get('PAL') is None:
        C['PAL'] = [(_norm(w['word']), w['start'], w['end']) for w in json.load(open(os.path.join(C['VOZ'], 'palabras.json')))['words']]
    return C['PAL']


def W(palabra, desde=0.0, fin=False):
    """Inicio (o fin con fin=True) de la primera palabra que coincide a partir de `desde` (segundos de la voz final)."""
    for w, a, b in _pal():
        if a >= desde - .01 and w == _norm(palabra):
            return round(b if fin else a, 2)
    raise KeyError(f'{palabra} (desde {desde})')


def fin_voz():
    return _pal()[-1][2]


# ------------------------------------------------------------------ texto
def _seg(s):
    """(texto, t[, estilo[, t2, estilo2[, t3, estilo3]]]) o dict ya armado → segmento. texto puede ser dict(k=[[t, v], …], f='hm') (contador)."""
    if isinstance(s, dict):
        return s
    d = dict(x=s[0], t=round(s[1], 3), e=s[2] if len(s) > 2 else '')
    if len(s) > 4:
        d.update(t2=round(s[3], 3), e2=s[4])
    if len(s) > 6:
        d.update(t3=round(s[5], 3), e3=s[6])
    return d


class Pag:
    """Una página = una sección: textos (tiempos GLOBALES) y efectos de sonido. La escena 3D va en el mundo JS con el mismo tramo."""

    def __init__(s, pid, a, b, miga=None, readme=()):
        # readme = renglones (≤ 27 caracteres) de esta sección en el README que se ve pasar durante la ola
        s.id, s.a, s.b, s.miga, s.txt, s.sfx, s.readme = pid, a, b, miga, [], [], list(readme)

    def L(s, x, y, px, segs, a=None, b=None, **kw):
        """Línea de texto. segs = lista de segmentos; cada uno entra en su t decodificándose (fx='tecla' lo teclea).
        a = desde cuándo existe (por omisión, el primer t); b = hasta cuándo (por omisión, el fin de la página)."""
        assert px in BH, px
        sg = [_seg(q) for q in segs]
        it = dict(a=round(min(q['t'] for q in sg) if a is None else a, 3), b=round(s.b + COLA + .3 if b is None else b, 3), x=round(x), y=round(y), px=px, s=sg)
        it.update(kw)
        n = sum(len(q['x']) if isinstance(q['x'], str) else (5 if q['x'].get('f') == 'hm' else 1) for q in sg)
        if 'anc' not in kw and kw.get('al') is None:
            assert it['x'] + n * px * .6 <= 1062, f"{s.id}: «{''.join(q['x'] for q in sg if isinstance(q['x'], str))}» se sale ({it['x'] + n * px * .6:.0f} px)"
        s.txt.append(it)
        return it

    def tit(s, lineas, b=None, y=288, px=90, x=72, **kw):
        """Titular: varias líneas apiladas (cada línea = lista de segmentos)."""
        for i, ln in enumerate(lineas):
            if ln:
                s.L(x, y + i * BH[px], px, ln, b=b, **kw)

    def cmd(s, txt, x, y, t, b=None, px=60, cps=30, prompt='$ ', hasta=None, **kw):
        """Comando que se teclea con cursor de bloque (el cursor parpadea hasta `hasta` o hasta b)."""
        fin = s.b + COLA + .3 if b is None else b
        return s.L(x, y, px, [dict(x=prompt, t=round(t - .08, 3), e='v', fx='corte'), dict(x=txt, t=round(t, 3), e='', fx='tecla')], a=t - .08, b=b,
                   cps=cps, cur=[round(t - .08, 3), round(fin if hasta is None else hasta, 3)], rev=0, **kw)

    def Z(s, t, tipo, dur=None, g=None):
        e = dict(t=round(t, 3), tipo=tipo)
        if dur:
            e['dur'] = round(dur, 3)
        if g:
            e['g'] = g
        s.sfx.append(e)

    def teclas(s, t, n, cps=30, g=.5):
        """Dos o tres golpes de tecla repartidos mientras se escribe un comando de n caracteres."""
        m = max(2, min(3, n // 8))
        for i in range(m):
            s.Z(t + i * (n / cps) / m, 'teclado', g=g)


# ------------------------------------------------------------------ página
def pagina(p, fin, mundo, T, cortes, migas, readme=()):
    """Página opaca vertical: lienzo WebGL (#c3) con la escena en caracteres, el texto y la ola. Solo se construyen las
    escenas del tramo [p.a, p.b]; la página se sigue dibujando 0.1 s más (queda debajo de la siguiente, cubierta por la ola)."""
    rt = open(os.path.join(AQUI, 'glifos.js')).read().replace('__MUNDO__', mundo)
    cfg = json.dumps(dict(S0=p.a, S1=p.b, FIN=fin, T=T or {}, TXT=p.txt, CORTES=cortes, MIGAS=migas, README=list(readme), ESTADO=C['ESTADO']), ensure_ascii=False)
    pre = ('<script>window.__GLIFOS=' + cfg + ';window.__listo=new Promise((ok,no)=>{window.__gok=ok;'
           "addEventListener('error',e=>no(new Error('glifos: '+(e.message||e.error))));addEventListener('unhandledrejection',e=>no(e.reason))});</script>")
    imap = f'<script type="importmap">{{"imports":{{"three":"{THREE}/build/three.module.js"}}}}</script>'
    return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style>{pre}{imap}</head><body>'
            f'<div id="c3"></div>\n<script type="module">{rt}</script></body></html>')


def escribe(paginas, fin, mundo, T=None, olas=None, ids=None):
    """paginas = [Pag] contiguas de 0 a fin. Escribe <PRE><id>.html, lista.json, overlays.json y efectos.json en la carpeta de
    salida. olas = [(tipo 0–6, color)] una por corte (tipo: 0 → · 1 ← · 2 ↓ · 3 ↑ · 4 ↘ · 5 ↖ · 6 del centro hacia afuera).
    ids = solo regenerar esas páginas (no toca los json)."""
    os.makedirs(C['OUT'], exist_ok=True)
    for q, r in zip(paginas, paginas[1:]):
        assert abs(q.b - r.a) < 1e-6, f'hueco entre páginas en {q.b} / {r.a}'
    assert abs(paginas[0].a) < 1e-6 and abs(paginas[-1].b - fin) < 1e-6, 'las páginas deben cubrir 0 → fin'
    olas = olas or []
    # el README que pasa durante la ola: título (miga) + renglones de cada sección; cada corte apunta al título de la que llega
    readme, filas = [], []
    for p in paginas:
        filas.append(len(readme))
        readme += [p.miga or ''] + [''] + p.readme + ['', '']
        for ln in p.readme:
            assert len(ln) <= 27, f'{p.id}: renglón del README muy largo ({len(ln)}): {ln}'
    cortes = [dict(t=p.a, tipo=(olas[i][0] if i < len(olas) else i % 7), c=(olas[i][1] if i < len(olas) else VERDE), fila=filas[i + 1]) for i, p in enumerate(paginas[1:])]
    migas = [[p.a, p.miga] for p in paginas if p.miga]
    lista, ovs, sfx = [], [], []
    for p in paginas:
        fn = p.b if p.b >= fin - 1e-3 else round(p.b + COLA, 2)
        nombre = f"{C['PRE']}{p.id}"
        ruta = os.path.join(C['OUT'], f'{nombre}.html')
        if not ids or any(p.id.startswith(i) for i in ids):
            open(ruta, 'w').write(pagina(p, fin, mundo, T, cortes, migas, readme))
        lista.append([ruta, round(fn - p.a, 3), os.path.join(C['OUT'], f'{nombre}.webm'), 3])
        ovs.append(dict(file=f"{C['REL']}/{nombre}.webm", html=f"{C['REL']}/{nombre}.html", start=round(p.a, 2), end=round(fn, 2), trimIn=0, scale=1, position='center'))
        sfx += p.sfx
    if not ids:
        json.dump(lista, open(os.path.join(C['OUT'], 'lista.json'), 'w'), indent=1, ensure_ascii=False)
        json.dump(ovs, open(os.path.join(C['OUT'], 'overlays.json'), 'w'), indent=1, ensure_ascii=False)
        json.dump(sorted(sfx, key=lambda e: e['t']), open(os.path.join(C['OUT'], 'efectos.json'), 'w'), indent=0, ensure_ascii=False)
    print(f"{len(paginas)} páginas · {len(sfx)} efectos · {C['OUT']}")
    return ovs
