"""Archivo #01 · Knight Capital (2012) · edición «VHS + Maqueta»: el diorama isométrico de archivo01-maqueta.py GRABADO EN CASETE.
El 3D se renderiza a media resolución y pasa por un posproceso de cinta (sangrado de color, aberración, temblor de líneas y
saltos de tracking, desenfoque tilt-shift); encima van el ruido, las scanlines, el OSD de la videocasetera y el grafismo de
noticiero de vhs.py (cajas, cintillos, cifras) en lugar de las placas limpias de la maqueta.
La cinta manda sobre el mundo: en «años antes» rebobina (◀◀ REW: el diorama corre hacia atrás y salta al sótano de 2003),
en «Nadie los leyó» se congela (❚❚ PAUSE), en «bórralo» graba encima (● REC), en «automatizarlo» adelanta (▶▶ FF) y cierra
con STOP/EJECT y la pantalla azul de la serie.
Uso: SALIDA=~/Documents/Videos/archivo/1/animaciones REL=archivo/1/animaciones python3 ejemplos/archivo01-vhsmaqueta.py [ids…]
     (SOLO_HTML=1 solo escribe los HTML). Páginas en _html-vhsmaqueta/; webm con prefijo «aq1-».
"""
import importlib.util, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import vhs as V
import maqueta as Q
from vhs import el, tt, nr, vt, num, caja, urgente, cintillo, ticker, barra, ROJO, ORO, AMBAR

_spec = importlib.util.spec_from_file_location('archivo01_maqueta', os.path.join(HERE, 'archivo01-maqueta.py'))
MQ = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(MQ)   # el diorama (MUNDO) y los tiempos (T)
T = MQ.T

CAP = os.path.join(HERE, '..', 'capturar.ts')
OUT = os.path.abspath(os.environ.get('SALIDA', os.path.expanduser('~/Documents/Videos/archivo/1/animaciones')))
REL = os.environ.get('REL', 'archivo/1/animaciones')
VOZ = os.path.join(OUT, '..', 'voz')
WORK = os.path.join(OUT, '_html-vhsmaqueta'); os.makedirs(WORK, exist_ok=True)
PRE = 'aq1-'
FIN = 74.81
COLA = .1

# ------------------------------------------------------------------ la cinta (segundos del video final)
REW0, REW1, RV = 23.88, 24.55, 13.0      # rebobinado: el mundo corre hacia atrás 13× y salta al sótano en REW1
PAU0, PAU1 = 57.5, 59.3                  # pausa: el mundo se congela en PAU0
MODOS = [(0, 'PLAY'), (REW0, 'REW'), (REW1, 'PLAY'), (30.8, 'FF'), (31.45, 'PLAY'), (PAU0, 'PAUSE'), (PAU1, 'PLAY'),
         (67.75, 'REC'), (68.55, 'PLAY'), (72.45, 'FF'), (73.4, 'STOP'), (74.15, 'EJECT')]
FECHAS = ([(0, 'AGO. 01 2012')] + [(REW0 + k * .08, f'---. -- {2011 - k}') for k in range(8)] + [(REW1, '---. -- 2003')]
          + [(30.8 + k * .08, f'---. -- {2004 + k}') for k in range(8)] + [(31.45, 'AGO. 01 2012')])
RELOJ = [(37.73, 59.34, 9.5 * 3600, 10.25 * 3600)]
CINTA = 'KCG ▼  ·  NYSE ABRE 9:30  ·  ARCHIVO 01  ·  ÓRDENES ▲▲▲  ·  WALL ST. EN VIVO  ·  '

