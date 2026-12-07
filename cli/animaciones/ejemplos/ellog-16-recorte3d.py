"""El Log #16 · la puerta trasera de fábrica en TV Box con Android certificados · edición «Recorte 3D» con alerta: TV Box, tele, fábrica,
casa y llave del vendedor (la metáfora del guion), servidores tumbados, sello de certificado que se cuartea y router con red de invitados.
Datos: Google (GTIG) y 9to5Google, 2 nov 2026: Videostrong (Shenzhen) metió el backdoor XCPE en ~1.3 millones de TV Box certificados.
Tiempos = el log/16/voz/voz-editada.wav (89.57 s). Plantilla: ellog-15-recorte3d.py.
Uso: python3 ejemplos/ellog-16-recorte3d.py   (escribe HTML, lista.json, overlays.json y efectos.json; la captura va con granja.py)
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import recorte as K

OUT = os.path.expanduser('~/Documents/Videos/el log/16/recorte')
REL = 'el log/16/recorte'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
FIN = 90.4
TOP = 330
PRE = 'ellr16-'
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

# cartón de la sala: TV Box, tele, fábrica, casa, llave, servidor, sello de certificado y router; se reutilizan en varias escenas
LIB3D = r"""
const T=THREE;const pa=(c,o)=>P.papel(c,o);const mal=(g,c,x=0,y=0,z=0)=>{const m=new T.Mesh(g,typeof c==='string'?pa(c):c);m.position.set(P.u(x),P.u(y),P.u(z));return m};
const bx=(w,h,d,c,x,y,z)=>mal(new T.BoxGeometry(P.u(w),P.u(h),P.u(d)),c,x,y,z);
const luz=(c,i=1.6)=>new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:i});
const entra=(o,t,t0,d=.5)=>{const q=P.eb(P.k(t,t0,d));o.visible=t>=t0;o.scale.setScalar(Math.max(.001,q));return q};
const brota=(o,t,t0,d=.3)=>{o.visible=t>=t0;if(o.visible)o.scale.setScalar(Math.max(.001,P.eb(P.k(t,t0,d))));return o.visible};
const equis=(l=150)=>{const G=new T.Group();G.add(bx(l,l*.2,l*.14,'#e3342a'),bx(l*.2,l,l*.14,'#e3342a'));G.rotation.z=.78;return P.sombra(G)};
const PUERTA=(w,h,c)=>{const G=new T.Group();const b=bx(w,h,14,c,w/2,h/2,0);G.add(b);G.add(bx(w*.68,h*.32,4,'#fbf8f1',w/2,h*.7,9));const m=mal(new T.SphereGeometry(P.u(w*.07),12,10),'#ffc21a',w*.84,h*.45,14);G.add(m);return P.sombra(G)};
const LLAVE=(s=1,c='#e0ab1f')=>{const G=new T.Group(),m=new T.MeshStandardMaterial({color:c,metalness:.72,roughness:.3});const a=new T.Mesh(new T.TorusGeometry(P.u(48*s),P.u(15*s),12,28),m);a.position.y=P.u(78*s);G.add(a);
 const v=new T.Mesh(new T.CylinderGeometry(P.u(11*s),P.u(11*s),P.u(150*s),14),m);v.position.y=-P.u(5*s);G.add(v);for(const [y,l] of [[-65,38],[-36,28]]){const d=new T.Mesh(new T.BoxGeometry(P.u(l*s),P.u(14*s),P.u(14*s)),m);d.position.set(P.u(l*s/2),P.u(y*s),0);G.add(d)}return P.sombra(G)};
const CASA=(w=420)=>{const G=new T.Group();G.add(bx(w,w*.72,w*.68,'#f3ecdf',0,0,0));const te=new T.Mesh(new T.ConeGeometry(P.u(w*.84),P.u(w*.46),4),pa('#e3342a'));te.position.y=P.u(w*.58);te.rotation.y=Math.PI/4;G.add(te);
 G.add(bx(w*.26,w*.24,6,luz('#ffd65a',.9),w*.24,w*.08,w*.345));const fr=bx(w*.24,w*.46,6,new T.MeshBasicMaterial({color:'#2a2118'}),-w*.16,-w*.13,w*.345);G.add(fr);
 const pu=PUERTA(w*.24,w*.46,'#2457e6');pu.position.set(P.u(-w*.28),P.u(-w*.36),P.u(w*.355));G.add(pu);G.userData.puerta=pu;return G};
// TV Box: cajita negra con LED (userData.led) y puertita trasera roja que se abre (userData.pt)
const TVBOX=(w=300)=>{const G=new T.Group();const cu=new T.Mesh(new T.BoxGeometry(P.u(w),P.u(w*.22),P.u(w)),new T.MeshStandardMaterial({color:'#1d1d22',roughness:.45,metalness:.2}));G.add(cu);
 G.add(bx(w*.98,w*.03,w*.98,'#2f2f36',0,w*.125,0));const led=bx(w*.06,w*.04,6,luz('#3ce07a',2),w*.36,-w*.02,w*.5);G.add(led);
 const c=document.createElement('canvas');c.width=512;c.height=128;const x=c.getContext('2d');x.fillStyle='#1d1d22';x.fillRect(0,0,512,128);x.fillStyle='#e9e4da';x.font='bold 74px Helvetica,Arial,sans-serif';x.textAlign='center';x.fillText('TV BOX',256,92);
 const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;const fr=new T.Mesh(new T.PlaneGeometry(P.u(w*.55),P.u(w*.14)),new T.MeshBasicMaterial({map:tx}));fr.position.set(P.u(-w*.12),0,P.u(w*.502));G.add(fr);
 const pt=PUERTA(w*.2,w*.17,'#e3342a');pt.position.set(P.u(w*.5),P.u(-w*.085),P.u(w*.1));pt.rotation.y=Math.PI/2;G.add(pt);
 const hu=bx(w*.2,w*.17,4,luz('#ff5a3c',1.2),w*.503,0,0);hu.rotation.y=Math.PI/2;G.add(hu);G.userData.led=led;G.userData.pt=pt;return P.sombra(G)};
