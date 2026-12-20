// "The Jar That Hid Two Nobel Prizes": shot timeline, cameras, depth of field. Timed to nobel/voice/words.json
// (voice sped 1.2x). Four sets far apart in one world: the lab (origin), the street, the micro world inside the jar,
// the ceremony hall. Each shot shows one set.
export const FPS = 30;
export const TOTAL = 1990; // 66.3 s: voice ends at 65.27 s
export type V3 = [number, number, number];
export type Light = "day" | "golden";
export type SetName = "lab" | "street" | "micro" | "hall";

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
export const glide = (u: number) => { const x = clamp01(u); return x * x * x * (x * (6 * x - 15) + 10); };
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const lerp3 = (a: V3, b: V3, t: number): V3 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];

// ---- set origins ----
export const STREET: V3 = [0, 0, 600];
export const MICRO: V3 = [600, 0, 0];
export const HALL: V3 = [-600, 0, 0];
/** the hero jar on the lab bench, and its slot on the shelf */
export const JAR: V3 = [0.15, 0.97, -0.3];
export const SLOT: V3 = [-3.0, 1.27, -3.72];

// ---- key story times (seconds, voice clock) ----
export const T = {
  drop: 0.9, splash: 1.45, flip: 17.4, bump: 31.4, grab: 32.6, orange0: 44.6, orange1: 46.6, tea: 46.9,
  lift: 48.3, place: 49.2, leave: 50.6, back: 57.0,
};

export type Cam = { pos: V3; look: V3; fov: number; roll: number };
export type ShotDef = { id: number; a: number; b: number; set: SetName; light: Light; cam: (u: number, t: number) => Cam; cInf: number };
const S = (t: number) => Math.round(t * FPS);
/** glide from A to B over the shot with a constant creeping push on top (every hold moves) */
const move = (p0: V3, p1: V3, l0: V3, l1: V3, fov: number, roll = 0, ease = glide) => (u: number): Cam => {
  const e = ease(u);
  return { pos: lerp3(p0, p1, e), look: lerp3(l0, l1, e), fov: fov * (1 - 0.06 * u), roll };
};
const ST = (x: number, y: number, z: number): V3 => [STREET[0] + x, STREET[1] + y, STREET[2] + z];
const MI = (x: number, y: number, z: number): V3 => [MICRO[0] + x, MICRO[1] + y, MICRO[2] + z];
const HA = (x: number, y: number, z: number): V3 => [HALL[0] + x, HALL[1] + y, HALL[2] + z];
const J = (x: number, y: number, z: number): V3 => [JAR[0] + x, JAR[1] + y, JAR[2] + z];

/** where the hero jar is: on the bench, carried to the shelf in shot 18, on the shelf from then on */
export const jarAt = (id: number, t: number): V3 => {
  if (id < 18) return JAR;
  if (id > 18 && id < 22) return SLOT;
  if (id >= 22) return JAR;
  const u = smooth((t - T.lift) / (T.place - T.lift)), p = lerp3(HAND, SLOT, u);
  return [p[0], p[1] + 0.12 * Math.sin(Math.PI * u), p[2]];
};
/** the jar in the hero's hands at the start of shot 18 (he stands at [-2.75, 0, -2.75]) */
export const HAND: V3 = [-3.4, 1.05, -2.95];

