"""Kit vertical (TikTok/Reels/Shorts 1080×1920) de la serie «Archivo» en estilo VHS + Maqueta.

Es lo mismo que ejemplos/archivo01-vhsmaqueta.py pero sin datos de Knight Capital, para que cada número nuevo sea solo su
guion: un diorama isométrico de maqueta.py (three.js) GRABADO EN CASETE (posproceso de cinta a 540×960) con ruido,
scanlines, OSD de videocasetera y grafismo de noticiero 90s de vhs.py. Nada se desvanece: entre páginas, travelling de la
maqueta + salto de tracking. Tiempos: SIEMPRE segundos del video final (voz/voz-editada.wav).

    import archivo_corto as A
    A.configura(2)                                   # archivo/2: rutas, palabras.json y prefijo «av2-»
    MUNDO = r'''const {caja,...}=M; ...; return t=>{...}'''
    def p1():
        S0, S1 = 0, 9.4; A.nueva(S0)
        b = tt('…', 70, 320, 110, A.W('sonda'), S1)
        return A.pagina(S0, S1, b, MUNDO, piezas='c5-mars', modos=MODOS, fechas=FECHAS, warps=WARPS, entra=False)
    A.escribe([('p1-gancho', 0, 9.4, p1), …], FIN, ocultar=[…])

Piezas: W/frase (palabras), pin (etiqueta clavada a un punto 3D), cintillo, leccion (tarjeta «ASÍ QUE…» con ● REC),
tarjeta_final (pantalla azul «ARCHIVO #N · SÍGUEME»), ticker; y de vhs.py: el, tt, nr, vt, num, caja, urgente, barra…
Zonas: OSD arriba (y < 280), texto principal x 60–1000 / y 300–1290, subtítulos y 1340–1520, ticker y 1600.
"""
import json, os, subprocess, sys, unicodedata
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import vhs as V
import maqueta as Q
from vhs import el, tt, nr, vt, num, caja, urgente, barra, cassette, ROJO, ORO, AMBAR, CIAN, AZUL

CAP = os.path.join(AQUI, 'capturar.ts')
COLA = .1
nueva = V.nueva
C = dict(n=0, OUT='', REL='', VOZ='', WORK='', PRE='')


def configura(n, sub=None, pre=None):
    """Rutas de archivo/<n> (SALIDA y REL las cambian). sub = subcarpeta de animaciones/ para una propuesta aparte
    (no pisa las piezas aprobadas); pre = prefijo de los .webm (por defecto «av<n>-»)."""
    C['n'] = n
    C['OUT'] = os.path.abspath(os.environ.get('SALIDA', os.path.expanduser(f'~/Documents/Videos/archivo/{n}/animaciones')))
    C['REL'] = os.environ.get('REL', f'archivo/{n}/animaciones')
    C['VOZ'] = os.path.normpath(os.path.join(C['OUT'], '..', 'voz'))
    if sub:
        C['OUT'], C['REL'] = os.path.join(C['OUT'], sub), f"{C['REL']}/{sub}"
    C['WORK'] = os.path.join(C['OUT'], '_html')
    C['PRE'] = pre or f'av{n}-'
    C['PAL'] = None


# ------------------------------------------------------------------ palabras de la voz
_norm = lambda s: unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode().strip('.,;:¿?¡!«»"…')


def _pal():
    if C.get('PAL') is None:
        C['PAL'] = [(_norm(w['word']), w['start'], w['end']) for w in json.load(open(os.path.join(C['VOZ'], 'palabras.json')))['words']]
    return C['PAL']


def W(palabra, desde=0.0, fin=False):
    """Inicio (o fin con fin=True) de la primera palabra que coincide a partir de `desde`."""
    for w, a, b in _pal():
        if a >= desde - .01 and w == _norm(palabra):
            return round(b if fin else a, 2)
    raise KeyError(f'{palabra} (desde {desde})')


