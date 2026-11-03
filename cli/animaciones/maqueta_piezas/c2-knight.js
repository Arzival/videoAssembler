// Piezas 3D del capítulo c2-knight (Knight Capital). Corren dentro del mundo con M y THREE a la mano.
// El diorama es el de Archivo #01 (ejemplos/archivo01-maqueta.py); aquí solo va lo nuevo del formato largo.

// sirena de alerta: domo rojo que gira con dos haces de luz (lección «que una alerta suene como alerta»).
// set(t, on): apagada = domo oscuro y sin haces; prendida = destella y los haces barren el cuarto.
const sirenaK = (x, y, z) => {
  const { caja, cil, grupo, brillo } = M;
  const g = grupo(x, y, z, caja(.7, .14, .5, '#5a5f68'));
  const domo = new M.THREE.Mesh(new M.THREE.CylinderGeometry(.26, .3, .46, 16).translate(0, .23, 0), brillo('#3a1512', .05));
  domo.position.y = .14; g.add(domo);
  g.add(cil(.31, .08, '#3b3f45', 0, .6, 0, 16));
  M.scene.add(M.sombra(g));
  const haz = new M.THREE.Group(); haz.position.y = .37; g.add(haz);
  const hm = new M.THREE.MeshBasicMaterial({ color: '#ff3b2b', transparent: true, opacity: 0, depthWrite: false, side: M.THREE.DoubleSide });
  for (const s of [1, -1]) haz.add(new M.THREE.Mesh(new M.THREE.ConeGeometry(.9, 3.2, 16, 1, true).rotateZ(s * Math.PI / 2).translate(s * 1.6, 0, 0), hm));
  const luzS = new M.THREE.PointLight('#ff3b2b', 0, 9, 1.4); luzS.position.y = .4; g.add(luzS);
  return {
    g, set: (t, on) => {
      const p = .5 + .5 * Math.sin(t * 18);
      domo.material.emissive.set(on ? '#ff3b2b' : '#3a1512');
      domo.material.emissiveIntensity = on ? 1.2 + 1.4 * p : .05;
      hm.opacity = on ? .24 : 0; haz.visible = on; haz.rotation.y = t * 7;
      luzS.intensity = on ? 8 + 6 * p : 0;
    },
  };
};
