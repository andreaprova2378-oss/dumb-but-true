// Big body actions (25/12): hands that really hold a thing of the 3D set, poses that melt into each other, a few ready actions. Sheet: videos/zz_body.js
import { THREE, V, actor, lerp, clamp, smooth } from "./engine.js"; import { limb, sleeve } from "./cars.js";
const { sin, cos, PI, abs, max, min } = Math, UP = 0.79, U = new THREE.Vector3(0, 1, 0);
/** world point of (bx, by) of the drawing (700 x 1000, soles 965) for an actor of size `size` at pos */
export const bodyAt = (S, pos, pose, o, bx, by) => { const size = o.size ?? 2, c = S.cam.position, n = new THREE.Vector3(c.x - pos[0], 0, c.z - pos[2]).normalize(), r = new THREE.Vector3(n.z, 0, -n.x), a = (pose.lean ?? 0) + (pose.bow ?? 0), x = bx - 350, y = by - 760, X = x * cos(a) - y * sin(a), Y = x * sin(a) + y * cos(a);
  let u = X * UP / 1000 * size, v = (1000 - (122 + (638 + Y) * UP + (pose.squat ?? 0) * 150)) / 1000 * size; const q = o.rot ?? 0; [u, v] = [u * cos(q) - v * sin(q), u * sin(q) + v * cos(q)]; return new THREE.Vector3(pos[0], pos[1] - size * 0.035 + v, pos[2]).addScaledVector(r, u).addScaledVector(n, 0.03); };
/** actor whose hands are nailed to world points: to = { L: [x, y, z], R: [x, y, z] }, L = screen left. A missing hand hangs as armL / foreL say */
export const hold = (S, who, pos, pose, to = {}, o = {}) => { const m = actor(S, who, pos, { ...pose, noArms: 1 }, { live: false, ...o }); if (S.rec) return m; const fat = who.fat ?? 1, r = (fat > 1.2 ? 0.026 : 0.0165) * (o.size ?? 2) / 1.95;
  for (const [k, s] of [["L", -1], ["R", 1]]) { const a = bodyAt(S, pos, pose, o, 350 + s * 80 * fat, 508); let b = to[k] && V(...to[k]); if (!b) { const A = pose["arm" + k] ?? 0.18, F = A + (pose["fore" + k] ?? 0.1); b = bodyAt(S, pos, pose, o, 350 + s * (80 * fat + 120 * sin(A) + 130 * sin(F)), 508 + 120 * cos(A) + 130 * cos(F)); }
    const L = (who.sleeve ? 0.215 : 0.25) * (o.size ?? 2), d = a.distanceTo(b), v = a.clone().lerp(b, 0.5); v.y -= Math.sqrt(max(0, (L * L - d * d) / 2)) * 0.9 + 0.03; who.sleeve ? sleeve(a, b, v, r * 1.55, who.sleeve, who.tint ?? "#fffaf0") : limb(a, b, v, r); } return m; };
/** pose between two poses, numbers melt, faces change at the middle */
export const mix = (a, b, k) => { const r = {}; for (const n of new Set([...Object.keys(a), ...Object.keys(b)])) { const x = a[n], y = b[n]; r[n] = n === "feet" ? [0, 1].map((i) => [0, 1].map((j) => Math.round(lerp(x?.[i][j] ?? 0, y?.[i][j] ?? 0, k) / 3) * 3)) : typeof (x ?? y) === "number" ? lerp(x ?? (n.startsWith("arm") ? 0.18 : n.startsWith("fore") ? 0.1 : 0), y ?? (n.startsWith("arm") ? 0.18 : n.startsWith("fore") ? 0.1 : 0), k) : k < 0.5 ? x : y; } return r; };
/** keyed poses: [[t, pose], ...], each change lasts d seconds with a small overshoot */
export const play = (t, K, d = 0.16) => { let i = 0; while (i < K.length - 1 && t >= K[i + 1][0]) i++; if (!i) return K[0][1]; const x = clamp((t - K[i][0]) / (K[i][2] ?? d)), c = 1.4; return x >= 1 ? K[i][1] : mix(K[i - 1][1], K[i][1], 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2); };
/** running / striding legs. ph = phase (metres * 4.2 or t * 11), d = 1 to screen right, -1 left, k = size of the step */
export const run = (ph, d = 1, k = 1) => { const f = (a) => [Math.round(d * 95 * k * sin(a) / 3) * 3, Math.round(max(0, 70 * k * cos(a)) / 3) * 3]; return { feet: [f(ph), f(ph + PI)], knee: d }; };
/** the walk of 29/12: feet stay planted (stride matched to the ground), body goes up and down, arms opposite to the legs.
 * dist = metres walked since the start of the shot (hold it to stop), d = 1 to screen right, -1 left. o: size of the actor, run 0/1, k = length of the step, arms: false leaves them free */
