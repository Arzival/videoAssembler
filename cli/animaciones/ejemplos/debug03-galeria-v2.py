"""Debug #03 · Programar se volvió más solitario — «Galería» v2 (propuesta para comparar; mismo guion, voz, cifras y placas que
debug03-lluvia-v2.py, puesto en el museo de noche con las mejoras de la v2 de Lluvia):
  · la instalación principal es la vitrina con el dev y, junto a él, el escritorio vacío del compañero (ESC.vecino) con su
    silla echada para atrás y sus post-its («¿café?», «ja ja ja») en el monitor apagado; el dev tiene vida (ESC.vivo): teclea,
    toma la taza, se recarga cuando la IA le da la razón y voltea a ver la silla vacía en «¿mis compañeros?»;
  · el museo cuenta el día: abre con la sala llena de visitantes que platican entre ellos (ESC.visitantes) y el reloj de muro
    corre; se van saliendo sin que el dev se dé cuenta, en «ya se acabó el día» se apagan de golpe los tubos del techo
    (ESC.techo), el último visitante sale solo por la puerta iluminada (ESC.puerta) y se apaga;
  · «la mitad de los profesionales»: un videoarte de 100 pantallas (ESC.muro) se prende en ola y en «51 %» se apagan 49;
  · «antes»: un diorama de la oficina de antes con monitores de tubo (ESC.antes); los dos se voltean, platican y se ríen; en
    «más solitario» se apaga el cenital del compañero y los tubos parpadean sobre la sala vacía (ESC.golpes);
  · el chat dice lo que dice la voz («Tienes toda la razón.»), y «¿cómo estás?» se escribe en vinil sobre el vidrio (ESC.rotulos);
  · la cámara nunca cruza la vitrina, el diorama ni a nadie (los tramos se revisaron punto por punto).
Escribe en debug/3/animaciones/galeria-v2 (d3-galeria2-*.webm); no toca piezas aprobadas.

    python3 cli/animaciones/ejemplos/debug03-galeria-v2.py [ids…]     (SOLO_HTML=1 → solo .html)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import debug_kit as D
import galeria as M
from galeria import placa, et, N, pin

D.configura(3, 'galeria', carpeta='galeria-v2', pre='d3-galeria2-')
W, F = D.W, D.frase
FIN = 67.6
APAGA = W('estas') + .7
NOCHE = W('cuenta', 32) - .3
ACABO = W('acabo')
SOLO = W('solitario')
T_FIN = W('nos', 64.5)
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

# sala: vitrina A en (0, −2.6) con el dev en x −.55 y el escritorio vacío en x .6; puerta de salida en x −3.2 del muro del
# fondo; videoarte de 100 pantallas en x 5.6; diorama «antes» en (10.5, −2.6); banca en (9.5, .6).
DEV_X, VEC_X = -.55, .6
CABEZA = [DEV_X, 1.5, -2.64]
PUERTA_X = -3.2
SALIDA = [[PUERTA_X, -4.9], [PUERTA_X, -6.3], [-6.2, -6.3]]   # cruzan la puerta y doblan por el pasillo
ANTES_X = 10.5

# planos (posición, objetivo, fov, foco, apertura). Ningún plano entra a la vitrina (vidrio en x ±1.3, z −3.55…−1.65) ni al
# diorama (x 9.15…11.85, z −3.6…−1.6); los tramos se revisaron punto por punto contra esas cajas y contra el público.
HOMBRO = ([.25, 1.75, -1.42], [-.6, 1.31, -3.32], 22, 2.1, .006)        # sobre el hombro, a través del vidrio, tele a la pantalla
TRES_CUARTOS = ([2.3, 1.75, .6], [-.05, 1.2, -2.6], 40, 4.0, .004)        # el dev, la silla vacía y el público platicando
MURO51 = ([5.6, 1.8, 1.4], [5.6, 2.15, -5.4], 50, 6.7, .002)
MURO51_C = ([5.6, 1.9, -.2], [5.6, 1.75, -5.4], 48, 5.2, .003)
REGRESO = ([0, 1.8, .4], [.05, 1.15, -2.7], 46, 3.2, .003)
TECLADO = ([-.15, 1.34, -1.45], [-.55, 1.07, -3.0], 22, 1.6, .016)
RECARGADO = ([-1.95, 1.62, -2.95], [-.55, 1.32, -2.6], 34, 1.45, .006)   # de lado, por fuera del vidrio izquierdo
LADO = ([-1.7, 1.75, -1.3], [-.55, 1.3, -2.75], 36, 1.9, .005)          # paso por fuera de la esquina de la vitrina
SUBE = ([-1.75, 2.1, -1.35], [-.3, 2.6, -4.0], 36, 3.0, .004)
RELOJ = ([.3, 2.55, -1.3], [0, 3.5, -5.5], 38, 4.3, .004)
GENERAL = ([4.6, 2.5, 3.6], [-1.3, 1.15, -3.3], 46, 7.6, .0015)
VACIA = ([1.0, 1.9, -.2], [-.1, 1.05, -2.5], 48, 2.5, .004)
DIORAMA = ([ANTES_X, 1.75, .5], [ANTES_X, 1.15, -2.5], 36, 3.1, .004)
DIORAMA_C = ([ANTES_X, 2.3, -.3], [ANTES_X, .95, -2.55], 44, 2.6, .005)
POSTITS = ([.95, 1.85, -1.1], [.55, 1.2, -3.3], 30, 2.3, .006)
VINIL = ([-.45, 1.6, .2], [-.55, 1.55, -2.6], 30, 1.86, .008)        # el vinil del vidrio en foco, el dev detrás
FINAL = ([.3, 2.1, 2.8], [-.1, 1.2, -2.6], 40, 5.5, .003)


def c(t, plano, dur, **kw):
    p = dict(zip(('pos', 'obj', 'fov', 'foco', 'ap'), plano)); p.update(kw)
    return [round(t, 2), p['pos'], p['obj'], p['fov'], p['foco'], p['ap'], dur]


def foco(*k):
    return [[0, 0]] + [list(x) for x in k]


APAGADO = [T_FIN + .1 + i * .22 for i in range(5)]
ESC = dict(
    apaga=APAGA, vel=7, codigo=CODIGO, chatIA=1, chatPx=30,
    ocultar=['B', 'C', 'D', 'E', 'F', 'G'], mini=[999, 0], alto=dict(creian=[[0, 0]], sin=[[0, 0]], con=[[0, 0]]),   # piezas de Debug #01 que aquí no van
    cedulaA=['Buenos días', 'Instalación · 2025', ['Un escritorio, una IA', 'y la silla del de al lado.']],
    vecino=dict(dev=DEV_X, x=VEC_X, silla=[.2, .3, -.65]),
    reloj=[0, 3.55], puerta=dict(x=PUERTA_X, w=1.4, h=2.6, luz=[[0, 1], [36.2, 0, .15]]),
    vivo=1, sorboTaza=[-.42, -.86],
    chat=[[-40, 'yo', 'revisa este hook'], [-39, 'ia', ''],
          [W('buenos') - .5, 'yo', 'buenos días :)'], [1.3, 'ia', '¡Buenos días! ¿En qué te ayudo?'],
          [W('todos', 18) + .2, 'yo', 'otra vez truena el inventario'], [20.6, 'ia', ''],
          [W('cuento') - .1, 'yo', 'te cuento: truena con tiendas vacías'], [23.2, 'ia', ''],
          [W('pregunto') - .1, 'yo', '¿por qué?'], [24.0, 'ia', ''],
          [W('explico') - .1, 'yo', 'mira, el hook carga después'], [25.2, 'ia', ''],
          [W('discuto') - .1, 'yo', 'no, eso no es, ya lo probé'], [W('claro') + .2, 'ia', 'Tienes toda la razón.'],
          [W('bueno', 35) + .2, 'yo', 'ok, seguimos'], [36.4, 'ia', ''],
          [W('y', 57.3) + .2, 'yo', '¿y esto otro?'],
          [58.5, 'ia', 'Claro. Aquí tienes todo: la causa, la solución, tres alternativas, las pruebas y un resumen.']],
    tazas=[[-1, -.5, -1.02], [W('cuento') + .2, .45, -.97]],
    sorbos=[[W('cosa', 29) + .1, 2.4], [W('encuesta', 54) + .1, 2.6]],
    recarga=[[0, 0], [W('dice', 27) + .1, 1, 1.3], [W('cuando', 31.5) - .3, 0, 1.0], [W('yo', 50.5) + .4, .8, 2.2],
             [W('y', 57.3) - .4, 0, 1.2], [APAGA + .2, 1, 1.6]],
    mira=[[0, 0], [W('mis') + .1, -.85, .8], [W('ni', 40.5) + .2, 0, 1.0], [W('pero', 53.4), -.6, 1.0], [W('y', 57.3) - .3, 0, .8]],
    cabezaA=[[0, .1], [NOCHE + .3, .4, 1.6], [SOLO - .5, .55, 2]],
    hora=[[0, 600], [1, 1035, 30.4], [NOCHE, 1145, 1.4]],
    techo=[[0, 1], [ACABO, 0, .15]],
    golpes=[W('nadie', fin=True) + .05, SOLO + .25],
    sala=[[0, 1], [ACABO, .45, .3], [T_FIN + 1.2, 0, 1.6]],
    focoReloj=foco([W('cuando', 31.5) - .3, 1, .3], [W('casi', 33.5) + .6, 0, .4]),
    focos=dict(
        A=[[0, 1], [APAGADO[4], 0, .25]],
        V=foco([W('companeros') - .2, 1, .25], [W('ni', 3) + .8, .4, 1.0], [W('mis') - .1, 1.2, .25], [W('la', 39.5), .55, 1],
               [W('pero', 53.4), 1, .3], [APAGADO[1], 0, .25]),
        M=foco([W('mitad') - .3, 1, .3], [W('yo', 17), .35, 1.2], [ACABO, 0, .15]),
        H=foco([W('antes', 42) - .2, 1, .3], [W('pero', 53.4) + .3, .35, .5], [APAGADO[2], 0, .25]),
        I=foco([W('antes', 42) - .2, 1, .3], [SOLO - .05, 0, .12]),
    ),
    focosExtra=[['V', 1.1, -1.2, .75, .55, -2.35, .2, 130, '#cfe0ff'],
                ['M', 5.6, -2.4, 5.6, 2.1, -5.4, .42, 120],
                ['H', ANTES_X - .55, -1.4, ANTES_X - .45, .9, -2.6, .25, 150, '#ffd29a'],
                ['I', ANTES_X + .6, -1.4, ANTES_X + .55, .9, -2.6, .25, 150, '#ffd29a']],
    muro=dict(x=5.6, y=2.0, t0=W('mitad'), ritmo=.022, corte=W('51') + .1, on=51),
    rotulos=[[W('pregunta', 62) - .2, 1.3, '¿cómo estás?', DEV_X, 1.62, -1.635, 0, .13]],
    postits=[[-1, 'pregúntame\nlo que sea', .44, 1.42, -3.292, .07, '', 1.3],
             [-1, '¿café?', .63, 1.44, -3.292, -.05, '#cfe6b8', 1.3],
             [-1, 'ja ja ja', .79, 1.36, -3.292, .05, '#f4c8b8', 1.3]],
    postitsCaen=W('ojo') + .3, postitsPiso=1.095,
    antes=dict(x=ANTES_X, z=-2.6, giro=1.35, sep=.46, seVa=SOLO + .2, voltea=[[0, 0], [W('preguntabas') - .3, 1, 1.0]],
               habla=[[0, 0], [W('platicaban') - .4, 1, .5], [W('reido') - .6, 0, .4]],
               risa=[[0, 0], [W('reido') - .5, 1, .3], [W('yo', 50.5) + .6, 0, .8]]),
    # público: [x, z, giro, sale, ruta, gesto, alto]; se van durante el día sin que el dev voltee
    visitantes=[
        [-1.9, -1.15, .55, 19.5, [[-2.6, -3.4]] + SALIDA, 'mira', 1.0],
        [-.9, -.55, .1, 29.0, [[-2.4, -.6], [PUERTA_X, -4.9]] + SALIDA[1:], 'mira', 1.04],
        [-2.55, .35, -1.2, 24.5, [[-3.0, -4.6]] + SALIDA[1:], 'platica', .98],
        [-1.85, .35, 1.25, 24.9, [[-2.9, -4.4]] + SALIDA[1:], 'platica', 1.06],
        [5.0, -3.5, .1, 21.0, [[1.8, -4.4], [-2.6, -4.6]] + SALIDA, 'mira', 1.02],
        [6.4, -3.25, -.2, 21.0, [[1.8, -4.45], [-2.6, -4.65]] + SALIDA, 'mira', .97],
        [10.0, -.85, -.05, 11.0, [[7.5, -2.0], [2.0, -2.0], [1.8, -.9], [-2.2, -.7]] + SALIDA, 'mira', 1.0],
        [11.3, -.75, .15, 14.0, [[7.6, -2.1], [2.1, -2.1], [1.9, -.8], [-2.2, -.6]] + SALIDA, 'mira', .95],
    ],
    cam=[
        [0, *HOMBRO, 0],
        c(W('y', 1.8) - .2, TRES_CUARTOS, 2.6),                       # «y a tus compañeros…»: la silla vacía y el público
        c(W('y', 4.8), MURO51, 3.0),                                  # recorre la sala hasta el videoarte
        c(W('es', 11.5) - .5, MURO51_C, 2.2),
        c(W('yo', 17) - .5, REGRESO, 2.8),
        c(W('le', 21.5) - .4, TECLADO, 1.7),
        c(W('le', 23.9) + .2, HOMBRO, 1.6),
        c(W('razon') + .1, LADO, .8),
        c(W('cosa', 29) - .2, RECARGADO, 1.6),
        c(W('cuando', 31.5) - .7, SUBE, .6),
        c(W('cuando', 31.5) - .1, RELOJ, 1.1),
        c(W('casi', 33.5) - .1, GENERAL, 1.5),
        c(W('bueno', 35) - .1, HOMBRO, 1.6),
        c(W('mis') - .3, VACIA, 1.5),
        c(W('pero', 41.9) - .2, DIORAMA, 1.6),
        c(W('a', 46.8) - .2, DIORAMA_C, 2.4),
        c(W('yo', 50.5) - .1, DIORAMA, 1.8, pos=[ANTES_X, 2.2, 1.6], fov=40, foco=4.3),
        c(W('pero', 53.4) - .1, POSTITS, 2.0),
        c(W('y', 57.3) - .1, HOMBRO, 1.8),
        c(W('pero', 62.2) - .3, VINIL, 1.5),
        c(T_FIN - .1, FINAL, 3.0),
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
              placa(W('buenos'), W('y', 1.8) + .5, 60, 300, 900, et('Buenos días') + md('Le saludas <b>a tu IA.</b>'), cls='velo'),
              placa(W('y', 1.8) + .5, T2 - .1, 60, 300, 900, ch('Y a tus compañeros…') + md('ni les <b>hablas.</b>', 'font-size:110px'), cls='velo'))


def p2():
    return pg(T2, T3,
              placa(W('no', 5.5), W('es', 11.5) - .1, 60, 300, 900, et('Si programas') + md('No eres <b>el único.</b>'), cls='velo'),
              placa(W('mitad'), W('es', 11.5) - .1, 60, 1110, 900, ch('La <b>mitad</b> de los profesionales') + md('la usa <b>todos los días.</b>', 'font-size:72px'), cls='velo'),
              placa(W('es', 11.5), T3 - .1, 60, 1010, 900,
                    et('Uso diario de IA') + f'<div class="gr ac">{N([[0, 0], [W("51"), 51, .9]])}<small>%</small></div>' + ch('de los profesionales'), cls='velo'),
              placa(W('stack'), T3 - .1, 60, 300, 900, et('Fuente') + md('Encuesta de <b>Stack Overflow</b> 2025', 'font-size:64px'), cls='velo'))


def p3():
    return pg(T3, T4,
              placa(W('yo', 17), W('le', 21.5) - .1, 60, 300, 900, et('Yo') + md('A Claude le escribo <b>todos los días.</b>'), cls='velo'),
              placa(W('antes', 19), W('le', 21.5) - .1, 60, 1100, 900, ch('antes que a <b>cualquier persona.</b>'), cls='velo'),
              placa(W('cuento'), T4 - .1, 60, 260, 420, et('Le…') + md('cuento', 'font-size:72px'), cls='velo'),
              placa(W('pregunto'), T4 - .1, 540, 260, 420, et('le') + md('pregunto', 'font-size:72px'), cls='velo'),
              placa(W('explico'), T4 - .1, 60, 455, 420, et('le') + md('explico', 'font-size:72px'), cls='velo'),
              placa(W('discuto'), T4 - .1, 540, 455, 460, et('y hasta') + md('<b>discuto.</b>', 'font-size:72px'), cls='velo'))


def p4():
    return pg(T4, T5,
              placa(W('dice', 27), T5 - .1, 60, 260, 900, et('Claro') + md('«Tienes toda <b>la razón.</b>»'), cls='velo'),
              placa(W('cosa', 29), T5 - .1, 60, 1080, 900, ch('En mi trabajo…') + md('eso <b>no pasa.</b>', 'font-size:110px'), cls='velo'))


def p5():
    return pg(T5, T6,
              placa(W('ya', 32.8), W('casi', 33.5) + .5, 60, 1050, 900, et('Cuando me doy cuenta') + md('Ya se acabó <b>el día.</b>'), cls='velo'),
              placa(W('casi', 33.5) + .5, W('bueno', 35) - .1, 60, 300, 900, md('Casi no hablé <b>con nadie.</b>', 'font-size:84px'), cls='velo'),
              placa(W('bueno', 35), T6 - .1, 60, 260, 900, ch('Bueno…') + md('con Claude, <b>sí.</b>', 'font-size:120px'), cls='velo'))


def p6():
    return pg(T6, T7,
              pin(W('bien', 37.5), T7 - .1, CABEZA, '<span style="font-size:60px">Bien… supongo.</span>', dx=140, dy=-240),
              placa(W('mis'), W('la', 39.5) - .1, 60, 1080, 900, md('¿Mis <b>compañeros?</b>'), cls='velo'),
              placa(W('la', 39.5), T7 - .1, 60, 1080, 900, et('La verdad') + md('ni les <b>pregunto.</b>', 'font-size:110px'), cls='velo'))


def p7():
    return pg(T7, T8,
              placa(W('antes', 42), W('y', 45.3) - .1, 60, 300, 900, et('Antes') + md('Te atorabas y le preguntabas <b>al de al lado.</b>', 'font-size:64px'), cls='velo'),
              placa(W('y', 45.3), W('a', 46.8) - .1, 60, 300, 900, et('Y de paso') + md('<b>platicaban.</b>', 'font-size:84px'), cls='velo'),
              placa(W('a', 46.8), W('pero', 48) - .1, 60, 300, 900, md('A lo mejor no te resolvía <b>nada…</b>', 'font-size:64px'), cls='velo'),
              placa(W('pero', 48), T8 - .1, 60, 300, 900, md('pero ya te habías <b>reído.</b>', 'font-size:84px'), cls='velo'))


def p8():
    return pg(T8, T9,
              placa(W('yo', 50.5), W('ojo') - .1, 60, 300, 900, et('Yo siento que') + md('Programar se volvió <b>más solitario.</b>'), cls='velo'),
              placa(W('ojo'), T9 - .1, 60, 300, 900, et('Ojo') + md('La encuesta <b>no dice eso.</b>', 'font-size:84px'), cls='velo'),
              placa(W('lo', 56), T9 - .1, 60, 1080, 900, md('Lo digo <b>yo.</b>', 'font-size:130px'), cls='velo'))


def p9():
    return pg(T9, T10,
              placa(W('algo', 57.3), W('pero', 62.2) - .1, 60, 260, 900, et('Algo muy claro') + md('La IA te contesta <b>absolutamente todo.</b>', 'font-size:84px'), cls='velo'),
              placa(W('pero', 62.2), T10 - .1, 60, 1080, 900, ch('Pero no te pregunta') + md('<b>cómo estás.</b>', 'font-size:120px'), cls='velo'))


def p10():
    return pg(T10, FIN, M.tarjeta_final(T_FIN, 3))


PAGINAS = [('p1-gancho', 0, T2, p1), ('p2-mitad', T2, T3, p2), ('p3-claude', T3, T4, p3), ('p4-razon', T4, T5, p4), ('p5-nadie', T5, T6, p5),
           ('p6-companeros', T6, T7, p6), ('p7-antes', T7, T8, p7), ('p8-solitario', T8, T9, p8), ('p9-como-estas', T9, T10, p9), ('p10-final', T10, FIN, p10)]

# efectos solo para las animaciones, discretos. Sin sonidos de fondo continuos.
for t_ in (W('buenos'), W('y', 1.8) + .5, W('no', 5.5), W('mitad'), W('es', 11.5), W('stack'), W('yo', 17), W('antes', 19), W('cuento'), W('pregunto'), W('explico'),
           W('discuto'), W('dice', 27), W('cosa', 29), W('ya', 32.8), W('casi', 33.5) + .5, W('bueno', 35), W('mis'), W('la', 39.5), W('antes', 42),
           W('y', 45.3), W('a', 46.8), W('pero', 48), W('yo', 50.5), W('ojo'), W('lo', 56), W('algo', 57.3), W('pero', 62.2), W('nos', 64.5)):
    S(t_, 'placa', g=.6)
for i in range(0, 100, 8):
    S(W('mitad') + i * .022, 'tic_suave', g=.5)
for i in range(0, 49, 7):
    S(W('51') + .1 + i * .01, 'clic', g=.4)
for t0_, quien, txt in ESC['chat']:
    if quien == 'yo' and t0_ >= 0:
        S(t0_, 'tecla_suave', max(.4, len(txt) / 20), g=.65)
S(W('pregunta', 62) - .2, 'lapiz', g=.6)
S(W('companeros') - .2, 'clic', g=.6); S(W('mis') - .1, 'clic', g=.6); S(W('antes', 42) - .2, 'clic', g=.7)
S(ACABO, 'clunk', g=.9); S(36.2, 'clunk', g=.6); S(SOLO - .05, 'clunk', g=.9)
for t_ in ESC['golpes']:
    S(t_, 'sub', g=.9)
for i in range(3):
    S(ESC['postitsCaen'] + i * .45, 'hoja', g=.45)
for i in range(5):
    S(APAGADO[i], 'clic', g=.5)

if __name__ == '__main__':
    os.makedirs(D.C['OUT'], exist_ok=True)
    json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(D.C['OUT'], 'efectos.json'), 'w'), indent=0)
    ovs = D.escribe(PAGINAS, FIN, subtitulos=lambda G, fin: M.subtitulos(G, fin))
    lote = json.load(open(os.path.join(D.C['OUT'], 'lote.json')))
    if not sys.argv[1:]:   # lista para granja.py: [html, dur, salida, nivel] (3 = WebGL pesado; 1 = la capa de subtítulos)
        json.dump([[r['html'], r['dur'], r['out'], 1 if r['html'].endswith('/sub.html') else 3] for r in lote],
                  open(os.path.join(D.C['OUT'], 'lista.json'), 'w'), indent=1, ensure_ascii=False)
    print(f'FIN {FIN} · {len(SFX)} efectos')