def frase(texto, desde=0.0, fin=False):
    q = [_norm(x) for x in texto.split()]
    P = _pal()
    for i in range(len(P) - len(q) + 1):
        if P[i][1] >= desde - .01 and [P[i + j][0] for j in range(len(q))] == q:
            return round(P[i + len(q) - 1][2] if fin else P[i][1], 2)
    raise KeyError(f'{texto} (desde {desde})')


# ------------------------------------------------------------------ posproceso de cinta sobre el 3D (render a 540×960)
POST = r"""
const RT=new THREE.WebGLRenderTarget(540,960,{samples:4,type:THREE.HalfFloatType});
const QS=new THREE.Scene(),QC=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
const QM=new THREE.ShaderMaterial({uniforms:{tD:{value:RT.texture},uT:{value:0},uA:{value:0},uB:{value:0},uP:{value:0}},
 vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:`uniform sampler2D tD;uniform float uT,uA,uB,uP;varying vec2 vUv;
 float hs(float n){return fract(sin(n*12.9898+78.233)*43758.5453);}
 vec4 tp(vec2 p){return texture2D(tD,clamp(p,vec2(.001),vec2(.999)));}
 void main(){
  vec2 uv=vUv;float fr=floor(uT*30.+.5);
  float j=(hs(floor(uv.y*320.)+fr*7.)-.5)*.0016+sin(uv.y*26.+uT*2.)*.0007;
  j+=uA*(hs(floor(uv.y*48.)+fr)-.5)*.09;
  j+=uB*(hs(floor(uv.y*14.)+fr*3.)-.5)*.025;
  j+=uP*(hs(floor(uv.y*6.)+fr)-.5)*.006;
  uv.x+=j;
  float tb=smoothstep(.16,.5,abs(uv.y-.47))*.006;
  float ca=(2.4+uA*14.+uB*7.)/1080.;
  vec4 s0=tp(uv);
  float g=(s0.g*2.+tp(uv+vec2(0.,tb)).g+tp(uv-vec2(0.,tb)).g)/4.;
  float al=(s0.a*2.+tp(uv+vec2(0.,tb)).a+tp(uv-vec2(0.,tb)).a)/4.;
  float r=0.,b=0.;
  for(int i=-2;i<=2;i++){float o=float(i)*1.7/540.;r+=tp(uv+vec2(ca+o,tb*float(i)*.5)).r;b+=tp(uv-vec2(ca-o,-tb*float(i)*.5)).b;}
  vec3 c=vec3(r/5.,g,b/5.);
  vec3 bg=pow(mix(vec3(.925,.906,.871),vec3(.70,.67,.62),smoothstep(.2,.95,length((vUv-vec2(.5,.42))*vec2(.85,1.)))),vec3(2.2));
  c+=bg*(1.-al);
  float l=dot(c,vec3(.299,.587,.114));c=mix(vec3(l),c,1.2);c=c*.9+.03;c.b*=.96;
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
.ol{-webkit-text-stroke:12px #070c33;paint-order:stroke fill}
.vpin{position:absolute;z-index:9;left:0;top:0;width:0;height:0;visibility:hidden}
.vpin .pt{position:absolute;left:-14px;top:-14px;width:28px;height:28px;border-radius:50%;background:#ff2a3d;border:5px solid #fff;box-shadow:0 0 16px #ff2a3d}
.vpin .ln{position:absolute;left:0;top:-3px;height:6px;background:#fff;transform-origin:0 50%;box-shadow:0 3px 0 rgba(0,0,0,.5)}
.vpin .tx{position:absolute;white-space:nowrap;background:#000;color:#fff;font:400 58px/1 VT323,monospace;padding:8px 18px 10px;transform-origin:0 100%;
  text-transform:uppercase;text-shadow:-2px 0 rgba(255,40,80,.6),2px 0 rgba(40,220,255,.6);border-left:8px solid var(--ac,#ffcf3a)}
.vpin .tx small{display:block;font-size:38px;color:#ffcf3a;margin-bottom:2px}
.lec .tag{display:inline-block;font-family:'Archivo Black';font-size:38px;padding:10px 22px;letter-spacing:.04em}
.lec .tx{font-family:'Archivo Black';text-transform:uppercase;font-size:60px;line-height:1.04;padding:22px 32px}
"""

