"""YouTube · Archivo #01 «5 errores de programación» · intro (0–29.4 s) + capa de subtítulos de todo el video.
Estilo VHS + Maqueta horizontal (archivo_largo.py). Diorama: una sala de archivo con las cinco «piezas del caso» en fila sobre
pedestales (sonda en Marte, Pentium, Ariane 5, racks de Knight, Therac-25). La cámara visita el cohete que explota, la sonda
que se pierde detrás de Marte y la máquina de radioterapia; luego los programadores («ninguno fue malo», «tú y yo») y al
final un hilo rojo une las cinco piezas: «¿qué tienen en común?».
Uso: python3 cli/animaciones/ejemplos/yt-archivo01-intro.py [intro|sub]   (escribe _html/, overlays-intro.json, overlays-sub.json)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import archivo_largo as A
from archivo_largo import el, tt, nr, vt, num, caja, pin, cintillo, W, ROJO, ORO

S1 = 29.4
T = dict(m1600=W('1.600'), millones=W('millones'), uno=W('uno'), explotara=W('explotara'), cohete=W('cohete'), s37=W('37'),
         otro=W('otro'), nasa=W('nasa'), marte=W('marte'), costo=W('costo'), vida=W('vida'), personas=W('personas'),
         inquietante=W('inquietante'), ninguno=W('ninguno'), malo=W('malo'), fueron=W('fueron'), tu=W('tu'), yo=W('yo', 20),
         final=W('final'), comun=W('comun'), sirvio=W('sirvio'))

# pedestales sobre la diagonal que se ve horizontal en isométrico (u = (1,0,-1)/√2); f = hacia la cámara ((1,0,1)/√2)
MUNDO = r"""
const {caja,cil,cono,bola,grupo,letrero,persona,rack,led,cable,avanza,crece,vive,brota,k,eo,eio,eb,h,mat,brillo,sombra}=M;
const T=__T__;
const add=(...os)=>{for(const o of os)M.scene.add(sombra(o));return os[0]};
const R2=Math.SQRT1_2, P=(s,f,y=0)=>[(s+f)*R2,y,(f-s)*R2];
const en=(o,s,f,y=0)=>{const [x,yy,z]=P(s,f,y);o.position.set(x,yy,z);return o};
// piso de la sala de archivo
add(caja(70,.4,70,'#ddd6c8',0,-.4,0));
const S=[-8.5,-4.25,0,4.25,8.5];
const ped=S.map((s,i)=>{const g=grupo(0,0,0,caja(3,.7,3,'#ece7dd'),caja(3.2,.12,3.2,'#c9c0b0',0,.7,0));en(g,s,0);add(g);g.userData.s=1;return g});
const nombres=['Nº5\nMARS ORBITER','Nº4\nPENTIUM','Nº3\nARIANE 5','Nº2\nKNIGHT CAPITAL','Nº1\nTHERAC-25'];
const placas=nombres.map((n,i)=>{const l=letrero(n,{w:2.4,h:.95,bg:'#22252b',fg:'#f6f3ec',grosor:.08});const g=grupo(0,0,0,l);en(g,S[i],2.1);g.rotation.y=Math.PI/4;add(g);return g});
// Nº5 Marte + sonda en órbita
const marte=grupo(0,.82,0,bola(1.15,'#c8643a',0,1.15,0,2));en(marte,S[0],0,0);marte.position.y=.82;add(marte);
const orb=grupo(0,0,0);marte.add(orb);orb.position.y=1.15;
const sonda=grupo(2.1,0,0,caja(.35,.35,.35,'#e9e3d6',0,-.17,0),caja(.9,.04,.3,'#3c5a88',-.62,0,0),caja(.9,.04,.3,'#3c5a88',.62,0,0));orb.add(sombra(sonda));
// Nº4 Pentium
const chip=grupo(0,.82,0,caja(2,.22,2,'#2b2e35'),caja(1.1,.06,1.1,'#b9bcc2',0,.22,0));
for(let i=0;i<8;i++)for(const sx of [-1,1]){chip.add(caja(.08,.05,.18,'#d9a441',sx*(1.05),.02,-.8+i*.23));chip.add(caja(.18,.05,.08,'#d9a441',-.8+i*.23,.02,sx*1.05))}
en(chip,S[1],0,.82);add(chip);
// Nº3 Ariane 5 (explota)
const cohete=grupo(0,.82,0,cil(.42,3.2,'#f2efe8',0,0,0,12),cono(.42,.9,'#f2efe8',0,3.2,0,12),cil(.2,2.1,'#e6e1d6',.62,0,0,8),cil(.2,2.1,'#e6e1d6',-.62,0,0,8),
  cono(.2,.4,'#e6e1d6',.62,2.1,0,8),cono(.2,.4,'#e6e1d6',-.62,2.1,0,8),caja(.5,.06,.06,'#d9483b',0,2.4,.42));
