"""Inventario #02 · el cable USB a 12 V para el módem · edición «Bauhaus» con objetos 3D.
Tarjetas de bloques en la mitad de arriba (sobre los monitores, sin tapar el gadget), salvo fibra y coaxial (0:58–1:33), que van a pantalla completa, y una capa 3D por sección con los objetos del tema en
colores primarios: módem que se apaga y prende, cable con su convertidor, powerbank que baja a 60 %, central con planta de luz, fibra con un
pulso de luz, poste con amplificador. Tiempos = inventario/2/voz/voz-editada.wav. Efectos en `SFX`, por sección → animaciones/efectos.json.
Uso: python3 ejemplos/inventario2-bauhaus3d.py   (escribe HTML, lista.json, overlays.json y efectos.json; la captura va con granja.py)
"""
import importlib.util, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import bauhaus as B
import recorte as K
from bauhaus import forma, N

HERE = os.path.dirname(os.path.abspath(__file__))
_sp = importlib.util.spec_from_file_location('v10bh', os.path.join(HERE, 'video10-bauhaus.py'))
V10 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(V10)
blq, h, s, lab = V10.blq, V10.h, V10.s, V10.lab

OUT = os.path.expanduser('~/Documents/Videos/inventario/2/animaciones')
REL = 'inventario/2/animaciones'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
PRE = 'ginv2-'
FIN = 106.75
PIEZAS, SFX = [], []
C = B.COL
CR, AM, AZ, RJ, NG, BL = C['crema'], C['amarillo'], C['azul'], C['rojo'], C['negro'], C['blanco']
VD = '#2b9a5a'
CSS = V10.CSS


def Z(t, tipo, dur=None, g=1, f=None):
    SFX.append({'t': round(t, 3), 'tipo': tipo, 'g': g, **({'dur': round(dur, 3)} if dur else {}), **({'f': f} if f else {})})


def bloque(x, y, w, hh, color, html, A, t, desde='izq', sale=None, hacia='izq', **kw):
    Z(t + .25, 'clic', g=.6)
    return blq(x, y, w, hh, color, html, A, t, desde=desde, sale=sale, hacia=hacia, **kw)


def et(txt, size, fondo, color=NG):
    return h(txt, size, f'padding:6px 18px;background:{fondo};color:{color};width:max-content')


def seccion(pid, a, b, body, js3d=None):
    PIEZAS.append((pid, a, b, B.page(CSS, body, round(b - a, 2), S0=a, transparente=True), 1))
    if js3d:
        html = K.page('', '', round(b - a, 2), S0=a, transparente=True, js3d=LIB3D + js3d).replace('const _Q=1000/12', 'const _Q=1000/30')
        PIEZAS.append((pid + '-3d', a, b, html, 3))


LIB3D = r"""
const T=THREE,M=(c,r=.55,m=0)=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m});
const caja=(w,h,d,c,x=0,y=0,z=0)=>{const o=new T.Mesh(new T.BoxGeometry(P.u(w),P.u(h),P.u(d)),typeof c==='string'?M(c):c);o.position.set(P.u(x),P.u(y),P.u(z));o.castShadow=o.receiveShadow=true;return o};
const cil=(r,h,c,x=0,y=0,z=0,seg=28)=>{const o=new T.Mesh(new T.CylinderGeometry(P.u(r),P.u(r),P.u(h),seg),typeof c==='string'?M(c):c);o.position.set(P.u(x),P.u(y),P.u(z));o.castShadow=true;return o};
const entra=(o,t,a,b=1e9,d=.45)=>{o.visible=t>=a&&t<b+.3;if(!o.visible)return 0;const q=P.eb(P.k(t,a,d))*(1-P.eio(P.k(t,b,.3)));o.scale.setScalar(Math.max(.001,q));return q};
const brilla=(c,i=1.6)=>new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:i,roughness:.4});
// módem: caja negra con antenas y cuatro luces
const modem=(w=340)=>{const G=new T.Group(),d=w*.68,hh=w*.2;G.add(caja(w,hh,d,'#faf7f0'));G.add(caja(w*1.01,hh*.22,d*1.01,'#1f4fd6',0,-hh*.42,0));
 for(const s of [-1,1]){const a=cil(w*.018,w*.46,'#e2352b',s*w*.42,w*.3,-d*.42,12);a.rotation.z=s*-.14;G.add(a)}
 const L=[0,1,2,3].map(i=>{const m=brilla('#2b9a5a',2);const o=caja(w*.05,w*.018,w*.03,m,-w*.27+i*w*.18,0,d*.505);G.add(o);return m});G.userData.luces=L;
 G.userData.prende=on=>L.forEach((m,i)=>{m.emissiveIntensity=on?(2+Math.sin(performance.now()*0)):0;m.color.set(on?'#2bd46a':'#333333');m.emissive.set(on?'#2bd46a':'#000000')});return G};
// powerbank: bloque negro con barra de carga
const banco=(w=170)=>{const G=new T.Group(),hh=w*1.8,d=w*.42;G.add(caja(w,hh,d,'#1f4fd6'));G.add(caja(w*.72,hh*.86,d*.03,'#151515',0,0,d*.51));
 const bar=caja(w*.6,hh*.72,d*.05,brilla('#f3c11b',1.1),0,0,d*.53);G.add(bar);G.userData.nivel=n=>{bar.scale.y=Math.max(.01,n);bar.position.y=-P.u(hh*.36)*(1-n)};return G};
// cable USB con convertidor a 12 V; se dibuja de un extremo al otro
const cable=(pts,c='#f3c11b',r=.012)=>{const cu=new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(P.u(p[0]),P.u(p[1]),P.u(p[2]||0))));const g=new T.TubeGeometry(cu,80,P.u(r*700),8);const o=new T.Mesh(g,M(c));o.castShadow=true;o.userData.curva=cu;o.userData.total=g.index.count;return o};
// casita
const casa=(w=170,c='#faf7f0')=>{const G=new T.Group();G.add(caja(w,w*.7,w*.7,c));const t=new T.Mesh(new T.ConeGeometry(P.u(w*.82),P.u(w*.5),4),M('#e2352b'));t.position.y=P.u(w*.6);t.rotation.y=Math.PI/4;t.castShadow=true;G.add(t);
 const v=brilla('#f3c11b',1.3);G.add(caja(w*.26,w*.26,w*.02,v,0,w*.02,w*.36));G.userData.v=v;return G};
// central con baterías y planta de luz
const central=(w=280)=>{const G=new T.Group();G.add(caja(w,w*.85,w*.7,'#1f4fd6'));for(let i=0;i<3;i++)G.add(caja(w*.2,w*.42,w*.05,brilla('#f3c11b',.9),-w*.3+i*w*.3,-w*.08,w*.36));
 const pl=caja(w*.4,w*.28,w*.4,'#e2352b',w*.82,-w*.28,0);G.add(pl);G.add(cil(w*.04,w*.3,'#151515',w*.92,w*.02,0,12));G.userData.pl=pl;return G};
// poste con amplificador
const poste=(hh=400)=>{const G=new T.Group();G.add(cil(14,hh,'#efe8da'));G.add(caja(190,12,12,'#efe8da',0,hh*.42,0));const a=caja(100,70,60,'#f3c11b',-50,hh*.2,0);G.add(a);const l=brilla('#2bd46a',2);G.add(caja(18,18,5,l,-50,hh*.2,32));G.userData.luz=l;return G};
const horiz=(o,rx=.3,ry=-.45)=>{o.rotation.set(rx,ry,0);return o};
"""


