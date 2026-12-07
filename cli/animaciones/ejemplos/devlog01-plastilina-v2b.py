"""Devlog 1 · «¿cómo hago mis videos?» · PROPUESTA v2b «Plastilina 3D» (no reemplaza a devlog01-plastilina.py).
Qué sube de nivel: todo es plastilina modelada en three.js a 30 cps (plastilina_3d.py): placas gruesas con el texto en relieve,
objetos modelados en lugar de emojis (teléfono, micrófono, laptops, engranes, tijeras, palomita, cronómetro, lupa, pesa…),
resortes y squash & stretch, y las piezas viven EN la toma: la cámara está en tripié, así que caen y se paran sobre bordes
reales medidos en los clips (barra de luz y canto del monitor, tapa de la Mac, las vistas previas del modo comparar), salen
por detrás del monitor (oclusor) y tiran sombra sobre el video. Continuidad: las placas se voltean y por detrás traen el
siguiente dato; el tambor de datos sigue girando «video tras video»; las dos laptops brincan de la toma a la escena completa.
Las 2 escenas completas son sets con cámara que viaja: micrófono → palabras → tijeras que quitan silencios y errores → guion
→ línea de tiempo → logo de Arc; y la carrera Mac sola (9 min) contra Mac + Legion (2.5 min) con cronómetro.
Tiempos = timeline final de devlog/1 (154.70 s), anclados a palabras de voz/palabras.json con W().
Uso: python3 ejemplos/devlog01-plastilina-v2b.py [ids…]     (solo escribe HTML y JSON; la captura va aparte con lote.json)
     SALIDA / REL cambian la carpeta (por defecto ~/Documents/Videos/devlog/1/animaciones-v2b · devlog/1/animaciones-v2b)
Escribe overlays.json, escenas.json, lote.json y efectos.json. Prefijo de archivos: «dv2b-».
"""
import json, os, re, sys, unicodedata
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import plastilina_3d as P3
import ellog_gloss as G

VID = os.path.expanduser('~/Documents/Videos/devlog/1')
OUT = os.path.abspath(os.environ.get('SALIDA', os.path.join(VID, 'animaciones-v2b')))
REL = os.environ.get('REL', 'devlog/1/animaciones-v2b')
WORK = os.path.join(OUT, '_html'); os.makedirs(WORK, exist_ok=True)
PRE = 'dv2b-'
FIN = 154.70
PIEZAS, SFX = [], []          # (id, inicio, fin, html, pantalla_completa) · efectos de sonido
C = P3.PAS
_PAL = json.load(open(os.path.join(VID, 'voz', 'palabras.json')))['words']


def _n(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^a-z0-9ñ%]', '', ''.join(c for c in s if unicodedata.category(c) != 'Mn'))


def W(palabra, n=1, desde=0.0):
    """Inicio de la n-ésima vez que se dice `palabra` desde el segundo `desde` (video final)."""
    k = 0
    for w in _PAL:
        if w['start'] >= desde and _n(w['word']) == _n(palabra):
            k += 1
            if k == n:
                return round(w['start'], 2)
    raise KeyError(f'{palabra} n={n} desde {desde}')


def Z(t, tipo, g=None, dur=None):
    """Efecto de sonido puntual atado a un golpe de animación."""
    SFX.append({'t': round(t, 2), 'tipo': tipo, **({'g': g} if g else {}), **({'dur': dur} if dur else {})})


def pieza(pid, a, b, js, T=None, lleno=None):
    PIEZAS.append((pid, a, b, P3.pagina(js, round(b - a, 2), S0=a, T=T, lleno=lleno, lib=COMUN), bool(lleno)))


J = lambda x: json.dumps(x, ensure_ascii=False)
# colores y piezas que se repiten (JS)
COMUN = ('const K=' + J(C) + ";const TXT='#3b3340',CORAL='#e0704f',VERDE='#2f9e6a',AZUL='#3f6fe0',ROSA='#e0457b';"
         f"const chispa=(s)=>C.logo({J(G.svgpath('claude'))},s,'#e8825f',s*.3);"
         f"const arcM=(r)=>moneda({J(G.svgpath('arc'))},r);"
         f"const gato=(s)=>C.logo({J(G.svgpath('github'))},s,'#fff8ef',s*.25);")

# Bordes reales medidos en los clips (cámara en tripié; px del cuadro 1080×1920):
#  5957 (0–5.55): canto del monitor y 690 (x 10–520) · barra de luz y 605 (x 520–1080)
#  5958 (5.55–17.02): tapa de la Mac y 702 (todo el ancho); arriba queda el monitor grande (oscuro)
#  5959 (17.02–24.39): monitor y 622 (x 20–520) · barra y 590
#  5960 (24.39–32.05): columna derecha x 600–1040 (vidrio del monitor, y 400–950) · tapa de la Mac y 975 (x 650–1080)
#  5962/5963 (53.92–81.26): columna derecha x 600–1040, y 280–1000 · tapa de la Mac y 1070 (x 780–1080)
#  5964 (81.26–89.81): columna x 600–980, y 300–950
#  5965 (89.81–113.25): tope de las 4 vistas previas, línea chueca (30,548)→(935,470)
#  5967 (124.42–138.66): monitor y 575 (x<380) · barra y 495
#  5968 (138.66–154.70): monitor y 580 (x<300) · barra y 470

# ───────── 0:00 · gancho · «Todas esas animaciones las hizo Claude y tú puedes tener un video así sin saber editar»
T = dict(a=0.05, anim=W('animaciones'), claude=W('cloud'), sin=W('sin'), editar=W('editar'), x=4.98)
pieza('a1-gancho', 0.0, 5.5, r"""
C.pared();C.repisa(690,0,540);C.repisa(605,520,1080);C.tapa(0,690,522,1920);C.tapa(522,606,1080,1920);C.barra(800,640,26);
const p1=C.placa({lineas:[{t:'Todo esto lo animó',s:58},{t:'Claude',s:132,c:CORAL}],w:600});scene.add(p1);
const ch=chispa(120);scene.add(ch);
const en=engrane(84,K.morado);scene.add(en);
const p2=C.placa({lineas:[{t:'sin editar',s:62}],c:K.limon,al:'center',w:370});scene.add(p2);
const tj=tijeras(140);scene.add(tj);
return t=>{
 C.cae(p1,t,T.a,700);C.golpe(p1,t,T.claude+.38,.1);C.vive(p1,t,1,.6);C.hunde(p1,t,T.x);C.posa(p1,320,690,.6,[.06,.1,-.012]);
 C.cae(ch,t,T.claude,560);C.vive(ch,t,2);C.hunde(ch,t,T.x-.05,700);C.posa(ch,520,690-p1.userData.h+14,1.4,[0,0,.2+C.sp(t,T.claude+.4,1.2,.5)*.5]);
 // el engrane cae sobre la barra, gira con la frase y se va rodando cuando llega «sin editar»
 const rd=C.eio(C.k(t,T.sin-.25,.6))*330;C.cae(en,t,T.anim,640);if(t>T.sin+.35)en.userData.vis=false;
 C.posa(en,880+rd,605,1,[.1,-.25,-(t-T.anim)*1.5-rd/84]);
 C.cae(p2,t,T.sin+.1,640);C.vive(p2,t,3,.6);C.hunde(p2,t,T.x+.08);C.posa(p2,845,605,.6,[.06,-.12,.015]);
 C.brota(tj,t,T.editar-.15);tj.userData.abre(.32+.3*Math.max(0,Math.sin((t-T.editar)*16))*C.k(t,T.editar,.1)*(1-C.k(t,T.editar+.75,.1)));
 C.vive(tj,t,4);C.hunde(tj,t,T.x+.08,640);C.pon(tj,1000,462,1.6,[0,0,-.9]);
}""", T)
Z(T['a'] + .4, 'cae'); Z(T['claude'] + .4, 'pop'); Z(T['sin'] + .5, 'cae')

