"""Estilo «Edificio»: cine nocturno en 3D para temas serios (serie Debug), hermano de «Madrugada» con más detalle y escala.
Un edificio de departamentos de noche en corte (sección arquitectónica, en metros): 5 × 6 cuartos con el frente abierto,
casi todos con un dev despierto frente a su monitor (siluetas sobrias, poses distintas), azotea con un espectacular, calle
con faroles y la ciudad alrededor. El cuarto del narrador (piso 4, al centro) está modelado a detalle: escritorio con
cajonera, monitor con el chat de la IA, teclado, lámpara encendida, reloj de pared, tazas que se acumulan con vapor,
libros, plantas, cama, cortinas que se mecen, cables y polvo. Materiales PBR con entorno, sombras suaves, bloom sutil,
profundidad de campo, grano y viñeta. Encima van las mismas placas tipográficas de madrugada.py (Inter Tight + Plex Mono).

Continuidad: mundo y cámara dependen del tiempo GLOBAL (segundos del video final) y de ESC; cada página construye todo y
renderiza solo su tramo, así el corte entre páginas es invisible y la transición es el movimiento de cámara.

    page(S0, dur, capas, esc)   → HTML opaco 1080×1920 (contrato __seek / __listo de capturar.ts)
    placa, et, linea, N, puntos, pin, mov, tarjeta_final, subtitulos → los de madrugada.py (mismo sistema de placas)
ESC (metros, mundo; el cuarto del narrador tiene el piso en y 13.6 y el frente abierto en z 0, escritorio en x −0.35):
    cam = [[t, [px,py,pz], [tx,ty,tz], fov, foco, apertura, dur]], chat = [[t, 'yo'|'ia', texto]], vel, codigo,
    tazas = [[t, x, z]] (coordenadas del escritorio de Madrugada), hora = llaves de minutos desde medianoche,
    cabeza / recl = llaves 0–1 (cansancio / recargado sin teclear), amanecer = llaves 0–1, apaga = segundo en que se apaga
    el monitor del narrador, apagado = [t0, t1] (los demás cuartos se apagan escalonados), marcos = [t0, ritmo, t1, t2, t3]
    (marco ámbar en los 16 cuartos del estudio: se encienden uno por uno de t0 a t1 y vuelven de t2 a t3), ciudad = llaves de brillo de las ventanas, espect = segundo en que se
    apaga el espectacular.
    Claves v2 (opcionales; sin ellas todo queda igual): vivo (brazos articulados que teclean con el chat, mira = llaves de giro
    de cabeza, sorbos = [[t, dur]] + sorboTaza = [x, z]), vacios = [[t, cuarto]] (ese vecino se levanta y se va; silla vacía),
    apagadoPisos (el apagado va piso por piso), lampOn, rayos = [t…], espTxt = [[t, etiqueta, l1, l2, cuerpo]] (anuncios del
    espectacular), marcosN, chatIA / chatPx (la IA contesta con texto; letra del monitor), postits / postitsCaen (pared del cuarto).
Zonas: texto principal x 60–1000 / y 280–1300; subtítulos y 1340–1520; libre abajo (y > 1600) y el borde derecho.
Costo: más pesado que Madrugada (sombras 2048 + bloom + bokeh); medir con foto.ts antes de capturar.
"""
import json, os
import madrugada as M
from madrugada import placa, et, linea, N, puntos, pin, mov, tarjeta_final, subtitulos, FRIO, AMBAR, HUESO  # noqa: F401

AQUI = os.path.dirname(os.path.abspath(__file__))
THREE = M.THREE
RUNTIME = open(os.path.join(AQUI, 'edificio.js')).read()
PR = 1


def page(S0, dur, capas, esc, marca=('DEBUG', '#01'), pr=PR):
    mc = f'<div class="marca">{marca[0]} <i>{marca[1]}</i></div>' if marca else ''
    cfg = json.dumps(dict(S0=S0, PR=pr, ESC=esc), ensure_ascii=False)
    tres = (f'<script>window.EDI={cfg};window.__c3=new Promise(r=>window.__c3ok=r);</script>'
            f'<script type="importmap">{{"imports":{{"three":"{THREE}/build/three.module.js","three/addons/":"{THREE}/examples/jsm/"}}}}</script>'
            f'<script type="module">{RUNTIME}</script>')
    fonts = M.FONTS.replace('&display', '&family=Caveat:wght@700&display') if esc.get('postits') else M.FONTS   # Caveat solo para los post-its
    return (f'<!doctype html><html><head><meta charset="utf-8">{fonts}<style>{M.CSS}</style>{tres}</head><body>'
            f'<div id="c3"></div>{mc}{"".join(capas)}<script>const S0={S0};{M.JS}</script></body></html>')
