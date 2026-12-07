"""Inventario #02 · el cable USB a 12 V para el módem · PROPUESTA v2 de «Bauhaus + 3D» (no reemplaza a inventario2-bauhaus3d.py).
Qué sube de nivel: una sola capa por sección con el 3D ENTRE las formas (tipografía delante y detrás del objeto); modelos detallados
(módem con rejilla, puertos y etiqueta; cable con USB, convertidor que se abre y clavija; powerbank; moneda) con luz de estudio y reflejos;
figuras que se transforman en vez de entrar y salir (el disco del escenario cambia de color, forma y lugar; las barras se vuelven gráfica);
titulares que suben palabra por palabra con la voz; y en la parte a pantalla completa cada escena nace de una figura de la anterior
(el disco amarillo de la central, la barra negra, la ventana de la casa, la pantalla de la tele, el sol, la batería…). Sin fundidos.
Mismos tiempos y datos que la voz (inventario/2/voz/voz-editada.wav).
Uso: python3 ejemplos/inventario2-bauhaus3d-v2.py   (escribe HTML, lista.json, overlays.json y efectos.json en inventario/2/animaciones-v2)
"""
import importlib.util, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import bauhaus as B
import recorte as K
from bauhaus import N

HERE = os.path.dirname(os.path.abspath(__file__))
_sp = importlib.util.spec_from_file_location('v10bh', os.path.join(HERE, 'video10-bauhaus.py'))
V10 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(V10)
h, s = V10.h, V10.s

OUT = os.path.expanduser('~/Documents/Videos/inventario/2/animaciones-v2')
REL = 'inventario/2/animaciones-v2'
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
PRE = 'ginv2b-'
FIN = 106.75
PIEZAS, SFX, _CSS = [], [], []
C = B.COL
CR, AM, AZ, RJ, NG, BL = C['crema'], C['amarillo'], C['azul'], C['rojo'], C['negro'], C['blanco']
VD = '#2b9a5a'
_PAL = json.load(open(os.path.expanduser('~/Documents/Videos/inventario/2/voz/palabras.json')))['words']


def W(palabra, cerca):
    """Inicio (s) de la palabra dicha más cerca de `cerca`."""
    n = lambda x: re.sub(r'[^\wáéíóúñ$%]', '', x.lower())
    c = [w for w in _PAL if n(w['word']) == n(palabra)]
    assert c, palabra
    return min(c, key=lambda w: abs(w['start'] - cerca))['start']


def Z(t, tipo, dur=None, g=1, f=None):
    SFX.append({'t': round(t, 3), 'tipo': tipo, 'g': g, **({'dur': round(dur, 3)} if dur else {}), **({'f': f} if f else {})})


CSS = V10.CSS + """
.pl{position:absolute;display:flex;flex-direction:column;justify-content:center;overflow:hidden;transform-origin:left center;transform:scaleX(0);
  animation:plE .42s cubic-bezier(.7,0,.25,1) var(--d) forwards}
.pl.x{animation:plE .42s cubic-bezier(.7,0,.25,1) var(--d) forwards,plS .32s cubic-bezier(.7,0,.9,.4) var(--x) forwards}
.pl.ya{transform:none;animation:none}.pl.ya.x{animation:plS .32s cubic-bezier(.7,0,.9,.4) var(--x) forwards}
@keyframes plE{to{transform:none}}
@keyframes plS{from{transform:scaleX(1);transform-origin:right center}to{transform:scaleX(0);transform-origin:right center}}
.kn{position:absolute;z-index:20;font-weight:900;line-height:1;letter-spacing:-.03em;text-transform:uppercase;white-space:nowrap}
.kn .l{display:flex;gap:0 .2em;margin-top:-.14em}
.kn .w{display:inline-block;overflow:hidden;padding:.2em .02em .08em}
.kn .w>i{display:inline-block;font-style:normal;transform:translateY(130%);animation:knU .42s cubic-bezier(.2,1.35,.4,1) var(--d) forwards}
.kn .w.hl>i{background:var(--hl);color:var(--hlc);padding:0 .12em}
@keyframes knU{to{transform:none}}
#p3{position:absolute;inset:0;z-index:14;pointer-events:none}
"""
_n = [0]
REBOTE, SUAVE = 'cubic-bezier(.3,1.35,.45,1)', 'cubic-bezier(.7,0,.25,1)'


def fig(S0, dur, estados, z=4, ini=None):
    """Figura que se transforma: estados = [(t, d, {x,y,w,h,r,c,rot,e})]; hereda lo que no cambie. Devuelve (html, último estado)."""
    _n[0] += 1
    cur = dict(x=0, y=0, w=0, h=0, r='50%', c=NG, rot=0)
    cur.update(ini or {})

    def css(p):
        r = p['r'] if isinstance(p['r'], str) else f"{p['r']}px"
        return f"left:{p['x']}px;top:{p['y']}px;width:{p['w']}px;height:{p['h']}px;border-radius:{r};background:{p['c']};transform:rotate({p['rot']}deg)"
    pc = lambda t: f'{min(100, max(0, (t - S0) / dur * 100)):.3f}%'
    kf, fin = [f'0%{{{css(cur)}}}'], S0
    for t, d, ch in estados:
        t = max(t, fin + .01)
        kf.append(f"{pc(t)}{{{css(cur)};animation-timing-function:{SUAVE if ch.get('e') == 'io' else 'steps(1,end)' if d == 0 else REBOTE}}}")
        cur.update({k: v for k, v in ch.items() if k != 'e'})
        fin = t + max(d, .01)
        kf.append(f'{pc(fin)}{{{css(cur)}}}')
    kf.append(f'100%{{{css(cur)}}}')
    _CSS.append(f'@keyframes fg{_n[0]}{{{"".join(kf)}}}.fg{_n[0]}{{position:absolute;z-index:{z};animation:fg{_n[0]} {dur:.2f}s linear both}}')
    return f'<div class="fg{_n[0]}"></div>', dict(cur)


def placa(x, y, w, hh, color, html, A, t, sale=None, txt=NG, pad='0 30px', z=20, son='clic', ya=False):
    """Placa que se construye (crece desde la izquierda) y luego revela su texto; sale encogiéndose a la derecha."""
    if son and not ya:
        Z(t + .2, son, g=.6)
    st = f'left:{x}px;top:{y}px;width:{w}px;height:{hh}px;background:{color};color:{txt};padding:{pad};z-index:{z};--d:{A(t)};'
    cls = 'pl' + (' ya' if ya else '')
    if sale is not None:
        cls += ' x'; st += f'--x:{A(sale)};'
    return f'<div class="{cls}" style="{st}">' + (f'<div>{html}</div></div>' if ya else f'<div class="rv" style="--d:{A(t + .3)}">{html}</div></div>')


def kin(lineas, x, y, size, A, color=NG, hl=AM, hlc=None, z=20):
    """Titular cinético: cada palabra sube en su tiempo (el de la voz). lineas = [[(texto, t), …], …] · «*texto» = con fondo de resalte."""
    out = ''
    for ln in lineas:
        out += '<div class="l">' + ''.join(f'<span class="w{" hl" if p.startswith("*") else ""}"><i style="--d:{A(t)}">{p.lstrip("*")}</i></span>' for p, t in ln) + '</div>'
    return f'<div class="kn" style="left:{x}px;top:{y}px;font-size:{size}px;color:{color};z-index:{z};--hl:{hl};--hlc:{hlc or color}">{out}</div>'


def lab(x, y, html, A, t, sale=None, z=22):
    return V10.lab(x, y, html, A, t, sale=sale, z=z)


def pagina(pid, a, b, body, js, fondo=None, entra=None, sale=None):
    """Una capa: DOM Bauhaus + 3D en medio (#p3, z 14). fondo=None → transparente sobre la cámara.
    entra = ('c', cx, cy, r) | ('r', x, y, w, h): la página nace de esa figura de la escena anterior. sale = ('c', cx, cy, r, t): se encoge a ese disco."""
    css, dur = CSS + ''.join(_CSS), round(b - a, 2)
    _CSS.clear()
    if entra:
        if entra[0] == 'c':
            de, aa = f'circle({entra[3]}px at {entra[1]}px {entra[2]}px)', f'circle(2300px at {entra[1]}px {entra[2]}px)'
        else:
            _, x, y, w, hh = entra
            de, aa = f'inset({y}px {1080 - x - w}px {1920 - y - hh}px {x}px)', 'inset(0px 0px 0px 0px)'
        css += f'@keyframes nace{{from{{clip-path:{de}}}to{{clip-path:{aa}}}}}.lz{{animation:nace .7s {SUAVE} both}}'
    if sale:
        _, cx, cy, r, t = sale
        css += (f'@keyframes encoge{{from{{clip-path:circle(2300px at {cx}px {cy}px)}}to{{clip-path:circle({r}px at {cx}px {cy}px)}}}}'
                f'.lz{{animation:{"nace .7s " + SUAVE + " both," if entra else ""}encoge {b - t:.2f}s {SUAVE} {t - a:.2f}s forwards}}')
    html = B.page(css, '<div id="p3"></div>' + body, dur, S0=a, fondo=fondo or CR, entra=None, transparente=fondo is None,
                  lineas='rgba(21,21,21,.10)' if fondo not in (NG, AZ, RJ) else 'rgba(250,247,240,.10)')
    tres = (f'<script>window.__cps=30;window.__p3=new Promise(r=>window.__p3ok=r);</script><script type="importmap">{{"imports":{{"three":"{K.G.THREE}/build/three.module.js",'
            f'"three/addons/":"{K.G.THREE}/examples/jsm/"}}}}</script><script type="module">{K.RT3D.replace("SOMBRA_PISO", "false")}\n'
            f'const update=await (async(P,THREE)=>{{{LIB3D}{js}}})(P,THREE);window.__u3=t=>{{if(window.__perdido||ren.getContext().isContextLost())throw new Error("contexto WebGL perdido");'
            f'update(t);ren.render(scene,cam)}};window.__u3({a});window.__p3ok();</script>')
    for viejo, nuevo in (('</head>', tres + '</head>'), ("(e.dataset.suf||'')};", "(e.dataset.suf||'');window.__u3&&window.__u3(t)};"),
                         ("throw new Error('faltan fuentes: '+m)});", "throw new Error('faltan fuentes: '+m)}).then(()=>window.__p3);")):
        assert html.count(viejo) == 1, viejo
        html = html.replace(viejo, nuevo)
    PIEZAS.append((pid, a, b, html, 3))


