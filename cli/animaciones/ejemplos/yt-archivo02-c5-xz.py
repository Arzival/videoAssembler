"""YouTube · Archivo #02 «5 hackeos que cambiaron internet» · capítulo Nº5: la puerta trasera de XZ Utils (586.1–729.9 s).
Estilo VHS + Maqueta horizontal (archivo_largo.py). Diorama a lo largo del pasillo: el taller de XZ Utils (mantenedor cansado,
buzón de cambios, llega «Jia Tan», cuentas falsas que presionan, la llave de permisos), una banda que lleva las versiones
5.6.0 y 5.6.1 (con una puertita roja escondida) hacia el servidor (racks, puerta OPEN SSH y una puerta trasera del color del
muro), el medidor de gravedad 10/10 y el escritorio de Andres Freund (barra de CPU, errores de Valgrind y el hilo rojo que
jala hasta la puerta trasera).
La cinta: abre en 2024, REW a 2021 («Empieza en 2021»), FF por los dos años de paciencia, PAUSE en «Pero él no»,
fechador MAR. 29 2024 cuando sale a la luz y ● REC en la lección.
Piezas 3D propias: cli/animaciones/maqueta_piezas/c5-xz.js.
Uso: python3 cli/animaciones/ejemplos/yt-archivo02-c5-xz.py [c5-01 c5-02 …]
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ya2
from ya2 import A
from archivo_largo import el, tt, nr, vt, num, caja, pin, cintillo, leccion, capitulo, W, frase, ROJO, ORO, CIAN, AMBAR

CAP = 'c5-xz'
S_INI, S_FIN = ya2.CAPS['c5_xz']
VERDE = '#7fe0a0'
T = dict(ahora=W('ahora', 586), y2024=W('2024', 586), miedo=W('miedo', 588), ssh=W('ssh', 591), servidor=W('servidor', 593),
         distancia=W('distancia', 594), empieza=W('empieza', 595), y2021=W('2021', 595), proyecto=W('proyecto', 597),
         abierto=W('abierto', 598), xz=W('xz', 600), cuida=W('cuida', 601), mantenedor=W('mantenedor', 601), revisa=W('revisa', 603),
         aparece=W('aparece', 605), jia=W('jia tan', 606), ayuda=W('ayuda', 608), manda=W('manda', 609), perfecto=W('perfecto', 610),
         pero=W('pero', 612), aparecen=W('aparecen', 613), falsas=W('falsas', 615), presionan=W('presionan', 616),
         jia2=W('jia tan', 618), permisos=W('permisos', 620), mas=W('mas', 622), anos=W('anos', 623), paciencia=W('paciencia', 623.5),
         asi=W('asi', 625), sola=W('sola', 628), puerta0=W('puerta', 629), febrero=W('febrero', 630), f2024=W('2024', 631),
         mete=W('mete', 633), trasera=W('trasera', 634), escondida=W('escondida', 635), versiones=W('versiones', 636),
         v560=W('5.6.0', 637), v561=W('5.6.1', 640), una=W('una', 643), secreta=W('secreta', 645), solo=W('solo', 646.5),
         llave=W('llave', 648), llave2=W('llave', 650), clave=W('clave', 651), privada=W('privada', 652), con=W('con', 654),
         correr=W('correr', 655), afectados=W('afectados', 657), entraba=W('entraba', 658), open=W('open', 659),
         calificacion=W('calificacion', 661), gravedad=W('gravedad', 663), d10=W('10', 664), ahora2=W('ahora', 666),
         descubren=W('descubren', 667), lento=W('lento', 669), andres=W('andres', 670), microsoft=W('microsoft', 671),
         revisando=W('revisando', 672.5), lento2=W('lento', 675), prueba=W('prueba', 676.5), debian=W('debian', 677),
         ssh2=W('ssh', 677.5), procesador=W('procesador', 679), herramienta=W('herramienta', 681), valgrind=W('valgrind', 682),
         errores=W('errores', 683.5), mucha=W('mucha', 685), pasar=W('pasar', 687), pero2=W('pero', 687.5), siguio=W('siguio', 688.8),
         hilo=W('hilo', 690), m29=W('29', 691), marzo=W('marzo', 691.5), luz=W('luz', 696), alex=W('alex', 697), dijo=W('dijo', 698.5),
         extendida=W('extendida', 701), efectiva=W('efectiva', 702), jamas=W('jamas', 702.5), software=W('software', 704.5),
         version=W('version', 706), v562=W('5.6.2', 708), salio=W('salio', 709.5), mayo=W('mayo', 711.5), mucho=W('mucho', 712.5),
         cansados=W('cansados', 715.5), riesgo=W('riesgo', 717), si=W('si', 718.8), raro=W('raro', 720), gastando=W('gastando', 722),
         ignores=W('ignores', 723), investigalo=W('investigalo', 724), esta=W('esta', 725), curiosidad=W('curiosidad', 725.5),
         freno=W('freno', 727.5), enorme=W('enorme', 728.5))
T['card1'] = T['miedo'] + .55          # fin de la tarjeta de capítulo (tras «y esta sí da miedo»)
REW0, REW1 = T['empieza'] - .1, T['y2021'] + .7
FF0, FF1 = T['mas'] - .05, T['paciencia'] + .7
PAU0, PAU1 = T['pero2'] - .05, T['siguio'] - .05
T.update(REW0=REW0, REW1=REW1, FF0=FF0, FF1=FF1, PAU0=PAU0, PAU1=PAU1)


def P(s, f, y=0.0):
    r = .70710678
    return [round((s + f) * r, 3), y, round((f - s) * r, 3)]


MUNDO = r"""
const {caja,cil,cono,bola,grupo,letrero,persona,cable,avanza,crece,hunde,vive,brota,cae,oscila,sobre,led,k,eo,eio,eb,h,mat,brillo,sombra}=M;
const T=__T__;
const R4=Math.PI/4;
// ---------------- piso
addX(caja(140,.4,140,'#ddd6c8',0,-.4,0));
// ---------------- taller de XZ Utils
const taller=enX(tallerX(),0,0);taller.rotation.y=R4;addX(taller);
const mant=enX(mesaX('#e8e2d6'),-.9,-.5,.16);mant.rotation.y=R4;addX(mant);
const zzz=enX(globoX('z z','#cfd6ff','#22252b',.9),-.9,-.5,2.15);zzz.rotation.y=R4;addX(zzz);
const jiaMesa=enX(mesaX('#3a3d48','#ff6b6b'),1.5,-.5,.16);jiaMesa.rotation.y=R4;addX(jiaMesa);
const jia=persona('#3a3d48');addX(jia);
const jiaTag=globoX('JIA TAN','#22252b','#f6f3ec',1.6);jiaTag.scale.setScalar(.8);jiaTag.userData.s=.8;addX(jiaTag);
const sobres=[0,1,2].map(i=>{const s=sobre('#f4f1ea');addX(s);s.visible=false;return s});
const falsos=[[-2.2,3.1],[-.7,3.6],[.8,3.6],[2.3,3.1]].map(([s,f],i)=>{const g=grupo(0,0,0,persona('#9aa0a8'));const b=globoX('!','#d9483b','#f6f3ec');b.position.y=1.45;g.add(b);
  enX(g,s,f);g.rotation.y=R4;g.userData.s=1;addX(g);return g});
