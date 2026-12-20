// Who stands where in each act of "Napoleon vs the Rabbits". People: white-headed stick cards. Rabbits: drawn hop cards.
import * as THREE from "three";
import { Pen, bodyFront, INK, fxBurst, fxContact, Outfit, FrontOpts, Expr } from "../bridge/toon";
import { Place, FxPlace, Stage } from "../bridge/cast";
import { FPS, T, LA, YA, runZ, clamp01, smooth, lerp, V3 } from "./story";
import WORDS from "./words.json";

export type CamInfo = { pos: THREE.Vector3; right: THREE.Vector3; sun: THREE.Vector3; coachX: number };

const HEAD = "#f7f4ee";
const base = { boots: INK, skin: HEAD, build: "stick" as const };
const NAP: Outfit = { ...base, jacket: "#1f3a7a", pants: "#f1ece0", hat: "bicorne", buttons: "#e8c45a", belt: "#f1ece0", build: "stout" };
const BERTHIER: Outfit = { ...base, jacket: "#22356b", pants: "#f1ece0", hat: "bicorne", buttons: "#e8c45a", sash: "#c0353a", moustache: "#5a3a20" };
const GUARD: Outfit = { ...base, jacket: "#22356b", pants: "#f1ece0", hat: "shako_tall", cap: "#1d1a22", buttons: "#f4f1ea", belt: "#f1efe6" };
const FARMER = (v: number): Outfit => ({ ...base, jacket: ["#c25a3a", "#5d7a3a", "#8a6a2a"][v % 3], pants: "#4a4f5a", hat: "cap", cap: ["#d9b65a", "#8a5a2a", "#3a3a42"][v % 3], moustache: v % 2 ? "#6b4226" : undefined });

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
  const f2: FrontOpts = { blink: lidAt(t, who.i), ...fo, light: light2D(cam), seed: (who.i % 7) + 1 };
  out.places.push({ key: `F|${who.name}|${fkey(who.o)}|${fkey(f2)}`, x, y, z, scale: 1, roll: opts.roll, draw: (p) => bodyFront(p, who.o, f2), size: [w, h, k] } as Place);
  if (opts.blob !== false) out.fx.push({ key: "blob|contact|#6f6c86", cw: 128, ch: 128, draw: (p) => fxContact(p, "#6f6c86"), x, y: y + 0.02, z, w: 0.6, h: 0.45, flat: true });
};
const talk = (t: number, t0: number, t1: number, open: Expr, shut: Expr): Expr => {
  if (t < t0 || t > t1) return shut;
  const w = (WORDS as { start: number; end: number }[]).find((x) => t >= x.start && t <= x.end);
  return w && Math.floor((t - w.start) / 0.11) % 2 === 0 ? open : shut;
};

