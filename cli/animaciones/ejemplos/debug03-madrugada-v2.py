"""Debug #03 · Programar se volvió más solitario — «Madrugada» v2 (propuesta para comparar; mismo guion, voz, cifras y
páginas que debug03-lluvia-v2.py, con las mejoras de la v2 llevadas al cuarto de Madrugada):
  · el dev tiene vida (ESC.vivo): teclea con brazos articulados, trae audífonos (se lee cuando voltea), toma de la taza, se
    recarga con las manos en la nuca cuando la IA le da la razón y voltea a ver la silla vacía (ESC.sillaVacia);
  · la luz cuenta el día con lo que tiene Madrugada: cielo de mañana que se va apagando, la noche cae en «ya se acabó el día»
    (las ventanas de la ciudad se prenden, la lámpara parpadea y prende) y, en «con nadie» y «más solitario», los faros de un
    coche que pasa barren el cuarto (equivalente a los relámpagos de Lluvia);
  · «la mitad la usa todos los días»: en la ciudad, el 51 % de las ventanas se pone azul de monitor (ESC.ventanas / ESC.azul);
  · el monitor dice lo que dice la voz (ESC.chatIA, letra grande), post-its en el marco del monitor que se despegan y caen al
    escritorio en «más solitario», y «¿cómo estás?» escrito en el vaho de la ventana al final;
  · cámara con intención que no cruza muebles ni al dev (los tramos se revisaron punto por punto).
Escribe en debug/3/animaciones/madrugada-v2 (d3-madrugada2-*.webm); no toca nada aprobado.

    python3 cli/animaciones/ejemplos/debug03-madrugada-v2.py [ids…]     (SOLO_HTML=1 → solo .html)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import debug_kit as D
import madrugada as M
from madrugada import placa, et, linea, N, puntos, pin, AMBAR, FRIO

D.configura(3, 'madrugada', carpeta='madrugada-v2', pre='d3-madrugada2-')
W, F = D.W, D.frase
FIN = 67.6
APAGA = W('estas') + .7
NOCHE = W('cuenta', 32) - .3
SFX = []


def S(t, tipo, dur=None, g=1, f=None):
    SFX.append({'t': round(t, 3), 'tipo': tipo, 'g': g, **({'dur': round(dur, 3)} if dur else {}), **({'f': f} if f else {})})


CODIGO = [
    "export function useInventario(tienda: string) {", "  const [items, setItems] = useState<Item[]>([])",
    "  useEffect(() => { api.items(tienda).then(setItems) }, [tienda])", "  return items", "}", "",
    "// ¿por qué truena con tiendas vacías?", "export function total(items: Item[]) {", "  if (!items.length) return 0",
    "  return items.reduce((s, i) => s + i.precio * i.cant, 0)", "}", "", "describe('total', () => {",
    "  it('regresa 0 sin items', () => expect(total([])).toBe(0))", "})", "",
    "const cola = new Queue('correos')", "cola.process(async job => enviaCorreo(job.data))", "// TODO: reintentos",
]

# Escena (metros): dev sentado en x 0 mirando a −z; escritorio x ±.85, z −1.28…−.56, superficie y .76; monitor x ±.34,
# y .87–1.29, z −1.13; ventana x .95–1.85, y .95–2.15, z −1.5; muro izquierdo x −1.6; silla vacía en (.95, .3).
# planos (posición, objetivo, fov, foco, apertura)
HOMBRO_CHAT = ([-.12, 1.6, .28], [-.14, 1.02, -1.12], 28, 1.5, .016)     # sobre el hombro izquierdo, tele al chat
HOMBRO_CODIGO = ([.06, 1.62, .3], [-.1, 1.0, -1.12], 30, 1.5, .014)     # sobre el hombro derecho
DOS_SILLAS = ([.5, 1.5, 2.4], [.45, 1.0, -1.0], 48, 2.6, .005)           # general de espaldas: el dev y la silla vacía
VENTANA_51 = ([1.4, 1.55, -.32], [1.4, 1.55, -1.56], 46, 1.24, .012)     # la ciudad por la ventana
GENERAL = ([1.9, 2.3, 2.0], [.25, .95, -.75], 46, 3.2, .005)             # gran general desde la esquina
GENERAL_IZQ = ([-1.15, 2.25, 2.7], [.35, .9, -1.0], 44, 3.7, .004)       # gran general desde la otra esquina
TRES_CUARTOS = ([-1.2, 1.35, .4], [.1, 1.05, -1.0], 40, 1.9, .008)       # 3/4 de espaldas por la izquierda
TECLADO = ([-.6, 1.32, -.36], [0, .84, -.74], 40, .82, .014)                # manos en el teclado, desde la izquierda
RECARGADO = ([1.0, 1.55, 1.3], [0, 1.05, -.5], 40, 2.0, .007)      # se recarga; la silla vacía en primer término            # se recarga (manos en la nuca)
RELOJ = ([.47, .95, -.56], [.6, .785, -1.0], 32, .47, .02)
VACIA = ([.3, 1.4, 1.9], [.95, .8, .3], 40, 1.8, .008)               # la silla del compañero
POSTITS = ([-.6, 1.24, -.5], [-.34, 1.16, -1.11], 36, .67, .016)       # post-its en el marco del monitor
ESPALDA = ([.75, 1.55, 1.2], [.05, 1.15, -1.0], 36, 1.4, .008)
VAHO = ([-.55, 1.48, .5], [1.58, 1.55, -1.5], 30, 2.75, .007)             # el dev en primer término y la ventana con el vaho
FINAL = ([.6, 1.6, 1.9], [.5, 1.15, -1.4], 40, 3.3, .005)


def c(t, plano, dur, **kw):
    p = dict(zip(('pos', 'obj', 'fov', 'foco', 'ap'), plano)); p.update(kw)
    return [round(t, 2), p['pos'], p['obj'], p['fov'], p['foco'], p['ap'], dur]


ESC = dict(
    apaga=APAGA, vel=7, codigo=CODIGO, chatIA=1, chatPx=30,
    vivo=1, contraluz=3, luzVacia=12, sillaVacia=[.95, .3, .6], sorboTaza=[-.45, -.72],
    chat=[[-40, 'yo', 'revisa este hook'], [-39, 'ia', ''],
          [W('buenos') - .5, 'yo', 'buenos días :)'], [1.3, 'ia', '¡Buenos días! ¿En qué te ayudo?'],
          [W('todos', 18) + .2, 'yo', 'otra vez truena el inventario'], [20.6, 'ia', ''],
          [W('cuento') - .1, 'yo', 'te cuento: truena con tiendas vacías'], [23.2, 'ia', ''],
          [W('pregunto') - .1, 'yo', '¿por qué?'], [24.0, 'ia', ''],
          [W('explico') - .1, 'yo', 'mira, el hook carga después'], [25.2, 'ia', ''],
          [W('discuto') - .1, 'yo', 'no, eso no es, ya lo probé'], [W('claro') + .2, 'ia', 'Tienes toda la razón.'],
          [W('bueno', 35) + .2, 'yo', 'ok, seguimos'], [36.4, 'ia', ''],
          [W('y', 57.3) + .2, 'yo', '¿y esto otro?'], [58.6, 'ia', '']],
    tazas=[[-1, .42, -1.0], [W('cuento') + .2, .3, -.95], [NOCHE - .1, -.46, -1.0], [NOCHE, .3, -1.18]],
    # el día se va sin que se dé cuenta: mañana → tarde gris → noche de golpe
    hora=[[0, 545], [1, 1105, 30.6], [NOCHE, 1295, 1.6]],
    amanecer=[[0, .8], [3, .42, 26], [NOCHE, 0, 1.8]],
    # ciudad: de día pocas ventanas; en «la mitad» se prenden todas y el 51 % se pone azul de monitor; de noche se prenden
    # y al final se van apagando (nadie)
    ventanas=[[0, .22], [W('mitad') - .2, 1, .8], [W('stack') + 1.2, .3, 2], [NOCHE, .85, 2.2], [W('yo', 50.5), .45, 4], [APAGA - 1, .12, 3]],
    azul=[[0, 0], [W('mitad'), .51, W('51') + .9 - W('mitad')], [W('stack') + 1.2, .08, 2]],
    lampOn=W('acabo') + .1,
    faros=[W('nadie', fin=True) - .2, W('solitario') - .1], faroI=900,
    empanado=[[0, 0], [W('pero', 62.2) - 2, .9, 2]],
    vaho=[[W('pregunta', 62) - .4, 1.2, '¿cómo\nestás?', .66, .32, .1]],
    cabeza=[[0, .15], [NOCHE + .3, .5, 1.6], [W('solitario') - .5, .7, 2], [W('estas') - .3, .85, 1.2]],
    recarga=[[0, 0], [W('dice', 27) + .1, 1, 1.3], [W('bueno', 35) - .3, 0, 1.0], [W('yo', 50.5) + .4, .8, 2.2], [W('y', 57.3) - .4, 0, 1.2], [APAGA + .2, 1, 1.6]],
    nuca=[[0, 0], [W('dice', 27) + .2, 1, 1.3], [W('cuando', 31.5) - .6, 0, 1.0]],
    mira=[[0, 0], [W('tus') - .1, -.55, .8], [W('hablas') + .2, 0, .9], [W('mis') + .2, -.95, .9], [W('ni', 40.5) + .2, 0, 1.1],
          [W('pregunta', 62) - .5, -.45, .9]],
    sorbos=[[W('overflow') + 1.3, 2.4], [W('encuesta', 54) + .1, 2.6]],
    postits=[[W('preguntabas') + .05, 'pregúntale\nal de al lado', -.37, 1.19, -1.108, .06, '', 1.25],
             [W('platicaban') + .05, 'platicar', -.38, 1.055, -1.107, -.07, '#cfe6b8', 1.2],
             [W('reido') - .1, 'ja ja ja', -.27, .93, -1.106, .05, '#f4c8b8', 1.15]],
    postitsCaen=W('yo', 50.5) + .1,
    cam=[
        [0, *HOMBRO_CHAT, 0],
        c(W('y', 1.8) - .2, DOS_SILLAS, 2.6),                                   # «y a tus compañeros…»: aparece la silla vacía
        c(W('y', 4.8), ([1.4, 1.6, 1.0], [1.4, 1.5, -1.5], 38, 2.5, .006), 4.5),   # avanza despacio hacia la ventana
        c(W('es', 11.5) - .7, VENTANA_51, 1.8),
        c(W('stack') - .2, GENERAL, 3.0),
        c(W('yo', 17) - .5, TRES_CUARTOS, 2.8),
        c(W('le', 21.5) - .4, TECLADO, 1.7),
        c(W('le', 23.9) + .2, HOMBRO_CHAT, 2.0),
        c(W('dice', 27) + .65, RECARGADO, 2.2),
        c(W('cuando', 31.5) - .4, RELOJ, 1.2),
        c(W('casi', 33.5) + .1, DOS_SILLAS, 1.5),
        c(W('mis') - .2, VACIA, 2.4),
        c(W('pero', 41.9) - .2, ([-1.0, 1.45, .3], [-.36, 1.05, -1.11], 36, 1.6, .01), 1.4),   # rodea por la izquierda
        c(W('antes', 42) + .9, POSTITS, 2.4),
        c(W('a', 46.8), POSTITS, 3.4, pos=[-.54, 1.22, -.62], foco=.55),
        c(W('yo', 50.5) - .1, GENERAL_IZQ, 3.6),
        c(W('ojo') - .1, ESPALDA, 3.2),
        c(W('y', 57.3) - .1, HOMBRO_CODIGO, 2.4),
        c(W('pero', 62.2) - .3, VAHO, 1.7),
        c(W('nos', 64.5) - .4, FINAL, 2.0),
    ],
)


def pg(S0, S1, *capas):
    return M.page(S0, round(S1 - S0, 3), list(capas), ESC, marca=('DEBUG', '#03'))


def md(txt, extra=''):
    return f'<div class="md" style="{extra}">{txt}</div>'


def ch(txt):
    return f'<div class="ch">{txt}</div>'


T2, T3, T4, T5, T6, T7, T8, T9, T10 = (W('y', 4.8) - .1, W('yo', 17) - .1, W('claro') - .1, W('cuando', 31.5) - .1, W('mis') - .1,
                                       W('pero', 41.9) - .1, W('yo', 50.5) - .1, W('y', 57.3) - .1, W('nos', 64.5) - .1)


def p1():
    return pg(0, T2,
              placa(W('buenos'), W('y', 1.8) + .2, 60, 330, 900, et('Buenos días') + md('Le saludas <b>a tu IA.</b>'), cls='velo'),
              placa(W('y', 1.8) + .5, T2 - .1, 60, 330, 900, ch('Y a tus compañeros…') + md('ni les <b>hablas.</b>', 'font-size:110px'), cls='velo'))


def p2():
    return pg(T2, T3,
              placa(W('no', 5.5), W('es', 11.5) - .3, 60, 330, 900, et('Si programas') + md('No eres <b>el único.</b>'), cls='velo'),
              placa(W('mitad'), W('es', 11.5) - .1, 60, 1110, 900, ch('La <b>mitad</b> de los profesionales') + md('la usa <b>todos los días.</b>', 'font-size:72px'), cls='velo'),
              puntos(W('mitad'), W('es', 11.5) - .1, 200, 590, 100, 10, d=36, gap=14, ritmo=.012, encendidos=51),
              placa(W('es', 11.5), T3 - .1, 60, 330, 900,
                    et('Uso diario de IA') + f'<div class="gr ac">{N([[0, 0], [W("51"), 51, .9]])}<small>%</small></div>' + ch('de los profesionales'), cls='velo'),
              placa(W('stack'), T3 - .1, 60, 1060, 900, et('Fuente') + md('Encuesta de <b>Stack Overflow</b> 2025', 'font-size:64px'), cls='velo'))


def p3():
    return pg(T3, T4,
              placa(W('yo', 17), W('le', 21.5) - .1, 60, 330, 900, et('Yo') + md('A Claude le escribo <b>todos los días.</b>'), cls='velo'),
              placa(W('antes', 19), W('le', 21.5) - .1, 60, 1060, 900, ch('antes que a <b>cualquier persona.</b>'), cls='velo'),
              placa(W('cuento'), T4 - .1, 60, 330, 420, et('Le…') + md('cuento', 'font-size:72px'), cls='velo'),
              placa(W('pregunto'), T4 - .1, 540, 330, 420, et('le') + md('pregunto', 'font-size:72px'), cls='velo'),
              placa(W('explico'), T4 - .1, 60, 540, 420, et('le') + md('explico', 'font-size:72px'), cls='velo'),
              placa(W('discuto'), T4 - .1, 540, 540, 460, et('y hasta') + md('<b>discuto.</b>', 'font-size:72px'), cls='velo'))


def p4():
    return pg(T4, T5,
              placa(W('dice', 27), T5 - .1, 60, 330, 900, et('Claro') + md('«Tienes toda <b>la razón.</b>»'), cls='velo'),
              placa(W('cosa', 29), T5 - .1, 60, 1060, 900, ch('En mi trabajo…') + md('eso <b>no pasa.</b>', 'font-size:110px'), cls='velo'))


def p5():
    return pg(T5, T6,
              placa(W('ya', 32.8), W('casi', 33.5) + .2, 60, 330, 900, et('Cuando me doy cuenta') + md('Ya se acabó <b>el día.</b>'), cls='velo'),
              placa(W('casi', 33.5) + .5, W('bueno', 35) - .3, 60, 330, 900, md('Casi no hablé <b>con nadie.</b>', 'font-size:84px'), cls='velo'),
              placa(W('bueno', 35), T6 - .1, 60, 330, 900, ch('Bueno…') + md('con Claude, <b>sí.</b>', 'font-size:120px'), cls='velo'))


def p6():
    return pg(T6, T7,
              pin(W('bien', 37.5), T7 - .1, [.95, .52, .3], '<span style="font-size:60px">Bien… supongo.</span>', dx=-420, dy=-300),
              placa(W('mis'), W('la', 39.5) - .3, 60, 330, 900, md('¿Mis <b>compañeros?</b>'), cls='velo'),
              placa(W('la', 39.5), T7 - .1, 60, 330, 900, et('La verdad') + md('ni les <b>pregunto.</b>', 'font-size:110px'), cls='velo'))


def p7():
    return pg(T7, T8,
              placa(W('antes', 42), W('y', 45.3) - .3, 60, 300, 900, et('Antes') + md('Te atorabas y le preguntabas <b>al de al lado.</b>', 'font-size:64px'), cls='velo'),
              placa(W('y', 45.3), W('a', 46.8) - .3, 60, 300, 900, et('Y de paso') + md('<b>platicaban.</b>', 'font-size:84px'), cls='velo'),
              placa(W('a', 46.8), W('pero', 48) - .3, 60, 300, 900, md('A lo mejor no te resolvía <b>nada…</b>', 'font-size:64px'), cls='velo'),
              placa(W('pero', 48), T8 - .1, 60, 300, 900, md('pero ya te habías <b>reído.</b>', 'font-size:84px'), cls='velo'))


def p8():
    return pg(T8, T9,
              placa(W('yo', 50.5), W('ojo') - .3, 60, 330, 900, et('Yo siento que') + md('Programar se volvió <b>más solitario.</b>'), cls='velo'),
              placa(W('ojo'), T9 - .1, 60, 330, 900, et('Ojo') + md('La encuesta <b>no dice eso.</b>', 'font-size:84px'), cls='velo'),
              placa(W('lo', 56), T9 - .1, 60, 1060, 900, md('Lo digo <b>yo.</b>', 'font-size:130px'), cls='velo'))


def p9():
    return pg(T9, T10,
              placa(W('algo', 57.3), W('pero', 62.2) - .1, 60, 330, 900, et('Algo muy claro') + md('La IA te contesta <b>absolutamente todo.</b>', 'font-size:84px'), cls='velo'),
              placa(W('pero', 62.2), T10 - .1, 60, 1060, 900, ch('Pero no te pregunta') + md('<b>cómo estás.</b>', 'font-size:120px'), cls='velo'))


def p10():
    return pg(T10, FIN, M.tarjeta_final(W('nos', 64.5), 3))


PAGINAS = [('p1-gancho', 0, T2, p1), ('p2-mitad', T2, T3, p2), ('p3-claude', T3, T4, p3), ('p4-razon', T4, T5, p4), ('p5-nadie', T5, T6, p5),
           ('p6-companeros', T6, T7, p6), ('p7-antes', T7, T8, p7), ('p8-solitario', T8, T9, p8), ('p9-como-estas', T9, T10, p9), ('p10-final', T10, FIN, p10)]

# efectos solo para las animaciones, discretos. Sin sonidos de fondo continuos.
for t_ in (W('buenos'), W('y', 1.8) + .5, W('no', 5.5), W('mitad'), W('es', 11.5), W('stack'), W('yo', 17), W('antes', 19), W('cuento'), W('pregunto'), W('explico'),
           W('discuto'), W('dice', 27), W('cosa', 29), W('ya', 32.8), W('casi', 33.5) + .5, W('bueno', 35), W('mis'), W('bien', 37.5), W('la', 39.5), W('antes', 42),
           W('y', 45.3), W('a', 46.8), W('pero', 48), W('yo', 50.5), W('ojo'), W('lo', 56), W('algo', 57.3), W('pero', 62.2), W('nos', 64.5)):
    S(t_, 'placa', g=.6)
for i in range(0, 51, 5):
    S(W('mitad') + i * .012, 'tic_suave', g=.5)
for t0_, quien, txt in ESC['chat']:
    if quien == 'yo' and t0_ >= 0:
        S(t0_, 'tecla_suave', max(.4, len(txt) / 20), g=.65)
S(W('51'), 'sub', g=.8); S(W('pregunta', 62) - .4, 'sub', g=.8)
S(ESC['lampOn'], 'clic', g=.7)
for t_ in ESC['faros']:
    S(t_, 'sub', g=1)
for i, p_ in enumerate(ESC['postits']):
    S(p_[0], 'papel', g=.6); S(ESC['postitsCaen'] + i * .45, 'hoja', g=.5)

if __name__ == '__main__':
    os.makedirs(D.C['OUT'], exist_ok=True)
    json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(D.C['OUT'], 'efectos.json'), 'w'), indent=0)
    ovs = D.escribe(PAGINAS, FIN, subtitulos=lambda G, fin: M.subtitulos(G, fin))
    lote = json.load(open(os.path.join(D.C['OUT'], 'lote.json')))
    if not sys.argv[1:]:   # lista para granja.py: [html, dur, salida, nivel] (3 = WebGL pesado; 1 = la capa de subtítulos)
        json.dump([[r['html'], r['dur'], r['out'], 1 if r['html'].endswith('/sub.html') else 3] for r in lote],
                  open(os.path.join(D.C['OUT'], 'lista.json'), 'w'), indent=1, ensure_ascii=False)
    print(f'FIN {FIN} · {len(SFX)} efectos')
