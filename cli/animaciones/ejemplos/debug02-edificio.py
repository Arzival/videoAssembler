"""Debug #02 · El impostor con IA — estilo «Edificio». De noche, un edificio de devs: 16 de los 30 cuartos (más de la mitad) se marcan en ámbar
cuando dice que más de la mitad de los programadores se siente impostor. El cuarto del narrador: en el chat le dice a la IA «así no».
Cifras = lo que dice el audio. Efectos en `SFX`, solo para lo que pasa en las animaciones y discretos: placas, cuartos que se marcan, tecleo → efectos.json.

    python3 cli/animaciones/ejemplos/debug02-edificio.py [ids…]     (SOLO_HTML=1 → solo .html)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import debug_kit as D
import edificio as E
from edificio import placa, et, linea, N, pin, AMBAR, FRIO

D.configura(2, 'edificio')
W = D.W
VOZ = D.palabras()[-1][2]
FIN = round(VOZ + 1.1, 2)
APAGA = W('nos', 87) + .4
SFX = []


def S(t, tipo, dur=None, g=1, f=None):
    SFX.append({'t': round(t, 3), 'tipo': tipo, 'g': g, **({'dur': round(dur, 3)} if dur else {}), **({'f': f} if f else {})})


CODIGO = ["export function calculaTotal(orden: Orden) {", "  const items = orden.items.filter(i => i.activo)", "  const sub = items.reduce((s, i) => s + i.precio, 0)",
          "  return sub - reglas.descuento(orden.cliente)", "}", "", "describe('calculaTotal', () => {", "  it('ignora items inactivos', () => {",
          "    expect(calculaTotal(ejemplo)).toBe(850)", "  })", "})", "// regla del negocio: el descuento va antes de impuestos"]
RELOJ = [-1.36, 15.62, -3.95]
MONITOR = [-.35, 14.72, -3.74]
CABEZA = [-.35, 14.88, -2.75]

ESC = dict(
    apaga=APAGA, vel=9, codigo=CODIGO,
    chat=[[-40, 'yo', 'termina la función de pagos'], [-39, 'ia', ''],
          [W('termino') - .6, 'yo', 'agrega las pruebas'], [W('termino'), 'ia', ''],
          [W('yo', 44.5), 'yo', 'el problema es este: el descuento va antes'], [W('reviso') + .2, 'ia', ''],
          [W('digo', 49), 'yo', 'así no.'], [W('asi', 49.5) + .5, 'ia', ''],
          [W('dijo', 81), 'yo', 'así no funcionan las cosas'], [W('explico', 84), 'ia', '']],
    tazas=[[-1, -.5, -.98], [-1, .5, -1.0], [W('termino') + .3, -.62, -.75], [W('84'), .25, -1.05]],
    hora=[[0, 170], [W('termino'), 205, 2], [W('84'), 280, 5], [W('duda', 75), 330, 8]],
    cabeza=[[0, .3], [W('dudado'), .7, 1.2], [W('felicita') + .4, .85, 1], [W('yo', 43), .2, 1.4], [W('duda', 75), .4, 1.5], [W('fuiste'), .05, 1]],
    recl=[[0, 0], [W('termino'), .6, .8], [W('yo', 43), 0, 1]],
    amanecer=[[0, 0], [W('duda', 75), .15, 4], [W('fuiste'), .4, 2], [FIN - 1, .55, 2]],
    apagado=[W('duda', 75), APAGA - .5],
    marcos=[W('mas', 8) - .1, .08, W('ojo') , W('fuiste') - 99, W('fuiste') - 98],
    ciudad=[[0, 1], [W('duda', 75), .75, 3], [APAGA, .45, 2]],
    espect=W('stack') - 99,
    cam=[
        [0, [.9, 15.3, 3.2], [-.3, 15.0, -3.0], 38, 6.3, .004, 0],
        [W('sientes') - .3, [-13, 21, 27], [0, 14, -1], 38, 31, .0006, 2.2],
        [W('mas', 8) - .05, [4, 14, 54], [0, 12.4, 0], 40, 54, .0003, 2.2],
        [W('estudio') - .1, [-5.5, 18.5, 24], [0, 13.5, -1], 42, 26.1, .0007, 3.5],
        [W('ojo') - .1, [24, 46, 88], [0, 10, -6], 42, 103, .0002, 3.2],
        [W('dudado') - .3, [1.4, 15.1, 1.4], CABEZA, 36, 4.5, .006, 2.4],
        [W('termino') - .2, [.05, 15.08, -2.45], MONITOR, 34, 1.4, .02, 1.6],
        [W('felicita') - .1, [2.2, 15.4, 6.5], [-.35, 14.9, -2.8], 36, 9.6, .003, 1.8],
        [W('yo', 43) - .1, [-1.2, 14.95, -3.0], [-.25, 14.4, -3.45], 36, 1.19, .018, 1.5],
        [W('digo', 49) - .1, [.35, 15.25, -1.85], MONITOR, 38, 2.08, .01, 1.2],
        [W('84') - .3, [-5.5, 18.5, 24], [0, 13.5, -1], 42, 26.1, .0007, 2.0],
        [W('46') - .2, [7, 18.5, 46], [0, 13.6, -1], 40, 47.5, .0005, 2.0],
        [W('si', 68) - .1, [.45, 15.2, -1.7], MONITOR, 36, 2.2, .01, 2],
        [W('porque', 72) - .1, [1.2, 15.45, -1.5], [-.4, 14.85, -2.95], 38, 2.24, .01, 1.6],
        [W('duda', 75) - .1, [4.5, 16.5, 21], [0, 13.6, -1], 40, 22.6, .0008, 2.4],
        [W('fuiste') - 1.5, [.7, 15.05, 5.8], [-.35, 14.85, -3.0], 34, 8.9, .004, 2.2],
        [W('nos', 87) - .1, [6.5, 19, 36], [0, 14.5, -1], 40, 37.8, .0004, 2.8],
    ],
)


def pg(S0, S1, *capas):
    return E.page(S0, round(S1 - S0, 3), list(capas), ESC, marca=('DEBUG', '#02'))


def md(txt, extra=''):
    return f'<div class="md" style="{extra}">{txt}</div>'


def ch(txt):
    return f'<div class="ch">{txt}</div>'


def p1():
    return pg(0, 7.1,
              placa(.1, 2.1, 60, 330, 900, et('Programas con IA') + md('Te <b>felicitan.</b>', 'font-size:110px')),
              placa(W('sabes'), 7, 60, 330, 900, et('Pero') + md('¿Qué parte es <b>tuya</b>?') + ch('¿Y qué parte es de la IA?')))


def p2():
    s = W('pero', 17.5) - .1
    return pg(7.1, s,
              placa(W('sientes'), W('mas', 8) - .1, 60, 330, 900, md('¿Te sientes <b>un impostor</b>?'), cls='velo'),
              placa(W('mas', 8), W('lo', 11) - .1, 60, 300, 900, et('Más de') + md('<span class="ac">la mitad</span> de los programadores', 'font-size:92px') + ch('también.'), cls='velo'),
              placa(W('lo', 11), s - .1, 60, 300, 900, et('El estudio') + f'<div class="gr ac">{N([[0, 0], [W("624"), 624, .8]])}</div>' + md('ingenieros de software'), cls='velo'),
              placa(W('26'), s - .1, 60, 660, 900, ch('de <b>26 países</b>'), cls='velo'))


def p3():
    s = W('yo', 26.5) - .1
    return pg(W('pero', 17.5) - .1, s,
              placa(W('ojo'), W('sea') - .1, 60, 330, 900, et('Ojo') + md('De <b>antes del boom</b> de la IA para programar.'), cls='velo'),
              placa(W('sea'), s - .1, 60, 330, 900, md('Esa sensación <b>no vino con la IA.</b>'), cls='velo'))


def p4():
    s = W('y sí', 40.9) - .1
    return pg(W('yo', 26.5) - .1, s,
              placa(W('dudado'), W('pero', 30.5) - .1, 60, 330, 900, et('Yo') + md('¿Soy <b>suficientemente bueno</b>?')),
              placa(W('pero', 30.5), W('termino') - .1, 60, 330, 900, et('Ahora, con la IA') + md('Esa duda <b>cambió.</b>')),
              placa(W('termino'), W('felicita') - .1, 60, 330, 900, md('Termino una función <b>con Claude.</b>'), cls='velo'),
              placa(W('felicita'), W('pero', 38) - .1, 60, 330, 900, md('Alguien <b>me felicita.</b>')),
              placa(W('pero', 38), s - .1, 60, 1050, 900, et('Lo primero que pienso') + md('«Todo esto lo hizo <b>la IA</b>, ¿no?»'), cls='velo'))


def p5():
    s = W('y', 51) - .1
    fila = lambda t, txt, y: placa(t, s - .1, 60, y, 900, md(txt, 'font-size:72px;margin-top:0'), cls='velo')
    return pg(W('y sí', 40.9) - .1, s,
              placa(W('la', 41.9), W('yo', 43) - .1, 60, 330, 900, et('Y sí') + md('La IA <b>escribe.</b>')),
              fila(W('yo', 43), 'Yo <b>decido</b> qué construir.', 300), fila(W('yo', 45), 'Yo <b>explico</b> el problema.', 400),
              fila(W('yo', 47), 'Yo <b>reviso.</b>', 500), fila(W('yo', 48), 'Yo <b>corrijo.</b>', 600),
              placa(W('digo', 49), s - .1, 60, 1090, 900, md('«Así no.»', 'font-size:130px'), cls='velo'))


def p6():
    s = W('lo', 64) - .1
    return pg(W('y', 51) - .1, s,
              placa(W('no', 51.4), W('84') - .1, 60, 330, 900, md('No soy el único que <b>desconfía.</b>'), cls='velo'),
              placa(W('84'), s - .1, 60, 300, 900, f'<div class="gr">{N([[0, 0], [W("84"), 84, .8]])}<small>%</small></div>' + md('usa o planea usarla.', 'font-size:60px'), cls='velo'),
              placa(W('46'), s - .1, 60, 760, 900, f'<div class="gr ac">{N([[0, 0], [W("46"), 46, .8]])}<small>%</small></div>' + md('no confía en lo que escribe.', 'font-size:60px'), cls='velo'))


def p7():
    s = W('la', 75) - .1
    return pg(W('lo', 64) - .1, s,
              placa(W('stack'), W('si', 68) - .1, 60, 330, 900, et('Encuestas') + md('Stack Overflow, <b>2025</b>'), cls='velo'),
              placa(W('si', 68), W('porque', 72) - .1, 60, 330, 900, md('Si no supiera nada, no sabría <b>cuándo se equivoca.</b>')),
              placa(W('porque', 72), s - .1, 60, 1060, 900, md('Esa parte <b>me corresponde a mí.</b>')))


def p8():
    s = W('nos', 87) - .1
    return pg(W('la', 75) - .1, s,
              placa(W('duda', 75), W('pero', 77.5) - .1, 60, 330, 900, md('La duda <b>no se puede quitar.</b>', 'font-size:92px'), cls='velo'),
              placa(W('pero', 77.5), W('pero', 81) - .1, 60, 330, 900, et('Si te felicitan') + md('La IA <b>escribió.</b>'), cls='velo'),
              placa(W('pero', 81), W('fuiste') - .1, 60, 330, 900, md('Quien dijo «así no» y explicó <b>las reglas del negocio</b>'), cls='velo'),
              placa(W('fuiste'), s - .1, 60, 1000, 900, md('fuiste <b>tú.</b>', 'font-size:150px')))


def p9():
    return pg(W('nos', 87) - .1, FIN, E.tarjeta_final(W('nos', 87), 2))


PAGINAS = [('p1-gancho', 0, 7.1, p1), ('p2-mitad', 7.1, W('pero', 17.5) - .1, p2), ('p3-antes', W('pero', 17.5) - .1, W('yo', 26.5) - .1, p3),
           ('p4-duda', W('yo', 26.5) - .1, W('y sí', 40.9) - .1, p4), ('p5-yo', W('y sí', 40.9) - .1, W('y', 51) - .1, p5), ('p6-encuesta', W('y', 51) - .1, W('lo', 64) - .1, p6),
           ('p7-corresponde', W('lo', 64) - .1, W('la', 75) - .1, p7), ('p8-fuiste', W('la', 75) - .1, W('nos', 87) - .1, p8), ('p9-final', W('nos', 87) - .1, FIN, p9)]

# efectos solo para las animaciones, discretos: placas que entran, cuartos que se marcan, tecleo en el monitor. Sin sonidos de fondo continuos.
for t_ in (.1, W('sabes'), W('sientes'), W('mas', 8), W('lo', 11), W('26'), W('ojo'), W('sea'), W('dudado'), W('pero', 30.5), W('termino'), W('felicita'), W('pero', 38),
           W('la', 41.9), W('yo', 43), W('yo', 45), W('yo', 47), W('yo', 48), W('no', 51.4), W('84'), W('46'), W('stack'), W('si', 68), W('porque', 72),
           W('duda', 75), W('pero', 77.5), W('pero', 81), W('nos', 87)):
    S(t_, 'placa', g=.6)
for i in range(16):
    S(W('mas', 8) + i * .08, 'tic_suave', g=.5)   # cada cuarto ámbar que se marca
S(W('termino') - .6, 'tecla_suave', 1.3, g=.6)
for t_, d_ in ((W('yo', 43), .8), (W('yo', 45), .8), (W('yo', 47), .5), (W('yo', 48), .6), (W('digo', 49), .5)):
    S(t_, 'tecla_suave', d_, g=.65)
S(W('asi', 49.5), 'sub', g=.9); S(W('fuiste'), 'sub', g=.8)

if __name__ == '__main__':
    os.makedirs(D.C['OUT'], exist_ok=True)
    json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(D.C['OUT'], 'efectos.json'), 'w'), indent=0)
    D.escribe(PAGINAS, FIN, subtitulos=lambda G, fin: E.subtitulos(G, fin))
    print(f'FIN {FIN} · {len(SFX)} efectos')