// ---------------- rabbits ----------------
type Mood = "cute" | "hungry" | "proud";
const FUR = ["#f4f1ea", "#c9a46a", "#8a6a4a", "#b8b8c0"];
/** a rabbit on 300 x 300 facing the viewer; hop 0..3 squashes/stretches; hat = Napoleon's bicorne */
const fxRabbit = (p: Pen, fur: number, hop: number, mood: Mood, hat: boolean) => {
  const g = p.g, col = FUR[fur % 4], k = [1, 1.08, 0.92, 1][hop], cy = 190 + (hop === 1 ? -14 : 0);
  g.save(); g.translate(150, cy); g.scale(1 / k, k);
  for (const s of [-1, 1]) { p.poly([[s * 22 - 14, -60], [s * 34 - 4, -150], [s * 46 + 10, -150], [s * 36 + 8, -55]], col, 8); p.poly([[s * 28 - 4, -75], [s * 37, -135], [s * 41 + 3, -135], [s * 34 + 4, -72]], "#f4b6c0", 0); }
  p.ell(0, 30, 82, 68, col, 9);
  p.ell(0, -40, 62, 52, col, 9);
  for (const s of [-1, 1]) { p.ell(s * 24, -46, 14, mood === "hungry" ? 18 : 15, "#ffffff", 4); p.ell(s * 24 + 2, -44, 8, 10, INK, 0); p.ell(s * 24 + 5, -49, 3, 3, "#ffffff", 0); }
  p.ell(0, -22, 9, 6, "#e07a8a", 3);
  g.strokeStyle = INK; g.lineWidth = 5; g.beginPath();
  if (mood === "hungry") { g.arc(0, -10, 14, 0.1 * Math.PI, 0.9 * Math.PI); g.stroke(); p.ell(6, 6, 6, 9, "#e07a8a", 3); }
  else if (mood === "proud") { g.moveTo(-16, -8); g.quadraticCurveTo(0, 4, 18, -12); g.stroke(); }
  else { g.moveTo(-10, -12); g.quadraticCurveTo(-5, -4, 0, -12); g.quadraticCurveTo(5, -4, 10, -12); g.stroke(); }
  for (const s of [-1, 1]) p.ell(s * 34, 92, 22, 10, col, 6);
  if (hat) { p.poly([[-90, -80], [-45, -118], [0, -130], [45, -118], [90, -80], [0, -70]], "#1d1a22", 8); p.ell(26, -104, 9, 9, "#2e6fbe", 2); p.ell(26, -104, 4, 4, "#d42f2f", 0); }
  g.restore();
};
const rabbit = (out: Stage, at: V3, t: number, o: { hop?: number; mood?: Mood; fur?: number; s?: number; hat?: boolean } = {}) => {
  const hop = o.hop ? Math.floor(t * o.hop * 4 + at[0] * 3.1 + at[2] * 1.7) & 3 : 0, mood = o.mood ?? "cute", fur = o.fur ?? 0, s = o.s ?? 1;
  const lift = o.hop ? 0.08 * Math.abs(Math.sin(t * o.hop * 6 + at[0] * 2)) : 0;
  out.fx.push({ key: `rab|${fur}|${hop}|${mood}|${!!o.hat}`, cw: 300, ch: 300, draw: (p) => fxRabbit(p, fur, hop, mood, !!o.hat), x: at[0], y: at[1] + 0.22 * s + lift, z: at[2], w: 0.45 * s, h: 0.45 * s });
};
/** a crowd of rabbits flowing from A to B over [t0, t1], spread sideways */
const stream = (out: Stage, t: number, n: number, a: V3, b: V3, t0: number, t1: number, spread: number, seed: number, mood: Mood = "hungry") => {
  for (let k = 0; k < n; k++) {
    const d = hh(k, seed), u = clamp01((t - t0 - d * 0.6) / (t1 - t0)), side = (hh(k, seed + 1) - 0.5) * spread, back = hh(k, seed + 2) * 1.5;
    const p = [lerp(a[0], b[0], u) + side, 0, lerp(a[2], b[2], u) - back * (1 - u)] as V3;
    rabbit(out, p, t, { hop: u < 1 ? 1.4 : 0.5, mood, fur: k });
  }
};

