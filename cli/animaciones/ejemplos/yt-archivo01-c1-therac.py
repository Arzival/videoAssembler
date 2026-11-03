"""YouTube · Archivo #01 «5 errores de programación» · Nº1 Therac-25 (559.6–726.8 s). Estilo VHS + Maqueta horizontal.
La historia trágica del video: tono sobrio (nada de «¡BOOM!», nada de cuerpos). Diorama: sala de radioterapia con el
Therac-25 y su consola; al fondo la versión anterior con seguros físicos amarillos; una fila de seis placas (1985–1987);
la columna de dosis «×250»; dos tareas que corren a la misma pieza (condición de carrera) y la casa del refri con leche.
La cinta acompaña: REW a la versión anterior, FF a 1985, PAUSE en «murieron», ● REC en las lecciones.
Uso: python3 cli/animaciones/ejemplos/yt-archivo01-c1-therac.py [ids…]   (SOLO regenera esas páginas si pasas ids)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import archivo_largo as A
from archivo_largo import el, tt, nr, vt, num, caja, pin, cintillo, leccion, capitulo, W, ROJO, ORO, CIAN


def P(s, f, y=0.0):
    """Punto 3D desde (s = horizontal de pantalla, f = hacia la cámara), igual que P() del mundo."""
    return [round((s + f) * .70711, 3), y, round((f - s) * .70711, 3)]

S0C, S1C = 559.6, 726.8
T = dict(
    terac=W('terac-25', 562.5), radio=W('radioterapia', 562), cancer=W('cancer', 562), canada=W('canada', 562), a1982=W('1982', 562),
    versiones=W('versiones', 572), seguros=W('seguros', 572), piezas=W('piezas', 572), peligrosa=W('peligrosa', 572),
    quitaron=W('quitaron', 582), ahora=W('ahora', 582), software=W('software', 582),
    entre=W('entre', 587), a1985=W('1985', 587), a1987=W('1987', 587), seis=W('6', 587), accidentes=W('accidentes', 587),
    pacientes=W('pacientes', 594), x250=W('250', 594), normal=W('normal', 594),
    georgia=W('georgia', 603), junio=W('junio', 603), r200=W('200', 607), rads=W('rats', 607), unidad=W('unidad', 607),
    q15=W('15', 613), q20=W('20', 613),
    tres=W('tres', 618), murieron=W('murieron', 618),
    fallaba=W('fallaba', 622), bug=W('bug', 622), condicion=W('condicion', 626), partes=W('partes', 626), pisandose=W('pisandose', 626),
    explico=W('explico', 633), imagina=W('imagina', 633), companero=W('companero', 633), refri=W('refri', 633), celulares=W('celulares', 633),
    ven=W('ven', 642), leche=W('leche', 642), piden=W('piden', 644), llegan=W('llegan', 644), ninguno=W('ninguno', 646), correcto=W('correcto', 646),
    problema=W('problema', 650), mismo=W('mismo', 652), otro=W('otro', 655), condicion2=W('condicion', 656), peor=W('peor', 658),
    nunca=W('nunca', 658), justo=W('justo', 663), momento=W('momento', 663),
    pruebas=W('pruebas', 666), meses=W('meses', 666), lugar=W('lugar', 666),
    terac2=W('terac', 674), operador=W('operador', 674), modo=W('modo', 674), ocho=W('8', 674), cambiaba=W('cambiaba', 674), otro2=W('otro', 683),
    rapido=W('rapido', 684), corregia=W('corregia', 684), configurada=W('configurada', 684), posible=W('posible', 684),
    corrigieron=W('corrigieron', 691), siguieron=W('siguieron', 691), otroerr=W('otro', 695),
    valor=W('valor', 696), fijo=W('fijo', 696), sumando=W('sumando', 696), desbordaba=W('desbordaba', 701), odometro=W('odometro', 701),
    cero=W('cero', 705), proteccion=W('proteccion', 705), funcionar=W('funcionar', 705),
    asi=W('asi', 709), lastimar=W('lastimar', 709), software2=W('software', 712), fisicas=W('fisicas', 715),
    bug2=W('bug', 718), rapido2=W('rapido', 720), raro=W('raro', 722), pasar=W('pasar', 724))

MUNDO = r"""
const {caja,cil,cono,bola,grupo,letrero,persona,cable,avanza,crece,hunde,vive,brota,cae,cuarto,camion,k,eo,eio,eb,h,mat,brillo,sombra}=M;
const T=__T__;
const add=(...os)=>{for(const o of os)M.scene.add(sombra(o));return os[0]};
const R2=Math.SQRT1_2, P=(s,f,y=0)=>[(s+f)*R2,y,(f-s)*R2];
const en=(o,s,f,y=0)=>{const [x,yy,z]=P(s,f,y);o.position.set(x,yy,z);return o};
const gira=o=>{o.rotation.y=Math.PI/4;return o};
// piso del hospital (largo, sobre la diagonal horizontal)
add(caja(120,.4,120,'#ddd6c8',0,-.4,0));
for(let i=0;i<9;i++){const l=caja(.06,.02,50,'#cfc7b8');en(l,-14+i*7,0,.01);gira(l);add(l)}
// A · sala del Therac-25 (s=0): cuarto en corte + máquina + consola afuera
const salaA=grupo(0,0,0,cuarto(0,0,7.5,7.5,1.3,'#ece7dd','#e3ddd1'));en(salaA,0,0);add(salaA);
const th=thMaquina(false);en(th.g,0,-.2);gira(th.g);add(th.g);
const con=thConsola();en(con.g,3.4,4.6);gira(con.g);add(con.g);
const soft=letrero('SOFTWARE',{w:1.5,h:.4,bg:'#2b2e35',fg:'#7dffa1',grosor:.06});const gSoft=gira(grupo(0,0,0,soft));en(gSoft,3.4,4.6,1.95);add(gSoft);
// seguros que vuelven en la lección final (amarillos, sobre el Therac-25)
const vuelven=[[.05,2.15],[1.05,2.15],[-1.35,3.0]].map(([x,y])=>{const s=grupo(x,y,.55,caja(.36,.36,.14,'#f2c14e'),caja(.36,.07,.15,'#22252b',0,.14,0));th.g.add(s);s.userData.s=1;return s});
// B · versión anterior con seguros físicos (s=-12)
const salaB=grupo(0,0,0,cuarto(0,0,7.5,7.5,1.3,'#e4dccb','#d9d0bf'));en(salaB,-12,0);add(salaB);
const th20=thMaquina(true,'#e2ddd2');en(th20.g,-12,-.2);gira(th20.g);add(th20.g);
// C · placas de los seis accidentes (s=10…16.5) y columna de dosis (s=20)
const placas=['1985','1985','1985','1986','1986','1987'].map((a,i)=>{const p=thPlaca(a);en(p.g,9.6+i*1.35,0);gira(p.g);p.g.userData.s=1;add(p.g);return p});
const base=caja(.7,.04,.7,'#3c6fb8');en(base,19.4,.6);add(base);base.userData.s=1;
const col=caja(.7,10,.7,'#d9483b');en(col,20.6,.6);add(col);col.userData.s=1;
// D · condición de carrera (s=27): dos tareas corren hacia la misma pieza
const mRojo=brillo('#d9483b',.6),mPieza=mat('#efebe3');
const pieza=caja(1.0,1.0,1.0,'#efebe3');en(pieza,29.5,0);add(pieza);pieza.userData.s=1;
const pietxt=letrero('DATO',{w:.9,h:.32,bg:'#efebe3',fg:'#22252b',grosor:.02});const gPt=gira(grupo(0,0,0,pietxt));en(gPt,29.5,.52,.34);add(gPt);
const carrilA=cable([P(25.5,-2.4,.03),P(27.6,-1.2,.03),P(28.9,-.3,.03)],.06,'#3c6fb8');add(carrilA);
const carrilB=cable([P(25.5,2.4,.03),P(27.6,1.2,.03),P(28.9,.3,.03)],.06,'#d9a441');add(carrilB);
const ta=thTarea('#3c6fb8'),tb=thTarea('#d9a441');add(ta,tb);
// E · casa (s=40): dos cuartos con una figurita cada uno, cocina con refri al centro, calle al frente
const casa=grupo(0,0,0,caja(9.4,.16,6,'#e3ddd1'));en(casa,46,0);gira(casa);add(casa);
const muroM=caja(.16,2.2,3.6,'#ece7dd',0,0,1.2);const gM=gira(grupo(0,0,0,muroM));en(gM,46,0);add(gM);
const fondo=caja(9.4,2.2,.16,'#ece7dd',0,0,-3);const gF=gira(grupo(0,0,0,fondo));en(gF,46,0);add(gF);
const ref=thRefri();ref.g.userData.s=1.45;en(ref.g,46,-2.0);gira(ref.g);add(ref.g);
const yo=persona('#f0d9a8');yo.userData.s=1.7;en(yo,43.2,.6);add(yo);const tu=persona('#bcd3e6');tu.userData.s=1.7;en(tu,48.8,.6);add(tu);
const leches=[0,1].map(i=>{const l=thLeche();ref.g.add(l);l.position.set(-.22+i*.44,1.04,.05);l.userData.s=1;return l});
const calle=caja(30,.03,2.2,'#bdb5a6');const gC=gira(grupo(0,0,0,calle));en(gC,46,5.2);add(gC);
const camA=camion('#d9483b'),camB=camion('#3c6fb8');add(camA,camB);camB.rotation.y=Math.PI;