# ───────── 0:05 · «si ya usas Claude Code, es completamente gratis: clonas mi repo, le dices que lea el README y le pides un video»
T = dict(a=5.95, usas=W('usas'), gratis=W('gratis'), clonas=W('clonas'), dices=W('dices'), pides=W('pides'), x=16.3)
pieza('a2-repo', 5.6, 16.95, r"""
C.pared();C.repisa(702);C.tapa(0,703,1080,1920);
const p1=C.placa({lineas:[{t:'¿Ya usas',s:60},{t:'Claude Code?',s:86,c:CORAL}],atras:[{t:'es 100%',s:56},{t:'gratis',s:132,c:VERDE}],c2:K.menta,al:'center',w:600});scene.add(p1);
const ch=chispa(104);scene.add(ch);
const vn=ventana(980,400,'terminal',[]);scene.add(vn);
const L=[[['$ ',AZUL],['git clone ',TXT],['Arzival/videoAssembler',ROSA]],[['› ',AZUL],['lee el README',TXT]],[['› ',AZUL],['créame un video',TXT]]]
 .map((seg,i)=>{const p=C.placa({lineas:[{seg,s:40,f:'N'}],c:[K.cielo,K.limon,K.rosa][i],d:30,r:30,pad:22});scene.add(p);return p});
const TL=[T.clonas,T.dices,T.pides];
return t=>{
 C.sube(p1,t,T.a,480);const v=C.voltea(p1,t,T.gratis-.25);C.vive(p1,t,1,.5);C.hunde(p1,t,T.clonas-1.05);C.posa(p1,400,702,.6,[-.08,.12,-.01]);
 C.brota(ch,t,T.usas+.3);if(t>T.gratis-.3)C.vuela(ch,t,T.gratis-.3,300,700,.45);C.vive(ch,t,2);C.posa(ch,790,702,1.2,[0,0,.3+t*.5]);
 C.sube(vn,t,T.clonas-.4,560);C.vive(vn,t,3,.3);C.hunde(vn,t,T.x,560);C.posa(vn,540,702,.4,[-.05,0,0]);
 L.forEach((p,i)=>{C.pega(p,t,TL[i]-.12,200,-300);C.hunde(p,t,T.x,560);C.pon(p,540-490+40+p.userData.w/2,702-400+150+i*88,1.1,[-.05,0,(i-1)*.012])});
}""", T)
Z(T['a'] + .45, 'cae'); Z(T['gratis'] + .25, 'palomita', .7)
Z(T['clonas'] + .12, 'teclas', dur=.5)

# ───────── 0:17 · «Me han preguntado cómo es que hago mis videos y sí, uso Claude Code, pero ojo…»
T = dict(a=17.18, si=W('si', 1, 19), uso=W('uso'), pero=W('pero', 1, 20), ojo=W('ojo'), x=23.72)
pieza('a3-pregunta', 17.1, 24.3, r"""
C.pared();C.repisa(622,0,540);C.repisa(590,520,1080);C.tapa(0,623,522,1920);C.tapa(522,591,1080,1920);C.barra(800,620,24);
const p1=C.placa({lineas:[{t:'me preguntan',s:32,f:'N',c:'#8a7f8d'},{t:'¿Cómo haces',s:68},{t:'tus videos?',s:68}],atras:[{t:'pero',s:60},{t:'ojo…',s:136,c:ROSA}],c2:K.limon,w:500,al:'center'});scene.add(p1);
const p2=C.placa({lineas:[{t:'Sí, uso',s:50,c:VERDE},{t:'Claude Code',s:68}],c:K.menta,w:450,al:'center'});scene.add(p2);
const pal=palomita(120);scene.add(pal);const oj=ojos(48);scene.add(oj);
return t=>{
 C.cae(p1,t,T.a,700);C.voltea(p1,t,T.pero-.1);C.vive(p1,t,1,.5);C.hunde(p1,t,T.x);C.posa(p1,275,622,.6,[-.08,.14,-.012]);
 C.sube(p2,t,T.si-.15,460);C.golpe(p2,t,T.uso+.45,.14);C.vive(p2,t,2,.5);C.hunde(p2,t,T.x+.1);C.posa(p2,805,590,.6,[-.08,-.14,.012]);
 C.cae(pal,t,T.uso+.05,520);C.vive(pal,t,3);C.hunde(pal,t,T.x+.1,640);C.posa(pal,940,590-p2.userData.h+10,1.4,[0,-.2,.1]);
 C.brota(oj,t,T.ojo);oj.userData.mira(Math.sin((t-T.ojo)*3.2),-.5-.3*Math.cos((t-T.ojo)*1.7));const bl=((t-T.ojo)%1.9)>1.78?.12:1;C.esc(oj,1,bl);
 C.hunde(oj,t,T.x,680);C.posa(oj,120,622-p1.userData.h+10,1.2,[0,0,-.08]);
}""", T)
Z(T['a'] + .4, 'cae'); Z(T['uso'] + .45, 'palomita', .7); Z(T['ojo'], 'blip', .6)

# ───────── 0:24 · «Yo solo grabo mis tomas con el teléfono y también mi voz… le digo qué video quiero, reviso y apruebo»
T = dict(yo=24.62, grabo=W('grabo'), tel=W('telefono'), voz=W('voz'), digo=W('digo'), reviso=W('reviso'), apruebo=W('apruebo'), x=30.98)
pieza('a4-mio', 24.5, 31.5, r"""
C.pared(-.5,.3);C.repisa(975,650,1080);C.tapa(640,976,1080,1920);
const S=[['Yo solo…',K.rosa,56,T.yo],['grabo mis tomas',K.blanco,42,T.grabo],['grabo mi voz',K.lila,42,T.voz-.2],['le digo qué video',K.cielo,42,T.digo],['reviso y apruebo',K.menta,42,T.reviso]]
 .map(([t,c,s,t0],i)=>{const p=C.placa({lineas:[{t,s}],c,d:i?34:48,r:34,pad:i?24:30});scene.add(p);return [p,t0]});
const tf=telefono(150);scene.add(tf);const mi=micro(165);scene.add(mi);const pal=palomita(84);scene.add(pal);
return t=>{
 S.forEach(([p,t0],i)=>{C.pega(p,t,t0,260,-200);C.vive(p,t,i,.35);C.vuela(p,t,T.x+i*.05,640,60,.45);C.pon(p,600+p.userData.w/2+(i?26:0),i?410+i*84:392,.5,[0,-.1,(i%2?-.02:.02)])});
 C.cae(tf,t,T.tel-.25,700);tf.userData.rec.visible=Math.floor((t-T.tel)*2.2)%2==0;C.vive(tf,t,6);C.hunde(tf,t,T.x,420);C.posa(tf,745,975,.8,[-.1,.35,-.06]);
 C.cae(mi,t,T.voz-.3,720);C.vive(mi,t,7);C.hunde(mi,t,T.x+.06,420);C.posa(mi,930,975,.8,[-.05,-.2,.04]);
 C.brota(pal,t,T.apruebo);C.vuela(pal,t,T.x+.2,640,60,.45);C.pon(pal,1030,700,1.6,[0,-.2,.08]);
}""", T)
Z(T['tel'] + .15, 'cae'); Z(T['voz'] + .1, 'cae')
Z(T['apruebo'] + .1, 'palomita', .7)


