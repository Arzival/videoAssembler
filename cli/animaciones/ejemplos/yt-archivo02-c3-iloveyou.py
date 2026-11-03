"""YouTube · Archivo #02 «5 hackeos que cambiaron internet» · capítulo Nº 3: ILOVEYOU (333.6–475.8 s).
Estilo VHS + Maqueta horizontal (archivo_largo.py). Diorama en fila: tu PC del 2000 (CRT con la bandeja de entrada y el
adjunto LOVE-LETTER-FOR-YOU.TXT.vbs), la red de contactos por donde se reenvía solo, el sobre «CARTA» de donde sale alguien
que se mete a tu casa, el caballo de Troya junto a tus archivos, la fila de 10 computadoras (una infectada) con la pila de
billetes, AMA Computer College en Filipinas, el tribunal sin condena y el panel «Opciones de carpeta» de Windows.
La cinta: MAY. 04 2000, ❚❚ PAUSE en «Pero ojo» (el archivo no era .txt), JUN. 2000 en la ley y ● REC en la lección.
Piezas 3D propias: cli/animaciones/maqueta_piezas/c3-iloveyou.js.
Uso: python3 cli/animaciones/ejemplos/yt-archivo02-c3-iloveyou.py [c3-01 c3-02 …]
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ya2
from ya2 import A
from archivo_largo import el, tt, nr, vt, num, caja, pin, cintillo, leccion, perdidas, capitulo, W, frase, ROJO, ORO, CIAN, AMBAR

CAP = 'c3-iloveyou'
S_INI, S_FIN = ya2.CAPS['c3_iloveyou']
T = dict(ahora=W('ahora', 333.6), mayo=W('mayo', 334), abres=W('abres', 337), asunto=W('asunto', 338.8), love=W('love', 339.5),
         manda=W('manda', 341), trae=W('trae', 342.5), adjunta=W('adjunta', 343.5), txt=W('txt', 346), texto=W('texto', 347.5),
         dano=W('dano', 348.5), abres2=W('abres', 350.8), ojo=W('pero', 351.5), noterm=W('no', 353.4), terminaba2=W('terminaba', 356),
         vbs=W('.txt.vbs', 357.5), extension=W('extension', 361.5), despues=W('despues', 362.9), windows=W('windows', 364.7),
         script=W('script,', 367.9), corre=W('corre', 371), viste=W('viste', 374), porque=W('porque', 374.4), ocultar=W('ocultar', 377.6),
         conocidos=W('conocidos', 380.8), ultima=W('ultima', 382), peligrosa=W('peligrosa', 383), sobre=W('sobre', 386.5),
         carta=W('carta', 387.5), dentro=W('dentro', 388), mete=W('mete', 389.3), abrirlo=W('abrirlo', 390.9), contactos=W('contactos', 393.7),
         siguiente=W('siguiente', 395.3), confianza=W('confianza', 397.6), sobreescribia=W('sobreescribia', 399.3), bajar=W('bajar', 401.5),
         troyano=W('troyano', 403), contrasenas=W('contrasenas', 404.2), troyano2=W('troyano', 405.5), disfraza=W('disfraza', 407),
         normal=W('normal', 407.7), estima=W('estima', 410.3), p10=W('10%', 411.8), internet=W('internet', 414.5), asies=W('asi', 415.7),
         una=W('una', 417), diez=W('diez', 418.3), danos=W('danos', 420), m10=W('10', 422), dolares=W('dolares', 423.5),
         creo=W('creo', 424.9), onel=W('onel', 425.2), filipinas=W('filipinas', 426.5), dejado=W('dejado', 428.3), ama=W('ama computer', 429.6),
         creia=W('creia', 431.7), derecho=W('derecho', 433.8), acusaron=W('acusaron', 435.5), encima=W('encima', 438.5), pues=W('pues', 439.6),
         fiscales=W('fiscales', 440.6), retiraron=W('retiraron', 441.2), junio=W('junio', 443.4), estrada=W('estrada', 445.2),
         ley=W('ley', 446.2), pero=W('pero', 448.2), atras=W('atras', 449.9), guzman=W('guzman', 451.3), asi2=W('asi', 452.8),
         condena=W('condena', 455.9), claro=W('claro', 458.2), culpa=W('culpa', 459.1), clic=W('clic', 461), configurado=W('configurado', 463),
         asi3=W('asi', 464.7), disenas=W('disenas', 465.2), cuida=W('cuida', 467), defecto=W('defecto', 468.2), ocultar2=W('ocultar', 469.2),
         correr=W('correr', 470.2), comodo=W('comodo', 472.5), hasta=W('hasta', 473.5), aprovecha=W('aprovecha', 474.6))
T['card1'] = 336.9
PAU0, PAU1 = T['ojo'] - .05, T['terminaba2'] - .05            # ❚❚ «Pero ojo»: el archivo no terminaba en .txt
REC0 = T['asi3'] - .1


def P(s, f, y=0.0):
    r = .70710678
    return [round((s + f) * r, 3), y, round((f - s) * r, 3)]


# zonas del diorama (s): A tu PC · B contactos · C sobre y casa · D troyano · E 10 PCs · F Filipinas · G tribunal · H opciones
ZA, ZB, ZC, ZD, ZE, ZF, ZG, ZH = 0, 16, 32, 48, 64, 80, 96, 112

MUNDO = r"""
const {caja,cil,cono,bola,grupo,letrero,persona,cable,avanza,crece,hunde,vive,brota,cae,oscila,k,eo,eio,eb,h,brillo,sombra,sobre}=M;
const T=__T__;
const Z=__Z__;
add3(caja(320,.4,320,'#ddd6c8',0,-.4,0));
// ---------------- A · tu PC del 2000
const BANDEJA={txt:'BANDEJA DE ENTRADA\n> ILOVEYOU\n  Re: junta lunes\n  Fotos del viaje',barra:'#0a246a',bg:'#f4f1ea',fg:'#1d1d1d'};
const ADJ={txt:'ILOVEYOU\nAdjunto:\nLOVE-LETTER-FOR-YOU.TXT',barra:'#0a246a',bg:'#f4f1ea',fg:'#1d1d1d'};
const ADJV={txt:'ILOVEYOU\nAdjunto:\nLOVE-LETTER-FOR-YOU.TXT.vbs',barra:'#0a246a',bg:'#f4f1ea',fg:'#b3121f'};
const INF={txt:'WSCRIPT.EXE\nENVIANDO A\nTODOS TUS CONTACTOS…',bg:'#6a0b12',fg:'#ffd6d6'};
const yo=pc3([BANDEJA,ADJ,ADJV,INF],{persona:null});en3(yo.g,Z.A,0);yo.g.rotation.y=Math.PI/4;yo.g.userData.s=1.6;add3(yo.g);
// ---------------- B · tus contactos (la carta se reenvía sola)
const centro=pc3([INF],{persona:null});en3(centro.g,Z.B,0);centro.g.rotation.y=Math.PI/4;add3(centro.g);
const NC=7,RC=3.6;
const cont=[...Array(NC)].map((_,i)=>{const a=-Math.PI*.95+i/(NC-1)*Math.PI*1.9;const s=Z.B+Math.cos(a)*RC,f=Math.sin(a)*RC*.8;
  const p=pc3([{txt:'ILOVEYOU',barra:'#0a246a',bg:'#f4f1ea',fg:'#1d1d1d'},INF],{persona:['#f0d9a8','#bcd3e6','#e8e2d6','#d9c2e6'][i%4]});
  en3(p.g,s,f);p.g.rotation.y=Math.PI/4;p.g.userData.s=.8;add3(p.g);
  const c=cable([P3(Z.B,0,.9),P3((Z.B+s)/2,f/2,1.6),P3(s,f,.9)],.05,'#2f3237');M.scene.add(c);
  const sb=sobre('#f4f1ea');M.scene.add(sb);sb.visible=false;sb.userData.s=1.3;
  return {p,c,sb,s,f}});
