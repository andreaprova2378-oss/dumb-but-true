// "The Rat Tail Bounty" (Hanoi, 1902): first video of the agent house. Pig War engine; free Kokoro voice (am_adam).
// Sets: the colonial street (origin), the bounty office (OFFICE), the sewer (SEWER), the rat farm (FARM).
export const FPS = 30;
export const TOTAL = 1350; // 45.0 s: voice ends at 44.0 s
export type V3 = [number, number, number];
export type Light = "day" | "golden" | "night";
export type SetName = "street" | "office" | "sewer" | "farm";

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const lerp3 = (a: V3, b: V3, t: number): V3 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];

export const STREET: V3 = [0, 0, 0];
export const OFFICE: V3 = [300, 0, 0];
export const SEWER: V3 = [600, 0, 0];
export const FARM: V3 = [900, 0, 0];
const at = (o: V3) => (x: number, y: number, z: number): V3 => [o[0] + x, o[1] + y, o[2] + z];
export const SA = at(STREET), OA = at(OFFICE), WA = at(SEWER), FA = at(FARM);

export const T = {
  worse: 3.2, plague: 4.4, hunters: 7.0, day: 9.3, rats20k: 10.8, easier: 12.0, tail: 15.0, cent: 15.75, nobody: 16.4, easy: 17.73,
  strange: 18.8, norats: 21.1, notails: 22.9, catching: 24.0, cut: 25.3, go: 27.0, baby: 30.0, babyTails: 31.4,
  inspect: 32.6, farms: 35.1, breed: 36.4, cancel: 39.2, cancelled: 40.0, rats: 41.3, keep: 43.1,
};

