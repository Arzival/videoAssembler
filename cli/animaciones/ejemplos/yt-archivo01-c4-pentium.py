"""YouTube · Archivo #01 «5 errores de programación» · Nº4 el Pentium que no sabía dividir (167.5–294.3 s).
Estilo VHS + Maqueta horizontal (archivo_largo.py). Diorama: un chip Pentium gigante al centro con su tabla interna como
rejilla de celdas (cinco se caen y dejan huecos rojos), el escritorio de Thomas Nicely con su pizarrón a la derecha, el
edificio de Intel a la izquierda (cajas de procesadores que salen y luego regresan), la gente enojada, el letrero de IBM que se
apaga, nieve en diciembre y, al final, un cohete al fondo que despega (puente al Nº3).
Uso: python3 cli/animaciones/ejemplos/yt-archivo01-c4-pentium.py [ids…]   (SOLO esas páginas; sin ids escribe overlays/lote)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import archivo_largo as A
from archivo_largo import el, tt, nr, vt, num, caja, pin, cintillo, leccion, perdidas, capitulo, ROJO, ORO, CIAN

CAP, S0C, S1C = 'c4-pentium', 167.5, 294.3
# anclas (segundos del video final, de voz/palabras.json)
T = dict(n4=167.69, y1994=170.70, estrella=173.84, intel=174.70, profesor=175.60, nicely=177.01, calculos=178.85,
         nota=180.90, cuadran=182.61, codigo=183.89, compilador=184.62, todo=186.21, descarta=188.08, octubre=191.01,
         imposible=193.11, error=194.58, procesador=196.12, divisiones=197.48, ejemplo=200.49, n1=202.64, entre=207.40,
         n2=208.20, salia=213.47, causa=215.37, tabla=217.32, rapido=218.94, esa=219.69, mil=221.44, valor=223.13,
         cinco=223.66, falta=225.01, cinco2=226.37, aviso=227.59, giro=229.56, sabia=230.91, junio=232.13, dicho=233.19,
         retirado=234.72, publico=238.31, grave=239.69, nunca=241.53, cierto=243.85, raro=245.32, revista=246.58,
         nueve=249.58, ofrecio=252.69, solo=255.05, demostrara=255.88, enojo=258.49, ibm=261.33, vender=262.13,
         diciembre=265.46, rindio=266.78, todos=268.39, costo=269.70, m475=270.49, asique=274.49, hecho=276.71,
         decidir=278.93, esconderlo=282.75, caro=284.11, pero=287.79, siguiente=290.43, cohete=292.90)
FALTAN = [7, 23, 46, 58, 81]   # índices de las celdas que se caen (tabla de 10×10)

MUNDO = r"""
const {caja,cil,cono,bola,grupo,letrero,persona,cable,avanza,crece,hunde,vive,brota,cae,oscila,k,eo,eio,eb,h,mat,brillo,sombra}=M;
const T=__T__, FALTAN=__F__;
const add=(...os)=>{for(const o of os)M.scene.add(sombra(o));return os[0]};
const R2=Math.SQRT1_2, P=(s,f,y=0)=>[(s+f)*R2,y,(f-s)*R2];
const en=(o,s,f,y=0)=>{const [x,yy,z]=P(s,f,y);o.position.set(x,yy,z);return o};
add(caja(90,.4,90,'#ddd6c8',0,-.4,0));
// --- centro: el chip con su tabla
const pd=en(grupo(0,0,0,caja(5.6,.6,5.6,'#ece7dd'),caja(5.8,.12,5.8,'#c9c0b0',0,.6,0)),0,0);pd.userData.s=1;add(pd);
const CH=chipPentium(10,4.2);en(CH.g,0,0,.72);CH.g.rotation.y=Math.PI/4;add(CH.g);
const nombre=letrero('PENTIUM',{w:3.2,h:.8,bg:'#22252b',fg:'#f6f3ec',grosor:.08});const ng=grupo(0,0,0,nombre);en(ng,0,4.5);ng.rotation.y=Math.PI/4;ng.userData.s=1;add(ng);
const huecos=FALTAN.map(i=>CH.hueco(CH.celdas[i]));
// --- izquierda: Intel (puerta hacia la cámara)
const IN=edificio('intel',4.2,4.6,3.2,'#e9e4da',{bg:'#2a6fd6',fg:'#fff'});en(IN.g,-11,0);IN.g.rotation.y=Math.PI/4;add(IN.g);
const banda=en(grupo(0,0,0,caja(7.5,.25,.9,'#5d636d')),-6.6,1.6);banda.rotation.y=Math.PI/4;banda.userData.s=1;add(banda);
const sale=[...Array(10)].map(()=>add(cajaCPU()));       // cajas que siguen saliendo (no las retiraron)
const pila=[...Array(24)].map(()=>add(cajaCPU('#d9483b'))); // cajas devueltas
const conf=letrero('CONFIDENCIAL\nJUNIO 1994',{w:2.6,h:1.3,bg:'#f4f1ea',fg:'#d9483b',grosor:.06,marco:'#d9483b'});const cg=grupo(0,0,0,conf);en(cg,-7.2,.6,0);cg.rotation.y=Math.PI/4;cg.userData.s=1;add(cg);
const form=letrero('CAMBIO SOLO SI\nDEMUESTRAS QUE\nTE AFECTA',{w:2.4,h:1.6,bg:'#f4f1ea',fg:'#22252b',grosor:.06,marco:'#22252b'});
const fg=grupo(0,0,0,caja(.08,1.2,.08,'#6d7480',0,0,0),form);form.position.y=1.1;en(fg,-8.4,2.6);fg.rotation.y=Math.PI/4;fg.userData.s=1;add(fg);
const gente=multitud(16,3.2,5);gente.forEach((p,i)=>{const [x,,z]=P(-6.2,4.4);p.position.x+=x;p.position.z+=z;add(p)});
// prensa y revista (cuando se hace público)
const prensa=[0,1,2,3].map(i=>{const g=grupo(0,0,0,persona(['#e8e2d6','#bcd3e6','#f0d9a8','#d6c4e0'][i]),caja(.32,.22,.22,'#2b2e35',0,.9,.12),caja(.12,.12,.14,'#55595f',0,.94,.27));
  en(g,-9.4+i*.75,3.2+(i%2)*.5);g.rotation.y=Math.PI/4+Math.PI;g.userData.s=1;return add(g)});