# la cámara del diorama sigue a la cinta: corre al sótano tras el rebobinado, adelanta a los servidores en el FF,
# llega a la silla vacía antes de la pausa y se aleja rápido en el FF final
CAMARA = [('[24.7,{x:1.8,y:-1.1,z:5.3,Z:5.6,el:40,az:46},1.55]', f'[{REW1},{{x:1.8,y:-1.1,z:5.3,Z:5.6,el:40,az:46}},.9]'),
          ('[31.45,{x:13,y:.9,z:5.6,Z:6.3,el:32,az:44},1.15]', '[30.85,{x:13,y:.9,z:5.6,Z:6.3,el:32,az:44},.6]'),
          ('[57.15,{x:13,y:.8,z:-5.6,Z:3.3,az:50},1.0]', '[56.75,{x:13,y:.8,z:-5.6,Z:3.3,az:50},.7]'),
          ('[72.7,{x:7.5,y:0,z:9.5,Z:17,el:38,az:45},1.7]', '[72.45,{x:7.5,y:0,z:9.5,Z:17,el:38,az:45},.9]')]
MUNDO = MQ.MJS
for a, b in CAMARA:
    assert a in MUNDO, a
    MUNDO = MUNDO.replace(a, b)

# ------------------------------------------------------------------ posproceso de la cinta sobre el 3D (corre dentro del runtime)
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
  float j=(hs(floor(uv.y*320.)+fr*7.)-.5)*.0016+sin(uv.y*26.+uT*2.)*.0007;   // temblor de líneas
  j+=uA*(hs(floor(uv.y*48.)+fr)-.5)*.09;                                    // salto de tracking
  j+=uB*(hs(floor(uv.y*14.)+fr*3.)-.5)*.025;                                // REW / FF
  j+=uP*(hs(floor(uv.y*6.)+fr)-.5)*.006;                                    // pausa
  uv.x+=j;
  float tb=smoothstep(.16,.5,abs(uv.y-.47))*.006;                           // tilt-shift: desenfoque arriba y abajo
  float ca=(2.4+uA*14.+uB*7.)/1080.;
  vec4 s0=tp(uv);
  float g=(s0.g*2.+tp(uv+vec2(0.,tb)).g+tp(uv-vec2(0.,tb)).g)/4.;
  float al=(s0.a*2.+tp(uv+vec2(0.,tb)).a+tp(uv-vec2(0.,tb)).a)/4.;
  float r=0.,b=0.;
  for(int i=-2;i<=2;i++){float o=float(i)*1.7/540.;r+=tp(uv+vec2(ca+o,tb*float(i)*.5)).r;b+=tp(uv-vec2(ca-o,-tb*float(i)*.5)).b;}
  vec3 c=vec3(r/5.,g,b/5.);
  vec3 bg=pow(mix(vec3(.925,.906,.871),vec3(.70,.67,.62),smoothstep(.2,.95,length((vUv-vec2(.5,.42))*vec2(.85,1.)))),vec3(2.2));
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

# ------------------------------------------------------------------ etiquetas clavadas al diorama (como pin() de maqueta, en look de cinta)
CSS = """
#c3{position:absolute;inset:0}
.ol{-webkit-text-stroke:12px #070c33;paint-order:stroke fill}
.vpin{position:absolute;z-index:9;left:0;top:0;width:0;height:0;visibility:hidden}
.vpin .pt{position:absolute;left:-14px;top:-14px;width:28px;height:28px;border-radius:50%;background:#ff2a3d;border:5px solid #fff;box-shadow:0 0 16px #ff2a3d}
.vpin .ln{position:absolute;left:0;top:-3px;height:6px;background:#fff;transform-origin:0 50%;box-shadow:0 3px 0 rgba(0,0,0,.5)}
.vpin .tx{position:absolute;white-space:nowrap;background:#000;color:#fff;font:400 58px/1 VT323,monospace;padding:8px 18px 10px;transform-origin:0 100%;
  text-transform:uppercase;text-shadow:-2px 0 rgba(255,40,80,.6),2px 0 rgba(40,220,255,.6);border-left:8px solid var(--ac,#ffcf3a)}
.vpin .tx small{display:block;font-size:38px;color:#ffcf3a;margin-bottom:2px}
"""

