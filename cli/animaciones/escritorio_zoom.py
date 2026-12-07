"""Estilo «Escritorio · Zoom»: el escritorio vivo de LogOS (escritorio.py + escritorio_vivo.py, que no cambian) en páginas OPACAS,
una por sección, unidas por zambullidas de zoom: al final de cada sección la cámara acelera hacia un detalle del escritorio (el
«portal»: una casilla, el hueco de un 0, la pantalla de un ícono, un LED…) y ese detalle resulta ser el escritorio siguiente.

    import escritorio_zoom as Z
    M = Z.Mundo(iconos, cursor0=(540, 1640))
    V = Z.Video(OUT, REL, 'rme8ez-', FIN, M, tab='README.md · #08', migas=[(0, '# Tema'), …], agua=('LogOS', 'README.md · #08 · …'))
    s = V.sec('s0-noche', 0.0, 5.2, '#101a3a', 'estrellas')       # tramo, color y patrón del tapiz
    w = s.win(40, 440, 1000, 420, 'Terminal', cuerpo, icono='compu', cu='negro', app='term').abre(.25)
    s.mas(Z.rotulo(s, 40, 100, [(['*2* tareas', 'cada _noche_'], .15, 3.45)], size=170))
    s.cam(1.3, 540, 900, 1.08)                                    # encuadre: la cámara llega a (x, y) del mundo con escala z
    … cuerpo con  s.portal(18)  en algún lado …                    # el detalle por el que se entra a la sección siguiente
    s.zambulle()                                                  # la zambullida termina justo en el corte
    V.escribe()                                                   # páginas + lista.json + overlays.json + efectos.json

Cómo empalma: las páginas se escriben de la última a la primera; de cada una se saca la foto de su primer cuadro (foto.ts, t=0) y
esa foto (PNG en data URI) es lo que hay dentro del portal de la anterior, reducida a w × w·16/9 px. La cámara termina con escala
1080/w y la esquina del portal en (0, 0): la foto queda a 1:1 y el último cuadro de una página es el primero de la siguiente. La
recursión (portal dentro de portal) sale sola porque la foto ya trae su propio portal.

Reglas: nada se desvanece (todo aparece por corte o a pasos); la cámara empieza cada sección en identidad; los cortes van en décimas
de segundo; nada puede quedar encima del portal al final de la zambullida (el cursor apunta desde abajo a la derecha, sin taparlo).
Los efectos de sonido salen con los tipos de cli/efectos-reales.py (los nombres viejos de escritorio_vivo se traducen aquí).
FOTOS=0 en el entorno reutiliza las fotos que ya existan (para iterar una sección sin rehacer la cadena).
"""
import base64, json, os, subprocess
import escritorio as E
import escritorio_vivo as V
from escritorio_vivo import J, on, tw, jv, sprite

IC = 128                   # tamaño de los íconos del escritorio (celda de 8 px)
COLA = .1                  # cada página dura 0.1 s más que su tramo (queda debajo de la siguiente)
TOKEN = '\x00PORTAL\x00'
AQUI = os.path.dirname(os.path.abspath(__file__))
REALES = {'whoosh', 'viento', 'riser', 'rebobina', 'golpe', 'bum', 'explosion', 'escombros', 'metal', 'vidrio', 'sello', 'pop', 'cohete', 'fuego', 'chispa',
          'zumbido', 'apagon', 'enciende', 'alarma', 'clic', 'teclado', 'tic', 'papel', 'hoja', 'billete', 'tinta', 'check', 'tachon', 'agua', 'gota'}
# nombres de escritorio_vivo (sintetizador de 8 bits) → efectos-reales.py
MAPA = {'abre': ('papel', 1), 'cierra': ('clic', .7), 'palomita': ('check', 1), 'golpe': ('sello', 1), 'blip': ('tic', 1), 'tic_suave': ('tic', .7),
        'error': ('metal', .7), 'aviso': ('gota', 1), 'cae': ('apagon', 1), 'chicharra': ('alarma', .6), 'marca': ('tachon', 1)}

