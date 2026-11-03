"""YouTube · Archivo #02 «5 hackeos que cambiaron internet» · capítulo Nº4: el gusano Samy de MySpace (475.8–586.1 s).
Estilo VHS + Maqueta horizontal (archivo_largo.py). Diorama: un barrio de tarjetas de perfil de MySpace que se contagian en
cadena (la frase «samy is my hero» brota en cada una y su solicitud de amistad vuela a la torre de Samy, que crece);
alrededor, un campo de miles de perfiles chiquitos donde la ola llega a más de un millón. Más allá: el navegador gigante con
el <script> escondido que salta a la computadora del visitante, la casa de Kamkar con las camionetas del Servicio Secreto,
el juzgado con el letrero «20 AÑOS» que queda colgado (suspendido) y la banda que escapa el texto de la lección.
La cinta: abre en OCT. 04 2005, FF las 20 horas, PAUSE en «¿no? Pues no», ● REC en la lección.
Piezas 3D propias: cli/animaciones/maqueta_piezas/c4-samy.js.
Uso: python3 cli/animaciones/ejemplos/yt-archivo02-c4-samy.py [c4-01 c4-02 …]
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ya2
A = ya2.A
from archivo_largo import el, tt, nr, vt, num, caja, pin, cintillo, leccion, capitulo, W, ROJO, ORO, CIAN, AMBAR

CAP = 'c4-samy'
S_INI, S_FIN = ya2.CAPS['c4_samy']
VERDE = '#7fe0a0'
T = dict(divertido=W('divertido', 478), imagina=W('imagina', 479), myspace=W('myspace', 480), perfil1=W('perfil', 482),
         amigo=W('amigo', 482), clic=W('clic', 483), ves=W('ves', 485), propio=W('propio', 486.5), aparece=W('aparece', 487.5),
         frase=W('frase', 488.5), but=W('but', 489.5), hero=W('hero', 491.5), osea=W('o', 492.9), heroe=W('heroe', 495),
         sin=W('sin', 496.4), mandaste=W('mandaste', 497.5), solicitud=W('solicitud', 498), tal=W('tal', 499.5),
         ahora=W('ahora', 501), amigos=W('amigos', 501.5), mismo=W('mismo', 503), luego=W('luego', 504), amigos2=W('amigos', 504.6),
         amigos3=W('amigos', 506), esto=W('esto', 508), kamkar=W('kamkar', 509), gusano=W('gusano', 510.9), xss=W('xss', 511.5),
         cuando=W('cuando', 513), codigo=W('codigo', 514.5), pagina=W('pagina', 515.5), corre=W('corre', 517),
         navegador=W('navegador', 517.7), visita=W('visita', 518.9), aqui=W('aqui', 519.9), infectado=W('infectado', 521.3),
         copiaba=W('copiaba', 522.7), cadena=W('cadena', 524.4), seguia=W('seguia', 525), h20=W('20', 526.9), horas=W('horas', 527.4),
         millon=W('millon', 528.4), personas=W('personas', 529.2), corrido=W('corrido', 530.6), wiki=W('wikipedia', 531.7),
         rapido=W('rapido', 533.5), historia=W('historia', 535.1), inofensivo=W('inofensivo', 537.4), ponia=W('ponia', 538.5),
         mandaba=W('mandaba', 539.4), broma=W('broma', 541.2), no=W('no', 541.8), pues=W('pues', 542.8), y2006=W('2006', 543.6),
         servicio=W('servicio', 544.6), allano=W('allano', 546.5), casa=W('casa', 547.3), enero=W('enero', 548.8),
         y2007=W('2007', 549.4), culpable=W('culpable', 550.9), grave=W('grave', 552.1), condenaron=W('condenaron', 553.2),
         tres=W('tres', 554.3), libertad=W('libertad', 555.1), d90=W('90', 557.5), comunitario=W('comunitario', 559.1),
         pagar=W('pagar', 560.5), m15=W('15', 561.3), dolares=W('dolares', 562.4), reparar=W('reparar', 563.5),
         condena=W('condena', 566), a20=W('20', 566.6), suspendida=W('suspendida', 568.3), si=W('si', 569.3),
         escriba=W('escriba', 571.2), otros=W('otros', 572.8), confies=W('confies', 573.4), limpialo=W('limpialo', 574.6),
         escapalo=W('escapalo', 575.2), texto=W('texto', 578.2), nunca=W('nunca', 578.6), codigo2=W('codigo', 579.7),
         porque=W('porque', 580.8), xss2=W('xss', 581.5), esparce=W('esparce', 583.1), rapido2=W('rapido', 583.9),
         arreglo=W('arreglo', 585))
T['card1'] = T['imagina'] - .15   # fin de la tarjeta de capítulo


def P(s, f, y=0.0):
    r = .70710678
    return [round((s + f) * r, 3), y, round((f - s) * r, 3)]


# zonas del diorama (s): barrio de perfiles en el origen y campo alrededor; luego navegador, casa, juzgado y banda
ZB, ZC, ZD, ZE = 50, 66, 80, 94

MUNDO = r"""
const {caja,cil,cono,bola,grupo,letrero,persona,cable,avanza,crece,hunde,vive,brota,cae,oscila,k,eo,eio,eb,h,mat,brillo,sombra,sobre}=M;
const T=__T__;
const ZB=__ZB__,ZC=__ZC__,ZD=__ZD__,ZE=__ZE__;
add4(caja(260,.4,260,'#ddd6c8',0,-.4,0));
// ---------------- barrio de perfiles: «tú» al frente, tu amigo a la izquierda, Samy al fondo
const NOMBRES=['ANA','LUIS','SOFI','BETO','MAR','JUAN','CAMI','TOÑO','LU','PACO','EVA','RAÚL','DANI','PAU','LEO','NOE','TERE','ALEX','IVÁN','ROSY'];
const AV=['#e8b98a','#c98f62','#f0d0a8','#a8724a','#e0b48e'];
const PF=[];let ni=0;
for(const f of [6,3,0,-3])for(const s of [-6,-3,0,3,6]){
  const yo=s===0&&f===6,amigo=s===-3&&f===6;
  const nom=yo?'TÚ':amigo?'TU AMIGO':NOMBRES[ni++];
  const p=perfil4(nom,AV[(ni+3)%5]);en4(p,s,f);p.rotation.y=Math.PI/4;add4(p);
  const nivel=amigo?-1:yo?0:Math.round(Math.abs(s)/3+Math.abs(f-6)/3);
  PF.push({p,s,f,yo,amigo,nivel})}