const TELE=(w=560)=>{const G=new T.Group();G.add(bx(w,w*.6,w*.05,'#171513',0,0,0));const sc=bx(w*.93,w*.52,4,luz('#6ea8ff',.45),0,0,w*.027);G.add(sc);
 G.add(bx(w*.06,w*.14,w*.06,'#171513',0,-w*.36,0),bx(w*.42,w*.03,w*.2,'#171513',0,-w*.43,0));G.userData.pantalla=sc;return P.sombra(G)};
const FABRICA=(w=520)=>{const G=new T.Group();G.add(bx(w,w*.42,w*.5,'#d8cbb2',0,0,0));for(let i=0;i<3;i++){const s=new T.Mesh(new T.ConeGeometry(P.u(w*.2),P.u(w*.18),4),pa('#a8452f'));s.position.set(P.u(-w*.32+i*w*.32),P.u(w*.3),0);s.rotation.y=Math.PI/4;G.add(s)}
 for(const x of [-.34,.08]){G.add(mal(new T.CylinderGeometry(P.u(w*.06),P.u(w*.07),P.u(w*.5),14),'#6a6a70',w*x,w*.45,-w*.12))}for(let i=0;i<4;i++)G.add(bx(w*.13,w*.11,6,luz('#ffd65a',.7),-w*.36+i*w*.24,0,w*.252));
 G.add(bx(w*.2,w*.2,6,'#2a2118',0,-w*.11,w*.252));return P.sombra(G)};
const humo=(n,x0,y0)=>{const H=[];for(let i=0;i<n;i++){const o=P.bola(34,'#d6d1c6',i+3);H.push(o);scene.add(o)}return (t,t0)=>H.forEach((o,i)=>{const u=((t-t0)*.35+i/n)%1;o.visible=t>=t0;o.position.set(P.u(x0-540+40*u),P.u(960-y0+260*u),P.u(40));o.scale.setScalar(.5+u)})};
const SERVIDOR=(w=240)=>{const G=new T.Group();G.add(bx(w,w*1.3,w*.7,'#171513',0,0,0));const L=[];for(let i=0;i<4;i++){G.add(bx(w*.84,w*.2,6,'#2b2b30',0,w*.45-i*w*.3,w*.355));const l=bx(w*.08,w*.06,6,luz('#e3342a',1.5),w*.3,w*.45-i*w*.3,w*.365);L.push(l);G.add(l)}G.userData.leds=L;return P.sombra(G)};
// sello de certificado: medalla con listones y palomita; userData.grietas aparecen cuando se cuartea
const SELLO=(r=150,c='#2c9a5a')=>{const G=new T.Group();const d=new T.Mesh(new T.CylinderGeometry(P.u(r),P.u(r),P.u(26),36),pa(c));d.rotation.x=Math.PI/2;G.add(d);
 const an=new T.Mesh(new T.TorusGeometry(P.u(r*.82),P.u(r*.05),8,40),pa('#fbf8f1'));an.position.z=P.u(14);G.add(an);
 for(const s of [-1,1]){const l=bx(r*.34,r*.95,10,c,s*r*.36,-r*1.05,-6);l.rotation.z=s*.32;G.add(l)}
 const p1=bx(r*.5,r*.14,14,'#fbf8f1',-r*.16,-r*.08,16);p1.rotation.z=-.8;const p2=bx(r*.9,r*.14,14,'#fbf8f1',r*.16,r*.06,16);p2.rotation.z=.85;G.add(p1,p2);
 const gr=new T.Group();for(const [x,y,l,a] of [[-.3,.2,.9,1.1],[.25,-.15,.8,-.6],[.05,.45,.6,.2],[-.1,-.45,.7,2.4]]){const g=bx(r*l,r*.05,30,'#171513',r*x,r*y,8);g.rotation.z=a;gr.add(g)}gr.visible=false;G.add(gr);G.userData.grietas=gr;return P.sombra(G)};
const ROUTER=(w=300,c='#fbf8f1')=>{const G=new T.Group();G.add(bx(w,w*.2,w*.6,c,0,0,0));const L=[];for(let i=0;i<5;i++){const l=bx(w*.06,w*.04,6,luz('#3ce07a',1.6),-w*.32+i*w*.16,0,w*.302);L.push(l);G.add(l)}
 for(const x of [-.38,.38]){const a=mal(new T.CylinderGeometry(P.u(w*.025),P.u(w*.025),P.u(w*.55),10),'#171513',w*x,w*.36,-w*.2);a.rotation.z=x*-.3;G.add(a)}G.userData.leds=L;return P.sombra(G)};
