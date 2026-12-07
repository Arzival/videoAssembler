// Runtime 3D del estilo «Cine» (lo incrusta cine.py en cada página; no se carga suelto).
// Documental 3D cinematográfico: PLANOS con corte seco, cámara en perspectiva siempre en movimiento, materiales físicos,
// luz clave cálida + contraluz frío, partículas deterministas (función pura de t) y posproceso propio:
//   escena → RT HDR con MSAA y profundidad → profundidad de campo → bloom (UnrealBloomPass) → aberración cromática,
//   viñeta, etalonaje, destello, tonemapping ACES y grano.
// El mundo de cada episodio es el cuerpo de una función async (K, THREE, T) que declara planos con K.plano(...).
// Todo depende del tiempo GLOBAL t (segundos del video final). Cada página construye SOLO los planos de su tramo.
import * as THREE from 'three';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { FullScreenQuad } from 'three/addons/postprocessing/Pass.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

const CFG = window.__CINE;
const FUENTES = ['400 100px Anton', '700 100px "JetBrains Mono"', '800 100px "JetBrains Mono"'];
await Promise.all(FUENTES.map(f => document.fonts.load(f)));
await document.fonts.ready;
{ const m = FUENTES.filter(f => !document.fonts.check(f)); if (m.length) throw new Error('faltan fuentes: ' + m); }

const W = 1080, H = 1920, AS = W / H;
const el = document.getElementById('c3');
const ren = new THREE.WebGLRenderer({ antialias: false, alpha: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
ren.setPixelRatio(1);
ren.setSize(W, H);
ren.shadowMap.enabled = true;
ren.shadowMap.type = THREE.PCFSoftShadowMap;
ren.toneMapping = THREE.ACESFilmicToneMapping;
ren.toneMappingExposure = 1;
el.appendChild(ren.domElement);
ren.domElement.addEventListener('webglcontextlost', () => { window.__perdido = true });

const scene = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(40, AS, .05, 3000);
scene.add(cam);

// ---------- tiempo, azar y curvas ----------
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const k = (t, a, d) => cl((t - a) / d);
const eo = p => 1 - Math.pow(1 - p, 3);
const ei = p => p * p * p;
const eio = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
const eb = p => { const c = 1.9, c3 = c + 1; return 1 + c3 * Math.pow(p - 1, 3) + c * Math.pow(p - 1, 2) };
const mix = (a, b, p) => a + (b - a) * p;
const h = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x) };
const azar = s => { let a = (s * 2654435761) >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296 } };
// kf(t, [[t0, v0], [t1, v1, curva?], …]) → valor (número o arreglo) interpolado; fuera del rango se queda en el extremo
const kf = (t, K) => {
  if (t <= K[0][0]) return K[0][1];
  for (let i = 1; i < K.length; i++) {
    if (t < K[i][0]) {
      const [t0, v0] = K[i - 1], [t1, v1, f] = K[i], p = (f || eio)((t - t0) / (t1 - t0));
      return Array.isArray(v0) ? v0.map((v, j) => mix(v, v1[j], p)) : mix(v0, v1, p);
    }
  }
  return K[K.length - 1][1];
};
// ruido suave 1D determinista (para cámara en mano y parpadeos)
const ruido = (t, s = 0) => Math.sin(t * 1.31 + s * 7.1) * .5 + Math.sin(t * 2.87 + s * 3.3) * .3 + Math.sin(t * 5.93 + s * 1.7) * .2;

// ---------- entorno para reflejos (clave cálida a un lado, contra fría al otro) ----------
{
  const es = new THREE.Scene();
  es.add(new THREE.Mesh(new THREE.SphereGeometry(50, 16, 12), new THREE.MeshBasicMaterial({ color: '#05070b', side: THREE.BackSide })));
  const pan = (c, i, x, y, z, w, hh) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, hh), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(i), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); es.add(m) };
  pan('#ffb46a', 9, 22, 10, 14, 16, 26); pan('#5aa8ff', 7, -24, 6, -12, 14, 30); pan('#ffffff', 3, 0, 30, 0, 26, 26); pan('#ff7a3a', 2, 0, -20, 10, 40, 8);
  pan('#9fd0ff', 3, -6, 4, 28, 6, 18);
  const pm = new THREE.PMREMGenerator(ren);
  scene.environment = pm.fromScene(es, .03).texture;
  pm.dispose();
}