# ───────── 0:31 · ESCENA · set con cámara que viaja: micrófono → palabras con su tiempo → tijeras que quitan silencios y errores → guion → línea de tiempo → logo de Arc
T = dict(prim=W('primero'), texto=W('texto', 1, 31), compu=W('computadora'), q=W('quita'), sil=W('silencios'), err=W('errores'), cometi=W('cometi'), d=W('despues', 1, 42),
         escribe=W('escribe'), guion=W('guion'), anim=W('animacion', 1, 45), cada=W('cada', 1, 46), pal2=W('palabra', 3, 31), logo=W('logo'), ark=W('ark'),
         pal=[[f'[{W(p, n, 31):05.2f}] ', p, W(p, n, 31)] for p, n in (('palabra', 1), ('por', 1), ('palabra', 2))])
pieza('e1-voz', 31.55, 51.95, r"""
C.set('#bfdcff',-10,62);const X2=26,X3=52,PXU=C.PX;
// ── 1 · tu voz a texto
const t1=letrero({lineas:[{t:'Tu voz',s:150},{t:'a texto',s:150,c:AZUL}],al:'center',d:90,pad:50},15.3,1,2.6);scene.add(t1);
const mic=micro(800);scene.add(mic);
const ON=[0,1,2].map(()=>{const m=C.sombra(new THREE.Mesh(new THREE.TorusGeometry(u(150),u(17),10,28,Math.PI/2),C.barro(K.morado)));m.rotation.z=-Math.PI/4;const g=C.grupo();g.add(m);g.userData.alto=0;scene.add(g);return g});
const hoja=letrero({lineas:[{t:' ',s:40}],w:560,h:700,d:50},8.6,1,2.2);scene.add(hoja);
const CH=T.pal.map(([lab,w,t0],i)=>{const p=C.placa({lineas:[{seg:[[lab,AZUL],[w,TXT]],s:60,f:'N'}],c:[K.limon,K.rosa,K.menta][i],d:36,r:30,pad:24});scene.add(p);return [p,t0,11.0-i*2.0]});
const lap=laptop(520,'#d9d4dc','#9fd3ff');scene.add(lap);
const tag=C.placa({lineas:[{t:'en mi propia',s:54},{t:'compu',s:92,c:AZUL}],c:K.limon,al:'center'});scene.add(tag);
// ── 2 · quita silencios y errores
const t2=letrero({lineas:[{t:'Quita silencios',s:112},{t:'y errores',s:112,c:K.rojo}],al:'center',d:90,pad:50},15.4,.88,3);scene.add(t2);
const mesa=C.grupo();{const m=C.caja(1070,44,290,K.blanco,20);m.position.y=6.6;mesa.add(m);for(const s of[-1,1]){const k=C.cil(22,6.4*PXU,'#b9a9b5');k.position.set(s*4.7,3.2,0);mesa.add(k)}}mesa.position.x=X2;scene.add(mesa);
const SEG=[['v',1.8],['s',.9],['v',1.45],['e',1.15],['v',1.35],['s',.8],['e',1.1],['v',1.45]],TOT=SEG.reduce((a,s)=>a+s[1]+.1,0)-.1;let xx=-TOT/2;
const CORTE={1:T.sil+.15,5:T.sil+.8,3:T.err,6:T.err+.55};
const B=SEG.map(([k,w],i)=>{const g=C.grupo(),W_=w*PXU;if(k==='v'){g.add(C.caja(W_,170,150,K.lila));const n=Math.floor(w*3.2);for(let j=0;j<n;j++){const b=C.capsula(9,24+90*C.h(i*7+j),K.morado);b.position.set(u((j-(n-1)/2)*W_*.8/n),0,u(80));g.add(b)}}
 else if(k==='s'){g.add(C.caja(W_,34,150,'#b9a9b5'))}else{g.add(C.caja(W_,170,150,K.rojo));const x=tache(86,'#fff8ef');x.position.z=u(82);g.add(x)}
 scene.add(g);const o={g,w:w+.1,x0:xx+w/2,k,tc:CORTE[i]};xx+=w+.1;return o});
const tj=tijeras(380);tj.userData.alto=0;tj.userData.cy=0;scene.add(tj);
const xs=i=>X2+B[i].x0,KF=[[T.q-.3,xs(1),23],[T.q+.25,xs(1),11.8]];for(const i of[1,5,3,6]){const tc=CORTE[i];KF.push([tc-.1,xs(i),10.2],[tc+.22,xs(i),11.6])}KF.push([T.err+1.5,xs(6)+2,24]);
const tag2=C.placa({lineas:[{t:'los que cometí al grabar',s:46}],c:K.limon,al:'center',d:44});scene.add(tag2);
// ── 3 · escribe el guion
const t3=letrero({lineas:[{t:'Escribe',s:140},{t:'el guion',s:140,c:ROSA}],al:'center',d:90,pad:50},15.3,1,2.6);scene.add(t3);
const hoja3=letrero({lineas:[{t:' ',s:40}],w:760,h:450,d:50},10.2,1,3);scene.add(hoja3);
const GL=[[[['"plantilla"',ROSA],[': "logo",',TXT]],T.guion+.2],[[['"logo"',ROSA],[': ',TXT],['"arc"',AZUL],[',',TXT]],T.anim+.1],[[['"entra"',ROSA],[': {"palabra": ',TXT],['"Arc"',AZUL],['}',TXT]],T.cada+.1]]
 .map(([seg,t0],i)=>{const p=C.placa({lineas:[{seg,s:40,f:'N'}],c:[K.cielo,K.limon,K.rosa][i],d:34,r:28,pad:22});scene.add(p);return [p,t0,11.75-i*1.45]});
const riel=C.capsula(13,9.6*PXU,'#5b5160');riel.rotation.z=Math.PI/2;riel.position.set(X3,5,1.2);scene.add(riel);
const PG=[-3.3,-1.1,1.1,3.3],R0=T.cada+.3,RD=T.pal2+.35-R0;
PG.forEach(x=>{const b=C.bola(24,K.naranja);b.position.set(X3+x,5,1.2);scene.add(b)});
const cab=C.bola(42,K.rojo);scene.add(cab);
const CD=PG.map((x,i)=>{const b=tableta(120,[K.limon,K.rosa,K.menta,K.lila][i]);scene.add(b);return [b,x,R0+(x+4.7)/9.4*RD]});
const arc=arcM(150);scene.add(arc);const chs=chispa(330);scene.add(chs);
return t=>{
 const cx=26*C.eio(C.k(t,T.q-.5,1.0))+26*C.eio(C.k(t,T.d-.55,1.0)),dr=.9*Math.sin((t-31.5)*.42),f=C.eio(C.k(t,T.logo,.7));
 C.camara(cx+dr,10.9-f,46-1.2*Math.sin((t-31.5)*.3)**2-4*f,cx-dr*.15,7.1-1.9*f,0);
 // 1
 C.cae(t1,t,T.prim-.1,900);C.pon3(t1,0,0,-4,[0,.04,0]);
 C.cae(mic,t,T.prim+.15,900);C.golpe(mic,t,T.compu+.38,.1);const mv=C.k(t,T.texto-.4,.3)*(1-C.k(t,T.compu-.6,.3));C.pon3(mic,-3.3,0,0,[0,.3,.02*Math.sin(t*9)*mv]);
 ON.forEach((g,i)=>{const p=(((t-T.texto+.5)*1.3-i/3)%1+1)%1,on=t>T.texto-.5+i/3/1.3&&t<T.compu-.4;g.userData.vis=on;const s=(.5+1.3*p)*Math.sin(Math.min(1,(1-p)*4)*Math.PI/2);g.userData.sq=[s,s];C.pon3(g,-2.6+p*2.6,5.9,.6,[0,0,0],1,true)});
 C.cae(hoja,t,T.texto-.35,900);C.pon3(hoja,3.3,0,0,[0,-.12,0]);
 CH.forEach(([p,t0,Y],i)=>{const q=C.eo(C.k(t,t0-.3,.42)),s=.25+.75*C.sp(t,t0-.3,3,.45);p.userData.vis=t>=t0-.3;p.userData.sq=[s,s*(1+.25*Math.sin(q*Math.PI))];C.vive(p,t,i,.4);
  C.pon3(p,C.mix(-2.4,3.2,q),C.mix(6.2,Y,q)+1.6*Math.sin(q*Math.PI),C.mix(.6,.62,q),[0,-.12,(i-1)*.02+(1-q)*.8],1,true)});
 C.cae(lap,t,T.compu-.75,900);abre(lap,C.sp(t,T.compu-.3,2.4,.5));C.pon3(lap,-.4,0,9,[0,.3,0]);
 C.cae(tag,t,T.compu,620);C.vive(tag,t,5,.5);C.pon3(tag,-3.3,8.35,.4,[0,.25,-.03]);
 // 2
 C.cae(t2,t,T.q-.1,900);C.pon3(t2,X2,0,-4,[0,.03,0]);
 const sj=B.map(b=>b.tc?C.sp(t,b.tc+.25,2.4,.55):0),tot=B.reduce((a,b,i)=>a+b.w*sj[i],0);
 B.forEach((b,i)=>{let sh=0;for(let j=0;j<i;j++)sh+=B[j].w*sj[j];const X=X2+b.x0-sh+tot/2,h=(b.k==='s'?34:170)/PXU;
  if(b.tc&&t>=b.tc){const p=C.k(t,b.tc,.75),Y0=6.85+h/2,v=t-b.tc-.75;C.pon3(b.g,X2+b.x0+(i%2?.9:-.9)*p,Y0+4*p-(Y0+4-.85)*p*p+(v>0?.5*Math.abs(Math.sin(v*9))*Math.exp(-5*v):0),7.2*p+(i%3)*.5*p,[p*Math.PI*1.5,0,p*(i%2?.6:-.6)],1,true)}
  else C.pon3(b.g,X,6.85,0)});
 let ki=0;while(ki<KF.length-2&&t>KF[ki+1][0])ki++;const [ka,kx,ky]=KF[ki],[kb,kx2,ky2]=KF[ki+1],kp=C.eio(C.k(t,ka,kb-ka));
 let cl=0;for(const i of[1,5,3,6])cl+=Math.exp(-(((t-CORTE[i])/.08)**2));tj.userData.abre(.5*(1-Math.min(1,cl)));C.pon3(tj,C.mix(kx,kx2,kp),C.mix(ky,ky2,kp),.3,[0,0,-Math.PI/2],1,true);
 C.cae(tag2,t,T.cometi+.3,620);C.vive(tag2,t,6,.4);C.pon3(tag2,X2,8.76,.2,[0,0,.012]);
 // 3
 C.cae(t3,t,T.escribe-.25,900);C.pon3(t3,X3,0,-4,[0,-.03,0]);
 C.cae(hoja3,t,T.guion-.3,900);C.pon3(hoja3,X3,0,0,[0,0,0]);
 GL.forEach(([p,t0,Y],i)=>{const q=C.eo(C.k(t,t0-.28,.4)),s=C.sp(t,t0-.28,3,.5);p.userData.vis=t>=t0-.28;p.userData.sq=[.4+.6*s,.4+.6*s];
  C.pon3(p,C.mix(X3+(i%2?-9:9),X3-4.1+.3+u(p.userData.w)/2,q),C.mix(Y+3,Y,q),C.mix(5,.5,q),[0,0,(1-q)*(i%2?.7:-.7)+(i-1)*.01],1,true)});
 const hp=C.k(t,R0,RD);C.brota(cab,t,T.cada-.1);C.pon3(cab,X3-4.7+9.4*hp,5+u(46),1.9,[0,0,-hp*20],1,true);
 CD.forEach(([b,x,tp],i)=>{C.brota(b,t,tp);C.vive(b,t,i,.6);C.pon3(b,X3+x,5.35,1.2,[0,(i-1.5)*-.08,0])});
 C.brota(chs,t,T.escribe+.1);C.vive(chs,t,9);C.pon3(chs,X3-3.4,0,8.5,[0,.3,(t-T.escribe)*.5]);
 const ap=C.k(t,T.logo+.08,.48);arc.userData.vis=t>=T.logo;const as=C.sp(t,T.logo,3,.5);arc.userData.sq=[as,as];C.golpe(arc,t,T.logo+.56,.3);
 C.pon3(arc,X3,C.mix(10.3,0,ap*ap)+3.2*Math.sin(ap*Math.PI),C.mix(.8,7,ap),[-.12,ap*Math.PI*4,0]);
}""", T, lleno=dict(entra=(540, 1300), sale=(540, 1420)))
PAL = T['pal']
Z(T['prim'] + .5, 'cae'); Z(PAL[0][2], 'pop'); Z(PAL[2][2], 'pop')
Z(T['sil'] + .15, 'clic'); Z(T['err'], 'clic')
Z(T['guion'] + .32, 'encima', .8); Z(T['logo'] + .56, 'moneda')

