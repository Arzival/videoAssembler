"""Kit de formato largo (YouTube, horizontal 1920×1080) para la serie «Archivo» en estilo VHS + Maqueta.

Es la versión horizontal de ejemplos/archivo01-vhsmaqueta.py: un diorama isométrico de maqueta.py (three.js) GRABADO EN
CASETE. El 3D se renderiza a media resolución y pasa por un posproceso de cinta (sangrado de color, aberración, temblor de
líneas, saltos de tracking, tilt-shift); encima van ruido, scanlines, OSD de videocasetera y grafismo de noticiero 90s de
vhs.py. Nada se desvanece: entre páginas, travelling de la maqueta + salto de tracking; entre capítulos, «cambio de cinta».

Tiempos: SIEMPRE segundos del video final (voz/voz-editada.wav). Cada página es opaca, ≤ ~15 s, y sigue 0.1 s bajo la
siguiente (el corte cae dentro del salto de tracking).

Uso típico (un guion por capítulo, ejemplos/yt-archivo01-<cap>.py; ver yt-archivo01-intro.py):

    import archivo_largo as A
    from archivo_largo import el, tt, nr, vt, num, caja, pin, cintillo, leccion, perdidas, capitulo, W
    MUNDO = r'''const {caja,cil,...}=M; ...; return t=>{...}'''        # cuerpo async (M, THREE) → update(t), tiempo GLOBAL
    def p1():
        S0, S1 = 29.4, 42.0; A.nueva(S0)                               # ¡nueva(S0) ANTES de crear piezas!
        b = capitulo(29.4, 32.6, 5, 'La sonda que se perdió por pulgadas', 'NASA · 1999') + tt('1998', 60, 170, 120, W('1998'), 40)
        return A.pagina(S0, S1, b, MUNDO, cap='c5-mars', glitches=A.g_capitulo(29.4, 32.6), modos=[(29.4, 'PLAY')],
                        fechas=[(29.4, 'DIC. 11 1998')])
    A.escribe('c5-mars', [('c5-01', 29.4, 42.0, p1), ...])            # _html/<id>.html + overlays-c5-mars.json + lote-c5-mars.json

Piezas
    W(palabra, desde=0, fin=False)   inicio (o fin) de la 1.ª palabra igual a partir de `desde` (sin acentos/puntuación).
    frase('dos palabras', desde)     inicio de la primera aparición de esas palabras seguidas.
    pagina(S0, S1, body, mundo, cap, glitches, modos, fechas, reloj, warps, ticker, …) → HTML opaco horizontal.
      mundo = JS del diorama; si existe maqueta_piezas/<cap>.js se antepone (piezas 3D propias del capítulo: sentencias JS
      que corren dentro del cuerpo del mundo con M y THREE a la mano; definan ahí sus funciones `const cohete=(…)=>…`).
      modos = [(t, 'PLAY'|'REW'|'FF'|'PAUSE'|'REC'|'STOP'|'EJECT')] — el primero (t de inicio del capítulo) pone el
      contador de la cinta en 0:00:00 (cada capítulo es «otra cinta»). fechas = [(t, 'SEP. 23 1999')] fechador OSD.
      reloj = [(t0, t1, seg_del_día0, seg_del_día1)] hora OSD. warps = [(a, b, 'rew', vel) | (a, b, 'pausa')]: el mundo
      3D corre hacia atrás o se congela (la cinta manda). ticker = texto de la barra inferior (None = sin barra).
    Grafismo (de vhs.py, mismos parámetros): el, tt (titular), nr (narrow), vt (VT323/teclea), num (cifra que corre),
      caja (caja de noticiero biselada; cls 'rojo'|'oro'|'tt'…), urgente, barra, cassette, interruptor, grafica, rack.
    pin(t0, t1, [x,y,z], 'TEXTO', 'subtítulo', dx, dy, ac)  etiqueta de cinta clavada a un punto 3D (sigue a la cámara).
    cintillo(tag, titulo, i, o)       lower third horizontal (y≈740).
    capitulo(t0, t1, n, titulo, sub)  tarjeta de capítulo: pantalla azul de VCR + casete etiquetado «Nº n». Úsala con
                                      glitches=g_capitulo(t0, t1) (salto de tracking al entrar y al salir).
    leccion(t0, t1, texto, …)         tarjeta «ASÍ QUE…» (la moraleja de cada historia) con ● REC parpadeando.
    perdidas(keys, i, o)              marcador «PÉRDIDAS» arriba a la derecha; keys como num(). PERDIDAS = cifras por
                                      historia y ACUM[cap] = (antes, después) para el contador acumulado.
    escribe(cap, paginas)             paginas = [(id, S0, S1, f)] con f() → html. Respeta SOLO ids pasados por argv.
    foto(html, t, png)                foto horizontal de una página (node foto.ts --formato horizontal).
Zonas: subtítulos en y 900–1010 (déjala libre), barra de ticker en y 1036–1080, OSD arriba (y < 150) y logo ARCHIVO
arriba a la derecha. Texto principal: x 60–1300, y 170–880. Esquina inferior derecha libre al final (pantalla final de YouTube).
"""
import json, os, re, subprocess, sys, unicodedata
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import vhs as V
import maqueta as Q
from vhs import el, tt, nr, vt, num, caja, urgente, barra, cassette, interruptor, grafica, rack, ROJO, ORO, AMBAR, CIAN, AZUL

