// "The Great Stink": continuous camera acts joined by whip pans (Pig War engine). Timed to stink/voice (1.12x).
// Sets: the Thames at Westminster (origin), the committee room (ROOM), Bazalgette's sewer (TUNNEL).
export const FPS = 30;
export const TOTAL = 1460; // 48.67 s: voice ends at 47.72 s
export type V3 = [number, number, number];
export type Light = "day" | "golden" | "night";
export type SetName = "river" | "room" | "tunnel";

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const lerp3 = (a: V3, b: V3, t: number): V3 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];

export const RIVER: V3 = [0, 0, 0];
export const ROOM: V3 = [300, 0, 0];
export const TUNNEL: V3 = [600, 0, 0];
const at = (o: V3) => (x: number, y: number, z: number): V3 => [o[0] + x, o[1] + y, o[2] + z];
export const RA = at(RIVER), MA = at(ROOM), TA = at(TUNNEL);

export const T = {
  smell: 4.57, flushed: 6.0, three: 9.36, one: 11.0, summer: 12.1, cook: 15.3, bin: 16.5, city: 18.7, stink: 20.4,
  parliament: 23.0, curtains: 24.6, lime: 26.4, nothing: 28.8, minister: 30.0, papers: 33.36, years: 34.86, noses: 38.8,
  law: 39.86, days: 41.2, engineer: 42.4, miles: 44.14, today: 46.0,
};
/** the hook run: MPs pour out of the door toward the camera */
export const runZ = (t: number) => lerp(-4.5, 3.4, smooth(t / 5.4));
export const minRun = (t: number) => lerp(-3.2, 2.6, smooth((t - T.minister) / 3.6));

export type Pop = [number, number, string, number, string];
export const POPS: Pop[] = [
  [9.4, 11.0, "3,000,000 PEOPLE", 0.16, "#ffd23a"],
  [11.0, 12.1, "1 RIVER", 0.2, "#9fe07a"],
  [20.4, 21.6, "THE GREAT STINK", 0.17, "#9fe07a"],
  [27.1, 28.7, "TONS OF LIME", 0.17, "#ffffff"],
  [28.8, 30.0, "NOTHING WORKED", 0.17, "#ff6a5a"],
  [41.3, 42.4, "18 DAYS", 0.2, "#ffd23a"],
  [44.2, 45.4, "1,100 MILES", 0.17, "#ffd23a"],
  [46.3, 48.67, "STILL IN USE", 0.16, "#9fe07a"],
];

export type Key = [number, V3, V3, number];
export type Act = { id: number; a: number; b: number; set: SetName; light: Light; cInf: number; keys: Key[]; focus?: (t: number) => V3; sun?: [number, number] };
const S = (t: number) => Math.round(t * FPS);
const pathAt = (keys: Key[], t: number): Key => {
  const n = keys.length;
  if (t <= keys[0][0]) return keys[0];
  if (t >= keys[n - 1][0]) return keys[n - 1];
  let i = 0;
  while (i < n - 2 && t > keys[i + 1][0]) i++;
  const k1 = keys[i], k2 = keys[i + 1], u = (t - k1[0]) / (k2[0] - k1[0]), e = u * u * (3 - 2 * u) * 0.5 + u * 0.5;
  return [t, lerp3(k1[1], k2[1], e), lerp3(k1[2], k2[2], e), lerp(k1[3], k2[3], e)];
};

