"""Debug #03 · Programar se volvió más solitario — estilo «Lluvia» (cine nocturno 3D realista; rotación: #02 Edificio → #03 Lluvia).
El mismo estudio frente al ventanal: empieza de día gris con «buenos días» a la IA en el monitor y, sin darse cuenta, se hace de noche.
El 51 % (Stack Overflow 2025) se escribe en el vaho; lo de antes (preguntarle al de al lado) va en post-its sobre el vidrio; al final
«¿cómo estás?» en el vaho y se apagan monitor y lámpara. Cifras = lo que dice el audio.

    python3 cli/animaciones/ejemplos/debug03-lluvia.py [ids…]     (SOLO_HTML=1 → solo .html)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import debug_kit as D
import lluvia as L
from lluvia import placa, et, linea, N, puntos, AMBAR, FRIO

D.configura(3, 'lluvia')
W, F = D.W, D.frase
FIN = 67.6
APAGA = W('estas') + .7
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

ESC = dict(
    apaga=APAGA, vel=7, codigo=CODIGO,
    chat=[[-40, 'yo', 'revisa este hook'], [-39, 'ia', ''],
          [W('buenos') - .2, 'yo', 'buenos días :)'], [1.4, 'ia', '¡Buenos días! ¿En qué te ayudo?'],
          [W('le', 21.5) - .1, 'yo', 'otra vez truena el inventario'], [22.6, 'ia', ''],
          [W('pregunto') - .1, 'yo', '¿por qué con tiendas vacías?'], [23.9, 'ia', ''],
          [W('discuto') - .1, 'yo', 'no, eso no es, ya lo probé'], [W('claro') + .3, 'ia', 'Tienes toda la razón.'],
          [W('ia', 59) - .1, 'yo', '¿y esto otro?'], [60.2, 'ia', '']],
    tazas=[[-1, -.42, -.9], [W('cuento') + .2, .6, -.97], [W('cuenta', 32) - .4, -.28, -1.14], [W('cuenta', 32) - .3, -.55, -.74]],
    hora=[[0, 545], [W('cuenta', 32) - .3, 1295, 1.6]],
    cabeza=[[0, .2], [W('cuenta', 32), .55, 1.6], [W('solitario') - .5, .7, 2], [W('estas') - .3, .85, 1.2]],
    amanecer=[[0, .5], [W('cuenta', 32) - .3, 0, 1.8]],
    lluvia=[[0, .8], [W('cuenta', 32), 1, 3]],
    empanado=[[0, .3], [W('acabo'), .55, 4], [W('solitario'), .65, 5]],
    vaho=[[W('51') - .1, .9, '51 %', 1.32, 1.64, .19],
          [W('pregunta', 62) - .4, 1.2, '¿cómo\nestás?', -.74, 1.82, .13]],
    postits=[[W('preguntabas') + .05, 'pregúntale\nal de al lado', -.47, 1.36, -1.594, .06, ''],
             [W('platicaban') + .05, 'platicar', -.36, 1.3, -1.594, -.05, '#cfe6b8'],
             [W('reido') - .1, 'ja ja ja', -.42, 1.24, -1.594, .04, '#f4c8b8']],
    cam=[
        # [t, posición, objetivo, fov, foco, apertura, duración]
        [0, [1.52, 1.47, -1.22], [1.6, 1.44, -1.6], 30, .38, .03, 0],
        [W('a', 1.5) - .2, [.2, 1.13, -.62], [.2, 1.1, -1.2], 40, .58, .016, 1.6],
        [W('y', 4.8), [-.55, 1.62, .85], [.25, 1.1, -1.3], 38, 2.05, .008, 3.0],
        [W('porque') - .1, [-.9, 1.45, 1.1], [.9, 1.45, -1.6], 36, 3.1, .006, 4.0],
        [W('51') - .3, [1.5, 1.62, -.25], [1.52, 1.6, -1.6], 34, 1.35, .012, 1.6],
        [W('stack') - .2, [2.3, 1.85, 1.7], [.3, .95, -1.1], 40, 3.3, .005, 3.0],
        [W('yo', 17) - .1, [.2, 1.13, -.62], [.2, 1.1, -1.2], 40, .58, .016, 1.8],
        [W('le', 21.5) - .1, [-.06, .93, -.55], [.16, .76, -.8], 34, .38, .028, 1.5],
        [W('le', 23.9), [.12, 1.12, -.66], [.14, 1.1, -1.2], 36, .55, .018, 2.0],
        [W('claro') - .1, [.62, 1.45, .38], [.2, 1.08, -1.2], 34, 1.65, .01, 2.2],
        [W('cosa', 29) - .1, [.1, 1.8, -.4], [.15, .74, -1.0], 48, 1.2, .01, 2.0],
        [W('cuando', 31.5) - .1, [.55, .96, -.45], [.78, .765, -1.08], 32, .72, .02, 1.3],
        # rodea la silla por arriba y por la derecha para no atravesarla
        [W('casi', 33.5) - .2, [1.0, 1.62, .15], [.45, .95, -1.15], 36, 1.4, .009, 1.0],
        [W('casi', 33.5) + .8, [-.55, 1.62, .85], [.25, 1.1, -1.3], 38, 2.05, .008, 2.0],
        [W('mis') - .1, [-.9, 1.45, 1.1], [.9, 1.45, -1.6], 36, 3.1, .006, 3.0],
        [W('la', 39.5) - .1, [2.3, 1.85, 1.7], [.3, .95, -1.1], 40, 3.3, .005, 2.5],
        [W('pero', 41.9) - .1, [-.34, 1.3, -.78], [-.42, 1.32, -1.6], 32, .82, .016, 2.6],
        [W('a', 46.8), [-.36, 1.3, -.86], [-.42, 1.32, -1.6], 32, .76, .016, 3.4],
        [W('yo', 50.5) - .1, [-.75, 1.42, .95], [.9, 1.45, -1.6], 34, 2.9, .006, 3.2],
        [W('ojo') - .1, [1.52, 1.47, -1.22], [1.6, 1.44, -1.6], 30, .38, .03, 2.0],
        [W('y', 57.3) - .1, [.2, 1.13, -.55], [.17, 1.1, -1.2], 32, .66, .016, 2.6],
        [W('pero', 62.2) - .3, [-.5, 1.6, 0.0], [-.5, 1.62, -1.6], 34, 1.6, .012, 1.5],
        [W('nos', 64.5) - .1, [-.5, 1.6, .9], [.6, 1.5, -1.6], 36, 2.7, .008, 3.0],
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
              placa(W('buenos'), T2 - .1, 60, 330, 900, et('Buenos días') + md('Le saludas <b>a tu IA.</b>'), cls='velo'),
              placa(W('y', 1.8), T2 - .1, 60, 1060, 900, ch('Y a tus compañeros…') + md('ni les <b>hablas.</b>', 'font-size:110px'), cls='velo'))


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
              placa(W('cuento'), T4 - .1, 60, 330, 900, et('Le…') + md('cuento', 'font-size:84px'), cls='velo'),
              placa(W('pregunto'), T4 - .1, 60, 520, 900, md('pregunto', 'font-size:84px'), cls='velo'),
              placa(W('explico'), T4 - .1, 60, 710, 900, md('explico', 'font-size:84px'), cls='velo'),
              placa(W('discuto'), T4 - .1, 60, 900, 900, md('y hasta <b>discuto.</b>', 'font-size:84px'), cls='velo'))


def p4():
    return pg(T4, T5,
              placa(W('dice', 27), T5 - .1, 60, 330, 900, et('Claro') + md('«Tienes toda <b>la razón.</b>»'), cls='velo'),
              placa(W('cosa', 29), T5 - .1, 60, 1060, 900, ch('En mi trabajo…') + md('eso <b>no pasa.</b>', 'font-size:110px'), cls='velo'))


def p5():
    return pg(T5, T6,
              placa(W('ya', 32.8), W('bueno', 35) - .1, 60, 330, 900, et('Cuando me doy cuenta') + md('Ya se acabó <b>el día.</b>'), cls='velo'),
              placa(W('casi', 33.5), W('bueno', 35) - .1, 60, 1060, 900, md('Casi no hablé <b>con nadie.</b>', 'font-size:84px'), cls='velo'),
              placa(W('bueno', 35), T6 - .1, 60, 330, 900, ch('Bueno…') + md('con Claude, <b>sí.</b>', 'font-size:120px'), cls='velo'))


def p6():
    return pg(T6, T7,
              placa(W('mis'), T7 - .1, 60, 330, 900, md('¿Mis <b>compañeros?</b>'), cls='velo'),
              placa(W('bien', 37.5), T7 - .1, 60, 560, 900, ch('Bien… <b>supongo.</b>'), cls='velo'),
              placa(W('la', 39.5), T7 - .1, 60, 1060, 900, et('La verdad') + md('ni les <b>pregunto.</b>', 'font-size:110px'), cls='velo'))


def p7():
    return pg(T7, T8,
              placa(W('antes', 42), W('a', 46.8) - .1, 60, 330, 900, et('Antes') + md('Te atorabas y le preguntabas <b>al de al lado.</b>', 'font-size:76px'), cls='velo'),
              placa(W('platicaban'), W('a', 46.8) - .1, 60, 1080, 900, ch('y de paso <b>platicaban.</b>'), cls='velo'),
              placa(W('a', 46.8), T8 - .1, 60, 330, 900, md('A lo mejor no te resolvía <b>nada…</b>', 'font-size:76px'), cls='velo'),
              placa(W('pero', 48), T8 - .1, 60, 1080, 900, md('pero ya te habías <b>reído.</b>', 'font-size:84px'), cls='velo'))


def p8():
    return pg(T8, T9,
              placa(W('yo', 50.5), W('ojo') - .1, 60, 330, 900, et('Yo siento que') + md('Programar se volvió <b>más solitario.</b>'), cls='velo'),
              placa(W('ojo'), T9 - .1, 60, 330, 900, et('Ojo') + md('La encuesta <b>no dice eso.</b>', 'font-size:84px'), cls='velo'),
              placa(W('lo', 56), T9 - .1, 60, 1060, 900, md('Lo digo <b>yo.</b>', 'font-size:130px')))


def p9():
    return pg(T9, T10,
              placa(W('algo', 57.3), W('pero', 62.2) - .1, 60, 330, 900, et('Algo muy claro') + md('La IA te contesta <b>absolutamente todo.</b>', 'font-size:84px'), cls='velo'),
              placa(W('pero', 62.2), T10 - .1, 60, 1060, 900, ch('Pero no te pregunta') + md('<b>cómo estás.</b>', 'font-size:120px'), cls='velo'))


def p10():
    return pg(T10, FIN, L.tarjeta_final(W('nos', 64.5), 3))


PAGINAS = [('p1-gancho', 0, T2, p1), ('p2-mitad', T2, T3, p2), ('p3-claude', T3, T4, p3), ('p4-razon', T4, T5, p4), ('p5-nadie', T5, T6, p5),
           ('p6-companeros', T6, T7, p6), ('p7-antes', T7, T8, p7), ('p8-solitario', T8, T9, p8), ('p9-como-estas', T9, T10, p9), ('p10-final', T10, FIN, p10)]

# efectos solo para las animaciones, discretos: placas que entran, puntos que se encienden, tecleo en el monitor. Sin sonidos de fondo continuos.
for t_ in (W('buenos'), W('y', 1.8), W('no', 5.5), W('mitad'), W('es', 11.5), W('stack'), W('yo', 17), W('antes', 19), W('cuento'), W('pregunto'), W('explico'),
           W('discuto'), W('dice', 27), W('cosa', 29), W('ya', 32.8), W('casi', 33.5), W('bueno', 35), W('mis'), W('bien', 37.5), W('la', 39.5), W('antes', 42),
           W('platicaban'), W('a', 46.8), W('pero', 48), W('yo', 50.5), W('ojo'), W('lo', 56), W('algo', 57.3), W('pero', 62.2), W('nos', 64.5)):
    S(t_, 'placa', g=.6)
for i in range(0, 51, 5):
    S(W('mitad') + i * .012, 'tic_suave', g=.5)
for t_, d_ in ((W('buenos') - .2, .6), (W('le', 21.5) - .1, .8), (W('pregunto') - .1, .7), (W('discuto') - .1, .8), (W('ia', 59) - .1, .5)):
    S(t_, 'tecla_suave', d_, g=.65)
S(W('51'), 'sub', g=.8); S(W('pregunta', 62) - .4, 'sub', g=.8)

if __name__ == '__main__':
    os.makedirs(D.C['OUT'], exist_ok=True)
    json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(D.C['OUT'], 'efectos.json'), 'w'), indent=0)
    D.escribe(PAGINAS, FIN, subtitulos=lambda G, fin: L.subtitulos(G, fin))
    print(f'FIN {FIN} · {len(SFX)} efectos')
