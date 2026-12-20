// "The Emu War": continuous camera acts joined by whip pans (same engine as the Eiffel short).
// Timed to emu/voice/words.json (voice 1.08x). Sets: the wheat farm (origin), the dam at sunset, the dirt road.
export const FPS = 30;
export const TOTAL = 1758; // 58.6 s: voice ends at 57.56 s
export type V3 = [number, number, number];
export type Light = "day" | "golden" | "night";
export type SetName = "farm" | "dam" | "road";

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const lerp3 = (a: V3, b: V3, t: number): V3 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];

export const FARM: V3 = [0, 0, 0];
export const DAM: V3 = [500, 0, 0];
export const ROAD: V3 = [-500, 0, 0];
const at = (o: V3) => (x: number, y: number, z: number): V3 => [o[0] + x, o[1] + y, o[2] + z];
export const FA = at(FARM), DA = at(DAM), RO = at(ROAD);

export const T = {
  won: 4.2, emus: 9.4, eat: 11.9, help: 13.6, major: 16.1, two: 16.8, guns: 17.7, bullets: 18.8, quote: 20.35,
  plans: 21.8, split: 25.4, marbles: 28.9, ambush: 31.8, walkin: 34.2, fire: 36.7, jam: 38.7, truck: 39.7,
  outrun: 41.6, count: 47.7, per: 49.2, salute: 51.0, still: 55.7,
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

export const ACTS: Act[] = [
  // A: Australia sent soldiers with machine guns to fight an army of birds. And the birds won.
  { id: 1, a: 0, b: S(5.4), set: "farm", light: "golden", cInf: 10, keys: [
    [0, FA(0.8, 1.05, 3.0), FA(-0.6, 1.3, 0), 66], [2.6, FA(0.3, 1.1, 4.0), FA(1.4, 1.3, -2), 68],
    [4.1, FA(-0.1, 1.0, 3.0), FA(0.2, 1.2, 0.2), 64], [5.4, FA(-0.4, 1.0, 2.4), FA(0.1, 1.2, 0.2), 60]] },
  // B: You see, after the war, farmers were given land to grow wheat. Then twenty thousand emus showed up ...
  { id: 2, a: S(5.4), b: S(13.1), set: "farm", light: "day", cInf: 8, keys: [
    [5.4, FA(6, 1.0, 14), FA(6, 1.6, 8), 62], [8.0, FA(5.2, 0.9, 11.4), FA(6, 1.5, 8), 60],
    [9.4, FA(4.0, 1.2, 12.5), FA(0, 2.0, -6), 66], [11.6, FA(3.2, 0.8, 10.5), FA(1.5, 1.1, 5), 64],
    [13.1, FA(3.6, 0.7, 9.6), FA(1.8, 1.1, 5.2), 60]] },
  // C: So the farmers asked the army for help. The army sent a major, two soldiers ... "This will take a few days."
  { id: 3, a: S(13.1), b: S(23.6), set: "farm", light: "day", cInf: 9, keys: [
    [13.1, FA(9.6, 1.0, 11.5), FA(8, 1.5, 6), 62], [15.4, FA(10.5, 0.9, 10.5), FA(11, 1.3, 6.5), 64],
    [18.9, FA(12.4, 0.8, 10.2), FA(12.4, 1.3, 6.4), 66], [20.3, FA(11.4, 0.8, 8.6), FA(11.2, 1.55, 6.5), 58],
    [21.8, FA(11.0, 0.9, 8.3), FA(11.8, 1.2, 6.8), 58], [23.6, FA(12.2, 0.7, 8.4), FA(12.8, 1.2, 6.6), 62]] },
  // D: The emus had other plans. Every time the soldiers got close, the flock split ... marbles you just dropped.
  { id: 4, a: S(23.6), b: S(31.6), set: "farm", light: "day", cInf: 6, keys: [
    [23.6, FA(-4.6, 1.3, 7.2), FA(-6, 1.1, 0), 64], [26.0, FA(-4.2, 2.6, 6.0), FA(-6, 0.6, -1.5), 68],
    [28.8, FA(-5.4, 0.8, 4.2), FA(-6.2, 1.2, 1.5), 62], [31.6, FA(-6.0, 0.7, 3.4), FA(-6.4, 0.6, 1.4), 58]] },
  // E: So the major set up an ambush at a dam. A thousand emus walked right into it. The gun took down twelve birds... and jammed.
  { id: 5, a: S(31.6), b: S(39.4), set: "dam", light: "golden", cInf: 9, keys: [
    [31.6, DA(-3.4, 1.1, 4.0), DA(-1.4, 1.2, 0), 64], [34.0, DA(-2.6, 1.2, 3.2), DA(5, 1.0, -6), 66],
    [36.6, DA(-2.4, 1.05, 2.4), DA(-0.4, 1.0, -0.4), 62], [38.6, DA(-1.9, 1.05, 2.0), DA(-0.8, 1.1, 0), 58],
    [39.4, DA(-1.7, 1.1, 1.8), DA(-0.8, 1.15, 0), 56]] },
  // F: They even put a gun on a truck. But the emus outran the truck, and the bumpy road made it impossible to aim.
  { id: 6, a: S(39.4), b: S(45.4), set: "road", light: "day", cInf: 6, keys: [
    [39.4, RO(-8.5, 1.6, 7.5), RO(-8.6, 1.5, 0), 64], [41.6, RO(3.5, 1.6, 7.5), RO(4.2, 1.5, 0), 66], [45.4, RO(21.5, 1.6, 7.5), RO(24, 1.5, 0), 66]] },
  // G: After a month, they had used almost ten thousand bullets. About ten bullets per bird.
  { id: 7, a: S(45.4), b: S(51.0), set: "farm", light: "golden", cInf: 10, keys: [
    [45.4, FA(-14, 3.0, 8), FA(-18, 0.8, 2), 62], [48.0, FA(-15.4, 1.0, 5.0), FA(-18, 1.0, 2), 64], [51.0, FA(-16.6, 1.0, 3.8), FA(-17.6, 1.4, 2.2), 58]] },
  // H: The major said that with soldiers like these emus, he could beat any army in the world.
  { id: 8, a: S(51.0), b: S(55.6), set: "farm", light: "golden", cInf: 8, keys: [
    [51.0, FA(18, 0.6, 9), FA(20, 1.3, 2), 64], [53.6, FA(20.5, 0.7, 8.4), FA(20.5, 1.3, 2), 66], [55.6, FA(22, 0.8, 7.6), FA(21, 1.4, 2), 62]] },
  // I: And the emus? They're still there.
  { id: 9, a: S(55.6), b: TOTAL, set: "farm", light: "golden", cInf: 4, keys: [
    [55.6, FA(0.5, 0.8, 1.6), FA(0, 1.35, 0), 56], [57.0, FA(0.9, 1.6, 4.2), FA(0, 1.4, -4), 62], [58.6, FA(1.2, 3.4, 7.5), FA(0, 1.0, -8), 66]] },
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
const KICKS: [number, number][] = [[S(T.fire), 0.5], [S(T.fire + 0.3), 0.5], [S(T.jam), 0.8], [S(T.split), 0.6]];
export const kickAt = (f: number) => {
  let k = 0;
  for (const [f0, a] of KICKS) { const d = f - f0; if (d >= 0 && d < 7) k += a * (1 - d / 7) * (d % 2 ? -1 : 1); }
  return k;
};
export type Cam = { pos: V3; look: V3; fov: number; roll: number };
export const camAt = (id: number, f: number): Cam => {
  const s = ACTS[id - 1], fe = Math.min(Math.max(f, s.a), s.b - 1), t = fe / FPS;
  const [, pos0, look0, fov] = pathAt(s.keys, t);
  // the truck ride shakes the camera
  const bump = id === 6 ? 0.05 * Math.sin(t * 23) + 0.03 * Math.sin(t * 37) : 0;
  const pos: V3 = [pos0[0], pos0[1] + bump, pos0[2]];
  const w = whipAt(f) * WHIP_A, dx = look0[0] - pos[0], dz = look0[2] - pos[2];
  const look: V3 = [pos[0] + dx * Math.cos(w) - dz * Math.sin(w), look0[1] + bump, pos[2] + dx * Math.sin(w) + dz * Math.cos(w)];
  const k = kickAt(f) * 0.03, breathe = 0.012 * Math.sin(t * 1.7);
  return { pos: [pos[0], pos[1] + breathe, pos[2]], look: [look[0] + k, look[1] + k * 0.6, look[2]], fov, roll: k * 0.02 + w * 0.08 + bump * 0.3 };
};
export const dofAt = (f: number) => ({ cInf: actAt(f).cInf, focus: undefined as undefined | ((f: number) => V3) });