# ───────── 0:00 · Este cable USB a 12 voltios mantiene prendido tu módem cuando se va la luz
S0, E0 = .1, 6.15; A = B.at(S0)
seccion('s01-cable', S0, E0,
        bloque(60, 230, 620, 160, NG, h('INVENTARIO', 90, f'color:{CR}'), A, .15, sale=E0 - .45, pad='0 36px')
        + forma('c', 690, 215, 190, 190, RJ, A, .4, desde='der', sale=E0 - .45, hacia='der', z=7)
        + blq(690, 215, 190, 190, 'transparent', h('#02', 76, f'color:{BL};text-align:center;width:100%'), A, .4, desde='der', sale=E0 - .45, hacia='der', pad='0', z=8)
        + bloque(60, 410, 620, 130, AM, h('USB → 12 V', 84), A, 1.3, sale=E0 - .45, pad='0 36px')
        + bloque(60, 560, 520, 120, BL, h('módem prendido', 52), A, 3.3, sale=E0 - .45, pad='0 30px')
        + bloque(60, 700, 480, 110, RJ, h('sin luz en casa', 50, f'color:{BL}'), A, 4.8, sale=E0 - .45, pad='0 30px', z=6),
        r"""
const m=horiz(modem(300));P.at(m,790,620,P.u(70));scene.add(P.sombra(m));
const cb=cable([[-250,-40],[-120,60,30],[20,-20,20],[130,10]]);const g=new T.Group();g.add(cb);const cv=caja(80,44,34,'#e2352b',0,0,20);g.add(cv);P.at(g,750,780,P.u(90));scene.add(g);
const n=cb.userData.total;
return t=>{entra(m,t,.5);m.rotation.y=-.45+.15*Math.sin(t*.9);m.userData.prende(!(t>=5.2&&t<5.55));cb.geometry.setDrawRange(0,Math.floor(n*P.k(t,1,.9)));cv.visible=t>=1.5;g.visible=t>=1}""")
Z(3.4, 'pop'); Z(5.2, 'cierra', g=.7); Z(5.55, 'palomita', g=.7)

# ───────── 0:06 · con él mi módem aguantó hasta 10 horas · me costó solamente $30 pesos en AliExpress
S0, E0 = 6.3, 12.95; A = B.at(S0)
seccion('s02-diez', S0, E0,
        bloque(60, 230, 560, 240, NG, s('aguantó hasta', 40, f'color:{AM};font-weight:600') + f'<div class="h" style="font-size:130px;color:{CR};margin-top:6px">{N([(0, 0), (8.36, 10, .7)])}<span style="font-size:60px;margin-left:12px">horas</span></div>', A, 7.9, sale=E0 - .45, pad='0 36px')
        + bloque(60, 490, 400, 190, AM, h('$30', 96) + s('pesos', 40, 'font-weight:600;margin-top:2px'), A, 10.3, sale=E0 - .45, pad='0 36px')
        + bloque(480, 560, 340, 110, BL, h('AliExpress', 56), A, 11.2, desde='der', sale=E0 - .45, hacia='der', pad='0 26px'),
        r"""
const m=horiz(modem(280));P.at(m,800,410,P.u(70));scene.add(P.sombra(m));m.userData.prende(true);
const D=[...Array(10)].map((_,i)=>{const o=caja(38,38,38,brilla(i<8?'#2b9a5a':'#f3c11b',.6));o.position.set(P.u(-225+i*50),P.u(-105),0);m.add(o);return o});
return t=>{entra(m,t,6.5);m.rotation.y=-.45+.14*Math.sin(t*.9);D.forEach((o,i)=>{const a=8.36+i*.07;o.visible=t>=a;if(o.visible)o.scale.setScalar(Math.max(.01,P.eb(P.k(t,a,.3))))})}""")
for i in range(10):
    Z(8.36 + i * .07, 'blip', g=.5)
Z(10.3, 'moneda', g=.7)

# ───────── 0:13 · anuncian una batería para módem que promete hasta 4 horas
S0, E0 = 13.0, 17.85; A = B.at(S0)
seccion('s03-promesa', S0, E0,
        bloque(60, 230, 620, 180, BL, s('anuncian mucho', 40, 'font-weight:600') + h('batería para módem', 60, 'margin-top:4px'), A, 13.3, sale=E0 - .45, pad='0 36px')
        + bloque(60, 430, 360, 200, RJ, s('promete', 38, f'color:{BL};font-weight:600') + h('4 h', 100, f'color:{BL}'), A, 16.3, sale=E0 - .45, pad='0 36px'),
        r"""
const b=horiz(caja(250,150,170,'#e2352b'));b.add(caja(150,30,4,brilla('#f3c11b',1),0,20,86));P.at(b,800,480,P.u(70));scene.add(P.sombra(b));
const q=[0,1,2,3].map(i=>{const o=caja(40,40,6,'#faf7f0',-75+i*50,-30,87);b.add(o);return o});
return t=>{entra(b,t,14.4);b.rotation.y=-.45+.14*Math.sin(t*.9);q.forEach((o,i)=>{o.visible=t>=16.5+i*.12})}""")

