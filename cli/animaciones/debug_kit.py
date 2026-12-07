"""Kit común de la serie «Debug» (debug/N): temas serios de devs, 100 % animado sobre la voz, vertical 1080×1920.

Solo resuelve rutas, palabras y escritura/captura; el estilo visual lo pone cada librería (página opaca con el contrato
__seek/__listo de capturar.ts). Tiempos: SIEMPRE segundos del video final (voz/voz-editada.wav).

    import debug_kit as D
    D.configura(1, 'depurador')        # debug/1/animaciones/depurador/, webm «d1-depurador-<id>.webm»
    D.W('madrugada'), D.frase('la IA nunca se cansa', fin=True)
    D.escribe([('p1-gancho', 0, 9.2, p1), …], FIN, subtitulos=lambda G, fin: MI_ESTILO.subtitulos(G, fin))
"""
import json, os, subprocess, sys, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
CAP = os.path.join(AQUI, 'capturar.ts')
COLA = .1
C = dict(n=0, estilo='', OUT='', REL='', VOZ='', WORK='', PRE='', PAL=None)


def configura(n, estilo, carpeta=None, pre=None):
    """carpeta / pre: para una variante que no pise las piezas aprobadas (p. ej. carpeta='lluvia-v2', pre='d3-lluvia2-')."""
    carpeta = carpeta or estilo
    C.update(n=n, estilo=estilo, PAL=None, PRE=pre or f'd{n}-{estilo}-')
    C['OUT'] = os.path.abspath(os.environ.get('SALIDA', os.path.expanduser(f'~/Documents/Videos/debug/{n}/animaciones/{carpeta}')))
    C['REL'] = os.environ.get('REL', f'debug/{n}/animaciones/{carpeta}')
    C['VOZ'] = os.path.expanduser(f'~/Documents/Videos/debug/{n}/voz')
    C['WORK'] = os.path.join(C['OUT'], '_html')


_norm = lambda s: unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode().strip('.,;:¿?¡!«»"…%')


def palabras():
    if C['PAL'] is None:
        C['PAL'] = [(_norm(w['word']), w['start'], w['end']) for w in json.load(open(os.path.join(C['VOZ'], 'palabras.json')))['words']]
    return C['PAL']


def grupos():
    return json.load(open(os.path.join(C['VOZ'], 'grupos.json')))


def W(palabra, desde=0.0, fin=False):
    """Inicio (o fin con fin=True) de la primera palabra que coincide a partir de `desde`."""
    for w, a, b in palabras():
        if a >= desde - .01 and w == _norm(palabra):
            return round(b if fin else a, 2)
    raise KeyError(f'{palabra} (desde {desde})')


def frase(texto, desde=0.0, fin=False):
    q = [_norm(x) for x in texto.split()]
    P = palabras()
    for i in range(len(P) - len(q) + 1):
        if P[i][1] >= desde - .01 and [P[i + j][0] for j in range(len(q))] == q:
            return round(P[i + len(q) - 1][2] if fin else P[i][1], 2)
    raise KeyError(f'{texto} (desde {desde})')


def escribe(paginas, fin, subtitulos=None, ids=None):
    """paginas = [(id, S0, S1, f)] contiguas; f() → html. Cada página sigue COLA s bajo la siguiente. subtitulos(G, fin) → html
    de la capa transparente (id «sub»). Escribe _html/*.html, overlays.json (corrida completa) y lote.json; captura salvo
    SOLO_HTML=1. ids (o argv) = solo esas páginas."""
    os.makedirs(C['WORK'], exist_ok=True)
    ids = list(ids if ids is not None else sys.argv[1:])
    todas = list(paginas) + ([('sub', 0.0, fin, lambda: subtitulos(grupos(), fin))] if subtitulos else [])
    lote, ovs = [], []
    for pid, a, b, f in todas:
        fn = b if b >= fin - .001 else round(b + COLA, 2)
        ruta = os.path.join(C['WORK'], f'{pid}.html')
        if not ids or any(pid.startswith(i) for i in ids):
            open(ruta, 'w').write(f())
            lote.append(dict(html=ruta, dur=round(fn - a, 3), out=os.path.join(C['OUT'], f"{C['PRE']}{pid}.webm")))
        ovs.append(dict(file=f"{C['REL']}/{C['PRE']}{pid}.webm", html=f"{C['REL']}/_html/{pid}.html", start=round(a, 2),
                        end=round(min(fn, fin), 2), trimIn=0, scale=1, position='center'))
    if not ids:
        json.dump(ovs, open(os.path.join(C['OUT'], 'overlays.json'), 'w'), indent=2, ensure_ascii=False)
    json.dump(lote, open(os.path.join(C['OUT'], 'lote.json'), 'w'), indent=2, ensure_ascii=False)
    print(f"{len(lote)} páginas en {C['WORK']}")
    if not os.environ.get('SOLO_HTML'):
        subprocess.run(['node', CAP, '--lote', os.path.join(C['OUT'], 'lote.json')], check=True)
    return ovs