const diarios=[0,1,2].map(i=>{const l=letrero('DIARIO\nFALLA EN EL PENTIUM',{w:1.5,h:1,bg:'#f4f1ea',fg:'#22252b',grosor:.03});l.rotation.x=-Math.PI/2;
  const g=grupo(0,0,0,l);en(g,-8.2+i*.9,4.6-i*.3,.03);g.rotation.y=Math.PI/4+(i-1)*.25;g.userData.s=1;return add(g)});
const revista=letrero('REVISTA\n1 DE CADA\n9,000,000,000',{w:1.8,h:2.4,bg:'#d9483b',fg:'#fff',grosor:.06});
const rv=grupo(0,0,0,revista);en(rv,-8.2,2.4,0);rv.rotation.y=Math.PI/4;revista.rotation.x=-.2;rv.userData.s=1;add(rv);
const alfombra=en(grupo(0,0,0,caja(2.6,.06,1.8,'#a8443a')),-9.6,4.8);alfombra.rotation.y=Math.PI/4;alfombra.userData.s=1;add(alfombra);
const bulto=add(cajaCPU('#d9483b'));
// --- derecha: el escritorio de Nicely con el pizarrón
const es=grupo(0,0,0,caja(1.8,.75,.9,'#c9b79c'),caja(.9,.55,.06,'#2b2e35',0,.75,-.22),persona('#f0d9a8',0,.8));
const pant=new THREE.Mesh(new THREE.BoxGeometry(.78,.45,.02),brillo('#7fd6ff',.8));pant.position.set(0,1.02,-.18);es.add(pant);
for(let i=0;i<5;i++)es.add(caja(.32,.02,.42,'#f4f1ea',-.6+h(i)*.3,.75+i*.022,.1+h(i+3)*.2));
es.userData.s=1;en(es,9,.6);es.rotation.y=Math.PI/4;add(es);
const pz=pizarron('4,195,835 ÷ 3,145,727\n= 1.33373906…  ¡MAL!');en(pz,9,-1.8);pz.rotation.y=Math.PI/4;add(pz);
const sobreV=add(M.sobre());sobreV.scale.setScalar(2.6);
// --- fondo: IBM y el cohete del siguiente capítulo
const IB=edificio('IBM',3.6,3.8,3,'#e2ddd2',{bg:'#1f3fae',fg:'#fff'});en(IB.g,4.5,-8);IB.g.rotation.y=Math.PI/4;add(IB.g);
const ibmCara=IB.l.material[4];
const cohete=grupo(0,0,0,cil(.42,3.2,'#f2efe8',0,0,0,12),cono(.42,.9,'#f2efe8',0,3.2,0,12),cil(.2,2.1,'#e6e1d6',.62,0,0,8),cil(.2,2.1,'#e6e1d6',-.62,0,0,8));
const torre=en(grupo(0,0,0,caja(1.8,.3,1.8,'#b9b2a6'),caja(.3,4.4,.3,'#8e939b',-1,0,-1)),12,-9);torre.userData.s=1;add(torre);
en(cohete,12,-9,.3);add(cohete);
const fuego=bola(.55,'#ff8a2a',0,0,0,1);fuego.material=brillo('#ff8a2a',2.4);add(fuego);fuego.visible=false;
// --- nieve de diciembre
const nieve=[...Array(70)].map((_,i)=>{const b=bola(.07,'#ffffff',0,0,0,0);b.material=brillo('#ffffff',.4);M.scene.add(b);b.visible=false;return b});

