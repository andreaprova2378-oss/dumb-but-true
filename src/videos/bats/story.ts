// "The Bat Bomb" (WWII bat bomb, Carlsbad base fire 1943): jet engine, free Kokoro voice (am_michael).
// Sets: the dentist's office (OFFICE), the bat cave (CAVE), the wood-and-paper town (TOWN), the army lab hut (LAB), the desert test base (BASE).
export const FPS = 30;
export const TOTAL = 1705; // picture timeline (first voice take); Bats.tsx warps the final voice onto it
export type V3 = [number, number, number];
export type Light = "day" | "golden" | "night";
export type SetName = "office" | "cave" | "town" | "lab" | "base";

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const lerp3 = (a: V3, b: V3, t: number): V3 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];

export const OFFICE: V3 = [0, 0, 0];
export const CAVE: V3 = [300, 0, 0];
export const TOWN: V3 = [600, 0, 0];
export const LAB: V3 = [900, 0, 0];
export const BASE: V3 = [1200, 0, 0];
const at = (o: V3) => (x: number, y: number, z: number): V3 => [o[0] + x, o[1] + y, o[2] + z];
export const OA = at(OFFICE), CA = at(CAVE), TA = at(TOWN), LA = at(LAB), BA = at(BASE);

export const T = {
  strap: 1.8, bats: 3.3, dentist: 4.4, seen: 5.6, millions: 6.4, crazy: 8.0, but: 9.2, wrote: 10.3, quote: 11.0, nut: 12.0,
  see: 12.4, wood: 14.5, paper: 15.0, hide: 16.7, roofs: 17.3, pack: 18.2, thousand: 18.6, bomb: 20.4, drop: 21.1, chute: 21.7,
  opens: 22.4, fly: 23.6, attics: 24.3, each: 25.2, firebomb: 26.5, timer: 27.4, like: 28.2, candles: 29.6, cfly: 30.5,
  keep: 31.2, fridge: 33.6, then: 34.5, base1: 35.8, left: 36.7, open: 37.4, armed: 38.4, woke: 38.9, flew: 40.1, base2: 41.1,
  hid: 42.0, tank: 42.8, hangar: 43.7, fire: 44.4, barracks: 45.4, even: 46.2, car: 47.3, project: 48.0, million: 48.9,
  cancelled: 50.6, only: 52.1, burned: 53.5, was: 54.7, own: 55.2, end: 55.9,
};