PINJS = r"""
const _eb=p=>{const c=1.9,c3=c+1;return 1+c3*Math.pow(p-1,3)+c*Math.pow(p-1,2)},_k=(t,a,d)=>_c((t-a)/d);
const _PIN=[...document.querySelectorAll('.vpin')].map(e=>[e,+e.dataset.a,+e.dataset.b,JSON.parse(e.dataset.p),+e.dataset.dx,+e.dataset.dy]);
const _pins=t=>{for(const [e,a,b,p,dx,dy] of _PIN){if(t<a||t>=b||!window.__proy){e.style.visibility='hidden';continue}e.style.visibility='visible';
  const [x,y]=window.__proy(p);e.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`;
  const pt=e.children[0],ln=e.children[1],tx=e.children[2];
  const tw=tx.offsetWidth,th=tx.offsetHeight;let lx=Math.min(930-tw,Math.max(50,x+dx))-x,ly=Math.min(1290,Math.max(300+th,y+dy))-y;
  const ex=Math.min(Math.max(0,-lx),tw)+lx,L=Math.hypot(ex,ly);const pi=_k(t,a,.45);
  pt.style.transform=`scale(${Math.max(0,_eb(Math.min(1,pi/.4)))})`;
  ln.style.width=L+'px';ln.style.transform=`rotate(${Math.atan2(ly,ex)}rad) scaleX(${_c((pi-.15)/.35)})`;
  tx.style.left=lx+'px';tx.style.top=(ly-th)+'px';tx.style.clipPath=`inset(0 ${(100-100*_c((pi-.45)/.3)).toFixed(1)}% 0 0)`}};
// el mundo sigue a la cinta: rebobina, se congela en la pausa
const TW=T=>T>=__REW0__&&T<__REW1__?__REW0__-(T-__REW0__)*__RV__:T>=__PAU0__&&T<__PAU1__?__PAU0__:T;
const _vs=window.__seek,_vl=window.__listo;
window.__seek=s=>{const ms=Math.floor(s*1000/_Q+1e-6)*_Q,TT=S0+ms/1000;window.__T=TT;window.__u3&&window.__u3(TW(TT));_pins(TT);_vs(s)};
window.__listo=_vl.then(()=>window.__c3).then(()=>window.__seek(0));
""".replace('__REW0__', str(REW0)).replace('__REW1__', str(REW1)).replace('__RV__', str(RV)).replace('__PAU0__', str(PAU0)).replace('__PAU1__', str(PAU1))


def pin(t0, t1, p, txt, sub='', dx=110, dy=-150, ac=ORO):
    """Etiqueta de cinta clavada al punto 3D p (se reproyecta en cada cuadro); t0/t1 en segundos del video final."""
    return (f'<div class="vpin" data-a="{t0:.2f}" data-b="{t1:.2f}" data-p="{json.dumps(p)}" data-dx="{dx}" data-dy="{dy}" style="--ac:{ac}">'
            f'<i class="pt"></i><i class="ln"></i><div class="tx">{f"<small>{sub}</small>" if sub else ""}{txt}</div></div>')


def pagina(S0, S1, body, glitches=(), cinta=CINTA, vel=200, cinta_fin=None, **kw):
    """Página opaca: diorama 3D dentro de #scn (tiembla y se tuerce con la cinta) + texto de noticiero + ruido/OSD encima."""
    V.nueva(S0)
    deco = ticker(cinta, 1600, S0, cinta_fin, vel, color='#fff', fondo='rgba(5,10,50,.85)')
    c = V.cinta('<div id="c3"></div>' + body + deco, round(S1 - S0, 3), S0, fondo='#c9c2b6', glitches=glitches, modos=MODOS, fechas=FECHAS, reloj=RELOJ, **kw)
    return (f'<!doctype html><html><head><meta charset="utf-8">{V.FONTS}{Q.FONTS}<style>{V.BASE}{CSS}</style>'
            f'{Q.runtime(MUNDO, S0, pr=1, post=POST)}</head><body>\n{c["html"]}\n<script>{c["js"]}{PINJS}</script></body></html>')