const C=(s,f,Z,o={})=>{const [x,,z]=P(s-(o.dx??.8)*Z,f);return {x,y:o.y??1.2,z,Z,az:45,el:o.el??30}};
M.camara([[0,C(0,0,4.4,{y:3.2})],
 [T.terac-.3,C(0,0,4.0,{y:3.2}),.01],
 [T.versiones-.35,C(-12,0,3.8,{y:3.1}),1.0],
 [T.quitaron-.4,C(0,0,4.0,{y:3.2}),1.0],
 [T.software-.4,C(1.8,3.2,4.4,{y:1.2,dx:.8}),.9],
 [T.entre-.25,C(13,0,4.4,{y:1.0}),1.0],
 [T.pacientes-.2,C(20,.6,3.6,{y:1.0}),.9],
 [T.x250-.1,C(20,.6,6.6,{y:5.2,dx:.55}),1.4],
 [T.georgia-.3,C(9.6,0,2.6,{y:.9,dx:.9}),1.0],
 [T.q20+.2,C(13,0,4.4,{y:1.0}),.9],
 [T.fallaba,C(27.5,0,4.4,{y:.8,dx:.4}),1.1],
 [T.imagina-.4,C(46,0,5.0,{y:1.8,dx:.8}),1.2],
 [T.problema-.2,C(46,0,4.8,{y:1.8,dx:.8}),1.2],
 [T.pruebas-.4,C(27.5,0,4.4,{y:.8,dx:.4}),1.2],
 [T.terac2-.4,C(3.4,4.6,2.4,{y:1.1,dx:.95}),1.2],
 [T.configurada-.4,C(0,-.2,3.6,{y:1.8,dx:.85}),1.0],
 [T.corrigieron-.2,C(13,0,4.4,{y:1.0}),1.1],
 [T.valor-.2,C(0,-.2,3.2,{y:2.4,dx:.9}),1.1],
 [T.asi-.3,C(0,0,4.6,{y:1.8,dx:.7}),1.4],
 [T.bug2,C(1.2,2,5.2,{y:1.6,dx:.6}),1.6]]);