// segunda ola: de un contacto a sus contactos
const ext=[0,1,2].map(i=>{const b=cont[5];const s=b.s+1.6+i*1.4,f=b.f+2.6-i*1.3;const p=pc3([INF],{persona:'#e8e2d6'});en3(p.g,s,f);p.g.rotation.y=Math.PI/4;p.g.userData.s=.65;add3(p.g);
  const c=cable([P3(b.s,b.f,.8),P3((b.s+s)/2,(b.f+f)/2,1.4),P3(s,f,.7)],.04,'#2f3237');M.scene.add(c);const sb=sobre('#f4f1ea');M.scene.add(sb);sb.visible=false;return {p,c,sb}});
// ---------------- C · el sobre «CARTA» y la casa
const sg=sobreG3('CARTA');en3(sg.g,Z.C-2,.6);sg.g.rotation.y=Math.PI/4;add3(sg.g);
const casa=casa3();en3(casa,Z.C+2.4,-.6);casa.rotation.y=Math.PI/4;add3(casa);
const intruso=persona('#2b2e35');M.scene.add(sombra(intruso));intruso.visible=false;
const ojos=letrero('?!',{w:.5,h:.5,bg:'#d9483b',fg:'#f6f3ec',grosor:.08});const ojg=grupo(0,0,0,ojos);ojg.userData.s=1;M.scene.add(ojg);ojg.visible=false;
// ---------------- D · el troyano y tus archivos
const archivos=[...Array(6)].map((_,i)=>{const a=letrero(['FOTOS','TAREA','MP3','CARTA','DOC','JPG'][i],{w:.8,h:1,bg:'#f7f4ee',fg:'#22252b',grosor:.06});
  const g=grupo(0,0,0,a);en3(g,Z.D-3+(i%3)*1.0,1.2+Math.floor(i/3)*1.1);g.rotation.y=Math.PI/4;g.userData.s=1;add3(g);return g});
