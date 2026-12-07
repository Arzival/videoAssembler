"""Archivo #08 · Ariane 5 (1996) — PROPUESTA A, estilo «Viñeta» (cómic animado; vineta.py + vineta.js).
Escribe en archivo/8/animaciones-a/ con prefijo «av8a-»: 11 páginas, la capa de subtítulos, overlays.json, lote.json y efectos.json.

    SOLO_HTML=1 python3 cli/animaciones/ejemplos/archivo08-ariane-vineta.py [ids…]     # p. ej. p03 p07
    node cli/animaciones/foto.ts ~/Documents/Videos/archivo/8/animaciones-a/av8a-p01-gancho.html /tmp/x.png 1.6

Guion visual (cada página es una hoja de cómic que la cámara recorre de plana en plana):
 p01 gancho      el cohete estallando con «37 s» → se rebobina a la plataforma → despega y rompe el marco → «¡PERFECTO!»
 p02 37 s        «PERO…» · 37 s · se rompe en el aire · ¿un ataque? NO · el número que revienta su casilla
 p03 maleta      el Ariane 4 le hereda la maleta «CÓDIGO» al Ariane 5 · PROBADO · ya funcionaba
 p04 horizontal  la flecha de velocidad horizontal del 5 se sale de la viñeta; la del 4, chiquita · el número rebasa lo esperado
 p05 no cabe     la computadora empuja el número de 64 bits contra la casilla de 16
 p06 garrafón    el garrafón se vacía en un vaso y se desborda · el sistema de guía se detiene
 p07 gemelas     la segunda computadora · «PUES NO.» · mismo código, se detiene igual
 p08 error       el sistema muerto escupe un mensaje de error · el cohete lo lee como datos de vuelo · gira · KABOOM
 p09 1996        1996 · primer vuelo del Ariane 5 · 370 millones que arden
 p10 4 de 7      siete variables, cuatro escudos · las otras sin proteger para no cargar la computadora
 p11 lección     reutilizas código → revisa que tus números quepan · mismo código, otro cohete · vuelve al estallido (bucle)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import vineta as V
from vineta import el, en, pon, vineta, ono, tit, cart, globo, cuenta, cam, W, INK, HUESO, PAPEL, ROJO, ROJO2, CIAN, CIAN2, AMA, GRIS

V.configura(8, sub='animaciones-a', pre='av8a-')
FIN = 90.2
T = dict(nuevecito=W('nuevecito'), despega=W('despega'), primer=W('primer'), todo=W('todo'), perfecto=W('perfecto'), pero=W('pero'), m37=W('37'),
         segundos=W('segundos'), rompe=W('rompe'), aire=W('aire'), no1=W('no', 7), ataque=W('ataque'), fue2=W('fue', 8.4), numero=W('numero'),
         cabia=W('cabia'), ese=W('ese', 11), traia=W('traia'), codigo=W('codigo'), version=W('version'), anterior=W('anterior'), codigo2=W('codigo', 14),
         probado=W('probado'), funcionaba=W('funcionaba'), pero2=W('pero', 17), nuevo=W('nuevo'), rapido=W('rapido'), horizontal=W('horizontal'),
         que2=W('que', 20), anterior2=W('anterior', 20), por=W('por', 21), numero2=W('numero', 22), salio=W('salio'), grande=W('grande'), esperado=W('esperado'),
         compu=W('computadora'), quiso=W('quiso'), meter=W('meter'), grande2=W('grande', 27), espacio=W('espacio'), pequeno=W('pequeno'),
         vaciar=W('vaciar'), garrafon=W('garrafon'), vaso=W('vaso'), desborda=W('desborda'), sistema=W('sistema'), guia=W('guia'), detuvo=W('detuvo'),
         facil=W('facil'), traia2=W('traia', 38), segunda=W('segunda'), fallaba=W('fallaba'), primera=W('primera'), pues=W('pues'), no2=W('no', 42),
         esa=W('esa'), tenia=W('tenia'), codigo3=W('codigo', 43), detuvo2=W('detuvo', 44), igual=W('igual'), peor=W('peor'), detenido=W('detenido'),
         mando=W('mando'), mensaje=W('mensaje'), error=W('error'), leyo=W('leyo'), datos=W('datos'), vuelo2=W('vuelo', 53), giro=W('giro'),
         golpe=W('golpe'), autod=W('autodestruyo'), paso=W('paso'), y1996=W('1996'), primer2=W('primer', 60), ariane=W('ariane'), cinco=W('5', 62),
         perdida=W('perdida'), mas3=W('mas', 64), m370=W('370'), millones=W('millones'), dolares=W('dolares'), duele=W('duele'),
         programadores=W('programadores'), protegido=W('protegido'), cuatro=W('4', 71), de7=W('de', 71.4), siete=W('7', 71.5), variables=W('variables'),
         desastre=W('desastre'), dejaron=W('dejaron'), sin=W('sin'), proteger=W('proteger'), cargar=W('cargar'), compu2=W('computadora', 78), asi=W('asi', 80),
         reutilizas=W('reutilizas'), revisa=W('revisa'), numeros=W('numeros'), quepan=W('quepan'), elcod=W('codigo', 84.5), mismo=W('mismo'),
         pero3=W('pero', 86), no3=W('no', 87), VOZ=W('no', 87, fin=True), FIN=FIN)
P = [0.0, 4.5, 10.95, 17.0, 25.4, 30.0, 36.95, 46.95, 57.4, 67.8, 79.95, FIN]     # cortes entre páginas
SFX = []


def S(t, tipo, g=1, dur=None):
    """Un efecto de cli/efectos-reales.py en el segundo t: el tipo nombra lo que SE VE en ese instante."""
    SFX.append({'t': round(t, 3), 'tipo': tipo, 'g': g, **({'dur': round(dur, 3)} if dur else {})})


def pag(n, hoja, sobre='', fijo='', camara=None, golpes=(), impactos=(), mundo=None, js=''):
    """Página n (1…11). El sonido NO sale de aquí: va todo junto en sonido(), al final del guion."""
    return V.pagina(P[n - 1], P[n], hoja, sobre, fijo, cam=camara, golpes=golpes, impactos=impactos, mundo=mundo, T=T, js=js)


def pie(i, cont='', fondo=PAPEL, fx='abajo', x=40, y=1570, w=1000, h=340, r=0, **k):
    """Viñeta de pie de plana (debajo de los subtítulos): solo dibujo, nunca texto importante."""
    return vineta(x, y, w, h, i, cont=cont, fondo=fondo, fx=fx, r=r, **k)


def chispa(w=90, color=AMA):
    return V.svg(w, w, f'<path d="M50 2 Q56 44 98 50 Q56 56 50 98 Q44 56 2 50 Q44 44 50 2Z" fill="{color}" stroke="{INK}" stroke-width="7"/>', vb='0 0 100 100')


def rebobina(w=300):
    return V.svg(w, round(w * .5), f'<g fill="#fff" stroke="{INK}" stroke-width="10"><polygon points="140,10 140,140 10,75"/><polygon points="290,10 290,140 160,75"/></g>', vb='0 0 300 150')


MUNDO0 = "const {cohete5,cohete4,humareda,fuego,revienta,pon,scene,q12,h,T,PL}=V3,K=window.__tk;"


# ───────────────────────────────────────────────────────────── el estallido del gancho (se repite al final para el bucle)
def estallido_gancho(i, o, rebobina=True, t37=None):
    """Plana completa: fondo rojo con líneas de foco, el estallido y el «37 s». Va igual en el cuadro 0 y en el último
    (rebobina=False: se queda fijo; t37 = cuándo cae el «37 s»)."""
    t37 = i if t37 is None else t37
    hoja = (vineta(-60, -60, 1200, 2040, i, o, cont=pon(V.rayos(1200, 2040, cy=.4, n=110, seed=5, r0=.42, var=.35), 0, 0)
                   + pon(V.semitono(INK, 22, 'abajo', 6, 1200, 640), 0, 1400), fondo=ROJO, fx='corte', borde=0, sombra=0)
            + el(V.estallido(1040, 1040, 18, 2), 20, 250, i, o, fx='corte', tr={'s': [[i + .42, 1], [i + .75, 0, 'in']]} if rebobina else None)
            + el(V.manchas(900, 500, 22, 8), 90, 240, i, o, fx='corte'))
    sobre = (ono('37 s', 150, 930, 400, t37, i + .56 if rebobina else o, color='#fff', reg=AMA, fx='corte' if rebobina else 'golpe', d=.16, r=-5, ox='encoge' if rebobina else 'corte', od=.14, vivo=None)
             + cart('…Y SE ACABÓ.', 500, 1280, t37, i + .5 if rebobina else o, size=46, fondo=PAPEL, r=3, fx='corte'))
    return hoja, sobre


# ───────────────────────────────────────────────────────────── p01 · 0 – 4.5
def p1():
    V.nueva(P[0]); V.plana(0, 0)
    h0, s0 = estallido_gancho(0, .75)
    suelo = (pon(V.semitono('#fff', 22, 'arriba', 5, 1000, 700), 0, 0) + pon(V.nube(360, 150, 6, 2), 40, 330, vivo='flota') + pon(V.nube(300, 120, 5, 6), 640, 150, vivo='flota')
             + pon(f'<div style="width:1000px;height:640px;background:{HUESO};border-top:12px solid {INK}"></div>', 0, 1042)
             + pon(V.semitono(INK, 20, 'abajo', 6, 1000, 600), 0, 1060) + pon(V.torre(280, 900), 200, 150)
             + pon(f'<div style="width:330px;height:54px;background:{GRIS};border:10px solid {INK}"></div>', 400, 1000))
    hoja = (h0 + vineta(30, 250, 1020, 1640, .75, cont=suelo, fondo=CIAN, fx='corte')
            + el(rebobina(300), 390, 1060, .42, .78, fx='pop', d=.12))
    sobre = (s0 + tit('COHETE NUEVECITO', 70, 316, 82, .78, 2.9, fondo=AMA, r=-3, fx='izq')
             + el(chispa(110), 690, 380, .95, 1.6, vivo='late', amp=3) + el(chispa(70), 800, 520, 1.1, 1.6, vivo='late', amp=3) + el(chispa(84), 470, 470, 1.22, 1.6, vivo='late', amp=3)
             + cart('ARIANE 5', 74, 452, 1.0, 2.9, size=50, fondo=PAPEL, r=2)
             + ono('¡FWOOOSH!', 70, 1090, 190, T['despega'], 2.85, color=AMA, reg=ROJO, r=-7)
             + cart('PRIMER VUELO', 74, 548, T['primer'], 2.9, size=50, fondo=ROJO, color='#fff', r=-2))
    # plana de arriba: «todo va perfecto»
    V.plana(0, -1)
    chk = lambda j, txt: vineta(60, 300 + j * 275, 470, 245, T['todo'] + j * .17, fondo=PAPEL, fx='abanico', r=(-2.5, 2, -1.5)[j], org='0% 100%', borde=10, sombra=12,
                                cont=pon(V.semitono(CIAN, 16, 'der', 5, 450, 230), 0, 0) + en(V.palomita(150), 14, 36, T['todo'] + .12 + j * .17, fx='golpe', d=.18)
                                + pon(f'<div class="tit" style="font-size:66px;color:{INK}">{txt}</div>', 180, 76))
    hoja += (vineta(560, 250, 480, 1060, 2.6, fondo=CIAN, fx='corte', r=1.5, cont=pon(V.veloces(1060, 480, 34, 3, '#fff', 90, 16), -290, 290) + pon(V.semitono(CIAN2, 20, 'abajo', 5, 480, 400), 0, 660))
             + chk(0, 'MOTORES') + chk(1, 'RUMBO') + chk(2, 'VELOCIDAD')
             + pie(2.6, fondo=INK, fx='corte', r=-1, cont=''.join(
                 pon(f'<div style="width:190px;height:120px;background:{CIAN};border:8px solid {HUESO}"></div>', 50 + j * 240, 40 + (j % 2) * 26)
                 + en(V.palomita(84, '#fff'), 100 + j * 240, 56 + (j % 2) * 26, T['perfecto'] + j * .1, fx='golpe', d=.15) for j in range(4))
                   + pon(f'<div style="width:1000px;height:90px;background:{GRIS};border-top:8px solid {HUESO}"></div>', 0, 232)))
    sobre += ono('¡PERFECTO!', 66, 1140, 176, T['perfecto'], None, color=CIAN, reg=ROJO, r=-5)
    mundo = MUNDO0 + r"""