# ───────── 0:18 · yo, con este cable y una powerbank, hasta 10 horas · y todavía le queda un 60 %
S0, E0 = 17.9, 29.95; A = B.at(S0)
seccion('s04-yo', S0, E0,
        bloque(60, 230, 640, 150, AZ, h('yo: cable + powerbank', 54, f'color:{BL}'), A, 18.1, sale=E0 - .45, pad='0 34px')
        + bloque(60, 400, 440, 220, NG, s('hasta', 40, f'color:{AM};font-weight:600') + f'<div class="h" style="font-size:120px;color:{CR}">{N([(0, 0), (22.45, 10, .7)])}<span style="font-size:56px;margin-left:10px">h</span></div>', A, 22.0, sale=E0 - .45, pad='0 32px')
        + bloque(60, 640, 520, 170, AM, s('y le queda como', 38, 'font-weight:600') + f'<div class="h" style="font-size:96px">{N([(0, 100), (27.8, 60, 1.4)])}%</div>', A, 26.0, sale=E0 - .45, pad='0 32px'),
        r"""
const pb=banco(170);horiz(pb,.15,-.4);P.at(pb,810,490,P.u(80));scene.add(P.sombra(pb));pb.userData.nivel(1);
return t=>{entra(pb,t,19.9);pb.rotation.y=-.4+.12*Math.sin(t*.8);pb.userData.nivel(1-.4*P.eio(P.k(t,27.8,1.4)))}""")
Z(20, 'encima', g=.8); Z(27.8, 'sube', 1.2, g=.5); Z(29.1, 'palomita', g=.6)

# ───────── 0:30 · ojo: lee la etiqueta detrás de tu módem · cuántos voltios · cuánta corriente
S0, E0 = 30.25, 39.95; A = B.at(S0)
seccion('s05-etiqueta', S0, E0,
        bloque(60, 230, 300, 130, RJ, h('OJO', 92, f'color:{BL}'), A, 30.4, sale=E0 - .45, pad='0 34px')
        + bloque(60, 380, 600, 130, NG, h('lee la etiqueta', 64, f'color:{CR}'), A, 32.4, sale=E0 - .45, pad='0 34px')
        + bloque(60, 530, 360, 130, AM, h('voltios', 70), A, 36.3, sale=E0 - .45, pad='0 34px')
        + bloque(60, 680, 400, 130, BL, h('corriente', 66), A, 39.0, sale=E0 - .45, pad='0 34px', dur=.45),
        r"""
const m=modem(300);P.at(m,800,430,P.u(70));scene.add(P.sombra(m));m.userData.prende(true);
const et=caja(190,4,110,'#faf7f0',0,-32,0);m.add(et);
const c=document.createElement('canvas');c.width=512;c.height=300;const x=c.getContext('2d');x.fillStyle='#faf7f0';x.fillRect(0,0,512,300);x.fillStyle='#151515';x.font='bold 74px Helvetica,Arial,sans-serif';x.fillText('¿? V',40,110);x.fillText('¿? A',40,220);
const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;const pl=new T.Mesh(new T.PlaneGeometry(P.u(180),P.u(105)),new T.MeshStandardMaterial({map:tx}));pl.rotation.x=Math.PI/2;pl.position.y=-P.u(35);m.add(pl);
return t=>{entra(m,t,30.6);const u=P.eio(P.k(t,33.4,1.1));m.rotation.set(.3+u*2.2,-.45*(1-u)+.08*Math.sin(t),0)}""")
Z(33.4, 'hoja', g=.5); Z(36.3, 'sello', g=.6); Z(39, 'sello', g=.6)

# ───────── 0:40 · yo tengo Telmex y Megacable · con los dos me ha funcionado · pero revisa el tuyo
S0, E0 = 40.0, 48.8; A = B.at(S0)
seccion('s06-marcas', S0, E0,
        bloque(60, 230, 420, 130, AZ, h('Telmex', 80, f'color:{BL}'), A, 40.4, sale=E0 - .45, pad='0 34px')
        + bloque(500, 230, 500, 130, RJ, h('Megacable', 76, f'color:{BL}'), A, 40.9, desde='der', sale=E0 - .45, hacia='der', pad='0 28px')
        + lab(390, 380, et('✓ con los dos', 50, VD, BL), A, 45.1, sale=E0 - .45)
        + bloque(60, 720, 600, 100, AM, h('revisa el tuyo', 60), A, 47.2, sale=E0 - .45, pad='0 30px', z=7),
        r"""
const a=horiz(modem(230));P.at(a,300,590,P.u(70));scene.add(P.sombra(a));const b=horiz(modem(230));P.at(b,780,590,P.u(70));scene.add(P.sombra(b));
return t=>{entra(a,t,40.7);entra(b,t,41.2);a.rotation.y=-.3+.1*Math.sin(t);b.rotation.y=-.6-.1*Math.sin(t);a.userData.prende(t>=45.1);b.userData.prende(t>=45.4)}""")
Z(45.1, 'palomita', g=.7); Z(45.4, 'palomita', g=.7)