CSS = """
html,body{background:#050505}
#cam{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0}
.dsk{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;z-index:2}
.tz{position:absolute;left:0;top:0;width:1080px;height:1920px}
#fin{position:absolute;left:0;top:0;width:1080px;height:1920px;visibility:hidden;z-index:999}
.pt{display:inline-block;position:relative;overflow:hidden;background:#0a0a0a;outline:2px solid #0a0a0a;line-height:0;vertical-align:top;flex:none}
.pt img{position:absolute;left:0;top:0;width:100%;height:100%;display:block}
.pt.abs{position:absolute}
/* interfaz más grande (nada por debajo de 40 px) y sombra dura */
.barra{font-size:40px;gap:24px;padding:0 20px}.barra .hr{font-size:44px}
.vn{box-shadow:inset -3px -3px 0 #0a0a0a,inset 3px 3px 0 #fff,inset -6px -6px 0 #828282,inset 6px 6px 0 #dfdfdf,16px 16px 0 rgba(0,0,0,.62)}
.vn .tb{height:62px;font-size:40px;padding-left:14px}
.vn .tb .bt i{width:44px;height:40px;font-size:30px;line-height:36px}
.vn .cu.negro{font-size:48px}
.dk{font-size:40px;line-height:1}.dk span{padding:0 8px}.dk u{margin-top:6px}
.dk .ib{position:relative;width:128px;height:128px;margin:0 auto 6px}.dk .ib svg{position:absolute;left:0;top:0;margin:0}
.avi{font-size:40px;height:112px;width:620px;font-family:'Jersey 15';font-weight:400;line-height:1}
.btn{font-size:40px;padding:10px 26px}
/* rótulo: titular tecleado directo sobre el tapiz */
.rot{position:absolute;z-index:6}
.rot .big{color:#fff;text-shadow:8px 8px 0 #0a0a0a;line-height:.94}
.rot .rj{color:var(--ac,#ffd400)}
.rot .sl{animation-name:selr}@keyframes selr{to{background:#fff;color:#0a0a0a;text-shadow:none}}
.rot .ty{padding:0 12px 10px 0}
/* nota adhesiva */
.adh{position:absolute;z-index:19;background:#ffe45c;box-shadow:12px 12px 0 rgba(0,0,0,.6);padding:26px 28px}
.adh:before{content:'';position:absolute;left:50%;top:-18px;width:150px;height:40px;margin-left:-75px;background:#e9e2c8;box-shadow:3px 3px 0 rgba(0,0,0,.35)}
/* pantalla de cristal líquido */
.lcd{background:#0a1a0e;box-shadow:inset 4px 4px 0 #050505,inset -4px -4px 0 #2b3d2f;color:#33ff66;font-family:'Jersey 15';line-height:1;padding:10px 24px 14px;text-align:center}
.agua{position:absolute;left:0;right:0;text-align:center}
"""

JS = """<script>(()=>{const K=__K__,DV=__DV__,cam=document.getElementById('cam'),fin=document.getElementById('fin'),pt=document.getElementById('pt');
const cl=p=>Math.min(1,Math.max(0,p)),ez=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
const at=t=>{let x=K[0][1],y=K[0][2],z=K[0][3];for(let i=1;i<K.length;i++){const k=K[i];if(t<k[0])break;const q=cl((t-k[0])/(k[4]||.01)),p=k[5]==='o'?1-Math.pow(1-q,3):ez(q);x+=(k[1]-x)*p;y+=(k[2]-y)*p;z*=Math.pow(k[3]/z,p)}return[x,y,z]};
if(DV)fin.src=pt.querySelector('img').src;
window.__listo=window.__listo.then(()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>0))));
window.__xs=(window.__xs||[]).concat([t=>{let[x,y,z]=at(DV?Math.min(t,DV.t):t),ya=false;
 if(DV&&t>DV.t){const p=cl((t-DV.t)/DV.d+1e-6);cam.style.transform='none';const r=pt.getBoundingClientRect(),z1=1080/DV.w,L=Math.round(r.left),T=Math.round(r.top);
  if(p>=1){ya=true;cam.style.transform=`translate(${-L*z1}px,${-T*z1}px) scale(${z1})`}
  else{const e=Math.pow(p,DV.pot),zz=z*Math.pow(z1/z,e),px=L+DV.w/2,py=T+DV.w*8/9,k=z*(1-e)/zz;x=px-(px-x)*k;y=py-(py-y)*k;z=zz}}
 if(!ya)cam.style.transform=`translate(${540-x*z}px,${960-y*z}px) scale(${z})`;
 fin.style.visibility=ya?'visible':'hidden'}]);
window.__seek(0)})()</script>"""