def p1():
    S0, S1 = 0.0, 8.95; V.nueva(S0)
    b = (urgente(0.0, 5.45, y=300)
         + caja('UNA EMPRESA PERDIÓ', 70, 400, 0.12, 5.45, fx='wipe', cls='nr', st='font-size:54px;padding:14px 28px')
         + num([[1.54, 0], [1.56, 470_000_000, 1.3]], 56, 500, 124, 1.54, 5.45, f='m', color=ROJO, cls='tt ca ol')
         + nr('DE DÓLARES', 70, 640, 62, 3.26, 5.45, color=ORO, cls='ol')
         + caja(f'<div class="nr" style="font-size:34px;color:{ORO}">EN SOLO</div>'
                f'<div class="vt" style="font-size:120px;line-height:.9"><span data-n=\'[[4.18,0],[4.2,2700,1.0]]\' data-f="ms">00:00</span></div>'
                f'<div class="nr" style="font-size:34px">MINUTOS</div>', 640, 640, 4.02, 5.45, w=290)
         + cintillo('EN VIVO', 'PÉRDIDA MILLONARIA EN 45 MINUTOS', 0.6, 5.45, y=1130)
         # ¿la razón?
         + caja('¿LA RAZÓN?', 70, 320, 5.50, S1, fx='pop', cls='tt', st='font-size:110px')
         + pin(T['servidor'] + .25, S1, [-12, 2.4, 12], 'UN SERVIDOR', 'la causa', dx=170, dy=-240, ac=ROJO)
         + caja(f'<span class="led r on" style="display:inline-block;width:22px;height:22px;margin-right:12px"></span>SIN ACTUALIZAR', 500, 1010, 8.12, S1,
                fx='flip', cls='rojo tt', st='font-size:40px')
         + cintillo('LA CAUSA', 'UN SERVIDOR QUE NADIE ACTUALIZÓ', 6.6, S1, y=1130))
    return pagina(S0, S1, b, glitches=[(5.45, .3, .7)], entra=False)


def p2():
    S0, S1 = 8.95, 21.65; V.nueva(S0)
    b = (caja(f'<div class="vt" style="font-size:52px;color:{ORO}">1 AGO.</div><div class="tt" style="font-size:130px">2012</div>', 70, 300, 9.55, 15.45)
         + caja('KNIGHT CAPITAL', 70, 560, 10.68, 15.45, fx='slider', cls='oro tt', st='font-size:72px')
         + pin(T['knight'] + .2, 15.45, [-7.6, 8.9, -6.2], 'KNIGHT CAPITAL', 'la empresa', dx=60, dy=-120)
         + cintillo('PERFIL', 'UNO DE LOS GIGANTES DE LA BOLSA EN EE.UU.', 11.7, 15.4, y=1130)
         # sistema nuevo + interruptor
         + caja('SISTEMA NUEVO', 70, 320, 15.87, S1, cls='tt', st='font-size:62px')
         + el('ESTRENO', 730, 336, 16.2, S1, 'blink', cls='cj rojo nr', st='font-size:40px;padding:10px 20px')
         + pin(T['interruptor'], S1, [1.4, 2.2, -8.8], 'INTERRUPTOR', 'para prenderlo', dx=120, dy=-200, ac=ROJO)
         + el('', 70, 860, 19.97, S1, 'zoom', .3, w=620, h=220, cls='crt')
         + vt('if (FLAG == ON) {<br>&nbsp;&nbsp;arranca(NUEVO);<br>}', 110, 900, 54, 20.1, S1, color=AMBAR, r=28, cls='amb')
         + cintillo('EL PLAN', 'UN INTERRUPTOR QUE YA EXISTÍA', 18.6, S1, y=1130))
    return pagina(S0, S1, b, glitches=[(15.45, .28, .6)])