const c=cohete5();c.scale.setScalar(1.5);scene.add(c);const hm=humareda(11,3);scene.add(hm);pon(hm,600,1300,-300);
return t=>{const q=q12(t);
 if(t<.75){pon(c,560,770,0);c.rotation.set(0,.5,.22);revienta(c,K([[0,1],[.42,1],[.75,0,"in"]],q),4,1.05);hm.visible=false;return}
 revienta(c,0);hm.visible=true;
 const qq=Math.max(q,1.55);
 pon(c,K([[1.6,600],[2.75,620],[3.25,800,'lin']],qq),K([[1.6,845],[2.75,60,'in'],[3.25,-2200+1300,'lin'],[4.6,-2200+800,'out']],qq),0);
 c.rotation.set(0,.5+Math.max(0,q-1.5)*1.1,t>1.5?(h(q*7)-.5)*.03:0);
 fuego(c,t,K([[1.36,0],[1.5,1,'out'],[2.3,1.3]],q));
 hm.userData.sube(K([[1.42,0],[2.5,1,'out'],[4.5,1.5,'lin']],q),430,170);
}"""
    return pag(1, hoja, sobre, camara=[cam(0, 0, 0, 1.0), cam(.75, 0, 0, 1.0, d=.01, ease='lin'), cam(T['despega'], 0, 0, 1.06, d=.25, ease='back'),
                                       cam(2.72, 0, -1, 1.0, d=.5)],
               golpes=[(0, 22, .45), (T['despega'], 26, 1.1), (T['perfecto'], 16, .4)], impactos=[(.75, '#fff')], mundo=mundo)


# ───────────────────────────────────────────────────────────── p02 · 4.5 – 10.95
def p2():
    V.nueva(P[1]); V.plana(0, 0)
    t = T
    cielo = (pon(V.veloces(1060, 1000, 40, 4, '#fff', 90, 14), -30, 30) + pon(V.semitono(CIAN2, 22, 'abajo', 6, 1000, 520), 0, 540)
             + pon(V.nube(330, 130, 6, 5), 30, 760, vivo='flota') + pon(V.nube(260, 110, 5, 9), 700, 110, vivo='flota'))
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=CIAN, fx='corte', r=-1, cont=cielo)
            + el(V.estallido(760, 760, 16, 3), 420, 360, t['rompe'], None, fx='pop', d=.2, vivo='tiembla', amp=2)
            + pie(0, fondo=CIAN2, fx='corte', r=1, cont=pon(V.semitono('#fff', 20, 'arriba', 4, 1000, 200), 0, 0)
                  + pon(f'<div style="width:1000px;height:150px;background:{INK}"></div>', 0, 230) + pon(V.nube(420, 150, 7, 12, HUESO), 500, 130)
                  + ''.join(en(V.manchas(120, 120, 7, 30 + j, INK, 20), 120 + j * 190, 90, t['aire'] + j * .12, fx='cae', d=.3) for j in range(4))))
    sobre = (tit('PERO…', 70, 300, 120, t['pero'], t['m37'] + .0, color='#fff', fondo=INK, fx='golpe', r=-4)
             + ono('37 s', 64, 420, 380, t['m37'], t['no1'] - .1, color=AMA, reg=ROJO, r=-5)
             + cart('SEGUNDOS DE VUELO', 80, 800, t['segundos'], t['no1'] - .1, size=48, fondo=PAPEL, r=-2)
             + ono('¡CRAAAC!', 70, 1010, 210, t['rompe'] + .05, t['no1'] - .1, color=ROJO, reg=AMA, r=-8)
             + cart('SE ROMPE EN EL AIRE', 86, 900, t['aire'] - .2, t['no1'] - .1, size=48, fondo=ROJO, color='#fff', r=2))
    # ¿un ataque? no
    V.plana(1, 0)
    mira = V.svg(700, 700, f'<g fill="none" stroke="{CIAN}" stroke-width="12"><circle cx="350" cy="350" r="300"/><circle cx="350" cy="350" r="190"/><circle cx="350" cy="350" r="80"/>'
                           f'<path d="M350 0 V700 M0 350 H700"/></g>')
    misil = V.svg(300, 120, f'<g stroke="{INK}" stroke-width="9"><polygon points="40,36 10,6 80,36" fill="{ROJO}"/><polygon points="40,84 10,114 80,84" fill="{ROJO}"/>'
                            f'<path d="M30 36 H210 Q270 40 292 60 Q270 80 210 84 H30Z" fill="{PAPEL}"/><path d="M210 36 Q270 40 292 60 Q270 80 210 84Z" fill="{ROJO}"/></g>')
    hoja += (vineta(50, 250, 990, 1060, t['no1'] - .3, fondo=GRIS, fx='corte', r=1.5, cont=pon(V.semitono(INK, 22, 'abajo', 6, 990, 600), 0, 440)
                    + pon(mira, 130, 190, vivo='late', amp=.4) + en(misil, 250, 470, t['no1'] - .1, fx='izq', d=.3, r=-14, vivo='vibra', amp=.5))
             + el(V.tache(760), 150, 420, t['ataque'], None, fx='golpe', d=.2, r=4)
             + pie(t['no1'] - .3, fondo=ROJO, fx='corte', r=-1.5, cont=pon(V.semitono(INK, 20, 'der', 6, 1000, 340), 0, 0) + pon(V.veloces(1000, 340, 22, 8, '#fff', 0, 12), 0, 0)))
    sobre += (tit('¿UN ATAQUE?', 70, 300, 124, t['no1'] - .08, None, color='#fff', fx='izq', r=-3)
              + tit('NO FUE UN ATAQUE', 80, 1130, 96, t['ataque'] + .1, None, color='#fff', fondo=ROJO, fx='golpe', r=-6))
    # el número que no cabía
    V.plana(1, 1)
    hoja += (vineta(50, 250, 990, 1060, t['fue2'] - .3, fondo=INK, fx='corte', r=-1.5, cont=pon(V.rayos(990, 1060, cy=.46, n=80, seed=6, color=GRIS, r0=.5, var=.3), 0, 0)
                    + pon(V.semitono(ROJO2, 22, 'abajo', 5, 990, 420), 0, 640))
             + el(V.estallido(900, 620, 14, 9, ((1, ROJO), (.74, AMA))), 95, 480, t['cabia'] - .02, None, fx='pop', d=.18)
             + el(f'<div style="width:560px;height:230px;border:14px solid {HUESO};background:{CIAN2};box-shadow:12px 12px 0 #000"></div>', 260, 660, t['fue2'] - .3, t['cabia'] - .02, fx='corte')
             + pie(t['fue2'] - .3, fondo=CIAN, fx='corte', r=1, cont=pon(V.semitono(CIAN2, 20, 'izq', 6, 1000, 340), 0, 0)
                   + pon(f'<div class="tit" style="font-size:200px;color:{INK};letter-spacing:.08em;white-space:nowrap">0110100111010</div>', -30, 60)))
    sobre += (tit('FUE UN NÚMERO', 70, 300, 124, t['fue2'], None, color=AMA, fx='izq', r=-3)
              + cart('16 BITS · MÁX 32 767', 268, 596, t['numero'], t['cabia'] - .02, size=40, fondo=PAPEL)
              + cuenta([[0, 31000], [t['fue2'], 32767, .9]], 300, 690, 170, t['fue2'], t['cabia'] - .02, color='#fff', reg=None, fx='pop', r=0, vivo=None)
              + ono('32 768', 130, 640, 300, t['cabia'] - .02, None, color='#fff', reg=ROJO, r=-5, vivo='vibra', amp=.5)
              + ono('¡NO CABE!', 70, 1040, 200, t['cabia'] + .12, None, color=AMA, reg=ROJO, r=-7))
    mundo = MUNDO0 + r"""
