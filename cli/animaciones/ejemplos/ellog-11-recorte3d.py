"""El Log #11 · Mac Studio M5 Ultra con 512 GB · edición «Recorte 3D»: primera plana de papel (titulares que golpean, marcatextos,
tachones, sellos, tickets y recortes con cinta, 12 cps) + la Mac Studio en 3D fiel (macstudio3d.py: aluminio con reflejos, manzana,
puertos del frente y rejilla de atrás) y piezas de cartón (tarjetas gráficas, laptop del homelab).
Cuatro comparaciones: pestañas de Chrome · memoria unificada (DeepSeek R1 de ~400 GB) · precio de la RAM vs laptops · velocidad.
Arriba, cabecera de periódico con cintillo rojo (la cinta de El Log). Tiempos = noticias/11/voz/voz-editada.wav (136.91 s).
Uso: python3 ejemplos/ellog-11-recorte3d.py [ids…]   (SOLO_HTML=1 para revisar; si no, captura en lote)
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import recorte as K
import ellog_gloss as G
import macstudio3d as M
from recorte import titular, tacha, subraya, circulo, flecha, recorte, nota, sello, ticket, numero, N, logo, mano, fase, palomita, marca

HERE = os.path.dirname(os.path.abspath(__file__))
CAP = os.path.join(HERE, '..', 'capturar.ts')
OUT = os.path.abspath(os.environ.get('SALIDA', os.path.expanduser('~/Documents/Videos/noticias/11/animaciones')))
REL = os.environ.get('REL', 'noticias/11/animaciones')
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 137.4
TOP = 330          # primer renglón útil (debajo de la cabecera)
PIEZAS = []


def escena(pid, start, end, body, fondo='papel', css='', ac='var(--rojo)', sigue=True, seed=1, js3d=None, entra=True):
    if sigue:
        end += K.COLA
    PIEZAS.append((pid, start, end, K.page(CSS + css, body, round(end - start, 2), S0=start, fondo=fondo, seed=seed, ac=ac, entra=entra,
                                          js3d=LIB3D + js3d if js3d else None)))


SVG = {n: G.svgpath(n) for n in ('apple', 'deepseek')}
LIB3D = M.MAC_JS + 'const SVG=' + json.dumps(SVG) + r""";
// aparece cayendo con rebote en t0 (escala) y se va barriendo con la hoja en tx
const entra=(o,t,t0,d=.5)=>{const q=P.eb(P.k(t,t0,d));o.visible=t>=t0;o.scale.setScalar(Math.max(.001,q));return q};
// tarjeta gráfica de cartón: tablero verde, carcasa negra y dos ventiladores
const grafica=(w)=>{const G=new THREE.Group(),h=w*.42,d=w*.1;
 const pcb=new THREE.Mesh(new THREE.BoxGeometry(P.u(w),P.u(h),P.u(d*.25)),P.papel('#1f6b3a'));pcb.position.z=P.u(-d*.4);G.add(pcb);
 const cv=new THREE.Mesh(new THREE.BoxGeometry(P.u(w*.96),P.u(h*.9),P.u(d*.7)),P.papel('#2a2b30'));G.add(cv);
 for(const x of[-.24,.24]){const f=new THREE.Mesh(new THREE.CylinderGeometry(P.u(h*.36),P.u(h*.36),P.u(d*.2),32),P.papel('#121215'));f.rotation.x=Math.PI/2;f.position.set(P.u(w*x),0,P.u(d*.38));G.add(f);
  const c=new THREE.Mesh(new THREE.CylinderGeometry(P.u(h*.1),P.u(h*.1),P.u(d*.24),20),P.papel('#c9c9cf'));c.rotation.x=Math.PI/2;c.position.copy(f.position);G.add(c);G.userData['f'+x]=f}
 const pt=new THREE.Mesh(new THREE.BoxGeometry(P.u(w*.18),P.u(h*.06),P.u(d*.5)),P.papel('#c9a26b'));pt.position.set(P.u(-w*.2),P.u(-h*.5),P.u(-d*.3));G.add(pt);
 return P.sombra(G)};
