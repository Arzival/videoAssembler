"""Debug #01 · «La falsa sensación de productividad con IA» en estilo Depurador (vertical).

La noche del dev se depura como un programa: un bucle de «una cosa más», un call stack que revienta al amanecer, el diff de
lo que nos prometieron, el estudio de METR como código, la medición (19 % más lentos) contra la sensación, las advertencias
del propio estudio y al final el usuario que aprieta ■ STOP. Cifras en pantalla = las que dice el audio.

    python3 cli/animaciones/ejemplos/debug01-depurador.py [ids…]      (SOLO_HTML=1 → sin capturar)
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import debug_kit as D
import depurador as P
from depurador import el, pane, bloque, resalte, bp, watch, log, titular, numero, barra, tooltip, cursor, stream, K, S, N, C, F, V, AMB, ROJO, VERDE

D.configura(1, 'depurador')
W, frase = D.W, D.frase
FIN = 78.0

# límites de página (inicio de la frase que abre cada beat)
T1 = W('ya', 6)                  # «Ya estoy cansado»
T2 = W('lo', 14)                 # «Lo curioso…»
T3 = W('de', 24)                 # «De hecho, el METR…»
T4 = frase('con IA tardaron')    # resultado
T5 = frase('y al terminar')      # sensación vs realidad
T6 = frase('pero ojo')           # advertencias
T7 = frase('pero el estudio')    # mis noches con Claude
T8 = frase('y algo que')         # la IA nunca se cansa
T9 = frase('nos vemos')          # cierre

IA_CODIGO = [C('// generado'), K('export function ') + F('parse') + '(src) {', '  ' + K('const') + ' tokens = lex(src);',
             '  ' + K('return') + ' tokens.map(nodo);', '}', K('test') + '(' + S("'parse vacío'") + ', () => {', '  expect(parse(' + S("''") + ')).toEqual([]);',
             '});', K('import') + ' { db } ' + K('from') + ' ' + S("'./db'") + ';', K('async function ') + F('guarda') + '(x) {',
             '  ' + K('await') + ' db.insert(x);', '}', C('// refactor: extraer helper'), K('const') + ' cache = ' + K('new') + ' Map();',
             K('function ') + F('memo') + '(k, f) {', '  ' + K('if') + ' (!cache.has(k)) cache.set(k, f());', '  ' + K('return') + ' cache.get(k);', '}']


def p1():
    S0, S1 = 0.0, T1; P.nueva(S0)
    src, ys = bloque([(C('// ya es de madrugada'), W('ya')),
                      (K('while') + ' (sigo_despierto) {', W('sigo')),
                      ('  claude.' + F('pide') + '(' + S('"una cosa más"') + ');', W('claude')),
                      ('  hora++;', W('mas', 3) + .05),
                      ('}', W('mas', 3) + .35)])
    hl = resalte([(W('sigo'), ys[1]), (W('claude'), ys[2]), (W('mas', 3) + .1, ys[3]), (W('mas', 3) + .45, ys[1]), (W('programas'), ys[2]),
                  (W('ella'), ys[3]), (W('se', 4.5), ys[1]), (W('ti'), ys[2])])
    ed = pane(60, 300, 940, 380, 'editor · noche.js', 0, hl + src + bp(18, ys[2], W('ti'), hits=[W('pasa'), W('pasa') + .6]))
    pet = [(W('claude'), '1', ''), (W('cosa'), '2', ''), (W('programas'), '3', ''), (W('ella'), '4', ''), (W('ti'), '5', ''), (W('pasa'), '6', 'amb')]
    wt = pane(60, 710, 940, 260, 'watch', 0,
              watch(30, 20, 'hora', [(W('madrugada'), '"03:12"', 'amb'), (W('programas'), '"03:13"', 'amb'), (W('pasa'), '"03:14"', 'amb')], i=0)
              + watch(30, 80, 'sigo_despierto', [(W('sigo'), 'true', 'ok')], i=0)
              + watch(30, 140, 'peticiones_a_claude', [(0, '0', 'dim')] + pet, i=0))
    big = titular('una cosa más.', 60, 1040, 120, W('una'), W('programas') - .05, color=AMB)
    con = pane(60, 1010, 940, 270, 'consola', W('programas'),
               log(30, 24, W('programas'), 'info', 'si programas con ella…')
               + log(30, 80, W('ti'), 'warn', 'a ti también te pasa')
               + log(30, 136, W('pasa'), 'err', 'pausado en noche.js:3'))
    return P.page(ed + wt + big + con, S0, S1 - S0, 'noche.js', estados=[(0, 'run', ''), (W('pasa'), 'pause', 'línea 3')], entra=False)


def p2():
    S0, S1 = T1, T2; P.nueva(S0)
    wt = pane(60, 300, 940, 300, 'watch', S0,
              el('<span class=wn>cansancio</span>', 30, 24, S0, cls='wrow')
              + barra(300, 36, 580, 34, [(S0, .55), (W('cansado'), .8, .6), (W('noche', 12), .95, 1.0)], color=AMB, i=S0)
              + watch(30, 90, 'hora', [(S0, '"03:14"', 'amb'), (W('ya', 12), '"04:30"', 'amb'), (W('fue', 12), '"05:15"', 'amb'),
                                       (W('toda'), '"05:58"', 'amb'), (W('noche', 12), '"06:40"', 'mal')], i=S0)
              + watch(30, 150, 'sigo_despierto', [(S0, 'true', 'ok')], i=S0)
              + log(30, 210, W('pero', 7.5), 'in', 'continue()'))
    fr = [('pide(<span class=s>"una cosa"</span>)', W('pido') + .1), ('pide(<span class=s>"luego otra"</span>)', W('luego')),
          ('pide(<span class=s>"otra"</span>)', W('otra')), ('pide(<span class=s>"otra más"</span>)', W('cuando')),
          ('pide(<span class=s>"y otra"</span>)', W('doy')), ('pide(<span class=s>"…"</span>)', W('cuenta'))]
    base = 380
    frames = ''.join(el(f'<span class=code style="font-size:30px">{h}</span>', 30, base - k * 58, t, fx='up', d=.18, w=860, cls='wrow')
                     + el('noche.js:3', 700, base - k * 58, t, cls='gut', w=180, st='text-align:right')
                     for k, (h, t) in enumerate(fr))
    top = resalte([(t, base - k * 58 + 4) for k, (h, t) in enumerate(fr)], w=938, x=0, lh=58, i=fr[0][1])
    cs = pane(60, 630, 940, 650, 'call stack', S0,
              el(C('// vacío'), 30, base, S0, W('pido') + .1, cls='code')
              + top + frames
              + el('', 30, 455, W('ya', 12), fx='wipe', d=.2, w=880, cls='rule')
              + log(30, 474, W('ya', 12), 'err', 'RangeError:', r=80)
              + el('se me fue toda la noche', 64, 524, W('fue', 12), fx='type', r=24, cls='code', st='color:#f08a84'))
    return P.page(wt + cs, S0, S1 - S0, 'noche.js', otras=['stack'],
                  estados=[(S0, 'pause', 'línea 3'), (W('pero', 7.5), 'run', 'continue()'), (W('ya', 12), 'pause', 'excepción')])


def p3():
    S0, S1 = T2, T3; P.nueva(S0)
    df = pane(60, 300, 940, 400, 'diff · promesa.md', S0,
              el(C('# lo que nos prometieron'), 24, 24, W('prometieron') - .6, fx='type', r=40, cls='code')
              + el('+ con IA vamos a tener más tiempo libre', 20, 100, W('con', 16), W('pero', 19), fx='type', r=18, cls='dl add', w=900)
              + el('− con IA vamos a tener más tiempo libre', 20, 100, W('pero', 19), fx='cut', cls='dl del', w=900)
              + el('+ más tiempo que nunca pegados', 20, 170, W('pasamos'), fx='type', r=22, cls='dl add', w=900)
              + el('+ a la computadora', 20, 220, W('pegados'), fx='type', r=22, cls='dl add', w=900)
              + el(C('# 1 línea eliminada, 2 agregadas'), 24, 300, W('computadora') + .3, fx='type', r=45, cls='code'))
    ia = pane(60, 730, 940, 400, 'salida · IA', W('viendo'),
              stream(24, 18, 890, IA_CODIGO, W('viendo') + .15, r=8, n=6, lh=44)
              + el('', 0, 286, W('viendo'), w=938, cls='rule')
              + el('<span style="color:#e0a84a">tú ❯</span> <span class=c>mirando…</span>', 24, 296, W('viendo'), cls='code'),
              extra_tit='<span style="color:#e0a84a;letter-spacing:1px">● generando</span>')
    tit = titular('pegados viendo cómo<br>la IA crea cosas', 60, 1150, 66, W('como', 22), st='line-height:1.1')
    pre = titular('más tiempo libre', 60, 760, 100, W('mas', 17), W('pero', 19), color=VERDE)
    pre2 = titular('más tiempo libre', 60, 760, 100, W('pero', 19), W('viendo'), color='#5c6370', st='text-decoration:line-through;text-decoration-color:#e5534b;text-decoration-thickness:8px')
    return P.page(df + pre + pre2 + ia + tit, S0, S1 - S0, 'promesa.md', otras=['noche.js'],
                  estados=[(S0, 'step', 'promesa.md'), (W('viendo'), 'run', 'IA generando')])


def p4():
    S0, S1 = T3, T4; P.nueva(S0)
    src, ys = bloque([(K('import') + ' { estudio } ' + K('from') + ' ' + S('"METR"') + ';', W('metr')),
                      (C('// organización que investiga IA'), W('organizacion')),
                      ('', None),
                      ('estudio.año = ' + N('2025') + ';', W('hizo')),
                      ('estudio.devs = ' + N('16') + ';', W('tomando')),
                      ('estudio.perfil = ' + S('"con experiencia"') + ';', W('con', 32)),
                      ('estudio.repos = ' + S('"grandes, open source"') + ';', W('proyectos'))], r=34)
    hl = resalte([(W('metr'), ys[0]), (W('organizacion'), ys[1]), (W('hizo'), ys[3]), (W('tomando'), ys[4]), (W('con', 32), ys[5]), (W('proyectos'), ys[6])])
    ed = pane(60, 300, 940, 450, 'editor · estudio.js', S0, hl + src)
    metr = (titular('METR', 60, 790, 170, W('metr'), W('tomando'))
            + el('organización que investiga IA', 66, 980, W('organizacion'), W('tomando'), fx='type', r=34, cls='code', st='color:#9aa3ae')
            + numero(60, 1060, 150, [(W('2025'), 2025)], dec=0, color=AMB, o=W('tomando'))
            + el('año del estudio', 470, 1118, W('2025'), W('tomando'), fx='type', r=40, cls='code', st='color:#9aa3ae'))
    t16 = W('16')
    sq = ''.join(el(f'dev{k + 1:02d}', 60 + (k % 8) * 113, 790 + (k // 8) * 112, t16 + k * .075, fx='pop', d=.18, cls='sq') for k in range(16))
    cuenta = (numero(60, 1030, 110, [(t16, 1), (t16 + .1, 16, 1.1)], color=AMB)
              + titular('programadores', 230, 1050, 76, W('programadores')))
    tags = (el('con experiencia', 60, 1180, W('experiencia'), fx='pop', d=.18, cls='tag amb')
            + el('proyectos grandes', 340, 1180, W('grandes'), fx='pop', d=.18, cls='tag')
            + el('código abierto', 640, 1180, W('codigo'), fx='pop', d=.18, cls='tag'))
    return P.page(ed + metr + sq + cuenta + tags, S0, S1 - S0, 'estudio.js', otras=['promesa.md'],
                  estados=[(S0, 'step', 'estudio.js')])


def p5():
    S0, S1 = T4, T5; P.nueva(S0)
    t19 = W('19')
    med = pane(60, 300, 940, 470, 'medición · tiempo por tarea', S0,
               el('<span class=wn>sin_ia</span>', 30, 22, S0, cls='wrow')
               + barra(30, 82, 860, 52, [(S0, 0), (S0 + .1, .70, .5)], color='#8fa1b3', i=S0)
               + el('<span class=wn>con_ia</span>', 30, 152, W('ia', 36), cls='wrow')
               + barra(30, 212, 860, 52, [(W('ia', 36), 0), (W('tardaron'), .70, .5), (t19, .833, .7)], color=ROJO, i=W('ia', 36))
               + el('+19 %', 30 + 717 + 16, 222, t19 + .5, fx='pop', cls='code', st='color:#f08a84;font-weight:700')
               + el('<span class=wn>esperado_con_ia</span>', 30, 286, W('cuarta'), cls='wrow')
               + barra(30, 346, 860, 52, [(W('cuarta'), .70), (W('parte'), .525, .7)], color=AMB, i=W('cuarta'), fondo='#1b1e24')
               + el('1/4 más rápido', 30 + 452 + 16, 356, W('rapido', 44), fx='pop', cls='code', st='color:#e0a84a;font-weight:700'))
    big = (numero(60, 810, 170, [(t19, 0), (t19 + .05, 19, .8)], pre='+', suf=' %', color=ROJO)
           + el('más tiempo<br>con IA', 610, 850, t19 + .3, fx='wipe', cls='tit', st='font-size:54px;color:#c9d1d9;line-height:1.05'))
    wt = pane(60, 1040, 940, 240, 'watch', W('ia', 36),
              watch(30, 22, 'resultado', [(t19, '"19 % más lento"', 'mal')], i=t19)
              + watch(30, 90, 'expectativa', [(W('creian'), '…', 'dim'), (W('cuarta'), '"una cuarta parte"', 'amb'),
                                              (W('rapido', 44), '"una cuarta parte más rápido"', 'amb')], i=W('creian')))
    return P.page(med + big + wt, S0, S1 - S0, 'resultado.js', otras=['estudio.js'],
                  estados=[(S0, 'step', 'medición'), (t19, 'pause', 'resultado')])


def p6():
    S0, S1 = T5, T6; P.nueva(S0)
    wt = pane(60, 300, 940, 280, 'watch', S0,
              watch(30, 22, 'velocidad_percibida', [(W('seguian'), '"más rápido"', 'ok'), (W('rapido', 48), '"más rápido"', 'ok')], i=S0 + .1)
              + watch(30, 90, 'velocidad_real', [(S0, '…', 'dim'), (W('lento', 50), '"más lento"', 'mal')], i=S0 + .1)
              + watch(30, 158, 'sensación === realidad', [(S0, '…', 'dim'), (W('sensacion'), 'false', 'mal')], i=S0 + .1),
              cls='focus')
    cur = cursor([(S0, 760, 1240), (W('creyendo'), 610, 380, .5), (W('realmente'), 520, 448, .45), (W('sensacion'), 760, 520, .45)],
                 clics=[W('creyendo') + .5])
    tips = (tooltip(380, 610, 'velocidad_percibida<br><b>"más rápido"</b> · lo que sentían', W('creyendo') + .5, W('realmente'))
            + tooltip(380, 610, 'velocidad_real<br><b style="color:#e5534b">"más lento"</b> · lo que se midió', W('lento', 50), W('pero', 51)))
    tit = titular('sensación ≠ realidad', 60, 650, 90, W('sensacion'), color='#eef0f3')
    con = pane(60, 820, 940, 460, 'consola', S0,
               log(30, 24, W('terminar'), 'in', 'terminar()')
               + log(30, 80, W('creyendo'), 'info', 'creían: más rápido')
               + log(30, 136, W('lento', 50), 'warn', 'medido: más lento')
               + log(30, 192, W('esa'), 'err', 'AssertionError:', r=80)
               + el('esa no era su sensación', 64, 244, W('esa') + .2, fx='type', r=22, cls='code', st='color:#f08a84')
               + log(30, 320, W('sensacion') + .5, 'info', 'en: resultado.js:7'))
    return P.page(wt + tips + tit + con + cur, S0, S1 - S0, 'resultado.js', otras=['estudio.js'],
                  estados=[(S0, 'run', ''), (W('lento', 50), 'pause', 'assert')])


def p7():
    S0, S1 = T6, T7; P.nueva(S0)
    tit = titular('ojo.', 60, 300, 170, W('ojo'), color=AMB)
    pr = pane(60, 520, 940, 640, 'problemas · 3', S0,
              log(30, 24, W('grupo'), 'warn', 'grupo chico')
              + log(30, 84, W('solo'), 'warn', 'un solo tipo de proyecto')
              + log(30, 144, W('no', 57), 'warn', 'no aplica a todos los devs')
              + el('', 0, 230, W('no', 57), w=938, cls='rule')
              + el('la_IA_nos_hace_lentos(<span class=v>todos</span>)', 30, 270, W('ia', 57.5), W('lentos', 58), fx='type', r=40, cls='code squig')
              + el('la_IA_nos_hace_lentos(todos)', 30, 270, W('lentos', 58), cls='dl del', st='padding-left:0;background:none')
              + tooltip(30, 350, '▲ conclusión demasiado amplia<br><b>16 devs · un tipo de proyecto</b>', W('todos'))
              + el(C('// el estudio no dice eso'), 30, 520, W('todos') + .3, fx='type', r=40, cls='code'))
    return P.page(tit + pr, S0, S1 - S0, 'resultado.js', otras=['problemas'],
                  estados=[(S0, 'pause', 'advertencias')])


def p8():
    S0, S1 = T7, T8; P.nueva(S0)
    src, ys = bloque([(C('// el estudio sí me hizo pensar'), S0 + .1),
                      (C('// en mis noches con Claude'), W('mis')),
                      (K('for') + ' (noche ' + K('of') + ' noches) {', W('noches')),
                      ('  claude.' + F('trabaja') + '();', W('claude', 62)),
                      ('  yo.' + F('miro') + '();', W('viendo', 66)),
                      ('}', W('viendo', 66) + .4)])
    hl = resalte([(W('noches'), ys[2]), (W('claude', 62), ys[3]), (W('viendo', 66), ys[4]), (W('trabaja'), ys[3])])
    ed = pane(60, 300, 940, 380, 'editor · yo.js', S0, hl + src)
    wt = pane(60, 710, 940, 330, 'watch', S0,
              watch(30, 12, 'pensando', [(W('pensar'), 'true', 'amb')], i=W('pensar'))
              + el('<span class=wn>avance_percibido</span>', 30, 66, W('siento'), cls='wrow')
              + barra(30, 124, 860, 30, [(W('siento'), .1), (W('avanzo'), .45, .6), (W('muchisimo'), .96, .9)], color=VERDE, i=W('siento'))
              + watch(30, 164, 'yo.escribiendo', [(W('pero', 65), '…', 'dim'), (W('solamente'), 'false', 'mal')], i=W('pero', 65))
              + watch(30, 214, 'yo.mirando', [(W('estoy', 66), '…', 'dim'), (W('viendo', 66), 'true', 'amb')], i=W('estoy', 66)))
    ia = pane(60, 1065, 940, 225, 'salida · IA', W('claude', 62),
              stream(24, 14, 890, IA_CODIGO[8:] + IA_CODIGO[:8], W('claude', 62) + .2, r=6, n=3, lh=44),
              extra_tit='<span style="color:#e0a84a;letter-spacing:1px">● generando</span>')
    return P.page(ed + wt + ia, S0, S1 - S0, 'yo.js', otras=['resultado.js'],
                  estados=[(S0, 'step', 'yo.js'), (W('claude', 62), 'run', 'IA generando')])


def p9():
    S0, S1 = T8, T9; P.nueva(S0)
    wt = pane(60, 300, 940, 330, 'watch', S0,
              el('<span class=wn>claude.cansancio</span>', 30, 22, S0, cls='wrow')
              + barra(30, 80, 780, 38, [(S0, 0)], color='#8fa1b3', i=S0)
              + numero(836, 76, 40, [(S0, 0)], fam='mono', color='#8fa1b3', i=S0)
              + el('<span class=wn>yo.cansancio</span>', 30, 152, S0, cls='wrow')
              + barra(30, 210, 780, 38, [(S0, .82), (W('nunca'), .98, 1.2)], color=ROJO, i=S0),
              cls='focus')
    tit = titular('la IA nunca<br>se cansa.', 60, 670, 104, W('ia', 69.5), st='line-height:1.04')
    cur = cursor([(W('asi'), 760, 1150), (W('decir'), 452, 178, .5)], clics=[W('ya', 72.9)])
    fin = (log(60, 930, W('ya', 72.9) + .15, 'in', 'stop() · detenido por el usuario', r=70)
           + titular('eres tú.', 60, 1010, 170, W('eres'), color=AMB))
    return P.page(wt + tit + fin + cur, S0, S1 - S0, 'yo.js', otras=['resultado.js'],
                  estados=[(S0, 'run', ''), (W('ya', 72.9), 'stop', 'por el usuario')])


def p10():
    S0, S1 = T9, FIN; P.nueva(S0)
    return P.page(P.tarjeta_final(S0 + .1, 1), S0, S1 - S0, 'yo.js', estados=[(S0, 'exit', 'código 0')])


D.escribe([('p1-gancho', 0, T1, p1), ('p2-noche', T1, T2, p2), ('p3-promesa', T2, T3, p3), ('p4-estudio', T3, T4, p4),
           ('p5-medicion', T4, T5, p5), ('p6-sensacion', T5, T6, p6), ('p7-ojo', T6, T7, p7), ('p8-noches', T7, T8, p8),
           ('p9-cansa', T8, T9, p9), ('p10-final', T9, FIN, p10)], FIN, subtitulos=P.subtitulos)