const c=cohete5();scene.add(c);
return t=>{const q=q12(t);
 pon(c,K([[4.5,800],[6.44,790]],q),K([[4.5,930],[6.44,740,'lin']],q),0);c.rotation.set(0,q*1.3,-.06+(h(q*5)-.5)*.03);
 fuego(c,t,q<T.rompe?1.1:0);revienta(c,K([[T.rompe,0],[T.rompe+.75,1,'out'],[T.no1,1.25,'lin']],q),7,1.5);
}"""
    return pag(2, hoja, sobre, camara=[cam(0, 0, 0, 1.0), cam(t['m37'], 0, 0, 1.07, d=.2, ease='back'), cam(t['rompe'], 0, 0, 1.08, d=.18, ease='back'),
                                       cam(t['no1'] - .32, 1, 0, 1.0, d=.38), cam(t['ataque'], 1, 0, 1.08, d=.18, ease='back'),
                                       cam(t['fue2'] - .33, 1, 1, 1.0, d=.38), cam(t['cabia'], 1, 1, 1.1, d=.18, ease='back')],
               golpes=[(t['pero'], 18, .4), (t['m37'], 18, .4), (t['rompe'], 40, .9), (t['ataque'], 22, .45), (t['cabia'], 34, .7)],
               impactos=[(t['pero'], ROJO), (t['rompe'], AMA), (t['cabia'] - .02, ROJO)], mundo=mundo)


def caja(w, h, color=HUESO, borde=10, extra='', inner=''):
    return f'<div style="width:{w}px;height:{h}px;background:{color};border:{borde}px solid {INK};box-shadow:10px 10px 0 {INK};{extra}">{inner}</div>'


def lupa(w=300):
    return V.svg(w, w, (f'<path d="M190 190 L280 280" stroke="{INK}" stroke-width="46"/><path d="M196 196 L276 276" stroke="{ROJO}" stroke-width="24"/>'
                        f'<circle cx="120" cy="120" r="100" fill="#bfeef4" fill-opacity=".45" stroke="{INK}" stroke-width="20"/><path d="M60 110 Q70 62 116 54" fill="none" stroke="#fff" stroke-width="12"/>'), vb='0 0 300 300')


def binario(txt='0110100111010', color=INK, size=200):
    return f'<div class="tit" style="font-size:{size}px;color:{color};letter-spacing:.08em">{txt}</div>'


# ───────────────────────────────────────────────────────────── p03 · 10.95 – 17.0
def p3():
    V.nueva(P[2]); V.plana(0, 0)
    t = T
    hoja = (vineta(550, 250, 490, 1060, 0, fondo=PAPEL, fx='corte', r=1.5, cont=pon(V.semitono(ROJO, 20, 'abajo', 7, 490, 560), 0, 500) + pon(V.rayos(490, 1060, cy=.45, n=40, seed=3, color=HUESO, r0=.5), 0, 0))
            + vineta(40, 250, 490, 1060, t['version'] - .25, fondo=HUESO, fx='izq', d=.3, r=-1.5, cont=pon(V.semitono(CIAN, 20, 'abajo', 7, 490, 560), 0, 500))
            + pie(0, fondo=INK, fx='corte', r=-1, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + ''.join(pon(caja(120, 150, GRIS, 8), 45 + j * 158, 80 + (j % 2) * 30) for j in range(6)) + ''.join(
                en(V.palomita(130, CIAN), 40 + j * 158, 96 + (j % 2) * 30, t['funcionaba'] - .45 + j * .11, fx='golpe', d=.15, r=(j % 3 - 1) * 5) for j in range(6))))
    sobre = (tit('ARIANE 5', 574, 296, 84, t['ese'], None, color='#fff', fondo=ROJO, fx='der', r=2)
             + el(V.maleta('CÓDIGO', 340), 590, 900, t['codigo'], None, fx='golpe', d=.22, r=-5, vivo='tiembla')
             + tit('ARIANE 4', 70, 296, 84, t['version'], None, fondo=CIAN, fx='izq', r=-2)
             + cart('LA VERSIÓN<br>ANTERIOR', 74, 420, t['version'] + .25, None, size=44, fondo=PAPEL, r=-2)
             + el(V.flecha(100, 44, AMA), 330, 1030, t['anterior'], None, fx='corte', w=100, h=0, tr={'w': [[t['anterior'], 60], [t['anterior'] + .4, 290, 'out']]})
             + cart('HEREDADO', 320, 1080, t['anterior'] + .3, t['probado'] - .1, size=42, fondo=AMA, r=-3)
             + tit('PROBADO', 560, 800, 110, t['probado'], None, color='#fff', fondo=CIAN2, fx='golpe', r=-12)
             + tit('YA FUNCIONABA', 70, 1180, 92, t['funcionaba'], None, fondo=AMA, fx='golpe', r=-3))
    mundo = MUNDO0 + r"""
const a=cohete5();a.scale.setScalar(1.4);scene.add(a);const b=cohete4();b.scale.setScalar(1.55);scene.add(b);
return t=>{const q=q12(t);
 pon(a,800,700+Math.sin(q*2)*6,0);a.rotation.set(0,q*.9,0);fuego(a,t,0);
 b.visible=t>=T.version-.25;pon(b,K([[T.version-.25,-500],[T.version+.05,285,'out']],q),800+Math.sin(q*2+1)*6,0);b.rotation.set(0,-q*.9,0);fuego(b,t,0);
}"""
    return pag(3, hoja, sobre, camara=[cam(0, 0, 0, 1.5, dx=255, dy=-150), cam(t['codigo'], 0, 0, 1.62, d=.22, ease='back', dx=250, dy=-60),
                                       cam(t['version'] - .3, 0, 0, 1.0, d=.35), cam(t['probado'], 0, 0, 1.1, d=.2, ease='back', dx=120, dy=60),
                                       cam(t['funcionaba'] - .5, 0, 0, 1.0, d=.35, ease='io')],
               golpes=[(t['codigo'], 16, .4), (t['version'] - .05, 20, .4), (t['probado'], 24, .5), (t['funcionaba'], 16, .4)], impactos=[(t['probado'], CIAN)], mundo=mundo)


# ───────────────────────────────────────────────────────────── p04 · 17.0 – 25.4
def p4():
    V.nueva(P[3]); V.plana(0, 0)
    t = T
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=CIAN, fx='corte', r=-1, cont=pon(V.veloces(1000, 1060, 46, 5, '#fff', 0, 16), 0, 0) + pon(V.semitono(CIAN2, 20, 'abajo', 7, 1000, 520), 0, 540)
                   + pon(V.nube(300, 120, 5, 3), 620, 760, vivo='flota'))
            + vineta(40, 860, 1000, 450, t['que2'], fondo=HUESO, fx='cae', r=1.2, cont=pon(V.semitono(CIAN, 20, 'abajo', 5, 1000, 240), 0, 200) + pon(V.veloces(1000, 450, 9, 7, INK, 0, 8), 0, 0))
            + pie(0, fondo=ROJO, fx='corte', r=1, cont=pon(V.semitono(INK, 20, 'izq', 7, 1000, 340), 0, 0) + pon(V.veloces(1000, 340, 26, 12, '#fff', 0, 14), 0, 0)))
    sobre = (tit('PERO…', 70, 290, 120, t['pero2'], t['nuevo'] + .3, color='#fff', fondo=INK, fx='golpe', r=-4)
             + tit('MÁS RÁPIDO', 70, 290, 104, t['nuevo'] + .45, None, fondo=AMA, fx='izq', r=-3)
             + el(V.flecha(100, 64, ROJO), 500, 640, t['rapido'], t['por'] - .43, fx='corte', w=100, h=0, r=0,
                  tr={'w': [[t['rapido'], 80], [t['horizontal'], 400, 'out'], [t['horizontal'] + .9, 1500, 'in']]})
             + ono('EN HORIZONTAL', 70, 900, 132, t['horizontal'], t['que2'] + .1, color='#fff', reg=ROJO, r=-3, ox='izq', od=.15)
             + tit('ARIANE 4', 600, 890, 70, t['que2'] + .3, None, fondo=CIAN, fx='der', r=2)
             + el(V.flecha(100, 40, CIAN), 360, 1100, t['anterior2'], None, fx='corte', w=100, h=0, tr={'w': [[t['anterior2'], 60], [t['anterior2'] + .35, 210, 'out']]})
             + cart('EL ANTERIOR', 420, 1190, t['anterior2'] + .1, None, size=46, fondo=PAPEL, r=-2))
    # el número sale más grande
    V.plana(1, 0)
    hoja += (vineta(50, 250, 990, 1060, t['por'] - .4, fondo=PAPEL, fx='corte', r=1.2, cont=pon(V.semitono(CIAN, 20, 'arriba', 7, 990, 520), 0, 0)
                    + pon(f'<div style="width:990px;border-top:12px dashed {INK}"></div>', 0, 520))
             + pie(t['por'] - .4, fondo=INK, fx='corte', r=-1, cont=pon(V.semitono(GRIS, 20, 'der', 6, 1000, 340), 0, 0) + pon(binario('1011101101110', ROJO), -30, 60)))
    bar = dict(y=[[t['numero2'], 0], [t['salio'] + .35, -520, 'io'], [t['esperado'], -1170, 'in']])
    sobre += (tit('UN NÚMERO', 70, 296, 110, t['numero2'] - .15, None, color='#fff', fondo=INK, fx='izq', r=-3)
              + cart('LO ESPERADO', 74, 706, t['salio'] - .2, None, size=50, fondo=AMA, r=-2)
              + el(f'<div style="position:absolute;inset:0;background:{ROJO}"></div>{V.semitono(ROJO2, 18, "abajo", 8, 230, 1300)}', 640, 1300, t['numero2'], None, fx='corte', w=230, h=0,
                   st=f'border:12px solid {INK};overflow:hidden;box-shadow:12px 0 0 {INK}', tr=dict(bar, h=[[k[0], -k[1]] + k[2:] for k in bar['y']]))
              + el(V.estallido(520, 380, 12, 13, ((1, AMA), (.6, '#fff'))), 495, 70, t['grande'] + .5, None, fx='pop', d=.15, vivo='tiembla')
              + ono('<span id="rodar">0</span>', 560, 1180, 110, t['numero2'], None, color='#fff', reg=None, fx='pop', r=-4, vivo=None, tr=dict(y=bar['y']), st='text-align:center;width:400px')
              + ono('¡MÁS<br>GRANDE!', 66, 840, 170, t['grande'] - .28, None, color=ROJO, reg=AMA, r=-5)
              + cart('DE LO ESPERADO', 74, 1210, t['esperado'] - .35, None, size=48, fondo=PAPEL, r=2))
    js = ("const _r=document.getElementById('rodar'),_h=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};"
          f"window.__esc=(T,q)=>{{const p=Math.max(0,Math.min(1,(q-{t['numero2']})/{t['esperado'] - t['numero2']:.2f})),n=3+Math.floor(p*4.2),k=Math.floor(q*12);"
          "let s='';for(let j=0;j<n;j++)s+=(j&&(n-j)%3===0?' ':'')+Math.floor(1+_h(k*3.7+j*9.1)*9);_r.textContent=s};")
    mundo = MUNDO0 + r"""
