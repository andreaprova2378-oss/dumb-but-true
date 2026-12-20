// Who stands where in each act of "The Pig War". People: white-headed stick cards. The pig: a drawn card with moods.
import * as THREE from "three";
import { Pen, bodyFront, INK, fxBurst, fxContact, fxPuff, fxStars, Outfit, FrontOpts, Expr } from "../bridge/toon";
import { Place, FxPlace, Stage } from "../bridge/cast";
import { FPS, T, P, IA, BA, SHIPS, shipX, shipOn, clamp01, smooth, lerp, V3 } from "./story";
import WORDS from "./words.json";

export type CamInfo = { pos: THREE.Vector3; right: THREE.Vector3; sun: THREE.Vector3 };

const HEAD = "#f7f4ee";
const base = { boots: INK, skin: HEAD, build: "stick" as const };
const RED: Outfit = { ...base, jacket: "#c8282e", pants: "#2a2a38", hat: "shako_tall", cap: "#1d1a22", buttons: "#f2d36a", belt: "#f4f1ea" };
const BLUE: Outfit = { ...base, jacket: "#2a4a8a", pants: "#8fa8d6", hat: "cap", cap: "#1f2a44", buttons: "#f2d36a", belt: "#3a2a20" };
const REDR: Outfit = { ...RED, rifle: true }, BLUER: Outfit = { ...BLUE, rifle: true };
const CUTLAR: Outfit = { ...base, jacket: "#a8432e", pants: "#3a4f7a", hat: "cap", cap: "#e8c66a", moustache: "#6b4226", belt: "#5a3a20" };
const GRIFFIN: Outfit = { ...base, jacket: "#3f7a46", pants: "#4a4038", hat: "hair", hair: "#d0662a", moustache: "#d0662a", buttons: "#e8e4dc" };
const MAGIS: Outfit = { ...base, jacket: "#26262e", pants: "#3a3a44", hat: "tophat", cap: "#1d1a22", buttons: "#e8e4dc", moustache: "#9a9aa4" };
const ADMIRAL: Outfit = { ...base, jacket: "#1c2a4a", pants: "#f1ece0", hat: "bicorne", buttons: "#f2d36a", sash: "#f2d36a", moustache: "#eeeae2", build: "stout" };
const SAILOR: Outfit = { ...base, jacket: "#f4f1ea", pants: "#1f2a44", hat: "cap", cap: "#1f2a44", belt: "#1f2a44" };
const KAISER: Outfit = { ...base, jacket: "#22324e", pants: "#1d1a22", hat: "crown", buttons: "#f2d36a", sash: "#e8e4dc", moustache: "#f4f1ea", build: "stout" };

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
const person = (out: Stage, cam: CamInfo, t: number, who: Who, at: V3, fo: FrontOpts, opts: { blob?: boolean; roll?: number; far?: boolean } = {}) => {
  const [x, y, z] = at, d = cam.pos.distanceTo(new THREE.Vector3(x, y + 1.3, z)), [w, h, k] = tier(d);
  const f2: FrontOpts = { blink: d > 10 ? 0 : lidAt(t, who.i), ...fo, light: light2D(cam), seed: (who.i % 7) + 1 };
  if (d > 10 && f2.phase !== undefined) f2.phase = Math.round(f2.phase * 8) / 8; // far crowds share a few cached cards
  out.places.push({ key: `F|${who.name}|${fkey(who.o)}|${fkey(f2)}`, x, y, z, scale: 1, roll: opts.roll, draw: (p) => bodyFront(p, who.o, f2), size: [w, h, k] } as Place);
  if (opts.blob !== false) out.fx.push({ key: "blob|contact|#6f6c86", cw: 128, ch: 128, draw: (p) => fxContact(p, "#6f6c86"), x, y: y + 0.02, z, w: 0.6, h: 0.45, flat: true });
};
const talk = (t: number, t0: number, t1: number, open: Expr, shut: Expr): Expr => {
  if (t < t0 || t > t1) return shut;
  const w = (WORDS as { start: number; end: number }[]).find((x) => t >= x.start && t <= x.end);
  return w && Math.floor((t - w.start) / 0.11) % 2 === 0 ? open : shut;
};
const shout = (t: number, k: number): Expr => (Math.floor(t * 7 + k) % 2 ? "pained" : "shock");

