// "The Jet That Ran Out of Fuel" (Gimli Glider): shot timeline, cameras, depth of field. Everything is timed to
// gimli/voice/words.json (voice sped 1.3x). Sets live far apart in one world; each shot shows one set.
export const FPS = 30;
export const TOTAL = 1956; // 65.2 s: voice ends at 64.55 s
export type V3 = [number, number, number];
export type Light = "day" | "golden";
export type SetName = "sky" | "apron" | "cockpit" | "pizza" | "track" | "glider";

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
export const glide = (u: number) => { const x = clamp01(u); return x * x * x * (x * (6 * x - 15) + 10); };
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const lerp3 = (a: V3, b: V3, t: number): V3 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];

// ---- set origins ----
export const SKY_Y = 2000;          // cruising sets float far above the ground (camera far = 1500)
export const COCKPIT: V3 = [-400, 0, 0];
export const PIZZA: V3 = [400, 0, 0];
export const TRACK: V3 = [0, 0, 1400];

// ---- key story times (seconds, voice clock) ----
export const T = {
  hook: 4.31, alarm: 22.49, eng1: 24.0, eng2: 25.25, dark: 26.55, paper: 29.0,
  touch: 54.2, nose: 55.25, stop: 57.6, cheer: 58.19,
};

export type Cam = { pos: V3; look: V3; fov: number; roll: number };
export type ShotDef = {
  id: number; a: number; b: number; set: SetName; light: Light;
  cam: (u: number, t: number) => Cam; cInf: number;
};
const S = (t: number) => Math.round(t * FPS);
/** glide from A to B over the shot with a constant creeping push on top (every hold moves) */
const move = (p0: V3, p1: V3, l0: V3, l1: V3, fov: number, roll = 0, ease = glide) => (u: number): Cam => {
  const e = ease(u);
  return { pos: lerp3(p0, p1, e), look: lerp3(l0, l1, e), fov: fov * (1 - 0.06 * u), roll };
};
const add = (a: V3, b: V3): V3 => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];

// plane flight path on the track set: from +z, sideslipping, touchdown, nose collapse, stop
export const planeTrack = (t: number) => {
  const z0 = 700, zt = 260, zs = -40;                // start, touchdown, stop (track-local z)
  let z: number, y: number;
  if (t < T.touch) { const u = clamp01((t - 52.4) / (T.touch - 52.4)); z = lerp(z0, zt, u); y = lerp(42, 0, u ** 1.4); }
  else { const u = clamp01((t - T.touch) / (T.stop - T.touch)); z = lerp(zt, zs, 1 - (1 - u) ** 2); y = 0; }
  const slip = t < 53.9 ? 1 : 1 - smooth((t - 53.9) / 0.5);
  const nose = smooth((t - T.nose) / 0.35);
  return { z, y, roll: -0.42 * slip, yaw: 0.32 * slip, nose, moving: t < T.stop };
};

const TR = (x: number, y: number, z: number): V3 => [TRACK[0] + x, TRACK[1] + y, TRACK[2] + z];
const CK = (x: number, y: number, z: number): V3 => [COCKPIT[0] + x, COCKPIT[1] + y, COCKPIT[2] + z];
const PZ = (x: number, y: number, z: number): V3 => [PIZZA[0] + x, PIZZA[1] + y, PIZZA[2] + z];
const SK = (x: number, y: number, z: number): V3 => [x, SKY_Y + y, z];