const a=cohete5();a.scale.setScalar(.95);scene.add(a);const b=cohete4();b.scale.setScalar(.66);scene.add(b);
return t=>{const q=q12(t);
 pon(a,K([[17,200],[T.rapido,310,'out']],q)+(h(q*3)-.5)*8,K([[17,760],[T.rapido,640,'out']],q)+(h(q*5)-.5)*8,0);a.rotation.set(0,q*1.2,K([[17,-.5],[T.rapido,-.95,'out']],q));fuego(a,t,1.05);
 b.visible=t>=T.que2;pon(b,235+(h(q*4)-.5)*5,K([[T.que2,1085-1700],[T.que2+.35,1085,'bote']],q),0);b.rotation.set(0,-q,-.42);fuego(b,t,.9);
}"""
    return pag(4, hoja, sobre, js=js, camara=[cam(0, 0, 0, 1.0), cam(t['rapido'], 0, 0, 1.07, d=.2, ease='back', dy=-60), cam(t['que2'] - .2, 0, 0, 1.0, d=.4, ease='io'),
                                              cam(t['por'] - .42, 1, 0, 1.0, d=.4), cam(t['grande'] - .28, 1, 0, 1.08, d=.2, ease='back'), cam(t['grande'] + .5, 1, 0, 1.0, d=.5, ease='io', dy=-120)],
               golpes=[(t['pero2'], 18, .4), (t['horizontal'], 22, .5), (t['que2'] + .3, 18, .4), (t['grande'] - .28, 22, .5), (t['grande'] + .5, 26, .7)],
               impactos=[(t['pero2'], ROJO), (t['grande'] + .5, AMA)], mundo=mundo)


# ───────────────────────────────────────────────────────────── p05 · 25.4 – 30.0
def p5():
    V.nueva(P[4]); V.plana(0, 0)
    t = T
    bloque = (f'<div style="width:540px;height:270px;background:{ROJO};border:12px solid {INK};box-shadow:14px 14px 0 {INK};overflow:hidden;position:relative">'
              f'{V.semitono(ROJO2, 18, "abajo", 5, 540, 150)}<div class="tit" style="position:absolute;left:28px;top:20px;font-size:150px;color:#fff;-webkit-text-stroke:10px {INK};paint-order:stroke fill">64 BITS</div>'
              f'<div class="tit" style="position:absolute;left:32px;top:186px;font-size:46px;color:{AMA}">NÚMERO GRANDE</div></div>')
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=AMA, fx='corte', r=-1, cont=pon(V.semitono(ROJO, 22, 'abajo', 7, 1000, 600), 0, 440) + pon(V.rayos(1000, 1060, cx=.62, cy=.72, n=60, seed=8, color='#fff', r0=.42), 0, 0))
            + el(V.casillas(16, 22, 84), 520, 1040, t['meter'] - .1, None, fx='cae', d=.3)
            + el(V.compu('SRI', True, 350), 60, 520, t['compu'], None, fx='golpe', d=.2, r=-3, tr={'x': [[t['meter'], 0], [t['meter'] + .4, 60, 'out']], 'r': [[t['meter'], 0], [t['meter'] + .4, 9, 'out']]}, vivo='vibra', amp=.35)
            + pie(0, fondo=INK, fx='corte', r=1, cont=pon(V.semitono(GRIS, 20, 'izq', 6, 1000, 340), 0, 0) + pon(binario('0111111111111111', AMA, 170), 10, 76)))
    y = [[t['quiso'], -300], [t['quiso'] + .3, 0, 'out'], [t['meter'], 0], [t['meter'] + .4, 290, 'in'], [t['meter'] + .6, 240, 'out'], [t['grande2'], 300, 'in'], [t['grande2'] + .25, 250, 'out'],
         [t['espacio'], 310, 'in'], [t['espacio'] + .3, 262, 'out'], [t['pequeno'], 318, 'in'], [t['pequeno'] + .4, 290, 'out']]
    sobre = (tit('LA COMPUTADORA', 70, 296, 92, t['compu'], t['grande2'] - .2, fondo=PAPEL, fx='izq', r=-3)
             + el(bloque, 420, 440, t['quiso'], None, fx='der', d=.3, r=3, tr={'y': y, 'sy': [[t['meter'] + .3, 1], [t['meter'] + .4, .86, 'out'], [t['meter'] + .6, 1, 'out'], [t['pequeno'], 1], [t['pequeno'] + .12, .8, 'out'], [t['pequeno'] + .4, 1]]},
                  vivo='vibra', amp=.3, org='50% 100%')
             + ono('¡NGHH!', 80, 900, 150, t['meter'] + .4, t['pequeno'], color='#fff', reg=ROJO, r=-9, vivo='vibra', amp=.5)
             + tit('NÚMERO GRANDE', 70, 296, 92, t['grande2'] - .2, None, color='#fff', fondo=ROJO, fx='golpe', r=-3)
             + cart('16 BITS', 760, 1150, t['espacio'] - .1, None, size=50, fondo=CIAN, r=3, fx='pop')
             + tit('ESPACIO PEQUEÑO', 70, 1180, 84, t['espacio'], None, fondo=CIAN, fx='izq', r=-2)
             + el(V.estallido(380, 320, 10, 21, ((1, ROJO), (.62, '#fff')), 8), 590, 890, t['pequeno'], t['pequeno'] + .5, fx='pop', d=.1))
    return pag(5, hoja, sobre, camara=[cam(0, 0, 0, 1.0), cam(t['meter'] + .3, 0, 0, 1.07, d=.2, ease='back', dy=60), cam(t['pequeno'], 0, 0, 1.12, d=.18, ease='back', dx=30, dy=120)],
               golpes=[(t['compu'], 14, .3), (t['meter'] + .4, 26, .5), (t['grande2'], 26, .5), (t['espacio'], 26, .5), (t['pequeno'], 34, .7)], impactos=[(t['pequeno'], ROJO)])


# ───────────────────────────────────────────────────────────── p06 · 30.0 – 36.95
def p6():
    V.nueva(P[5]); V.plana(0, 0)
    t = T
    g0, g1 = t['garrafon'], t['garrafon'] + .8
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=PAPEL, fx='corte', r=1, cont=pon(V.semitono(CIAN, 22, 'abajo', 7, 1000, 520), 0, 520) + pon(V.rayos(1000, 1060, cx=.3, cy=.8, n=50, seed=4, color=HUESO, r0=.4), 0, 0)
                   + pon(f'<div style="width:1000px;height:90px;background:{CIAN2};border-top:12px solid {INK}"></div>', 0, 1000))
            + el(f'<div style="width:100%;height:100%;background:{CIAN};border:8px solid {INK};border-radius:50%"></div>', 90, 1232, t['desborda'], None, fx='estira', d=.5, w=470, h=64)
            + el(V.vaso(180), 224, 1040, t['vaciar'] - .3, None, fx='pop', d=.2)
            + el(f'<div style="width:100%;height:100%;background:{CIAN}"></div>', 259, 1062, g1, None, fx='corte', w=110, h=176, tr={'ct': [[g1, 100], [t['desborda'] - .1, 0, 'lin']]})
            + el(f'<div style="width:100%;height:100%;background:{CIAN};border:7px solid {INK}"></div>', 296, 990, g1 - .08, t['sistema'] - .3, fx='corte', w=36, h=0, tr={'h': [[g1 - .08, 0], [g1 + .12, 90, 'lin']]})
            + ''.join(el(f'<div style="width:100%;height:100%;background:{CIAN};border:7px solid {INK};border-top:none"></div>', x, 1048, t['desborda'] - .1, None, fx='corte', w=30, h=0,
                         tr={'h': [[t['desborda'] - .1, 0], [t['desborda'] + .25, 200, 'lin']]}) for x in (214, 386))
            + el(V.garrafon(330), 395, 330, t['vaciar'], None, fx='golpe', d=.2,
                 tr={'r': [[g0, 0], [g1, -128, 'io']], 'x': [[g0, 0], [g1, -30, 'io']], 'y': [[g0, 0], [g1, 220, 'io']]}, vivo='tiembla', amp=.6)
            + ''.join(el(V.gota(40 + (j % 3) * 14), 300, 1030, t['desborda'] - .05 + j * .09, t['desborda'] + .75 + j * .09, fx='corte',
                         tr={'x': [[t['desborda'] - .05 + j * .09, 0], [t['desborda'] + .75 + j * .09, (-1) ** j * (120 + j * 36), 'lin']],
                             'y': [[t['desborda'] - .05 + j * .09, 0], [t['desborda'] + .25 + j * .09, -150 - j * 12, 'out'], [t['desborda'] + .75 + j * .09, 200, 'in']]}) for j in range(8))
            + pie(0, fondo=CIAN, fx='corte', r=-1, cont=pon(V.semitono('#fff', 20, 'arriba', 5, 1000, 240), 0, 0) + ''.join(
                en(V.gota(70 + (j % 2) * 26, PAPEL), 60 + j * 150, 60 + (j % 3) * 50, t['desborda'] + .2 + j * .1, fx='cae', d=.3) for j in range(6))))
    sobre = (cart('ES COMO VACIAR…', 74, 300, t['vaciar'] - .3, t['desborda'], size=50, fondo=AMA, r=-2)
             + tit('UN GARRAFÓN', 560, 300, 80, g0, g1 + .1, fondo=CIAN, fx='der', r=3, st='z-index:3')
             + tit('EN UN VASO', 440, 1100, 90, t['vaso'] - .14, None, fondo=PAPEL, fx='der', r=-3)
             + ono('¡SE DESBORDA!', 62, 300, 150, t['desborda'], None, color=CIAN, reg=ROJO, r=-4))
    # el sistema de guía se detuvo
    V.plana(0, 1)
    dt = t['detuvo']
    ondas = 'M0 170 ' + ' '.join(f'L{60 + j * 80} 170 L{80 + j * 80} {90 if j % 2 else 250} L{100 + j * 80} 170' for j in range(12))
    hoja += (vineta(40, 250, 1000, 1060, t['sistema'] - .5, fondo=CIAN2, fx='corte', r=-1.2, cont=pon(V.semitono(INK, 22, 'abajo', 7, 1000, 600), 0, 440)
                    + pon(V.rayos(1000, 1060, cy=.55, n=70, seed=14, color=CIAN, r0=.52), 0, 0))
             + el(V.compu('SRI', True, 600), 230, 520, t['sistema'] - .5, dt, fx='corte', vivo='late', amp=.3)
             + el(V.compu('SRI', False, 600), 230, 520, dt, None, fx='corte', r=5, tr={'y': [[dt, -30], [dt + .25, 26, 'bote']]})
             + el(V.nube(300, 130, 5, 8, GRIS), 520, 400, dt + .1, None, fx='pop', d=.3, vivo='flota')
             + pie(t['sistema'] - .5, fondo=INK, fx='corte', r=1, cont=en(V.svg(1000, 340, f'<path d="{ondas}" fill="none" stroke="{CIAN}" stroke-width="12" data-tz="[{t["sistema"]},{dt - t["sistema"]:.2f}]"/>'), 0, 0, -1, dt, fx='corte')
                   + en(V.svg(1000, 340, f'<path d="M0 170 H1000" fill="none" stroke="{ROJO}" stroke-width="14"/>'), 0, 0, dt, fx='corte')))
    sobre += (tit('EL SISTEMA QUE GUÍA', 70, 296, 84, t['sistema'], None, fondo=AMA, fx='izq', r=-2)
              + cart('EL COHETE', 74, 410, t['guia'] + .25, dt, size=50, fondo=PAPEL, r=2)
              + ono('¡CLAC!', 70, 1040, 230, dt, None, color=ROJO, reg=AMA, r=-7)
              + tit('SE DETUVO', 480, 410, 96, dt + .1, None, color='#fff', fondo=INK, fx='golpe', r=4))
    return pag(6, hoja, sobre, camara=[cam(0, 0, 0, 1.06, dy=-120), cam(g0, 0, 0, 1.0, d=.8, ease='io'), cam(t['desborda'], 0, 0, 1.14, d=.2, ease='back', dx=-120, dy=160),
                                       cam(t['sistema'] - .52, 0, 1, 1.0, d=.42), cam(dt, 0, 1, 1.12, d=.16, ease='back')],
               golpes=[(t['vaciar'], 14, .3), (t['desborda'], 22, .6), (dt, 36, .7)], impactos=[(dt, INK)])


# ───────────────────────────────────────────────────────────── p07 · 36.95 – 46.95
def p7():
    V.nueva(P[6]); V.plana(0, 0)
    t = T
    d2, pu, es = t['detuvo2'], t['pues'] - .03, t['esa'] - .04
    celda = lambda x, n, cont: pon(f'<div style="width:500px;height:340px;border-right:12px solid {INK}"></div>', x, 0) + pon(f'<div class="tit" style="font-size:300px;color:{HUESO}">{n}</div>', x + 60, -20) + cont
    hoja = (vineta(40, 480, 1000, 830, 0, fondo=CIAN2, fx='corte', r=-1, cont=pon(V.semitono(INK, 22, 'abajo', 6, 1000, 480), 0, 340) + pon(V.rayos(1000, 830, cx=.74, cy=.5, n=50, seed=3, color=CIAN, r0=.5), 0, 0))
            + el(V.compu('SRI 1', False, 410), 70, 640, 0, None, fx='corte', r=-4, tr={'r': [[d2, 0], [d2 + .3, -5, 'bote']]})
            + el(V.tache(190), 170, 790, t['fallaba'], pu, fx='golpe', d=.18)
            + el(V.compu('SRI 2', True, 410), 560, 640, t['segunda'] - .1, d2, fx='der', d=.3, r=2, vivo='late', amp=.3)
            + el(V.compu('SRI 2', False, 410), 560, 640, d2, None, fx='corte', r=6, tr={'y': [[d2, -30], [d2 + .25, 22, 'bote']]})
            + el(V.maleta('CÓDIGO', 230, pegatina=''), 160, 478, t['tenia'], None, fx='cae', d=.3, r=-6)
            + el(V.maleta('CÓDIGO', 230, pegatina=''), 650, 478, t['codigo3'] - .25, None, fx='cae', d=.3, r=5, tr={'y': [[d2, 0], [d2 + .25, 24, 'bote']]})
            + el(V.nube(240, 110, 5, 4, GRIS), 700, 520, d2 + .1, None, fx='pop', d=.3, vivo='flota')
            + pie(0, fondo=GRIS, fx='corte', r=1, cont=celda(0, '1', pon(V.tache(200), 270, 60)) + celda(512, '2', en(V.palomita(200, CIAN), 782, 60, t['segunda'], d2, fx='golpe', d=.15)
                                                                                                         + en(V.tache(200), 782, 60, d2, fx='golpe', d=.15))))
    sobre = (globo('¿FÁCIL, NO?', 70, 290, t['facil'], t['traia2'] + .25, size=84, r=-3)
             + tit('UNA SEGUNDA COMPUTADORA', 70, 300, 70, t['traia2'] + .28, pu, fondo=AMA, fx='izq', r=-2)
             + cart('POR SI FALLABA LA PRIMERA', 74, 1200, t['fallaba'] - .25, pu, size=44, fondo=PAPEL, r=1.5)
             + el(V.flecha(100, 40, AMA), 400, 880, t['primera'] - .1, pu, fx='corte', w=100, h=0, tr={'w': [[t['primera'] - .1, 50], [t['primera'] + .2, 200, 'out']]})
             + tit('EL MISMO CÓDIGO', 70, 300, 96, t['tenia'], None, fondo=AMA, fx='golpe', r=-3)
             + ono('¡CLAC!', 500, 1010, 180, d2, t['igual'], color=ROJO, reg=AMA, r=6)
             + ono('IGUAL.', 70, 1010, 250, t['igual'], None, color='#fff', reg=ROJO, r=-6))
    fijo = (el(f'<div style="position:absolute;inset:0;background:{INK}"></div>{V.rayos(1080, 1920, cy=.42, n=120, seed=21, color=ROJO, r0=.5, var=.4)}', 0, 0, pu, es, fx='corte', w=1080, h=1920)
            + ono('PUES', 110, 500, 330, t['pues'], es, color='#fff', reg=CIAN, r=-6, d=.14)
            + ono('NO.', 90, 800, 560, t['no2'], es, color=ROJO, reg=AMA, r=-4, d=.14, vivo='vibra', amp=.4))
    return pag(7, hoja, sobre, fijo, camara=[cam(0, 0, 0, 1.18, dx=-230, dy=-110), cam(t['traia2'], 0, 0, 1.0, d=.4, ease='io'), cam(t['segunda'], 0, 0, 1.06, d=.2, ease='back', dx=40, dy=40),
                                             cam(t['fallaba'] - .2, 0, 0, 1.0, d=.4, ease='io'), cam(es, 0, 0, 1.08, d=.01, ease='lin', dx=30, dy=-20), cam(t['codigo3'] + .3, 0, 0, 1.0, d=.5, ease='io'),
                                             cam(t['igual'], 0, 0, 1.08, d=.18, ease='back')],
               golpes=[(t['segunda'] + .15, 16, .4), (t['pues'], 20, .3), (t['no2'], 40, .45), (t['tenia'] + .25, 12, .3), (d2, 34, .6), (t['igual'], 26, .5)],
               impactos=[(pu, '#fff'), (d2, ROJO)])


# ───────────────────────────────────────────────────────────── p08 · 46.95 – 57.4
def p8():
    V.nueva(P[7]); V.plana(0, 0)
    t = T
    hx = [[t['mando'] + .5, 0], [t['mando'] + 1.35, 1700, 'in']]
    hoja = (vineta(40, 480, 1000, 830, 0, fondo=GRIS, fx='corte', r=1, cont=pon(V.semitono(INK, 22, 'abajo', 6, 1000, 480), 0, 340) + pon(V.rayos(1000, 830, cx=.3, cy=.55, n=50, seed=9, color=ROJO2, r0=.5), 0, 0))
            + el(V.compu('SRI', False, 460), 70, 680, 0, None, fx='corte', r=-5, tr={'s': [[t['mando'], 1], [t['mando'] + .1, 1.12, 'out'], [t['mando'] + .3, 1, 'out']]})
            + pie(0, fondo=INK, fx='corte', r=-1, cont=pon(V.semitono(ROJO2, 20, 'der', 6, 1000, 340), 0, 0) + pon(binario('ERR 0xFFFF ERR', ROJO, 170), 10, 76)))
    sobre = (ono('Y LO PEOR…', 66, 296, 170, t['peor'] - .15, t['mando'], color=ROJO, reg=AMA, r=-5)
             + tit('EL SISTEMA DETENIDO', 70, 300, 80, t['mando'], None, color='#fff', fondo=INK, fx='izq', r=-2)
             + el(V.hojita(250, 'ERROR'), 470, 790, t['mando'], t['error'] + .45, fx='golpe', d=.2, r=8, tr={'x': hx, 'y': [[t['mando'] + .5, 0], [t['mando'] + .9, -190, 'out'], [t['mando'] + 1.35, -60, 'in']], 'r': [[t['mando'] + .5, 0], [t['mando'] + 1.35, 40, 'lin']]})
             + ono('¡BIP!', 500, 600, 130, t['mando'], t['mensaje'] + .1, color=AMA, reg=ROJO, r=8)
             + tit('MENSAJE DE ERROR', 300, 1180, 84, t['mensaje'], None, color='#fff', fondo=ROJO, fx='der', r=-3))
    # el cohete lo lee como datos de vuelo
    V.plana(1, 0)
    au = t['autod']
    hoja += (vineta(40, 250, 1000, 1060, t['error'], fondo=CIAN, fx='corte', r=-1, cont=pon(V.veloces(1060, 1000, 36, 6, '#fff', 90, 14), -30, 30) + pon(V.semitono(CIAN2, 22, 'abajo', 6, 1000, 520), 0, 540)
                    + pon(V.nube(300, 120, 5, 15), 60, 820, vivo='flota'))
             + el(V.estallido(1000, 1000, 18, 17), 250, 260, au, None, fx='pop', d=.2, vivo='tiembla', amp=2)
             + pie(t['error'], fondo=CIAN2, fx='corte', r=1, cont=pon(V.semitono('#fff', 20, 'arriba', 4, 1000, 200), 0, 0) + pon(f'<div style="width:1000px;height:150px;background:{INK}"></div>', 0, 230)
                   + ''.join(en(V.manchas(120, 120, 7, 50 + j, INK, 20), 80 + j * 180, 80, au + .4 + j * .1, fx='cae', d=.3) for j in range(5))))
    sobre += (el(V.hojita(310, 'ERROR'), 110, 520, t['leyo'] - .75, t['datos'], fx='izq', d=.3, r=-6, vivo='tiembla')
              + cart('EL COHETE LO LEYÓ COMO…', 74, 300, t['leyo'] - .1, t['datos'], size=46, fondo=PAPEL, r=-2)
              + el(V.hojita(310, 'DATOS', CIAN2), 110, 520, t['datos'], t['giro'] + .1, fx='golpe', d=.18, r=-6, ox='izq', vivo='tiembla')
              + tit('¿DATOS DE VUELO?', 70, 296, 96, t['datos'], t['giro'], fondo=AMA, fx='golpe', r=-3)
              + globo('¡ENTENDIDO:<br>A GIRAR!', 250, 960, t['vuelo2'] + .45, t['giro'] + .15, size=58, cola='der', r=-3)
              + ono('¡ZAS!', 80, 300, 260, t['giro'], au, color=AMA, reg=ROJO, r=-8)
              + cart('GIRÓ DE GOLPE', 90, 600, t['golpe'] - .1, au, size=54, fondo=ROJO, color='#fff', r=3)
              + ono('¡KABOOM!', 56, 1020, 220, au + .05, None, color=AMA, reg=ROJO, r=-7)
              + tit('SE AUTODESTRUYÓ', 70, 300, 92, au + .25, None, color='#fff', fondo=INK, fx='golpe', r=-3))
    mundo = MUNDO0 + r"""
