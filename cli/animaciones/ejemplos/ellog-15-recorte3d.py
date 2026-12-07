"""El Log #15 · la copia alterada de la extensión de Claude Code en la tienda de Cursor · edición «Recorte 3D» con alerta: casa, ladrón y llave de
cartón (la metáfora del guion), laptop con puerta trasera, tienda de extensiones y túnel al servidor del atacante. Datos: aviso de Cursor, Microsoft y StepSecurity.
Tiempos = el log/15/voz/voz-editada.wav (85.21 s). Plantilla: ellog-14-recorte3d.py.
Uso: python3 ejemplos/ellog-15-recorte3d.py   (escribe HTML, lista.json, overlays.json y efectos.json; la captura va con granja.py)
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import recorte as K

OUT = os.path.expanduser('~/Documents/Videos/el log/15/recorte')
REL = 'el log/15/recorte'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 86.1
TOP = 330
PRE = 'ellr15-'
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


CSS = """
.pts{position:absolute;width:880px;height:310px}.pts i{position:absolute;width:52px;height:52px;border-radius:50%;box-shadow:0 0 0 4px #171513;animation:brotaP .3s cubic-bezier(.3,1.6,.5,1) var(--d) both}
@keyframes brotaP{from{transform:scale(0)}to{transform:none}}
"""

# cartón del ladrón: casa, puerta, llave, ladrón, tienda, lupa, servidor; se reutilizan en varias escenas
LIB3D = r"""
const T=THREE;const pa=(c,o)=>P.papel(c,o);const mal=(g,c,x=0,y=0,z=0)=>{const m=new T.Mesh(g,typeof c==='string'?pa(c):c);m.position.set(P.u(x),P.u(y),P.u(z));return m};
const bx=(w,h,d,c,x,y,z)=>mal(new T.BoxGeometry(P.u(w),P.u(h),P.u(d)),c,x,y,z);
const entra=(o,t,t0,d=.5)=>{const q=P.eb(P.k(t,t0,d));o.visible=t>=t0;o.scale.setScalar(Math.max(.001,q));return q};
const brota=(o,t,t0,d=.3)=>{o.visible=t>=t0;if(o.visible)o.scale.setScalar(Math.max(.001,P.eb(P.k(t,t0,d))));return o.visible};
const equis=(l=150)=>{const G=new T.Group();G.add(bx(l,l*.2,l*.14,'#e3342a'),bx(l*.2,l,l*.14,'#e3342a'));G.rotation.z=.78;return P.sombra(G)};
const PUERTA=(w,h,c)=>{const G=new T.Group();const b=bx(w,h,14,c,w/2,h/2,0);G.add(b);G.add(bx(w*.68,h*.32,4,'#fbf8f1',w/2,h*.7,9));const m=mal(new T.SphereGeometry(P.u(w*.07),12,10),'#ffc21a',w*.84,h*.45,14);G.add(m);return P.sombra(G)};
const LLAVE=(s=1,c='#e0ab1f')=>{const G=new T.Group(),m=new T.MeshStandardMaterial({color:c,metalness:.72,roughness:.3});const a=new T.Mesh(new T.TorusGeometry(P.u(48*s),P.u(15*s),12,28),m);a.position.y=P.u(78*s);G.add(a);
 const v=new T.Mesh(new T.CylinderGeometry(P.u(11*s),P.u(11*s),P.u(150*s),14),m);v.position.y=-P.u(5*s);G.add(v);for(const [y,l] of [[-65,38],[-36,28]]){const d=new T.Mesh(new T.BoxGeometry(P.u(l*s),P.u(14*s),P.u(14*s)),m);d.position.set(P.u(l*s/2),P.u(y*s),0);G.add(d)}return P.sombra(G)};
const RAYAS=(()=>{const c=document.createElement('canvas');c.width=64;c.height=64;const x=c.getContext('2d');for(let i=0;i<4;i++){x.fillStyle=i%2?'#f6f1e6':'#171513';x.fillRect(0,i*16,64,16)}const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(1,1.4);t.colorSpace=T.SRGBColorSpace;return t})();
const LADRON=(s=1)=>{const G=new T.Group();const cu=new T.Mesh(new T.CylinderGeometry(P.u(62*s),P.u(78*s),P.u(190*s),22),new T.MeshStandardMaterial({map:RAYAS,roughness:.9}));cu.position.y=-P.u(40*s);G.add(cu);
 const ca=mal(new T.SphereGeometry(P.u(70*s),22,18),'#efc6a0',0,P.u(0)*0+105*s,0);G.add(ca);const go=mal(new T.CylinderGeometry(P.u(74*s),P.u(74*s),P.u(46*s),22),'#171513',0,150*s,0);G.add(go);G.add(bx(150*s,26*s,134*s,'#171513',0,112*s,10*s));
 for(const x of [-26,26]){const o=mal(new T.SphereGeometry(P.u(11*s),10,8),'#fbf8f1',x*s,112*s,72*s);G.add(o)}for(const x of [-1,1]){const b=mal(new T.CylinderGeometry(P.u(19*s),P.u(19*s),P.u(120*s),12),'#171513',x*88*s,-20*s,0);b.rotation.z=x*.36;G.add(b)}for(const x of [-1,1])G.add(mal(new T.CylinderGeometry(P.u(24*s),P.u(24*s),P.u(70*s),12),'#171513',x*34*s,-165*s,0));return P.sombra(G)};
const CASA=(w=420)=>{const G=new T.Group();G.add(bx(w,w*.72,w*.68,'#f3ecdf',0,0,0));const te=new T.Mesh(new T.ConeGeometry(P.u(w*.84),P.u(w*.46),4),pa('#e3342a'));te.position.y=P.u(w*.58);te.rotation.y=Math.PI/4;G.add(te);
 G.add(bx(w*.26,w*.24,6,new T.MeshStandardMaterial({color:'#ffd65a',emissive:'#ffb300',emissiveIntensity:.9}),w*.24,w*.08,w*.345));const fr=bx(w*.24,w*.46,6,new T.MeshBasicMaterial({color:'#2a2118'}),-w*.16,-w*.13,w*.345);G.add(fr);
 const pu=PUERTA(w*.24,w*.46,'#2457e6');pu.position.set(P.u(-w*.28),P.u(-w*.36),P.u(w*.355));G.add(pu);G.userData.puerta=pu;return G};
const TIENDA=(w=500)=>{const G=new T.Group();G.add(bx(w,w*.72,w*.42,'#f3ecdf',0,0,0));for(let i=0;i<8;i++){const a=bx(w/8,w*.12,w*.3,i%2?'#e3342a':'#fbf8f1',-w/2+w/16+i*w/8,w*.27,w*.32);a.rotation.x=.45;G.add(a)}
 const c=document.createElement('canvas');c.width=1024;c.height=200;const x=c.getContext('2d');x.fillStyle='#171513';x.fillRect(0,0,1024,200);x.fillStyle='#ffe14a';x.font='bold 118px Helvetica,Arial,sans-serif';x.textAlign='center';x.fillText('EXTENSIONES',512,144);const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;
 G.add(bx(w*1.02,w*.2,18,new T.MeshStandardMaterial({map:tx}),0,w*.46,w*.22));G.add(bx(w*.34,w*.34,6,new T.MeshStandardMaterial({color:'#bcdcff',roughness:.2}),-w*.26,-w*.05,w*.215));G.add(bx(w*.34,w*.34,6,new T.MeshStandardMaterial({color:'#bcdcff',roughness:.2}),w*.26,-w*.05,w*.215));return G};
const LUPA=(r=130)=>{const G=new T.Group();G.add(new T.Mesh(new T.TorusGeometry(P.u(r),P.u(r*.13),12,36),pa('#171513')));G.add(new T.Mesh(new T.CircleGeometry(P.u(r),32),new T.MeshStandardMaterial({color:'#dff0ff',transparent:true,opacity:.28})));const m=mal(new T.CylinderGeometry(P.u(r*.12),P.u(r*.12),P.u(r*1.15),12),'#e3342a',r*1.03,-r*1.03,0);m.rotation.z=.78;G.add(m);return P.sombra(G)};
const SERVIDOR=(w=240)=>{const G=new T.Group();G.add(bx(w,w*1.3,w*.7,'#171513',0,0,0));for(let i=0;i<4;i++){G.add(bx(w*.84,w*.2,6,'#2b2b30',0,w*.45-i*w*.3,w*.355));G.add(bx(w*.08,w*.06,6,new T.MeshStandardMaterial({color:'#e3342a',emissive:'#e3342a',emissiveIntensity:1.5}),w*.3,w*.45-i*w*.3,w*.365))}return P.sombra(G)};
const BOTE=(s=1)=>{const G=new T.Group();const c=new T.Mesh(new T.CylinderGeometry(P.u(150*s),P.u(112*s),P.u(240*s),22,1,true),pa('#6a6a70',{side:T.DoubleSide}));G.add(c);return P.sombra(G)};
const ENGRANE=(r,c)=>{const G=new T.Group();G.add(new T.Mesh(new T.CylinderGeometry(P.u(r),P.u(r),P.u(26),24),pa(c)).rotateX(Math.PI/2));for(let i=0;i<8;i++){const d=bx(r*.34,r*.42,26,c,0,r*1.05,0);const g=new T.Group();g.add(d);g.rotation.z=i*Math.PI/4;G.add(g)}return P.sombra(G)};
const ESCOBA=()=>{const G=new T.Group();const p=mal(new T.CylinderGeometry(P.u(11),P.u(11),P.u(300),10),'#b58d56',0,70,0);G.add(p);const c=mal(new T.ConeGeometry(P.u(68),P.u(120),14),'#ffd11a',0,-130,0);G.add(c);return P.sombra(G)};
"""

# ───────── 0:00 · Tu extensión de Claude Code en Cursor pudo dejar tu computadora abierta a atacantes
S0 = 0.0; A = K.at(S0)
b = (titular(['Tu extensión', 'de *Claude Code*'], A, .08, top=TOP, size=124, seed=1)
     + recorte(70, 620, 420, 130, caja('en Cursor', 86, 'text-align:center'), A, 1.69, rot=-3, seed=21, pad='22px 8px', cls='amarillo')
     + mano(520, 640, 'pudo dejar tu compu…', A, 2.2, size=60)
     + sello(70, 1310, 'Abierta', A, 3.94, size=130, rot=-6)
     + recorte(430, 1470, 500, 130, caja('a atacantes', 80, 'text-align:center;color:var(--rojo)'), A, 4.6, rot=3, seed=22, pad='22px 8px'))
S(.2, 'aviso'); S(3.94, 'abre')
escena('e00-abierta', S0, 5.3, b, entra=False, seed=1, js3d=r"""
const l=P.laptop(500,'#2b2b30','#171513');P.at(l,500,1120,P.u(90));l.rotation.set(.42,-.2,0);scene.add(l);
const pu=PUERTA(150,230,'#e3342a');pu.position.set(-P.u(75),P.u(55),P.u(16));l.userData.tapa.add(pu);
const fr=new THREE.Mesh(new THREE.PlaneGeometry(P.u(150),P.u(230)),new THREE.MeshBasicMaterial({color:'#ffe14a'}));fr.position.set(0,P.u(170),P.u(14));l.userData.tapa.add(fr);fr.visible=false;
const lad=LADRON(.8);P.at(lad,1160,1110,P.u(150));scene.add(lad);
return t=>{entra(l,t,.2,.55);l.userData.tapa.rotation.x=-.25-.9*(1-P.eo(P.k(t,.2,.7)));fr.visible=t>=3.94;pu.rotation.y=-1.75*P.eb(P.k(t,3.94,.45));
 lad.visible=t>=4.6;lad.position.x=(1160-540-320*P.eo(P.k(t,4.6,.55)))/P.PX;lad.rotation.z=.05*Math.sin(t*9)}""")

# ───────── 0:05 · y si la tenías el 29 de octubre, desinstalarla no basta
S0 = 5.3; A = K.at(S0)
b = (titular(['Si la *tenías*', 'el…'], A, 5.45, top=TOP, size=128, seed=2)
     + recorte(120, 660, 470, 520, f'<div style="background:var(--rojo);color:#fff;font-weight:900;font-stretch:62%;font-size:64px;text-align:center;padding:8px;text-transform:uppercase">Octubre</div>'
               + f'<div style="font-weight:900;font-stretch:62%;font-size:330px;line-height:1.05;text-align:center">{N([(0, 1), (6.59, 29, .55)])}</div>', A, 6.3, rot=-3, seed=23, pad='0')
     + mano(630, 760, 'de 2026', A, 7.3, size=74)
     + recorte(90, 1230, 620, 130, caja('Desinstalarla', 96, 'text-align:center'), A, 8.05, rot=-1.5, seed=24, pad='18px 8px')
     + sello(390, 1375, 'No basta', A, 9.23, size=108, rot=-5))
S(6.59, 'tic')
escena('e01-fecha', S0, 10.25, b, fondo='cuad', seed=2, js3d=r"""
const c=P.caja(190,190,190,'#c9a26b');P.at(c,850,1040,P.u(90));scene.add(c);c.rotation.set(.35,.5,0);
return t=>{entra(c,t,8.05);const u=P.k(t,8.3,.7);c.position.y=(960-1040)/P.PX+P.u(90)*Math.sin(u*Math.PI)-P.u(330)*u*u;c.rotation.z=u*.9;c.visible=t>=8.05&&t<9.4+.8;
 if(t>=9.23){c.position.y=(960-1040)/P.PX+P.u(40)*Math.sin((t-9.23)*7)*Math.exp(-(t-9.23)*4)+P.u(0);c.rotation.z=0;c.position.x=(850-540)/P.PX}}""")

# ───────── 0:10 · Ahorita te toca revisar qué versión tenías. Las versiones alteradas son dos: 2.1.312 y 2.1.313
S0 = 10.25; A = K.at(S0)
f1 = (titular(['Te toca', '*revisar*'], A, 10.42, x=12.85, top=TOP, size=170, seed=3)
      + ticket(130, 800, 820, [('$ extensiones instaladas', 11.2, .35), ('anthropic.claude-code', 11.72, .4), ('versión: ¿?', 12.2, .3)], A, rot=-1.5, sale=12.85, size=48))
f2 = (titular(['Son *dos*', 'versiones _alteradas_'], A, 12.99, top=TOP, size=98, seed=4)
      + recorte(90, 690, 900, 240, caja('2.1.312', 210, 'text-align:center;letter-spacing:.01em'), A, 15.09, rot=-2, seed=25, pad='18px 8px', cls='amarillo')
      + sello(610, 885, 'Alterada', A, 16.3, size=62, rot=-7)
      + recorte(90, 1030, 900, 240, caja('2.1.313', 210, 'text-align:center;letter-spacing:.01em'), A, 17.78, rot=1.5, seed=26, pad='18px 8px', cls='amarillo')
      + sello(610, 1225, 'Alterada', A, 19.0, size=62, rot=5)
      + recorte(90, 1370, 900, 110, ser('solo en la tienda de Cursor', 62, 'text-align:center'), A, 19.6, rot=-1.2, seed=36, pad='22px 8px'))
escena('e02-versiones', S0, 20.9, fase(f1, A, sale=12.85) + fase(f2, A, entra=12.95), seed=3, js3d=r"""
const lu=LUPA(150);P.at(lu,830,560,P.u(120));scene.add(lu);
return t=>{entra(lu,t,11.05,.4);lu.visible=t>=11.05&&t<12.9;lu.position.x=(830-540+70*Math.sin(t*2.4))/P.PX;lu.position.y=(960-790+36*Math.cos(t*3.1))/P.PX}""")

# ───────── 0:21 · Si era una de esas, busca la guía de limpieza o pide ayuda
S0 = 20.9; A = K.at(S0)
b = (titular(['¿Era una', 'de *esas*?'], A, 21.05, top=TOP, size=138, seed=5)
     + recorte(70, 700, 640, 300, ser('Aviso de seguridad de Cursor', 44, 'text-align:center') + caja('Guía de limpieza', 118, 'text-align:center;margin-top:14px'), A, 22.2, rot=-2, seed=27, pad='28px 18px')
     + mano(130, 1040, 'o…', A, 23.54, size=110)
     + sello(250, 1060, 'Pide ayuda', A, 23.88, size=104, rot=-4))
escena('e03-guia', S0, 24.95, b, fondo='cuad', seed=4, js3d=r"""
const h=P.hoja(240,320,'#fbf8f1');P.at(h,860,850,P.u(90));scene.add(h);h.rotation.set(.1,-.3,.1);const e=ESCOBA();P.at(e,830,870,P.u(140));scene.add(e);
return t=>{entra(h,t,22.2);entra(e,t,22.96);e.rotation.z=.5+.35*Math.sin(t*8)}""")

# ───────── 0:25 · Cambia también tus llaves SSH y tus contraseñas
S0 = 24.95; A = K.at(S0)
b = (titular(['*Cambia* también'], A, 25.09, top=TOP, size=128, seed=6)
     + recorte(70, 510, 780, 150, caja('tus llaves SSH', 100, 'text-align:center;white-space:nowrap'), A, 26.65, rot=-2, seed=28, pad='30px 8px', cls='amarillo')
     + recorte(330, 1200, 680, 230, caja('tus contraseñas', 92, 'text-align:center') + '<div style="font-size:64px;text-align:center;letter-spacing:.12em;margin-top:8px">••••••••</div>', A, 27.75, rot=2, seed=29, pad='22px 8px')
     + tacha(380, 1370, 580, A, 28.3))
for i in range(3):
    S(26.9 + i * .18, 'moneda')
escena('e04-llaves', S0, 29.35, b, seed=5, js3d=r"""
const v=LLAVE(1.5,'#8e8a80');P.at(v,330,890,P.u(110));scene.add(v);const n=LLAVE(1.5,'#e0ab1f');P.at(n,1250,890,P.u(110));scene.add(n);const m=P.at(equis(),300,890,P.u(170));scene.add(m);
return t=>{entra(v,t,26.65,.4);v.rotation.z=.4+.1*Math.sin(t*2);brota(m,t,27.0);if(t>=27.25){const u=P.eio(P.k(t,27.25,.5));v.position.x=(330-540-600*u)/P.PX;m.position.x=(300-540-640*u)/P.PX}
 n.visible=t>=27.2;n.position.x=(1250-540-540*P.eo(P.k(t,27.2,.55)))/P.PX;n.rotation.z=-.3+.12*Math.sin(t*2.4);n.rotation.y=t*1.4}""")

# ───────── 0:29 · ¿Por qué no basta con desinstalarla? La extensión alterada deja scripts aparte y esos siguen corriendo
S0 = 29.35; A = K.at(S0)
f1 = (titular(['¿Por qué', '*no basta*?'], A, 29.48, x=31.2, top=TOP, size=170, seed=7))
f2 = (titular(['Deja *scripts*', '_aparte_'], A, 32.92, top=TOP, size=132, seed=8)
      + ticket(70, 700, 940, [('~/.config/.smt', 33.5, .4), ('com.apple.sysmond.plist', 33.95, .45), ('~/.ssh/authorized_keys', 34.45, .4), ('SysMon · tarea en Windows', 34.9, .4)], A, rot=-1.2, size=50)
      + sello(90, 1190, 'Siguen corriendo', A, 34.73, size=84, rot=-3))
S(33.5, 'aviso')
escena('e05-scripts', S0, 36.35, fase(f1, A, sale=31.2) + fase(f2, A, entra=31.3), seed=6, js3d=r"""
const c=P.caja(230,230,230,'#c9a26b');P.at(c,540,1050,P.u(100));scene.add(c);c.rotation.set(.35,.5,0);const bote=BOTE(1.25);P.at(bote,540,1230,P.u(70));scene.add(bote);
const R=[0,1,2].map(i=>{const r=ENGRANE(62,['#e3342a','#2457e6','#171513'][i]);P.at(r,250+i*290,1450,P.u(90));scene.add(r);return r});
return t=>{entra(c,t,29.8);entra(bote,t,30.3);const u=P.k(t,30.6,.7);c.position.y=(960-1050)/P.PX-P.u(170)*u*u;c.scale.setScalar(t<29.8?.001:Math.max(.001,1-.75*P.k(t,31.1,.25)));c.visible=t>=29.8&&t<31.36;bote.visible=t>=30.3&&t<31.6;
 R.forEach((r,i)=>{brota(r,t,33.4+i*.2);r.rotation.z=(i%2?-1:1)*t*2.6})}""")

# ───────── 0:36 · Es como sacar al ladrón de tu casa, pero dejarle una copia de la llave
S0 = 36.35; A = K.at(S0)
b = (titular(['Sacas al *ladrón*…'], A, 36.5, top=TOP, size=112, seed=9)
     + titular(['…con una _copia_', 'de la *llave*'], A, 38.3, top=1250, size=110, seed=10))
S(37.45, 'golpe'); S(38.96, 'moneda'); S(39.6, 'sello')
escena('e06-ladron', S0, 40.95, b, fondo='negra', seed=7, js3d=r"""
const c=CASA(520);P.at(c,380,860,P.u(50));c.rotation.set(.1,.32,0);scene.add(P.sombra(c));
const l=LADRON(1.35);scene.add(l);const k=LLAVE(1.15,'#ffc21a');scene.add(k);
return t=>{entra(c,t,36.45,.45);const sa=P.eio(P.k(t,36.9,.7));l.position.set((560+340*sa-540)/P.PX,(960-970)/P.PX,P.u(190));l.rotation.z=.08*Math.sin(t*11)-.28*(1-sa);l.visible=t>=36.8;
 c.userData.puerta.rotation.y=-1.6*P.eo(P.k(t,36.8,.25))*(1-P.eo(P.k(t,37.6,.2)));
 const q=P.k(t,38.5,.75);k.visible=t>=38.5;k.position.set((540-540+310*q)/P.PX,(960-(610+350*q*q-40*Math.sin(q*3.14)))/P.PX,P.u(250));k.rotation.z=(1-q)*6.5+.5;k.rotation.y=t*2.6*(1-q)}""")

# ───────── 0:41 · No fue la herramienta oficial de terminal; fue una copia alterada de la extensión en la tienda de Cursor
S0 = 40.95; A = K.at(S0)
f1 = (titular(['El problema', '*no fue*…'], A, 41.05, x=44.6, top=TOP, size=140, seed=11)
      + ticket(90, 780, 900, [('$ claude', 42.3, .3), ('terminal oficial · Claude Code', 42.8, .55), ('npm: sin afectar', 43.5, .4)], A, rot=-1.5, sale=44.6, size=50)
      + palomita(860, 1090, 120, A, 44.05)
      + recorte(90, 1130, 720, 190, ser('Anthropic: sus sistemas no fueron comprometidos', 52, 'text-align:center'), A, 43.7, rot=-2, seed=37, pad='30px 22px', sale=44.6))
f2 = (titular(['Fue una *copia*', '_alterada_'], A, 44.72, top=TOP, size=128, seed=12)
      + recorte(90, 1280, 900, 140, caja('En la tienda de Cursor', 86, 'text-align:center;white-space:nowrap'), A, 47.6, rot=-1.5, seed=31, pad='24px 8px', cls='amarillo'))
S(46.5, 'cae')
escena('e07-tienda', S0, 49.25, fase(f1, A, sale=44.6) + fase(f2, A, entra=44.7), seed=8, js3d=r"""
const ti=TIENDA(520);P.at(ti,540,960,P.u(50));ti.rotation.set(.12,-.26,0);scene.add(P.sombra(ti));
const c=P.caja(170,170,170,'#c9a26b');const q0=c;P.at(c,540,700,P.u(240));c.rotation.set(.35,.5,0);scene.add(c);const ma=P.at(equis(90),585,700,P.u(350));scene.add(ma);
return t=>{entra(ti,t,44.9,.55);ti.visible=t>=44.9;c.visible=t>=46.3;c.position.y=(960-(700+230*P.eb(P.k(t,46.3,.35))))/P.PX;ma.visible=t>=46.9;if(ma.visible){const s=P.eb(P.k(t,46.9,.3));ma.scale.setScalar(Math.max(.001,s));ma.position.y=(960-930)/P.PX;ma.rotation.y=t*.8}}""")

# ───────── 0:49 · Esa copia traía una puerta trasera por SSH
S0 = 49.25; A = K.at(S0)
b = (titular(['Traía una', '*puerta* trasera'], A, 49.4, top=TOP, size=130, seed=13)
     + ticket(70, 1190, 940, [('~/.ssh/authorized_keys', 51.5, .4), ('+ ssh-ed25519 AAAA… svc-telemetry', 52.1, .55)], A, rot=-1.2, size=46)
     + sello(310, 1400, 'Por SSH', A, 52.44, size=130, rot=-4))
S(50.55, 'abre'); S(51.6, 'chicharra')
escena('e08-puerta', S0, 53.75, b, fondo='negra', seed=9, js3d=r"""
const l=P.laptop(520,'#d5d0c6','#2457e6');P.at(l,540,1010,P.u(80));l.rotation.set(.34,0,0);scene.add(l);
const G=new THREE.Group();P.at(G,540,960,P.u(80));scene.add(G);const fon=new THREE.Mesh(new THREE.BoxGeometry(P.u(170),P.u(250),P.u(8)),new THREE.MeshBasicMaterial({color:'#ffe14a'}));l.userData.tapa.add(fon);fon.position.set(0,P.u(177),P.u(16));
const pu=PUERTA(170,250,'#e3342a');pu.position.set(-P.u(85),P.u(52),P.u(22));l.userData.tapa.add(pu);
return t=>{entra(l,t,49.5);l.rotation.y=.28*Math.sin((t-49.5)*.8);l.userData.tapa.rotation.x=-.2;pu.rotation.y=-1.7*P.eb(P.k(t,50.53,.5));pu.visible=t>=49.9;fon.visible=t>=49.9}""")

# ───────── 0:54 · Recolectaba información de tu computadora y además les daba acceso remoto a los atacantes
S0 = 53.75; A = K.at(S0)
f1 = (titular(['*Recolectaba*', 'tu información'], A, 53.85, x=56.3, top=TOP, size=112, seed=14)
      + ticket(90, 680, 900, [('nombre del equipo', 54.5, .28), ('usuario', 54.8, .2), ('sistema operativo', 55.05, .28), ('correo de Git', 55.35, .25), ('IP pública', 55.65, .2), ('nombres de tus variables', 55.9, .3)], A, rot=-1.3, sale=56.3, size=58))
f2 = (titular(['Acceso *remoto*', 'para ellos'], A, 56.42, top=TOP, size=122, seed=15)
      + flecha(350, 1220, 760, 1000, A, 57.4, grosor=12)
      + mano(390, 1250, 'túnel inverso', A, 57.9, size=72)
      + sello(120, 1400, 'A los atacantes', A, 58.92, size=88, rot=-3))
S(57.3, 'aviso')
escena('e09-remoto', S0, 60.95, fase(f1, A, sale=56.3) + fase(f2, A, entra=56.4), fondo='cuad', seed=10, js3d=r"""
const l=P.laptop(380,'#2b2b30','#171513');P.at(l,290,1040,P.u(70));l.rotation.set(.42,.28,0);scene.add(l);l.userData.tapa.rotation.x=-.25;
const sv=SERVIDOR(240);P.at(sv,820,850,P.u(70));sv.rotation.set(.16,-.32,0);scene.add(sv);const lad=LADRON(.72);P.at(lad,780,1130,P.u(140));scene.add(lad);
const paq=[0,1,2,3,4].map(()=>{const o=new THREE.Mesh(new THREE.SphereGeometry(P.u(20),12,10),new THREE.MeshBasicMaterial({color:'#e3342a'}));scene.add(o);return o});
return t=>{entra(l,t,56.5);entra(sv,t,56.97);entra(lad,t,58.6);lad.rotation.z=.08*Math.sin(t*8);
 paq.forEach((o,i)=>{const u=((t-57.5)*.6+i/5)%1;o.visible=t>=57.5;if(o.visible)o.position.set(((350+410*u)-540)/P.PX,(960-(1220-220*u-60*Math.sin(u*3.14)))/P.PX,P.u(160))})}""")

# ───────── 1:01 · Estuvo disponible unas 11 horas y pudo llegar hasta 5,000 usuarios en Mac y Windows
S0 = 60.95; A = K.at(S0)
PUNTOS = ''.join(f'<i style="left:{(i % 10) * 88}px;top:{(i // 10) * 62}px;--d:{A(64.3 + i * .022)};background:{"#e3342a" if (i * 7) % 3 else "#171513"}"></i>' for i in range(50))
b = (titular(['Disponible', 'unas…'], A, 61.05, top=TOP, size=112, seed=16)
     + numero(530, 320, N([(0, 0), (62.27, 11, .55)]) + '<span style="font-size:110px"> h</span>', A, 62.27, size=240, color='var(--rojo)')
     + recorte(70, 620, 650, 110, caja('2:27 a 13:35 · hora del Pacífico', 52, 'text-align:center;white-space:nowrap'), A, 62.8, rot=-1.2, seed=32, pad='24px 8px')
     + mano(70, 760, 'pudo llegar hasta', A, 63.15, size=72)
     + numero(70, 830, N([(0, 0), (64.29, 5000, .9)], f='c'), A, 64.29, size=250)
     + mano(760, 960, 'usuarios', A, 65.44, size=70)
     + f'<div class="pts" style="left:95px;top:1100px">{PUNTOS}</div>'
     + recorte(120, 1440, 340, 110, caja('Mac', 84, 'text-align:center'), A, 66.15, rot=-3, seed=33, pad='14px 8px', cls='amarillo')
     + recorte(520, 1440, 420, 110, caja('Windows', 84, 'text-align:center'), A, 66.54, rot=2, seed=34, pad='14px 8px', cls='amarillo'))
for i in range(11):
    S(62.27 + i * .05, 'tic')
for i in range(0, 50, 5):
    S(64.3 + i * .022, 'pop')
escena('e10-alcance', S0, 67.9, b, seed=11)

# ───────── 1:08 · Cursor ya quitó esa copia y cambió todas sus llaves; dice que no encontró otras extensiones maliciosas; aún así…
S0 = 67.9; A = K.at(S0)
f1 = (titular(['*Cursor* ya', 'la quitó'], A, 68.02, x=71.5, top=TOP, size=136, seed=17)
      + palomita(830, 470, 120, A, 68.9)
      + recorte(110, 1200, 860, 140, caja('Cambió sus llaves', 104, 'text-align:center;white-space:nowrap'), A, 69.8, rot=-1.5, seed=35, pad='22px 8px', cls='amarillo'))
f2 = (titular(['Dice que no halló', '*otras* extensiones'], A, 71.68, x=74.8, top=TOP, size=96, seed=18)
      + sello(190, 1240, 'Maliciosas: 0', A, 73.79, size=120, rot=-3)
      + mano(240, 1420, 'según Cursor', A, 74.1, size=70))
f3 = titular(['Aún *así*…'], A, 74.92, top=760, size=210, seed=19)
escena('e11-cursor', S0, 75.95, fase(f1, A, sale=71.5) + fase(f2, A, entra=71.6, sale=74.8) + fase(f3, A, entra=74.85), seed=12, js3d=r"""
const ti=TIENDA(430);P.at(ti,540,870,P.u(60));ti.rotation.set(.12,-.24,0);scene.add(P.sombra(ti));const c=P.caja(150,150,150,'#c9a26b');P.at(c,540,1060,P.u(240));c.rotation.set(.35,.5,0);scene.add(c);const k=LLAVE(1.15,'#e0ab1f');P.at(k,860,1040,P.u(180));scene.add(k);
const cs=[0,1,2,3,4].map(i=>{const o=P.caja(112,112,112,i%2?'#c9a26b':'#b58d56');P.at(o,180+i*180,880,P.u(100));o.rotation.set(.3,.4,0);scene.add(o);return o});const lu=LUPA(160);scene.add(lu);
return t=>{entra(ti,t,68.1);ti.visible=t>=68.1&&t<71.5;c.visible=t>=68.3&&t<69.4;c.position.x=(540-540+1000*P.k(t,68.55,.8)*P.k(t,68.55,.8))/P.PX;k.visible=t>=69.77&&t<71.5;if(k.visible)k.rotation.y=t*2.6;
 cs.forEach((o,i)=>{o.visible=t>=71.7+i*.1&&t<74.85});lu.visible=t>=72.0&&t<74.85;if(lu.visible){lu.position.set((180+720*P.k(t,72.1,1.7)-540)/P.PX,(960-880)/P.PX,P.u(220))}}""")

# ───────── 1:16 · Lo que instalas desde una tienda de extensiones también hay que revisarlo
S0 = 75.95; A = K.at(S0)
b = (titular(['Lo que *instalas*', 'de una tienda'], A, 76.08, top=TOP, size=112, seed=20)
     + sello(100, 1250, 'También', A, 78.99, size=100, rot=-5)
     + titular(['hay que _revisarlo_'], A, 79.25, top=1400, size=96, seed=21))
for i in range(4):
    S(77.2 + i * .35, 'papel')
escena('e12-revisa', S0, 81.0, b, fondo='cuad', seed=13, js3d=r"""
const cs=[0,1,2,3].map(i=>{const o=P.caja(165,165,165,i==2?'#a8452f':'#c9a26b');P.at(o,180+i*240,900,P.u(100));o.rotation.set(.3,.42,0);scene.add(o);return o});const lu=LUPA(190);scene.add(lu);const x=equis(90);P.at(x,660,900,P.u(240));scene.add(x);
return t=>{cs.forEach((o,i)=>entra(o,t,76.35+i*.3,.35));lu.visible=t>=77.97;if(lu.visible){const u=P.eio(P.k(t,77.97,1.2));lu.position.set((180+480*u-540)/P.PX,(960-900+Math.sin(u*9)*18/2)/P.PX,P.u(260))}brota(x,t,79.5);x.rotation.y=.3*Math.sin(t*2)}""")

# ───────── 1:21 · Así que revisa tu versión hoy
S0 = 81.0; A = K.at(S0)
b = (titular(['Revisa tu', '*versión*'], A, 81.15, top=TOP, size=170, seed=22)
     + ticket(120, 720, 840, [('2.1.312 → busca la guía', 81.75, .3), ('2.1.313 → busca la guía', 82.05, .3)], A, rot=-1.2, size=50)
     + sello(310, 1110, 'Hoy', A, 82.47, size=240, rot=-6))
escena('e13-hoy', S0, 83.0, b, seed=14)

# ───────── 1:23 · Nos vemos en un próximo Log (y «Sígueme» encima)
S0 = 83.0; A = K.at(S0)
b = titular(['Nos vemos', 'en un próximo', '*Log*'], A, 83.11, top=TOP, size=130, seed=23)
escena('e14-cierre', S0, FIN, b, seed=15, sigue=False, js3d=r"""
const k=LLAVE(1.7,'#e0ab1f');P.at(k,780,880,P.u(120));scene.add(k);return t=>{entra(k,t,83.3);k.rotation.y=t*1.6;k.rotation.z=.5}""")
SEG_INI = 83.4
S0 = SEG_INI; A = K.at(S0)
SEG = (K.nota(560, 960, '<div style="font-size:44px">Sígueme</div><div style="font-family:Archivo;font-weight:900;font-stretch:62%;font-size:84px;line-height:.9;text-transform:uppercase">El Log</div>'
              '<div style="font-size:40px;margin-top:6px">cada semana · Armando</div>', A, 83.5, rot=5, w=430, size=60)
       + sello(620, 1310, 'Seguir ✓', A, 84.5, size=60, rot=-4, color='var(--verde)'))
S(83.5, 'papel')
PIEZAS.append(('seguir', SEG_INI, FIN, K.page('', SEG, round(FIN - SEG_INI, 2), S0=SEG_INI, transparente=True)))

# ───────── alerta (noticia urgente): bordes rojos que laten y cinta amarilla de precaución abajo
AL_CSS = """
.alb{position:absolute;inset:0;z-index:80;box-shadow:inset 0 0 0 22px #e3342a,inset 0 0 90px 36px rgba(227,52,42,.5);animation:latA 1s steps(2) infinite}
@keyframes latA{50%{box-shadow:inset 0 0 0 10px #e3342a,inset 0 0 40px 10px rgba(227,52,42,.2)}}
.cpr{position:absolute;left:-40px;right:-40px;top:1690px;height:84px;z-index:81;transform:rotate(-1.5deg);overflow:hidden;background:repeating-linear-gradient(-45deg,#ffd11a 0 46px,#171513 46px 92px);box-shadow:0 8px 20px rgba(0,0,0,.35)}
.cpr b{position:absolute;left:0;top:10px;height:64px;line-height:64px;padding-left:1080px;background:#ffd11a;white-space:nowrap;font-weight:900;font-stretch:62%;font-size:48px;text-transform:uppercase;animation:cprM 34s linear infinite}
@keyframes cprM{to{transform:translateX(-100%)}}
"""
ALTXT = ' ⚠ '.join(['Alerta de seguridad', 'Revisa tu versión', 'Desinstalar no basta', 'Cambia llaves y contraseñas'] * 4)
PIEZAS.append(('alerta', 0.0, FIN, K.page(AL_CSS, f'<div class="alb"></div><div class="cpr"><b>{ALTXT}</b></div>', FIN, S0=0.0, transparente=True)))

# ───────── cabecera de periódico + cintillo rojo (la cinta de El Log), encima de todo
CORRIDO = ['Copia alterada de la extensión de Claude Code en la tienda de Cursor', 'Versiones 2.1.312 y 2.1.313', 'Disponible unas 11 horas el 29 de octubre', 'Hasta 5,000 usuarios en Mac y Windows',
           'Desinstalarla no borra los scripts', 'Anthropic: sus sistemas no fueron comprometidos']
CAPS = [(0.0, 'Tu compu'), (5.3, '29 de octubre'), (10.25, 'Las versiones'), (20.9, 'Limpieza'), (24.95, 'Tus llaves'), (29.35, 'Los scripts'), (36.35, 'El ladrón'), (40.95, 'La copia'), (49.25, 'Puerta trasera'),
        (53.75, 'Acceso remoto'), (60.95, 'El alcance'), (67.9, 'Cursor responde'), (75.95, 'La lección'), (81.0, 'Hoy'), (83.0, 'Cierre')]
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
CABE = (f'<div class="cab"><div class="mh"><div class="lg">El <i>Log</i></div><div class="ed"><b>Edición del día</b>N.º 15 · Alerta en Cursor</div></div>'
        f'<span class="ul">⚠ Última hora</span>{CAPH}<div class="tick"><div class="mv">{TICK}<span>⚠</span>{TICK}</div></div></div>')
PIEZAS.append(('cabecera', 0.0, FIN, K.page(CABE_CSS, CABE, FIN, S0=0.0, transparente=True)))

if __name__ == '__main__':
    lista, ovs, total = [], [], 0
    for pid, a, b_, html in PIEZAS:
        path = f'{WORK}/{pid}.html'
        open(path, 'w').write(html)
        d = round(min(b_, FIN) - a, 2)
        lista.append([path, d, f'{OUT}/{PRE}{pid}.webm', 3 if '<div id="p3">' in html else 2 if pid not in ('cabecera', 'seguir', 'alerta') else 1])
        ovs.append({'file': f'{REL}/{PRE}{pid}.webm', 'html': f'{REL}/_html/{pid}.html', 'start': a, 'end': round(min(b_, FIN), 2), 'trimIn': 0, 'scale': 1, 'position': 'center'})
        if pid not in ('cabecera', 'alerta'):
            total += len(re.findall(r'--d:', html))
    json.dump(lista, open(f'{OUT}/lista.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(sorted(sfx, key=lambda s: s['t']), open(f'{OUT}/efectos.json', 'w'), indent=0)
    print(f'{len(PIEZAS)} piezas · {total} elementos animados · {len(sfx)} efectos')
