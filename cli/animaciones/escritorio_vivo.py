"""«Escritorio vivo»: extensión opcional de escritorio.py (no cambia nada de lo que ya genera ese módulo).
El sistema deja de ser una pila de ventanas que aparecen: hay un cursor que conduce todo el video (doble clic en los íconos, pulsa
los botones de la barra de título, arrastra, redimensiona, suelta cosas en la papelera), ventanas con peso (foco, orden, minimizar al
ícono, sacudida), tapiz que cambia a persiana, reloj que corre, avisos, y un visor 3D por software (sólidos facetados en canvas).
Todo va por tiempo del video (window.__seek), a pasos y sin fundidos.

    M = Mundo(iconos)                 # un mundo por video: cursor, íconos, tapiz, reloj, avisos y efectos
    s = Sec(M, 's3-usage', 17.05, 24.2)
    v = s.win(40, 440, 1000, 520, 'Claude Code', cuerpo, icono='compu', cu='negro', app='term')
    v.abre(19.58); v.mueve(21, 40, 600); v.redim(22, 1000, 700); v.mini(23)
    s.fin()                           # cierra en cascada lo que siga abierto y devuelve el cuerpo de la pieza
Capas: mesa (M.mesa_html) → una pieza por sección → encima (M.encima_html: barra, avisos y cursor).
"""
import json
import escritorio as E

SPR = dict(E.SPR)
SPR.update({
    'mano': ["     kk         ", "    kwwk        ", "    kwwk        ", "    kwwk        ", "    kwwkkk      ", "    kwwkwwkkk   ", "  kkkwwkwwkwwk  ",
             " kwwkwwwwwwkwwk ", " kwwkwwwwwwwwwk ", "  kwwwwwwwwwwwk ", "  kwwwwwwwwwwwk ", "   kwwwwwwwwwwk ", "   kwwwwwwwwwk  ", "    kwwwwwwwk   ",
             "    kkkkkkkkk   ", "                "],
    'puno': ["                ", "                ", "                ", "                ", "    kkkkkkkk    ", "   kwwkwwkwwkk  ", "  kkwwkwwkwwkwk ",
             " kwwkwwwwwwwwwk ", " kwwkwwwwwwwwwk ", "  kwwwwwwwwwwwk ", "  kwwwwwwwwwwwk ", "   kwwwwwwwwwwk ", "   kwwwwwwwwwk  ", "    kwwwwwwwk   ",
             "    kkkkkkkkk   ", "                "],
    'espera': ["  kkkkkkkkkkkk  ", "  kwwwwwwwwwwk  ", "   kwwwwwwwwk   ", "   kwyyyyyywk   ", "    kwyyyywk    ", "     kwyywk     ", "      kyyk      ",
               "      kwyk      ", "     kwwywk     ", "    kwwwywwk    ", "   kwwwyywwwk   ", "   kwwyyyywwk   ", "  kwyyyyyyyywk  ", "  kkkkkkkkkkkk  ",
               "                ", "                "],
    'no': ["     kkkkkk     ", "   kkrrrrrrkk   ", "  krrkkkkkkrrk  ", " krrrk    krrrk ", " krkrrk    krrk ", "krk krrk    krrk", "krk  krrk    krk",
           "krk   krrk   krk", "krk    krrk  krk", "krrk    krrk krk", " krrk    krrkrk ", " krrrk    krrrk ", "  krrkkkkkkrrk  ", "   kkrrrrrrkk   ",
           "     kkkkkk     ", "                "],
    'redim': ["kkkkkkk         ", "kwwwwk          ", "kwwwk           ", "kwwwwk          ", "kwkwwwk         ", "kk kwwwk        ", "k   kwwwk       ",
              "     kwwwk      ", "      kwwwk   k ", "       kwwwk kk ", "        kwwwkwk ", "         kwwwwk ", "          kwwwk ", "         kwwwwk ",
              "        kkkkkkk ", "                "],
    'papelera': ["                ", "     kkkkkk     ", "  kkkkkkkkkkkk  ", "  kggggggggggk  ", "  kkkkkkkkkkkk  ", "   kggggggggk   ", "   kgkgkgkgsk   ",
                 "   kgkgkgkgsk   ", "   kgkgkgkgsk   ", "   kgkgkgkgsk   ", "   kgkgkgkgsk   ", "   kgkgkgkgsk   ", "   kgkgkgkgsk   ", "   kggggggggk   ",
                 "   kkkkkkkkkk   ", "                "],
    'papelera2': ["    kkk  kk     ", "   kwwwkkwwk    ", "  kwwkwwwwkwkk  ", "  kkwwwkwwwwwk  ", "  kkkkkkkkkkkk  ", "   kggggggggk   ", "   kgkgkgkgsk   ",
                  "   kgkgkgkgsk   ", "   kgkgkgkgsk   ", "   kgkgkgkgsk   ", "   kgkgkgkgsk   ", "   kgkgkgkgsk   ", "   kgkgkgkgsk   ", "   kggggggggk   ",
                  "   kkkkkkkkkk   ", "                "],
    'campana': ["       kk       ", "      kyyk      ", "     kyyyyk     ", "    kyyyyyyk    ", "    kyywyyyk    ", "   kyywyyyyyk   ", "   kyywyyyyyk   ",
                "   kyyyyyyyyk   ", "   kyyyyyyyyk   ", "  kyyyyyyyyyyk  ", " kyyyyyyyyyyyyk ", " kkkkkkkkkkkkkk ", "      kyyk      ", "       kk       ",
                "                ", "                "],
})


