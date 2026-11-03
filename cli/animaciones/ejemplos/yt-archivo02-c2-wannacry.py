"""YouTube · Archivo #02 «5 hackeos que cambiaron internet» · capítulo Nº2: WannaCry (162.35–333.6 s).
Estilo VHS + Maqueta horizontal (archivo_largo.py). Diorama en fila: dos hospitales y la ambulancia desviada; la sala de
computadoras con la pantalla roja del rescate, las carpetas con candado y el atacante con la llave y el bitcoin; la mesa-mapa
donde el gusano salta de computadora en computadora; la NSA con EternalBlue, el muro de Windows con su hueco y The Shadow
Brokers; el parche de marzo sin instalar y las computadoras viejas; la palanca del dominio que Marcus Hutchins registra;
y el escritorio de la lección.
La cinta: MAY. 12 2017, ❚❚ PAUSE cuando el gusano deja de propagarse, ● REC en la lección y ◀◀ REW al año 2000 (siguiente).
Piezas 3D propias: cli/animaciones/maqueta_piezas/c2-wannacry.js.
Uso: python3 cli/animaciones/ejemplos/yt-archivo02-c2-wannacry.py [c2-01 c2-02 …]
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ya2
from archivo_largo import el, tt, nr, vt, num, caja, pin, cintillo, leccion, capitulo, W, frase, ROJO, ORO, CIAN, AMBAR
A = ya2.A

CAP = 'c2-wannacry'
S_INI, S_FIN = ya2.CAPS['c2_wannacry']
T = dict(ahora=W('ahora', 162), mayo=W('mayo', 165), estas=W('estas', 166), hospital=W('hospital', 167), llega=W('llega', 168),
         ambulancia=W('ambulancia', 169), desvian=W('desvian', 170), rechazan=W('rechazan', 172), criticas=W('criticas', 174),
         porque=W('por', 175), abren=W('abren', 176.5), aparece=W('aparece', 179), dinero=W('dinero', 181), wannacry=W('wannacry', 182),
         ransomware=W('ransomware', 184), secuestra=W('secuestra', 186.5), archivos=W('archivos', 187.5), revuelve=W('revuelve', 188.5),
         llave=W('llave', 189.5), atacante=W('atacante', 191), rescate=W('rescate', 193), pedia=W('pedia', 195.5), s300=W('300', 196),
         bitcoin=W('bitcoin', 197.5), cada=W('cada', 198.5), sistema=W('sistema', 201), escocia=W('escocia', 203), s70=W('70', 205),
         dispositivos=W('dispositivos', 206), nosolo=W('no', 209), estima=W('estima', 210.5), m300=W('300', 212), computadoras=W('computadoras', 213.5),
         s150=W('150', 215.5), paises=W('paises', 216.5), aunque=W('aunque', 218.5), europol=W('europol', 218.9), s200=W('200', 220.4),
         pero=W('pero', 221.7), hueco=W('hueco', 223.5), windows=W('windows', 224), herramienta=W('herramienta', 225.4), robada=W('robada', 226),
         llamaba=W('llamaba', 228), eternal=W('eternalblue', 228.5), exploit=W('exploit', 230.3), colarse=W('colarse', 232.4),
         desarrollo=W('desarrollo', 234.3), nsa=W('nsa', 235.3), agencia=W('agencia', 236.2), grupo=W('grupo', 239.5), shadow=W('shadow', 240.6),
         robo=W('robo', 241.9), filtro=W('filtro', 243.4), mes=W('mes', 244), brincaba=W('brincaba', 246.8), igual=W('igual', 249.7),
         morris=W('morris', 250.4), ojo=W('ojo', 251.9), microsoft=W('microsoft', 252.5), parche=W('parche', 254), marzo=W('marzo', 255),
         asi=W('asi', 255.7), existia=W('existia', 257.7), muchas=W('muchas', 258.9), instalaron=W('instalaron', 260.5),
         otras=W('otras', 261.8), versiones=W('versiones', 262.4), actualizaciones=W('actualizaciones', 264.7), bueno=W('bueno', 266.8),
         malware=W('malware', 268.1), dominio=W('dominio', 269.3), dominio2=W('dominio', 270.1), direccion=W('direccion', 271),
         navegador=W('navegador', 273.9), encontraba=W('encontraba', 275.3), cifraba=W('cifraba', 276.2), saltar=W('saltar', 279.8),
         osea=W('o', 280.7), interruptor=W('interruptor', 282.1), escondido=W('escondido', 283.6), marcus=W('marcus', 284.7),
         descubre=W('descubre', 285.8), encuanto=W('en', 288.1), registrado=W('registrado', 289.3), deja=W('deja', 290.6),
         asies=W('asi', 292.6), unas=W('unas', 293.5), horas=W('horas', 293.7), mundial=W('mundial', 295.7), frena=W('frena', 296.6),
         listo=W('listo', 299.3), acabo=W('acabo', 300.1), pues=W('pues', 301.4), todo=W('todo', 302), frenoc=W('freno', 304),
         infectadas=W('infectadas', 307.5), seguian=W('seguian', 308.1), secuestrados=W('secuestrados', 309.5), diciembre=W('diciembre', 311),
         estados=W('estados', 311.9), reino=W('reino', 312.9), culparon=W('culparon', 313.7), corea=W('corea', 314.2), pero2=W('pero', 315.4),
         nego=W('nego', 316.4), si=W('si', 317.5), codigo=W('codigo', 317.7), libreria=W('libreria', 320.6), script=W('script', 321.3),
         leelo=W('leelo', 322.6), linea=W('linea', 324.3), escondida=W('escondida', 324.7), sistema2=W('sistema', 327.9), ysi=W('y', 329),
         parche2=W('parche', 329.6), dejes=W('dejes', 331.1), despues=W('despues', 331.6))
T['card1'] = round(T['estas'] - .2, 2)    # fin de la tarjeta de capítulo
T['fin_rew'] = 332.75                       # ◀◀ al año 2000 (siguiente capítulo)


def P(s, f, y=0.0):
    r = .70710678
    return [round((s + f) * r, 3), y, round((f - s) * r, 3)]


MUNDO = r"""
const {caja,cil,cono,bola,grupo,letrero,pintura,persona,cuarto,cable,avanza,crece,hunde,vive,brota,cae,oscila,k,eo,eio,eb,h,mat,brillo,sombra}=M;
const T=__T__;
const Q4=Math.PI/4;
// ---------------- piso
addW(caja(200,.4,200,'#ddd6c8',30,-.4,-30));
// ---------------- zona 1: hospitales, calle y ambulancia
const calle=enW(grupo(0,0,0,caja(22,.06,1.8,'#5d6066')),-3,1.6);calle.rotation.y=Q4;addW(calle);
for(let i=0;i<9;i++){const r=enW(caja(.9,.07,.14,'#f4efe2'),-12+i*2.4,1.6);r.rotation.y=Q4;addW(r)}
const hosA=enW(hospitalW('HOSPITAL'),0,-2.4);hosA.rotation.y=Q4;addW(hosA);
const hosB=enW(hospitalW('OTRO HOSPITAL',4.2,2.2,2.6),-9.5,-2.2);hosB.rotation.y=Q4;addW(hosB);
const amb=ambulanciaW();addW(amb);
const desvio=enW(grupo(0,0,0,caja(.08,1.2,.08,'#8e939b'),letrero('DESVÍO →',{w:1.6,h:.5,bg:'#ffcf3a',fg:'#2a1600',grosor:.06})),2.6,.2);
desvio.children[1].position.y=1.2;desvio.rotation.y=Q4;desvio.userData.s=1;addW(desvio);
const criticas=enW(grupo(0,0,0,letrero('SOLO EMERGENCIAS\nCRÍTICAS',{w:2.4,h:.8,bg:'#c8102e',fg:'#fff',grosor:.06})),0,-.75,.4);criticas.rotation.y=Q4;criticas.userData.s=1;addW(criticas);
const fila=[0,1,2].map(i=>{const p=enW(persona(['#e8e2d6','#bcd3e6','#f0d9a8'][i]),1.2+i*.6,.3);p.userData.s=1;addW(p);return p});
// ---------------- zona 2: sala de computadoras, carpetas, atacante, llave y bitcoin
const sala=enW(cuarto(0,0,7,4.4,2.2),10,-1.2);sala.rotation.y=Q4;addW(sala);
const pcs=[[-2,-.8],[.4,-.8],[-2,1],[.4,1]].map(([x,z],i)=>{const d=pcW(i%2?'#f0d9a8':'#e8e2d6');d.position.set(x,.16,z);sala.add(d);return d});
const carps=[0,1,2,3,4].map(i=>{const c=carpetaW();enW(c,8+i*1.1,2.9);c.rotation.y=Q4;addW(c);return c});
const cands=carps.map(()=>{const c=candadoW();addW(c);return c});
const ataca=enW(encapuchadoW(),16.5,.6);ataca.rotation.y=Q4;addW(ataca);
const llave=llaveW();addW(llave);
const monedas=[0,1,2].map(i=>{const m=monedaW();enW(m,18.4,.9+i*.02,i*.14);m.rotation.y=Q4;addW(m);return m});
// ---------------- zona 3: mesa-mapa con las computadoras del mundo
const mapa=mapaW(28,0);
const bUS=enW(banderaW('EE. UU.','#2a4aa8'),31.5,2.2,.75);bUS.rotation.y=Q4;bUS.userData.s=1.7;addW(bUS);
const bUK=enW(banderaW('REINO UNIDO','#1d3b8f'),23.8,-1.4,.75);bUK.rotation.y=Q4;bUK.userData.s=1.7;addW(bUK);
const bNK=enW(banderaW('COREA DEL NORTE','#c8102e'),30.5,-3.2,.75);bNK.rotation.y=Q4;bNK.userData.s=1.7;addW(bNK);
// ---------------- zona 4: muro de Windows, NSA con EternalBlue y The Shadow Brokers
const muro=enW(muroW(),39,.6);muro.rotation.y=Q4;addW(muro);
const nsa=enW(nsaW(),44.5,-1.6);nsa.rotation.y=Q4;addW(nsa);
const eb1=eternalW();addW(eb1);
const sb=[0,1,2].map(i=>{const p=enW(encapuchadoW(['#2a2d36','#33363f','#24262d'][i]),48.1+i*.75,1.1-i*.35);p.rotation.y=Q4;addW(p);return p});
const copias=[...Array(7)].map(()=>{const c=eternalW();c.userData.s=.45;addW(c);c.visible=false;return c});
// ---------------- zona 5: el parche de marzo y las computadoras viejas
const parche=parcheW();enW(parche,54.4,.4);parche.rotation.y=Q4;addW(parche);
const cal=enW(calendarioW('MARZO'),52.6,-1.2);cal.rotation.y=Q4;addW(cal);
const orgs=[0,1,2].map(i=>{const g=grupo(0,0,0,caja(1.8,1.6+i*.3,1.6,'#ece7dd'),caja(1.9,.1,1.7,'#c9c0b0',0,1.6+i*.3,0));const l=letrero('ORG.',{w:1.2,h:.4,bg:'#22252b',fg:'#fff',grosor:.05});l.position.set(0,.9,.82);g.add(l);
  enW(g,57.4+i*2.2,-1.6);g.rotation.y=Q4;addW(g);return g});