const cab=caballo3();en3(cab,Z.D+1.6,-.4);cab.rotation.y=Math.PI/4;add3(cab);
const disfraz=letrero('PROGRAMA\nNORMAL ✓',{w:1.6,h:.7,bg:'#f6f3ec',fg:'#1f6b3d',grosor:.05,marco:'#1f6b3d'});disfraz.position.set(0,1.0,.42);cab.add(disfraz);
const claves=[0,1,2].map(i=>{const l=letrero('****',{w:.7,h:.32,bg:'#ffcf3a',fg:'#2a1600',grosor:.05});const g=grupo(0,0,0,l);g.userData.s=1;M.scene.add(g);g.visible=false;return g});
// ---------------- E · una de cada diez
const fila=[...Array(10)].map((_,i)=>{const p=pc3([{txt:'',bg:'#1f3f8f'},INF],{persona:null});en3(p.g,Z.E-3.2+(i%5)*1.6,(i<5?-.9:.9));p.g.rotation.y=Math.PI/4;p.g.userData.s=.9;add3(p.g);return p});
const IX=7;
const alarma=letrero('!',{w:.5,h:.5,bg:'#d9483b',fg:'#f6f3ec',grosor:.1});const alg=grupo(0,0,0,alarma);alg.userData.s=1;M.scene.add(alg);alg.visible=false;
const pila=[0,1,2].map(i=>{const b=billetes3(5+i*2);en3(b,Z.E+4.6+i*.9,-2.2+i*.5);b.rotation.y=Math.PI/4+i*.2;b.userData.s=.7;add3(b);return b});
// ---------------- F · Filipinas: AMA Computer College y el cuarto de Onel
const ama=edificio3('AMA COMPUTER\nCOLLEGE','#ece7dd',3.6,2.6,2.4,'#f6f3ec','#1f3f8f');en3(ama,Z.F-1.8,-1.2);ama.rotation.y=Math.PI/4;add3(ama);
const cartel=grupo(0,0,0,cil(.06,1.4,'#6c727c',-.9,0,0,6),cil(.06,1.4,'#6c727c',.9,0,0,6));
{const l=letrero('FILIPINAS',{w:2.2,h:.5,bg:'#f6f3ec',fg:'#22252b',grosor:.08});l.position.y=1.2;cartel.add(l)}
en3(cartel,Z.F-2,2.2);cartel.rotation.y=Math.PI/4;cartel.userData.s=1;add3(cartel);
const onel=pc3([{txt:'C:\\> _',bg:'#0b0f0b',fg:'#7fe0a0'}],{persona:'#c8a07a'});en3(onel.g,Z.F+2.4,.6);onel.g.rotation.y=Math.PI/4;onel.g.userData.s=1.2;add3(onel.g);
const mundo=grupo(0,0,0,bola(.6,'#3d7cc9',0,.6,0,2),bola(.25,'#69a35a',.3,.85,.35,1),bola(.2,'#69a35a',-.3,.4,.4,1));
const anillo=new THREE.Mesh(new THREE.TorusGeometry(.85,.03,6,64),brillo('#ffcf3a',.8));anillo.position.y=.6;anillo.rotation.x=Math.PI/2.4;mundo.add(anillo);
en3(mundo,Z.F+2.4,.6,2.1);mundo.userData.s=1;M.scene.add(sombra(mundo));
// ---------------- G · el tribunal
const trib=tribunal3();en3(trib,Z.G,-.8);trib.rotation.y=Math.PI/4;add3(trib);
const acus=letrero('ACUSADO',{w:1.6,h:.44,bg:'#22252b',fg:'#f6f3ec',grosor:.06});const acg=grupo(0,0,0,acus);en3(acg,Z.G-2.6,1.6,0);acg.rotation.y=Math.PI/4;acg.userData.s=1;add3(acg);
const sello=letrero('CARGOS\nRETIRADOS',{w:2.0,h:1.0,bg:'#f6f3ec',fg:'#d9483b',grosor:.08,marco:'#d9483b'});const seg=grupo(0,0,0,sello);en3(seg,Z.G-2.6,1.6,0);seg.rotation.y=Math.PI/4;seg.userData.s=1;add3(seg);
const ley=letrero('LEY DE COMERCIO\nELECTRÓNICO\n— JUNIO —',{w:1.5,h:1.9,bg:'#f7f4ee',fg:'#22252b',fam:'Manrope',peso:800,grosor:.04});const leg=grupo(0,0,0,ley);en3(leg,Z.G+2.8,1.0,0);leg.rotation.y=Math.PI/4;leg.userData.s=1;add3(leg);
const flecha=grupo(0,0,0,caja(1.4,.18,.18,'#d9483b',.3,0,0));{const c=cono(.3,.5,'#d9483b',-.6,.09,0,4);c.rotation.z=Math.PI/2;c.position.set(-.45,.09,0);flecha.add(c)}
const tache=letrero('✗',{w:.6,h:.6,bg:'#d9483b',fg:'#f6f3ec',grosor:.08});tache.position.set(.2,.35,.1);flecha.add(tache);
en3(flecha,Z.G+2.8,1.0,2.2);flecha.rotation.y=Math.PI/4;flecha.userData.s=1;M.scene.add(sombra(flecha));
const sinc=letrero('SIN CONDENA',{w:2.6,h:.6,bg:'#22252b',fg:'#ffcf3a',grosor:.08});const scg=grupo(0,0,0,sinc);en3(scg,Z.G,1.9,0);scg.rotation.y=Math.PI/4;scg.userData.s=1;add3(scg);
// ---------------- H · Opciones de carpeta (los valores por defecto)
const op=opciones3(['Ocultar las extensiones de archivo\npara tipos de archivo conocidos','Ejecutar scripts sin preguntar']);
en3(op.g,Z.H,-.6);op.g.rotation.y=Math.PI/4;op.g.userData.s=1;add3(op.g);
const usu=pc3([ADJ,INF]);en3(usu.g,Z.H-3.4,1.2);usu.g.rotation.y=Math.PI/4;usu.g.userData.s=1.2;add3(usu.g);const usuario=usu.g;
const colado=persona('#2b2e35');M.scene.add(sombra(colado));colado.visible=false;