const llave=llaveX();addX(llave);
// ---------------- banda hacia el servidor
const banda=enX(grupo(0,0,0,caja(13,.3,1.3,'#3a3d48'),caja(13.1,.05,1.36,'#5b6070',0,.3,0)),10.5,-1.2);banda.rotation.y=R4;addX(banda);
const franjas=[...Array(13)].map((_,i)=>{const f=caja(.12,.02,1.3,'#8e939b',-6.5+i,.35,0);banda.add(f);return f});
const v0=versionX('5.6.0');addX(v0);const v1=versionX('5.6.1');addX(v1);
const v2=versionX('5.6.2','#cfe9d6');addX(v2);v2.userData.puerta.visible=false;
// ---------------- servidor (OPEN SSH) y la compu remota que entra por SSH
const srv=servidorX();enX(srv.g,22,0);srv.g.rotation.y=R4;addX(srv.g);
const remota=enX(mesaX('#f0d9a8'),24.6,4.6,.0);remota.rotation.y=R4;addX(remota);
const cssh=cable([PX(24.4,4.1,1.0),PX(23.4,3.6,1.7),PX(21.8,3.0,1.5),PX(21.1,2.2,1.0)],.06,'#2f57c9');cssh.material.emissive.set('#2f57c9');cssh.material.emissiveIntensity=.5;addX(cssh);
const paqS=[0,1,2].map(i=>{const s=sobre('#9fb7e8');addX(s);s.visible=false;return s});
const llaveP=llaveX('#ffcf3a');addX(llaveP);
const codigo=[0,1,2].map(i=>{const g=globoX('</>','#22252b','#ff6b6b',.9);addX(g);g.visible=false;return g});
// ---------------- medidor de gravedad
const med=medidorX();enX(med.g,26.6,.6);med.g.rotation.y=R4;addX(med.g);
// ---------------- escritorio de Andres Freund, barra de CPU y errores de Valgrind
const fre=enX(mesaX('#bcd3e6'),32,.6,.0);fre.rotation.y=R4;addX(fre);
const cpu=cpuX();enX(cpu.g,34.2,-.4);cpu.g.rotation.y=R4;addX(cpu.g);
const errs=[0,1,2].map(i=>{const g=globoX('ERR','#d9483b','#f6f3ec',.9);enX(g,31.2+i*.8,.2,2.0+(i%2)*.5);g.rotation.y=R4;addX(g);return g});
const lupa=grupo(0,0,0,new THREE.Mesh(new THREE.TorusGeometry(.42,.07,8,24),mat('#22252b')),caja(.12,.8,.12,'#22252b',0,-1.15,0));
enX(lupa,32.9,.9,2.3);lupa.rotation.y=R4;lupa.userData.s=1;addX(lupa);
const hilo=cable([PX(31.6,1.0,1.0),PX(29.5,2.8,2.4),PX(26.5,3.2,2.6),PX(24.6,2.8,1.8),PX(23.7,2.15,.8)],.07,'#d9483b');hilo.material.emissive.set('#d9483b');hilo.material.emissiveIntensity=.7;addX(hilo);

