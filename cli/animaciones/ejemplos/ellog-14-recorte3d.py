"""El Log #14 · Gemini 4 Carbon, el modelo que no puedes usar · edición «Recorte 3D»: tabla periódica de papel (Carbon y Argon) y
futbol de cartón (el refuerzo que salió en la foto pero no entró a la cancha). Efectos de sonido de cancha y de cámara en `sfx`.
Tiempos = noticias/14/voz/voz-editada.wav (76.08 s). Plantilla: ellog-12-recorte3d.py.
Uso: python3 ejemplos/ellog-14-recorte3d.py   (escribe HTML, lista.json, overlays.json y efectos.json; la captura va con granja.py)
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import recorte as K

OUT = os.path.expanduser('~/Documents/Videos/noticias/14/recorte')
REL = 'noticias/14/recorte'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 77.0
TOP = 330
PRE = 'ellr14-'
PIEZAS, sfx = [], []
N, fase = K.N, K.fase


def S(t, tipo, dur=None):
    sfx.append({'t': round(t, 3), 'tipo': tipo, **({'dur': round(dur, 3)} if dur else {})})


def titular(lineas, A, t, x=None, **kw):
    k = sum(len(re.sub(r'<[^>]+>', ' ', l).split()) for l in lineas)
    for i in range(k):
        S(t + i * .075, 'palabra')
    if any('_' in l for l in lineas):
        S(t + .4, 'marca')
    return K.titular(lineas, A, t, x=x, **kw)


def recorte(x, y, w, h, html, A, t, **kw):
    S(t, 'papel')
    return K.recorte(x, y, w, h, html, A, t, **kw)


def nota(x, y, html, A, t, **kw):
    S(t, 'papel')
    return K.nota(x, y, html, A, t, **kw)


def sello(x, y, txt, A, t, **kw):
    S(t, 'sello')
    return K.sello(x, y, txt, A, t, **kw)


def numero(x, y, html, A, t, **kw):
    S(t, 'golpe')
    return K.numero(x, y, html, A, t, **kw)


def mano(x, y, txt, A, t, **kw):
    S(t, 'lapiz', .3)
    return K.mano(x, y, txt, A, t, **kw)


def ticket(x, y, w, lineas, A, **kw):
    for _, t, d in lineas:
        S(t, 'teclas', d)
    return K.ticket(x, y, w, lineas, A, **kw)


def subraya(x, y, w, A, t, **kw):
    S(t, 'lapiz', .35)
    return K.subraya(x, y, w, A, t, **kw)


def tacha(x, y, w, A, t, **kw):
    S(t, 'lapiz', .4)
    return K.tacha(x, y, w, A, t, **kw)


def flecha(x1, y1, x2, y2, A, t, **kw):
    S(t, 'lapiz', .4)
    return K.flecha(x1, y1, x2, y2, A, t, **kw)


def palomita(x, y, s, A, t, **kw):
    S(t, 'palomita')
    return K.palomita(x, y, s, A, t, **kw)


def escena(pid, start, end, body, fondo='papel', css='', ac='var(--rojo)', sigue=True, seed=1, js3d=None, entra=True):
    if entra:
        S(start, 'hoja')
    if sigue:
        end += K.COLA
    PIEZAS.append((pid, start, round(end, 2), K.page(CSS + css, body, round(end - start, 2), S0=start, fondo=fondo, seed=seed, ac=ac, entra=entra,
                                                    js3d=LIB3D + js3d if js3d else None)))


def caja(txt, size=96, extra=''):
    return f'<div style="font-weight:900;font-stretch:62%;font-size:{size}px;line-height:.92;text-transform:uppercase;{extra}">{txt}</div>'


def ser(txt, size=48, extra=''):
    return f'<div class="ser" style="font-size:{size}px;line-height:1.05;{extra}">{txt}</div>'


def elemento(x, y, num, sim, nombre, A, t, color='#171513', s=1.0, rot=-3, sale=None):
    """Casilla de tabla periódica: Google nombra sus modelos con elementos."""
    w, h = int(330 * s), int(390 * s)
    html = (f'<div class="el" style="color:{color}"><span style="font-size:{int(44 * s)}px">{num}</span>'
            f'<b style="font-size:{int(190 * s)}px">{sim}</b><em style="font-size:{int(48 * s)}px">{nombre}</em></div>')
    return recorte(x, y, w, h, html, A, t, rot=rot, seed=30 + num, pad=f'{int(26 * s)}px {int(26 * s)}px', sale=sale)


def fila_bench(i, nombre, val, t, A, color):
    S(t, 'sube', .4)
    return (f'<div class="fb" style="top:{i * 104}px;--d:{A(t)}"><span class="etq">{nombre}</span>'
            f'<div class="bq"><b style="--w:{val * 2.4:.0f}%;--c:{color};--d:{A(t)}"></b></div><span class="val">{val:.1f}%</span></div>')


CSS = """
.el{display:flex;flex-direction:column;font-weight:900;font-stretch:62%;line-height:1}
.el b{font-weight:900;line-height:.92}.el em{font-style:normal;text-transform:uppercase}
.fb{position:absolute;left:0;right:0;height:92px;display:flex;align-items:center;gap:14px;opacity:0;animation:fbIn .01s steps(1) var(--d) forwards}
@keyframes fbIn{to{opacity:1}}
.fb .etq{flex:none;width:310px;font-weight:900;font-stretch:62%;font-size:44px;text-transform:uppercase;white-space:nowrap}
.fb .bq{flex:1;height:66px;background:#e8e1d2;box-shadow:inset 0 0 0 5px #171513;position:relative}
.fb .bq b{position:absolute;left:5px;top:5px;bottom:5px;width:0;background:var(--c);animation:llena .5s cubic-bezier(.3,0,.2,1) var(--d) forwards}
@keyframes llena{to{width:var(--w)}}
.fb .val{flex:none;width:130px;font-weight:900;font-stretch:62%;font-size:50px;text-align:right}
.lin{position:absolute;height:9px;background:#171513;transform-origin:left;transform:scaleX(0);animation:linIn .7s cubic-bezier(.3,0,.2,1) var(--d) forwards}
@keyframes linIn{to{transform:none}}
.punto{position:absolute;width:44px;height:44px;border-radius:50%;background:var(--c,#e3342a);box-shadow:0 0 0 7px #171513;animation:pega .38s cubic-bezier(.3,1.6,.5,1) var(--d) both}
"""

# futbol de cartón: balón, cámara con flash y portería; se reutilizan en varias escenas
LIB3D = r"""
const entra=(o,t,t0,d=.5)=>{const q=P.eb(P.k(t,t0,d));o.visible=t>=t0;o.scale.setScalar(Math.max(.001,q));return q};
const balon=(r)=>{const G=new THREE.Group();G.add(new THREE.Mesh(new THREE.IcosahedronGeometry(P.u(r),3),P.papel('#f6f1e6')));
 const V=[[0,1,1.6],[0,-1,1.6],[0,1,-1.6],[0,-1,-1.6],[1,1.6,0],[-1,1.6,0],[1,-1.6,0],[-1,-1.6,0],[1.6,0,1],[-1.6,0,1],[1.6,0,-1],[-1.6,0,-1]];
 for(const v of V){const m=new THREE.Mesh(new THREE.CircleGeometry(P.u(r*.3),5),P.papel('#171513',{side:THREE.DoubleSide}));const d=new THREE.Vector3(...v).normalize();
  m.position.copy(d.clone().multiplyScalar(P.u(r)*1.005));m.lookAt(d.clone().multiplyScalar(P.u(r)*3));G.add(m)}
 return P.sombra(G)};
const ficha=(sim,num,col,w)=>{const c=document.createElement('canvas');c.width=512;c.height=600;const x=c.getContext('2d');x.fillStyle='#f6f1e6';x.fillRect(0,0,512,600);
 x.fillStyle=col;x.font='bold 64px Helvetica,Arial,sans-serif';x.fillText(num,38,86);x.font='bold 330px Helvetica,Arial,sans-serif';x.textAlign='center';x.fillText(sim,256,410);
 x.font='bold 62px Helvetica,Arial,sans-serif';x.fillText(sim=='C'?'CARBON':'ARGON',256,530);const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;
 const lado=P.papel('#c9a26b'),fr=new THREE.MeshStandardMaterial({map:tx,roughness:.95});
 return P.sombra(new THREE.Mesh(new THREE.BoxGeometry(P.u(w),P.u(w*1.17),P.u(w*.16)),[lado,lado,lado,lado,fr,lado]))};
const candado=(w)=>{const G=new THREE.Group();G.add(new THREE.Mesh(new THREE.BoxGeometry(P.u(w),P.u(w*.8),P.u(w*.3)),P.papel('#e3342a')));
 const a=new THREE.Mesh(new THREE.TorusGeometry(P.u(w*.3),P.u(w*.07),12,32,Math.PI),P.papel('#2c2d31'));a.position.y=P.u(w*.4);G.add(a);G.userData.a=a;
 const h=new THREE.Mesh(new THREE.CylinderGeometry(P.u(w*.1),P.u(w*.1),P.u(w*.02),24),P.papel('#171513'));h.rotation.x=Math.PI/2;h.position.z=P.u(w*.16);G.add(h);return P.sombra(G)};
const CANCHA=(a,b)=>{const g=porteria(620);P.at(g,540,1600,P.u(20));g.rotation.set(.12,-.1,0);scene.add(g);const bo=balon(70);scene.add(bo);
 return t=>{entra(g,t,a,.5);entra(bo,t,a,.3);P.at(bo,540+230*Math.sin((t-a)*.9),1720,P.u(110));bo.rotation.set(t*1.6,t*1.1,0)}};
const camara=(w)=>{const G=new THREE.Group(),T=THREE,h=w*.62,d=w*.34;
 G.add(new T.Mesh(new T.BoxGeometry(P.u(w),P.u(h),P.u(d)),P.papel('#2c2d31')));
 const lente=new T.Mesh(new T.CylinderGeometry(P.u(w*.27),P.u(w*.3),P.u(w*.26),32),P.papel('#c9a26b'));lente.rotation.x=Math.PI/2;lente.position.z=P.u(d*.8);G.add(lente);
 const vid=new T.Mesh(new T.CylinderGeometry(P.u(w*.18),P.u(w*.18),P.u(w*.02),32),P.papel('#0f1a33'));vid.rotation.x=Math.PI/2;vid.position.z=P.u(d*.8+w*.135);G.add(vid);
 const top=new T.Mesh(new T.BoxGeometry(P.u(w*.3),P.u(h*.2),P.u(d*.7)),P.papel('#e3342a'));top.position.set(P.u(w*.28),P.u(h*.6),0);G.add(top);
 const fl=new T.Mesh(new T.BoxGeometry(P.u(w*.22),P.u(h*.18),P.u(d*.2)),new T.MeshBasicMaterial({color:'#ffffff'}));fl.position.set(P.u(-w*.3),P.u(h*.56),P.u(d*.1));G.add(fl);
 G.userData.fl=fl;return P.sombra(G)};
const porteria=(w)=>{const G=new THREE.Group(),T=THREE,h=w*.42,g=w*.035,M=P.papel('#fbf8f1');
 for(const [x,y,a,b] of [[-w/2,0,g,h],[w/2,0,g,h],[0,h/2,w+g,g]]){const m=new T.Mesh(new T.BoxGeometry(P.u(a),P.u(b),P.u(g)),M);m.position.set(P.u(x),P.u(y),0);G.add(m)}
 const f=new T.Mesh(new T.BoxGeometry(P.u(w*1.5),P.u(w*.05),P.u(w*.5)),P.papel('#2f9e4f'));f.position.set(0,P.u(-h/2-w*.03),P.u(w*.1));G.add(f);
 return P.sombra(G)};
"""

# ───────── 0:00 · Tu modelo puede quedar viejo en solamente dos semanas | si programas con IA, te puede hacer cambiar de asistente
S0 = 0.0; A = K.at(S0)
f1 = (titular(['Tu modelo', 'queda *viejo*'], A, .1, x=4.6, top=TOP, size=150, seed=1)
      + mano(100, 690, 'en solamente…', A, 1.75, size=66, color='#f3eee4')
      + numero(120, 770, N([(0, 0), (2.5, 2, .3)]), A, 2.5, size=360, color='#ff6b6b')
      + mano(380, 900, 'semanas', A, 2.85, size=120, color='#ffe14a')
      + subraya(380, 1050, 500, A, 3.2, grosor=12, color='#ffe14a'))
f2 = (titular(['¿Programas', 'con *IA*?'], A, 4.75, top=TOP, size=150, seed=2)
      + sello(90, 720, 'Esta noticia', A, 5.1, size=104, rot=-3, color='#ffe14a')
      + recorte(70, 900, 940, 180, caja('Puede hacerte', 74, 'text-align:center'), A, 5.5, rot=-1.5, seed=20, pad='52px 10px')
      + recorte(130, 1090, 820, 210, caja('cambiar de asistente', 88, 'white-space:nowrap;text-align:center'), A, 6.2, rot=2, seed=21, pad='56px 10px', cls='amarillo')
      + mano(320, 1315, 'más adelante', A, 7.55, size=70, color='#f3eee4'))
escena('e00-viejo', S0, 8.6, fase(f1, A, sale=4.6) + fase(f2, A, entra=4.65), fondo='negra', ac='#ff6b6b', seed=1, entra=False, js3d=r"""
const lp=P.laptop(300,'#3a3c42','#ff6b6b');P.at(lp,540,1710,P.u(60));lp.rotation.set(.45,-.3,0);scene.add(lp);
return t=>{entra(lp,t,.3,.5);lp.userData.tapa.rotation.x=-1.85+1.65*P.eio(P.k(t,.7,.7));lp.rotation.y=-.3+.07*Math.sin(t*.8)}""")
for i in range(5):
    S(2.6 + i * .4, 'tic')

# ───────── 0:09 · Google acaba de presentar Gemini 4 Carbon | su nuevo modelo más avanzado
S0 = 8.6; A = K.at(S0)
b = (titular(['*Google*', 'acaba de presentar'], A, 8.8, top=TOP, size=118, seed=3)
     + elemento(90, 650, 6, 'C', 'Carbon', A, 10.3, color='#e3342a', s=1.25)
     + K.nota(610, 690, 'Gemini 4<br><b>Carbon</b>', A, 10.75, rot=4, w=400, size=74)
     + sello(530, 980, 'Más avanzado', A, 12.5, size=58, rot=-5)
     + recorte(90, 1180, 620, 150, caja('28 de octubre, 2026', 62, 'white-space:nowrap'), A, 11.6, rot=-1.5, seed=22, pad='46px 28px'))
S(10.75, 'papel')
escena('e01-carbon', S0, 13.8, b, fondo='cuad', seed=2, js3d=r"""
const f=ficha('C','6','#e3342a',250);P.at(f,540,1590,P.u(70));scene.add(f);
return t=>{entra(f,t,10.3,.5);f.rotation.set(.12,.4*Math.sin(t*.9),0)}""")

# ───────── 0:14 · Y solamente dos semanas antes había lanzado otro modelo, Argon
S0 = 13.8; A = K.at(S0)
b = (titular(['Solo *dos semanas*', 'antes'], A, 13.98, top=TOP, size=122, seed=4)
     + elemento(80, 660, 18, 'Ar', 'Argon', A, 16.9, color='#2457e6', s=.9)
     + elemento(710, 660, 6, 'C', 'Carbon', A, 15.1, color='#e3342a', s=.9, rot=3)
     + f'<div class="lin" style="left:400px;top:820px;width:310px;--d:{A(15.3)}"></div>'
     + mano(420, 730, '15 días', A, 15.75, size=72, color='var(--rojo)')
     + ticket(120, 1100, 840, [('<i>›</i> 13 oct: Argon, para todos', 16.0, .5), ('<i>›</i> 28 oct: Carbon, anunciado', 16.6, .5)], A, rot=-1.2, size=42))
S(15.3, 'marca')
for i in range(4):
    S(14.4 + i * .3, 'tic')
escena('e02-argon', S0, 18.0, b, seed=3, js3d=r"""
const f=ficha('Ar','18','#2457e6',230);P.at(f,300,1600,P.u(70));scene.add(f);const f2=ficha('C','6','#e3342a',230);P.at(f2,780,1600,P.u(70));scene.add(f2);
return t=>{entra(f2,t,15.1,.5);entra(f,t,16.9,.5);f.rotation.set(.12,.35+.2*Math.sin(t),0);f2.rotation.set(.12,-.35-.2*Math.sin(t),0)}""")

# ───────── 0:18 · Según Google, Carbon mejora mucho en programación y en agentes, o sea, una IA que trabaja por pasos
S0 = 18.0; A = K.at(S0)
b = (titular(['Según _Google_'], A, 18.2, top=TOP, size=130, seed=5)
     + sello(70, 590, 'Mejora mucho', A, 19.45, size=96, rot=-3)
     + recorte(70, 760, 540, 170, caja('Programación', 84, 'text-align:center;white-space:nowrap'), A, 20.4, rot=-2, seed=23, pad='44px 8px')
     + recorte(640, 760, 370, 170, caja('Agentes', 84, 'text-align:center'), A, 21.25, rot=2, seed=24, pad='44px 8px', cls='amarillo')
     + mano(150, 970, 'una IA que trabaja por pasos', A, 22.3, size=66)
     + ticket(120, 1080, 840, [('<i>›</i> paso 1: leer tu código', 22.6, .35), ('<i>›</i> paso 2: hacer el cambio', 23.05, .35), ('<i>›</i> paso 3: correr las pruebas', 23.5, .35)], A, rot=1.2, size=44)
     + palomita(830, 1290, 100, A, 24.0))
escena('e03-mejora', S0, 24.7, b, fondo='cuad', seed=4, js3d=r"""
const f=ficha('C','6','#e3342a',210);P.at(f,540,1640,P.u(70));scene.add(f);
return t=>{entra(f,t,18.9,.5);f.rotation.set(.12,.4*Math.sin(t*.9),0)}""")

# ───────── 0:25 · Argon quedó detrás de Claude y de GPT-6 en Android Bench, una prueba de programación para Android
S0 = 24.7; A = K.at(S0)
BARS = (fila_bench(0, 'Sonnet 5.5', 40.0, 26.95, A, '#171513') + fila_bench(1, 'Opus 5.5', 37.3, 27.15, A, '#171513')
        + fila_bench(2, 'GPT-6.1 Sol', 29.3, 27.6, A, '#8a8579') + fila_bench(3, 'GPT-6 Astra', 28.0, 27.8, A, '#8a8579')
        + fila_bench(4, 'Fable 5.1', 22.7, 28.2, A, '#171513') + fila_bench(5, 'Gemini Argon', 21.3, 28.6, A, '#e3342a'))
b = (titular(['*Argon*', 'quedó detrás'], A, 24.95, top=TOP, size=140, seed=6)
     + recorte(50, 660, 980, 730, f'<div style="position:relative;height:640px">{BARS}</div>', A, 26.7, rot=-.6, seed=25, pad='36px 34px')
     + sello(70, 1420, 'Android Bench', A, 28.9, size=96, rot=-3)
     + mano(100, 1590, 'prueba de programación para Android', A, 29.7, size=52)
     + mano(300, 1680, '% de tareas aprobadas', A, 30.5, size=46))
escena('e04-bench', S0, 31.9, b, seed=5)

# ───────── 0:32 · Es como un equipo que pierde y luego presenta a su refuerzo
S0 = 31.9; A = K.at(S0)
b = (titular(['Un *equipo*', 'que pierde…'], A, 32.05, top=TOP, size=140, seed=7)
     + recorte(80, 680, 430, 220, caja('Lugar', 44, 'text-align:center') + caja('6.º', 130, 'text-align:center;color:var(--rojo)'), A, 33.15, rot=-3, seed=26, pad='24px 10px')
     + titular(['…y presenta', '_a su refuerzo_'], A, 33.7, top=950, size=112, seed=8)
     + elemento(650, 610, 6, 'C', 'Carbon', A, 34.9, color='#e3342a', s=.8, rot=5))
S(32.08, 'silbato'); S(34.9, 'aficion', 1.3); S(33.2, 'chicharra')
escena('e05-equipo', S0, 36.0, b, fondo='cuad', seed=6, js3d=r"""
const g=porteria(620);P.at(g,540,1570,P.u(20));g.rotation.set(.12,-.1,0);scene.add(g);
const bo=balon(70);scene.add(bo);
return t=>{entra(g,t,32.4,.5);entra(bo,t,32.4,.3);const u=P.k(t,32.6,.9);P.at(bo,540+(u<1?-330*(1-u):0)+40*Math.sin(t*2),1700-160*Math.sin(u*Math.PI),P.u(110));bo.rotation.set(t*2.4,t*1.6,0)}""")
S(32.6, 'balon')

# ───────── 0:36 · Pero aquí viene lo bueno | el titular de Ars Technica dice que Carbon no lo puedes usar
S0 = 36.0; A = K.at(S0)
b = (titular(['Aquí viene', 'lo *bueno*'], A, 36.2, x=38.0, top=TOP, size=150, seed=9)
     + recorte(60, 340, 960, 500, ser('<i>Ars Technica</i>', 58, 'margin-bottom:18px') + caja('Google announces Gemini 4 Carbon, its latest frontier AI model that you can\'t use', 82), A, 38.1, rot=-1.2, seed=27, pad='36px 40px')
     + subraya(370, 780, 480, A, 40.8, grosor=12)
     + sello(70, 900, 'No lo puedes usar', A, 40.9, size=86, rot=-4, color='#ff6b6b')
     + ticket(120, 1100, 840, [('<i>›</i> por ahora: ciberdefensores', 41.2, .35), ('<i>›</i> programa: Fairwind', 41.6, .3)], A, rot=1.2, size=42))
S(41.0, 'chicharra')
S(41.0, 'cierra')
escena('e06-titular', S0, 42.3, b, fondo='negra', ac='#ff6b6b', seed=7, js3d=r"""
const f=ficha('C','6','#e3342a',260);P.at(f,540,1570,P.u(50));scene.add(f);const c=candado(170);scene.add(c);
return t=>{entra(f,t,36.5,.5);f.rotation.set(.12,-.25+.12*Math.sin(t*.9),0);entra(c,t,40.95,.25);P.at(c,540,1690-90*P.eb(P.k(t,40.95,.3)),P.u(170));c.rotation.y=.2*Math.sin(t)}""")

# ───────── 0:42 · O sea, el refuerzo salió en la foto, pero no entró a la cancha
S0 = 42.3; A = K.at(S0)
b = (titular(['El refuerzo salió', 'en la *foto*'], A, 42.45, top=TOP, size=118, seed=10)
     + elemento(390, 640, 6, 'C', 'Carbon', A, 43.7, color='#e3342a', s=.75, rot=-2)
     + titular(['Pero no entró', 'a la _cancha_'], A, 45.3, top=1060, size=112, seed=11)
     + sello(160, 1340, 'En la banca', A, 46.2, size=88, rot=-5))
S(44.55, 'obturador'); S(44.05, 'obturador'); S(45.35, 'silbato')
escena('e07-foto', S0, 47.2, b, fondo='cuad', seed=8, css='.flash{position:absolute;inset:0;background:#fff;z-index:60;opacity:0;animation:fl .28s steps(4) var(--d) forwards}@keyframes fl{0%{opacity:.9}100%{opacity:0}}', js3d=r"""
const c=camara(300);P.at(c,210,830,P.u(40));c.rotation.set(.1,.55,0);scene.add(c);
const c2=camara(230);P.at(c2,900,850,P.u(40));c2.rotation.set(.1,-.55,0);scene.add(c2);
const ca=CANCHA(45.5);
return t=>{ca(t);entra(c,t,42.8,.4);entra(c2,t,43.1,.4);c.rotation.y=.55+.05*Math.sin(t);c2.rotation.y=-.55-.05*Math.sin(t);
 const fl=(a)=>(a>0&&a<.14);c.userData.fl.material.color.set(fl(t-44.05)||fl(t-44.55)?'#ffe14a':'#ffffff');c2.userData.fl.material.color.set(fl(t-44.55)?'#ffe14a':'#ffffff');}""")

# ───────── 0:48 · ¿Carbon ya alcanza a Claude y a GPT-6? Yo no lo daría por hecho
S0 = 47.2; A = K.at(S0)
b = (titular(['¿Ya *alcanza*', 'a Claude', 'y a GPT-6?'], A, 47.5, top=TOP, size=130, seed=12)
     + sello(80, 830, 'No lo daría', A, 50.7, size=118, rot=-4, color='#ffe14a')
     + sello(180, 1010, 'por hecho', A, 51.5, size=118, rot=3, color='#ffe14a')
     + recorte(100, 1240, 880, 180, caja('Android Bench: aún sin Carbon', 66, 'white-space:nowrap;text-align:center'), A, 51.9, rot=-1.5, seed=28, pad='56px 8px'))
escena('e08-alcanza', S0, 52.9, b, fondo='negra', ac='#ff6b6b', seed=9, js3d=r"""
const f=ficha('C','6','#e3342a',210);P.at(f,540,1650,P.u(50));scene.add(f);
return t=>{entra(f,t,47.6,.5);f.rotation.set(.12,.4*Math.sin(t*.9),0)}""")

# ───────── 0:53 · si pensabas cambiarte a Carbon, te toca esperar | guarda una tarea real | pruébala ahí y en un modelo que ya ocupes
S0 = 52.9; A = K.at(S0)
f1 = (titular(['¿Cambiarte', 'a *Carbon*?'], A, 53.1, x=56.2, top=TOP, size=140, seed=13)
      + sello(90, 680, 'Toca esperar', A, 54.7, size=118, rot=-4)
      + ticket(160, 880, 760, [('<i>›</i> fecha para todos: sin anunciar', 55.2, .5)], A, rot=1.2, size=38, sale=56.2))
f2 = (titular(['Guarda una', 'tarea *real*'], A, 56.45, x=58.85, top=TOP, size=140, seed=14)
      + recorte(90, 690, 900, 240, ser('<i>tarea-real.md</i>', 50) + caja('de tu proyecto', 92, 'margin-top:10px;white-space:nowrap'), A, 57.3, rot=-1.5, seed=29, pad='36px 40px', cls='amarillo')
      + palomita(860, 640, 110, A, 58.3))
f3 = (titular(['Pruébala', 'en los _dos_'], A, 59.0, top=TOP, size=140, seed=15)
      + elemento(70, 660, 6, 'C', 'Carbon', A, 60.3, color='#e3342a', s=.9)
      + mano(430, 780, 'vs.', A, 60.85, size=120)
      + recorte(630, 680, 380, 330, caja('Tu modelo', 88, 'text-align:center') + ser('el que ya ocupas', 44, 'text-align:center;margin-top:16px'), A, 61.3, rot=3, seed=40, pad='60px 12px')
      + sello(240, 1090, 'La misma tarea', A, 62.0, size=88, rot=-3))
for i in range(4):
    S(54.8 + i * .4, 'tic')
escena('e09-prueba', S0, 63.4, fase(f1, A, sale=56.2) + fase(f2, A, entra=56.3, sale=58.85) + fase(f3, A, entra=58.95), seed=10, js3d='const ca=CANCHA(53.2);return t=>ca(t)')

# ───────── 1:03 · tu modelo no queda viejo por un anuncio, queda viejo cuando otro resuelve mejor tu tarea
S0 = 63.4; A = K.at(S0)
f1 = (titular(['No queda viejo', 'por un *anuncio*'], A, 63.65, x=66.25, top=TOP, size=118, seed=16)
      + recorte(100, 700, 880, 180, caja('«Nuevo modelo»', 100, 'text-align:center;white-space:nowrap'), A, 65.0, rot=-1.5, seed=41, pad='44px 8px', sale=66.25)
      + tacha(120, 790, 840, A, 65.65))
f2 = (titular(['Queda viejo', 'cuando *otro*'], A, 66.4, top=TOP, size=128, seed=17)
      + sello(90, 700, 'Resuelve mejor', A, 67.75, size=108, rot=-3)
      + recorte(180, 880, 720, 200, caja('Tu tarea', 124, 'text-align:center'), A, 68.9, rot=2, seed=42, pad='36px 8px', cls='amarillo')
      + palomita(860, 1040, 100, A, 69.2))
escena('e10-tarea', S0, 69.75, fase(f1, A, sale=66.25) + fase(f2, A, entra=66.35), fondo='cuad', seed=11, js3d=r"""
const f=ficha('C','6','#e3342a',230);P.at(f,540,1620,P.u(70));scene.add(f);
return t=>{entra(f,t,63.9,.5);f.rotation.set(.12,.4*Math.sin(t*.9),0)}""")

# ───────── 1:10 · Pero cuéntame, ¿tú con cuál programas ahorita?
S0 = 69.75; A = K.at(S0)
b = (titular(['¿Tú con *cuál*', 'programas?'], A, 69.95, top=TOP, size=130, seed=18)
     + recorte(70, 680, 300, 150, caja('Claude', 76, 'text-align:center'), A, 70.9, rot=-3, seed=43, pad='36px 6px')
     + recorte(390, 680, 300, 150, caja('GPT', 76, 'text-align:center'), A, 71.2, rot=2, seed=44, pad='36px 6px')
     + recorte(710, 680, 300, 150, caja('Gemini', 76, 'text-align:center'), A, 71.5, rot=-2, seed=45, pad='36px 6px')
     + mano(290, 900, 'cuéntame 👇', A, 72.0, size=90))
escena('e11-pregunta', S0, 73.05, b, seed=12, js3d='const ca=CANCHA(70.1);return t=>ca(t)')

# ───────── 1:13 · Nos vemos cuando toque revisar el Log (y «Sígueme» encima)
S0 = 73.05; A = K.at(S0)
b = titular(['Nos vemos cuando', 'toque revisar', 'el *Log*'], A, 73.2, top=TOP, size=128, seed=19)
escena('e12-cierre', S0, FIN, b, seed=13, sigue=False, js3d='const ca=CANCHA(73.3);return t=>ca(t)')
SEG_INI = 73.5
S0 = SEG_INI; A = K.at(S0)
SEG = (K.nota(560, 960, '<div style="font-size:44px">Sígueme</div><div style="font-family:Archivo;font-weight:900;font-stretch:62%;font-size:84px;line-height:.9;text-transform:uppercase">El Log</div>'
              '<div style="font-size:40px;margin-top:6px">cada semana · Armando</div>', A, 73.6, rot=5, w=430, size=60)
       + sello(620, 1310, 'Seguir ✓', A, 74.6, size=60, rot=-4, color='var(--verde)'))
S(73.6, 'papel')
PIEZAS.append(('seguir', SEG_INI, FIN, K.page('', SEG, round(FIN - SEG_INI, 2), S0=SEG_INI, transparente=True)))

# ───────── cabecera de periódico + cintillo rojo (la cinta de El Log), encima de todo
CORRIDO = ['Google presentó Gemini 4 Carbon el 28 de octubre', 'Por ahora solo para ciberdefensores del programa Fairwind', 'Argon quedó detrás de Claude y GPT-6 en Android Bench',
           'Google aún no da fecha para todos', 'Argon llegó a todos el 13 de octubre', 'Prueba cada modelo con tu propia tarea']
CAPS = [(0.0, 'Tu modelo'), (8.6, 'Carbon'), (13.8, 'Argon'), (18.0, 'Según Google'), (24.7, 'Android Bench'), (31.9, 'El refuerzo'), (36.0, 'El titular'), (42.3, 'La foto'), (47.2, '¿Ya alcanza?'),
        (52.9, 'Qué hacer'), (63.4, 'Tu tarea'), (69.75, 'Cuéntame'), (73.05, 'Cierre')]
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
CABE = (f'<div class="cab"><div class="mh"><div class="lg">El <i>Log</i></div><div class="ed"><b>Edición del día</b>N.º 14 · Gemini 4 Carbon</div></div>'
        f'<span class="ul">● Última hora</span>{CAPH}<div class="tick"><div class="mv">{TICK}<span>⚠</span>{TICK}</div></div></div>')
PIEZAS.append(('cabecera', 0.0, FIN, K.page(CABE_CSS, CABE, FIN, S0=0.0, transparente=True)))

if __name__ == '__main__':
    lista, ovs, total = [], [], 0
    for pid, a, b_, html in PIEZAS:
        path = f'{WORK}/{pid}.html'
        open(path, 'w').write(html)
        d = round(min(b_, FIN) - a, 2)
        lista.append([path, d, f'{OUT}/{PRE}{pid}.webm', 3 if '<div id="p3">' in html else 2 if pid != 'cabecera' and pid != 'seguir' else 1])
        ovs.append({'file': f'{REL}/{PRE}{pid}.webm', 'html': f'{REL}/_html/{pid}.html', 'start': a, 'end': round(min(b_, FIN), 2), 'trimIn': 0, 'scale': 1, 'position': 'center'})
        if pid != 'cabecera':
            total += len(re.findall(r'--d:', html))
    json.dump(lista, open(f'{OUT}/lista.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(sorted(sfx, key=lambda s: s['t']), open(f'{OUT}/efectos.json', 'w'), indent=0)
    print(f'{len(PIEZAS)} piezas · {total} elementos animados · {len(sfx)} efectos')