const C=(s,f,Z,o={})=>{const [x,,z]=P3(s-Z*(o.dx??.75),f);return {x,y:o.y??1.4,z,Z,az:45,el:o.el??30}};
M.camara([[0,C(Z.A,0,3.2,{y:1.4})],
 [T.abres-.2,C(Z.A,0,2.3,{y:1.45,dx:.5}),1.2],
 [T.ojo-.1,C(Z.A,0,1.7,{y:1.5,dx:.5}),.6],
 [T.extension-.3,C(Z.A,0,2.4,{y:1.4,dx:.5}),1.0],
 [T.viste-.35,C(Z.H,-.6,3.4,{y:1.7,dx:.8}),1.4],
 [T.ultima-.3,C(Z.A,0,2.0,{y:1.5,dx:.5}),1.2],
 [T.sobre-.4,C(Z.C+.4,.3,3.4,{y:1.1,dx:.3}),1.3],
 [T.abrirlo-.4,C(Z.B+1,0,4.8,{y:1.0,dx:.95}),1.3],
 [T.siguiente-.2,C(Z.B+2.5,1,5.4,{y:1.0,dx:1.0}),1.4],
 [T.sobreescribia-.4,C(Z.D,0,4.0,{y:1.4}),1.3],
 [T.estima-.4,C(Z.E,0,4.4,{y:1.0,dx:.8}),1.3],
 [T.danos-.3,C(Z.E+3,-.4,4.0,{y:1.0,dx:.8}),1.1],
 [T.creo-.3,C(Z.F,0,4.6,{y:1.6}),1.3],
 [T.acusaron-.3,C(Z.G,.2,4.6,{y:1.8}),1.3],
 [T.junio-.2,C(Z.G+2,.4,4.0,{y:1.8,dx:.8}),1.1],
 [T.claro-.3,C(Z.H-1.6,.4,3.6,{y:1.5,dx:.75}),1.3],
 [T.configurado-.4,C(Z.H,-.6,3.4,{y:1.7,dx:.8}),1.3],
 [T.hasta-.2,C(Z.H-.8,0,4.2,{y:1.6,dx:.8}),1.0]]);