// ---------------- the pig ----------------
type Mood = "munch" | "smug" | "shock" | "dead" | "ghost" | "wink";
/** the pig on 300 x 300, facing the viewer; chew 0..1 alternates the jaw */
const fxPig = (p: Pen, mood: Mood, chew: number) => {
  const g = p.g, ghost = mood === "ghost" || mood === "wink", col = ghost ? "#fbe9f1" : "#f6a8bc", dark = ghost ? "#f2c6d6" : "#e9809e";
  g.save(); g.translate(150, 165);
  if (ghost) {
    for (const s of [-1, 1]) for (let k = 0; k < 3; k++) p.ell(s * (88 + k * 16), 12 - k * 18, 34 - k * 6, 18, "#ffffff", 6, 0, 360, s * (0.5 + k * 0.25));
    p.ell(0, -128, 46, 12, null, 0); g.strokeStyle = "#ffd23a"; g.lineWidth = 11; g.beginPath(); g.ellipse(0, -128, 46, 12, 0, 0, 7); g.stroke();
  }
  for (const [x, y] of [[-52, 88], [-20, 96], [20, 96], [52, 88]]) p.ell(x, y, 15, 17, dark, 7);
  p.ell(0, 38, 96, 66, col, 9);
  g.strokeStyle = INK; g.lineWidth = 6; g.beginPath(); g.moveTo(92, 30); g.bezierCurveTo(122, 10, 128, 44, 108, 44); g.stroke();
  for (const s of [-1, 1]) p.poly([[s * 30, -78], [s * 66, -112], [s * 70, -62]], dark, 8);
  p.ell(0, -32, 74, 60, col, 9);
  for (const s of [-1, 1]) p.ell(s * 46, -12, 12, 7, "#f47fa0", 0);
  // eyes
  for (const s of [-1, 1]) {
    const ex = s * 30, ey = -50;
    if (mood === "dead") { g.strokeStyle = INK; g.lineWidth = 7; g.beginPath(); g.moveTo(ex - 10, ey - 10); g.lineTo(ex + 10, ey + 10); g.moveTo(ex + 10, ey - 10); g.lineTo(ex - 10, ey + 10); g.stroke(); }
    else if (mood === "ghost" || (mood === "wink" && s < 0)) { g.strokeStyle = INK; g.lineWidth = 6; g.beginPath(); g.arc(ex, ey + 4, 10, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); }
    else if (mood === "shock") { p.ell(ex, ey, 15, 18, "#ffffff", 5); p.ell(ex, ey, 6, 7, INK, 0); }
    else { p.ell(ex, ey, 9, 11, INK, 0); p.ell(ex + 3, ey - 4, 3, 3, "#ffffff", 0); if (mood === "smug" || mood === "wink") { p.poly([[ex - 14, ey - 15], [ex + 14, ey - 15], [ex + 14, ey - 1], [ex - 14, ey - 3]], col, 0); g.strokeStyle = INK; g.lineWidth = 5; g.beginPath(); g.moveTo(ex - 13, ey - 2); g.lineTo(ex + 13, ey - 1); g.stroke(); } }
  }
  // snout
  p.ell(0, -20, 32, 22, dark, 7); for (const s of [-1, 1]) p.ell(s * 11, -20, 5, 8, "#8a3a52", 0);
  // mouth
  g.strokeStyle = INK; g.lineWidth = 5; g.beginPath();
  if (mood === "munch") { const o = chew > 0.5 ? 12 : 4; p.ell(0, 12, 20, o, "#8a3a52", 4); if (chew > 0.5) p.ell(4, 10, 12, 8, "#b8864a", 4); }
  else if (mood === "shock") p.ell(0, 14, 10, 13, "#8a3a52", 4);
  else if (mood === "dead") { g.moveTo(-14, 8); g.lineTo(14, 8); g.stroke(); p.ell(6, 18, 7, 10, "#f47fa0", 4); }
  else { g.moveTo(-18, 6); g.quadraticCurveTo(2, 20, 22, 2); g.stroke(); }
  g.restore();
};
const pig = (out: Stage, at: V3, t: number, mood: Mood, s = 1, rot = 0, lift = 0) => {
  const chew = mood === "munch" ? (Math.floor(t * 6) % 2) : 0;
  out.fx.push({ key: `pig|${mood}|${chew}`, cw: 320, ch: 320, draw: (p) => fxPig(p, mood, chew), x: at[0], y: at[1] + 0.27 * s + lift, z: at[2], w: 0.6 * s, h: 0.6 * s, rot });
};

