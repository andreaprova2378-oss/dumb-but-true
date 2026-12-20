// "The Pig War" (1859): continuous camera acts joined by whip pans (engine of the Eiffel/Emu/Bunny shorts).
// Timed to pig/voice (1.12x, words.json). Sets: San Juan Island (origin) and the Kaiser's study (BERLIN).
// New vs Bunny (review 3): action from frame 0, screen-space pops clamped to the safe area (POPS, rendered in Pig.tsx),
// per-act focus point (DOF on the subject, not the look target), per-act sun (no flat midday), ending on the pig's face.
export const FPS = 30;
export const TOTAL = 1740; // 58.0 s: voice ends at 57.08 s
export type V3 = [number, number, number];
export type Light = "day" | "golden" | "night";
export type SetName = "isle" | "berlin";

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const lerp3 = (a: V3, b: V3, t: number): V3 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];

export const ISLE: V3 = [0, 0, 0];
export const BERLIN: V3 = [300, 0, 0];
const at = (o: V3) => (x: number, y: number, z: number): V3 => [o[0] + x, o[1] + y, o[2] + z];
export const IA = at(ISLE), BA = at(BERLIN);

export const T = {
  war: 3.3, pig1: 4.9, claimed: 7.3, farmer: 8.0, cutlar: 9.4, pig: 10.5, again: 12.3, shot: 13.8,
  offer: 14.6, ten: 15.3, hundred: 17.1, no: 18.6, threat: 19.4, arrest: 20.1, us64: 21.5, uk3: 24.2,
  usMore: 26.1, ukMore: 27.9, soon: 29.4, n461: 30.2, cannons: 31.9, uk2000: 33.6, ships5: 35.2, because: 36.5,
  admiral: 38.0, land: 39.3, looked: 40.4, quote: 41.8, quoteEnd: 45.0, stayed: 45.5, twelve: 48.1, party: 49.4,
  end: 51.2, decided: 52.6, usa: 53.75, casualty: 54.3, lastPig: 56.6,
};

/** where things stand on the island */
export const P = {
  red: IA(-0.38, 0, 1.6), blue: IA(0.38, 0, 1.6), pigHook: IA(0, 0, 2.35),
  cutlar: IA(-3.0, 0, -0.6), pig: IA(0.5, 0, -2.6), shooter: IA(-1.4, 0, -1.4),
  cut2: IA(-0.42, 0, -0.9), grif: IA(0.42, 0, -0.9), grave: IA(5.2, 0, -2.5),
  flag: IA(-9, 2.6, 34), stay: IA(8, 0, 3), party: IA(-22, 0, 2), kaiser: BA(0.2, 0, -1.2),
};
/** the five British warships: [x, z]; the first three sail in on "three warships", the rest on "more ships" */
export const SHIPS: [number, number][] = [[10, 40], [-7.5, 34], [24, 46], [-22, 46], [38, 54]];
export const shipX = (k: number, t: number) => {
  const t0 = k < 3 ? T.uk3 - 0.2 + k * 0.35 : T.ukMore - 0.2 + (k - 3) * 0.35;
  return SHIPS[k][0] - 20 * (1 - smooth((t - t0) / 1.6));
};
export const shipOn = (k: number, t: number, id: number) => id === 1 || id > 5 || (id === 5 && t > (k < 3 ? T.uk3 - 0.4 : T.ukMore - 0.4));

/** [t0, t1, text, y (fraction of 1920), colour]; drawn centred, width-fitted to 78 % of the frame (Pig.tsx) */
export type Pop = [number, number, string, number, string];
export const POPS: Pop[] = [
  [0.15, 1.6, "1859", 0.16, "#ffd23a"],
  [12.3, 13.0, "AGAIN.", 0.2, "#ffd23a"],
  [15.3, 16.9, "$10", 0.2, "#7be07b"],
  [17.1, 18.5, "$100", 0.2, "#ffd23a"],
  [18.7, 19.3, "NO.", 0.2, "#ff5a4a"],
  [22.2, 24.1, "64 SOLDIERS", 0.17, "#8fb8ff"],
  [25.0, 26.0, "3 WARSHIPS", 0.17, "#ff6a5a"],
  [26.6, 27.8, "MORE SOLDIERS", 0.17, "#8fb8ff"],
  [28.3, 29.4, "MORE SHIPS", 0.17, "#ff6a5a"],
  [30.6, 33.5, "461 SOLDIERS", 0.15, "#8fb8ff"],
  [32.1, 33.5, "14 CANNONS", 0.22, "#8fb8ff"],
  [33.9, 36.4, "2,000 TROOPS", 0.15, "#ff6a5a"],
  [35.4, 36.4, "5 WARSHIPS", 0.22, "#ff6a5a"],
  [37.2, 38.0, "1 PIG", 0.18, "#ffb3c6"],
  [48.2, 49.3, "12 YEARS", 0.18, "#ffd23a"],
  [53.8, 54.3, "USA", 0.2, "#8fb8ff"],
  [56.7, 58.0, "CASUALTIES: 1", 0.17, "#ffb3c6"],
];