# ───────── 0:53 · el logo de Arc de plastilina cae en la palma abierta «cuando yo digo ARC» (IMG_5961) y la mano lo avienta al irse
T_ARC = W('ark', 2)
S_ARC = round(T_ARC - .35, 2)
CAMINO = [(S_ARC, 800, 1350), (53.05, 800, 1350), (53.20, 800, 1360), (53.65, 800, 1370), (53.78, 850, 1420), (53.90, 950, 1500)]   # centro de la palma, medido en los cuadros
pieza('m-arc', S_ARC, 53.90, r"""
const arc=arcM(118);scene.add(arc);const K2=""" + json.dumps(CAMINO) + r""";
const som=new THREE.Mesh(new THREE.CircleGeometry(u(120),40),new THREE.ShadowMaterial({opacity:.45}));som.receiveShadow=true;som.rotation.x=-.75;scene.add(som);
const pos=t=>{let i=0;while(i<K2.length-2&&t>K2[i+1][0])i++;const [a,x0,y0]=K2[i],[b,x1,y1]=K2[i+1];const p=Math.min(1,Math.max(0,(t-a)/(b-a)));return [x0+(x1-x0)*p,y0+(y1-y0)*p]};
return t=>{const [x,y]=pos(t);C.cae(arc,t,T.c,520,.3);const gi=(1-C.k(t,T.c,.3))*5;C.vuela(arc,t,T.s,260,620,.3);
 C.pon(arc,x,y-38,2.4,[-.75+gi,.12*Math.sin(t*9)*Math.exp(-(t-T.c-.3)*5),-.1]);C.at(som,x,y+26,1.2);som.visible=t<T.s+.1}""", dict(c=round(T_ARC - .22, 2), s=53.6))
Z(T_ARC + .08, 'moneda')