const pos=(o,p)=>o.position.set(p[0],p[1],p[2]);
return t=>{
  // A · bandeja → adjunto .txt → .vbs → otra vez .txt (oculto) → infectado
  vive(yo.g,t,-1);
  let sA=0;if(t>=T.adjunta-.2)sA=1;if(t>=T.vbs)sA=2;if(t>=T.ultima-.1)sA=1;if(t>=T.abrirlo-.1)sA=3;
  yo.ver(sA);
  // B · el gusano se reenvía a todos tus contactos
  vive(centro.g,t,T.abrirlo-.6);
  cont.forEach((o,i)=>{vive(o.p.g,t,T.abrirlo-.5+i*.06);const t0=T.abrirlo+.6+i*.25,d=1.1,u=k(t,t0,d);
    avanza(o.c,eio(k(t,T.abrirlo-.2+i*.05,.6)));o.sb.visible=t>=t0&&u<1;if(o.sb.visible){const p=o.c.userData.curva.getPoint(u);o.sb.position.set(p.x,p.y+.12,p.z);o.sb.rotation.y=t*3}
    o.p.ver(t>=t0+d?1:0)});
  ext.forEach((o,i)=>{vive(o.p.g,t,T.siguiente-.4+i*.08);const t0=T.siguiente+.4+i*.3,d=1.0,u=k(t,t0,d);avanza(o.c,eio(k(t,T.siguiente-.2,.6)));
    o.sb.visible=t>=t0&&u<1;if(o.sb.visible){const p=o.c.userData.curva.getPoint(u);o.sb.position.set(p.x,p.y+.12,p.z)}o.p.ver(t>=t0+d?0:-1)});
  // C · el sobre se abre y alguien se mete a tu casa
  vive(sg.g,t,T.sobre-.5);vive(casa,t,T.sobre-.35);
  sg.bis.rotation.x=-2.3*eio(k(t,T.dentro-.1,.5));
  const [sx,,sz]=P3(Z.C-2,.6),[cx,,cz]=P3(Z.C+2.4,.2);const ui=k(t,T.dentro+.35,1.4);
  intruso.visible=t>=T.dentro+.2&&ui<1;if(intruso.visible){const y=t<T.dentro+.35?eb(k(t,T.dentro+.2,.15))*.15:.12*(1-ui);intruso.position.set(sx+(cx-sx)*eio(ui),y+Math.abs(Math.sin(ui*18))*.08,sz+(cz-sz)*eio(ui))}
  ojg.visible=t>=T.mete&&t<T.abrirlo;if(ojg.visible){brota(ojg,t,T.mete);const [x,,z]=P3(Z.C+2.4,-.6);ojg.position.set(x,2.9,z);ojg.rotation.y=Math.PI/4}
  // D · sobreescribe tus archivos y llega el troyano por tus contraseñas
  archivos.forEach((g,i)=>{vive(g,t,T.sobreescribia-.6+i*.05);const roto=t>=T.sobreescribia+.3+i*.12;g.children[0].material[4].color.set(roto?'#ff8a8a':'#ffffff');g.rotation.z=roto?Math.sin(t*20+i)*.04:0});
  vive(cab,t,T.troyano-.3);brota(disfraz,t,T.disfraza);disfraz.visible=t>=T.disfraza;
  claves.forEach((g,i)=>{const t0=T.contrasenas+i*.35,u=k(t,t0,1.0);g.visible=t>=t0&&u<1&&t<T.estima;if(!g.visible)return;
    const a=P3(Z.D-2,1.8,1.4),b=P3(Z.D+1.6,-.4,2.0);g.position.set(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u+Math.sin(u*Math.PI)*1.2,a[2]+(b[2]-a[2])*u);g.rotation.y=Math.PI/4;g.scale.setScalar(1-u*.6)});
  // E · una de cada diez
  fila.forEach((p,i)=>{vive(p.g,t,T.estima-.5+i*.05,T.creo+.4);p.ver(i===IX&&t>=T.p10?1:0)});
  alg.visible=t>=T.p10&&t<T.creo;if(alg.visible){brota(alg,t,T.p10+.1);const pp=fila[IX].g.position;alg.position.set(pp.x,2.0+Math.sin(t*4)*.08,pp.z);alg.rotation.y=Math.PI/4;
    if(t>=T.una){const q=.5+.5*Math.sin((t-T.una)*12);alg.scale.setScalar(1+q*.25*(1-k(t,T.una,1.2)))}}
  pila.forEach((b,i)=>vive(b,t,T.danos+i*.18,T.creo+.4));
  // F · Filipinas
  vive(cartel,t,T.creo-.2);vive(onel.g,t,T.onel-.1);onel.ver(0);vive(ama,t,T.dejado-.2);
  vive(mundo,t,T.derecho-.3);mundo.rotation.y=t*.8;
  // G · tribunal: acusado → cargos retirados → la ley no aplica hacia atrás → sin condena
  vive(trib,t,T.acusaron-.4);
  acg.visible=t>=T.acusaron&&t<T.retiraron;if(acg.visible)brota(acg,t,T.acusaron);
  seg.visible=t>=T.retiraron;if(seg.visible){cae(seg,t,T.retiraron,0,4,.5);seg.rotation.z=-.12*k(t,T.retiraron+.3,.2)}
  vive(leg,t,T.ley-.2);
  flecha.visible=t>=T.atras-.1;if(flecha.visible){brota(flecha,t,T.atras-.1);flecha.position.y=2.2+Math.sin(t*3)*.05}
  tache.visible=t>=T.guzman-.1;
  vive(scg,t,T.condena-.2);
  // H · Opciones de carpeta: las casillas vienen prendidas de fábrica
  vive(op.g,t,T.porque-.2);vive(usuario,t,T.claro-.4);usu.ver(t>=T.clic?1:0);
  op.cas.forEach((c,i)=>{const on=t>=T.porque+.6+i*.5;c.pal.visible=on;c.caja0.material.color.set(t>=T.aprovecha&&on?'#ff8a8a':'#ffffff')});
  const uc=k(t,T.hasta+.1,1.0);colado.visible=t>=T.hasta;if(colado.visible){const a=P3(Z.H+3.2,1.8),b=P3(Z.H+.8,.9);colado.position.set(a[0]+(b[0]-a[0])*eio(uc),Math.abs(Math.sin(uc*14))*.06,a[2]+(b[2]-a[2])*eio(uc))}
  // la luz baja en la pausa y en el tribunal
  M.luz(1-.25*k(t,T.ojo,.3)*(1-k(t,T.terminaba2,.3)));
};
""".replace('__T__', json.dumps(T)).replace('__Z__', json.dumps(dict(A=ZA, B=ZB, C=ZC, D=ZD, E=ZE, F=ZF, G=ZG, H=ZH)))

MODOS = [(S_INI, 'PLAY'), (PAU0, 'PAUSE'), (PAU1, 'PLAY'), (REC0, 'REC')]
FECHAS = [(S_INI, 'MAY. 04 2000'), (T['junio'], 'JUN. 2000')]
WARPS = [(PAU0, PAU1, 'pausa')]
KW = dict(cap=CAP, modos=MODOS, fechas=FECHAS, warps=WARPS)
GL = lambda *ts: [(t, .28, .6) for t in ts]
MARC = lambda i, o=None: perdidas([[T['m10'], 0], [T['m10'] + .02, 10_000_000_000, 1.4]], i, o, titulo='DAÑOS')

PC = P(ZA, 0, 1.75)                       # pantalla de tu PC (escala 1.6)
FILE = 'LOVE-LETTER-FOR-YOU<span style="color:#fff">.TXT</span>'


def archivo(i, o, vbs_t=None, oculto_t=None, y=600):
    """El nombre del adjunto en grande; .vbs aparece en rojo en vbs_t (y se tacha/oculta en oculto_t)."""
    v = ''
    if vbs_t is not None:
        v = el(f'<span style="color:{ROJO}">.vbs</span>', 0, 0, vbs_t, oculto_t, 'pop', .25, cls='vt', st='position:relative;display:inline-block;left:auto;top:auto')
    return el(f'<span>{FILE}</span>{v}', 66, y, i, o, 'wipe', .45, cls='vt', st='font-size:70px;color:#ffe14a;background:rgba(0,0,0,.82);padding:8px 22px;white-space:nowrap')


def p01():
    S0, S1 = S_INI, T['texto'] - .2; A.nueva(S0)
    b = (capitulo(S_INI, T['card1'], 3, 'I LOVE YOU', 'FILIPINAS · 2000')
         + tt('4 · MAYO · 2000', 60, 180, 104, T['card1'], T['trae'] - .1, color=ORO, cls='ol')
         + nr('ABRES TU CORREO Y AHÍ ESTÁ', 66, 310, 56, T['abres'], T['trae'] - .1, cls='ol')
         + vt('ASUNTO: ILOVEYOU', 66, 400, 96, T['asunto'], T['trae'] - .1, color='#ff7aa8', r=30, st='background:rgba(0,0,0,.82);padding:8px 22px')
         + cintillo('REMITENTE', 'ALGUIEN QUE CONOCES', T['manda'] - .1, T['trae'] - .1)
         + pin(T['asunto'] + .3, S1, PC, 'TU CORREO', '', dx=180, dy=-130, ac=CIAN)
         + nr('TRAE UNA CARTA ADJUNTA', 66, 180, 56, T['trae'], S1, cls='ol')
         + archivo(T['adjunta'] + .2, S1, y=270))
    return A.pagina(S0, S1, b, MUNDO, glitches=A.g_capitulo(S_INI, T['card1']), **KW)


def p02():
    S0, S1 = T['texto'] - .2, T['extension'] - .25; A.nueva(S0)
    b = (archivo(S0, T['ojo'] - .1, y=270)
         + caja('UN ARCHIVO DE TEXTO', 64, 400, S0, T['ojo'] - .1, fx='cut', cls='tt', st='font-size:56px')
         + tt('¿QUÉ TANTO DAÑO<br>PUEDE HACER?', 60, 520, 84, T['dano'] - .1, T['ojo'] - .1, cls='ol', st='line-height:1.02')
         + caja('ASÍ QUE LO ABRES', 64, 740, T['abres2'] - .2, T['ojo'] - .1, fx='flip', cls='oro tt', st='font-size:44px;color:#2a1600')
         + tt('PERO OJO', 60, 180, 120, T['ojo'], S1, color=ROJO, cls='ol')
         + nr('NO TERMINABA EN .TXT', 66, 330, 60, T['noterm'], S1, cls='ol')
         + nr('TERMINABA EN…', 66, 420, 60, T['terminaba2'], S1, color=ORO, cls='ol')
         + archivo(T['terminaba2'] + .1, S1, vbs_t=T['vbs'] + .15, y=520)
         + pin(T['vbs'] + .3, S1, PC, '.VBS', 'la extensión real', dx=180, dy=-130, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['ojo'] - .2), **KW)


def p03():
    S0, S1 = T['extension'] - .25, T['viste'] - .4; A.nueva(S0)
    ext = (f'<div class="vt" style="font-size:84px;color:#ffe14a;background:rgba(0,0,0,.82);padding:8px 22px;white-space:nowrap">'
           f'LOVE-LETTER-FOR-YOU.TXT<span style="color:{ROJO};border-bottom:8px solid {ROJO}">.vbs</span></div>')
    b = (el(ext, 60, 180, S0, S1, 'cut')
         + nr('LA EXTENSIÓN: LO QUE VA DESPUÉS DEL PUNTO', 66, 320, 52, T['extension'], S1, cls='ol', w=1240)
         + caja('LE DICE A WINDOWS QUÉ TIPO DE ARCHIVO ES', 64, 410, T['windows'] - .2, S1, fx='flip', cls='tt', st='font-size:44px')
         + tt('.VBS = SCRIPT', 60, 540, 110, T['script'] - .5, S1, color=ROJO, cls='ol')
         + caja('UN PROGRAMA QUE WINDOWS CORRE DIRECTAMENTE', 64, 700, T['corre'] - .6, S1, fx='flip', cls='rojo tt', st='font-size:44px')
         + pin(T['extension'] + .3, S1, PC, 'SCRIPT', 'no es texto', dx=180, dy=-130, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['extension'] - .3), **KW)


def p04():
    S0, S1 = T['viste'] - .4, T['sobre'] - .45; A.nueva(S0)
    OPC = P(ZH, -.6, 2.0)
    b = (tt('¿Y POR QUÉ NO LO VISTE?', 60, 180, 92, T['viste'] - .3, T['ultima'] - .2, cls='ol')
         + nr('WINDOWS TRAÍA ACTIVA LA OPCIÓN DE', 66, 320, 52, T['porque'] + .2, T['ultima'] - .2, cls='ol', w=1240)
         + caja('[✓] OCULTAR LAS EXTENSIONES DE<br>LOS TIPOS DE ARCHIVO CONOCIDOS', 64, 410, T['ocultar'] - .2, T['ultima'] - .2, fx='flip', cls='tt',
                st='font-size:46px;line-height:1.08')
         + pin(T['ocultar'], T['ultima'] - .2, OPC, 'ACTIVADA', 'de fábrica', dx=-520, dy=260, ac=ORO)
         + nr('LO QUE TÚ VEÍAS:', 66, 180, 56, T['ultima'] - .1, S1, color=ORO, cls='ol')
         + archivo(T['ultima'], S1, y=260)
         + caja('LA ÚLTIMA PARTE, LA PELIGROSA, NO APARECÍA', 64, 400, T['peligrosa'] - .2, S1, fx='flip', cls='rojo tt', st='font-size:44px')
         + pin(T['peligrosa'], S1, PC, '.VBS', 'escondido', dx=180, dy=-130, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['viste'] - .45, T['ultima'] - .35), **KW)


def p05():
    S0, S1 = T['sobre'] - .45, T['sobreescribia'] - .45; A.nueva(S0)
    b = (nr('ES COMO RECIBIR UN SOBRE QUE DICE', 66, 180, 54, T['sobre'] - .4, T['abrirlo'] - .2, cls='ol')
         + tt('«CARTA»', 60, 260, 120, T['carta'] - .1, T['abrirlo'] - .2, color=ORO, cls='ol')
         + caja('Y DENTRO VIENE ALGUIEN QUE SE METE A TU CASA', 64, 420, T['dentro'] - .1, T['abrirlo'] - .2, fx='flip', cls='rojo tt', st='font-size:44px')
         + pin(T['dentro'] + .6, T['abrirlo'] - .2, P(ZC + 2.4, -.6, 2.3), 'TU CASA', '', dx=60, dy=-170, ac=ROJO)
         + nr('AL ABRIRLO, EL GUSANO SE MANDABA SOLO A', 66, 180, 52, T['abrirlo'], S1, cls='ol', w=1240)
         + tt('TODOS TUS CONTACTOS', 60, 260, 100, T['contactos'] - .3, S1, color=ROJO, cls='ol')
         + pin(T['abrirlo'] + .4, S1, P(ZB, 0, 1.3), 'TÚ', 'ya infectado', dx=-330, dy=200, ac=ROJO)
         + caja('EL SIGUIENTE LO RECIBÍA DE TI', 64, 420, T['siguiente'] - .1, S1, fx='flip', cls='tt', st='font-size:50px')
         + cintillo('REMITENTE', 'ALGUIEN DE CONFIANZA', T['confianza'] - .4, S1))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['sobre'] - .5, T['abrirlo'] - .45), **KW)


def p06():
    S0, S1 = T['sobreescribia'] - .45, T['estima'] - .45; A.nueva(S0)
    b = (nr('ADEMÁS…', 66, 180, 56, S0, S1, color=ORO, cls='ol')
         + caja('SOBREESCRIBÍA TUS ARCHIVOS', 64, 260, T['sobreescribia'] - .1, S1, fx='flip', cls='rojo tt', st='font-size:52px')
         + nr('Y TRATABA DE BAJAR OTRO PROGRAMA:', 66, 380, 52, T['bajar'] - .3, S1, cls='ol', w=1240)
         + tt('UN TROYANO', 60, 460, 116, T['troyano'] - .1, S1, color=ROJO, cls='ol')
         + vt('ROBABA TUS CONTRASEÑAS ******', 66, 620, 62, T['contrasenas'] - .1, S1, color='#ffe14a', r=40, st='background:rgba(0,0,0,.82);padding:8px 22px')
         + cintillo('TROYANO', 'PROGRAMA QUE SE DISFRAZA DE ALGO NORMAL PARA METERSE EN TU COMPU', T['troyano2'] - .1, S1)
         + pin(T['troyano'] + .3, S1, P(ZD + 1.6, -.4, 3.1), 'TROYANO', 'disfrazado', dx=120, dy=-160, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['sobreescribia'] - .5), **KW)


def p07():
    S0, S1 = T['estima'] - .45, T['creo'] - .4; A.nueva(S0)
    b = (nr('SE ESTIMA QUE AFECTÓ AL', 66, 180, 56, T['estima'], S1, cls='ol')
         + num([[T['p10'], 0], [T['p10'] + .02, 10, .6]], 56, 250, 220, T['p10'], S1, f='i', suf='%', color=ROJO, cls='tt ca ol')
         + nr('DE LAS COMPUTADORAS CONECTADAS A INTERNET', 66, 490, 50, T['internet'] - .8, S1, cls='ol', w=1240)
         + caja('1 DE CADA 10', 64, 580, T['una'] - .1, S1, fx='flip', cls='oro tt', st='font-size:64px;color:#2a1600')
         + pin(T['p10'] + .2, T['danos'] - .2, P(ZE - 3.2 + 2 * 1.6, .9, 1.6), 'INFECTADA', '', dx=120, dy=-170, ac=ROJO)
         + MARC(T['danos'] - .2)
         + caja('DAÑOS: UNOS $10 MIL MILLONES DE DÓLARES', 64, 700, T['m10'], S1, fx='flip', cls='rojo tt', st='font-size:44px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['estima'] - .5), **KW)


def p08():
    S0, S1 = T['creo'] - .4, T['acusaron'] - .45; A.nueva(S0)
    b = (MARC(S0, T['onel'] + 1)
         + nr('LO CREÓ', 66, 180, 56, T['creo'], S1, cls='ol')
         + tt('ONEL DE GUZMÁN', 60, 250, 110, T['onel'], S1, color=ORO, cls='ol')
         + caja('FILIPINAS', 64, 400, T['filipinas'] - .1, T['dejado'] - .2, fx='flip', cls='tt', st='font-size:56px')
         + caja('HABÍA DEJADO SUS ESTUDIOS EN AMA COMPUTER COLLEGE', 64, 400, T['dejado'] - .1, S1, fx='flip', cls='tt', st='font-size:42px')
         + pin(T['ama'], S1, P(ZF - 1.8, -1.2, 2.6), 'AMA COMPUTER COLLEGE', '', dx=120, dy=-150, ac=CIAN)
         + vt('«EL ACCESO A INTERNET<br>ES UN DERECHO HUMANO»', 66, 520, 66, T['creia'], S1, color='#ffe14a', r=36, st='background:rgba(0,0,0,.82);padding:10px 22px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['creo'] - .45), **KW)


def p09():
    S0, S1 = T['acusaron'] - .45, T['junio'] - .25; A.nueva(S0)
    b = (tt('LO ACUSARON', 60, 180, 110, T['acusaron'], T['pues'] - .1, cls='ol')
         + nr('UNO PENSARÍA QUE AHÍ SE LE VINO TODO ENCIMA', 66, 330, 50, T['acusaron'] + .7, T['pues'] - .1, cls='ol', w=1240)
         + tt('PUES NO', 60, 180, 120, T['pues'], S1, color=ORO, cls='ol')
         + caja('LOS FISCALES RETIRARON TODOS LOS CARGOS', 64, 340, T['fiscales'], S1, fx='flip', cls='rojo tt', st='font-size:46px')
         + pin(T['retiraron'] + .3, S1, P(ZG - 2.6, 1.6, 1.0), 'CARGOS RETIRADOS', '', dx=150, dy=-190, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['acusaron'] - .5), **KW)


def p09b():
    S0, S1 = T['junio'] - .25, T['asi2'] - .25; A.nueva(S0)
    b = (nr('JUNIO · EL PRESIDENTE ESTRADA FIRMA', 66, 180, 54, T['junio'], S1, cls='ol', w=1240)
         + tt('LEY DE COMERCIO<br>ELECTRÓNICO', 60, 260, 92, T['ley'] - .1, S1, cls='ol', st='line-height:1.02')
         + caja('PERO NO SE PUDO APLICAR HACIA ATRÁS', 64, 480, T['pero'], S1, fx='flip', cls='rojo tt', st='font-size:46px')
         + nr('AL CASO DE GUZMÁN', 66, 590, 56, T['guzman'] - .5, S1, color=ORO, cls='ol')
         + pin(T['ley'] + .2, S1, P(ZG + 2.8, 1.0, 1.9), 'LEY', 'junio', dx=120, dy=-190, ac=CIAN))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['junio'] - .3), **KW)


def p10():
    S0, S1 = T['asi2'] - .25, T['asi3'] - .2; A.nueva(S0)
    b = (tt('SIN CONDENA', 60, 180, 120, T['asi2'], T['claro'] - .3, color=ORO, cls='ol')
         + nr('EL VIRUS DE LA CARTA DE AMOR NO TERMINÓ EN CONDENA', 66, 330, 46, T['asi2'] + .6, T['claro'] - .3, cls='ol', w=1240)
         + nr('QUIERO DEJARLO MUY CLARO:', 66, 180, 56, T['claro'] - .2, S1, color=ORO, cls='ol')
         + caja('LA CULPA NO SOLO FUE DEL QUE LE DIO CLIC', 64, 270, T['culpa'] - .2, S1, fx='flip', cls='tt', st='font-size:48px')
         + caja('TAMBIÉN DE CÓMO VENÍA CONFIGURADO WINDOWS', 64, 380, T['configurado'] - .9, S1, fx='flip', cls='rojo tt', st='font-size:48px')
         + pin(T['culpa'], T['configurado'] - .5, P(ZH - 3.4, 1.2, 1.9), '¿SOLO SU CULPA?', '', dx=120, dy=-150, ac=ORO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['asi2'] - .3, T['claro'] - .35), **KW)


def p11():
    S0, S1 = T['asi3'] - .2, S_FIN; A.nueva(S0)
    OPC = P(ZH, -.6, 2.0)
    b = (leccion(T['asi3'], S1, 'SI DISEÑAS ALGO QUE OTROS VAN A USAR, CUIDA LOS VALORES POR DEFECTO')
         + vt('[✓] OCULTAR EXTENSIONES', 66, 430, 64, T['ocultar2'], S1, color='#ffe14a', r=40, st='background:rgba(0,0,0,.82);padding:8px 22px')
         + vt('[✓] CORRER SCRIPTS SIN PREGUNTAR', 66, 530, 64, T['correr'], S1, color='#ffe14a', r=40, st='background:rgba(0,0,0,.82);padding:8px 22px')
         + nr('SUENA MUY CÓMODO…', 66, 650, 60, T['comodo'] - .5, S1, cls='ol')
         + caja('HASTA QUE ALGUIEN LO APROVECHA', 64, 740, T['hasta'], S1, fx='flip', cls='rojo tt', st='font-size:52px')
         + pin(T['defecto'], S1, OPC, 'VALORES POR DEFECTO', '', dx=40, dy=-110, ac=ORO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['asi3'] - .25), **KW)


PAGINAS = [('c3-01', S_INI, T['texto'] - .2, p01), ('c3-02', T['texto'] - .2, T['extension'] - .25, p02),
           ('c3-03', T['extension'] - .25, T['viste'] - .4, p03), ('c3-04', T['viste'] - .4, T['sobre'] - .45, p04),
           ('c3-05', T['sobre'] - .45, T['sobreescribia'] - .45, p05), ('c3-06', T['sobreescribia'] - .45, T['estima'] - .45, p06),
           ('c3-07', T['estima'] - .45, T['creo'] - .4, p07), ('c3-08', T['creo'] - .4, T['acusaron'] - .45, p08),
           ('c3-09', T['acusaron'] - .45, T['junio'] - .25, p09), ('c3-10', T['junio'] - .25, T['asi2'] - .25, p09b),
           ('c3-11', T['asi2'] - .25, T['asi3'] - .2, p10),
           ('c3-12', T['asi3'] - .2, S_FIN, p11)]

if __name__ == '__main__':
    A.escribe(CAP, PAGINAS)