def sprite(name, size=64, extra=''):
    rows = SPR[name]
    rects = ''.join(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{E.PAL[ch]}"/>' for y, r in enumerate(rows) for x, ch in enumerate(r) if ch != ' ')
    return f'<svg viewBox="0 0 16 16" width="{size}" height="{size}" shape-rendering="crispEdges" style="display:block;{extra}">{rects}</svg>'


CSS = """
.vn.w2{animation:none;visibility:hidden;display:flex;flex-direction:column}
.vn.w2.vis{visibility:visible}
.vn.w2>.tb{flex:none}.vn.w2>.cu{flex:1;min-height:0}
.vn .tb .bt i.pr{box-shadow:inset 2px 2px 0 #0a0a0a,inset -2px -2px 0 #fff,inset 4px 4px 0 #828282;transform:translate(2px,2px)}
.jv{visibility:hidden}.jv.vis{visibility:inherit}
.dk{position:absolute;z-index:12;width:190px;text-align:center;color:#fff;font-size:28px;font-weight:600}
.dk svg{margin:0 auto 6px}.dk span{padding:2px 8px;text-shadow:2px 2px 0 #000}
.dk.sel span{background:#0a1f8f;text-shadow:none}.dk.sel svg{filter:brightness(.55) sepia(1) hue-rotate(190deg) saturate(4)}
.dk u{display:block;width:60px;height:8px;margin:8px auto 0;background:#fff;box-shadow:3px 3px 0 #0a0a0a;visibility:hidden}.dk.run u{visibility:visible}
.dk .a2{display:none!important}.dk.alt .a1{display:none!important}.dk.alt .a2{display:block!important}
.tap{position:absolute;left:0;right:0;top:0;height:0;overflow:hidden}
.tap i{position:absolute;left:0;top:0;width:1080px;height:1920px;background-color:var(--c);background-image:radial-gradient(rgba(0,0,0,.18) 1.2px,transparent 1.4px),linear-gradient(rgba(255,255,255,.035) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.035) 2px,transparent 2px);background-size:6px 6px,96px 96px,96px 96px}
.cur2{position:absolute;z-index:99;left:0;top:0;width:72px;height:72px;pointer-events:none}
.cur2 svg{position:absolute;left:0;top:0;visibility:hidden}.cur2 svg.on{visibility:visible}
.cur2 .ck{position:absolute;left:-22px;top:-22px;width:44px;height:44px;border:5px solid #fff;outline:3px solid #0a0a0a;border-radius:50%;visibility:hidden}
.avi{position:absolute;z-index:92;top:78px;left:1080px;width:600px;height:96px;display:flex;align-items:center;gap:18px;padding:0 20px;background:#ffffe1;font-family:'IBM Plex Sans',sans-serif;font-weight:600;font-size:32px;line-height:1.1;
  box-shadow:inset -3px -3px 0 #0a0a0a,inset 3px 3px 0 #fff,inset -6px -6px 0 #828282,10px 10px 0 rgba(0,0,0,.35)}
.s3{display:block;image-rendering:pixelated;background:#0a0a0a;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #fff}
.tk{position:relative;background:#fff;box-shadow:inset 3px 3px 0 #828282,inset -3px -3px 0 #fff,inset 6px 6px 0 #0a0a0a;overflow:hidden}
.tk b{position:absolute;left:8px;right:8px;bottom:8px;height:0;background:repeating-linear-gradient(0deg,var(--pc,#0a1f8f) 0 26px,transparent 26px 32px)}
.hb{height:64px;background:var(--pc,#0a1f8f);box-shadow:4px 4px 0 #0a0a0a;width:0}
"""

JS = """<script>(()=>{const Q=(s,k)=>[...document.querySelectorAll(s)].map(e=>[e,JSON.parse(e.dataset[k])]);
const ON=Q('[data-on]','on').map(([e,L])=>[e,L,[...new Set(L.map(x=>x[2]))]]),TW=Q('[data-tw]','tw'),ZI=Q('[data-zi]','zi'),CU=Q('.cur2','c'),S3=Q('[data-s3]','s3'),CK=Q('[data-clk]','clk'),RJ=Q('[data-rj]','rj');
const SH={tetra:{v:[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],r:1.75},cubo:{v:[],r:1.75},octa:{v:[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],r:1.05},icosa:{v:[],r:1.95}};
for(const a of[-1,1])for(const b of[-1,1])for(const c of[-1,1])SH.cubo.v.push([a,b,c]);
const F=1.618;for(const a of[-1,1])for(const b of[-1,1]){SH.icosa.v.push([0,a,b*F],[a,b*F,0],[a*F,0,b])}
const d2=(a,b)=>(a[0]-b[0])**2+(a[1]-b[1])**2+(a[2]-b[2])**2;
for(const k in SH){const s=SH[k],v=s.v;let m=1e9;for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++)m=Math.min(m,d2(v[i],v[j]));const ad=(i,j)=>Math.abs(d2(v[i],v[j])-m)<.01;s.f=[];
 if(k==='cubo'){for(const ax of[0,1,2])for(const sg of[-1,1]){const q=v.map((p,i)=>[p,i]).filter(([p])=>p[ax]===sg).map(([,i])=>i);s.f.push([q[0],q[1],q[3],q[2]])}}
 else for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++)for(let l=j+1;l<v.length;l++)if(ad(i,j)&&ad(j,l)&&ad(i,l))s.f.push([i,j,l])}
const hex=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));
const s3=(e,g,t)=>{const W=e.width,c=e.getContext('2d'),s=SH[g.f],tq=Math.floor(t*12)/12,a=tq*(g.v||1),b=.45+.25*Math.sin(tq*.7);c.fillStyle='#0a0a0a';c.fillRect(0,0,W,W);
 c.strokeStyle='#123a1c';c.lineWidth=1;for(let x=.5;x<W;x+=8){c.beginPath();c.moveTo(x,0);c.lineTo(x,W);c.stroke();c.beginPath();c.moveTo(0,x);c.lineTo(W,x);c.stroke()}
 const R=s.v.map(([x,y,z])=>{const x1=x*Math.cos(a)+z*Math.sin(a),z1=-x*Math.sin(a)+z*Math.cos(a);return[x1,y*Math.cos(b)-z1*Math.sin(b),y*Math.sin(b)+z1*Math.cos(b)]});
 const k=W*.5/s.r*(g.e||.82),col=hex(g.c);
 const fs=s.f.map(f=>{const p=f.map(i=>R[i]),u=[p[1][0]-p[0][0],p[1][1]-p[0][1],p[1][2]-p[0][2]],w=[p[2][0]-p[0][0],p[2][1]-p[0][1],p[2][2]-p[0][2]];
  let n=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]];const ce=[0,1,2].map(i=>p.reduce((q,r)=>q+r[i],0)/p.length);if(n[0]*ce[0]+n[1]*ce[1]+n[2]*ce[2]<0)n=n.map(x=>-x);
  const L=Math.hypot(...n);return{p,nz:n[2]/L,l:(n[0]*-.4+n[1]*-.6+n[2]*.7)/L,z:ce[2]}}).filter(f=>f.nz>0).sort((x,y)=>x.z-y.z);
 for(const f of fs){const q=Math.max(0,Math.min(3,Math.round(f.l*3+.6))),m=[.38,.62,.85,1.12][q];c.fillStyle=`rgb(${col.map(v=>Math.min(255,Math.round(v*m))).join(',')})`;c.strokeStyle='#0a0a0a';c.lineWidth=1;
  c.beginPath();f.p.forEach((p,i)=>{const X=Math.round(W/2+p[0]*k)+.5,Y=Math.round(W/2+p[1]*k)+.5;i?c.lineTo(X,Y):c.moveTo(X,Y)});c.closePath();c.fill();c.stroke()}};
const rj=(e,k,t)=>{const W=e.width,c=e.getContext('2d'),h=_v(k,t);c.clearRect(0,0,W,W);c.fillStyle='#fff';c.strokeStyle='#0a0a0a';c.lineWidth=3;c.beginPath();c.arc(W/2,W/2,W/2-3,0,7);c.fill();c.stroke();
 for(let i=0;i<12;i++){const a=i*Math.PI/6;c.fillStyle='#0a0a0a';c.fillRect(Math.round(W/2+Math.sin(a)*(W/2-9))-1,Math.round(W/2-Math.cos(a)*(W/2-9))-1,3,3)}
 const hd=(a,l,w,col)=>{c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.moveTo(W/2,W/2);c.lineTo(W/2+Math.sin(a)*l,W/2-Math.cos(a)*l);c.stroke()};
 hd(h/12*2*Math.PI,W*.24,4,'#0a0a0a');hd((h%1)*2*Math.PI,W*.36,3,'#d8262a')};
window.__xs=(window.__xs||[]).concat([t=>{
 for(const [e,L,cs] of ON)for(const c of cs)e.classList.toggle(c,L.some(([a,b,k])=>k===c&&t>=a&&(b==null||t<b)));
 for(const [e,L] of TW)for(const s of L){let v=_v(s.k,t);if(s.q)v=Math.round(v/s.q)*s.q;e.style[s.p]=v+(s.u==null?'px':s.u)}
 for(const [e,L] of ZI){let z=L[0][1];for(const [a,b] of L)if(t>=a)z=b;e.style.zIndex=z}
 for(const [e,K] of CU){let i=0;while(i+1<K.length&&t>=K[i+1][0])i++;const k=K[i],n=K[i+1];let x=k[1],y=k[2];
  if(n&&t>=k[0]){const p=_e(Math.min(1,Math.max(0,(t-k[0])/Math.max(.01,n[0]-k[0]))));x+=(n[1]-x)*p;y+=(n[2]-y)*p}
  e.style.transform=`translate(${Math.round(x)}px,${Math.round(y)}px)`;for(const s of e.querySelectorAll('svg'))s.classList.toggle('on',s.dataset.f===k[3]);
  let ck=false;for(const q of K){if(q[4]&&t>=q[0]&&t<q[0]+.16)ck=true;if(q[4]===2&&t>=q[0]+.22&&t<q[0]+.36)ck=true}e.querySelector('.ck').style.visibility=ck?'visible':'hidden'}
 for(const [e,g] of S3)s3(e,g,t);for(const [e,k] of RJ)rj(e,k,t);
 for(const [e,k] of CK){const m=((Math.floor(_v(k,t)+t/60)%1440)+1440)%1440;e.textContent=String(Math.floor(m/60)).padStart(2,'0')+(Math.floor(t*2)%2?' ':':')+String(m%60).padStart(2,'0')}
}])})()</script>"""


def J(x):
    return json.dumps(x, ensure_ascii=False, separators=(',', ':')).replace("'", '&#39;')


def on(*ints):
    """data-on: [(a, b, clase)] — la clase está puesta mientras a ≤ t < b (b=None: para siempre)."""
    return f" data-on='{J([list(i) for i in ints])}'"


def tw(*specs):
    """data-tw: [(prop, claves, unidad, paso)] — claves [(0, v0), (t, v, dur)…] con la misma curva del cursor; paso = cuantiza."""
    return f" data-tw='{J([dict(p=s[0], k=[list(k) for k in s[1]], **({'u': s[2]} if len(s) > 2 and s[2] is not None else {}), **({'q': s[3]} if len(s) > 3 else {})) for s in specs])}'"


def jv(html, a, b=None, extra='', tag='div'):
    """Visible de a hasta b (por tiempo del video, sirve aunque el padre aparezca y desaparezca)."""
    return f"<{tag} class=\"jv\" style=\"{extra}\"{on((a, b, 'vis'))}>{html}</{tag}>"


def solido(forma, color, px=216, res=72, vel=1.0, escala=.82, extra=''):
    """Visor 3D por software: tetra | cubo | octa | icosa, facetado y a 12 cps."""
    return f"<canvas class=\"s3\" width=\"{res}\" height=\"{res}\" data-s3='{J(dict(f=forma, c=color, v=vel, e=escala))}' style=\"width:{px}px;height:{px}px;{extra}\"></canvas>"


def reloj(keys, px=200):
    """Reloj de manecillas; keys en horas [(0, 21.7), (t, 26.7, dur)]."""
    return f"<canvas width=\"{px}\" height=\"{px}\" data-rj='{J([list(k) for k in keys])}' style=\"display:block;width:{px}px;height:{px}px\"></canvas>"


def tanque(keys, w=150, h=300, color=None, paso=4):
    c = f'--pc:{color};' if color else ''
    return f"<div class=\"tk\" style=\"width:{w}px;height:{h}px;{c}\"><b{tw(('height', keys, '%', paso))} style=\"max-height:calc(100% - 16px)\"></b></div>"


def barra_h(keys, color=None, paso=12, extra=''):
    c = f'--pc:{color};' if color else ''
    return f"<div class=\"hb\" style=\"{c}{extra}\"{tw(('width', keys, 'px', paso))}></div>"


class Mundo:
    def __init__(s, iconos, cursor0=(700, 1400), tapiz='#0e7c7b'):
        """iconos = {nombre: (x, y, sprite, etiqueta[, sprite alterno])} con (x, y) = esquina del ícono de 190 px de ancho."""
        s.ic, s.sfx, s.metas, s.sel, s.run, s.alt = iconos, [], [], {k: [] for k in iconos}, {k: [] for k in iconos}, {k: [] for k in iconos}
        s.cur0, s.tapiz0, s.tapices, s.avisos, s.clk = cursor0, tapiz, [], [], [(0, 21 * 60 + 42)]
        s.z = 20

    def Z(s, t, tipo, dur=None, g=None):
        s.sfx.append({'t': round(max(0, t), 3), 'tipo': tipo, **({'dur': round(dur, 3)} if dur else {}), **({'g': g} if g else {})})

    def centro(s, nombre):
        x, y = s.ic[nombre][:2]
        return (x + 95, y + 52)

    def ir(s, t, x, y, forma='f', clic=0, dur=.4):
        """El cursor llega a (x, y) en t (sale `dur` antes desde donde esté). forma: f flecha · m mano · a agarra · e espera · n no · r redimensiona."""
        s.metas.append((round(t, 3), round(x), round(y), forma, clic, dur))

    def doble(s, t, nombre, dur=.4):
        """Doble clic en un ícono del escritorio (queda seleccionado un momento)."""
        x, y = s.centro(nombre)
        s.ir(t, x, y, 'f', 2, dur); s.sel[nombre].append((t, t + .55)); s.Z(t, 'clic'); s.Z(t + .2, 'clic')

    def corre(s, nombre, a, b):
        s.run[nombre].append((a, b))

    def tapiz(s, t, color, dur=.32):
        s.tapices.append((t, color, dur))

    def aviso(s, t, texto, icono='campana', dur=1.7, son='aviso'):
        s.avisos.append((t, texto, icono, dur))
        if son:
            s.Z(t, son)

    def hora(s, t, minutos, dur):
        """Adelanta el reloj de la barra `minutos` en `dur` segundos."""
        s.clk.append((t, s.clk[-1][1] + minutos, dur))

    def cursor_html(s):
        K = [(0, s.cur0[0], s.cur0[1], 'f', 0)]
        for t, x, y, f, c, d in sorted(s.metas):
            p = K[-1]
            t0 = t - d
            if t0 > p[0] + .02:
                K.append((round(t0, 3), p[1], p[2], 'f' if p[3] in 'ar' and f not in 'ar' else p[3], 0))
            K.append((t, x, y, f, c))
        formas = {'f': ('cursor', 0, 0), 'm': ('mano', -24, 0), 'a': ('puno', -30, -30), 'e': ('espera', -36, -36), 'n': ('no', -36, -36), 'r': ('redim', -36, -36)}
        sv = ''.join(sprite(n, 72).replace('<svg ', f'<svg data-f="{k}" ').replace('style="display:block;', f'style="display:block;left:{dx}px;top:{dy}px;') for k, (n, dx, dy) in formas.items())
        return f"<div class=\"cur2\" data-c='{J([list(k) for k in K])}'>{sv}<i class=\"ck\"></i></div>"

    def mesa_html(s, extra=''):
        taps = ''.join(f"<div class=\"tap\" style=\"--c:{c};z-index:{i + 1}\"{tw(('height', [(0, 0), (t, 1920, d)], 'px', 160))}><i></i></div>" for i, (t, c, d) in enumerate(s.tapices))
        ics = ''
        for k, v in s.ic.items():
            x, y, spr, lab = v[:4]
            ints = [(a, b, 'sel') for a, b in s.sel[k]] + [(a, b, 'run') for a, b in s.run[k]] + [(a, b, 'alt') for a, b in s.alt[k]]
            a2 = sprite(v[4], 104).replace('style="', 'class="a2" style="') if len(v) > 4 else ''
            ics += f"<div class=\"dk\" style=\"left:{x}px;top:{y}px\"{on(*ints) if ints else ''}>{sprite(spr, 104).replace('style=', 'class=a1 style=')}{a2}<span>{lab}</span><u></u></div>"
        return f'<div style="position:absolute;inset:0;background:{s.tapiz0}"></div>{taps}<div style="position:absolute;inset:0;z-index:10">{extra}{ics}</div>'

    def avisos_html(s):
        h = ''
        for t, texto, ic, d in s.avisos:
            h += f"<div class=\"avi\"{tw(('left', [(0, 1080), (t, 456, .22), (t + d, 1080, .22)], 'px', 52))}>{sprite(ic, 60)}<div>{texto}</div></div>"
        return h

    def reloj_html(s):
        return f"<span data-clk='{J([list(k) for k in s.clk])}'></span>"


class Win:
    def __init__(s, sec, x, y, w, h, titulo, cuerpo, icono=None, cu='', app=None, t1=None, t2=None, botones=True):
        s.sec, s.M, s.x, s.y, s.w, s.h, s.titulo, s.cuerpo, s.icono, s.cu, s.app, s.t1, s.t2, s.botones = sec, sec.M, x, y, w, h, titulo, cuerpo, icono, cu, app, t1, t2, botones
        s.x0, s.y0, s.w0, s.h0 = x, y, w, h
        s.vis, s.kx, s.ky, s.kw, s.kh, s.zooms, s.pr, s.abierta, s.t_abre = [], [(0, x)], [(0, y)], [(0, w)], [(0, h)], [], [], None, None
        s.fijo = False

    def rect(s):
        return [s.x, s.y, s.w, s.h]

    def _origen(s, desde):
        d = desde if desde is not None else s.app
        if isinstance(d, str):
            cx, cy = s.M.centro(d)
            return [cx - 30, cy - 30, 60, 60]
        if d:
            return [d[0] - 30, d[1] - 30, 60, 60]
        return None

    def abre(s, t, desde=None, clic=False, son='abre', zoom=True):
        """Se abre en t; con zoom desde su ícono (app) o desde `desde`; clic=True: el cursor hace doble clic en el ícono justo antes."""
        o = s._origen(desde)
        if o and zoom:
            s.zooms.append((o, s.rect(), t - .2, 0))
        if clic and isinstance(desde if desde is not None else s.app, str):
            s.M.doble(t - .32, desde if desde is not None else s.app)
        s.abierta, s.t_abre, s.o = t, t if s.t_abre is None else s.t_abre, o
        if son:
            s.M.Z(t, son)
        s.sec.foco.append((t, s))
        return s

    def _fuera(s, t, o, son):
        if s.abierta is None:
            return
        s.vis.append((s.abierta, t))
        if s.app:
            s.M.corre(s.app, s.abierta, t + .2)
        s.abierta = None
        if o:
            s.zooms.append((o, s.rect(), t, 1))
        if son:
            s.M.Z(t, son)
        s.sec.foco.append((t, ('x', s)))

    def _boton(s, t, i):
        """El cursor llega al botón i (0 _, 1 □, 2 ×) y lo pulsa en t."""
        s.M.ir(t - .1, s.x + s.w - 30 - (2 - i) * 44, s.y + 31, 'f', 1, .35)
        s.pr.append((i, t - .1, t + .05)); s.M.Z(t - .1, 'clic')

    def cierra(s, t, clic=False, son='cierra', a=None):
        if clic:
            s._boton(t, 2)
        s._fuera(t, s._origen(a) if a is not None else getattr(s, 'o', None), son)
        return s

    def mini(s, t, clic=True, a=None):
        """Minimiza a su ícono (los rectángulos de zoom viajan hasta él)."""
        if clic:
            s._boton(t, 0)
        s._fuera(t, s._origen(a if a is not None else s.app), 'cierra')
        return s

    def foco(s, t, clic=True):
        if clic:
            s.M.ir(t, s.x + s.w * .5, s.y + 31, 'f', 1, .3); s.M.Z(t, 'clic')
        s.sec.foco.append((t, s))
        return s

    def mueve(s, t, x, y, dur=.5, cursor=True, agarre=.35):
        """El cursor toma la barra de título en t y arrastra la ventana a (x, y)."""
        if cursor:
            gx, gy = s.x + s.w * agarre, s.y + 31
            s.M.ir(t, gx, gy, 'a', 0, .35); s.M.ir(t + dur, gx + x - s.x, gy + y - s.y, 'f', 0, dur)
        s.kx.append((t, x, dur)); s.ky.append((t, y, dur)); s.x, s.y = x, y
        s.sec.foco.append((t, s))
        return s

    def redim(s, t, w, h, dur=.5, cursor=True):
        """El cursor toma la esquina inferior derecha en t y estira la ventana."""
        if cursor:
            s.M.ir(t, s.x + s.w - 8, s.y + s.h - 8, 'r', 0, .35); s.M.ir(t + dur, s.x + w - 8, s.y + h - 8, 'f', 0, dur)
        s.kw.append((t, w, dur)); s.kh.append((t, h, dur)); s.w, s.h = w, h
        return s

    def maxi(s, t, x, y, w, h, clic=True):
        """Clic en □: la ventana salta de golpe (4 pasos) al rectángulo dado."""
        if clic:
            s._boton(t, 1)
        for k, v in ((s.kx, x), (s.ky, y), (s.kw, w), (s.kh, h)):
            k.append((t, v, .16))
        s.x, s.y, s.w, s.h = x, y, w, h
        s.sec.foco.append((t, s))
        return s

    def sacude(s, t, n=5, amp=16):
        for i in range(n):
            s.kx.append((t + i * .07, s.x + (amp - i * 3) * (-1 if i % 2 else 1), .06))
        s.kx.append((t + n * .07, s.x, .06))
        return s

    def html(s, focos):
        if s.abierta is not None:
            s.vis.append((s.abierta, None))
            if s.app:
                s.M.corre(s.app, s.abierta, s.sec.NX + .3)
        ints = [(a, b, 'vis') for a, b in s.vis]
        # activa solo mientras tenga el foco
        act = [(t, focos[i + 1][0] if i + 1 < len(focos) else None) for i, (t, w) in enumerate(focos) if w is s]
        off, c = [], 0
        for a, b in act:
            if a > c:
                off.append((c, a, 'off'))
            c = b
            if b is None:
                break
        if c is not None:
            off.append((c, None, 'off'))
        zi = [[0, 20]] + [[t, 21 + i] for i, (t, w) in enumerate(focos) if w is s]
        st = f'left:{s.x0}px;top:{s.y0}px;width:{s.w0}px;height:{s.h0}px;' + (f'--t1:{s.t1};' if s.t1 else '') + (f'--t2:{s.t2};' if s.t2 else '')
        tws = [(p, k) for p, k in (('left', s.kx), ('top', s.ky), ('width', s.kw), ('height', s.kh)) if len(k) > 1]
        bts = ''.join(f"<i{on(*[(a, b, 'pr') for j, a, b in s.pr if j == i]) if any(j == i for j, _, _ in s.pr) else ''}>{ch}</i>" for i, ch in enumerate('_□×')) if s.botones else ''
        zm = ''.join(f"<div class=\"zm\" data-z='{J({'o': o, 'r': r, 'v': [[t, b, .2]]})}'></div>" for o, r, t, b in s.zooms)
        ic = sprite(s.icono, 34) if s.icono else ''
        return (f"{zm}<div class=\"vn w2\" style=\"{st}\"{on(*ints, *off)}{tw(*tws) if tws else ''} data-zi='{J(zi)}'><div class=\"tb\">{ic}<span>{s.titulo}</span>"
                f"<div class=\"bt\">{bts}</div></div><div class=\"cu {s.cu}\">{s.cuerpo}</div></div>")


class Sec:
    def __init__(s, M, pid, S, NX):
        s.M, s.pid, s.S, s.NX, s.A, s.wins, s.foco, s.extra = M, pid, S, NX, E.at(S), [], [], ''

    def win(s, *a, **k):
        w = Win(s, *a, **k)
        s.wins.append(w)
        return w

    def mas(s, html):
        s.extra += html

    def fin(s, t=None, paso=.07, clic=True):
        """Cierra en cascada (de arriba abajo) lo que siga abierto; el cursor pulsa la × de la primera. Devuelve el cuerpo de la pieza."""
        t = s.NX if t is None else t
        ab = sorted([w for w in s.wins if w.abierta is not None and not w.fijo], key=lambda w: w.y)
        for i, w in enumerate(ab):
            w.cierra(t + i * paso, clic=clic and i == 0, son='cierra' if i == 0 else None)
        # si se cierra la que tenía el foco, lo hereda la última que lo tuvo y siga abierta
        focos, pila = [], []
        for t_, w in sorted(s.foco, key=lambda x: x[0]):
            if isinstance(w, tuple):
                top = bool(pila) and pila[-1] is w[1]
                pila = [p for p in pila if p is not w[1]]
                if top and pila:
                    focos.append((t_, pila[-1]))
            else:
                pila = [p for p in pila if p is not w] + [w]
                focos.append((t_, w))
        return ''.join(w.html(focos) for w in s.wins) + s.extra


def page(css, body, dur, S0=0.0, **kw):
    """Igual que escritorio.page, con el CSS y el motor del escritorio vivo."""
    return E.page(CSS + css, body, dur, S0=S0, **kw).replace('<script>const S0=', JS + '<script>const S0=', 1)