# ───────────────────────── utilería 3D: luz de estudio, materiales con reflejo y los objetos del video
LIB3D = r"""
const T=THREE,u=P.u;
const {RoundedBoxGeometry}=await import('three/addons/geometries/RoundedBoxGeometry.js');
const {RoomEnvironment}=await import('three/addons/environments/RoomEnvironment.js');
await document.fonts.load('800 100px Jost');
{const pm=new T.PMREMGenerator(ren);scene.environment=pm.fromScene(new RoomEnvironment(),.04).texture;scene.environmentIntensity=.45;
 scene.children.forEach(o=>{if(o.isHemisphereLight)o.intensity=.9});
 const rim=new T.DirectionalLight('#bcd4ff',2.4);rim.position.set(16,8,-12);scene.add(rim);
 const fill=new T.DirectionalLight('#fff1dc',.5);fill.position.set(12,-6,22);scene.add(fill)}
const M=(c,r=.6,m=0)=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m});
const PL=(c,r=.4)=>new T.MeshPhysicalMaterial({color:c,roughness:r,clearcoat:.65,clearcoatRoughness:.25});
const MT=(c='#d9dde2',r=.25)=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:.95});
const brilla=(c,i=1.6)=>new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:i,roughness:.4});
const mat=c=>typeof c==='string'?PL(c):c;
const put=(o,x,y,z)=>{o.position.set(u(x),u(y),u(z));o.castShadow=o.receiveShadow=true;return o};
const caja=(w,h,d,c,x=0,y=0,z=0)=>put(new T.Mesh(new T.BoxGeometry(u(w),u(h),u(d)),mat(c)),x,y,z);
const rb=(w,h,d,r,c,x=0,y=0,z=0)=>put(new T.Mesh(new RoundedBoxGeometry(u(w),u(h),u(d),5,u(r)),mat(c)),x,y,z);
const cil=(r,h,c,x=0,y=0,z=0,seg=32)=>put(new T.Mesh(new T.CylinderGeometry(u(r),u(r),u(h),seg),mat(c)),x,y,z);
const esf=(r,c,x=0,y=0,z=0)=>put(new T.Mesh(new T.SphereGeometry(u(r),24,18),mat(c)),x,y,z);
const eje=(o,x=0,y=0,z=0)=>{o.rotation.set(x,y,z);return o};
const tex=(w,h,fn)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;t.userData.pinta=(...a)=>{fn(x,w,h,...a);t.needsUpdate=true};t.userData.pinta();return t};
const L=(a,b,q)=>a+(b-a)*q, E=(t,a,d)=>P.eio(P.k(t,a,d));
const entra=(o,t,a,b=1e9,d=.5)=>{o.visible=t>=a&&t<b+.3;if(!o.visible)return 0;const q=P.eb(P.k(t,a,d))*(1-P.eio(P.k(t,b,.3)));o.scale.setScalar(Math.max(.001,q)*(o.userData.s||1));return q};
const brota=(o,t,a,d=.32)=>{o.visible=t>=a;if(o.visible)o.scale.setScalar(Math.max(.001,P.eb(P.k(t,a,d)))*(o.userData.s||1));return o.visible};
// piso que solo recibe sombra: disco (sobre el escenario) o toda la hoja
const piso=(x,y,r,op=.3)=>{const o=new T.Mesh(r?new T.CircleGeometry(u(r),64):new T.PlaneGeometry(80,120),new T.ShadowMaterial({opacity:op}));if(r)P.at(o,x,y,0);o.receiveShadow=true;scene.add(o);return o};
// módem: cuerpo redondeado, rejilla, franja de luces, antenas con bisagra, puertos atrás y etiqueta abajo
const modem=(w=300)=>{const G=new T.Group(),d=w*.66,h=w*.19;
 G.add(rb(w,h,d,h*.3,'#faf7f0'));G.add(rb(w*1.012,h*.3,d*1.012,h*.12,'#1f4fd6',0,-h*.36,0));
 for(let i=0;i<7;i++)G.add(caja(w*.6,h*.03,d*.035,M('#151515',.8),0,h*.5,-d*.28+i*d*.08));
 G.add(caja(w*.8,h*.22,d*.02,PL('#151515',.12),0,h*.1,d*.495));
 const Ld=[0,1,2,3].map(i=>{const m=brilla('#2bd46a',2.6);G.add(caja(w*.055,h*.1,d*.012,m,-w*.27+i*w*.18,h*.1,d*.507));return m});
 const ant=[-1,1].map(s=>{const p=new T.Group();p.position.set(u(s*w*.4),u(h*.3),u(-d*.44));p.add(cil(w*.032,w*.05,'#151515',0,0,0,16));p.add(cil(w*.017,w*.5,'#e2352b',0,w*.26,0,16));p.add(esf(w*.021,'#e2352b',0,w*.51,0));p.rotation.z=s*-.16;G.add(p);return p});
 G.add(eje(cil(w*.04,w*.02,'#f3c11b',-w*.36,-h*.02,-d*.5),Math.PI/2));G.add(eje(cil(w*.02,w*.026,M('#151515'),-w*.36,-h*.02,-d*.5),Math.PI/2));
 for(let i=0;i<4;i++)G.add(caja(w*.085,h*.38,w*.02,i?'#f3c11b':'#e2352b',-w*.14+i*w*.115,-h*.02,-d*.5));
 const tx=tex(640,360,(x,W,H,n=0)=>{x.fillStyle='#faf7f0';x.fillRect(0,0,W,H);x.fillStyle='#151515';x.font='800 40px Jost';x.fillText('ENTRADA · INPUT',36,62);x.fillRect(36,80,W-72,6);
  [['¿? V','voltios','#f3c11b'],['¿? A','corriente','#1f4fd6']].forEach((c,i)=>{const X=36+i*300;if(n>i){x.fillStyle=c[2];x.fillRect(X-12,104,276,222)}x.fillStyle=n>i&&i?'#faf7f0':'#151515';x.font='900 104px Jost';x.fillText(c[0],X,214);x.font='600 40px Jost';x.fillText(c[1],X,286)})});
 const et=new T.Mesh(new T.PlaneGeometry(u(w*.8),u(w*.45)),new T.MeshStandardMaterial({map:tx,roughness:.85}));et.rotation.set(Math.PI/2,0,0);et.position.y=-u(h*.52);G.add(et);
 G.userData={Ld,ant,etq:n=>{if(G.userData._n!==n){G.userData._n=n;tx.userData.pinta(n)}},
  prende:(on,k=4,c='#2bd46a')=>Ld.forEach((m,i)=>{const e=on&&i<k;m.emissiveIntensity=e?2.6:0;m.color.set(e?c:'#2a2a2a');m.emissive.set(e?c:'#000000')})};return G};
// conector USB-A (la punta mira a −x)
const usb=()=>{const G=new T.Group();G.add(rb(62,28,52,7,'#151515'));G.add(caja(46,15,40,MT(),-52,0,0));G.add(caja(2,10,34,M('#151515'),-75.5,0,0));G.add(caja(3,4,28,'#faf7f0',-76,-2,0));
 for(const z of [-9,9])G.add(caja(8,1,8,M('#151515'),-56,7.8,z));return G};
// convertidor de 5 V a 12 V: dos tapas rojas que se abren y dejan ver la tarjeta con su bobina
const conv=()=>{const G=new T.Group();const top=rb(132,24,58,9,'#e2352b',0,12,0),bot=rb(132,24,58,9,'#e2352b',0,-12,0);G.add(top,bot);
 const tx=tex(512,224,(x,W,H)=>{x.fillStyle='#e2352b';x.fillRect(0,0,W,H);x.fillStyle='#faf7f0';x.font='900 120px Jost';x.textAlign='center';x.fillText('5V ▸ 12V',W/2,150)});
 const lb=new T.Mesh(new T.PlaneGeometry(u(116),u(46)),new T.MeshStandardMaterial({map:tx,roughness:.5}));lb.rotation.x=-Math.PI/2;lb.position.y=u(12.3);top.add(lb);
 const pcb=new T.Group();pcb.add(caja(112,5,44,'#2b9a5a'));const bo=new T.Mesh(new T.TorusGeometry(u(13),u(6),12,28),MT('#d9843b',.35));bo.position.set(u(-26),u(14),0);bo.rotation.y=Math.PI/2;bo.castShadow=true;pcb.add(bo);
 pcb.add(caja(26,9,22,M('#151515',.35),14,7,0));pcb.add(cil(8,20,'#1f4fd6',42,12,-6,18));pcb.add(cil(5,12,'#f3c11b',42,8,12,14));G.add(pcb);
 G.userData.abre=e=>{top.position.y=u(12+e*62);bot.position.y=u(-12-e*46);pcb.rotation.y=e*.5};return G};
// clavija de corriente (barril): la punta mira a +x
const clavija=()=>{const G=new T.Group();G.add(eje(cil(13,48,'#151515'),0,0,Math.PI/2));G.add(eje(cil(8,34,MT(),38,0,0),0,0,Math.PI/2));G.add(eje(cil(8.4,5,'#f3c11b',52,0,0),0,0,Math.PI/2));return G};
// cable: tubo sobre una curva; pon(pts, fracción) lo vuelve a trazar (para extremos que se mueven)
const hilo=(c='#151515',r=5)=>{const o=new T.Mesh(new T.BufferGeometry(),PL(c,.5));o.castShadow=true;
 o.userData.pon=(pts,q=1)=>{const cu=new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(u(p[0]),u(p[1]),u(p[2]||0))));o.geometry.dispose();o.geometry=new T.TubeGeometry(cu,64,u(r),10);o.geometry.setDrawRange(0,Math.floor(o.geometry.index.count*q/60)*60);o.userData.curva=cu;o.visible=q>0};return o};
const cable=(pts,c='#151515',r=5)=>{const o=hilo(c,r);o.userData.pon(pts,1);return o};
// powerbank: cuerpo azul, cara de vidrio negro con barra de carga y dos puertos arriba
const banco=(w=170)=>{const G=new T.Group(),hh=w*1.8,d=w*.4;G.add(rb(w,hh,d,w*.12,'#1f4fd6'));G.add(rb(w*.8,hh*.86,d*.06,w*.05,PL('#151515',.1),0,0,d*.49));
 const bar=caja(w*.6,hh*.7,d*.04,brilla('#f3c11b',1.2),0,0,d*.53);G.add(bar);for(const s of [-1,1])G.add(caja(w*.2,w*.03,d*.3,MT(),s*w*.2,hh*.5,0));
 G.userData.nivel=n=>{bar.scale.y=Math.max(.01,n);bar.position.y=-u(hh*.35)*(1-n)};return G};
// batería «para módem» de anuncio: caja blanca con frente rojo y cuatro rayitas
const ups=(w=260)=>{const G=new T.Group();G.add(rb(w,w*.55,w*.6,w*.06,'#faf7f0'));G.add(rb(w*.86,w*.36,w*.04,w*.03,'#e2352b',0,0,w*.3));
 const Q=[0,1,2,3].map(i=>{const o=caja(w*.13,w*.2,w*.02,brilla('#f3c11b',1.1),-w*.27+i*w*.18,0,w*.325);G.add(o);return o});G.add(eje(cil(w*.03,w*.03,M('#151515'),w*.36,-w*.12,w*.31),Math.PI/2));G.userData.Q=Q;return G};
// moneda con su precio
const moneda=(r=110,txt='$30')=>{const G=new T.Group();G.add(eje(cil(r,r*.16,MT('#f3c11b',.3),0,0,0,64),Math.PI/2));
 const tx=tex(512,512,(x,W)=>{x.fillStyle='#f3c11b';x.fillRect(0,0,W,W);x.strokeStyle='#151515';x.lineWidth=18;x.beginPath();x.arc(W/2,W/2,W*.42,0,7);x.stroke();x.fillStyle='#151515';x.font='900 200px Jost';x.textAlign='center';x.fillText(txt,W/2,W/2+70)});
 for(const s of [1,-1]){const c=new T.Mesh(new T.CircleGeometry(u(r*.97),64),new T.MeshStandardMaterial({map:tx,roughness:.35,metalness:.55}));c.position.z=s*u(r*.082);if(s<0)c.rotation.y=Math.PI;G.add(c)}return G};
// anillo de n segmentos que se encienden en el sentido del reloj
const anillo=(R,n=10,g=13,c='#f3c11b')=>{const G=new T.Group(),a=Math.PI*2/n;const S=[...Array(n)].map((_,i)=>{const m=brilla(c,0);const o=new T.Mesh(new T.TorusGeometry(u(R),u(g),12,18,a*.78),m);o.rotation.z=Math.PI/2-(i+1)*a+a*.11;o.castShadow=true;G.add(o);return m});
 G.userData.n=(k,c2=c)=>S.forEach((m,i)=>{const on=i<k;m.color.set(on?c2:'#3a3a3a');m.emissive.set(on?c2:'#000000');m.emissiveIntensity=on?1.1:0});G.userData.n(0);return G};
const casa=(w=170,c='#faf7f0')=>{const G=new T.Group();G.add(rb(w,w*.7,w*.7,w*.03,c));const t=new T.Mesh(new T.ConeGeometry(u(w*.82),u(w*.5),4),PL('#e2352b'));t.position.y=u(w*.6);t.rotation.y=Math.PI/4;t.castShadow=true;G.add(t);
 const v=brilla('#f3c11b',1.3);G.add(caja(w*.26,w*.26,w*.02,v,-w*.18,w*.02,w*.36));G.add(caja(w*.2,w*.4,w*.02,'#1f4fd6',w*.2,-w*.15,w*.36));G.userData.v=v;
 G.userData.luz=on=>{v.emissiveIntensity=on?1.5:0;v.color.set(on?'#f3c11b':'#222222');v.emissive.set(on?'#f3c11b':'#000000')};return G};
const central=(w=280)=>{const G=new T.Group();G.add(rb(w,w*.85,w*.7,w*.03,'#1f4fd6'));G.add(caja(w*1.04,w*.07,w*.74,'#151515',0,w*.45,0));
 const Bt=[0,1,2].map(i=>{const o=caja(w*.2,w*.42,w*.05,brilla('#f3c11b',1),-w*.3+i*w*.3,-w*.08,w*.36);G.add(o);return o});
 G.add(cil(w*.03,w*.5,'#faf7f0',w*.3,w*.7,-w*.1,12));const fo=esf(w*.05,brilla('#e2352b',2),w*.3,w*.97,-w*.1);G.add(fo);G.userData={Bt,fo};return G};
const poste=(hh=400)=>{const G=new T.Group();G.add(cil(14,hh,'#efe8da'));G.add(caja(190,12,12,'#efe8da',0,hh*.42,0));const a=rb(100,70,60,8,'#f3c11b',-50,hh*.2,0);G.add(a);const l=brilla('#2bd46a',2);G.add(caja(18,18,5,l,-50,hh*.2,32));G.userData.luz=l;return G};
const horiz=(o,rx=.3,ry=-.45)=>{o.rotation.set(rx,ry,0);return o};
const viaja=(o,a,b,r=u(8),c='#fff2a8')=>{const d=new T.Vector3().subVectors(b,a),m=new T.Mesh(new T.CylinderGeometry(r,r,1,12),brilla(c,1));m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.clone().normalize());m.userData={a,d,l:d.length()};o.add(m);return m};
const estira=(m,q)=>{m.visible=q>0;if(!q)return;m.scale.y=Math.max(.001,m.userData.l*q);m.position.copy(m.userData.a).addScaledVector(m.userData.d,q/2)};
const rayo=(w=90,c='#f3c11b')=>{const s=new T.Shape();[[.1,-1],[-.55,.15],[-.05,.15],[-.2,1],[.55,-.25],[.05,-.25],[.45,-1]].forEach((p,i)=>i?s.lineTo(p[0]*u(w),p[1]*u(w)):s.moveTo(p[0]*u(w),p[1]*u(w)));
 const g=new T.ExtrudeGeometry(s,{depth:u(w*.22),bevelEnabled:false});g.center();const o=new T.Mesh(g,brilla(c,.9));o.castShadow=true;return o};
const arco=(r,c,g=20)=>{const o=new T.Mesh(new T.TorusGeometry(u(r),u(g),14,56,Math.PI),PL(c));o.castShadow=true;return o};
const equis=(l=200,c='#e2352b')=>{const G=new T.Group();G.add(rb(l,l*.17,l*.1,l*.02,c),rb(l*.17,l,l*.1,l*.02,c));G.rotation.z=.78;return G};
const pulsos=(n,r=7,c='#fff2a8')=>[...Array(n)].map(()=>{const o=new T.Mesh(new T.SphereGeometry(u(r),14,10),brilla(c,3));o.visible=false;return o});
// equipo completo: powerbank → USB → convertidor → clavija → módem (en px locales, ~560 de ancho)
const equipo=()=>{const G=new T.Group();const pb=banco(120);pb.position.set(u(-250),u(10),0);pb.rotation.y=.35;G.add(pb);
 const m=modem(250);m.position.set(u(130),u(-10),0);m.rotation.set(.3,-.42,0);G.add(m);const cv=conv();cv.scale.setScalar(.6);cv.position.set(u(-95),u(-150),u(60));cv.rotation.y=.3;G.add(cv);
 const w1=cable([[-225,110,0],[-205,170,30],[-160,-60,60],[-132,-146,62]],'#151515',4),w2=cable([[-58,-154,58],[10,-170,40],[60,-80,-60],[30,-12,-80]],'#151515',4);G.add(w1,w2);
 const pu=pulsos(4,6);pu.forEach(o=>G.add(o));G.userData={pb,m,cv,w1,w2,corre:(t,on)=>pu.forEach((o,i)=>{o.visible=on;if(!on)return;const q=((t*.7+i/4)%1)*2;o.position.copy((q<1?w1:w2).userData.curva.getPoint(q<1?q:q-1))})};return G};
"""