def p3():
    S0, S1 = 21.65, 31.5; V.nueva(S0)
    viejo = ('<div class="tt" style="font-size:60px">POWER PEG</div>'
             '<div class="vt" style="font-size:44px;color:#ddd">PROGRAMA VIEJO</div>')
    b = (tt('EL PROBLEMA', 70, 320, 112, 21.70, REW0, color=ROJO, cls='ol')
         + nr('AÑOS ANTES…', 70, 470, 72, 23.95, 26.25, color=ORO, cls='ol')
         + caja('PRENDÍA OTRO PROGRAMA', 70, 320, 25.27, 26.32, cls='tt', st='font-size:54px')
         # uno viejo, apagado desde 2003
         + tt('UNO VIEJO', 70, 320, 112, 26.32, S1, color='#e8ecf7', cls='ol')
         + pin(T['viejo'] + .3, 30.8, [.9, -.6, 4.6], 'POWER PEG', 'programa viejo', dx=170, dy=200)
         + caja(viejo, 560, 470, 27.91, 28.71, fx='flip', st='--c1:#8a8f9e;--c2:#3c404c')
         + tt('APAGADO DESDE 2003', 70, 470, 70, 28.71, S1, color=ORO, cls='ol')
         + caja('NUNCA LO BORRARON', 70, 1130, 30.05, S1, fx='flip', cls='rojo tt', st='font-size:50px')
         + cintillo('OJO', 'EL INTERRUPTOR PRENDÍA OTRO PROGRAMA', 21.75, REW0, y=1130))
    return pagina(S0, S1, b, glitches=[(REW1 - .05, .32, .9)])


def p4():
    S0, S1 = 31.5, 44.9; V.nueva(S0)
    b = (caja('ACTUALIZACIÓN', 70, 320, 31.57, 37.65, cls='tt', st='font-size:62px')
         + num([[33.47, 8], [35.45, 7, .15]], 70, 450, 120, 33.47, 37.65, suf=' / 8', cls='tt ca ol')
         + nr('SERVIDORES LISTOS', 70, 585, 52, 33.6, 37.65, cls='ol')
         + pin(T['uno'], 37.65, [9.6, 2.3, 4.0], 'SERVIDOR #8 · v1', 'se les pasó', dx=-420, dy=150, ac=ROJO)
         + caja('SE LES PASÓ', 70, 1000, 36.69, 37.65, fx='flip', cls='rojo tt', st='font-size:50px')
         # abre la bolsa
         + tt('9:30 AM', 70, 320, 140, 37.73, 41.9, color=ORO, cls='ol')
         + nr('ABRE LA BOLSA', 70, 465, 64, 38.0, 41.9, cls='ol')
         + pin(T['prende'], 40.25, [1.4, 2.0, -8.7], 'FLAG: ON', 'interruptor', dx=90, dy=-200, ac='#69ff7d')
         + pin(T['olvidado'] - .3, 41.55, [9.6, 2.3, 4.0], 'SERVIDOR OLVIDADO', 'despierta al viejo', dx=-420, dy=360, ac=ROJO)
         + pin(T['despierta'] + .2, S1, [.9, -.3, 4.6], '¡DESPIERTA!', 'power peg', dx=130, dy=-330, ac=ROJO)
         + caja('POWER PEG: ACTIVO', 70, 1000, 42.1, S1, fx='flip', cls='rojo tt', st='font-size:50px')
         + cintillo('ALERTA', 'EL PROGRAMA VIEJO DESPIERTA', 43.3, S1, y=1130))
    return pagina(S0, S1, b, glitches=[(37.65, .3, .8), (41.95, .35, .5)])


