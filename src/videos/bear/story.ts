// "Wojtek, the soldier bear": continuous camera acts joined by whip pans (Pig War engine: screen-space pops,
// per-act focus + sun). Timed to bear/voice (1.08x, words.json). Sets: the Monte Cassino front (origin), the camp in
// Iran (CAMP) and the port (PORT).
export const FPS = 30;
export const TOTAL = 1410; // 47.0 s: voice ends at 46.0 s
export type V3 = [number, number, number];
export type Light = "day" | "golden" | "night";
export type SetName = "front" | "camp" | "port";

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const lerp3 = (a: V3, b: V3, t: number): V3 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];

export const FRONT: V3 = [0, 0, 0];
export const CAMP: V3 = [300, 0, 0];
export const PORT: V3 = [600, 0, 0];
const at = (o: V3) => (x: number, y: number, z: number): V3 => [o[0] + x, o[1] + y, o[2] + z];
export const FA = at(FRONT), CA = at(CAMP), PA = at(PORT);

export const T = {
  bear: 6.2, y1942: 7.3, bought: 9.7, boy: 11.1, name: 12.37, bottle: 13.3, tents: 14.8, wrestle: 16.2,
  italy: 18.0, noPets: 20.74, made: 22.1, cap: 23.6, rank: 25.0, serial: 25.6, paybook: 26.8, priv: 28.07, onto: 28.8,
  battle: 30.2, watched: 32.6, picked: 35.6, four: 37.0, never: 39.3, promoted: 40.8, corporal: 41.6, badge: 42.4, bearShell: 44.7,
};
/** the hook: the bear marches along the line with his crate */
export const hookX = (t: number) => -3 + 3.3 * smooth(t / 5.8);
export const plankU = (t: number) => smooth((t - T.onto) / 1.4);