# ───────── 0:56 · «Claude no escribe código nuevo en cada video, solo va cambiando los datos… por eso le puedo pedir video tras video»
T = dict(codigo=W('codigo'), nuevo=W('nuevo'), solo=W('solo', 1, 58), datos=W('datos'), pantalla=W('pantalla'), por=W('por', 1, 62), tras=W('tras'), x=64.25)
pieza('a5-datos', 56.4, 64.8, r"""
C.pared(-.5,.3);
const p1=C.placa({lineas:[{t:'código nuevo',s:62}],c:K.rosa,al:'center',w:430});scene.add(p1);
const tg=C.grupo();{const k=C.capsula(7,400,K.rojo);k.rotation.z=Math.PI/2;tg.add(k)}tg.userData.alto=14;scene.add(tg);
const et=C.placa({lineas:[{seg:[['"titulo"',ROSA],[':',TXT]],s:46,f:'N'}],d:34,r:30,pad:24});scene.add(et);
const tb=tambor(430,112,['Arc se apaga','PHP2Shell','RAG'].map(t=>[{t,s:54,c:AZUL}]));scene.add(tb);
const p3=C.placa({lineas:[{t:'solo cambian',s:44},{t:'los datos',s:66,c:VERDE}],c:K.menta,al:'center',w:430});scene.add(p3);
return t=>{
 C.pega(p1,t,T.codigo-.15);C.golpe(p1,t,T.nuevo+.3,.1);C.vive(p1,t,1,.35);C.vuela(p1,t,T.x,640,80,.45);C.pon(p1,820,390,.5,[0,-.1,-.02]);
 const g=C.sp(t,T.nuevo+.12,3,.5);tg.userData.vis=t>T.nuevo+.12;tg.userData.sq=[Math.max(.01,g),1];C.vuela(tg,t,T.x,640,80,.45);C.pon(tg,820-200*(1-g),392,1.6,[0,-.1,-.1]);
 C.pega(et,t,T.solo-.05,220,-160);C.vive(et,t,2,.35);C.vuela(et,t,T.x+.06,640,40,.45);C.pon(et,720,545,.5,[0,-.1,.02]);
 const ang=-(2*Math.PI/3)*(C.sp(t,T.datos+.1,2.3,.5)+C.sp(t,T.pantalla-.1,2.3,.5)+3*C.eio(C.k(t,T.por+.1,T.tras+.45-T.por)));
 C.pega(tb,t,T.solo+.2,220,-120);C.vuela(tb,t,T.x+.12,640,0,.45);C.pon(tb,820,668,.8,[ang+.04,-.1,0]);
 C.pega(p3,t,T.datos+.15,200,60);C.vive(p3,t,3,.35);C.vuela(p3,t,T.x+.18,640,-40,.45);C.pon(p3,820,850,.5,[0,-.1,.015]);
}""", T)
Z(T['codigo'] + .1, 'encima'); Z(T['nuevo'] + .2, 'marca'); Z(T['datos'] + .2, 'clunk', .6)

# ───────── 1:05 · «cada animación es una página web y un navegador escondido graba cada video con transparencia»
T = dict(anim=W('animacion', 1, 64), pagina=W('pagina'), graba=W('graba'), transp=W('transparencia'), x=71.0)
pieza('a6-web', 64.9, 71.55, r"""
C.pared(-.5,.3);
const vn=ventana(440,280,'escena.html',[{t:'Arc se apaga',s:54,m:8}],{al:'center'});scene.add(vn);
const p2=C.placa({lineas:[{t:'= una página web',s:44}],c:K.limon,al:'center',pad:26,d:44});scene.add(p2);
const cm=camara(112);scene.add(cm);
const mc=marco(440,250,36,K.lila);scene.add(mc);
const p3=C.placa({lineas:[{t:'.webm',s:60},{t:'con transparencia',s:36,f:'N'}],c:K.lila,al:'center',d:44,pad:24});scene.add(p3);
return t=>{
 C.pega(vn,t,T.anim+.1);C.vive(vn,t,1,.35);C.vuela(vn,t,T.x,640,80,.45);C.pon(vn,820,400,.5,[0,-.1,-.015]);
 C.pega(p2,t,T.pagina,220,-140);C.vive(p2,t,2,.35);C.vuela(p2,t,T.x+.06,640,40,.45);C.pon(p2,820,592,.9,[0,-.1,.02]);
 C.cae(cm,t,T.graba-.3,420);cm.userData.rec.visible=Math.floor((t-T.graba)*2.4)%2==0;C.vive(cm,t,3);C.vuela(cm,t,T.x-.04,640,120,.45);C.posa(cm,985,400-140+8,1.6,[.25,-.5,.12]);
 C.pega(mc,t,T.transp-.35,200,80);C.vive(mc,t,4,.35);C.vuela(mc,t,T.x+.12,640,0,.45);C.pon(mc,820,775,.5,[0,-.1,.01]);
 C.pega(p3,t,T.transp,200,120);C.vive(p3,t,5,.35);C.vuela(p3,t,T.x+.18,640,-40,.45);C.pon(p3,820,935,.9,[0,-.1,-.015]);
}""", T)
Z(T['anim'] + .34, 'encima'); Z(T['graba'] + .45, 'obturador', .6)

# ───────── 1:12 · «Al principio estaba ocupando HyperFrames, pero tomé esa idea base y terminé construyendo este motor de animaciones»
T = dict(hyper=W('hyperframes'), idea=W('idea'), constr=W('construyendo'), motor=W('motor'), x=80.6)
pieza('a7-motor', 72.6, 81.2, r"""
C.pared(-.5,.3);
const p1=C.placa({lineas:[{t:'al principio',s:32,f:'N',c:'#8a7f8d'},{t:'HyperFrames',s:62}],w:430,al:'center'});scene.add(p1);
const fc=foco(150);scene.add(fc);
const p2=C.placa({lineas:[{t:'la idea base',s:52}],c:K.limon,al:'center',w:400,d:48});scene.add(p2);
const E=[[engrane(92,K.morado,9),730,768,9,1],[engrane(64,K.naranja,6),852,830,6,-1],[engrane(52,K.verde,5),935,772,5,1]];E.forEach(e=>scene.add(e[0]));
const p3=C.placa({lineas:[{t:'mi motor de',s:40},{t:'animaciones',s:58,c:ROSA}],al:'center',w:430});scene.add(p3);
return t=>{
 C.pega(p1,t,T.hyper-.25);C.vive(p1,t,1,.35);C.vuela(p1,t,T.x,640,80,.45);C.pon(p1,820,385,.5,[0,-.1,-.015]);
 C.brota(fc,t,T.idea-.05);fc.userData.b.material.emissiveIntensity=1.1*C.k(t,T.idea+.2,.08);C.vive(fc,t,2);C.vuela(fc,t,T.x+.04,640,80,.45);C.pon(fc,1000,290,1.6,[0,0,.25]);
 C.pega(p2,t,T.idea+.15,220,-140);C.vive(p2,t,3,.35);C.vuela(p2,t,T.x+.08,640,40,.45);C.pon(p2,820,566,.5,[0,-.1,.02]);
 const w=Math.max(0,t-T.constr-.7)*1.5;
 E.forEach(([e,x,y,n,s],i)=>{C.pega(e,t,T.constr-.1+i*.24,260,-100-i*60);C.vuela(e,t,T.x+.1+i*.05,640,0,.45);C.pon(e,x,y,.9,[0,-.1,s*w*9/n+i*.3])});
 C.pega(p3,t,T.motor-.1,200,100);C.vive(p3,t,5,.35);C.vuela(p3,t,T.x+.2,640,-40,.45);C.pon(p3,820,962,.5,[0,-.1,-.015]);
}""", T)
Z(T['idea'] + .2, 'blip', .7); Z(T['constr'] + .14, 'clunk', .6); Z(T['motor'] + .14, 'encima')