const tache=enW(grupo(0,0,0,letrero('✗ SIN INSTALAR',{w:2.6,h:.55,bg:'#c8102e',fg:'#fff',grosor:.06})),59.6,-1.6,2.6);tache.rotation.y=Q4;tache.userData.s=1;addW(tache);
const crts=[0,1,2].map(i=>{const c=crtW();enW(c,57.8+i*1.5,2.4);c.rotation.y=Q4;addW(c);return c});
const viejo=enW(grupo(0,0,0,letrero('SIN ACTUALIZACIONES',{w:3.2,h:.5,bg:'#ffcf3a',fg:'#2a1600',grosor:.06})),59.3,2.6,1.2);viejo.rotation.y=Q4;viejo.userData.s=1;addW(viejo);
// ---------------- zona 6: la palanca del dominio y Marcus Hutchins
const pal=enW(palancaW(),70,-.6);pal.rotation.y=Q4;addW(pal);
const barra=enW(grupo(0,0,0,letrero('www.?????????????.com',{w:3.6,h:.5,bg:'#f6f3ec',fg:'#22252b',fam:'Manrope',peso:800,grosor:.06,marco:'#8e939b'})),70,-.6,3.2);barra.rotation.y=Q4;barra.userData.s=1;addW(barra);
const reg=enW(grupo(0,0,0,letrero('REGISTRADO ✓',{w:2.4,h:.5,bg:'#2f9b55',fg:'#fff',grosor:.06})),70,-.6,3.85);reg.rotation.y=Q4;reg.userData.s=1;addW(reg);
const hut=pcW('#bcd3e6');enW(hut,66.2,2.4,.0);hut.rotation.y=Q4;addW(hut);
// ---------------- zona 7: la lección (escritorio, librería, script y el parche que sí se instala)
const lec=pcW('#f0d9a8');enW(lec,80,0);lec.rotation.y=Q4;addW(lec);
const lib=enW(grupo(0,0,0,caja(1,.8,1,'#8a6bd1'),letrero('LIBRERÍA',{w:.96,h:.3,bg:'#22252b',fg:'#fff',grosor:.04})),82.3,1.6);lib.children[1].position.set(0,.3,.52);lib.rotation.y=Q4;lib.userData.s=1;addW(lib);
const scr=enW(grupo(0,0,0,letrero('script.sh\n─────────\n─────────\n─────────',{w:1.3,h:1.5,bg:'#f7f4ee',fg:'#22252b',fam:'Manrope',peso:800,grosor:.04,align:'left'})),83.6,-.6,.1);scr.rotation.y=Q4;scr.userData.s=1;addW(scr);
const oculta=new THREE.Mesh(new THREE.BoxGeometry(1.1,.16,.03),brillo('#ff2a3d',1.6));scr.add(oculta);oculta.position.set(0,.5,.04);
const parche2=parcheW();enW(parche2,78.6,1.8);parche2.rotation.y=Q4;addW(parche2);

