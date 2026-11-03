"""Debug #01 — «La sensación falsa de productividad» en estilo Informe (periodismo de datos sobre papel).

    python3 cli/animaciones/ejemplos/debug01-informe.py [ids…]     (SOLO_HTML=1 → solo HTML)
Cifras en pantalla = las del audio: estudio de METR (2025), 16 programadores, 19 % más tiempo con IA, esperaban ir una cuarta
parte más rápido. No se muestra ninguna otra cifra del estudio.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import debug_kit as D
import informe as I
from informe import (el, titular, dek, dato, etiqueta, num, barra, regla, nota, cita, marca, color_en, svg, reloj, nueva,
                     TINTA, OXIDO, GRIS, LINEA)

D.configura(1, 'informe')
W, F = D.W, D.frase
FIN = 78.0

# cortes de página (segundos de voz-editada)
T1 = W('ya', 6.5)                 # «Ya estoy cansado»
T2 = W('lo', 14.5)                # «Lo curioso»
T3 = W('de', 24.9)                # «De hecho»
T4 = W('con', 36.0)               # «Con IA tardaron»
T5 = W('y', 45.0)                 # «Y al terminar»
T6 = W('pero', 53.5)              # «Pero ojo»
T7 = W('pero', 59.8)              # «Pero el estudio»
T8 = W('y', 67.7)                 # «Y algo que quiero»
T9 = W('nos', 74.7)               # «Nos vemos»


def seccion(n, txt, y, i):
    """Encabezado de sección: número en óxido + versalitas mono + filete."""
    return (etiqueta(f'<span style="color:{OXIDO}">{n:02d}</span> &nbsp;{txt}', 60, y, i, size=26, color=TINTA) +
            regla(60, y + 46, 960, i + .05, .5, TINTA, 1))


# ---------------------------------------------------------------- 1 · gancho: madrugada, «una cosa más»
def p1():
    S0, S1 = 0, T1; nueva(S0)
    b = seccion(1, 'Madrugada', 300, 0)
    b += num(2 * 60 + 41, 2 * 60 + 47, 60, 380, 230, 0, d=W('madrugada', fin=True), fmt='hhmm')
    b += etiqueta('a. m. · hora local', 66, 640, W('madrugada'), size=26)
    b += reloj(720, 400, 140, .1, [(0, 2 + 41 / 60), (W('madrugada', fin=True), 2 + 47 / 60), (S1, 2 + 49 / 60)])
    # registro de peticiones: «una cosa más»
    t = W('sigo')
    b += regla(60, 720, 960, t - .1, .4, TINTA, 1)
    b += etiqueta('registro de peticiones', 60, 740, t - .05, size=24)
    filas = [('37', 'Arregla este test.', t), ('38', 'Ahora agrega el filtro.', t + .45),
             ('39', 'Y una cosa más…', W('cosa', 2.0)), ('40', 'Una cosa más.', W('mas', 2.5))]
    for k, (n, txt, ti) in enumerate(filas):
        y = 800 + k * 72
        ac = OXIDO if k >= 2 else TINTA
        b += el(f'<span class="mon" style="color:{GRIS};font-size:24px">#{n}</span>', 60, y + 10, ti, fx='cut')
        b += el(txt, 160, y, ti, fx='type', d=.3, st=f'font-size:44px;color:{ac};white-space:nowrap', cls='ser it')
        b += regla(60, y + 64, 960, ti + .05, .3, '#cfc6b5', 1)
    # «a ti también te pasa»
    b += cita(f'Si programas con ella, a ti también te {marca("pasa", W("pasa"))}.', 60, 1130, 58, W('si', 3.5), w=940)
    return I.page(b, S0, S1, entra=False)


# ---------------------------------------------------------------- 2 · se me fue la noche (línea de tiempo)
def p2():
    S0, S1 = T1, T2; nueva(S0)
    b = titular('Ya estoy cansado,', 60, 300, 104, W('estoy'))
    b += titular(f'pero ahí {color_en("sigo", W("sigo"))}.', 60, 420, 104, W('pero', 7.5), it=True)
    # eje de la noche 22:00 → 06:00
    x0, x1, y = 90, 990, 900
    hx = lambda h: x0 + (x1 - x0) * (((h - 22) % 24) / 8)
    t0 = W('le', 9.0)
    b += etiqueta('una noche · peticiones a la IA', 60, 640, t0 - .2, size=24)
    b += regla(x0, y, x1 - x0, t0 - .1, .7, TINTA, 2)
    for k, h in enumerate([22, 0, 2, 4, 6]):
        b += barra(hx(h) - 1, y - 14, 2, 28, t0 + .05 * k, .1, TINTA, fx='cut')
        b += etiqueta(f'{h:02d}:00', hx(h) - 44, y + 30, t0 + .05 * k, size=24, color=TINTA, fx='cut')
    # cada petición = una marca vertical; la densidad sube con la noche
    marcas = [22.3, 22.9, 23.4, 23.8]
    h = 24.1
    while h < 29.2:
        marcas.append(h)
        h += max(.11, .42 - (h - 24) * .07)
    tw = [W('pido'), W('cosa', 9.5), W('otra', 10.5)]
    tf = W('noche', 13.0)
    for k, hm in enumerate(marcas):
        ti = tw[k] if k < 3 else tw[2] + (tf - .3 - tw[2]) * (k - 3) / (len(marcas) - 4)
        alto = 60 + (k % 4) * 14
        b += barra(hx(hm % 24) - 2, y - alto - 6, 4, alto, ti, .18, OXIDO if hm > 28.5 else TINTA, fx='growy')
    # hora final anotada
    b += svg(f'<path d="M0 0 L0 110" stroke="{OXIDO}" stroke-width="2" pathLength="1" fill="none"/>', hx(5.2), 700, 4, 110, tf - .1, .3)
    b += num(5 * 60 + 2, 5 * 60 + 12, hx(5.2) - 230, 640, 64, tf - .1, .4, fmt='hhmm', color=OXIDO)
    b += titular(f'…y se me fue toda la {marca("noche", tf)}.', 60, 1060, 86, W('ya', 12.4), it=True)
    return I.page(b, S0, S1)


# ---------------------------------------------------------------- 3 · la promesa vs lo que pasó
def p3():
    S0, S1 = T2, T3; nueva(S0)
    t = W('prometieron')
    b = seccion(2, 'La promesa', 300, W('curioso'))
    b += titular('Nos prometieron que con IA tendríamos', 60, 380, 76, t, w=960)
    b += titular(f'{marca("más tiempo libre", W("tiempo", 17.5))}.', 60, 545, 104, W('mas', 17.5), it=True)
    # esquema de un día: tiempo libre vs pantalla (cualitativo, sin cifras)
    y = 760
    b += etiqueta('esquema · no a escala', 60, y, W('tener') , size=22)
    b += dato('Lo prometido', 60, y + 48, 34, W('tener'), color=GRIS)
    b += barra(60, y + 100, 420, 46, W('tener') + .1, .6, '#cfc6b5')
    b += barra(480, y + 100, 520, 46, W('libre') - .2, .7, TINTA)
    b += etiqueta('pantalla', 64, y + 160, W('libre') - .1, size=22)
    b += etiqueta('tiempo libre', 486, y + 160, W('libre'), size=22, color=TINTA)
    # cámara baja a «lo que pasó»
    tp = W('pero', 18.8)
    b += seccion(3, 'Lo que pasó', 1080, tp)
    b += dato('Lo real', 60, 1160, 34, tp + .2, color=GRIS)
    b += barra(60, 1212, 820, 46, W('pasamos'), 1.0, OXIDO)
    b += barra(880, 1212, 120, 46, W('nunca') - .2, .5, '#cfc6b5')
    b += etiqueta('pantalla', 64, 1272, W('pasamos') + .3, size=22, color=OXIDO)
    b += etiqueta('libre', 886, 1272, W('nunca'), size=22)
    b += titular(f'Más tiempo que nunca {marca("pegados a la computadora", W("computadora"))},', 60, 1340, 74, W('nunca'), w=960)
    b += dek('viendo cómo la IA crea cosas.', 60, 1520, 64, W('viendo'))
    return I.page(b, S0, S1, cam=[(tp - .1, 700, .9)])


# ---------------------------------------------------------------- 4 · el estudio de METR
def p4():
    S0, S1 = T3, T4; nueva(S0)
    b = seccion(4, 'El estudio', 300, W('hecho'))
    b += titular('METR<sup>1</sup>', 60, 370, 190, W('metr'))
    b += dek('una organización que investiga IA', 60, 590, 52, W('una', 26.0))
    b += num(2000, 2025, 740, 450, 110, W('hizo'), d=W('2025', fin=True) - W('hizo'), color=OXIDO)
    b += etiqueta('estudio publicado en', 746, 420, W('hizo'), size=22)
    # 16 programadores: gráfica de unidades
    t16 = W('16')
    b += regla(60, 700, 960, t16 - .2, .4, TINTA, 1)
    b += num(0, 16, 60, 730, 200, t16, d=.7)
    b += dato('programadores<br>con experiencia', 330, 770, 46, W('programadores'), w=600)
    for k in range(16):
        cx, cy = 60 + (k % 8) * 120, 990 + (k // 8) * 120
        ti = t16 + .05 + k * .045
        b += el(f'<svg width="84" height="84"><rect x="2" y="2" width="80" height="80" fill="none" stroke="{TINTA}" stroke-width="3" pathLength="1"/>'
                f'<path d="M22 30 L36 42 L22 54 M44 56 L62 56" stroke="{OXIDO}" stroke-width="4" fill="none" pathLength="1"/></svg>',
                cx, cy, ti, fx='draw', d=.35)
    b += dato(f'en {marca("proyectos grandes de código abierto", W("grandes"), TINTA, sub=True)}', 60, 1250, 44, W('en', 33.5), w=960)
    b += nota(1, 'METR (2025). Estudio con 16 programadores con experiencia en proyectos grandes de código abierto.', 60, 1330 + 0, W('codigo'))
    return I.page(b, S0, S1, cam=[(W('en', 33.5) - .2, 140, .7)])


# ---------------------------------------------------------------- 5 · resultado: 19 % más tiempo; esperaban una cuarta parte menos
def p5():
    S0, S1 = T4, T5; nueva(S0)
    t = W('tardaron')
    b = seccion(5, 'Resultado', 300, S0)
    b += titular('Con IA tardaron', 60, 370, 92, S0 + .05)
    b += num(0, 19, 60, 470, 260, W('19'), d=.8, suf=' %', color=OXIDO)
    b += titular('más que sin ella.', 690, 560, 66, W('mas', 38.0), w=320, it=True)
    # barras de tiempo por tarea
    y, esc = 820, 700 / 119
    b += etiqueta('tiempo por tarea · sin IA = 100', 60, y - 50, t, size=22)
    b += dato('Sin IA', 60, y, 34, t + .1)
    b += barra(240, y + 2, 100 * esc, 40, t + .15, .7, TINTA)
    b += dato('Con IA', 60, y + 80, 34, W('19') - .1)
    b += barra(240, y + 82, 119 * esc, 40, W('19'), .9, OXIDO)
    b += svg(f'<path d="M{100 * esc} 0 L{100 * esc} 150" stroke="{TINTA}" stroke-width="1.5" stroke-dasharray="6 6" fill="none"/>', 240, y - 6, 720, 150, W('19') + .3, .2, fx='cut')
    b += etiqueta('+19 %', 240 + 100 * esc + 8, y + 136, W('19') + .6, size=26, color=OXIDO, fx='cut')
    # lo que esperaban
    te = W('creian')
    b += regla(60, 1030, 960, W('antes') - .1, .4, TINTA, 1)
    b += dato('Lo que esperaban', 60, 1060, 34, W('antes'), color=GRIS)
    b += el('', 240, 1124, te, fx='grow', d=.7, w=75 * esc, st=f'height:40px;border:2px dashed {TINTA}', cls='bar')
    b += dato('Con IA', 60, 1122, 34, te)
    b += titular(f'una {marca("cuarta parte", W("cuarta"))} más rápido', 60, 1200, 66, W('cuarta'), w=960, it=True)
    b += svg(f'<path d="M{75 * esc} 0 L{100 * esc} 0 M{75 * esc} -10 L{75 * esc} 10" stroke="{OXIDO}" stroke-width="3" fill="none" pathLength="1"/>',
             240, 1180, 720, 20, W('cuarta') + .2, .4)
    b += etiqueta('−25 %', 240 + 75 * esc - 4, 1094, W('parte', 42.5) + .2, size=24, color=OXIDO, fx='cut')
    return I.page(b, S0, S1, cam=[(W('antes') - .2, 120, .7)])


# ---------------------------------------------------------------- 6 · la brecha: lo que sintieron vs lo que pasó
def p6():
    S0, S1 = T5, T6; nueva(S0)
    b = seccion(6, 'Percepción', 300, S0)
    b += titular('Al terminar, seguían creyendo que habían ido más rápido.', 60, 370, 70, W('terminar'), w=960)
    # eje vertical: más rápido ↑ / más lento ↓
    y0, x = 900, 200
    t = W('creyendo')
    b += regla(120, y0, 860, t, .6, TINTA, 2)
    b += etiqueta('↑ más rápido', 130, 650, t + .2, size=24)
    b += etiqueta('↓ más lento', 130, 1120, W('realmente'), size=24)
    b += etiqueta('igual que sin IA', 760, y0 + 12, t + .3, size=20)
    # punto «lo que sintieron» (sin cifra)
    ts = W('rapido', 47.5)
    b += el(f'<div style="width:40px;height:40px;border-radius:50%;border:4px solid {TINTA};background:#f1ece2"></div>', 330, 730, ts, fx='dot', d=.3)
    b += dato('Lo que sintieron', 390, 728, 36, ts + .1, color=TINTA)
    # punto real −19 %
    tr = W('lento', 50.0)
    b += el(f'<div style="width:40px;height:40px;border-radius:50%;background:{OXIDO}"></div>', 330, 1040, tr - .3, fx='dot', d=.3)
    b += dato(f'Lo que pasó: <b style="color:{OXIDO}">19 % más lento</b>', 390, 1040, 36, tr - .2, w=600)
    b += svg(f'<path d="M20 0 L20 240 M8 224 L20 242 L32 224" stroke="{OXIDO}" stroke-width="3" fill="none" pathLength="1"/>', 330, 778, 40, 250, tr, .6)
    b += etiqueta('la brecha', 380, 860, tr + .5, size=22, color=OXIDO)
    # cita
    tq = W('pero', 51.0)
    b += cita(f'Esa no era su {marca("sensación", W("sensacion"))}.', 60, 1210, 70, tq, w=960)
    return I.page(b, S0, S1)


# ---------------------------------------------------------------- 7 · nota metodológica
def p7():
    S0, S1 = T6, T7; nueva(S0)
    b = seccion(7, 'Nota metodológica', 300, S0)
    b += titular(color_en('Ojo.', W('ojo')), 60, 380, 170, W('ojo'))
    filas = [('Grupo chico', '16 programadores', W('grupo')), ('Un solo tipo de proyecto', 'código abierto, grande', W('solo', 55.0))]
    for k, (a, s, ti) in enumerate(filas):
        y = 640 + k * 170
        b += regla(60, y, 960, ti - .1, .4, TINTA, 1)
        b += etiqueta(f'0{k + 1}', 60, y + 30, ti, size=26, color=OXIDO, fx='cut')
        b += titular(a, 150, y + 18, 66, ti, w=860)
        b += dato(s, 152, y + 100, 32, ti + .2, color=GRIS)
    b += regla(60, 980, 960, W('no', 57.0) - .1, .4, TINTA, 1)
    b += titular(f'No es que la IA nos haga más lentos {marca("a todos", W("todos", 58.5), TINTA, sub=True)}.', 60, 1030, 76, W('no', 57.0), w=960, it=True)
    return I.page(b, S0, S1)


# ---------------------------------------------------------------- 8 · mis noches: sensación de avance vs lo que hago
def p8():
    S0, S1 = T7, T8; nueva(S0)
    b = seccion(8, 'Mis noches', 300, S0)
    b += titular(f'El estudio sí me hizo pensar en mis noches con {marca("Claude", W("claude", 61.0), TINTA, sub=True)}.', 60, 370, 72, W('estudio', 59.8), w=960)
    # gráfica: sensación de avance (sube) vs trabajo propio (plano)
    gx, gy, gw, gh = 120, 680, 860, 420
    t = W('siento')
    b += svg(f'<path d="M0 0 L0 {gh} L{gw} {gh}" stroke="{TINTA}" stroke-width="2" fill="none" pathLength="1"/>', gx, gy, gw, gh, t - .3, .5)
    b += etiqueta('avance', gx - 4, gy - 44, t - .2, size=22)
    b += etiqueta('la noche →', gx + gw - 190, gy + gh + 16, t - .2, size=22)
    b += svg(f'<path d="M0 {gh - 20} C {gw * .3} {gh - 60}, {gw * .55} {gh * .45}, {gw} 20" stroke="{TINTA}" stroke-width="5" fill="none" pathLength="1"/>',
             gx, gy, gw, gh, W('avanzo'), 1.1)
    b += dato('lo que siento que avanzo', gx + gw - 470, gy + 10, 34, W('muchisimo'), w=440, st='text-align:right')
    b += svg(f'<path d="M0 {gh - 30} L{gw * .25} {gh - 44} L{gw} {gh - 52}" stroke="{OXIDO}" stroke-width="5" fill="none" pathLength="1"/>',
             gx, gy, gw, gh, W('veces'), 1.2)
    b += dato('lo que hago yo', gx + gw - 300, gy + gh - 110, 34, W('solamente'), color=OXIDO, w=300, st='text-align:right')
    b += etiqueta('esquema · sin datos', gx, gy + gh + 16, t, size=20)
    b += dek(f'…a veces solamente estoy {marca("viendo cómo trabaja", W("viendo", 66.0))}.', 60, 1180, 60, W('solamente'))
    return I.page(b, S0, S1)


# ---------------------------------------------------------------- 9 · cierre: la IA nunca se cansa
def p9():
    S0, S1 = T9 - (T9 - T8), T9; nueva(S0)
    b = etiqueta('algo que quiero dejar muy en claro', 60, 320, W('algo'), size=26, color=TINTA)
    b += regla(60, 370, 960, W('algo'), .5, TINTA, 1)
    b += titular('La IA', 60, 420, 150, W('la', 69.5))
    b += titular(f'nunca se {marca("cansa", W("cansa"))}.', 60, 590, 128, W('nunca', 69.7), w=1000, it=True, st='white-space:nowrap')
    ta = W('asi')
    b += regla(60, 830, 960, ta - .1, .4, TINTA, 1)
    b += titular('Si alguien tiene que decir «ya»,', 60, 870, 74, ta, w=960)
    b += titular(color_en('eres tú.', W('eres')), 60, 1000, 190, W('eres'), color=TINTA)
    return I.page(b, S0, S1)


# ---------------------------------------------------------------- 10 · tarjeta final
def p10():
    S0, S1 = T9, FIN; nueva(S0)
    b = regla(60, 420, 960, S0 + .1, .5, TINTA, 3)
    b += regla(60, 430, 960, S0 + .15, .5, TINTA, 1)
    b += titular(f'DEBUG <span style="color:{OXIDO}">#01</span>', 60, 470, 150, S0 + .1, w=1000, st='white-space:nowrap')
    b += dek('Nos vemos en un próximo Debug.', 60, 700, 62, W('vemos'))
    b += regla(60, 820, 960, W('proximo'), .4, TINTA, 1)
    b += etiqueta('Sígueme para el siguiente informe', 60, 850, W('proximo') + .1, size=30, color=TINTA)
    b += el(f'<div style="display:inline-block;font-family:IBM Plex Sans,sans-serif;font-weight:600;font-size:56px;color:#f1ece2;background:{OXIDO};padding:18px 44px">Sígueme</div>',
            60, 960, W('debug') + .1, fx='wipe', d=.4)
    return I.page(b, S0, S1, sale=False)


PAGINAS = [('p1-gancho', 0, T1, p1), ('p2-noche', T1, T2, p2), ('p3-promesa', T2, T3, p3), ('p4-estudio', T3, T4, p4),
           ('p5-resultado', T4, T5, p5), ('p6-brecha', T5, T6, p6), ('p7-ojo', T6, T7, p7), ('p8-noches', T7, T8, p8),
           ('p9-cansa', T8, T9, p9), ('p10-final', T9, FIN, p10)]

if __name__ == '__main__':
    D.escribe(PAGINAS, FIN, subtitulos=lambda G, fin: I.subtitulos(G, fin))