// ---------------- effects ----------------
const text = (p: Pen, s: string, x: number, y: number, size: number, col = INK) => {
  const g = p.g; g.font = `900 ${size}px "DejaVu Sans", Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle";
  g.lineWidth = size * 0.14; g.strokeStyle = INK; g.lineJoin = "round"; if (col !== INK) g.strokeText(s, x, y); g.fillStyle = col; g.fillText(s, x, y);
};
const fxBang = (p: Pen, s: string, col: string, size = 200) => {
  const cw = p.g.canvas.width, ch = p.g.canvas.height;
  p.g.font = `900 ${size}px "DejaVu Sans", Arial, sans-serif`;
  text(p, s, cw / 2, ch / 2, Math.min(size, (size * 0.9 * cw) / Math.max(1, p.g.measureText(s).width)), col);
};
const fxMusket = (p: Pen) => { p.poly([[20, 120], [180, 100], [200, 140], [40, 160]], "#7a4a2a", 8); p.poly([[180, 112], [580, 112], [580, 126], [180, 126]], "#3a3f48", 6); };
const fxGlass = (p: Pen) => { p.poly([[60, 20], [140, 20], [120, 120], [80, 120]], "#f4e4a0", 8); p.line([[100, 120], [100, 190]], "#e8e8f0", 10); p.ell(100, 195, 40, 10, "#e8e8f0", 6); };
const fxCroissant = (p: Pen) => { for (let k = 0; k < 5; k++) p.ell(60 + k * 45, 110 - Math.abs(k - 2) * 18, 40, 34, "#e0a050", 7); };
const fxLettuce = (p: Pen) => { for (const [x, y, r] of [[150, 170, 90], [100, 140, 60], [200, 140, 60], [150, 100, 60]] as const) p.ell(x, y, r, r * 0.8, "#7cc95a", 8); };
const fxThought = (p: Pen) => {
  for (const [x, y, r] of [[60, 440, 18], [100, 400, 26]] as const) p.ell(x, y, r, r, "#ffffff", 6);
  p.ell(250, 210, 210, 170, "#ffffff", 9);
  p.ell(220, 220, 70, 62, "#f7f4ee", 7); p.poly([[130, 180], [175, 140], [220, 132], [265, 140], [310, 180], [220, 190]], "#1d1a22", 6);
  const g = p.g; g.fillStyle = INK; g.beginPath(); g.arc(200, 225, 8, 0, 7); g.arc(240, 225, 8, 0, 7); g.fill();
  for (const [x, y, r] of [[330, 250, 50], [300, 225, 34], [360, 225, 34]] as const) p.ell(x, y, r, r * 0.8, "#7cc95a", 6);
  text(p, "LUNCH!", 250, 340, 60, "#e2453c");
};
const fxWhip = (p: Pen, a: number) => { const g = p.g; g.strokeStyle = "#3a2a20"; g.lineWidth = 8; g.beginPath(); g.moveTo(20, 280); g.quadraticCurveTo(150 + 60 * Math.sin(a), 60, 280, 120 + 80 * Math.cos(a)); g.stroke(); };
const fxCoin = (p: Pen) => { p.ell(100, 100, 85, 85, "#f2c23a", 10); text(p, "\u20a3", 100, 106, 100, "#c9922a"); };

const fx = (out: Stage, key: string, cw: number, ch: number, draw: (p: Pen) => void, at: V3, w: number, h: number, extra: Partial<FxPlace> = {}) =>
  out.fx.push({ key, cw, ch, draw, x: at[0], y: at[1], z: at[2], w, h, ...extra });
const pop = (t: number, t0: number) => { const u = (t - t0) * FPS; return u < 0 ? 0 : u < 4 ? (u / 4) * 1.15 : u < 7 ? 1.15 - 0.05 * (u - 4) : 1; };
const burst = (out: Stage, key: string, t: number, t0: number, at: V3, size: number, col = "#fff3b0") => {
  if (t < t0 || t > t0 + 0.5) return;
  const k = Math.round((t - t0) * 18);
  fx(out, key + k, 500, 500, (p) => fxBurst(p, k / 9, col), at, size, size);
};
const label = (out: Stage, t: number, t0: number, s: string, at: V3, w = 1.0, col = "#ffd23a") => { if (t > t0) fx(out, "lb" + s, 500, 220, (p) => fxBang(p, s, col), at, w * pop(t, t0), w * 0.44 * pop(t, t0)); };

const nap = W(1, NAP, "nap"), ber = W(2, BERTHIER, "ber"), guards = [0, 1].map((v) => W(3 + v, GUARD, "g" + v));

export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  switch (id) {
    case 1: { // the emperor runs from a wave of bunnies
      const z = runZ(t);
      person(out, cam, t, nap, LA(0, 0, z), { mode: "stroll", phase: (t * 2.6) % 1, expr: "shock", look: 0, headTilt: 0.08 * Math.sin(t * 9), wave: Math.sin(t * 12) }, { roll: 0.06 * Math.sin(t * 8) });
      for (let k = 0; k < 40; k++) rabbit(out, LA((hh(k, 1) - 0.5) * 5, 0, z - 0.8 - hh(k, 2) * 5), t, { hop: 1.6, mood: "hungry", fur: k, s: 1.4 });
      break;
    }
    case 2: { // the party
      person(out, cam, t, nap, LA(6.6, 0.34, -4.6), { mode: "sit", expr: t > T.hunt ? "grin" : "smile", look: -0.5 }, { blob: false });
      person(out, cam, t, ber, LA(5.0, 0, -2.9), { mode: "stand", expr: t > T.hunt ? "laugh" : "grin", look: 0.6, wave: t > T.party ? 0.5 : undefined }, { roll: 0.05 });
      for (let i = 0; i < 3; i++) person(out, cam, t, W(10 + i, { ...BERTHIER, hat: i % 2 ? "bicorne" : "hair", hair: "#3a2a20", sash: undefined, moustache: i ? "#3a2a20" : undefined }, "off" + i), LA(4.3 + i * 0.9 + (i > 0 ? 3 : 0), 0.34, -4.6), { mode: "sit", expr: i % 2 ? "laugh" : "smile", look: 0.2 }, { blob: false });
      if (t > T.party) fx(out, "glass", 200, 220, fxGlass, LA(5.35, 1.55, -2.6), 0.2, 0.22, { rot: 0.2 });
      if (t > T.breakfast) fx(out, "croi", 300, 200, fxCroissant, LA(6.4, 0.95, -3.5), 0.5 * pop(t, T.breakfast), 0.33 * pop(t, T.breakfast));
      if (t > T.hunt) fx(out, "musket", 600, 260, fxMusket, LA(5.25, 1.2, -2.6), 0.85 * pop(t, T.hunt), 0.37 * pop(t, T.hunt), { rot: 0.4 });
      break;
    }
    case 3: { // no rabbits
      person(out, cam, t, ber, LA(1.4, 0, -2.6), { mode: "stand", expr: t > T.none ? "shock" : "nervous", look: -0.4, headTilt: t > T.none ? 0.1 : 0 });
      if (t > T.none) label(out, t, T.none, "0 RABBITS", LA(-2.6, 1.5, -8), 2.0, "#ff6a3a");
      break;
    }
    case 4: { // bought from farmers
      for (let i = 0; i < 2; i++) person(out, cam, t, W(20 + i, FARMER(i), "fa" + i), LA(-5.4 + i * 1.3, 0, -6.6), { mode: "stand", expr: "laugh", wave: i ? Math.sin(t * 7) : undefined });
      person(out, cam, t, W(22, GUARD, "buyer"), LA(-3.4, 0, -6.9), { mode: "stand", expr: "grin", look: -0.6 });
      for (let k = 0; k < 10; k++) rabbit(out, LA(-7.3 + (k % 5) * 0.5, 0.78, -8.3 + Math.floor(k / 5) * 0.6), t, { mood: "cute", fur: k, s: 0.8 });
      label(out, t, T.bought + 0.3, "HUNDREDS", LA(-6, 2.6, -8), 1.8);
      if (t > T.bought) fx(out, "coin", 200, 200, fxCoin, LA(-4.1, 1.2 + 0.1 * Math.sin(t * 6), -6.7), 0.22, 0.22, { rot: t * 4 });
      break;
    }
    case 5: { // cages open; gun raised; the charge
      const open = t > T.open, charge = t > T.charge;
      person(out, cam, t, nap, LA(0, 0, -1), { mode: "stand", expr: charge ? "shock" : t > T.gun ? "smile_closed" : "smile", look: 0 }, { roll: charge ? -0.06 : 0 });
      if (t > T.gun) fx(out, "musket", 600, 260, fxMusket, LA(0.3, 1.25, -0.8), 0.85, 0.37, { rot: charge ? 0.9 : 0.2 });
      for (let i = 0; i < 2; i++) person(out, cam, t, guards[i], LA(-1.6 + i * 3.2, 0, -0.4), { mode: "stand", expr: charge ? "shock" : "stern" });
      if (open && !charge) for (let k = 0; k < 30; k++) rabbit(out, LA(-4 + (k % 8) * 1.1 + hh(k, 3) * 0.5, 0, -8.6 + Math.floor(k / 8) * 0.7 * smooth((t - T.open) / 1.5)), t, { hop: t > T.pause ? 0 : 0.8, mood: "cute", fur: k });
      if (charge) stream(out, t, 50, LA(0, 0, -8.6), LA(0, 0, -1.6), T.charge, T.charge + 1.0, 4, 5);
      if (open && t < T.open + 0.5) burst(out, "op", t, T.open, LA(0, 0.6, -8.6), 2.0);
      break;
    }
    case 6: { // the farmyard: a human means food
      const feed = t > 26.7;
      person(out, cam, t, W(30, FARMER(1), "feeder"), YA(-0.2, 0, -0.4), { mode: "stand", expr: "smile", look: 0.3 });
      if (feed) fx(out, "lettuce", 300, 260, fxLettuce, YA(0.15, 0.9, -0.1), 0.35, 0.3);
      for (let k = 0; k < 12; k++) { const a = (k / 12) * Math.PI * 2, r = feed ? 0.7 : 1.8; rabbit(out, YA(r * Math.cos(a), 0, r * Math.sin(a) + 0.3), t, { hop: feed && t < 28.8 ? 1 : 0, mood: feed ? "hungry" : "cute", fur: k }); }
      if (t > T.lunch - 2.6) fx(out, "thought", 500, 480, fxThought, YA(0.3, 1.9, -0.6), 1.3 * pop(t, T.lunch - 2.6), 1.25 * pop(t, T.lunch - 2.6));
      break;
    }
    case 7: { // swarmed; climbing; whips; retreat
      const panic = t > T.retreat;
      person(out, cam, t, nap, LA(panic ? -0.6 * smooth((t - T.retreat) / 1.2) : 0, 0, 0), { mode: panic ? "stroll" : "stand", phase: (t * 2.4) % 1, expr: panic ? talk(t, T.retreat, 40.9, "shock", "pained") : t > T.legs ? "pained" : "nervous", wave: t > T.legs ? Math.sin(t * 11) : undefined, headTilt: 0.08 * Math.sin(t * 7) }, { roll: 0.05 * Math.sin(t * 5) });
      for (let k = 0; k < 24; k++) { const a = hh(k, 6) * Math.PI * 2, r = 0.35 + hh(k, 7) * 1.6; rabbit(out, LA(r * Math.cos(a), 0, r * Math.sin(a) * 0.6 + 0.2), t, { hop: 1.2, mood: "hungry", fur: k }); }
      if (t > T.legs) for (let k = 0; k < 3; k++) rabbit(out, LA(-0.18 + k * 0.18, 0.35 + k * 0.22, 0.12), t, { mood: "hungry", fur: k + 1, s: 0.8 });
      for (let i = 0; i < 2; i++) person(out, cam, t, guards[i], LA(-1.7 + i * 3.4, 0, -0.3), { mode: "stand", expr: "pained", wave: t > T.whips ? Math.sin(t * 10 + i) : undefined });
      if (t > T.whips) for (let i = 0; i < 2; i++) fx(out, "whip" + (Math.floor(t * 10) % 4), 300, 300, (p) => fxWhip(p, Math.floor(t * 10) % 4), LA(-1.4 + i * 3.4, 1.2, -0.2), 0.8, 0.8);
      if (panic) label(out, t, T.retreat, "RETREAT!", LA(0.35, 1.85, 0.45), 0.7, "#ff6a3a");
      break;
    }
    case 8: { // the pincer and the carriage
      const run = smooth((t - 41.0) / 4.2);
      person(out, cam, t, nap, LA(lerp(-0.6, -7.2, run), 0, lerp(0, 2.2, run)), { mode: run < 1 ? "stroll" : "stand", phase: (t * 2.6) % 1, expr: "shock", wave: Math.sin(t * 12) });
      for (let i = 0; i < 2; i++) person(out, cam, t, guards[i], LA(-2.4 + i * 2.2, 0, 0.8), { mode: "stand", expr: "dazed", headTilt: 0.15 * Math.sin(t * 4 + i) });
      stream(out, t, 30, LA(3, 0, -4), LA(-6.4, 0, 3.8), T.split, T.behind + 1.2, 1.2, 8);
      stream(out, t, 30, LA(-6, 0, -5), LA(-7.6, 0, 3.4), T.split, T.behind + 1.2, 1.2, 9);
      if (t > T.jump) for (let k = 0; k < 4; k++) { const u = clamp01((t - T.jump - k * 0.2) / 0.5); rabbit(out, LA(lerp(-6.8, -7.6, u), 0.2 + 1.4 * Math.sin(Math.PI * u) + 0.8 * u, lerp(3.6, 2.6, u)), t, { mood: "hungry", fur: k }); }
      break;
    }
    case 9: { // the carriage leaves; a bunny wears the hat
      for (let k = 0; k < 30; k++) rabbit(out, LA(-6 + (k % 10) * 1.3 + hh(k, 2) * 0.4, 0, -3 + Math.floor(k / 10) * 1.2 + hh(k, 3)), t, { mood: k % 3 ? "proud" : "cute", fur: k });
      rabbit(out, LA(0, 0, 0), t, { mood: "proud", fur: 0, s: 1.15, hat: true });
      burst(out, "hat", t, T.hat, LA(0, 0.75, 0.05), 0.4);
      if (t > T.bunnies) label(out, t, T.bunnies, "BUNNIES: 1", LA(0, 0.95, 0.05), 0.45);
      break;
    }
  }
  return out;
};
export const _keep = { burst };