DX, DY, DR = 790, 560, 245
DISCO = dict(x=DX - DR, y=DY - DR, w=2 * DR, h=2 * DR, r='50%', c=AM)
SELLO = lambda A, t, sale=None: (placa(50, 205, 500, 110, NG, h('INVENTARIO', 72, f'color:{CR}'), A, t, sale=sale, pad='0 28px')
                                 + placa(564, 205, 150, 110, RJ, h('#02', 64, f'color:{BL};text-align:center;width:100%'), A, t + .2, sale=sale, pad='0', son=None))

# ───────── 0:00 · Este cable USB a 12 voltios mantiene prendido tu módem cuando se va la luz
S0, E0 = .1, 6.3; A = B.at(S0)
f1_, st = fig(S0, E0 - S0, [(.25, .6, DISCO), (W('luz', 5.8) - .3, 0, dict(c=AZ))], ini=dict(DISCO, x=DX, y=DY, w=0, h=0))
pagina('s01-cable', S0, E0,
       f1_ + SELLO(A, .15, sale=E0 - .4)
       + placa(50, 335, 430, 250, AM, s('USB: de 5 V a', 40, 'font-weight:600') + f'<div class="h" style="font-size:150px;margin-top:2px">{N([(0, 5), (W("12", 1.3), 12, .6)])} V</div>', A, W('usb', .9), sale=E0 - .4)
       + placa(50, 605, 430, 100, BL, h('módem prendido', 50), A, W('prendido', 3.4), sale=E0 - .4)
       + placa(50, 725, 430, 100, RJ, h('sin luz en casa', 50, f'color:{BL}'), A, W('se', 5.26) - .1, sale=E0 - .4, txt=BL),
       r"""
piso(790,560,245);
const G=new T.Group();P.at(G,790,560,u(120));scene.add(G);
const us=usb();us.position.set(u(-105),u(115),0);G.add(us);const cv=conv();G.add(cv);const dc=clavija();G.add(dc);
const w1=cable([[-74,115],[-10,112,25],[-125,48,18],[-66,0]]),w2=hilo();G.add(w1,w2);
const m=modem(300);P.at(m,825,500,u(40));scene.add(m);const pu=pulsos(4);pu.forEach(o=>G.add(o));
const n1=w1.geometry.index.count;
return t=>{entra(us,t,.45);w1.visible=t>=.7;w1.geometry.setDrawRange(0,Math.floor(n1*E(t,.7,.35)/60)*60);entra(cv,t,1.2);entra(dc,t,1.85);
 cv.userData.abre(E(t,2.0,.45)-E(t,3.0,.35));cv.rotation.x=.5*(E(t,2.0,.45)-E(t,3.0,.35));
 const q=E(t,3.3,.6),e=E(t,3.8,.5);
 G.position.set((L(790,675,q)-540)/P.PX,(960-L(560,705,q))/P.PX,u(L(60,150,q)));G.scale.setScalar(L(1.4,.85,q));G.rotation.set(.3,L(.3*Math.sin(t*1.3),.12,q),0);
 const dx=L(115,250,e),dy=L(-115,170,e),dz=L(0,-170,e);dc.position.set(u(dx),u(dy),u(dz));dc.rotation.z=L(0,1.2,e);
 w2.userData.pon([[66,0],[130,-10,20],[L(20,200,e),L(-80,-30,e),L(20,-50,e)],[dx-24*(1-e),dy-24*e,dz]],E(t,1.5,.3));
 entra(m,t,3.45);m.rotation.set(.34,-.5+.1*Math.sin(t*.9),0);const k=Math.floor(P.k(t,4.3,.4)*4+.001);m.userData.prende(t>=4.3,t>=5.25&&t<5.45?0:k);
 pu.forEach((o,i)=>{o.visible=t>=4.3;if(!o.visible)return;const z=((t*.8+i/4)%1)*2;o.position.copy((z<1?w1:w2).userData.curva.getPoint(z<1?z:z-1))})}""")
