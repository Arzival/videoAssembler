"""Debug #01 · La falsa sensación de productividad con IA — estilo «Edificio» (cine nocturno 3D en corte).
Un edificio de departamentos de noche con decenas de devs despiertos; la cámara entra y sale del cuarto del narrador, sube
al espectacular de la azotea (la promesa: «más tiempo libre»), marca en ámbar a los 16 del estudio de METR y se aleja
hasta la ciudad entera («un grupo chico»). Al final los cuartos se apagan uno por uno, el monitor del narrador se apaga en
«ya» y amanece. Cifras = lo que dice el audio.

    python3 cli/animaciones/ejemplos/debug01-edificio.py [ids…]     (SOLO_HTML=1 → solo .html)
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import debug_kit as D
import edificio as E
from edificio import placa, et, linea, N, pin, mov, AMBAR, FRIO

D.configura(1, 'edificio')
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
    "    expect(r.total).toBe(850)", "  })", "})", "", "const cache = new Map<string, Resultado>()",
    "function clave(o: Orden) { return `${o.clienteId}:${o.items.length}` }", "export function exportaCSV(filas: Fila[]) {",
    "  const cab = Object.keys(filas[0]).join(',')", "  return [cab, ...filas.map(f => Object.values(f).join(','))].join('\\n')",
    "}", "// TODO: revisar el caso de monedas distintas", "import { useState, useEffect } from 'react'",
    "export function Login({ onEntrar }: Props) {", "  const [correo, setCorreo] = useState('')",
    "  const [error, setError] = useState<string | null>(null)", "  useEffect(() => { setError(null) }, [correo])",
    "  return (", "    <form onSubmit={e => { e.preventDefault(); onEntrar(correo) }}>", "      <input value={correo} />",
    "    </form>", "  )", "}", "",
]

# puntos del mundo (metros): cuarto del narrador con piso en y 13.6, frente abierto en z 0
RELOJ = [-1.36, 15.62, -3.95]
MONITOR = [-.35, 14.72, -3.74]
CABEZA = [-.35, 14.88, -2.75]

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
    tazas=[[-1, -.5, -.98], [-1, .5, -1.0], [W('pido') + .3, -.62, -.75], [W('otra', 10) + .2, .72, -.88],
           [W('fue', 12) + .1, -.75, -1.0], [W('noche', 13), .25, -1.05], [W('lento', 50), .55, -.7]],
    hora=[[0, 192], [W('fue', 12) - .4, 341, 1.8], [53, 352, 10], [73, 362, 5]],
    cabeza=[[0, .25], [W('cansado'), .6, 1.4], [W('noche', 13), .8, 1], [36, .45, 3], [62, .7, 3], [APAGA - .4, .1, 1.6]],
    recl=[[0, 0], [W('solamente', 65) - .3, 1, 1.2], [W('algo', 67), .35, 1.5], [APAGA, .7, 1.2]],
    amanecer=[[0, 0], [12.6, .06, 2], [53.7, .2, 5], [APAGA, .5, 4], [77, .62, 2]],
    apagado=[W('nunca', 69) - .4, APAGA - .5],
    marcos=[W('16') - .1, .07, W('con', 36) - .1, W('ojo', 53) + .2, W('estudio', 59)],
    ciudad=[[0, 1], [W('nunca', 69), .75, 3], [APAGA, .45, 4]],
    espect=W('pero', 19) + .1,
    cam=[
        # [t, posición, objetivo, fov, foco, apertura, duración]
        [0, [-.62, 15.42, -2.95], RELOJ, 34, 1.27, .014, 0],
        [W('una', 2) - .4, [.35, 15.25, -1.85], MONITOR, 38, 2.08, .01, 2.4],
        [W('si', 3.8), [7, 18.5, 46], [0, 13.6, -1], 40, 47.5, .0005, 3.0],
        [W('cansado') - .2, [1.4, 15.1, 1.4], CABEZA, 36, 4.5, .006, 2.6],
        [W('pido'), [-1.2, 14.95, -3.0], [-.25, 14.4, -3.45], 36, 1.19, .018, 2.0],
        [W('cuenta', 11) - .2, [-.5, 15.3, -2.62], RELOJ, 34, 1.6, .014, 1.3],
        [W('curioso') - .25, [.9, 15.3, 3.2], [-.3, 15.0, -3.0], 38, 6.3, .004, 1.1],
        [W('prometieron') - .2, [6, 27.5, 24.8], [0, 27.3, -1.86], 38, 27.3, .0006, 2.4],
        [W('pero', 19) - .05, [-5.5, 18.5, 24], [0, 13.5, -1], 42, 26.1, .0007, 2.3],
        [W('viendo', 21) - .2, [.05, 15.08, -2.45], MONITOR, 34, 1.4, .02, 2.3],
        [W('hecho', 25) - .1, [0, 13, 56], [0, 12.2, 0], 40, 56, .0003, 3.2],
        [30.2, [4, 14, 54], [0, 12.4, 0], 40, 54, .0003, 6],
        [W('con', 36) - .1, [-13, 21, 27], [0, 14, -1], 38, 31, .0006, 3.0],
        [W('al', 45) - .2, [-7, 16, 21], [0, 14.2, -1], 38, 23.2, .0007, 8.0],
        [W('esa', 51) - .1, [2.2, 15.4, 6.5], [-.35, 14.9, -2.8], 36, 9.6, .003, 2.6],
        [W('ojo', 53) - .3, [24, 46, 88], [0, 10, -6], 42, 103, .0002, 3.4],
        [W('no', 57) - .1, [28, 50, 94], [0, 10, -6], 42, 110, .0002, 3.5],
        [W('estudio', 59) - .1, [1.6, 15.3, 2.4], CABEZA, 36, 5.5, .005, 2.8],
        [W('siento', 63) - .15, [.45, 15.2, -1.7], MONITOR, 36, 2.2, .01, 2.2],
        [W('solamente', 65) - .1, [1.2, 15.45, -1.5], [-.4, 14.85, -2.95], 38, 2.24, .01, 2.0],
        [W('algo', 67) - .1, [4.5, 16.5, 21], [0, 13.6, -1], 40, 22.6, .0008, 2.8],
        [W('asi', 71), [.7, 15.05, 5.8], [-.35, 14.85, -3.0], 34, 8.9, .004, 2.3],
        [W('nos', 74.5) - .1, [6.5, 19, 36], [0, 14.5, -1], 40, 37.8, .0004, 3.0],
    ],
)


def pg(S0, S1, *capas):
    return E.page(S0, round(S1 - S0, 3), list(capas), ESC)


def md(txt, extra=''):
    return f'<div class="md" style="{extra}">{txt}</div>'


def ch(txt):
    return f'<div class="ch">{txt}</div>'


def p1():
    return pg(0, 6.97,
              pin(.5, 2.3, RELOJ, '<small>HORA</small>madrugada', dx=-200, dy=-560),
              placa(W('una', 2), 6.9, 60, 330, 900, et('Otra vez') + md('«Una cosa más.»', 'font-size:96px')),
              placa(W('se', 4.5), 6.9, 60, 1060, 900, ch('Y si programas con ella,') + md('a ti también <b>te pasa.</b>')))


def p2():
    return pg(6.97, 14.73,
              placa(W('cansado'), 9.2, 60, 330, 900, et('Cansado') + md('Pero ahí sigo.')),
              placa(W('pido'), W('fue', 12) - .15, 60, 330, 900, md('Una cosa.')),
              placa(W('otra', 10), W('fue', 12) - .15, 60, 430, 900, md('Y luego otra.')),
              placa(W('fue', 12), 14.6, 60, 330, 900, et('Sin darme cuenta') + md('Se fue <b>toda la noche.</b>')))


def p3():
    return pg(14.73, 25.12,
              placa(W('prometieron'), W('pero', 19) - .1, 60, 330, 900, et('La promesa') + ch('Nos prometieron que con IA…'), cls='velo'),
              placa(W('pero', 19), 25.0, 60, 330, 900, et('La realidad') + md('Más tiempo que nunca <b>frente a la pantalla.</b>'), cls='velo'),
              placa(W('viendo', 21), 25.0, 60, 1100, 900, ch('viendo cómo <b>la IA crea cosas.</b>'), cls='velo'))


def p4():
    S1 = 36.31
    return pg(25.12, S1,
              placa(W('metr'), W('16') - .35, 60, 290, 900, et('METR · 2025') + ch('Organización que <b>investiga IA.</b>'), cls='velo'),
              placa(W('16') - .2, W('proyectos', 33) - .3, 60, 290, 900,
                    md('<span class="ac">16</span> programadores <b>con experiencia</b>', 'font-size:58px;margin-top:0'), cls='velo'),
              placa(W('proyectos', 33), S1 - .1, 60, 290, 900, ch('en proyectos grandes de <b>código abierto.</b>'), cls='velo'))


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
              placa(W('19') - .25, S1 - .1, 60, 300, 900,
                    et('Con IA tardaron') + f'<div class="gr ac">{N([[0, 0], [W("19"), 19, .9]])}<small>%</small></div>' + md('más que sin ella.', 'font-size:64px')),
              placa(W('cuarta'), S1 - .1, 60, 1180, 520, md('¼ más rápido', 'font-size:52px;color:#a9c8ff'), cls=''),
              eje(W('y', 40), 53.6))


def p6():
    return pg(45.22, 53.74,
              placa(W('al', 45), 53.6, 60, 330, 900, et('Al terminar') + md('Seguían creyendo que <b>habían ido más rápido.</b>'), cls='velo'),
              placa(W('cuarta'), 53.6, 60, 1180, 520, md('¼ más rápido', 'font-size:52px;color:#a9c8ff'), cls=''),
              placa(W('lento', 50), 53.6, 640, 1180, 420, md('19 % más lento', 'font-size:52px;color:#f2b45a'), cls=''),
              placa(W('esa', 51), 53.6, 60, 580, 900, md('Pero esa no era <b>su sensación.</b>', 'font-size:64px;color:#c5ccd8'), cls='velo'),
              eje(W('y', 40), 53.6))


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
              placa(W('nunca', 69), 74.8, 60, 330, 900, et('Algo muy claro') + md('La IA <b>nunca se cansa.</b>', 'font-size:92px')),
              placa(W('asi', 71), 74.8, 60, 1000, 900, ch('Si alguien tiene que decir <b>«ya»</b>,')),
              placa(W('eres', 73), 74.8, 60, 1090, 900, md('eres tú.', 'font-size:120px')))


def p10():
    return pg(74.88, FIN, E.tarjeta_final(W('nos', 74.5), 1))


PAGINAS = [('p1-gancho', 0, 6.97, p1), ('p2-noche', 6.97, 14.73, p2), ('p3-promesa', 14.73, 25.12, p3),
           ('p4-estudio', 25.12, 36.31, p4), ('p5-sensacion', 36.31, 45.22, p5), ('p6-realidad', 45.22, 53.74, p6),
           ('p7-ojo', 53.74, 59.91, p7), ('p8-noches', 59.91, 67.87, p8), ('p9-cansa', 67.87, 74.88, p9), ('p10-final', 74.88, FIN, p10)]

if __name__ == '__main__':
    D.escribe(PAGINAS, FIN, subtitulos=lambda G, fin: E.subtitulos(G, fin))