const C=(s,f,Z,o={})=>{const [x,,z]=PX(o.c?s:s-.9*Z,f);return {x,y:(o.y??1.3)+.12*Z,z,Z,az:45,el:o.el??30}};
M.camara([[0,C(22.6,1.6,5.0,{y:1.9})],
 [T.ssh-.2,C(22.6,1.8,4.2,{y:1.9}),1.2],
 [T.proyecto-.3,C(0,1,4.4,{y:1.3}),1.6],
 [T.aparece-.2,C(1.2,2.2,4.6,{y:1.2}),1.1],
 [T.aparecen-.3,C(.2,2,4.8,{y:1.2}),1.0],
 [T.jia2-.3,C(.3,.4,3.4,{y:1.2}),1.0],
 [T.mas-.1,C(0,1,4.8,{y:1.3}),1.0],
 [T.febrero-.2,C(3.5,0,5.0,{y:1.2}),1.2],
 [T.versiones-.4,C(9,-1,4.0,{y:1.0}),1.3],
 [T.una-.4,C(22.6,.8,3.9,{y:1.7}),1.6],
 [T.con-.2,C(16,0,7.0,{y:1.4,c:1}),1.3],
 [T.entraba-.2,C(22.6,.8,3.8,{y:1.7}),1.1],
 [T.calificacion-.2,C(26.3,.6,4.3,{y:2.0}),1.1],
 [T.ahora2-.2,C(32.4,.6,4.4,{y:1.3}),1.4],
 [T.ssh2-.3,C(33.4,0,4.0,{y:1.6}),1.0],
 [T.herramienta-.2,C(32,.4,3.6,{y:1.5}),1.0],
 [T.mucha-.2,C(32,.6,4.6,{y:1.3}),1.0],
 [T.siguio-.1,C(27.8,1.6,6.2,{y:1.4,c:1}),1.8],
 [T.m29-.2,C(24,.8,4.0,{y:1.7}),1.2],
 [T.alex-.2,C(25,1,5.6,{y:1.4}),1.3],
 [T.version-.3,C(10,-1,4.2,{y:1.0}),1.4],
 [T.mucho-.3,C(-.4,-.2,3.6,{y:1.3}),1.4],
 [T.si-.2,C(33,0,4.6,{y:1.6}),1.4],
 [T.esta-.2,C(17,1,10,{y:2.6,c:1}),2.0]]);

