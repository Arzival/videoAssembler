#!/usr/bin/env python3
"""Carrusel de Instagram (láminas 1080×1350) con la identidad de la serie y fondos sacados de las escenas del video.

  python3 cli/carrusel.py <carrusel.json> <fondos.json> [--solo 1,3]

carrusel.json (lo escribe el creador de guiones):
  {"serie":"archivo","numero":3,"slug":"…","laminas":[{"tipo":"portada|idea|cierre","titulo":"…","texto":"…",
   "destacar":["…"],"visual":"…"}],"descripcion":"…","hashtags":["…"],"fuentes":["url"]}
  Límites: 6 a 10 láminas, título ≤45 y texto ≤140 caracteres; la primera es portada y la última cierre.
fondos.json (lo decide quien edita; una entrada por lámina que no sea cierre):
  {"fecha":"NOV. 02 1988","laminas":[{"t":38.2,"modo":"PLAY","y":-300,"fecha":"NOV. 03 1988"}]}
  t = segundo del video final; y = desplazamiento vertical del cuadro de 1920 dentro de la lámina (default: centrado);
  fecha de la lámina = opcional, reemplaza a la general.
Salida: ~/Documents/Videos/<serie>/<numero>/carrusel/01.png… y descripcion.txt. Por ahora solo hay plantilla de Archivo.
"""
import argparse, html, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'animaciones'))
import vhs as V

BASE = os.path.expanduser('~/Documents/Videos')
FOTO = os.path.join(AQUI, 'animaciones', 'foto.ts')
TIPOS = ('portada', 'idea', 'cierre')
ICONOS = {'PLAY': '▶', 'REW': '◀◀', 'FF': '▶▶', 'PAUSE': '❚❚', 'REC': '●', 'STOP': '■'}
# deja solo el diorama: sin textos, etiquetas, OSD ni canal
SOLO_FONDO = '.el,.vpin,#osd,.bug{visibility:hidden!important}'
ERR_LARGO = '{}: lámina {} con {} de {} caracteres (máx. {})'


def valida(c):
    errores = []
    if c.get('serie') != 'archivo':
        errores.append(f"serie {c.get('serie')!r} sin plantilla todavía (solo archivo)")
    ls = c.get('laminas', [])
    if not 6 <= len(ls) <= 10:
        errores.append(f'{len(ls)} láminas (deben ser de 6 a 10)')
    if ls and (ls[0].get('tipo') != 'portada' or ls[-1].get('tipo') != 'cierre'):
        errores.append('la primera lámina debe ser portada y la última cierre')
    for i, l in enumerate(ls, 1):
        if l.get('tipo') not in TIPOS:
            errores.append(f'lámina {i}: tipo {l.get("tipo")!r}')
        if not l.get('titulo'):
            errores.append(f'lámina {i}: sin título')
        for campo, maximo in (('titulo', 45), ('texto', 140)):
            if len(l.get(campo, '')) > maximo:
                errores.append(ERR_LARGO.format(campo, i, campo, len(l[campo]), maximo))
    if not c.get('fuentes'):
        errores.append('sin fuentes')
    return errores


def marca(txt, destacar):
    """Escapa el texto y envuelve en <em> las frases a destacar."""
    s = html.escape(txt, quote=False)
    for d in sorted(destacar or [], key=len, reverse=True):
        s = re.sub(re.escape(html.escape(d, quote=False)), lambda m: f'<em>{m.group(0)}</em>', s, flags=re.I)
    return s