export const SHOTS: ShotDef[] = [
  // 1 He dropped two Nobel Prizes into a jar of acid
  { id: 1, a: 0, b: S(2.4), set: "lab", light: "day", cInf: 14,
    cam: move(J(0.05, 0.38, 1.05), J(0.02, 0.33, 0.85), J(0, 0.1, 0), J(0, 0.08, 0), 40) },
  // 2 while an army was marching through the streets outside
  { id: 2, a: S(2.4), b: S(4.9), set: "street", light: "golden", cInf: 0,
    cam: move(ST(2.6, 0.5, -14), ST(2.0, 0.6, -10.5), ST(0, 2.4, 8), ST(0, 2.2, 8), 44, 0.04) },
  // 3 His friend stares at him
  { id: 3, a: S(4.9), b: S(6.2), set: "lab", light: "day", cInf: 10,
    cam: move([0.7, 1.6, 1.5], [0.8, 1.6, 1.15], [1.25, 1.45, -1.1], [1.25, 1.45, -1.1], 38) },
  // 4 "Those are solid gold! You're ruining them!"
  { id: 4, a: S(6.2), b: S(8.7), set: "lab", light: "day", cInf: 12,
    cam: move([1.15, 1.55, 0.45], [1.2, 1.55, 0.2], [1.25, 1.5, -1.1], [1.25, 1.5, -1.1], 36, -0.04) },
  // 5 But he just keeps stirring
  { id: 5, a: S(8.7), b: S(10.4), set: "lab", light: "day", cInf: 11,
    cam: move([-0.2, 1.42, 1.2], [-0.15, 1.4, 0.95], [-0.05, 1.18, -0.6], [-0.05, 1.18, -0.6], 38) },
  // 6 You see, the invaders' own country had banned its scientists from keeping Nobel Prizes
  { id: 6, a: S(10.4), b: S(14.55), set: "street", light: "golden", cInf: 9,
    cam: move(ST(-3.3, 1.7, 3.7), ST(-3.9, 1.7, 3.0), ST(-6.7, 2.1, 0.5), ST(-6.8, 2.2, 0.4), 42) },
  // 7 these two medals belonged to two of those scientists, names engraved right on the back
  { id: 7, a: S(14.55), b: S(19.2), set: "lab", light: "day", cInf: 16,
    cam: move([-0.6, 1.36, 0.8], [-0.58, 1.32, 0.6], [-0.6, 1.12, -0.3], [-0.6, 1.12, -0.3], 38) },
  // 8 If the soldiers find them, those two men are finished
  { id: 8, a: S(19.2), b: S(22.05), set: "street", light: "golden", cInf: 0,
    cam: move(ST(2.2, 1.0, -50), ST(1.6, 1.2, -48.5), ST(0, 2.2, -30), ST(0, 2.0, -30), 44, -0.04) },
  // 9 The problem is, gold doesn't dissolve
  { id: 9, a: S(22.05), b: S(24.4), set: "lab", light: "day", cInf: 14,
    cam: move(J(-0.1, 0.3, 0.8), J(-0.05, 0.26, 0.62), J(0, 0.08, 0), J(0, 0.07, 0), 40, 0.03) },
  // 10 Not in water, not in fire, not in almost any acid
  { id: 10, a: S(24.4), b: S(27.85), set: "micro", light: "day", cInf: 0,
    cam: move(MI(0, 3.4, 13), MI(0, 3.0, 10.5), MI(0, 1.6, 0), MI(0, 1.6, 0), 44) },
  // 11 So he mixes two acids together
  { id: 11, a: S(27.85), b: S(29.85), set: "lab", light: "day", cInf: 11,
    cam: move([0.55, 1.45, 0.95], [0.45, 1.42, 0.7], [0.1, 1.2, -0.4], [0.1, 1.2, -0.4], 40) },
  // 12 like a pickpocket team: one bumps into you, the other grabs your wallet
  { id: 12, a: S(29.85), b: S(34.35), set: "street", light: "day", cInf: 8,
    cam: move(ST(1.6, 1.5, -3.4), ST(1.4, 1.5, -4.3), ST(0, 1.2, -8.5), ST(0, 1.2, -8.8), 42) },
  // 13 one acid pulls tiny bits off the gold, the other grabs them
  { id: 13, a: S(34.35), b: S(38.7), set: "micro", light: "day", cInf: 0,
    cam: move(MI(-1.5, 3.4, 12.5), MI(1.5, 3.1, 11), MI(-0.8, 1.4, 0), MI(-0.4, 1.4, 0), 42) },
  // 14 For hours, the medals just sit there
  { id: 14, a: S(38.7), b: S(40.8), set: "lab", light: "day", cInf: 0,
    cam: move([0.6, 2.3, 5.6], [0.4, 2.1, 4.7], [0, 1.6, -2], [0, 1.6, -2], 44) },
  // 15 His friend keeps checking the window
  { id: 15, a: S(40.8), b: S(42.3), set: "lab", light: "day", cInf: 9,
    cam: move([1.2, 1.6, -0.6], [1.5, 1.6, -0.9], [3.3, 1.55, -3.4], [3.3, 1.55, -3.4], 40) },
  // 16 "Any day now would be great!"
  { id: 16, a: S(42.3), b: S(44.05), set: "lab", light: "day", cInf: 12,
    cam: move([2.7, 1.55, -1.4], [2.85, 1.55, -1.7], [3.2, 1.5, -3.25], [3.2, 1.5, -3.25], 36, 0.05) },
  // 17 Slowly, the gold fades, the liquid turns orange, like weak tea
  { id: 17, a: S(44.05), b: S(48.0), set: "lab", light: "day", cInf: 14,
    cam: move(J(0.12, 0.3, 0.85), J(0.12, 0.26, 0.66), J(0.05, 0.08, 0), J(0.08, 0.07, 0), 40) },
  // 18 He puts the jar on a shelf, next to a hundred other jars, and walks away
  { id: 18, a: S(48.0), b: S(51.65), set: "lab", light: "day", cInf: 0,
    cam: move([-2.4, 1.55, -1.7], [-1.6, 2.0, 1.8], [-3.0, 1.3, -3.7], [-3.0, 1.5, -3.7], 40) },
  // 19 For years, soldiers walk through that building, nobody looks twice at a jar of orange tea
  { id: 19, a: S(51.65), b: S(56.05), set: "lab", light: "day", cInf: 8,
    cam: move([-0.6, 1.6, 0.6], [-1.6, 1.6, 0.2], [-3.2, 1.35, -3.6], [-3.4, 1.35, -3.6], 40) },
  // 20 When the war ends, he comes back
  { id: 20, a: S(56.05), b: S(57.95), set: "street", light: "golden", cInf: 9,
    cam: move(ST(1.4, 1.5, -41), ST(1.2, 1.55, -39.6), ST(0, 1.4, -30), ST(0, 1.4, -30), 42) },
  // 21 The jar is still there
  { id: 21, a: S(57.95), b: S(59.25), set: "lab", light: "day", cInf: 16,
    cam: move([-2.9, 1.45, -2.75], [-2.95, 1.42, -3.05], [SLOT[0], SLOT[1] + 0.12, SLOT[2]], [SLOT[0], SLOT[1] + 0.12, SLOT[2]], 40) },
  // 22 He pulls the gold back out
  { id: 22, a: S(59.25), b: S(60.4), set: "lab", light: "day", cInf: 12,
    cam: move([-0.4, 1.5, 0.85], [-0.4, 1.45, 0.62], [-0.3, 1.15, -0.6], [-0.3, 1.15, -0.6], 38) },
  // 23 sends it to Sweden
  { id: 23, a: S(60.4), b: S(61.35), set: "lab", light: "day", cInf: 10,
    cam: move([0.3, 1.55, 1.25], [0.25, 1.5, 1.0], [-0.2, 1.25, -0.6], [-0.2, 1.25, -0.6], 40) },
  // 24 and they melt it into brand-new medals
  { id: 24, a: S(61.35), b: S(63.2), set: "hall", light: "golden", cInf: 14,
    cam: move(HA(0.3, 1.35, 7.2), HA(0.2, 1.3, 6.6), HA(0, 1.05, 5.4), HA(0, 1.05, 5.4), 40) },
  // 25 Same gold. Second Nobel Prize.
  { id: 25, a: S(63.2), b: TOTAL, set: "hall", light: "golden", cInf: 7,
    cam: move(HA(0, 1.9, 7.4), HA(0, 1.8, 5.2), HA(0, 2.0, 0), HA(0, 2.1, 0), 42) },
];