export const ACTS: Act[] = [
  // 1: Britain's most powerful politicians ran out of their own Parliament... because of a smell.
  { id: 1, a: 0, b: S(5.6), set: "river", light: "golden", cInf: 7, sun: [140, 16], keys: [
    [0, RA(0.3, 1.5, -1.6), RA(0, 1.4, -4.5), 60], [2.6, RA(0.2, 1.45, 1.2), RA(0, 1.4, -1.4), 60], [5.6, RA(0.1, 1.42, 5.4), RA(0, 1.42, 3.3), 56]],
    focus: (t) => RA(0, 1.4, runZ(t)) },
  // 2: London flushed all of its toilets straight into the River Thames. Three million people. One river.
  { id: 2, a: S(5.6), b: S(12.1), set: "river", light: "golden", cInf: 8, sun: [100, 20], keys: [
    [5.6, RA(46.5, 0.5, 8.8), RA(50, -0.3, 6.3), 60], [9.2, RA(53, 0.7, 9.2), RA(57, -0.2, 6.3), 60],
    [10.8, RA(52, 9, 20), RA(30, 0, 40), 58], [12.1, RA(50, 12, 22), RA(25, 0, 45), 56]],
    focus: (t) => t < 10 ? RA(lerp(52, 60, smooth((t - 5.6) / 3.6)), 0.8, 6.5) : RA(30, 0, 40) },
  // 3: Then came a boiling hot summer, and the river started to cook. Imagine a bin left in the sun... the size of a city.
  { id: 3, a: S(12.1), b: S(19.6), set: "river", light: "golden", cInf: 9, sun: [10, 14], keys: [
    [12.1, RA(8, 1.4, 7.0), RA(8, 4, 40), 58], [15.2, RA(8, 1.0, 7.4), RA(8, 0.2, 14), 58],
    [16.4, RA(8, 1.6, 7.0), RA(8, 6, 60), 62], [19.6, RA(8, 1.4, 6.6), RA(8, 7, 60), 58]],
    focus: (t) => t < 13.6 ? RA(8, 6, 60) : t < 15.9 ? RA(8, 0.2, 13) : RA(8, 8, 80) },
  // 4: They called it the Great Stink. And right on the riverbank stood the Houses of Parliament.
  { id: 4, a: S(19.6), b: S(24.5), set: "river", light: "golden", cInf: 9, sun: [120, 14], keys: [
    [19.6, RA(10, 0.6, 22), RA(6, 2, 8), 60], [21.6, RA(18, 6, 30), RA(8, 6, -6), 60], [24.5, RA(22, 9, 34), RA(10, 9, -8), 56]],
    focus: (t) => t < 21 ? RA(8, 1.5, 10) : RA(10, 8, -8) },
  // 5: They soaked the curtains in chemicals.
  { id: 5, a: S(24.5), b: S(26.4), set: "room", light: "golden", cInf: 8, sun: [160, 30], keys: [
    [24.5, MA(0.6, 1.5, 2.4), MA(-0.3, 1.5, -2.2), 58], [26.4, MA(0.2, 1.45, 1.4), MA(-0.5, 1.45, -2.2), 56]],
    focus: () => MA(-0.5, 1.4, -2.2) },
  // 6: They dumped tons of lime into the river. Nothing worked.
  { id: 6, a: S(26.4), b: S(30.0), set: "river", light: "golden", cInf: 8, sun: [120, 16], keys: [
    [26.4, RA(-4, 1.6, 14), RA(-2, 0.8, 20), 60], [28.6, RA(-3.4, 1.5, 15.2), RA(-2, 0.9, 20), 58],
    [29.0, RA(-1.2, 1.5, 0.6), RA(-1.2, 1.4, -2.0), 58], [30.0, RA(-1.15, 1.45, 0.3), RA(-1.2, 1.4, -2.0), 54]],
    focus: (t) => t < 28.8 ? RA(-2, 0.8, 20) : RA(-1.2, 1.4, -2.0) },
  // 7: One minister ran out of a meeting with a handkerchief on his nose and a pile of papers in his hand.
  { id: 7, a: S(30.0), b: S(34.85), set: "room", light: "golden", cInf: 8, sun: [160, 30], keys: [
    [30.0, MA(0.4, 1.5, 0.2), MA(0, 1.4, -3.2), 60], [32.6, MA(0.3, 1.45, 3.4), MA(0, 1.4, 1.2), 58], [34.85, MA(0.2, 1.45, 5.0), MA(0, 1.42, 2.6), 54]],
    focus: (t) => MA(0, 1.4, minRun(t)) },
  // 8: For years, nobody had fixed the sewers. Now the problem was up their noses.
  { id: 8, a: S(34.85), b: S(39.8), set: "river", light: "golden", cInf: 8, sun: [140, 16], keys: [
    [34.85, RA(-3.2, 1.45, 3.4), RA(-0.4, 1.4, 0), 60], [37.6, RA(0.8, 1.45, 2.4), RA(1.2, 1.4, 0), 58], [39.8, RA(1.1, 1.42, 1.3), RA(1.2, 1.4, 0), 52]],
    focus: (t) => RA(lerp(-1.4, 1.2, smooth((t - 34.85) / 2.8)), 1.4, 0) },
  // 9: So they passed a law in eighteen days.
  { id: 9, a: S(39.8), b: S(42.4), set: "room", light: "golden", cInf: 8, sun: [160, 30], keys: [
    [39.8, MA(1.6, 1.7, 1.2), MA(0.3, 1.2, -1.6), 58], [42.4, MA(1.0, 1.5, 0.3), MA(0.3, 1.2, -1.6), 54]],
    focus: () => MA(0.2, 1.2, -1.6) },
  // 10: An engineer built over a thousand miles of sewers... and London is still flushing into them today.
  { id: 10, a: S(42.4), b: TOTAL, set: "tunnel", light: "night", cInf: 8, keys: [
    [42.4, TA(0, 1.4, 16), TA(0, 1.3, 0), 62], [44.6, TA(0, 1.35, 6), TA(0, 1.35, -2), 60],
    [46.4, TA(0.05, 1.42, 2.4), TA(0, 1.4, -0.4), 56], [48.67, TA(0.03, 1.42, 1.5), TA(0, 1.42, -0.4), 50]],
    focus: (t) => t < 44.5 ? TA(0, 1.3, 2) : TA(0, 1.4, -0.4) },
];