// a qué hora se contagia cada perfil (tu amigo ya viene infectado; tú al verlo; luego tus amigos, sus amigos…)
const cuenta={};
for(const q of PF){const j=cuenta[q.nivel]=(cuenta[q.nivel]??-1)+1;
  q.t=q.nivel<0?-1e9:q.nivel===0?T.aparece:q.nivel===1?T.mismo-.4+j*.18:q.nivel===2?T.amigos2-.2+j*.12:T.amigos3-.3+(q.nivel-3)*.4+j*.08}
// torre de Samy: un bloque por cada solicitud que llega
const SAMY=[0,-7.2];
const torre=en4(grupo(0,0,0,caja(2.2,.3,2.2,'#e9e4da')),SAMY[0],SAMY[1]);add4(torre);
const llegadas=PF.filter(q=>!q.amigo).map(q=>q.t+1.25).sort((a,b)=>a-b);
const bloques=llegadas.map((t0,i)=>{const b=caja(1.7,.28,1.7,i%2?'#2f57c9':'#5b86ab',0,.3+i*.3,0);torre.add(sombra(b));b.visible=false;return b});
const sl=letrero('SAMY',{w:1.9,h:.6,bg:'#22252b',fg:'#f6f3ec',grosor:.12});const sg=grupo(0,0,0,sl);sg.rotation.y=Math.PI/4;add4(sg);
const sban=letrero('SAMY IS\nMY HERO',{w:1.8,h:.66,bg:'#d9483b',fg:'#f6f3ec',grosor:.1});const sbg=grupo(0,0,0,sban);sbg.rotation.y=Math.PI/4;add4(sbg);
// solicitudes de amistad: un sobre por perfil que vuela a la torre
const SOB=PF.filter(q=>!q.amigo).map(q=>{const o=sobre('#f4f1ea');o.scale.setScalar(1.3);M.scene.add(o);o.visible=false;return {o,q}});
const TS=new THREE.Vector3(...P4(SAMY[0],SAMY[1],0));
// ---------------- campo de miles de perfiles chiquitos (la ola del millón)
const CAMPO=[];
for(let s=-34;s<=34;s+=1.15)for(let f=-26;f<=22;f+=1.15){
  if(Math.abs(s)<8.6&&f>-9.6&&f<8)continue;
  CAMPO.push([s,f,Math.hypot(s,f-6)+h(CAMPO.length)*2.5])}
const gq=new THREE.BoxGeometry(.62,.46,.08);gq.translate(0,.23,0);
const campo=new THREE.InstancedMesh(gq,new THREE.MeshStandardMaterial({color:'#fff',roughness:.8,flatShading:true}),CAMPO.length);
campo.castShadow=false;campo.receiveShadow=true;
{const m=new THREE.Matrix4(),q=new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0,1,0),Math.PI/4),sc=new THREE.Vector3(1,1,1);
 CAMPO.forEach(([s,f],i)=>{m.compose(new THREE.Vector3(...P4(s,f,0)),q,sc);campo.setMatrixAt(i,m)})}
