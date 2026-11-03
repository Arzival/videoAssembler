"""El Log #12 · el robo a Binance · edición «Recorte 3D»: primera plana de papel, titulares que golpean y sellos, más una caja fuerte
de cartón de la que salen monedas. Cada pieza se anota en `sfx`; al final va a efectos.json para cli/efectos-sonido.py.
Tiempos = noticias/12/voz/voz-editada.wav (84.40 s). Plantilla: ellog-11-recorte3d.py.
Uso: python3 ejemplos/ellog-12-recorte3d.py   (escribe HTML, lista.json, overlays.json y efectos.json; la captura va con granja.py)
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import recorte as K

OUT = os.path.expanduser('~/Documents/Videos/noticias/12/recorte')
REL = 'noticias/12/recorte'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 85.4
TOP = 330
PRE = 'ellr12-'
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


def circulo(cx, cy, w, h, A, t, **kw):
    S(t, 'lapiz', .5)
    return K.circulo(cx, cy, w, h, A, t, **kw)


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


def barra(w, A, t, color='var(--rojo)', dur=1.0):
    S(t, 'sube', dur)
    return f'<div class="barra"><b style="--w:calc({w}% - 10px);--d:{A(t)};--c:{color};--dd:{dur}s"></b></div>'


def mini(x, y, txt, A, t, bg='#e3342a', s=150, fs=96):
    S(t, 'pop')
    return f'<div class="mini" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;font-size:{fs}px;--bg:{bg};--r:{(-1) ** int(x) * 5}deg;--d:{A(t)}">{txt}</div>'


CSS = """
.barra{position:relative;height:84px;background:#e8e1d2;box-shadow:inset 0 0 0 5px #171513}
.barra b{position:absolute;left:5px;top:5px;bottom:5px;width:0;background:var(--c,#e3342a);animation:llena var(--dd,1s) cubic-bezier(.3,0,.2,1) var(--d) forwards}
@keyframes llena{to{width:var(--w)}}
.mini{position:absolute;border-radius:50%;background:var(--bg,#fff);display:flex;align-items:center;justify-content:center;
  font-weight:900;font-stretch:62%;color:#fff;box-shadow:0 0 0 9px #fff,0 16px 22px rgba(0,0,0,.3);animation:pega .38s cubic-bezier(.3,1.6,.5,1) var(--d) both}
.negra .tt .sf{color:#ff6b6b}
"""

# caja fuerte de cartón con puerta y monedas que salen volando; se reutiliza en varias escenas
LIB3D = r"""
const entra=(o,t,t0,d=.5)=>{const q=P.eb(P.k(t,t0,d));o.visible=t>=t0;o.scale.setScalar(Math.max(.001,q));return q};
const caja_fuerte=(w)=>{const G=new THREE.Group(),h=w*.9,d=w*.8,T=THREE;
 G.add(new T.Mesh(new T.BoxGeometry(P.u(w),P.u(h),P.u(d)),P.papel('#3f4248')));
 const hueco=new T.Mesh(new T.BoxGeometry(P.u(w*.8),P.u(h*.8),P.u(d*.02)),P.papel('#0f0f12'));hueco.position.z=P.u(d*.505);G.add(hueco);
 const bis=new T.Group();bis.position.set(P.u(-w*.42),0,P.u(d*.52));
 const pta=new T.Mesh(new T.BoxGeometry(P.u(w*.84),P.u(h*.84),P.u(w*.05)),P.papel('#c9a26b'));pta.position.x=P.u(w*.42);bis.add(pta);
 const vol=new T.Mesh(new T.CylinderGeometry(P.u(w*.14),P.u(w*.14),P.u(w*.06),32),P.papel('#e3342a'));vol.rotation.x=Math.PI/2;vol.position.set(P.u(w*.42),0,P.u(w*.05));bis.add(vol);
 G.add(bis);G.userData.bis=bis;G.userData.vol=vol;return P.sombra(G)};
const moneda=(r,c='#ffcf33')=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(P.u(r),P.u(r),P.u(r*.22),28),[P.papel('#b98a12'),P.papel(c),P.papel(c)]);m.rotation.x=Math.PI/2;return P.sombra(m)};
const chorro=(n,x0,y0,t0,dur)=>{const M=[];for(let i=0;i<n;i++){const m=moneda(26+i%3*8,i%4==0?'#f08c1c':'#ffcf33');scene.add(m);
  M.push({m,t:t0+i/n*dur,vx:((i*37)%11-5)*62,vy:360+((i*53)%9)*40,g:i*1.7})}
 return t=>{for(const c of M){const u=t-c.t;c.m.visible=u>=0&&u<1.9;if(u<0)continue;const x=x0+c.vx*u,y=y0-c.vy*u+380*u*u;P.at(c.m,x,y,P.u(110));c.m.rotation.set(1.57+c.g+u*5,c.g+u*4,0)}}};
"""

# ───────── 0:00 · Están saliendo de Binance 6,300 millones de dólares en cripto | casi todo en solamente 20 minutos
S0 = 0.0; A = K.at(S0)
f1 = (titular(['Están saliendo', 'de *Binance*'], A, .1, x=5.5, top=TOP, size=140, seed=1)
      + numero(60, 660, N([(0, 0), (1.76, 6300, 1.2)], f='c', pre='$'), A, 1.72, size=240, color='#ff6b6b')
      + mano(90, 880, 'millones de dólares', A, 2.95, size=76, color='#ffe14a')
      + sello(650, 960, 'en cripto', A, 4.6, size=62, rot=-5, color='#ffe14a'))
f2 = (titular(['Casi todo en', 'solamente'], A, 5.65, top=TOP, size=120, seed=2)
      + numero(90, 610, N([(0, 0), (7.5, 20, .7)]), A, 7.45, size=340, color='#ff6b6b')
      + mano(560, 780, 'minutos', A, 8.25, size=110, color='#ffe14a')
      + subraya(90, 960, 720, A, 8.7, grosor=12, color='#ffe14a'))
escena('e00-robo', S0, 9.75, fase(f1, A, sale=5.5) + fase(f2, A, entra=5.55), fondo='negra', ac='#ff6b6b', seed=1, entra=False, js3d=r"""
const c=caja_fuerte(430);P.at(c,540,1500,P.u(40));scene.add(c);c.rotation.set(.18,-.4,0);
const ch=chorro(46,560,1380,1.4,8);
return t=>{entra(c,t,.4,.5);c.userData.bis.rotation.y=-1.9*P.eio(P.k(t,1.0,.6));c.userData.vol.rotation.y=t*3;c.rotation.y=-.4+.08*Math.sin(t*.9);ch(t)}""")
S(1.0, 'cierra')

# ───────── 0:10 · Si tienes cripto en un exchange como Binance · es decir, casa de cambio · esto también es contigo
S0 = 9.75; A = K.at(S0)
b = (titular(['¿Tienes *cripto*', 'en un exchange?'], A, 9.95, top=TOP, size=130, seed=3)
     + recorte(680, 650, 330, 150, caja('Binance', 78, 'text-align:center;color:#171513'), A, 11.8, rot=5, seed=20, cls='amarillo', pad='36px 10px')
     + recorte(60, 650, 600, 210, ser('<i>exchange:</i>', 46) + caja('casa de cambio', 76, 'white-space:nowrap;margin-top:8px'), A, 12.45, rot=-2, seed=21, pad='28px 34px')
     + subraya(100, 850, 500, A, 13.45, grosor=9)
     + sello(90, 1120, 'Esto también', A, 13.9, size=108, rot=-4)
     + sello(170, 1300, 'es contigo', A, 14.85, size=130, rot=3)
     + nota(700, 830, '¿tienes<br>cuenta?', A, 12.9, rot=6, w=270, size=50))
escena('e01-contigo', S0, 16.0, b, seed=2)

# ───────── 0:16 · sale de billeteras en 10 redes de cripto distintas · la mayor parte Ethereum y Bitcoin
S0 = 16.0; A = K.at(S0)
MINIS = ''.join(mini(70 + (i % 5) * 195, 760 + (i // 5) * 175, str(i + 1), A, 18.45 + i * .1, ['#e3342a', '#2457e6', '#17a35a', '#171513', '#f08c1c'][i % 5], s=138, fs=86) for i in range(10))
f1 = (titular(['Sale de sus', '_billeteras_'], A, 16.15, x=20.7, top=TOP, size=150, seed=4)
      + K.nota(720, 365, 'en 10<br>redes', A, 18.3, sale=20.7, rot=6, w=260, size=62)
      + MINIS)
f2 = (titular(['La mayor parte'], A, 20.85, top=TOP, size=130, seed=5)
      + recorte(70, 530, 940, 340, caja('Ethereum', 110, 'margin-bottom:18px') + barra(100, A, 21.75, 'var(--azul)', .7)
                + caja('US$ 3,800 M', 54, 'margin-top:12px'), A, 21.68, rot=-1, seed=22, pad='36px 40px')
      + recorte(70, 900, 940, 340, caja('Bitcoin', 110, 'margin-bottom:18px') + barra(39, A, 22.45, '#f08c1c', .5)
                + caja('US$ 1,480 M', 54, 'margin-top:12px'), A, 22.4, rot=1, seed=23, pad='36px 40px')
      + mano(470, 1265, 'estimado de Elliptic', A, 22.75, size=48))
escena('e02-redes', S0, 23.4, fase(f1, A, sale=20.7) + fase(f2, A, entra=20.75), fondo='cuad', seed=3)

# ───────── 0:23 · Pero no te preocupes, Binance frenó las operaciones | el robo de cripto más grande de la historia
S0 = 23.4; A = K.at(S0)
f1 = (titular(['Pero no te', '*preocupes*'], A, 23.55, x=26.5, top=TOP, size=150, seed=6)
      + sello(90, 700, 'Binance frenó', A, 24.5, size=118, rot=-4)
      + ticket(180, 900, 720, [('<i>›</i> operaciones: EN PAUSA', 25.3, .5)], A, rot=-1.5, size=40, sale=26.5))
f2 = (titular(['El robo de cripto', 'más *grande*', 'de la historia'], A, 26.65, top=TOP, size=128, seed=7)
      + recorte(90, 800, 600, 170, caja('29 de octubre, 2026', 58, 'white-space:nowrap'), A, 28.1, rot=-2, seed=24, pad='52px 30px')
      + sello(560, 1010, 'Récord', A, 29.0, size=100, rot=7))
escena('e03-record', S0, 30.0, fase(f1, A, sale=26.5) + fase(f2, A, entra=26.55), seed=4, js3d=r"""
const c=caja_fuerte(380);P.at(c,540,1490,P.u(40));scene.add(c);c.rotation.set(.18,.35,0);
return t=>{entra(c,t,23.9,.5);c.userData.bis.rotation.y=-1.9*(1-P.eio(P.k(t,24.6,.55)));c.userData.vol.rotation.y=t*.6+P.eio(P.k(t,25,.5))*4;c.rotation.y=.35+.06*Math.sin(t*.8)}""")
S(24.6, 'cierra')

# ───────── 0:30 · El récord anterior era de 1,500 millones de dólares (en pantalla: más de 4 veces)
S0 = 30.0; A = K.at(S0)
b = (titular(['El récord', '*anterior*'], A, 30.15, top=TOP, size=150, seed=8)
     + numero(70, 680, N([(0, 0), (31.65, 1500, .9)], f='c', pre='$'), A, 31.6, size=200)
     + mano(620, 750, 'millones', A, 32.75, size=74)
     + recorte(70, 900, 940, 480, caja('Anterior', 54, 'margin-bottom:8px') + barra(24, A, 32.8, '#8a8579', .5)
               + caja('Binance', 54, 'margin:18px 0 8px') + barra(100, A, 33.15, 'var(--rojo)', .7)
               + caja('US$ 1,500 M → US$ 6,300 M', 44, 'margin-top:20px;white-space:nowrap'), A, 32.7, rot=-1, seed=25, pad='40px 40px')
     + sello(330, 1430, 'Más de 4×', A, 33.75, size=128, rot=-5))
escena('e04-anterior', S0, 34.4, b, fondo='cuad', seed=5)

# ───────── 0:34 · ¿quién está detrás? FBI: Corea del Norte · grupo ligado a este país | ¿cómo entraron? no 100 % confirmado
S0 = 34.4; A = K.at(S0)
f1 = (titular(['¿Quién está', '*detrás*?'], A, 34.55, x=41.7, top=TOP, size=140, seed=9)
      + sello(90, 660, 'FBI', A, 35.65, size=130, rot=-6, color='#ff6b6b')
      + mano(360, 690, 'ya confirmó que fue…', A, 36.2, size=60, color='#f3eee4')
      + recorte(70, 850, 940, 210, caja('Corea del Norte', 128, 'white-space:nowrap;text-align:center'), A, 37.55, rot=-2, seed=26, pad='44px 10px', sale=41.7)
      + ticket(120, 1120, 840, [('<i>›</i> grupo: TraderTraitor', 38.65, .5), ('<i>›</i> parte de: Lazarus Group', 39.25, .5), ('<i>›</i> ligado a Corea del Norte', 39.9, .5)], A, rot=1.5, size=40, sale=41.7))
f2 = (titular(['¿Cómo', '*entraron*?'], A, 41.9, top=TOP, size=170, seed=10)
      + nota(70, 720, '¿la laptop de un ingeniero?', A, 42.7, rot=-4, w=430, size=52)
      + nota(560, 760, '¿otros puntos de entrada?', A, 43.4, rot=4, w=430, size=52, color='#ffd0dc')
      + numero(200, 1310, '100%', A, 44.2, size=220, color='#f3eee4')
      + tacha(180, 1440, 650, A, 44.95, color='#ff6b6b')
      + sello(210, 1590, 'Sin confirmar', A, 45.05, size=96, rot=-4, color='#ffe14a'))
escena('e05-quien', S0, 46.3, fase(f1, A, sale=41.7) + fase(f2, A, entra=41.75), fondo='negra', ac='#ff6b6b', seed=6)

# ───────── 0:46 · Binance va a cubrir las pérdidas · ya abre otra vez los retiros por partes
S0 = 46.3; A = K.at(S0)
PARTES = ''.join(recorte(70 + i * 320, 1120, 300, 150, caja(p, 56, 'text-align:center;white-space:nowrap'), A, 51.15 + i * .18, rot=[-4, 3, -2][i], seed=33 + i, pad='48px 8px', cls=['amarillo', 'crema', 'crema'][i])
                 for i, p in enumerate(['Bitcoin ✓', 'Otra red…', 'Y otra…']))
b = (titular(['Binance va a', '*cubrir*', 'las pérdidas'], A, 46.5, top=TOP, size=130, seed=11)
     + ticket(90, 770, 900, [('<i>›</i> con su fondo SAFU y dinero propio', 48.1, .6)], A, rot=-1, size=36)
     + titular(['Retiros:', '_por partes_'], A, 49.5, top=880, size=100, seed=12)
     + PARTES
     + palomita(320, 1090, 80, A, 51.3))
escena('e06-cubre', S0, 52.6, b, seed=7, js3d=r"""
const c=caja_fuerte(330);P.at(c,540,1580,P.u(40));scene.add(c);c.rotation.set(.18,-.25,0);
const M=[];for(let i=0;i<22;i++){const m=moneda(24+i%3*7);scene.add(m);M.push({m,t:47.1+i*.24,x:440+(i*61)%200,g:i*1.9})}
return t=>{entra(c,t,46.6,.5);c.userData.bis.rotation.y=-1.9;c.rotation.y=-.25+.05*Math.sin(t*.8);
 for(const o of M){const u=(t-o.t)/.75;o.m.visible=u>=0&&u<1;if(u<0)continue;P.at(o.m,o.x,1290+250*u*u,P.u(90));o.m.rotation.set(1.57+o.g+u*5,o.g,0)}}""")

# ───────── 0:53 · lo que tienes en un exchange lo guarda otra empresa | esta vez Binance puede cubrir el robo | no siempre pasa
S0 = 52.6; A = K.at(S0)
f1 = (titular(['Tu cripto', 'la guarda', 'otra *empresa*'], A, 52.75, x=56.4, top=TOP, size=130, seed=13)
      + recorte(80, 800, 300, 160, caja('Tú', 110, 'text-align:center'), A, 53.25, rot=-3, seed=36, pad='30px 10px', sale=56.4)
      + flecha(390, 880, 640, 880, A, 53.9)
      + recorte(660, 800, 340, 160, caja('Exchange', 82, 'text-align:center'), A, 54.4, rot=3, seed=37, pad='40px 10px', sale=56.4)
      + mano(250, 1010, 'las llaves las tienen ellos', A, 55.3, size=62, color='var(--azul)'))
f2 = (titular(['Esta vez', 'Binance', '*puede cubrirlo*'], A, 56.65, x=58.75, top=TOP, size=128, seed=14)
      + palomita(820, 810, 160, A, 57.75))
f3 = (titular(['Y eso'], A, 58.95, top=TOP, size=140, seed=15)
      + sello(60, 530, 'No siempre pasa', A, 59.35, size=100, rot=-4)
      + recorte(90, 780, 900, 250, caja('Mt. Gox, 2014', 84, 'margin-bottom:8px') + ser('sus clientes esperaron <i>años</i>', 50), A, 60.0, rot=-1.5, seed=38, pad='32px 38px'))
escena('e07-custodia', S0, 61.37, fase(f1, A, sale=56.4) + fase(f2, A, entra=56.5, sale=58.75) + fase(f3, A, entra=58.85), fondo='cuad', seed=8, js3d=r"""
const c=caja_fuerte(380);P.at(c,540,1490,P.u(40));scene.add(c);c.rotation.set(.18,-.3,0);
return t=>{entra(c,t,53.1,.5);c.rotation.y=-.3+.07*Math.sin(t*.8);c.userData.bis.rotation.y=-1.3*P.eio(P.k(t,57,.6))+1.3*P.eio(P.k(t,59,.5))}""")

# ───────── 1:01 · abre tu exchange · verificación en dos pasos | direcciones de confianza | solo sale a donde tú lo aprobaste
S0 = 61.37; A = K.at(S0)
f1 = (titular(['Ahorita: abre', 'tu _exchange_'], A, 61.55, x=67.7, top=TOP, size=140, seed=16)
      + mano(90, 660, 'y revisa que tengas activada…', A, 63.6, size=60)
      + recorte(70, 790, 940, 230, caja('Verificación en dos pasos', 86, 'white-space:nowrap;text-align:center'), A, 65.4, rot=-1.5, seed=39, pad='66px 10px', cls='amarillo', sale=67.7)
      + palomita(900, 700, 110, A, 66.9)
      + ticket(240, 1080, 600, [('<i>›</i> código: 482 913', 66.6, .4)], A, rot=2, size=44, sale=67.7))
f2 = (titular(['Y las direcciones', 'de *confianza*'], A, 67.95, x=70.95, top=TOP, size=128, seed=17)
      + recorte(90, 720, 900, 150, caja('0x7f3a… mi wallet ✓', 66, 'white-space:nowrap'), A, 69.1, rot=-1, seed=40, pad='44px 34px', sale=70.95)
      + recorte(90, 910, 900, 150, caja('bc1q… mi ledger ✓', 66, 'white-space:nowrap'), A, 69.75, rot=1, seed=41, pad='44px 34px', sale=70.95))
f3 = (titular(['Solo sale a donde', '*tú* lo aprobaste'], A, 71.1, top=TOP, size=118, seed=18)
      + recorte(90, 690, 900, 150, caja('Tu wallet: aprobada', 70, 'white-space:nowrap;color:var(--verde)'), A, 72.2, rot=-1, seed=42, pad='42px 34px')
      + palomita(860, 660, 110, A, 72.6)
      + recorte(90, 900, 900, 150, caja('0xBAD… desconocida', 70, 'white-space:nowrap'), A, 73.1, rot=1, seed=43, pad='42px 34px')
      + tacha(120, 990, 780, A, 73.55)
      + sello(230, 1110, 'Rechazado', A, 74.0, size=112, rot=-5))
escena('e08-revisa', S0, 75.6, fase(f1, A, sale=67.7) + fase(f2, A, entra=67.75, sale=70.95) + fase(f3, A, entra=71.0), seed=9, js3d=r"""
const lp=P.laptop(330,'#3a3c42','#6ea8ff');P.at(lp,540,1650,P.u(60));lp.rotation.set(.45,-.3,0);scene.add(lp);
return t=>{entra(lp,t,62.1,.5);lp.userData.tapa.rotation.x=-1.85+1.65*P.eio(P.k(t,62.5,.7));lp.rotation.y=-.3+.06*Math.sin(t*.7)}""")

# ───────── 1:16 · los hackers tardaron unos 20 minutos · revisa tu exchange en menos tiempo
S0 = 75.6; A = K.at(S0)
f1 = (titular(['Los hackers:', 'unos *20 minutos*'], A, 75.8, x=79.2, top=TOP, size=128, seed=19)
      + numero(170, 680, N([(0, 20), (77.1, 0, 2.0)], suf=':00'), A, 77.05, size=280, color='#ff6b6b'))
f2 = (titular(['Tú: en', '_menos tiempo_'], A, 79.35, top=TOP, size=140, seed=20)
      + ticket(120, 690, 840, [('<i>›</i> abrir mi exchange', 79.9, .3), ('<i>›</i> dos pasos: activada', 80.45, .3), ('<i>›</i> direcciones de confianza', 81.0, .4)], A, rot=-1.5, size=44)
      + palomita(860, 1040, 130, A, 81.6))
escena('e09-tiempo', S0, 82.1, fase(f1, A, sale=79.2) + fase(f2, A, entra=79.25), fondo='negra', ac='#ff6b6b', seed=10, js3d=r"""
const c=caja_fuerte(380);P.at(c,540,1500,P.u(40));scene.add(c);c.rotation.set(.18,.3,0);
return t=>{entra(c,t,76.3,.5);c.userData.bis.rotation.y=-1.9*(1-P.eio(P.k(t,80.6,.7)));c.userData.vol.rotation.y=P.eio(P.k(t,81.2,.6))*6;c.rotation.y=.3+.06*Math.sin(t*.8)}""")

# ───────── 1:22 · Nos vemos en el próximo Log (y «Sígueme» encima)
S0 = 82.1; A = K.at(S0)
b = titular(['Nos vemos en', 'el próximo *Log*'], A, 82.25, top=TOP, size=140, seed=21) + mano(100, 680, '¿ya revisaste tu exchange? 👇', A, 83.4, size=62)
escena('e10-cierre', S0, FIN, b, seed=11, sigue=False)
SEG_INI = 82.6
S0 = SEG_INI; A = K.at(S0)
SEG = (K.nota(560, 960, '<div style="font-size:44px">Sígueme</div><div style="font-family:Archivo;font-weight:900;font-stretch:62%;font-size:84px;line-height:.9;text-transform:uppercase">El Log</div>'
              '<div style="font-size:40px;margin-top:6px">cada semana · Armando</div>', A, 82.7, rot=5, w=430, size=60)
       + sello(620, 1310, 'Seguir ✓', A, 83.7, size=60, rot=-4, color='var(--verde)'))
S(82.7, 'papel')
PIEZAS.append(('seguir', SEG_INI, FIN, K.page('', SEG, round(FIN - SEG_INI, 2), S0=SEG_INI, transparente=True)))

# ───────── cabecera de periódico + cintillo rojo (la cinta de El Log), encima de todo
CORRIDO = ['Binance: unos US$ 6,300 M robados el 29 de octubre', 'El FBI atribuye el robo a Corea del Norte (TraderTraitor)', 'El anterior récord era de unos US$ 1,500 M',
           'Binance promete cubrir las pérdidas', 'Los retiros regresan por partes', 'Activa la verificación en dos pasos', 'Usa direcciones de retiro de confianza']
CAPS = [(0.0, 'El robo'), (9.75, 'Es contigo'), (16.0, '10 redes'), (23.4, 'El récord'), (34.4, '¿Quién fue?'), (46.3, 'Binance responde'), (52.6, 'Tu dinero'), (61.37, 'Revisa'), (75.6, 'Tu tiempo'), (82.1, 'Cierre')]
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
CABE = (f'<div class="cab"><div class="mh"><div class="lg">El <i>Log</i></div><div class="ed"><b>Edición del día</b>N.º 12 · Binance</div></div>'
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
