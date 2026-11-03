"""El Readme #04 · Skills (habilidades para tu agente de código) — edición «Escritorio» (LogOS, SO retro inventado).
Una página «hecha por IA» (degradado morado, botón con cohete) abre y cierra el video; el skill es una carpeta con SKILL.md (y a veces
scripts/); al abrir sesión el agente solo lee nombre + descripción (lo demás queda «sin leer»); los cuatro skills del autor se abren uno
por uno; ojo con instalar skills ajenos (instalador que mete 15, dos skills que se contradicen); ⌘S para cerrar.
Capas: mesa (opaca, todo el video) → una pieza transparente por sección → barra de menú arriba con la sección actual.
Tiempos = readme/04/voz/voz-editada.wav (128.96 s) + 0.64 s de cola.
Uso: python3 ejemplos/readme-04-escritorio.py [ids…]   (SOLO_HTML=1 para revisar; si no, captura en lote)
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import escritorio as E
from escritorio import ventana, teclea, grande, dialogo, progreso, N, icono, cursor, ap, sprite

HERE = os.path.dirname(os.path.abspath(__file__))
CAP = os.path.join(HERE, '..', 'capturar.ts')
OUT = os.path.abspath(os.environ.get('SALIDA', os.path.expanduser('~/Documents/Videos/readme/04/escritorio')))
REL = os.environ.get('REL', 'readme/04/escritorio')
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 129.6
PIEZAS = []
X, W = 40, 1000
VD, RJ, AZ = '#14a046', '#d8262a', '#0a1f8f'

IC = {'readme': (155, 1755), 'skills': (385, 1755), 'term': (615, 1755), 'pap': (845, 1755)}

CSS = """
.aip{height:400px;background:linear-gradient(135deg,#8b5cf6,#3b82f6 55%,#ec4899);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;
  font-family:'IBM Plex Sans';color:#fff;text-align:center;-webkit-font-smoothing:antialiased}
.aip h1{font-size:50px;font-weight:700;line-height:1.1}.aip .bb{padding:14px 34px;border-radius:999px;background:rgba(255,255,255,.28);font-size:30px;font-weight:600}
.aip .cs{display:flex;gap:16px}.aip .cs i{width:150px;height:70px;border-radius:18px;background:rgba(255,255,255,.2)}
.lim{height:400px;background:#f4f1ea;color:#111;font-family:'IBM Plex Sans';padding:44px 40px;-webkit-font-smoothing:antialiased}
.lim h1{font-size:50px;font-weight:700;line-height:1.05;letter-spacing:-.02em}.lim p{font-size:26px;margin:14px 0 26px;color:#444}
.lim .bb{display:inline-block;padding:14px 30px;background:#111;color:#fff;font-size:28px;font-weight:600}
.fila{display:flex;align-items:center;gap:18px;padding:6px 8px}
.sinleer{background:repeating-linear-gradient(135deg,#dcdcdc 0 14px,#c9c9c9 14px 28px);color:#9a9a9a}
.desl{width:120px;height:120px;background:#0a1f8f;box-shadow:6px 6px 0 #0a0a0a;animation:desl .8s cubic-bezier(.16,1,.3,1) var(--d) forwards}
@keyframes desl{to{transform:translateX(700px)}}
.sello{display:inline-block;padding:6px 18px;border:6px solid #d8262a;color:#d8262a;font-family:'Jersey 15';font-weight:700;font-size:64px;transform:rotate(-8deg);background:rgba(255,255,255,.85)}
.bd{display:inline-block;padding:4px 14px;font-family:'Jersey 15';font-weight:700;font-size:40px;color:#fff;background:#14a046;box-shadow:4px 4px 0 #0a0a0a}
"""

AIPAGE = '<div class="aip"><div class="cs"><i></i><i></i><i></i></div><h1>✨ Bienvenido al futuro<br>de tu negocio</h1><span class="bb">Empezar 🚀</span></div>'
LIMPIA = '<div class="lim"><h1>Recetas para<br>toda la semana</h1><p>Planea, compra y cocina sin pensarlo.</p><span class="bb">Ver el menú</span></div>'


def mini(spr, label, color='#0a0a0a', size=64, w=150, fs=24):
    return (f'<div style="display:inline-block;width:{w}px;text-align:center;vertical-align:top;font-size:{fs}px;font-weight:600;color:{color};word-break:break-all">'
            f'{sprite(spr, size, "margin:0 auto 6px")}<span>{label}</span></div>')


def apila(items, A, h, extra=''):
    """Contenidos que se reemplazan en el mismo lugar: [(html, entra, sale|None)]."""
    return (f'<div style="position:relative;height:{h}px;{extra}">'
            + ''.join(ap(html, A, a, sale=b, extra='position:absolute;left:0;top:0;right:0') for html, a, b in items) + '</div>')


def titulo(lineas_items, A, t, sale, h=230, size=100, nombre='notas.txt', y=110, desde=None):
    cu = apila([(grande(ln, A, a, size=size), a, b) for ln, a, b in lineas_items], A, h)
    return ventana(X, y, W, f'Bloc de notas — {nombre}', cu, A, t, sale=sale, desde=desde or IC['readme'])


def term(x, y, w, lineas, A, t, sale, titulo_='Terminal', size=44, desde=None, h=None):
    cu = ''.join(f'<div>{teclea(tx, A, a, dt)}</div>' for tx, a, dt in lineas) + '<span class="car"></span>'
    return ventana(x, y, w, titulo_, f'<div style="font-size:{size}px">{cu}</div>', A, t, sale=sale, cu='negro', icono='compu', desde=desde or IC['term'], h=h)


def sac(html, A, t, z=45):
    return f'<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:{z};pointer-events:none;animation:sac .4s steps(6) {A(t)} both">{html}</div>'


def vt(txt, size=44, color='#0a0a0a', extra=''):
    return f'<div class="vt" style="font-size:{size}px;color:{color};{extra}">{txt}</div>'


def nav(x, y, w, pagina, A, t, sale, archivo='mi-pagina.html', desde=None):
    return ventana(x, y, w, f'Navegador — {archivo}', pagina, A, t, sale=sale, icono='mundo', cu='gris', desde=desde or (540, 700))


def seccion(pid, start, end, body, css=''):
    end = end + E.COLA if end < FIN else end
    PIEZAS.append((pid, start, end, E.page(CSS + css, body, round(end - start, 2), S0=start, transparente=True)))


E.SPR['papelera'] = ["   kkkkkkkkkk   ", "  kggggggggggk  ", " kkkkkkkkkkkkkk ", "  kgsgsgsgsgsk  ", "  kgsgsgsgsgsk  ", "  kgsgsgsgsgsk  ",
                     "  kgsgsgsgsgsk  ", "  kgsgsgsgsgsk  ", "  kgsgsgsgsgsk  ", "  kgsgsgsgsgsk  ", "  kgsgsgsgsgsk  ", "  kgsgsgsgsgsk  ",
                     "   kkkkkkkkkk   ", "                ", "                ", "                "]

# ───────────────────────── mesa: escritorio LogOS (todo el video, opaca)
A = E.at(0)
MESA = (f'<div style="position:absolute;left:0;right:0;top:760px;text-align:center;font-weight:700;font-size:150px;color:rgba(255,255,255,.07);letter-spacing:.05em">LogOS</div>'
        f'<div class="vt" style="position:absolute;left:0;right:0;top:930px;text-align:center;font-size:46px;color:rgba(255,255,255,.12)">README.md · #04 · Skills</div>'
        + icono(60, 1700, 'archivo', 'README.md', A, 0) + icono(290, 1700, 'carpeta', 'skills/', A, 0) + icono(520, 1700, 'compu', 'Terminal', A, 0)
        + icono(750, 1700, 'papelera', 'Papelera', A, 0))
MESA_CSS = '.mesa{background-image:radial-gradient(rgba(0,0,0,.18) 1.2px,transparent 1.4px),linear-gradient(rgba(255,255,255,.035) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.035) 2px,transparent 2px);background-size:6px 6px,96px 96px,96px 96px}'
PIEZAS.append(('mesa', 0.0, FIN, E.page(MESA_CSS, MESA, FIN, S0=0.0, mesa='', menu=False)))

# ───────────────────────── 0:00 · gancho: ¿tu página se ve hecha por IA? → Claude Code u otro agente → conoce las skills
S = 0.0; A = E.at(S); NX = 9.95
b = (titulo([(['¿Tu página se', 've *hecha por IA*?'], .1, 4.95), (['Conoce las', '_skills_'], 5.0, None)], A, .05, NX, nombre='gancho.txt')
     + nav(X, 470, W, AIPAGE, A, .7, 4.95)
     + sac(dialogo(X, 1010, W, 'alerta', 'Esta página <b>se ve hecha por IA</b>.', A, 2.35, sale=4.95, titulo='Advertencia'), A, 2.35)
     + ventana(X, 470, W, 'Agentes', mini('robot', 'Claude Code', size=120, w=460, fs=34)
               + ap(mini('robot', 'otro agente', size=120, w=460, fs=34), A, 6.95, extra='display:inline-block'), A, 5.85, sale=NX, cu='gris', icono='robot', desde=IC['term'])
     + ventana(X, 900, W, 'skills/', ''.join(ap(mini('carpeta', '', size=110, w=300), A, 8.5 + i * .12, extra='display:inline-block') for i in range(3)),
               A, 8.2, sale=NX, icono='carpeta', cu='gris', desde=IC['skills'])
     + cursor([(.9, 900, 1500), (3.4, 540, 820, True), (4.6, 900, 1500)], fin=5.0))
seccion('s0-gancho', S, NX, b)

# ───────────────────────── 0:10 · un skill = una carpeta con un archivo de instrucciones · a veces trae scripts
S = 9.95; A = E.at(S); NX = 16.5
FILAS = (ap(f'<div class="fila">{sprite("archivo", 64)}<span class="vt" style="font-size:56px">SKILL.md</span>'
            + ap(vt('← instrucciones', 40, AZ), A, 12.9, extra='margin-left:auto') + '</div>', A, 12.1)
         + ap(f'<div class="fila">{sprite("carpeta", 64)}<span class="vt" style="font-size:56px">scripts/</span>'
              + ap(vt('← sus propios scripts', 40, VD), A, 15.0, extra='margin-left:auto') + '</div>', A, 14.55)
         + ap(f'<div class="fila" style="padding-left:90px">{sprite("archivo", 48)}<span class="vt" style="font-size:46px">revisar.py</span></div>', A, 14.95))
b = (titulo([(['Un skill =', '_una carpeta_'], 10.0, 13.8), (['A veces trae', '*scripts*'], 13.85, None)], A, 9.98, NX, nombre='skill.txt', desde=(540, 200))
     + ventana(X, 470, W, 'mi-skill/', f'<div style="background:#fff;padding:8px;box-shadow:inset 3px 3px 0 #828282;min-height:250px">{FILAS}</div>',
               A, 10.45, sale=NX, icono='carpeta', cu='gris', desde=IC['skills'])
     + ventana(X, 900, W, 'Bloc de notas — SKILL.md', ''.join(f'<div class="vt" style="font-size:50px">{teclea(t_, A, a, .45)}</div>'
                                                             for t_, a in [('# Instrucciones', 12.65), ('1. Haz esto así…', 13.0), ('2. Nunca hagas esto…', 13.35)]),
               A, 12.5, sale=NX, icono='archivo', desde=(300, 560)))
seccion('s1-carpeta', S, NX, b)

# ───────────────────────── 0:16 · lo importante: no lo lee completo · al abrir sesión solo nombre + descripción · casi no gasta tokens
#                               · si tu pedido encaja con la descripción, lo abre y lo sigue · o a mano con /nombre
S = 16.5; A = E.at(S); NX = 37.25
MD = (f'<div class="vt" style="font-size:44px;line-height:1.12">'
      + ''.join(f'<div>{t_}</div>' for t_ in ('---', '<span class="sl" style="--s:' + A(23.6) + '">name: diseño-web</span>',
                                             '<span class="sl" style="--s:' + A(24.3) + '">description: reglas para que tus</span>',
                                             '<span class="sl" style="--s:' + A(24.5) + '">páginas no se vean hechas por IA</span>', '---'))
      + '<div style="position:relative">' + ''.join(f'<div>{t_}</div>' for t_ in ('# Instrucciones', '1. Nada de degradados…', '2. Botones con…', '3. Revisa el contraste…', '4. …'))
      + ap(f'<div class="sinleer" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">'
           f'<span class="vt" style="font-size:64px;color:{RJ};background:#fff;padding:0 16px;box-shadow:4px 4px 0 #0a0a0a">sin leer ✕</span></div>', A, 19.6, sale=31.6)
      + '</div></div>')
b = (titulo([(['Lo', '*importante*'], 16.55, 18.4), (['No lo lee', '*completo*'], 18.45, 21.75), (['Solo nombre y', '_descripción_'], 21.8, 25.8),
             (['Casi no gasta', '_tokens_'], 25.85, 28.4), (['¿Encaja?', '_La abre_'], 28.45, 33.6), (['O a mano:', '_/su-nombre_'], 33.65, None)], A, 16.52, NX, nombre='importante.txt')
     + sac(dialogo(X, 470, W, 'alerta', 'Y aquí viene <b>lo importante</b>.', A, 16.9, sale=18.4, titulo='Advertencia'), A, 16.9)
     + ventana(X, 470, W, 'Bloc de notas — diseño-web/SKILL.md', MD, A, 18.5, sale=28.4, icono='archivo', desde=IC['skills'])
     + ventana(X, 1270, W, 'Nueva sesión', vt('tokens usados', 40) + progreso([(0, 0), (25.95, 6, .6)], color=VD)
               + ap(vt('casi nada ✓', 54, VD, 'margin-top:8px'), A, 26.7), A, 25.7, sale=28.4, icono='reloj', cu='gris', desde=IC['term'])
     + term(X, 470, W, [('&gt; hazme una página que', 28.55, .7), ('  no se vea hecha por IA', 29.2, .6), ('› ¿encaja con diseño-web? ✓', 30.3, .6),
                        ('› abriendo SKILL.md…', 31.25, .5), ('› siguiendo las reglas ✓', 32.35, .5)], A, 28.45, sale=33.6)
     + ventana(X, 900, W, 'Leyendo — diseño-web/SKILL.md', progreso([(0, 0), (31.3, 100, .9)]) + ap(vt('leído completo ✓', 46, VD, 'margin-top:10px'), A, 32.25),
               A, 31.2, sale=33.6, icono='archivo', cu='gris', desde=(540, 1000))
     + term(X, 470, W, [('&gt; ', 33.7, .2), ('/diseño-web', 35.65, .5), ('› skill cargada ✓', 36.45, .45)], A, 33.65, sale=NX)
     + cursor([(16.6, 900, 1500), (17.2, 520, 860, True), (18.0, 900, 1500)], fin=18.4))
b = b.replace('<div>' + teclea('&gt; ', A, 33.7, .2) + '</div><div>' + teclea('/diseño-web', A, 35.65, .5) + '</div>',
              '<div>' + teclea('&gt; ', A, 33.7, .2) + teclea('/diseño-web', A, 35.65, .5) + '</div>')
seccion('s2-carga', S, NX, b)

# ───────────────────────── 0:37 · yo instalé cuatro (Mac + homelab): ojos para Claude · reglas contra lo hecho por IA · cuándo animar · la de Vercel
S = 37.25; A = E.at(S); NX = 63.9
SK = [('playwright-cli', 42.1), ('impeccable', 47.35), ('emil-design-eng', 53.75), ('web-design-guidelines', 58.25)]
CARP = ''.join(ap(mini('carpeta', f'<span class="sl" style="--s:{A(t_)}">{n}</span>', size=80, w=228, fs=27), A, 37.9 + i * .15, extra='display:inline-block')
               for i, (n, t_) in enumerate(SK))
b = (titulo([(['Yo instalé', '*cuatro*'], 37.3, 42.05), (['Le da', '_ojos_'], 42.1, 47.3), (['Reglas contra', 'lo *hecho por IA*'], 47.35, 53.7),
             (['Cuándo', '_animar_'], 53.75, 58.2), (['La de', '*Vercel*'], 58.25, None)], A, 37.28, NX, nombre='mis-skills.txt')
     + ventana(X, 470, W, f'skills/ — {N([(0, 0), (38.0, 4, .6)])} elementos', CARP, A, 37.7, sale=NX, icono='carpeta', cu='gris', desde=IC['skills'])
     + ventana(X, 860, W, 'Equipos', ap(mini('compu', 'Mac', size=120, w=460, fs=34), A, 39.1, extra='display:inline-block')
               + ap(mini('servidor', 'homelab', size=120, w=460, fs=34), A, 40.0, extra='display:inline-block'), A, 38.8, sale=42.05, icono='compu', cu='gris', desde=(540, 960))
     # ojos: abre la página y le da clics
     + nav(X, 860, W, AIPAGE, A, 43.5, 47.3, desde=(270, 600))
     + ap(f'<div style="position:absolute;left:{X}px;top:1380px;width:{W}px;text-align:center"><span class="bd">clic ✓</span></div>', A, 46.15, sale=47.3)
     # reglas contra lo hecho por IA: el degradado chafa queda prohibido
     + ventana(X, 860, W, 'impeccable — reglas', f'<div style="position:relative">{AIPAGE}'
               + ap('<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center"><span class="sello">DEGRADADO CHAFA ✕</span></div>', A, 51.85)
               + '</div>', A, 47.5, sale=53.7, icono='alerta', cu='gris', desde=(500, 600))
     # cuándo animar: un movimiento suave, «más fino»
     + ventana(X, 860, W, 'emil-design-eng — animar', f'<div style="background:#fff;padding:30px 20px;box-shadow:inset 3px 3px 0 #828282">'
               f'<div class="desl" style="--d:{A(55.15)}"></div></div>' + ap(vt('se siente más fino ✓', 54, VD, 'margin-top:14px'), A, 57.1),
               A, 53.9, sale=58.2, icono='reloj', cu='gris', desde=(730, 600))
     # Vercel: contraste y botones
     + ventana(X, 860, W, 'web-design-guidelines — revisión', '<div style="display:flex;gap:30px;align-items:center">'
               f'<div style="width:300px;height:220px;background:#f4f1ea;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;box-shadow:inset 3px 3px 0 #828282">'
               f'<span class="ps" style="font-size:44px;font-weight:700;color:#111">Aa</span><span class="ps" style="padding:10px 24px;background:#111;color:#fff;font-size:26px;font-weight:600">Botón</span></div>'
               f'<div>{ap(vt("contraste ✓", 64, VD), A, 61.4)}{ap(vt("botones ✓", 64, VD), A, 62.3)}</div></div>',
               A, 58.5, sale=NX, icono='lupa', cu='gris', desde=(960, 600))
     + cursor([(43.6, 900, 1500), (44.7, 540, 1170), (45.95, 540, 1190, True), (46.3, 540, 1190, True), (47.0, 900, 1500)], fin=47.3))
seccion('s3-mis-cuatro', S, NX, b)

# ───────────────────────── 1:04 · dónde: carpeta de tu usuario (todas las sesiones) · o dentro de un proyecto · son por máquina · sesión nueva
S = 63.9; A = E.at(S); NX = 81.2
SES = lambda t0, n=3: ''.join(ap(mini('compu', f'sesión {i + 1}<br><b style="color:{VD}">✓</b>', size=90, w=300, fs=30), A, t0 + i * .3, extra='display:inline-block') for i in range(n))
UBI = apila([(vt(teclea('~/.claude/skills/', A, 65.4, .6), 64, AZ) + f'<div style="margin-top:20px">{SES(67.6)}</div>', 64.5, 70.35),
             (vt(teclea('mi-proyecto/.claude/skills/', A, 71.4, .7), 56, AZ)
              + f'<div style="margin-top:20px">{ap(mini("carpeta", "mi-proyecto", size=90, w=300, fs=30), A, 72.3, extra="display:inline-block")}'
              + ap(vt('solo aquí ✓', 54, VD, 'display:inline-block;vertical-align:middle;margin-left:20px'), A, 75.6, extra='display:inline-block') + '</div>', 70.4, None)], A, 300)
b = (titulo([(['¿Dónde se', '*instala*?'], 63.95, 70.35), (['O dentro de', 'un _proyecto_'], 70.4, 76.2), (['Son por', '*máquina*'], 76.25, 78.45),
             (['Abre una', '_sesión nueva_'], 78.5, None)], A, 63.92, NX, nombre='instalar.txt')
     + ventana(X, 470, W, 'Ubicación', UBI, A, 64.5, sale=76.2, icono='carpeta', cu='gris', desde=IC['skills'])
     + ventana(X, 470, W, 'Equipos', ap(mini('compu', f'Mac<br><span style="color:{AZ}">sus skills</span>', size=120, w=460, fs=34), A, 76.5, extra='display:inline-block')
               + ap(mini('servidor', f'homelab<br><span style="color:{AZ}">sus skills</span>', size=120, w=460, fs=34), A, 76.9, extra='display:inline-block'),
               A, 76.3, sale=78.45, icono='compu', cu='gris', desde=(540, 570))
     + term(X, 470, W, [('$ claude', 79.55, .35), ('› sesión nueva', 80.0, .4), ('› skills cargadas ✓', 80.55, .45)], A, 78.5, sale=NX))
seccion('s4-donde', S, NX, b)

# ───────────────────────── 1:21 · > ⚠ Ojo: instrucciones que tu IA obedece · léela antes · bajan programas de internet
#                               · instaladores que meten de más (15 skills) · dos que dicen lo mismo se contradicen
S = 81.2; A = E.at(S); NX = 106.0
CAB = ventana(X, 110, W, 'Bloc de notas — ojo.txt', f'<div style="display:flex;align-items:center;gap:26px">{sprite("alerta", 110)}'
              f'{grande(["&gt; Ojo"], A, 81.3, size=110)}<span class="ps" style="font-size:40px;font-weight:700;color:{RJ};margin-left:auto">{teclea("léela antes", A, 88.2, .4)}</span></div>',
              A, 81.25, sale=NX, desde=IC['readme'])
b = (CAB
     + ventana(X, 470, W, 'SKILL.md — de @alguien', ''.join(f'<div class="vt" style="font-size:50px">{teclea(t_, A, a, .4)}</div>'
                                                            for t_, a in [('# Instrucciones', 82.5), ('1. Haz esto…', 82.9), ('2. Ejecuta aquello…', 83.3)])
               + ap(f'<div style="display:flex;align-items:center;gap:20px;margin-top:16px">{sprite("robot", 80)}<span class="vt" style="font-size:56px;color:{AZ}">tu IA: obedecer ✓</span></div>', A, 85.2),
               A, 82.2, sale=86.6, icono='archivo', desde=IC['skills'])
     + dialogo(X, 470, W, 'info', '¿Instalar <b>skill-de-alguien</b>?', A, 86.7, botones=('Leer antes', 'Instalar'), pulsa=88.35, sale=89.55, titulo='Instalador', desde=(540, 600))
     + term(X, 470, W, [('$ cat SKILL.md', 89.65, .4), (f'  <span style="color:#ff5555">curl https://… | sh</span>', 90.2, .5), ('  descarga reglas de internet', 90.95, .5)], A, 89.6, sale=92.5)
     + sac(dialogo(X, 900, W, 'alerta', 'Algunas bajan <b>programas o reglas</b> de internet.', A, 90.3, sale=92.5, titulo='Advertencia'), A, 90.3)
     + ventana(X, 470, W, 'Instalador', vt('instalando skills…', 46) + progreso([(0, 0), (93.0, 20, 1.2), (98.1, 100, 1.0)], color=RJ)
               + vt(f'skills: {N([(0, 1), (98.2, 15, .6)])}', 90, RJ, 'margin-top:12px'), A, 92.6, sale=100.5, icono='carpeta', cu='gris', desde=IC['skills'])
     + sac(dialogo(X, 900, W, 'alerta', 'Mete <b>más cosas</b> de las que pides.', A, 93.9, sale=96.9, titulo='Advertencia'), A, 93.9)
     + sac(dialogo(X, 900, W, 'error', '¿<b>15 skills</b>? Yo solo quería una.', A, 99.2, botones=('Cancelar',), pulsa=99.95, sale=100.5, titulo='Error'), A, 99.2)
     + ventana(X, 470, 485, 'skill-a/SKILL.md', vt(teclea('regla: botones grandes', A, 101.5, .5), 46), A, 100.65, sale=NX, icono='archivo', desde=(280, 570))
     + ventana(555, 470, 485, 'skill-b/SKILL.md', vt(teclea('regla: botones chicos', A, 102.0, .5), 46), A, 101.15, sale=NX, icono='archivo', desde=(800, 570))
     + sac(dialogo(X, 800, W, 'error', 'Dicen lo mismo y <b>se contradicen</b>.', A, 103.3, sale=NX, titulo='Error'), A, 103.3)
     + cursor([(86.9, 900, 1500), (88.2, 350, 810, True), (89.2, 900, 1500), (99.5, 900, 1500), (99.9, 540, 1240, True), (100.4, 900, 1500)], fin=100.5))
seccion('s5-ojo', S, NX, b)

# ───────────────────────── 1:46 · no siempre se activan solas: depende de qué tan bien encaje tu pedido · si te importa, pídesela
S = 106.0; A = E.at(S); NX = 118.3
ENC = (vt(teclea('&gt; haz una página', A, 110.6, .5), 48) + progreso([(0, 0), (111.2, 18, .6)], color=RJ)
       + ap(vt('no se activó ✕', 46, RJ, 'margin:6px 0 22px'), A, 111.9)
       + ap(vt(teclea('&gt; diseña la página con buenas reglas', A, 112.5, .7), 48) + progreso([(0, 0), (113.3, 90, .6)], color=VD)
            + ap(vt('se activó ✓', 46, VD, 'margin-top:6px'), A, 113.95), A, 112.45))
b = (titulo([(['No siempre se', '*activan solas*'], 106.05, 110.2), (['Depende de', 'tu _pedido_'], 110.25, 114.35), (['Pídesela', '_directo_'], 114.4, None)],
            A, 106.02, NX, nombre='activar.txt')
     + ventana(X, 470, W, '¿Encaja con la descripción?', ENC, A, 108.0, sale=114.35, icono='lupa', cu='gris', desde=IC['skills'])
     + term(X, 470, W, [('&gt; usa la skill diseño-web', 115.2, .6), ('  para esta página', 115.8, .4), ('› abriendo diseño-web ✓', 116.6, .5)], A, 114.4, sale=NX))
seccion('s6-activar', S, NX, b)

# ───────────────────────── 1:58 · tu IA puede diseñar mejor si le das las reglas · ¿qué te choca de sus páginas? + resumen para guardar
S = 118.3; A = E.at(S); NX = 126.3
LISTA = ''.join(f'<div class="vt" style="font-size:50px">{teclea(t_, A, t0, .35)}</div>'
                for t_, t0 in [('1. Skill = carpeta + SKILL.md', 123.3), ('2. Solo lee nombre y descripción', 123.6), ('3. Léela antes de instalar', 123.9),
                               ('4. ¿Te importa? Pídesela', 124.2)])
b = (titulo([(['Tu IA puede', '_diseñar mejor_'], 118.35, 120.55), (['Dale las', '*reglas*'], 120.6, None)], A, 118.32, 122.85, nombre='tu-turno.txt')
     + ventana(X, 470, 485, 'sin reglas', AIPAGE.replace('400px', '360px'), A, 118.8, sale=122.85, icono='mundo', cu='gris', desde=(280, 570))
     + ventana(555, 470, 485, 'con reglas ✓', LIMPIA, A, 121.2, sale=122.85, icono='mundo', cu='gris', desde=(800, 570))
     + ventana(X, 110, W, 'Pregunta', f'<div style="display:flex;gap:24px;align-items:flex-start">{sprite("info", 100)}'
               f'{grande(["¿Qué te choca", "de las páginas", "de tu *IA*?"], A, 122.95, size=80)}</div>', A, 122.9, sale=NX, cu='gris', desde=IC['readme'])
     + ventana(X, 640, W, 'README.md', LISTA, A, 123.1, sale=NX, icono='archivo', desde=IC['readme'])
     + ap('<div class="ps" style="position:absolute;left:120px;top:1100px;font-size:56px;font-weight:700;color:#fff;text-shadow:4px 4px 0 #000">cuéntame en los comentarios ↓</div>',
          A, 124.6, sale=NX))
seccion('s7-turno', S, NX, b)

# ───────────────────────── 2:06 · cierre: «nos vemos cuando toque actualizar el README» (⌘S)
S = 126.3; A = E.at(S)
b = (ventana(X, 110, W, 'README.md', grande(['Nos vemos cuando', 'toque *actualizar*', 'el README'], A, 126.35, size=90), A, 126.33, icono='archivo', desde=IC['readme'])
     + dialogo(110, 560, 860, 'info', '¿Guardar los cambios en <b>README.md</b>?', A, 127.4, botones=('Guardar', 'No'), pulsa=128.2, sale=128.35, titulo='⌘S', desde=(540, 660))
     + ventana(110, 560, 860, 'Guardando…', '<div class="vt" style="font-size:44px;margin-bottom:10px">README.md</div>' + progreso([(0, 0), (128.35, 100, .3)]),
               A, 128.35, sale=128.75, cu='gris')
     + dialogo(110, 560, 860, 'info', '<b>✓ guardado</b>', A, 128.75, titulo='LogOS')
     + cursor([(127.5, 900, 1500), (128.2, 385, 770, True), (129.2, 800, 1300)]))
seccion('s8-cierre', S, FIN, b)

# ───────────────────────── barra de menú (todo el video, transparente, encima)
SECC = [(0.0, '# Skills'), (9.95, '## ¿Qué es?'), (16.5, '## Cómo las lee'), (37.25, '## Mis cuatro'), (63.9, '## Dónde van'),
        (81.2, '&gt; ⚠ Ojo'), (106.0, '## No siempre'), (118.3, '## Tu turno'), (126.3, '✓ guardado')]
A = E.at(0)
SECS = ''.join(ap(f'<span>{n}</span>', A, t, sale=SECC[i + 1][0] if i + 1 < len(SECC) else None, extra='position:absolute;right:24px;top:0;height:64px;display:flex;align-items:center')
               for i, (t, n) in enumerate(SECC))
BARRA = (f'<div class="barra"><span class="lg">{sprite("compu", 40)}LogOS</span><span style="font-weight:500">README.md · #04</span>'
         f'<span class="vt" style="margin-left:auto;font-size:40px;position:relative;width:560px;height:64px;color:#0a1f8f">{SECS}</span></div>')
PIEZAS.append(('barra', 0.0, FIN, E.page('', BARRA, FIN, S0=0.0, transparente=True)))
PRE = 'rme4-'

if __name__ == '__main__':
    solo = set(sys.argv[1:])
    lote = []
    for pid, a, b_, html in PIEZAS:
        if solo and pid not in solo:
            continue
        path = f'{WORK}/{pid}.html'
        open(path, 'w').write(html)
        lote.append({'html': path, 'dur': round(b_ - a, 2), 'out': f'{OUT}/{PRE}{pid}.webm'})
    if os.environ.get('SOLO_HTML'):
        print('\n'.join(f"html {p['html']} {p['dur']}" for p in lote))
    else:
        lj = f'{WORK}/lote.json'
        json.dump(lote, open(lj, 'w'), indent=1)
        subprocess.run(['node', CAP, '--lote', lj])
    if not solo:
        ovs = [{'file': f'{REL}/{PRE}{pid}.webm', 'html': f'{REL}/_html/{pid}.html', 'start': a, 'end': round(min(b_, FIN), 2), 'trimIn': 0, 'scale': 1,
                'position': 'center'} for pid, a, b_, _ in PIEZAS]
        json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=2, ensure_ascii=False)
        print('overlays.json')