export type Pop = [number, number, string, number, string];
export const POPS: Pop[] = [
  [3.0, 4.4, "MORE RATS?!", 0.17, "#ff6a5a"],
  [10.4, 11.9, "20,000 RATS", 0.15, "#ffd23a"],
  [10.9, 11.9, "IN 1 DAY", 0.22, "#ffd23a"],
  [15.1, 16.4, "1 TAIL = 1 CENT", 0.17, "#9fe07a"],
  [17.7, 18.7, "EASY MONEY", 0.18, "#9fe07a"],
  [22.9, 23.9, "NO TAILS?!", 0.18, "#ff6a5a"],
  [31.3, 32.5, "NEW TAILS", 0.18, "#ffb3c6"],
  [35.4, 37.4, "RAT FARMS", 0.17, "#ff6a5a"],
  [43.2, 45.0, "RATS: 1", 0.17, "#ffd23a"],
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
  // 1: The government paid people for every rat tail... and made the rat problem worse.
  { id: 1, a: 0, b: S(4.4), set: "street", light: "golden", cInf: 7, sun: [130, 16], keys: [
    [0, SA(0.2, 1.45, 1.6), SA(0, 1.3, -0.4), 60], [2.8, SA(0.1, 1.3, 2.4), SA(0, 1.0, -0.4), 62], [4.4, SA(0.1, 1.6, 3.6), SA(0, 0.9, -0.6), 64]],
    focus: (t) => t < 2.8 ? SA(0, 1.3, -0.4) : SA(0, 0.6, 0) },
  // 2: A city was terrified of the plague, so officials sent hunters into the sewers. In one single day, they killed over 20,000 rats.
  { id: 2, a: S(4.4), b: S(11.9), set: "sewer", light: "night", cInf: 8, keys: [
    [4.4, WA(0, 1.5, 30), WA(0, 1.2, 14), 62], [8.5, WA(0, 1.1, 12), WA(0, 0.8, 4), 62], [10.4, WA(0.2, 1.3, 5.6), WA(0, 0.8, 1.4), 60], [11.9, WA(0.2, 1.4, 4.8), WA(0, 0.9, 1.4), 58]],
    focus: (t) => t < 8 ? WA(0, 0.8, lerp(14, 6, smooth((t - 4.4) / 3.6))) : WA(0, 0.8, 1.8) },
  // 3: Then they made the job easier. Anyone could bring in a rat tail and get one cent. No body needed. Easy money.
  { id: 3, a: S(11.9), b: S(18.7), set: "office", light: "golden", cInf: 8, sun: [160, 30], keys: [
    [11.9, OA(1.8, 1.6, 2.6), OA(0, 1.1, -1.0), 60], [14.6, OA(0.6, 1.35, 1.2), OA(0, 1.05, -0.9), 58],
    [16.4, OA(-0.2, 1.4, 1.0), OA(-0.4, 1.3, -1.2), 56], [18.7, OA(-0.25, 1.42, 0.7), OA(-0.4, 1.36, -1.2), 52]],
    focus: (t) => t < 16 ? OA(0, 1.0, -0.9) : OA(-0.4, 1.36, -1.2) },
  // 4: But soon, people noticed something strange. Rats running around the streets... with no tails.
  { id: 4, a: S(18.7), b: S(23.9), set: "street", light: "day", cInf: 8, sun: [100, 28], keys: [
    [18.7, SA(1.4, 1.45, 4.5), SA(0.8, 1.35, 1.8), 58], [20.8, SA(1.0, 0.45, 4.6), SA(0.2, 0.25, 2.6), 62], [23.9, SA(0.6, 0.32, 4.2), SA(0.2, 0.2, 2.8), 58]],
    focus: (t) => t < 20.6 ? SA(0.8, 1.35, 1.8) : SA(0.3, 0.2, 3.2) },
  // 5: Hunters were catching rats, cutting off the tail... and letting them go. ... baby rats have tails.
  { id: 5, a: S(23.9), b: S(32.5), set: "street", light: "golden", cInf: 8, sun: [120, 16], keys: [
    [23.9, SA(-6.4, 1.2, 4.0), SA(-6.8, 0.95, 1.4), 60], [26.6, SA(-6.6, 1.0, 3.0), SA(-6.8, 0.8, 1.4), 56],
    [28.2, SA(-7.6, 0.5, 4.2), SA(-8.6, 0.3, 2.4), 60], [32.5, SA(-8.0, 0.4, 3.6), SA(-8.8, 0.3, 2.2), 56]],
    focus: (t) => t < 27.8 ? SA(-6.8, 0.95, 1.4) : SA(-8.7, 0.3, 2.3) },
  // 6: Then inspectors went outside the city... and found rat farms. People were breeding rats, just to sell their tails.
  { id: 6, a: S(32.5), b: S(39.1), set: "farm", light: "golden", cInf: 8, sun: [110, 14], keys: [
    [32.5, FA(-2, 1.6, 9), FA(0, 1.2, 0), 60], [35.0, FA(0.6, 1.45, 3.4), FA(0.2, 1.0, 0), 60], [39.1, FA(1.2, 1.4, 2.0), FA(0.9, 1.1, -0.2), 56]],
    focus: (t) => t < 34.6 ? FA(-0.6, 1.3, 1.2) : FA(0.6, 0.9, 0) },
  // 7: So the government cancelled the reward.
  { id: 7, a: S(39.1), b: S(41.3), set: "office", light: "golden", cInf: 8, sun: [160, 30], keys: [
    [39.1, OA(-0.1, 1.45, 1.4), OA(-0.3, 1.25, -1.1), 58], [41.3, OA(-0.2, 1.42, 0.9), OA(-0.3, 1.25, -1.1), 54]],
    focus: () => OA(-0.3, 1.2, -1.0) },
  // 8: And the rats? They got to keep their tails.
  { id: 8, a: S(41.3), b: TOTAL, set: "street", light: "golden", cInf: 7, sun: [130, 16], keys: [
    [41.3, SA(3.3, 0.9, 3.4), SA(3, 0.5, 0.6), 60], [43.0, SA(3.1, 0.55, 1.8), SA(3, 0.42, 0.6), 56], [45.0, SA(3.05, 0.5, 1.45), SA(3, 0.44, 0.6), 50]],
    focus: () => SA(3, 0.42, 0.6) },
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
const KICKS: [number, number][] = [[S(T.cut), 0.5], [S(T.cancelled), 0.7], [S(T.notails), 0.4]];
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