PINJS = r"""
const _eb=p=>{const c=1.9,c3=c+1;return 1+c3*Math.pow(p-1,3)+c*Math.pow(p-1,2)},_k=(t,a,d)=>_c((t-a)/d);
const _PIN=[...document.querySelectorAll('.vpin')].map(e=>[e,+e.dataset.a,+e.dataset.b,JSON.parse(e.dataset.p),+e.dataset.dx,+e.dataset.dy]);
const _pins=t=>{for(const [e,a,b,p,dx,dy] of _PIN){if(t<a||t>=b||!window.__proy){e.style.visibility='hidden';continue}e.style.visibility='visible';
  const [x,y]=window.__proy(p);e.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`;
  const pt=e.children[0],ln=e.children[1],tx=e.children[2];
  const tw=tx.offsetWidth,th=tx.offsetHeight;let lx=Math.min(1000-tw,Math.max(50,x+dx))-x,ly=Math.min(1290,Math.max(300+th,y+dy))-y;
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
    """Etiqueta de cinta clavada al punto 3D p = [x, y, z]; t0/t1 en segundos del video final."""
    return (f'<div class="vpin" data-a="{t0:.2f}" data-b="{t1:.2f}" data-p="{json.dumps(p)}" data-dx="{dx}" data-dy="{dy}" style="--ac:{ac}">'
            f'<i class="pt"></i><i class="ln"></i><div class="tx">{f"<small>{sub}</small>" if sub else ""}{txt}</div></div>')


def cintillo(tag, titulo, i, o=None, y=1130):
    return V.cintillo(tag, titulo, i, o, y=y)


def ticker(texto, i=0.0, o=None, vel=200, y=1600):
    """Barra de cotizaciones al pie; corre con el tiempo global y solo entra con wipe en la primera página."""
    t = f'<span style="padding-right:60px">{texto}</span>'
    return el(f'<div data-mq="{vel}" data-mqg="1" style="white-space:nowrap;display:inline-block">{t}{t}</div>', 0, y,
              i if i < .5 else i - 5, o, 'wipe', .3, w=1080,
              cls='vt', st=f'font-size:54px;color:#fff;background:rgba(5,10,50,.85);padding:8px 0;overflow:hidden;border-top:3px solid {ORO};border-bottom:3px solid {ORO}')


def leccion(t0, t1, texto, x=60, y=320, w=940, etiqueta='ASÍ QUE…', fx='flip'):
    """Moraleja: etiqueta dorada con ● REC + caja azul con el consejo."""
    punto = '<span class="led r" data-bk=".4,3" style="display:inline-block;width:24px;height:24px;margin-right:14px;vertical-align:middle"></span>'
    return el(f'<div class="tag oro">{punto}{etiqueta}</div><div class="cj tx">{texto}</div>', x, y, t0, t1, fx, .35, w=w, cls='lec')


def tarjeta_final(t0, n, titulo):
    """Pantalla azul de la serie al final (tapa el diorama)."""
    return (el('', 0, 0, t0, None, w=1080, h=1920, st=f'background:{AZUL}')
            + tt('ARCHIVO', 100, 620, 170, t0 + .05, None, color=ORO, fx='zoom', d=.25)
            + vt(f'#{n:02d} · {titulo}', 110, 810, 72, t0 + .2, None, r=60)
            + caja('SÍGUEME PARA MÁS HISTORIAS', 100, 940, t0 + .45, None, cls='tt', st='font-size:46px'))


def _piezas(nombre):
    p = os.path.join(AQUI, 'maqueta_piezas', f'{nombre}.js') if nombre else None
    return open(p).read() + '\n' if p and os.path.exists(p) else ''


def pagina(S0, S1, body, mundo, piezas=None, glitches=(), modos=((0, 'PLAY'),), fechas=((0, ''),), reloj=(), warps=(),
           ticker_txt=None, ticker_vel=200, ticker_fin=None, entra=True, sale=True, post=None):
    """Página opaca vertical: diorama 3D en #scn (tiembla con la cinta) + grafismo + ruido/OSD.
    piezas = nombre de maqueta_piezas/<nombre>.js que se antepone al mundo. post = posproceso propio (por defecto POST).
    warps = [(a, b, 'pausa')] congela el mundo, (a, b, 'rew', v) lo rebobina a v× y (a, b, 'desde', x) lo reproduce desde el segundo x."""
    V.nueva(S0)
    deco = ticker(ticker_txt, S0, ticker_fin, ticker_vel) if ticker_txt else ''
    c = V.cinta('<div id="c3"></div>' + body + deco, round(S1 - S0, 3), S0, fondo='#c9c2b6', glitches=glitches, modos=modos,
                fechas=fechas, reloj=reloj, entra=entra, sale=sale)
    c['html'] = c['html'].replace(V.bug(), V.bug(f"{C['n']:02d}"))
    js3d = Q.runtime(_piezas(piezas) + mundo, S0, pr=1, post=post or POST)
    warp = f'const WARPS={json.dumps([list(w) for w in warps])};'
    pinjs = PINJS
    if any(w[2] == 'desde' for w in warps):
        tw = "return m==='rew'?a-(T-a)*(v||10):a;"
        assert tw in pinjs
        pinjs = pinjs.replace(tw, "return m==='rew'?a-(T-a)*(v||10):m==='desde'?v+(T-a):a;")
    return (f'<!doctype html><html><head><meta charset="utf-8">{V.FONTS}{Q.FONTS}<style>{V.BASE}{CSS}</style>'
            f'{js3d}</head><body>\n{c["html"]}\n<script>{c["js"]}{warp}{pinjs}</script></body></html>')


def escribe(paginas, fin, ocultar=(), ids=None):
    """paginas = [(id, S0, S1, f)] contiguas; f() → html. Escribe _html/*.html (+ subtítulos), overlays.json y lote.json
    (webm av<n>-<id>.webm). ids (o argv) = solo regenerar esas páginas (no toca overlays). SOLO_HTML=1 no captura."""
    os.makedirs(C['WORK'], exist_ok=True)
    ids = list(ids if ids is not None else sys.argv[1:])
    G = json.load(open(os.path.join(C['VOZ'], 'grupos.json')))
    todas = list(paginas) + [('sub', 0.0, fin, lambda: V.subtitulos(G, fin, ocultar=ocultar))]
    lote, ovs = [], []
    for pid, a, b, f in todas:
        fn = b if b >= fin - .001 else round(b + COLA, 2)
        ruta = os.path.join(C['WORK'], f'{pid}.html')
        if not ids or any(pid.startswith(i) for i in ids):
            open(ruta, 'w').write(f())
            lote.append(dict(html=ruta, dur=round(fn - a, 3), out=os.path.join(C['OUT'], f"{C['PRE']}{pid}.webm")))
        ovs.append(dict(file=f"{C['REL']}/{C['PRE']}{pid}.webm", html=f"{C['REL']}/_html/{pid}.html", start=round(a, 2),
                        end=round(min(fn, fin), 2), trimIn=0, scale=1, position='center'))
    if not ids:
        json.dump(ovs, open(os.path.join(C['OUT'], 'overlays.json'), 'w'), indent=2, ensure_ascii=False)
    json.dump(lote, open(os.path.join(C['OUT'], 'lote.json'), 'w'), indent=2, ensure_ascii=False)
    print(f"{len(lote)} páginas en {C['WORK']}")
    if not os.environ.get('SOLO_HTML'):
        subprocess.run(['node', CAP, '--lote', os.path.join(C['OUT'], 'lote.json')], check=True)
    return ovs