"""

CSS = """
.chip{width:100%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;color:#f3eee4;
  background:radial-gradient(circle at 30% 25%,#3a3b40,#16171a 70%);box-shadow:inset 0 0 0 6px #55575e}
.chip svg{width:96px;height:96px;fill:#f3eee4}
.tab{position:absolute;width:180px;height:64px;border-radius:16px 16px 0 0;background:#fbf8f1;box-shadow:0 6px 10px rgba(0,0,0,.25);display:flex;align-items:center;gap:8px;
  padding:0 12px;font-weight:700;font-stretch:75%;font-size:24px;color:#6b665c;opacity:0;animation:cae .4s cubic-bezier(.2,1.4,.4,1) var(--d) both}
.tab i{width:22px;height:22px;border-radius:50%;flex-shrink:0;background:conic-gradient(#db4437 0 120deg,#f4c20d 0 240deg,#0f9d58 0);position:relative}
.tab i:after{content:'';position:absolute;inset:6px;border-radius:50%;background:#4285f4;box-shadow:0 0 0 2px #fff}
.chrome{width:100%;height:100%;border-radius:50%;background:conic-gradient(from -60deg,#db4437 0 120deg,#f4c20d 0 240deg,#0f9d58 0);position:relative}
.chrome:after{content:'';position:absolute;inset:30%;border-radius:50%;background:#4285f4;box-shadow:0 0 0 14px #fff}
.barra{position:relative;height:84px;background:#e8e1d2;box-shadow:inset 0 0 0 5px #171513}
.barra b{position:absolute;left:5px;top:5px;bottom:5px;width:0;background:var(--c,#e3342a);animation:llena var(--dd,1s) cubic-bezier(.3,0,.2,1) var(--d) forwards}
@keyframes llena{to{width:var(--w)}}
.cel{position:absolute;font-size:62px;line-height:1;animation:sello .3s cubic-bezier(.3,1.7,.5,1) var(--d) both;--r:0deg}
.mini{position:absolute;width:150px;height:150px;border-radius:50%;background:var(--bg,#fff);display:flex;align-items:center;justify-content:center;
  font-weight:900;font-stretch:62%;font-size:96px;color:#fff;box-shadow:0 0 0 9px #fff,0 16px 22px rgba(0,0,0,.3);animation:pega .38s cubic-bezier(.3,1.6,.5,1) var(--d) both}
"""


def caja(txt, size=96, extra=''):
    return f'<div style="font-weight:900;font-stretch:62%;font-size:{size}px;line-height:.88;text-transform:uppercase;{extra}">{txt}</div>'


def ser(txt, size=48, extra=''):
    return f'<div class="ser" style="font-size:{size}px;line-height:1.05;{extra}">{txt}</div>'


def barra(w_pct, A, t, color='var(--rojo)', dur=1.0):
    return f'<div class="barra"><b style="--w:calc({w_pct}% - 10px);--d:{A(t)};--c:{color};--dd:{dur}s"></b></div>'


def mini(x, y, txt, A, t, bg='#e3342a'):
    return f'<div class="mini" style="left:{x}px;top:{y}px;--bg:{bg};--r:{(-1) ** int(x) * 5}deg;--d:{A(t)}">{txt}</div>'


# ───────── 0:00 · correr una IA gigante en tu casa con esta Mac cuesta hasta $556,000 pesos | ¿programas con IA? 4 comparaciones
S = 0.0; A = K.at(S)
f1 = (titular(['Correr una IA', '*gigante*', 'en tu casa'], A, .05, x=6.75, top=TOP, size=140, seed=1)
      + numero(70, 770, N([(0, 0), (3.95, 556000, 1.6)], f='c', pre='$'), A, 3.9, size=200)
      + mano(620, 820, 'pesos 😳', A, 5.92, size=74)
      + subraya(80, 960, 700, A, 5.6, grosor=12))
f2 = (titular(['¿Programas', 'con *IA*?'], A, 6.95, top=TOP, size=160, seed=2)
      + nota(700, 640, 'esta Mac<br>te interesa', A, 8.5, rot=4, w=300, size=56)
      + mano(80, 720, 'te la explico en…', A, 9.7, size=66)
      + mano(80, 815, '4 comparaciones', A, 10.6, size=80, color='var(--azul)')
      + mini(80, 1010, '1', A, 10.6) + mini(290, 1010, '2', A, 10.75, '#2457e6') + mini(500, 1010, '3', A, 10.9, '#17a35a') + mini(710, 1010, '4', A, 11.05, '#171513'))
escena('e00-gancho', S, 12.9, fase(f1, A, sale=6.8) + fase(f2, A, entra=6.9), seed=1, entra=False, js3d=r"""
const m=macstudio(560);P.at(m,540,1430,P.u(200));scene.add(m);
return t=>{entra(m,t,2.15,.55);m.rotation.set(.38,-.45+.18*Math.sin(t*.7),0)}""")

# ───────── 0:13 · Apple ya vende la Mac Studio con 512 GB de RAM | al máximo $29,799 dólares ≈ $556 mil pesos (en México puede ser distinto)
#                  | chip M5 Ultra · se pide desde el 28 de octubre · antes llegaba a 256 GB
S = 12.9; A = K.at(S)
f1 = (titular(['Apple ya vende', 'la *Mac Studio*'], A, 13.29, x=19.5, top=TOP, size=130, seed=3)
      + logo('apple', 840, 600, 140, A, 13.4, sale=19.5, rot=8, bg='#171513', color='#ffffff')
      + numero(90, 1330, N([(0, 0), (15.03, 512, 1.0)], suf=' GB'), A, 15.0, size=250)
      + sello(120, 1590, 'de memoria RAM', A, 17.75, size=60, rot=-5)
      + circulo(330, 1440, 560, 260, A, 18.15, grosor=10))
CONF = [('<i>›</i> chip M5 Ultra', 19.95, .4), ('<i>›</i> 512 GB de memoria', 20.4, .4), ('<i>›</i> 16 TB de almacenamiento', 20.85, .5)]
f2 = (titular(['Con todo al', '*máximo*'], A, 19.7, x=33.7, top=TOP, size=140, seed=4)
      + ticket(90, 610, 620, CONF, A, rot=-1.5, size=34, sale=33.7)
      + numero(80, 900, N([(0, 0), (21.98, 29799, 1.3)], f='c', pre='$'), A, 21.95, size=210)
      + mano(700, 990, 'dólares', A, 23.44, size=76)
      + recorte(80, 1150, 600, 170, caja('≈ $' + N([(0, 0), (25.1, 556, 1.0)]) + ' mil pesos', 74, 'white-space:nowrap'), A, 24.75, rot=-2, seed=21, pad='44px 40px', sale=33.7)
      + mano(110, 1340, 'al tipo de cambio de hoy', A, 26.9, size=56)
      + nota(690, 1130, '¿Precio en México? puede ser distinto', A, 29.5, rot=5, w=330, size=50, color='#ffd0dc', sale=33.7))
f3 = (titular(['Trae el chip', '*M5 Ultra*'], A, 33.88, top=TOP, size=150, seed=5)
      + recorte(640, 640, 360, 360, f'<div class="chip">{G.logo("apple", "#f3eee4")}{caja("M5 Ultra", 70)}</div>', A, 34.4, rot=4, seed=22, cinta=False, pad='0')
      + mano(90, 680, 'se pide desde el', A, 35.65, size=62)
      + sello(80, 790, '28 de octubre', A, 36.78, size=58, rot=-5)
      + recorte(80, 1060, 470, 160, caja('Antes: 256 GB', 74), A, 39.4, rot=-2, seed=23, pad='40px 34px')
      + tacha(100, 1160, 420, A, 40.6, grosor=13)
      + recorte(520, 1110, 470, 160, caja('Ahora: <span style="color:var(--rojo)">512 GB</span>', 74), A, 41.3, rot=3, seed=24, pad='40px 34px')
      + palomita(890, 1060, 90, A, 41.9))
escena('e01-noticia', S, 43.3, fase(f1, A, sale=19.5) + fase(f2, A, entra=19.6, sale=33.7) + fase(f3, A, entra=33.8), fondo='cuad', seed=2, js3d=r"""
const m=macstudio(620);scene.add(m);
return t=>{entra(m,t,13.6,.6);
 // 13.6–19.5: al centro y da la vuelta para enseñar la rejilla de atrás · 19.6+: se hace a un lado (abajo a la derecha)
 const q=P.eio(P.k(t,19.55,.6)),gx=540+(830-540)*q,gy=1010+(1560-1010)*q,s=1-.42*q;
 P.at(m,gx,gy,P.u(220*s));if(t>=13.6)m.scale.setScalar(s*Math.max(.001,P.eb(P.k(t,13.6,.6))));
 const vuelta=P.eio(P.k(t,14.6,2.6))*Math.PI*2;m.rotation.set(.36,-.5+vuelta+.12*Math.sin(t*.8),0)}""")

# ───────── 0:43 · 1) con 512 GB, unas 3,500 pestañas de Chrome · por fin Chrome tendrá toda la RAM que pide
S = 43.3; A = K.at(S)
TABS = ''.join(f'<div class="tab" style="left:{60 + (i % 5) * 190 + (i // 5 % 2) * 40}px;top:{690 + (i // 5) * 82}px;--d:{A(45.9 + i * .08)};transform:rotate({(i * 37 % 9) - 4}deg)">'
               f'<i></i>Nueva pestaña</div>' for i in range(35))
b = (sello(70, TOP - 10, '1 · Primero', A, 43.55, size=58, rot=-4)
     + titular([N([(0, 0), (47.64, 3500, 1.0)], f='c'), '*pestañas*'], A, 44.85, top=TOP + 110, size=150, seed=6)
     + logo(None, 800, TOP + 110, 170, A, 49.57, rot=-8, bg='#ffffff', emoji='<div class="chrome" style="width:120px;height:120px"></div>')
     + TABS
     + recorte(90, 1310, 900, 230, ser('…así que por fin Chrome tendrá toda la RAM que pide', 60), A, 50.35, rot=-1.5, seed=25, pad='40px 44px')
     + mano(640, 1560, 'por fin 😅', A, 51.0, size=80))
escena('e02-chrome', S, 54.3, b, seed=3)

# ───────── 0:54 · 2) en una Mac la gráfica usa la misma memoria que todo lo demás → te cabe DeepSeek R1 (~400 GB comprimido)
#                  | en una PC necesitarías varias tarjetas gráficas
S = 54.3; A = K.at(S)
f1 = (sello(70, TOP - 10, '2 · Ya en serio', A, 54.56, size=58, rot=-4, color='#ff6b6b')
      + titular(['Una sola', '_memoria_', 'para todo'], A, 56.49, x=60.3, top=TOP + 110, size=140, seed=7)
      + recorte(90, 900, 380, 170, caja('CPU', 110, 'text-align:center'), A, 57.0, rot=-3, seed=26, pad='30px', sale=60.3)
      + recorte(610, 900, 380, 170, caja('Gráfica', 92, 'text-align:center'), A, 57.3, rot=3, seed=27, pad='30px', sale=60.3)
      + recorte(90, 1250, 900, 220, caja('Memoria unificada · 512 GB', 92, 'text-align:center'), A, 58.4, rot=-1, seed=28, cls='amarillo', pad='56px 30px', sale=60.3)
      + flecha(280, 1080, 400, 1240, A, 58.7, color='#ff6b6b') + flecha(800, 1080, 680, 1240, A, 58.9, color='#ff6b6b')
      + mano(600, 1500, 'la misma para todo', A, 59.3, size=62, color='#ffe14a'))
f2 = (titular(['Te cabe', '*DeepSeek R1*'], A, 60.44, x=68.4, top=TOP, size=150, seed=8)
      + logo('deepseek', 800, 640, 170, A, 62.0, sale=68.4, rot=6, bg='#4d6bfe', color='#ffffff')
      + mano(90, 700, 'un modelo de IA que comprimido…', A, 63.3, size=58, color='#f3eee4')
      + recorte(80, 900, 920, 330, caja('ocupa hasta ' + N([(0, 0), (66.85, 400, 1.0)]) + ' GB', 92, 'margin-bottom:26px') + barra(78, A, 66.85, dur=1.0)
                + '<div style="display:flex;justify-content:space-between;font-weight:800;font-stretch:75%;font-size:30px;margin-top:10px"><span>0</span><span>512 GB</span></div>',
                A, 63.9, rot=-1.5, seed=29, pad='44px 40px', sale=68.4)
      + sello(560, 1290, 'Sí cabe ✓', A, 67.6, size=70, rot=-6, color='#3ee08a'))
f3 = (titular(['En una PC:', 'varias *gráficas*'], A, 68.63, top=TOP, size=140, seed=9)
      + mano(90, 650, 'para poder llegar a esto', A, 72.2, size=62, color='#ffe14a'))
escena('e03-memoria', S, 74.6, fase(f1, A, sale=60.3) + fase(f2, A, entra=60.4, sale=68.4) + fase(f3, A, entra=68.5), fondo='negra',
       css='.negra .tt .sf{color:#ff6b6b}', ac='#ff6b6b', seed=4, js3d=r"""
const C=[[300,1000,70.4],[780,1000,70.65],[300,1330,70.9],[780,1330,71.15]].map(([x,y,t0],i)=>{const g=grafica(420);P.at(g,x,y,P.u(120));g.rotation.set(.5,(i%2?-.35:.35),0);scene.add(g);return [g,t0]});
return t=>{for(const [g,t0] of C){entra(g,t,t0,.5);g.rotation.z=.04*Math.sin(t*2+t0);for(const k in g.userData)g.userData[k].rotation.y=t*9}}""")

# ───────── 1:15 · 3) solo subirle la RAM a 512 GB ≈ 289 mil pesos | mi laptop del homelab: 9 mil, 16 GB | con ese dinero: unas 32
S = 74.6; A = K.at(S)
f1 = (sello(70, TOP - 10, '3 · Tercero', A, 74.9, size=58, rot=-4)
      + titular(['Solo subirle', 'la *RAM*'], A, 75.59, x=83.1, top=TOP + 110, size=150, seed=10)
      + ticket(90, 800, 640, [('<i>›</i> memoria: 256 GB → <b>512 GB</b>', 77.2, .6)], A, rot=-1.5, size=34, sale=83.1)
      + numero(80, 1010, N([(0, 0), (80.93, 289000, 1.2)], f='c', pre='$'), A, 80.9, size=210)
      + mano(720, 1100, 'pesos', A, 82.29, size=76)
      + mano(110, 1270, '(+$15,500 dólares en EE. UU.)', A, 81.6, size=52, color='var(--azul)'))
f2 = (titular(['Mi laptop', 'del *homelab*'], A, 83.28, x=86.75, top=TOP, size=150, seed=11)
      + recorte(90, 1380, 400, 170, caja(N([(0, 0), (84.99, 9000, .6)], f='c', pre='$'), 120, 'text-align:center'), A, 84.8, rot=-3, seed=30, pad='26px', sale=86.75)
      + recorte(590, 1380, 400, 170, caja('16 GB', 120, 'text-align:center'), A, 85.85, rot=3, seed=31, pad='26px', sale=86.75))
LAPS = ''.join(f'<span class="cel" style="left:{70 + (i % 8) * 120}px;top:{830 + (i // 8) * 110}px;--d:{A(87.95 + i * .045)}">💻</span>' for i in range(32))
f3 = (titular(['Con ese dinero:', 'unas <span class="sf">' + N([(0, 0), (88.61, 32, .5)]) + '</span>'], A, 86.87, top=TOP, size=150, seed=12)
      + LAPS
      + mano(560, 1300, '¡como esa!', A, 89.4, size=74))
escena('e04-precio', S, 91.6, fase(f1, A, sale=83.1) + fase(f2, A, entra=83.2, sale=86.75) + fase(f3, A, entra=86.85), seed=5, js3d=r"""
const lp=P.laptop(420,'#3a3c42','#6ea8ff');P.at(lp,560,1060,P.u(160));lp.rotation.set(.45,-.35,0);scene.add(lp);
return t=>{const q=entra(lp,t,83.5,.5);lp.userData.tapa.rotation.x=-1.85+1.65*P.eio(P.k(t,83.9,.6));P.barre(lp,t,86.75)}""")

# ───────── 1:32 · 4) velocidad: la generación pasada ~17–18 tokens/s · un token ≈ pedacitos de palabras
#                  | esta: se estima ~25 tokens/s · una IA más chica, aún más rápido · sin internet, sin pagar por pregunta
S = 91.6; A = K.at(S)
f1 = (sello(70, TOP - 10, '4 · Por último', A, 91.85, size=58, rot=-4)
      + titular(['La', '*velocidad*'], A, 92.84, x=100.0, top=TOP + 110, size=170, seed=13)
      + recorte(80, 820, 920, 380, caja('Generación pasada', 64, 'margin-bottom:8px') + ser('DeepSeek R1', 50, 'margin-bottom:20px')
                + barra(55, A, 97.3, color='#8a8579', dur=1.0)
                + caja(N([(0, 0), (97.53, 17, .6)]) + '–18 tokens/s', 80, 'margin-top:18px'), A, 94.0, rot=-1.5, seed=32, pad='40px 40px', sale=100.0)
      + mano(560, 1260, 'más o menos', A, 96.95, size=62))
TROZOS = ''.join(recorte(80 + i * 320, 980, 290, 150, caja(p, 84, 'text-align:center'), A, 102.6 + i * .2, rot=[-4, 3, -2][i], seed=33 + i, pad='34px 10px',
                         cls=['amarillo', 'crema', 'azul'][i], sale=104.5) for i, p in enumerate(['compu', 'tado', 'ra']))
f2 = (titular(['¿Un *token*?'], A, 100.16, x=104.5, top=TOP, size=170, seed=14)
      + recorte(170, 650, 740, 190, caja('computadora', 120, 'text-align:center'), A, 101.2, rot=-1, seed=36, pad='38px 20px', sale=102.5)
      + TROZOS
      + mano(140, 1200, 'pedacitos de palabras', A, 103.2, size=70))
f3 = (titular(['Esta: unos', '<span class="sf">' + N([(0, 0), (107.13, 25, .6)]) + '</span> tokens/s'], A, 104.67, top=TOP, size=140, seed=15)
      + sello(700, TOP + 280, 'estimado', A, 105.34, size=50, rot=8)
      + recorte(80, 720, 920, 340, caja('pasada · 17–18', 54, 'margin-bottom:8px') + barra(55, A, 105.8, color='#8a8579', dur=.6)
                + caja('M5 Ultra · ~25', 54, 'margin:18px 0 8px') + barra(78, A, 107.1, color='var(--verde)', dur=.9), A, 105.6, rot=-1, seed=37, pad='36px 40px 50px')
      + nota(90, 1080, 'IA más chica → aún más rápido', A, 109.4, rot=-4, w=400, size=56)
      + sello(560, 1110, 'Sin internet', A, 112.36, size=62, rot=5, color='var(--azul)')
      + sello(400, 1300, 'Sin pagar por pregunta', A, 113.4, size=46, rot=-4, color='var(--verde)'))
escena('e05-velocidad', S, 116.8, fase(f1, A, sale=100.0) + fase(f2, A, entra=100.1, sale=104.5) + fase(f3, A, entra=104.6), fondo='cuad', seed=6)

# ───────── 1:57 · ¿vives de correr IA gigante en tu máquina? puede tener sentido | ¿solo quieres probar? no la necesitas → empieza con una IA más chica
S = 116.8; A = K.at(S)
f1 = (titular(['¿Vives de correr', 'IA *gigante*?'], A, 117.07, x=121.95, top=TOP, size=140, seed=16)
      + mano(100, 680, 'en tu propia máquina', A, 119.0, size=66)
      + recorte(90, 800, 760, 170, caja('Puede tener sentido', 72, 'white-space:nowrap'), A, 120.5, rot=-2, seed=38, pad='44px 34px', sale=121.95)
      + palomita(870, 780, 140, A, 121.0))
f2 = (titular(['¿Solo quieres', '*probar*?'], A, 122.12, top=TOP, size=150, seed=17)
      + sello(80, 690, 'No la necesitas', A, 123.86, size=84, rot=-5)
      + nota(570, 860, 'Empieza con una IA más chica en tu compu', A, 125.42, rot=4, w=410, size=54))
escena('e06-veredicto', S, 129.6, fase(f1, A, sale=121.95) + fase(f2, A, entra=122.05), seed=7, js3d=r"""
const m=macstudio(500);P.at(m,560,1420,P.u(180));scene.add(m);
const lp=P.laptop(330,'#3a3c42','#6ea8ff');P.at(lp,280,1380,P.u(150));lp.rotation.set(.45,.35,0);scene.add(lp);
return t=>{entra(m,t,117.6,.55);m.rotation.set(.38,-.4+.15*Math.sin(t*.7),0);P.barre(m,t,121.95);
 entra(lp,t,126.1,.5);lp.userData.tapa.rotation.x=-1.85+1.65*P.eio(P.k(t,126.4,.6))}""")

# ───────── 2:10 · cierre: ¿qué correrías con esos 512 GB de RAM? (y «Sígueme» encima)
S = 129.6; A = K.at(S)
b = (titular(['¿Qué correrías', 'con *512 GB*?'], A, 129.83, top=TOP, size=150, seed=18)
     + mano(90, 680, 'cuéntame 👇', A, 131.2, size=70, color='#ffe14a'))
escena('e07-cierre', S, FIN, b, fondo='negra', css='.negra .tt .sf{color:#ff6b6b}', ac='#ff6b6b', sigue=False, seed=8, js3d=r"""
const m=macstudio(420);P.at(m,540,1000,P.u(160));scene.add(m);
return t=>{entra(m,t,130.4,.55);m.rotation.set(.4,-.5+t*.35,0)}""")

# ───────── «Sígueme»: nota adhesiva + comentario tecleado (transparente, sobre el cierre)
SEG_INI = 132.2
S = SEG_INI; A = K.at(S)
_r = 'DeepSeek R1 sin internet 😎'
SEG = (nota(570, 1250, '<div style="font-size:44px">Sígueme</div><div style="font-family:Archivo;font-weight:900;font-stretch:62%;font-size:84px;line-height:.9;text-transform:uppercase">El Log</div>'
            '<div style="font-size:40px;margin-top:6px">cada semana · Armando</div>', A, 132.3, rot=5, w=430, size=60)
       + sello(640, 1600, 'Seguir ✓', A, 133.4, size=60, rot=-4, color='var(--verde)')
       + recorte(60, 1280, 480, 330, '<div class="ser" style="font-size:40px;line-height:1.1">🖥️ ¿Qué correrías con 512 GB?</div>'
                 f'<div style="margin-top:18px;font-family:Caveat;font-weight:700;font-size:38px;color:var(--azul)">'
                 f'<span style="display:inline-block;white-space:nowrap;clip-path:inset(0 100% 0 0);animation:tip 1s steps({len(_r) + 1}) {A(134.0)} forwards">{_r}</span></div>',
                 A, 132.8, rot=-3, seed=41))
PIEZAS.append(('seguir', SEG_INI, FIN, K.page('', SEG, round(FIN - SEG_INI, 2), S0=SEG_INI, transparente=True)))

# ───────── cabecera de periódico + cintillo rojo (todo el video, encima de todo)
CORRIDO = ['Apple ya vende la Mac Studio con chip M5 Ultra y 512 GB de memoria unificada', 'Se pide desde el 28 de octubre',
           'Configuración máxima: $29,799 dólares', 'Pasar a 512 GB cuesta $15,500 dólares extra', 'Antes llegaba a 256 GB',
           'Precio oficial en México: por confirmar']
CAPS = [(0.0, 'Mac Studio 512 GB'), (12.9, 'La noticia'), (43.3, '1 · Pestañas'), (54.3, '2 · Memoria'), (74.6, '3 · Precio'),
        (91.6, '4 · Velocidad'), (116.8, '¿Te sirve?'), (129.6, 'Tu opinión')]
A = K.at(0)
CAPH = ''.join(f'<span class="cp" style="--d:{A(t)};{f"--x:{A(CAPS[i + 1][0])};" if i + 1 < len(CAPS) else ""}">{n}</span>' for i, (t, n) in enumerate(CAPS))
TICK = '<span>⚠</span>'.join(f'<span>{c}</span>' for c in CORRIDO)
CABE_CSS = """
.cab{position:absolute;left:0;right:0;top:0;height:250px;z-index:90;background:#f3ecdf;box-shadow:0 10px 24px rgba(0,0,0,.35);animation:cabIn .45s cubic-bezier(.2,1.3,.4,1) both}
.cab:before{content:'';position:absolute;inset:0;background:url("FIBRA");opacity:.45}
@keyframes cabIn{from{transform:translateY(-260px)}to{transform:none}}
.cab .mh{position:absolute;left:44px;right:44px;top:22px;height:108px;display:flex;align-items:flex-end;justify-content:space-between;border-bottom:5px double #171513;padding-bottom:6px}
.cab .lg{font-family:'Instrument Serif',serif;font-size:112px;line-height:.8;letter-spacing:-.02em}
.cab .lg i{color:var(--rojo)}
.cab .ed{text-align:right;font-weight:800;font-stretch:75%;text-transform:uppercase;font-size:24px;letter-spacing:.08em;line-height:1.3}
.cab .ed b{display:block;font-size:30px;color:var(--rojo)}
.cab .cp{position:absolute;right:44px;top:142px;font-weight:900;font-stretch:62%;font-size:40px;text-transform:uppercase;opacity:0;animation:capIn .3s steps(2) var(--d) forwards}
.cab .cp[style*="--x"]{animation:capIn .3s steps(2) var(--d) forwards,capOut .01s linear var(--x) forwards}
@keyframes capIn{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:none}}@keyframes capOut{to{opacity:0}}
.cab .ul{position:absolute;left:44px;top:146px;font-weight:900;font-stretch:62%;font-size:36px;text-transform:uppercase;color:#fff;background:var(--rojo);padding:2px 16px;
  animation:lat 1s steps(1) infinite}
@keyframes lat{50%{background:#171513}}
.tick{position:absolute;left:0;right:0;top:196px;height:54px;background:var(--rojo);overflow:hidden;display:flex;align-items:center}
.tick .mv{display:flex;gap:30px;white-space:nowrap;font-weight:800;font-stretch:80%;font-size:30px;color:#fff;text-transform:uppercase;animation:mv 70s linear infinite;padding-left:1080px}
@keyframes mv{to{transform:translateX(-100%)}}
""".replace('FIBRA', K.FIBRA)
CABE = (f'<div class="cab"><div class="mh"><div class="lg">El <i>Log</i></div><div class="ed"><b>Edición del día</b>N.º 11 · Apple</div></div>'
        f'<span class="ul">● Última hora</span>{CAPH}<div class="tick"><div class="mv">{TICK}<span>⚠</span>{TICK}</div></div></div>')
PIEZAS.append(('cabecera', 0.0, FIN, K.page(CABE_CSS, CABE, FIN, S0=0.0, transparente=True)))
PRE = 'ellr3d11-'

# ───────── tiempos: las escenas se escriben con los tiempos de la voz v1 (voz-editada-v1.wav); mapa-tiempos.json dice qué silencios se
# recortaron después ([inicio viejo, inicio nuevo, largo] por tramo). Cada pieza convierte su tiempo nuevo al viejo al buscar cuadro.
MAPA_F = os.path.expanduser('~/Documents/Videos/noticias/11/voz/mapa-tiempos.json')
MAPA = json.load(open(MAPA_F)) if os.path.exists(MAPA_F) else None


def nuevo(t):
    if not MAPA:
        return t
    m = [x for x in MAPA if x[0] <= t][-1]
    d = t - m[0]
    return round(m[1] + (d if m is MAPA[-1] else min(d, m[2])), 3)


def remapea(html, a):
    if not MAPA:
        return html
    js = (f'<script>(()=>{{const M={json.dumps(MAPA)},S0N={nuevo(a)},S0O={a};'
          'const inv=tn=>{let r=M[0];for(const m of M)if(tn>=m[1])r=m;return r[0]+(r===M[M.length-1]?tn-r[1]:Math.min(tn-r[1],r[2]))};'
          'const f0=window.__seek;window.__seek=s=>f0(inv(s+S0N)-S0O)})()</script>')
    return html.replace('</body>', js + '</body>')


PIEZAS = [(p, a, b_, remapea(h, a)) for p, a, b_, h in PIEZAS]

if __name__ == '__main__':
    solo = set(sys.argv[1:])
    lote = []
    for pid, a, b_, html in PIEZAS:
        if solo and pid not in solo:
            continue
        path = f'{WORK}/{pid}.html'
        open(path, 'w').write(html)
        lote.append({'html': path, 'dur': round(nuevo(b_) - nuevo(a), 2), 'out': f'{OUT}/{PRE}{pid}.webm'})
    if os.environ.get('SOLO_HTML'):
        print('\n'.join(f"html {p['html']} {p['dur']}" for p in lote))
    else:
        lj = f'{WORK}/lote.json'
        json.dump(lote, open(lj, 'w'), indent=1)
        subprocess.run(['node', CAP, '--lote', lj])
    if not solo:
        ovs = [{'file': f'{REL}/{PRE}{pid}.webm', 'html': f'{REL}/_html/{pid}.html', 'start': nuevo(a), 'end': round(nuevo(min(b_, FIN)), 2), 'trimIn': 0, 'scale': 1,
                'position': 'center'} for pid, a, b_, _ in PIEZAS]
        json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=2, ensure_ascii=False)
        print('overlays.json')