# ───────── 0:49 · preguntan cómo vas a tener internet si se va la luz · lo que se apaga es tu módem, no la compañía
S0, E0 = 49.05, 58.35; A = B.at(S0)
seccion('s07-pregunta', S0, E0,
        bloque(60, 230, 880, 150, BL, h('«¿y sin luz, cómo hay internet?»', 56), A, 50.9, sale=E0 - .45, pad='0 30px')
        + bloque(60, 720, 420, 100, RJ, h('se apaga tu módem', 44, f'color:{BL}'), A, 55.3, sale=E0 - .45, pad='0 22px')
        + bloque(500, 720, 400, 100, AZ, h('no la compañía', 50, f'color:{BL}'), A, 56.5, desde='der', sale=E0 - .45, hacia='der', pad='0 22px'),
        r"""
const c=horiz(casa(210));P.at(c,280,560,P.u(70));scene.add(P.sombra(c));const m=modem(120);m.position.set(P.u(0),P.u(-120),P.u(150));c.add(m);
const ce=horiz(central(230),.25,.35);P.at(ce,720,540,P.u(60));scene.add(P.sombra(ce));
return t=>{entra(c,t,49.4);entra(ce,t,49.8);const on=t<55.4;m.userData.prende(on);c.userData.v.emissiveIntensity=on?1.3:.05}""")
Z(55.4, 'cierra', g=.7)

# ───────── 0:58–1:33 · FIBRA Y COAXIAL A PANTALLA COMPLETA (sin cámara): cada escena entra con el círculo de color y deja la anterior debajo mientras crece
TRASLAPE = .8


def pantalla(pid, a, sig, fondo, entra, body, js3d, css2='', css3=''):
    b = sig + TRASLAPE if css2 == '' else sig
    PIEZAS.append((pid, a, b, B.page(CSS + css2, body, round(b - a, 2), S0=a, fondo=fondo, entra=entra), 2))
    cx, cy = B.ESQ[entra]  # los objetos 3D entran con el mismo círculo que la hoja, para no asomarse sobre la escena anterior
    css3 += (f'@keyframes ci3{{from{{clip-path:circle(0px at {cx}px {cy}px)}}to{{clip-path:circle(2300px at {cx}px {cy}px)}}}}'
             '#p3{animation:ci3 .7s cubic-bezier(.7,0,.25,1) both}')
    html = K.page(css3, '', round(b - a, 2), S0=a, transparente=True, js3d=LIB3D + LIB_FIBRA + js3d).replace('const _Q=1000/12', 'const _Q=1000/30')
    PIEZAS.append((pid + '-3d', a, b, html, 3))


LIB_FIBRA = r"""
{const ps=new T.Mesh(new T.PlaneGeometry(80,120),new T.ShadowMaterial({opacity:.24}));ps.receiveShadow=true;scene.add(ps)}
const viaja=(o,a,b,r=P.u(8),c='#fff2a8')=>{const d=new T.Vector3().subVectors(b,a),m=new T.Mesh(new T.CylinderGeometry(r,r,1,12),brilla(c,1));m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.clone().normalize());m.userData={a,d,l:d.length()};o.add(m);return m};
const estira=(m,q)=>{m.visible=q>0;if(!q)return;m.scale.y=Math.max(.001,m.userData.l*q);m.position.copy(m.userData.a).addScaledVector(m.userData.d,q/2)};
const rayo=(w=90,c='#f3c11b')=>{const s=new T.Shape();[[.1,-1],[-.55,.15],[-.05,.15],[-.2,1],[.55,-.25],[.05,-.25],[.45,-1]].forEach((p,i)=>i?s.lineTo(p[0]*P.u(w),p[1]*P.u(w)):s.moveTo(p[0]*P.u(w),p[1]*P.u(w)));
 const g=new T.ExtrudeGeometry(s,{depth:P.u(w*.22),bevelEnabled:false});g.center();const o=new T.Mesh(g,brilla(c,.9));o.castShadow=true;return o};
const arco=(r,c,g=20)=>{const o=new T.Mesh(new T.TorusGeometry(P.u(r),P.u(g),12,48,Math.PI),M(c,.45));o.castShadow=true;return o};
const equis=(l=200,c='#e2352b')=>{const G=new T.Group();const a=caja(l,l*.17,l*.1,c),b=caja(l*.17,l,l*.1,c);G.add(a,b);G.rotation.z=.78;return G};
const ledes=(m,w,d=.68)=>[0,1,2,3].map(i=>{const o=caja(w*.075,w*.04,w*.02,brilla('#2bd46a',2.4),-w*.27+i*w*.18,0,w*d*.505);m.add(o);return o});
const brota=(o,t,a,d=.32)=>{o.visible=t>=a;if(o.visible)o.scale.setScalar(Math.max(.001,P.eb(P.k(t,a,d))));return o.visible};
"""