def _hex(c):
    return [int(c[i:i + 2], 16) for i in (1, 3, 5)]


def mezcla(a, b, p):
    """Color a mezclado con b en proporción p (0–1)."""
    return '#' + ''.join(f'{round(x + (y - x) * p):02x}' for x, y in zip(_hex(a), _hex(b)))


def tapiz_css(color, patron='tramado'):
    """Fondo de tecnología en pixel, solo con degradados de corte duro (nítidos a cualquier escala de la cámara)."""
    o, c = mezcla(color, '#000000', .2), mezcla(color, '#ffffff', .1)
    if patron == 'tramado':      # tablero de 8 px
        return f'repeating-conic-gradient({o} 0 25%,transparent 0 50%) 0 0/16px 16px,{color}'
    if patron == 'rejilla':      # papel milimétrico
        return (f'linear-gradient({c} 0 3px,transparent 3px) 0 0/96px 96px,linear-gradient(90deg,{c} 0 3px,transparent 3px) 0 0/96px 96px,'
                f'linear-gradient({o} 0 2px,transparent 2px) 0 0/24px 24px,linear-gradient(90deg,{o} 0 2px,transparent 2px) 0 0/24px 24px,{color}')
    if patron == 'diagonal':
        return f'repeating-linear-gradient(135deg,{o} 0 12px,transparent 12px 48px),{color}'
    if patron == 'circuito':     # pistas con pastillas
        return (f'radial-gradient(circle,{color} 0 5px,{c} 5.5px 11px,transparent 11.5px) 0 0/192px 240px,'
                f'radial-gradient(circle,{color} 0 5px,{c} 5.5px 11px,transparent 11.5px) 96px 120px/192px 240px,'
                f'linear-gradient(90deg,transparent 94px,{o} 94px 98px,transparent 98px) 0 0/192px 240px,'
                f'linear-gradient(transparent 118px,{o} 118px 122px,transparent 122px) 0 0/192px 240px,{color}')
    if patron == 'estrellas':    # cielo de noche en pixel
        return (f'radial-gradient(circle,#ffffff 0 3px,transparent 3.5px) 40px 70px/380px 430px,radial-gradient(circle,#9fb4ff 0 2px,transparent 2.5px) 210px 310px/270px 330px,'
                f'radial-gradient(circle,#ffd400 0 2px,transparent 2.5px) 120px 190px/510px 610px,radial-gradient(circle,#ffffff 0 2px,transparent 2.5px) 300px 20px/190px 290px,'
                f'repeating-conic-gradient({o} 0 25%,transparent 0 50%) 0 0/16px 16px,{color}')
    return color