const TEL=(h=230,c='#2457e6')=>{const G=new T.Group();G.add(bx(h*.5,h,h*.08,'#171513',0,0,0));G.add(bx(h*.44,h*.86,4,luz(c,.5),0,0,h*.042));return P.sombra(G)};
const MURO=(w,h)=>{const G=new T.Group();for(let f=0;f*60<h;f++)for(let i=0;i*120<w+60;i++)G.add(bx(112,52,60,(i+f)%3?'#a8452f':'#b9573c',-w/2+i*120+(f%2)*60,f*60,0));return P.sombra(G)};
const linea=(c='#171513')=>{const m=new T.Mesh(new T.CylinderGeometry(P.u(7),P.u(7),1,8),pa(c));scene.add(m);return (a,b)=>{const d=b.clone().sub(a);m.position.copy(a).add(b).multiplyScalar(.5);m.scale.y=Math.max(.001,d.length());m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.normalize())}};
const V3=(x,y,z=150)=>new T.Vector3(P.u(x-540),P.u(960-y),P.u(z));
"""

# ───────── 0:00 · Tu TV Box con Android puede traer una puerta trasera aunque esté certificado
S0 = 0.0; A = K.at(S0)
b = (titular(['Tu *TV Box*'], A, .1, top=TOP, size=170, seed=1)
     + recorte(560, 560, 460, 120, caja('con Android', 76, 'text-align:center;white-space:nowrap'), A, .94, rot=3, seed=21, pad='22px 8px', cls='amarillo')
     + mano(80, 1180, 'puede traer…', A, 1.78, size=66)
     + sello(80, 1290, 'Puerta trasera', A, 2.41, size=104, rot=-5)
     + recorte(200, 1470, 760, 130, caja('aunque esté certificado', 74, 'text-align:center;white-space:nowrap;color:var(--rojo)'), A, 3.54, rot=-1.5, seed=22, pad='24px 8px'))
S(.2, 'aviso'); S(2.88, 'abre')
escena('e00-tvbox', S0, 5.3, b, entra=False, seed=1, js3d=r"""
const tv=TELE(560);P.at(tv,340,780,P.u(20));tv.rotation.set(.06,.32,0);scene.add(tv);
const bo=TVBOX(320);P.at(bo,640,1030,P.u(170));bo.rotation.set(.45,-.55,0);scene.add(bo);
const se=SELLO(80);P.at(se,880,860,P.u(230));scene.add(se);
return t=>{entra(tv,t,.15,.5);entra(bo,t,.5,.5);bo.rotation.y=-.55+.25*Math.sin(t*1.3);bo.userData.pt.rotation.y=Math.PI/2+1.6*P.eb(P.k(t,2.88,.45));
 bo.userData.led.material.color.set(t>=2.88?'#e3342a':'#3ce07a');bo.userData.led.material.emissive.set(t>=2.88?'#e3342a':'#3ce07a');tv.userData.pantalla.material.emissive.set(t>=2.88&&Math.sin(t*14)>0?'#e3342a':'#6ea8ff');
 brota(se,t,3.9);se.rotation.y=t*1.8}""")

# ───────── 0:05 · Así que si tienes uno en casa, ahora toca revisarlo
S0 = 5.3; A = K.at(S0)
b = (titular(['¿Tienes uno', 'en *casa*?'], A, 5.45, top=TOP, size=140, seed=2)
     + mano(110, 1270, 'ahora toca…', A, 7.04, size=78)
     + sello(250, 1390, 'Revisarlo', A, 7.77, size=150, rot=-5))
escena('e01-casa', S0, 8.9, b, fondo='cuad', seed=2, js3d=r"""
const c=CASA(440);P.at(c,540,930,P.u(40));c.rotation.set(.12,.35,0);scene.add(P.sombra(c));const bo=TVBOX(150);P.at(bo,560,1100,P.u(330));bo.rotation.set(.4,-.5,0);scene.add(bo);
return t=>{entra(c,t,5.6,.5);c.userData.puerta.rotation.y=-1.5*P.eo(P.k(t,6.3,.4));bo.visible=t>=6.5;if(bo.visible){const u=P.eo(P.k(t,6.5,.6));bo.position.set(P.u(-30+260*u),P.u(-140+40*Math.sin(u*3.14)),P.u(330));bo.rotation.y=-.5+t*1.2}}""")

# ───────── 0:09 · Primero ve qué marca y qué modelo tienes; los titulares todavía no dicen qué marcas; cuando las digan sabrás si es la tuya
S0 = 8.9; A = K.at(S0)
f1 = (numero(820, 290, '1', A, 9.14, size=300, color='var(--rojo)')
      + titular(['Ve *marca*', 'y _modelo_'], A, 9.5, x=11.5, top=TOP, size=128, seed=3)
      + ticket(120, 1180, 840, [('Ajustes › Sistema', 10.2, .3), ('Acerca de', 10.6, .25), ('Marca: ______', 10.95, .3), ('Modelo: ______', 11.15, .3)], A, rot=-1.5, sale=11.5, size=54))
f2 = (titular(['¿Qué marcas', 'están *afectadas*?'], A, 11.66, x=14.85, top=TOP, size=108, seed=4)
      + recorte(90, 700, 900, 170, caja('Aún no hay lista', 118, 'text-align:center;white-space:nowrap'), A, 12.71, rot=-2, seed=23, pad='20px 8px', cls='amarillo')
      + mano(150, 900, 'de modelos oficial', A, 13.42, size=70)
      + sello(260, 1080, 'Marcas: ¿?', A, 14.23, size=120, rot=-4))
f3 = (titular(['Cuando la *digan*…'], A, 14.98, top=TOP, size=118, seed=5)
      + recorte(110, 1220, 860, 170, caja('¿Es la tuya?', 140, 'text-align:center'), A, 16.61, rot=1.5, seed=24, pad='18px 8px', cls='amarillo')
      + palomita(800, 1150, 110, A, 17.43))
escena('e02-modelo', S0, 18.1, fase(f1, A, sale=11.5) + fase(f2, A, entra=11.6, sale=14.85) + fase(f3, A, entra=14.9), seed=3, js3d=r"""
const bo=TVBOX(300);P.at(bo,700,870,P.u(140));bo.rotation.set(.9,0,0);scene.add(bo);
const cs=[0,1,2,3].map(i=>{const o=TVBOX(150);P.at(o,180+i*240,920,P.u(130));o.rotation.set(.45,-.5,0);scene.add(o);return o});
const lu=new T.Group();lu.add(new T.Mesh(new T.TorusGeometry(P.u(120),P.u(16),12,36),pa('#171513')));const mg=mal(new T.CylinderGeometry(P.u(15),P.u(15),P.u(140),12),'#e3342a',125,-125,0);mg.rotation.z=.78;lu.add(mg);scene.add(P.sombra(lu));
return t=>{entra(bo,t,9.3,.45);bo.visible=t>=9.3&&t<11.5;bo.rotation.x=.9+.5*P.eio(P.k(t,10.0,.8));bo.rotation.z=.15*Math.sin(t*2);
 cs.forEach((o,i)=>{brota(o,t,14.9+i*.12);o.visible=o.visible;o.rotation.y=-.5+.3*Math.sin(t*2+i)});
 lu.visible=t>=15.4;if(lu.visible){const u=P.eio(P.k(t,15.4,1.6));lu.position.set(P.u(180+720*u-540),P.u(960-920+20*Math.sin(t*5)),P.u(300))}}""")

# ───────── 0:18 · Lo que pasó: Google confirmó que un fabricante de estos aparatos metió esa puerta trasera; se habla de millones afectados
S0 = 18.1; A = K.at(S0)
f1 = (titular(['*Google*', 'confirmó'], A, 18.95, x=24.4, top=TOP, size=150, seed=6)
      + recorte(70, 1210, 560, 120, caja('Un fabricante', 92, 'text-align:center'), A, 20.48, rot=-2, seed=25, pad='16px 8px', cls='amarillo')
      + nota(640, 1200, '<b>Videostrong</b><br>Shenzhen, China', A, 21.3, rot=4, w=360, size=48)
      + sello(70, 1430, 'Metió la puerta', A, 22.16, size=96, rot=-4))
PUNTOS = ''.join(f'<i style="left:{(i % 10) * 88}px;top:{(i // 10) * 62}px;--d:{A(25.9 + i * .022)};background:{"#e3342a" if (i * 7) % 3 else "#171513"}"></i>' for i in range(40))
f2 = (titular(['TV Box', '*afectados*'], A, 24.59, top=TOP, size=140, seed=7)
      + numero(90, 690, N([(0, 0), (25.23, 1.3, .9)], f='1'), A, 25.23, size=330, color='var(--rojo)')
      + recorte(560, 760, 430, 130, caja('millones', 104, 'text-align:center'), A, 25.6, rot=3, seed=26, pad='14px 8px')
      + f'<div class="pts" style="left:95px;top:1130px">{PUNTOS}</div>'
      + mano(140, 1400, 'certificados para Android TV', A, 26.5, size=62))
for i in range(0, 40, 5):
    S(25.9 + i * .02, 'pop')
S(22.2, 'golpe')
escena('e03-fabrica', S0, 27.9, fase(f1, A, sale=24.4) + fase(f2, A, entra=24.5), seed=4, js3d=r"""
const f=FABRICA(460);P.at(f,540,960,P.u(30));f.rotation.set(.14,-.3,0);scene.add(f);
const cs=[0,1,2,3,4].map(i=>{const o=TVBOX(120);scene.add(o);return o});const pu=PUERTA(70,110,'#e3342a');scene.add(pu);
return t=>{entra(f,t,18.3,.55);f.visible=t>=18.3&&t<24.4;
 cs.forEach((o,i)=>{const u=((t-19.6)*.45+i/5)%1;o.visible=t>=19.6&&t<24.4;o.position.set(P.u(380+520*u-540),P.u(960-1110),P.u(220));o.rotation.set(.4,-.6+u,0)});
 pu.visible=t>=22.16&&t<24.4;if(pu.visible){const q=P.eb(P.k(t,22.16,.35));pu.scale.setScalar(Math.max(.001,q));pu.position.set(P.u(700-540),P.u(960-1010),P.u(330));pu.rotation.y=-.9*Math.sin(t*3)}}""")

# ───────── 0:28 · Así lo publicaron 9to5Google y The Verge
S0 = 27.9; A = K.at(S0)
b = (titular(['Así lo', '*publicaron*'], A, 28.2, top=TOP, size=140, seed=8)
     + recorte(70, 720, 640, 330, ser('2 nov 2026', 40, 'color:var(--rojo)') + caja('9to5Google', 108, 'margin-top:10px') + ser('Google acusa a un fabricante de TV Box', 40, 'margin-top:12px'), A, 29.28, rot=-3, seed=27, pad='26px 22px')
     + recorte(330, 1130, 650, 300, ser('Tecnología', 40, 'color:var(--rojo)') + caja('The Verge', 120, 'margin-top:10px') + ser('backdoor de fábrica', 40, 'margin-top:12px'), A, 30.54, rot=2.5, seed=28, pad='26px 22px')
     + mano(90, 1460, 'y Google', A, 31.1, size=64))
escena('e04-fuentes', S0, 31.9, b, fondo='cuad', seed=5, js3d=r"""
const h=P.hoja(260,340,'#fbf8f1');P.at(h,860,820,P.u(60));h.rotation.set(.1,-.4,.15);scene.add(h);const h2=P.hoja(240,320,'#f3ecdf');P.at(h2,190,1180,P.u(50));h2.rotation.set(.1,.4,-.2);scene.add(h2);
return t=>{entra(h,t,28.6,.5);entra(h2,t,30.1,.5);h.rotation.z=.15+.06*Math.sin(t*2);h2.rotation.z=-.2+.06*Math.cos(t*2)}""")

# ───────── 0:32 · Una puerta trasera o backdoor es una entrada escondida para meter malware
S0 = 31.9; A = K.at(S0)
b = (titular(['Puerta *trasera*'], A, 32.11, top=TOP, size=140, seed=9)
     + recorte(620, 520, 380, 120, caja('backdoor', 90, 'text-align:center'), A, 33.17, rot=3, seed=29, pad='16px 8px', cls='amarillo')
     + mano(80, 1240, 'una entrada escondida', A, 34.04, size=72)
     + sello(80, 1360, 'Para meter malware', A, 35.36, size=74, rot=-4))
S(34.5, 'abre')
escena('e05-backdoor', S0, 36.5, b, fondo='negra', seed=6, js3d=r"""
const bo=TVBOX(440);P.at(bo,540,930,P.u(60));bo.rotation.set(.35,-1.05,0);scene.add(bo);
const B=[0,1,2,3,4,5].map(i=>{const o=new T.Mesh(new T.OctahedronGeometry(P.u(26)),luz('#e3342a',1.2));scene.add(o);return o});
return t=>{entra(bo,t,32.2,.5);bo.rotation.y=-1.05+.2*Math.sin((t-32)*.8);bo.userData.pt.rotation.y=Math.PI/2+1.7*P.eb(P.k(t,34.48,.45));
 B.forEach((o,i)=>{const u=((t-35.4)*.7+i/6)%1;o.visible=t>=35.4;if(o.visible){o.position.set(P.u(1080-540-560*u),P.u(960-700-260*u),P.u(260));o.rotation.set(t*3,t*2,0)}})}""")

# ───────── 0:36 · Es como si el que te vendió tu casa se quedara con una llave
S0 = 36.5; A = K.at(S0)
b = (titular(['El que te *vendió*', 'tu casa…'], A, 36.66, top=TOP, size=112, seed=10)
     + titular(['…se quedó', 'una _llave_'], A, 38.27, top=1260, size=124, seed=11))
S(37.4, 'moneda'); S(39.33, 'sello')
escena('e06-llave', S0, 40.4, b, fondo='negra', seed=7, js3d=r"""
const c=CASA(520);P.at(c,400,860,P.u(50));c.rotation.set(.1,.32,0);scene.add(P.sombra(c));
const le=new T.Group();const cu=mal(new T.CylinderGeometry(P.u(60),P.u(75),P.u(180),20),'#2457e6',0,-40,0);const ca=mal(new T.SphereGeometry(P.u(64),20,16),'#efc6a0',0,100,0);
const so=mal(new T.CylinderGeometry(P.u(90),P.u(90),P.u(10),24),'#171513',0,150,0);const co=mal(new T.CylinderGeometry(P.u(52),P.u(60),P.u(60),20),'#171513',0,182,0);le.add(cu,ca,so,co);scene.add(P.sombra(le));
const k=LLAVE(1.0,'#ffc21a');scene.add(k);const ve=P.recorte('M3 3h18v4H3zM5 7h14v14H5z',150,'#fbf8f1',10);scene.add(ve);
return t=>{entra(c,t,36.6,.45);ve.visible=t>=37.0&&t<38.3;if(ve.visible){ve.position.set(P.u(800-540),P.u(960-560),P.u(260));ve.rotation.z=.2*Math.sin(t*4)}
 le.visible=t>=37.0;const sa=P.eio(P.k(t,37.2,.8));le.position.set(P.u(700+200*sa-540),P.u(960-1000),P.u(190));le.rotation.z=.05*Math.sin(t*7);
 k.visible=t>=38.6;const q=P.eio(P.k(t,38.6,.7));k.position.set(P.u(320+600*q-540),P.u(960-(1010-120*Math.sin(q*3.14))),P.u(260));k.rotation.z=(1-q)*6+.4;k.rotation.y=t*2;
 c.userData.puerta.rotation.y=-1.5*P.eo(P.k(t,36.9,.3))*(1-P.eo(P.k(t,37.9,.25)))}""")

# ───────── 0:40 · Google ya cerró esa puerta (en pantalla: tumbó sus servidores) y dice que vienen mejoras para todo el ecosistema
S0 = 40.4; A = K.at(S0)
f1 = (titular(['*Google*', 'reaccionó'], A, 40.6, x=42.55, top=TOP, size=150, seed=12)
      + sello(90, 1210, 'Tumbó sus servidores', A, 40.99, size=80, rot=-4)
      + recorte(140, 1380, 800, 120, caja('Vetó a Videostrong', 92, 'text-align:center;white-space:nowrap'), A, 41.6, rot=1.5, seed=30, pad='16px 8px', cls='amarillo'))
f2 = (titular(['Vienen *mejoras*', 'de seguridad'], A, 42.66, top=TOP, size=118, seed=13)
      + recorte(90, 1250, 900, 140, caja('Para todo el ecosistema', 76, 'text-align:center;white-space:nowrap'), A, 43.92, rot=-1.5, seed=31, pad='22px 8px')
      + mano(170, 1430, 'revisión del firmware', A, 44.4, size=66))
S(41.1, 'golpe')
escena('e07-google', S0, 45.8, fase(f1, A, sale=42.55) + fase(f2, A, entra=42.65), seed=8, js3d=r"""
const sv=[0,1,2].map(i=>{const o=SERVIDOR(170);P.at(o,250+i*290,860,P.u(70));o.rotation.set(.16,-.3,0);scene.add(o);return o});const xs=sv.map((o,i)=>{const x=equis(120);P.at(x,250+i*290,860,P.u(230));scene.add(x);return x});
const es=SELLO(130,'#2457e6');P.at(es,540,860,P.u(120));scene.add(es);
return t=>{sv.forEach((o,i)=>{entra(o,t,40.7+i*.12,.4);const c=P.k(t,41.0+i*.15,.5);o.rotation.x=.16+1.2*c*c;o.position.y=P.u(960-860-200*c*c);o.visible=t>=40.7&&t<42.55;o.userData.leds.forEach(l=>l.material.emissiveIntensity=t>=41+i*.15?.1:1.5)});
 xs.forEach((x,i)=>{brota(x,t,41.05+i*.15);x.visible=x.visible&&t<42.55});entra(es,t,42.8,.5);es.rotation.y=Math.sin(t*1.6)*.6}""")

# ───────── 0:46 · Pero aquí viene lo importante: estaban certificados, tenían el sello que te hace confiar
S0 = 45.8; A = K.at(S0)
b = (titular(['Lo *importante*'], A, 46.05, top=TOP, size=150, seed=14)
     + sello(90, 1190, 'Certificados', A, 48.83, size=112, rot=-5, color='var(--verde)')
     + mano(110, 1400, 'el sello que te hace confiar', A, 50.53, size=70))
escena('e08-sello', S0, 52.4, b, fondo='cuad', seed=9, js3d=r"""
const se=SELLO(200);P.at(se,540,820,P.u(120));scene.add(se);const bo=TVBOX(240);P.at(bo,540,1040,P.u(60));bo.rotation.set(.45,-.5,0);scene.add(bo);
return t=>{entra(bo,t,47.5,.45);bo.rotation.y=-.5+.3*Math.sin(t*1.2);entra(se,t,48.7,.55);se.rotation.y=.5*Math.sin(t*1.4);se.position.y=P.u(960-780+16*Math.sin(t*2.2))}""")

# ───────── 0:52 · Pero ojo: no todos traen esa puerta; y si el tuyo la traía, seguramente sigue en la misma red que tus demás dispositivos
S0 = 52.4; A = K.at(S0)
f1 = (titular(['*Ojo*'], A, 52.57, x=55.5, top=TOP, size=260, seed=15)
      + recorte(80, 1150, 920, 140, caja('No todos la traen', 120, 'text-align:center;white-space:nowrap'), A, 53.1, rot=-2, seed=32, pad='14px 8px', cls='amarillo')
      + mano(150, 1320, 'solo los de ese fabricante', A, 54.4, size=64))
f2 = (titular(['Si el *tuyo*', 'la traía…'], A, 57.42, top=TOP, size=130, seed=16)
      + recorte(90, 1240, 640, 120, ser('el código vive en el firmware', 48, 'text-align:center'), A, 56.12, rot=-1.5, seed=33, pad='26px 14px')
      + sello(140, 1390, 'Sigue en tu red', A, 59.28, size=88, rot=-4))
S(59.3, 'aviso')
escena('e09-red', S0, 62.4, fase(f1, A, sale=55.5) + fase(f2, A, entra=55.6), seed=10, js3d=r"""
const ro=ROUTER(260);P.at(ro,540,900,P.u(80));ro.rotation.set(.35,-.3,0);scene.add(ro);
const bo=TVBOX(170);P.at(bo,230,1050,P.u(140));bo.rotation.set(.45,-.5,0);scene.add(bo);const lp=P.laptop(220,'#d5d0c6','#2457e6');P.at(lp,860,1080,P.u(120));lp.rotation.set(.42,-.3,0);lp.userData.tapa.rotation.x=-.25;scene.add(lp);
const te=TEL(170);P.at(te,830,700,P.u(120));te.rotation.set(.1,-.3,0);scene.add(te);const L=[linea('#e3342a'),linea(),linea()];
const B=[0,1,2,3].map(()=>{const o=new T.Mesh(new T.OctahedronGeometry(P.u(18)),luz('#e3342a',1.2));scene.add(o);return o});
return t=>{const on=t>=55.6;[ro,bo,lp,te].forEach((o,i)=>{entra(o,t,55.8+i*.25,.4);o.visible=on&&o.visible});const r=V3(540,900);
 if(t>=56.8){L[0](V3(230,1050),r);L[1](r,V3(860,1080));L[2](r,V3(830,700))}else L.forEach(f=>f(V3(0,-900,0),V3(0,-901,0)));
 B.forEach((o,i)=>{const u=((t-59.4)*.6+i/4)%1;o.visible=t>=59.4;const de=i%2?V3(860,1080):V3(830,700);const a=u<.5?V3(230,1050).lerp(r,u*2):r.clone().lerp(de,(u-.5)*2);o.position.copy(a);o.rotation.y=t*3});
 bo.userData.led.material.color.set('#e3342a');bo.userData.led.material.emissive.set('#e3342a')}""")

# ───────── 1:02 · La segunda cosa: pasa tu TV Box a una red de invitados; así queda separada de tu computadora, tu teléfono, etc.
S0 = 62.4; A = K.at(S0)
f1 = (numero(820, 290, '2', A, 63.22, size=300, color='var(--rojo)')
      + titular(['Red de', '*invitados*'], A, 64.5, x=66.85, top=TOP, size=140, seed=17)
      + ticket(110, 1140, 860, [('Wi-Fi › Red de invitados', 65.5, .4), ('Casa-Invitados  ← TV Box', 65.95, .45), ('Casa  ← compu y teléfono', 66.35, .4)], A, rot=-1.5, sale=66.85, size=48))
f2 = (titular(['Queda', '*separada*'], A, 66.97, top=TOP, size=150, seed=18)
      + recorte(60, 1260, 450, 120, caja('tu compu', 80, 'text-align:center;white-space:nowrap'), A, 70.45, rot=-3, seed=34, pad='16px 8px', cls='amarillo')
      + recorte(530, 1260, 490, 120, caja('tu teléfono', 80, 'text-align:center;white-space:nowrap'), A, 71.3, rot=2, seed=35, pad='16px 8px', cls='amarillo')
      + mano(400, 1420, 'etc.', A, 71.93, size=90))
S(67.63, 'golpe')
escena('e10-invitados', S0, 72.9, fase(f1, A, sale=66.85) + fase(f2, A, entra=66.95), fondo='cuad', seed=11, js3d=r"""
const r1=ROUTER(230);P.at(r1,290,860,P.u(80));r1.rotation.set(.35,.2,0);scene.add(r1);const r2=ROUTER(230,'#ffd11a');P.at(r2,790,860,P.u(80));r2.rotation.set(.35,-.2,0);scene.add(r2);
const bo=TVBOX(170);scene.add(bo);bo.rotation.set(.45,-.5,0);const mu=MURO(240,300);P.at(mu,540,1100,P.u(60));scene.add(mu);
const lp=P.laptop(200,'#d5d0c6','#2457e6');P.at(lp,210,1100,P.u(140));lp.rotation.set(.42,.3,0);lp.userData.tapa.rotation.x=-.25;scene.add(lp);const te=TEL(150);P.at(te,380,1080,P.u(150));scene.add(te);
return t=>{entra(r1,t,63.6,.4);entra(r2,t,64.0,.4);r2.visible=r2.visible;const u=P.eio(P.k(t,66.0,.9));bo.visible=t>=63.8;bo.position.set(P.u(300+500*u-540),P.u(960-(1060-90*Math.sin(u*3.14))),P.u(170));bo.rotation.y=-.5+u*1.2;
 mu.visible=t>=67.5;if(mu.visible){const q=P.eb(P.k(t,67.5,.45));mu.scale.set(1,Math.max(.001,q),1)}brota(lp,t,70.3);brota(te,t,71.1)}""")

# ───────── 1:13 · Y por último: desconfía de los TV Box muy baratos, de una marca que nadie conoce
S0 = 72.9; A = K.at(S0)
b = (numero(840, 290, '3', A, 73.35, size=300, color='var(--rojo)')
     + titular(['*Desconfía*'], A, 73.99, top=TOP + 50, x=None, size=150, seed=19)
     + recorte(560, 1110, 420, 200, caja('Muy baratos', 96, 'text-align:center;color:var(--rojo)') + '<div style="font-weight:900;font-size:72px;text-align:center">$</div>', A, 75.6, rot=4, seed=36, pad='16px 8px', cls='amarillo')
     + recorte(80, 1360, 640, 130, caja('Marca: ???', 110, 'text-align:center'), A, 76.74, rot=-2.5, seed=37, pad='12px 8px')
     + mano(160, 1520, 'que nadie conoce', A, 77.42, size=70))
for i in range(3):
    S(75.6 + i * .15, 'moneda')
escena('e11-baratos', S0, 78.6, b, seed=12, js3d=r"""
const bo=TVBOX(300);P.at(bo,330,900,P.u(110));bo.rotation.set(.45,-.5,0);scene.add(bo);
const et=new T.Group();et.add(bx(150,90,8,'#ffd11a',0,0,0));const ar=new T.Mesh(new T.TorusGeometry(P.u(14),P.u(4),8,16),pa('#171513'));ar.position.set(P.u(-60),0,P.u(6));et.add(ar);P.at(et,620,820,P.u(240));scene.add(P.sombra(et));
const q=P.recorte('M12 2a7 7 0 0 1 7 7c0 3-2 4-4 5.5-1 .8-1.5 1.5-1.5 3h-3c0-2.5 1-3.6 2.6-4.8C15 11.4 16 10.6 16 9a4 4 0 0 0-8 0H5a7 7 0 0 1 7-7zm-1.5 17h3v3h-3z',170,'#e3342a',14);P.at(q,820,700,P.u(200));scene.add(q);
return t=>{entra(bo,t,73.6,.45);bo.rotation.y=-.5+.4*Math.sin(t*1.5);brota(et,t,75.4);et.rotation.z=.25*Math.sin(t*5);brota(q,t,77.0);q.rotation.y=t*1.8}""")

# ───────── 1:19 · Aunque yo ya no confiaría solamente en un sello: certificado no siempre significa seguro
S0 = 78.6; A = K.at(S0)
f1 = titular(['Yo no confiaría', '*solo* en un sello'], A, 79.25, x=81.95, top=TOP, size=110, seed=20)
f2 = (sello(110, 330, 'Certificado', A, 82.1, size=130, rot=-4, color='var(--verde)')
      + titular(['no siempre', 'es *seguro*'], A, 83.02, top=1220, size=140, seed=21))
S(83.3, 'chicharra')
escena('e12-certificado', S0, 85.1, fase(f1, A, sale=81.95) + fase(f2, A, entra=82.0), fondo='negra', seed=13, js3d=r"""
const se=SELLO(210);P.at(se,540,880,P.u(120));scene.add(se);
return t=>{entra(se,t,79.6,.55);se.rotation.y=.4*Math.sin(t*1.3)*(t<83.6?1:.2);se.userData.grietas.visible=t>=83.6;if(t>=83.6){se.rotation.z=.04*Math.sin(t*30)*Math.exp(-(t-83.6)*3)}}""")

# ───────── 1:25 · Y cuéntame, ¿tienes un TV Box en tu casa?
S0 = 85.1; A = K.at(S0)
b = (mano(110, 330, 'Y cuéntame…', A, 85.28, size=86)
     + titular(['¿Tienes un', '*TV Box*', 'en casa?'], A, 85.87, top=TOP + 140, size=140, seed=22))
escena('e13-cuentame', S0, 87.4, b, fondo='cuad', seed=14, js3d=r"""
const bo=TVBOX(260);P.at(bo,700,1220,P.u(120));bo.rotation.set(.45,-.5,0);scene.add(bo);return t=>{entra(bo,t,86.3,.45);bo.rotation.y=-.5+t*.9}""")

# ───────── 1:27 · Nos vemos en el próximo Log (y «Sígueme» encima)
S0 = 87.4; A = K.at(S0)
b = titular(['Nos vemos', 'en el próximo', '*Log*'], A, 87.5, top=TOP, size=130, seed=23)
escena('e14-cierre', S0, FIN, b, seed=15, sigue=False, js3d=r"""
const k=LLAVE(1.7,'#e0ab1f');P.at(k,780,880,P.u(120));scene.add(k);return t=>{entra(k,t,87.7);k.rotation.y=t*1.6;k.rotation.z=.5}""")
SEG_INI = 87.8
S0 = SEG_INI; A = K.at(S0)
SEG = (K.nota(560, 960, '<div style="font-size:44px">Sígueme</div><div style="font-family:Archivo;font-weight:900;font-stretch:62%;font-size:84px;line-height:.9;text-transform:uppercase">El Log</div>'
              '<div style="font-size:40px;margin-top:6px">cada semana · Armando</div>', A, 87.9, rot=5, w=430, size=60)
       + sello(620, 1310, 'Seguir ✓', A, 88.9, size=60, rot=-4, color='var(--verde)'))
S(87.9, 'papel')
PIEZAS.append(('seguir', SEG_INI, FIN, K.page('', SEG, round(FIN - SEG_INI, 2), S0=SEG_INI, transparente=True)))

# ───────── alerta (noticia urgente): bordes rojos que laten y cinta amarilla de precaución abajo
AL_CSS = """
.alb{position:absolute;inset:0;z-index:80;box-shadow:inset 0 0 0 22px #e3342a,inset 0 0 90px 36px rgba(227,52,42,.5);animation:latA 1s steps(2) infinite}
@keyframes latA{50%{box-shadow:inset 0 0 0 10px #e3342a,inset 0 0 40px 10px rgba(227,52,42,.2)}}
.cpr{position:absolute;left:-40px;right:-40px;top:1690px;height:84px;z-index:81;transform:rotate(-1.5deg);overflow:hidden;background:repeating-linear-gradient(-45deg,#ffd11a 0 46px,#171513 46px 92px);box-shadow:0 8px 20px rgba(0,0,0,.35)}
.cpr b{position:absolute;left:0;top:10px;height:64px;line-height:64px;padding-left:1080px;background:#ffd11a;white-space:nowrap;font-weight:900;font-stretch:62%;font-size:48px;text-transform:uppercase;animation:cprM 34s linear infinite}
@keyframes cprM{to{transform:translateX(-100%)}}
"""
ALTXT = ' ⚠ '.join(['Alerta de seguridad', 'Revisa marca y modelo', 'Red de invitados', 'Certificado no es seguro'] * 4)
PIEZAS.append(('alerta', 0.0, FIN, K.page(AL_CSS, f'<div class="alb"></div><div class="cpr"><b>{ALTXT}</b></div>', FIN, S0=0.0, transparente=True)))

# ───────── cabecera de periódico + cintillo rojo (la cinta de El Log), encima de todo
CORRIDO = ['Google: Videostrong metió una puerta trasera en TV Box con Android', 'Cerca de 1.3 millones de aparatos certificados', 'Google tumbó sus servidores y vetó al fabricante',
           'Aún no hay lista oficial de modelos', 'Pasa tu TV Box a la red de invitados']
CAPS = [(0.0, 'Tu TV Box'), (5.3, 'En casa'), (8.9, 'Marca y modelo'), (18.1, 'Qué pasó'), (27.9, 'Las fuentes'), (31.9, 'Backdoor'), (36.5, 'La llave'), (40.4, 'Google responde'),
        (45.8, 'El sello'), (52.4, 'Tu red'), (62.4, 'Invitados'), (72.9, 'Desconfía'), (78.6, 'La lección'), (85.1, 'Cuéntame'), (87.4, 'Cierre')]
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
CABE = (f'<div class="cab"><div class="mh"><div class="lg">El <i>Log</i></div><div class="ed"><b>Edición del día</b>N.º 16 · Alerta en tu sala</div></div>'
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
