"""El Readme #09 · Claude Code en la app vs. en la terminal (y las tres formas de usar IA) — «Escritorio · Zoom» (escritorio_zoom.py).
Mismo guion y mismos tiempos que readme-09-glifos-zoom.py (voz: readme/09/voz/voz-editada.wav, 89.39 s + cola), con la plantilla
aprobada del #08 (readme-08-escritorio-zoom.py): cada sección es UNA página opaca con cámara y, al final, una zambullida a un detalle
del escritorio que resulta ser el escritorio siguiente: el cursor de la terminal, la pestañita de chatgpt.com, la tecla V de pegar,
el ojo rojo del robot de la app, el commit de Git, el centro del reloj, el botón Aceptar, el ícono de README.md en el explorador, la
pantalla del ícono Terminal y la hoja del ícono README.md.
Uso: python3 ejemplos/readme-09-escritorio-zoom.py   (escribe rme09ez-*.html, lista.json, overlays.json y efectos.json en
     readme/09/escritorio-zoom; FOTOS=0 reutiliza las fotos de empalme que ya existan)
Los cortes van en décimas (34.45 → 34.4, 47.75 → 47.7, 58.75 → 58.7, 64.65 → 64.6, 72.18 → 72.2, 80.83 → 80.8): todos antes de la
primera palabra de la sección.
En pantalla «claude.ai» (la transcripción oye «cloudcode.ai») y «la app y la terminal» (el audio dice «la aplicación en la terminal»).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import escritorio as E
import escritorio_zoom as Z
from escritorio import grande, progreso, N, ap
from escritorio_vivo import sprite, on, tw, jv, solido, reloj
from escritorio_zoom import rotulo, adhesiva

OUT = os.path.expanduser('~/Documents/Videos/readme/09/escritorio-zoom')
REL = 'readme/09/escritorio-zoom'
FIN = 90.2
X, W = 40, 1000
VD, RJ, AZ, MO, AM = '#14a046', '#d8262a', '#0a1f8f', '#7a2fbf', '#c48a00'
TX, TV, TR, TA, TY = '#e8e8e8', '#33ff66', '#ff5555', '#7fb0ff', '#ffd400'   # sobre terminal negra
TEAL, NOCHE = '#0e7c7b', '#101a3a'
IY = 1540                                                                       # fila de íconos
M = Z.Mundo({'readme': (35, IY, 'archivo', 'README.md'), 'web': (240, IY, 'mundo', 'Navegador'), 'app': (445, IY, 'robot', 'App IA'),
             'term': (650, IY, 'compu', 'Terminal'), 'server': (855, IY, 'servidor', 'servidor')}, cursor0=(540, 1700))
M.clk = [(0, 21 * 60 + 40)]
SFX = M.Z
MIGAS = [(0.0, '# App vs. terminal'), (7.6, '## 3 formas'), (15.0, '## 1. La web'), (26.7, '## 2 y 3. App y terminal'), (34.4, '## Mismo agente'),
         (47.7, '## Automatizar'), (58.7, '## Revisar cambios'), (64.6, '## Ojo'), (72.2, '## ¿Cuál uso?'), (80.8, '## Automatización'), (85.7, '## Cierre')]

CSS = """
.sello{display:inline-block;padding:6px 18px;border:6px solid #d8262a;color:#d8262a;font-family:'Jersey 15';font-weight:700;font-size:120px;line-height:1;background:rgba(255,255,255,.94);white-space:nowrap;box-shadow:8px 8px 0 rgba(0,0,0,.55)}
.chk{display:flex;align-items:center;gap:22px;margin:8px 0;padding:6px 12px}
.chk>i{display:block;width:64px;height:64px;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #dfdfdf,inset 6px 6px 0 #0a0a0a;flex:none;position:relative}
.chk>i b{position:absolute;left:8px;top:-16px;font-size:78px;color:#14a046}
.chk.hl{background:#0a1f8f}.chk.hl .vt{color:#fff!important}
.cfg div{font-family:VT323;font-size:var(--cf,54px);line-height:1.12;white-space:pre;padding:0 10px}
.cfg div.hl{background:#0a1f8f;color:#fff!important}
.cfg div.ok{background:#c9f5d4}.cfg div.ko{background:#ffd3d3}
.tabs{display:flex;gap:8px;align-items:flex-end;height:78px;border-bottom:4px solid #0a0a0a}
.tab{display:flex;align-items:center;gap:12px;height:70px;padding:0 20px;background:#dfdfdf;box-shadow:inset 3px 3px 0 #fff,inset -3px 0 0 #828282;font-family:VT323;font-size:48px;line-height:1;white-space:nowrap}
.tab.hl{background:#fff;height:78px}
.fav{display:inline-block;width:27px;height:48px;background:#0a0a0a;flex:none}
.url{margin-top:14px;display:flex;align-items:center;gap:16px;height:76px;padding:0 18px;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #dfdfdf;font-family:VT323;font-size:54px;line-height:1}
.url span{position:absolute}
.key{position:relative;display:inline-flex;align-items:flex-start;justify-content:flex-start;padding:12px 18px;height:150px;min-width:150px;background:#dfdfdf;
  box-shadow:inset -6px -10px 0 #828282,inset 6px 6px 0 #fff,10px 10px 0 rgba(0,0,0,.6);font-family:'Jersey 15';font-size:84px;line-height:1;color:#0a0a0a}
.col{flex:1;text-align:center;padding:14px 10px}
.col.hl{background:#0a1f8f}.col.hl .vt{color:#fff!important}
.frow.hl{background:#0a1f8f}.frow.hl .vt{color:#fff!important}
.ok2{color:#14a046}.ko2{color:#d8262a}
.mod{display:inline-block;min-width:64px;padding:4px 12px;background:#c48a00;color:#fff;font-family:'Jersey 15';font-size:52px;line-height:1;text-align:center;box-shadow:4px 4px 0 #0a0a0a}
.lnk{position:absolute;font-size:120px;line-height:1;color:#ffd400;text-shadow:8px 8px 0 #0a0a0a}
.cmp .chk{margin:2px 0;padding:4px 12px}
.rot.xl .big{text-shadow:28px 28px 0 #0a0a0a}
"""

V = Z.Video(OUT, REL, 'rme09ez-', FIN, M, tab='README.md · #09', migas=MIGAS, agua=('LogOS', 'README.md · #09 · App vs. terminal'), css=CSS)


def teclea(txt, A, t, dt=None):
    n = max(3, len(E._txt(txt)))
    dt = dt or min(1.2, .03 * n + .15)
    SFX(t, 'teclas', dt)
    return E.teclea(txt, A, t, dt)


def vt(txt, size=44, color='#0a0a0a', extra=''):
    return f'<div class="vt" style="font-size:{round(size * 1.3)}px;line-height:1.08;color:{color};{extra}">{txt}</div>'


def dialogo(x, y, w, ic, texto, A, t, sale=None, son=True, **kw):
    if son:
        SFX(t, 'error' if ic == 'error' else 'aviso')
    if kw.get('pulsa'):
        SFX(kw['pulsa'], 'clic')
    return E.dialogo(x, y, w, ic, texto, A, t, sale=sale, **kw).replace('font-size:36px', 'font-size:44px')


def bloc(s, items, t, nombre, y=96, size=120, h=370, x=X, w=W):
    """Bloc de notas con el titular de la sección (texto que se teclea y se reemplaza)."""
    A = s.A
    cu = '<div style="position:relative;height:100%">' + ''.join(ap(grande(ln, A, a, size=size), A, a, sale=b, extra='position:absolute;left:0;top:0;right:0') for ln, a, b in items) + '</div>'
    for ln, a, _ in items:
        SFX(a, 'teclas', .5)
    return s.win(x, y, w, h, f'Bloc de notas — {nombre}', cu, icono='archivo', app='readme').abre(t, son='clic')


def sello(txt, A, t, sale, x, y, size=100, color=RJ, rot=-8):
    SFX(t, 'golpe')
    return ap(f'<span class="sello" style="font-size:{size}px;border-color:{color};color:{color};transform:rotate({rot}deg)">{txt}</span>', A, t, sale=sale,
              extra=f'position:absolute;left:{x}px;top:{y}px;z-index:80')


def cod(lineas, px=None):
    """Archivo de texto: [(texto, color, intervalos on)]."""
    st = f' style="--cf:{px}px"' if px else ''
    return f'<div class="cfg"{st}>' + ''.join(f'<div style="color:{c}"{on(*hl) if hl else ""}>{t}</div>' for t, c, hl in lineas) + '</div>'


def apunta(t, x, y, clic=0, dur=.4, forma='f'):
    """El cursor llega con la punta en (x, y): se usa justo abajo a la derecha del portal, para señalarlo sin taparlo."""
    M.ir(t, x, y, forma, clic, dur)
    for i in range(clic):
        SFX(t + i * .2, 'clic')


def chk(txt, t, size=50, hl=None, extra=''):
    """Renglón de checklist que aparece en t y se palomea en t + .3."""
    SFX(t, 'pop'); SFX(t + .3, 'palomita')
    return ap(f'<div class="chk"{on((hl, None, "hl")) if hl else ""}><i>{jv("<b>✓</b>", t + .3, tag="span")}</i>{vt(txt, size)}{extra}</div>', s.A, t)


# ───────────────────────── 0:00 · ¿Usas Claude Code en la aplicación o en la terminal? Porque ya casi da igual, y esto es a propósito  →  portal: el cursor de la terminal
s = V.sec('s0-gancho', 0.0, 7.6, NOCHE, 'estrellas'); A = s.A
s.mas(rotulo(s, 44, 92, [(['¿Usas', '*Claude Code*?'], .14, 3.98), (['Ya casi', '*da igual*'], 4.01, 5.5), (['Y esto es a', '_propósito_'], 5.51, None)], size=170))
APP0 = (f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%">{sprite("robot", 240)}'
        f'{vt("aplicación", 54, AZ, "margin-top:12px")}</div>')
s.win(X, 470, 490, 520, 'App de escritorio', APP0, icono='robot', cu='gris', app='app').abre(1.65, clic=True)
CAR0 = jv(s.portal(27, 'vertical-align:-6px;margin-left:10px;outline:0'), 3.6, tag='span')
TER0 = (vt(teclea('$ claude', A, 3.3, .35) + CAR0, 56, TX) + ap(vt('terminal', 54, TY, 'margin-top:18px'), A, 3.03))
s.win(550, 470, 490, 520, 'Terminal', TER0, icono='compu', cu='negro', app='term').abre(3.03, clic=True)
SFX(1.65, 'pop'); SFX(3.03, 'pop')
CMP = (f'<div style="display:flex;flex-direction:column;justify-content:center;gap:26px;height:100%">'
       f'<div style="display:flex;align-items:center;gap:24px">{vt("app", 50, "#0a0a0a", "width:250px")}<div style="flex:1">{progreso([(0, 0), (4.3, 96, .6)], color=AZ)}</div></div>'
       f'<div style="display:flex;align-items:center;gap:24px">{vt("terminal", 50, "#0a0a0a", "width:250px")}<div style="flex:1">{progreso([(0, 0), (4.3, 96, .6)], color=VD)}</div></div></div>')
s.win(X, 1030, W, 360, 'Comparar', CMP, icono='lupa', cu='gris').abre(4.2, desde=(540, 1100))
SFX(4.3, 'sube', .6)
s.mas(sello('≈ IGUAL', A, 4.89, None, 330, 1200, size=120, color=VD, rot=-6))
s.mas(sello('A PROPÓSITO', A, 6.11, None, 150, 1400, size=100, color=AZ, rot=4))
apunta(6.6, 857, 636, 0, .5)
s.cam(1.65, 540, 0, 1.045, .6).cam(4.2, 540, 960, 1.0, .5).cam(4.89, 540, 1040, 1.045, .5).cam(6.3, 540, 0, 1.07, .4)
s.zambulle()

# ───────────────────────── 0:08 · Hay tres formas de usar la IA. La primera, su página web: claude.ai o chatgpt.com  →  portal: la pestañita de chatgpt.com
s = V.sec('s1-tres', 7.6, 15.0, '#3b2a78', 'diagonal'); A = s.A
s.mas(rotulo(s, 44, 92, [(['Hay *3* formas', 'de usar la _IA_'], 7.64, 9.42), (['*1.* Su página', '_web_'], 9.45, None)], size=150))
FORMAS = ''.join(ap(f'<div class="chk"{on((11.23, None, "hl")) if i == 0 else ""}><i>{jv("<b>✓</b>", 11.4, tag="span") if i == 0 else ""}</i>'
                    f'{vt(f"{i + 1}. " + (jv("página web", 11.23, tag="span") if i == 0 else "…"), 56)}</div>', A, t0)
                 for i, t0 in enumerate((8.03, 8.2, 8.37)))
for t_ in (8.03, 8.2, 8.37):
    SFX(t_, 'pop')
SFX(11.23, 'pop'); SFX(11.4, 'palomita')
s.win(X, 430, W, 400, 'README.md — formas de usar la IA', FORMAS, icono='archivo', app='readme').abre(7.9, desde='readme')
FAV2 = s.portal(27, 'outline:0')
NAV = (f'<div class="tabs">{jv("<div class=tab><i class=fav></i>claude.ai</div>", 12.18)}'
       f'{jv(f"<div class=tab{on((13.27, None, chr(104) + chr(108)))}>{FAV2}chatgpt.com</div>", 13.27)}</div>'
       f'<div class="url" style="position:relative">{sprite("candado", 48)}<span style="left:84px">{jv(teclea("claude.ai", A, 12.18, .3), 12.18, 13.27, tag="span")}'
       f'{jv(teclea("chatgpt.com", A, 13.27, .35), 13.27, tag="span")}</span></div>'
       f'<div style="display:flex;align-items:center;gap:36px;margin-top:30px">{sprite("mundo", 200)}<div>{vt("su página", 56)}{vt("web", 80, AZ)}</div></div>')
s.win(X, 870, W, 600, 'Navegador', NAV, icono='mundo', cu='gris', app='web').abre(11.4, clic=True)
apunta(14.0, 375, 1023, 1, .5)
s.cam(7.9, 540, 0, 1.045, .6).cam(11.4, 540, 1040, 1.045, .6).cam(13.27, 540, 1100, 1.07, .5)
s.zambulle()

# ───────────────────────── 0:15 · sirve para platicar, escribir o analizar un archivo · es la única distinta: no ve tu computadora · tienes que subir o pegar  →  portal: la tecla V
s = V.sec('s2-web', 15.0, 26.7, '#0b5c6b', 'rejilla'); A = s.A
s.mas(rotulo(s, 44, 92, [(['Platicar,', '*escribir*…'], 15.03, 16.8), (['…o analizar', 'un _archivo_'], 16.83, 18.5), (['Pero es la', 'única *distinta*'], 18.54, 21.15),
                         (['*No ve* tu', 'computadora'], 21.19, 24.04), (['Tienes que', '*subir* o _pegar_'], 24.08, None)], size=140))
USOS = ''.join(ap(f'<div style="display:flex;align-items:center;gap:26px;margin:14px 0">{sprite(sp, 96)}{vt(n, 62)}{jv(vt("✓", 76, VD), t0 + .25)}</div>', A, t0)
               for sp, n, t0 in (('info', 'platicar', 15.57), ('redim', 'escribir', 16.27), ('archivo', 'analizar un archivo', 17.6)))
USOS = (f'<div class="tabs"><div class="tab hl"><i class="fav"></i>claude.ai</div></div><div style="margin-top:24px">{USOS}</div>'
        f'<div class="url" style="margin-top:28px;color:#828282">Escribe un mensaje…</div>')
for t_ in (15.57, 16.27, 17.6):
    SFX(t_, 'pop'); SFX(t_ + .25, 'palomita')
s.win(X, 420, W, 640, 'claude.ai — Navegador', USOS, icono='mundo', cu='gris', app='web').abre(15.2, desde='web')
s.mas(sello('DISTINTA', A, 20.03, None, 540, 520, size=110, rot=-7))
PC = (f'<div style="position:relative;display:flex;align-items:center;gap:40px;height:100%">{sprite("compu", 240)}'
      f'<div style="display:flex;gap:20px">{sprite("carpeta", 120)}{sprite("archivo", 120)}{sprite("carpeta", 120)}</div>'
      + jv(f'<div style="position:absolute;left:-10px;top:50%;margin-top:-130px">{sprite("no", 260)}</div>', 21.55) + '</div>'
      + jv(vt('no la ve ✗', 60, RJ, 'text-align:right;margin-top:-70px'), 21.55))
pc = s.win(X, 1000, W, 470, 'Tu computadora', PC, icono='compu', cu='gris', app='term').abre(21.19, desde='term')
SFX(21.55, 'error')
pc.cierra(24.4, son='cierra')
KEYS = (f'<div style="display:flex;align-items:center;gap:40px;height:100%"><div style="flex:1">{sprite("archivo", 120)}{vt("subiendo…", 50, "#0a0a0a", "margin:10px 0")}'
        f'{progreso([(0, 0), (24.76, 100, .9)], color=AZ)}</div>'
        + jv(f'<div style="display:flex;align-items:center;gap:22px"><span class="key">Ctrl</span>{vt("+", 70)}'
             f'<span class="key" style="min-width:150px">V{s.portal(36, "position:absolute;left:80px;top:60px")}</span></div>', 25.73) + '</div>')
s.win(X, 1000, W, 470, 'Subir o pegar', KEYS, icono='archivo', cu='gris').abre(24.5, desde=(540, 1100))
SFX(24.76, 'sube', .9); SFX(25.73, 'clic'); SFX(25.85, 'clic')
apunta(25.95, 984, 1321, 0, .4)
s.cam(15.2, 540, 0, 1.045, .6).cam(21.19, 540, 1920, 1.045, .6).cam(24.5, 540, 1920, 1.07, .6)
s.zambulle()

# ───────────────────────── 0:27 · también la aplicación de escritorio · y ya también la terminal, con Claude Code, Codex o Gemini CLI  →  portal: el ojo rojo del robot (App IA)
s = V.sec('s3-app', 26.7, 34.4, '#6b1d2a', 'tramado'); A = s.A
s.mas(rotulo(s, 44, 92, [(['*2.* La app de', '_escritorio_'], 26.75, 29.4), (['*3.* La', '_terminal_'], 29.43, None)], size=150))
APP = (f'<div style="display:flex;height:100%"><div style="width:250px;background:#dfdfdf;box-shadow:inset -3px 0 0 #828282;padding:14px">'
       f'{vt("chats", 44, "#555")}{vt("proyectos", 44, "#555")}{vt("ajustes", 44, "#555")}</div>'
       f'<div style="flex:1;display:flex;align-items:center;justify-content:center;gap:30px">{sprite("robot", 200)}<div>{vt("aplicación", 62, AZ)}{vt("de escritorio", 50)}</div></div></div>')
s.win(X, 420, W, 420, 'App de escritorio', APP, icono='robot', cu='gris', app='app').abre(27.98, clic=True)
SFX(27.98, 'pop')
CLI = [('$ claude', 'Claude Code', 31.32), ('$ codex', 'Codex', 32.47), ('$ gemini', 'Gemini CLI', 33.13)]
TER = ''.join(ap(f'<div style="display:flex;align-items:center;gap:30px;margin:14px 0">{vt(c, 60, TX, "width:420px")}{vt("▶ " + n, 60, TY)}</div>', A, t0) for c, n, t0 in CLI)
for c, n, t0 in CLI:
    SFX(t0, 'teclas', .3); SFX(t0 + .2, 'clic')
s.win(X, 880, W, 440, 'Terminal', TER, icono='compu', cu='negro', app='term').abre(30.35, clic=True)
s.en_icono['app'] = jv(s.portal(9, 'position:absolute;left:32px;top:36px;outline:0;padding:0'), 33.3, tag='span')
apunta(33.3, 520, 1595, 2, .45); M.sel['app'].append((33.3, 34.5))
s.cam(27.98, 540, 0, 1.045, .6).cam(30.35, 540, 1040, 1.045, .6).cam(33.2, 540, 960, 1.0, .4)
s.zambulle()

# ───────────────────────── 0:34 · las empresas las están emparejando · las dos usan el mismo agente por dentro: leen, cambian, corren comandos, Git · se programa igual  →  portal: el commit de Git
s = V.sec('s4-agente', 34.4, 47.7, '#1f3f73', 'circuito'); A = s.A
s.mas(rotulo(s, 44, 92, [(['Las están', '*emparejando*'], 34.49, 37.28), (['El *mismo*', '_agente_'], 37.33, 45.3), (['Se programa', '*igual*'], 45.35, None)], size=150))
s.win(X, 420, 470, 330, 'App', f'<div style="display:flex;align-items:center;justify-content:center;gap:20px;height:100%">{sprite("robot", 150)}{vt("app", 60, AZ)}</div>',
      icono='robot', cu='gris', app='app').abre(34.7, desde='app')
s.win(570, 420, 470, 330, 'Terminal', vt('$ claude', 58, TX) + vt('terminal', 54, TY, 'margin-top:20px'), icono='compu', cu='negro', app='term').abre(35.0, desde='term')
s.mas(jv('<div class="lnk" style="left:488px;top:520px">⇆</div>', 35.69, extra='position:absolute;left:0;top:0;z-index:60'))
SFX(35.69, 'golpe')
AG = (f'<div style="display:flex;align-items:center;gap:40px;height:100%">{solido("icosa", AM, 210, 72, .9)}<div>{vt("el mismo agente", 64, AZ)}{vt("por dentro", 54)}</div></div>')
s.win(X, 785, W, 300, 'Agente', AG, icono='chip', cu='gris').abre(38.28, desde=(540, 760))
SFX(38.28, 'bum', g=.8)
GIT = jv(s.portal(27, 'margin-left:24px;outline:4px solid #14a046;outline-offset:6px'), 44.2, tag='span')
PUEDE = (chk('leen tus archivos', 39.94) + chk('los van cambiando', 41.07) + chk('corren comandos', 42.56)
         + chk('pueden ocupar Git', 43.92, extra=GIT))
s.win(X, 1110, W, 420, 'Lo que hace el agente', f'<div class="cmp">{PUEDE}</div>', icono='chip', cu='gris').abre(39.7, desde=(540, 1100))
s.mas(sello('IGUAL', A, 46.96, None, 720, 1000, size=110, color=VD, rot=-6))
apunta(46.7, 681, 1510, 1, .45)
s.cam(34.7, 540, 0, 1.045, .6).cam(38.28, 540, 960, 1.0, .5).cam(39.7, 540, 1040, 1.045, .6).cam(45.35, 540, 960, 1.0, .5)
s.zambulle()

# ───────────────────────── 0:48 · la única diferencia: la terminal se puede automatizar · un script · sola, a cierta hora o en un servidor sin pantallas  →  portal: el centro del reloj
s = V.sec('s5-auto', 47.7, 58.7, '#2b2b36', 'tramado'); A = s.A
s.mas(rotulo(s, 44, 92, [(['La única', '*diferencia*'], 47.8, 50.25), (['La terminal se', 'puede _automatizar_'], 50.29, None)], size=124))
FILA = lambda a, b, c, sz=52: (f'<div style="display:flex;align-items:center;padding:6px 14px"><div style="width:440px">{a}</div>'
                                f'<div style="flex:1;text-align:center">{b}</div><div style="flex:1;text-align:center">{c}</div></div>')
TAB = (FILA('', vt('app', 54, AZ), vt('terminal', 54, AZ))
       + ap(FILA(vt('mismo agente', 54), vt('✓', 66, VD), vt('✓', 66, VD)), A, 49.2)
       + ap(f'<div{on((51.39, None, "hl"))} class="frow">' + FILA(vt('automatizar', 54), vt('✗', 66, RJ), vt('✓', 66, VD)) + '</div>', A, 51.39))
s.win(X, 400, W, 390, 'Diferencias', TAB, icono='lupa', cu='gris').abre(48.92, desde=(540, 600))
SFX(49.2, 'palomita'); SFX(51.39, 'metal')
SCR = cod([('#!/bin/bash', '#777', None), ('claude -p "…"', '#0a0a0a', [(53.55, None, 'hl')])], 62)
s.win(X, 810, W, 280, 'script.sh — Editor', SCR, icono='archivo', app='term').abre(53.1, desde='term')
SFX(53.55, 'teclas', .4)
RJ_ = f'<div style="position:relative;width:200px;height:200px;margin:0 auto">{reloj([(0, 8.0), (55.11, 11.0, .8)], 200)}{s.portal(18, "position:absolute;left:91px;top:84px;outline:0")}</div>'
COMO = (f'<div style="display:flex;justify-content:space-around;align-items:flex-start;height:100%">'
        + jv(f'<div style="text-align:center">{solido("cubo", AZ, 180, 72, 1.6)}{vt("sola", 54)}</div>', 54.67)
        + jv(f'<div style="text-align:center">{RJ_}{vt("a cierta hora", 50)}</div>', 55.11)
        + jv(f'<div style="text-align:center"><div style="position:relative;width:180px;height:180px;margin:0 auto">{sprite("servidor", 180)}'
             + jv(f'<div style="position:absolute;right:-30px;bottom:-10px">{sprite("no", 110)}</div>', 57.2) + f'</div>{vt("servidor", 50)}'
             + jv(vt('sin pantallas', 46, RJ), 57.2) + '</div>', 56.32) + '</div>')
s.win(X, 1110, W, 410, 'Cómo corre', COMO, icono='reloj', cu='gris', app='server').abre(54.3, desde='server')
SFX(54.67, 'pop'); SFX(55.11, 'sube', .8); SFX(56.32, 'golpe'); SFX(57.2, 'error')
apunta(57.95, 486, 1320, 0, .45)
s.cam(48.92, 540, 0, 1.045, .6).cam(51.39, 540, 0, 1.07, .5).cam(53.1, 540, 960, 1.0, .5).cam(54.3, 540, 1040, 1.045, .6)
s.zambulle()

# ───────────────────────── 0:59 · la aplicación, en cambio, es más cómoda para revisar los cambios: lo ves con botones y con ventanas  →  portal: el botón Aceptar
s = V.sec('s6-revisar', 58.7, 64.6, TEAL, 'rejilla'); A = s.A
s.mas(rotulo(s, 44, 92, [(['La *app* es', 'más _cómoda_'], 58.78, 61.0), (['…para revisar', 'los *cambios*'], 61.01, None)], size=150))
DIF = cod([('  function total(items) {', '#0a0a0a', None), ('-   return 0', '#a01010', [(61.18, None, 'ko')]), ('+   return suma(items)', '#0a6a2a', [(61.42, None, 'ok')]),
           ('  }', '#0a0a0a', None)], 56)
BTN = (f'<div style="display:flex;gap:30px;margin-top:22px">'
       + jv(f'<span class="btn def" style="font-size:52px;min-width:320px;position:relative;padding-left:90px;background:#9be3ae">'
            f'{s.portal(36, "position:absolute;left:26px;top:8px")}Aceptar</span>', 62.82, tag='span')
       + jv('<span class="btn" style="font-size:52px;min-width:300px">Rechazar</span>', 62.98, tag='span') + '</div>')
s.win(X, 430, W, 600, 'App — cambios', DIF + BTN, icono='robot', app='app').abre(58.9, clic=True)
for t_ in (61.18, 61.42, 61.66):
    SFX(t_, 'blip')
SFX(62.82, 'pop'); SFX(62.98, 'pop')
VP = (f'<div style="display:flex;align-items:center;gap:30px;height:100%">{sprite("carpeta", 160)}<div>'
      f'<div style="display:flex;align-items:center;gap:18px">{vt("app.js", 54)}<span class="mod">M</span></div>'
      f'<div style="display:flex;align-items:center;gap:18px;margin-top:10px">{vt("README.md", 54)}<span class="mod">M</span></div></div></div>')
s.win(140, 1070, 900, 380, 'Vista previa', VP, icono='carpeta', cu='gris').abre(63.63, desde=(540, 1250))
SFX(63.63, 'papel')
apunta(63.95, 138, 875, 0, .4)
s.cam(58.9, 540, 0, 1.045, .6).cam(61.18, 540, 0, 1.07, .5).cam(63.3, 540, 960, 1.0, .3)
s.zambulle()

# ───────────────────────── 1:05 · Pero ojo: la app y la terminal sí tocan tus archivos de verdad; revisa lo que cambió antes de aceptarlo  →  portal: el ícono de README.md en el explorador
s = V.sec('s7-ojo', 64.6, 72.2, '#5a1a30', 'diagonal'); A = s.A
bloc(s, [(['*Ojo*'], 64.83, 65.35), (['La app y la', '_terminal_'], 65.38, 66.6), (['*Sí tocan*', 'tus archivos'], 66.63, 68.8), (['_Revisa_ lo', 'que cambió'], 68.83, 70.3),
         (['…antes de', '*aceptarlo*'], 70.32, None)], 64.65, 'ojo.txt', size=124, h=370, y=92)
s.mas(f'<div class="jv" style="position:absolute;left:340px;top:560px;z-index:50"{on(*[(64.83 + i * .4, 64.83 + i * .4 + .26, "vis") for i in range(2)])}>{sprite("alerta", 400)}</div>')
SFX(64.83, 'aviso'); SFX(64.83, 'chicharra', .4)
ARCH = [('app.js', 66.83), ('datos.json', 67.0), ('README.md', 67.19)]
PTR = jv(s.portal(18, 'position:absolute;left:17px;top:18px;outline:0'), 71.3, tag='span')
FIL = ''.join(f'<div style="display:flex;align-items:center;gap:22px;margin:8px 0"><div style="position:relative;width:64px;height:64px">{sprite("archivo", 64)}'
              f'{PTR if n == "README.md" else ""}</div>{vt(n, 56, "#0a0a0a", "flex:1")}{jv("<span class=mod>M</span>", t0, tag="span")}</div>' for n, t0 in ARCH)
s.win(X, 500, W, 400, 'proyecto/ — Archivos', FIL, icono='carpeta', app='term').abre(66.11, desde='term')
for _, t0 in ARCH:
    SFX(t0, 'marca')
s.mas(sello('DE VERDAD', A, 67.88, None, 520, 780, size=100, rot=-6))
REV = (f'<div style="display:flex;align-items:center;gap:36px;height:100%">{sprite("lupa", 170)}<div>{vt("revisa lo que", 54)}{vt("cambió", 70, AZ)}</div>'
       + jv(vt('✓', 120, VD, 'margin-left:auto'), 69.92) + '</div>')
s.win(X, 935, W, 290, 'Revisar cambios', REV, icono='lupa', cu='gris').abre(69.11, desde=(540, 1080))
SFX(69.11, 'papel'); SFX(69.92, 'palomita')
s.mas(dialogo(110, 1245, 860, 'info', '¿Aceptar los cambios?', A, 70.76, botones=('Aceptar', 'Revisar'), titulo='App IA', desde=(540, 1380)))
apunta(71.3, 111, 839, 0, .5)
s.cam(64.65, 540, 0, 1.045, .5).cam(66.11, 540, 0, 1.07, .6).cam(69.11, 540, 1040, 1.045, .6).cam(70.9, 540, 960, 1.0, .4)
s.zambulle()

# ───────────────────────── 1:12 · para platicar o escribir, la web · para programar, la que más te funcione · en mi caso, la terminal  →  portal: la pantalla del ícono Terminal
s = V.sec('s8-cual', 72.2, 80.8, '#16357a', 'rejilla'); A = s.A
s.mas(rotulo(s, 44, 92, [(['Platicar o', 'escribir: *web*'], 72.22, 75.3), (['Programar: la', 'que te _funcione_'], 75.35, 78.86), (['En mi caso:', 'la *terminal*'], 78.89, None)], size=124))
WEB = (f'<div style="display:flex;align-items:center;gap:40px;height:100%">{sprite("mundo", 180)}<div>'
       + ap(vt('platicar ✓', 60), A, 72.36) + ap(vt('escribir ✓', 60), A, 72.82) + '</div></div>')
s.win(X, 390, W, 330, 'Navegador', WEB, icono='mundo', cu='gris', app='web').abre(72.36, desde='web')
SFX(72.36, 'pop'); SFX(72.82, 'pop')
s.mas(sello('MEJOR OPCIÓN', A, 74.23, None, 560, 450, size=80, color=VD, rot=-6))
PROG = (f'<div style="display:flex;gap:20px;height:100%">'
        f'<div class="col">{sprite("robot", 200, "margin:0 auto")}{vt("app", 60)}{jv(vt("✓ funciona", 54, VD), 78.04)}</div>'
        f'<div class="col"{on((79.71, None, "hl"))}>{sprite("compu", 200, "margin:0 auto")}{vt("terminal", 60)}{jv(vt("✓ funciona", 54, VD), 78.04)}</div></div>')
s.win(X, 760, W, 500, 'Para programar', PROG, icono='chip', cu='gris').abre(75.93, desde=(540, 950))
SFX(75.93, 'pop'); SFX(78.04, 'palomita'); SFX(78.2, 'palomita')
s.mas(sello('EN MI CASO', A, 79.71, None, 470, 1300, size=96, color=AZ, rot=-5))
s.en_icono['term'] = jv(s.portal(18, 'position:absolute;left:55px;top:32px'), 79.6, tag='span')
apunta(79.6, 757, 1607, 2, .45); M.sel['term'].append((79.6, 80.9))
s.cam(72.36, 540, 0, 1.045, .6).cam(75.93, 540, 960, 1.045, .6).cam(79.3, 540, 960, 1.0, .4)
s.zambulle()

# ───────────────────────── 1:21 · y si quieres meter temas de automatización, la terminal sería tu mejor opción  →  portal: la hoja del ícono README.md
s = V.sec('s9-automatiza', 80.8, 85.7, '#1d5a3a', 'circuito'); A = s.A
s.mas(rotulo(s, 44, 92, [(['¿Temas de', '*automatización*?'], 80.86, 83.45), (['La _terminal_:', 'tu *mejor opción*'], 83.47, None)], size=124))
AUT = (f'<div style="display:flex;align-items:center;gap:40px">{reloj([(0, 8.0), (82.37, 11.0, 1.0)], 230)}{solido("icosa", AM, 230, 72, 1.0)}'
       f'<div><div style="font-size:150px;line-height:.9;color:{AZ}">{N([(0, 0), (82.6, 1, .05), (82.95, 2, .05), (83.3, 3, .05)])}</div>{vt("corridas", 54)}{vt("solas", 54, VD)}</div></div>'
       + ''.join(ap(vt(f'✓ corrida {i + 1}', 52, VD), A, t0) for i, t0 in enumerate((82.6, 82.95, 83.3))))
s.win(X, 400, W, 620, 'Terminal — automatización', AUT, icono='compu', cu='gris', app='term').abre(81.3, clic=True)
SFX(82.37, 'sube', 1.0)
for t_ in (82.6, 82.95, 83.3):
    SFX(t_, 'palomita')
s.mas(sello('MEJOR OPCIÓN', A, 84.64, None, 260, 1100, size=120, color=VD, rot=-5))
s.en_icono['readme'] = jv(s.portal(36, 'position:absolute;left:38px;top:42px'), 84.55, tag='span')
apunta(84.55, 143, 1649, 2, .45); M.sel['readme'].append((84.55, 85.8))
s.cam(81.3, 540, 0, 1.045, .6).cam(83.65, 540, 960, 1.045, .5).cam(84.5, 540, 960, 1.0, .3)
s.zambulle()

# ───────────────────────── cierre · Pero cuéntame, ¿tú cuál usas? Nos vemos en un próximo README
s = V.sec('s10-cierre', 85.7, FIN, NOCHE, 'estrellas'); A = s.A
PREG = f'<div style="display:flex;gap:24px;align-items:flex-start">{sprite("info", 110)}{grande(["Pero cuéntame", "¿tú cuál *usas*?"], A, 85.82, size=100)}</div>'
s.win(X, 92, W, 330, 'Pregunta', PREG, icono='info', cu='gris', app='readme').abre(85.75, desde='readme')
SFX(85.82, 'teclas', 1.0)
RES = ''.join(ap(f'<div class="chk"><i>{jv("<b>✓</b>", t0 + .1, tag="span")}</i>{vt(a, 50, AZ)}{vt("→ " + b, 50)}</div>', A, t0)
              for a, b, t0 in (('web', 'platicar', 85.9), ('app o terminal', 'programar', 86.15), ('terminal', 'automatizar', 86.4)))
for t_ in (85.9, 86.15, 86.4):
    SFX(t_ + .1, 'palomita')
s.win(X, 450, W, 380, 'README.md — resumen', RES, icono='archivo', cu='gris', app='readme').abre(85.85, desde='readme')
s.win(X, 870, W, 520, 'README.md', grande(['Nos vemos en', 'un próximo', '*README*'], A, 87.31, size=124), icono='archivo', app='readme').abre(87.2, desde='readme')
SFX(87.31, 'teclas', 1.0); SFX(88.68, 'golpe')
M.ir(86.0, 300, 1480, 'f', 0, .3); M.ir(88.9, 860, 1480, 'f', 0, .5)

if __name__ == '__main__':
    V.escribe()