# 0:58 · sus centrales tienen baterías y plantas de luz, y el cable de fibra óptica no necesita electricidad
S0, E0 = 58.4, 65.0; A = B.at(S0)
pantalla('f1-central', S0, E0, CR, 'sd',
         forma('c', 150, 420, 780, 780, AM, A, 58.7, desde='arriba', z=2)
         + forma('barra', 0, 1095, 1080, 16, NG, A, 61.5, desde='izq', z=2)
         + bloque(60, 230, 640, 120, NG, h('SUS CENTRALES', 72, f'color:{CR}'), A, 58.55, pad='0 30px')
         + bloque(60, 370, 400, 110, AZ, h('baterías', 66, f'color:{BL}'), A, 59.6, pad='0 30px')
         + bloque(480, 370, 540, 110, RJ, h('plantas de luz', 62, f'color:{BL}'), A, 60.35, desde='der', pad='0 28px')
         + bloque(60, 1130, 620, 120, AM, h('fibra óptica', 78), A, 62.0, pad='0 30px', z=7)
         + bloque(60, 1270, 760, 120, BL, h('no necesita electricidad', 56), A, 63.0, pad='0 30px', z=7),
         r"""
const ed=horiz(caja(380,360,240,'#1f4fd6'),.18,.3);P.at(ed,370,760,P.u(90));scene.add(ed);
const pisos=[-1,0,1].map(i=>{const o=caja(70,180,12,brilla('#f3c11b',1.1),i*105,-40,124);ed.add(o);return o});
const techo=caja(390,26,250,'#151515',0,193,0);ed.add(techo);
const pl=horiz(caja(220,160,170,'#e2352b'),.18,-.3);P.at(pl,790,830,P.u(90));scene.add(pl);
const chim=cil(22,120,'#151515',50,130,0,14);pl.add(chim);const volante=cil(48,22,'#faf7f0',-62,0,92,20);volante.rotation.x=Math.PI/2;pl.add(volante);
const humo=[0,1,2,3,4].map(i=>{const o=new T.Mesh(new T.SphereGeometry(P.u(26),14,10),M('#151515',.8));scene.add(o);return o});
const fb=cable([[0,-225],[60,-330],[250,-345],[620,-300]],'#faf7f0',.02);P.at(fb,440,780,P.u(70));scene.add(fb);const n=fb.userData.total;
const fl=[0,1,2].map(()=>{const o=new T.Mesh(new T.SphereGeometry(P.u(24),16,12),brilla('#fff2a8',3));fb.add(o);return o});
const pz=new T.Group();pz.add(caja(120,90,60,'#151515'));for(const s of [-1,1])pz.add(caja(16,60,16,'#c9c2b4',s*28,75,0));pz.add(cil(16,40,'#151515',0,-60,0,12));P.at(pz,910,1290,P.u(70));scene.add(P.sombra(pz));
const x=equis(210);P.at(x,910,1290,P.u(130));scene.add(x);
return t=>{entra(ed,t,58.7);entra(pl,t,60.5);ed.rotation.y=.3+.06*Math.sin(t*.8);pl.rotation.y=-.3-.06*Math.sin(t*.8);
 pisos.forEach((o,i)=>brota(o,t,59.74+i*.12));
 const on=t>=60.6;volante.rotation.y=on?t*9:0;pl.position.y=(960-830)/P.PX+(on?.03*Math.sin(t*44):0);
 humo.forEach((o,i)=>{const u=((t-60.7)*.55+i/5)%1;o.visible=t>=60.7+i*.3;if(o.visible){o.position.set(P.u(300-20*Math.sin(u*5)),P.u(235+u*190),P.u(120));o.scale.setScalar(.35+u*1.5)}});
 fb.visible=t>=61.62;fb.geometry.setDrawRange(0,Math.floor(n*P.eio(P.k(t,61.62,.75))));
 fl.forEach((o,i)=>{const u=((t-62.5)*.5+i/3)%1;o.visible=t>=62.5;if(o.visible)o.position.copy(fb.userData.curva.getPoint(u))});
 entra(pz,t,63.3);pz.rotation.y=.3*Math.sin(t*1.2);brota(x,t,64.04)}""")
for t_, tp_, g_ in [(59.75, 'blip', .5), (59.87, 'blip', .5), (59.99, 'blip', .5), (60.6, 'encima', .7), (61.62, 'hoja', .5), (63.3, 'pop', .6), (64.04, 'sello', .8)]:
    Z(t_, tp_, g=g_)

# 1:05 · la señal viaja como un rayo de luz dentro del cable hasta tu casa
S0, E0 = 65.0, 69.35; A = B.at(S0)
pantalla('f2-rayo', S0, E0, NG, 'ii',
         bloque(60, 230, 620, 120, AM, h('la señal viaja', 74), A, 65.15, pad='0 30px')
         + bloque(60, 370, 800, 130, BL, h('como un rayo de luz', 78), A, 66.1, pad='0 30px')
         + bloque(60, 1160, 660, 120, AZ, h('dentro del cable', 72, f'color:{BL}'), A, 66.8, pad='0 30px')
         + bloque(60, 1300, 600, 130, RJ, h('hasta tu casa', 76, f'color:{BL}'), A, 67.8, pad='0 30px'),
         r"""
const G=new T.Group();P.at(G,0,830,P.u(60));scene.add(G);const L=800;
const vid=new T.Mesh(new T.CylinderGeometry(P.u(170),P.u(170),P.u(L),48,1,true),new T.MeshStandardMaterial({color:'#9fc7ff',transparent:true,opacity:.28,roughness:.15,side:T.DoubleSide,depthWrite:false}));
const nuc=new T.Mesh(new T.CylinderGeometry(P.u(120),P.u(120),P.u(L),40,1,true),new T.MeshStandardMaterial({color:'#dff0ff',transparent:true,opacity:.14,roughness:.1,side:T.DoubleSide,depthWrite:false}));
for(const o of [vid,nuc]){o.rotation.z=Math.PI/2;o.position.x=P.u(L/2-20);G.add(o)}
const anillos=[...Array(9)].map((_,i)=>{const o=new T.Mesh(new T.TorusGeometry(P.u(170),P.u(3),8,48),M('#9fc7ff',.3));o.rotation.y=Math.PI/2;o.position.x=P.u(i*100-20);G.add(o);return o});
const Z_=[];const n=11;for(let i=0;i<=n;i++)Z_.push(new T.Vector3(P.u(-20+(L-10)*i/n),P.u(i%2?100:-100),0));Z_[n].y=0;
const seg=[];for(let i=0;i<n;i++){seg.push(viaja(G,Z_[i],Z_[i+1],P.u(15),'#ffc800'))}
const cs=horiz(casa(330),.12,-.22);P.at(cs,890,800,P.u(60));scene.add(P.sombra(cs));
const cab=new T.Mesh(new T.SphereGeometry(P.u(30),18,14),brilla('#ffffff',4));G.add(cab);
return t=>{const h_=P.k(t,65.45,2.95)*n;seg.forEach((m,i)=>estira(m,Math.min(1,Math.max(0,h_-i))));
 const j=Math.min(n-1,Math.floor(h_));cab.visible=t>=65.45&&t<68.5;if(cab.visible){cab.position.lerpVectors(Z_[j],Z_[j+1],Math.min(1,h_-j))}
 entra(cs,t,67.8);const v=t>=68.42;cs.userData.v.emissiveIntensity=v?(1.6+.5*Math.sin(t*7)):.03;cs.rotation.y=-.22+.06*Math.sin(t)}""")
for i in range(11):
    Z(65.45 + i * 2.95 / 11, 'tic', g=.45)
Z(66.1, 'pop', g=.5); Z(67.85, 'encima', g=.7); Z(68.42, 'palomita', g=.8)

