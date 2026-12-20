// "The Man Who Sold the Eiffel Tower": continuous camera acts (Ricks-style), joined by whip pans instead of cuts.
// Each act is ONE camera path through keyframes (time, pos, look, fov) snapped to the voice (eiffel/voice/words.json,
// voice 1.12x). Five sets far apart: Paris at night/day, hotel suite, station, (hotel again for the ending).
export const FPS = 30;
export const TOTAL = 1830; // 61.0 s: voice ends at 60.0 s
export type V3 = [number, number, number];
export type Light = "day" | "golden" | "night";
export type SetName = "paris" | "hotel" | "station";

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const lerp3 = (a: V3, b: V3, t: number): V3 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];

export const PARIS: V3 = [0, 0, 0];
export const HOTEL: V3 = [-500, 0, 0];
export const STATION: V3 = [500, 0, 0];
const at = (o: V3) => (x: number, y: number, z: number): V3 => [o[0] + x, o[1] + y, o[2] + z];
export const PA = at(PARIS), HO = at(HOTEL), ST = at(STATION);
export const TOWER: V3 = PA(0, 0, -70);

export const T = {
  shake: 1.2, sold: 1.6, pink: 3.1, rust: 6.8, ugly: 8.4, paper: 9.75, letters: 13.3, quote1: 18.0, tons: 21.2, shh: 24.4,
  newb: 26.0, sus: 29.1, quote2: 30.95, genius: 34.0, bribe: 35.4, fake: 38.0, real: 40.4, pay: 42.7, tower: 44.0,
  train: 45.0, alone: 48.3, back: 51.2, sold2: 54.3, police: 56.5, card: 58.6,
};

export type Key = [number, V3, V3, number]; // time (s), camera pos, look-at, fov
export type Act = { id: number; a: number; b: number; set: SetName; light: Light; cInf: number; keys: Key[] };
const S = (t: number) => Math.round(t * FPS);

/** piecewise path through the keys: mostly linear with a little ease, so the camera never stops and never overshoots */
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
  // A: He sold the Eiffel Tower for scrap metal, and the buyer was too embarrassed to call the police.
  { id: 1, a: 0, b: S(4.7), set: "paris", light: "night", cInf: 12, keys: [
    [0, PA(1.15, 0.75, 1.55), PA(0.35, 1.55, 0), 64], [1.6, PA(0.4, 0.8, 1.95), PA(-0.05, 1.45, 0), 66],
    [3.2, PA(-0.7, 0.85, 1.6), PA(-0.6, 1.5, 0.15), 64], [4.7, PA(-0.95, 0.9, 1.25), PA(-0.65, 1.5, 0.15), 62]] },
  // B: You see, back then, the tower was rusting, and lots of Parisians thought it was ugly. Newspapers said ...
  { id: 2, a: S(4.7), b: S(12.4), set: "paris", light: "golden", cInf: 8, keys: [
    [4.7, PA(7, 0.8, -14), PA(0, 28, -70), 62], [6.9, PA(5, 1.0, -30), PA(0, 20, -70), 64],
    [8.3, PA(2.6, 1.0, -48.2), PA(1.2, 1.6, -52), 64], [9.7, PA(1.6, 1.1, -48.4), PA(0.7, 1.5, -50.6), 62],
    [12.4, PA(1.15, 1.2, -48.9), PA(0.65, 1.45, -50.6), 58]] },
  // C: So he printed fake government letters, and invited six scrap dealers to the fanciest hotel in Paris.
  { id: 3, a: S(12.4), b: S(17.9), set: "hotel", light: "night", cInf: 12, keys: [
    [12.4, HO(-3.0, 1.05, 2.4), HO(-4.6, 1.15, 0.2), 64], [14.6, HO(-3.6, 0.95, 1.6), HO(-4.6, 1.2, 0.2), 64],
    [15.9, HO(-2.4, 1.0, 1.8), HO(-1.0, 2.6, -3.6), 66], [17.9, HO(-1.4, 0.9, 2.6), HO(0.6, 2.4, -3.8), 68]] },
  // D: "Gentlemen, the city is tearing the tower down..." One dealer was new in town ... "Why ... such a hurry?"
  { id: 4, a: S(17.9), b: S(32.95), set: "hotel", light: "night", cInf: 12, keys: [
    [17.9, HO(4.6, 1.15, 1.3), HO(3.4, 1.65, -0.4), 62], [20.1, HO(4.2, 1.1, 1.0), HO(3.4, 1.7, -0.4), 60],
    [21.4, HO(2.6, 1.0, 1.5), HO(1.0, 1.3, -1.0), 66], [23.2, HO(1.6, 0.95, 1.6), HO(0.2, 1.3, -1.0), 66],
    [24.5, HO(4.3, 1.1, 1.0), HO(3.4, 1.7, -0.4), 60], [25.9, HO(0.4, 1.0, 1.3), HO(-1.55, 1.3, -1.0), 64],
    [28.3, HO(-0.4, 1.0, 0.9), HO(-1.55, 1.35, -1.0), 60], [30.0, HO(-0.75, 1.05, 0.55), HO(-1.55, 1.4, -1.0), 58],
    [32.95, HO(-0.95, 1.1, 0.35), HO(-1.55, 1.42, -1.0), 56]] },
  // E: So the con man did something genius. He asked for a bribe. Think about it ... Only a real, greedy one would.
  { id: 5, a: S(32.95), b: S(42.4), set: "hotel", light: "night", cInf: 12, keys: [
    [32.95, HO(4.8, 1.0, 1.1), HO(3.4, 1.7, -0.4), 62], [35.2, HO(4.3, 1.05, 0.8), HO(3.4, 1.6, -0.4), 58],
    [37.0, HO(3.2, 1.2, 1.9), HO(2.7, 2.0, -0.5), 64], [39.6, HO(2.4, 1.2, 1.9), HO(2.6, 2.0, -0.5), 64],
    [41.0, HO(0.2, 1.0, 1.0), HO(-1.55, 1.35, -1.0), 62], [42.4, HO(-0.3, 1.0, 0.7), HO(-1.55, 1.4, -1.0), 58]] },
  // F: The dealer paid the bribe, paid for the tower, and that same day, the con man was on a train ... too embarrassed
  { id: 6, a: S(42.4), b: S(51.0), set: "station", light: "night", cInf: 12, keys: [
    [42.4, ST(3.0, 0.9, 1.4), ST(1.4, 1.5, -1.0), 64], [44.4, ST(2.4, 0.9, 1.1), ST(1.5, 1.6, -1.2), 62],
    [45.6, ST(3.2, 1.2, 3.0), ST(3.6, 1.7, -1.4), 64], [47.8, ST(7.5, 1.2, 3.0), ST(9.4, 1.7, -1.4), 64],
    [48.6, ST(2.0, 1.0, 1.4), ST(0.8, 1.45, -0.6), 62], [51.0, ST(1.2, 1.15, 0.45), ST(0.8, 1.45, -0.6), 54]] },
  // G: So a few months later, the con man came back to Paris... and sold the Eiffel Tower again.
  { id: 7, a: S(51.0), b: S(56.0), set: "paris", light: "night", cInf: 10, keys: [
    [51.0, PA(0.4, 0.8, 3.6), PA(0, 1.6, -2), 62], [53.0, PA(0.9, 0.7, 2.4), PA(0.1, 1.6, -0.4), 64],
    [54.4, PA(0.3, 0.75, 2.0), PA(-0.15, 1.5, 0), 66], [56.0, PA(-0.3, 0.8, 2.3), PA(-0.2, 1.6, 0), 68]] },
  // H: This time, the buyer called the police. But he was already gone.
  { id: 8, a: S(56.0), b: TOTAL, set: "hotel", light: "night", cInf: 12, keys: [
    [56.0, HO(-1.6, 1.0, 2.8), HO(-5.4, 1.5, 0.4), 64], [57.8, HO(-0.6, 1.0, 2.4), HO(-3.0, 1.4, 0.2), 64],
    [59.2, HO(1.4, 1.0, 1.6), HO(1.6, 0.95, -0.2), 60], [61.0, HO(1.6, 1.08, 0.75), HO(1.6, 1.0, -0.2), 52]] },
];

