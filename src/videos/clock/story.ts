// "The Clock They Laughed At": shot timeline, cameras, depth of field. Timed to clock/voice/words.json (voice 1.12x).
// Six sets far apart in one world. Ricks-style framing: wide lenses (60-72 deg), low cameras close to the faces,
// a new picture every ~2 s.
export const FPS = 30;
export const TOTAL = 1930; // 64.3 s: voice ends at 63.29 s
export type V3 = [number, number, number];
export type Light = "day" | "golden" | "night";
export type SetName = "shop" | "hall" | "sea" | "globe" | "road" | "palace";

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
export const glide = (u: number) => { const x = clamp01(u); return x * x * x * (x * (6 * x - 15) + 10); };
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const lerp3 = (a: V3, b: V3, t: number): V3 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];

// ---- set origins ----
export const SHOP: V3 = [0, 0, 0];
export const HALL: V3 = [-600, 0, 0];
export const SEA: V3 = [600, 0, 0];
export const GLOBE: V3 = [0, 0, 600];
export const ROAD: V3 = [0, 0, -600];
export const PALACE: V3 = [-600, 0, 600];

export const T = {
  crash: 19.05, reward: 22.4, idea: 25.4, noon: 30.6, three: 32.6, map: 33.6, rock: 42.5, years0: 44.7, years1: 47.0,
  days: 49.8, five: 53.2, purple: 55.4, luck: 57.0, prize: 60.4,
};

export type Cam = { pos: V3; look: V3; fov: number; roll: number };
export type ShotDef = { id: number; a: number; b: number; set: SetName; light: Light; cam: (u: number) => Cam; cInf: number };
const S = (t: number) => Math.round(t * FPS);
const move = (p0: V3, p1: V3, l0: V3, l1: V3, fov: number, roll = 0) => (u: number): Cam => {
  const e = glide(u);
  return { pos: lerp3(p0, p1, e), look: lerp3(l0, l1, e), fov: fov * (1 - 0.05 * u), roll };
};
const at = (o: V3) => (x: number, y: number, z: number): V3 => [o[0] + x, o[1] + y, o[2] + z];
export const SH = at(SHOP), HA = at(HALL), SE = at(SEA), GL = at(GLOBE), RO = at(ROAD), PA = at(PALACE);