// ---------- cielo (domo con degradado, estrellas y bruma) ----------
const cielo = new THREE.Mesh(new THREE.SphereGeometry(1500, 32, 20), new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false, fog: false,
  uniforms: { uA: { value: new THREE.Color('#02040a') }, uB: { value: new THREE.Color('#0b1622') }, uC: { value: new THREE.Color('#020305') }, uE: { value: 0 }, uG: { value: new THREE.Color('#000000') }, uGd: { value: new THREE.Vector3(0, 0, -1) } },
  vertexShader: 'varying vec3 vD;void main(){vD=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: `uniform vec3 uA,uB,uC,uG,uGd;uniform float uE;varying vec3 vD;
  float hs(vec3 p){return fract(sin(dot(p,vec3(12.9898,78.233,37.719)))*43758.5453);}
  void main(){vec3 d=normalize(vD);float y=d.y;
   vec3 c=y>0.?mix(uB,uA,pow(y,.55)):mix(uB,uC,pow(-y,.4));
   c+=uG*pow(max(0.,dot(d,normalize(uGd))),6.);
   vec3 q=floor(d*520.);float s=hs(q);c+=uE*step(.9975,s)*vec3(.8,.9,1.)*(.3+hs(q+7.)*1.2)*smoothstep(-.05,.3,y);
   gl_FragColor=vec4(c,1.);}`,
}));
cielo.renderOrder = -10; cielo.frustumCulled = false; cielo.userData.ns = 1;
scene.add(cielo);

// ---------- materiales y mallas ----------
const col = c => new THREE.Color(c);
const hdr = (c, i = 1) => new THREE.Color(c).multiplyScalar(i);
// mat('#888', {metal, rug, emis, ei, capa, map, ...}) → MeshStandardMaterial (MeshPhysicalMaterial si lleva capa/trans)
const mat = (c, o = {}) => {
  const p = { color: c, metalness: o.metal ?? 0, roughness: o.rug ?? .6 };
  if (o.emis) { p.emissive = o.emis; p.emissiveIntensity = o.ei ?? 1 }
  for (const q of ['map', 'emissiveMap', 'roughnessMap', 'side', 'transparent', 'opacity', 'flatShading', 'depthWrite', 'envMapIntensity', 'alphaTest']) if (o[q] !== undefined) p[q] = o[q];
  if (o.capa !== undefined || o.trans !== undefined) {
    const m = new THREE.MeshPhysicalMaterial(p);
    if (o.capa !== undefined) { m.clearcoat = o.capa; m.clearcoatRoughness = o.capaRug ?? .12 }
    if (o.trans !== undefined) { m.transmission = o.trans; m.thickness = o.grosor ?? .5; m.ior = o.ior ?? 1.4 }
    return m;
  }
  return new THREE.MeshStandardMaterial(p);
};
// material que brilla solo (no recibe luz); i > 1 lo mete al bloom
const luzm = (c, i = 2, o = {}) => new THREE.MeshBasicMaterial({ color: hdr(c, i), ...o });
const malla = (geo, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); return o };
const caja = (w, hh, d, m, x = 0, y = 0, z = 0, r = 0) => malla(r ? new RoundedBoxGeometry(w, hh, d, 3, Math.min(r, w / 2, hh / 2, d / 2)) : new THREE.BoxGeometry(w, hh, d), m, x, y, z);
const cil = (r1, r2, hh, m, x = 0, y = 0, z = 0, seg = 40, abierto = false) => malla(new THREE.CylinderGeometry(r1, r2, hh, seg, 1, abierto), m, x, y, z);
const bola = (r, m, x = 0, y = 0, z = 0) => malla(new THREE.SphereGeometry(r, 28, 18), m, x, y, z);
const torno = (pts, m, seg = 48) => malla(new THREE.LatheGeometry(pts.map(p => new THREE.Vector2(p[0], p[1])), seg), m);
const grupo = (x = 0, y = 0, z = 0, ...hijos) => { const g = new THREE.Group(); g.position.set(x, y, z); hijos.length && g.add(...hijos); return g };
const lienzo = (w, hh, pinta, o = {}) => {
  const c = document.createElement('canvas'); c.width = w; c.height = hh; pinta(c.getContext('2d'), w, hh);
  const t = new THREE.CanvasTexture(c); t.colorSpace = o.lineal ? THREE.NoColorSpace : THREE.SRGBColorSpace; t.anisotropy = 8;
  if (o.rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(o.rep[0], o.rep[1]) }
  return t;
};
const FN = { anton: (px) => `400 ${px}px Anton`, mono: (px) => `800 ${px}px "JetBrains Mono"` };
// texto('37 s', {alto: 2, f: 'anton'|'mono', color, i (brillo HDR), fondo, borde, ancla: 'c'|'i'|'d', esp (interletra px), luz: true (recibe luz)})
// → plano con el texto; userData.w = ancho en unidades del mundo. Una sola línea.
const texto = (s, o = {}) => {
  const px = o.px || 220, f = (FN[o.f || 'anton'])(px), pad = Math.round(px * .22);
  const c = document.createElement('canvas'), g = c.getContext('2d');
  g.font = f; if (o.esp) g.letterSpacing = o.esp + 'px';
  const tw = Math.ceil(g.measureText(s).width);
  c.width = tw + pad * 2; c.height = Math.round(px * 1.24) + pad;
  g.font = f; if (o.esp) g.letterSpacing = o.esp + 'px'; g.textBaseline = 'alphabetic';
  if (o.fondo) { g.fillStyle = o.fondo; g.fillRect(0, 0, c.width, c.height) }
  if (o.borde) { g.strokeStyle = o.borde; g.lineWidth = px * .09; g.lineJoin = 'round'; g.strokeText(s, pad, px * 1.05 + pad * .3) }
  g.fillStyle = o.tinta || '#fff'; g.fillText(s, pad, px * 1.05 + pad * .3);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const alto = o.alto || 1, hh = alto * c.height / px, ww = hh * c.width / c.height;
  const m = o.luz ? mat(o.color || '#fff', { map: t, transparent: !o.fondo, rug: o.rug ?? .5, metal: o.metal ?? 0, alphaTest: .02, emis: o.emis, ei: o.ei, emissiveMap: o.emis ? t : undefined, side: THREE.DoubleSide })
    : new THREE.MeshBasicMaterial({ map: t, transparent: !o.fondo, color: hdr(o.color || '#fff', o.i ?? 1), side: THREE.DoubleSide, depthWrite: !!o.fondo, alphaTest: o.fondo ? 0 : .02 });
  const geo = new THREE.PlaneGeometry(ww, hh);
  const dx = o.ancla === 'i' ? ww / 2 - alto * pad / px : o.ancla === 'd' ? -ww / 2 + alto * pad / px : 0;
  geo.translate(dx, 0, 0);
  const me = new THREE.Mesh(geo, m); me.userData.w = ww - 2 * alto * pad / px; me.userData.ns = 1;
  return me;
};
// pantalla(w, h, px) → {m: malla emisiva, pinta(clave, (g, W, H) => …)}: lienzo que solo se repinta si cambia la clave
const pantalla = (w, hh, px = 256, i = 1.6) => {
  const c = document.createElement('canvas'); c.width = Math.round(px * w / hh); c.height = px;
  const g = c.getContext('2d'), t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const m = malla(new THREE.PlaneGeometry(w, hh), new THREE.MeshBasicMaterial({ map: t, color: hdr('#fff', i) })); m.userData.ns = 1;
  let ant = null;
  return { m, pinta: (clave, f) => { if (clave === ant) return; ant = clave; g.clearRect(0, 0, c.width, c.height); f(g, c.width, c.height); t.needsUpdate = true } };
};

// ---------- luces ----------
// luces(g, {clave: ['#ffb070', 3.2, [x, y, z]], contra: ['#4f8dff', 2.2, [x, y, z]], amb: ['#1b2a44', '#0a0806', .5], sombra: R, hacia: [x, y, z]})
const luces = (g, o = {}) => {
  const [c1, i1, p1] = o.clave || ['#ffb070', 3.2, [6, 9, 7]], [c2, i2, p2] = o.contra || ['#4f8dff', 2.4, [-7, 5, -8]], [a1, a2, ai] = o.amb || ['#22344f', '#0b0806', .55];
  const tg = o.hacia || [0, 0, 0], R = o.sombra ?? 12;
  const cla = new THREE.DirectionalLight(c1, i1); cla.position.set(tg[0] + p1[0], tg[1] + p1[1], tg[2] + p1[2]); cla.target.position.set(...tg);
  if (R) { cla.castShadow = true; cla.shadow.mapSize.set(2048, 2048); cla.shadow.bias = -.0004; cla.shadow.normalBias = .02; cla.shadow.radius = 4;
    const sc = cla.shadow.camera; sc.left = -R; sc.right = R; sc.top = R; sc.bottom = -R; sc.near = .1; sc.far = Math.hypot(...p1) + R * 3; sc.updateProjectionMatrix() }
  const con = new THREE.DirectionalLight(c2, i2); con.position.set(tg[0] + p2[0], tg[1] + p2[1], tg[2] + p2[2]); con.target.position.set(...tg);
  const amb = new THREE.HemisphereLight(a1, a2, ai);
  g.add(cla, cla.target, con, con.target, amb);
  return { cla, con, amb };
};
const foco = (g, c, i, x, y, z, dist = 0, decae = 2) => { const l = new THREE.PointLight(c, i, dist, decae); l.position.set(x, y, z); g.add(l); return l };
// haz volumétrico barato (cono aditivo): de un reflector hacia abajo/adelante
const haz = (c, i, largo, r, x = 0, y = 0, z = 0) => {
  const geo = new THREE.ConeGeometry(r, largo, 32, 1, true); geo.translate(0, -largo / 2, 0);
  const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { uC: { value: hdr(c, i) } },
    vertexShader: 'varying float vY;varying vec3 vN,vV;void main(){vY=uv.y;vec4 mv=modelViewMatrix*vec4(position,1.);vN=normalize(normalMatrix*normal);vV=normalize(-mv.xyz);gl_Position=projectionMatrix*mv;}',
    fragmentShader: 'uniform vec3 uC;varying float vY;varying vec3 vN,vV;void main(){float f=pow(abs(dot(normalize(vN),normalize(vV))),1.6);gl_FragColor=vec4(uC*f*pow(vY,1.8),1.);}' });
  const o = malla(geo, m, x, y, z); o.userData.ns = 1; return o;
};

// ---------- partículas deterministas (carteles instanciados; la posición es función pura de uT) ----------
const RUIDO_GL = `float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){return n2(p)*.5+n2(p*2.03+7.1)*.3+n2(p*4.1+3.7)*.2;}`;
const QUAD = new THREE.PlaneGeometry(1, 1);
// emisor({n, vida, vel: [min, max], dir: [x, y, z], abre: rad (≥ 3.2 = esfera), tam: [nace, muere], grav: [x, y, z], freno, turb, caja: [x, y, z],
//   col: [c0, c1, c2] (arreglos rgb HDR o '#hex'), alfa, tipo: 'fuego' | 'humo' | 'chispa' | 'agua', rafaga: false, esc: retraso de la ráfaga, semilla, gira, estira})
// → malla con .u(t, t0 = -1e9, t1 = 1e9): emite solo entre t0 y t1 (continuo) o estalla en t0 (ráfaga)
const emisor = (o) => {
  const n = o.n || 200, rr = azar(o.semilla || 1);
  const geo = new THREE.InstancedBufferGeometry(); geo.index = QUAD.index; geo.setAttribute('position', QUAD.attributes.position); geo.setAttribute('uv', QUAD.attributes.uv);
  const s = new Float32Array(n * 4); for (let i = 0; i < n * 4; i++) s[i] = rr();
  geo.setAttribute('aS', new THREE.InstancedBufferAttribute(s, 4)); geo.instanceCount = n;
  const tipo = o.tipo || 'fuego', add = tipo === 'fuego' || tipo === 'chispa';
  const C = (c, d) => { c = c ?? d; return Array.isArray(c) ? new THREE.Vector3(...c) : new THREE.Vector3().setFromColor(col(c)) };
  const cs = o.col || [];
  const U = {
    uT: { value: 0 }, uT0: { value: -1e9 }, uT1: { value: 1e9 }, uVida: { value: o.vida || 1 }, uRaf: { value: o.rafaga ? 1 : 0 }, uEsc: { value: o.esc || 0 },
    uVel: { value: new THREE.Vector2(...(o.vel || [1, 2])) }, uDir: { value: new THREE.Vector3(...(o.dir || [0, 1, 0])).normalize() }, uAbre: { value: o.abre ?? .3 },
    uTam: { value: new THREE.Vector2(...(o.tam || [.2, 1])) }, uGrav: { value: new THREE.Vector3(...(o.grav || [0, 0, 0])) }, uFreno: { value: o.freno || 0 }, uTurb: { value: o.turb || 0 },
    uCaja: { value: new THREE.Vector3(...(o.caja || [0, 0, 0])) }, uC0: { value: C(cs[0], [6, 4, 2]) }, uC1: { value: C(cs[1], [3, 1, .2]) }, uC2: { value: C(cs[2], [.3, .05, .02]) },
    uAlfa: { value: o.alfa ?? 1 }, uGira: { value: o.gira ?? 1 }, uEst: { value: o.estira || 0 }, uLuz: { value: C(o.luz, [0, 0, 0]) }, uEsca: { value: 1 },
  };
  const m = new THREE.ShaderMaterial({
    uniforms: U, transparent: true, depthWrite: false, blending: add ? THREE.AdditiveBlending : THREE.NormalBlending, side: THREE.DoubleSide,
    vertexShader: `attribute vec4 aS;uniform float uT,uT0,uT1,uVida,uRaf,uEsc,uAbre,uFreno,uTurb,uGira,uEst,uEsca;uniform vec2 uVel,uTam;uniform vec3 uDir,uGrav,uCaja;
    varying vec2 vUv;varying float vK,vR;
    float h1(float n){return fract(sin(n)*43758.5453);}
    vec3 pos(float age,float cyc,float vida){
     float r1=h1(aS.z*91.7+cyc*13.1+.3),r2=h1(aS.w*57.3+cyc*7.7+.7),r3=h1(aS.x*33.1+aS.z*17.+cyc*3.3);
     vec3 d;
     if(uAbre>3.19){float z=r1*2.-1.,a=r2*6.2832,s=sqrt(1.-z*z);d=vec3(s*cos(a),z,s*sin(a));}
     else{vec3 ax=uDir;vec3 t1=normalize(cross(ax,abs(ax.y)<.99?vec3(0.,1.,0.):vec3(1.,0.,0.)));vec3 t2=cross(ax,t1);float an=uAbre*sqrt(r1),a=r2*6.2832;d=normalize(ax*cos(an)+(t1*cos(a)+t2*sin(a))*sin(an));}
     float sp=mix(uVel.x,uVel.y,r3);float tt=uFreno>0.?(1.-exp(-uFreno*age))/uFreno:age;
     vec3 p=(vec3(h1(aS.y*11.+cyc),h1(aS.z*23.+cyc*1.7),h1(aS.w*37.+cyc*2.3))-.5)*uCaja+d*sp*tt+uGrav*age*age*.5;
     float kk=age/vida;p+=uTurb*kk*vec3(sin(age*2.1+aS.x*40.),sin(age*1.7+aS.y*40.),sin(age*2.5+aS.z*40.));return p;}
    void main(){
     float vida=uVida*(.55+.45*aS.y),age,cyc=0.;
     if(uRaf>.5){age=uT-uT0-aS.x*uEsc;}
     else{float ph=uT/vida-aS.x;cyc=floor(ph);age=(ph-cyc)*vida;float born=uT-age;if(born<uT0||born>uT1)age=-1.;}
     float kk=age/vida;
     if(age<0.||kk>=1.){gl_Position=vec4(2.,2.,2.,1.);return;}
     vec3 p=pos(age,cyc,vida);
     float size=mix(uTam.x,uTam.y,pow(kk,.6))*(.65+.7*aS.w)*uEsca;
     vec4 mv=modelViewMatrix*vec4(p,1.);
     vec2 c=position.xy;
     if(uEst>0.){vec4 mv2=modelViewMatrix*vec4(pos(age+.03,cyc,vida),1.);vec2 dv=mv2.xy-mv.xy;float l=length(dv);vec2 ax=l>1e-5?dv/l:vec2(0.,1.);
      c=ax*c.y*(1.+uEst*l*30.)+vec2(-ax.y,ax.x)*c.x;}
     else{float rot=aS.z*6.2832+uGira*age*(aS.w-.5)*2.;c=vec2(c.x*cos(rot)-c.y*sin(rot),c.x*sin(rot)+c.y*cos(rot));}
     mv.xy+=c*size;gl_Position=projectionMatrix*mv;vUv=uv;vK=kk;vR=aS.x+cyc*.37;}`,
    fragmentShader: `uniform vec3 uC0,uC1,uC2,uLuz;uniform float uAlfa;varying vec2 vUv;varying float vK,vR;${RUIDO_GL}
    void main(){vec2 q=vUv-.5;float r=length(q)*2.;if(r>1.)discard;
     ${tipo === 'chispa' ? 'float a=1.-smoothstep(0.,1.,r);a*=a;vec3 c=mix(uC0,uC2,vK);a*=1.-smoothstep(.7,1.,vK);gl_FragColor=vec4(c*a*uAlfa,1.);'
      : tipo === 'agua' ? 'float a=1.-smoothstep(.75,1.,r);vec3 c=mix(uC0,uC1,smoothstep(-.4,.5,q.y+q.x*.5));c+=uC2*(1.-smoothstep(0.,.25,length(q-vec2(-.15,.18))));a*=1.-smoothstep(.85,1.,vK);gl_FragColor=vec4(c,a*uAlfa);'
      : tipo === 'humo' ? `float n=fbm(q*3.2+vR*41.+vec2(0.,-vK*.9));float a=1.-smoothstep(.15,1.,r+(n-.5)*1.1);
       vec3 c=mix(uC0,uC1,smoothstep(0.,.5,vK));c=mix(c,uC2,smoothstep(.5,1.,vK));c*=.55+.75*n;c*=mix(.55,1.25,smoothstep(-.5,.5,q.y+q.x*.4));
       c+=uLuz*(1.-smoothstep(0.,.45,vK))*(.4+n);
       a*=smoothstep(0.,.06,vK)*(1.-smoothstep(.55,1.,vK));gl_FragColor=vec4(c,a*uAlfa);`
      : `float n=fbm(q*4.+vR*41.+vec2(0.,-vK*2.2));float a=1.-smoothstep(.05,1.,r+(n-.5)*1.25);a*=a;
       vec3 c=vK<.3?mix(uC0,uC1,vK/.3):mix(uC1,uC2,(vK-.3)/.7);c*=.5+1.1*n;
       a*=smoothstep(0.,.05,vK)*(1.-smoothstep(.5,1.,vK));gl_FragColor=vec4(c*a*uAlfa,1.);`}}`,
  });
  if (add) { m.blending = THREE.CustomBlending; m.blendSrc = THREE.OneFactor; m.blendDst = THREE.OneFactor }
  const me = new THREE.Mesh(geo, m); me.frustumCulled = false; me.userData.ns = 1; me.renderOrder = add ? 6 : 5;
  me.u = (t, t0 = -1e9, t1 = 1e9) => { U.uT.value = t; U.uT0.value = t0; U.uT1.value = t1; return me };
  me.U = U;
  return me;
};
// pluma: núcleo nítido de una llama de motor (cono aditivo con parpadeo); apunta hacia −Y
const pluma = (r, largo, c0 = [5, 5, 7], c1 = [5, 2, .4]) => {
  const geo = new THREE.CylinderGeometry(r, r * .25, largo, 32, 12, true); geo.translate(0, -largo / 2, 0);
  const U = { uT: { value: 0 }, uC0: { value: new THREE.Vector3(...c0) }, uC1: { value: new THREE.Vector3(...c1) }, uP: { value: 1 } };
  const m = new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    vertexShader: `uniform float uT,uP;varying vec2 vUv;varying vec3 vN,vV;void main(){vUv=uv;vec3 p=position;float y=1.-uv.y;p.xz*=1.+.35*sin(y*9.-uT*40.)*y*.3+y*.5;p.y*=uP;vec4 mv=modelViewMatrix*vec4(p,1.);vN=normalize(normalMatrix*normal);vV=normalize(-mv.xyz);gl_Position=projectionMatrix*mv;}`,
    fragmentShader: `uniform float uT,uP;uniform vec3 uC0,uC1;varying vec2 vUv;varying vec3 vN,vV;${RUIDO_GL}
    void main(){float y=1.-vUv.y;float f=abs(dot(normalize(vN),normalize(vV)));float n=fbm(vec2(vUv.x*12.,y*5.-uT*14.));
     float core=f*f*f;vec3 c=mix(uC1,uC0,core*(1.-y*.8));
     float a=(.18+.82*core)*(1.-smoothstep(.3,1.,y+n*.4))*smoothstep(0.,.06,y)*(.65+.7*n);gl_FragColor=vec4(c*a,1.);}` });
  const me = malla(geo, m); me.userData.ns = 1; me.renderOrder = 7; me.frustumCulled = false;
  me.u = (t, p = 1) => { U.uT.value = t; U.uP.value = p; me.visible = p > .01; return me };
  return me;
};
// explosion({r: radio, n, semilla, restos: nº de pedazos}) → grupo con .u(e): e = segundos desde el estallido (e < 0 = nada). Usa e lento para cámara lenta.
const explosion = (o = {}) => {
  const R = o.r || 4, g = new THREE.Group(), sm = o.semilla || 5;
  const fu = emisor({ n: o.n || 300, tipo: 'fuego', rafaga: 1, esc: .35, vida: 2.6, vel: [R * .5, R * 2.4], abre: 3.2, freno: 2.2, tam: [R * .3, R * 1.0], col: [[2.8, .95, .16], [1.7, .22, .015], [.16, .015, .004]], alfa: .16, turb: R * .12, semilla: sm, gira: .6 });
  const nu = emisor({ n: 40, tipo: 'fuego', rafaga: 1, esc: .1, vida: 1.5, vel: [0, R * .7], abre: 3.2, freno: 3, tam: [R * .5, R * 1.2], col: [[3.4, 2.2, .9], [2.4, .8, .1], [.3, .05, .01]], alfa: .16, semilla: sm + 1 });
  const h2 = emisor({ n: 46, tipo: 'humo', rafaga: 1, esc: .5, vida: 5, vel: [R * .9, R * 2.2], abre: 3.2, freno: 1.9, tam: [R * .3, R * 1.1], col: ['#1a0e08', '#0e0b0a', '#080808'], luz: [.9, .16, .015], alfa: .85, turb: R * .2, semilla: sm + 7, gira: .3 }); h2.renderOrder = 8;
  const hu = emisor({ n: 220, tipo: 'humo', rafaga: 1, esc: .9, vida: 6, vel: [R * .4, R * 1.9], abre: 3.2, freno: 1.5, tam: [R * .5, R * 1.9], col: ['#2a1a12', '#15110f', '#0b0a0a'], luz: [1.5, .32, .04], alfa: .85, turb: R * .25, grav: [0, R * .05, 0], semilla: sm + 2, gira: .3 });
  const ch = emisor({ n: 300, tipo: 'chispa', rafaga: 1, esc: .25, vida: 3.2, vel: [R * 1.2, R * 5], abre: 3.2, freno: 1.1, grav: [0, -R * .9, 0], tam: [R * .04, R * .014], col: [[7, 4.5, 1.6], 0, [3, .6, .08]], estira: .5, semilla: sm + 3 });
  const est = emisor({ n: 26, tipo: 'humo', rafaga: 1, esc: 0, vida: 5, vel: [R * 1.6, R * 3.4], abre: 3.2, freno: .9, grav: [0, -R * .5, 0], tam: [R * .22, R * .5], col: ['#3a2a20', '#1c1715', '#0c0b0b'], luz: [3, 1, .2], alfa: .8, semilla: sm + 4 });
  const fl = malla(new THREE.SphereGeometry(R * .7, 24, 16), new THREE.MeshBasicMaterial({ color: hdr('#fff1d0', 10), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); fl.userData.ns = 1;
  const an = malla(new THREE.TorusGeometry(1, .012, 8, 96), new THREE.MeshBasicMaterial({ color: hdr('#ffd9a0', 3), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); an.userData.ns = 1; an.rotation.x = Math.PI / 2 - .25;
  const li = new THREE.PointLight('#ff9a3a', 0, R * 40, 1.6);
  // pedazos: paneles y trozos que giran
  const N = o.restos ?? 46, rr = azar(sm + 9), ps = [];
  const mp = [mat('#e9e6df', { metal: .4, rug: .35 }), mat('#2a2c31', { metal: .7, rug: .4 }), mat('#c9c5bc', { metal: .2, rug: .5 })];
  for (let i = 0; i < N; i++) {
    const w = (.05 + rr() * .16) * R, pz = malla(rr() < .5 ? new THREE.BoxGeometry(w, w * (.3 + rr()), w * .12) : new THREE.CylinderGeometry(w * .5, w * .5, w * (.6 + rr()), 10, 1, true, 0, 1.2 + rr() * 2), mp[i % 3]);
    pz.material.side = THREE.DoubleSide;
    const z = rr() * 2 - 1, a = rr() * 6.283, sq = Math.sqrt(1 - z * z);
    ps.push([pz, [sq * Math.cos(a), z * .8 + .2, sq * Math.sin(a)], R * (1.2 + rr() * 3.4), [rr() * 9 - 4.5, rr() * 9 - 4.5, rr() * 9 - 4.5], rr() * .2]);
    g.add(pz);
  }
  g.add(hu, est, fu, nu, h2, ch, an, li);
  g.u = e => {
    g.visible = e >= 0; if (e < 0) return g;
    fu.u(e, 0); nu.u(e, 0); h2.u(e, 0); hu.u(e, 0); ch.u(e, 0); est.u(e, 0);
    
    const ra = e * R * 5.5; an.visible = false; an.scale.setScalar(.01 + ra); an.material.color.copy(hdr('#ffd9a0', 1.4 * Math.max(0, 1 - e / 1.3)));
    li.intensity = R * R * 14 * Math.exp(-e * 1.4) * (.8 + .2 * Math.sin(e * 31));
    for (const [pz, d, v, w, de] of ps) { const a = Math.max(0, e - de), tt = (1 - Math.exp(-.7 * a)) / .7; pz.visible = e >= de;
      pz.position.set(d[0] * v * tt, d[1] * v * tt - R * .35 * a * a, d[2] * v * tt); pz.rotation.set(w[0] * a, w[1] * a, w[2] * a) }
    return g;
  };
  g.u(-1);
  return g;
};

// ---------- electrónica ----------
// placa de circuito: lienzo de pistas (color + emisivo). w × d en el plano XZ, cara arriba.
const pcb = (w, d, o = {}) => {
  const rr = azar(o.semilla || 3), base = o.color || '#0c2a26', pista = o.pista || '#38ffd0', S = 1024, SH = Math.round(S * d / w);
  const tra = (g, luzq) => {
    g.fillStyle = luzq ? '#000' : base; g.fillRect(0, 0, S, SH);
    const r2 = azar((o.semilla || 3) + 100);
    g.lineCap = 'round'; g.lineJoin = 'round';
    for (let i = 0; i < 90; i++) {
      let x = Math.round(r2() * 40) * S / 40, y = Math.round(r2() * 40) * SH / 40; const vivo = r2() < .32;
      g.strokeStyle = luzq ? (vivo ? pista : '#000') : (vivo ? '#2f8f7c' : '#1c5a50'); g.lineWidth = luzq ? 3 : 5; g.beginPath(); g.moveTo(x, y);
      for (let s = 0; s < 4; s++) { const L = (1 + Math.floor(r2() * 5)) * S / 40, dir = Math.floor(r2() * 4); if (dir === 0) x += L; else if (dir === 1) y += L; else if (dir === 2) { x += L * .7; y += L * .7 } else { x += L * .7; y -= L * .7 } g.lineTo(x, y) }
      g.stroke();
      g.fillStyle = luzq ? (vivo ? pista : '#000') : '#c8a85a'; g.beginPath(); g.arc(x, y, luzq ? 5 : 8, 0, 7); g.fill();
      if (!luzq) { g.fillStyle = base; g.beginPath(); g.arc(x, y, 3, 0, 7); g.fill() }
    }
  };
  const m = mat('#fff', { map: lienzo(S, SH, g => tra(g, 0)), emissiveMap: lienzo(S, SH, g => tra(g, 1)), emis: '#fff', ei: o.ei ?? 1.6, rug: .45, metal: .3 });
  const b = caja(w, .06, d, [mat('#081a18', { rug: .6 }), mat('#081a18', { rug: .6 }), m, mat('#081a18'), mat('#081a18'), mat('#081a18')]);
  b.userData.m = m;
  void rr;
  return b;
};
// chip con patas y etiqueta (cara arriba); devuelve grupo con userData.tapa (material de la tapa para encender)
const chip = (w, d, hh = .12, etiqueta = '', o = {}) => {
  const g = new THREE.Group(), cuerpo = caja(w, hh, d, mat(o.color || '#15171b', { rug: .35, metal: .2, capa: .4 }), 0, hh / 2 + .03, 0, .02);
  g.add(cuerpo);
  const np = Math.max(3, Math.round(w / .09)), pm = mat('#d8d2c0', { metal: 1, rug: .25 });
  const pg = new THREE.BoxGeometry(.035, .03, .1), im = new THREE.InstancedMesh(pg, pm, np * 2), M4 = new THREE.Matrix4();
  for (let i = 0; i < np; i++) { const x = -w / 2 + (i + .5) * w / np; M4.setPosition(x, .03, d / 2 + .03); im.setMatrixAt(i, M4); M4.setPosition(x, .03, -d / 2 - .03); im.setMatrixAt(np + i, M4) }
  g.add(im);
  if (etiqueta) { const t = texto(etiqueta, { f: 'mono', alto: Math.min(d * .32, w / (etiqueta.length * .68)), color: o.tinta || '#aeb6c2', i: o.i ?? .9 }); t.rotation.x = -Math.PI / 2; t.position.set(0, hh + .034, 0); g.add(t); g.userData.txt = t }
  g.userData.cuerpo = cuerpo;
  return g;
};
const led = (c, r = .04, i = 4) => { const m = bola(r, luzm(c, i)); m.userData.ns = 1; m.userData.c = c; m.enc = (on, ii = i, cc = c) => { m.material.color.copy(on ? hdr(cc, ii) : hdr('#1a1d22', 1)) }; return m };
// cable: tubo por puntos [[x, y, z], …]; .curva para mover pulsos con curva.getPointAt(u)
const cable = (pts, r = .03, m = null, seg = 80) => {
  const cu = new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(...p)), false, 'catmullrom', .35);
  const me = malla(new THREE.TubeGeometry(cu, seg, r, 10, false), m || mat('#16181d', { rug: .5, metal: .1 })); me.curva = cu; return me;
};
// disipador de aletas
const disipador = (w, d, hh, n = 8, m = null) => {
  m = m || mat('#7d8794', { metal: 1, rug: .3 });
  const g = new THREE.Group(); g.add(caja(w, hh * .2, d, m, 0, hh * .1, 0));
  for (let i = 0; i < n; i++) g.add(caja(w / n * .45, hh * .8, d, m, -w / 2 + (i + .5) * w / n, hh * .6, 0));
  return g;
};

// ---------- cohetes (Ariane 5: 10 u de alto; Ariane 4: más delgado). Origen en la base; +Y es arriba ----------
const fuselaje = (tono, letrero, o = {}) => lienzo(1024, 2048, (g, w, hh) => {
  g.fillStyle = tono; g.fillRect(0, 0, w, hh);
  const rr = azar(o.semilla || 2);
  for (let i = 0; i < 16; i++) { g.fillStyle = `rgba(0,0,0,${.02 + rr() * .04})`; g.fillRect(0, rr() * hh, w, 20 + rr() * 120) }
  g.strokeStyle = 'rgba(20,25,35,.35)'; g.lineWidth = 3;
  for (let y = 0; y < hh; y += hh / (o.anillos || 9)) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke() }
  for (let x = 0; x < w; x += w / 8) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, hh); g.stroke() }
  g.fillStyle = 'rgba(20,25,35,.5)'; for (let y = 0; y < hh; y += hh / (o.anillos || 9)) for (let x = 0; x < w; x += 22) g.fillRect(x, y + 6, 4, 4);
  for (const [y0, y1, c] of o.bandas || []) { g.fillStyle = c; g.fillRect(0, y0 * hh, w, (y1 - y0) * hh) }
  if (letrero) for (const cx of [w * .25, w * .75]) { g.save(); g.translate(cx, hh * (o.ly ?? .45)); g.rotate(-Math.PI / 2); g.fillStyle = o.tinta || '#12306b'; g.font = `400 ${o.lpx || 190}px Anton`; g.textAlign = 'center'; g.letterSpacing = '14px'; g.fillText(letrero, 0, 60); g.restore() }
});
const tobera = (r, hh, m) => { const t = torno([[r * .34, hh], [r * .42, hh * .8], [r * .7, hh * .4], [r, 0]], m, 36); t.material.side = THREE.DoubleSide; return t };
const ariane5 = (o = {}) => {
  const g = new THREE.Group(), nuevo = o.tono || '#f1efe9';
  const mc = mat('#fff', { map: fuselaje(nuevo, 'ARIANE 5', { bandas: [[.0, .035, '#20242c'], [.965, 1, '#20242c'], [.9, .915, '#c8102e']], ly: .52 }), metal: .35, rug: .32, capa: .8 });
  const mf = mat('#fff', { map: fuselaje('#f6f4ee', '', { bandas: [[.94, 1, '#20242c'], [.80, .83, '#12306b'], [.77, .785, '#c8102e']], anillos: 5 }), metal: .3, rug: .28, capa: 1 });
  const mb = mat('#fff', { map: fuselaje('#efede6', '501', { bandas: [[0, .05, '#20242c'], [.3, .315, '#20242c'], [.62, .635, '#20242c'], [.93, 1, '#20242c']], lpx: 150, tinta: '#20242c', ly: .47 }), metal: .3, rug: .34, capa: .6 });
  const mn = mat('#f3f1ea', { metal: .3, rug: .3, capa: .8 }), osc = mat('#23262d', { metal: .8, rug: .35 }), cobre = mat('#8a6a50', { metal: 1, rug: .3 });
  g.add(cil(.52, .52, 5.7, mc, 0, .6 + 2.85, 0, 56));
  g.add(cil(.54, .54, .16, osc, 0, 6.3, 0, 56));
  const fair = torno([[.54, 0], [.56, .5], [.56, 1.9], [.5, 2.5], [.36, 3.05], [.18, 3.42], [.0, 3.6]], mf, 56); fair.position.y = 6.38; g.add(fair);
  g.add(cil(.5, .44, .3, osc, 0, .48, 0, 40));
  // motor central (Vulcain) con cardán: se inclina con userData.motor.rotation
  const motor = grupo(0, .36, 0); const tb = tobera(.34, .62, cobre); tb.position.y = -.62; motor.add(tb, cil(.12, .14, .2, osc, 0, .0, 0, 20)); g.add(motor);
  const bo = [];
  for (const sx of [-1, 1]) {
    const b = grupo(sx * .88, 0, 0);
    b.add(cil(.31, .31, 5.5, mb, 0, .5 + 2.75, 0, 40));
    const nar = torno([[.31, 0], [.3, .25], [.2, .7], [.06, 1.0], [0, 1.05]], mn, 40); nar.position.y = 6.0; b.add(nar);
    b.add(cil(.33, .36, .5, osc, 0, .38, 0, 36));
    const tob = grupo(0, .16, 0); const t2 = tobera(.3, .5, osc); t2.position.y = -.5; tob.add(t2); b.add(tob);
    // amarres al cuerpo central
    for (const y of [1.4, 5.3]) { const br = caja(.3, .07, .12, osc, -sx * .42, y, 0); b.add(br) }
    b.userData.tob = tob; bo.push(b); g.add(b);
  }
  // tuberías y carenados laterales (detalle)
  g.add(cil(.03, .03, 5.4, osc, .2, 3.4, .5, 10), cil(.025, .025, 5.4, cobre, -.25, 3.4, -.48, 10), caja(.16, 1.2, .1, osc, 0, 2.2, .53, .03), caja(.12, .7, .08, osc, 0, 5.0, -.53, .03));
  g.userData = { motor, bo, tobs: [motor, bo[0].userData.tob, bo[1].userData.tob], alto: 10 };
  return g;
};
const ariane4 = () => {
  const g = new THREE.Group();
  const mc = mat('#fff', { map: fuselaje('#d9d5c6', 'ARIANE 4', { bandas: [[0, .03, '#2b2d33'], [.55, .565, '#2b2d33'], [.78, .8, '#7a1f1f']], lpx: 170, tinta: '#2b3550', ly: .32, semilla: 8 }), metal: .15, rug: .55 });
  const mf = mat('#cfcabb', { metal: .15, rug: .5 }), osc = mat('#2b2d33', { metal: .7, rug: .45 });
  g.add(cil(.34, .34, 6.6, mc, 0, .5 + 3.3, 0, 44));
  const fair = torno([[.34, 0], [.42, .3], [.42, 1.6], [.3, 2.3], [.12, 2.75], [0, 2.85]], mf, 44); fair.position.y = 7.1; g.add(fair);
  const tobs = [];
  for (let i = 0; i < 4; i++) {
    const a = i * Math.PI / 2 + Math.PI / 4, b = grupo(Math.cos(a) * .52, 0, Math.sin(a) * .52);
    b.add(cil(.17, .17, 2.9, mf, 0, .4 + 1.45, 0, 24)); const nar = torno([[.17, 0], [.12, .35], [0, .6]], mf, 24); nar.position.y = 3.3; b.add(nar);
    const t = tobera(.15, .32, osc); t.position.y = .08; b.add(t); g.add(b);
  }
  for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2, t = tobera(.13, .34, osc); t.position.set(Math.cos(a) * .17, .14, Math.sin(a) * .17); g.add(t) }
  g.add(cil(.36, .36, .12, osc, 0, 4.6, 0, 40));
  g.userData = { tobs, alto: 9.95 };
  return g;
};
// fuego de despegue del Ariane 5 (hijo del cohete): 3 plumas + fuego y humo de partículas. .u(t, potencia 0..1, t0 de encendido)
const fuego5 = (o = {}) => {
  const g = new THREE.Group(), L = o.largo || 5;
  const p0 = pluma(.3, L * .9, [1.2, 1.6, 3], [1, .5, .4]); p0.position.y = -.2;
  const ps = [-1, 1].map(sx => { const p = pluma(.3, L * 1.25, [3.4, 2.6, 1.6], [2.2, .7, .08]); p.position.set(sx * .88, -.3, 0); return p });
  const fs = [-1, 1].map((sx, i) => { const f = emisor({ n: 150, tipo: 'fuego', vida: .7, vel: [L * 1.6, L * 2.6], dir: [0, -1, 0], abre: .13, tam: [.5, 1.5], col: [[3, 1.9, .8], [2, .5, .05], [.2, .03, .008]], alfa: .2, semilla: 30 + i }); f.position.set(sx * .88, -.4, 0); return f });
  const hu = emisor({ n: o.humo ?? 260, tipo: 'humo', vida: 2.6, vel: [L * 1.1, L * 2.2], dir: [0, -1, 0], abre: .2, freno: .5, tam: [.9, 4.2], caja: [1.8, 0, .4], col: ['#6b5a4c', '#3b3632', '#1c1b1c'], luz: [1.1, .3, .04], alfa: .8, turb: .9, semilla: 40, gira: .5 });
  hu.position.y = -L * .9;
  const li = new THREE.PointLight('#ff9340', 0, 60, 1.5); li.position.y = -1.5;
  g.add(hu, ...fs, p0, ...ps, li);
  g.u = (t, p = 1, t0 = -1e9) => { p0.u(t, p); ps.forEach(x => x.u(t, p)); fs.forEach(f => { f.u(t, t0); f.visible = p > .02; f.U.uAlfa.value = .2 * p }); hu.u(t, t0); hu.visible = p > .02; li.intensity = 40 * p * (.85 + .15 * Math.sin(t * 47)); return g };
  return g;
};

// ---------- planos ----------
const PLANOS = [];
// plano(id, a, b, opciones, (g, K) => (t, d, u) => {…})   a/b = segundos del video final; d = t − a; u = d / (b − a)
// opciones: cielo: [cenit, horizonte, suelo], estrellas: 0..1, resplandor: ['#color', [x, y, z]], niebla: ['#color', densidad], bloom: [fuerza, radio, umbral], entorno: 0..1, exp: exposición
const plano = (id, a, b, opts, haz_) => PLANOS.push({ id, a, b, opts: opts || {}, haz: haz_ });

// estado por cuadro que el plano puede tocar (se reinicia antes de cada update)
const P0 = { foco: 0, ap: 0, ca: .001, vin: .55, flash: 0, grano: .055, sat: 1.08, sacude: 0, mano: 1, tinte: [1, 1, 1], exp: 1, bloom: null };
const P = { ...P0 };
const CAM = { p: new THREE.Vector3(0, 2, 10), l: new THREE.Vector3(), fov: 40, roll: 0 };
// camara([x, y, z], [mx, my, mz], fov, giro) — llamar en cada cuadro desde el update del plano
const camara = (p, l, fov = 40, roll = 0) => { CAM.p.set(...p); CAM.l.set(...l); CAM.fov = fov; CAM.roll = roll };
// órbita: centro c, radio r, azimut az (grados), elevación el (grados)
const orbita = (c, r, az, elv, fov = 40, roll = 0, sube = 0) => { const a = az * Math.PI / 180, e = elv * Math.PI / 180; camara([c[0] + Math.cos(e) * Math.sin(a) * r, c[1] + Math.sin(e) * r, c[2] + Math.cos(e) * Math.cos(a) * r], [c[0], c[1] + sube, c[2]], fov, roll) };
// dolly-zoom: mantiene el tamaño del sujeto (ancho visible w a la distancia) mientras cambia el fov
const dollyZoom = (c, dir, w, fov, roll = 0) => { const d = w / (2 * Math.tan(fov * Math.PI / 360) * AS), n = new THREE.Vector3(...dir).normalize(); camara([c[0] + n.x * d, c[1] + n.y * d, c[2] + n.z * d], c, fov, roll) };

// ---------- posproceso ----------
const DT = new THREE.DepthTexture(W, H); DT.type = THREE.UnsignedIntType;
const RT0 = new THREE.WebGLRenderTarget(W, H, { samples: 4, type: THREE.HalfFloatType, depthTexture: DT });
const RT1 = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, depthBuffer: false });
const VS = 'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}';
const DOF = new FullScreenQuad(new THREE.ShaderMaterial({
  uniforms: { tD: { value: RT0.texture }, tZ: { value: DT }, uF: { value: 10 }, uA: { value: 0 }, uN: { value: cam.near }, uFa: { value: cam.far } }, vertexShader: VS, depthTest: false, depthWrite: false, toneMapped: false,
  fragmentShader: `uniform sampler2D tD,tZ;uniform float uF,uA,uN,uFa;varying vec2 vUv;
  float lin(float d){float z=d*2.-1.;return 2.*uN*uFa/(uFa+uN-z*(uFa-uN));}
  float coc(float z){return clamp(abs(z-uF)/max(z,.001)*uA,0.,1.)*22.;}
  void main(){vec3 c=texture2D(tD,vUv).rgb;if(uA<=0.){gl_FragColor=vec4(c,1.);return;}
   float z0=lin(texture2D(tZ,vUv).x),s0=coc(z0);float tot=1.,rad=.9,ang=0.;vec2 px=vec2(1./1080.,1./1920.);
   for(int i=0;i<56;i++){ang+=2.39996323;vec2 uv=vUv+vec2(cos(ang),sin(ang))*px*rad;
    vec3 sc=texture2D(tD,uv).rgb;float sz=lin(texture2D(tZ,uv).x),ss=coc(sz);if(sz>z0)ss=clamp(ss,0.,s0*2.);
    float m=smoothstep(rad-.5,rad+.5,ss);c+=mix(c/tot,sc,m);tot+=1.;rad+=.9/rad*.62+.18;if(rad>22.)break;}
   gl_FragColor=vec4(c/tot,1.);}`,
}));
const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), .4, .5, 1);
const FIN = new FullScreenQuad(new THREE.ShaderMaterial({
  uniforms: { tD: { value: RT1.texture }, uT: { value: 0 }, uCA: { value: 0 }, uVin: { value: .5 }, uFl: { value: 0 }, uGr: { value: .05 }, uSat: { value: 1 }, uTi: { value: new THREE.Vector3(1, 1, 1) } }, vertexShader: VS, depthTest: false, depthWrite: false,
  fragmentShader: `uniform sampler2D tD;uniform float uT,uCA,uVin,uFl,uGr,uSat;uniform vec3 uTi;varying vec2 vUv;
  float hs(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
  void main(){vec2 c=vUv-.5;vec2 q=c*vec2(.5625,1.);float r2=dot(q,q)*4.;vec2 off=c*uCA*(.5+r2*2.);
   vec3 col=vec3(texture2D(tD,vUv+off).r,texture2D(tD,vUv).g,texture2D(tD,vUv-off).b);
   col*=1.-uVin*smoothstep(.25,1.25,r2);
   float l=dot(col,vec3(.2126,.7152,.0722));col=mix(vec3(l),col,uSat);
   col*=mix(vec3(.9,1.,1.12),vec3(1.07,1.,.92),smoothstep(0.,.7,l));
   col=col*uTi+uFl*vec3(1.,.92,.78);
   gl_FragColor=vec4(max(col,0.),1.);
   #include <tonemapping_fragment>
   #include <colorspace_fragment>
   float g=hs(gl_FragCoord.xy+fract(uT*7.13)*vec2(311.,197.))-.5;
   gl_FragColor.rgb+=g*uGr*(1.-.55*dot(gl_FragColor.rgb,vec3(.333)));}`,
}));

const K = {
  THREE, scene, cam, W, H, cl, k, eo, ei, eio, eb, mix, h, azar, kf, ruido, col, hdr, mat, luzm, malla, caja, cil, bola, torno, grupo, lienzo, texto, pantalla,
  luces, foco, haz, emisor, pluma, explosion, pcb, chip, led, cable, disipador, fuselaje, tobera, ariane5, ariane4, fuego5, plano, camara, orbita, dollyZoom, P, RoundedBoxGeometry,
};

await (async (K, THREE, T) => { __MUNDO__ })(K, THREE, CFG.T || {});

// solo se construyen los planos que tocan el tramo de la página
const MIOS = PLANOS.filter(p => p.b > CFG.S0 + 1e-3 && p.a < CFG.S1 - 1e-3).sort((x, y) => x.a - y.a);
if (!MIOS.length) throw new Error('la página no tiene planos en su tramo');
for (const p of MIOS) {
  p.g = new THREE.Group(); p.g.visible = false; scene.add(p.g);
  p.u = p.haz(p.g, K);
  p.g.traverse(o => { if (o.isMesh && !o.userData.ns && !o.isInstancedMesh) { o.castShadow = true; o.receiveShadow = true } else if (o.isInstancedMesh && !o.userData.ns) { o.castShadow = true; o.receiveShadow = true } });
}
const V3 = new THREE.Vector3(), Q1 = new THREE.Quaternion(), E1 = new THREE.Euler();
let actual = null;
window.__plano = () => actual && actual.id;
window.__cine = { scene, cam, ren, P, P0, bloom, MIOS, K };   // para depurar desde la consola
window.__proy = p => { V3.set(p[0], p[1], p[2]).project(cam); return [(V3.x + 1) / 2 * W, (1 - V3.y) / 2 * H] };
window.__u3 = t => {
  if (window.__perdido || ren.getContext().isContextLost()) throw new Error('contexto WebGL perdido');
  let p = MIOS[0]; for (const q of MIOS) if (t >= q.a - 1e-6) p = q;
  if (p !== actual) { for (const q of MIOS) q.g.visible = q === p; actual = p;
    const o = p.opts, cu = cielo.material.uniforms, ci = o.cielo || ['#02040a', '#0a1420', '#020305'];
    cu.uA.value.set(ci[0]); cu.uB.value.set(ci[1]); cu.uC.value.set(ci[2]); cu.uE.value = o.estrellas || 0;
    if (o.resplandor) { cu.uG.value.set(o.resplandor[0]); cu.uGd.value.set(...o.resplandor[1]) } else cu.uG.value.set('#000');
    scene.fog = o.niebla ? new THREE.FogExp2(o.niebla[0], o.niebla[1]) : null;
    scene.environmentIntensity = o.entorno ?? .7;
    const b = o.bloom || [.4, .5, 1]; bloom.strength = b[0]; bloom.radius = b[1]; bloom.threshold = b[2]; p.bl = b[0];
  }
  Object.assign(P, P0); P.tinte = [1, 1, 1];
  p.u(t, t - p.a, (t - p.a) / (p.b - p.a));
  // cámara: en mano (ruido suave) + sacudida (ruido por cuadro)
  cam.position.copy(CAM.p); cam.up.set(0, 1, 0); cam.lookAt(CAM.l);
  const fr = Math.round(t * 30), m = .0035 * P.mano, s = P.sacude;
  E1.set(m * ruido(t * 1.3, 1) + s * (h(fr * 1.7) - .5) * .05, m * ruido(t * 1.1, 2) + s * (h(fr * 2.3 + 5) - .5) * .05, CAM.roll + m * .6 * ruido(t * .9, 3) + s * (h(fr * 3.1 + 9) - .5) * .04);
  cam.quaternion.multiply(Q1.setFromEuler(E1));
  cam.fov = CAM.fov; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
  cielo.position.copy(cam.position);
  ren.toneMappingExposure = P.exp * (p.opts.exp ?? 1);
  bloom.strength = P.bloom ?? p.bl;
  ren.setRenderTarget(RT0); ren.clear(); ren.render(scene, cam);
  const du = DOF.material.uniforms; du.uF.value = P.foco; du.uA.value = P.foco > 0 ? P.ap : 0;
  ren.setRenderTarget(RT1); DOF.render(ren);
  bloom.render(ren, null, RT1, 0, false);
  const fu = FIN.material.uniforms; fu.uT.value = t; fu.uCA.value = P.ca + P.sacude * .004; fu.uVin.value = P.vin; fu.uFl.value = P.flash; fu.uGr.value = P.grano; fu.uSat.value = P.sat; fu.uTi.value.set(...P.tinte);
  ren.setRenderTarget(null); FIN.render(ren);
};

// ---------- capa de rótulos (DOM): entran con golpe / barrido / tecleo y salen por corte; nada se desvanece ----------
const S0 = CFG.S0;
const ROT = [...document.querySelectorAll('.r')].map(e => ({ e, a: +e.dataset.a, b: +e.dataset.b, fx: e.dataset.fx || 'golpe', d: +(e.dataset.d || .16), tx: e.dataset.fx === 'tecla' ? e.textContent : null }));
const NUM = [...document.querySelectorAll('[data-n]')].map(e => [e, JSON.parse(e.dataset.n), e.dataset.f || '', e.dataset.pre || '', e.dataset.suf || '']);
const fmt = (v, f) => f === 't' ? `${String(Math.floor(v / 60)).padStart(2, '0')}:${String(Math.floor(v % 60)).padStart(2, '0')}.${String(Math.floor(v * 100 % 100)).padStart(2, '0')}` : f === 'e' ? Math.round(v).toLocaleString('es-MX').replace(/,/g, ' ') : f === '1' ? v.toFixed(1) : String(Math.round(v));
const capas = t => {
  for (const [e, K_, f, pre, suf] of NUM) e.textContent = pre + fmt(kf(t, K_.map(q => [q[0], q[1], q[2] === 'l' ? (x => x) : q[2] === 'o' ? eo : eio])), f) + suf;
  for (const r of ROT) {
    const e = r.e; if (t < r.a - 1e-6 || t >= r.b - 1e-6) { e.style.visibility = 'hidden'; continue } e.style.visibility = 'visible';
    const p = k(t, r.a, r.d);
    if (r.fx === 'golpe') { const s = 1 + (1 - eo(p)) * .5; e.style.transform = `${e.dataset.tr || ''} scale(${s.toFixed(4)}) rotate(${((1 - eo(p)) * -3).toFixed(2)}deg)` }
    else if (r.fx === 'barre') e.style.clipPath = `inset(-30px ${(100 - 100 * eo(p)).toFixed(2)}% -30px -30px)`;
    else if (r.fx === 'sube') { e.style.clipPath = `inset(-30px -30px ${(100 - 100 * eo(p)).toFixed(2)}% -30px)`; e.style.transform = `${e.dataset.tr || ''} translateY(${((1 - eo(p)) * -46).toFixed(1)}px)` }
    else if (r.fx === 'tecla') { const n = Math.floor((t - r.a) * (+e.dataset.cps || 28)); const s = r.tx.slice(0, n); if (e.textContent !== s) e.textContent = s }
    if (e.dataset.bk) { const [per, hasta] = e.dataset.bk.split(',').map(Number); e.style.visibility = (t - r.a > hasta || Math.floor((t - r.a) / per) % 2 === 0) ? 'visible' : 'hidden' }
  }
};
window.__seek = s => { const t = S0 + s; window.__T = t; window.__u3(t); capas(t) };
window.__seek(0);
window.__c3ok();