FMT = 'horizontal'
ANCHO, ALTO = 1920, 1080
OUT = os.path.abspath(os.environ.get('SALIDA', os.path.expanduser('~/Documents/Videos/youtube/archivo/1/animaciones')))
REL = os.environ.get('REL', 'youtube/archivo/1/animaciones')
VOZ = os.path.normpath(os.path.join(OUT, '..', 'voz'))
WORK = os.path.join(OUT, '_html')
PRE = 'ya1-'
FIN = 790.66
NUM = 1
COLA = .1
nueva = V.nueva

# pérdidas por historia (lo que dice el audio) y acumulado en el orden del video
PERDIDAS = {'c5-mars': 327_000_000, 'c4-pentium': 475_000_000, 'c3-ariane': 370_000_000, 'c2-knight': 460_000_000}
ACUM, _a = {}, 0
for _c in ('c5-mars', 'c4-pentium', 'c3-ariane', 'c2-knight'):
    ACUM[_c] = (_a, _a + PERDIDAS[_c]); _a += PERDIDAS[_c]
TICKER = 'ARCHIVO 01  ·  5 ERRORES  ·  +$1,600 MILLONES  ·  NASA  ·  INTEL  ·  ESA  ·  KNIGHT CAPITAL  ·  THERAC-25  ·  '


def configura(n, fin, ticker):
    """Número del capítulo largo: rutas youtube/archivo/<n>, prefijo ya<n>-, duración del video y ticker. Llámala antes de W()."""
    global OUT, REL, VOZ, WORK, PRE, FIN, NUM, TICKER, _PAL
    NUM, FIN, TICKER, _PAL = n, fin, ticker, None
    OUT = os.path.expanduser(f'~/Documents/Videos/youtube/archivo/{n}/animaciones')
    REL = f'youtube/archivo/{n}/animaciones'
    VOZ = os.path.normpath(os.path.join(OUT, '..', 'voz'))
    WORK = os.path.join(OUT, '_html')
    PRE = f'ya{n}-'

# ------------------------------------------------------------------ palabras de la voz
_norm = lambda s: unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode().strip('.,;:¿?¡!«»"…')
_PAL = None


def _pal():
    global _PAL
    if _PAL is None:
        _PAL = [(_norm(w['word']), w['start'], w['end']) for w in json.load(open(os.path.join(VOZ, 'palabras.json')))['words']]
    return _PAL


def W(palabra, desde=0.0, fin=False):
    """Inicio (o fin con fin=True) de la primera palabra que coincide a partir de `desde` (segundos del video final)."""
    for w, a, b in _pal():
        if a >= desde - .01 and w == _norm(palabra):
            return round(b if fin else a, 2)
    raise KeyError(f'{palabra} (desde {desde})')


def frase(texto, desde=0.0, fin=False):
    """Inicio (o fin) de varias palabras seguidas: frase('knight capital', 460)."""
    q = [_norm(x) for x in texto.split()]
    P = _pal()
    for i in range(len(P) - len(q) + 1):
        if P[i][1] >= desde - .01 and [P[i + j][0] for j in range(len(q))] == q:
            return round(P[i + len(q) - 1][2] if fin else P[i][1], 2)
    raise KeyError(f'{texto} (desde {desde})')