const D: [number, SetName, Light, number, (u: number) => Cam][] = [
  // 1 He built a clock to save sailors' lives
  [2.2, "shop", "golden", 6, move(SH(0.35, 1.2, 1.45), SH(0.25, 1.25, 1.1), SH(0, 1.4, 0), SH(0, 1.45, 0), 66)],
  // 2 and the smartest men in England laughed at him
  [4.55, "hall", "day", 0, move(HA(-2.6, 1.0, 2.0), HA(-0.6, 1.05, 1.7), HA(-1.6, 1.45, -0.6), HA(0.6, 1.45, -0.6), 70)],
  // 3 "A clock? On a ship?"
  [6.45, "hall", "day", 6, move(HA(0.5, 1.35, 1.6), HA(0.35, 1.4, 1.25), HA(0, 1.55, -0.4), HA(0, 1.6, -0.4), 62, 0.03)],
  // 4 "The first wave will smash it!"
  [8.4, "hall", "day", 4, move(HA(1.2, 0.9, 2.6), HA(0.9, 0.95, 2.1), HA(0.2, 1.8, -0.5), HA(0.2, 1.8, -0.5), 70, -0.04)],
  // 5 You see, back then, sailors had no idea where they were
  [11.7, "sea", "day", 0, move(SE(-8, 2.4, 16), SE(-5, 2.6, 13), SE(0, 3.2, 0), SE(0, 3.4, 0), 62)],
  // 6 The stars told them how far north they were, but east or west?
  [15.1, "sea", "night", 6, move(SE(1.0, 3.6, 1.5), SE(0.8, 3.5, 1.3), SE(-0.2, 5.0, -1.2), SE(0, 4.4, -0.8), 70)],
  // 7 Pure guessing
  [16.4, "sea", "night", 5, move(SE(0.5, 4.0, 1.5), SE(0.45, 4.0, 1.25), SE(0, 3.95, -0.2), SE(0, 3.95, -0.2), 62)],
  // 8 One foggy night, four warships guessed wrong
  [19.0, "sea", "night", 0, move(SE(12, 2.2, -58), SE(10, 2.0, -54), SE(0, 4, -12), SE(0, 4, -12), 56)],
  // 9 hit the rocks, and more than a thousand sailors drowned
  [21.8, "sea", "night", 0, move(SE(-16, 3.0, -2), SE(-14, 3.4, -3), SE(0, 3, -14), SE(0, 3.5, -14), 60, 0.03)],
  // 10 So the government offered a fortune to anyone who could fix it
  [24.7, "hall", "day", 0, move(HA(-0.4, 1.3, 5.2), HA(-0.2, 1.4, 4.2), HA(0, 2.0, 0), HA(0, 2.1, 0), 64)],
  // 11 And a village carpenter had a crazy idea
  [27.3, "shop", "golden", 6, move(SH(-0.4, 1.3, 1.8), SH(-0.3, 1.35, 1.35), SH(0, 1.5, 0), SH(0, 1.55, 0), 62)],
  // 12 The Earth spins at a steady speed
  [29.4, "globe", "night", 0, move(GL(0, 1.5, 14), GL(0, 0.8, 11.5), GL(0, 0, 0), GL(0, 0, 0), 56)],
  // 13 if the sun says it's noon where you are
  [31.5, "sea", "day", 5, move(SE(1.1, 3.4, 1.5), SE(0.9, 3.35, 1.3), SE(-0.2, 5.2, -1.2), SE(-0.2, 5.4, -1.2), 72)],
  // 14 but a clock from home says three
  [33.3, "sea", "day", 6, move(SE(0.5, 4.0, 1.5), SE(0.45, 4.0, 1.25), SE(0, 3.95, -0.2), SE(0, 3.95, -0.2), 62)],
  // 15 you know exactly how far you've sailed
  [35.4, "sea", "day", 5, move(SE(-0.3, 4.4, 1.75), SE(-0.25, 4.3, 1.55), SE(0, 3.6, -0.3), SE(0, 3.6, -0.3), 64)],
  // 16 It's like knowing how far a car went, just by checking how long it's been driving
  [38.8, "road", "day", 0, move(RO(-6, 1.4, 6), RO(3, 1.4, 6), RO(-4, 0.8, 0), RO(5, 0.8, 0), 62)],
  // 17 The problem?
  [39.9, "shop", "golden", 5, move(SH(0.3, 1.4, 1.45), SH(0.25, 1.4, 1.2), SH(0, 1.5, 0), SH(0, 1.5, 0), 60)],
  // 18 Every clock back then used a swinging pendulum
  [42.1, "shop", "golden", 6, move(SH(2.6, 1.0, 0.6), SH(2.4, 1.2, 0.2), SH(2.4, 1.5, -2.4), SH(2.4, 1.6, -2.4), 64)],
  // 19 and on a rocking ship, they went crazy
  [44.5, "sea", "day", 0, move(SE(2.6, 3.9, 1.6), SE(2.3, 3.9, 1.4), SE(0.2, 4.2, 0.2), SE(0.2, 4.2, 0.2), 70, 0.06)],
  // 20 So he spent thirty years building one that didn't
  [47.25, "shop", "golden", 6, move(SH(-1.6, 1.2, 1.6), SH(1.0, 1.25, 1.8), SH(0, 1.4, -0.4), SH(0, 1.45, -0.4), 64)],
  // 21 They tested it on a voyage across the ocean
  [49.6, "sea", "golden", 0, move(SE(-6, 1.4, 26), SE(-3, 1.6, 22), SE(0, 4, 0), SE(0, 4.5, -8), 58)],
  // 22 Eighty-one days of waves and storms...
  [52.2, "sea", "night", 0, move(SE(9, 2.2, 14), SE(7, 2.6, 12), SE(0, 3.5, 0), SE(0, 3.5, 0), 62, -0.05)],
  // 23 and it was off by five seconds
  [54.3, "sea", "golden", 6, move(SE(0.45, 4.0, 1.5), SE(0.4, 4.0, 1.25), SE(0, 3.9, -0.2), SE(0, 3.9, -0.2), 62)],
  // 24 The experts still refused to pay him
  [56.8, "hall", "day", 0, move(HA(1.9, 1.1, 3.4), HA(1.5, 1.15, 3.0), HA(-0.2, 1.5, -0.3), HA(-0.2, 1.5, -0.3), 70)],
  // 25 "Pure luck."
  [58.1, "hall", "day", 6, move(HA(-0.6, 1.4, 1.4), HA(-0.55, 1.4, 1.15), HA(-1.0, 1.55, -0.5), HA(-1.0, 1.55, -0.5), 60, -0.03)],
  // 26 So the king tested it himself
  [60.1, "palace", "golden", 0, move(PA(0.2, 1.2, 3.4), PA(0.1, 1.45, 2.4), PA(0, 1.7, -0.8), PA(0, 1.75, -0.8), 64)],
  // 27 He finally got his prize
  [61.8, "palace", "golden", 6, move(PA(1.4, 1.2, 3.8), PA(1.1, 1.25, 3.2), PA(0.5, 1.5, 1.4), PA(0.5, 1.5, 1.4), 64)],
  // 28 He was eighty years old
  [TOTAL / FPS, "shop", "golden", 6, move(SH(0.35, 1.5, 1.6), SH(0.25, 1.55, 1.05), SH(0, 1.5, 0), SH(0, 1.52, 0), 56)],
];
export const SHOTS: ShotDef[] = D.map(([end, set, light, cInf, cam], i) => ({
  id: i + 1, a: i ? S(D[i - 1][0]) : 0, b: i === D.length - 1 ? TOTAL : S(end), set, light, cam, cInf,
}));