/** whip pans at every act change: camera yaws away over 4 frames, the next act yaws in from the other side */
const WHIP_F = 4, WHIP_A = 0.55;
export const whipAt = (f: number) => {
  for (const a of ACTS) {
    if (a.id === 1) continue;
    const d = f - a.a;
    if (d >= -WHIP_F && d < 0) return ((d + WHIP_F + 1) / WHIP_F) ** 2;            // 0 -> 1 leaving
    if (d >= 0 && d < WHIP_F) return -(((WHIP_F - d) / (WHIP_F + 1)) ** 2);           // -1 -> 0 arriving
  }
  return 0;
};
export const actAt = (f: number) => ACTS.find((s) => f >= s.a && f < s.b) ?? ACTS[ACTS.length - 1];
export const SHOTS = ACTS;
export const layersAt = (f: number) => [{ id: actAt(f).id, alpha: 1 }];
export const FLASH_AT = -100;

const KICKS: [number, number][] = [[S(T.sold), 0.8], [S(T.sold2), 0.9], [S(T.police), 0.8], [S(T.genius), 0.4]];
export const kickAt = (f: number) => {
  let k = 0;
  for (const [f0, a] of KICKS) { const d = f - f0; if (d >= 0 && d < 7) k += a * (1 - d / 7) * (d % 2 ? -1 : 1); }
  return k;
};
export type Cam = { pos: V3; look: V3; fov: number; roll: number };
export const camAt = (id: number, f: number): Cam => {
  const s = ACTS[id - 1], fe = Math.min(Math.max(f, s.a), s.b - 1), t = fe / FPS;
  const [, pos, look0, fov] = pathAt(s.keys, t);
  // whip: swing the look point around the camera
  const w = whipAt(f) * WHIP_A, dx = look0[0] - pos[0], dz = look0[2] - pos[2];
  const look: V3 = [pos[0] + dx * Math.cos(w) - dz * Math.sin(w), look0[1], pos[2] + dx * Math.sin(w) + dz * Math.cos(w)];
  const k = kickAt(f) * 0.03, breathe = 0.012 * Math.sin(t * 1.7);
  return { pos: [pos[0], pos[1] + breathe, pos[2]], look: [look[0] + k, look[1] + k * 0.6, look[2]], fov, roll: k * 0.02 + w * 0.08 };
};
export const dofAt = (f: number) => ({ cInf: actAt(f).cInf, focus: undefined as undefined | ((f: number) => V3) });
