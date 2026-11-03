"""Mac Studio en 3D (three.js) para las escenas de Recorte 3D: aluminio con reflejos reales, medidas de Apple
(19.7 × 19.7 × 9.5 cm, esquinas redondeadas), frente con 2 puertos Thunderbolt 5 + ranura SDXC + LED, rejilla de
ventilación y puertos atrás, pie circular abajo y manzana en la tapa.
Uso dentro de js3d (recorte.page): MAC_JS define `macstudio(wpx)` → THREE.Group (frente hacia +z, ancho wpx).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ellog_gloss as G

APPLE = G.svgpath('apple')

MAC_JS = r"""
const {RoomEnvironment}=await import('three/addons/environments/RoomEnvironment.js');
const _pm=new THREE.PMREMGenerator(ren);const ENV=_pm.fromScene(new RoomEnvironment(),.04).texture;
const _alu=()=>new THREE.MeshStandardMaterial({color:'#dcdde0',metalness:1,roughness:.3,envMap:ENV,envMapIntensity:1.15});
const _neg=new THREE.MeshStandardMaterial({color:'#111214',metalness:.2,roughness:.6,envMap:ENV,envMapIntensity:.4});
const _rr=(w,h,r)=>{const s=new THREE.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.quadraticCurveTo(x+w,y,x+w,y+r);s.lineTo(x+w,y+h-r);
 s.quadraticCurveTo(x+w,y+h,x+w-r,y+h);s.lineTo(x+r,y+h);s.quadraticCurveTo(x,y+h,x,y+h-r);s.lineTo(x,y+r);s.quadraticCurveTo(x,y,x+r,y);return s};
// ranura (puerto) hundida: rectángulo redondeado oscuro sobre una cara
const _slot=(w,h)=>{const g=new THREE.ShapeGeometry(_rr(w,h,Math.min(w,h)*.48),8);return new THREE.Mesh(g,_neg)};
const macstudio=(wpx)=>{const G=new THREE.Group(),k=P.u(wpx)/197;   // 1 mm = k unidades
 const B=new THREE.Group();B.scale.setScalar(k);G.add(B);
 // cuerpo: cuadrado de 197 mm con esquinas de ~30 mm, 91 mm de alto, cantos superiores suavizados
 const sh=_rr(197-6,197-6,30);
 const body=new THREE.Mesh(new THREE.ExtrudeGeometry(sh,{depth:91-6,bevelEnabled:true,bevelThickness:3,bevelSize:3,bevelSegments:6,curveSegments:40}),_alu());
 body.geometry.rotateX(-Math.PI/2);body.position.y=-91/2+3+2;B.add(body);
 // pie circular (hace que «flote» 4 mm) — gris oscuro
 const pie=new THREE.Mesh(new THREE.CylinderGeometry(84,84,4,64),new THREE.MeshStandardMaterial({color:'#7d7f84',metalness:1,roughness:.45,envMap:ENV}));
 pie.position.y=-95/2+2;B.add(pie);
 // manzana en la tapa (espejo)
 const sv=P.recorte(SVG_APPLE,10,'#000',1);sv.geometry.computeBoundingBox();
 const apm=new THREE.Mesh(sv.geometry.clone(),new THREE.MeshStandardMaterial({color:'#e9eaee',metalness:1,roughness:.08,envMap:ENV,envMapIntensity:1.4}));
 apm.geometry.center();const bb=new THREE.Box3().setFromObject(apm);const s=34/(bb.max.x-bb.min.x);apm.scale.set(s,s,.05);apm.rotation.x=Math.PI/2;apm.position.y=47.8;B.add(apm);
 // frente (+z): 2 Thunderbolt 5 a la izquierda, ranura SDXC a la derecha, LED blanco abajo a la izquierda
 const zf=197/2+.25,yp=-14;
 for(const x of[-58,-40]){const p=_slot(8.6,3.2);p.position.set(x,yp,zf);B.add(p)}
 const sd=_slot(25,2.4);sd.position.set(52,yp,zf);B.add(sd);
 const led=new THREE.Mesh(new THREE.CircleGeometry(1.1,16),new THREE.MeshStandardMaterial({color:'#ffffff',emissive:'#ffffff',emissiveIntensity:1.6}));
 led.position.set(-78,-37,zf);B.add(led);G.userData.led=led;
 // atrás (−z): rejilla de ventilación (agujeros en la mitad de arriba) + fila de puertos
 const zb=-197/2-.25,hole=new THREE.CircleGeometry(1.25,10),cols=56,rows=14,inst=new THREE.InstancedMesh(hole,_neg,cols*rows),m=new THREE.Matrix4(),q=new THREE.Quaternion().setFromEuler(new THREE.Euler(0,Math.PI,0));
 let n=0;for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){const x=-82.5+c*3+(r%2)*1.5,y=36-r*2.6;m.compose(new THREE.Vector3(x,y,zb),q,new THREE.Vector3(1,1,1));inst.setMatrixAt(n++,m)}
 B.add(inst);
 const PT=[[-80,3.6,3.6,1],[-64,8.6,3.2],[-52,8.6,3.2],[-40,8.6,3.2],[-28,8.6,3.2],[-10,15,12],[10,12.5,5.4],[26,12.5,5.4],[44,15,5.6],[60,3.6,3.6,1],[78,9,9,1]];
 for(const [x,w,h,round] of PT){const p=round?new THREE.Mesh(new THREE.CircleGeometry(w/2,20),_neg):_slot(w,h);p.position.set(-x,-14,zb);p.rotation.y=Math.PI;B.add(p)}
 return P.sombra(G)};
"""
MAC_JS = 'const SVG_APPLE=' + json.dumps(APPLE) + ';\n' + MAC_JS