const C=(s,f,Z,o={})=>{const [x,,z]=PW(s-(o.dx??Z*.5),f);return {x,y:o.y??1.3,z,Z,az:45,el:o.el??30}};
M.camara([[0,C(0,0,5.4,{y:1.6})],
 [T.estas-.3,C(-2.5,.4,5.2,{y:1.4,dx:0}),1.2],
 [T.rechazan-.3,C(.8,-.6,3.6,{y:1.4}),1.0],
 [T.porque-.2,C(10,-1,3.0,{y:1.2}),1.1],
 [T.ransomware-.3,C(10.6,0,3.6,{y:1.2}),1.0],
 [T.revuelve-.3,C(12.5,1.8,4.0,{y:1.0}),.9],
 [T.atacante-.4,C(16.8,.8,3.6,{y:1.4}),1.0],
 [T.sistema-.4,C(25.6,-1.2,4.2,{y:.9}),1.3],
 [T.nosolo-.2,C(28,0,7.2,{y:.9,el:38}),1.2],
 [T.pero-.4,C(39,.6,4.2,{y:1.4}),1.1],
 [T.llamaba-.4,C(43.7,-.6,4.4,{y:1.4}),1.0],
 [T.grupo-.4,C(47.1,.2,4.6,{y:1.3}),1.0],
 [T.brincaba-.4,C(28,0,7.0,{y:.9,el:38}),1.2],
 [T.ojo-.3,C(54.4,0,4.0,{y:1.2}),1.1],
 [T.muchas-.3,C(59.4,-1,4.4,{y:1.4}),1.0],
 [T.otras-.3,C(59.3,2.2,3.8,{y:1.0}),.9],
 [T.bueno-.2,C(70,-.4,4.6,{y:2.0}),1.2],
 [T.encontraba-.3,C(28,0,7.0,{y:.9,el:38}),1.1],
 [T.osea-.2,C(69,.4,4.6,{y:1.8}),1.1],
 [T.marcus-.3,C(67.4,1.2,4.0,{y:1.4}),1.0],
 [T.encuanto-.2,C(69.6,-.2,4.4,{y:2.0}),.9],
 [T.unas-.3,C(28,0,7.2,{y:.9,el:38}),1.2],
 [T.infectadas-1.2,C(10.4,-.8,3.4,{y:1.9,dx:3.6}),1.1],
 [T.diciembre-.3,C(28.6,0,6.6,{y:1.2,el:36}),1.1],
 [T.si-.3,C(81.4,.4,4.0,{y:1.0}),1.3]]);

// avance de la infección en el mapa (fracción de computadoras): sube a saltos y se congela al registrar el dominio
const INF=[[T.sistema+.2,0],[T.dispositivos,.12],[T.estima+.5,.12],[T.paises,.55],[T.filtro,.55],[T.morris,.66],[T.encontraba,.66],[T.saltar,.74]];
const inf=t=>{if(t<INF[0][0])return 0;for(let i=1;i<INF.length;i++){const [a,va]=INF[i-1],[b,vb]=INF[i];if(t<b)return va+(vb-va)*eio((t-a)/(b-a))}return INF[INF.length-1][1]};