export const XFADE: Record<number, number> = { 2: 4, 14: 8, 19: 10, 20: 6, 24: 6, 25: 8 };
export const FLASH_AT = S(2.4);
export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const layersAt = (f: number): { id: number; alpha: number }[] => {
  const s = shotAt(f), n = XFADE[s.id] ?? 0;
  if (n && s.id > 1 && f < s.a + n) return [{ id: s.id - 1, alpha: 1 }, { id: s.id, alpha: (f - s.a + 1) / (n + 1) }];
  return [{ id: s.id, alpha: 1 }];
};

/** impact flip-shakes: sign flips every frame, decays over 7 f */
const KICKS: [number, number][] = [[S(T.splash), 0.5], [S(6.3), 0.7], [S(T.bump), 0.8]];
export const kickAt = (f: number) => {
  let k = 0;
  for (const [f0, a] of KICKS) { const d = f - f0; if (d >= 0 && d < 7) k += a * (1 - d / 7) * (d % 2 ? -1 : 1); }
  return k;
};
export const camAt = (id: number, f: number): Cam => {
  const s = SHOTS[id - 1], fe = Math.min(Math.max(f, s.a), s.b - 1);
  const u = (fe - s.a) / Math.max(1, s.b - 1 - s.a), c = s.cam(u, fe / FPS), k = kickAt(f) * 0.03;
  return { ...c, look: [c.look[0] + k, c.look[1] + k * 0.6, c.look[2]], roll: c.roll + k * 0.02 };
};
export const dofAt = (f: number) => ({ cInf: shotAt(f).cInf, focus: undefined as undefined | ((f: number) => V3) });