const linea=(o,a,b,p)=>{const x=a[0]+(b[0]-a[0])*p,z=a[2]+(b[2]-a[2])*p;o.position.set(x,0,z)};
return t=>{
  // A · la sala se arma con el capítulo
  crece(th.g,t,T.terac-.25,.6);
  // B · seguros físicos: laten amarillos; en «los quitaron» los del Therac-25 nunca están
  vive(th20.g,t,T.versiones-.5);
  th20.seguros.forEach((s,i)=>{const p=k(t,T.seguros+i*.12,.4);s.scale.setScalar(.6+.4*eb(p)+(t>T.seguros&&t<T.quitaron?Math.sin(t*6+i)*.06:0))});
  // consola + «SOFTWARE»
  vive(con.g,t,T.quitaron+.6);vive(gSoft,t,T.software-.1,T.entre+.6);
  con.pant.material.emissiveIntensity=.9+(t>T.operador&&t<T.posible?Math.sin(t*9)*.4:0);
  // C · placas: aparecen una a una con «6 accidentes»; tres quedan con banda oscura en «murieron»
  placas.forEach((p,i)=>{brota(p.g,t,T.a1985-.1+i*.42,.4);p.banda.visible=t>=T.tres+.3+i*.3&&i<3});
  // columna de dosis: normal (azul, mínima) y ×250 (sube en 1.6 s)
  brota(base,t,T.pacientes);base.visible=base.visible&&t<T.tres;
  const pc=eio(k(t,T.x250,1.6));col.visible=t>=T.x250&&t<T.tres;col.scale.set(1,Math.max(.0001,pc),1);
  // D · condición de carrera: dos tareas corren y llegan a la vez a la pieza
  const pa=eio(k(t,T.partes,2.4)),pb=eio(k(t,T.partes+.1,2.3));
  ta.visible=tb.visible=t>=T.fallaba&&t<T.explico+2;
  linea(ta,P(25.5,-2.4),P(28.8,-.45),pa);linea(tb,P(25.5,2.4),P(28.8,.45),pb);
  avanza(carrilA,t>=T.fallaba?k(t,T.fallaba,.8):0);avanza(carrilB,t>=T.fallaba?k(t,T.fallaba+.1,.8):0);
  crece(pieza,t,T.bug-.2);brota(gPt,t,T.bug);
  const choque=t>T.pisandose-.3&&t<T.explico+1.5;pieza.material=choque?mRojo:mPieza;mRojo.emissiveIntensity=.5+.4*Math.sin(t*12);
  // y vuelven en «pasan las pruebas»: corren otra vez y no chocan (la prueba no los junta)
  if(t>=T.pruebas-.2&&t<T.terac2){ta.visible=tb.visible=true;const q=(t-T.pruebas)%2.2/2.2;linea(ta,P(25.5,-2.4),P(28.8,-.45),eio(q));linea(tb,P(25.5,2.4),P(28.8,.45),eio(Math.max(0,q-.45)))}
  // E · casa: figuritas, el refri abre al «revisar», llegan dos camiones con leche
  vive(casa,t,T.explico-.3);vive(gM,t,T.explico-.15);vive(gF,t,T.explico-.15);vive(ref.g,t,T.refri-.35);
  brota(yo,t,T.imagina+.6);brota(tu,t,T.companero);vive(gC,t,T.piden-.6);
  ref.puerta.rotation.y=-1.35*eo(k(t,T.ven-.2,.4))*(1-eio(k(t,T.leche+.4,.4)))-1.35*eo(k(t,T.llegan+.15,.4));
  const pA=eio(k(t,T.piden+.1,1.0)),pB=eio(k(t,T.piden+.1,1.0));
  camA.visible=camB.visible=t>=T.piden&&t<T.problema+3;
  linea(camA,P(36,5.2),P(44.4,5.2),pA);linea(camB,P(56,5.2),P(47.6,5.2),pB);
  leches.forEach((l,i)=>brota(l,t,T.llegan+.25+i*.25));
  // la sala: luz baja en el golpe; lámpara verde = protección; se vuelve roja en la configuración imposible y se apaga en cero
  M.luz(1-.5*k(t,T.tres-.2,.8)*(1-k(t,T.fallaba-.2,.8)));
  const lam=th.lampara.material;
  if(t>=T.cero+.1&&t<T.asi){lam.color.set('#3a3d48');lam.emissive.set('#000');lam.emissiveIntensity=0}
  else if(t>=T.configurada&&t<T.corrigieron){lam.color.set('#ff3347');lam.emissive.set('#ff3347');lam.emissiveIntensity=1.2+Math.sin(t*10)*.8}
  else{lam.color.set('#69d17c');lam.emissive.set('#69d17c');lam.emissiveIntensity=1.4}
  // lección: los seguros físicos regresan
  vuelven.forEach((s,i)=>{s.visible=t>=T.fisicas-.1+i*.15;if(s.visible)brota(s,t,T.fisicas-.1+i*.15)});
};
""".replace('__T__', json.dumps(T))

MODOS = [(S0C, 'PLAY'), (T['versiones'] - .4, 'REW'), (T['versiones'] + .9, 'PLAY'), (T['entre'] - .3, 'FF'), (T['a1985'] + .4, 'PLAY'),
         (T['tres'] - .15, 'PAUSE'), (T['fallaba'] - .2, 'PLAY'), (T['asi'] - .1, 'REC')]
FECHAS = [(S0C, '---. -- 1982'), (T['versiones'] - .4, '---. -- 1979'), (T['quitaron'] - .3, '---. -- 1982'), (T['entre'] - .2, '---. -- 1985'),
          (T['georgia'], 'JUN. -- 1985'), (T['fallaba'] - .2, '---. -- 1986'), (T['corrigieron'], '---. -- 1987')]
WARPS = []
OSC = '--c1:#3a3d48;--c2:#14151b'   # caja oscura y sobria


def pag(S0, S1, body, glitches=()):
    A.nueva(S0)
    return A.pagina(S0, S1, body() if callable(body) else body, MUNDO, cap='c1-therac', glitches=list(glitches),
                    modos=MODOS, fechas=FECHAS, warps=WARPS)


def p1():
    return pag(559.6, 573.5, lambda: (
        capitulo(559.6, 562.55, 1, 'El Therac-25', 'RADIOTERAPIA · 1982')
        + tt('THERAC-25', 60, 180, 120, T['terac'], 573.4, cls='ol')
        + nr('MÁQUINA DE RADIOTERAPIA', 64, 320, 60, T['radio'], 573.4, color=ORO, cls='ol')
        + caja('PARA TRATAR EL CÁNCER<br>CON RADIACIÓN', 60, 420, T['cancer'] - .2, 573.4, fx='wipe', cls='tt', st='font-size:46px;line-height:1.05')
        + pin(T['canada'] - .1, 573.4, P(-1.35, -.2, 3.3), 'HECHO EN CANADÁ', 'fabricante', dx=-420, dy=-90)
        + cintillo('LANZAMIENTO', 'SALIÓ AL MERCADO A FINALES DE 1982', T['a1982'] - .4, 573.4)),
        glitches=A.g_capitulo(559.6, 562.55))


def p2():
    return pag(573.5, 588.2, lambda: (
        nr('VERSIONES ANTERIORES', 64, 180, 64, T['versiones'], T['quitaron'] - .3, color=ORO, cls='ol')
        + tt('SEGUROS FÍSICOS', 60, 260, 110, T['seguros'], T['quitaron'] - .3, cls='ol')
        + caja('PIEZAS DE HARDWARE QUE IMPEDÍAN<br>UNA DOSIS PELIGROSA', 60, 410, T['piezas'] - .1, T['quitaron'] - .3, fx='wipe', cls='tt', st='font-size:44px;line-height:1.05')
        + pin(T['seguros'] + .2, T['quitaron'] - .3, P(-11.95, .35, 2.3), 'SEGURO FÍSICO', 'hardware', dx=-330, dy=170, ac=ORO)
        + tt('EN EL THERAC-25…', 60, 180, 84, T['quitaron'] - .3, 588.1, cls='ol')
        + caja('LOS QUITARON', 64, 300, T['quitaron'], 588.1, fx='pop', cls='rojo tt', st='font-size:72px')
        + caja('LA SEGURIDAD DEPENDÍA<br>DEL SOFTWARE', 60, 450, T['software'] - .5, 588.1, fx='wipe', cls='tt', st='font-size:50px;line-height:1.05')),
        glitches=[(T['versiones'] - .45, .3, .8), (T['quitaron'] - .45, .3, .6)])


def p3():
    return pag(588.2, 603.0, lambda: (
        tt('1985 – 1987', 60, 180, 110, T['a1985'], T['pacientes'] - .2, cls='ol')
        + caja('AL MENOS <span style="color:#ffcf3a">6</span> ACCIDENTES', 64, 330, T['seis'] - .2, T['pacientes'] - .2, fx='flip', cls='tt', st=f'font-size:58px;{OSC}')
        + nr('HUBO PACIENTES QUE RECIBIERON DOSIS', 64, 180, 52, T['pacientes'], 602.9, color='#fff', cls='ol')
        + tt('HASTA', 60, 250, 70, T['x250'] - .3, 602.9, color=ORO, cls='ol')
        + num([[T['x250'], 1], [T['x250'] + .02, 250, 1.6]], 56, 320, 170, T['x250'], 602.9, f='c', pre='×', color=ROJO, cls='tt ca ol')
        + nr('VECES MÁS ALTAS DE LO NORMAL', 64, 510, 52, T['normal'] - .9, 602.9, color='#fff', cls='ol')
        + pin(T['pacientes'] + .3, 602.9, P(19.4, .6, .1), 'NORMAL', 'dosis', dx=-260, dy=90, ac=CIAN)),
        glitches=[(T['entre'] - .3, .3, .7), (T['pacientes'] - .25, .26, .5)])


def p4():
    return pag(603.0, 618.6, lambda: (
        vt('GEORGIA · JUNIO DE 1985', 64, 180, 64, T['georgia'] - .1, 618.5, color=ORO, r=30, st='background:rgba(5,10,40,.8);padding:4px 14px')
        + caja('<div class="vt" style="font-size:34px;color:#cfd6ff">DEBÍA RECIBIR</div>'
               f'<div class="tt" style="font-size:96px">200 <span style="font-size:.55em">RADS</span></div>', 60, 270, T['r200'] - .3, 618.5, w=560, fx='flip')
        + vt('RAD = UNIDAD EN QUE SE MIDE LA DOSIS', 66, 470, 40, T['unidad'] - .2, T['q15'] - .3, color='#fff', r=40, st='background:rgba(5,10,40,.8);padding:4px 14px')
        + caja('<div class="vt" style="font-size:34px;color:#ffd6d9">LE DIERON, SEGÚN LOS CÁLCULOS</div>'
               f'<div class="tt" style="font-size:96px">15,000–20,000</div>', 60, 470, T['q15'] - .25, 618.5, w=900, fx='flip', cls='rojo')
        + pin(T['georgia'], 618.5, P(9.6, 0, 1.5), 'GEORGIA', 'junio 1985', dx=200, dy=-170, ac=ORO)),
        glitches=[(T['georgia'] - .35, .28, .5)])


def p5():
    return pag(618.6, 633.7, lambda: (
        caja('EN TRES DE LOS CASOS,<br>LOS PACIENTES MURIERON', 60, 200, T['tres'], T['fallaba'] - .3, fx='cut', cls='tt', st=f'font-size:58px;line-height:1.08;{OSC}')
        + nr('POR LA SOBREDOSIS', 64, 370, 50, T['murieron'] + .6, T['fallaba'] - .3, color='#cfd6ff', cls='ol')
        + nr('LO QUE FALLABA', 64, 180, 56, T['fallaba'], 633.6, color=ORO, cls='ol')
        + tt('UNA CONDICIÓN<br>DE CARRERA', 60, 250, 104, T['condicion'] - .1, 633.6, cls='ol', st='line-height:1')
        + caja('DOS PARTES DEL PROGRAMA, AL MISMO<br>TIEMPO, PISÁNDOSE', 60, 500, T['partes'] - .2, 633.6, fx='wipe', cls='tt', st='font-size:40px;line-height:1.08')
        + pin(T['partes'] + .2, 633.6, P(28.2, -.9, 1.0), 'TAREA A', '', dx=-160, dy=-150, ac=CIAN)
        + pin(T['partes'] + .3, 633.6, P(28.2, .9, 1.0), 'TAREA B', '', dx=60, dy=120, ac=ORO)),
        glitches=[(T['tres'] - .2, .25, .5), (T['fallaba'] - .25, .3, .7)])


def p6():
    return pag(633.7, 651.2, lambda: (
        nr('TE LO EXPLICO CON ALGO DE TODOS LOS DÍAS', 64, 180, 50, T['explico'], T['ven'] - .2, color=ORO, cls='ol')
        + tt('EL REFRI', 60, 250, 110, T['refri'] - .1, T['ven'] - .2, cls='ol')
        + caja('TÚ Y TU COMPAÑERO LO REVISAN<br>AL MISMO TIEMPO', 60, 400, T['imagina'] + .3, T['ven'] - .2, fx='wipe', cls='tt', st='font-size:44px;line-height:1.05')
        + pin(T['imagina'] + .7, 651.1, P(43.2, .6, 2.0), 'TÚ', '', dx=-130, dy=-120, ac=CIAN)
        + pin(T['companero'] + .1, 651.1, P(48.8, .6, 2.0), 'COMPAÑERO', '', dx=60, dy=-150, ac=ORO)
        + vt('LECHE: 0', 64, 200, 90, T['ven'], T['piden'] - .1, color=ROJO, r=30, st='background:rgba(5,10,40,.8);padding:4px 14px')
        + nr('LOS DOS VEN QUE NO HAY', 64, 320, 56, T['ven'] + .2, T['piden'] - .1, color='#fff', cls='ol')
        + tt('LOS DOS PIDEN LECHE', 60, 200, 84, T['piden'], 651.1, cls='ol')
        + caja('LLEGAN <span style="color:#ffcf3a">DOS</span>', 64, 320, T['llegan'], 651.1, fx='pop', cls='tt', st='font-size:72px')
        + caja('NINGUNO SE EQUIVOCÓ ✓', 64, 470, T['ninguno'], 651.1, fx='flip', cls='oro tt', st='font-size:44px')),
        glitches=[(T['explico'] - .3, .3, .7)])


def p7():
    return pag(651.2, 666.7, lambda: (
        tt('AL MISMO TIEMPO,<br>SIN SABER DEL OTRO', 60, 180, 84, T['mismo'] - .3, T['peor'] - .3, cls='ol', st='line-height:1.02')
        + caja('ESO ES UNA CONDICIÓN DE CARRERA', 60, 400, T['condicion2'] - .2, T['peor'] - .3, fx='wipe', cls='rojo tt', st='font-size:46px')
        + nr('Y LO PEOR…', 64, 180, 64, T['peor'] - .1, 666.6, color=ORO, cls='ol')
        + tt('CASI NUNCA PASABA', 60, 270, 100, T['nunca'] - .2, 666.6, cls='ol')
        + caja('SOLO SI LOS DOS REVISABAN<br>JUSTO EN EL MISMO MOMENTO', 60, 420, T['justo'] - .6, 666.6, fx='wipe', cls='tt', st='font-size:44px;line-height:1.05')
        + el('<div class="vt" style="font-size:40px;color:#fff;margin-bottom:14px">LÍNEA DE TIEMPO</div>'
             '<div style="width:720px;height:22px;background:#2b2e35;border:3px solid #fff;position:relative">'
             '<div style="position:absolute;left:420px;top:-18px;width:18px;height:52px;background:#ff3347;box-shadow:0 0 14px #ff3347"></div></div>'
             '<div class="vt" style="font-size:40px;color:#ffcf3a;margin-top:14px;margin-left:330px">↑ JUSTO AQUÍ</div>', 60, 590, T['justo'], 666.6, 'wipe', .4,
             st='background:rgba(5,10,40,.8);padding:16px 22px')),
        glitches=[(T['peor'] - .35, .28, .5)])


def p8():
    return pag(666.7, 683.9, lambda: (
        nr('POR ESO, ESTOS BUGS', 64, 180, 56, T['pruebas'] - 1.4, T['terac2'] - .3, color=ORO, cls='ol')
        + vt('PRUEBA 1 ....... OK<br>PRUEBA 2 ....... OK<br>PRUEBA 3 ....... OK', 66, 260, 54, T['pruebas'] - .4, T['terac2'] - .3, color='#7dffa1', r=40, st='background:rgba(5,10,40,.8);padding:4px 14px')
        + caja('…Y APARECEN MESES DESPUÉS', 60, 470, T['meses'] - .2, T['terac2'] - .3, fx='flip', cls='rojo tt', st='font-size:46px')
        + nr('EN EL THERAC-25, UNA DE LAS FALLAS:', 64, 180, 52, T['terac2'] - .1, 683.8, color=ORO, cls='ol')
        + tt('EL OPERADOR ELEGÍA UN MODO…', 60, 250, 72, T['operador'] - .2, T['modo'] + .2, cls='ol')
        + caja('<div class="vt" style="font-size:30px;color:#7dffa1">CONSOLA DEL OPERADOR</div>'
               '<div class="vt" data-dummy style="font-size:58px;line-height:1.1;color:#7dffa1">MODO: <span style="color:#fff">X</span>  (RAYOS X)</div>', 60, 260,
               T['modo'] - .3, T['cambiaba'] - .1, w=760, fx='flip', st='--c1:#0d1a12;--c2:#050a07')
        + caja('<div class="vt" style="font-size:30px;color:#7dffa1">CONSOLA DEL OPERADOR</div>'
               '<div class="vt" style="font-size:58px;line-height:1.1;color:#7dffa1">MODO: <span style="color:#ffcf3a">E</span>  (ELECTRONES)</div>', 60, 260,
               T['cambiaba'] - .1, 683.8, w=760, fx='cut', st='--c1:#0d1a12;--c2:#050a07')
        + caja('<div class="vt" style="font-size:30px;color:#cfd6ff">LO CAMBIABA EN</div>'
               '<div class="tt" style="font-size:80px">&lt; 8 SEG</div>', 60, 460, T['ocho'] - .2, 683.8, w=420, fx='pop', cls='rojo')
        + pin(T['operador'], 683.8, P(3.4, 4.6, 1.7), 'OPERADOR', 'consola', dx=150, dy=-160, ac=CIAN)),
        glitches=[(T['terac2'] - .45, .3, .7)])


def p9():
    return pag(683.9, 696.4, lambda: (
        nr('SI ESCRIBÍA RÁPIDO Y CORREGÍA…', 64, 180, 56, T['rapido'] - .5, T['corrigieron'] - .3, color=ORO, cls='ol')
        + caja('CONFIGURACIÓN QUE NUNCA<br>DEBIÓ SER POSIBLE', 60, 270, T['configurada'] - .2, T['corrigieron'] - .3, fx='flip', cls='rojo tt', st='font-size:56px;line-height:1.05')
        + pin(T['configurada'], T['corrigieron'] - .3, P(-1.35, -.2, 3.5), 'ESTADO', 'imposible', dx=170, dy=-120, ac=ROJO)
        + caja('LO CORRIGIERON ✓', 64, 200, T['corrigieron'], 696.3, fx='flip', cls='oro tt', st='font-size:50px')
        + tt('PERO LOS ACCIDENTES<br>SIGUIERON', 60, 320, 84, T['siguieron'] - .4, 696.3, cls='ol', st='line-height:1.02')
        + caja('HABÍA OTRO ERROR', 64, 520, T['otroerr'] - .1, 696.3, fx='pop', cls='rojo tt', st='font-size:56px')),
        glitches=[(T['corrigieron'] - .3, .3, .6)])


def p10():
    # contador de 1 byte (0–255): sube en vez de quedarse fijo, llega a 255 y regresa a 000 → la protección se apaga
    sube = [[T['valor'], 0], [T['sumando'] - .3, 240, T['desbordaba'] - T['sumando']], [T['desbordaba'], 255, .7]]
    return pag(696.4, 709.5, lambda: (
        nr('UN VALOR QUE DEBÍA QUEDARSE FIJO…', 64, 180, 52, T['valor'], 709.4, color=ORO, cls='ol')
        + caja('<div class="vt" style="font-size:32px;color:#cfd6ff">CONTADOR · 1 BYTE (0–255)</div>'
               f'<div class="tt" style="font-size:150px;letter-spacing:.06em"><span data-n=\'{json.dumps(sube)}\' data-f="i">0</span></div>',
               60, 260, T['fijo'] - .3, T['desbordaba'] + .9, w=640, fx='flip', st='height:300px')
        + caja('<div class="vt" style="font-size:32px;color:#ffd6d9">SE DESBORDÓ</div>'
               '<div class="tt" style="font-size:150px;letter-spacing:.06em">000</div>', 60, 260, T['desbordaba'] + .9, 709.4, w=640, fx='cut', cls='rojo', st='height:300px')
        + nr('…COMO EL ODÓMETRO DEL COHETE', 64, 590, 52, T['odometro'] - .3, 709.4, color='#fff', cls='ol')
        + caja('PROTECCIÓN: <span style="color:#7dffa1">ON</span>', 760, 260, T['valor'], T['cero'] + .1, fx='wipe', cls='tt', st=f'font-size:46px;{OSC}')
        + caja('PROTECCIÓN: <span style="color:#ff3347">OFF</span>', 760, 260, T['cero'] + .1, 709.4, fx='cut', cls='tt', st=f'font-size:46px;{OSC}')),
        glitches=[(T['desbordaba'] + .85, .22, .6)])


def p11():
    return pag(709.5, 726.8, lambda: (
        leccion(T['asi'] - .1, T['bug2'] - .3, 'SI TU CÓDIGO CONTROLA ALGO QUE PUEDE LASTIMAR A ALGUIEN, NO CONFÍES SOLO EN EL SOFTWARE')
        + caja('LAS PROTECCIONES FÍSICAS EXISTEN POR ALGO', 60, 470, T['fisicas'] - .9, T['bug2'] - .3, fx='wipe', cls='oro tt', st='font-size:42px')
        + leccion(T['bug2'] - .2, 726.7, 'UN BUG QUE SOLO PASA SI ESCRIBES MUY RÁPIDO NO ES UN BUG RARO:', etiqueta='Y ADEMÁS…')
        + caja('ES UN BUG QUE VA A PASAR', 60, 470, T['raro'] + .5, 726.7, fx='pop', cls='rojo tt', st='font-size:60px')
        + pin(T['fisicas'], T['bug2'] - .3, P(.05, .35, 2.3), 'SEGUROS FÍSICOS', 'de vuelta', dx=180, dy=-150, ac=ORO)),
        glitches=[(T['bug2'] - .3, .28, .5)])


PAGINAS = [('c1-01', 559.6, 573.5, p1), ('c1-02', 573.5, 588.2, p2), ('c1-03', 588.2, 603.0, p3), ('c1-04', 603.0, 618.6, p4),
           ('c1-05', 618.6, 633.7, p5), ('c1-06', 633.7, 651.2, p6), ('c1-07', 651.2, 666.7, p7), ('c1-08', 666.7, 683.9, p8),
           ('c1-09', 683.9, 696.4, p9), ('c1-10', 696.4, 709.5, p10), ('c1-11', 709.5, S1C, p11)]

if __name__ == '__main__':
    A.escribe('c1-therac', PAGINAS)