const WHIP_F = 4, WHIP_A = 0.55;
export const whipAt = (f: number) => {
  for (const a of ACTS) {
    if (a.id === 1) continue;
    const d = f - a.a;
    if (d >= -WHIP_F && d < 0) return ((d + WHIP_F + 1) / WHIP_F) ** 2;
    if (d >= 0 && d < WHIP_F) return -(((WHIP_F - d) / (WHIP_F + 1)) ** 2);
  }
  return 0;
};
export const actAt = (f: number) => ACTS.find((s) => f >= s.a && f < s.b) ?? ACTS[ACTS.length - 1];
export const SHOTS = ACTS;
export const layersAt = (f: number) => [{ id: actAt(f).id, alpha: 1 }];
export const FLASH_AT = -100;
const KICKS: [number, number][] = [[S(T.days - 0.1), 0.7], [S(T.nothing), 0.4]];
export const kickAt = (f: number) => {
  let k = 0;
  for (const [f0, a] of KICKS) { const d = f - f0; if (d >= 0 && d < 7) k += a * (1 - d / 7) * (d % 2 ? -1 : 1); }
  return k;
};
export type Cam = { pos: V3; look: V3; fov: number; roll: number };
export const camAt = (id: number, f: number): Cam => {
  const s = ACTS[id - 1], fe = Math.min(Math.max(f, s.a), s.b - 1), t = fe / FPS;
  const [, pos, look0, fov] = pathAt(s.keys, t);
  const w = whipAt(f) * WHIP_A, dx = look0[0] - pos[0], dz = look0[2] - pos[2];
  const look: V3 = [pos[0] + dx * Math.cos(w) - dz * Math.sin(w), look0[1], pos[2] + dx * Math.sin(w) + dz * Math.cos(w)];
  const k = kickAt(f) * 0.03, breathe = 0.012 * Math.sin(t * 1.7);
  return { pos: [pos[0], pos[1] + breathe, pos[2]], look: [look[0] + k, look[1] + k * 0.6, look[2]], fov, roll: k * 0.02 + w * 0.08 };
};
export const dofAt = (f: number) => { const a = actAt(f); return { cInf: a.cInf, focus: a.focus ? () => a.focus!(f / FPS) : undefined }; };
