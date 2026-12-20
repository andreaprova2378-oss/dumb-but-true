// Who stands where in "Wojtek, the soldier bear". People: white-headed stick cards. Wojtek: a drawn bear card.
import * as THREE from "three";
import { Pen, bodyFront, INK, fxBurst, fxContact, fxPuff, fxStars, Outfit, FrontOpts, Expr } from "../bridge/toon";
import { Place, FxPlace, Stage } from "../bridge/cast";
import { FPS, T, FA, CA, PA, hookX, plankU, clamp01, smooth, lerp, V3 } from "./story";
import WORDS from "./words.json";

export type CamInfo = { pos: THREE.Vector3; right: THREE.Vector3; sun: THREE.Vector3 };

const HEAD = "#f7f4ee";
const base = { boots: INK, skin: HEAD, build: "stick" as const };
const POLE: Outfit = { ...base, jacket: "#8a7d4e", pants: "#776b42", hat: "cap", cap: "#5f5634", buttons: "#d9c27a", belt: "#5a4a2a" };
const POLE2: Outfit = { ...POLE, moustache: "#5a3a20" };
const OFFICER: Outfit = { ...POLE, hat: "cap", cap: "#4a4430", buttons: "#f2d36a", sash: "#c0353a", moustache: "#6b4226", build: "stout" };
const REDCAP: Outfit = { ...base, jacket: "#b39a62", pants: "#9a8656", hat: "cap", cap: "#c8282e", buttons: "#e8e4dc", belt: "#f4f1ea", moustache: "#8a5a2a", build: "stout" };
const BOY: Outfit = { boots: "#6b4226", skin: HEAD, jacket: "#f1ece0", pants: "#8a6a4a", hat: "cap", cap: "#3a6a8a", build: "kid" };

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