export type Pop = [number, number, string, number, string];
export const POPS: Pop[] = [
  [0.4, 2.8, "ITALY, 1944", 0.16, "#ffd23a"],
  [7.3, 9.4, "IRAN, 1942", 0.16, "#ffd23a"],
  [12.4, 13.3, "WOJTEK", 0.2, "#ffd23a"],
  [20.8, 22.1, "NO PETS!", 0.2, "#ff5a4a"],
  [25.0, 25.6, "RANK", 0.2, "#8fd18f"],
  [25.6, 26.8, "SERIAL NUMBER", 0.2, "#8fd18f"],
  [26.8, 28.0, "PAY BOOK", 0.2, "#8fd18f"],
  [28.1, 30.2, "PRIVATE WOJTEK", 0.17, "#8fd18f"],
  [30.6, 32.4, "MONTE CASSINO", 0.16, "#ffd23a"],
  [37.4, 39.2, "4 MEN", 0.2, "#ff6a5a"],
  [39.6, 40.8, "DROPPED: 0", 0.2, "#8fd18f"],
  [41.6, 42.4, "CORPORAL", 0.2, "#ffd23a"],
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
  // 1: In World War Two, a soldier in the Polish army carried ammunition at one of the biggest battles in Italy. He was a bear.
  { id: 1, a: 0, b: S(7.1), set: "front", light: "golden", cInf: 7, sun: [120, 16], keys: [
    [0, FA(-2.8, 0.95, 2.0), FA(-3, 0.95, 0), 62], [2.9, FA(-1.15, 0.95, 2.0), FA(-1.35, 0.95, 0), 62],
    [5.5, FA(0.45, 1.0, 1.9), FA(0.25, 1.0, 0), 60], [6.3, FA(0.36, 1.5, 1.5), FA(0.3, 1.5, 0), 58], [7.1, FA(0.33, 1.52, 1.2), FA(0.3, 1.52, 0), 54]],
    focus: (t) => [hookX(t), t < 5.6 ? 1.0 : 1.5, 0] },
  // 2: In 1942, Polish soldiers in Iran bought a tiny bear cub from a boy. They named him Wojtek.
  { id: 2, a: S(7.1), b: S(13.3), set: "camp", light: "day", cInf: 8, sun: [110, 28], keys: [
    [7.1, CA(0.8, 2.3, 5.8), CA(0, 1.0, 0), 58], [9.6, CA(0.2, 1.4, 2.6), CA(0, 1.1, 0), 60],
    [11.3, CA(0.5, 1.1, 1.55), CA(0.45, 0.95, 0), 58], [13.3, CA(0.5, 1.0, 1.2), CA(0.45, 0.92, 0), 54]],
    focus: (t) => t < 10.6 ? CA(0, 1.2, 0) : CA(0.45, 0.95, 0) },
  // 3: They fed him from a bottle. He slept in their tents. He wrestled them for fun.
  { id: 3, a: S(13.3), b: S(18.0), set: "camp", light: "day", cInf: 8, sun: [110, 28], keys: [
    [13.3, CA(4.25, 0.95, 1.5), CA(4, 0.7, -1), 58], [14.6, CA(4.4, 0.95, 1.25), CA(4.05, 0.7, -1), 56],
    [15.1, CA(8.2, 0.85, 1.9), CA(8, 0.45, -0.4), 58], [16.0, CA(8.15, 0.8, 1.6), CA(8, 0.45, -0.4), 56],
    [16.5, CA(12.3, 1.2, 2.3), CA(12, 0.8, 0), 60], [18.0, CA(12.1, 1.1, 1.8), CA(12, 0.8, 0), 58]],
    focus: (t) => t < 14.85 ? CA(4, 0.7, -1) : t < 16.25 ? CA(8, 0.45, -0.4) : CA(12, 0.8, 0) },
  // 4: Then the army was sent to Italy, and the British said: "No pets on the ship."
  { id: 4, a: S(18.0), b: S(22.1), set: "port", light: "day", cInf: 8, sun: [100, 34], keys: [
    [18.0, PA(-3.5, 2.6, 7), PA(0, 2.2, -6), 58], [19.8, PA(0.3, 1.6, 2.2), PA(0.9, 1.4, -2.6), 60],
    [20.6, PA(1.05, 1.45, 0.0), PA(0.9, 1.4, -2.6), 58], [22.1, PA(1.0, 1.42, -0.45), PA(0.9, 1.38, -2.6), 54]],
    focus: (t) => t < 19.6 ? PA(0, 2, -6) : PA(0.9, 1.4, -2.6) },
  // 5: So the soldiers made Wojtek a soldier. A rank, a serial number, his own pay book. Private Wojtek walked onto the ship.
  { id: 5, a: S(22.1), b: S(30.2), set: "port", light: "day", cInf: 8, sun: [100, 34], keys: [
    [22.1, PA(-1.2, 1.55, 1.6), PA(-1.0, 1.4, -1.4), 60], [24.6, PA(-1.05, 1.55, 0.9), PA(-1.0, 1.45, -1.4), 56],
    [27.6, PA(-1.0, 1.55, 0.55), PA(-1.0, 1.5, -1.4), 54], [28.4, PA(1.6, 1.7, 1.8), PA(-0.2, 1.5, -2.4), 60],
    [30.2, PA(2.2, 2.4, 2.4), PA(-0.1, 2.2, -4.8), 58]],
    focus: (t) => t < 28.2 ? PA(-1.0, 1.5, -1.4) : PA(0, lerp(1.4, 2.6, plankU(t)), lerp(-1.6, -5.6, plankU(t))) },
  // 6: At the Battle of Monte Cassino, the men said he watched them carry heavy crates of artillery shells... then picked one up himself.
  { id: 6, a: S(30.2), b: S(37.0), set: "front", light: "golden", cInf: 8, sun: [120, 16], keys: [
    [30.2, FA(2.5, 2.2, 8), FA(-2, 9, -60), 58], [32.4, FA(1.4, 1.3, 3.4), FA(0, 1.0, -1.4), 60],
    [35.2, FA(1.0, 1.3, 2.6), FA(0.3, 1.1, -0.6), 58], [37.0, FA(0.7, 1.35, 2.0), FA(0.3, 1.25, 0), 54]],
    focus: (t) => t < 32.2 ? FA(0, 8, -60) : t < 35.3 ? FA(0.2, 1.1, -0.4) : FA(0.3, 1.25, 0.3) },
  // 7: Crates that usually took four men. He never dropped one.
  { id: 7, a: S(37.0), b: S(40.8), set: "front", light: "golden", cInf: 8, sun: [120, 16], keys: [
    [37.0, FA(3.7, 1.3, 0.4), FA(3.2, 1.0, -3.3), 58], [38.9, FA(3.55, 1.3, 0.1), FA(3.1, 1.05, -3.2), 58],
    [40.8, FA(2.3, 1.35, -0.4), FA(1.8, 1.2, -2.8), 56]],
    focus: (t) => t < 39.0 ? FA(3.2, 1.0, -3.0) : FA(1.9, 1.2, -2.8) },
  // 8: They promoted him to corporal.
  { id: 8, a: S(40.8), b: S(42.4), set: "front", light: "golden", cInf: 7, sun: [120, 16], keys: [
    [40.8, FA(0.35, 1.55, 1.5), FA(0.3, 1.5, -0.2), 56], [42.4, FA(0.32, 1.55, 1.15), FA(0.3, 1.52, -0.2), 52]],
    focus: () => FA(0.3, 1.5, -0.2) },
  // 9: And his unit changed its badge... to a bear carrying a shell.
  { id: 9, a: S(42.4), b: TOTAL, set: "front", light: "golden", cInf: 8, sun: [120, 16], keys: [
    [42.4, FA(-5, 1.35, 0.5), FA(-5, 1.3, -1.5), 60], [44.2, FA(-5, 1.33, -0.35), FA(-5, 1.3, -1.5), 54],
    [45.1, FA(-3.4, 1.5, 0.8), FA(-3.6, 1.45, -0.9), 58], [47.0, FA(-3.55, 1.5, 0.25), FA(-3.6, 1.48, -0.9), 52]],
    focus: (t) => t < 44.6 ? FA(-5, 1.3, -1.45) : FA(-3.6, 1.48, -0.9) },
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
const KICKS: [number, number][] = [[S(T.cap), 0.4], [S(T.picked), 0.6], [S(T.corporal), 0.4]];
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