const c=cohete5();scene.add(c);const X=1300;
return t=>{const q=q12(t);
 pon(c,X+K([[50,770],[T.giro,760],[T.autod,790,'out']],q),K([[50,930],[T.giro,760,'lin'],[T.autod,720,'out']],q),0);
 c.rotation.set(0,q*1.3,K([[T.giro,-.04],[T.giro+.42,-1.75,'back'],[T.autod,-2.2,'lin']],q)+(h(q*5)-.5)*.03);
 fuego(c,t,q<T.autod?1.1:0);revienta(c,K([[T.autod,0],[T.autod+.8,1,'out'],[57.5,1.3,'lin']],q),11,1.7);
}"""
    return pag(8, hoja, sobre, camara=[cam(0, 0, 0, 1.0), cam(t['mando'], 0, 0, 1.06, d=.2, ease='back', dy=30), cam(t['error'] + .12, 1, 0, 1.0, d=.42),
                                       cam(t['datos'], 1, 0, 1.12, d=.18, ease='back', dx=-160, dy=-60), cam(t['vuelo2'] + .4, 1, 0, 1.0, d=.4, ease='io'),
                                       cam(t['giro'], 1, 0, 1.06, rot=-5, d=.3, ease='back'), cam(au, 1, 0, 1.0, rot=0, d=.2, ease='back')],
               golpes=[(t['peor'] - .15, 24, .5), (t['mando'], 14, .3), (t['datos'], 18, .4), (t['giro'], 26, .6), (au, 46, 1.0)],
               impactos=[(t['peor'] - .15, ROJO), (au, AMA)], mundo=mundo)


# ───────────────────────────────────────────────────────────── p09 · 57.4 – 67.8
def p9():
    V.nueva(P[8]); V.plana(0, 0)
    t = T
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=ROJO, fx='corte', r=-1, cont=pon(V.rayos(1000, 1060, cx=.74, cy=.6, n=80, seed=31, r0=.5, var=.35), 0, 0) + pon(V.semitono(INK, 22, 'abajo', 7, 1000, 520), 0, 540))
            + pie(0, fondo=INK, fx='corte', r=1, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + pon(f'<div class="tit" style="font-size:150px;color:{ROJO};letter-spacing:.06em">VUELO 501</div>', 40, 80)))
    sobre = (tit('PASÓ EN…', 70, 300, 100, t['paso'], t['y1996'], color='#fff', fondo=INK, fx='izq', r=-3)
             + ono('1996', 60, 300, 390, t['y1996'], None, color='#fff', reg=AMA, r=-4)
             + cart('4 DE JUNIO · KOUROU', 74, 700, t['y1996'] + .7, None, size=46, fondo=PAPEL, r=-2)
             + tit('PRIMER VUELO', 70, 810, 96, t['primer2'], None, fondo=AMA, fx='golpe', r=-3)
             + cart('DEL', 74, 950, t['ariane'] - .3, None, size=46, fondo=PAPEL, fx='pop')
             + ono('ARIANE 5', 60, 1010, 210, t['ariane'], None, color=CIAN, reg=INK, r=-5))
    # 370 millones
    V.plana(0, 1)
    bil = ''
    for j in range(11):
        t0 = t['perdida'] - .3 + j * .38
        bil += en(V.billete(230) + f'<div style="position:absolute;left:70px;top:-70px">{V.estallido(130, 150, 7, 40 + j, ((1, ROJO), (.6, AMA)), 6)}</div>', 60 + (j * 337) % 720, -160, t0, t0 + 2.6, fx='corte', r=(j * 47) % 60 - 30,
                  tr={'y': [[t0, 0], [t0 + 2.6, 1400, 'lin']], 'r': [[t0, 0], [t0 + 2.6, (-1) ** j * 70, 'lin']], 'x': [[t0, 0], [t0 + 1.3, (-1) ** j * 60, 'io'], [t0 + 2.6, 0, 'io']]})
    hoja += (vineta(40, 250, 1000, 1060, t['perdida'] - .5, fondo=INK, fx='corte', r=1, cont=pon(V.semitono(ROJO2, 22, 'abajo', 7, 1000, 600), 0, 440) + bil)
             + pie(t['perdida'] - .5, fondo=ROJO, fx='corte', r=-1, cont=pon(V.semitono(INK, 20, 'abajo', 5, 1000, 340), 0, 0) + pon(V.nube(520, 190, 8, 12, GRIS), 30, 150) + pon(V.nube(460, 170, 7, 14, HUESO), 500, 180)
                   + ''.join(pon(V.billete(170), 80 + j * 210, 40 + (j % 2) * 40, r=(j * 53) % 50 - 25) for j in range(4))))
    sobre += (tit('LA PÉRDIDA', 70, 296, 104, t['perdida'] - .08, None, color='#fff', fondo=ROJO, fx='izq', r=-3)
              + cart('MÁS DE', 540, 320, t['mas3'], None, size=52, fondo=PAPEL, r=3, fx='pop')
              + cuenta([[0, 0], [t['m370'], 370, .5]], 60, 440, 420, t['m370'], None, color=AMA, reg=ROJO, r=-4)
              + ono('MILLONES', 64, 820, 200, t['millones'], None, color='#fff', reg=ROJO, r=-4)
              + tit('DE DÓLARES', 70, 1050, 100, t['dolares'], None, fondo=AMA, fx='golpe', r=-3))
    mundo = MUNDO0 + r"""