export const XFADE: Record<number, number> = { 5: 6, 12: 6, 21: 8, 28: 10 };
export const FLASH_AT = S(2.2);
/** lightning: white frames inside the storm shot */
export const LIGHTNING = [S(50.4), S(51.5)];
export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const layersAt = (f: number): { id: number; alpha: number }[] => {
  const s = shotAt(f), n = XFADE[s.id] ?? 0;
  if (n && s.id > 1 && f < s.a + n) return [{ id: s.id - 1, alpha: 1 }, { id: s.id, alpha: (f - s.a + 1) / (n + 1) }];
  return [{ id: s.id, alpha: 1 }];
};
const KICKS: [number, number][] = [[S(T.crash), 1.0], [S(7.5), 0.6], [S(T.purple), 0.6], [S(T.idea), 0.4]];
export const kickAt = (f: number) => {
  let k = 0;
  for (const [f0, a] of KICKS) { const d = f - f0; if (d >= 0 && d < 7) k += a * (1 - d / 7) * (d % 2 ? -1 : 1); }
  return k;
};
export const camAt = (id: number, f: number): Cam => {
  const s = SHOTS[id - 1], fe = Math.min(Math.max(f, s.a), s.b - 1);
  const u = (fe - s.a) / Math.max(1, s.b - 1 - s.a), c = s.cam(u), k = kickAt(f) * 0.03;
  // ship shots ride the swell
  const sw = s.set === "sea" ? 0.06 * Math.sin((f / FPS) * 1.3) : 0;
  return { ...c, pos: [c.pos[0], c.pos[1] + sw, c.pos[2]], look: [c.look[0] + k, c.look[1] + k * 0.6 + sw, c.look[2]], roll: c.roll + k * 0.02 + sw * 0.15 };
};
export const dofAt = (f: number) => ({ cInf: shotAt(f).cInf, focus: undefined as undefined | ((f: number) => V3) });
