"""Estilo «Glifos · Zoom»: el mundo de caracteres de «Glifos» con las transiciones de zoom infinito de «Zoom» (1080×1920, opaco).

Nunca hay un corte: al final de cada sección un detalle de la escena se vuelve UN carácter grande y nítido (una «O» cuyo hueco
guarda la escena siguiente, o un cursor de bloque dentro del que se ve) y la cámara se zambulle en él hasta que el hueco llena el
cuadro. El empalme es exacto por construcción: la página k dibuja la k+1 en su segundo 0 (mismo código, mismos datos) y en el
segundo del corte la copia texel por texel. Ver glifos_zoom.js para el cómo (atlas SDF, cámara 2D, llegada, suelo de vidrio).

Reusa de glifos.py la página (Pag: textos, comandos, efectos), las palabras de la voz (W) y configura(); lo nuevo es el portal:

    import glifos_zoom as G
    G.configura('readme', 8, sub='glifos-zoom', pre='rme8gz-', estado=['README.md', '#08', 'Tareas programadas'])
    p = G.Pag('01-gancho', 0, 5.25, '# Tareas programadas')
    p.tit(…); p.cmd(…); p.Z(…)                                    # igual que en glifos.py
    G.portal(p, 'O', anc='portal', px=90, col=G.VERDE, tp=4.3, dur=.6)   # el mundo JS declara K.ancla('portal', objeto)
    G.portal(p, 'bloque', x=828, y=1104, px=45, col=G.AMBAR, …)          # o en una celda fija (p. ej. el cursor de un comando)
    G.escribe([p, …], FIN, MUNDO, T)                              # .html + lista.json + overlays.json + efectos.json

La última página no lleva portal. Para «zoom hacia afuera» no hay portal: lo hace la cámara 3D dentro de su escena (se aleja y la
rejilla se vuelve a muestrear a 18 px en cada cuadro).
"""
import json, os
import glifos as _G
from glifos import Pag, W, BH, VERDE, AMBAR, CIAN, ROJO, MAGENTA, BLANCO, fin_voz, COLA

AQUI = os.path.dirname(os.path.abspath(__file__))
C = _G.C
CSS = _G.CSS
FONTS = _G.FONTS
THREE = _G.THREE


def configura(serie, n, sub='glifos-zoom', pre=None, estado=None):
    _G.configura(serie, n, sub=sub, pre=pre, estado=estado)


def portal(p, k, px, col, tp, dur=.6, anc=None, x=None, y=None, rot=6, pot=1.7):
    """Portal de la página p hacia la siguiente. k = 'O' (o cualquier glifo con hueco al centro) o 'bloque' (cursor).
    tp = segundo en que el detalle se vuelve el carácter; la zambullida dura `dur` y termina en p.b."""
    assert px in BH, px
    assert (anc is None) != (x is None), 'portal: anc o x/y'
    assert tp < p.b - dur - .05, f'{p.id}: el portal aparece después de la zambullida'
    p.portal_ = dict(k='bloque' if k == 'bloque' else 'O', ch=k if k != 'bloque' else '', px=px, col=col, tp=round(tp, 3), tz=round(p.b - dur, 3),
                     rot=rot, pot=pot, **({'anc': anc} if anc else {'x': x, 'y': y}))
    return p.portal_


def pagina(p, sig, fin, mundo, T, migas):
    rt = open(os.path.join(AQUI, 'glifos_zoom.js')).read().replace('__MUNDO__', mundo)
    cfg = dict(S0=p.a, S1=p.b, FIN=fin, T=T or {}, TXT=p.txt, MIGAS=migas, ESTADO=C['ESTADO'])
    if sig is not None:
        cfg.update(PORTAL=p.portal_, SIG=dict(TXT=sig.txt))
    cfg = json.dumps(cfg, ensure_ascii=False)
    pre = ('<script>window.__GLIFOS=' + cfg + ';window.__listo=new Promise((ok,no)=>{window.__gok=ok;'
           "addEventListener('error',e=>no(new Error('glifos_zoom: '+(e.message||e.error))));addEventListener('unhandledrejection',e=>no(e.reason))});</script>")
    imap = f'<script type="importmap">{{"imports":{{"three":"{THREE}/build/three.module.js"}}}}</script>'
    return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style>{pre}{imap}</head><body>'
            f'<div id="c3"></div>\n<script type="module">{rt}</script></body></html>')


def escribe(paginas, fin, mundo, T=None, ids=None):
    """paginas = [Pag] contiguas de 0 a fin, todas con portal salvo la última. Escribe <PRE><id>.html, lista.json (peso 3),
    overlays.json y efectos.json. ids = solo regenerar esas páginas (no toca los json)."""
    os.makedirs(C['OUT'], exist_ok=True)
    for q, r in zip(paginas, paginas[1:]):
        assert abs(q.b - r.a) < 1e-6, f'hueco entre páginas en {q.b} / {r.a}'
        assert getattr(q, 'portal_', None), f'{q.id}: falta el portal hacia {r.id}'
    assert abs(paginas[0].a) < 1e-6 and abs(paginas[-1].b - fin) < 1e-6, 'las páginas deben cubrir 0 → fin'
    migas = [[p.a, p.miga] for p in paginas if p.miga]
    lista, ovs, sfx = [], [], []
    for i, p in enumerate(paginas):
        sig = paginas[i + 1] if i + 1 < len(paginas) else None
        fn = p.b if p.b >= fin - 1e-3 else round(p.b + COLA, 2)
        nombre = f"{C['PRE']}{p.id}"
        ruta = os.path.join(C['OUT'], f'{nombre}.html')
        if not ids or any(p.id.startswith(x) for x in ids):
            open(ruta, 'w').write(pagina(p, sig, fin, mundo, T, migas))
        lista.append([ruta, round(fn - p.a, 3), os.path.join(C['OUT'], f'{nombre}.webm'), 3])
        ovs.append(dict(file=f"{C['REL']}/{nombre}.webm", html=f"{C['REL']}/{nombre}.html", start=round(p.a, 2), end=round(fn, 2), trimIn=0, scale=1, position='center'))
        sfx += p.sfx
    if not ids:
        json.dump(lista, open(os.path.join(C['OUT'], 'lista.json'), 'w'), indent=1, ensure_ascii=False)
        json.dump(ovs, open(os.path.join(C['OUT'], 'overlays.json'), 'w'), indent=1, ensure_ascii=False)
        json.dump(sorted(sfx, key=lambda e: e['t']), open(os.path.join(C['OUT'], 'efectos.json'), 'w'), indent=0, ensure_ascii=False)
    print(f"{len(paginas)} páginas · {len(sfx)} efectos · {C['OUT']}")
    return ovs