en(cohete,S[2],0,.82);add(cohete);
const restos=[...Array(9)].map((_,i)=>{const r=caja(.25+h(i)*.3,.2+h(i+9)*.4,.2,i%3?'#f2efe8':'#d9483b');add(r);r.visible=false;return r});
const fuego=bola(1,'#ff8a2a',0,0,0,1);fuego.material=brillo('#ff8a2a',2.2);add(fuego);fuego.visible=false;
const humo=[...Array(5)].map((_,i)=>{const b=bola(.7,'#9a948c',0,0,0,1);add(b);b.visible=false;return b});
// Nº2 racks de Knight (el tercero con la luz roja)
const kg=grupo(0,.82,0);const rk=[0,1,2].map(i=>{const r=rack((i-1)*.95,0,2.2,.8);kg.add(r.g);return r});
rk[2].leds.forEach(l=>led(l,'#ff3347',1.4));rk[0].leds.forEach(l=>led(l,'#69d17c',.9));rk[1].leds.forEach(l=>led(l,'#69d17c',.9));
en(kg,S[3],0,.82);kg.rotation.y=Math.PI/4;add(kg);
// Nº1 Therac-25: base + brazo + camilla + luz de alarma
const th=grupo(0,.82,0,caja(.9,2.4,.9,'#e8e4dc',-.9,0,0),caja(1.3,.55,.9,'#d6d1c6',-.5,1.9,0),caja(2.2,.4,.8,'#b9c3cc',.45,.35,0),
  caja(.12,.35,.12,'#8e939b',1.2,0,0),caja(.12,.35,.12,'#8e939b',-.3,0,0));
const pac=grupo(.5,.75,0,cil(.16,1.2,'#e8e2d6',0,0,0,8),bola(.17,'#e8e2d6',0,1.35,0,0));pac.rotation.z=-Math.PI/2;th.add(sombra(pac));
const alarma=new M.THREE.Mesh(new M.THREE.SphereGeometry(.16,10,8),brillo('#ff3347',.3));alarma.position.set(-.9,2.55,0);th.add(alarma);
en(th,S[4],0,.82);th.rotation.y=Math.PI/4;add(th);
// programadores al frente
const escritorio=(c)=>{const g=grupo(0,0,0,caja(1.6,.75,.8,'#c9b79c'),caja(.8,.55,.06,'#2b2e35',0,.75,-.2),persona(c,0,.75));
  const pant=new M.THREE.Mesh(new M.THREE.BoxGeometry(.7,.45,.02),brillo('#7fd6ff',.8));pant.position.set(0,1.02,-.16);g.add(pant);g.userData.s=1;return sombra(g)};
const dev=en(escritorio('#e8e2d6'),0,6);dev.rotation.y=Math.PI/4;add(dev);
const tu=en(escritorio('#f0d9a8'),-3.2,6.2);tu.rotation.y=Math.PI/4;add(tu);
const yo=en(escritorio('#bcd3e6'),3.2,6.2);yo.rotation.y=Math.PI/4;add(yo);
// hilo rojo que une las cinco piezas
const hilo=cable(S.map((s,i)=>P(s,0,4.6+(i%2)*.5)).map(([x,y,z])=>[x,y,z]),.06,'#d9483b');hilo.material.emissive.set('#d9483b');hilo.material.emissiveIntensity=.6;add(hilo);
const pre=letrero('?',{w:1.4,h:1.6,bg:'#d9483b',fg:'#f6f3ec',grosor:.2});const pg=grupo(0,0,0,pre);en(pg,0,0,6.1);pg.rotation.y=Math.PI/4;pg.userData.s=1;add(pg);

const C=(s,f,Z,o={})=>{const [x,,z]=P(s,f);return {x,y:o.y??1.2,z,Z,az:45,el:o.el??30}};
M.camara([[0,C(0,.6,7.2,{y:1.6})],
 [T.uno-.1,C(S[2],.5,4.4,{y:3.6}),1.1],
 [T.otro-.15,C(S[0],.3,3.4,{y:2}),1.0],
 [T.costo-.5,C(S[4],.3,3.4,{y:1.8}),1.0],
 [T.inquietante-.3,C(0,5.6,3.2,{y:1.2,el:24}),1.1],
 [T.fueron,C(0,5.8,5.6,{y:1.2,el:26}),.9],
 [T.final-.2,C(0,1.6,7.6,{y:2.4,el:32}),1.6],
 [28.85,C(S[0],0,4.2,{y:2}),.9]]);