CSS = """
html,body{height:1350px}
.tv{background:#c9c2b6}
.fondo{position:absolute;left:0;width:1080px;height:1920px}
.sombra{position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,12,51,.62) 0,rgba(7,12,51,.12) 34%,rgba(7,12,51,0) 55%,rgba(7,12,51,.55) 100%)}
.scan{z-index:5}.vig{z-index:6}
#osd{z-index:9}#osd .m{top:48px;left:56px}#osd .sp{top:128px;left:60px}
#osd .cnt{top:48px;right:56px}
.bug{top:136px;right:56px;z-index:9}
.cont{position:absolute;left:56px;right:56px;z-index:8}
.tit{font-family:'Archivo Black',sans-serif;text-transform:uppercase;line-height:1.02;letter-spacing:-.01em;color:#fff;
  -webkit-text-stroke:12px #070c33;paint-order:stroke fill;text-shadow:-3px 0 rgba(255,30,70,.65),3px 0 rgba(40,220,255,.6),0 6px 0 rgba(0,0,0,.4)}
.tit em{font-style:normal;color:#ffcf3a}
.port .tit{color:#ffcf3a}.port .tit em{color:#ff2a3d}
.txt{display:block;font-family:'Archivo Narrow',sans-serif;font-weight:700;line-height:1.14;color:#fff;background:linear-gradient(180deg,#2f57ff,#0b1c86);
  border:3px solid rgba(255,255,255,.55);padding:26px 32px;box-shadow:inset 0 3px 0 rgba(255,255,255,.45),inset 0 -5px 0 rgba(0,0,0,.35),0 10px 0 rgba(0,0,0,.4)}
.txt em{font-style:normal;color:#ffcf3a}
.desliza{position:absolute;right:56px;bottom:52px;z-index:9;font:400 66px/1 VT323,monospace;color:#2a1600;padding:6px 20px;background:linear-gradient(180deg,#fff2a6,#ffcf3a 45%,#c98a00)}
.azul{position:absolute;inset:0;background:#1b2fd0}
.serie{font-family:'Archivo Black',sans-serif;font-size:170px;line-height:1;color:#ffcf3a;letter-spacing:-.01em}
.num{font:400 72px/1 VT323,monospace;color:#fff;margin:6px 0 34px}
.cierre .tit{-webkit-text-stroke:0;text-shadow:0 6px 0 rgba(0,0,0,.35);margin-bottom:34px}
.cierre .tit em{color:#ffcf3a}
.cierre .txt{background:linear-gradient(180deg,#fff2a6,#ffcf3a 45%,#c98a00);color:#2a1600;border:0;box-shadow:0 10px 0 rgba(0,0,0,.35)}
.cierre .txt em{color:#a3000f}
"""
# achica el texto hasta que quepa en su alto máximo
AJUSTA = """<script>document.fonts.ready.then(()=>{for(const e of document.querySelectorAll('[data-max]')){
let s=parseFloat(e.dataset.px);const m=+e.dataset.max,lim=+e.dataset.min;e.style.fontSize=s+'px';
while((e.offsetHeight>m||e.scrollWidth>e.clientWidth+1)&&s>lim){s-=2;e.style.fontSize=s+'px'}}})</script>"""


def bloque(cls, contenido, px, maximo, minimo):
    return f'<div class="{cls}" data-px="{px}" data-max="{maximo}" data-min="{minimo}" style="font-size:{px}px">{contenido}</div>'