# 1:09 · por eso, si tu módem tiene energía, el internet sigue
S0, E0 = 69.35, 73.62; A = B.at(S0)
pantalla('f3-sigue', S0, E0, AM, 'id',
         forma('c', 110, 470, 860, 860, BL, A, 69.5, desde='abajo', z=2)
         + bloque(60, 230, 880, 130, NG, h('si tu módem tiene energía', 66, f'color:{CR}'), A, 69.95, pad='0 30px')
         + bloque(60, 1320, 760, 170, VD, h('el internet sigue', 88, f'color:{BL}'), A, 71.35, pad='0 30px', z=7),
         r"""
const m=horiz(modem(520),.34,-.42);P.at(m,620,1020,P.u(90));scene.add(P.sombra(m));m.userData.prende(false);const LD=ledes(m,520);
const pb=banco(130);horiz(pb,.12,.3);P.at(pb,170,1080,P.u(90));scene.add(P.sombra(pb));pb.userData.nivel(.6);
const cb=cable([[0,-160],[70,-235],[180,-180],[260,-100]],'#e2352b',.012);P.at(cb,170,1080,P.u(90));scene.add(cb);const n=cb.userData.total;
const A1=[arco(110,'#e2352b'),arco(190,'#1f4fd6'),arco(270,'#151515')];A1.forEach(o=>{P.at(o,620,850,P.u(90));scene.add(o)});
return t=>{entra(m,t,69.6);m.rotation.y=-.42+.1*Math.sin(t*.9);entra(pb,t,70.1);cb.visible=t>=70.42;cb.geometry.setDrawRange(0,Math.floor(n*P.k(t,70.42,.3)));LD.forEach((o,i)=>o.visible=t>=70.72+i*.05);
 A1.forEach((o,i)=>{brota(o,t,71.52+i*.2);if(o.visible&&t>72.3)o.scale.setScalar(1+.05*Math.sin((t-72.3-i*.25)*6))})}""")
Z(70.42, 'hoja', g=.5); Z(70.72, 'palomita', g=.8)
for i in range(3):
    Z(71.52 + i * .2, 'blip', g=.6)

# 1:14 · pero ojo, en muchas zonas el cable aún es coaxial, como el de una tele
S0, E0 = 73.62, 78.0; A = B.at(S0)
pantalla('f4-coaxial', S0, E0, RJ, 'si',
         bloque(60, 230, 620, 170, NG, h('PERO OJO', 112, f'color:{CR}'), A, 73.7, pad='0 30px')
         + bloque(60, 420, 500, 100, BL, h('en muchas zonas', 54), A, 74.35, pad='0 26px')
         + bloque(60, 1120, 560, 150, AM, s('el cable aún es', 44, 'font-weight:600') + h('coaxial', 92), A, 75.3, pad='0 30px')
         + bloque(60, 1290, 560, 110, BL, h('como el de una tele', 54), A, 76.6, pad='0 24px'),
         r"""
const pins=[[760,270],[880,420],[990,250],[1000,460]].map(p=>{const G=new T.Group();const c=new T.Mesh(new T.ConeGeometry(P.u(34),P.u(90),18),M('#faf7f0'));c.rotation.x=Math.PI;G.add(c);const b=new T.Mesh(new T.SphereGeometry(P.u(36),18,14),M('#faf7f0'));b.position.y=P.u(44);G.add(b);const i=new T.Mesh(new T.SphereGeometry(P.u(15),12,10),M('#151515'));i.position.set(0,P.u(46),P.u(28));G.add(i);P.at(G,p[0],p[1],P.u(60));scene.add(P.sombra(G));return G});
const C=new T.Group();P.at(C,0,760,P.u(90));C.rotation.x=.18;scene.add(C);
const capa=(r,l,c,mt=0)=>{const o=new T.Mesh(new T.CylinderGeometry(P.u(r),P.u(r),P.u(l),40),M(c,mt?.32:.6,mt));o.rotation.z=Math.PI/2;o.position.x=P.u(l/2-40);o.castShadow=true;C.add(o);o.userData.l=l;return o};
const L=[capa(112,430,'#151515'),capa(98,560,'#c9c2b4',.75),capa(78,690,'#faf7f0'),capa(26,840,'#d9843b',.8)];
const cu=cable([[810,760],[900,790],[880,900],[820,1010]].map(p=>[p[0]-540,960-p[1],0]),'#d9843b',.012);scene.add(cu);cu.position.z=P.u(90);const nc=cu.userData.total;
const tv=horiz(caja(360,240,110,'#151515'),.08,-.32);const pan=caja(310,195,6,brilla('#1f4fd6',1.1),0,0,57);tv.add(pan);for(const s of [-1,1]){const a=cil(5,120,'#151515',s*48,165,0,8);a.rotation.z=s*-.42;tv.add(a)}P.at(tv,840,1190,P.u(70));scene.add(P.sombra(tv));
return t=>{pins.forEach((o,i)=>brota(o,t,74.79+i*.12));C.visible=t>=75.3;
 const q=P.eio(P.k(t,75.3,.75));C.position.x=P.u(-540-(1-q)*850);L.forEach((o,i)=>{const u=P.eio(P.k(t,75.5+i*.09,.5));o.scale.y=.45+.55*u;o.position.x=P.u(o.userData.l*(.45+.55*u)/2-40)});C.rotation.y=.05*Math.sin(t);
 cu.visible=t>=76.6;cu.geometry.setDrawRange(0,Math.floor(nc*P.k(t,76.6,.4)));entra(tv,t,77.0);pan.material.emissiveIntensity=(Math.floor(t*12)%2?1.1:.8)}""")
Z(73.75, 'golpe', g=.7); Z(74.79, 'pop', g=.5); Z(74.91, 'pop', g=.5); Z(75.03, 'pop', g=.5); Z(75.15, 'pop', g=.5); Z(75.5, 'clunk', g=.7); Z(77.0, 'encima', g=.7)