Z(.45, 'pop', g=.6); Z(1.2, 'encima', g=.6); Z(1.85, 'pop', g=.5); Z(2.0, 'abre', g=.7); Z(3.0, 'cierra', g=.6); Z(4.05, 'clunk', g=.6)
for i in range(4):
    Z(4.3 + i * .1, 'blip', g=.5)
Z(5.25, 'cierra', g=.7); Z(5.45, 'palomita', g=.7)

# ───────── 0:06 · con él mi módem ha aguantado hasta 10 horas · me costó solamente $30 pesos en AliExpress
S0, E0 = 6.3, 13.0; A = B.at(S0)
T10, T30 = W('10', 8.4), W('$30', 10.5)
f1_, st = fig(S0, E0 - S0, [(6.5, 0, dict(c=AZ)), (T30 - .36, 0, dict(c=RJ)), (T30 - .35, .55, dict(r=0, x=600, y=330, w=400, h=400, rot=90))], ini=st)
pagina('s02-diez', S0, E0,
       f1_ + placa(50, 205, 470, 330, NG, s('aguantó hasta', 44, f'color:{AM};font-weight:600')
                   + f'<div class="h" style="font-size:230px;color:{CR};margin-top:4px">{N([(0, 0), (T10, 10, .7)])}<span style="font-size:76px;margin-left:10px">h</span></div>', A, W('aguantado', 7.4), sale=E0 - .4, txt=CR)
       + placa(50, 555, 380, 190, AM, h('$30', 120) + s('pesos', 42, 'font-weight:600'), A, T30 - .1, sale=E0 - .4)
       + placa(50, 765, 380, 90, BL, h('AliExpress', 54), A, W('aliexpress', 11.4), sale=E0 - .4),
       r"""
piso(790,560,245);
const m=modem(250);P.at(m,790,570,u(70));scene.add(m);const an=anillo(215,10,13);P.at(an,790,560,u(30));scene.add(an);
const mo=moneda(135);P.at(mo,800,530,u(130));scene.add(mo);
return t=>{const x=T30-.35;entra(m,t,6.6,x-.1);m.rotation.set(.36,-.5+(t-6.6)*.35,0);m.userData.prende(true);
 entra(an,t,7.4,x-.1);an.userData.n(Math.floor(P.k(t,T10,.7)*10+.001));an.rotation.z=-.25*(1-E(t,7.4,.8));
 entra(mo,t,x+.15);const q=P.eo(P.k(t,x+.15,1.1));mo.rotation.set(.12*Math.sin(t*1.5),(1-q)*Math.PI*5+.3*Math.sin(t*1.2),0)}""".replace('T30', f'{T30:.2f}').replace('T10', f'{T10:.2f}'))
for i in range(10):
    Z(T10 + i * .07, 'blip', g=.5, f=520 + i * 40)
Z(T30 - .35, 'encima', g=.6); Z(T30 + .1, 'moneda', g=.7)

# ───────── 0:13 · anuncian mucho una batería para módem que promete hasta 4 horas → primera barra de la gráfica
S0, E0 = 13.0, 17.9; A = B.at(S0)
T4 = W('4', 16.8)
BX, BW = 330, 620   # la gráfica: 10 h = 620 px
f1_, st = fig(S0, E0 - S0, [(13.14, 0, dict(c=BL)), (13.15, .6, dict(r='50%', x=590, y=215, w=430, h=430, rot=0))], ini=st)
b1_, sb1 = fig(S0, E0 - S0, [(T4 - .1, .6, dict(w=round(BW * .4)))], ini=dict(x=BX, y=670, w=0, h=84, r=0, c=RJ), z=6)
pagina('s03-promesa', S0, E0,
       f1_ + b1_ + placa(50, 205, 500, 190, BL, s('anuncian mucho una', 38, 'font-weight:600') + h('batería', 76, 'margin-top:2px') + s('para módem', 44, 'font-weight:700'), A, W('batería', 14.5) - .1, sale=E0 - .4)
       + placa(50, 415, 300, 110, RJ, h('promete', 60, f'color:{BL}'), A, W('promete', 16), sale=E0 - .4, txt=BL)
       + placa(50, 670, 270, 84, NG, h('batería', 44, f'color:{CR}'), A, T4 - .35, txt=CR, pad='0 22px')
       + lab(BX + round(BW * .4) + 20, 668, h(f'{N([(0, 0), (T4, 4, .5)])} h', 84, f'color:{BL};text-shadow:0 0 0 #000;-webkit-text-stroke:0'), A, T4),
       r"""
piso(805,430,215);const b=ups(300);P.at(b,805,440,u(70));scene.add(b);
return t=>{entra(b,t,14.3);b.rotation.set(.3,-.5+.18*Math.sin(t*.9),0);b.userData.Q.forEach((o,i)=>{o.visible=t>=T4+i*.1})}""".replace('T4', f'{T4:.2f}'))
Z(14.3, 'pop', g=.6); Z(T4, 'sube', .5, g=.5)

# ───────── 0:18 · yo, con este cable y una powerbank, hasta 10 horas con el módem encendido · y todavía le queda como un 60 %
S0, E0 = 17.9, 30.25; A = B.at(S0)
T10, T60, TQ = W('10', 22.4), W('60%', 27.8), W('powerbank', 25.3)
f1_, st = fig(S0, E0 - S0, [(18.5, 0, dict(c=AM)), (TQ - .11, 0, dict(c=AZ)), (TQ - .1, .7, dict(x=560, y=250, w=470, h=470)), (T60 + 1.5, 0, dict(c=VD))], ini=st)
b1_, _ = fig(S0, E0 - S0, [(TQ - .3, .35, dict(w=0, e='io'))], ini=sb1, z=6)
b2_, _ = fig(S0, E0 - S0, [(T10 - .1, .7, dict(w=BW)), (TQ - .3, .35, dict(w=0, e='io'))], ini=dict(x=BX, y=770, w=0, h=84, r=0, c=AZ), z=6)
pagina('s04-yo', S0, E0,
       f1_ + b1_ + b2_
       + placa(50, 205, 500, 190, AZ, s('yo, con este', 38, 'font-weight:600') + h('cable +', 70, 'margin-top:2px') + h('powerbank', 70), A, W('cable', 19.1) - .2, sale=TQ - .3, txt=BL)
       + placa(50, 670, 270, 84, NG, h('batería', 44, f'color:{CR}'), A, 17.9, sale=TQ - .3, txt=CR, pad='0 22px', ya=True)
       + lab(BX + round(BW * .4) + 20, 668, h('4 h', 84, f'color:{BL}'), A, 17.9, sale=TQ - .3)
       + placa(50, 770, 270, 84, NG, h('yo', 54, f'color:{AM}'), A, T10 - .4, sale=TQ - .3, txt=AM, pad='0 22px')
       + lab(BX + 24, 770, h(f'{N([(0, 0), (T10, 10, .7)])} h', 80, f'color:{BL};line-height:84px'), A, T10, sale=TQ - .3)
       + placa(50, 205, 480, 110, NG, h('y a la powerbank', 52, f'color:{CR}'), A, TQ, sale=E0 - .4, txt=CR)
       + placa(50, 335, 480, 330, AM, s('le queda como', 44, 'font-weight:600') + f'<div class="h" style="font-size:230px;margin-top:4px">{N([(0, 100), (T60, 60, 1.3)])}<span style="font-size:110px">%</span></div>', A, W('queda', 26.8) - .1, sale=E0 - .4),
       r"""
piso(805,430,215);const K_=equipo();P.at(K_,800,455,u(60));K_.userData.s=.8;scene.add(K_);
const pb=banco(180);P.at(pb,795,485,u(120));scene.add(pb);const b0=ups(300);P.at(b0,805,440,u(70));scene.add(b0);const an=anillo(205,10,12,'#f3c11b');P.at(an,795,485,u(20));scene.add(an);
return t=>{b0.visible=t<18.6;b0.rotation.set(.3,-.5+.18*Math.sin(t*.9),0);b0.scale.setScalar(Math.max(.001,1-E(t,18.3,.3)));entra(K_,t,18.8,TQ-.35);K_.rotation.y=.1*Math.sin(t*.8);K_.userData.m.userData.prende(t>=T10,Math.floor(P.k(t,T10,.6)*4+.001));K_.userData.corre(t,t>=T10-.3);
 entra(pb,t,TQ+.1);const n=1-.4*E(t,T60,1.3);pb.userData.nivel(n);pb.rotation.set(.1,-.5+E(t,TQ+.1,1.2)*.5+.14*Math.sin(t*.9),0);
 entra(an,t,TQ+.5);an.userData.n(Math.round(n*10),'#f3c11b')}""".replace('T10', f'{T10:.2f}').replace('T60', f'{T60:.2f}').replace('TQ', f'{TQ:.2f}'))