// ---------------- Wojtek ----------------
type Pose = "stand" | "carry" | "walk0" | "walk1" | "salute" | "sit" | "lift" | "sleep" | "wrestle";
type Mood = "happy" | "curious" | "proud" | "shock" | "sleep" | "wink";
const FUR = "#7a4a2a", FUR2 = "#b07a4a", MUZ = "#c9935e";
/** the bear on 400 x 600, facing the viewer, feet at y 590 */
const fxBear = (p: Pen, pose: Pose, mood: Mood, cap: boolean) => {
  const g = p.g, sit = pose === "sit" || pose === "sleep";
  g.save(); if (sit) { g.translate(0, 120); }
  // legs
  const lw = pose === "walk0" ? [-14, 10] : pose === "walk1" ? [10, -14] : [0, 0];
  if (sit) { for (const s of [-1, 1]) p.ell(200 + s * 85, 455, 48, 40, FUR, 9); for (const s of [-1, 1]) p.ell(200 + s * 95, 470, 26, 20, FUR2, 6); }
  else for (const [k, s] of [[0, -1], [1, 1]] as const) p.ell(200 + s * 62, 548 + lw[k], 44, 48, FUR, 9);
  // body + belly
  p.ell(200, sit ? 360 : 380, 128, sit ? 130 : 160, FUR, 10);
  p.ell(200, sit ? 375 : 405, 74, sit ? 80 : 104, FUR2, 0);
  // arms
  const arm = (pts: [number, number][], paw: [number, number]) => { p.line(pts, FUR, 56); p.ell(paw[0], paw[1], 32, 30, FUR, 8); };
  if (pose === "carry" || pose === "lift") { arm([[95, 300], [120, pose === "lift" ? 180 : 345], [150, pose === "lift" ? 120 : 360]], [150, pose === "lift" ? 120 : 360]); arm([[305, 300], [280, pose === "lift" ? 180 : 345], [250, pose === "lift" ? 120 : 360]], [250, pose === "lift" ? 120 : 360]); }
  else if (pose === "salute") { arm([[95, 300], [80, 400], [90, 460]], [90, 462]); arm([[305, 290], [330, 210], [282, 140]], [280, 140]); }
  else if (pose === "wrestle") { arm([[95, 300], [40, 230], [20, 170]], [20, 168]); arm([[305, 300], [360, 230], [380, 170]], [380, 168]); }
  else if (sit) { arm([[110, 320], [150, 380], [180, 400]], [182, 402]); arm([[290, 320], [250, 380], [220, 400]], [218, 402]); }
  else { arm([[95, 300], [78, 400], [86, 458]], [88, 460]); arm([[305, 300], [322, 400], [314, 458]], [312, 460]); }
  // head
  for (const s of [-1, 1]) { p.ell(200 + s * 76, 92, 32, 30, FUR, 9); p.ell(200 + s * 76, 94, 16, 14, FUR2, 0); }
  p.ell(200, 178, 104, 92, FUR, 10);
  p.ell(200, 222, 46, 34, MUZ, 7);
  p.ell(200, 204, 18, 12, INK, 0);
  for (const s of [-1, 1]) {
    const ex = 200 + s * 40, ey = 165;
    if (mood === "happy" || (mood === "wink" && s < 0)) { g.strokeStyle = INK; g.lineWidth = 8; g.beginPath(); g.arc(ex, ey + 6, 12, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); }
    else if (mood === "sleep") { p.line([[ex - 12, ey + 2], [ex + 12, ey + 2]], INK, 7, false); }
    else if (mood === "shock") { p.ell(ex, ey, 17, 20, "#ffffff", 6); p.ell(ex, ey, 7, 8, INK, 0); }
    else { p.ell(ex, ey, 10, 12, INK, 0); p.ell(ex + 3, ey - 4, 3, 3, "#ffffff", 0); if (mood === "proud" || mood === "wink") { p.poly([[ex - 16, ey - 17], [ex + 16, ey - 17], [ex + 16, ey - 2], [ex - 16, ey - 4]], FUR, 0); p.line([[ex - 15, ey - 2], [ex + 15, ey - 1]], INK, 6, false); } }
    if (mood === "curious" && s > 0) p.line([[ex - 14, ey - 30], [ex + 12, ey - 38]], INK, 7, false);
  }
  g.strokeStyle = INK; g.lineWidth = 7; g.beginPath();
  if (mood === "shock") p.ell(200, 244, 13, 16, "#5a2a2a", 5);
  else if (mood === "curious") p.ell(200, 242, 8, 9, "#5a2a2a", 4);
  else if (mood === "sleep") { g.moveTo(188, 238); g.lineTo(212, 238); g.stroke(); }
  else if (mood === "happy") { g.moveTo(170, 232); g.quadraticCurveTo(200, 270, 230, 232); g.closePath(); g.fillStyle = "#5a2a2a"; g.fill(); g.stroke(); }
  else { g.moveTo(176, 236); g.quadraticCurveTo(205, 254, 228, 228); g.stroke(); }
  if (cap) { p.poly([[120, 110], [140, 76], [262, 70], [284, 104], [200, 116]], "#5f5634", 8); p.ell(204, 92, 9, 9, "#d9c27a", 3); }
  g.restore();
};
const bear = (out: Stage, at: V3, pose: Pose, mood: Mood, s = 1, o: { cap?: boolean; rot?: number } = {}) =>
  out.fx.push({ key: `bear|${pose}|${mood}|${!!o.cap}`, cw: 400, ch: 600, draw: (p) => fxBear(p, pose, mood, !!o.cap), x: at[0], y: at[1] + 0.9 * s, z: at[2], w: 1.2 * s, h: 1.8 * s, rot: o.rot ?? 0 });