class Mundo(V.Mundo):
    """El mundo de escritorio_vivo con íconos de 128 px y los efectos traducidos a efectos-reales.py."""

    def Z(s, t, tipo, dur=None, g=None):
        if tipo == 'teclas':      # unas cuantas teclas mientras se escribe
            for i in range(max(2, min(3, round((dur or .4) / .16)))):
                V.Mundo.Z(s, t + i * .16, 'teclado', None, g)
            return
        if tipo == 'sube':        # manecillas, contadores y barras que avanzan: tics
            for i in range(max(2, min(4, round((dur or .5) / .25)))):
                V.Mundo.Z(s, t + i * .25, 'tic', None, .8)
            return
        if tipo == 'chicharra':
            dur = dur or .5
        real, k = MAPA.get(tipo, (tipo, 1))
        assert real in REALES, f'efecto desconocido: {tipo}'
        gg = round((g or 1) * k, 2)
        V.Mundo.Z(s, t, real, dur, gg if gg != 1 else None)

    def centro(s, nombre):
        x, y = s.ic[nombre][:2]
        return (x + 95, y + IC // 2)

    def iconos_html(s, dentro=None):
        """dentro = {nombre: html} se dibuja sobre el ícono (coordenadas del sprite de 128 px)."""
        ics = ''
        for k, v in s.ic.items():
            x, y, spr, lab = v[:4]
            ints = [(a, b, 'sel') for a, b in s.sel[k]] + [(a, b, 'run') for a, b in s.run[k]] + [(a, b, 'alt') for a, b in s.alt[k]]
            a2 = sprite(v[4], IC).replace('style="', 'class="a2" style="') if len(v) > 4 else ''
            ics += (f"<div class=\"dk\" style=\"left:{x}px;top:{y}px\"{on(*ints) if ints else ''}><div class=\"ib\">{sprite(spr, IC).replace('style=', 'class=a1 style=')}{a2}"
                    f"{(dentro or {}).get(k, '')}</div><span>{lab}</span><u></u></div>")
        return ics


class Sec(V.Sec):
    """Una sección = una página opaca: ventanas (win), piezas sueltas (mas), cámara (cam), portal y zambullida."""

    def __init__(s, vid, pid, S, NX, color, patron='tramado', dive=.7, pot=2.3):
        V.Sec.__init__(s, vid.M, pid, S, NX)
        s.vid, s.color, s.patron, s.dive, s.pot = vid, color, patron, dive, pot
        s.K, s.P, s.tz, s.taps = [[S, 540, 960, 1, 0]], None, None, []
        s.css = s.fuera = s.sobre = s.en_cursor = s.en_reloj = ''
        s.en_icono, s._cuerpo = {}, None

    def cam(s, t, x=540, y=960, z=1.0, dur=.6, libre=False, curva=''):
        """La cámara sale en t hacia el punto (x, y) del mundo con escala z y llega en `dur` (curva 'o' = solo frena). Con z ≥ 1 se
        recorta sola para no enseñar nada fuera del escritorio: y=0 la ancla arriba, y=1920 abajo (libre=True permite salirse: zoom
        hacia afuera con un mundo exterior en s.fuera). Con ventanas de 1000 px, z ≤ 1.07 no corta texto."""
        if not libre:
            assert z >= 1
            x, y = min(max(x, 540 / z), 1080 - 540 / z), min(max(y, 960 / z), 1920 - 960 / z)
        s.K.append([round(t, 3), round(x, 1), round(y, 1), z, dur] + ([curva] if curva else []))
        return s

    def portal(s, w, st='', cls=''):
        """El detalle por el que se entra a la sección siguiente: una pantallita de w × w·16/9 px (w múltiplo de 9). Devuelve el
        HTML para ponerlo donde sea (cuerpo de una ventana, s.en_icono, s.en_cursor, s.en_reloj…); la cámara lo mide en cada cuadro
        (el navegador pinta las cajas en pixeles enteros, así que el portal no puede ir dentro de algo girado)."""
        assert s.P is None, 'una sección solo tiene un portal'
        assert w % 9 == 0
        s.P = w
        return f'<span class="pt {cls}" id="pt" style="width:{w}px;height:{w * 16 // 9}px;{st}">{TOKEN}</span>'

    def zambulle(s, t=None, son=True):
        """La cámara acelera hacia el portal desde t (por omisión, `dive` segundos antes del corte) y lo llena justo en el corte."""
        assert s.P, f'{s.pid}: falta el portal'
        s.tz = round(s.NX - s.dive if t is None else t, 3)
        if son:
            s.M.Z(s.tz, 'whoosh', round(s.NX - s.tz + .05, 2))
            s.M.Z(s.NX, 'bum', g=.7)
        return s

    def tapiz(s, t, color, patron=None, dur=.3):
        """El tapiz cambia a persiana (a pasos) en t."""
        s.taps.append((t, color, patron or s.patron, dur))

    def cuerpo(s):
        if s._cuerpo is None:
            for w in s.wins:        # nadie cierra las ventanas al final: la cámara se va
                w.fijo = True
            s._cuerpo = s.fin()
        return s._cuerpo


def rotulo(s, x, y, items, size=160, ac='#ffd400', w=1000, extra=''):
    """Titular tecleado directo sobre el tapiz (blanco con sombra dura). items = [(líneas, entra, sale|None)];
    *palabra* = color de acento, _palabra_ = seleccionada (blanco)."""
    h = ''
    for ln, a, b in items:
        h += E.ap(E.grande(ln, s.A, a, size=size), s.A, a, sale=b, extra='position:absolute;left:0;top:0;white-space:nowrap')
        s.M.Z(a, 'teclas', .5)
    return f'<div class="rot" style="left:{x}px;top:{y}px;width:{w}px;--ac:{ac};{extra}">{h}</div>'


def adhesiva(x, y, w, cuerpo, rot=-2, color='#ffe45c', extra=''):
    """Nota adhesiva sobre el escritorio (envolver en jv(…) para que aparezca en su momento)."""
    return f'<div class="adh" style="left:{x}px;top:{y}px;width:{w}px;background:{color};transform:rotate({rot}deg);{extra}">{cuerpo}</div>'


class Video:
    """Un video Escritorio · Zoom: secciones contiguas de 0 a fin, barra de menú con migas, y salida a disco."""

    def __init__(s, out, rel, pre, fin, M, tab, migas, agua=None, css=''):
        s.out, s.rel, s.pre, s.fin, s.M, s.tab, s.migas, s.agua, s.css = os.path.abspath(out), rel, pre, fin, M, tab, migas, agua, css
        s.secs = []

    def sec(s, pid, S, NX, color, patron='tramado', **kw):
        c = Sec(s, pid, S, NX, color, patron, **kw)
        if s.secs:                 # aterrizaje: la zambullida llega a toda velocidad y la sección nueva la frena con un empuje corto
            c.cam(S, 540, 0, 1.025, .55, curva='o')
        s.secs.append(c)
        return c

    def barra(s, c):
        mg = sorted(s.migas)
        secs = ''.join(jv(n, t, mg[i + 1][0] if i + 1 < len(mg) else None, extra='position:absolute;right:0;top:0;height:64px;display:flex;align-items:center;white-space:nowrap', tag='span')
                       for i, (t, n) in enumerate(mg))
        return (f'<div class="barra"><span class="lg">{sprite("compu", 44)}LogOS</span><span>{s.tab}</span>'
                f'<span class="vt" style="margin-left:auto;font-size:42px;position:relative;width:390px;height:64px;color:#0a1f8f">{secs}</span>'
                f'<span class="hr" style="margin-left:0;width:112px;text-align:right;position:relative">{s.M.reloj_html()}{c.en_reloj}</span></div>')

    def pagina(s, k, img=None):
        c = s.secs[k]
        M = s.M
        cuerpo = c.cuerpo()
        taps = ''.join(f"<div class=\"tap\" style=\"z-index:{i + 1}\"{tw(('height', [(0, 0), (t, 1920, d)], 'px', 160))}><i style=\"background:{tapiz_css(col, pat)}\"></i></div>"
                       for i, (t, col, pat, d) in enumerate(c.taps))
        agua = ''
        if s.agua:
            agua = (f'<div class="agua" style="top:1756px;font-size:84px;line-height:1;color:rgba(255,255,255,.12);letter-spacing:.05em">{s.agua[0]}</div>'
                    f'<div class="agua vt" style="top:1842px;font-size:42px;color:rgba(255,255,255,.16)">{s.agua[1]}</div>')
        mesa = (f'<div class="tz" style="background:{tapiz_css(c.color, c.patron)}"></div>{taps}'
                f'<div style="position:absolute;inset:0;z-index:10">{agua}{M.iconos_html(c.en_icono)}</div>')
        cur = M.cursor_html()
        if c.en_cursor:
            cur = cur.replace('<i class="ck">', c.en_cursor + '<i class="ck">', 1)
        encima = s.barra(c) + M.avisos_html() + cur
        dsk = (f'<div class="dsk">{mesa}<div style="position:absolute;inset:0;z-index:15">{cuerpo}</div>'
               f'<div style="position:absolute;inset:0;z-index:98">{encima}</div></div>')
        body = f'<div id="cam">{c.fuera}{dsk}{c.sobre}</div><img id="fin">'
        n = body.count(TOKEN)
        if c.tz is not None:
            assert n == 1, f'{c.pid}: el portal debe estar una vez en la página (está {n})'
            assert k + 1 < len(s.secs), f'{c.pid}: zambullida sin sección siguiente'
            body = body.replace(TOKEN, f'<img src="{img}">' if img else '')
        else:
            assert n == 0 and k == len(s.secs) - 1, f'{c.pid}: falta zambulle()'
        fin = s.fin if k == len(s.secs) - 1 else round(c.NX + COLA, 2)
        html = V.page(CSS + s.css + c.css, body, round(fin - c.S, 2), S0=c.S, transparente=True)
        dv = dict(t=c.tz, d=round(c.NX - c.tz, 3), w=c.P, pot=c.pot) if c.tz is not None and img else None
        return html.replace('</body>', JS.replace('__K__', J(c.K)).replace('__DV__', J(dv)) + '</body>', 1)

    def escribe(s):
        """Escribe <pre><id>.html (de la última a la primera, con la foto del primer cuadro de cada una dentro del portal de la
        anterior), lista.json ([[html, dur, webm, 2], …]), overlays.json y efectos.json."""
        os.makedirs(s.out, exist_ok=True)
        fotos = os.path.join(s.out, '_fotos')
        os.makedirs(fotos, exist_ok=True)
        C = s.secs
        assert abs(C[0].S) < 1e-6 and abs(C[-1].NX - s.fin) < 1e-6, 'las secciones deben cubrir 0 → fin'
        for a, b in zip(C, C[1:]):
            assert abs(a.NX - b.S) < 1e-6, f'hueco entre {a.pid} y {b.pid}'
            assert abs(b.S * 10 - round(b.S * 10)) < 1e-6, f'{b.pid}: los cortes van en décimas de segundo'
            assert all(q[0] >= a.S for q in a.K) and (a.tz is None or all(q[0] + q[4] <= a.tz + 1e-6 for q in a.K)), f'{a.pid}: la cámara se mueve durante la zambullida'
        rehacer = os.environ.get('FOTOS', '1') != '0'
        img = None
        for k in reversed(range(len(C))):
            c = C[k]
            ruta = os.path.join(s.out, f'{s.pre}{c.pid}.html')
            open(ruta, 'w').write(s.pagina(k, img))
            if k:
                png = os.path.join(fotos, f'{c.pid}.png')
                if rehacer or not os.path.exists(png):
                    subprocess.run(['node', os.path.join(AQUI, 'foto.ts'), ruta, png, '0'], check=True, cwd=os.path.dirname(os.path.dirname(AQUI)), stdout=subprocess.DEVNULL)
                img = 'data:image/png;base64,' + base64.b64encode(open(png, 'rb').read()).decode()
        lista, ovs = [], []
        for k, c in enumerate(C):
            fin = s.fin if k == len(C) - 1 else round(c.NX + COLA, 2)
            nombre = f'{s.pre}{c.pid}'
            lista.append([os.path.join(s.out, nombre + '.html'), round(fin - c.S, 2), os.path.join(s.out, nombre + '.webm'), 2])
            ovs.append(dict(file=f'{s.rel}/{nombre}.webm', html=f'{s.rel}/{nombre}.html', start=round(c.S, 2), end=round(fin, 2), trimIn=0, scale=1, position='center'))
        sfx = sorted(s.M.sfx, key=lambda q: q['t'])
        json.dump(lista, open(os.path.join(s.out, 'lista.json'), 'w'), indent=1, ensure_ascii=False)
        json.dump(ovs, open(os.path.join(s.out, 'overlays.json'), 'w'), indent=1, ensure_ascii=False)
        json.dump(sfx, open(os.path.join(s.out, 'efectos.json'), 'w'), indent=0, ensure_ascii=False)
        print(f'{len(C)} páginas · {len(sfx)} efectos · {s.out}')
        return ovs