Z(19.0, 'encima', g=.7); Z(T10, 'sube', .7, g=.5); Z(TQ + .1, 'pop', g=.6); Z(T60, 'sube', 1.2, g=.5, f=660); Z(T60 + 1.5, 'palomita', g=.6)

# ───────── 0:30 · ojo: antes de comprar, lee la etiqueta detrás de tu módem · cuántos voltios · cuánta corriente
S0, E0 = 30.25, 40.0; A = B.at(S0)
TE, TV, TC = W('etiqueta', 33), W('voltios', 36.4), W('corriente', 39.1)
f1_, st = fig(S0, E0 - S0, [(30.35, 0, dict(c=RJ)), (TE - .21, 0, dict(c=AM)), (TE - .2, .7, dict(x=500, y=230, w=540, h=540))], ini=st)
pagina('s05-etiqueta', S0, E0,
       f1_ + placa(50, 205, 300, 170, NG, h('OJO', 130, f'color:{AM}'), A, W('ojo', 30.4), sale=E0 - .4, txt=AM, son='aviso')
       + placa(50, 395, 420, 150, BL, s('antes de comprar', 34, 'font-weight:600') + h('lee la etiqueta', 54, 'margin-top:4px'), A, W('lee', 32.4), sale=E0 - .4)
       + placa(50, 565, 360, 120, AM, h('voltios', 78), A, TV - .1, sale=E0 - .4, son='sello')
       + placa(50, 705, 420, 120, AZ, h('corriente', 78, f'color:{BL}'), A, TC - .1, sale=E0 - .4, txt=BL, son='sello'),
       r"""
const ps=piso(790,560,245);const m=modem(300);scene.add(m);
return t=>{const v=E(t,TE+.5,1.0),z=E(t,TE+1.6,.8);entra(m,t,30.6,39.55);ps.visible=t<TE;
 P.at(m,L(790,770,v),L(560,500,v),u(L(70,140,z)));m.userData.s=L(1,1.42,z);
 m.rotation.set(L(.34,-1.32,v),L(-.5,0,v)+.08*Math.sin(t)*(1-v),.05*Math.sin(t*.8)*v);m.userData.prende(true);m.userData.etq(t>=TC?2:t>=TV?1:0)}""".replace('TE', f'{TE:.2f}').replace('TV', f'{TV:.2f}').replace('TC', f'{TC:.2f}'))
Z(TE + .5, 'hoja', g=.5)

# ───────── 0:40 · yo tengo Telmex y Megacable · con los dos me ha funcionado · pero aún así, revisa el tuyo
S0, E0 = 40.0, 49.05; A = B.at(S0)
TD, TR_ = W('dos', 45.2), W('revisa', 47.4)
f1_, st = fig(S0, E0 - S0, [(40.14, 0, dict(c=AZ)), (40.15, .6, dict(r=0, x=50, y=335, w=470, h=430))], ini=st)
f2_, st2 = fig(S0, E0 - S0, [(W('megacable', 41) - .15, .6, dict(x=560, y=335, w=470, h=430))], ini=dict(x=1300, y=335, w=470, h=430, r='50%', c=RJ))
pagina('s06-marcas', S0, E0,
       f1_ + f2_ + placa(50, 205, 470, 110, NG, h('Telmex', 80, f'color:{CR}'), A, W('telmex', 40.6) - .1, sale=E0 - .4, txt=CR)
       + placa(560, 205, 470, 110, NG, h('Megacable', 76, f'color:{CR}'), A, W('megacable', 41) - .05, sale=E0 - .4, txt=CR)
       + placa(50, 785, 640, 84, VD, h('✓ con los dos me funcionó', 46, f'color:{BL}'), A, TD - .1, sale=TR_ - .15, txt=BL, son='palomita')
       + placa(50, 785, 520, 84, AM, h('pero revisa el tuyo', 50), A, TR_, sale=E0 - .4),
       r"""
piso(285,550,215);piso(795,550,215);
const a=modem(250),b=modem(250);scene.add(a,b);const ca=[a,b].map((m,i)=>{const c=clavija();c.scale.setScalar(1.1);scene.add(c);return c});
return t=>{[a,b].forEach((m,i)=>{const x=i?795:285,v=E(t,TR+.1+i*.15,.9);entra(m,t,40.5+i*.45,48.6);P.at(m,x,L(545,520,v),u(L(60,110,v)));
  m.rotation.set(L(.34,-1.32,v),(i?-.5:.4)*(1-v)+.08*Math.sin(t+i)*(1-v),0);const on=t>=TD+i*.25;m.userData.prende(on,Math.floor(P.k(t,TD+i*.25,.35)*4+.001));
  const c=ca[i],e=E(t,TD-.75+i*.25,.6);c.visible=t>=TD-.75+i*.25&&t<TR;c.rotation.z=1.5;P.at(c,x-(i?-95:95),L(900,620,e),u(L(60,-90,e)))})}""".replace('TD', f'{TD:.2f}').replace('TR', f'{TR_:.2f}'))
Z(40.5, 'pop', g=.6); Z(40.95, 'pop', g=.6); Z(TD - .3, 'clunk', g=.5); Z(TD, 'blip', g=.6); Z(TD + .25, 'blip', g=.6); Z(TR_ + .2, 'hoja', g=.5)

# ───────── 0:49 · preguntan cómo vas a tener internet si se va la luz · lo que se apaga es tu módem, no la compañía
S0, E0 = 49.05, 58.4; A = B.at(S0)
TA, TN = W('apaga', 55.3), W('no', 56.5)
CEN = dict(x=600, y=400, w=430, h=430, r='50%', c=AM)
f1_, st = fig(S0, E0 - S0, [(49.19, 0, dict(c=BL)), (49.2, .6, dict(x=50, y=400, w=430, h=430)), (TA, 0, dict(c=NG))], ini=st)
f2_, st2 = fig(S0, E0 - S0, [(49.34, 0, dict(c=AM)), (49.35, .6, CEN)], ini=st2)
pagina('s07-pregunta', S0, E0 + .8,
       f1_ + f2_ + placa(50, 205, 980, 170, BL, s('preguntan en comentarios', 34, f'font-weight:600;color:{AZ}') + h('«¿y sin luz, cómo hay internet?»', 60, 'margin-top:6px'), A, W('preguntan', 51) - .2, sale=E0 - .5)
       + placa(50, 790, 430, 80, RJ, h('se apaga tu módem', 44, f'color:{BL}'), A, TA, sale=E0 - .5, txt=BL, pad='0 22px', son='cierra')
       + placa(600, 790, 430, 80, AZ, h('no la compañía', 46, f'color:{BL}'), A, TN, sale=E0 - .5, txt=BL, pad='0 22px'),
       r"""
piso(265,615,215);piso(815,615,215);
const c=horiz(casa(230),.26,-.35);P.at(c,265,640,u(60));scene.add(c);const ce=horiz(central(210),.22,.4);P.at(ce,815,650,u(60));scene.add(ce);
const fb=cable([[330,700,40],[450,790,60],[640,790,60],[745,720,40]].map(p=>[p[0]-540,960-p[1],p[2]]),'#faf7f0',5);scene.add(fb);const pu=pulsos(4,8);pu.forEach(o=>scene.add(o));
return t=>{entra(c,t,49.5,57.9);entra(ce,t,49.75);fb.visible=t>=50.2&&t<57.95;c.rotation.y=-.35+.08*Math.sin(t*.8);ce.rotation.y=.4+.08*Math.sin(t*.8+1);
 const on=t<TA;c.userData.luz(on);ce.userData.fo.material.emissiveIntensity=1.2+Math.sin(t*5);
 pu.forEach((o,i)=>{const q=((t*.5+i/4)%1);o.visible=t>=50.4&&t<57.9&&(on||q<.8);if(o.visible)o.position.copy(fb.userData.curva.getPoint(1-q*(on?1:.8)))});
 const k=E(t,57.85,.5);ce.position.y+=u(-40*k);ce.scale.multiplyScalar(1+.25*k)}""".replace('TA', f'{TA:.2f}'))
