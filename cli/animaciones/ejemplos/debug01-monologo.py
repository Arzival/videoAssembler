"""Debug #01 — «La IA nunca se cansa» (falsa sensación de productividad, estudio METR 2025) en estilo Monólogo.

    python3 cli/animaciones/ejemplos/debug01-monologo.py [ids…]     # SOLO_HTML=1 → solo los .html
Tiempos: segundos de debug/1/voz/voz-editada.wav.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import debug_kit as D
import monologo as Mo
from monologo import G, A, M, el, tache, num, regla, barra, reloj, reticula, cursor, ROJO

D.configura(1, 'monologo')
W, F = D.W, D.frase
FIN = 78.0
X, ANCHO = 60, 940


def pg(S0, S1, body, fondos=((0, 'k'),), seccion=''):
    return Mo.page(body, round(S1 - S0 + D.COLA, 3), S0, fondos=[(S0 if a == 0 else a, c) for a, c in fondos], seccion=seccion)


def p1():
    S0, S1 = 0, W('ya', 6.5); Mo.nueva(S0)
    c = W('y', 3.5)                                    # «Y si programas con ella»
    b = (reloj(X, 300, 64, [[0, 194], [c, 196.5, c]], 0, c)
         + M('03:14 A.M.', X + 170, 356, 40, .13, c, r=30)
         + G('Ya es de', X, 520, 92, W('ya'), c)
         + G('Madrugada', X, 615, 200, W('madrugada'), c, fit=ANCHO)
         + M('y les sigo pidiendo a Claude…', X, 830, 36, W('les'), c, r=34)
         + G('Una cosa más.', X, 900, 120, W('una'), c, fx='slam', fit=ANCHO)
         + G('Una cosa más.', X, 1035, 120, W('cosa') + .05, c, fit=ANCHO, cls='rj', fx='cut', st='opacity:.55')
         + G('Una cosa más.', X, 1170, 120, W('mas') + .02, c, fit=ANCHO, fx='cut', st='opacity:.25')
         + G('Y si programas', X, 380, 120, c, fit=ANCHO)
         + G('con ella,', X, 540, 120, W('con'))
         + M('sé que a ti', X, 720, 44, W('se'), r=30)
         + G('también', X, 800, 200, W('tambien'), fit=ANCHO)
         + G('te pasa<span class="rj">.</span>', X, 990, 200, W('te', 5.8), fx='slam'))
    return pg(S0, S1, b, [(0, 'k'), (W('pasa'), 'w')], '01 — 03:14 A.M.')


def p2():
    S0, S1 = W('ya', 6.5), W('lo'); Mo.nueva(S0)
    k = W('le')
    pide = ['› arregla este error', '› ahora el siguiente', '› y una cosa más', '› otra', '› otra', '› otra más', '› …']
    tl = [k, W('cosa', k), W('luego'), W('otra'), W('y', 11), W('cuando'), W('doy')]
    fn = W('cuenta')
    b = (G('Ya estoy', X, 330, 110, S0 + .02, k)
         + G('cansado,', X, 450, 200, W('cansado'), k, fit=ANCHO, fx='slam')
         + G('pero ahí sigo', X, 680, 110, W('pero', 7.9), k)
         + cursor(X + 860, 690, 92, W('sigo'), k, color=ROJO)
         + ''.join(M(f'{n + 1:02d}  {p}', X, 330 + n * 66, 44, t, r=60) for n, (p, t) in enumerate(zip(pide, tl)))
         + regla(X, 800, ANCHO, W('doy'), .5)
         + reloj(X, 850, 112, [[0, 194], [fn, 194], [W('noche'), 400, W('noche') - fn]], W('ya', 12.5))
         + M('06:40 A.M.', X + 290, 960, 48, W('noche'), r=40, color=ROJO)
         + G('Toda la noche.', X, 1120, 150, W('toda'), fit=ANCHO))
    return pg(S0, S1, b, seccion='02 — UNA MÁS')


def p3():
    S0, S1 = W('lo'), W('de', 24.5); Mo.nueva(S0)
    p = W('pero', 19)
    b = (M('Lo curioso es que', X, 330, 38, S0, p, r=30)
         + G('Nos prometieron', X, 400, 150, W('prometieron'), p, fit=ANCHO)
         + M('con IA', X, 590, 44, W('con', 16), p, r=20)
         + G('más tiempo', X, 660, 150, W('mas', 17.5), p, fit=ANCHO)
         + G('libre<span class="rj">.</span>', X, 850, 300, W('libre'), p, fx='slam')
         + G('más tiempo', X, 340, 150, W('mas', 19.5), fit=ANCHO)
         + G('que nunca', X, 520, 150, W('nunca'), fit=ANCHO, cls='rj')
         + M('pegados a la computadora', X, 720, 44, W('pegados'), r=36)
         + G('viendo', X, 800, 170, W('viendo'), fx='maskl')
         + M('cómo la IA crea cosas', X, 1005, 30, W('como', 22), r=30)
         + regla(X, 985, ANCHO, W('como', 22), .4, grosor=2)
         + M('function procesar(datos) {\n  const r = await modelo.generar(datos)\n  return r.map(x => x.valor)\n}\n'
             'export default procesar\n// generado ✓', X, 1065, 32, W('la', 22.8), r=90, color=None))
    return pg(S0, S1, b, [(0, 'k'), (W('prometieron'), 'w'), (p, 'k')], '03 — LA PROMESA')


def p4():
    S0, S1 = W('de', 24.5), W('con', 36); Mo.nueva(S0)
    t = W('tomando')
    b = (M('De hecho,', X, 330, 38, S0, t, r=30)
         + A('METR', X, 380, 330, W('metr'), t)
         + regla(X, 730, ANCHO, W('una', 26.5), .5, color=ROJO, grosor=4)
         + M('una organización\nque investiga IA', X, 760, 40, W('organizacion'), t, r=45)
         + G('estudio', X, 930, 120, W('estudio'), t)
         + A('2025', X + 560, 905, 190, W('2025'), t, color=ROJO)
         + A('16', X, 300, 520, W('16'))
         + reticula(X + 520, 340, 16, 4, 92, 14, W('16') + .05, .055, W('16'), rojos=())
         + G('programadores', X, 830, 150, W('programadores'), fit=ANCHO)
         + M('con experiencia', X, 990, 42, W('con', 32.5), r=34)
         + G('proyectos grandes', X, 1070, 120, W('proyectos'), fit=ANCHO)
         + M('de código abierto', X, 1215, 42, W('codigo'), r=34))
    return pg(S0, S1, b, seccion='04 — EL ESTUDIO')


def p5():
    S0, S1 = W('con', 36), W('y', 45); Mo.nueva(S0)
    n = W('19%')
    fila = lambda y, txt, t, frac, col=None, hueco=False: (
        M(txt, X, y, 28, t, r=60) + barra(X, y + 44, 820, 34, [[t, 0], [t, frac, .6]], t, color=col, borde=False))
    b = (G('Con IA', X, 330, 120, S0)
         + num([[n, 0], [n, 19, .7]], X, 470, 380, n, pre='+', suf='%', color=ROJO)
         + M('tardaron más que sin ella', X, 845, 40, W('mas', 38), r=36)
         + fila(940, 'CON IA', n, 1.0, ROJO)
         + fila(1050, 'SIN IA', W('sin'), round(1 / 1.19, 3))
         + M('ANTES DE EMPEZAR CREÍAN…', X, 1160, 28, W('antes'), r=50)
         + barra(X, 1204, 820, 34, [[W('cuarta'), 0], [W('cuarta'), round(.75 / 1.19, 3), .6]], W('cuarta'), borde=False,
                 color='transparent')
         + el('<div style="width:100%;height:34px;border:4px solid currentColor"></div>', X, 1204, W('cuarta'), w=round(820 * .75 / 1.19))
         + M('UNA CUARTA PARTE MÁS RÁPIDO', X + 540, 1250, 26, W('rapido', 43.5), r=60))
    return pg(S0, S1, b, seccion='05 — EL RESULTADO')


def p6():
    S0, S1 = W('y', 45), W('pero', 53.5); Mo.nueva(S0)
    e = W('pero', 51)
    b = (M('Al terminar,', X, 330, 38, S0, e, r=30)
         + G('seguían', X, 400, 150, W('seguian'), e)
         + G('creyendo', X, 535, 150, W('creyendo'), e)
         + G('más', X, 720, 220, W('mas', 48), e)
         + G(tache('rápido', W('realmente'), .35), X, 910, 220, W('rapido', 48), e)
         + M('realmente iban', X, 1112, 40, W('realmente'), e, r=40)
         + G('más lento.', X, 1200, 140, W('lento'), e, fx='slam', cls='rj')
         + G('Esa no era', X, 380, 130, W('esa')) + G('su', X, 520, 130, W('su', 51.9))
         + G('sensación<span class="rj">.</span>', X, 680, 200, W('sensacion'), fit=ANCHO)
         + regla(X, 930, ANCHO, W('sensacion') + .3, .6))
    return pg(S0, S1, b, [(0, 'k'), (e, 'w')], '05 — LA SENSACIÓN')


def p7():
    S0, S1 = W('pero', 53.5), W('pero', 59.8); Mo.nueva(S0)
    f = W('fue', 54.3)
    b = (G('Ojo.', X, 420, 300, W('ojo'), f, fx='slam', fit=ANCHO)
         + reticula(X, 360, 16, 16, 46, 12, W('grupo'), .03, W('grupo'), hueco=True)
         + G('grupo chico', X, 450, 150, W('grupo'), fit=ANCHO)
         + M('y de un solo tipo de proyecto', X, 640, 42, W('un', 55.5), r=40)
         + regla(X, 730, ANCHO, W('proyecto'), .5, grosor=2)
         + G('No es que la IA', X, 780, 100, W('no', 57)) + G('nos haga', X, 880, 100, W('nos', 58))
         + G('más lentos', X, 980, 100, W('mas', 58.4)) + G('a todos<span class="rj">.</span>', X, 1080, 100, W('a', 59)))
    return pg(S0, S1, b, [(0, 'r'), (f, 'k')], '06 — OJO')


def p8():
    S0, S1 = W('pero', 59.8), W('y', 67.5); Mo.nueva(S0)
    s = W('siento')
    b = (M('Pero el estudio sí me hizo pensar en…', X, 330, 34, S0, s, r=45)
         + G('mis noches', X, 410, 150, W('noches'), s, fit=ANCHO)
         + G('con Claude.', X, 590, 120, W('claude', 62), s)
         + G('Siento que', X, 340, 110, s)
         + G(tache('avanzo', W('pero', 65)), X, 460, 200, W('avanzo'), fit=ANCHO)
         + barra(X, 720, 860, 40, [[W('avanzo'), 0], [W('muchisimo'), .92, 1.1]], W('avanzo'))
         + M('pero a veces solamente estoy', X, 850, 44, W('a', 65), r=36)
         + G('viendo cómo', X, 930, 120, W('viendo', 66))
         + G('trabaja<span class="rj">.</span>', X, 1050, 120, W('trabaja'))
         + cursor(X + 560, 1060, 98, W('trabaja') + .3, color=ROJO))
    return pg(S0, S1, b, seccion='07 — MIS NOCHES')


def p9():
    S0, S1 = W('y', 67.5), W('nos', 74.5); Mo.nueva(S0)
    a = W('asi')
    b = (M('Y algo que quiero dejar muy en claro:', X, 330, 34, S0, a, r=40)
         + G('La IA', X, 420, 150, W('la', 69.5), a)
         + G('nunca', X, 560, 300, W('nunca', 69.8), a, fit=ANCHO)
         + G('se cansa.', X, 800, 150, W('se', 70.2), a)
         + reloj(X, 990, 104, [[0, 0], [W('nunca', 69.8), 0], [a, 1440, a - W('nunca', 69.8)]], W('nunca', 69.8), a)
         + M('00:00 → 24:00 → 00:00 → …', X + 260, 1080, 32, W('cansa'), a, r=30)
         + M('Así que', X, 330, 38, a, r=30)
         + G('si alguien tiene', X, 400, 110, W('alguien'), fit=ANCHO)
         + G('que decir', X, 520, 110, W('decir'))
         + A('Ya,', X, 650, 440, W('ya', 72.9), color=ROJO)
         + G('eres tú.', X, 1100, 170, W('eres'), fit=ANCHO, fx='slam'))
    return pg(S0, S1, b, [(0, 'k'), (a, 'w')], '08 — LA PAUSA')


def p10():
    S0, S1 = W('nos', 74.5), FIN; Mo.nueva(S0)
    b = (M('Nos vemos en un próximo', X, 520, 42, S0, r=40)
         + G('Debug', X, 600, 300, W('debug'), fit=ANCHO, fx='slam')
         + A('#01', X, 900, 200, W('debug') + .2, color=ROJO)
         + regla(X, 1150, ANCHO, W('debug') + .3, .5)
         + M('SÍGUEME', X, 1190, 64, W('debug') + .5, r=24) + cursor(X + 330, 1194, 70, W('debug') + .9, color=ROJO))
    return pg(S0, S1, b, seccion='— FIN')


paginas = [('p1-gancho', 0, W('ya', 6.5), p1), ('p2-noche', W('ya', 6.5), W('lo'), p2), ('p3-promesa', W('lo'), W('de', 24.5), p3),
           ('p4-estudio', W('de', 24.5), W('con', 36), p4), ('p5-resultado', W('con', 36), W('y', 45), p5),
           ('p6-sensacion', W('y', 45), W('pero', 53.5), p6), ('p7-ojo', W('pero', 53.5), W('pero', 59.8), p7),
           ('p8-noches', W('pero', 59.8), W('y', 67.5), p8), ('p9-cansa', W('y', 67.5), W('nos', 74.5), p9),
           ('p10-fin', W('nos', 74.5), FIN, p10)]
D.escribe(paginas, FIN, subtitulos=lambda G_, fin: Mo.subtitulos(G_, fin, ocultar=[(W('nos', 74.5), fin)]))
