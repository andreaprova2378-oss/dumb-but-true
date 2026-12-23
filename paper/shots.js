// Shot helpers copied from HOW Rick films (miglioramento/04): over the shoulder, foreground always filled, bored face by default.
import { THREE, actor, prep, mixc, hh, lerp, paper, tex } from "./engine.js";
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
/** moving water with a drawn foam net. w = water(group, [x0, x1, z0, z1], y, amp, tile); call w(t) in run() */
const netT = () => tex("net", 1024, 1024, (g) => { g.fillStyle = "#2a86c8"; g.fillRect(0, 0, 1024, 1024); const pt = [...Array(46)].map((_, k) => [1024 * hh(k, 1), 1024 * hh(k, 2)]), im = g.getImageData(0, 0, 1024, 1024), d = im.data;
  for (let y = 0; y < 1024; y += 2) for (let x = 0; x < 1024; x += 2) { let a = 9e9, b = 9e9; for (const [u, v] of pt) { let dx = Math.abs(x - u + 40 * Math.sin(y / 70)), dy = Math.abs(y - v + 30 * Math.sin(x / 60)); dx = Math.min(dx, Math.abs(1024 - dx)); dy = Math.min(dy, Math.abs(1024 - dy)) * 1.9; const q = Math.hypot(dx, dy); if (q < a) { b = a; a = q; } else if (q < b) b = q; } const e = b - a, c = e < 9 ? [205, 240, 250] : e < 26 ? [84, 178, 226] : a < 60 ? [30, 116, 186] : [42, 138, 204]; for (const [i, j] of [[0, 0], [1, 0], [0, 1], [1, 1]]) { const o = 4 * ((y + j) * 1024 + x + i); d[o] = c[0]; d[o + 1] = c[1]; d[o + 2] = c[2]; } } g.putImageData(im, 0, 0); }, true);
export const water = (group, [x0, x1, z0, z1], y = 0, amp = 1, tile = 7) => {
  const map = netT(), nx = Math.min(150, Math.ceil((x1 - x0) / 0.5)), nz = Math.min(150, Math.ceil((z1 - z0) / 0.5)); map.wrapS = map.wrapT = THREE.RepeatWrapping;
  const g = prep(new THREE.PlaneGeometry(x1 - x0, z1 - z0, nx, nz).rotateX(-Math.PI / 2).translate((x0 + x1) / 2, y, (z0 + z1) / 2)), u = g.attributes.uv, p = g.attributes.position; for (let i = 0; i < u.count; i++) u.setXY(i, p.getX(i) / tile, p.getZ(i) / tile);
  const base = p.array.slice(), m = new THREE.Mesh(g, paper({ map })); m.receiveShadow = true; m.frustumCulled = false; group.add(m);
  return (t) => { for (let i = 0; i < p.count; i++) { const x = base[i * 3], z = base[i * 3 + 2]; p.array[i * 3 + 1] = base[i * 3 + 1] + amp * (0.13 * Math.sin(x * 0.9 + t * 1.9) + 0.1 * Math.sin(z * 1.1 - t * 1.5 + x * 0.4) + 0.05 * Math.sin(x * 2.3 - t * 3)); } p.needsUpdate = true; g.computeVertexNormals(); map.offset.set(-t * 0.05, t * 0.012); };
};
