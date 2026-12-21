// "The Soda Jet" (the fighter-jet soda ad lawsuit): rats engine, free Kokoro voice (am_liam).
// Sets: the living room (ROOM), the commercial's school yard (SCHOOL), the soda company HQ (HQ), the courtroom (COURT).
export const FPS = 30;
export const TOTAL = 1660; // 55.3 s: voice ends at 54.2 s
export type V3 = [number, number, number];
export type Light = "day" | "golden" | "night";
export type SetName = "room" | "school" | "hq" | "court";

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const lerp3 = (a: V3, b: V3, t: number): V3 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];

export const ROOM: V3 = [0, 0, 0];
export const SCHOOL: V3 = [300, 0, 0];
export const HQ: V3 = [600, 0, 0];
export const COURT: V3 = [900, 0, 0];
const at = (o: V3) => (x: number, y: number, z: number): V3 => [o[0] + x, o[1] + y, o[2] + z];
export const RA = at(ROOM), SA = at(SCHOOL), HA = at(HQ), CA = at(COURT);

export const T = {
  tried: 3.3, buy: 4.6, drink: 5.3, shirt: 7.2, jacket: 9.4, lands: 11.5, landed: 13.1, beats: 13.9, price: 15.0, seven: 15.4,
  friends: 16.9, laughed: 17.6, nobody: 18.4, rules: 20.6, see: 22.2, buyp: 24.3, ten: 25.1, so: 26.4, dollars: 28.2, worth: 30.5,
  like: 32.4, factory: 34.5, found: 36.3, mailed: 37.7, check: 39.1, said: 40.6, joke: 41.6, sued: 42.8, judge: 43.6, agreed: 44.2,
  noone: 45.1, changed: 47.5, now: 49.5, sevenH: 50.3, plus: 52.3, kidding: 53.2,
};