export const walk = (dist, d = 1, { size = 2, run = 0, k = 1, arms = true, lean } = {}) => {
  const A = (run ? 128 : 92) * k, duty = run ? 0.4 : 0.6, p = dist / (2 * A / 1000 * size / duty), fr = (x) => x - Math.floor(x), r3 = (x) => Math.round(x / 3) * 3;
  const foot = (q) => { if (q < duty) { const v = q / duty; return [r3(d * A * (1 - 2 * v)), r3(v > 0.8 ? (v - 0.8) * (run ? 110 : 60) : 0)]; } const v = (q - duty) / (1 - duty); return [r3(d * A * (2 * smooth(v) - 1)), r3((run ? 118 : 50) * sin(PI * v ** 0.75) + (run ? 22 : 12) * (1 - v))]; };
  const c = cos(2 * PI * p), sw = run ? 0.85 : 0.42, b = cos(4 * PI * (p - (run ? 0.2 : 0.04)));
  return { feet: [foot(fr(p)), foot(fr(p + 0.5))], knee: d, squat: run ? 0.20 + 0.13 * b : 0.11 + 0.07 * b, lean: lean ?? d * (run ? 0.17 : 0.05), tilt: -d * 0.02 + 0.025 * c, ...(arms ? { armL: d * sw * c, armR: d * sw * c, foreL: run ? -d * 1.25 : -d * 0.3, foreR: run ? d * 1.25 : d * 0.3 } : {}) }; };
/** the same walk seen from the front or the back: feet lift one at a time, weight goes from side to side */
export const walkF = (dist, { size = 2, run = 0, arms = true } = {}) => { const p = dist / (0.62 * size / 2 * (run ? 1.7 : 1)), s = sin(2 * PI * p), h = run ? 85 : 42, up = (x) => Math.round(max(0, x) * h / 3) * 3; return { feet: [[6, up(s)], [-6, up(-s)]], squat: 0.10 + 0.05 * abs(s), lean: 0.045 * s, tilt: -0.03 * s, ...(arms ? { armL: 0.22 + 0.10 * s, armR: 0.22 - 0.10 * s, foreL: run ? 1.0 : 0.15, foreR: run ? 1.0 : 0.15 } : {}) }; };
/** limbo: bends backwards under something, d = where the head goes */
export const limbo = (d, k = 1) => ({ lean: d * 0.95 * k, squat: 0.55 * k, feet: [[-20 - 40 * k, 0], [20 + 40 * k, 0]], tilt: -d * 0.25 * k, armL: 0.18 + 1.1 * k, armR: 0.18 + 1.1 * k, foreL: 0.4 * k, foreR: 0.4 * k });
/** duck: a deep crouch, hands on the head */
export const duck = (k = 1) => ({ squat: k, feet: [[-45 * k, 0], [45 * k, 0]], armL: 0.18 + 2.0 * k, foreL: 0.1 + 0.9 * k, armR: 0.18 + 2.0 * k, foreR: 0.1 + 0.9 * k });
/** pulls with the whole weight, away from d (d = screen side of the rope) */
export const haul = (d, k = 1, w = 0) => ({ lean: -d * (0.55 * k + 0.05 * w), squat: 0.45 * k, feet: [[d * 70 * k - 30, 0], [d * 150 * k + 20, 0]], knee: d, tilt: -d * 0.12 });