// ---------------- props ----------------
const text = (p: Pen, s: string, x: number, y: number, size: number, col = INK) => {
  const g = p.g; g.font = `900 ${size}px "DejaVu Sans", Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle";
  g.lineWidth = size * 0.14; g.strokeStyle = INK; g.lineJoin = "round"; if (col !== INK) g.strokeText(s, x, y); g.fillStyle = col; g.fillText(s, x, y);
};
const fxCrate = (p: Pen) => { p.poly([[10, 20], [290, 20], [290, 170], [10, 170]], "#9a6a3a", 9); for (const y of [60, 110]) p.line([[14, y], [286, y]], "#7a4a2a", 6, false); p.line([[14, 24], [286, 166]], "#7a4a2a", 8, false); text(p, "25 PDR", 150, 95, 44, "#f4e4a0"); };
const fxBottle = (p: Pen) => { p.poly([[40, 60], [110, 60], [110, 200], [40, 200]], "#f4f1ea", 7); p.poly([[60, 20], [90, 20], [92, 60], [58, 60]], "#e8c06a", 6); };
const fxCoin = (p: Pen) => { p.ell(100, 100, 85, 85, "#f2c23a", 10); text(p, "$", 100, 106, 100, "#c9922a"); };
const fxNoPets = (p: Pen) => {
  p.poly([[10, 10], [390, 10], [390, 300], [10, 300]], "#f4f1ea", 9); text(p, "NO PETS", 200, 60, 54, "#c8282e");
  p.ell(200, 185, 32, 28, "#5a3a2a", 0); for (const [x, y] of [[160, 140], [185, 125], [215, 125], [240, 140]]) p.ell(x, y, 13, 15, "#5a3a2a", 0);
  const g = p.g; g.strokeStyle = "#c8282e"; g.lineWidth = 18; g.beginPath(); g.arc(200, 170, 80, 0, 7); g.moveTo(143, 113); g.lineTo(257, 227); g.stroke();
};
const fxPaybook = (p: Pen) => { p.poly([[20, 20], [260, 20], [260, 330], [20, 330]], "#8a5a2a", 9); p.poly([[40, 40], [240, 40], [240, 120], [40, 120]], "#e9dcb4", 5); text(p, "PAY BOOK", 140, 82, 34, "#4a2a14"); text(p, "WOJTEK", 140, 210, 40, "#f4e4a0"); };
const fxShell = (p: Pen) => { p.poly([[70, 300], [130, 300], [130, 110], [70, 110]], "#d9a84a", 8); p.poly([[70, 110], [130, 110], [100, 20]], "#8a8f9a", 8); p.line([[70, 260], [130, 260]], "#a87a2a", 8, false); };
const fxBadge = (p: Pen) => {
  p.ell(200, 200, 186, 186, "#e9dcb4", 12); p.ell(200, 200, 160, 160, null, 0);
  const g = p.g; g.strokeStyle = "#c8282e"; g.lineWidth = 16; g.beginPath(); g.arc(200, 200, 168, 0, 7); g.stroke();
  const D = "#3a2414";
  p.ell(200, 245, 66, 86, D, 0); p.ell(200, 140, 52, 46, D, 0); for (const s of [-1, 1]) { p.ell(200 + s * 40, 102, 16, 15, D, 0); p.ell(200 + s * 34, 330, 22, 28, D, 0); }
  p.line([[150, 200], [178, 140]], D, 26, false); p.line([[250, 200], [222, 140]], D, 26, false);
  p.poly([[180, 132], [220, 132], [220, 52], [180, 52]], "#d9a84a", 6); p.poly([[180, 52], [220, 52], [200, 18]], "#8a8f9a", 6);
};
const fxZzz = (p: Pen, k: number) => { for (let i = 0; i < 3; i++) text(p, "Z", 60 + i * 60, 200 - i * 60 - k * 6, 50 + i * 12, "#ffffff"); };
const fxStripes = (p: Pen) => { for (let i = 0; i < 2; i++) p.line([[40, 60 + i * 50], [100, 20 + i * 50], [160, 60 + i * 50]], "#f2d36a", 18); };

const fx = (out: Stage, key: string, cw: number, ch: number, draw: (p: Pen) => void, at: V3, w: number, h: number, extra: Partial<FxPlace> = {}) =>
  out.fx.push({ key, cw, ch, draw, x: at[0], y: at[1], z: at[2], w, h, ...extra });
const pop = (t: number, t0: number) => { const u = (t - t0) * FPS; return u < 0 ? 0 : u < 4 ? (u / 4) * 1.15 : u < 7 ? 1.15 - 0.05 * (u - 4) : 1; };
const burst = (out: Stage, key: string, t: number, t0: number, at: V3, size: number, col = "#fff3b0", len = 0.5) => {
  if (t < t0 || t > t0 + len) return;
  const k = Math.round(((t - t0) / len) * 9);
  fx(out, key + k, 500, 500, (p) => fxBurst(p, k / 9, col), at, size, size);
};
const crate = (out: Stage, at: V3, s = 1, rot = 0) => fx(out, "crate", 300, 190, fxCrate, at, 0.55 * s, 0.35 * s, { rot });
/** distant shell bursts + smoke on the hillside behind the front */
const battle = (out: Stage, t: number) => {
  for (let k = 0; k < 5; k++) {
    const per = 2.3 + k * 0.4, ph = (t + k * 0.9) % per, x = -30 + k * 14 + hh(k, 2) * 6, z = -45 - hh(k, 3) * 20;
    if (ph < 0.6) burst(out, "bb" + k, ph, 0, [x, 2 + hh(k, 4) * 4, z], 7, "#ffb050", 0.6);
    const sk = Math.min(11, Math.floor(ph / per * 12));
    fx(out, "smk" + sk, 300, 300, (p) => fxPuff(p, 0.15 + sk / 18), [x, 5 + ph * 1.2, z], 10, 10, { soft: true });
  }
};
const W_ = (i: number) => W(i, i % 3 ? POLE : POLE2, "pole" + (i % 3 ? "a" : "b"));

export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  switch (id) {
    case 1: { // the hook: a soldier carrying a crate ... is a bear
      const bx = hookX(t), walking = t < 5.8;
      battle(out, t);
      bear(out, FA(bx, 0, 0), walking ? (Math.floor(t * 4) % 2 ? "walk0" : "walk1") : "carry", t > T.bear ? "happy" : "proud", 1, { cap: true });
      crate(out, FA(bx, 0.84 + (walking ? 0.03 * Math.sin(t * 25) : 0), 0.18), 1.05);
      for (const [dx, i] of [[-1.7, 1], [1.6, 2], [3.1, 3]] as const) {
        const x = bx + dx;
        person(out, cam, t, W_(i), FA(x, 0, -0.3), { mode: walking ? "march" : "stand", phase: (t * 1.8 + i * 0.3) % 1, expr: "pained" });
        crate(out, FA(x, 1.05, -0.15), 0.85);
      }
      break;
    }
    case 2: { // the cub and the boy
      person(out, cam, t, W(10, BOY, "boy"), CA(0.6, 0, -0.1), { mode: "stand", expr: t > T.bought + 0.6 ? "grin" : "smile", look: -0.5, facing: -1 });
      person(out, cam, t, W(11, POLE2, "buyer"), CA(-0.5, 0, -0.1), { mode: "stand", expr: t > T.name - 0.2 ? "smile_closed" : "grin", look: 0.5, facing: 1, wave: t > T.bought && t < T.boy + 0.6 ? 0.5 : undefined });
      for (let k = 0; k < 3; k++) person(out, cam, t, W_(12 + k), CA(-2.6 + k * 0.9, 0, -2.2 - k * 0.4), { mode: "stand", expr: "smile", look: 0.3 });
      bear(out, CA(0.45, 0.48, 0.05), "sit", t > T.name ? "happy" : "curious", 0.38);
      if (t > T.bought && t < T.boy + 0.8) fx(out, "coin", 200, 200, fxCoin, CA(-0.05, 1.05 + 0.05 * Math.sin(t * 6), 0.05), 0.16, 0.16, { rot: t * 4 });
      break;
    }
    case 3: { // bottle, tent, wrestling
      person(out, cam, t, W(20, POLE2, "feed"), CA(3.75, 0.34, -1.1), { mode: "sit", expr: "smile_closed", look: 0.5, facing: 1 }, { blob: false });
      bear(out, CA(4.15, 0.36, -0.95), "sit", "happy", 0.36);
      fx(out, "bottle", 150, 220, fxBottle, CA(4.05, 0.82, -0.9), 0.1, 0.15, { rot: -0.9 });
      person(out, cam, t, W(21, POLE, "sleep"), CA(7.6, 0.05, -0.5), { mode: "sit", expr: "smile_closed", headTilt: 0.2 }, { blob: false });
      bear(out, CA(8.1, 0.06, -0.3), "sleep", "sleep", 0.36);
      fx(out, "zz" + (Math.floor(t * 4) % 4), 260, 260, (p) => fxZzz(p, Math.floor(t * 4) % 4), CA(8.3, 0.75, -0.3), 0.4, 0.4);
      const wr = Math.sin(t * 9);
      person(out, cam, t, W(22, POLE, "wrest"), CA(11.7 + 0.08 * wr, 0, 0), { mode: "stand", expr: "laugh", wave: wr, facing: 1 }, { roll: 0.2 * wr });
      bear(out, CA(12.3 - 0.08 * wr, 0, 0.05), "wrestle", "happy", 0.62, { rot: -0.2 * wr });
      if (t > T.wrestle) { const k = Math.floor(t * 8) % 12; fx(out, "dust" + k, 300, 300, (p) => fxPuff(p, k / 12), CA(12, 0.25, 0.2), 1.2, 1.2, { soft: true }); fx(out, "st" + (k % 6), 420, 210, (p) => fxStars(p, (k % 6) / 6), CA(12, 1.6, 0.1), 0.6, 0.3); }
      break;
    }
    case 4: case 5: { // the port: no pets; private Wojtek
      const capOn = id === 5 && t > T.cap, u = id === 5 ? plankU(t) : 0;
      const ofX = 0.9, ofZ = -2.6;
      person(out, cam, t, W(30, REDCAP, "redcap"), PA(ofX, 0, ofZ), { mode: "stand", expr: id === 4 ? talk(t, T.noPets - 0.1, 21.9, "shock", "stern") : t > T.priv ? "shock" : "stern", look: id === 5 ? -0.5 : 0, wave: id === 4 && t > 20.6 ? Math.sin(t * 8) : undefined, headTilt: id === 5 && t > T.priv ? 0.1 : 0 });
      if (id === 4 && t > 20.3) fx(out, "nopets", 400, 310, fxNoPets, PA(ofX + 0.35, 1.45, ofZ + 0.15), 0.55 * pop(t, 20.3), 0.43 * pop(t, 20.3));
      const bx = id === 4 ? -1.6 : lerp(-1.0, 0, u), by = lerp(0, 2.35, u), bz = id === 4 ? -1.2 : lerp(-1.4, -5.9, u);
      bear(out, PA(bx, id === 5 ? by : 0, bz), id === 5 && t > T.priv && t < T.onto ? "salute" : u > 0 && u < 1 ? (Math.floor(t * 4) % 2 ? "walk0" : "walk1") : "stand", id === 4 ? (t > T.noPets ? "shock" : "curious") : t > T.rank ? "proud" : capOn ? "happy" : "curious", 0.85, { cap: capOn });
      person(out, cam, t, W(31, POLE2, "capper"), PA(id === 4 ? -2.4 : -1.85, 0, -1.25), { mode: "stand", expr: id === 4 ? "nervous" : "grin", look: 0.5, facing: 1, wave: id === 5 && t > 22.8 && t < T.cap ? 0.9 : undefined });
      person(out, cam, t, W(32, POLE, "friend"), PA(id === 4 ? -0.8 : -0.15, 0, -1.0), { mode: "stand", expr: id === 4 ? "nervous" : "smile_closed", look: -0.5, facing: -1 });
      if (id === 5) {
        burst(out, "cap", t, T.cap, PA(-1.0, 1.5, -1.3), 0.6);
        if (t > T.paybook && t < T.priv) fx(out, "paybook", 280, 350, fxPaybook, PA(-0.65, 1.05, -1.2), 0.2 * pop(t, T.paybook), 0.25 * pop(t, T.paybook), { rot: 0.15 });
      }
      break;
    }
    case 6: case 7: case 8: { // the front: the chain of crates
      battle(out, t);
      for (let i = 0; i < 4; i++) {
        const u = ((t * 0.35 + i * 0.25) % 1), x = lerp(-4.2, 2.6, u);
        person(out, cam, t, W_(40 + i), FA(x, 0, -1.6), { mode: "march", phase: (t * 1.6 + i * 0.3) % 1, expr: "pained", facing: 1 });
        crate(out, FA(x, 1.05, -1.45), 0.85);
      }
      if (id === 6) {
        const lifted = t > T.picked;
        bear(out, FA(0.3, 0, 0.3), lifted ? "lift" : "sit", lifted ? "happy" : "curious", 0.95, { cap: true });
        if (lifted) crate(out, FA(0.3, lerp(0.9, 1.6, smooth((t - T.picked) / 0.5)), 0.4), 1.1);
        else crate(out, FA(0.75, 0.17, 0.45), 1.0);
        if (lifted) burst(out, "lift", t, T.picked, FA(0.3, 1.6, 0.35), 0.9);
      }
      if (id === 7) {
        const strain = Math.sin(t * 14) * 0.03;
        for (let i = 0; i < 4; i++) person(out, cam, t, W_(50 + i), FA(2.75 + (i % 2) * 0.9, strain, -3.3 - Math.floor(i / 2) * 0.5), { mode: "stand", expr: "pained", wave: 0.8 + strain * 5 }, { roll: (i % 2 ? 1 : -1) * 0.08 });
        crate(out, FA(3.2, 1.6 + strain, -3.0), 1.0);
        const u = smooth((t - 38.2) / 2.2);
        bear(out, FA(lerp(4.6, 1.8, u), 0, -2.8), u > 0 && u < 1 ? (Math.floor(t * 4) % 2 ? "walk0" : "walk1") : "carry", "happy", 0.95, { cap: true });
        crate(out, FA(lerp(4.6, 1.8, u), 0.8, -2.62), 1.0);
        for (let k = 0; k < Math.min(6, Math.floor((t - 37) * 1.8)); k++) crate(out, FA(0.9 + (k % 3) * 0.5, 0.17 + Math.floor(k / 3) * 0.33, -3.2), 0.9);
      }
      if (id === 8) {
        bear(out, FA(0.3, 0, -0.2), "salute", t > T.corporal ? "proud" : "happy", 0.95, { cap: true });
        person(out, cam, t, W(60, OFFICER, "officer"), FA(-0.55, 0, -0.5), { mode: "stand", expr: "smile", look: 0.6, facing: 1, wave: t < T.corporal ? 0.8 : undefined });
        if (t > T.corporal - 0.1) fx(out, "stripes", 200, 160, fxStripes, FA(0.72, 1.1, -0.12), 0.22 * pop(t, T.corporal - 0.1), 0.18 * pop(t, T.corporal - 0.1));
        burst(out, "cpl", t, T.corporal, FA(0.3, 1.4, -0.1), 1.2, "#ffd23a");
      }
      break;
    }
    case 9: { // the badge, then the bear himself
      battle(out, t);
      fx(out, "badge", 400, 400, fxBadge, FA(-5, 1.3, -1.42), 0.8 * pop(t, 42.7), 0.8 * pop(t, 42.7));
      bear(out, FA(-3.6, 0, -0.9), "carry", t > 46.2 ? "wink" : "proud", 0.95, { cap: true });
      fx(out, "shell", 200, 320, fxShell, FA(-3.6, 0.8, -0.72), 0.22, 0.35);
      for (let i = 0; i < 2; i++) person(out, cam, t, W_(70 + i), FA(-2.5 + i * 0.8, 0, -2.4), { mode: "stand", expr: "smile_closed", wave: Math.sin(t * 6 + i) });
      break;
    }
  }
  return out;
};
export const _keep = { clamp01 };