Z(49.5, 'pop', g=.6); Z(49.75, 'pop', g=.6)

# ───────── 0:58–1:33 · FIBRA Y COAXIAL A PANTALLA COMPLETA: cada escena nace de una figura de la anterior
TRASLAPE = .8
PISO = 'piso(0,0,0,.24);'

# 0:58 · sus centrales tienen baterías y plantas de luz, y el cable de fibra óptica no necesita electricidad
S0, E0 = 58.4, 65.0; A = B.at(S0)
bar_, _ = fig(S0, E0 + TRASLAPE - S0, [(W('cable', 61.7) - .25, .5, dict(w=1080, e='io'))], ini=dict(x=0, y=1235, w=0, h=16, r=0, c=NG), z=3)
pagina('f1-central', S0, E0 + TRASLAPE,
       B.forma('c', 100, 580, 640, 640, BL, A, 58.6, desde='arriba', z=2) + bar_
       + kin([[('sus', W('sus', 58.5)), ('centrales', W('centrales', 58.6))]], 60, 205, 104, A)
       + kin([[('tienen', W('tienen', 59.4)), ('*baterías', W('baterías', 59.7))], [('y', W('plantas', 60.5) - .05), ('*plantas de luz', W('plantas', 60.5))]], 60, 330, 84, A, hl=AZ, hlc=BL)
       + kin([[('fibra', W('fibra', 62.2)), ('óptica', W('óptica', 62.5))]], 60, 1290, 120, A)
       + kin([[('*no necesita', W('no', 63.1))], [('*electricidad', W('electricidad', 64))]], 60, 1440, 84, A, hl=NG, hlc=AM),
       PISO + r"""
const ed=horiz(central(380),.2,.32);P.at(ed,400,930,u(90));scene.add(ed);ed.userData.Bt.forEach(o=>o.visible=false);
const pl=horiz(rb(210,150,160,10,'#e2352b'),.18,-.3);P.at(pl,850,1040,u(90));scene.add(pl);
pl.add(cil(20,110,'#151515',50,125,0,14));const vo=eje(cil(46,22,'#faf7f0',-58,0,88,24),Math.PI/2);pl.add(vo);
const humo=[0,1,2,3,4].map(()=>{const o=esf(26,M('#151515',.85));o.castShadow=false;scene.add(o);return o});
const fb=cable([[0,-225],[60,-330],[250,-345],[620,-300]],'#faf7f0',14);P.at(fb,440,950,u(70));scene.add(fb);const n=fb.geometry.index.count;
const fl=pulsos(3,24);fl.forEach(o=>fb.add(o));
const pz=new T.Group();pz.add(rb(120,90,60,10,'#151515'));for(const s of [-1,1])pz.add(caja(16,60,16,MT(),s*28,75,0));pz.add(cil(16,40,'#151515',0,-60,0,12));P.at(pz,935,1540,u(70));scene.add(pz);
const x=equis(180);P.at(x,935,1540,u(140));scene.add(x);
return t=>{cam.position.set(.5*Math.sin((t-58.4)*.25),0,40-1.2*P.k(t,58.4,7));cam.lookAt(0,0,0);
 entra(ed,t,58.7);entra(pl,t,60.4);ed.rotation.y=.32+.07*Math.sin(t*.8);pl.rotation.y=-.3-.06*Math.sin(t*.8);ed.userData.fo.material.emissiveIntensity=1.2+Math.sin(t*5);
 ed.userData.Bt.forEach((o,i)=>brota(o,t,59.74+i*.12));const on=t>=60.55;vo.rotation.y=on?t*9:0;pl.position.y=(960-1040)/P.PX+(on?.03*Math.sin(t*44):0);
 humo.forEach((o,i)=>{const q=((t-60.7)*.55+i/5)%1;o.visible=t>=60.7+i*.3;if(o.visible){o.position.set(u(360-20*Math.sin(q*5)),u(65+q*190),u(120));o.scale.setScalar(.35+q*1.5)}});
 fb.visible=t>=61.62;fb.geometry.setDrawRange(0,Math.floor(n*E(t,61.62,.75)/60)*60);
 fl.forEach((o,i)=>{const q=((t-62.5)*.5+i/3)%1;o.visible=t>=62.5;if(o.visible)o.position.copy(fb.userData.curva.getPoint(q))});
 entra(pz,t,63.2);pz.rotation.y=.3*Math.sin(t*1.2);brota(x,t,64.04)}""", fondo=AM, entra=('c', 815, 615, 215))
for t_, tp_, g_ in [(58.4, 'golpe', .5), (59.75, 'blip', .5), (59.87, 'blip', .5), (59.99, 'blip', .5), (60.55, 'encima', .7), (61.62, 'hoja', .5), (63.2, 'pop', .6), (64.04, 'sello', .8)]:
    Z(t_, tp_, g=g_)

# 1:05 · la señal viaja como un rayo de luz dentro del cable hasta tu casa
S0, E0 = 65.0, 69.35; A = B.at(S0)
pagina('f2-rayo', S0, E0 + TRASLAPE,
       kin([[('la', W('la', 65.1)), ('señal', W('señal', 65.2)), ('viaja', W('viaja', 65.4))], [('como un', W('como', 65.75))]], 60, 205, 100, A, color=CR)
       + kin([[('*rayo de luz', W('rayo', 66.2))]], 60, 445, 124, A, color=CR, hl=AM, hlc=NG)
       + kin([[('dentro', W('dentro', 66.8)), ('del cable', W('del', 67.3))]], 60, 1210, 88, A, color=CR)
       + kin([[('*hasta tu casa', W('hasta', 67.9))]], 60, 1320, 104, A, color=CR, hl=RJ, hlc=BL),
       r"""
const G=new T.Group();P.at(G,0,860,u(60));scene.add(G);const Lg=800;
const vid=new T.Mesh(new T.CylinderGeometry(u(170),u(170),u(Lg),48,1,true),new T.MeshPhysicalMaterial({color:'#9fc7ff',transparent:true,opacity:.3,roughness:.1,side:T.DoubleSide,depthWrite:false}));
const nuc=new T.Mesh(new T.CylinderGeometry(u(120),u(120),u(Lg),40,1,true),new T.MeshStandardMaterial({color:'#dff0ff',transparent:true,opacity:.14,roughness:.1,side:T.DoubleSide,depthWrite:false}));
for(const o of [vid,nuc]){o.rotation.z=Math.PI/2;o.position.x=u(Lg/2-20);G.add(o)}
[...Array(9)].forEach((_,i)=>{const o=new T.Mesh(new T.TorusGeometry(u(170),u(4),8,48),M('#9fc7ff',.3));o.rotation.y=Math.PI/2;o.position.x=u(i*100-20);G.add(o)});
const Zs=[],n=11;for(let i=0;i<=n;i++)Zs.push(new T.Vector3(u(-20+(Lg-10)*i/n),u(i%2?100:-100),0));Zs[n].y=0;
const seg=[];for(let i=0;i<n;i++)seg.push(viaja(G,Zs[i],Zs[i+1],u(15),'#ffc800'));
const cs=horiz(casa(330),.12,-.22);P.at(cs,870,830,u(60));scene.add(cs);cs.userData.luz(false);
const cab=esf(30,brilla('#ffffff',4));G.add(cab);const luz=new T.PointLight('#ffd27a',0,18);G.add(luz);
return t=>{cam.position.set(L(-1.6,1.2,E(t,65.3,3.4)),.4,40-1.5*P.k(t,65,5));cam.lookAt(L(-.6,.5,E(t,65.3,3.4)),0,0);
 const h_=P.k(t,65.45,2.95)*n;seg.forEach((m,i)=>estira(m,Math.min(1,Math.max(0,h_-i))));
 const j=Math.min(n-1,Math.floor(h_));cab.visible=t>=65.45&&t<68.5;if(cab.visible){cab.position.lerpVectors(Zs[j],Zs[j+1],Math.min(1,h_-j));luz.position.copy(cab.position)}luz.intensity=cab.visible?60:0;G.rotation.x=.25*Math.sin(t*.7);
 entra(cs,t,67.75);const v=t>=68.42;cs.userData.luz(v);if(v)cs.userData.v.emissiveIntensity=1.8+.5*Math.sin(t*7);cs.rotation.y=-.22+.06*Math.sin(t)}""", fondo=NG, entra=('r', 0, 1235, 1080, 16))
for i in range(11):
    Z(65.45 + i * 2.95 / 11, 'tic', g=.45)
Z(67.8, 'encima', g=.7); Z(68.42, 'palomita', g=.8)

# 1:09 · por eso, si tu módem tiene energía, el internet sigue
S0, E0 = 69.35, 73.62; A = B.at(S0)
pagina('f3-sigue', S0, E0 + TRASLAPE,
       B.forma('c', 110, 520, 860, 860, BL, A, 69.5, desde='abajo', z=2)
       + kin([[('si tu', W('si', 69.9)), ('módem', W('módem', 70.1))], [('tiene', W('tiene', 70.4)), ('*energía', W('energía', 70.7))]], 60, 205, 110, A, hl=NG, hlc=AM)
       + kin([[('el internet', W('internet', 71.5) - .15)], [('*sigue', W('sigue', 72.2))]], 60, 1440, 124, A, hl=VD, hlc=BL),
       PISO + r"""
const K_=equipo();P.at(K_,560,1010,u(90));K_.userData.s=1.55;scene.add(K_);K_.userData.pb.userData.nivel(.6);
const A1=[arco(110,'#e2352b'),arco(190,'#1f4fd6'),arco(270,'#151515')];A1.forEach(o=>{P.at(o,760,720,u(90));scene.add(o)});
return t=>{cam.position.set(.6*Math.sin((t-69.35)*.5),0,40-1.4*P.k(t,69.35,4.5));cam.lookAt(0,0,0);
 entra(K_,t,69.6);K_.rotation.y=.12*Math.sin(t*.9);const on=t>=70.72;K_.userData.m.userData.prende(on,Math.floor(P.k(t,70.72,.3)*4+.001));K_.userData.corre(t,t>=70.4);
 A1.forEach((o,i)=>{brota(o,t,71.52+i*.2);if(o.visible&&t>72.2)o.scale.setScalar(1+.06*Math.sin((t-72.2-i*.25)*6))})}""", fondo=AM, entra=('c', 815, 790, 45))