M.scene.add(campo);
const CG=new THREE.Color('#cfc8bb'),CR=new THREE.Color('#d9483b'),CV=new THREE.Color('#3fa463');
const RMAX=46;
// ---------------- navegador: el <script> escondido en el perfil salta al visitante
const nav=en4(navegador4(),ZB,-1.5);nav.rotation.y=Math.PI/4;add4(nav);
const vis=en4(visitante4(),ZB,3.6);vis.rotation.y=Math.PI/4;add4(vis);
const pvis=en4(perfil4('VISITANTE','#f0d0a8'),ZB+3.4,3.6);pvis.rotation.y=Math.PI/4;add4(pvis);
const paq=paquete4();M.scene.add(paq);paq.visible=false;
const A0=new THREE.Vector3(...P4(ZB+1.2,-1.2,.95)),A1=new THREE.Vector3(...P4(ZB,3.4,1.4)),A2=new THREE.Vector3(...P4(ZB+3.4,3.4,1.0));
const arco=(a,b,p,alto)=>{const v=a.clone().lerp(b,p);v.y+=Math.sin(Math.PI*p)*alto;return v};
// ---------------- casa de Kamkar y el Servicio Secreto
const casa=en4(casa4(),ZC,-.5);casa.rotation.y=Math.PI/4;add4(casa);
const suvs=[[ZC-2.4,4.2],[ZC+2.4,4.6]].map(([s,f])=>{const v=suv4();v.rotation.y=Math.PI/4;add4(v);return {v,s,f}});
const agentes=[...Array(4)].map((_,i)=>{const a=persona('#1c1f26');a.userData.s=1;add4(a);a.visible=false;return a});
// ---------------- juzgado, mazo y el letrero de 20 años que queda colgado
const juz=en4(juzgado4(),ZD,-1.5);juz.rotation.y=Math.PI/4;add4(juz);
const mz=mazo4();en4(mz.g,ZD+3.6,2.2);mz.g.rotation.y=Math.PI/4;add4(mz.g);
const l20=letrero('20 AÑOS',{w:3.2,h:1.2,bg:'#d9483b',fg:'#f6f3ec',grosor:.16});
const g20=grupo(0,0,0,l20,caja(.05,9,.05,'#2f3237',-1.3,1.2,0),caja(.05,9,.05,'#2f3237',1.3,1.2,0));
const cab20=[g20.children[1],g20.children[2]];en4(g20,ZD,3.4,.2);g20.rotation.y=Math.PI/4;g20.userData.s=1;add4(g20);
// ---------------- lección: banda que escapa el texto
const ban=en4(banda4(),ZE,1);ban.rotation.y=Math.PI/4;add4(ban);
const usuario=en4(visitante4(),ZE-6.2,1.2);usuario.rotation.y=Math.PI/4;add4(usuario);
const crudo=letrero('<scr'+'ipt>',{w:1.9,h:.6,bg:'#d9483b',fg:'#f6f3ec',grosor:.3,fam:'Manrope',peso:800});const gcr=grupo(0,0,0,crudo);gcr.rotation.y=Math.PI/4;gcr.userData.s=1;add4(gcr);
const limpio=letrero('&lt;script&gt;',{w:2.3,h:.6,bg:'#f4f1ea',fg:'#22252b',grosor:.3,fam:'Manrope',peso:800});const gli=grupo(0,0,0,limpio);gli.rotation.y=Math.PI/4;gli.userData.s=1;add4(gli);
const pfin=en4(perfil4('OTROS','#c98f62'),ZE+6.3,1);pfin.rotation.y=Math.PI/4;add4(pfin);
const ptx=letrero('&lt;script&gt;',{w:1.4,h:.42,bg:'#f4f1ea',fg:'#22252b',grosor:.06});ptx.position.set(0,.72,-.1);const gptx=grupo(0,0,0,ptx);pfin.add(gptx);gptx.visible=false;