const C=(s,f,Z,o={})=>{const [x,,z]=P(s,f);return {x,y:o.y??1.2,z,Z,az:45,el:o.el??30}};
M.camara([[0,C(0,0,7.5,{y:1.6})],
 [T.y1994-.4,C(-2.6,0,4.2,{y:1.6}),1.2],            // el chip (a la derecha del texto)
 [T.intel-.2,C(-8.2,0,4.6,{y:2.4}),1.0],              // Intel
 [T.profesor-.2,C(6.4,0,3.6,{y:1.3}),1.1],            // Nicely
 [T.octubre-.3,C(3.5,0,6.2,{y:1.6}),1.2],
 [T.error-.3,C(-2.2,0,3.6,{y:1.4}),.9],               // el error está en el procesador
 [T.ejemplo-.3,C(5.2,-1.2,3.8,{y:1.6}),1.0],          // pizarrón
 [T.causa-.3,C(-1.6,0,3.0,{y:1.0,el:52}),1.2],        // la tabla desde arriba
 [T.aviso-.2,C(-1,0,8.2,{y:2}),1.1],                  // el sobre cruza todo
 [T.sabia+1.0,C(-13.2,0,4.4,{y:2.2}),.9],            // Intel, carpeta de junio
 [T.publico-.2,C(-11.8,2.4,5,{y:1.5}),1.0],
 [T.ofrecio-.2,C(-11.4,2.4,3.6,{y:1.6}),1.0],          // formulario
 [T.enojo-.2,C(-9.6,3.4,5.4,{y:1.6}),1.0],                // gente
 [T.ibm-.25,C(2.8,-8,4.6,{y:2.4}),.9],                // IBM
 [T.diciembre-.2,C(-5.5,1.5,7,{y:2}),1.1],            // diciembre: nieve + devoluciones
 [T.asique-.2,C(-4.5,1.5,7.6,{y:2}),2.0],
 [T.esconderlo-.3,C(-8.6,4.2,3.4,{y:1}),1.0],         // la alfombra
 [T.pero-.2,C(-2.4,0,4.4,{y:1.6}),1.0],
 [T.siguiente-.2,C(9.6,-8.4,5.6,{y:4.2}),1.2]]);      // el cohete