# 1:18 · y ese cable tiene amplificadores en la calle, esos sí necesitan electricidad
S0, E0 = 78.0, 83.3; A = B.at(S0)
pantalla('f5-calle', S0, E0, AZ, 'sd',
         forma('barra', 0, 1340, 1080, 70, NG, A, 78.2, desde='izq', z=3)
         + forma('c', 780, 200, 240, 240, AM, A, 78.4, desde='der', z=2)
         + bloque(60, 230, 680, 120, AM, h('amplificadores', 88), A, 79.1, pad='0 30px', z=7)
         + bloque(60, 370, 400, 100, BL, h('en la calle', 62), A, 79.95, pad='0 28px', z=7)
         + bloque(60, 1430, 880, 130, RJ, h('sí necesitan electricidad', 66, f'color:{BL}'), A, 81.0, pad='0 28px', z=7),
         r"""
const X=[190,560,930];const po=X.map(x=>{const p=poste(720);P.at(p,x,1000,P.u(40));p.rotation.y=-.2;scene.add(P.sombra(p));return p});
const AX=X.map(x=>x-48);const CH=[];for(let i=0;i<2;i++){const a=AX[i],b=AX[i+1];const c=cable([[a,855],[(a+b)/2,925],[b,855]].map(p=>[p[0]-540,960-p[1],0]),'#151515',.008);c.position.z=P.u(70);scene.add(c);CH.push(c)}
const ent=cable([[-60,840],[60,920],[AX[0],855]].map(p=>[p[0]-540,960-p[1],0]),'#151515',.008);ent.position.z=P.u(70);scene.add(ent);CH.unshift(ent);
const ch=[0,1,2,3].map(()=>{const o=new T.Mesh(new T.SphereGeometry(P.u(17),14,10),brilla('#d9843b',2.4));o.position.z=P.u(70);scene.add(o);return o});
const R=X.map((x,i)=>{const r=rayo(78);P.at(r,x-48,730,P.u(110));scene.add(r);return r});
return t=>{po.forEach((p,i)=>{entra(p,t,78.15+i*.14)});CH.forEach(c=>c.visible=t>=78.5);
 ch.forEach((o,i)=>{const u=((t-78.7)*.3+i/4)%1;o.visible=t>=78.7;if(o.visible){const s=u*3,k=Math.min(2,Math.floor(s));o.position.copy(CH[k].userData.curva.getPoint(s-k));o.position.z=P.u(80)}});
 po.forEach((p,i)=>{const a=79.2+i*.22;const b=t>=a&&t<a+.25;p.userData.luz.emissiveIntensity=b?5:2.2;p.scale.x=t>=78.8?1:p.scale.x});
 R.forEach((r,i)=>{if(brota(r,t,81.3+i*.16)){r.position.y=(960-730)/P.PX+.06*Math.sin(t*5+i);r.material.emissiveIntensity=Math.floor(t*10+i)%2?1.4:.6;r.rotation.y=.35*Math.sin(t*2+i)}})}""")
Z(78.3, 'encima', g=.5); Z(78.45, 'encima', g=.5); Z(78.6, 'encima', g=.5)
for i in range(3):
    Z(79.2 + i * .22, 'blip', g=.6)
    Z(81.3 + i * .16, 'aviso', g=.45)

# 1:23 · tienen un respaldo, pero dura muy poco
S0, E0 = 83.3, 85.45; A = B.at(S0)
pantalla('f6-respaldo', S0, E0, CR, 'id',
         bloque(60, 230, 640, 150, AZ, h('tienen respaldo', 76, f'color:{BL}'), A, 83.38, pad='0 30px')
         + bloque(60, 1240, 800, 190, RJ, h('dura muy poco', 104, f'color:{BL}'), A, 84.55, pad='0 30px'),
         r"""
const B3=new T.Group();P.at(B3,520,800,P.u(100));B3.rotation.set(.22,-.34,0);scene.add(B3);
B3.add(caja(760,370,240,'#151515'));B3.add(caja(50,140,120,'#151515',405,0,0));B3.add(caja(700,310,10,'#2a2a2a',0,0,121));
const celda=[0,1,2,3,4].map(i=>{const m=brilla('#2bd46a',1.4);const o=caja(122,280,14,m,-268+i*134,0,127);B3.add(o);return o});
P.sombra(B3);
return t=>{entra(B3,t,83.45);const nv=1-P.k(t,84.27,.87);const on=Math.ceil(nv*5-1e-6);celda.forEach((o,i)=>{o.visible=i<on;o.material.color.set(on<=1?'#e2352b':'#2bd46a');o.material.emissive.set(on<=1?'#e2352b':'#2bd46a')});
 const vacio=on<=1&&Math.floor(t*10)%2;if(vacio)celda.forEach(o=>o.visible=false);B3.rotation.y=-.34+.05*Math.sin(t*2)}""")
for i in range(5):
    Z(84.27 + i * .87 / 5, 'blip', g=.55, f=880 - i * 130)

# 1:25 · así que si el apagón es largo o de toda la zona
S0, E0 = 85.45, 88.6; A = B.at(S0)
pantalla('f7-zona', S0, E0, NG, 'si',
         bloque(60, 230, 660, 130, RJ, h('si el apagón es largo', 58, f'color:{BL}'), A, 86.1, pad='0 28px')
         + bloque(60, 1400, 660, 130, AM, h('o de toda la zona', 66), A, 87.5, pad='0 28px'),
         r"""
const H=[];[[200,560],[540,520],[880,570],[190,830],[540,800],[890,840],[210,1120],[540,1090],[870,1130]].forEach((p,i)=>{const c=horiz(casa(205,i%3==1?'#faf7f0':'#efe8da'),.28,-.3+.03*i);P.at(c,p[0],p[1],P.u(50));scene.add(P.sombra(c));H.push(c)});
const A_=[.7,1.4,0,2.0,1.1,.4,1.7,.9,.2];
return t=>{H.forEach((c,i)=>{entra(c,t,85.55+.05*i);const off=87.7+A_[i]*.3;const ya=t>=off;c.userData.v.emissiveIntensity=ya?.0:1.8;c.userData.v.color.set(ya?'#222':'#f3c11b');c.userData.v.emissive.set(ya?'#000':'#f3c11b')})}""")
for a_ in sorted([.7, 1.4, 0, 2.0, 1.1, .4, 1.7, .9, .2]):
    Z(87.7 + a_ * .3, 'tic', g=.7)

