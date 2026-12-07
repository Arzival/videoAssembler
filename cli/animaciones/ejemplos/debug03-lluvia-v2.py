"""Debug #03 · Programar se volvió más solitario — «Lluvia» v2 (propuesta de animación «siguiente nivel»; la aprobada es debug03-lluvia.py).
Mismo guion, misma voz y mismas cifras; cambia la puesta en escena:
  · el dev tiene vida (ESC.vivo): teclea con brazos articulados, toma la taza, se recarga cuando la IA le da la razón y voltea a ver
    la silla vacía del compañero de al lado (ESC.sillaVacia), que sale desde el primer plano general;
  · la luz cuenta el día: mañana gris que se va apagando, la noche cae de golpe en «ya se acabó el día» (la lámpara parpadea y prende)
    y dos relámpagos dejan ver el cuarto vacío («con nadie», «más solitario»);
  · la cámara nunca cruza muebles ni al dev: planos sobre el hombro a la pantalla, teclado con manos, reloj, silla vacía, gran general;
  · el chat del monitor dice lo que dice la voz («Tienes toda la razón.»), los post-its son más grandes y se despegan y caen en
    «más solitario», y lo escrito en el vaho escurre.
Escribe en debug/3/animaciones/lluvia-v2 (d3-lluvia2-*.webm); no toca las piezas aprobadas.

    python3 cli/animaciones/ejemplos/debug03-lluvia-v2.py [ids…]     (SOLO_HTML=1 → solo .html)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import debug_kit as D
import lluvia as L
from lluvia import placa, et, linea, N, puntos, pin, AMBAR, FRIO

D.configura(3, 'lluvia', carpeta='lluvia-v2', pre='d3-lluvia2-')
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

# planos (posición, objetivo, fov, foco, apertura). La cámara va en línea recta entre planos: ninguno queda entre el dev y el monitor
# y los tramos pasan por arriba o por un lado de las sillas.
HOMBRO_CHAT = ([-.12, 1.42, .05], [-.08, 1.1, -1.2], 22, 1.3, .02)       # sobre el hombro izquierdo, tele al panel de chat
HOMBRO_CODIGO = ([.52, 1.42, .05], [.34, 1.1, -1.2], 22, 1.3, .02)       # sobre el hombro derecho, tele al código
DOS_SILLAS = ([.62, 1.5, 2.5], [.62, 1.05, -1.2], 50, 2.7, .005)          # general de espaldas: el dev y la silla vacía
VIDRIO_51 = ([1.5, 1.55, -.25], [1.52, 1.54, -1.6], 34, 1.35, .012)
GENERAL = ([2.2, 2.2, 2.6], [.4, .95, -1.1], 42, 3.9, .004)              # gran general desde la esquina
TRES_CUARTOS = ([-1.2, 1.35, .3], [.25, 1.05, -1.0], 40, 1.8, .008)      # 3/4 de espaldas por la izquierda
TECLADO = ([-.2, 1.25, -.62], [.16, .76, -.8], 40, .62, .018)             # teclado con las manos, desde la izquierda
RECARGADO = ([.95, 1.55, .9], [.2, 1.05, -.6], 42, 1.5, .008)
RELOJ = ([.55, .96, -.45], [.78, .765, -1.08], 32, .72, .02)
VACIA = ([.5, 1.5, 1.7], [.72, .95, -.4], 48, 2.2, .007)               # la silla del compañero
POSTITS = ([1.86, 1.375, -.6], [1.87, 1.375, -1.6], 32, 1.0, .014)
ESPALDA = ([.8, 1.55, 1.3], [.22, 1.15, -1.0], 36, 1.5, .008)
VAHO = ([.5, 1.45, .5], [-.6, 1.62, -1.6], 34, 2.4, .008)              # el dev en primer término mira lo escrito en el vidrio
FINAL = ([.7, 1.6, 1.9], [.6, 1.2, -1.6], 40, 3.4, .005)


def c(t, plano, dur, **kw):
    p = dict(zip(('pos', 'obj', 'fov', 'foco', 'ap'), plano)); p.update(kw)
    return [round(t, 2), p['pos'], p['obj'], p['fov'], p['foco'], p['ap'], dur]


ESC = dict(
    apaga=APAGA, vel=7, codigo=CODIGO, chatIA=1, chatPx=30,
    vivo=1, sillaVacia=[1.0, -.15, .45], sorboTaza=[-.12, -.9], gotea=1,
    chat=[[-40, 'yo', 'revisa este hook'], [-39, 'ia', ''],
          [W('buenos') - .5, 'yo', 'buenos días :)'], [1.3, 'ia', '¡Buenos días! ¿En qué te ayudo?'],
          [W('todos', 18) + .2, 'yo', 'otra vez truena el inventario'], [20.6, 'ia', ''],
          [W('cuento') - .1, 'yo', 'te cuento: truena con tiendas vacías'], [23.2, 'ia', ''],
          [W('pregunto') - .1, 'yo', '¿por qué?'], [24.0, 'ia', ''],
          [W('explico') - .1, 'yo', 'mira, el hook carga después'], [25.2, 'ia', ''],
          [W('discuto') - .1, 'yo', 'no, eso no es, ya lo probé'], [W('claro') + .2, 'ia', 'Tienes toda la razón.'],
          [W('bueno', 35) + .2, 'yo', 'ok, seguimos'], [36.4, 'ia', ''],
          [W('y', 57.3) + .2, 'yo', '¿y esto otro?'], [58.6, 'ia', '']],
    tazas=[[-1, -.42, -.98], [W('cuento') + .2, .6, -.97], [NOCHE - .1, -.28, -1.14], [NOCHE, -.5, -.76]],
    # el día se va sin que se dé cuenta: mañana gris → tarde → noche de golpe
    hora=[[0, 545], [1, 1105, 30.6], [NOCHE, 1295, 1.6]],
    amanecer=[[0, .55], [3, .36, 26], [NOCHE, 0, 1.8]],
    lampOn=W('acabo') + .1,
    rayos=[W('nadie', fin=True) + .05, W('solitario') + .25],
    lluvia=[[0, .75], [NOCHE + .3, 1, 3]],
    empanado=[[0, .5], [W('acabo'), .55, 4], [W('solitario'), .65, 5]],
    cabeza=[[0, .15], [NOCHE + .3, .5, 1.6], [W('solitario') - .5, .7, 2], [W('estas') - .3, .85, 1.2]],
    recarga=[[0, 0], [W('dice', 27) + .1, 1, 1.3], [W('bueno', 35) - .3, 0, 1.0], [W('yo', 50.5) + .4, .8, 2.2], [W('y', 57.3) - .4, 0, 1.2], [APAGA + .2, 1, 1.6]],
    mira=[[0, 0], [W('tus') - .1, -.55, .8], [W('hablas') + .2, 0, .9], [W('mis') + .2, -.95, .9], [W('ni', 40.5) + .2, 0, 1.1],
          [W('pregunta', 62) - .5, .8, .9]],
    sorbos=[[W('overflow') + 1.3, 2.4], [W('encuesta', 54) + .1, 2.6]],
    vaho=[[W('51') - .1, .9, '51 %', 1.36, 1.52, .17],
          [W('pregunta', 62) - .4, 1.2, '¿cómo\nestás?', -.8, 1.92, .2]],
    postits=[[W('preguntabas') + .05, 'pregúntale\nal de al lado', 1.805, 1.435, -1.594, .06, '', 1.3],
             [W('platicaban') + .05, 'platicar', 1.93, 1.425, -1.594, -.05, '#cfe6b8', 1.3],
             [W('reido') - .1, 'ja ja ja', 1.87, 1.322, -1.594, .04, '#f4c8b8', 1.3]],
    postitsCaen=W('yo', 50.5) + .1,
    cam=[
        [0, *HOMBRO_CHAT, 0],
        c(W('y', 1.8) - .2, DOS_SILLAS, 2.6),                                   # «y a tus compañeros…»: aparece la silla vacía
        c(W('y', 4.8), ([1.45, 1.6, .9], [1.5, 1.45, -1.6], 38, 2.5, .006), 4.5),   # avanza despacio hacia el ventanal, de frente (sin barrer el marco)
        c(W('es', 11.5) - .7, VIDRIO_51, 1.8),
        c(W('stack') - .2, GENERAL, 3.0),
        c(W('yo', 17) - .5, TRES_CUARTOS, 2.8),
        c(W('le', 21.5) - .4, TECLADO, 1.7),
        c(W('le', 23.9) + .2, HOMBRO_CHAT, 2.0),
        c(W('cosa', 29) - .2, RECARGADO, 2.4),
        c(W('cuando', 31.5) - .4, RELOJ, 1.2),
        c(W('casi', 33.5) + .1, DOS_SILLAS, 1.5),
        c(W('mis') - .2, VACIA, 2.4),
        c(W('pero', 41.9) - .2, POSTITS, 2.6),
        c(W('a', 46.8), POSTITS, 3.4, pos=[1.865, 1.375, -.68], foco=.92),
        c(W('yo', 50.5) - .1, GENERAL, 3.6, pos=[2.2, 2.3, 2.9], obj=[.4, .9, -1.2], fov=44),
        c(W('ojo') - .1, ESPALDA, 3.2),
        c(W('y', 57.3) - .1, HOMBRO_CODIGO, 2.4),
        c(W('pero', 62.2) - .3, VAHO, 1.7),
        c(W('nos', 64.5) - .1, FINAL, 3.0),
    ],
)


def pg(S0, S1, *capas):
    return L.page(S0, round(S1 - S0, 3), list(capas), ESC, marca=('DEBUG', '#03'))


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
              pin(W('bien', 37.5), T7 - .1, [1.1, 1.14, .08], '<span style="font-size:60px">Bien… supongo.</span>', dx=-560, dy=260),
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
    return pg(T10, FIN, L.tarjeta_final(W('nos', 64.5), 3))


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
for t_ in ESC['rayos']:
    S(t_, 'sub', g=1)
for i, p_ in enumerate(ESC['postits']):
    S(p_[0], 'papel', g=.6); S(ESC['postitsCaen'] + i * .45, 'hoja', g=.5)

if __name__ == '__main__':
    os.makedirs(D.C['OUT'], exist_ok=True)
    json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(D.C['OUT'], 'efectos.json'), 'w'), indent=0)
    ovs = D.escribe(PAGINAS, FIN, subtitulos=lambda G, fin: L.subtitulos(G, fin))
    lote = json.load(open(os.path.join(D.C['OUT'], 'lote.json')))
    if not sys.argv[1:]:   # lista para granja.py: [html, dur, salida, nivel] (3 = WebGL pesado; 1 = la capa de subtítulos)
        json.dump([[r['html'], r['dur'], r['out'], 1 if r['html'].endswith('/sub.html') else 3] for r in lote],
                  open(os.path.join(D.C['OUT'], 'lista.json'), 'w'), indent=1, ensure_ascii=False)
    print(f'FIN {FIN} · {len(SFX)} efectos')
