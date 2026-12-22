// Shot helpers copied from HOW Rick films (miglioramento/04): over the shoulder, foreground always filled, bored face by default.
import { THREE, actor, prep, mixc, hh, lerp, paper } from "./engine.js";
/** default face: half-closed eyes, small mouth. Keep "wide" for one or two moments per film */
export const dead = (o = {}) => ({ eyes: "half", mouth: "flat", ...o });
/** who, seen from behind, fills one side of the frame. side -1 left, 1 right; dist = metres from the lens */
export const overShoulder = (S, who, side = -1, dist = 1.15, size = 1.9) => {
  const c = S.cam, f = new THREE.Vector3(), r = new THREE.Vector3(); c.getWorldDirection(f); r.crossVectors(f, c.up).normalize();
  const half = Math.tan((c.fov * Math.PI) / 360) * dist * c.aspect, p = c.position.clone().addScaledVector(f, dist).addScaledVector(r, side * half * 0.95);
  return actor(S, who, [p.x, c.position.y + f.y * dist - size * 0.82, p.z], { back: true }, { size, ground: -99 });
};
/** rolling ground: height function f(x, z), drawn texture tiled every `tile` metres */
export const land = (group, f, map, [x0, x1, z0, z1], tile = 6, step = 1, col) => {
  const g = new THREE.PlaneGeometry(x1 - x0, z1 - z0, Math.round((x1 - x0) / step), Math.round((z1 - z0) / step)).rotateX(-Math.PI / 2).translate((x0 + x1) / 2, 0, (z0 + z1) / 2), p = g.attributes.position, u = g.attributes.uv;
  for (let i = 0; i < p.count; i++) { p.setY(i, f(p.getX(i), p.getZ(i))); u.setXY(i, p.getX(i) / tile, p.getZ(i) / tile); }
  g.computeVertexNormals(); const q = prep(g.toNonIndexed(), col); q.attributes.fdim.array.fill(0); map.wrapS = map.wrapT = THREE.RepeatWrapping; const m = new THREE.Mesh(q, paper({ map })); m.receiveShadow = true; m.frustumCulled = false; group.add(m); return m;
};
/** real grass blades (one mesh): n blades in the rectangle, following f(x, z) */
export const blades = (group, f, n, [x0, x1, z0, z1], h = 0.28, cols = ["#2f8a3e", "#58b04a", "#8fd05a"], seed = 1) => {
  const P = [], C = []; for (let k = 0; k < n; k++) {
    const x = lerp(x0, x1, hh(k, seed)), z = lerp(z0, z1, hh(k, seed + 1)), y = f(x, z), a = hh(k, 3) * 6.28, q = h * (0.5 + hh(k, 4)), w = q * 0.09, dx = Math.cos(a) * w, dz = Math.sin(a) * w, bx = (hh(k, 5) - 0.5) * q * 0.9, c = new THREE.Color(cols[Math.floor(hh(k, 6) * cols.length)]), d = new THREE.Color(mixc(cols[0], "#1a3040", 0.35));
    P.push(x - dx, y, z - dz, x + dx, y, z + dz, x + bx, y + q, z); C.push(d.r, d.g, d.b, d.r, d.g, d.b, c.r, c.g, c.b);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(C, 3)); g.setAttribute("normal", new THREE.Float32BufferAttribute(P.map((_, i) => (i % 3 === 1 ? 1 : 0)), 3));
  const m = new THREE.Mesh(g, new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide })); m.receiveShadow = true; m.frustumCulled = false; group.add(m); return m;
};