export const SHOTS: ShotDef[] = [
  // 1 hook: the jet cruising above the clouds
  { id: 1, a: 0, b: S(4.31), set: "sky", light: "day", cInf: 0,
    cam: move(SK(-30, 9, 66), SK(-24, 7, 52), SK(0, 1, 2), SK(0, 1, -2), 40, 0.05) },
  // 2 everyone checked the math twice
  { id: 2, a: S(4.31), b: S(6.62), set: "apron", light: "day", cInf: 12,
    cam: move([6.5, 1.7, 30.5], [6.2, 1.65, 29.4], [9, 1.4, 25.5], [9, 1.4, 25.5], 38) },
  // 3 Flight 143 leaves Montreal with 61 passengers
  { id: 3, a: S(6.62), b: S(11.26), set: "apron", light: "day", cInf: 0,
    cam: move([-34, 4, 46], [-26, 3.2, 40], [0, 3, 8], [0, 3.5, 2], 44) },
  // 4 the fuel gauges are broken
  { id: 4, a: S(11.26), b: S(12.55), set: "cockpit", light: "day", cInf: 10,
    cam: move(CK(0.1, 2.0, 2.3), CK(0.05, 1.95, 2.0), CK(0, 1.2, -0.5), CK(0, 1.2, -0.5), 40) },
  // 5 measures the tanks by hand, with a stick
  { id: 5, a: S(12.55), b: S(15.32), set: "apron", light: "day", cInf: 11,
    cam: move([17.8, 1.3, 2.0], [17.0, 1.4, 1.0], [12.6, 2.3, -4.5], [12.6, 2.5, -4.5], 44) },
  // 6 multiply by 1.77
  { id: 6, a: S(15.32), b: S(18.92), set: "apron", light: "day", cInf: 13,
    cam: move([9.4, 1.6, 29.2], [9.2, 1.6, 28.4], [9.1, 1.6, 25.6], [9.1, 1.6, 25.6], 36) },
  // 7 numbers look perfect, everybody signs
  { id: 7, a: S(18.92), b: S(21.45), set: "apron", light: "day", cInf: 12,
    cam: move([5.5, 1.7, 31], [6.4, 1.7, 30.2], [9, 1.45, 25.5], [9, 1.45, 25.5], 40) },
  // 8 halfway across Canada
  { id: 8, a: S(21.45), b: S(22.49), set: "sky", light: "day", cInf: 0,
    cam: move(SK(30, -10, -60), SK(24, -8, -48), SK(0, 0, 0), SK(0, 0, 4), 40, -0.06) },
  // 9 an alarm beeps
  { id: 9, a: S(22.49), b: S(23.69), set: "cockpit", light: "day", cInf: 9,
    cam: move(CK(0, 2.1, 2.4), CK(0, 2.0, 2.1), CK(0, 1.15, -0.6), CK(0, 1.15, -0.6), 44) },
  // 10 one engine goes quiet, then the other one
  { id: 10, a: S(23.69), b: S(26.4), set: "sky", light: "day", cInf: 0,
    cam: move(SK(0, -10, 42), SK(0, -9.5, 38), SK(0, -2.5, 4), SK(0, -2.5, 4), 50, 0.04) },
  // 11 the cockpit screens go black
  { id: 11, a: S(26.4), b: S(27.79), set: "cockpit", light: "day", cInf: 9,
    cam: move(CK(0, 2.1, 2.3), CK(0, 2.0, 2.0), CK(0, 1.15, -0.6), CK(0, 1.15, -0.6), 44) },
  // 12 the world's heaviest paper airplane
  { id: 12, a: S(27.79), b: S(31.17), set: "sky", light: "day", cInf: 0,
    cam: (u, t) => { const g = gliderDrop(t); return move(SK(-70, 10 - g, 70), SK(-58, 4 - g, 44), SK(0, -g, 0), SK(0, -g, -6), 42, 0.07)(u); } },
  // 13 wait, how do you run out of fuel after checking twice?
  { id: 13, a: S(31.17), b: S(33.97), set: "cockpit", light: "day", cInf: 11,
    cam: move(CK(0.2, 1.9, 1.9), CK(0.25, 1.85, 1.5), CK(0.5, 1.15, -0.8), CK(0.5, 1.15, -0.8), 38) },
  // 14 the first plane that counted in kilograms; 1.77 turns litres into pounds
  { id: 14, a: S(33.97), b: S(40.35), set: "apron", light: "day", cInf: 0,
    cam: move([-26, 7, 52], [32, 5, 40], [0, 5, 4], [16, 3, 9], 46) },
  // 15 ten kilos of pizza vs ten pounds
  { id: 15, a: S(40.35), b: S(45.48), set: "pizza", light: "day", cInf: 10,
    cam: move(PZ(-0.2, 1.7, 7.6), PZ(-0.2, 1.65, 6.9), PZ(-0.3, 1.3, -0.4), PZ(-0.3, 1.35, -0.4), 44) },
  // 16 the captain flies gliders on weekends
  { id: 16, a: S(45.48), b: S(47.81), set: "glider", light: "golden", cInf: 0,
    cam: (u, t) => move(SK(-14, 3, 18), SK(-11, 2, 12), add(gliderPos(t), [0, 0, 0]), add(gliderPos(t), [0, 0, -3]), 42, 0.06)(u) },
  // 17 the only runway in reach is a race track, family race day
  { id: 17, a: S(47.81), b: S(50.79), set: "track", light: "day", cInf: 0,
    cam: move(TR(-26, 12, 20), TR(-20, 9, 2), TR(20, 0, -55), TR(22, 0, -58), 46) },
  { id: 18, a: S(50.79), b: S(52.64), set: "track", light: "day", cInf: 11,
    cam: move(TR(14, 1.7, -50), TR(15.5, 1.7, -52), TR(24, 1.4, -58), TR(24, 1.5, -58), 40) },
  // 19 he tips the jet sideways like a glider
  { id: 19, a: S(52.64), b: S(55.1), set: "track", light: "day", cInf: 0,
    cam: (u, t) => { const p = planeTrack(t); return { pos: TR(42, 4, 300), look: TR(0, p.y + 3, p.z), fov: 44, roll: 0 }; } },
  // 20 the nose wheel collapses, scrapes to a stop on the track
  { id: 20, a: S(55.1), b: S(58.19), set: "track", light: "day", cInf: 0,
    cam: (u, t) => { const p = planeTrack(t); return { pos: TR(-26, 3.2, -92 + 4 * u), look: TR(0, 2.5, Math.max(p.z, -30) - 6), fov: 44, roll: 0 }; } },
  // 21 nobody dies
  { id: 21, a: S(58.19), b: S(59.14), set: "track", light: "day", cInf: 11,
    cam: move(TR(16, 1.8, -80), TR(16.6, 1.8, -79), TR(25, 1.4, -62), TR(25, 1.4, -62), 42) },
  // 22 Air Canada punished both pilots
  { id: 22, a: S(59.14), b: S(61.11), set: "apron", light: "day", cInf: 12,
    cam: move([-30.2, 1.7, 36], [-30.2, 1.7, 35], [-30.2, 1.4, 27.6], [-30.2, 1.4, 27.6], 40) },
  // 23 kept flying that same plane for 25 more years
  { id: 23, a: S(61.11), b: TOTAL, set: "sky", light: "golden", cInf: 0,
    cam: move(SK(-26, 3, -30), SK(-60, 12, -90), SK(0, 0, 0), SK(0, 0, 12), 40, -0.05) },
];