Z(70.4, 'hoja', g=.5); Z(70.72, 'palomita', g=.8)
for i in range(3):
    Z(71.52 + i * .2, 'blip', g=.6)

# 1:14 · pero ojo, en muchas zonas el cable aún es coaxial, como el de una tele
S0, E0 = 73.62, 78.0; A = B.at(S0)
pagina('f4-coaxial', S0, E0 + TRASLAPE,
       kin([[('pero', W('pero', 73.7)), ('*ojo', W('ojo', 73.9))]], 60, 205, 150, A, color=BL, hl=NG, hlc=AM)
       + kin([[('en muchas', W('muchas', 74.4) - .07)], [('zonas', W('zonas', 74.8))]], 60, 400, 84, A, color=NG)
       + kin([[('el cable aún es', W('cable', 75.3) - .06)]], 60, 1150, 70, A, color=BL)
       + kin([[('*coaxial', W('coaxial', 76))]], 60, 1240, 160, A, color=NG, hl=AM, hlc=NG)
       + kin([[('como el de', W('como', 76.6))], [('una tele', W('una', 77.3))]], 60, 1440, 70, A, color=BL),
       PISO + r"""
const pins=[[690,470],[810,580],[930,450],[1000,610]].map(p=>{const G=new T.Group();const c=new T.Mesh(new T.ConeGeometry(u(34),u(90),18),PL('#faf7f0'));c.rotation.x=Math.PI;c.castShadow=true;G.add(c);G.add(esf(36,'#faf7f0',0,44,0));G.add(esf(15,'#151515',0,46,28));P.at(G,p[0],p[1],u(60));scene.add(G);return G});
const C=new T.Group();P.at(C,0,790,u(90));C.rotation.x=.18;scene.add(C);
const capa=(r,l,c,mt=0)=>{const o=new T.Mesh(new T.CylinderGeometry(u(r),u(r),u(l),48),mt?MT(c,.3):PL(c));o.rotation.z=Math.PI/2;o.position.x=u(l/2-40);o.castShadow=true;C.add(o);o.userData.l=l;return o};
const Ly=[capa(112,430,'#151515'),capa(98,560,'#c9c2b4',1),capa(78,690,'#faf7f0'),capa(26,840,'#d9843b',1)];
const cu=cable([[810,790],[950,850],[970,1150],[870,1440]].map(p=>[p[0]-540,960-p[1],0]),MT('#d9843b',.3),7);scene.add(cu);cu.position.z=u(90);const nc=cu.geometry.index.count;
const tv=horiz(rb(360,240,110,14,'#151515'),.08,-.32);const pan=caja(310,195,6,brilla('#1f4fd6',1.1),0,0,57);tv.add(pan);for(const s of [-1,1]){const a=cil(5,120,MT(),s*48,165,0,8);a.rotation.z=s*-.42;tv.add(a)}P.at(tv,810,1580,u(70));scene.add(tv);
return t=>{cam.position.set(0,0,40-1.6*P.k(t,73.62,5));pins.forEach((o,i)=>{brota(o,t,74.79+i*.12);o.position.y+=0});C.visible=t>=75.3;
 const q=E(t,75.3,.75);C.position.x=u(-540-(1-q)*850);Ly.forEach((o,i)=>{const v=E(t,75.5+i*.09,.5);o.scale.y=.45+.55*v;o.position.x=u(o.userData.l*(.45+.55*v)/2-40)});C.rotation.y=.07*Math.sin(t);C.rotation.x=.18+(t-75.3)*.25;
 cu.visible=t>=76.6;cu.geometry.setDrawRange(0,Math.floor(nc*P.k(t,76.6,.4)/60)*60);entra(tv,t,77.0);pan.material.emissiveIntensity=(Math.floor(t*12)%2?1.1:.8)}""", fondo=RJ, entra=('c', 760, 720, 110))
Z(73.75, 'golpe', g=.7); Z(74.79, 'pop', g=.5); Z(74.91, 'pop', g=.5); Z(75.03, 'pop', g=.5); Z(75.15, 'pop', g=.5); Z(75.5, 'clunk', g=.7); Z(77.0, 'encima', g=.7)

# 1:18 · y ese cable tiene amplificadores en la calle, esos sí necesitan electricidad
S0, E0 = 78.0, 83.3; A = B.at(S0)
pagina('f5-calle', S0, E0 + TRASLAPE,
       B.forma('barra', 0, 1340, 1080, 70, NG, A, 78.2, desde='izq', z=3) + B.forma('c', 820, 330, 200, 200, AM, A, 78.4, desde='der', z=2)
       + kin([[('*amplificadores', W('amplificadores', 79.2))]], 60, 215, 80, A, hl=AM, hlc=NG)
       + kin([[('en la', W('en', 79.95)), ('calle', W('calle', 80.2))]], 60, 320, 96, A, color=BL)
       + kin([[('esos', W('esos', 80.8)), ('*sí', W('sí', 81)), ('necesitan', W('necesitan', 81.2))]], 60, 1450, 96, A, color=BL, hl=RJ, hlc=BL)
       + kin([[('electricidad', W('electricidad', 81.9))]], 60, 1570, 124, A, color=AM),
       PISO + r"""
const X=[190,560,930];const po=X.map(x=>{const p=poste(720);P.at(p,x,1000,u(40));p.rotation.y=-.2;scene.add(p);return p});
const AX=X.map(x=>x-48);const CH=[];for(let i=0;i<2;i++){const a=AX[i],b=AX[i+1];const c=cable([[a,855],[(a+b)/2,925],[b,855]].map(p=>[p[0]-540,960-p[1],0]),'#151515',5);c.position.z=u(70);scene.add(c);CH.push(c)}
const ent=cable([[-60,840],[60,920],[AX[0],855]].map(p=>[p[0]-540,960-p[1],0]),'#151515',5);ent.position.z=u(70);scene.add(ent);CH.unshift(ent);
const ch=pulsos(4,17,'#d9843b');ch.forEach(o=>scene.add(o));
const R=X.map(x=>{const r=rayo(78);P.at(r,x-48,730,u(110));scene.add(r);return r});
return t=>{cam.position.set(L(-1.2,1.2,P.k(t,78,6)),0,40);cam.lookAt(L(-.5,.5,P.k(t,78,6)),0,0);
 po.forEach((p,i)=>entra(p,t,78.15+i*.14));CH.forEach(c=>c.visible=t>=78.5);
 ch.forEach((o,i)=>{const q=((t-78.7)*.3+i/4)%1;o.visible=t>=78.7;if(o.visible){const s=q*3,k=Math.min(2,Math.floor(s));o.position.copy(CH[k].userData.curva.getPoint(s-k));o.position.z=u(80)}});
 po.forEach((p,i)=>{const a=79.2+i*.22;p.userData.luz.emissiveIntensity=t>=a&&t<a+.25?5:2.2});
 R.forEach((r,i)=>{if(brota(r,t,81.3+i*.16)){r.position.y=(960-730)/P.PX+.06*Math.sin(t*5+i);r.material.emissiveIntensity=Math.floor(t*10+i)%2?1.4:.6;r.rotation.y=.35*Math.sin(t*2+i)}})}""", fondo=AZ, entra=('r', 655, 1485, 300, 190))
Z(78.3, 'encima', g=.5); Z(78.45, 'encima', g=.5); Z(78.6, 'encima', g=.5)
for i in range(3):
    Z(79.2 + i * .22, 'blip', g=.6)
    Z(81.3 + i * .16, 'aviso', g=.45)

# 1:23 · tienen un respaldo, pero dura muy poco
S0, E0 = 83.3, 85.45; A = B.at(S0)
pagina('f6-respaldo', S0, E0 + TRASLAPE,
       kin([[('tienen un', W('tienen', 83.4))], [('*respaldo', W('respaldo', 83.6))]], 60, 215, 124, A, hl=AZ, hlc=BL)
       + kin([[('pero', W('pero', 84.3)), ('dura', W('dura', 84.6))], [('*muy', W('muy', 84.9)), ('*poco', W('poco', 85.1))]], 60, 1240, 150, A, hl=RJ, hlc=BL),
       PISO + r"""
const B3=new T.Group();P.at(B3,520,800,u(100));scene.add(B3);
B3.add(rb(760,370,240,26,'#151515'));B3.add(rb(50,140,120,10,MT(),405,0,0));B3.add(caja(700,310,10,M('#2a2a2a'),0,0,121));
const celda=[0,1,2,3,4].map(i=>{const m=brilla('#2bd46a',1.4);const o=caja(122,280,14,m,-268+i*134,0,127);B3.add(o);return o});
return t=>{entra(B3,t,83.45);const nv=1-P.k(t,84.27,.87);const on=Math.ceil(nv*5-1e-6);celda.forEach((o,i)=>{o.visible=i<on;o.material.color.set(on<=1?'#e2352b':'#2bd46a');o.material.emissive.set(on<=1?'#e2352b':'#2bd46a')});
 if(on<=1&&Math.floor(t*10)%2)celda.forEach(o=>o.visible=false);B3.rotation.set(.22,-.34+.05*Math.sin(t*2)+.34*E(t,85.2,.4),0);if(t>85.2)B3.rotation.x=.22*(1-E(t,85.2,.4))}""", fondo=AM, entra=('c', 920, 430, 100))