# ------------------------------------------------------------------ posproceso de cinta sobre el 3D (horizontal: render a 960×540)
POST = r"""
const RT=new THREE.WebGLRenderTarget(960,540,{samples:4,type:THREE.HalfFloatType});
const QS=new THREE.Scene(),QC=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
const QM=new THREE.ShaderMaterial({uniforms:{tD:{value:RT.texture},uT:{value:0},uA:{value:0},uB:{value:0},uP:{value:0}},
 vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:`uniform sampler2D tD;uniform float uT,uA,uB,uP;varying vec2 vUv;
 float hs(float n){return fract(sin(n*12.9898+78.233)*43758.5453);}
 vec4 tp(vec2 p){return texture2D(tD,clamp(p,vec2(.001),vec2(.999)));}
 void main(){
  vec2 uv=vUv;float fr=floor(uT*30.+.5);
  float j=(hs(floor(uv.y*180.)+fr*7.)-.5)*.0010+sin(uv.y*16.+uT*2.)*.0005;   // temblor de líneas
  j+=uA*(hs(floor(uv.y*27.)+fr)-.5)*.06;                                   // salto de tracking
  j+=uB*(hs(floor(uv.y*8.)+fr*3.)-.5)*.016;                                // REW / FF
  j+=uP*(hs(floor(uv.y*4.)+fr)-.5)*.004;                                   // pausa
  uv.x+=j;
  float tb=smoothstep(.2,.5,abs(uv.y-.5))*.008;                            // tilt-shift: desenfoque arriba y abajo
  float ca=(2.4+uA*14.+uB*7.)/1920.;
  vec4 s0=tp(uv);
  float g=(s0.g*2.+tp(uv+vec2(0.,tb)).g+tp(uv-vec2(0.,tb)).g)/4.;
  float al=(s0.a*2.+tp(uv+vec2(0.,tb)).a+tp(uv-vec2(0.,tb)).a)/4.;
  float r=0.,b=0.;
  for(int i=-2;i<=2;i++){float o=float(i)*1.7/960.;r+=tp(uv+vec2(ca+o,tb*float(i)*.5)).r;b+=tp(uv-vec2(ca-o,-tb*float(i)*.5)).b;}
  vec3 c=vec3(r/5.,g,b/5.);
  vec3 bg=pow(mix(vec3(.925,.906,.871),vec3(.70,.67,.62),smoothstep(.2,.95,length((vUv-vec2(.5,.45))*vec2(1.,.85)))),vec3(2.2));
  c+=bg*(1.-al);
  float l=dot(c,vec3(.299,.587,.114));c=mix(vec3(l),c,1.2);c=c*.9+.03;c.b*=.96;   // color de cinta
  gl_FragColor=vec4(c,1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
 }`});
QS.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),QM));
const POST=t=>{const TT=window.__T??CFG.S0,s=TT-S0;let a=0;
 for(const [g0,d,amp] of GL){if(s>=g0&&s<g0+d)a=Math.max(a,amp*Math.sin(Math.PI*_c((s-g0)/d)))}
 const m=modo(TT);const U=QM.uniforms;U.uT.value=TT;U.uA.value=a;U.uB.value=m==='REW'||m==='FF'?1:0;U.uP.value=m==='PAUSE'?1:0;
 ren.setRenderTarget(RT);ren.render(scene,cam);ren.setRenderTarget(null);ren.render(QS,QC)};
"""

CSS = """
#c3{position:absolute;inset:0}
.ol{-webkit-text-stroke:10px #070c33;paint-order:stroke fill}
.vpin{position:absolute;z-index:9;left:0;top:0;width:0;height:0;visibility:hidden}
.vpin .pt{position:absolute;left:-12px;top:-12px;width:24px;height:24px;border-radius:50%;background:#ff2a3d;border:4px solid #fff;box-shadow:0 0 14px #ff2a3d}
.vpin .ln{position:absolute;left:0;top:-2px;height:5px;background:#fff;transform-origin:0 50%;box-shadow:0 3px 0 rgba(0,0,0,.5)}
.vpin .tx{position:absolute;white-space:nowrap;background:#000;color:#fff;font:400 46px/1 VT323,monospace;padding:6px 16px 8px;transform-origin:0 100%;
  text-transform:uppercase;text-shadow:-2px 0 rgba(255,40,80,.6),2px 0 rgba(40,220,255,.6);border-left:7px solid var(--ac,#ffcf3a)}
.vpin .tx small{display:block;font-size:30px;color:#ffcf3a;margin-bottom:2px}
.cap{position:absolute;inset:0;background:radial-gradient(120% 120% at 40% 40%,#2440e0,#1b2fd0 45%,#0a1478)}
.lec .tag{display:inline-block;font-family:'Archivo Black';font-size:30px;padding:8px 18px;letter-spacing:.04em}
.lec .tx{font-family:'Archivo Black';text-transform:uppercase;font-size:46px;line-height:1.05;padding:18px 28px}
"""