return t=>{
  crece(pd,t,167.5);vive(CH.g,t,167.6);brota(ng,t,T.y1994+.4);
  // la tabla: crece en «la causa», se enciende en «más de mil celdas», cinco se caen en «a cinco les hacían falta»
  CH.celdas.forEach((m,i)=>{const t0=T.tabla+(m.userData.r+m.userData.c)*.03;const p=k(t,t0,.35);m.visible=t>=T.tabla;
    const f=FALTAN.indexOf(i);const cae0=T.cinco+f*.18;
    m.scale.y=Math.max(.001,eb(p));m.position.y=m.userData.y0+(f>=0&&t>cae0?-Math.pow(k(t,cae0,.6),2)*1.4:0);
    if(f>=0&&t>cae0+.6)m.visible=false;
    m.material.emissive.set(t>=T.esa?'#4fd1ff':'#3d4a5c');m.material.emissiveIntensity=t>=T.esa?.25+.35*k(t,T.esa+(m.userData.r*10+m.userData.c)*.012,.2):0});
  huecos.forEach((m,i)=>{const t0=T.cinco+i*.18+.35;m.visible=t>=t0;m.material.emissiveIntensity=t<T.cinco2?1.2:1.4+Math.sin(t*9)*1.1});
  // «el error está en el procesador»: la tapa se pone roja y late
  const al=t>=T.error&&t<T.causa;CH.tapa.material.emissive.set('#ff3347');CH.tapa.material.emissiveIntensity=al?.6+Math.sin(t*10)*.5:0;
  // Intel + banda + cajas que salen
  vive(IN.g,t,T.estrella);vive(banda,t,T.estrella+.3);
  sale.forEach((b,i)=>{const t0=T.retirado+i*.42;const p=k(t,t0,2.6);b.visible=t>=t0&&p<1&&t<T.publico+1;if(!b.visible)return;b.position.set(...P(-9.6+p*7,1.6,.25));b.rotation.y=Math.PI/4});
  brota(cg,t,T.junio-.1);if(t>=T.publico){cg.visible=false}
  vive(fg,t,T.ofrecio,T.enojo+.6);prensa.forEach((g,i)=>vive(g,t,T.publico+i*.12,T.revista));diarios.forEach((g,i)=>vive(g,t,T.publico+.4+i*.15,T.ofrecio));vive(rv,t,T.revista+.2,T.ofrecio-.2);
  gente.forEach((p,i)=>{brota(p,t,T.enojo+i*.07);p.position.y=t>T.enojo?Math.abs(Math.sin(t*7+i))*.12:0});
  // devueltas: caen en una pila junto a Intel desde «ofreció cambiar todos»
  pila.forEach((b,i)=>{const t0=T.rindio+i*.11;const lv=Math.floor(i/8),j=i%8;const [x,,z]=P(-8.4+(j%4)*.7,2.8+Math.floor(j/4)*.55+lv*.08);b.position.x=x;b.position.z=z;b.rotation.y=Math.PI/4;cae(b,t,t0,.72+lv*.38,4)});
  // alfombra: esconderlo y minimizarlo
  crece(alfombra,t,T.esconderlo-.4);bulto.visible=t>=T.esconderlo;if(bulto.visible){const p=eio(k(t,T.esconderlo,.8));bulto.position.set(...P(-9.6+(1-p)*2.4,4.8,.02+p*.06));bulto.rotation.y=Math.PI/4;bulto.scale.set(1,1-p*.55,1)}
  // Nicely y el pizarrón
  vive(es,t,T.profesor);vive(pz,t,T.divisiones+.2);
  pant.material.emissiveIntensity=t>=T.nota&&t<T.octubre?1.4+Math.sin(t*12)*.8:.8;pant.material.emissive.set(t>=T.nota&&t<T.octubre?'#ff3347':'#7fd6ff');
  // el sobre vuela de Nicely a Intel
  {const p=k(t,T.aviso,1.7);sobreV.visible=t>=T.aviso&&p<1;const a=P(9,.6,1.4),b=P(-11,0,3.6);
   sobreV.position.set(a[0]+(b[0]-a[0])*eio(p),a[1]+(b[1]-a[1])*p+Math.sin(p*Math.PI)*3.2,a[2]+(b[2]-a[2])*eio(p));sobreV.rotation.y=t*5}
  // IBM se apaga
  vive(IB.g,t,T.y1994);const off=k(t,T.vender,.5);ibmCara.color.setScalar(1-.72*off);IB.l.material[0].color.set(off>.5?'#2b2e35':'#1f3fae');
  // nieve de diciembre
  nieve.forEach((b,i)=>{b.visible=t>=T.diciembre&&t<T.esconderlo;if(!b.visible)return;const ph=((t-T.diciembre)*.8+h(i))%1;
    b.position.set(...P(-13+h(i+11)*16,-2+h(i+23)*10,7-ph*7))});
  // el cohete del siguiente capítulo
  vive(torre,t,T.siguiente-.6);vive(cohete,t,T.siguiente-.4);const sube=k(t,T.cohete-.6,1.6);cohete.position.y=.3+eio(sube)*7;
  fuego.visible=t>=T.cohete-.8;if(fuego.visible){fuego.position.set(cohete.position.x,cohete.position.y-.2,cohete.position.z);fuego.scale.setScalar(.8+Math.sin(t*30)*.2)}
  M.luz(1-.25*k(t,T.diciembre,.6)*(1-k(t,T.esconderlo,.6)));
};
""".replace('__T__', json.dumps(T)).replace('__F__', json.dumps(FALTAN))

MODOS = [(S0C, 'PLAY'), (T['sabia'], 'REW'), (T['sabia'] + 1.0, 'PLAY'), (T['diciembre'] - .1, 'FF'), (T['diciembre'] + .8, 'PLAY'),
         (T['asique'] - .1, 'REC'), (T['esconderlo'] - .3, 'PLAY')]
FECHAS = [(S0C, 'OCT. 30 1994'), (T['sabia'] + .3, 'JUN. 01 1994'), (T['publico'], 'NOV. 23 1994'), (T['diciembre'], 'DIC. 20 1994')]
WARPS = [(T['sabia'], T['sabia'] + 1.0, 'rew', 9)]
ACUM0, ACUM1 = A.ACUM[CAP]
PERD = lambda: perdidas([[S0C, ACUM0], [T['m475'], ACUM1, 1.6]], T['y1994'], None)


def pg(S0, S1, body, glitches=()):
    A.nueva(S0)
    return A.pagina(S0, S1, PERD() + body(), MUNDO, cap=CAP, glitches=list(glitches), modos=MODOS, fechas=FECHAS, warps=WARPS)


def p1():
    return pg(S0C, 181.0, lambda: (
        capitulo(S0C, 170.55, 4, 'El Pentium que no sabía dividir', 'INTEL · 1994')
        + tt('1994', 60, 180, 150, T['y1994'], T['intel'] - .3, color=ORO, cls='ol')
        + pin(T['y1994'] + .6, T['intel'] - .3, [0, 1.3, 0], 'PENTIUM', 'el procesador estrella', dx=260, dy=-200, ac=CIAN)
        + caja('EL PROCESADOR ESTRELLA', 64, 380, T['estrella'] - .2, T['intel'] - .3, fx='flip', cls='tt', st='font-size:52px')
        + pin(T['intel'] + .1, T['profesor'] - .3, [-11 * .7071, 5.2, 11 * .7071], 'INTEL', 'santa clara · california', dx=200, dy=-120)
        + tt('UN PROFESOR<br>DE MATEMÁTICAS', 60, 180, 84, T['profesor'], 181.0, cls='ol', st='line-height:1')
        + pin(T['nicely'], 181.0, [(9 + .6) * .7071, 1.6, (.6 - 9) * .7071], 'THOMAS NICELY', 'profesor', dx=-560, dy=-60, ac=ORO)
        + vt('1.0000000000<br>3.1415926535<br>2.7182818284', 64, 390, 64, T['calculos'], T['nota'] - .1, color=CIAN, r=40, st='background:rgba(0,0,0,.7);padding:8px 18px')
        + caja('SUS RESULTADOS NO CUADRAN', 60, 400, T['nota'], 181.0, fx='flip', cls='rojo tt', st='font-size:52px')),
        glitches=A.g_capitulo(S0C, 170.55))


def p2():
    chk = lambda txt, t, y: (vt('[  ]', 64, y, 64, t - .1, t + .45, fx='cut') + vt('[OK]', 64, y, 64, t + .45, T['octubre'] - .2, color='#7bff8a', fx='pop')
                             + vt(txt, 210, y, 64, t - .1, T['octubre'] - .2, r=40))
    return pg(181.0, 197.2, lambda: (
        nr('REVISA…', 64, 180, 64, T['codigo'] - .2, T['octubre'] - .2, color=ORO, cls='ol')
        + chk('SU CÓDIGO', T['codigo'], 280) + chk('SU COMPILADOR', T['compilador'], 360) + chk('ABSOLUTAMENTE TODO', T['todo'], 440)
        + caja('DESCARTA CUALQUIER OTRA CAUSA', 60, 560, T['descarta'], T['octubre'] - .2, fx='slide', cls='tt', st='font-size:46px')
        + tt('OCTUBRE', 60, 180, 130, T['octubre'], T['error'] - .2, color=ORO, cls='ol')
        + nr('UNA CONCLUSIÓN QUE PARECÍA IMPOSIBLE', 64, 350, 52, T['imposible'] - .6, T['error'] - .2, cls='ol')
        + A.urgente(T['error'], 197.2, x=60, y=180, txt='CONCLUSIÓN')
        + tt('EL ERROR ESTÁ<br>EN EL PROCESADOR', 60, 290, 104, T['error'] + .1, 197.2, cls='ol', st='line-height:1', sk=3)
        + pin(T['procesador'] - .4, 197.2, [0, 1.3, 0], 'EL ERROR', 'aquí', dx=300, dy=-180, ac=ROJO)),
        glitches=[(T['octubre'] - .25, .28, .6), (T['error'] - .25, .3, .8)])


def p3():
    return pg(197.2, 215.3, lambda: (
        nr('SE EQUIVOCABA EN CIERTAS DIVISIONES', 64, 180, 58, T['divisiones'], T['ejemplo'] - .2, cls='ol')
        + nr('UN EJEMPLO FAMOSO', 64, 180, 52, T['ejemplo'], 215.3, color=ORO, cls='ol')
        + tt('4,195,835', 60, 260, 150, T['n1'] - .1, 215.3, cls='ol')
        + tt('÷ 3,145,727', 60, 430, 150, T['n2'] - .3, 215.3, cls='ol')
        + caja('<div class="vt" style="font-size:34px;color:#7bff8a">CORRECTO</div><div class="vt" style="font-size:78px;line-height:.95">= 1.33382044…</div>',
               60, 630, T['n2'] + 1.6, 215.3, w=560, fx='flip')
        + caja('<div class="vt" style="font-size:34px;color:#ffcf3a">PENTIUM</div><div class="vt" style="font-size:78px;line-height:.95;color:#fff">= 1.33373906…</div>',
               660, 630, T['salia'] - .1, 215.3, w=560, fx='flip', cls='rojo')
),
        glitches=[(T['ejemplo'] - .3, .26, .5)])


def p4():
    return pg(215.3, 226.3, lambda: (
        nr('LA CAUSA', 64, 180, 64, T['causa'], 226.3, color=ORO, cls='ol')
        + caja('UNA TABLA INTERNA<br>PARA DIVIDIR MÁS RÁPIDO', 60, 270, T['tabla'], 226.3, fx='flip', cls='tt', st='font-size:50px;line-height:1.05')
        + num([[T['mil'], 0], [T['mil'] + .02, 1000, 1.2]], 60, 460, 140, T['mil'] - .3, 226.3, f='c', pre='+', suf=' CELDAS', color=CIAN, cls='tt ca ol')
        + caja('A 5 LES HACÍAN FALTA', 60, 660, T['cinco'], 226.3, fx='pop', cls='rojo tt', st='font-size:60px')
        + pin(T['cinco'] + .9, 226.3, [0, .8, 0], 'CELDAS VACÍAS', 'tabla interna', dx=330, dy=-220, ac=ROJO)),
        glitches=[(T['causa'] - .25, .28, .6)])


def p5():
    return pg(226.3, 238.2, lambda: (
        tt('5', 60, 150, 400, T['cinco2'] - .05, T['aviso'] - .05, color=ROJO, cls='ol', sk=4)
        + nr('NICELY AVISÓ A INTEL', 64, 180, 64, T['aviso'], T['sabia'] - .2, cls='ol')
        + caja('…Y AQUÍ ESTÁ EL GIRO', 60, 290, T['giro'], T['sabia'] - .2, fx='slide', cls='oro tt', st='font-size:54px')
        + tt('INTEL YA<br>LO SABÍA', 60, 180, 120, T['sabia'] + .1, 238.2, cls='ol', st='line-height:1')
        + tt('DESDE JUNIO', 60, 440, 96, T['junio'] - .1, 238.2, color=ORO, cls='ol')
        + caja('Y NO LO HABÍA DICHO', 60, 600, T['dicho'], T['retirado'] - .1, fx='flip', cls='tt', st='font-size:50px')
        + caja('NI RETIRÓ LOS PROCESADORES', 60, 600, T['retirado'], 238.2, fx='flip', cls='rojo tt', st='font-size:50px')
        + pin(T['junio'] + .3, 238.2, [-6.6 * .7071, 1.6, 7.8 * .7071], 'MEMO INTERNO', 'jun. 1994', dx=-200, dy=-200, ac=ROJO)),
        glitches=[(T['aviso'] - .2, .3, .7), (T['sabia'] - .1, .4, 1.0)])


def p6():
    return pg(238.2, 252.6, lambda: (
        A.urgente(T['publico'], T['revista'] - .2, x=60, y=180, txt='SE HACE PÚBLICO')
        + caja('<span style="color:#ffcf3a">INTEL:</span> «NO ES GRAVE»', 60, 300, T['grave'] - .1, T['revista'] - .2, fx='flip', cls='tt', st='font-size:60px')
        + nr('«EL ERROR CASI NUNCA APARECE»', 64, 430, 56, T['nunca'], T['revista'] - .2, cls='ol')
        + caja('Y ERA CIERTO', 60, 530, T['cierto'] - .1, T['revista'] - .2, fx='pop', cls='oro tt', st='font-size:54px')
        + nr('UNA REVISTA ESTIMÓ:', 64, 180, 56, T['revista'], 252.6, color=ORO, cls='ol')
        + tt('1 DE CADA', 60, 270, 90, T['nueve'] - .5, 252.6, cls='ol')
        + num([[T['nueve'], 0], [T['nueve'] + .02, 9_000_000_000, 1.3]], 56, 380, 126, T['nueve'], 252.6, f='c', color=ROJO, cls='tt ca ol')
        + nr('DIVISIONES', 64, 560, 70, T['nueve'] + 1.5, 252.6, cls='ol')),
        glitches=[(T['revista'] - .25, .28, .6)])


def p7():
    return pg(252.6, 266.3, lambda: (
        nr('INTEL OFRECIÓ CAMBIARLO…', 64, 180, 60, T['ofrecio'], T['enojo'] - .2, cls='ol')
        + caja('SOLO A QUIEN DEMOSTRARA<br>QUE LE AFECTABA', 60, 280, T['solo'] - .1, T['enojo'] - .2, fx='flip', cls='rojo tt', st='font-size:52px;line-height:1.05')
        + tt('LA GENTE<br>SE ENOJÓ', 60, 180, 120, T['enojo'] + .1, T['ibm'] - .2, cls='ol', st='line-height:1', sk=3)
        + cintillo('ÚLTIMA HORA', 'IBM DEJA DE VENDER COMPUTADORAS CON PENTIUM', T['ibm'], T['diciembre'] - .1)
        + pin(T['vender'] + .2, T['diciembre'] - .1, [4.5 * .7071 - 8 * .7071, 4.4, -8 * .7071 - 4.5 * .7071], 'IBM', 'apagado', dx=-520, dy=-100, ac=ROJO)
        + tt('DICIEMBRE', 60, 180, 130, T['diciembre'], 266.3, color=ORO, cls='ol')),
        glitches=[(T['enojo'] - .25, .28, .6), (T['ibm'] - .3, .28, .6)])


def p8():
    return pg(266.3, 280.5, lambda: (
        tt('DICIEMBRE', 60, 180, 130, T['diciembre'], T['rindio'] - .2, color=ORO, cls='ol')
        + tt('INTEL SE RINDE', 60, 180, 110, T['rindio'], T['costo'] - .2, cls='ol')
        + caja('CAMBIO PARA TODOS', 60, 340, T['todos'] - .2, T['costo'] - .2, fx='pop', cls='oro tt', st='font-size:60px')
        + nr('LE COSTÓ', 64, 180, 64, T['costo'], T['asique'] - .2, cls='ol')
        + num([[T['m475'] - .1, 0], [T['m475'], 475_000_000, 1.4]], 56, 270, 150, T['m475'] - .2, T['asique'] - .2, f='m', color=ROJO, cls='tt ca ol')
        + nr('DE DÓLARES', 64, 450, 64, T['m475'] + 1.2, T['asique'] - .2, color=ORO, cls='ol')
        + leccion(T['asique'], 280.5, 'SI ENCUENTRAS UN BUG EN PRODUCCIÓN,<br>EL ERROR YA ESTÁ HECHO.')
        + caja('LO QUE TODAVÍA DECIDES:<br><span style="color:#ffcf3a">CÓMO LO VAS A MANEJAR</span>', 60, 450, T['decidir'], 280.5, fx='flip', cls='tt',
               st='font-size:50px;line-height:1.08')),
        glitches=[(T['rindio'] - .25, .26, .5)])


def p9():
    return pg(280.5, S1C, lambda: (
        leccion(T['asique'], T['pero'] - .2, 'SI ENCUENTRAS UN BUG EN PRODUCCIÓN,<br>EL ERROR YA ESTÁ HECHO.')
        + caja('ESCONDERLO Y MINIMIZARLO', 60, 450, T['esconderlo'], T['pero'] - .2, fx='flip', cls='rojo tt', st='font-size:54px')
        + caja('…CASI SIEMPRE SALE <span style="color:#ffcf3a">MÁS CARO</span> QUE ACEPTARLO', 60, 560, T['caro'], T['pero'] - .2, fx='slide', cls='tt',
               st='font-size:46px')
        + nr('PERO ESE ERROR SOLO DABA', 64, 180, 60, T['pero'], T['siguiente'] - .2, cls='ol')
        + tt('RESULTADOS<br>EQUIVOCADOS', 60, 260, 110, T['pero'] + .7, T['siguiente'] - .2, cls='ol', st='line-height:1')
        + nr('EL SIGUIENTE…', 64, 180, 64, T['siguiente'], S1C, color=ORO, cls='ol')
        + tt('HIZO EXPLOTAR<br>UN COHETE', 60, 270, 120, T['siguiente'] + .9, S1C, color=ROJO, cls='ol', st='line-height:1', sk=4)),
        glitches=[(T['pero'] - .25, .28, .6), (T['siguiente'] - .25, .28, .6)])


ESCENAS = [('c4-01', S0C, 181.0, p1), ('c4-02', 181.0, 197.2, p2), ('c4-03', 197.2, 215.3, p3), ('c4-04', 215.3, 226.3, p4),
           ('c4-05', 226.3, 238.2, p5), ('c4-06', 238.2, 252.6, p6), ('c4-07', 252.6, 266.3, p7), ('c4-08', 266.3, 280.5, p8),
           ('c4-09', 280.5, S1C, p9)]

if __name__ == '__main__':
    A.escribe(CAP, ESCENAS)