return t=>{
  // hospitales y ambulancia
  vive(hosA,t,-1);vive(hosB,t,T.llega-.3);
  const [ax0,,az0]=PW(7.5,1.6),[ax1,,az1]=PW(1.4,1.6),[ax2,,az2]=PW(-8.6,1.6);
  const pa=eio(k(t,T.llega,.9)),pb=eio(k(t,T.desvian,1.4));
  amb.position.set(ax0+(ax1-ax0)*pa+(ax2-ax1)*pb,0,az0+(az1-az0)*pa+(az2-az1)*pb);amb.rotation.y=-3*Q4;amb.visible=t>=T.llega-.2;
  amb.userData.tor.material.color.set(Math.sin(t*16)>0?'#3a7bff':'#ff2a3d');amb.userData.tor.material.emissive.copy(amb.userData.tor.material.color);
  brota(desvio,t,T.desvian-.15);brota(criticas,t,T.rechazan);
  fila.forEach((p,i)=>{vive(p,t,T.rechazan+.2+i*.1);const v=k(t,T.criticas,1.2);const [x,,z]=PW(1.2+i*.6+v*3.4,.3+v*.8);p.position.x=x;p.position.z=z});
  // sala: las pantallas pasan de normal a «no abre» y al rescate rojo
  vive(sala,t,T.porque-.6);const est=t<T.abren?0:t<T.aparece?1:2;pcs.forEach(p=>p.userData.est(est));
  // carpetas: aparecen, se revuelven y les cae un candado
  carps.forEach((c,i)=>{const j=[3,0,4,1,2][i],pr=eio(k(t,T.revuelve,.8)),s=8+(i+(j-i)*pr)*1.1;
    enW(c,s,2.9,Math.sin(pr*Math.PI)*.9);c.rotation.set(0,Q4+pr*Math.PI*2,0);brota(c,t,T.archivos-.1+i*.06)});
  cands.forEach((c,i)=>{const cp=carps[i].position;c.position.set(cp.x,.62,cp.z);c.rotation.y=Q4;brota(c,t,T.llave-.2+i*.1)});
  vive(ataca,t,T.atacante-.5);
  const [lx,,lz]=PW(16.5,.6);llave.position.set(lx+.3,1.75+Math.sin(t*2)*.08,lz+.3);llave.rotation.y=Q4+t*.8;brota(llave,t,T.llave);
  monedas.forEach((m,i)=>brota(m,t,T.s300-.1+i*.12));
  // mapa
  vive(mapa.g,t,T.sistema-.6);mapa.set(t,inf(t),t>=T.sistema-.3);
  brota(bUS,t,T.estados);brota(bUK,t,T.reino);brota(bNK,t,T.corea);
  bNK.rotation.y=Q4+(t>=T.nego?Math.sin((t-T.nego)*14)*.25*(1-k(t,T.nego,1.2)):0);
  // NSA, EternalBlue, el muro con hueco y los ladrones
  vive(muro,t,T.hueco-.2);vive(nsa,t,T.llamaba-.6);
  nsa.userData.puerta.position.x=-1.2*eio(k(t,T.eternal-.2,.6));
  const [nx,,nz]=PW(45.4,0),[hx,,hz]=PW(39,.6),[bx,,bz]=PW(48.7,.9);
  let ex=nx,ey=.1,ez=nz;
  const pc=k(t,T.colarse,1.0);if(pc>0&&pc<1){const q=Math.sin(pc*Math.PI);ex=nx+(hx-nx)*q;ez=nz+(hz-nz)*q;ey=.1+.5*q}
  const pr=eio(k(t,T.robo-.3,.8));if(pr>0){ex=nx+(bx-nx)*pr;ez=nz+(bz-nz)*pr;ey=.1+Math.sin(pr*Math.PI)*1.6+pr*.9}
  eb1.position.set(ex,ey,ez);eb1.rotation.y=t*1.2;brota(eb1,t,T.eternal);
  sb.forEach((p,i)=>vive(p,t,T.grupo-.2+i*.15));
  copias.forEach((c,i)=>{const d=t-T.filtro;c.visible=d>0&&d<3.5;if(!c.visible)return;const a=i/7*Math.PI*2;
    c.position.set(bx+Math.cos(a)*d*1.6,1.0+d*1.2-d*d*.25,bz+Math.sin(a)*d*1.6);c.rotation.y=t*2;const s=.45*Math.min(1,d*3);c.scale.set(s,s,s)});
  // parche y computadoras viejas
  cae(parche,t,T.parche-.2,0,6);parche.visible=t>=T.parche-.2;brota(cal,t,T.marzo-.1);
  orgs.forEach((g,i)=>vive(g,t,T.muchas-.4+i*.12));brota(tache,t,T.instalaron-.2);
  crts.forEach((c,i)=>vive(c,t,T.versiones-.3+i*.12));brota(viejo,t,T.actualizaciones-.2);
  // palanca del dominio
  vive(pal,t,T.malware-.4);pal.userData.set(eio(k(t,T.registrado,.5)),t);
  brota(barra,t,T.direccion-.2);brota(reg,t,T.registrado+.2);vive(hut,t,T.marcus-.3);
  // lección
  vive(lec,t,T.si-.6);brota(lib,t,T.libreria-.1);brota(scr,t,T.script-.1);
  oculta.visible=t>=T.linea-.1;oculta.material.emissiveIntensity=1.2+Math.sin(t*10)*.8;
  parche2.visible=t>=T.parche2-.25;if(parche2.visible){cae(parche2,t,T.parche2-.25,0,5);
    if(t>=T.dejes){const p=eio(k(t,T.dejes,.7));const [a,,b]=PW(78.6,1.8),[c,,d]=PW(80,0);parche2.position.set(a+(c-a)*p,parche2.position.y+p*.8,b+(d-b)*p);const s=Math.max(.0001,1-p);parche2.scale.set(s,s,s)}}
  // la luz baja un poco en el rescate y en la pausa
  M.luz(1-.25*k(t,T.aparece,.4)*(1-k(t,T.sistema-.6,.4)));
};
""".replace('__T__', json.dumps(T))

PAU0, PAU1 = T['deja'], T['asies'] - .05
MODOS = [(S_INI, 'PLAY'), (PAU0, 'PAUSE'), (PAU1, 'PLAY'), (T['si'] - .1, 'REC'), (T['fin_rew'], 'REW')]
FECHAS = [(S_INI, 'MAY. 12 2017'), (T['diciembre'] - .1, 'DIC. 2017'), (T['si'] - .1, 'MAY. 12 2017')]
WARPS = [(PAU0, PAU1, 'pausa'), (T['fin_rew'], S_FIN + 1, 'rew', 6)]
KW = dict(cap=CAP, modos=MODOS, fechas=FECHAS, warps=WARPS)
GL = lambda *ts: [(t, .28, .6) for t in ts]

# coordenadas 3D para las etiquetas
HOSA, HOSB, AMB = P(0, -2.4, 3.4), P(-9.5, -2.2, 3.0), P(1.4, 1.6, 1.2)
SALA, ATAC, LLAVE, MONEDA = P(10, -1.2, 1.9), P(16.5, .6, 1.3), P(16.8, .9, 1.9), P(18.4, .9, 1.2)
ORIGEN = P(23.8, -1.4, 1.0)
MURO, NSA, EBP, SBP = P(39, .6, 1.3), P(44.5, -1.6, 2.8), P(45.4, 0, .7), P(48.8, .8, 1.3)
PARCHE, CAL, ORGS, CRTS = P(54.4, .4, 1.2), P(52.6, -1.2, 1.9), P(59.6, -1.6, 2.4), P(59.3, 2.4, .9)
PAL, BARRA, HUT = P(70, -.6, 2.4), P(70, -.6, 3.6), P(66.2, 2.4, 1.6)
LEC, LIB, SCR = P(80, 0, 1.4), P(82.3, 1.6, .9), P(83.6, -.6, 1.4)


def pantalla_rescate(i, o):
    """La nota de rescate en una pantalla de tele: caja roja con candado, monto y cuenta regresiva."""
    return el(f'<div style="background:#a3000f;border:6px solid #fff;padding:22px 30px;box-shadow:0 14px 0 rgba(0,0,0,.45);width:560px">'
              f'<div class="tt" style="font-size:44px;color:#fff;line-height:1">🔒 ¡TUS ARCHIVOS<br>ESTÁN CIFRADOS!</div>'
              f'<div class="vt" style="font-size:40px;color:#ffe14a;margin-top:12px">PAGA PARA RECUPERARLOS</div></div>',
              1300, 190, i, o, 'zoom', .3, w=560)


def p01():
    S0, S1 = S_INI, T['porque'] - .15; A.nueva(S0)
    b = (capitulo(S_INI, T['card1'], 2, 'WannaCry', 'INGLATERRA · 2017')
         + tt('12 · MAYO · 2017', 60, 180, 96, T['estas'] - .1, T['rechazan'] - .2, color=ORO, cls='ol')
         + nr('UN HOSPITAL DE INGLATERRA', 66, 300, 58, T['hospital'] - .1, T['rechazan'] - .2, cls='ol')
         + caja('LA AMBULANCIA SE DESVÍA A OTRO', 64, 390, T['desvian'] - .1, T['rechazan'] - .2, fx='flip', cls='rojo tt', st='font-size:50px')
         + pin(T['ambulancia'] + .1, T['rechazan'] - .2, AMB, 'AMBULANCIA', '', dx=160, dy=-190, ac=ROJO)
         + pin(T['desvian'] + .4, T['rechazan'] - .2, HOSB, 'OTRO HOSPITAL', '', dx=-120, dy=-150, ac=ORO)
         + tt('SE RECHAZAN<br>EMERGENCIAS', 60, 180, 100, T['rechazan'], S1, cls='ol', st='line-height:1')
         + caja('LAS QUE NO SON CRÍTICAS', 64, 410, T['criticas'] - .4, S1, fx='flip', cls='tt', st='font-size:50px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=A.g_capitulo(S_INI, T['card1']) + GL(T['rechazan'] - .35), **KW)


def p02():
    S0, S1 = T['porque'] - .15, T['revuelve'] - .2; A.nueva(S0)
    b = (tt('¿POR QUÉ?', 60, 180, 120, T['porque'], T['wannacry'] - .1, cls='ol')
         + caja('LAS COMPUTADORAS YA NO ABREN LOS ARCHIVOS', 64, 340, T['abren'] - .3, T['wannacry'] - .1, w=1100, fx='flip', cls='tt', st='font-size:48px;white-space:normal')
         + pantalla_rescate(T['aparece'], T['wannacry'] - .1)
         + nr('UN MENSAJE QUE PIDE DINERO', 66, 480, 56, T['dinero'] - .5, T['wannacry'] - .1, color=ORO, cls='ol')
         + tt('WANNACRY', 60, 180, 170, T['wannacry'], S1, color=ROJO, cls='ol', sk=4)
         + nr('UN RANSOMWARE', 66, 400, 64, T['ransomware'], S1, color=ORO, cls='ol')
         + caja('PROGRAMA QUE SECUESTRA TUS ARCHIVOS', 64, 490, T['secuestra'] - .3, S1, fx='flip', cls='rojo tt', st='font-size:50px')
         + pin(T['ransomware'] + .3, S1, SALA, 'SALA DE COMPUTADORAS', 'pantallas en rojo', dx=60, dy=-200, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['porque'] - .2, T['wannacry'] - .25), **KW)


def p03():
    S0, S1 = T['revuelve'] - .2, T['sistema'] - .45; A.nueva(S0)
    b = (nr('LOS REVUELVE CON UNA LLAVE', 66, 180, 60, T['revuelve'], T['rescate'] - .1, cls='ol')
         + tt('QUE SOLO TIENE<br>EL ATACANTE', 60, 260, 100, T['llave'] + .3, T['rescate'] - .1, cls='ol', st='line-height:1')
         + pin(T['llave'] + .2, S1, LLAVE, 'LA LLAVE', 'solo el atacante', dx=140, dy=-170, ac=ORO)
         + pin(T['atacante'], T['rescate'] - .1, ATAC, 'ATACANTE', '', dx=170, dy=120, ac=ROJO)
         + tt('RESCATE', 60, 180, 130, T['rescate'], S1, color=ROJO, cls='ol')
         + nr('PARA REGRESÁRTELOS', 66, 330, 56, T['rescate'] + .6, T['pedia'] - .1, cls='ol')
         + num([[T['s300'], 0], [T['s300'] + .02, 300, .8]], 56, 320, 170, T['s300'], S1, f='c', pre='$', color=ORO, cls='tt ca ol')
         + nr('EN BITCOIN', 66, 520, 60, T['bitcoin'] - .1, S1, color='#f2a93b', cls='ol')
         + caja('POR CADA COMPUTADORA', 64, 610, T['cada'] - .2, S1, fx='flip', cls='tt', st='font-size:50px')
         + pin(T['bitcoin'], S1, MONEDA, '₿ BITCOIN', 'unos $300', dx=150, dy=150, ac='#f2a93b'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['rescate'] - .25), **KW)


def p04():
    S0, S1 = T['sistema'] - .45, T['nosolo'] - .15; A.nueva(S0)
    b = (nr('SISTEMA DE SALUD DE', 66, 180, 58, T['sistema'], S1, cls='ol')
         + tt('INGLATERRA<br>Y ESCOCIA', 60, 250, 100, T['sistema'] + .9, S1, cls='ol', st='line-height:1')
         + nr('HASTA', 66, 490, 58, T['s70'] - .5, S1, color=ORO, cls='ol')
         + num([[T['s70'], 0], [T['s70'] + .02, 70000, 1.0]], 56, 550, 150, T['s70'], S1, f='c', color=ROJO, cls='tt ca ol')
         + caja('DISPOSITIVOS QUE PUDIERON VERSE AFECTADOS', 64, 730, T['dispositivos'] - .2, S1, w=1180, fx='flip', cls='tt', st='font-size:44px;white-space:normal')
         + pin(T['sistema'] + .5, S1, ORIGEN, 'INGLATERRA Y ESCOCIA', 'salud', dx=140, dy=-210, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['sistema'] - .5), **KW)


def p05():
    S0, S1 = T['nosolo'] - .15, T['pero'] - .15; A.nueva(S0)
    b = (nr('Y NO SOLO FUE AHÍ · SE ESTIMA QUE LLEGÓ A', 66, 180, 54, T['nosolo'], T['aunque'] - .1, cls='ol', w=1240)
         + nr('MÁS DE', 66, 260, 58, T['m300'] - .4, T['aunque'] - .1, color=ORO, cls='ol')
         + num([[T['m300'], 0], [T['m300'] + .02, 300000, 1.2]], 56, 320, 150, T['m300'], T['aunque'] - .1, f='c', color=ROJO, cls='tt ca ol')
         + nr('COMPUTADORAS', 66, 490, 58, T['computadoras'], T['aunque'] - .1, cls='ol')
         + caja('EN 150 PAÍSES', 64, 580, T['s150'], T['aunque'] - .1, fx='flip', cls='rojo tt', st='font-size:66px')
         + nr('AUNQUE', 66, 180, 58, T['aunque'], S1, cls='ol')
         + tt('EUROPOL', 60, 250, 120, T['europol'], S1, color=ORO, cls='ol')
         + nr('HABLA DE UNAS', 66, 410, 58, T['europol'] + .5, S1, cls='ol')
         + num([[T['s200'], 0], [T['s200'] + .02, 200000, .8]], 56, 470, 150, T['s200'], S1, f='c', color='#fff', cls='tt ca ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['aunque'] - .2), **KW)


def p06():
    S0, S1 = T['pero'] - .15, T['exploit'] - .3; A.nueva(S0)
    b = (tt('¿CÓMO LLEGÓ<br>A TANTAS?', 60, 180, 100, T['pero'], T['llamaba'] - .2, cls='ol', st='line-height:1')
         + caja('UN HUECO DE WINDOWS', 64, 420, T['hueco'] - .1, T['llamaba'] - .2, fx='flip', cls='tt', st='font-size:54px')
         + caja('+ UNA HERRAMIENTA ROBADA', 64, 520, T['herramienta'] - .1, T['llamaba'] - .2, fx='flip', cls='rojo tt', st='font-size:54px')
         + pin(T['hueco'] + .2, T['llamaba'] - .2, MURO, 'EL HUECO', 'windows', dx=180, dy=-170, ac=CIAN)
         + nr('LA HERRAMIENTA SE LLAMABA', 66, 180, 58, T['llamaba'] - .1, S1, cls='ol')
         + tt('ETERNALBLUE', 60, 250, 140, T['eternal'], S1, color=CIAN, cls='ol')
         + pin(T['eternal'] + .3, S1, EBP, 'ETERNALBLUE', '', dx=170, dy=-190, ac=CIAN))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['llamaba'] - .35), **KW)


def p07():
    S0, S1 = T['exploit'] - .3, T['filtro'] - .15; A.nueva(S0)
    b = (tt('UN EXPLOIT', 60, 180, 120, T['exploit'] - .1, T['grupo'] - .2, color=CIAN, cls='ol')
         + caja('PROGRAMA HECHO PARA COLARSE POR ESE HUECO', 64, 340, T['colarse'] - .6, T['grupo'] - .2, w=1150, fx='flip', cls='tt', st='font-size:46px;white-space:normal')
         + nr('LO DESARROLLÓ LA', 66, 500, 58, T['desarrollo'], T['grupo'] - .2, cls='ol')
         + tt('NSA', 60, 560, 140, T['nsa'], T['grupo'] - .2, color=ORO, cls='ol')
         + vt('AGENCIA DE INTELIGENCIA<br>DE ESTADOS UNIDOS', 66, 740, 52, T['agencia'], T['grupo'] - .2, r=40, st='background:rgba(0,0,0,.78);padding:8px 16px')
         + pin(T['nsa'] + .2, T['grupo'] - .2, NSA, 'NSA', 'la creó', dx=130, dy=-170, ac=ORO)
         + nr('UN GRUPO LLAMADO', 66, 180, 58, T['grupo'], S1, cls='ol')
         + tt('THE SHADOW<br>BROKERS', 60, 250, 120, T['shadow'], S1, color=ROJO, cls='ol', st='line-height:1')
         + caja('LA ROBÓ', 64, 520, T['robo'] - .1, S1, fx='flip', cls='rojo tt', st='font-size:66px')
         + pin(T['shadow'] + .4, S1, SBP, 'THE SHADOW BROKERS', '', dx=-180, dy=-200, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['grupo'] - .35), **KW)


def p08():
    S0, S1 = T['filtro'] - .15, T['ojo'] - .35; A.nueva(S0)
    b = (tt('LA FILTRÓ', 60, 180, 120, T['filtro'], S1, color=ROJO, cls='ol')
         + caja('UN MES ANTES DEL ATAQUE', 64, 340, T['mes'] - .1, S1, fx='flip', cls='tt', st='font-size:54px')
         + nr('WANNACRY SE BRINCABA SOLO', 66, 450, 58, T['brincaba'] - .5, S1, cls='ol')
         + nr('DE COMPUTADORA A COMPUTADORA', 66, 520, 58, W('computadora', 247.8) - .1, S1, color=ORO, cls='ol')
         + caja('IGUAL QUE EL GUSANO DE MORRIS', 64, 620, T['igual'] - .1, S1, fx='flip', cls='oro tt', st='font-size:50px;color:#2a1600')
         + pin(T['brincaba'], S1, ORIGEN, 'SALTA SOLO', 'sin dar clic', dx=160, dy=-200, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['brincaba'] - .55), **KW)


def p09():
    S0, S1 = T['ojo'] - .35, T['bueno'] - .55; A.nueva(S0)
    b = (nr('PERO OJO', 66, 180, 60, T['ojo'] - .1, T['muchas'] - .1, color=ORO, cls='ol')
         + tt('MICROSOFT YA HABÍA<br>SACADO EL PARCHE', 60, 250, 90, T['microsoft'] - .1, T['muchas'] - .1, cls='ol', st='line-height:1')
         + caja('EN MARZO', 64, 470, T['marzo'] - .1, T['muchas'] - .1, fx='flip', cls='tt', st='font-size:62px;--c1:#2f9b55;--c2:#0d5a2a')
         + vt('EL PARCHE YA EXISTÍA', 66, 590, 64, T['existia'] - .6, T['muchas'] - .1, color='#7fe0a0', r=40, st='background:rgba(0,0,0,.78);padding:6px 16px')
         + pin(T['parche'], T['muchas'] - .1, PARCHE, 'PARCHE', 'marzo', dx=150, dy=-190, ac='#7fe0a0')
         + tt('MUCHAS NO<br>LO INSTALARON', 60, 180, 100, T['muchas'], T['otras'] - .1, color=ROJO, cls='ol', st='line-height:1')
         + pin(T['instalaron'], T['otras'] - .1, ORGS, 'ORGANIZACIONES', 'sin instalar', dx=120, dy=-160, ac=ROJO)
         + nr('OTRAS USABAN VERSIONES DE WINDOWS', 66, 180, 54, T['otras'], S1, cls='ol', w=1240)
         + caja('QUE YA NO RECIBÍAN ACTUALIZACIONES', 64, 270, T['actualizaciones'] - .9, S1, w=1150, fx='flip', cls='rojo tt', st='font-size:50px;white-space:normal')
         + pin(T['versiones'], S1, CRTS, 'WINDOWS VIEJO', '', dx=160, dy=-170, ac=AMBAR))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['muchas'] - .25, T['otras'] - .25), **KW)


def p10():
    S0, S1 = T['bueno'] - .55, T['osea'] - .15; A.nueva(S0)
    b = (nr('Y AQUÍ VIENE LO BUENO', 66, 180, 60, T['bueno'] - .6, T['encontraba'] - .1, color=ORO, cls='ol')
         + tt('BUSCABA<br>UN DOMINIO', 60, 260, 110, T['malware'], T['encontraba'] - .1, cls='ol', st='line-height:1')
         + caja('DOMINIO = DIRECCIÓN DE INTERNET', 64, 520, T['dominio2'] - .1, T['encontraba'] - .1, fx='flip', cls='tt', st='font-size:50px')
         + vt('www.______.com', 66, 630, 70, T['navegador'] - .9, T['encontraba'] - .1, color='#fff', r=30, st='background:#f6f3ec;color:#22252b;padding:4px 18px;border:4px solid #8e939b')
         + pin(T['direccion'], T['encontraba'] - .1, BARRA, 'EL DOMINIO', '¿existe?', dx=140, dy=-130, ac=ORO)
         + nr('SI NO LA ENCONTRABA…', 66, 180, 60, T['encontraba'] - .2, S1, cls='ol')
         + caja('CIFRABA TUS DATOS', 64, 270, T['cifraba'] - .1, S1, fx='flip', cls='rojo tt', st='font-size:58px')
         + caja('Y BUSCABA OTRAS COMPUTADORAS PARA SALTAR', 64, 380, W('buscaba', 277.5) - .1, S1, w=1150, fx='flip', cls='tt', st='font-size:46px;white-space:normal'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['encontraba'] - .35), **KW)


def p11():
    S0, S1 = T['osea'] - .15, T['unas'] - .35; A.nueva(S0)
    b = (nr('O SEA, ESE DOMINIO ERA', 66, 180, 58, T['osea'], T['marcus'] - .1, cls='ol')
         + tt('UN INTERRUPTOR<br>DE APAGADO', 60, 250, 104, T['interruptor'] - .1, T['marcus'] - .1, color=ORO, cls='ol', st='line-height:1')
         + caja('ESCONDIDO', 64, 490, T['escondido'] - .1, T['marcus'] - .1, fx='flip', cls='rojo tt', st='font-size:60px')
         + pin(T['interruptor'], T['marcus'] - .1, PAL, 'INTERRUPTOR', 'dominio', dx=150, dy=-170, ac=ORO)
         + tt('MARCUS<br>HUTCHINS', 60, 180, 120, T['marcus'], T['encuanto'] - .1, cls='ol', st='line-height:1')
         + caja('LO DESCUBRE', 64, 440, T['descubre'] - .1, T['encuanto'] - .1, fx='flip', cls='tt', st='font-size:60px')
         + pin(T['marcus'] + .3, T['encuanto'] - .1, HUT, 'MARCUS HUTCHINS', '', dx=150, dy=-190, ac=CIAN)
         + nr('EN CUANTO EL DOMINIO QUEDA', 66, 180, 58, T['encuanto'], S1, cls='ol')
         + tt('REGISTRADO ✓', 60, 250, 120, T['registrado'], S1, color='#7fe0a0', cls='ol')
         + caja('EL GUSANO DEJA DE PROPAGARSE', 64, 410, T['deja'] - .3, S1, fx='flip', cls='tt', st='font-size:54px;--c1:#2f9b55;--c2:#0d5a2a'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['marcus'] - .25, T['encuanto'] - .25), **KW)


def p12():
    S0, S1 = T['unas'] - .35, T['pues'] - .15; A.nueva(S0)
    b = (nr('UNAS HORAS DESPUÉS DE EMPEZAR', 66, 180, 58, T['unas'], S1, cls='ol')
         + tt('UN ATAQUE MUNDIAL', 60, 250, 104, T['mundial'] - .5, S1, cls='ol')
         + caja('SE FRENA REGISTRANDO UN DOMINIO', 64, 390, T['frena'] - .3, S1, fx='flip', cls='tt', st='font-size:52px;--c1:#2f9b55;--c2:#0d5a2a')
         + tt('¿SE ACABÓ?', 60, 530, 110, T['listo'] + .5, S1, color=ORO, cls='ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['unas'] - .4), **KW)


def p13():
    S0, S1 = T['pues'] - .15, T['diciembre'] - .4; A.nueva(S0)
    b = (tt('PUES NO DEL TODO', 60, 180, 104, T['pues'], S1, color=ROJO, cls='ol')
         + caja('SOLO FRENÓ QUE SIGUIERA COPIÁNDOSE', 64, 330, T['frenoc'] - .3, S1, w=1150, fx='flip', cls='tt', st='font-size:50px;white-space:normal')
         + caja('LAS YA INFECTADAS SEGUÍAN SECUESTRADAS', 64, 450, T['infectadas'] - .4, S1, w=1150, fx='flip', cls='rojo tt', st='font-size:50px;white-space:normal')
         + pin(T['infectadas'], S1, SALA, 'SIGUEN CIFRADAS', '', dx=80, dy=-200, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['pues'] - .2), **KW)


def p14():
    S0, S1 = T['diciembre'] - .4, T['linea'] - .35; A.nueva(S0)
    b = (tt('DICIEMBRE', 60, 180, 110, T['diciembre'], T['si'] - .15, color=ORO, cls='ol')
         + nr('EE. UU. Y REINO UNIDO CULPARON A', 66, 320, 54, T['estados'], T['si'] - .15, cls='ol', w=1240)
         + tt('COREA DEL NORTE', 60, 390, 104, T['corea'], T['si'] - .15, color=ROJO, cls='ol')
         + caja('PERO LO NEGÓ', 64, 540, T['nego'] - .5, T['si'] - .15, fx='flip', cls='tt', st='font-size:58px')
         + leccion(T['si'], S1, 'SI TU CÓDIGO CORRE ALGO QUE NO ESCRIBES TÚ —UNA LIBRERÍA, UN SCRIPT QUE BAJASTE— LÉELO', etiqueta='LA LECCIÓN')
         + pin(T['libreria'], S1, LIB, 'LIBRERÍA', '', dx=-260, dy=-150, ac='#b9a0ff')
         + pin(T['script'], S1, SCR, 'SCRIPT', 'que bajaste', dx=120, dy=-170, ac=ORO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['diciembre'] - .45, T['si'] - .2), **KW)


def p15():
    S0, S1 = T['linea'] - .35, S_FIN; A.nueva(S0)
    b = (leccion(S0, T['ysi'] - .15, 'UNA SOLA LÍNEA ESCONDIDA PUEDE CAMBIAR CÓMO SE COMPORTA TODO TU SISTEMA', etiqueta='LA LECCIÓN', fx='cut')
         + pin(T['linea'] + .1, T['ysi'] - .15, SCR, 'LÍNEA ESCONDIDA', '', dx=120, dy=-170, ac=ROJO)
         + leccion(T['ysi'] - .1, S1, 'Y SI TE LLEGA UN PARCHE DE SEGURIDAD, NO LO DEJES PARA DESPUÉS', etiqueta='LA LECCIÓN', fx='cut')
         + pin(T['parche2'] + .1, S1, LEC, 'PARCHE', 'instálalo', dx=150, dy=-190, ac='#7fe0a0'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['ysi'] - .2), **KW)


PAGINAS = [('c2-01', S_INI, T['porque'] - .15, p01), ('c2-02', T['porque'] - .15, T['revuelve'] - .2, p02),
           ('c2-03', T['revuelve'] - .2, T['sistema'] - .45, p03), ('c2-04', T['sistema'] - .45, T['nosolo'] - .15, p04),
           ('c2-05', T['nosolo'] - .15, T['pero'] - .15, p05), ('c2-06', T['pero'] - .15, T['exploit'] - .3, p06),
           ('c2-07', T['exploit'] - .3, T['filtro'] - .15, p07), ('c2-08', T['filtro'] - .15, T['ojo'] - .35, p08),
           ('c2-09', T['ojo'] - .35, T['bueno'] - .55, p09), ('c2-10', T['bueno'] - .55, T['osea'] - .15, p10),
           ('c2-11', T['osea'] - .15, T['unas'] - .35, p11), ('c2-12', T['unas'] - .35, T['pues'] - .15, p12),
           ('c2-13', T['pues'] - .15, T['diciembre'] - .4, p13), ('c2-14', T['diciembre'] - .4, T['linea'] - .35, p14),
           ('c2-15', T['linea'] - .35, S_FIN, p15)]

if __name__ == '__main__':
    A.escribe(CAP, PAGINAS)