PINJS = r"""
const _eb=p=>{const c=1.9,c3=c+1;return 1+c3*Math.pow(p-1,3)+c*Math.pow(p-1,2)},_k=(t,a,d)=>_c((t-a)/d);
const _PIN=[...document.querySelectorAll('.vpin')].map(e=>[e,+e.dataset.a,+e.dataset.b,JSON.parse(e.dataset.p),+e.dataset.dx,+e.dataset.dy]);
const _pins=t=>{for(const [e,a,b,p,dx,dy] of _PIN){if(t<a||t>=b||!window.__proy){e.style.visibility='hidden';continue}e.style.visibility='visible';
  const [x,y]=window.__proy(p);e.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`;
  const pt=e.children[0],ln=e.children[1],tx=e.children[2];
  const tw=tx.offsetWidth,th=tx.offsetHeight;let lx=Math.min(1860-tw,Math.max(60,x+dx))-x,ly=Math.min(870,Math.max(170+th,y+dy))-y;
  const ex=Math.min(Math.max(0,-lx),tw)+lx,L=Math.hypot(ex,ly);const pi=_k(t,a,.45);
  pt.style.transform=`scale(${Math.max(0,_eb(Math.min(1,pi/.4)))})`;
  ln.style.width=L+'px';ln.style.transform=`rotate(${Math.atan2(ly,ex)}rad) scaleX(${_c((pi-.15)/.35)})`;
  tx.style.left=lx+'px';tx.style.top=(ly-th)+'px';tx.style.clipPath=`inset(0 ${(100-100*_c((pi-.45)/.3)).toFixed(1)}% 0 0)`}};
// el mundo sigue a la cinta: rebobina o se congela según WARPS
const TW=T=>{for(const [a,b,m,v] of WARPS)if(T>=a&&T<b)return m==='rew'?a-(T-a)*(v||10):a;return T};
const _vs=window.__seek,_vl=window.__listo;
window.__seek=s=>{const ms=Math.floor(s*1000/_Q+1e-6)*_Q,TT=S0+ms/1000;window.__T=TT;window.__u3&&window.__u3(TW(TT));_pins(TT);_vs(s)};
window.__listo=_vl.then(()=>window.__c3).then(()=>window.__seek(0));
"""


def pin(t0, t1, p, txt, sub='', dx=110, dy=-150, ac=ORO):
    """Etiqueta de cinta clavada al punto 3D p = [x, y, z] (se reproyecta en cada cuadro); t0/t1 en segundos del video final."""
    return (f'<div class="vpin" data-a="{t0:.2f}" data-b="{t1:.2f}" data-p="{json.dumps(p)}" data-dx="{dx}" data-dy="{dy}" style="--ac:{ac}">'
            f'<i class="pt"></i><i class="ln"></i><div class="tx">{f"<small>{sub}</small>" if sub else ""}{txt}</div></div>')


def cintillo(tag, titulo, i, o=None, y=740, x=40, w=1240, tagc='oro'):
    """Lower third horizontal: etiqueta + barra azul biselada; entra deslizándose."""
    return el(f'<div class="nr {tagc}" style="display:inline-block;font-size:28px;padding:6px 18px;margin-left:26px">{tag}</div>'
              f'<div class="cj tt" style="font-size:42px;padding:14px 28px;line-height:1.02;white-space:normal">{titulo}</div>',
              x, y, i, o, 'slide', .35, w=w)


def ticker(texto=None, i=0.0, o=None, vel=150, y=1034, color='#fff', fondo='rgba(5,10,50,.85)'):
    """Barra de cotizaciones al pie (ancho completo)."""
    t = f'<span style="padding-right:60px">{texto or TICKER}</span>'
    # continua entre páginas: corre con el tiempo global (data-mqg) y solo entra con wipe en la primera página
    return el(f'<div data-mq="{vel}" data-mqg="1" style="white-space:nowrap;display:inline-block">{t}{t}</div>', 0, y,
              i if i < .5 else i - 5, o, 'wipe', .3, w=ANCHO,
              cls='vt', st=f'font-size:38px;color:{color};background:{fondo};padding:4px 0;overflow:hidden;border-top:3px solid {ORO}')


