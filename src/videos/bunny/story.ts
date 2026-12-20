// "Napoleon vs the Rabbits": continuous camera acts joined by whip pans (engine of the Eiffel/Emu shorts).
// Timed to bunny/voice/words.json (voice 1.05x). Sets: the château lawn (origin) and a farmyard (the flashback).
export const FPS = 30;
export const TOTAL = 1635; // 54.5 s: voice ends at 53.33 s
export type V3 = [number, number, number];
export type Light = "day" | "golden" | "night";
export type SetName = "lawn" | "yard";

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const lerp3 = (a: V3, b: V3, t: number): V3 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];

export const LAWN: V3 = [0, 0, 0];
export const YARD: V3 = [300, 0, 0];
const at = (o: V3) => (x: number, y: number, z: number): V3 => [o[0] + x, o[1] + y, o[2] + z];
export const LA = at(LAWN), YA = at(YARD);

export const T = {
  party: 7.2, breakfast: 8.4, hunt: 9.7, problem: 11.6, none: 12.8, bought: 14.7, open: 17.3, gun: 18.9, pause: 20.3,
  charge: 21.3, food: 28.3, lunch: 32.2, boots: 33.6, legs: 34.9, whips: 36.6, retreat: 39.5, split: 41.8, behind: 43.8,
  jump: 45.5, leave: 47.6, hat: 51.6, bunnies: 52.4,
};

export type Key = [number, V3, V3, number];
export type Act = { id: number; a: number; b: number; set: SetName; light: Light; cInf: number; keys: Key[] };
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

/** Napoleon's run in the hook: from the cages toward the camera */
export const runZ = (t: number) => lerp(-4, 1.2, t / 4.4);

export const ACTS: Act[] = [
  // A: The greatest general in Europe was chased off a field by an army of bunnies.
  { id: 1, a: 0, b: S(4.4), set: "lawn", light: "day", cInf: 9, keys: [
    [0, LA(0.6, 1.0, -1.6), LA(0, 1.25, -5), 64], [2.2, LA(0.4, 0.9, 1.0), LA(0, 1.2, -2.6), 66], [4.4, LA(0.2, 0.85, 3.4), LA(0, 1.15, 0.5), 64]] },
  // B: He had just signed a peace treaty, so his chief of staff threw him a party. Breakfast, and a rabbit hunt.
  { id: 2, a: S(4.4), b: S(10.6), set: "lawn", light: "day", cInf: 10, keys: [
    [4.4, LA(10, 1.4, 2.0), LA(7, 1.3, -3), 62], [7.2, LA(8.4, 1.2, 0.4), LA(6.6, 1.35, -3.2), 60],
    [8.4, LA(7.6, 1.15, -1.8), LA(6.2, 1.0, -3.6), 56], [10.6, LA(6.0, 1.2, -1.0), LA(5.2, 1.5, -3.6), 60]] },
  // C: There was just one problem. There were no rabbits.
  { id: 3, a: S(10.6), b: S(14.0), set: "lawn", light: "day", cInf: 6, keys: [
    [10.6, LA(2.4, 1.1, 1.0), LA(1.4, 1.4, -2.6), 60], [12.6, LA(1.6, 1.4, 0.6), LA(0, 0.6, -8), 64], [14.0, LA(1.2, 1.3, 0.2), LA(-1, 0.7, -8), 66]] },
  // D: So his men bought hundreds of them from local farmers.
  { id: 4, a: S(14.0), b: S(17.0), set: "lawn", light: "day", cInf: 9, keys: [
    [14.0, LA(-9, 1.0, -3), LA(-6, 1.2, -8), 62], [17.0, LA(-6.5, 1.1, -4.4), LA(-4.6, 1.0, -8), 60]] },
  // E: The cages opened. The emperor raised his gun. And the rabbits... ran straight at him.
  { id: 5, a: S(17.0), b: S(22.6), set: "lawn", light: "day", cInf: 8, keys: [
    [17.0, LA(0.5, 0.5, -6.0), LA(0, 0.4, -9), 64], [18.6, LA(0.8, 1.0, 1.4), LA(0, 1.5, -1), 62],
    [20.2, LA(0.5, 1.2, 0.9), LA(0, 1.55, -1), 56], [21.2, LA(0.3, 0.35, -2.6), LA(0, 1.1, 0), 66], [22.6, LA(0.2, 0.3, -1.9), LA(0, 1.2, 0), 68]] },
  // F: You see, these weren't wild rabbits. They were farm rabbits. Every day, a human walked up ... with lunch.
  { id: 6, a: S(22.6), b: S(33.1), set: "yard", light: "golden", cInf: 9, keys: [
    [22.6, YA(3.0, 1.2, 3.2), YA(0, 0.9, 0), 64], [25.0, YA(1.8, 0.9, 2.4), YA(0, 0.6, 0), 62],
    [28.3, YA(0.9, 0.7, 2.0), YA(-0.2, 0.9, -0.2), 60], [30.0, YA(-0.6, 0.35, 1.6), YA(0, 1.2, -1), 66], [33.1, YA(-0.9, 0.35, 1.3), YA(0, 1.3, -1), 64]] },
  // G: They swarmed his boots. They climbed his legs. His men swung their whips ... "Retreat! To the carriage!"
  { id: 7, a: S(33.1), b: S(41.0), set: "lawn", light: "day", cInf: 9, keys: [
    [33.1, LA(0.5, 0.45, 1.6), LA(0, 0.4, 0), 62], [34.9, LA(0.6, 0.9, 1.9), LA(0, 0.9, 0), 62],
    [36.6, LA(2.2, 1.1, 3.0), LA(0.3, 1.2, 0), 66], [39.4, LA(0.6, 1.1, 1.6), LA(0, 1.5, 0), 56], [41.0, LA(0.2, 1.0, 1.2), LA(-0.6, 1.45, 0), 54]] },
  // H: The rabbits split in two, went around his guards, and attacked from behind. Some even jumped into the carriage.
  { id: 8, a: S(41.0), b: S(47.6), set: "lawn", light: "day", cInf: 7, keys: [
    [41.0, LA(-2, 6.5, 6), LA(-3, 0, -0.5), 62], [43.8, LA(-4, 2.4, 4.4), LA(-5, 0.6, 0.5), 64], [45.4, LA(-3.5, 1.6, 8.5), LA(-8, 1.3, 2.6), 62], [47.6, LA(-3.8, 1.5, 8.0), LA(-8.2, 1.5, 2.6), 58]] },
  // I: According to one of his own generals, the man who conquered Europe had to leave the field... to the bunnies.
  { id: 9, a: S(47.6), b: TOTAL, set: "lawn", light: "golden", cInf: 7, keys: [
    [47.6, LA(-3, 1.0, 6), LA(-9, 1.4, 1), 62], [50.4, LA(-1.5, 0.8, 4.6), LA(-12, 1.6, 2), 62],
    [51.6, LA(0.6, 0.45, 1.6), LA(0, 0.45, 0), 58], [54.5, LA(0.35, 0.42, 0.75), LA(0, 0.45, 0), 50]] },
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
const KICKS: [number, number][] = [[S(T.open), 0.5], [S(T.charge), 0.8], [S(T.retreat), 0.8], [S(T.jump), 0.6]];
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
export const dofAt = (f: number) => ({ cInf: actAt(f).cInf, focus: undefined as undefined | ((f: number) => V3) });