// ---------------- props ----------------
const text = (p: Pen, s: string, x: number, y: number, size: number, col = INK) => {
  const g = p.g; g.font = `900 ${size}px "DejaVu Sans", Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle";
  g.lineWidth = size * 0.14; g.strokeStyle = INK; g.lineJoin = "round"; if (col !== INK) g.strokeText(s, x, y); g.fillStyle = col; g.fillText(s, x, y);
};
const fxMusket = (p: Pen, flip: boolean) => {
  const g = p.g; if (flip) { g.save(); g.translate(600, 0); g.scale(-1, 1); }
  p.poly([[20, 120], [180, 100], [200, 140], [40, 160]], "#7a4a2a", 8); p.poly([[180, 112], [580, 112], [580, 126], [180, 126]], "#3a3f48", 6);
  if (flip) g.restore();
};
const fxPotato = (p: Pen, k: number) => { p.ell(60, 50, 46 - k * 4, 32, "#b8864a", 7); for (const [x, y] of [[44, 40], [70, 56], [76, 38]]) p.ell(x, y, 4, 3, "#7a5a2a", 0); };
const fxBill = (p: Pen, s: string) => { p.poly([[10, 20], [290, 20], [290, 150], [10, 150]], "#9fd49a", 8); p.ell(150, 85, 44, 44, "#7bbf76", 5); text(p, s, 150, 88, 64, "#2e6b2a"); };
const fxCuffs = (p: Pen) => { const g = p.g; g.strokeStyle = INK; g.lineWidth = 22; for (const x of [80, 220]) { g.beginPath(); g.arc(x, 110, 55, 0, 7); g.stroke(); } g.strokeStyle = "#c9cdd6"; g.lineWidth = 12; for (const x of [80, 220]) { g.beginPath(); g.arc(x, 110, 55, 0, 7); g.stroke(); } p.line([[135, 110], [165, 110]], "#c9cdd6", 10); };
const fxPaper = (p: Pen) => { p.poly([[20, 20], [280, 30], [270, 360], [30, 350]], "#f4ecd2", 8); text(p, "ORDERS", 150, 90, 46, "#c8282e"); for (let k = 0; k < 5; k++) p.line([[60, 160 + k * 36], [240, 160 + k * 36]], "#9a8a6a", 6, false); };
const fxScope = (p: Pen) => { p.poly([[10, 60], [300, 40], [300, 100], [10, 90]], "#c9a24a", 8); p.poly([[300, 30], [380, 24], [380, 116], [300, 110]], "#3a3f48", 8); };
const fxCalendar = (p: Pen, y: number) => { p.poly([[20, 40], [280, 40], [280, 300], [20, 300]], "#ffffff", 8); p.poly([[20, 40], [280, 40], [280, 110], [20, 110]], "#c8282e", 8); for (const x of [80, 220]) p.ell(x, 40, 12, 22, "#3a3f48", 5); text(p, String(y), 150, 205, 96, "#1d1a22"); };
const fxMap = (p: Pen, stamped: boolean) => {
  p.poly([[10, 10], [390, 10], [390, 290], [10, 290]], "#e9dcb4", 8);
  p.poly([[30, 30], [370, 30], [370, 270], [30, 270]], "#7fb8d8", 4);
  p.poly([[140, 110], [210, 80], [260, 120], [250, 190], [190, 215], [130, 180]], stamped ? "#8fb8ff" : "#8ac06a", 6);
  const g = p.g; g.setLineDash([16, 12]); g.strokeStyle = "#c8282e"; g.lineWidth = 6;
  for (const x of [110, 290]) { g.beginPath(); g.moveTo(x, 34); g.lineTo(x + (x < 200 ? 10 : -10), 266); g.stroke(); }
  g.setLineDash([]);
  if (stamped) { g.save(); g.translate(200, 150); g.rotate(-0.2); p.poly([[-90, -38], [90, -38], [90, 38], [-90, 38]], null, 9); g.strokeStyle = "#2a4a8a"; g.lineWidth = 10; g.strokeRect(-88, -36, 176, 72); text(p, "USA", 0, 4, 62, "#2a4a8a"); g.restore(); }
};
const fxStamp = (p: Pen) => { p.poly([[110, 20], [190, 20], [180, 150], [120, 150]], "#7a4a2a", 8); p.poly([[60, 150], [240, 150], [240, 210], [60, 210]], "#2a4a8a", 8); };
const fxSign = (p: Pen) => { p.poly([[20, 30], [280, 20], [285, 150], [15, 160]], "#c9965a", 9); text(p, "R.I.P.", 150, 70, 52, "#4a2a14"); text(p, "PIG", 150, 124, 48, "#4a2a14"); };
const fxFlower = (p: Pen, c: string) => { for (let k = 0; k < 5; k++) { const a = (k / 5) * Math.PI * 2; p.ell(100 + 34 * Math.cos(a), 80 + 34 * Math.sin(a), 24, 24, c, 5); } p.ell(100, 80, 18, 18, "#ffd23a", 5); p.line([[100, 110], [100, 196]], "#4f8a3a", 9); };
const fxGlow = (p: Pen, c: string) => { const g = p.g, r = g.createRadialGradient(128, 128, 0, 128, 128, 128); r.addColorStop(0, c); r.addColorStop(1, "rgba(255,200,120,0)"); g.fillStyle = r; g.fillRect(0, 0, 256, 256); };
const fxSpark = (p: Pen, k: number) => { for (let i = 0; i < 6; i++) { const a = (i / 6) * Math.PI * 2 + k; p.ell(100 + 70 * Math.cos(a), 100 + 70 * Math.sin(a), 8, 8, "#fff3b0", 0); } };

const fx = (out: Stage, key: string, cw: number, ch: number, draw: (p: Pen) => void, at: V3, w: number, h: number, extra: Partial<FxPlace> = {}) =>
  out.fx.push({ key, cw, ch, draw, x: at[0], y: at[1], z: at[2], w, h, ...extra });
const pop = (t: number, t0: number) => { const u = (t - t0) * FPS; return u < 0 ? 0 : u < 4 ? (u / 4) * 1.15 : u < 7 ? 1.15 - 0.05 * (u - 4) : 1; };
const burst = (out: Stage, key: string, t: number, t0: number, at: V3, size: number, col = "#fff3b0", len = 0.5) => {
  if (t < t0 || t > t0 + len) return;
  const k = Math.round(((t - t0) / len) * 9);
  fx(out, key + k, 500, 500, (p) => fxBurst(p, k / 9, col), at, size, size);
};
const puff = (out: Stage, key: string, t: number, t0: number, at: V3, size: number) => {
  if (t < t0 || t > t0 + 1.2) return;
  const k = Math.round(((t - t0) / 1.2) * 12);
  fx(out, key + k, 300, 300, (p) => fxPuff(p, k / 12), at, size, size, { soft: true });
};
const potatoes = (out: Stage, c: V3, n: number, seed: number, r = 0.5) => {
  for (let k = 0; k < n; k++) fx(out, "pot" + (k % 3), 120, 100, (p) => fxPotato(p, k % 3), [c[0] + (hh(k, seed) - 0.5) * 2 * r, c[1] + 0.05, c[2] + (hh(k, seed + 1) - 0.5) * r], 0.12, 0.1);
};

const red = W(1, RED, "red"), blue = W(2, BLUE, "blue"), cut = W(3, CUTLAR, "cut"), grif = W(4, GRIFFIN, "grif"), mag = W(5, MAGIS, "mag");
const adm = W(6, ADMIRAL, "adm"), sail = W(7, SAILOR, "sail"), kai = W(8, KAISER, "kai");

/** the American column marching in on "sixty-four soldiers" (row r of 4) */
const column = (out: Stage, cam: CamInfo, t: number, rows: number, t0: number, x0: number) => {
  for (let r = 0; r < rows; r++) for (let c = 0; c < 4; c++) {
    const u = smooth((t - t0 - r * 0.12) / 2.4), x = lerp(x0 + r * 1.0, 9.2 + r * 1.0, u);
    person(out, cam, t, W(40 + r * 4 + c, BLUER, "col"), IA(x, 0, -0.6 - c * 0.8), { mode: u < 1 ? "march" : "stand", phase: (t * 1.9 + c * 0.25) % 1, expr: "stern", facing: u < 1 ? -1 : 0 });
  }
};

export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  switch (id) {
    case 1: { // nose to nose over a pig
      const shake = 0.04 * Math.sin(t * 23);
      person(out, cam, t, red, P.red, { mode: "stand", expr: shout(t, 0), facing: 1, look: 0.6, headTilt: shake }, { roll: -0.06 });
      person(out, cam, t, blue, P.blue, { mode: "stand", expr: shout(t, 1), facing: -1, look: -0.6, headTilt: -shake }, { roll: 0.06 });
      fx(out, "musketR", 600, 260, (p) => fxMusket(p, false), IA(-0.12, 1.02, 1.75), 0.8, 0.35, { rot: -0.08 });
      fx(out, "musketB", 600, 260, (p) => fxMusket(p, true), IA(0.12, 0.98, 1.78), 0.8, 0.35, { rot: 0.08 });
      for (let k = 0; k < 10; k++) {
        const r = Math.floor(k / 5), c = k % 5;
        person(out, cam, t, W(10 + k, REDR, "rr"), IA(-1.5 - c * 0.9 - r * 0.4, 0, 0.6 - r * 1.3), { mode: "stand", expr: k % 3 ? "stern" : shout(t, k), facing: 1 });
        person(out, cam, t, W(20 + k, BLUER, "bb"), IA(1.5 + c * 0.9 + r * 0.4, 0, 0.6 - r * 1.3), { mode: "stand", expr: k % 3 ? "stern" : shout(t, k + 1), facing: -1 });
      }
      pig(out, P.pigHook, t, t > T.pig1 - 0.5 ? "smug" : "munch", 1.25);
      potatoes(out, P.pigHook, 5, 3, 0.45);
      break;
    }
    case 2: { // the island, the farmer, the pig in the potatoes
      person(out, cam, t, cut, P.cutlar, { mode: "stand", expr: t > 9.9 ? "pained" : t > T.farmer ? "stern" : "neutral", look: 0.7, facing: 1, headTilt: t > 9.9 ? 0.05 * Math.sin(t * 20) : 0 });
      pig(out, P.pig, t, t > T.again ? "smug" : "munch", 1.15);
      potatoes(out, P.pig, 7, 5, 0.6);
      break;
    }
    case 3: { // the shot
      const fired = t > T.shot;
      person(out, cam, t, cut, P.shooter, { mode: "stand", expr: fired ? "shock" : "pained", look: 0.6, facing: 1 }, { roll: fired ? -0.05 : 0 });
      fx(out, "musketS", 600, 260, (p) => fxMusket(p, false), IA(-0.22, 0.5, -2.2), 0.75, 0.33, { rot: fired ? 0.25 : 0.05 });
      burst(out, "mz", t, T.shot, IA(0.12, 0.52, -2.25), 0.6, "#ffd060", 0.35);
      puff(out, "smk", t, T.shot + 0.05, IA(-0.15, 0.62, -2.35), 0.4);
      if (fired) { pig(out, P.pig, t, "dead", 1.15, 1.45, -0.12); fx(out, "st" + (Math.floor(t * 10) % 6), 420, 210, (p) => fxStars(p, (Math.floor(t * 10) % 6) / 6), IA(0.5, 0.55, -2.55), 0.5, 0.25); }
      else pig(out, P.pig, t, "shock", 1.15);
      potatoes(out, P.pig, 7, 5, 0.6);
      break;
    }
    case 4: { // ten dollars / a hundred / no
      const cTalk = t < 16.3 ? talk(t, T.offer, 16.3, "relief_open", "smile") : talk(t, T.no - 0.1, 19.1, "shock", "stern");
      person(out, cam, t, cut, P.cut2, { mode: "stand", expr: t > 17.9 ? cTalk : t > 16.3 ? "nervous" : cTalk, facing: 1, look: 0.5, headTilt: t > T.no ? 0.12 * Math.sin((t - T.no) * 18) : 0, wave: t > T.ten && t < 16.8 ? 0.6 : undefined });
      person(out, cam, t, grif, P.grif, { mode: "stand", expr: t > 16.9 && t < 17.95 ? talk(t, 16.9, 17.95, "shock", "stern") : t > 18.5 ? "shock" : "stern", facing: -1, look: -0.5, wave: t > 17.0 && t < 18.0 ? Math.sin(t * 9) : undefined });
      if (t > T.ten && t < 16.9) fx(out, "bill10", 300, 170, (p) => fxBill(p, "$10"), IA(-0.18, 1.3, -0.75), 0.3 * pop(t, T.ten), 0.17 * pop(t, T.ten), { rot: 0.15 });
      if (t > T.hundred && t < 18.5) fx(out, "bill100", 300, 170, (p) => fxBill(p, "$100"), IA(0.2, 1.42, -0.75), 0.34 * pop(t, T.hundred), 0.19 * pop(t, T.hundred), { rot: -0.15 });
      pig(out, P.pig, t, "dead", 1.15, 1.45, -0.12);
      break;
    }
    case 5: { // arrest threat; the escalation
      person(out, cam, t, cut, IA(-1.45, 0, -1.2), { mode: "stand", expr: t < T.us64 ? "nervous" : "grin", facing: 1, look: 0.5 });
      person(out, cam, t, mag, IA(-0.75, 0, -1.2), { mode: "stand", expr: talk(t, T.threat, 20.9, "shock", "stern"), facing: -1, look: -0.5, wave: t < 21.2 ? Math.sin(t * 10) : undefined });
      if (t > T.arrest && t < 22) fx(out, "cuffs", 300, 220, fxCuffs, IA(-0.55, 1.25, -1.0), 0.3 * pop(t, T.arrest), 0.22 * pop(t, T.arrest), { rot: 0.2 * Math.sin(t * 8) });
      if (t > T.us64 - 0.3) column(out, cam, t, 4, T.us64 - 0.3, 17);
      if (t > T.usMore - 0.3) column(out, cam, t, 8, T.usMore - 0.3, 21);
      // the British fleet: red jackets at the rails
      for (let k = 0; k < SHIPS.length; k++) if (shipOn(k, t, id)) for (let c = 0; c < 4; c++) person(out, cam, t, W(70 + k * 4 + c, REDR, "deck"), [shipX(k, t) - 3 + c * 1.6, 2.6, SHIPS[k][1] + 1.2], { mode: "stand", expr: "stern" }, { blob: false });
      break;
    }
    case 6: { // the standoff by numbers
      for (let k = 0; k < 14; k++) for (let r = 0; r < 3; r++) person(out, cam, t, W(100 + k * 3 + r, r ? BLUER : BLUE, "can"), IA(17 + k * 1.3 + (r ? 0.3 : 0), 0, 3.5 - r * 1.3), { mode: "stand", expr: r ? "stern" : (k % 4 ? "stern" : "nervous"), facing: 1 });
      for (let k = 0; k < SHIPS.length; k++) for (let c = 0; c < 6; c++) person(out, cam, t, W(70 + k * 6 + c, REDR, "deck"), [SHIPS[k][0] - 4 + c * 1.5, 2.6, SHIPS[k][1] + 1.2], { mode: "stand", expr: "stern" }, { blob: false });
      break;
    }
    case 7: { // all because of a pig
      fx(out, "sign", 300, 180, fxSign, IA(5.2, 0.62, -2.95), 0.45, 0.27, { rot: 0.05 });
      fx(out, "fl1", 200, 200, (p) => fxFlower(p, "#ff7aa0"), IA(4.92, 0.16, -2.3), 0.18, 0.18);
      fx(out, "fl2", 200, 200, (p) => fxFlower(p, "#ffffff"), IA(5.5, 0.15, -2.35), 0.16, 0.16);
      fx(out, "pot1", 120, 100, (p) => fxPotato(p, 1), IA(5.22, 0.26, -2.2), 0.14, 0.12);
      break;
    }
    case 8: { // the admiral on his quarterdeck
      const reading = t < T.looked;
      person(out, cam, t, adm, P.flag, { mode: "stand", expr: t > T.quote - 0.2 ? talk(t, T.quote - 0.1, T.quoteEnd, "relief_open", "stern") : reading ? (t > T.land ? "shock" : "stern") : "stern", facing: t > T.looked && t < 41.4 ? -1 : 0, look: t > T.looked && t < 41.4 ? -0.8 : 0, headTilt: t > 44.2 ? 0.06 : 0 });
      if (t < 39.9) person(out, cam, t, sail, [P.flag[0] - 1.1, 2.6, P.flag[2] + 0.25], { mode: "stand", expr: "nervous", facing: 1, wave: 0.4 }, { blob: false });
      if (reading) fx(out, "orders", 300, 380, fxPaper, [P.flag[0] - 0.35, 3.45, P.flag[2] + 0.35], 0.32 * pop(t, 38.5), 0.4 * pop(t, 38.5), { rot: 0.1 });
      if (t > T.looked && t < 41.4) fx(out, "scope", 400, 140, fxScope, [P.flag[0] - 0.4, 3.97, P.flag[2] + 0.3], 0.55, 0.19, { rot: 0.04 });
      for (let c = 0; c < 4; c++) person(out, cam, t, W(60 + c, REDR, "mar"), [P.flag[0] + 1.4 + c * 0.8, 2.6, P.flag[2] - 0.8], { mode: "stand", expr: t > T.quoteEnd - 0.6 ? "relief" : "stern" }, { blob: false });
      break;
    }
    case 9: { // they just stayed
      const nod = 0.12 * Math.sin(t * 1.3);
      person(out, cam, t, W(90, BLUE, "bored"), IA(7.5, 0.34, 3), { mode: "sit", expr: "dazed", headTilt: nod, facing: 1 }, { blob: false });
      person(out, cam, t, W(91, RED, "bored2"), IA(8.5, 0.34, 3), { mode: "sit", expr: "dazed", headTilt: -nod, facing: -1 }, { blob: false });
      const yr = t < 47.7 ? 1860 : Math.min(1872, 1860 + Math.floor((t - 47.7) / 0.1));
      fx(out, "cal" + yr, 300, 320, (p) => fxCalendar(p, yr), IA(8, 1.85, 2.4), 0.55, 0.59);
      break;
    }
    case 10: { // the holiday party
      for (let k = 0; k < 6; k++) {
        const x = -23.6 + k * 0.65, ph = (t * 1.6 + k * 0.5) % 1;
        person(out, cam, t, W(120 + k, k % 2 ? RED : BLUE, "dance"), IA(x, 0.05 * Math.abs(Math.sin(t * 7 + k)), 2.2 + (k % 2) * 0.25), { mode: "stroll", phase: ph, expr: k % 3 ? "laugh" : "smile_closed", wave: Math.sin(t * 8 + k), facing: k % 2 ? -1 : 1 }, { roll: 0.08 * Math.sin(t * 5 + k) });
      }
      for (let k = 0; k < 4; k++) person(out, cam, t, W(130 + k, k % 2 ? BLUE : RED, "sit"), IA(-23.4 + k * 1.1, 0.34, 0.2), { mode: "sit", expr: "laugh", wave: k === 1 ? Math.sin(t * 6) : undefined }, { blob: false });
      for (let k = 0; k < 7; k++) { const x = -25 + k * 1.0, y = 2.55 - 0.35 * Math.sin((k / 6) * Math.PI); fx(out, "glow", 256, 256, (p) => fxGlow(p, "rgba(255,190,90,0.85)"), IA(x, y, 1.2), 0.7, 0.7, { soft: true }); }
      for (let k = 0; k < 3; k++) { const t0 = 49.3 + k * 0.55; burst(out, "fw" + k, t, t0, IA(-24 + k * 2.6, 6.5 + k * 0.8, -6), 3.2, ["#ff6a5a", "#8fb8ff", "#ffd23a"][k], 0.9); }
      break;
    }
    case 11: { // the Kaiser decides
      const stamped = t > T.usa - 0.25;
      person(out, cam, t, kai, P.kaiser, { mode: "stand", expr: stamped ? (t > T.usa + 0.2 ? "grin" : "shock") : t > T.decided ? "stern" : "neutral", look: t < 53.0 ? -0.7 : 0, facing: t < 53.0 ? -1 : 0, wave: t > 52.8 && t < T.usa ? 0.9 : undefined });
      fx(out, "map" + stamped, 400, 300, (p) => fxMap(p, stamped), BA(-0.85, 1.3, -1.05), 0.95, 0.71);
      if (t > 52.9 && t < T.usa + 0.2) { const u = smooth((t - 52.9) / (T.usa - 0.25 - 52.9)); fx(out, "stamp", 300, 220, fxStamp, BA(-0.85, lerp(2.2, 1.42, u), -0.98), 0.3, 0.22); }
      burst(out, "usa", t, T.usa - 0.25, BA(-0.85, 1.32, -0.95), 1.1, "#8fb8ff", 0.45);
      break;
    }
    case 12: { // the only casualty
      fx(out, "sign", 300, 180, fxSign, IA(5.2, 0.62, -2.95), 0.45, 0.27, { rot: 0.05 });
      fx(out, "fl1", 200, 200, (p) => fxFlower(p, "#ff7aa0"), IA(4.92, 0.16, -2.3), 0.18, 0.18);
      const u = smooth((t - 55.0) / 1.6), bob = 0.04 * Math.sin(t * 3);
      if (t > 54.9) pig(out, [lerp(5.2, 5.3, u), lerp(0.05, 0.78, u) + bob, lerp(-2.5, -2.2, u)], t, t > T.lastPig + 0.15 ? "wink" : "ghost", lerp(0.6, 1.05, u), 0.06 * Math.sin(t * 2));
      burst(out, "gh", t, 54.9, IA(5.2, 0.3, -2.45), 0.9, "#ffffff", 0.5);
      if (t > 55.2) fx(out, "spark" + (Math.floor(t * 8) % 4), 200, 200, (p) => fxSpark(p, (Math.floor(t * 8) % 4) * 0.4), [5.3, lerp(0.05, 0.78, u) + bob + 0.3, -2.15], 0.7, 0.7);
      break;
    }
  }
  return out;
};
export const _keep = { clamp01 };