# 1:29 · se te puede caer el internet aunque tu módem siga prendido
S0, E0 = 88.6, 93.5; A = B.at(S0)
FUERA = f'body{{animation:fueraP .45s cubic-bezier(.7,0,.9,.4) {E0 - .5 - S0:.2f}s forwards}}@keyframes fueraP{{to{{transform:translateX(-1200px)}}}}'
pantalla('f8-cae', S0, E0, RJ, 'id',
         bloque(60, 230, 720, 130, NG, h('se te puede caer', 78, f'color:{CR}'), A, 88.68, pad='0 30px')
         + bloque(60, 380, 520, 120, BL, h('el internet', 78), A, 89.55, pad='0 30px')
         + bloque(60, 1290, 620, 110, NG, h('aunque tu módem', 62, f'color:{CR}'), A, 90.35, pad='0 28px', z=7)
         + bloque(60, 1420, 620, 130, VD, h('siga prendido ✓', 66, f'color:{BL}'), A, 91.45, pad='0 28px', z=7),
         r"""
const m=horiz(modem(560),.34,-.38);P.at(m,540,1040,P.u(90));scene.add(P.sombra(m));m.userData.prende(true);const LD=ledes(m,560);
const AA=[arco(120,'#faf7f0'),arco(200,'#f3c11b'),arco(280,'#151515')];AA.forEach(o=>{P.at(o,540,860,P.u(90));scene.add(o)});
const x=equis(260,'#151515');P.at(x,540,720,P.u(140));scene.add(x);
return t=>{entra(m,t,88.75);m.rotation.y=-.38+.06*Math.sin(t);
 AA.forEach((o,i)=>{const c=89.75+(2-i)*.14;o.visible=t>=88.8&&t<c+.9;const u=P.k(t,c,.8);o.position.y=(960-860)/P.PX-u*u*P.u(1300);o.rotation.z=(i%2?1:-1)*u*1.4;o.scale.setScalar(Math.max(.001,P.eb(P.k(t,88.8+i*.07,.3))))});
 brota(x,t,90.05);LD.forEach((o,i)=>{o.material.emissiveIntensity=t>=90.4?2.6+1.4*Math.sin(t*6+i):2.2})}""", css2=FUERA, css3=FUERA)
Z(88.8, 'pop', g=.5); Z(89.75, 'cae', g=.7); Z(89.89, 'cae', g=.7); Z(90.03, 'cae', g=.7); Z(90.05, 'error', g=.6); Z(91.5, 'palomita', g=.8); Z(93.0, 'hoja', g=.5)

# ───────── 1:34 · este truco mantiene tu módem, no la red de la compañía
S0, E0 = 93.45, 99.05; A = B.at(S0)
seccion('s12-claro', S0, E0,
        bloque(60, 230, 660, 130, AM, h('este truco mantiene', 58), A, 95.3, sale=E0 - .45, pad='0 26px')
        + bloque(60, 380, 460, 130, VD, h('tu módem ✓', 66, f'color:{BL}'), A, 96.5, sale=E0 - .45, pad='0 26px')
        + bloque(60, 530, 640, 120, RJ, h('no la red de la compañía', 46, f'color:{BL}'), A, 97.5, sale=E0 - .45, pad='0 26px'),
        r"""
const m=horiz(modem(260));P.at(m,830,360,P.u(70));scene.add(P.sombra(m));
return t=>{entra(m,t,96.5);m.userData.prende(true);m.rotation.y=-.45+.14*Math.sin(t*.9)}""")
Z(96.6, 'palomita', g=.7); Z(97.6, 'sello', g=.6)

# ───────── 1:39 · ¿a ti cuánto te dura el internet cuando se va la luz? | 1:43 · nos vemos cuando toque revisar el inventario + Sígueme
S0, E0 = 99.1, 102.7; A = B.at(S0)
seccion('s13-cuentame', S0, E0,
        bloque(60, 230, 880, 240, BL, s('cuéntame en comentarios', 40, 'font-weight:600') + h('¿cuánto te dura el internet sin luz?', 62, 'margin-top:6px;line-height:1.05;white-space:normal;width:800px'), A, 99.3, sale=E0 - .4, pad='0 34px'))
S0, E0 = 102.7, FIN; A = B.at(S0)
seccion('s14-cierre', S0, E0,
        bloque(60, 230, 620, 150, NG, h('INVENTARIO', 86, f'color:{CR}'), A, 102.8, pad='0 34px')
        + bloque(60, 400, 740, 110, AM, h('nos vemos al revisarlo', 54), A, 103.5, pad='0 28px')
        + bloque(60, 530, 420, 130, RJ, h('Sígueme ✓', 66, f'color:{BL}'), A, 104.7, pad='0 28px'),
        r"""
const m=horiz(modem(260));P.at(m,830,700,P.u(70));scene.add(P.sombra(m));m.userData.prende(true);
const pb=banco(90);pb.rotation.z=1.57;pb.position.set(P.u(-200),P.u(-70),P.u(30));m.add(pb);pb.userData.nivel(.6);
return t=>{entra(m,t,103);m.rotation.y=-.45+.14*Math.sin(t*.9)}""")

if __name__ == '__main__':
    lista, ovs = [], []
    for pid, a, b_, html, peso in PIEZAS:
        path = f'{WORK}/{pid}.html'
        open(path, 'w').write(html)
        d = round(b_ - a, 2)
        lista.append([path, d, f'{OUT}/{PRE}{pid}.webm', peso])
        ovs.append({'file': f'{REL}/{PRE}{pid}.webm', 'html': f'{REL}/_html/{pid}.html', 'start': a, 'end': b_, 'trimIn': 0, 'scale': 1, 'position': 'center'})
    json.dump(lista, open(f'{OUT}/lista.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(sorted(SFX, key=lambda e: e['t']), open(f'{OUT}/efectos.json', 'w'), indent=0)
    print(f'{len(PIEZAS)} piezas · {len(SFX)} efectos')