export type Pop = [number, number, string, number, string];
export const POPS: Pop[] = [
  [1.9, 3.4, "A REAL JET?!", 0.17, "#ff6a5a"],
  [36.4, 37.6, "5 INVESTORS", 0.17, "#9fe07a"],
  [7.9, 9.3, "75 POINTS", 0.15, "#ffd23a"],
  [10.2, 11.4, "1,450 POINTS", 0.15, "#ffd23a"],
  [15.4, 16.8, "7,000,000", 0.15, "#ffd23a"],
  [15.7, 16.8, "POINTS", 0.22, "#ffd23a"],
  [25.1, 26.3, "10¢ EACH", 0.17, "#9fe07a"],
  [28.1, 29.8, "= $700,000", 0.15, "#9fe07a"],
  [30.5, 32.2, "JET: $30M+", 0.15, "#ff6a5a"],
  [38.9, 40.2, "$700,008.50", 0.15, "#9fe07a"],
  [42.8, 43.6, "SUED!", 0.17, "#ff6a5a"],
  [45.1, 47.3, "COMPANY WINS", 0.17, "#ffd23a"],
  [50.5, 52.2, "700,000,000", 0.15, "#ff6a5a"],
  [53.3, 55.4, "JUST KIDDING", 0.17, "#ffd23a"],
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
  // 1: He saw a soda commercial offering a real fighter jet... and he actually tried to buy it.
  { id: 1, a: 0, b: S(5.2), set: "room", light: "night", cInf: 7, keys: [
    [0, RA(1.3, 1.08, -0.5), RA(1.3, 1.04, -2.44), 56], [0.9, RA(1.3, 1.08, -0.55), RA(1.3, 1.04, -2.44), 55], [1.5, RA(0.4, 1.2, -0.1), RA(-0.7, 1.0, -1.75), 56], [2.4, RA(0.35, 1.22, 0.0), RA(-0.65, 1.05, -1.6), 56], [3.3, RA(0.5, 1.3, 0.5), RA(-0.5, 1.2, -1.3), 58], [5.2, RA(0.35, 1.3, 0.2), RA(-0.5, 1.25, -1.3), 54]],
    focus: (t) => t < 1.1 ? RA(1.3, 1.05, -2.44) : t < 2.6 ? RA(-0.7, 1.0, -1.75) : RA(-0.5, 1.25, -1.2) },
  // 2: Drink soda, collect points. T-shirt 75. Jacket 1,450. Then a kid lands a fighter jet at school. "Sure beats the bus." Price: seven million points.
  { id: 2, a: S(5.2), b: S(16.8), set: "school", light: "golden", cInf: 8, sun: [120, 16], keys: [
    [5.2, SA(0, 2.2, 7), SA(0, 1.4, 0), 60], [7.0, SA(-1.5, 1.6, 2.1), SA(-1.5, 1.28, 0), 56], [8.9, SA(-1.2, 1.6, 2.0), SA(-1.0, 1.28, 0), 56],
    [9.6, SA(1.5, 1.6, 2.1), SA(1.5, 1.28, 0), 56], [11.0, SA(1.6, 1.58, 1.9), SA(1.6, 1.32, 0), 56], [11.8, SA(3.0, 0.7, 2.5), SA(3.3, 4.5, -6), 64], [12.9, SA(3.0, 0.8, 1.5), SA(3.3, 2.4, -6), 62],
    [13.5, SA(2.5, 1.9, -2.3), SA(2.0, 1.85, -6), 54], [14.8, SA(2.4, 1.95, -2.0), SA(2.0, 1.9, -6), 52], [16.4, SA(3.5, 2.3, 6.0), SA(3.5, 2.1, -6), 62], [16.8, SA(3.5, 2.35, 6.4), SA(3.5, 2.1, -6), 62]],
    focus: (t) => t < 9.3 ? SA(-1.5, 1.45, 0) : t < 11.4 ? SA(1.5, 1.45, 0) : t < 15 ? SA(2.0, 1.9, -6) : SA(3.5, 1.8, -6) },
  // 3: His friends laughed. Nobody can drink that much soda!
  { id: 3, a: S(16.8), b: S(20.5), set: "room", light: "night", cInf: 8, keys: [
    [16.8, RA(1.4, 1.25, 1.4), RA(-0.6, 0.95, -1.6), 58], [18.3, RA(0.6, 1.15, 0.6), RA(-0.8, 0.9, -1.7), 56], [20.5, RA(-0.2, 1.4, 0.9), RA(-2.0, 1.6, -2.0), 60]],
    focus: (t) => t < 18.4 ? RA(-0.75, 0.95, -1.75) : RA(-1.9, 1.3, -2.0) },
  // 4: But he read the rules. You see, if you were short on points, you could just buy them. Ten cents each.
  { id: 4, a: S(20.5), b: S(26.3), set: "room", light: "night", cInf: 8, keys: [
    [20.5, RA(0.9, 1.4, 0.9), RA(0.2, 1.25, -0.9), 56], [22.2, RA(0.4, 1.35, 0.7), RA(0.1, 1.22, -0.7), 52], [24.2, RA(0.15, 1.3, 0.55), RA(0.05, 1.1, -0.62), 50], [26.3, RA(0.25, 1.33, 0.7), RA(0.1, 1.1, -0.8), 52]],
    focus: () => RA(0.05, 1.22, -0.62) },
  // 5: So seven million points cost seven hundred thousand dollars. The jet was worth over thirty million.
  { id: 5, a: S(26.3), b: S(32.3), set: "room", light: "night", cInf: 8, keys: [
    [26.3, RA(1.0, 1.3, 1.0), RA(0.3, 1.25, -1.0), 56], [29.4, RA(0.8, 1.3, 0.6), RA(0.35, 1.2, -1.0), 54], [30.4, RA(0.4, 1.2, 0.2), RA(1.3, 1.05, -2.45), 54], [32.3, RA(0.7, 1.15, -0.6), RA(1.3, 1.05, -2.45), 50]],
    focus: (t) => t < 29.9 ? RA(0.3, 1.25, -1.0) : RA(1.3, 1.05, -2.42) },
  // 6: It's like a cereal box that lets you buy the factory with pocket change.
  { id: 6, a: S(32.3), b: S(36.2), set: "room", light: "night", cInf: 8, keys: [
    [32.3, RA(-0.1, 1.3, 0.9), RA(-0.45, 1.05, -0.8), 56], [36.2, RA(-0.3, 1.25, 0.35), RA(-0.4, 1.02, -0.8), 50]],
    focus: () => RA(-0.38, 1.15, -0.72) },
  // 7: He found five investors...
  { id: 7, a: S(36.2), b: S(37.65), set: "room", light: "night", cInf: 8, keys: [
    [36.2, RA(-0.2, 1.45, 3.8), RA(-0.4, 1.15, -1.0), 60], [37.65, RA(-0.25, 1.4, 3.2), RA(-0.4, 1.15, -1.0), 58]],
    focus: () => RA(-0.2, 1.2, -0.9) },
  // 8: ...and mailed the company a real check. The company said the jet was a joke.
  { id: 8, a: S(37.65), b: S(42.3), set: "hq", light: "golden", cInf: 8, sun: [150, 22], keys: [
    [37.65, HA(0, 1.5, 3.0), HA(0, 1.25, -1), 60], [38.7, HA(0.2, 1.35, 1.0), HA(0, 0.95, -0.6), 56], [40.1, HA(0.25, 1.3, 0.6), HA(0, 1.0, -0.8), 54],
    [40.9, HA(0.4, 1.4, -0.4), HA(0, 1.55, -2.8), 58], [42.3, HA(0.3, 1.4, -0.9), HA(0, 1.55, -2.8), 56]],
    focus: (t) => t < 40.4 ? HA(0, 0.95, -0.6) : HA(0, 1.35, -2.8) },
  // 9: So he sued. The judge agreed. No reasonable person would believe that.
  { id: 9, a: S(42.3), b: S(47.4), set: "court", light: "golden", cInf: 8, sun: [140, 24], keys: [
    [42.3, CA(0, 1.75, 1.6), CA(0, 1.9, -3), 58], [43.6, CA(0.1, 1.85, 0.4), CA(0.1, 1.95, -3), 56], [44.9, CA(0.2, 1.9, -0.6), CA(0.1, 1.95, -3), 54],
    [45.7, CA(-0.2, 1.5, 2.4), CA(-0.7, 1.3, 0), 58], [47.4, CA(-0.35, 1.45, 2.0), CA(-0.8, 1.3, 0), 54]],
    focus: (t) => t < 45.4 ? CA(0, 1.95, -3) : CA(-0.9, 1.25, 0) },
  // 10: Then they changed the commercial. The jet now cost seven hundred million points. Plus two new words: just kidding.
  { id: 10, a: S(47.4), b: TOTAL, set: "room", light: "night", cInf: 7, keys: [
    [47.4, RA(0.6, 1.2, 0.8), RA(1.2, 1.0, -2.42), 56], [49.4, RA(1.1, 1.12, 0.1), RA(1.3, 1.02, -2.42), 54], [51.8, RA(1.25, 1.08, -0.35), RA(1.3, 1.02, -2.42), 54],
    [53.2, RA(-0.6, 1.1, 0.4), RA(0.5, 1.0, -2.2), 56], [55.4, RA(-0.55, 1.08, 0.2), RA(0.62, 1.0, -2.2), 54]],
    focus: (t) => t < 52.4 ? RA(1.3, 1.05, -2.42) : RA(0.1, 1.0, -1.75) },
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
const KICKS: [number, number][] = [[S(T.agreed), 0.7], [S(T.joke), 0.4], [S(T.landed), 0.6], [S(T.kidding), 0.4]];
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