export type Key = [number, V3, V3, number];
/** focus: the act's subject (DOF focus point); sun: [az, el] override in degrees */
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
const head = (p: V3, dy = 1.36): V3 => [p[0], p[1] + dy, p[2]];

export const ACTS: Act[] = [
  // 1: In 1859, America and Britain almost went to war... over one pig.  (nose to nose, then down to the pig)
  { id: 1, a: 0, b: S(5.7), set: "isle", light: "golden", cInf: 7, keys: [
    [0, IA(0.05, 1.42, 3.5), IA(0, 1.36, 1.6), 62], [2.8, IA(-0.05, 1.38, 3.05), IA(0, 1.35, 1.6), 58],
    [4.3, IA(0.1, 0.5, 3.7), IA(0, 0.3, 2.35), 60], [5.7, IA(0.05, 0.4, 3.3), IA(0, 0.3, 2.35), 56]],
    focus: (t) => t < 3.4 ? head(P.blue) : IA(0, 0.3, 2.35) },
  // 2: On a tiny island both countries claimed, an American farmer named Lyman Cutlar caught a British pig eating his potatoes. Again.
  { id: 2, a: S(5.7), b: S(13.0), set: "isle", light: "day", cInf: 8, sun: [105, 26], keys: [
    [5.7, IA(2.2, 15, 15), IA(1.6, 0, -4.5), 55], [7.7, IA(-1.5, 5.5, 7.5), IA(-3, 1.2, -1.5), 58],
    [8.6, IA(-2.6, 1.45, 1.35), IA(-3.0, 1.35, -0.6), 60], [9.9, IA(-2.55, 1.42, 1.05), IA(-3.0, 1.36, -0.6), 58],
    [10.8, IA(0.25, 0.55, -0.7), IA(0.5, 0.32, -2.6), 60], [13.0, IA(0.45, 0.45, -1.25), IA(0.5, 0.3, -2.6), 56]],
    focus: (t) => t < 7.7 ? IA(-1, 0, -3) : t < 10.3 ? head(P.cutlar) : IA(0.5, 0.3, -2.6) },
  // 3: So he shot it.
  { id: 3, a: S(13.0), b: S(14.5), set: "isle", light: "day", cInf: 7, sun: [105, 26], keys: [
    [13.0, IA(0.15, 0.62, -0.95), IA(0.3, 0.4, -2.6), 60], [14.5, IA(0.3, 0.55, -1.15), IA(0.4, 0.3, -2.6), 56]],
    focus: () => IA(0.5, 0.35, -2.6) },
  // 4: He offered the owner ten dollars. The owner said, "A hundred." Cutlar said, "No."
  { id: 4, a: S(14.5), b: S(19.3), set: "isle", light: "day", cInf: 8, sun: [105, 26], keys: [
    [14.5, IA(0, 1.42, 1.7), IA(0, 1.36, -0.9), 60], [15.6, IA(-0.3, 1.42, 0.8), IA(-0.42, 1.36, -0.9), 58],
    [16.8, IA(0.35, 1.42, 0.75), IA(0.42, 1.36, -0.9), 58], [17.9, IA(0.3, 1.42, 0.7), IA(0.42, 1.36, -0.9), 56],
    [18.4, IA(-0.35, 1.42, 0.65), IA(-0.42, 1.36, -0.9), 56], [19.3, IA(-0.38, 1.42, 0.5), IA(-0.42, 1.36, -0.9), 54]],
    focus: (t) => (t > 16.3 && t < 18.2) ? head(P.grif) : head(P.cut2) },
  // 5: The British threatened to arrest him. So America sent 64 soldiers... Britain sent three warships. More soldiers. More ships.
  { id: 5, a: S(19.3), b: S(29.4), set: "isle", light: "day", cInf: 7, sun: [110, 28], keys: [
    [19.3, IA(-1.6, 1.45, 0.9), IA(-1.1, 1.36, -1.2), 58], [21.0, IA(-1.9, 1.5, 1.6), IA(-1.1, 1.3, -1.2), 60],
    [22.2, IA(6.8, 1.4, 2.4), IA(11, 1.1, -1.4), 62], [24.0, IA(7.0, 1.4, 2.2), IA(10.5, 1.1, -1.6), 62],
    [24.7, IA(3.6, 2.6, 5.2), IA(10, 2.4, 40), 62], [25.9, IA(3.6, 2.6, 5.4), IA(6, 2.4, 40), 60],
    [26.5, IA(6.8, 1.5, 2.6), IA(12, 1.1, -1.4), 62], [27.7, IA(6.9, 1.5, 2.6), IA(11.5, 1.1, -1.8), 62],
    [28.4, IA(3.6, 2.6, 5.2), IA(14, 2.4, 44), 60], [29.4, IA(3.6, 2.6, 5.4), IA(18, 2.4, 46), 58]],
    focus: (t) => t < 21.3 ? head(IA(-1.1, 0, -1.2)) : (t < 24.4 || (t > 26.3 && t < 28.1)) ? IA(10, 1.2, -1.5) : IA(8, 2.4, 40) },
  // 6: Soon, 461 Americans with 14 cannons were staring at 2,000 British troops and five warships.
  { id: 6, a: S(29.4), b: S(36.4), set: "isle", light: "golden", cInf: 8, keys: [
    [29.4, IA(16.5, 0.95, 8.2), IA(21, 1.0, 4.4), 62], [32.6, IA(26.5, 1.0, 8.2), IA(31, 1.0, 4.4), 62],
    [34.0, IA(30, 4.6, 9.5), IA(14, 3, 40), 60], [36.4, IA(28, 5.6, 10.5), IA(6, 3, 42), 56]],
    focus: (t) => t < 33.4 ? IA(lerp(21, 31, smooth((t - 29.4) / 3.2)), 1, 4.6) : IA(10, 3, 40) },
  // 7: All because of a pig.
  { id: 7, a: S(36.4), b: S(38.0), set: "isle", light: "golden", cInf: 7, keys: [
    [36.4, IA(5.9, 0.6, -1.1), IA(5.2, 0.38, -2.5), 58], [38.0, IA(5.65, 0.5, -1.5), IA(5.2, 0.36, -2.5), 52]],
    focus: () => IA(5.2, 0.38, -2.5) },
  // 8: The British admiral was told to land his marines. He looked at the island and said, "I will not start a war ... over a pig."
  { id: 8, a: S(38.0), b: S(45.4), set: "isle", light: "golden", cInf: 8, keys: [
    [38.0, IA(-8.3, 4.2, 37.8), IA(-9.3, 3.6, 33.8), 62], [40.2, IA(-8.6, 4.1, 37.0), IA(-9.2, 3.8, 33.8), 60],
    [41.6, IA(-8.9, 4.0, 35.6), IA(-9, 3.95, 33.8), 58], [45.4, IA(-9, 3.97, 35.15), IA(-9, 3.95, 33.8), 54]],
    focus: () => IA(-9, 3.95, 33.8) },
  // 9: So both armies just... stayed. For twelve years.
  { id: 9, a: S(45.4), b: S(49.3), set: "isle", light: "day", cInf: 8, sun: [120, 22], keys: [
    [45.4, IA(8, 1.3, 7.2), IA(8, 0.95, 3), 60], [49.3, IA(8, 1.15, 5.6), IA(8, 0.95, 3), 58]],
    focus: () => IA(8, 1.0, 3) },
  // 10: They even partied together on holidays.
  { id: 10, a: S(49.3), b: S(51.1), set: "isle", light: "night", cInf: 9, keys: [
    [49.3, IA(-19.6, 1.45, 5.8), IA(-22, 1.3, 2), 60], [51.1, IA(-20.9, 1.4, 4.7), IA(-22.3, 1.35, 2), 56]],
    focus: () => IA(-22, 1.3, 2) },
  // 11: In the end, the German emperor decided the island was American.
  { id: 11, a: S(51.1), b: S(54.2), set: "berlin", light: "golden", cInf: 8, sun: [165, 48], keys: [
    [51.1, BA(1.7, 1.6, 2.9), BA(-0.2, 1.2, -1.4), 60], [52.9, BA(1.0, 1.5, 2.2), BA(-0.4, 1.2, -1.4), 58],
    [54.2, BA(0.25, 1.45, 0.55), BA(0.2, 1.38, -1.2), 54]],
    focus: (t) => t < 53.0 ? BA(-0.8, 1.2, -1.2) : head(P.kaiser) },
  // 12: And the only casualty of the whole war... was the pig.
  { id: 12, a: S(54.2), b: TOTAL, set: "isle", light: "golden", cInf: 7, keys: [
    [54.2, IA(6.1, 0.8, 0.7), IA(5.2, 0.45, -2.5), 60], [56.0, IA(5.75, 1.1, -0.2), IA(5.3, 1.0, -2.2), 58],
    [58.0, IA(5.55, 1.15, -0.95), IA(5.3, 1.05, -2.2), 52]],
    focus: (t) => t < 55.3 ? IA(5.2, 0.4, -2.5) : IA(5.3, 1.0, -2.2) },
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
export const FLASH_AT = S(T.shot);
const KICKS: [number, number][] = [[S(T.shot), 1.0], [S(T.no), 0.4], [S(T.uk3 + 0.6), 0.5], [S(T.usa - 0.3), 0.7]];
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
