// Who stands where in "The Rat Tail Bounty". People: white-headed stick cards. Rats: drawn hop cards with/without tails.
import * as THREE from "three";
import { Pen, bodyFront, INK, fxBurst, fxContact, fxPuff, Outfit, FrontOpts, Expr } from "../bridge/toon";
import { Place, FxPlace, Stage } from "../bridge/cast";
import { FPS, T, SA, OA, WA, FA, clamp01, smooth, lerp, V3 } from "./story";
import WORDS from "./words.json";

export type CamInfo = { pos: THREE.Vector3; right: THREE.Vector3; sun: THREE.Vector3 };
const HEAD = "#f7f4ee";
const base = { boots: INK, skin: HEAD, build: "stick" as const };
const q = (v: number, n = 120) => Math.round(v * n) / n;
const fkey = (o: object) => JSON.stringify(o, (_k, v) => (typeof v === "number" ? q(v) : v));
const tier = (d: number): [number, number, number] => d < 3.2 ? [1800, 3000, 3.0] : d < 6.5 ? [1080, 1800, 1.8] : d < 16 ? [480, 800, 0.8] : [240, 400, 0.4];
const light2D = (cam: CamInfo) => Math.round(Math.atan2(-cam.sun.y, cam.sun.dot(cam.right)) / (Math.PI / 4)) * (Math.PI / 4);
const hh = (i: number, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
const LID = [0.5, 1, 1, 0.5];
const lidAt = (t: number, i: number) => {
  const f = Math.round(t * FPS);
  let s = Math.round(-60 * hh(i, 9));
  for (let n = 0; s <= f && n < 400; n++) { const k = f - s; if (k >= 0 && k < 4) return LID[k]; s += Math.round(15 + 54 * hh(i * 31 + n, 13)); }
  return 0;
};
type Who = { i: number; o: Outfit; name: string };
const W = (i: number, o: Outfit, name: string): Who => ({ i, o, name });
const person = (out: Stage, cam: CamInfo, t: number, who: Who, at: V3, fo: FrontOpts, opts: { blob?: boolean; roll?: number } = {}) => {
  const [x, y, z] = at, d = cam.pos.distanceTo(new THREE.Vector3(x, y + 1.3, z)), [w, h, k] = tier(d);
  const f2: FrontOpts = { blink: d > 10 ? 0 : lidAt(t, who.i), ...fo, light: light2D(cam), seed: (who.i % 7) + 1 };
  if (d > 10 && f2.phase !== undefined) f2.phase = Math.round(f2.phase * 8) / 8;
  out.places.push({ key: `F|${who.name}|${fkey(who.o)}|${fkey(f2)}`, x, y, z, scale: 1, roll: opts.roll, draw: (p) => bodyFront(p, who.o, f2), size: [w, h, k] } as Place);
  if (opts.blob !== false) out.fx.push({ key: "blob|contact|#6f6c86", cw: 128, ch: 128, draw: (p) => fxContact(p, "#6f6c86"), x, y: y + 0.02, z, w: 0.6, h: 0.45, flat: true });
};
const talk = (t: number, t0: number, t1: number, open: Expr, shut: Expr): Expr => {
  if (t < t0 || t > t1) return shut;
  const w = (WORDS as { start: number; end: number }[]).find((x) => t >= x.start && t <= x.end);
  return w && Math.floor((t - w.start) / 0.11) % 2 === 0 ? open : shut;
};
const gag = (t: number, k: number): Expr => (Math.floor(t * 5 + k) % 3 === 0 ? "pained" : Math.floor(t * 5 + k) % 3 === 1 ? "dazed" : "shock");

const text = (p: Pen, s: string, x: number, y: number, size: number, col = INK) => {
  const g = p.g; g.font = `900 ${size}px "DejaVu Sans", Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle";
  g.lineWidth = size * 0.14; g.strokeStyle = INK; g.lineJoin = "round"; if (col !== INK) g.strokeText(s, x, y); g.fillStyle = col; g.fillText(s, x, y);
};
const fxGlow = (p: Pen, c: string) => { const g = p.g, r = g.createRadialGradient(128, 128, 0, 128, 128, 128); r.addColorStop(0, c); r.addColorStop(1, "rgba(255,200,120,0)"); g.fillStyle = r; g.fillRect(0, 0, 256, 256); };
const fx = (out: Stage, key: string, cw: number, ch: number, draw: (p: Pen) => void, at: V3, w: number, h: number, extra: Partial<FxPlace> = {}) =>
  out.fx.push({ key, cw, ch, draw, x: at[0], y: at[1], z: at[2], w, h, ...extra });
const pop = (t: number, t0: number) => { const u = (t - t0) * FPS; return u < 0 ? 0 : u < 4 ? (u / 4) * 1.15 : u < 7 ? 1.15 - 0.05 * (u - 4) : 1; };
const burst = (out: Stage, key: string, t: number, t0: number, at: V3, size: number, col = "#fff3b0", len = 0.5) => {
  if (t < t0 || t > t0 + len) return;
  const k = Math.round(((t - t0) / len) * 9);
  fx(out, key + k, 500, 500, (p) => fxBurst(p, k / 9, col), at, size, size);
};

// ---------------- the rats ----------------
type Mood = "sneaky" | "shock" | "dizzy" | "proud" | "wink" | "happy";
const FUR = ["#8a8a96", "#7a6a5e", "#9a9aa6", "#6a6a74"];
/** a rat on 300 x 300 facing the viewer; hop 0..3; tail = a long pink tail curling up on the right */
const fxRat = (p: Pen, fur: number, hop: number, mood: Mood, tail: boolean) => {
  const g = p.g, col = FUR[fur % 4], k = [1, 1.08, 0.92, 1][hop], cy = 200 + (hop === 1 ? -12 : 0);
  g.save(); g.translate(150, cy); g.scale(1 / k, k);
  if (tail) { g.lineCap = "round"; g.strokeStyle = INK; g.lineWidth = 15; g.beginPath(); g.moveTo(50, 50); g.bezierCurveTo(140, 60, 150, -40, 110, -90); g.stroke(); g.strokeStyle = "#f2a0b4"; g.lineWidth = 8; g.stroke(); }
  else { p.ell(62, 48, 9, 7, "#f2a0b4", 4); }
  p.ell(0, 30, 74, 62, col, 9); p.ell(0, 42, 40, 40, "#c9c9d2", 0);
  for (const s of [-1, 1]) { p.ell(s * 52, -78, 34, 34, col, 8); p.ell(s * 52, -78, 20, 20, "#f2a0b4", 0); }
  p.ell(0, -40, 58, 50, col, 9);
  p.poly([[-26, -26], [26, -26], [0, 8]], col, 0); p.ell(0, 4, 11, 9, "#f27a9a", 4);
  g.strokeStyle = INK; g.lineWidth = 3; for (const s of [-1, 1]) for (const d of [-6, 4]) { g.beginPath(); g.moveTo(s * 14, d); g.lineTo(s * 62, d - 8 + (d > 0 ? 10 : 0)); g.stroke(); }
  p.poly([[-8, 14], [8, 14], [7, 30], [-7, 30]], "#ffffff", 3);
  for (const s of [-1, 1]) {
    const ex = s * 24, ey = -48;
    if (mood === "dizzy") { g.strokeStyle = INK; g.lineWidth = 4; g.beginPath(); for (let a = 0; a < 12; a += 0.4) { const r = a * 1.1; g.lineTo(ex + r * Math.cos(a), ey + r * Math.sin(a)); } g.stroke(); }
    else if (mood === "happy" || (mood === "wink" && s < 0)) { g.strokeStyle = INK; g.lineWidth = 6; g.beginPath(); g.arc(ex, ey + 4, 10, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); }
    else if (mood === "shock") { p.ell(ex, ey, 14, 17, "#ffffff", 5); p.ell(ex, ey, 6, 7, INK, 0); }
    else { p.ell(ex, ey, 9, 11, INK, 0); p.ell(ex + 3, ey - 4, 3, 3, "#ffffff", 0); if (mood !== "proud" || s > 0) { p.poly([[ex - 13, ey - 14], [ex + 13, ey - 14], [ex + 13, ey - 1], [ex - 13, ey - 3]], col, 0); g.strokeStyle = INK; g.lineWidth = 5; g.beginPath(); g.moveTo(ex - 12, ey - 1); g.lineTo(ex + 12, ey); g.stroke(); } }
  }
  for (const s of [-1, 1]) p.ell(s * 34, 90, 20, 10, "#f2a0b4", 5);
  g.restore();
};
const rat = (out: Stage, at: V3, t: number, o: { hop?: number; mood?: Mood; fur?: number; s?: number; tail?: boolean; rot?: number } = {}) => {
  const hop = o.hop ? Math.floor(t * o.hop * 4 + at[0] * 3.1 + at[2] * 1.7) & 3 : 0, mood = o.mood ?? "sneaky", fur = o.fur ?? 0, s = o.s ?? 1, tail = o.tail !== false;
  const lift = o.hop ? 0.06 * Math.abs(Math.sin(t * o.hop * 6 + at[0] * 2)) : 0;
  out.fx.push({ key: `rat|${fur % 4}|${hop}|${mood}|${tail}`, cw: 300, ch: 300, draw: (p) => fxRat(p, fur, hop, mood, tail), x: at[0], y: at[1] + 0.2 * s + lift, z: at[2], w: 0.42 * s, h: 0.42 * s, rot: o.rot ?? 0 });
};
/** a crowd of rats running from A to B over [t0, t1] (looping when loop) */
const stream = (out: Stage, t: number, n: number, a: V3, b: V3, t0: number, t1: number, spread: number, seed: number, o: { tail?: boolean; loop?: boolean; mood?: Mood } = {}) => {
  for (let k = 0; k < n; k++) {
    let u = (t - t0 - hh(k, seed) * (t1 - t0)) / (t1 - t0);
    if (o.loop) u = ((u % 1) + 1) % 1; else u = clamp01(u + hh(k, seed));
    const side = (hh(k, seed + 1) - 0.5) * spread;
    rat(out, [lerp(a[0], b[0], u) + side, 0, lerp(a[2], b[2], u) + side * 0.3], t, { hop: 1.6, fur: k, tail: o.tail, mood: o.mood ?? "sneaky" });
  }
};
const fxCoin = (p: Pen) => { p.ell(100, 100, 85, 85, "#f2c23a", 10); text(p, "1¢", 100, 106, 80, "#c9922a"); };
const fxTail = (p: Pen) => { const g = p.g; g.lineCap = "round"; g.strokeStyle = INK; g.lineWidth = 22; g.beginPath(); g.moveTo(30, 170); g.bezierCurveTo(90, 20, 170, 200, 260, 40); g.stroke(); g.strokeStyle = "#f2a0b4"; g.lineWidth = 12; g.stroke(); };
const fxTailPile = (p: Pen, n: number) => { const g = p.g; g.lineCap = "round"; for (let i = 0; i < n; i++) { const x = 60 + ((i * 53) % 280), y = 200 - Math.floor(i / 6) * 22; g.strokeStyle = INK; g.lineWidth = 14; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 40, y - 40 + (i % 3) * 20, x + 80, y - 6); g.stroke(); g.strokeStyle = "#f2a0b4"; g.lineWidth = 7; g.stroke(); } };
const fxScissors = (p: Pen, open: boolean) => { const g = p.g; g.save(); g.translate(150, 150); for (const s of [-1, 1]) { g.save(); g.rotate(s * (open ? 0.35 : 0.05)); p.poly([[0, -8], [130, -4], [130, 4], [0, 8]], "#c9cdd6", 6); p.ell(-40, s * 26, 30, 22, null, 0); g.strokeStyle = INK; g.lineWidth = 14; g.beginPath(); g.ellipse(-40, s * 26, 30, 22, 0, 0, 7); g.stroke(); g.strokeStyle = "#e2453c"; g.lineWidth = 8; g.stroke(); g.restore(); } g.restore(); };
const fxPoster = (p: Pen, cancelled: boolean) => {
  p.poly([[20, 20], [380, 20], [380, 480], [20, 480]], "#f4ecd2", 9); text(p, "REWARD", 200, 80, 60, "#c8282e"); text(p, "1¢", 200, 200, 120, "#1d1a22"); text(p, "PER TAIL", 200, 300, 50, "#1d1a22");
  fxTailMini(p);
  if (cancelled) { const g = p.g; g.save(); g.translate(200, 250); g.rotate(-0.4); g.strokeStyle = "#c8282e"; g.lineWidth = 14; g.strokeRect(-180, -55, 360, 110); text(p, "CANCELLED", 0, 4, 64, "#c8282e"); g.restore(); }
};
const fxTailMini = (p: Pen) => { const g = p.g; g.lineCap = "round"; g.strokeStyle = INK; g.lineWidth = 12; g.beginPath(); g.moveTo(100, 420); g.bezierCurveTo(160, 360, 240, 460, 300, 380); g.stroke(); g.strokeStyle = "#f2a0b4"; g.lineWidth = 6; g.stroke(); };
const fxMagnify = (p: Pen) => { const g = p.g; p.line([[190, 190], [280, 280]], "#6a4a2a", 22); g.fillStyle = "rgba(200,230,255,0.5)"; g.beginPath(); g.arc(120, 120, 90, 0, 7); g.fill(); g.strokeStyle = INK; g.lineWidth = 22; g.stroke(); g.strokeStyle = "#c9a24a"; g.lineWidth = 12; g.stroke(); };
const fxStick = (p: Pen) => p.line([[30, 270], [270, 30]], "#8a6a3a", 18);
const fxTally = (p: Pen, n: number) => { p.poly([[10, 10], [390, 10], [390, 290], [10, 290]], "#2e3a2e", 9); const g = p.g; g.strokeStyle = "#f4f1ea"; g.lineWidth = 8; for (let i = 0; i < n; i++) { const x = 40 + (i % 5) * 70 + Math.floor((i % 20) / 5) * 0, y = 40 + Math.floor(i / 5) * 60; for (let j = 0; j < 4; j++) { g.beginPath(); g.moveTo(x + j * 12, y); g.lineTo(x + j * 12, y + 44); g.stroke(); } g.beginPath(); g.moveTo(x - 6, y + 40); g.lineTo(x + 46, y + 4); g.stroke(); } };

const HUNTER = (v: number): Outfit => ({ ...base, jacket: ["#5a6a4a", "#7a5a3a", "#4a5a6a"][v % 3], pants: "#3a3a30", hat: "cap", cap: ["#8a6a3a", "#3a3a44", "#a8843c"][v % 3] });
const OFFICIAL: Outfit = { ...base, jacket: "#f1ece0", pants: "#e8e2d2", hat: "cap", cap: "#f4f1ea", buttons: "#c9a24a", moustache: "#4a3020", build: "stout" };
const INSPECTOR: Outfit = { ...base, jacket: "#d8d0b8", pants: "#b8b098", hat: "tophat", buttons: "#4a4a52", moustache: "#6b4226" };
const CITIZEN = (v: number): Outfit => ({ ...base, jacket: ["#b8323a", "#3a6a8a", "#c9a24a", "#6a4a8a"][v % 4], pants: "#3a3a44", hat: v % 2 ? "hair" : "cap", hair: "#1d1a22", cap: "#4a4a52", dress: v % 2 ? ["#b8323a", "#6a4a8a"][v % 2 ? 0 : 1] : undefined });
const off = W(1, OFFICIAL, "off");

export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  switch (id) {
    case 1: { // paying for tails while rats pour in
      person(out, cam, t, off, SA(0.4, 0, -0.9), { mode: "stand", expr: t > T.worse ? "shock" : "smile", wave: t < T.worse ? 0.7 : Math.sin(t * 10), facing: -1, look: -0.5 });
      person(out, cam, t, W(2, HUNTER(0), "hun0"), SA(-0.5, 0, -0.5), { mode: "stand", expr: "grin", wave: 0.8, facing: 1, look: 0.5 });
      fx(out, "tail", 300, 200, fxTail, SA(-0.28, 1.55, -0.4), 0.32, 0.21, { rot: 0.3 * Math.sin(t * 3) });
      if (t < 2.4) { const u = (t * 1.5) % 1; fx(out, "coin", 200, 200, fxCoin, SA(lerp(0.25, -0.25, u), 1.35 + 0.25 * Math.sin(Math.PI * u), -0.55), 0.14, 0.14, { rot: t * 6 }); }
      const n = Math.floor(6 + 34 * smooth(t / 4.2));
      for (let k = 0; k < n; k++) { const a = hh(k, 1) * Math.PI * 2, r = 0.5 + hh(k, 2) * 2.2; rat(out, SA(r * Math.cos(a), 0, 0.3 + r * Math.sin(a) * 0.7), t, { hop: 1.4, fur: k, mood: k % 4 ? "sneaky" : "happy", s: 1.3 }); }
      break;
    }
    case 2: { // the sewer hunt
      const tl = Math.min(16, Math.floor((t - 8.6) * 7));
      for (let i = 0; i < 4; i++) { const z = lerp(16 - i * 2.5, 3.2 - i * 0.4, smooth((t - 4.6 - i * 0.3) / 4.8)); person(out, cam, t, W(10 + i, HUNTER(i), "sw" + i), WA(i % 2 ? 0.75 : -0.75, 0, z), { mode: "march", phase: (t * 2.4 + i * 0.3) % 1, expr: i % 2 ? "grin" : "stern", wave: Math.sin(t * 9 + i) }); fx(out, "stick", 300, 300, fxStick, WA((i % 2 ? 0.75 : -0.75) + 0.25, 1.4, z + 0.05), 0.5, 0.5, { rot: 0.3 * Math.sin(t * 9 + i) }); }
      stream(out, t, 30, WA(0, 0, 20), WA(0, 0, 2), 4.4, 6.4, 1.6, 3, { loop: true, mood: "shock" });
      if (t > 8.6) fx(out, "tally" + tl, 400, 300, (p) => fxTally(p, tl), WA(-1.5, 1.4, 1.0), 1.0, 0.75);
      for (let k = 0; k < Math.min(14, Math.floor((t - 9) * 6)); k++) rat(out, WA(0.4 + (k % 5) * 0.18, 0.02 + Math.floor(k / 5) * 0.12, 1.2 + (k % 2) * 0.1), t, { mood: "dizzy", fur: k, s: 0.7 });
      break;
    }
    case 3: { // the tail queue
      person(out, cam, t, off, OA(-0.4, 0, -1.3), { mode: "stand", expr: t > T.easy - 0.2 ? "grin" : t > T.nobody ? "lick" : "smile", wave: t > T.cent && t < 17 ? 0.8 : undefined, facing: 1, look: 0.5 });
      for (let i = 0; i < 6; i++) { const step = Math.floor(Math.max(0, t - 12.5) / 1.1), x = 0.45 + i * 0.75 - Math.min(step, i) * 0.0; person(out, cam, t, W(20 + i, CITIZEN(i), "q" + i), OA(x, 0, -0.55 - i * 0.12), { mode: "stand", expr: i ? "grin" : "smile_closed", wave: 0.85, facing: -1, look: -0.5 }); fx(out, "tailq", 300, 200, fxTail, OA(x + 0.18, 1.5, -0.45 - i * 0.12), 0.26, 0.17, { rot: 0.4 + 0.2 * Math.sin(t * 4 + i) }); }
      const n = Math.min(30, 4 + Math.floor((t - 11.9) * 4));
      fx(out, "pile" + n, 400, 240, (p) => fxTailPile(p, n), OA(-0.05, 0.95, -1.0), 0.6, 0.36);
      if (t > T.cent) { const u = ((t - T.cent) * 1.2) % 1; fx(out, "coin", 200, 200, fxCoin, OA(lerp(-0.2, 0.4, u), 1.3 + 0.3 * Math.sin(Math.PI * u), -0.8), 0.14, 0.14, { rot: t * 6 }); }
      break;
    }
    case 4: { // tailless rats in the street
      for (let i = 0; i < 3; i++) person(out, cam, t, W(30 + i, CITIZEN(i + 1), "cit" + i), SA(0.3 + i * 0.7, 0, 1.6 - i * 0.5), { mode: "stand", expr: t > T.norats ? "shock" : "neutral", look: -0.4, wave: t > T.notails ? 0.9 : undefined });
      stream(out, t, 12, SA(-3, 0, 3.0), SA(3, 0, 2.6), 19.5, 21.0, 0.6, 7, { tail: false, loop: true, mood: "happy" });
      break;
    }
    case 5: { // snip, release, babies
      const cut = t > T.cut, freed = t > T.go;
      person(out, cam, t, W(40, HUNTER(1), "snip"), SA(-6.8, 0, 1.4), { mode: "stand", expr: cut ? "grin" : "stern", wave: 0.8, facing: 1 });
      if (!freed) rat(out, SA(-6.55, 1.25, 1.55), t, { mood: cut ? "shock" : "sneaky", fur: 1, tail: !cut, rot: 0.15 * Math.sin(t * 12) });
      if (t > T.catching + 0.6 && t < T.go) fx(out, "sc" + (t > T.cut ? 1 : 0), 300, 300, (p) => fxScissors(p, t < T.cut), SA(-6.25, 1.2, 1.6), 0.4, 0.4, { rot: -0.4 });
      burst(out, "snip", t, T.cut, SA(-6.3, 1.2, 1.62), 0.6);
      if (cut && !freed) fx(out, "tailcut", 300, 200, fxTail, SA(-6.2, lerp(1.2, 0.1, smooth((t - T.cut) / 0.6)), 1.7), 0.26, 0.17, { rot: 1.2 });
      if (freed) { const u = smooth((t - T.go) / 1.0); rat(out, SA(lerp(-6.6, -8.5, u), 0, lerp(1.6, 2.2, u)), t, { hop: u < 1 ? 1.8 : 0, mood: "happy", fur: 1, tail: false, s: 1.2 }); }
      if (t > T.baby - 0.2) for (let k = 0; k < 6; k++) rat(out, SA(-9.3 + k * 0.22, 0, 2.5 + (k % 2) * 0.15), t, { hop: 0.8, mood: "happy", fur: k + 2, s: 0.55 * pop(t, T.baby - 0.2 + k * 0.12) });
      break;
    }
    case 6: { // the rat farms
      person(out, cam, t, W(50, INSPECTOR, "insp"), FA(-0.6, 0, 1.2), { mode: t < 34.6 ? "march" : "stand", phase: (t * 2) % 1, expr: t > T.farms ? "shock" : "stern", facing: 1, look: 0.5 });
      fx(out, "mag", 300, 300, fxMagnify, FA(-0.25, 1.35, 1.35), 0.36, 0.36);
      person(out, cam, t, W(51, HUNTER(2), "farmer"), FA(1.5, 0, -0.5), { mode: "stand", expr: t > T.breed ? "grin" : "nervous", facing: -1, wave: t > T.breed ? 0.6 : undefined });
      for (let k = 0; k < 36; k++) rat(out, FA(-0.6 + (k % 9) * 0.32 + hh(k, 2) * 0.1, 0, -0.3 - Math.floor(k / 9) * 0.45), t, { hop: 0.5, fur: k, mood: k % 3 ? "sneaky" : "happy", s: 0.8 });
      break;
    }
    case 7: { // cancelled
      const c = t > T.cancelled;
      person(out, cam, t, off, OA(0.35, 0, -1.3), { mode: "stand", expr: c ? "stern" : "pained", wave: t > 39.6 && t < 40.4 ? 0.9 : undefined, facing: -1, look: -0.5 });
      fx(out, "poster" + c, 400, 500, (p) => fxPoster(p, c), OA(-0.35, 1.3, -1.1), 0.6, 0.75);
      burst(out, "cx", t, T.cancelled, OA(-0.35, 1.3, -1.05), 1.0, "#ff6a5a");
      break;
    }
    case 8: { // the rats keep their tails
      for (let k = 0; k < 14; k++) rat(out, SA(1 + (k % 7) * 0.65, 0, -1.6 - Math.floor(k / 7) * 0.8), t, { hop: 0.6, fur: k, mood: "happy" });
      rat(out, SA(3, 0, 0.6), t, { mood: t > T.keep + 0.4 ? "wink" : "proud", fur: 0, s: 1.25 });
      if (t > T.keep) fx(out, "tailshine", 256, 256, (p) => fxGlow(p, "rgba(255,230,140,0.8)"), SA(3.22, 0.55, 0.62), 0.6 * pop(t, T.keep), 0.6 * pop(t, T.keep), { soft: true });
      break;
    }
  }
  return out;
};
export const _keep = { clamp01, talk, fxPuff };