def capitulo(t0, t1, n, titulo, sub='', etiqueta=None):
    """Tarjeta de capítulo «cambio de cinta»: pantalla azul de videocasetera que tapa el diorama, casete con la etiqueta
    escrita a mano, «Nº n» gigante y el título. Úsala con glitches=g_capitulo(t0, t1)."""
    et = etiqueta or f'ARCHIVO #{NUM:02d} · Nº {n}<br><span style="font-size:.62em;line-height:1.1">{titulo}</span>'
    return (el('<div class="cap"></div>', 0, 0, t0, t1, w=ANCHO, h=ALTO)
            + cassette(1130, 300, t0 + .12, t1, et, w=640)
            + tt(f'Nº {n}', 120, 250, 230, t0 + .2, t1, color=ORO, fx='zoom', d=.3, cls='ol')
            + el(titulo, 124, 520, t0 + .45, t1, 'wipe', .45, w=930, cls='tt ca', st='font-size:66px;line-height:1.02;white-space:normal')
            + (vt(sub, 128, 720, 54, t0 + .8, t1, r=40) if sub else ''))


def g_capitulo(t0, t1, amp=.9):
    """Saltos de tracking para entrar y salir de una tarjeta de capítulo."""
    return [(t0 - .06, .3, amp), (t1 - .12, .3, amp)]


def leccion(t0, t1, texto, x=60, y=170, w=1180, etiqueta='ASÍ QUE…', rec=True, fx='flip'):
    """Moraleja de la historia: etiqueta dorada + caja azul con el consejo (● REC parpadea en la etiqueta)."""
    punto = '<span class="led r" data-bk=".4,3" style="display:inline-block;width:20px;height:20px;margin-right:12px;vertical-align:middle"></span>' if rec else ''
    return el(f'<div class="tag oro">{punto}{etiqueta}</div><div class="cj tx">{texto}</div>', x, y, t0, t1, fx, .35, w=w, cls='lec')


def perdidas(keys, i, o=None, titulo='PÉRDIDAS'):
    """Marcador arriba a la derecha (bajo el logo): cifra en dólares que corre. keys = [[t, v], [t, v, dur], …]."""
    return el(f'<div class="vt" style="font-size:30px;color:#cfd6ff;text-align:right">{titulo}</div>'
              f'<div class="vt" style="font-size:58px;color:{ROJO};text-align:right;text-shadow:0 0 12px rgba(255,40,60,.6)">'
              f'<span data-n=\'{json.dumps(keys)}\' data-f="m">$0</span></div>', 0, 168, i, o, 'wipe', .3,
              cls='cj', st='left:auto;right:70px;padding:8px 18px;--c1:#101a5a;--c2:#050a30;min-width:320px')


def _piezas(cap):
    p = os.path.join(AQUI, 'maqueta_piezas', f'{cap}.js') if cap else None
    return open(p).read() + '\n' if p and os.path.exists(p) else ''


def pagina(S0, S1, body, mundo, cap=None, glitches=(), modos=((0, 'PLAY'),), fechas=((0, ''),), reloj=(), warps=(),
           ticker_txt='', ticker_vel=150, ticker_fin=None, cont0=0, osd=True, canal=True, entra=True, sale=True):
    """Página opaca horizontal: diorama 3D en #scn (tiembla con la cinta) + grafismo + ruido/OSD. body = html o función.
    Llama nueva(S0) antes de crear las piezas de body (o pasa body como función y pagina lo hace por ti)."""
    V.nueva(S0)
    if callable(body):
        body = body()
    ticker_txt = TICKER if ticker_txt == '' else ticker_txt
    deco = ticker(ticker_txt, S0, ticker_fin, ticker_vel) if ticker_txt else ''
    c = V.cinta('<div id="c3"></div>' + body + deco, round(S1 - S0, 3), S0, fondo='#c9c2b6', glitches=glitches, modos=modos,
                fechas=fechas, reloj=reloj, cont0=cont0, osd=osd, canal=canal, entra=entra, sale=sale, formato=FMT)
    if NUM != 1:
        c['html'] = c['html'].replace(V.bug(), V.bug(f'{NUM:02d}'))
    js3d = Q.runtime(_piezas(cap) + mundo, S0, pr=1, post=POST, formato=FMT)
    warp = f'const WARPS={json.dumps([list(w) for w in warps])};'
    return (f'<!doctype html><html><head><meta charset="utf-8">{V.FONTS}{Q.FONTS}<style>{V.base(FMT)}{CSS}</style>'
            f'{js3d}</head><body>\n{c["html"]}\n<script>{c["js"]}{warp}{PINJS}</script></body></html>')