return t=>{
  ped.forEach((g,i)=>crece(g,t,.15+i*.18));placas.forEach((g,i)=>brota(g,t,.5+i*.18));
  marte.visible=t>=.3;brota(marte.children[0],t,.3);
  vive(chip,t,.5);vive(cohete,t,.7);vive(kg,t,.9);vive(th,t,1.1);
  // la sonda orbita y se pierde detrás de Marte
  orb.rotation.y=-.9*t;sonda.visible=t<T.marte+.35;
  // el cohete despega un poco y explota
  const tE=T.explotara+.25;
  const sube=k(t,T.uno,.9);cohete.position.y=.82+eio(sube)*1.6;cohete.rotation.z=k(t,tE-.3,.3)*.35;cohete.visible=t>=.7&&t<tE;
  const [cx,,cz]=P(S[2],0);
  restos.forEach((r,i)=>{r.visible=t>=tE;if(t<tE)return;const d=t-tE,a=i/9*Math.PI*2;
    r.position.set(cx+Math.cos(a)*d*2.2,Math.max(.9,3.6+d*(2.5+h(i)*2)-d*d*4.5),cz+Math.sin(a)*d*2.2);r.rotation.set(d*5+i,d*3,d*4)});
  const pf=k(t,tE,.9);fuego.visible=t>=tE&&pf<1;fuego.position.set(cx,3.6,cz);fuego.scale.setScalar(.2+eo(pf)*2.2*(1-pf*.6));
  humo.forEach((b,i)=>{const d=t-tE-.15*i;b.visible=d>0;if(d<=0)return;b.position.set(cx+(h(i)-.5)*1.6,3.6+d*.6,cz+(h(i+5)-.5)*1.6);b.scale.setScalar(Math.min(1.4,.3+d*.5))});
  // Therac: la sala se oscurece y la alarma late
  const os=k(t,T.costo,.6)*(1-k(t,T.inquietante-.3,.6));M.luz(1-.55*os);
  alarma.material.emissiveIntensity=t>=T.costo&&t<T.inquietante?1.4+Math.sin(t*14)*1.2:.3;
  // programadores
  vive(dev,t,T.inquietante-.2);vive(tu,t,T.tu-.25);vive(yo,t,T.yo-.2);
  // hilo rojo y signo de pregunta
  avanza(hilo,eio(k(t,T.final,2.4)));brota(pg,t,T.comun-.1);pg.rotation.y=Math.PI/4+Math.sin(t*2)*.12;
};
""".replace('__T__', json.dumps(T))

MODOS = [(0, 'PLAY')]
FECHAS = [(0, 'ARCHIVO 01')]


def p1():
    S0 = 0.0; A.nueva(S0)
    # Ariane 5: cohete en (0,0) del pasillo → coords: P(s=0,f=0) = (0, y, 0)
    b = (A.urgente(0.0, T['uno'] - .2, x=60, y=170, txt='5 ERRORES DE PROGRAMACIÓN')
         + nr('COSTARON JUNTOS MÁS DE', 64, 290, 54, 1.84, T['uno'] - .2, color='#fff', cls='ol')
         + num([[T['m1600'], 0], [T['m1600'] + .02, 1600, 1.0]], 52, 350, 150, T['m1600'], T['uno'] - .2, f='c', pre='$', suf=' MILLONES', color=ROJO, cls='tt ca ol')
         + nr('DE DÓLARES', 64, 520, 54, 4.44, T['uno'] - .2, color=ORO, cls='ol')
         # el cohete
         + pin(T['uno'] + .2, T['otro'] - .2, [0, 4.6, 0], 'ARIANE 5', 'explotó', dx=160, dy=-160, ac=ROJO)
         + caja(f'<div class="vt" style="font-size:34px;color:{ORO}">DESPEGUE</div>'
                f'<div class="vt" style="font-size:96px;line-height:.9">T+<span data-n=\'[[{T["uno"]},0],[{T["uno"] + .05},37,{T["s37"] - T["uno"]}]]\' data-f="ms">00:00</span></div>',
                1380, 300, T['uno'], T['otro'] - .2, w=380, fx='flip')
         + tt('¡BOOM!', 1380, 560, 120, T['explotara'] + .3, T['otro'] - .2, color=ROJO, fx='pop', sk=8, cls='ol')
         # Marte
         + pin(T['otro'] + .3, T['costo'] - .5, [-6.0, 2.6, 6.0], 'MARS CLIMATE ORBITER', 'nasa', dx=170, dy=-170)
         + caja('SE PERDIÓ EN MARTE', 1240, 640, T['marte'], T['costo'] - .5, fx='flip', cls='rojo tt', st='font-size:44px')
         # Therac-25
         + pin(T['costo'] - .2, T['inquietante'] - .3, [6.0, 3.4, -6.0], 'THERAC-25', 'radioterapia', dx=-460, dy=-140, ac=ROJO)
         + caja('LE COSTÓ LA VIDA<br>A VARIAS PERSONAS', 60, 620, T['vida'], T['inquietante'] - .3, fx='wipe', cls='tt', st='font-size:52px;line-height:1.05;--c1:#3a3d48;--c2:#14151b'))
    return A.pagina(S0, 14.9, b, MUNDO, glitches=[(T['otro'] - .2, .28, .6), (T['costo'] - .55, .28, .6)], modos=MODOS, fechas=FECHAS, entra=False)


def p2():
    S0 = 14.9; A.nueva(S0)
    b = (tt('¿UN PROGRAMADOR MALO?', 60, 180, 84, T['inquietante'] - .1, T['fueron'] - .1, cls='ol')
         + caja('NINGUNO', 64, 330, T['ninguno'], T['fueron'] - .1, fx='pop', cls='rojo tt', st='font-size:96px')
         + pin(T['inquietante'] + .2, T['fueron'] - .1, [4.24, 1.35, 4.24], 'PROGRAMADOR', '¿culpable?', dx=220, dy=-40)
         # tú y yo
         + caja('ERRORES QUE TÚ Y YO<br>PODRÍAMOS COMETER MAÑANA', 60, 180, T['fueron'], T['final'] - .25, fx='wipe', cls='tt', st='font-size:50px;line-height:1.05')
         + pin(T['tu'] + .1, T['final'] - .25, [(-3.2 + 6.2) * .7071, 1.35, (6.2 + 3.2) * .7071], 'TÚ', '', dx=-200, dy=150, ac=CIANO)
         + pin(T['yo'] + .1, T['final'] - .25, [(3.2 + 6.2) * .7071, 1.35, (6.2 - 3.2) * .7071], 'YO', '', dx=120, dy=150, ac=CIANO)
         # ¿qué tienen en común?
         + nr('AL FINAL DEL VIDEO…', 64, 180, 56, T['final'], S1, color=ORO, cls='ol')
         + tt('¿QUÉ TIENEN<br>EN COMÚN?', 60, 250, 110, T['comun'] - .1, S1, cls='ol', st='line-height:1')
         + cintillo('LO MÁS ÚTIL', 'LO QUE TIENEN EN COMÚN LOS CINCO', T['sirvio'] - .4, S1))
    return A.pagina(S0, S1, b, MUNDO, glitches=[(T['fueron'] - .15, .28, .5), (T['final'] - .3, .3, .6)], modos=MODOS, fechas=FECHAS)


CIANO = A.CIAN
ESCENAS = [('intro-01', 0.0, 14.9, p1), ('intro-02', 14.9, S1, p2)]


def main():
    ids = sys.argv[1:]
    if not ids or any(i.startswith('intro') for i in ids):
        A.escribe('intro', ESCENAS, [i for i in ids if i.startswith('intro')] if ids and ids != ['intro'] else [])
    if not ids or 'sub' in ids:
        G = json.load(open(os.path.join(A.VOZ, 'grupos.json')))
        os.makedirs(A.WORK, exist_ok=True)
        ruta = os.path.join(A.WORK, 'sub.html')
        open(ruta, 'w').write(A.subtitulos(G, A.FIN))
        json.dump([dict(file=f'{A.REL}/{A.PRE}sub.webm', html=f'{A.REL}/_html/sub.html', start=0.0, end=A.FIN, trimIn=0, scale=1, position='center')],
                  open(os.path.join(A.OUT, 'overlays-sub.json'), 'w'), indent=2, ensure_ascii=False)
        json.dump([dict(html=ruta, dur=A.FIN, out=os.path.join(A.OUT, f'{A.PRE}sub.webm'), formato=A.FMT)],
                  open(os.path.join(A.OUT, 'lote-sub.json'), 'w'), indent=2, ensure_ascii=False)
        print('sub.html')


if __name__ == '__main__':
    main()