# ───────── 1:23 · «antes de renderizarlo lo veo en vivo en el editor; con el modo de comparar puedo ver hasta 4 videos a la vez»
T = dict(veo=W('veo'), vivo=W('vivo'), comparar=W('comparar'), hasta=W('hasta', 1, 86), cuatro=W('4'), x=89.2)
pieza('a8-vivo', 82.8, 89.75, r"""
C.pared(-.5,.3);
const p1=C.placa({lineas:[{t:'lo veo',s:42},{t:'en vivo',s:90,c:ROSA}],w:390,al:'center'});scene.add(p1);
const rc=C.bola(26,K.rojo,{emissive:'#ff3b3b',emissiveIntensity:.7});scene.add(rc);
const fl=flecha(190,K.naranja);scene.add(fl);
const p2=C.placa({lineas:[{t:'modo comparar',s:48}],c:K.cielo,al:'center',w:390,d:48});scene.add(p2);
const TB=[K.limon,K.cielo,K.rosa,K.menta].map(c=>{const b=tableta(76,c);scene.add(b);return b});
const p3=C.placa({lineas:[{t:'4 videos a la vez',s:44}],al:'center',w:400,d:48});scene.add(p3);
return t=>{
 C.pega(p1,t,T.veo);C.vive(p1,t,1,.35);C.vuela(p1,t,T.x,640,80,.45);C.pon(p1,790,400,.5,[0,-.1,-.015]);
 C.brota(rc,t,T.vivo);const pu=1+.16*Math.sin((t-T.vivo)*7);C.esc(rc,pu);C.vuela(rc,t,T.x,640,80,.45);C.pon(rc,628,318,1.5);
 C.brota(fl,t,T.vivo+.25);C.vuela(fl,t,T.comparar-.5,-700,0,.4);C.pon(fl,565+14*Math.sin((t-T.vivo)*6),600,1.2,[0,.3,Math.PI]);
 C.pega(p2,t,T.comparar-.3,220,-140);C.vive(p2,t,2,.35);C.vuela(p2,t,T.x+.06,640,40,.45);C.pon(p2,790,612,.5,[0,-.1,.02]);
 TB.forEach((b,i)=>{C.brota(b,t,i<3?T.hasta+i*.2:T.cuatro);C.vive(b,t,i+3);C.vuela(b,t,T.x+.1+i*.03,640,0,.45);C.pon(b,640+i*100,770,.8,[0,-.15+i*.04,(i-1.5)*.03])});
 C.pega(p3,t,T.cuatro+.3,200,100);C.vive(p3,t,8,.35);C.vuela(p3,t,T.x+.2,640,-40,.45);C.pon(p3,790,925,.5,[0,-.1,-.015]);
}""", T)
Z(T['veo'] + .24, 'encima'); Z(T['cuatro'], 'pop')

# ───────── 1:30 · «El Log lleva unas 140 animaciones; desde que grabo el audio hasta la parte final tarda unos 45 minutos»
# (modo comparar a todo lo ancho: las piezas se paran sobre el tope de las 4 vistas previas, que está chueco)
T = dict(lleva=W('lleva'), n140=W('140'), grabar=W('grabar', 1, 95), tarda=W('tarda'), n45=W('45'), x=101.4)
LY = "const LY=x=>548-.0862*(x-30),RZ=.086;"
pieza('a9-numeros', 90.0, 101.95, LY + r"""
C.pared(-.6,.25);C.repisa(509,0,1080,.5,RZ);
const L1=n=>[{t:'El Log lleva',s:38,f:'N'},{t:'~'+n,s:128,c:K.rojo},{t:'animaciones',s:42,f:'N'}];
const p1=C.placa({lineas:L1(140),w:400,al:'center'});p1.userData.pinta(L1(0));scene.add(p1);
const mi=micro(230);scene.add(mi);const cr=cronometro(84);scene.add(cr);
const p2=C.placa({lineas:[{t:'del audio al video',s:32,f:'N'},{t:'~45 min',s:90,c:AZUL}],al:'center',w:400});scene.add(p2);
return t=>{
 p1.userData.pinta(L1(Math.round(140*C.eo(C.k(t,T.n140-.3,.95)))));
 C.cae(p1,t,T.lleva+.1,560);C.golpe(p1,t,T.n140+.65,.12);C.vive(p1,t,1,.4);C.vuela(p1,t,T.x,0,760,.45);C.posa(p1,225,LY(225),.6,[-.06,.1,RZ]);
 C.cae(mi,t,T.grabar-.2,560);C.vive(mi,t,2);C.vuela(mi,t,T.n45-.75,0,760,.4);C.posa(mi,610,LY(610),.8,[-.05,.2,RZ]);
 C.cae(cr,t,T.tarda-.35,560);cr.userData.aguja.rotation.z=-2*Math.PI*.75*C.eio(C.k(t,T.tarda+.2,T.n45-T.tarda-.1));
 C.vive(cr,t,3);C.vuela(cr,t,T.x+.1,0,760,.45);C.posa(cr,962,LY(962),.8,[-.05,-.25,RZ]);
 C.cae(p2,t,T.n45-.38,560);C.vive(p2,t,4,.4);C.vuela(p2,t,T.x+.05,0,760,.45);C.posa(p2,648,LY(648),.6,[-.06,-.06,RZ]);
}""", T)
Z(T['n140'] - .2, 'sube', .6, .8); Z(T['tarda'] + .05, 'cae', .8)
Z(T['n45'], 'cae')

# ───────── 1:44 · «ocupo las dos computadoras: lo que estamos viendo aquí es la Mac… y la Legion que forma parte de mi homelab»
T = dict(dos=W('dos', 1, 104), viendo=W('viendo'), mac=W('mac', 1, 105), legion=W('legion'), home=W('forma'), x=112.2)
pieza('a10-compus', 103.9, 112.72, LY + r"""
C.pared(-.6,.25);C.repisa(509,0,1080,.5,RZ);
const mac=laptop(300,'#d9d4dc','#9fd3ff');scene.add(mac);const leg=laptop(300,'#4a4350','#9b6bff','#2a2530');scene.add(leg);
const tm=C.placa({lineas:[{t:'Mac',s:66}],c:K.cielo,d:44,pad:26,al:'center'});scene.add(tm);
const tl=C.placa({lineas:[{t:'Legion',s:66}],c:K.lila,d:44,pad:26,al:'center'});scene.add(tl);
const th=C.placa({lineas:[{t:'mi homelab',s:36,f:'N'}],c:K.limon,d:34,pad:20,r:30,al:'center'});scene.add(th);
const fl=flecha(170,K.naranja);scene.add(fl);
return t=>{
 const sal=(o,d=0)=>C.vuela(o,t,T.x+d,0,820,.45);
 abre(mac,C.sp(t,T.mac-.25,2.4,.5)*(1-C.k(t,T.x-.12,.14)));C.cae(mac,t,T.dos-.15,560);C.vive(mac,t,1,.5);sal(mac);C.posa(mac,270,LY(270)+26,.8,[.3,.22,RZ]);
 abre(leg,C.sp(t,T.legion-.2,2.4,.5)*(1-C.k(t,T.x-.07,.14)));C.cae(leg,t,T.dos+.12,560);C.vive(leg,t,2,.5);sal(leg,.05);C.posa(leg,790,LY(790)+26,.8,[.3,-.22,RZ]);
 C.cae(tm,t,T.mac+.05,400);C.vive(tm,t,3);C.vuela(tm,t,T.x-.3,-500,500,.4);C.posa(tm,250,LY(270)-196,1.2,[-.05,.2,RZ-.04]);
 C.brota(fl,t,T.viendo-.3);C.vuela(fl,t,T.legion-.6,0,-700,.4);C.pon(fl,520,400+12*Math.sin((t-T.viendo)*6),1.2,[0,.3,-Math.PI/2]);
 C.cae(tl,t,T.legion+.1,400);C.golpe(tl,t,T.home+.3,.16);C.vive(tl,t,4);C.vuela(tl,t,T.x-.25,500,500,.4);C.posa(tl,810,LY(790)-196,1.2,[-.05,-.2,RZ+.03]);
 C.cae(th,t,T.home-.1,340);C.vuela(th,t,T.x-.35,500,500,.4);C.posa(th,810,LY(790)-196-tl.userData.h+10,1.4,[-.05,-.2,RZ-.05]);
}""", T)
Z(T['dos'] + .25, 'cae'); Z(T['mac'] - .1, 'abre', .6)