const c=cohete5();c.scale.setScalar(1.08);scene.add(c);
return t=>{const q=q12(t);
 pon(c,836,K([[T.primer2-.6,2300],[T.primer2-.05,940,'out']],q)+Math.sin(q*2)*8,0);c.rotation.set(0,q*1.5,.1);fuego(c,t,q<T.primer2?1:0);
}"""
    return pag(9, hoja, sobre, camara=[cam(0, 0, 0, 1.0), cam(t['y1996'], 0, 0, 1.14, d=.2, ease='back', dx=-80, dy=-200), cam(t['primer2'] - .5, 0, 0, 1.0, d=.45, ease='io'),
                                       cam(t['ariane'], 0, 0, 1.08, d=.2, ease='back'), cam(t['perdida'] - .52, 0, 1, 1.0, d=.42), cam(t['m370'], 0, 1, 1.12, d=.2, ease='back', dx=-60, dy=-120),
                                       cam(t['millones'] - .1, 0, 1, 1.0, d=.4, ease='io')],
               golpes=[(t['y1996'], 30, .6), (t['primer2'], 16, .4), (t['ariane'], 22, .5), (t['m370'], 34, .7), (t['millones'], 22, .5), (t['dolares'], 16, .4)],
               impactos=[(t['y1996'], INK), (t['m370'], ROJO)], mundo=mundo)


# ───────────────────────────────────────────────────────────── p10 · 67.8 – 79.95
def p10():
    V.nueva(P[9]); V.plana(0, 0)
    t = T
    var = lambda n, w=200, color=HUESO: caja(w, w, color, 10, 'position:relative', f'<div class="tit" style="font-size:{round(w * .46)}px;color:{INK};text-align:center;line-height:{w - 20}px">V{n}</div>')
    pos = [(90 + j * 226, 500) for j in range(4)] + [(203 + j * 226, 740) for j in range(3)]
    hoja = (vineta(40, 430, 1000, 880, 0, fondo=PAPEL, fx='corte', r=1, cont=pon(V.semitono(CIAN, 22, 'abajo', 7, 1000, 480), 0, 400) + pon(V.rayos(1000, 880, cy=.4, n=50, seed=5, color=HUESO, r0=.55), 0, 0))
            + ''.join(el(var(j + 1), x, y, t['duele'] + .1 + j * .1, None, fx='pop', d=.2, r=(j % 3 - 1) * 2, vivo='tiembla' if j > 3 else None) for j, (x, y) in enumerate(pos))
            + ''.join(el(V.escudo(170), x + 15, y + 8, t['protegido'] + j * .15, None, fx='golpe', d=.16, r=(j % 2) * 8 - 4) for j, (x, y) in enumerate(pos[:4]))
            + ''.join(el(f'<div style="width:216px;height:216px;border:14px solid {ROJO}"></div>', x - 8, y - 8, t['siete'] + .1 + j * .08, None, fx='pop', d=.15, vivo='late', amp=.6) for j, (x, y) in enumerate(pos[4:]))
            + pie(0, fondo=INK, fx='corte', r=-1, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + ''.join(
                en(caja(100, 100, CIAN if j < 4 else ROJO, 8), 60 + j * 134, 100 + (j % 2) * 24, t['cuatro'] + j * .07, fx='pop', d=.15, r=(j % 3 - 1) * 5) for j in range(7))))
    sobre = (tit('LO QUE DUELE', 70, 296, 100, t['duele'] - .2, None, color='#fff', fondo=ROJO, fx='golpe', r=-3)
             + ono('4', 80, 960, 360, t['cuatro'], None, color=CIAN, reg=INK, r=-6)
             + ono('DE', 270, 1090, 170, t['de7'], None, color='#fff', reg=None, r=-3)
             + ono('7', 440, 960, 360, t['siete'], None, color=ROJO, reg=AMA, r=5)
             + cart('VARIABLES<br>PROTEGIDAS', 630, 1100, t['variables'], None, size=44, fondo=AMA, r=3))
    # las otras sin proteger
    V.plana(1, 0)
    hoja += (vineta(40, 250, 1000, 600, t['dejaron'] - .5, fondo=ROJO, fx='corte', r=-1, cont=pon(V.semitono(INK, 22, 'abajo', 6, 1000, 360), 0, 240) + pon(V.rayos(1000, 600, cy=.6, n=60, seed=18, r0=.6), 0, 0))
             + ''.join(el(var(5 + j, 240), 90 + j * 290, 500, t['dejaron'] + j * .16, None, fx='cae', d=.3, r=(j - 1) * 4, vivo='tiembla', amp=1.6) for j in range(3))
             + vineta(40, 890, 1000, 420, t['dejaron'] - .5, fondo=PAPEL, fx='corte', r=1, cont=pon(V.semitono(AMA, 20, 'der', 7, 1000, 420), 0, 0))
             + el(V.compu('SRI', True, 270), 80, 990, t['dejaron'] - .5, None, fx='corte', r=-3, vivo='vibra', amp=.3)
             + el(f'<div style="position:absolute;left:0;top:0;bottom:0;background:{ROJO};border-right:10px solid {INK}" id="carga"></div>', 400, 1110, t['dejaron'] - .5, None, fx='corte', w=500, h=90,
                  st=f'border:10px solid {INK};background:{PAPEL};box-shadow:10px 10px 0 {INK}')
             + pie(t['dejaron'] - .5, fondo=INK, fx='corte', r=1, cont=pon(V.semitono(ROJO2, 20, 'izq', 6, 1000, 340), 0, 0) + ''.join(pon(V.escudo(150, GRIS, False), 90 + j * 320, 80, r=(j - 1) * 14) for j in range(3))))
    sobre += (ono('SIN PROTEGER', 62, 286, 150, t['sin'], None, color='#fff', reg=INK, r=-4)
              + ''.join(el(V.tache(110), 250 + j * 290, 480, t['proteger'] + j * .1, None, fx='golpe', d=.15) for j in range(3))
              + tit('PARA NO CARGARLA MÁS', 380, 920, 52, t['cargar'] - .5, None, fondo=AMA, fx='der', r=-2)
              + cart('CARGA', 404, 1040, t['cargar'], None, size=42, fondo=PAPEL, fx='pop')
              + tit('¡AL LÍMITE!', 560, 1212, 60, t['compu2'], None, color='#fff', fondo=ROJO, fx='golpe', r=-4))
    js = (f"const _cg=document.getElementById('carga');window.__esc=(T,q)=>{{const k=window.__tk([[{t['proteger'] + .75},35],[{t['cargar']},62,'out'],[{t['compu2']},96,'io']],q);"
          "_cg.style.width=(k+(k>90?Math.sin(q*40)*2:0)).toFixed(1)+'%'};")
    return pag(10, hoja, sobre, js=js, camara=[cam(0, 0, 0, 1.08, dy=-160), cam(t['protegido'], 0, 0, 1.1, d=.3, ease='io', dy=-140), cam(t['cuatro'] - .1, 0, 0, 1.0, d=.3, ease='io'),
                                               cam(t['siete'], 0, 0, 1.05, d=.18, ease='back', dy=40), cam(t['dejaron'] - .52, 1, 0, 1.0, d=.42),
                                               cam(t['cargar'] - .5, 1, 0, 1.06, d=.45, ease='io', dy=120), cam(t['compu2'], 1, 0, 1.08, d=.2, ease='back', dy=130)],
               golpes=[(t['duele'] - .2, 22, .5), (t['protegido'], 12, .7), (t['cuatro'], 24, .4), (t['siete'], 30, .6), (t['dejaron'] + .25, 18, .7), (t['sin'], 22, .5), (t['compu2'], 20, .5)],
               impactos=[(t['duele'] - .2, ROJO), (t['siete'], INK)])


# ───────────────────────────────────────────────────────────── p11 · 79.95 – 90.2
def p11():
    V.nueva(P[10]); V.plana(0, 0)
    t = T
    BU = 89.25          # el bucle: la cámara salta a la plana del estallido
    hoja = (vineta(40, 470, 1000, 840, 0, fondo=PAPEL, fx='corte', r=-1, cont=pon(V.semitono(CIAN, 22, 'abajo', 7, 1000, 480), 0, 360) + pon(V.rayos(1000, 840, cx=.7, cy=.35, n=50, seed=7, color=HUESO, r0=.5), 0, 0))
            + el(V.maleta('CÓDIGO', 380), 80, 540, t['reutilizas'] - .2, None, fx='cae', d=.3, r=-5, vivo='tiembla')
            + el(V.casillas(5, 76, 116, '32767'), 500, 610, t['numeros'] - .25, None, fx='pop', d=.2, r=2)
            + el(lupa(330), 560, 560, t['revisa'], None, fx='der', d=.3, tr={'x': [[t['revisa'] + .3, -420], [t['numeros'], 0, 'io'], [t['quepan'], -90, 'io'], [84.6, 20, 'io']], 'y': [[t['revisa'] + .3, 60], [t['numeros'], 0, 'io']]}, vivo='flota')
            + pie(0, fondo=INK, fx='corte', r=1, cont=pon(V.semitono(GRIS, 20, 'der', 6, 1000, 340), 0, 0) + pon(binario('0111111111111111', CIAN, 170), 10, 76)))
    sobre = (tit('ASÍ QUE…', 70, 296, 116, t['asi'], None, fondo=AMA, fx='golpe', r=-3)
             + cart('SI REUTILIZAS CÓDIGO…', 74, 870, t['reutilizas'], None, size=46, fondo=PAPEL, r=-2)
             + tit('REVISA TUS NÚMEROS', 70, 980, 80, t['revisa'], None, color='#fff', fondo=ROJO, fx='izq', r=-2)
             + ono('¿CABEN?', 66, 1100, 200, t['quepan'], None, color=CIAN, reg=INK, r=-5))
    # mismo código, otro cohete
    V.plana(1, 0)
    e0 = t['elcod'] - .3
    hoja += (vineta(40, 250, 1000, 1060, e0, fondo=CIAN, fx='corte', r=1, cont=pon(V.semitono('#fff', 22, 'arriba', 6, 1000, 420), 0, 0) + pon(V.semitono(CIAN2, 22, 'abajo', 6, 1000, 400), 0, 660)
                    + pon(f'<div style="width:1000px;height:50px;background:{INK}"></div>', 0, 1010))
             + el(V.maleta('CÓDIGO', 300, pegatina=''), 90, 330, t['elcod'], 87.95, fx='golpe', d=.2, r=-4, ox='arriba')
             + el(V.maleta('CÓDIGO', 300, pegatina=''), 570, 330, t['elcod'] + .22, 87.95, fx='golpe', d=.2, r=4, ox='arriba')
             + pie(e0, fondo=ROJO, fx='corte', r=-1, cont=pon(V.semitono(INK, 20, 'abajo', 5, 1000, 340), 0, 0) + pon(V.nube(560, 200, 8, 3), 220, 160)))
    sobre += (ono('=', 420, 330, 230, t['mismo'], 87.95, color='#fff', reg=INK, r=0, ox='arriba')
              + tit('EL MISMO CÓDIGO', 70, 590, 90, t['mismo'], 87.95, fondo=AMA, fx='golpe', r=-3, ox='izq')
              + ono('NO.', 380, 780, 300, t['no3'], 88.6, color=ROJO, reg=AMA, r=-6, ox='encoge')
              + tit('SÍGUEME', 70, 300, 170, 88.0, BU + .2, fondo=AMA, fx='golpe', r=-3)
              + cart('MÁS HISTORIAS EN ARCHIVO', 74, 540, 88.25, BU + .2, size=46, fondo=PAPEL, r=2))
    V.plana(2, 0)
    h2, s2 = estallido_gancho(BU, None, rebobina=False, t37=BU + .42)
    mundo = MUNDO0 + r"""