export type Pop = [number, number, string, number, string];
export const POPS: Pop[] = [
  [0.25, 3.9, "A BAT BOMB?!", 0.13, "#ff6a5a"],
  [6.4, 7.8, "MILLIONS", 0.15, "#ffd23a"],
  [8.0, 9.1, "CRAZY?", 0.15, "#ff6a5a"],
  [13.6, 15.6, "WOOD + PAPER", 0.15, "#ffd23a"],
  [18.6, 20.3, "1,000 BATS", 0.12, "#ffd23a"],
  [26.4, 27.4, "TINY FIREBOMB", 0.15, "#ff6a5a"],
  [27.4, 28.2, "+ TIMER", 0.15, "#ffd23a"],
  [37.2, 38.3, "OOPS.", 0.15, "#ffd23a"],
  [43.7, 44.9, "HANGAR!", 0.15, "#ff6a5a"],
  [45.4, 46.2, "BARRACKS!", 0.15, "#ff6a5a"],
  [46.4, 47.8, "EVEN HIS CAR!", 0.15, "#ff6a5a"],
  [48.7, 50.4, "$2,000,000", 0.15, "#9fe07a"],
  [50.6, 51.8, "CANCELLED", 0.15, "#ff6a5a"],
  [54.7, 56.9, "TARGET HIT:", 0.12, "#ffd23a"],
  [55.1, 56.9, "OWN BASE", 0.19, "#ff6a5a"],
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

// shared positions (cast.ts uses them too)
export const P = {
  dentist: OA(0.25, 0, -1.05), patient: OA(-1.0, 0.36, -1.85), bat1: OA(0.48, 1.27, -0.8), letter: OA(0.3, 1.37, -0.78),
  caveDoc: CA(0.2, 0, -0.6),
  eave: TA(0, 1.95, -0.72), can0: TA(0, 26, -7),
  bench: LA(0, 0.92, -1.5), cake: LA(-0.55, 0.92, -1.45), fridge: LA(1.7, 0.95, -2.2), soldier: LA(0.75, 0, -2.25),
  hut: BA(-2, 0, -2), tank: BA(-5, 0, -4.5), hangar: BA(-9, 0, -15), barracks: BA(4, 0, -10), car: BA(5, 0, 0.6), general: BA(6.35, 0, 1.3),
};

export const ACTS: Act[] = [
  // 1: He wanted to win a war... by strapping tiny bombs to bats.  (frame 0 = the bat with its bomb, then pull back to the proud dentist)
  { id: 1, a: 0, b: S(4.0), set: "office", light: "night", cInf: 7, keys: [
    [0, OA(0.45, 1.32, 0.22), OA(0.42, 1.3, -0.9), 56], [1.0, OA(0.45, 1.32, 0.12), OA(0.42, 1.3, -0.9), 55], [2.0, OA(0.9, 1.4, 1.5), OA(-0.1, 1.15, -1.3), 58], [4.0, OA(0.75, 1.35, 1.2), OA(-0.1, 1.15, -1.3), 56]],
    focus: (t) => t < 1.4 ? P.bat1 : OA(0.2, 1.2, -1.0) },
  // 2: He was a dentist who had just seen a cave with millions of bats.
  { id: 2, a: S(4.0), b: S(7.9), set: "cave", light: "night", cInf: 8, keys: [
    [4.0, CA(1.2, 1.4, 2.6), CA(0.2, 1.1, -0.6), 58], [5.6, CA(0.9, 1.2, 1.8), CA(0.0, 2.2, -3.0), 62], [6.4, CA(0.7, 1.0, 1.6), CA(0, 4.0, -5), 66], [7.9, CA(0.6, 1.0, 2.2), CA(0, 3.6, -6), 68]],
    focus: (t) => t < 5.4 ? CA(0.2, 1.3, -0.6) : CA(0, 4.6, -4.5) },
  // 3: It sounded crazy. But the President wrote back: "This man is not a nut."
  { id: 3, a: S(7.9), b: S(12.4), set: "office", light: "night", cInf: 8, keys: [
    [7.9, OA(-0.1, 1.3, 0.9), OA(-0.6, 1.05, -1.6), 56], [9.2, OA(0.2, 1.3, 0.8), OA(-0.2, 1.15, -1.4), 56], [10.4, OA(0.45, 1.35, 0.45), OA(0.3, 1.25, -1.0), 54],
    [11.0, OA(0.3, 1.3, -0.05), OA(0.3, 1.3, -0.78), 54], [12.4, OA(0.3, 1.3, -0.12), OA(0.3, 1.3, -0.78), 52]],
    focus: (t) => t < 9.2 ? P.patient : t < 10.6 ? OA(0.25, 1.25, -1.0) : P.letter },
  // 4: You see, enemy cities were built of wood and paper. And bats love to hide under roofs.
  { id: 4, a: S(12.4), b: S(18.0), set: "town", light: "golden", cInf: 9, sun: [130, 14], keys: [
    [12.4, TA(-4, 8, 10), TA(0, 1.5, -8), 62], [14.4, TA(1.5, 3.2, 3.5), TA(0, 1.8, -6), 58], [15.8, TA(0.4, 1.7, 1.4), TA(0.1, 1.95, -0.7), 56], [18.0, TA(0.15, 1.55, 0.6), TA(0, 1.95, -0.72), 54]],
    focus: (t) => t < 15.4 ? TA(0, 2, -4) : P.eave },
  // 5: So pack a thousand sleeping bats into one bomb. Drop it, a parachute opens, and the bats fly into the attics.
  { id: 5, a: S(18.0), b: S(25.0), set: "town", light: "night", cInf: 9, keys: [
    [18.0, TA(0, 21, 1.5), TA(0, 24.5, -7), 58], [20.4, TA(0, 17, 1.5), TA(0, 19.5, -7), 58], [21.7, TA(0, 13, 2.5), TA(0, 13.8, -7), 58], [22.6, TA(0, 11, 4.5), TA(0, 12.6, -7), 64],
    [23.6, TA(0, 9, 8), TA(0, 4, -7), 62], [25.0, TA(0, 7.5, 7), TA(0, 2.8, -7), 60]],
    focus: (t) => t < 23.2 ? TA(0, 13, -7) : TA(0, 3, -7) },
  // 6: Each one carries a tiny firebomb with a timer. Like a thousand birthday candles that can fly.
  { id: 6, a: S(25.0), b: S(31.1), set: "lab", light: "night", cInf: 8, keys: [
    [25.0, LA(0.05, 1.04, -0.92), LA(0, 1.02, -1.5), 54], [27.8, LA(0.03, 1.0, -1.08), LA(0, 1.0, -1.5), 50], [28.6, LA(-0.35, 1.2, 0.2), LA(-0.4, 1.05, -1.5), 58], [31.1, LA(-0.35, 1.3, 0.45), LA(-0.4, 1.15, -1.5), 60]],
    focus: (t) => t < 28.2 ? LA(0, 1.07, -1.5) : LA(-0.4, 1.3, -1.5) },
  // 7: To keep them asleep, the army kept them in the fridge.
  { id: 7, a: S(31.1), b: S(34.4), set: "lab", light: "night", cInf: 8, keys: [
    [31.1, LA(0.9, 1.4, 0.4), LA(1.5, 1.05, -2.2), 58], [33.0, LA(1.35, 1.25, -0.5), LA(1.7, 1.0, -2.2), 56], [34.4, LA(1.5, 1.2, -0.85), LA(1.7, 0.98, -2.2), 54]],
    focus: () => P.fridge },
  // 8: Then, at a desert test base, someone left a door open. The armed bats woke up... and flew right into the base.
  { id: 8, a: S(34.4), b: S(41.6), set: "base", light: "golden", cInf: 9, sun: [120, 12], keys: [
    [34.4, BA(1, 5, 14), BA(-1, 1.5, -6), 60], [35.8, BA(0.5, 2.6, 7), BA(-1.6, 1.2, -2), 58], [37.4, BA(-1.0, 1.5, 2.2), BA(-2, 1.1, -1.8), 58],
    [38.9, BA(-1.6, 1.25, 0.6), BA(-2, 1.05, -1.8), 56], [39.9, BA(-1.4, 1.3, 1.2), BA(-2, 1.3, -1.8), 60], [41.6, BA(0, 3.5, 7), BA(-1, 3.2, -6), 64]],
    focus: (t) => t < 35.6 ? BA(-1, 1.5, -4) : t < 40.2 ? BA(-2, 1.1, -1.8) : BA(-1, 3, -2) },
  // 9: They hid under a fuel tank. The hangar caught fire. Then the barracks. Even a general's car.
  { id: 9, a: S(41.6), b: S(47.8), set: "base", light: "golden", cInf: 9, sun: [120, 12], keys: [
    [41.6, BA(-4.6, 0.75, 0.6), BA(-5, 0.95, -4.0), 58], [43.3, BA(-4.7, 0.75, -0.2), BA(-5, 0.95, -4.0), 56], [43.7, BA(-9.6, 2.2, 1.8), BA(-9, 2.8, -15), 60], [44.9, BA(-9.3, 2.2, 0.8), BA(-8.8, 2.8, -15), 58],
    [45.3, BA(-0.2, 2.4, 0.5), BA(4.5, 1.5, -10), 58], [46.1, BA(0.3, 2.3, 0.0), BA(5, 1.5, -10), 56], [46.5, BA(6.2, 1.5, 5.2), BA(5.5, 1.0, 0.8), 58], [47.8, BA(6.2, 1.5, 4.6), BA(5.6, 1.0, 0.8), 56]],
    focus: (t) => t < 43.5 ? BA(-5, 0.9, -3.9) : t < 45.1 ? BA(-9, 2.5, -13) : t < 46.3 ? BA(4, 1.5, -8) : BA(5.6, 1.0, 0.9) },
  // 10: The project cost two million dollars... and was cancelled anyway.
  { id: 10, a: S(47.8), b: S(51.9), set: "base", light: "golden", cInf: 8, sun: [140, 10], keys: [
    [47.8, BA(6.9, 1.45, 3.4), BA(6.35, 1.3, 1.3), 56], [51.9, BA(6.75, 1.42, 2.75), BA(6.35, 1.3, 1.3), 52]],
    focus: () => BA(6.35, 1.35, 1.3) },
  // 11: The only thing the bat bomb ever burned down... was its own base.  (the winner: the smug bat on the burnt car)
  { id: 11, a: S(51.9), b: TOTAL, set: "base", light: "golden", cInf: 7, sun: [140, 10], keys: [
    [51.9, BA(3.4, 1.45, 3.0), BA(4.0, 1.15, 0.75), 58], [53.4, BA(3.9, 1.25, 2.1), BA(4.0, 1.13, 0.75), 56], [54.6, BA(3.98, 1.22, 1.85), BA(4.0, 1.13, 0.75), 54], [56.8, BA(3.7, 1.9, 4.2), BA(3.0, 1.6, -4), 60]],
    focus: () => BA(4.0, 1.13, 0.75) },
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
const KICKS: [number, number][] = [[S(T.opens), 0.5], [S(T.fire), 0.6], [S(T.barracks), 0.5], [S(T.car), 0.8], [S(T.cancelled), 0.4]];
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