# ───────── 1:53 · ESCENA · la Mac sola (9 min) contra Mac + Legion (2.5 min): cuadros en la banda, cronómetro y cámara que abre
T = dict(grab=W('grabacion'), nueve=W('9'), ahora=W('ahora'), div=W('dividiendo'), dos=W('dos', 1, 119), dosm=W('2'))
pieza('e2-granja', 112.75, 124.45, r"""
C.set('#d6f1e3',-14,14);const PXU=C.PX;
const tt=letrero({lineas:[{t:'Grabar las',s:112},{t:'animaciones',s:112,c:VERDE}],al:'center',d:90,pad:50},15.6,.85,2.8);scene.add(tt);
const mac=laptop(430,'#d9d4dc','#9fd3ff');scene.add(mac);const leg=laptop(430,'#4a4350','#9b6bff','#2a2530');scene.add(leg);
const cr=C.grupo(),cro=cronometro(190);cro.position.y=11;cr.add(cro);{const k=C.cil(18,11*PXU,'#b9a9b5');k.position.set(0,5.5,-.7);cr.add(k)}scene.add(cr);
const pa=letrero({lineas:[{t:'antes · solo la Mac',s:34,f:'N'},{t:'9 min',s:124}],al:'center'},6.3,1.12,1.2);scene.add(pa);
const pb=letrero({lineas:[{t:'ahora · Mac + Legion',s:32,f:'N'},{t:'2.5 min',s:116,c:VERDE},{t:'en promedio',s:32,f:'N'}],al:'center'},6.5,1.12,1.2);scene.add(pb);
const BD=[-3.5,3.5].map(x=>{const b=C.caja(170,16,1280,'#5b5160',8);scene.add(b);return b});
const TC=T.div,CA=[];for(let j=0;j<34;j++){const c=C.caja(88,124,18,[K.limon,K.rosa,K.cielo,K.lila,K.durazno][j%5],12);const d=C.bola(16,'#fff8ef');d.position.set(0,u(14),u(10));c.add(d);scene.add(c);
 const t0=j<8?113.1+j*.62:TC+.3+(j-8)*.21;CA.push([c,t0,(j>=8&&j%2&&t0>T.dos+.3)?1:0])}
return t=>{
 const f=C.eio(C.k(t,T.ahora-.2,1.7)),dr=Math.sin((t-112.7)*.4);
 C.camara(C.mix(-1.6,0,f)+dr,C.mix(10,11,f),C.mix(41,46,f)-.8*dr,C.mix(-1.2,0,f),7.2,0);
 C.cae(tt,t,112.95,900);C.pon3(tt,0,0,-4);
 C.cae(mac,t,112.9,900);abre(mac,C.sp(t,113.3,2.4,.5));C.pon3(mac,-3.5,0,2.4,[0,.12,0]);
 C.cae(leg,t,T.dos-.15,900);abre(leg,C.sp(t,T.dos+.3,2.4,.5));C.pon3(leg,3.5,0,2.4,[0,-.12,0]);
 const a1=C.k(t,T.grab,T.nueve-T.grab)*.9*(1-C.sp(t,T.ahora,2,.7)),a2=.25*C.eio(C.k(t,T.dos+.5,T.dosm-T.dos-.5));cro.userData.aguja.rotation.z=-2*Math.PI*(a1+a2);
 cro.userData.bt.position.y=u(190*(1.26-.1*Math.exp(-(((t-T.ahora)/.1)**2))));C.cae(cr,t,113.05,900);C.golpe(cr,t,T.nueve+.05,.05);C.pon3(cr,0,0,-1);
 C.cae(pa,t,T.nueve-.42,800);C.pon3(pa,-3.5,0,-.6,[0,.1,0]);
 C.cae(pb,t,T.dosm-.42,800);C.pon3(pb,3.5,0,-.6,[0,-.1,0]);
 BD[0].position.set(-3.5,.09,10.6);BD[1].position.set(C.mix(17,3.5,C.eo(C.k(t,TC,.5))),.09,10.6);BD[1].visible=t>=TC;
 CA.forEach(([c,t0,bd],j)=>{if(t<t0){c.visible=false;return}const z=17-(j<8?4.2*(Math.min(t,TC)-t0)+9*Math.max(0,t-Math.max(TC,t0)):9*(t-t0));
  const q=Math.max(0,(4.8-z)/1.6);c.visible=q<1;if(q>=1)return;const s=1-q*q;c.position.set(bd?3.5:-3.5,.18+u(62)+1.5*q,Math.max(z,3.4));c.scale.set(s,s,s);c.rotation.set(-.1,0,.06*Math.sin(j*2.1))});
}""", T, lleno=dict(entra=(540, 300), sale=(540, 960)))
Z(T['grab'] + .3, 'tic', .7); Z(T['nueve'], 'golpe', .8); Z(T['dos'] + .25, 'cae'); Z(T['dosm'], 'golpe', .8)
# ───────── 2:06 · «Claude hace el trabajo pesado, pero yo tengo que estar revisando el video completo… darle el visto bueno y que se ponga a renderizarlo»
T = dict(claude=W('cloud', 1, 126), pesado=W('pesado'), yo=W('yo', 1, 128), rev=W('revisando'), visto=W('visto'), bueno=W('bueno'), render=W('renderizarlo', 1, 130), x=138.12)
pieza('a12-revisa', 126.5, 138.64, r"""
C.pared();C.repisa(575,0,400);C.repisa(495,380,1080);C.tapa(0,576,392,1920);C.tapa(392,496,1080,1920);C.barra(760,530,24);
const p1=C.placa({lineas:[{t:'Claude',s:76,c:CORAL},{t:'el trabajo pesado',s:36,f:'N'}],atras:[{t:'a renderizar',s:54}],c:K.cielo,c2:K.lila,w:410,al:'center'});scene.add(p1);
const ps=pesa(250);scene.add(ps);
const p2=C.placa({lineas:[{t:'Yo',s:76,c:ROSA},{t:'reviso todo el video',s:36,f:'N'}],atras:[{t:'visto',s:60},{t:'bueno',s:84,c:VERDE}],c2:K.menta,w:450,al:'center'});scene.add(p2);
const lp=lupa(74);scene.add(lp);const pal=palomita(120);scene.add(pal);
const br=C.grupo();{const a=C.capsula(17,300,'#5b5160');a.rotation.z=Math.PI/2;br.add(a);const f=C.grupo();const b=C.capsula(13,292,K.verde);b.rotation.z=Math.PI/2;b.position.x=u(146);f.add(b);f.position.set(u(-146),0,u(12));br.add(f);br.userData.f=f}
br.userData.alto=34;scene.add(br);
return t=>{const h1=p1.userData.h,h2=p2.userData.h;
 C.sube(p1,t,T.claude-.15,460);C.golpe(p1,t,T.pesado+.05,.24);C.voltea(p1,t,T.render-.55);C.vive(p1,t,1,.5);C.hunde(p1,t,T.x);C.posa(p1,215,575,.6,[-.08,.14,-.01]);
 C.cae(ps,t,T.pesado-.35,560);C.vive(ps,t,2,.6);C.vuela(ps,t,T.visto-1.0,-520,420,.45);C.posa(ps,215,575-h1+12,1.3,[.2,.3,.03]);
 C.cae(p2,t,T.yo-.1,620);C.voltea(p2,t,T.visto-.3);C.vive(p2,t,3,.5);C.hunde(p2,t,T.x+.08);C.posa(p2,770,495,.6,[-.08,-.12,.012]);
 const q=t-T.rev;C.brota(lp,t,T.rev);C.vuela(lp,t,T.visto-.9,560,300,.4);C.pon(lp,770+150*Math.sin(q*1.7),495-h2/2+18*Math.sin(q*3.1),2.4,[0,0,.1*Math.sin(q*1.7)]);
 C.cae(pal,t,T.bueno,520);C.vive(pal,t,4);C.hunde(pal,t,T.x+.08,660);C.posa(pal,905,495-h2+12,1.4,[0,-.2,.08]);
 C.brota(br,t,T.render-.15);br.userData.f.scale.x=Math.max(.02,C.eio(C.k(t,T.render,.75)));C.hunde(br,t,T.x,660);C.posa(br,215,575-h1+4,1.3,[0,.14,0]);
}""", T)
Z(T['pesado'] + .05, 'golpe', .8); Z(T['bueno'] + .4, 'sello', .8)

