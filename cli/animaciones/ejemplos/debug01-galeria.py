"""Debug #01 · La falsa sensación de productividad con IA — estilo «Galería» (museo de noche, full 3D).
Una sala de museo vacía: cada idea es una instalación bajo su cenital (vitrina del escritorio de madrugada, cinta de
peticiones y reloj de muro, silla de playa de la promesa, reloj de arena de tokens, 16 pedestales del estudio de METR,
monolitos de sensación y realidad, brazo robótico que no se cansa). Al final los focos se apagan uno a uno.
Cifras = lo que dice el audio.

    python3 cli/animaciones/ejemplos/debug01-galeria.py [ids…]     (SOLO_HTML=1 → solo .html)
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import debug_kit as D
import galeria as M
from galeria import placa, et, N

D.configura(1, 'galeria')
W, F = D.W, D.frase
FIN = 78.0
APAGA = W('ya', 72)
T_FIN = W('nos', 74.5)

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

# encendido de cada pieza: se prende cuando se habla de ella y queda tenue después; al final se apagan una a una
def foco(on, tenue=None, nivel=.38):
    k = [[0, 0], [on, 1, .3]]
    if tenue is not None:
        k.append([tenue, nivel, 1.2])
    return k


APAGADO = [T_FIN + .1 + i * .18 for i in range(7)]
FOCOS = dict(
    A=foco(-1, 9.0) + [[60.5, .2, 1], [APAGADO[0], 0, .25]],
    B=foco(W('pido') - .5, 14.9) + [[60.5, .2, 1], [APAGADO[1], 0, .25]],
    C=foco(W('prometieron') - .4, W('pero', 19)) + [[60.5, .2, 1], [APAGADO[2], 0, .25]],
    D=foco(W('pero', 19) - .3, 25.3) + [[60.5, .2, 1], [APAGADO[3], 0, .25]],
    E=foco(W('metr') - .6, 36.4) + [[W('ojo', 53) - .4, 1, .6], [60.5, .2, 1], [APAGADO[4], 0, .25]],
    F=foco(W('con', 36) - .4, 53.9) + [[60.5, .2, 1], [APAGADO[5], 0, .25]],
    G=foco(59.6) + [[APAGADO[6], 0, .25]],
)

ESC = dict(
    apaga=APAGA, vel=9, codigo=CODIGO, focos=FOCOS,
    sala=[[0, 1], [T_FIN, 0, 2.2]],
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
    tazas=[[-1, -.5, -.98], [-1, .42, -1.0], [W('pido') + .3, -.36, -1.06], [W('otra', 10) + .2, -.2, -.82], [W('noche', 13), .25, -1.15]],
    cabezaA=[[0, .25], [W('cansado'), .65, 1.4], [W('noche', 13), .85, 1]],
    hora=[[0, 192], [W('fue', 12) - .3, 400, 2.2]],
    cinta=[[0, .22], [W('pido'), .4, .8], [W('otra', 10), .9, 1.2], [W('noche', 13), .5, 2]],
    arena=[[0, .12], [W('pero', 19), .3, 4], [W('viendo', 21), .62, 4], [36, .85, 10], [70, 1, 6]],
    mini=[W('16') + .15, .07],
    alto=dict(creian=[[0, 0], [W('cuarta') - .3, 1, 1.1]], sin=[[0, 0], [W('sin', 38) - .2, 1, 1.1]], con=[[0, 0], [W('tardaron') - .1, 1, 1.4]]),
    filo=[[0, 0], [W('realmente', 49), 1, .4]],
    robot=[[0, 1], [APAGA, 0, 1.2]],
    cabezaG=[[0, .1], [W('solamente', 65), .4, 1.5]],
    sueno=[[0, 0], [W('cansa', 70) - .9, 1, 1.6], [APAGA + .2, .55, 1.2]],
    cam=[
        # [t, posición, objetivo, fov, foco, apertura, duración]
        [0, [2.9, 1.75, 2.4], [0, 1.15, -2.6], 34, 5.9, .003, 0],
        [.2, [2.2, 1.65, 1.2], [0, 1.18, -2.6], 34, 4.6, .003, 2.6],
        [W('una', 2) - .3, [.5, 1.7, -1.35], [0, 1.3, -3.3], 26, 2.05, .006, 2.2],
        [W('programas') - .1, [1.95, 1.25, -.9], [0, 1.18, -2.7], 32, 2.7, .004, 2.4],
        [W('cansado') - .3, [2.35, 1.62, -1.55], [-.05, 1.35, -2.75], 30, 2.6, .005, 1.8],
        [W('pido') - .5, [3.9, 1.75, -.8], [5.2, .85, -2.9], 34, 2.6, .005, 1.9],
        [W('otra', 10), [4.75, 1.85, -1.85], [5.05, .86, -2.9], 30, 1.45, .008, 1.4],
        [W('fue', 12) - .5, [5.2, 2.0, -1.4], [5.2, 3.45, -5.5], 34, 4.3, .003, 1.7],
        [W('curioso') - .3, [7.9, 1.95, .7], [10, .55, -2.7], 36, 4.1, .003, 2.2],
        [W('libre', 18) - .6, [8.75, 1.35, -.6], [10.05, .5, -2.7], 34, 2.5, .005, 1.6],
        [W('pero', 19) - .3, [13.1, 1.5, -.3], [14.6, 1.4, -2.7], 36, 2.8, .004, 2.0],
        [W('viendo', 21) - .3, [14.35, 1.5, -1.55], [14.6, 1.38, -2.7], 28, 1.16, .009, 2.0],
        [W('hecho', 25) - .3, [17.2, 2.9, 2.6], [20.3, .9, -1.9], 40, 5.4, .002, 2.6],
        [W('16') - .4, [18.6, 2.3, 1.6], [20.3, .95, -1.9], 38, 3.9, .003, 3.2],
        [W('proyectos', 33) - .5, [22.6, 2.0, 1.7], [20.3, 1.0, -1.9], 36, 4.2, .003, 3.5],
        [W('con', 36) - .4, [15.2, 1.45, -1.55], [15.2, 1.2, 3.3], 52, 4.85, .002, 2.0],
        [W('antes', 40), [15.55, 1.35, -1.3], [15.35, 1.15, 3.3], 50, 4.6, .002, 4.5],
        [W('al', 45), [16.75, 1.1, .7], [16.12, .95, 3.3], 40, 2.7, .005, 2.0],
        [W('realmente', 49) - .3, [14.1, .95, -.9], [14.55, 1.55, 3.3], 44, 4.3, .003, 1.6],
        [W('esa', 51) - .2, [15.45, 1.45, -1.4], [15.3, 1.15, 3.3], 50, 4.7, .002, 2.0],
        [W('ojo', 53) - .4, [24.6, 4.9, 5.6], [19.6, .6, -1.6], 44, 9.5, .0015, 3.0],
        [W('no', 57) - .2, [24.2, 4.4, 5.0], [19.0, .7, -1.2], 40, 9.0, .0015, 3.0],
        [59.7, [7.6, 1.65, 1.9], [6.2, 1.0, 4.4], 34, 2.7, .004, 2.4],
        [W('solamente', 65) - .5, [4.55, 1.38, 2.7], [5.9, .95, 4.25], 40, 2.05, .006, 2.0],
        [W('algo', 67) - .3, [6.15, 1.9, -.1], [6.3, .95, 3.9], 40, 3.9, .003, 2.2],
        [W('asi', 71), [6.3, 1.75, .5], [6.35, .95, 3.95], 38, 3.3, .003, 3.0],
        [T_FIN - .2, [10.5, 2.3, .2], [5.5, 1.3, -1.0], 40, 5.5, .002, 3.2],
    ],
)


def pg(S0, S1, *capas):
    return M.page(S0, round(S1 - S0, 3), list(capas), ESC)


def md(txt, extra=''):
    return f'<div class="md" style="{extra}">{txt}</div>'


def ch(txt):
    return f'<div class="ch">{txt}</div>'


def p1():
    return pg(0, 6.97,
              placa(.2, 2.4, 60, 330, 900, et('Sala 1') + md('Ya es <i>de madrugada.</i>', 'font-size:104px')),
              placa(W('una', 2), 6.9, 60, 330, 900, et('Otra vez') + md('«Una cosa más.»', 'font-size:104px')),
              placa(W('se', 4.5), 6.9, 60, 1070, 900, ch('Y si programas con ella,') + md('a ti también <i>te pasa.</i>'), cls='velo'))


def p2():
    return pg(6.97, 14.73,
              placa(W('cansado'), 9.2, 60, 330, 900, et('Cansado') + md('Pero ahí sigo.')),
              placa(W('pido'), W('fue', 12) - .2, 60, 330, 900, md('Una cosa.')),
              placa(W('otra', 10), W('fue', 12) - .2, 60, 430, 900, md('Y luego otra.')),
              placa(W('fue', 12), 14.6, 60, 1070, 900, et('Sin darme cuenta') + md('Se fue <i>toda la noche.</i>'), cls='velo'))


def p3():
    return pg(14.73, 25.12,
              placa(W('prometieron'), 18.9, 60, 330, 900, et('La promesa') + md('Con IA, <i>más tiempo libre.</i>', 'font-size:96px')),
              placa(W('pero', 19), 25.0, 60, 330, 900, et('La realidad') + md('Más tiempo que nunca <i>frente a la pantalla.</i>'), cls='velo'),
              placa(W('viendo', 21), 25.0, 60, 1100, 900, ch('viendo cómo <b>la IA crea cosas.</b>'), cls='velo'))


def p4():
    S1 = 36.31
    return pg(25.12, S1,
              placa(W('metr'), S1 - .1, 60, 330, 900, et('METR · 2025') + md('Una organización que <i>investiga IA.</i>')),
              placa(W('16') - .3, S1 - .1, 60, 850, 900, f'<div class="gr ac" style="font-size:200px">{N([[0, 0], [W("16"), 16, 1.1]])}</div>'
                    + md('programadores con experiencia', 'font-size:58px'), cls='velo'),
              placa(W('proyectos', 33), S1 - .1, 60, 1235, 900, ch('en proyectos grandes de <b>código abierto.</b>'), cls='velo'))


def p5():
    S1 = 45.22
    return pg(36.31, S1,
              placa(W('con', 36), S1 - .1, 60, 300, 900,
                    et('Con IA tardaron') + f'<div class="gr ac">{N([[0, 0], [W("19"), 19, .9]], pre="+")}<small>%</small></div>' + md('más que sin ella.', 'font-size:64px')),
              placa(W('cuarta'), S1 - .1, 60, 1080, 900, et('Antes de empezar creían') + md('ir <i>¼ más rápido.</i>', 'font-size:72px'), cls='velo'))


def p6():
    return pg(45.22, 53.74,
              placa(W('al', 45), 53.6, 60, 330, 900, et('Al terminar') + md('Seguían creyendo que <i>habían ido más rápido.</i>')),
              placa(W('realmente', 49), 51.3, 60, 1050, 900, et('La realidad') + md('Iban <i>más lento.</i>', 'font-size:96px;color:#e0a04a'), cls='velo'),
              placa(W('esa', 51), 53.6, 60, 1050, 900, md('Pero esa no era <i>su sensación.</i>', 'font-size:72px'), cls='velo'))


def p7():
    return pg(53.74, 59.91,
              placa(W('ojo', 53), 59.8, 60, 330, 900, et('Ojo') + md('Un grupo chico.') + ch('y de un solo tipo de proyecto.')),
              placa(W('no', 57), 59.8, 60, 1040, 900, md('No es que la IA nos haga más lentos <i>a todos.</i>'), cls='velo'))


def p8():
    return pg(59.91, 67.87,
              placa(W('noches', 61), 67.8, 60, 330, 900, et('Mis noches con Claude') + md('Siento que avanzo <i>muchísimo…</i>'), cls='velo'),
              placa(W('solamente', 65), 67.8, 60, 1060, 900, md('…pero a veces solo estoy <i>viendo cómo trabaja.</i>'), cls='velo'))


def p9():
    return pg(67.87, 74.88,
              placa(W('nunca', 69), 74.8, 60, 330, 900, et('Algo muy claro') + md('La IA <i>nunca se cansa.</i>', 'font-size:100px')),
              placa(W('asi', 71), 74.8, 60, 1000, 900, ch('Si alguien tiene que decir <b>«ya»</b>,'), cls='velo'),
              placa(W('eres', 73), 74.8, 60, 1100, 900, md('<i>eres tú.</i>', 'font-size:130px')))


def p10():
    return pg(74.88, FIN, M.tarjeta_final(T_FIN + .4, 1))


PAGINAS = [('p1-gancho', 0, 6.97, p1), ('p2-noche', 6.97, 14.73, p2), ('p3-promesa', 14.73, 25.12, p3),
           ('p4-estudio', 25.12, 36.31, p4), ('p5-medicion', 36.31, 45.22, p5), ('p6-sensacion', 45.22, 53.74, p6),
           ('p7-ojo', 53.74, 59.91, p7), ('p8-noches', 59.91, 67.87, p8), ('p9-cansa', 67.87, 74.88, p9), ('p10-final', 74.88, FIN, p10)]

if __name__ == '__main__':
    D.escribe(PAGINAS, FIN, subtitulos=lambda G, fin: M.subtitulos(G, fin))