const C=(s,f,Z,o={})=>{const [x,,z]=P4(s,f);return {x,y:o.y??1.2,z,Z,az:45,el:o.el??30}};
M.camara([[0,C(-4.5,1,8.5,{y:1.2})],
 [T.perfil1-.3,C(-5,6,3.4,{y:1.1}),1.1],
 [T.propio-.3,C(-2,6,3.4,{y:1.4}),.9],
 [T.sin-.3,C(-4,-1,6.6,{y:2.2}),1.2],
 [T.ahora-.2,C(-4.5,1.2,8,{y:1.4}),1.1],
 [T.amigos3-.6,C(-5,.5,9.5,{y:1.4}),1.2],
 [T.esto-.3,C(-2.2,-7.2,4.6,{y:3.2}),1.1],
 [T.cuando-.5,C(ZB-2.6,1,5.6,{y:2.2}),1.4],
 [T.corre-.3,C(ZB-1.4,2.2,4.6,{y:1.8}),1.0],
 [T.copiaba-.5,C(ZB-.2,3.4,4.2,{y:1.4}),1.0],
 [T.cadena-.4,C(-5,1,10,{y:1.2}),1.4],
 [T.h20+.1,C(-6,0,26,{y:0,el:34}),2.2],
 [T.inofensivo-.4,C(-2,6,3.6,{y:1.4}),1.4],
 [T.pues-.2,C(ZC-3.2,1.6,5.8,{y:1.4}),1.4],
 [T.allano-.4,C(ZC-2.2,1.8,4.6,{y:1.2}),1.0],
 [T.enero-.4,C(ZD-3.4,-1.5,6,{y:2.4}),1.4],
 [T.d90-.4,C(ZD-2.6,-1.2,6.2,{y:2.3}),1.2],
 [T.condena-.6,C(ZD-2.2,3.4,4.8,{y:2.6}),1.0],
 [T.suspendida-.3,C(ZD-2.6,3.4,5.6,{y:4}),1.0],
 [T.si-.4,C(ZE-4,1,6.2,{y:1.6}),1.4],
 [T.texto-.4,C(ZE-1,1,6.4,{y:1.6}),1.2],
 [T.porque-.2,C(-6,0,26,{y:0,el:34}),1.6]]);