def p5():
    S0, S1 = 44.9, 57.2; V.nueva(S0)
    b = (caja('COMPRA CARO ▲', 70, 320, 45.82, 49.4, fx='pop', cls='rojo tt', st='font-size:60px')
         + caja('VENDE BARATO ▼', 70, 445, 47.0, 49.4, fx='pop', cls='tt', st='font-size:60px')
         + tt('SIN PARAR', 470, 575, 92, 48.28, 49.4, color=ROJO, sk=10, cls='ol')
         + caja(f'<div class="vt" style="font-size:44px;color:#cfd6ff">PÉRDIDA</div>'
                f'<span data-n=\'[[45.2,0],[45.25,260000000,4.2]]\' data-f="m" class="vt" style="font-size:72px;color:{ROJO}">$0</span>', 70, 1000, 45.18, 49.4, w=470, fx='wipe')
         # 97 correos antes de abrir
         + tt('Y LO PEOR…', 70, 320, 100, 49.72, S1, color=ORO, cls='ol')
         + caja('ANTES DE ABRIR · 8:01 AM', 70, 450, 50.19, S1, fx='wipe', cls='vt', st='font-size:54px;padding:10px 24px')
         + el(f'<span data-n=\'[[52.67,0],[52.7,97,1.2]]\' data-f="i">0</span><span style="font-size:.45em"> CORREOS</span>', 70, 560, 52.67, S1, 'pop', cls='tt',
              st=f'font-size:110px;color:#fff;background:{ROJO};border-radius:90px;padding:6px 38px;box-shadow:0 0 0 6px #fff,0 12px 0 rgba(0,0,0,.4)')
         + pin(T['avisando'], S1, [13.8, 1.3, -6.4], 'POWER PEG DISABLED', 'asunto', dx=-420, dy=-130, ac=ROJO)
         + cintillo('AVISO', '97 CORREOS: ALGO ANDABA MAL', 54.62, S1, y=1130))
    return pagina(S0, S1, b, glitches=[(49.4, .3, .8)], cinta='COMPRA ▲  ·  VENDE ▼  ·  COMPRA ▲  ·  VENDE ▼  ·  KCG ▼▼  ·  ', vel=700)


def p6():
    S0, S1 = 57.2, 68.5; V.nueva(S0)
    b = (tt('NADIE', 70, 330, 200, 57.30, PAU1, cls='ol')
         + tt('LOS LEYÓ.', 70, 540, 120, 57.49, PAU1, color=ORO, cls='ol')
         + el('97 NO LEÍDOS', 70, 1000, 57.7, PAU1, 'blink', cls='vt amb', st='font-size:84px;background:#000;padding:0 18px')
         # final
         + caja('SISTEMA APAGADO', 70, 320, 59.34, 64.9, cls='tt', st='font-size:58px')
         + num([[59.3, 260_000_000], [60.47, 470_000_000, 1.2]], 56, 440, 112, 60.05, 64.9, f='m', color=ROJO, cls='tt ca ol')
         + nr('PERDIDOS EN 45 MINUTOS', 70, 575, 54, 60.8, 64.9, color=ORO, cls='ol')
         + caja('VENDIDA', 520, 980, 63.24, 64.9, cls='rojo tt', st='font-size:96px')
         + pin(T['vendida'] + .3, 64.9, [-7.6, 9.6, -6.2], 'KNIGHT CAPITAL', 'terminó vendida', dx=-40, dy=-140, ac=ROJO)
         + cintillo('FINAL', 'LA EMPRESA TERMINÓ VENDIDA', 63.3, 64.9, y=1130)
         # la lección: bórralo (● REC)
         + tt('LA LECCIÓN', 70, 320, 110, 65.0, S1, color=ORO, cls='ol')
         + caja('¿CÓDIGO VIEJO APAGADO<br>«POR SI ACASO»?', 70, 460, 65.56, S1, fx='wipe', cls='tt', st='font-size:52px;line-height:1.05')
         + pin(T['codigo'] + .2, 67.7, [.9, -.3, 4.6], 'CÓDIGO VIEJO', 'power peg', dx=140, dy=-280)
         + caja(f'<span class="led r on" style="display:inline-block;width:30px;height:30px;margin-right:18px"></span>BÓRRALO', 70, 1000, 67.75, S1,
                fx='pop', cls='rojo tt', st='font-size:84px'))
    return pagina(S0, S1, b, glitches=[(PAU0, .2, .5), (PAU1 - .05, .32, .8), (64.9, .3, .7), (67.75, .25, .5)])


