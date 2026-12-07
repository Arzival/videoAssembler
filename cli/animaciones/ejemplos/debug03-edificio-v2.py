"""Debug #03 · Programar se volvió más solitario — «Edificio» v2 (propuesta para comparar con debug03-lluvia-v2.py).
Mismo guion, misma voz, mismas placas y cifras; el mundo es el edificio de departamentos en corte:
  · el narrador tiene vida (ESC.vivo): teclea con brazos articulados lo que dice el chat, toma la taza, se recarga cuando la IA
    le da la razón y voltea hacia la pared del vecino; el vecino de al lado (cuarto 18) teclea solo, a 20 cm de pared, y en
    «casi no hablé con nadie» se levanta y se va: queda su silla vacía y su cuarto a oscuras (ESC.vacios);
  · la luz cuenta el día: atardecer que se va apagando, la noche cae en «ya se acabó el día» (la lámpara parpadea y prende),
    los pisos se apagan uno por uno hasta que en «más solitario» solo queda encendida la ventana del narrador; dos relámpagos
    secos («con nadie», «más solitario»);
  · el espectacular de la azotea es una placa dentro del mundo: «Nunca estás solo.» → «51 %» → «Te contesta todo.» y se apaga
    en «cómo estás»;
  · los 12 cuartos ámbar (la mitad de los que trabajan) en «la mitad de los profesionales»;
  · el chat del monitor dice lo que dice la voz («Tienes toda la razón.»); post-its en la pared que caen en «más solitario»;
  · la cámara nunca cruza muros, losas ni muebles: entra y sale del cuarto por el frente abierto del corte.
Escribe en debug/3/animaciones/edificio-v2 (d3-edificio2-*.webm).

    python3 cli/animaciones/ejemplos/debug03-edificio-v2.py [ids…]     (SOLO_HTML=1 → solo .html)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import debug_kit as D
import edificio as E
from edificio import placa, et, linea, N, puntos, pin, AMBAR, FRIO  # noqa: F401

D.configura(3, 'edificio', carpeta='edificio-v2', pre='d3-edificio2-')
W, F = D.W, D.frase
FIN = 67.6
APAGA = W('estas') + .7
NOCHE = W('cuenta', 32) - .3
VECINO = 18                      # cuarto de al lado (derecha del narrador)
VX = 3.156                       # x de su escritorio / silla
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

# planos (posición, objetivo, fov, foco, apertura) en metros del mundo. El cuarto del narrador: piso y 13.6, frente abierto en
# z 0, x −1.6…1.6; escritorio en x −.35, monitor (−.35, 14.68, −3.74), cabeza (−.35, 14.9, −2.75). Los tramos entran y salen
# por el frente abierto (revisado con el muestreo de la cámara: ningún punto intermedio cruza muros, losas ni muebles).
HOMBRO_CHAT = ([.08, 15.36, -1.8], [-.33, 14.72, -3.74], 36, 2.1, .012)     # sobre el hombro derecho, tele al chat
DOS_CUARTOS = ([1.7, 15.2, 10.8], [1.7, 14.85, -2.5], 50, 13.2, .0012)      # de frente: el narrador y el vecino, pared de por medio
EDIFICIO = ([-2.5, 14.5, 36], [0, 15, -1], 44, 37, .0004)                     # el edificio entero: todos solos frente a su monitor
ESPECTACULAR = ([5, 27.4, 22.5], [0, 27.3, -1.86], 36, 24.9, .0006)
GENERAL = ([-6, 22, 30], [0, 13.5, -1], 40, 32.5, .0005)                         # 3/4 alto desde la izquierda
TRES_CUARTOS = ([-.95, 15.25, -1.45], [-.3, 14.75, -3.4], 40, 2.05, .008)    # 3/4 de espaldas por la izquierda
TECLADO = ([-1.0, 15.1, -2.85], [-.3, 14.42, -3.36], 36, 1.1, .014)          # manos en el teclado, desde la izquierda
RECARGADO = ([1.05, 15.25, -1.55], [-.35, 14.72, -2.95], 40, 2.0, .008)       # desde el lado de la cama
RELOJ = ([-.62, 15.42, -2.95], [-1.36, 15.62, -3.95], 34, 1.26, .014)
VACIA = ([1.4, 15.0, 9.5], [1.4, 14.6, -2.6], 44, 12.2, .0012)                # la silla vacía del vecino y el narrador volteando
POSTITS = ([.68, 15.45, -2.75], [.68, 15.42, -4.0], 40, 1.25, .014)
SOLO = ([8, 24, 62], [0, 20.5, -1], 40, 64, .0003)                          # una sola ventana encendida
ESPALDA = ([.3, 15.3, -1.3], [-.35, 14.85, -3.6], 36, 2.4, .008)
HOMBRO_CODIGO = ([-.72, 15.36, -1.8], [-.3, 14.7, -3.74], 36, 2.1, .012)
ESPECTACULAR2 = ([4, 26.6, 21], [0, 26.6, -1.86], 38, 23.2, .0006)
FINAL = ([0, 13, 55], [0, 11.8, -1], 40, 56, .0003)                         # la ventana sola abajo, el espectacular arriba


def c(t, plano, dur, **kw):
    p = dict(zip(('pos', 'obj', 'fov', 'foco', 'ap'), plano)); p.update(kw)
    return [round(t, 2), p['pos'], p['obj'], p['fov'], p['foco'], p['ap'], dur]


ESC = dict(
    apaga=APAGA, vel=7, codigo=CODIGO, chatIA=1, chatPx=30,
    vivo=1, sorboTaza=[-.4, -.62],
    chat=[[-40, 'yo', 'revisa este hook'], [-39, 'ia', ''],
          [W('buenos') - .5, 'yo', 'buenos días :)'], [1.3, 'ia', '¡Buenos días! ¿En qué te ayudo?'],
          [W('todos', 18) + .2, 'yo', 'otra vez truena el inventario'], [20.6, 'ia', ''],
          [W('cuento') - .1, 'yo', 'te cuento: truena con tiendas vacías'], [23.2, 'ia', ''],
          [W('pregunto') - .1, 'yo', '¿por qué?'], [24.0, 'ia', ''],
          [W('explico') - .1, 'yo', 'mira, el hook carga después'], [25.2, 'ia', ''],
          [W('discuto') - .1, 'yo', 'no, eso no es, ya lo probé'], [W('claro') + .2, 'ia', 'Tienes toda la razón.'],
          [W('bueno', 35) + .2, 'yo', 'ok, seguimos'], [36.4, 'ia', ''],
          [W('y', 57.3) + .2, 'yo', '¿y esto otro?'], [58.6, 'ia', '']],
    tazas=[[-1, -.5, -.98], [W('cuento') + .2, .5, -1.0], [NOCHE - .1, -.66, -.8]],
    # el día se va sin que se dé cuenta: atardecer → noche de golpe en «ya se acabó el día»
    hora=[[0, 545], [1, 1105, 30.6], [NOCHE, 1295, 1.6]],
    amanecer=[[0, .5], [3, .3, 26], [NOCHE, 0, 1.8]],
    lampOn=W('acabo') + .1,
    rayos=[W('nadie', fin=True) + .05, W('solitario') + .25],
    ciudad=[[0, .8], [NOCHE, 1, 2], [W('nadie'), .6, 6], [W('solitario') - 1, .25, 3]],
    # los pisos se apagan de arriba abajo; en «más solitario» solo queda la ventana del narrador
    apagado=[W('nadie'), W('solitario') - .6], apagadoPisos=1,
    vacios=[[W('nadie') - .2, VECINO]],
    marcos=[W('mitad'), .09, W('yo', 17) - .1, -99, -98], marcosN=12,
    espect=W('como', 63) + .15,
    espTxt=[[0, 'C O N   I A', 'Nunca estás', 'solo.'],
            [W('51') - .15, 'STACK OVERFLOW · 2025', '51 %', 'de los profesionales la usa a diario', 210],
            [W('yo', 17), 'C O N   I A', 'Nunca estás', 'solo.'],
            [W('contesta'), 'C O N   I A', 'Te contesta', 'todo.']],
    cabeza=[[0, .15], [NOCHE + .3, .5, 1.6], [W('solitario') - .5, .7, 2], [W('estas') - .3, .85, 1.2]],
    recl=[[0, 0], [W('dice', 27) + .1, 1, 1.3], [W('bueno', 35) - .3, 0, 1.0], [W('yo', 50.5) + .4, .8, 2.2], [W('y', 57.3) - .4, 0, 1.2], [APAGA + .2, 1, 1.6]],
    mira=[[0, 0], [W('tus') - .1, -.6, .8], [W('hablas') + .2, 0, .9], [W('mis') + .2, -1.0, .9], [W('ni', 40.5) + .2, 0, 1.1],
          [W('pregunta', 62) - .5, -.7, .9]],
    sorbos=[[W('overflow') + 1.3, 2.4], [W('encuesta', 54) + .1, 2.6]],
    postits=[[W('preguntabas') + .05, 'pregúntale\nal de al lado', .57, 1.9, -3.985, .06, '', 1.45],
             [W('platicaban') + .05, 'platicar', .8, 1.84, -3.985, -.05, '#cfe6b8', 1.45],
             [W('reido') - .1, 'ja ja ja', .68, 1.66, -3.985, .04, '#f4c8b8', 1.45]],
    postitsCaen=W('yo', 50.5) + .1,
    cam=[
        [0, *HOMBRO_CHAT, 0],
        c(W('y', 1.8) - .2, DOS_CUARTOS, 2.6),                       # «y a tus compañeros…»: sale por el frente y aparece el vecino
        c(W('y', 4.8), EDIFICIO, 3.0),                                # «no eres el único»: el edificio entero
        c(W('es', 11.5) - .7, ESPECTACULAR, 1.8),                     # 51 % en el espectacular
        c(W('stack') - .2, GENERAL, 3.0),
        c(W('yo', 17) - .5, TRES_CUARTOS, 2.8),                       # entra por el frente al cuarto
        c(W('le', 21.5) - .4, TECLADO, 1.7),
        c(W('le', 23.9) + .2, HOMBRO_CODIGO, 2.0),                    # sin cruzar por detrás de la cabeza: sube por el mismo lado
        c(W('cosa', 29) - .2, RECARGADO, 2.4),
        c(W('cuando', 31.5) - .4, RELOJ, 1.2),
        c(W('casi', 33.5) + .1, DOS_CUARTOS, 1.5),                    # el vecino se levanta y se va
        c(W('mis') - .2, VACIA, 2.4),
        c(W('pero', 41.9) - .2, POSTITS, 2.6),
        c(W('a', 46.8), POSTITS, 3.4, pos=[.68, 15.44, -3.05], foco=.95),
        c(W('yo', 50.5) - .1, SOLO, 2.9),                             # una sola ventana encendida
        c(W('ojo') - .1, ESPALDA, 3.2),
        c(W('y', 57.3) - .1, HOMBRO_CODIGO, 2.0),
        c(W('contesta') - .3, ESPECTACULAR2, 2.4),                    # sale por el frente: «te contesta todo» en el espectacular
        c(W('pero', 62.2) - .3, FINAL, 2.0),                          # baja: la ventana sola; el anuncio se apaga en «cómo estás»
        c(W('nos', 64.5) - .1, FINAL, 3.0, pos=[0, 13.5, 63], foco=64),
    ],
)


def pg(S0, S1, *capas):
    return E.page(S0, round(S1 - S0, 3), list(capas), ESC, marca=('DEBUG', '#03'))


def md(txt, extra=''):
    return f'<div class="md" style="{extra}">{txt}</div>'


def ch(txt):
    return f'<div class="ch">{txt}</div>'


T2, T3, T4, T5, T6, T7, T8, T9, T10 = (W('y', 4.8) - .1, W('yo', 17) - .1, W('claro') - .1, W('cuando', 31.5) - .1, W('mis') - .1,
                                       W('pero', 41.9) - .1, W('yo', 50.5) - .1, W('y', 57.3) - .1, W('nos', 64.5) - .1)


def p1():
    return pg(0, T2,
              placa(W('buenos'), W('y', 1.8) + .5, 60, 330, 900, et('Buenos días') + md('Le saludas <b>a tu IA.</b>'), cls='velo'),
              placa(W('y', 1.8) + .5, T2 - .1, 60, 330, 900, ch('Y a tus compañeros…') + md('ni les <b>hablas.</b>', 'font-size:110px'), cls='velo'))


def p2():
    return pg(T2, T3,
              placa(W('no', 5.5), W('es', 11.5) - .1, 60, 330, 900, et('Si programas') + md('No eres <b>el único.</b>'), cls='velo'),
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
              placa(W('ya', 32.8), W('casi', 33.5) + .5, 60, 330, 900, et('Cuando me doy cuenta') + md('Ya se acabó <b>el día.</b>'), cls='velo'),
              placa(W('casi', 33.5) + .5, W('bueno', 35) - .1, 60, 330, 900, md('Casi no hablé <b>con nadie.</b>', 'font-size:84px'), cls='velo'),
              placa(W('bueno', 35), T6 - .1, 60, 330, 900, ch('Bueno…') + md('con Claude, <b>sí.</b>', 'font-size:120px'), cls='velo'))


def p6():
    return pg(T6, T7,
              pin(W('bien', 37.5), T7 - .1, [VX, 14.25, -2.45], '<span style="font-size:60px">Bien… supongo.</span>', dx=-520, dy=300),
              placa(W('mis'), W('la', 39.5) - .1, 60, 330, 900, md('¿Mis <b>compañeros?</b>'), cls='velo'),
              placa(W('la', 39.5), T7 - .1, 60, 330, 900, et('La verdad') + md('ni les <b>pregunto.</b>', 'font-size:110px'), cls='velo'))


def p7():
    return pg(T7, T8,
              placa(W('antes', 42), W('y', 45.3) - .1, 60, 300, 900, et('Antes') + md('Te atorabas y le preguntabas <b>al de al lado.</b>', 'font-size:64px'), cls='velo'),
              placa(W('y', 45.3), W('a', 46.8) - .1, 60, 300, 900, et('Y de paso') + md('<b>platicaban.</b>', 'font-size:84px'), cls='velo'),
              placa(W('a', 46.8), W('pero', 48) - .1, 60, 300, 900, md('A lo mejor no te resolvía <b>nada…</b>', 'font-size:64px'), cls='velo'),
              placa(W('pero', 48), T8 - .1, 60, 300, 900, md('pero ya te habías <b>reído.</b>', 'font-size:84px'), cls='velo'))


def p8():
    return pg(T8, T9,
              placa(W('yo', 50.5), W('ojo') - .1, 60, 330, 900, et('Yo siento que') + md('Programar se volvió <b>más solitario.</b>'), cls='velo'),
              placa(W('ojo'), T9 - .1, 60, 330, 900, et('Ojo') + md('La encuesta <b>no dice eso.</b>', 'font-size:84px'), cls='velo'),
              placa(W('lo', 56), T9 - .1, 60, 1060, 900, md('Lo digo <b>yo.</b>', 'font-size:130px'), cls='velo'))


def p9():
    return pg(T9, T10,
              placa(W('algo', 57.3), W('pero', 62.2) - .1, 60, 330, 900, et('Algo muy claro') + md('La IA te contesta <b>absolutamente todo.</b>', 'font-size:84px'), cls='velo'),
              placa(W('pero', 62.2), T10 - .1, 60, 1060, 900, ch('Pero no te pregunta') + md('<b>cómo estás.</b>', 'font-size:120px'), cls='velo'))


def p10():
    return pg(T10, FIN, E.tarjeta_final(W('nos', 64.5), 3))


PAGINAS = [('p1-gancho', 0, T2, p1), ('p2-mitad', T2, T3, p2), ('p3-claude', T3, T4, p3), ('p4-razon', T4, T5, p4), ('p5-nadie', T5, T6, p5),
           ('p6-companeros', T6, T7, p6), ('p7-antes', T7, T8, p7), ('p8-solitario', T8, T9, p8), ('p9-como-estas', T9, T10, p9), ('p10-final', T10, FIN, p10)]

# efectos solo para las animaciones, discretos. Sin sonidos de fondo continuos.
for t_ in (W('buenos'), W('y', 1.8) + .5, W('no', 5.5), W('mitad'), W('es', 11.5), W('stack'), W('yo', 17), W('antes', 19), W('cuento'), W('pregunto'), W('explico'),
           W('discuto'), W('dice', 27), W('cosa', 29), W('ya', 32.8), W('casi', 33.5) + .5, W('bueno', 35), W('mis'), W('bien', 37.5), W('la', 39.5), W('antes', 42),
           W('y', 45.3), W('a', 46.8), W('pero', 48), W('yo', 50.5), W('ojo'), W('lo', 56), W('algo', 57.3), W('pero', 62.2), W('nos', 64.5)):
    S(t_, 'placa', g=.6)
for i in range(0, 51, 5):
    S(W('mitad') + i * .012, 'tic_suave', g=.5)
for i in range(ESC['marcosN']):
    S(ESC['marcos'][0] + i * ESC['marcos'][1], 'tic_suave', g=.35)   # cada cuarto ámbar
for t0_, quien, txt in ESC['chat']:
    if quien == 'yo' and t0_ >= 0:
        S(t0_, 'tecla_suave', max(.4, len(txt) / 20), g=.65)
for t0_, *_ in ESC['espTxt'][1:]:
    S(t0_, 'clic', g=.5)                                             # el espectacular cambia de anuncio
S(W('51'), 'sub', g=.8); S(ESC['espect'] - .3, 'clic', g=.6)
S(ESC['lampOn'], 'clic', g=.7)
for t_ in ESC['rayos']:
    S(t_, 'sub', g=1)
for i, p_ in enumerate(ESC['postits']):
    S(p_[0], 'papel', g=.6); S(ESC['postitsCaen'] + i * .45, 'hoja', g=.5)

if __name__ == '__main__':
    os.makedirs(D.C['OUT'], exist_ok=True)
    json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(D.C['OUT'], 'efectos.json'), 'w'), indent=0)
    ovs = D.escribe(PAGINAS, FIN, subtitulos=lambda G, fin: E.subtitulos(G, fin))
    lote = json.load(open(os.path.join(D.C['OUT'], 'lote.json')))
    if not sys.argv[1:]:   # lista para granja.py: [html, dur, salida, nivel] (3 = WebGL pesado; 1 = la capa de subtítulos)
        json.dump([[r['html'], r['dur'], r['out'], 1 if r['html'].endswith('/sub.html') else 3] for r in lote],
                  open(os.path.join(D.C['OUT'], 'lista.json'), 'w'), indent=1, ensure_ascii=False)
    print(f'FIN {FIN} · {len(SFX)} efectos')