const a=cohete5();scene.add(a);const b=cohete4();scene.add(b);const X=1300,BU=89.25,E=window.__E;
return t=>{const q=q12(t);
 if(t>=BU){a.visible=true;a.scale.setScalar(1.5);pon(a,2600+560,770,0);a.rotation.set(0,.5,.22);revienta(a,1,4,1.05);b.visible=false;return}
 revienta(a,0);
 const sb=Math.max(0,E.back(Math.min(1,(q-T.mismo-.1)/.25))),sa=Math.max(0,E.back(Math.min(1,(q-T.mismo-.4)/.25)))*(1+.12*Math.max(0,1-Math.abs(q-T.no3-.1)/.2));
 b.visible=sb>0;b.scale.setScalar(.95*Math.max(.001,sb));pon(b,X+270,1010,0);b.rotation.set(0,-q,0);fuego(b,t,0);
 a.visible=sa>0;a.scale.setScalar(1.08*Math.max(.001,sa));pon(a,X+770,K([[88.2,960],[89.2,-700,'in']],q),0);a.rotation.set(0,q*1.2,0);fuego(a,t,K([[88.0,0],[88.2,1.2,'out']],q));
}"""
    return pag(11, hoja + h2, sobre + s2, camara=[cam(0, 0, 0, 1.06, dy=-120), cam(t['reutilizas'], 0, 0, 1.0, d=.4, ease='io'), cam(t['quepan'], 0, 0, 1.06, d=.2, ease='back', dy=30),
                                                  cam(e0 - .02, 1, 0, 1.06, d=.42, dy=-200), cam(t['pero3'] - .15, 1, 0, 1.0, d=.4, ease='io'), cam(t['no3'], 1, 0, 1.1, d=.18, ease='back', dy=60),
                                                  cam(87.9, 1, 0, 1.0, d=.4, ease='io'), cam(BU, 2, 0, 1.0, d=.4)],
               golpes=[(t['asi'], 16, .4), (t['quepan'], 22, .5), (t['mismo'], 18, .4), (t['no3'], 34, .6), (88.2, 20, .9), (BU + .42, 22, .45)],
               impactos=[(t['no3'], INK), (BU + .4, '#fff')], mundo=mundo)


PAGINAS = [('p01-gancho', P[0], P[1], p1), ('p02-37s', P[1], P[2], p2), ('p03-maleta', P[2], P[3], p3), ('p04-horizontal', P[3], P[4], p4), ('p05-no-cabe', P[4], P[5], p5),
           ('p06-garrafon', P[5], P[6], p6), ('p07-gemelas', P[6], P[7], p7), ('p08-error', P[7], P[8], p8), ('p09-1996', P[8], P[9], p9), ('p10-4-de-7', P[9], P[10], p10),
           ('p11-leccion', P[10], P[11], p11)]

def sonido():
    """Efectos para cli/efectos-reales.py (solo su vocabulario). Pocos y con peso: cada uno es algo que se ve; antes de cada
    golpe grande, un riser corto; latigazo de cámara = whoosh; nada de ráfagas ni fondos continuos."""
    t = T
    # p01: estallido del gancho → rebobina → despegue → «perfecto»
    S(0, 'explosion', 1); S(.06, 'escombros', .7, .4); S(.42, 'rebobina', .7, .33); S(t['despega'] - .5, 'riser', .7, .5)
    S(t['despega'], 'cohete', 1, 2.7); S(t['despega'], 'bum', .9); S(2.72, 'whoosh', .8, .5)
    for j in range(3):
        S(t['todo'] + .12 + j * .17, 'check', .7)
    S(t['perfecto'], 'sello', .9)
    # p02: 37 s, se rompe, no fue un ataque, el número no cabe
    S(t['pero'], 'golpe', .8); S(t['m37'], 'sello', 1); S(t['m37'], 'bum', .6)
    S(t['rompe'] - .4, 'riser', .8, .4); S(t['rompe'], 'explosion', 1); S(t['rompe'] + .12, 'escombros', .8, 1.0)
    S(t['no1'] - .32, 'whoosh', .8, .38); S(t['ataque'], 'tachon', 1); S(t['fue2'] - .33, 'whoosh', .8, .38)
    S(t['cabia'] - .4, 'riser', .8, .38); S(t['cabia'] - .02, 'explosion', .8); S(t['cabia'] + .12, 'sello', .9)
    # p03: la maleta heredada
    S(t['codigo'], 'golpe', .7); S(t['version'] - .25, 'whoosh', .6, .3); S(t['version'] + .05, 'golpe', .6)
    S(t['probado'] - .3, 'riser', .6, .3); S(t['probado'], 'sello', 1)
    for j in range(3):
        S(t['funcionaba'] - .45 + j * .22, 'check', .6)
    S(t['funcionaba'], 'sello', .7)
    # p04: la flecha que se sale y el número que rebasa lo esperado
    S(t['pero2'], 'golpe', .8); S(t['rapido'], 'whoosh', .9, .6); S(t['horizontal'], 'sello', .8)
    S(t['que2'] + .3, 'golpe', .7); S(t['que2'] + .32, 'papel', .6); S(t['por'] - .42, 'whoosh', .8, .4)
    S(t['numero2'], 'riser', .6, t['grande'] - .28 - t['numero2']); S(t['grande'] - .28, 'sello', .9)
    S(t['grande'] + .5, 'golpe', .9); S(t['grande'] + .55, 'escombros', .5, .5)
    # p05: el bloque de 64 bits contra la casilla de 16
    S(t['quiso'] + .28, 'golpe', .7); S(t['meter'] + .4, 'metal', .8); S(t['grande2'], 'metal', .8)
    S(t['espacio'], 'metal', .8); S(t['pequeno'] - .3, 'riser', .7, .3); S(t['pequeno'], 'bum', .9); S(t['pequeno'] + .02, 'metal', 1)
    # p06: garrafón en un vaso; el sistema de guía se apaga
    g1 = t['garrafon'] + .8
    S(t['garrafon'], 'whoosh', .4, .8); S(g1 - .05, 'agua', .9, t['desborda'] + .9 - g1); S(t['desborda'], 'gota', .8); S(t['desborda'] + .3, 'gota', .7)
    S(t['sistema'] - .52, 'whoosh', .8, .42); S(t['sistema'], 'zumbido', .5, t['detuvo'] - t['sistema'])
    S(t['detuvo'] - .35, 'riser', .7, .35); S(t['detuvo'], 'apagon', 1); S(t['detuvo'] + .03, 'golpe', .7)
    # p07: la segunda computadora, PUES NO, mismo código
    S(t['segunda'] - .1, 'whoosh', .6, .3); S(t['segunda'] + .2, 'enciende', .7); S(t['fallaba'], 'tachon', .8)
    S(t['pues'] - .4, 'riser', .8, .4); S(t['pues'], 'golpe', .9); S(t['no2'], 'bum', 1); S(t['tenia'] + .25, 'golpe', .5)
    S(t['detuvo2'], 'apagon', 1); S(t['igual'], 'sello', 1)
    # p08: mensaje de error leído como datos de vuelo; gira y se autodestruye
    S(t['peor'] - .15, 'golpe', .9); S(t['peor'] - .15, 'bum', .8); S(t['mando'], 'hoja', .9)
    S(t['mando'] + .5, 'whoosh', .6, .8); S(t['error'] + .12, 'whoosh', .8, .42); S(t['error'] + .55, 'cohete', .4, t['giro'] - t['error'] - .55)
    S(t['datos'], 'sello', .8); S(t['giro'] - .3, 'riser', .7, .3); S(t['giro'], 'whoosh', 1, .5)
    S(t['autod'], 'explosion', 1); S(t['autod'] + .12, 'escombros', .9, 1.3)
    # p09: 1996 y los 370 millones que arden
    S(t['y1996'] - .4, 'riser', .7, .4); S(t['y1996'], 'bum', .9); S(t['y1996'], 'sello', 1); S(t['primer2'] - .6, 'cohete', .6, .7)
    S(t['perdida'] - .52, 'whoosh', .8, .42); S(t['perdida'], 'fuego', .6, 4.3)
    for j in range(3):
        S(t['perdida'] + .2 + j * 1.1, 'billete', .7)
    S(t['m370'] - .4, 'riser', .7, .4); S(t['m370'], 'bum', 1); S(t['m370'] + .5, 'sello', 1); S(t['millones'], 'sello', .8)
    # p10: 4 de 7 con escudo; las otras sin proteger; la carga de la computadora
    S(t['duele'] - .2, 'golpe', .9); S(t['protegido'], 'metal', .7); S(t['protegido'] + .3, 'metal', .7)
    S(t['cuatro'], 'sello', 1); S(t['siete'], 'bum', .8); S(t['siete'], 'sello', 1); S(t['dejaron'] - .52, 'whoosh', .8, .42)
    S(t['dejaron'] + .25, 'golpe', .7); S(t['sin'], 'sello', .9); S(t['proteger'], 'tachon', .9)
    S(t['cargar'], 'zumbido', .5, t['compu2'] - t['cargar']); S(t['compu2'], 'alarma', .5, .8)
    # p11: la lección y el bucle al estallido
    S(t['asi'], 'sello', .9); S(t['reutilizas'] + .05, 'golpe', .6); S(t['quepan'], 'sello', .9)
    S(t['elcod'] - .32, 'whoosh', .8, .42); S(t['elcod'], 'golpe', .6); S(t['mismo'], 'sello', .8)
    S(t['mismo'] + .4, 'pop', .6); S(t['no3'] - .3, 'riser', .7, .3); S(t['no3'], 'bum', 1); S(t['no3'] + .02, 'golpe', .8)
    S(88.2, 'cohete', .9, 1.1); S(89.25, 'whoosh', .8, .4); S(89.67, 'explosion', 1); S(89.75, 'escombros', .7, .45)


if __name__ == '__main__':
    sonido()
    ovs = V.escribe(PAGINAS, FIN, ocultar=[(T['pues'] - .05, T['esa'] - .03), (T['VOZ'] + .05, FIN + 1)])
    if len(sys.argv) < 2:
        json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(V.C['OUT'], 'efectos.json'), 'w'), indent=0)
    print(f'FIN {FIN} · {len(SFX)} efectos')
