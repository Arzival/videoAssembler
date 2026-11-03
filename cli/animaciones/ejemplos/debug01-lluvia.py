"""Debug #01 · La falsa sensación de productividad con IA — estilo «Lluvia» (cine nocturno 3D realista).
Un estudio de programador frente a un ventanal mientras llueve; la cámara lo recorre en planos cerrados (gotas, teclas,
vapor, reloj) y travellings lentos. Los datos del estudio de METR (2025) se pegan como post-its en el vidrio y se escriben
en el vaho; en «ya» se apagan el monitor y la lámpara, la lluvia amaina y amanece gris. Cifras = lo que dice el audio.

    python3 cli/animaciones/ejemplos/debug01-lluvia.py [ids…]     (SOLO_HTML=1 → solo .html)
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import debug_kit as D
import lluvia as L
from lluvia import placa, et, linea, N, mov, AMBAR, FRIO

D.configura(1, 'lluvia')
W, F = D.W, D.frase
FIN = 78.0
APAGA = W('ya', 72)

CODIGO = [
    "export async function procesaPago(orden: Orden) {", "  const cliente = await db.clientes.find(orden.clienteId)",
    "  if (!cliente) throw new Error('cliente no existe')", "  const total = orden.items.reduce((s, i) => s + i.precio * i.cant, 0)",
    "  // aplica descuentos antes de impuestos", "  const desc = await reglas.descuentos(cliente, total)",
    "  return cobra({ cliente, total: total - desc })", "}", "", "describe('procesaPago', () => {",
    "  it('rechaza órdenes vacías', async () => {", "    await expect(procesaPago(vacia)).rejects.toThrow()",
    "  })", "  it('aplica el descuento del cliente', async () => {", "    const r = await procesaPago(ordenConDescuento)",
    "    expect(r.total).toBe(totalEsperado)", "  })", "})", "", "const cache = new Map<string, Resultado>()",
    "function clave(o: Orden) { return `${o.clienteId}:${o.items.length}` }", "export function exportaCSV(filas: Fila[]) {",
    "  const cab = Object.keys(filas[0]).join(',')", "  return [cab, ...filas.map(f => Object.values(f).join(','))].join('\\n')",
    "}", "// TODO: revisar el caso de monedas distintas", "import { useState, useEffect } from 'react'",
    "export function Login({ onEntrar }: Props) {", "  const [correo, setCorreo] = useState('')",
    "  const [error, setError] = useState<string | null>(null)", "  useEffect(() => { setError(null) }, [correo])",
    "  return (", "    <form onSubmit={e => { e.preventDefault(); onEntrar(correo) }}>", "      <input value={correo} />",
    "    </form>", "  )", "}", "",
]

ESC = dict(
    apaga=APAGA, vel=9, codigo=CODIGO,
    chat=[[-40, 'yo', 'refactoriza el módulo de pagos'], [-39, 'ia', ''],
          [W('una', 2), 'yo', 'una cosa más: agrega pruebas'], [4.1, 'ia', ''],
          [W('pido'), 'yo', 'ahora cambia el login'], [10.1, 'ia', ''],
          [W('otra', 10), 'yo', 'y otra: que exporte a CSV'], [12.0, 'ia', ''],
          [16.0, 'yo', 'mejor hazlo con caché'], [17.0, 'ia', ''],
          [27.0, 'yo', 'otra cosita'], [27.8, 'ia', ''],
          [41.0, 'yo', 'corrige ese error'], [41.9, 'ia', ''],
          [50.2, 'yo', 'una cosa más'], [50.9, 'ia', ''],
          [60.6, 'yo', 'sigue'], [61.0, 'ia', ''],
          [66.2, 'yo', 'una más y ya'], [67.0, 'ia', '']],
    tazas=[[-1, -.42, -.9], [-1, .6, -.97], [W('pido') + .3, -.28, -1.14], [W('otra', 10) + .2, -.55, -.74],
           [W('fue', 12) + .1, .72, -.74], [W('noche', 13), -.1, -1.32], [W('lento', 50), .46, -1.33]],
    hora=[[0, 192], [W('fue', 12) - .4, 341, 1.8], [53, 352, 10], [73, 362, 5]],
    cabeza=[[0, .25], [W('cansado'), .6, 1.4], [W('noche', 13), .8, 1], [36, .45, 3], [62, .7, 3], [APAGA - .4, .1, 1.6]],
    amanecer=[[0, 0], [12.6, .05, 2], [53.7, .18, 5], [APAGA, .42, 4], [77, .55, 2]],
    lluvia=[[0, 1], [W('algo', 67), .55, 5], [APAGA, .3, 4]],
    empanado=[[0, .25], [12, .55, 4], [30, .68, 6], [APAGA, .45, 5]],
    vaho=[[W('prometieron') + .1, 1.6, '¿más tiempo\nlibre?', -.74, 1.82, .12],
          [W('19') - .1, .9, '+19 %', 1.32, 1.64, .19],
          [W('ya', 72) - .5, .6, 'ya.', 1.25, 1.62, .12]],
    postits=[[W('metr') + .1, 'METR\n2025', -.47, 1.36, -1.594, .06, ''],
             [W('16') + .1, '16\nprogramadores', -.37, 1.33, -1.594, -.05, '#f4c8b8'],
             [W('codigo', 34) + .05, 'código\nabierto', -.43, 1.25, -1.594, .04, '#cfe6b8']],
    cam=[
        # [t, posición, objetivo, fov, foco, apertura, duración]
        [0, [1.52, 1.47, -1.22], [1.6, 1.44, -1.6], 30, .38, .03, 0],
        [W('una', 2) - .5, [-.55, 1.62, .85], [.25, 1.1, -1.3], 38, 2.05, .008, 3.4],
        [W('se', 4.5), [-.42, 1.55, .62], [.25, 1.1, -1.3], 36, 1.85, .009, 2.6],
        [W('ya', 6.5), [.75, 1.35, .55], [.15, 1.15, -1.0], 36, .95, .012, 2.2],
        [W('pido'), [-.06, .93, -.55], [.16, .76, -.8], 34, .38, .028, 1.8],
        [W('cuenta', 11) - .2, [.55, .96, -.45], [.78, .765, -1.08], 32, .72, .02, 1.3],
        [W('curioso') - .2, [-.5, 1.6, 0.0], [-.5, 1.62, -1.6], 34, 1.6, .012, 2.4],
        [W('pero', 19) - .1, [.2, 1.13, -.62], [.2, 1.1, -1.2], 40, .58, .016, 1.8],
        [W('viendo', 21) - .2, [.62, 1.45, .38], [.2, 1.08, -1.2], 34, 1.65, .01, 2.4],
        [W('hecho', 25) - .1, [-.34, 1.3, -.78], [-.42, 1.32, -1.6], 32, .82, .016, 2.6],
        [30.5, [-.36, 1.3, -.84], [-.42, 1.32, -1.6], 32, .76, .016, 5.5],
        [W('con', 36) - .2, [1.5, 1.62, -.25], [1.52, 1.6, -1.6], 34, 1.35, .012, 2.0],
        [W('y', 40), [-.9, 1.45, 1.1], [.9, 1.45, -1.6], 36, 3.1, .006, 3.4],
        [W('al', 45), [-.75, 1.42, .95], [.9, 1.45, -1.6], 34, 2.9, .006, 5],
        [W('esa', 51) - .3, [.1, 1.8, -.4], [.15, .74, -1.0], 48, 1.2, .01, 2.2],
        [W('ojo', 53) - .3, [2.3, 1.85, 1.7], [.3, .95, -1.1], 40, 3.3, .005, 3.0],
        [W('estudio', 59) - .1, [-.55, 1.62, .85], [.25, 1.1, -1.3], 38, 2.05, .008, 2.4],
        [W('pero', 64.5) - .1, [.12, 1.12, -.66], [.14, 1.1, -1.2], 36, .55, .018, 2.0],
        [W('algo', 67) - .1, [.2, 1.13, -.55], [.17, 1.1, -1.2], 32, .66, .016, 3.5],
        [W('asi', 71), [-.75, 1.65, 1.2], [.45, 1.3, -1.6], 36, 2.9, .007, 3.0],
        [W('nos', 74.5) - .1, [-.5, 1.6, .9], [.6, 1.5, -1.6], 36, 2.7, .008, 3.4],
    ],
)


def pg(S0, S1, *capas):
    return L.page(S0, round(S1 - S0, 3), list(capas), ESC)


def md(txt, extra=''):
    return f'<div class="md" style="{extra}">{txt}</div>'


def ch(txt):
    return f'<div class="ch">{txt}</div>'


def p1():
    return pg(0, 6.97,
              placa(.4, 2.3, 60, 330, 900, et('Madrugada') + md('Sigue lloviendo.', 'font-size:64px;color:#c5ccd8')),
              placa(W('una', 2), 6.9, 60, 330, 900, et('Otra vez') + md('«Una cosa más.»', 'font-size:96px')),
              placa(W('se', 4.5), 6.9, 60, 1060, 900, ch('Y si programas con ella,') + md('a ti también <b>te pasa.</b>'), cls='velo'))


def p2():
    return pg(6.97, 14.73,
              placa(W('cansado'), 9.2, 60, 330, 900, et('Cansado') + md('Pero ahí sigo.')),
              placa(W('pido'), 14.6, 60, 330, 900, md('Una cosa.')),
              placa(W('otra', 10), 14.6, 60, 430, 900, md('Y luego otra.')),
              placa(W('fue', 12), 14.6, 60, 1110, 900, et('Sin darme cuenta') + md('Se fue <b>toda la noche.</b>'), cls='velo'))


def p3():
    return pg(14.73, 25.12,
              placa(W('prometieron'), 18.9, 60, 1080, 900, et('La promesa') + md('Con IA, <b>más tiempo libre.</b>'), cls='velo'),
              placa(W('pero', 19), 25.0, 60, 330, 900, et('La realidad') + md('Más tiempo que nunca <b>frente a la pantalla.</b>'), cls='velo'),
              placa(W('viendo', 21), 25.0, 60, 1100, 900, ch('viendo cómo <b>la IA crea cosas.</b>'), cls='velo'))


def p4():
    S1 = 36.31
    return pg(25.12, S1,
              placa(W('metr'), W('16') - .4, 60, 300, 900, et('METR · 2025') + ch('Una organización que <b>investiga IA.</b>'), cls='velo'),
              placa(W('16') - .1, S1 - .1, 60, 300, 900, et('El estudio') + ch('<b>16 programadores con experiencia</b> en proyectos grandes de código abierto.'), cls='velo'))


# eje sensación ↔ realidad (vive en p5 y p6 con tiempo global): 0 = sin IA en x 540; 25 % = 250 px
EJE_Y = 1080


def eje(a, b):
    marc = lambda t0, keys, lbl, color, y: (f'<div class="cp" data-a="{t0:.2f}" data-b="{b:.2f}" style="left:0;top:{y}px;width:1080px;height:{EJE_Y - y + 20}px">'
                                             f'<div class="in"><div {mov(keys)} style="position:absolute;left:0;top:0">'
                                             f'<div style="position:absolute;left:-1px;top:0;width:3px;height:{EJE_Y - y + 14}px;background:{color}"></div>'
                                             f'<div style="position:absolute;left:14px;top:-6px;white-space:nowrap;font:600 22px/1.2 \'IBM Plex Mono\';letter-spacing:.14em;color:{color}">{lbl}</div>'
                                             f'</div></div></div>')
    return (placa(a, b, 80, EJE_Y - 340, 920, '<div style="height:440px"></div>', cls='velo', extra='z-index:9') +
            linea(a, b, 120, EJE_Y, 840, '#eef1f6', 2) +
            placa(a + .2, b, 120, EJE_Y + 22, 400, '<div class="et" style="color:#eef1f6">← más rápido</div>', cls='') +
            placa(a + .2, b, 640, EJE_Y + 22, 320, '<div class="et" style="color:#eef1f6;justify-content:flex-end">más lento →</div>', cls='') +
            placa(a + .3, b, 490, EJE_Y + 70, 200, '<div style="font:600 22px \'IBM Plex Mono\';letter-spacing:.14em;color:#8a93a3;text-align:center">SIN IA</div>', cls='') +
            linea(a + .3, b, 539, EJE_Y - 40, 2, '#8a93a3', 54) +
            marc(W('creian'), [[0, 540], [W('cuarta'), 290, 1.0]], 'ANTES · CREÍAN', FRIO, EJE_Y - 150) +
            marc(W('seguian', 45), [[0, 540], [W('ido', 47), 300, 1.0]], 'AL TERMINAR · CREÍAN', FRIO, EJE_Y - 230) +
            marc(W('realmente', 49), [[0, 540], [W('lento', 50), 730, 1.0]], 'REALIDAD', AMBAR, EJE_Y - 310))


def p5():
    S1 = 45.22
    return pg(36.31, S1,
              placa(W('con', 36), W('y', 40) - .1, 60, 1000, 900,
                    et('Con IA tardaron') + f'<div class="gr ac">{N([[0, 0], [W("19"), 19, .9]])}<small>%</small></div>' + md('más que sin ella.', 'font-size:64px'), cls='velo'),
              placa(W('y', 40), S1 - .1, 60, 330, 900, et('Antes de empezar') + md('Creían que irían <b>una cuarta parte más rápido.</b>', 'font-size:64px'), cls='velo'),
              placa(W('cuarta'), S1 - .1, 60, 1180, 520, md('¼ más rápido', 'font-size:52px;color:#a9c8ff'), cls=''),
              eje(W('y', 40), 53.6))


def p6():
    return pg(45.22, 53.74,
              placa(W('al', 45), W('esa', 51) - .3, 60, 330, 900, et('Al terminar') + md('Seguían creyendo que <b>habían ido más rápido.</b>', 'font-size:64px'), cls='velo'),
              placa(W('cuarta'), W('esa', 51) - .3, 60, 1180, 520, md('¼ más rápido', 'font-size:52px;color:#a9c8ff'), cls=''),
              placa(W('lento', 50), W('esa', 51) - .3, 640, 1180, 420, md('19 % más lento', 'font-size:52px;color:#f2b45a'), cls=''),
              eje(W('y', 40), W('esa', 51) - .3),
              placa(W('esa', 51), 53.6, 60, 330, 900, md('Pero esa no era <b>su sensación.</b>', 'font-size:84px'), cls='velo'))


def p7():
    return pg(53.74, 59.91,
              placa(W('ojo', 53), 59.8, 60, 330, 900, et('Ojo') + md('Un grupo chico.') + ch('y de un solo tipo de proyecto.'), cls='velo'),
              placa(W('no', 57), 59.8, 60, 1040, 900, md('No es que la IA nos haga más lentos <b>a todos.</b>'), cls='velo'))


def p8():
    return pg(59.91, 67.87,
              placa(W('noches', 61), 67.8, 60, 330, 900, et('Mis noches con Claude') + md('Siento que avanzo <b>muchísimo…</b>'), cls='velo'),
              placa(W('solamente', 65), 67.8, 60, 1060, 900, md('…pero a veces solo estoy <b>viendo cómo trabaja.</b>'), cls='velo'))


def p9():
    return pg(67.87, 74.88,
              placa(W('nunca', 69), 74.8, 60, 330, 900, et('Algo muy claro') + md('La IA <b>nunca se cansa.</b>', 'font-size:92px'), cls='velo'),
              placa(W('asi', 71), 74.8, 60, 1000, 900, ch('Si alguien tiene que decir <b>«ya»</b>,')),
              placa(W('eres', 73), 74.8, 60, 1090, 900, md('eres tú.', 'font-size:120px')))


def p10():
    return pg(74.88, FIN, L.tarjeta_final(W('nos', 74.5), 1))


PAGINAS = [('p1-gancho', 0, 6.97, p1), ('p2-noche', 6.97, 14.73, p2), ('p3-promesa', 14.73, 25.12, p3),
           ('p4-estudio', 25.12, 36.31, p4), ('p5-sensacion', 36.31, 45.22, p5), ('p6-realidad', 45.22, 53.74, p6),
           ('p7-ojo', 53.74, 59.91, p7), ('p8-noches', 59.91, 67.87, p8), ('p9-cansa', 67.87, 74.88, p9), ('p10-final', 74.88, FIN, p10)]

if __name__ == '__main__':
    D.escribe(PAGINAS, FIN, subtitulos=lambda G, fin: L.subtitulos(G, fin))
