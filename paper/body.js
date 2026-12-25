// Big body actions (25/12): hands that really hold a thing of the 3D set, poses that melt into each other, a few ready actions. Sheet: videos/zz_body.js
import { THREE, V, actor, lerp, clamp, smooth } from "./engine.js"; import { limb } from "./cars.js";
const { sin, cos, PI, abs, max, min } = Math, UP = 0.79, U = new THREE.Vector3(0, 1, 0);
/** world point of (bx, by) of the drawing (700 x 1000, soles 965) for an actor of size `size` at pos */
export const bodyAt = (S, pos, pose, o, bx, by) => { const size = o.size ?? 2, c = S.cam.position, n = new THREE.Vector3(c.x - pos[0], 0, c.z - pos[2]).normalize(), r = new THREE.Vector3(n.z, 0, -n.x), a = (pose.lean ?? 0) + (pose.bow ?? 0), x = bx - 350, y = by - 760, X = x * cos(a) - y * sin(a), Y = x * sin(a) + y * cos(a);
  let u = X * UP / 1000 * size, v = (1000 - (122 + (638 + Y) * UP + (pose.squat ?? 0) * 150)) / 1000 * size; const q = o.rot ?? 0; [u, v] = [u * cos(q) - v * sin(q), u * sin(q) + v * cos(q)]; return new THREE.Vector3(pos[0], pos[1] - size * 0.035 + v, pos[2]).addScaledVector(r, u).addScaledVector(n, 0.03); };
/** actor whose hands are nailed to world points: to = { L: [x, y, z], R: [x, y, z] }, L = screen left. A missing hand hangs as armL / foreL say */
export const hold = (S, who, pos, pose, to = {}, o = {}) => { const m = actor(S, who, pos, { ...pose, noArms: 1 }, { live: false, ...o }); if (S.rec) return m; const fat = who.fat ?? 1, r = (fat > 1.2 ? 0.026 : 0.0165) * (o.size ?? 2) / 1.95;
  for (const [k, s] of [["L", -1], ["R", 1]]) { const a = bodyAt(S, pos, pose, o, 350 + s * 80 * fat, 508); let b = to[k] && V(...to[k]); if (!b) { const A = pose["arm" + k] ?? 0.18, F = A + (pose["fore" + k] ?? 0.1); b = bodyAt(S, pos, pose, o, 350 + s * (80 * fat + 120 * sin(A) + 130 * sin(F)), 508 + 120 * cos(A) + 130 * cos(F)); }
    const L = 0.215 * (o.size ?? 2), d = a.distanceTo(b), v = a.clone().lerp(b, 0.5); v.y -= Math.sqrt(max(0, (L * L - d * d) / 2)) * 0.9 + 0.03; limb(a, b, v, r); } return m; };
/** pose between two poses, numbers melt, faces change at the middle */
export const mix = (a, b, k) => { const r = {}; for (const n of new Set([...Object.keys(a), ...Object.keys(b)])) { const x = a[n], y = b[n]; r[n] = n === "feet" ? [0, 1].map((i) => [0, 1].map((j) => Math.round(lerp(x?.[i][j] ?? 0, y?.[i][j] ?? 0, k) / 3) * 3)) : typeof (x ?? y) === "number" ? lerp(x ?? (n.startsWith("arm") ? 0.18 : n.startsWith("fore") ? 0.1 : 0), y ?? (n.startsWith("arm") ? 0.18 : n.startsWith("fore") ? 0.1 : 0), k) : k < 0.5 ? x : y; } return r; };
/** keyed poses: [[t, pose], ...], each change lasts d seconds with a small overshoot */
export const play = (t, K, d = 0.16) => { let i = 0; while (i < K.length - 1 && t >= K[i + 1][0]) i++; if (!i) return K[0][1]; const x = clamp((t - K[i][0]) / (K[i][2] ?? d)), c = 1.4; return x >= 1 ? K[i][1] : mix(K[i - 1][1], K[i][1], 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2); };
/** running / striding legs. ph = phase (metres * 4.2 or t * 11), d = 1 to screen right, -1 left, k = size of the step */
export const run = (ph, d = 1, k = 1) => { const f = (a) => [Math.round(d * 95 * k * sin(a) / 3) * 3, Math.round(max(0, 70 * k * cos(a)) / 3) * 3]; return { feet: [f(ph), f(ph + PI)], knee: d }; };
/** limbo: bends backwards under something, d = where the head goes */
export const limbo = (d, k = 1) => ({ lean: d * 0.95 * k, squat: 0.55 * k, feet: [[-20 - 40 * k, 0], [20 + 40 * k, 0]], tilt: -d * 0.25 * k, armL: 0.18 + 1.1 * k, armR: 0.18 + 1.1 * k, foreL: 0.4 * k, foreR: 0.4 * k });
/** duck: a deep crouch, hands on the head */
export const duck = (k = 1) => ({ squat: k, feet: [[-45 * k, 0], [45 * k, 0]], armL: 0.18 + 2.0 * k, foreL: 0.1 + 0.9 * k, armR: 0.18 + 2.0 * k, foreR: 0.1 + 0.9 * k });
/** pulls with the whole weight, away from d (d = screen side of the rope) */
export const haul = (d, k = 1, w = 0) => ({ lean: -d * (0.55 * k + 0.05 * w), squat: 0.45 * k, feet: [[d * 70 * k - 30, 0], [d * 150 * k + 20, 0]], knee: d, tilt: -d * 0.12 });
