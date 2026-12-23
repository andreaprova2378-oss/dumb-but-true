// Life layer: films write poses that snap; here every pose is played through springs, with anticipation, takes, blinks, breathing, steps that do not slide and hats that lag.
// No state between frames (two workers render different parts): the act is run dry at the frames around t and only the poses are recorded. On with globalThis.LIVE (set in wide.js). o.live = false on one actor turns it off.
const { sin, cos, abs, min, max, PI, exp, floor, hypot } = Math, HZ = 30, B = 14, A = 5;
const SPR = { armL: [4.6, 0.55], armR: [4.6, 0.55], foreL: [3.8, 0.5], foreR: [3.8, 0.5], tilt: [3.6, 0.5], lean: [3.4, 0.5], brow: [6, 0.8], look: [7, 0.9], lookY: [7, 0.9], up: [4.2, 0.55] }, DEF = { armL: 0.18, armR: 0.18, foreL: 0.1, foreR: 0.1 };
/** last value of a damped spring that chases the list v (one value a frame) */
export const spring = (v, f, z) => { let x = v[0], s = 0; const w = 2 * PI * f, d = 1 / HZ / 4; for (let i = 1; i < v.length; i++) for (let k = 0; k < 4; k++) { s += (w * w * (v[i] - x) - 2 * z * w * s) * d; x += s * d; } return x; };
const hash = (s) => { let h = 7; for (const c of s) h = (h * 31 + c.charCodeAt(0)) % 9973; return h / 9973 * 40; };
/** run the act dry around t: Map id -> poses by frame offset */
export const record = (S, a, t, dummy) => { const rec = []; for (let k = -B; k <= A; k++) { const q = t + k / HZ; if (q < a.from || q >= a.to) { rec.push(null); continue; } const m = new Map(), n = new Map(); a.run({ rec: m, n, cam: S.cam, sunXY: S.sunXY, lit: S.lit, tint: S.tint, card: () => dummy, blob() {} }, q, (q - a.from) / (a.to - a.from)); rec.push(m); } return rec; };
export const idOf = (n, who) => { const k = n.get(who.id) ?? 0; n.set(who.id, k + 1); return who.id + "#" + k; };
/** pose p at pos -> { p, sy (stretch), rot, dy } */
export const alive = (rec, id, p, pos, size, t, right, flip) => {
  const at = (k) => rec[k + B]?.get(id), H = []; let f = null; for (let k = -B; k <= 0; k++) f ??= at(k); if (!f) return { p, sy: 1, rot: 0, dy: 0 }; for (let k = -B; k <= 0; k++) { f = at(k) ?? f; H.push(f); }
  const h = hash(id), C = globalThis.CALM ? 0.3 : 1, q = { ...p }, val = (e, k) => e.p[k] ?? DEF[k] ?? 0; let sy = 1, dy = 0, rot = 0;
  for (const k in SPR) if (k in p || H.some((e) => k in e.p)) q[k] = spring(H.map((e) => val(e, k)), ...SPR[k]);
  const T = H.map((e) => val(e, "tilt")); q.hat = max(-0.2, min(0.2, (spring(T, 2.4, 0.32) - (q.tilt ?? 0)) * 0.9));
  // the head never rests: the gaze settles on a new spot every 1.4 s, brows and tilt go with it
  const g3 = (o, m) => spring(H.map((_, i) => { const u = floor((t + (i - B) / HZ) / (C < 1 ? 2.3 : 1.4) + h); return 2 * hash("g" + u + o + id) / 40 - 1; }), m, 0.75), w1 = g3("x", 3.2), w2 = g3("y", 3.2), lk = q.look ?? 0;
  q.slide = 1; q.look = max(-1.1, min(1.1, lk + w1 * (abs(lk) < 0.3 ? 0.55 : 0.18))); q.lookY = (q.lookY ?? 0) + 0.3 * w2; q.brow = (q.brow ?? 0) + 0.22 * g3("b", 4); q.tilt = (q.tilt ?? 0) + C * (0.05 * w1 + 0.035 * sin(t * 2.7 + h));
  // just before a jump: a small move the other way and a crouch
  for (let k = 1; k <= A; k++) { const n = at(k), o = at(k - 1); if (!n || !o) break; const dL = val(n, "armL") - val(o, "armL"), dR = val(n, "armR") - val(o, "armR"), take = n.p.eyes !== o.p.eyes && (n.p.eyes === "wide" || n.p.eyes === "squeeze"), g = (A + 1 - k) / A; if (abs(dL) + abs(dR) > 0.7 || take) { q.armL = max(0, (q.armL ?? 0.18) - 0.14 * dL * g); q.armR = max(0, (q.armR ?? 0.18) - 0.14 * dR * g); sy -= 0.055 * g; break; } }
  // just after it: stretch and settle
  for (let i = H.length - 1; i > 0; i--) { const n = H[i], o = H[i - 1], u = H.length - 1 - i, take = n.p.eyes !== o.p.eyes && n.p.eyes === "wide", d = abs(val(n, "armL") - val(o, "armL")) + abs(val(n, "armR") - val(o, "armR")); if (take || d > 0.7) { sy += (take ? 0.085 : 0.045) * exp(-u / 4) * cos(u * 0.75); break; } }
  // blinks: every 2-4 s, and when the eyes jump to another place
  if (["open", "half", undefined].includes(p.eyes)) { const c = (t + h) % 3.1, d = (t + h * 1.7) % 4.7, n = H.length - 1, jump = [n, n - 1].some((i) => abs(val(H[i], "look") - val(H[i - 1], "look")) > 0.5 || (H[i].p.eyes !== H[i - 1].p.eyes && H[i - 1].p.eyes !== "closed")); if (c < 0.1 || d < 0.1 || jump) q.eyes = "closed"; }
  // breath and weight shift
  sy += 0.008 * sin(t * 2.1 + h); rot += C * (0.011 * sin(t * 2.33 + h) + 0.007 * sin(t * 1.53 + 2 * h));
  // steps follow the metres covered
  // calm films: no marching on the spot, unless the pose says kick
  if (C < 1 && p.step != null && !p.kick) { const e = H[H.length - 5], n = at(3) ?? f; if (hypot(pos[0] - e.pos[0], pos[2] - e.pos[2]) < 0.03 && hypot(n.pos[0] - pos[0], n.pos[2] - pos[2]) < 0.03) { q.step = null; return { p: q, sy, rot, dy }; } }
  if (p.step != null) { const o = at(-1) ?? at(1), s = at(-1) ? 1 : -1, v = o ? [s * (pos[0] - o.pos[0]), s * (pos[2] - o.pos[2])] : [0, 0], sp = hypot(...v) * HZ, L = 0.14 * size; const e = H[H.length - 7], w = [pos[0] - e.pos[0], pos[2] - e.pos[2]], W = hypot(...w), same = W > 0.02 && sp > 0.02 && (v[0] * w[0] + v[1] * w[1]) / (hypot(...v) * W) > 0.99; if (same && sp / L < 7) { const u = [v[0] * HZ / sp, v[1] * HZ / sp], r = u[0] * right[0] + u[1] * right[1], d = (r < 0 ? 1 : -1) * (flip ? -1 : 1); q.step = d * (pos[0] * u[0] + pos[2] * u[1]) / L * PI; if (abs(r) > 0.3) { q.stride = 70; q.lean = (q.lean ?? 0) - d * 0.05; } }
    dy = 0.02 * size * abs(sin(q.step)); q.tilt = (q.tilt ?? 0) + 0.03 * sin(q.step - 0.9); q.hat += 0.03 * sin(2 * q.step - 1.6); }
  return { p: q, sy, rot, dy };
};