def lamina(c, i, l, f, fecha, png):
    n, total = i + 1, len(c['laminas'])
    d = l.get('destacar')
    tit, txt = marca(l['titulo'], d), marca(l.get('texto', ''), d)
    tipo = l['tipo']
    modo = (f or {}).get('modo', 'PLAY')
    osd = (f'<div id="osd" style="visibility:visible"><div class="m">{ICONOS.get(modo, "▶")} {modo}</div><div class="sp">SP {html.escape((f or {}).get("fecha", fecha))}</div>'
           f'<div class="cnt">{n:02d}/{total:02d}</div></div>' + V.bug(f"{c['numero']:02d}"))
    if tipo == 'cierre':
        cuerpo = ('<div class="azul"></div><div class="cont cierre" style="top:270px">'
                  f'<div class="serie">ARCHIVO</div><div class="num">#{c["numero"]:02d}</div>'
                  + bloque('tit', tit, 84, 400, 50) + (bloque('txt', txt, 56, 400, 38) if txt else '') + '</div>')
        osd = f'<div id="osd"><div class="cnt">{n:02d}/{total:02d}</div></div>'
    else:
        y = f.get('y', (1350 - 1920) // 2)
        fondo = f'<img class="fondo" style="top:{y}px" src="{os.path.basename(png)}"><div class="sombra"></div>'
        if tipo == 'portada':
            cuerpo = (fondo + '<div class="cont port" style="top:230px">' + bloque('tit', tit, 136, 640, 70) + '</div>'
                      + (f'<div class="cont" style="bottom:150px">' + bloque('txt', txt, 54, 330, 38) + '</div>' if txt else '')
                      + '<div class="desliza">DESLIZA ▶▶</div>')
        else:
            cuerpo = (fondo + '<div class="cont" style="top:230px">' + bloque('tit', tit, 92, 400, 54) + '</div>'
                      + (f'<div class="cont" style="bottom:64px">' + bloque('txt', txt, 54, 340, 38) + '</div>' if txt else ''))
    return (f'<!doctype html><html><head><meta charset="utf-8">{V.FONTS}<style>{V.BASE}{CSS}</style></head><body>'
            f'<div class="tv">{cuerpo}<div class="scan"></div><div class="vig"></div>{osd}</div>{AJUSTA}</body></html>')


def escena_en(overlays, t):
    for o in overlays:
        if o.get('html') and o['start'] <= t < o['end']:
            return os.path.join(BASE, o['html']), round(t - o['start'], 3)
    sys.exit(f'❌ ninguna escena del video cubre t={t}')


def nitida(pagina, destino):
    """Copia de la escena con la cinta VHS al doble de resolución: en un cuadro fijo se nota lo que a 30 cps no."""
    s = open(pagina, encoding='utf8').read()
    open(destino, 'w', encoding='utf8').write(s.replace('WebGLRenderTarget(540,960', 'WebGLRenderTarget(1080,1920'))


def foto(args):
    r = subprocess.run(['node', FOTO, *args], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'❌ foto de {args[0]}: {r.stderr[-400:]}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('carrusel')
    ap.add_argument('fondos')
    ap.add_argument('--solo', default='', help='números de lámina, separados por coma')
    a = ap.parse_args()
    c = json.load(open(a.carrusel, encoding='utf8'))
    errores = valida(c)
    if errores:
        sys.exit('❌ carrusel inválido:\n  ' + '\n  '.join(errores))
    fon = json.load(open(a.fondos, encoding='utf8'))
    ls = c['laminas']
    con_fondo = [i for i, l in enumerate(ls) if l['tipo'] != 'cierre']
    if len(fon['laminas']) != len(con_fondo):
        sys.exit(f"❌ fondos.json trae {len(fon['laminas'])} fondos y hacen falta {len(con_fondo)}")
    fondos = dict(zip(con_fondo, fon['laminas']))
    video = os.path.join(BASE, c['serie'], str(c['numero']))
    salida = os.path.join(video, 'carrusel')
    tmp = os.path.join(salida, '_html')
    os.makedirs(tmp, exist_ok=True)
    overlays = json.load(open(os.path.join(video, 'animaciones', 'overlays.json'), encoding='utf8'))
    solo = {int(x) - 1 for x in a.solo.split(',') if x} or set(range(len(ls)))

    trabajos = []
    for i in sorted(solo & set(con_fondo)):
        pagina, t = escena_en(overlays, fondos[i]['t'])
        copia = os.path.join(tmp, f'escena-{i + 1:02d}.html')
        nitida(pagina, copia)
        trabajos.append([copia, os.path.join(tmp, f'fondo-{i + 1:02d}.png'), str(t), '--css', SOLO_FONDO])
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(foto, trabajos))

    trabajos = []
    for i in sorted(solo):
        pagina = os.path.join(tmp, f'{i + 1:02d}.html')
        png = os.path.join(tmp, f'fondo-{i + 1:02d}.png')
        open(pagina, 'w', encoding='utf8').write(lamina(c, i, ls[i], fondos.get(i), fon.get('fecha', ''), png))
        trabajos.append([pagina, os.path.join(salida, f'{i + 1:02d}.png'), '0', '--formato', 'carrusel'])
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(foto, trabajos))

    tags = ' '.join('#' + h.lstrip('#') for h in c.get('hashtags', []))
    open(os.path.join(salida, 'descripcion.txt'), 'w', encoding='utf8').write(f"{c.get('descripcion', '')}\n\n{tags}\n")
    print(f'✔ {len(solo)} láminas en {salida}')


if __name__ == '__main__':
    main()
