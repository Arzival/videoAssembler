"""Estilo «Lluvia»: cine nocturno realista en 3D para temas serios (serie Debug). Hermano de «Madrugada» con más detalle:
un estudio de programador frente a un ventanal enorme mientras llueve. El vidrio es un shader (gotas quietas y regueros
que escurren, refracción invertida de la ciudad, vaho donde se escribe con el dedo) y además refleja el cuarto; la luz de
la ciudad entra con la sombra de la lluvia proyectada sobre la pared y el escritorio. Luces prácticas: monitor ultrawide
curvo (frío) y lámpara de arquitecto (cálida). Materiales PBR, sombras suaves, profundidad de campo, bloom, grano.
Encima, las mismas placas sobrias de madrugada.py (máscara que sube, sin desvanecidos).

Continuidad: mundo y cámara dependen del tiempo GLOBAL (segundos del video final) y de ESC; cada página construye el
cuarto completo y renderiza su tramo, así el corte entre páginas es invisible (la transición es la cámara).

    page(S0, dur, capas, esc)   → HTML opaco 1080×1920 (contrato __seek / __listo de capturar.ts)
    placa, et, linea, N, puntos, pin, mov, tarjeta_final → de madrugada.py (mismas firmas)
    subtitulos(G, dur)          → capa transparente de subtítulos de documental
ESC: cam = [[t, [px,py,pz], [tx,ty,tz], fov, foco, apertura, dur]], chat = [[t, 'yo'|'ia', texto]], vel, codigo,
tazas = [[t, x, z]], hora (minutos desde medianoche), cabeza (0–1), amanecer (0–1), lluvia (0–1), empanado (0–1),
vaho = [[t, dur, texto, x, y, alto]] (metros sobre el vidrio: x −1.3…2.3, y .35…2.7), postits = [[t, texto, x, y, z, giro,
color]], apaga = segundo en que se apagan monitor y lámpara.
Escena (metros): ventanal en z = −1.6; escritorio centrado en x .2, superficie y .74, z −1.42…−.65; monitor en z −1.2;
teclado (.16, −.78); dev sentado en (.2, −.1) mirando al vidrio; reloj (.8, −1.1); lámpara a la izquierda (−.6, −1.24).
Zonas: texto principal x 60–1000 / y 280–1300; subtítulos y 1340–1520; libre abajo (y > 1600) y el borde derecho.
"""
import json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import madrugada as M
from madrugada import placa, et, linea, N, puntos, pin, mov, tarjeta_final, subtitulos, FRIO, AMBAR, HUESO  # noqa: F401

THREE = M.THREE
RUNTIME = open(os.path.join(AQUI, 'lluvia.js')).read()
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;500;600&family=IBM+Plex+Mono:wght@500;600'
         '&family=Caveat:wght@600;700&display=block" rel="stylesheet">')
PR = 1


def page(S0, dur, capas, esc, marca=('DEBUG', '#01'), pr=PR):
    mc = f'<div class="marca">{marca[0]} <i>{marca[1]}</i></div>' if marca else ''
    cfg = json.dumps(dict(S0=S0, PR=pr, ESC=esc), ensure_ascii=False)
    tres = (f'<script>window.LLU={cfg};window.__c3=new Promise(r=>window.__c3ok=r);</script>'
            f'<script type="importmap">{{"imports":{{"three":"{THREE}/build/three.module.js","three/addons/":"{THREE}/examples/jsm/"}}}}</script>'
            f'<script type="module">{RUNTIME}</script>')
    return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{M.CSS}</style>{tres}</head><body>'
            f'<div id="c3"></div>{mc}{"".join(capas)}<script>const S0={S0};{M.JS}</script></body></html>')
