// Shaped light for rooms: an invisible wall with a window (and blinds) between the sun and the set. The room stays dark, the sun comes in as a patch of bars, like Rick's offices.
import { THREE } from "./engine.js"; import { scene } from "./kit.js";
const m = new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false }), pool = new Map();
/** call in run: gobo(S, [centre], w, h, { slats, tilt, cross }) lets the light through a w x h window aimed at the centre; needs env.dir. gobo.off() in reset */
export const gobo = (S, c, w, h, { slats = 7, gap = 0.5, cross = false, roll = 0 } = {}) => { const k = [w, h, slats, gap, cross].join(); let g = pool.get(k);
  if (!g) { g = new THREE.Group(); const b = (x, y, a, d) => { const q = new THREE.Mesh(new THREE.BoxGeometry(a, d, 0.02), m); q.position.set(x, y, 0); q.castShadow = true; q.frustumCulled = false; g.add(q); }; const B = 14; b(0, h / 2 + B / 2, 2 * B, B); b(0, -h / 2 - B / 2, 2 * B, B); b(-w / 2 - B / 2, 0, B, h); b(w / 2 + B / 2, 0, B, h); for (let i = 0; i < slats; i++) b(0, -h / 2 + (i + 0.5) * h / slats, w, h / slats * gap); if (cross) { b(0, 0, 0.09, h); b(0, 0, w, 0.09); } scene.add(g); pool.set(k, g); }
  g.visible = true; const d = S.lit.sun.value; g.position.set(c[0] + d.x * 9, c[1] + d.y * 9, c[2] + d.z * 9); g.lookAt(c[0] + d.x * 20, c[1] + d.y * 20, c[2] + d.z * 20); g.rotateZ(roll); g.updateMatrixWorld(); };
gobo.off = () => pool.forEach((g) => (g.visible = false));