/** the silent jet sinks a little during the glide shot */
export const gliderDrop = (t: number) => Math.max(0, t - 27.79) * 1.6;
export const gliderPos = (t: number): V3 => [0, SKY_Y + 2 * Math.sin(t * 0.9), -(t - 45.48) * 6];

export const XFADE: Record<number, number> = { 3: 6, 8: 6, 14: 6, 16: 8, 17: 8, 22: 6, 23: 8 };
export const FLASH_AT = S(T.hook);
export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const layersAt = (f: number): { id: number; alpha: number }[] => {
  const s = shotAt(f), n = XFADE[s.id] ?? 0, base = [{ id: s.id, alpha: 1 }];
  if (n && s.id > 1 && f < s.a + n) return [{ id: s.id - 1, alpha: 1 }, { id: s.id, alpha: (f - s.a + 1) / (n + 1) }];
  return base;
};

/** impact flip-shakes: sign flips every frame, decays over 7 f */
const KICKS: [number, number][] = [[S(T.touch), 0.9], [S(T.nose), 1.4], [S(T.nose) + 12, 0.6]];
export const kickAt = (f: number) => {
  let k = 0;
  for (const [f0, a] of KICKS) { const d = f - f0; if (d >= 0 && d < 7) k += a * (1 - d / 7) * (d % 2 ? -1 : 1); }
  return k;
};
export const camAt = (id: number, f: number): Cam => {
  const s = SHOTS[id - 1], fe = Math.min(Math.max(f, s.a), s.b - 1);
  const u = (fe - s.a) / Math.max(1, s.b - 1 - s.a), c = s.cam(u, fe / FPS), k = kickAt(f) * 0.06;
  return { ...c, look: [c.look[0] + k, c.look[1] + k * 0.6, c.look[2]], roll: c.roll + k * 0.02 };
};
export const dofAt = (f: number) => ({ cInf: shotAt(f).cInf, focus: undefined as undefined | ((f: number) => V3) });