# ───────── 2:21 · «…recuerda que el repo es 100% gratis. Te lo dejo en el link que tienes en mi biografía»
T = dict(repo=W('repo', 2), cien=W('100%'), link=W('link'), x=146.55)
pieza('a13-gratis', 141.4, 147.08, r"""
C.pared();C.repisa(470,300,1080);C.tapa(0,581,302,1920);C.tapa(302,471,1080,1920);C.barra(760,510,24);
const p1=C.placa({lineas:[{seg:[['github.com/',TXT],['Arzival',ROSA],['/videoAssembler',TXT]],s:40,f:'N'}],w:740,d:58,al:'center'});scene.add(p1);
const gt=gato(96);scene.add(gt);
const p2=C.placa({lineas:[{t:'100% gratis',s:90,c:VERDE}],atras:[{t:'link en mi bio',s:68}],c:K.menta,c2:K.limon,al:'center',w:560});scene.add(p2);
return t=>{const h1=p1.userData.h;
 C.sube(p1,t,T.repo-.3,420);C.golpe(p1,t,T.cien+.12,.2);C.vive(p1,t,1,.4);C.hunde(p1,t,T.x);C.posa(p1,695,470,.6,[-.08,-.08,.008]);
 C.brota(gt,t,T.repo);C.vive(gt,t,2);C.hunde(gt,t,T.x,640);C.posa(gt,380,470-h1+12,1.2,[0,.2,-.08]);
 C.cae(p2,t,T.cien-.28,560);C.voltea(p2,t,T.link-.3);C.vive(p2,t,3,.5);C.hunde(p2,t,T.x,640);C.posa(p2,730,470-h1+10,1.1,[-.08,-.1,-.012]);
}""", T)
Z(T['cien'] + .12, 'cae')

# ───────── 2:27 · Sígueme + «¿qué video harías tú, ahora que la IA lo puede animar?» · se queda hasta el final
T = dict(a=147.3, que=W('que', 1, 147.5), animar=W('animar'), nos=W('nos', 1, 151))
pieza('seguir', 147.2, FIN, r"""
C.pared();C.repisa(470,300,1080);C.repisa(580,0,320);C.tapa(0,581,302,1920);C.tapa(302,471,1080,1920);C.barra(760,510,24);
const p1=C.placa({lineas:[{t:'Sígueme',s:34,f:'N',c:'#8a5a6a'},{t:'Armando',s:92},{t:'homelab · IA · código',s:32,f:'N'}],c:K.rosa,w:470,al:'center'});scene.add(p1);
const bt=C.placa({lineas:[{t:'Seguir',s:52,c:'#ffffff'}],atras:[{t:'Siguiendo',s:48}],c:K.rojo,c2:K.menta,r:60,d:56,al:'center',w:310,h:100});scene.add(bt);
const pal=palomita(84);scene.add(pal);
const p2=C.placa({lineas:[{t:'¿Qué video',s:62},{t:'harías tú?',s:62,c:AZUL},{t:'ahora la IA lo anima',s:34,f:'N',m:6}],w:430,al:'center'});scene.add(p2);
const en=engrane(64,K.morado);scene.add(en);
return t=>{const h1=p1.userData.h,h2=p2.userData.h;
 C.cae(p1,t,T.a,620);C.golpe(p1,t,T.a+.95,.16);C.golpe(p1,t,T.animar,.1);C.vive(p1,t,1,.5);C.posa(p1,790,470,.6,[-.08,-.12,.01]);
 C.cae(bt,t,T.a+.55,520);C.golpe(bt,t,T.animar,.5);C.voltea(bt,t,T.animar+.18);C.vive(bt,t,2,.5);C.posa(bt,790,470-h1+10,1.2,[-.08,-.12,-.012]);
 C.brota(pal,t,T.animar+.75);C.vive(pal,t,3);C.pon(pal,985,470-h1-52,1.8,[0,-.2,.1]);
 C.sube(p2,t,T.que-.1,480);C.golpe(p2,t,T.nos+.38,.14);C.vive(p2,t,4,.5);C.posa(p2,235,580,.6,[-.08,.14,-.012]);
 C.cae(en,t,T.nos,560);C.vive(en,t,5);C.posa(en,235,580-h2+10,1.2,[.1,.3,-(t-T.nos)*1.2]);
}""", T)
Z(T['animar'], 'clic'); Z(T['animar'] + .75, 'palomita', .8)

PIEZAS.sort(key=lambda p: p[1])

if __name__ == '__main__':
    solo = set(sys.argv[1:])
    lote = []
    for pid, a, b, html, _ in PIEZAS:
        if solo and pid not in solo:
            continue
        path = f'{WORK}/{pid}.html'
        open(path, 'w').write(html)
        print('html', pid, f'{a:7.2f}–{b:7.2f}')
        lote.append(dict(html=path, dur=round(b - a, 2), out=f'{OUT}/{PRE}{pid}.webm'))
    if not solo:
        json.dump(lote, open(f'{OUT}/lote.json', 'w'), indent=1)
        ovs = [{'file': f'{REL}/{PRE}{pid}.webm', 'html': f'{REL}/_html/{pid}.html', 'start': a, 'end': round(min(b, FIN), 2), 'trimIn': 0,
                'scale': 1, 'position': 'center'} for pid, a, b, _, _ in PIEZAS]
        json.dump(ovs, open(f'{OUT}/overlays.json', 'w'), indent=2, ensure_ascii=False)
        json.dump([[a, b] for _, a, b, _, full in PIEZAS if full], open(f'{OUT}/escenas.json', 'w'))
        json.dump(sorted(SFX, key=lambda e: e['t']), open(f'{OUT}/efectos.json', 'w'), indent=0, ensure_ascii=False)
        print(f'overlays.json · escenas.json · lote.json · efectos.json ({len(SFX)} efectos)')
