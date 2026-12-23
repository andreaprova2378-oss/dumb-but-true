// Eruption of paper sheets: a pile that grows in a third of a second and a cloud that rains down. Position is a formula of t (no state), one draw call.
import { THREE, hh, clamp, smooth } from "./engine.js"; import { scene } from "./kit.js";
/** cols = sheet colours; then b.at(t, t0, [x, y, z], { r: pile radius, h: pile height, up: speed }) in run, b.off() in reset */
export const burst = (n, cols, w = 0.3, h = 0.16) => {
  const m = new THREE.InstancedMesh(new THREE.PlaneGeometry(w, h), new THREE.MeshLambertMaterial({ side: THREE.DoubleSide }), n), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), P = new THREE.Vector3(), O = new THREE.Vector3(1, 1, 1), C = new THREE.Color();
  for (let i = 0; i < n; i++) m.setColorAt(i, C.set(cols[i % cols.length]).multiplyScalar(0.82 + 0.3 * hh(i, 9))); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.visible = false; scene.add(m);
  return { mesh: m, off: () => (m.visible = false), at: (t, t0, [x, y, z], { r = 1.8, h: H = 1.5, up = 6, floor: fl = 0, grow = 0.35 } = {}) => {
    const u = t - t0; m.visible = u > 0; if (u <= 0) return; const g = smooth(clamp(u / grow)) * (1 + 0.12 * Math.exp(-6 * u) * Math.sin(14 * u)), pile = Math.floor(n * 0.6);
    for (let i = 0; i < n; i++) { const a = hh(i, 1) * 6.2832, d = Math.sqrt(hh(i, 2));
      if (i < pile) { const R = d * r * g; P.set(x + R * Math.cos(a), y + H * g * Math.pow(1 - d, 0.8) * (0.86 + 0.14 * hh(i, 3)) + 0.02, z + R * Math.sin(a)); E.set(-1.57 + (hh(i, 4) - 0.5) * 0.9 + d * 0.5 * Math.sin(a), 0, a + hh(i, 5) * 3); }
      else { const s = 0.25 * hh(i, 6), q = Math.max(0, u - s), v = up * (0.6 + 0.7 * hh(i, 3)), T = 0.45, rise = v * T * (1 - Math.exp(-q / T)), Y = y + rise - 0.55 * q * q * (0.6 + hh(i, 7)), sp = (0.5 + 2.6 * d) * (1 - Math.exp(-q * 1.6)); P.set(x + sp * Math.cos(a) + 0.25 * Math.sin(q * 3 + i), Math.max(fl + 0.03, Y), z + sp * Math.sin(a)); const l = Y <= fl + 0.03; E.set(l ? -1.57 : q * (3 + 5 * hh(i, 4)) + i, l ? 0 : q * 3 * (hh(i, 5) - 0.5), i); }
      M.compose(P, Q.setFromEuler(E), O); m.setMatrixAt(i, M); }
    m.instanceMatrix.needsUpdate = true; } };
};