def subtitulos(G, dur=None, ocultar=()):
    """Closed caption horizontal: VT323 blanco sobre caja negra, palabra activa en amarillo, en la franja y 900–1010."""
    data = json.dumps([dict(i=round(g['ini'], 2), f=round(g['fin'], 2), w=[[V.H.escape(w), round(a, 2), round(b, 2)] for w, a, b in g['w']]) for g in G],
                      ensure_ascii=False)
    css = ("*{margin:0;padding:0;box-sizing:border-box}html,body{width:1920px;height:1080px;overflow:hidden;background:transparent}"
           "#s{position:absolute;left:260px;right:260px;top:902px;height:108px;display:flex;align-items:center;justify-content:center;text-align:center}"
           "#s span.l{display:inline;font-family:'VT323',monospace;font-size:66px;line-height:1.2;color:#fff;background:#000;padding:2px 18px;"
           "box-decoration-break:clone;-webkit-box-decoration-break:clone;text-transform:uppercase}"
           "#s i{font-style:normal}#s i.on{color:#ffe14a}")
    js = (f"const G={data},O={json.dumps([list(r) for r in ocultar])};const el=document.getElementById('s');window.__cps=10;"
          "window.__seek=s=>{s=Math.floor(s*10+1e-6)/10;if(O.some(([a,b])=>s>=a&&s<b)){el.innerHTML='';return}"
          "const k=G.findIndex(g=>s>=g.i&&s<g.f);if(k<0){el.innerHTML='';return}"
          "const g=G[k];let on=-1;g.w.forEach(([w,a],j)=>{if(s>=a-.05)on=j});"
          "el.innerHTML='<span class=l>'+g.w.map(([w],j)=>`<i class=\"${j===on?'on':''}\">${w}</i>`).join(' ')+'</span>'};"
          "window.__listo=document.fonts.load('400 66px VT323').then(()=>document.fonts.ready).then(()=>{if(!document.fonts.check('400 66px VT323'))throw new Error('falta VT323')});"
          "window.__seek(0);")
    return (f"<!doctype html><html><head><meta charset=utf-8>{V.FONTS}<style>{css}</style></head><body><div id=s></div><script>{js}</script></body></html>")


def escribe(cap, paginas, ids=None):
    """paginas = [(id, S0, S1, f)] contiguas; f() → html. Escribe _html/<id>.html, overlays-<cap>.json y lote-<cap>.json
    (webm ya1-<id>.webm, formato horizontal). ids (o argv) = solo regenerar esas páginas (no toca overlays/lote)."""
    os.makedirs(WORK, exist_ok=True)
    ids = list(ids if ids is not None else sys.argv[1:])
    lote, ovs = [], []
    for pid, a, b, f in paginas:
        fin = b if b >= FIN - .001 else round(b + COLA, 2)
        ruta = os.path.join(WORK, f'{pid}.html')
        if not ids or any(pid.startswith(i) for i in ids):
            open(ruta, 'w').write(f() if callable(f) else f)
        lote.append(dict(html=ruta, dur=round(fin - a, 3), out=os.path.join(OUT, f'{PRE}{pid}.webm'), formato=FMT))
        ovs.append(dict(file=f'{REL}/{PRE}{pid}.webm', html=f'{REL}/_html/{pid}.html', start=round(a, 2), end=round(min(fin, FIN), 2),
                        trimIn=0, scale=1, position='center'))
    if not ids:
        json.dump(ovs, open(os.path.join(OUT, f'overlays-{cap}.json'), 'w'), indent=2, ensure_ascii=False)
        json.dump(lote, open(os.path.join(OUT, f'lote-{cap}.json'), 'w'), indent=2, ensure_ascii=False)
    print(f'{cap}: {len(paginas)} páginas en {WORK}' + (f' (solo {ids})' if ids else ''))
    return ovs


def foto(html, t, png):
    """Foto horizontal de una página en el segundo LOCAL t (t = segundos desde el inicio de esa página)."""
    subprocess.run(['node', os.path.join(AQUI, 'foto.ts'), html, png, str(t), '--formato', 'horizontal'], check=True,
                   stdout=subprocess.DEVNULL)
    return png