const pos=(o,v)=>o.position.set(v.x,v.y,v.z);
return t=>{
  // perfiles: la frase de Samy brota y el avatar se pone rojo
  for(const q of PF){const ud=q.p.userData;const inf=t>=q.t;ud.ban.visible=inf;if(inf)brota(ud.ban,t,q.t,.45);
    ud.av.material=mat(inf?'#d9483b':'#e8b98a');if(inf)ud.ban.rotation.z=Math.sin(t*2.2+q.s)*.05}
  // torre de Samy: la frase brilla desde el inicio y cada solicitud agrega un bloque
  let n=0;bloques.forEach((b,i)=>{b.visible=t>=llegadas[i];if(b.visible){brota(b,t,llegadas[i],.3);n++}});
  const top=.3+n*.3;const [tx,,tz]=P4(SAMY[0],SAMY[1]);sg.position.set(tx,top+.05,tz);sbg.position.set(tx,top+.75,tz);
  sbg.rotation.z=Math.sin(t*2)*.05;
  // sobres de solicitud: de cada perfil a la torre
  for(const {o,q} of SOB){const p=k(t,q.t+.25,1.0);o.visible=p>0&&p<1;if(!o.visible)continue;
    const a=new THREE.Vector3(...P4(q.s,q.f,1.6)),b=TS.clone().setY(top+.3);const v=arco(a,b,eio(p),2.4);pos(o,v);o.rotation.y=Math.PI/4+p*6}
  // campo: ola 1 (el millón) y ola 2 (la lección: el XSS corre y el arreglo verde va detrás)
  const R1=t<T.pues?eio(k(t,T.cadena,T.corrido+.4-T.cadena))*RMAX:0;
  const R2=eio(k(t,T.xss2-.2,2.8))*RMAX,RF=k(t,T.arreglo-.4,6)*RMAX*.5;
  for(let i=0;i<CAMPO.length;i++){const d=CAMPO[i][2];campo.setColorAt(i,d<RF?CV:(d<R1||d<R2)?CR:CG)}
  campo.instanceColor.needsUpdate=true;
  // navegador: el código aparece en la página, salta al visitante y se copia a su perfil
  const cod=nav.userData.cod;cod.visible=t>=T.codigo-.2;if(cod.visible)brota(cod,t,T.codigo-.2,.4);
  const p1=k(t,T.corre-.1,.8),p2=k(t,T.copiaba-.1,.8);
  paq.visible=t>=T.corre-.1&&t<T.copiaba+.7;
  if(paq.visible){pos(paq,t<T.copiaba-.1?arco(A0,A1,eio(p1),1.6):arco(A1,A2,eio(p2),1.4));paq.rotation.y=Math.PI/4+Math.sin(t*5)*.3}
  const on=t>=T.corre+.7;vis.userData.pant.material.color.set(on?'#7fe0a0':'#7fd6ff');vis.userData.pant.material.emissive.set(on?'#3fa463':'#7fd6ff');
  const pb=pvis.userData.ban;pb.visible=t>=T.copiaba+.7;if(pb.visible)brota(pb,t,T.copiaba+.7,.45);
  pvis.userData.av.material=mat(t>=T.copiaba+.7?'#d9483b':'#f0d0a8');
  // Servicio Secreto: llegan las camionetas, se abre la puerta y entran los agentes
  suvs.forEach((u,i)=>{const p=eo(k(t,T.servicio-.2+i*.25,1.3));en4(u.v,u.s,u.f+(1-p)*14);u.v.visible=t>=T.servicio-.2+i*.25;
    const fl=Math.sin(t*16+i)>0;u.v.userData.rojo.material.emissiveIntensity=fl?2.6:.2;u.v.userData.azul.material.emissiveIntensity=fl?.2:2.6});
  casa.userData.puerta.rotation.y=-eio(k(t,T.allano,.5))*1.4;
  agentes.forEach((a,i)=>{const t0=T.allano-.2+i*.2,p=eio(k(t,t0,1.3));a.visible=t>=t0;const u=suvs[i%2];
    const s0=u.s+(i<2?-.4:.4),f0=u.f-1.5,s1=ZC-.6+i*.4,f1=1.3+(i%2)*.5;en4(a,s0+(s1-s0)*p,f0+(f1-f0)*p);a.rotation.y=Math.PI/4});
  M.luz(1-.3*k(t,T.servicio-.3,.6)*(1-k(t,T.enero-.4,.6)));
  // juzgado: el mazo golpea al «culpable» y al «condenaron»
  const golpe=t0=>{const d=t-t0;return d<0?0:d<.18?d/.18:Math.max(0,1-(d-.18)/.5)};
  mz.brazo.rotation.z=-.9+.9*Math.max(golpe(T.culpable-.15),golpe(T.condenaron-.1));
  // 20 años: aparece y luego queda colgado (suspendido)
  g20.visible=t>=T.a20-.15;if(g20.visible){const s=Math.max(.0001,eb(k(t,T.a20-.15,.45)));g20.scale.setScalar(s)}
  const sube=eio(k(t,T.suspendida-.15,1.0));const [gx,,gz]=P4(ZD,3.4);g20.position.set(gx,.2+sube*3.2,gz);
  cab20.forEach(c=>c.visible=t>=T.suspendida-.15);g20.rotation.z=t>=T.suspendida+.6?Math.sin((t-T.suspendida-.6)*2.4)*.05*(1-k(t,T.suspendida+.6,3)):0;
  // banda: el texto crudo entra, la compuerta lo escapa y sale como texto
  const pa=k(t,T.escriba-.2,T.escapalo-T.escriba+.2),pbb=k(t,T.escapalo,T.texto+.6-T.escapalo);
  gcr.visible=t>=T.escriba-.2&&t<T.escapalo;if(gcr.visible){en4(gcr,ZE-4.4+pa*4.4,1,.56);brota(gcr,t,T.escriba-.2,.35)}
  gli.visible=t>=T.escapalo&&t<T.texto+.6;if(gli.visible)en4(gli,ZE+pbb*4.4,1,.56);
  gptx.visible=t>=T.texto+.6;if(gptx.visible)brota(gptx,t,T.texto+.6,.4);
};
""".replace('__T__', json.dumps(T)).replace('__ZB__', str(ZB)).replace('__ZC__', str(ZC)).replace('__ZD__', str(ZD)).replace('__ZE__', str(ZE))

PAU0, PAU1 = T['no'] + .25, T['y2006'] - .1
MODOS = [(S_INI, 'PLAY'), (T['h20'] - .1, 'FF'), (T['corrido'] + .3, 'PLAY'), (PAU0, 'PAUSE'), (PAU1, 'PLAY'), (T['si'] - .1, 'REC')]
FECHAS = [(S_INI, 'OCT. 04 2005'), (T['h20'] + .5, 'OCT. 05 2005'), (PAU1 + .05, '2006'), (T['enero'] - .05, 'ENE. 2007')]
WARPS = [(PAU0, PAU1, 'pausa')]
KW = dict(cap=CAP, modos=MODOS, fechas=FECHAS, warps=WARPS)
GL = lambda *ts: [(t, .28, .6) for t in ts]

# coordenadas 3D para las etiquetas
AMIGO, TU, SAMY = P(-3, 6, .9), P(0, 6, .9), P(0, -7.2, 3.4)
SAMY0 = P(0, -7.2, .8)
NAV, VIS, PVIS = P(ZB + 1.6, -1.2, 1.2), P(ZB, 3.6, 1.1), P(ZB + 3.4, 3.6, 1.0)
CASA, JUZ, G20 = P(ZC, -.5, 3.4), P(ZD, -1.5, 4.2), P(ZD, 3.4, 4.6)
GATE, PFIN = P(ZE, 1, 3.0), P(ZE + 6.3, 1, .9)


def p01():
    S0, S1 = S_INI, T['propio'] - .35; A.nueva(S0)
    b = (capitulo(S_INI, T['card1'], 4, 'Samy is my hero', 'MYSPACE · 2005')
         + nr('IMAGINA ESTO', 66, 180, 56, T['imagina'], S1, color=ORO, cls='ol')
         + tt('ESTÁS EN MYSPACE', 60, 250, 96, T['myspace'] - .1, S1, cls='ol')
         + caja('ENTRAS AL PERFIL DE UN AMIGO', 64, 380, T['perfil1'] - .2, S1, fx='flip', cls='tt', st='font-size:50px')
         + caja('NO LE DAS CLIC A NADA', 64, 490, T['clic'] - .3, S1, fx='flip', cls='rojo tt', st='font-size:50px')
         + nr('SOLO LO VES', 66, 610, 60, T['ves'] - .15, S1, cls='ol')
         + pin(T['amigo'] + .1, S1, AMIGO, 'TU AMIGO', 'su perfil', dx=200, dy=-200, ac=CIAN))
    return A.pagina(S0, S1, b, MUNDO, glitches=A.g_capitulo(S_INI, T['card1']) + GL(T['perfil1'] - .35), **KW)


def p02():
    S0, S1 = T['propio'] - .35, T['sin'] - .15; A.nueva(S0)
    b = (nr('Y EN TU PROPIO PERFIL APARECE…', 66, 180, 56, T['propio'] - .1, S1, cls='ol')
         + vt('"but most of all,<br>samy is my hero"', 66, 270, 92, T['but'] - .1, S1, color=ORO, r=18,
              st='background:rgba(0,0,0,.78);padding:12px 26px')
         + caja('O SEA: «PERO SOBRE TODO,<br>SAMY ES MI HÉROE»', 64, 520, T['osea'] - .05, S1, fx='flip', cls='tt',
                st='font-size:48px;line-height:1.05;white-space:normal', w=1000)
         + pin(T['aparece'], S1, TU, 'TÚ', 'tu perfil', dx=210, dy=-210, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['propio'] - .3), **KW)


def p03():
    S0, S1 = T['sin'] - .15, T['esto'] - .2; A.nueva(S0)
    b = (tt('SIN SABERLO…', 60, 180, 96, T['sin'], T['ahora'] - .1, cls='ol')
         + caja('SOLICITUD DE AMISTAD ENVIADA ✓', 64, 310, T['solicitud'] - .2, T['ahora'] - .1, fx='flip', cls='tt', st='font-size:50px')
         + nr('PARA: UN TAL SAMY', 66, 420, 58, T['tal'] - .1, T['ahora'] - .1, color=ORO, cls='ol')
         + pin(T['solicitud'], T['ahora'] - .1, SAMY0, 'SAMY', 'solicitudes', dx=230, dy=-120, ac=ORO)
         + tt('TUS AMIGOS…', 60, 180, 96, T['amigos'] - .1, S1, cls='ol')
         + nr('LES PASA LO MISMO', 66, 310, 58, T['mismo'] - .25, S1, cls='ol')
         + caja('LUEGO A SUS AMIGOS', 64, 400, T['luego'] - .1, S1, fx='flip', cls='tt', st='font-size:50px')
         + caja('Y A LOS AMIGOS DE SUS AMIGOS', 64, 510, T['amigos3'] - .3, S1, fx='flip', cls='rojo tt', st='font-size:50px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['sin'] - .35, T['ahora'] - .25), **KW)


def p04():
    S0, S1 = T['esto'] - .2, T['aqui'] - .15; A.nueva(S0)
    b = (nr('ESTO LO HIZO', 66, 180, 56, T['esto'], T['cuando'] - .15, cls='ol')
         + tt('SAMY KAMKAR', 60, 250, 110, T['kamkar'] - .5, T['cuando'] - .15, color=ORO, cls='ol')
         + caja('ES UN GUSANO XSS', 64, 400, T['gusano'] - .2, T['cuando'] - .15, fx='flip', cls='rojo tt', st='font-size:56px')
         + pin(T['kamkar'] - .3, T['cuando'] - .15, SAMY, 'SAMY KAMKAR', 'el autor', dx=240, dy=-90, ac=ORO)
         + nr('XSS: ALGUIEN LOGRA', 66, 180, 56, T['cuando'], S1, cls='ol')
         + caja('METER CÓDIGO EN UNA PÁGINA', 64, 260, T['codigo'] - .4, S1, fx='flip', cls='tt', st='font-size:52px')
         + caja('Y CORRE EN EL NAVEGADOR<br>DE QUIEN LA VISITA', 64, 370, T['corre'] - .15, S1, fx='flip', cls='rojo tt',
                st='font-size:52px;line-height:1.05;white-space:normal', w=900)
         + vt('&lt;script&gt; … &lt;/script&gt;', 66, 560, 64, T['codigo'], S1, color=VERDE, r=30, st='background:rgba(0,0,0,.78);padding:10px 22px')
         + pin(T['pagina'] - .1, S1, NAV, 'PERFIL INFECTADO', 'código escondido', dx=160, dy=-170, ac=ROJO)
         + pin(T['navegador'] - .1, S1, VIS, 'VISITANTE', 'su navegador', dx=200, dy=120, ac=CIAN))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['esto'] - .25, T['cuando'] - .45), **KW)


def p05():
    S0, S1 = T['aqui'] - .15, T['wiki'] - .2; A.nueva(S0)
    b = (nr('CUANDO VEÍAS EL PERFIL INFECTADO…', 66, 180, 56, T['aqui'], T['h20'] - .15, cls='ol')
         + caja('EL CÓDIGO SE COPIABA A TU PERFIL', 64, 270, T['copiaba'] - .3, T['h20'] - .15, fx='flip', cls='rojo tt', st='font-size:52px')
         + nr('Y LA CADENA SEGUÍA Y SEGUÍA', 66, 390, 58, T['cadena'] - .1, T['h20'] - .15, color=ORO, cls='ol')
         + pin(T['copiaba'] + .6, T['cadena'] - .45, PVIS, 'SU PERFIL', 'infectado', dx=230, dy=-160, ac=ROJO)
         + tt('EN 20 HORAS', 60, 180, 100, T['h20'] - .05, S1, cls='ol')
         + nr('MÁS DE', 66, 320, 60, T['millon'] - .4, S1, color=ORO, cls='ol')
         + num([[T['h20'], 1], [T['h20'] + .05, 1_000_000, round(T['millon'] + .5 - T['h20'], 2)]], 52, 380, 170, T['h20'] + .1, S1,
               f='c', color=ROJO, cls='tt ca ol')
         + nr('PERSONAS YA LO HABÍAN CORRIDO', 66, 590, 58, T['personas'] - .1, S1, cls='ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['cadena'] - .45), **KW)


def p06():
    S0, S1 = T['wiki'] - .2, T['pues'] - .12; A.nueva(S0)
    b = (nr('SEGÚN WIKIPEDIA', 66, 180, 56, T['wiki'] - .05, T['inofensivo'] - .2, color=ORO, cls='ol')
         + tt('EL VIRUS QUE MÁS RÁPIDO<br>SE HA PROPAGADO', 60, 250, 84, T['rapido'] - .5, T['inofensivo'] - .2, cls='ol', st='line-height:1')
         + nr('EN LA HISTORIA', 66, 440, 60, T['historia'] - .15, T['inofensivo'] - .2, cls='ol')
         + caja('BASTANTE INOFENSIVO', 64, 180, T['inofensivo'] - .25, S1, fx='flip', cls='tt', st='font-size:52px;--c1:#2f9b55;--c2:#0d5a2a')
         + vt('&gt; PONÍA LA FRASE<br>&gt; MANDABA SOLICITUD', 66, 300, 64, T['ponia'] - .1, S1, color='#fff', r=30,
              st='background:rgba(0,0,0,.78);padding:10px 22px')
         + tt('TODO QUEDÓ EN BROMA…', 60, 480, 84, T['broma'] - .5, S1, cls='ol')
         + tt('¿NO?', 60, 590, 130, T['no'] - .05, S1, color=ORO, cls='ol')
         + pin(T['inofensivo'], S1, TU, 'SAMY IS MY HERO', 'solo eso', dx=200, dy=-210, ac=ORO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['inofensivo'] - .45), **KW)


def p07():
    S0, S1 = T['pues'] - .12, T['condenaron'] - .15; A.nueva(S0)
    b = (tt('PUES NO.', 60, 180, 130, S0 + .05, T['y2006'] - .1, color=ROJO, cls='ol')
         + tt('2006', 60, 180, 110, T['y2006'] - .05, T['enero'] - .15, color=ORO, cls='ol')
         + nr('EL SERVICIO SECRETO DE ESTADOS UNIDOS', 66, 310, 52, T['servicio'] - .1, T['enero'] - .15, cls='ol', w=1240)
         + caja('LE ALLANÓ LA CASA A KAMKAR', 64, 390, T['allano'] - .15, T['enero'] - .15, fx='flip', cls='rojo tt', st='font-size:54px')
         + pin(T['casa'] - .2, T['enero'] - .15, CASA, 'CASA DE KAMKAR', '', dx=200, dy=-140, ac=ROJO)
         + tt('ENERO 2007', 60, 180, 110, T['enero'] - .05, S1, color=ORO, cls='ol')
         + nr('SE DECLARÓ CULPABLE', 66, 310, 60, T['culpable'] - .3, S1, cls='ol')
         + caja('DE UN DELITO GRAVE', 64, 400, T['grave'] - .35, S1, fx='flip', cls='rojo tt', st='font-size:58px')
         + pin(T['culpable'] - .2, S1, JUZ, 'CORTE', 'culpable', dx=220, dy=-120, ac=ORO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['y2006'] - .3, T['enero'] - .45), **KW)


def p08():
    S0, S1 = T['condenaron'] - .15, T['condena'] - .65; A.nueva(S0)
    b = (nr('LO CONDENARON A', 66, 180, 56, T['condenaron'], S1, cls='ol')
         + tt('3 AÑOS', 60, 250, 120, T['tres'] - .1, S1, color=ORO, cls='ol')
         + nr('DE LIBERTAD CONDICIONAL', 66, 400, 58, T['libertad'] - .1, S1, cls='ol')
         + caja('+ 90 DÍAS DE SERVICIO COMUNITARIO', 64, 500, T['d90'] - .25, S1, fx='flip', cls='tt', st='font-size:48px')
         + caja('+ PAGAR ENTRE 15 Y 20 MIL DÓLARES', 64, 610, T['pagar'] - .2, S1, fx='flip', cls='rojo tt', st='font-size:48px')
         + nr('PARA REPARAR EL DAÑO', 66, 730, 50, T['reparar'] - .1, S1, cls='ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['d90'] - .45), **KW)


def p09():
    S0, S1 = T['condena'] - .65, T['escapalo'] + .7; A.nueva(S0)
    b = (nr('Y LE DIERON UNA CONDENA DE', 66, 180, 56, T['condena'] - .5, T['si'] - .2, cls='ol')
         + tt('20 AÑOS', 60, 250, 150, T['a20'] - .05, T['si'] - .2, color=ROJO, cls='ol')
         + caja('…PERO AL FINAL FUE SUSPENDIDA', 64, 440, T['suspendida'] - .35, T['si'] - .2, fx='flip', cls='oro tt', st='font-size:52px;color:#2a1600')
         + pin(T['suspendida'] + .4, T['si'] - .2, G20, 'SUSPENDIDA', '', dx=230, dy=-60, ac=ORO)
         + leccion(T['si'] - .1, S1, 'SI TU APLICACIÓN DEJA QUE EL USUARIO ESCRIBA ALGO QUE LUEGO VEN OTROS…', etiqueta='LECCIÓN')
         + caja('NO CONFÍES EN ESO', 64, 470, T['confies'] - .15, S1, fx='flip', cls='rojo tt', st='font-size:56px')
         + vt('LÍMPIALO + ESCÁPALO', 66, 590, 70, T['limpialo'] - .1, S1, color=VERDE, r=26, st='background:rgba(0,0,0,.78);padding:10px 22px')
         + pin(T['escriba'], S1, P(ZE - 6.2, 1.2, 1.4), 'USUARIO', 'escribe', dx=140, dy=170, ac=CIAN))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['si'] - .45), **KW)


def p10():
    S0, S1 = T['escapalo'] + .7, S_FIN; A.nueva(S0)
    b = (leccion(S0, T['porque'] - .15, 'QUE SE MUESTRE COMO TEXTO Y NUNCA CORRA COMO CÓDIGO', etiqueta='LECCIÓN', fx='cut')
         + vt('&lt;script&gt;&nbsp;&nbsp;→ texto ✓', 66, 420, 64, T['texto'] - .1, T['porque'] - .15, color=VERDE, r=30,
              st='background:rgba(0,0,0,.78);padding:10px 22px')
         + pin(T['escapalo'] + .8, T['porque'] - .15, GATE, 'ESCAPAR', 'se ve, no corre', dx=200, dy=-120, ac=VERDE)
         + pin(T['texto'] + .6, T['porque'] - .15, PFIN, 'LO QUE VEN OTROS', 'solo texto', dx=-60, dy=-230, ac=CIAN)
         + nr('PORQUE UN XSS QUE SE COPIA SOLO', 66, 180, 56, T['porque'], S1, cls='ol')
         + tt('SE ESPARCE MÁS RÁPIDO', 60, 250, 100, T['esparce'] - .15, S1, color=ROJO, cls='ol')
         + caja('QUE TU ARREGLO', 64, 390, T['arreglo'] - .3, S1, fx='flip', cls='tt', st='font-size:60px;--c1:#2f9b55;--c2:#0d5a2a'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['texto'] - .45, T['porque'] - .25), **KW)


PAGINAS = [('c4-01', S_INI, T['propio'] - .35, p01), ('c4-02', T['propio'] - .35, T['sin'] - .15, p02),
           ('c4-03', T['sin'] - .15, T['esto'] - .2, p03), ('c4-04', T['esto'] - .2, T['aqui'] - .15, p04),
           ('c4-05', T['aqui'] - .15, T['wiki'] - .2, p05), ('c4-06', T['wiki'] - .2, T['pues'] - .12, p06),
           ('c4-07', T['pues'] - .12, T['condenaron'] - .15, p07), ('c4-08', T['condenaron'] - .15, T['condena'] - .65, p08),
           ('c4-09', T['condena'] - .65, T['escapalo'] + .7, p09), ('c4-10', T['escapalo'] + .7, S_FIN, p10)]

if __name__ == '__main__':
    A.escribe(CAP, PAGINAS)