const pos=(o,p)=>o.position.set(p[0],p[1],p[2]);
const lerp=(a,b,u)=>a.map((v,i)=>v+(b[i]-v)*u);
return t=>{
  // taller y mantenedor (cansado: «z z» flota)
  vive(taller,t,-1);vive(mant,t,T.cuida-.3);
  zzz.visible=(t>=T.mantenedor&&t<T.aparece)||(t>=T.cansados-.4&&t<T.si);if(zzz.visible){zzz.position.y=2.15+Math.sin(t*2)*.08}
  // Jia Tan: entra caminando desde afuera, se para junto al buzón; con permisos se sienta en su propio escritorio
  const pj=eio(k(t,T.aparece,1.5));const jp=lerp(PX(5.5,5.5),PX(1.6,1.6),pj);
  jia.visible=t>=T.aparece&&t<T.permisos+.3;if(jia.visible){pos(jia,jp);jia.position.y=Math.abs(Math.sin(t*9))*.08*(1-pj)}
  vive(jiaMesa,t,T.permisos+.3);
  jiaTag.visible=t>=T.jia&&t<T.mas+.2;if(jiaTag.visible){const b=t<T.permisos+.3?jp:PX(1.5,-.5);jiaTag.position.set(b[0],1.55+(t<T.permisos+.3?0:.75),b[2]);jiaTag.rotation.y=R4;brota(jiaTag,t,T.jia)}
  // cambios: sobres de Jia Tan al buzón
  sobres.forEach((s,i)=>{const u=((t-T.manda)/1.3+i/3);s.visible=t>=T.manda&&t<T.pero;if(!s.visible)return;const f=((u%1)+1)%1;
    const q=lerp(PX(1.7,1.7,.9),PX(-.2,1.9,1.3),f);pos(s,q);s.rotation.y=R4+f*2});
  // cuentas falsas presionan (se acercan y tiemblan)
  falsos.forEach((g,i)=>{vive(g,t,T.aparecen+i*.15,T.mas-.1);if(g.visible){g.rotation.z=Math.sin(t*14+i)*.05*(t>=T.presionan?1:0)}});
  // la llave de permisos pasa del mantenedor a Jia Tan
  const pl=eio(k(t,T.permisos-.1,.9));llave.visible=t>=T.jia2-.3&&t<T.mas+.2;
  if(llave.visible){pos(llave,lerp(PX(-.9,-.1,1.7),PX(1.3,.4,1.7),pl));llave.position.y=1.7+Math.sin(pl*Math.PI)*.8;llave.rotation.y=R4;brota(llave,t,T.jia2-.3)}
  // banda y versiones: aparecen con su número; la puertita roja brota en «escondida…»; luego viajan al servidor
  vive(banda,t,T.febrero-.5);franjas.forEach((f,i)=>{f.position.x=-6.5+((((i+t*1.2)/13)%1+1)%1)*13});
  const viaje=eio(k(t,T.correr-.4,2.2));
  const vpos=(s0)=>PX(s0+(19.6-s0)*viaje,-1.2,.35);
  v0.visible=t>=T.v560-.1&&viaje<1;if(v0.visible){pos(v0,vpos(7.6));v0.position.y+=0;cae(v0,t,T.v560-.1,.35,4);v0.rotation.y=R4}
  v1.visible=t>=T.v561-.1&&viaje<1;if(v1.visible){pos(v1,vpos(10.2));cae(v1,t,T.v561-.1,.35,4);v1.rotation.y=R4}
  [v0,v1].forEach((v,i)=>{const pu=v.userData.puerta;pu.visible=t>=T.mete+.2;if(pu.visible)brota(pu,t,T.mete+.2+i*.25)});
  v2.visible=t>=T.v562-.2;if(v2.visible){pos(v2,PX(10+eio(k(t,T.salio,2.6))*9.6,-1.2,.35));cae(v2,t,T.v562-.2,.35,4);v2.rotation.y=R4}
  // servidor: la compu remota entra por SSH (paquetes azules por el cable)
  vive(srv.g,t,-1);vive(remota,t,T.ssh-.3,T.proyecto);avanza(cssh,t<T.proyecto?eio(k(t,T.servidor-.3,.9)):0);
  paqS.forEach((s,i)=>{s.visible=t>=T.distancia&&t<T.proyecto;if(!s.visible)return;const u=(((t-T.distancia)/1.4+i/3)%1+1)%1;const p=cssh.userData.curva.getPoint(u);s.position.set(p.x,p.y+.1,p.z)});
  // la puerta trasera: del color del muro → roja al explicarla; se abre con la llave (clave privada)
  const roja=t>=T.una;srv.hoja.material.color.set(roja?'#d9483b':'#e3e9ef');srv.hoja.material.emissive.set(roja&&t>=T.luz?'#ff2a3d':'#000');
  srv.hoja.material.emissiveIntensity=t>=T.luz?.5+.4*Math.sin(t*10):0;
  const ab=(t>=T.llave2+.4&&t<T.ahora2)?eio(k(t,T.correr-.6,.6)):(t>=T.siguio&&t<T.version?eio(k(t,T.m29,.6)):0);srv.bisagra.rotation.y=ab*1.2;
  llaveP.visible=t>=T.llave2&&t<T.entraba;if(llaveP.visible){const u=eio(k(t,T.correr-1.2,.8));pos(llaveP,lerp(PX(24.8,3.4,2.4),PX(23.4,2.25,.8),u));llaveP.rotation.y=-R4;brota(llaveP,t,T.llave2)}
  codigo.forEach((g,i)=>{g.visible=t>=T.correr+.3&&t<T.entraba+.2;if(!g.visible)return;const u=(((t-T.correr)/1.6+i/3)%1+1)%1;pos(g,PX(23.3-u*1.6,1.2+u*1.8,1.0+u*1.4));g.rotation.y=R4;brota(g,t,T.correr+.3+i*.2)});
  srv.racks.forEach((r,j)=>r.leds.forEach((l,i)=>{const mal=t>=T.correr+.3&&t<T.version;led(l,mal?((i+j+Math.floor(t*6))%3?'#ff3347':'#3a1015'):'#69d17c',mal?1.6:.9)}));
  srv.alarma.material.emissiveIntensity=t>=T.luz&&t<T.version?1.4+Math.sin(t*14)*1.2:.2;
  // medidor de gravedad: sube del 1 al 10
  vive(med.g,t,T.calificacion-.4);const nv=Math.floor(10*k(t,T.gravedad,1.0)+1e-6);
  med.bloques.forEach((b,i)=>{const on=i<nv;b.material.color.set(on?(i<5?'#ffb23a':'#ff3347'):'#5b6070');b.material.emissive.set(on?(i<5?'#ffb23a':'#ff3347'):'#000');b.material.emissiveIntensity=on?1.1:0});
  // Freund: CPU que se dispara, errores de Valgrind, lupa, el hilo rojo hasta la puerta trasera
  vive(fre,t,T.ahora2-.3);vive(cpu.g,t,T.ssh2-.4);
  cpu.barra.scale.y=Math.max(.02,.25+.7*eo(k(t,T.procesador-.4,.9))+Math.sin(t*9)*.03*(t>=T.procesador?1:0));
  errs.forEach((g,i)=>{g.visible=t>=T.errores-.3+i*.18&&t<T.siguio;if(g.visible){brota(g,t,T.errores-.3+i*.18);g.position.y=2.0+(i%2)*.5+Math.sin(t*3+i)*.06}});
  lupa.visible=(t>=T.siguio-.2&&t<T.alex)||(t>=T.curiosidad-.2);if(lupa.visible){brota(lupa,t,t<T.alex?T.siguio-.2:T.curiosidad-.2);lupa.rotation.z=Math.sin(t*2)*.2}
  avanza(hilo,t>=T.siguio?eio(k(t,T.hilo-.3,1.6)):0);
  // la luz baja mientras la puerta está abierta y sin descubrir
  M.luz(1-.3*k(t,T.correr,.6)*(1-k(t,T.ahora2,.6)));
};
""".replace('__T__', json.dumps(T))

MODOS = [(S_INI, 'PLAY'), (REW0, 'REW'), (REW1, 'PLAY'), (FF0, 'FF'), (FF1, 'PLAY'), (PAU0, 'PAUSE'), (PAU1, 'PLAY'),
         (T['mucho'] - .1, 'REC')]
FECHAS = ([(S_INI, '2024')] + [(REW0 + k * .2, f'{2024 - k}') for k in range(4)] + [(REW1, '2021')]
          + [(FF0 + k * .55, f'{2021 + k}') for k in range(4)] + [(T['febrero'] - .05, 'FEB. 2024'), (T['m29'] - .05, 'MAR. 29 2024'),
                                                                   (T['mayo'] - .05, 'MAY. 29 2024')])
WARPS = [(REW0, REW1, 'rew', 4), (PAU0, PAU1, 'pausa')]
KW = dict(cap=CAP, modos=MODOS, fechas=FECHAS, warps=WARPS)
GL = lambda *ts: [(t, .28, .6) for t in ts]

# coordenadas 3D para las etiquetas
TALLER, MANT, SRV, PUERTA, MED, FRE, CPU = P(0, -1, 2.6), P(-.9, -.5, 1.5), P(22, -1, 3.0), P(23.6, 2.1, 1.3), P(26.6, .6, 4.2), P(32, .6, 1.5), P(34.2, -.4, 3.3)
REMOTA, BANDA = P(24.6, 4.6, 1.2), P(10.5, -1.2, .5)


def p01():
    S0, S1 = S_INI, T['proyecto'] - .25; A.nueva(S0)
    b = (capitulo(S_INI, T['card1'], 5, 'La puerta trasera de XZ', 'OPEN SOURCE · 2024')
         + nr('TIENE QUE VER CON', 66, 180, 56, T['card1'] + .05, T['empieza'] - .15, cls='ol')
         + tt('SSH', 60, 250, 170, T['ssh'], T['empieza'] - .15, color=ORO, cls='ol')
         + cintillo('SSH', 'LO QUE USAMOS PARA ENTRAR A UN SERVIDOR A DISTANCIA', T['servidor'] - .4, T['empieza'] - .15)
         + pin(T['servidor'], T['empieza'] - .15, SRV, 'SERVIDOR', 'open ssh', dx=200, dy=-150, ac=CIAN)
         + pin(T['distancia'] - .2, T['empieza'] - .15, REMOTA, 'TÚ', 'a distancia', dx=200, dy=40, ac=ORO)
         + tt('EMPIEZA EN', 60, 180, 80, T['empieza'], S1, cls='ol')
         + tt('2021', 60, 270, 200, T['y2021'] - .05, S1, color=ORO, cls='ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=A.g_capitulo(S_INI, T['card1']) + GL(T['empieza'] - .2), **KW)


def p02():
    S0, S1 = T['proyecto'] - .25, T['ayuda'] - .2; A.nueva(S0)
    b = (nr('UN PROYECTO DE CÓDIGO ABIERTO', 66, 180, 56, T['proyecto'], T['aparece'] - .15, cls='ol')
         + tt('XZ UTILS', 60, 250, 150, T['xz'], T['aparece'] - .15, color=VERDE, cls='ol')
         + pin(T['xz'] + .2, S1, TALLER, 'XZ UTILS', 'código abierto', dx=260, dy=-130, ac=VERDE)
         + cintillo('MANTENEDOR', 'LA PERSONA QUE REVISA Y ACEPTA LOS CAMBIOS', T['mantenedor'] - .2, T['aparece'] - .15)
         + pin(T['mantenedor'] + .1, T['aparece'] - .15, MANT, 'MANTENEDOR', 'cansado', dx=160, dy=260, ac=CIAN)
         + nr('APARECE ALGUIEN QUE SE HACE LLAMAR', 66, 180, 54, T['aparece'], S1, cls='ol')
         + tt('JIA TAN', 60, 250, 150, T['jia'], S1, color=ROJO, cls='ol'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['proyecto'] - .3), **KW)


def p03():
    S0, S1 = T['ayuda'] - .2, T['mas'] - .2; A.nueva(S0)
    b = (vt('&gt; AYUDA<br>&gt; MANDA CAMBIOS', 66, 180, 76, T['ayuda'], T['pero'] - .1, color=VERDE, r=30,
            st='background:rgba(0,0,0,.78);padding:12px 22px')
         + caja('EL AYUDANTE PERFECTO', 64, 400, T['perfecto'] - .3, T['pero'] - .1, fx='flip', cls='tt', st='font-size:56px;--c1:#2f9b55;--c2:#0d5a2a')
         + nr('AL MISMO TIEMPO APARECEN', 66, 180, 56, T['pero'], S1, cls='ol')
         + tt('OTRAS CUENTAS', 60, 250, 110, T['aparecen'] + .2, S1, cls='ol')
         + caja('¿FALSAS?', 64, 390, T['falsas'] - .1, T['presionan'] - .1, fx='flip', cls='rojo tt', st='font-size:60px')
         + caja('PRESIONAN AL MANTENEDOR', 64, 390, T['presionan'], S1, fx='cut', cls='rojo tt', st='font-size:56px')
         + cintillo('ACCESO', 'JIA TAN RECIBE PERMISOS EN EL PROYECTO', T['jia2'] - .2, S1, tagc='rojo')
         + pin(T['permisos'] + .3, S1, P(1.3, .4, 1.8), 'PERMISOS', 'la llave', dx=220, dy=-170, ac=ORO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['pero'] - .15), **KW)


def p04():
    S0, S1 = T['mas'] - .2, T['mete'] - .3; A.nueva(S0)
    b = (nr('MÁS DE', 66, 180, 60, T['mas'], T['asi'] - .1, cls='ol')
         + tt('2 AÑOS', 60, 250, 190, T['anos'] - .3, T['asi'] - .1, color=ORO, cls='ol')
         + nr('DE PACIENCIA', 66, 470, 60, T['paciencia'], T['asi'] - .1, cls='ol')
         + caja('MÁS DE DOS AÑOS PARA UNA SOLA PUERTA', 64, 180, T['asi'] + .9, T['febrero'] - .1, fx='flip', cls='tt', st='font-size:54px')
         + tt('FEBRERO 2024', 60, 180, 120, T['febrero'], S1, color=ORO, cls='ol')
         + pin(T['febrero'] + .3, S1, BANDA, 'NUEVAS VERSIONES', 'en camino', dx=120, dy=-190, ac=CIAN))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['febrero'] - .25), **KW)


def p05():
    S0, S1 = T['mete'] - .3, T['una'] - .3; A.nueva(S0)
    b = (nr('JIA TAN METE UNA', 66, 180, 60, T['mete'] - .1, S1, cls='ol')
         + tt('PUERTA TRASERA', 60, 250, 130, T['trasera'] - .1, S1, color=ROJO, cls='ol')
         + caja('ESCONDIDA EN DOS VERSIONES NUEVAS', 64, 430, T['escondida'], S1, fx='flip', cls='tt', st='font-size:48px')
         + pin(T['v560'], S1, P(7.6, -1.2, 1.4), '5.6.0', '', dx=-60, dy=230, ac=ROJO)
         + pin(T['v561'], S1, P(10.2, -1.2, 1.4), '5.6.1', '', dx=100, dy=230, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['mete'] - .35), **KW)


def p06():
    S0, S1 = T['una'] - .3, T['entraba'] - .3; A.nueva(S0)
    b = (cintillo('PUERTA TRASERA', 'UNA ENTRADA SECRETA A UN SISTEMA', T['una'], T['solo'] - .1)
         + pin(T['una'] + .4, T['llave2'] - .1, PUERTA, 'PUERTA TRASERA', 'del color del muro', dx=200, dy=-180, ac=ROJO)
         + caja('SOLO LA USA QUIEN TIENE LA LLAVE', 64, 180, T['solo'], T['llave2'] - .1, fx='flip', cls='tt', st='font-size:54px')
         + nr('Y AQUÍ LA LLAVE ERA', 66, 180, 58, T['llave2'] - .1, T['con'] - .1, cls='ol')
         + tt('UNA CLAVE PRIVADA', 60, 250, 116, T['clave'], T['con'] - .1, color=ORO, cls='ol')
         + caja('CONCRETA', 64, 400, W('concreta', 652.5), T['con'] - .1, fx='flip', cls='oro tt', st='font-size:54px;color:#2a1600')
         + pin(T['clave'] + .2, T['entraba'] - .3, P(24.8, 3.4, 2.4), 'CLAVE PRIVADA', '', dx=160, dy=-170, ac=ORO)
         + nr('CON ELLA, ALGUIEN PODÍA', 66, 180, 58, T['con'], S1, cls='ol')
         + tt('CORRER SU PROPIO CÓDIGO', 60, 250, 100, T['correr'], S1, color=ROJO, cls='ol')
         + caja('EN SISTEMAS AFECTADOS', 64, 380, T['afectados'] - .1, S1, fx='flip', cls='rojo tt', st='font-size:54px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['una'] - .35, T['con'] - .3), **KW)


def p07():
    S0, S1 = T['entraba'] - .3, T['andres'] - .3; A.nueva(S0)
    b = (nr('ENTRABA POR', 66, 180, 60, T['entraba'], T['calificacion'] - .1, cls='ol')
         + tt('OPEN SSH', 60, 250, 150, T['open'], T['calificacion'] - .1, color=CIAN, cls='ol')
         + pin(T['open'] + .2, T['calificacion'] - .1, P(21.1, 2.0, 2.2), 'OPEN SSH', 'puerta principal', dx=60, dy=260, ac=CIAN)
         + nr('CALIFICACIÓN DE GRAVEDAD', 66, 180, 56, T['calificacion'], T['ahora2'] - .1, cls='ol')
         + num([[T['d10'], 0], [T['d10'] + .02, 10, .9]], 56, 250, 220, T['gravedad'], T['ahora2'] - .1, f='i', suf='/10', color=ROJO, cls='tt ca ol')
         + caja('MÁXIMA', 64, 500, W('maxima', 662.5), T['ahora2'] - .1, fx='flip', cls='rojo tt', st='font-size:60px')
         + pin(T['gravedad'] + .3, T['ahora2'] - .1, MED, '10 DE 10', 'gravedad', dx=160, dy=-110, ac=ROJO)
         + tt('¿CÓMO LA DESCUBREN?', 60, 180, 100, T['ahora2'], S1, cls='ol')
         + caja('POR ALGO QUE IBA LENTO', 64, 330, T['lento'] - .8, S1, fx='flip', cls='oro tt', st='font-size:56px;color:#2a1600'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['calificacion'] - .3, T['ahora2'] - .25), **KW)


def p08():
    S0, S1 = T['andres'] - .3, T['mucha'] - .3; A.nueva(S0)
    b = (tt('ANDRES FREUND', 60, 180, 110, T['andres'], T['herramienta'] - .1, color=ORO, cls='ol')
         + nr('TRABAJABA EN MICROSOFT', 66, 310, 56, T['microsoft'] - .2, T['herramienta'] - .1, cls='ol')
         + pin(T['andres'] + .2, S1, FRE, 'MICROSOFT', 'andres freund', dx=60, dy=230, ac=ORO)
         + vt('DEBIAN · VERSIÓN DE PRUEBA<br>ALGO VA MÁS LENTO…', 66, 400, 60, T['lento2'] - .5, T['herramienta'] - .1, color='#fff', r=34,
              st='background:rgba(0,0,0,.78);padding:12px 22px')
         + pin(T['ssh2'] + .2, T['herramienta'] - .1, CPU, 'CPU', 'ssh usa mucho procesador', dx=150, dy=-80, ac=ROJO)
         + nr('UNA HERRAMIENTA DE PRUEBAS', 66, 180, 56, T['herramienta'], S1, cls='ol')
         + tt('VALGRIND', 60, 250, 150, T['valgrind'], S1, color=CIAN, cls='ol')
         + caja('LE MARCABA ERRORES', 64, 440, T['errores'] - .4, S1, fx='flip', cls='rojo tt', st='font-size:56px'))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['herramienta'] - .25), **KW)


def p09():
    S0, S1 = T['mucha'] - .3, T['alex'] - .25; A.nueva(S0)
    b = (nr('MUCHA GENTE LO HABRÍA', 66, 180, 60, T['mucha'], T['pero2'] - .1, cls='ol')
         + tt('DEJADO PASAR', 60, 250, 130, W('dejado', 686) - .05, T['pero2'] - .1, cls='ol')
         + tt('PERO ÉL NO', 60, 180, 150, T['pero2'], T['siguio'] - .05, color=ORO, cls='ol')
         + caja('SIGUIÓ JALANDO DEL HILO', 64, 180, T['siguio'], S1, fx='flip', cls='rojo tt', st='font-size:58px')
         + tt('29 · MAR · 2024', 60, 300, 110, T['m29'], S1, color=ORO, cls='ol')
         + nr('LA PUERTA TRASERA SALE A LA LUZ', 66, 440, 58, W('puerta', 693) - .1, S1, cls='ol')
         + pin(T['luz'] - .2, S1, PUERTA, 'DESCUBIERTA', 'puerta trasera', dx=200, dy=-200, ac=ROJO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['siguio'] - .1), **KW)


def p10():
    S0, S1 = T['alex'] - .25, T['mucho'] - .35; A.nueva(S0)
    cita = ('«LA PUERTA TRASERA MÁS EXTENDIDA Y EFECTIVA JAMÁS PLANTADA EN UN SOFTWARE»')
    b = (tt('ALEX STAMOS', 60, 180, 100, T['alex'], T['version'] - .1, color=ORO, cls='ol')
         + caja(cita, 64, 370, T['dijo'] + .3, T['version'] - .1, w=1180, fx='flip', cls='tt', st='font-size:48px;line-height:1.08;white-space:normal')
         + nr('PUDO SER…', 66, 300, 52, T['dijo'], T['version'] - .1, color='#cfd6ff', cls='ol')
         + nr('LA VERSIÓN ARREGLADA', 66, 180, 58, T['version'], S1, cls='ol')
         + tt('5.6.2', 60, 250, 170, T['v562'], S1, color=VERDE, cls='ol')
         + caja('SALIÓ HASTA EL 29 DE MAYO', 64, 460, T['salio'], S1, fx='flip', cls='oro tt', st='font-size:54px;color:#2a1600')
         + pin(T['v562'] + .2, T['salio'], P(10, -1.2, 1.4), '5.6.2', 'arreglada', dx=160, dy=-180, ac=VERDE))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['version'] - .35), **KW)


def p11():
    S0, S1 = T['mucho'] - .35, T['si'] - .3; A.nueva(S0)
    b = (leccion(T['mucho'], S1, 'MUCHO DEL CÓDIGO ABIERTO DEPENDE DE MANTENEDORES CANSADOS', etiqueta='LECCIÓN')
         + caja('ESO TAMBIÉN ES UN RIESGO DE SEGURIDAD', 64, 470, T['riesgo'] - .6, S1, fx='flip', cls='rojo tt', st='font-size:52px')
         + pin(T['cansados'], S1, MANT, 'MANTENEDOR', 'cansado', dx=200, dy=200, ac=CIAN))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['mucho'] - .4), **KW)


def p12():
    S0, S1 = T['si'] - .3, S_FIN; A.nueva(S0)
    b = (leccion(S0, T['esta'] - .15, 'SI ALGO EN TU SISTEMA VA RARO, MÁS LENTO O GASTANDO DE MÁS…', etiqueta='LECCIÓN', fx='cut')
         + caja('NO LO IGNORES: INVESTÍGALO', 64, 420, T['ignores'] - .3, T['esta'] - .15, fx='flip', cls='oro tt', st='font-size:58px;color:#2a1600')
         + pin(T['raro'], T['esta'] - .15, CPU, 'VA RARO', 'más lento', dx=120, dy=60, ac=ROJO)
         + nr('ESTA VEZ, LA CURIOSIDAD DE ANDRÉS…', 66, 180, 58, T['esta'], S1, cls='ol')
         + tt('FRENÓ ALGO ENORME', 60, 260, 120, T['freno'], S1, color=ORO, cls='ol')
         + pin(T['curiosidad'] + .2, S1, FRE, 'CURIOSIDAD', 'andres freund', dx=-260, dy=-150, ac=ORO))
    return A.pagina(S0, S1, b, MUNDO, glitches=GL(T['esta'] - .2), **KW)


PAGINAS = [('c5-01', S_INI, T['proyecto'] - .25, p01), ('c5-02', T['proyecto'] - .25, T['ayuda'] - .2, p02),
           ('c5-03', T['ayuda'] - .2, T['mas'] - .2, p03), ('c5-04', T['mas'] - .2, T['mete'] - .3, p04),
           ('c5-05', T['mete'] - .3, T['una'] - .3, p05), ('c5-06', T['una'] - .3, T['entraba'] - .3, p06),
           ('c5-07', T['entraba'] - .3, T['andres'] - .3, p07), ('c5-08', T['andres'] - .3, T['mucha'] - .3, p08),
           ('c5-09', T['mucha'] - .3, T['alex'] - .25, p09), ('c5-10', T['alex'] - .25, T['mucho'] - .35, p10),
           ('c5-11', T['mucho'] - .35, T['si'] - .3, p11), ('c5-12', T['si'] - .3, S_FIN, p12)]

if __name__ == '__main__':
    A.escribe(CAP, PAGINAS)