def p7():
    S0, S1 = 68.5, FIN; V.nueva(S0)
    tarjeta = (el('', 0, 0, 73.35, None, w=1080, h=1920, st=f'background:{V.AZUL}')
               + tt('ARCHIVO', 100, 620, 170, 73.4, None, color=ORO, fx='zoom', d=.25)
               + vt('#01 · KNIGHT CAPITAL', 110, 810, 72, 73.55, None, r=60)
               + caja('SÍGUEME PARA MÁS HISTORIAS', 100, 940, 73.8, None, cls='tt', st='font-size:46px'))
    b = (caja('¿SUBES CAMBIOS<br>A MANO?', 70, 320, 68.61, 73.35, cls='tt', st='font-size:70px;line-height:1.02')
         + caja(f'<div class="vt" style="font-size:46px;color:#cfd6ff">DEPLOY MANUAL</div>'
                f'<div style="width:560px;height:46px;border:3px solid #fff;padding:4px;background:#000;margin:8px 0">'
                f'<div data-pr=\'[[69.7,0],[72.4,0.25,2.6],[72.53,1,0.5]]\' style="height:100%;width:0;background:repeating-linear-gradient(90deg,#46e6ff 0 18px,transparent 18px 24px)"></div></div>'
                f'<div class="vt" style="font-size:50px"><span data-n=\'[[69.9,0],[72.4,2,2.4],[72.53,8,0.5]]\' data-f="i">0</span> / 8 SERVIDORES</div>',
                70, 560, 69.7, 73.35, w=640, fx='wipe')
         + nr('HOY ES UN BUEN DÍA PARA…', 70, 900, 58, 71.02, 73.35, color=ORO, cls='ol')
         + caja('AUTOMATIZARLO ▶▶', 70, 1000, 72.53, 73.35, fx='pop', cls='oro tt', st='font-size:70px')
         + tarjeta)
    return pagina(S0, S1, b, glitches=[(73.35, .3, 1)], cinta_fin=73.35, sale=False)


ESCENAS = [('p1-gancho', 0.0, 8.95, p1), ('p2-knight', 8.95, 21.65, p2), ('p3-viejo', 21.65, 31.5, p3), ('p4-despierta', 31.5, 44.9, p4),
           ('p5-correos', 44.9, 57.2, p5), ('p6-borralo', 57.2, 68.5, p6), ('p7-cierre', 68.5, FIN, p7)]


def main():
    ids = sys.argv[1:]
    G = json.load(open(os.path.join(VOZ, 'grupos.json')))
    paginas = []
    for pid, a, b, f in ESCENAS:
        fin = b if b >= FIN else round(b + COLA, 2)   # cada página sigue .1 s bajo la siguiente: el corte cae dentro del salto de tracking
        paginas.append((pid, a, fin, b, f()))
    paginas.append(('sub', 0.0, FIN, FIN, V.subtitulos(G, FIN, ocultar=[(57.2, PAU1), (73.35, FIN)])))
    lote, ovs = [], []
    for pid, a, fin, b, html in paginas:
        ruta = os.path.join(WORK, f'{pid}.html')
        open(ruta, 'w').write(html)
        lote.append(dict(html=ruta, dur=round(fin - a, 3), out=os.path.join(OUT, f'{PRE}{pid}.webm')))
        ovs.append(dict(file=f'{REL}/{PRE}{pid}.webm', html=f'{REL}/_html-vhsmaqueta/{pid}.html', start=a, end=round(min(fin, FIN), 2),
                        trimIn=0, scale=1, position='center'))
    if ids:
        lote = [x for x in lote if any(os.path.basename(x['html']).startswith(i) for i in ids)]
    else:
        json.dump(ovs, open(os.path.join(OUT, 'overlays-vhsmaqueta.json'), 'w'), indent=2, ensure_ascii=False)
    nombre = 'lote-vhsmaqueta.json' if not ids else '_lote-vhsmaqueta-parcial.json'
    json.dump(lote, open(os.path.join(OUT, nombre), 'w'), indent=2, ensure_ascii=False)
    print(f'{len(paginas)} páginas en {WORK}')
    if os.environ.get('SOLO_HTML'):
        return
    subprocess.run(['node', CAP, '--lote', os.path.join(OUT, nombre)], check=True)


if __name__ == '__main__':
    main()