for i in range(5):
    Z(84.27 + i * .87 / 5, 'blip', g=.55, f=880 - i * 130)

# 1:25 · así que si el apagón es largo o de toda la zona
S0, E0 = 85.45, 88.6; A = B.at(S0)
pagina('f7-zona', S0, E0 + TRASLAPE,
       kin([[('si el', W('si', 86.15)), ('*apagón', W('apagón', 86.4))], [('es largo', W('largo', 87.1) - .15)]], 60, 215, 116, A, color=CR, hl=RJ, hlc=BL)
       + kin([[('o de', W('o', 87.5))], [('*toda la zona', W('toda', 87.7))]], 60, 1470, 110, A, color=CR, hl=AM, hlc=NG),
       PISO + r"""
const H=[];[[200,740],[540,700],[880,750],[190,990],[540,960],[890,1000],[210,1260],[540,1230],[870,1270]].forEach((p,i)=>{const c=horiz(casa(205,i%3==1?'#faf7f0':'#efe8da'),.28,-.3+.03*i);P.at(c,p[0],p[1],u(50));scene.add(c);H.push(c)});
const A_=[.7,1.4,0,2.0,1.1,.4,1.7,.9,.2];
return t=>{cam.position.set(0,L(1.5,0,E(t,85.45,2)),40-2*P.k(t,85.45,4));cam.lookAt(0,0,0);H.forEach((c,i)=>{entra(c,t,85.55+.05*i);c.userData.luz(t<87.7+A_[i]*.3)})}""", fondo=NG, entra=('r', 140, 615, 760, 370))
for a_ in sorted([.7, 1.4, 0, 2.0, 1.1, .4, 1.7, .9, .2]):
    Z(87.7 + a_ * .3, 'tic', g=.7)

# 1:29 · se te puede caer el internet aunque tu módem siga prendido → la hoja roja se encoge y queda como el disco del escenario
S0, E0 = 88.6, 93.5; A = B.at(S0)
_CSS.append(f'.kn{{animation:knX .3s cubic-bezier(.7,0,.9,.4) {92.55 - S0:.2f}s forwards}}@keyframes knX{{to{{clip-path:inset(0 0 0 100%)}}}}')
pagina('f8-cae', S0, E0,
       kin([[('se te puede', W('puede', 88.85) - .12)], [('*caer', W('caer', 89.3)), ('el internet', W('internet', 89.7) - .1)]], 60, 215, 88, A, color=BL, hl=NG, hlc=BL)
       + kin([[('aunque tu', W('aunque', 90.4)), ('módem', W('módem', 91))], [('*siga', W('siga', 91.5)), ('*prendido ✓', W('prendido', 91.75))]], 60, 1370, 88, A, color=BL, hl=VD, hlc=BL),
       PISO + r"""
const m=horiz(modem(560),.34,-.38);P.at(m,540,1040,u(90));scene.add(m);m.userData.prende(true);
const AA=[arco(120,'#faf7f0'),arco(200,'#f3c11b'),arco(280,'#151515')];AA.forEach(o=>{P.at(o,540,880,u(90));scene.add(o)});
const x=equis(260,'#151515');P.at(x,540,760,u(140));scene.add(x);
return t=>{const f=E(t,92.9,.55);entra(m,t,88.75);m.rotation.y=-.38+.06*Math.sin(t);P.at(m,L(540,790,f),L(1040,560,f),u(90));m.userData.s=L(1,.46,f);m.scale.setScalar(m.userData.s*Math.min(1,P.eb(P.k(t,88.75,.5))));
 AA.forEach((o,i)=>{const c=89.75+(2-i)*.14;o.visible=t>=88.8&&t<c+.9;const q=P.k(t,c,.8);o.position.y=(960-880)/P.PX-q*q*u(1300);o.rotation.z=(i%2?1:-1)*q*1.4;o.scale.setScalar(Math.max(.001,P.eb(P.k(t,88.8+i*.07,.3))))});
 brota(x,t,90.05);x.visible=x.visible&&t<92.85;m.userData.Ld.forEach((l,i)=>{l.emissiveIntensity=t>=90.4?2.6+1.4*Math.sin(t*6+i):2.2})}""",
       fondo=RJ, entra=('c', 540, 860, 60), sale=('c', DX, DY, DR, 92.9))
Z(88.8, 'pop', g=.5); Z(89.75, 'cae', g=.7); Z(89.89, 'cae', g=.7); Z(90.03, 'cae', g=.7); Z(90.05, 'error', g=.6); Z(91.5, 'palomita', g=.8); Z(92.95, 'hoja', g=.5)

# ───────── 1:34 · este truco mantiene tu módem, no la red de la compañía
S0, E0 = 93.45, 99.1; A = B.at(S0)
TM, TN = W('tu', 96.6), W('no', 97.4)
f1_, st = fig(S0, E0 - S0, [(TM, 0, dict(c=VD))], ini=dict(DISCO, c=RJ))
pagina('s12-claro', S0, E0,
       f1_ + placa(50, 205, 470, 150, AM, s('que quede muy claro', 34, 'font-weight:600') + h('este truco', 76, 'margin-top:2px'), A, W('claro', 94.9) - .1, sale=E0 - .4)
       + placa(50, 375, 470, 130, VD, h('mantiene tu módem ✓', 44, f'color:{BL}'), A, TM - .1, sale=E0 - .4, txt=BL, pad='0 24px', son='palomita')
       + placa(50, 525, 470, 150, RJ, s('no la red de', 38, f'font-weight:600;color:{BL}') + h('la compañía', 68, f'color:{BL}'), A, TN, sale=E0 - .4, txt=BL, son='sello'),
       r"""
piso(790,560,245);const m=modem(258);scene.add(m);m.userData.prende(true);
const ce=horiz(central(120),.22,.4);P.at(ce,260,770,u(60));scene.add(ce);const x=equis(150);P.at(x,260,770,u(130));scene.add(x);
return t=>{const f=Math.min(1,P.k(t,93.45,.05));P.at(m,790,560,u(90));m.rotation.set(.34,-.38+(t-93.5)*.3,0);m.visible=t<98.75;m.scale.setScalar(Math.max(.001,L(1,1.3,E(t,93.7,.7))*(1-E(t,98.5,.3))));
 entra(ce,t,TN+.1,98.6);brota(x,t,TN+.45);x.visible=x.visible&&t<98.65}""".replace('TN', f'{TN:.2f}'))

# ───────── 1:39 · ¿a ti cuánto te dura el internet cuando se va la luz?
S0, E0 = 99.1, 102.7; A = B.at(S0)
f1_, st = fig(S0, E0 - S0, [(99.19, 0, dict(c=AZ)), (99.2, .6, dict(x=590, y=400, w=440, h=440))], ini=st)
pagina('s13-cuentame', S0, E0,
       f1_ + placa(50, 205, 520, 90, AM, h('cuéntame en comentarios', 40), A, 99.2, sale=E0 - .35, pad='0 24px')
       + placa(50, 315, 520, 330, BL, h('¿a ti cuánto', 70) + h('te dura el', 70, 'margin-top:6px') + h('internet', 70, f'margin-top:6px;color:{AZ}') + h('sin luz?', 70, f'margin-top:6px;color:{RJ}'), A, W('cuánto', 99.9) - .2, sale=E0 - .35),
       r"""
piso(810,620,220);const an=anillo(180,10,13);P.at(an,810,620,u(40));scene.add(an);const m=modem(200);P.at(m,810,630,u(80));scene.add(m);
return t=>{entra(an,t,99.5,102.35);entra(m,t,99.4,102.35);m.rotation.set(.34,(t-99)*.8,0);m.userData.prende(true);an.userData.n(Math.floor(((t-99.6)*5)%11),'#f3c11b');an.rotation.z=-(t-99.5)*.3}""")
for i in range(5):
    Z(99.8 + i * .4, 'tic', g=.5)

# ───────── 1:43 · nos vemos cuando toque revisar el inventario + Sígueme
S0, E0 = 102.7, FIN; A = B.at(S0)
f1_, st = fig(S0, E0 - S0, [(102.79, 0, dict(c=RJ)), (102.8, .6, dict(x=500, y=310, w=540, h=540))], ini=st)
pagina('s14-cierre', S0, E0,
       f1_ + SELLO(A, 102.85)
       + placa(50, 335, 430, 150, AM, s('nos vemos', 40, 'font-weight:600') + h('al revisarlo', 64, 'margin-top:2px'), A, W('revisar', 103.9) - .2)
       + placa(50, 505, 380, 130, AZ, h('Sígueme ✓', 66, f'color:{BL}'), A, 104.9, txt=BL, son='palomita'),
       r"""
piso(770,580,270);const K_=equipo();P.at(K_,765,570,u(80));K_.userData.s=.84;scene.add(K_);K_.userData.pb.userData.nivel(.6);
return t=>{entra(K_,t,103.0);K_.rotation.y=.2*Math.sin((t-103)*1.1);K_.userData.m.userData.prende(true);K_.userData.corre(t,true)}""")
Z(103.0, 'encima', g=.6)

if __name__ == '__main__':
    lista, ovs = [], []
    for pid, a, b_, html, peso in PIEZAS:
        path = f'{WORK}/{pid}.html'
        open(path, 'w').write(html)
        lista.append([path, round(b_ - a, 2), f'{OUT}/{PRE}{pid}.webm', peso])
        ovs.append({'file': f'{REL}/{PRE}{pid}.webm', 'html': f'{REL}/_html/{pid}.html', 'start': a, 'end': round(b_, 2), 'trimIn': 0, 'scale': 1, 'position': 'center'})
    json.dump(lista, open(f'{OUT}/lista.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(sorted(SFX, key=lambda e: e['t']), open(f'{OUT}/efectos.json', 'w'), indent=0)
    print(f'{len(PIEZAS)} piezas · {len(SFX)} efectos · FIN {FIN}')
