// Who stands where in each shot of the clock short, and the flat effect cards. Characters are the bridge short's lit
// cards (toon.ts bodyFront) in the "stick" build with white heads: big round head, short coat, long ink legs.
import * as THREE from "three";
import { Pen, bodyFront, INK, fxBurst, fxSplash, fxContact, Outfit, FrontOpts } from "../bridge/toon";
import { Place, FxPlace, Stage } from "../bridge/cast";
import { FPS, T, SH, HA, SE, GL, RO, PA, clamp01, smooth, lerp, V3 } from "./story";

export type CamInfo = { pos: THREE.Vector3; right: THREE.Vector3; sun: THREE.Vector3; deck: (x: number, z: number) => V3; roll: number };

// ---------------- outfits (white heads, stick build) ----------------
const HEAD = "#f7f4ee", PURPLE = "#9b5ad6";
const base = { boots: INK, skin: HEAD, build: "stick" as const };
const hero = (hair: string, skin = HEAD): Outfit => ({ ...base, jacket: "#a8703c", pants: "#4a4f5a", hat: "hair", hair, buttons: "#e8d6a8", belt: "#5a3620", skin });
const EXPERT = (v: number): Outfit => ({ ...base, jacket: ["#2b3a6b", "#7a2a3a", "#2a2a32", "#3f5a3a", "#5a3a6b", "#6b4a2a"][v % 6], pants: "#2a2a32", hat: "wig", hair: "#f3f1ec", buttons: "#e8c45a" });
const CAPTAIN: Outfit = { ...base, jacket: "#22356b", pants: "#f1ece0", hat: "tricorn", buttons: "#e8c45a", belt: "#e8c45a", moustache: "#3a2a20" };
const SAILOR = (v: number): Outfit => ({ ...base, jacket: ["#e9e4d8", "#3a5a8a", "#c9a46a"][v % 3], pants: "#3b4a6b", hat: "cap", cap: ["#b23a3a", "#2f3a4a", "#3f7a5a"][v % 3] });
const KING: Outfit = { ...base, jacket: "#b0202c", pants: "#f1ece0", hat: "crown", buttons: "#f4f1ea", sash: "#2e4fae", build: "stout" };

// ---------------- drawing a person ----------------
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
const person = (out: Stage, cam: CamInfo, t: number, who: Who, at: V3, fo: FrontOpts, opts: { blob?: boolean; scale?: number; roll?: number } = {}) => {
  const scale = opts.scale ?? 1, [x, y, z] = at;
  const d = cam.pos.distanceTo(new THREE.Vector3(x, y + 1.3, z)) / scale;
  const [w, h, k] = tier(d);
  const f2: FrontOpts = { blink: lidAt(t, who.i), ...fo, light: light2D(cam), seed: (who.i % 7) + 1 };
  out.places.push({ key: `F|${who.name}|${fkey(who.o)}|${fkey(f2)}`, x, y, z, scale, roll: opts.roll, draw: (p) => bodyFront(p, who.o, f2), size: [w, h, k] } as Place);
  if (opts.blob !== false) out.fx.push({ key: "blob|contact|#6f6c86", cw: 128, ch: 128, draw: (p) => fxContact(p, "#6f6c86"), x, y: y + 0.02, z, w: 0.6 * scale, h: 0.45 * scale, flat: true });
};

// ---------------- effect drawings ----------------
const text = (p: Pen, s: string, x: number, y: number, size: number, col = INK) => {
  const g = p.g; g.font = `900 ${size}px "DejaVu Sans", Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle";
  g.lineWidth = size * 0.14; g.strokeStyle = INK; g.lineJoin = "round"; if (col !== INK) g.strokeText(s, x, y); g.fillStyle = col; g.fillText(s, x, y);
};
const GOLD = "#f2c23a", GOLD_D = "#c9922a";
/** pocket sea-watch on 400 x 460: silver case, dial showing h:m */
const fxWatch = (p: Pen, hour: number, minute: number) => {
  const g = p.g, c = 200, cy = 260;
  p.ell(c, 48, 34, 30, null, 12); g.strokeStyle = "#cfd3da"; g.lineWidth = 12; g.beginPath(); g.arc(c, 48, 30, 0, 7); g.stroke();
  p.ell(c, 82, 26, 18, "#cfd3da", 10);
  p.ell(c, cy, 185, 185, "#d9dde4", 14); p.ell(c, cy, 150, 150, "#fbf8ef", 8);
  for (let k = 0; k < 12; k++) { const a = (k / 12) * Math.PI * 2; g.fillStyle = INK; g.beginPath(); g.arc(c + 122 * Math.sin(a), cy - 122 * Math.cos(a), k % 3 ? 6 : 11, 0, 7); g.fill(); }
  const ha = ((hour % 12) + minute / 60) / 12 * Math.PI * 2, ma = (minute / 60) * Math.PI * 2;
  g.strokeStyle = INK; g.lineCap = "round";
  g.lineWidth = 16; g.beginPath(); g.moveTo(c, cy); g.lineTo(c + 70 * Math.sin(ha), cy - 70 * Math.cos(ha)); g.stroke();
  g.lineWidth = 10; g.beginPath(); g.moveTo(c, cy); g.lineTo(c + 112 * Math.sin(ma), cy - 112 * Math.cos(ma)); g.stroke();
  p.ell(c, cy, 12, 12, GOLD, 4);
  g.fillStyle = "rgba(255,255,255,.55)"; g.beginPath(); g.ellipse(c - 80, cy - 90, 40, 18, -0.7, 0, 7); g.fill();
};
/** big word centred on the canvas, shrunk to fit its width */
const fxBang = (p: Pen, s: string, col: string, size = 240) => {
  const cw = p.g.canvas.width, ch = p.g.canvas.height;
  p.g.font = `900 ${size}px "DejaVu Sans", Arial, sans-serif`;
  const fit = Math.min(size, size * (0.9 * cw) / Math.max(1, p.g.measureText(s).width));
  text(p, s, cw / 2, ch / 2, fit, col);
};
const fxQ = (p: Pen) => text(p, "?", 150, 160, 260, "#ffd23a");
const fxArrow = (p: Pen, label: string, col: string) => {
  p.poly([[150, 20], [270, 150], [190, 150], [190, 330], [110, 330], [110, 150], [30, 150]], col, 14);
  if (label) text(p, label, 150, 250, 90, "#ffffff");
};
const fxStar = (p: Pen) => {
  const pts: [number, number][] = [];
  for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + (k * Math.PI) / 5, r = k % 2 ? 60 : 150; pts.push([200 + r * Math.cos(a), 200 + r * Math.sin(a)]); }
  p.g.fillStyle = "rgba(255,240,170,.35)"; p.g.beginPath(); p.g.arc(200, 200, 190, 0, 7); p.g.fill();
  p.poly(pts, "#fff0a0", 12);
};
const fxSun = (p: Pen, label: string) => {
  const g = p.g;
  for (let k = 0; k < 12; k++) { const a = (k / 12) * Math.PI * 2; p.poly([[250 + 150 * Math.cos(a - 0.12), 250 + 150 * Math.sin(a - 0.12)], [250 + 235 * Math.cos(a), 250 + 235 * Math.sin(a)], [250 + 150 * Math.cos(a + 0.12), 250 + 150 * Math.sin(a + 0.12)]], "#ffb02e", 10); }
  p.ell(250, 250, 150, 150, "#ffd23a", 14);
  if (label) text(p, label, 250, 260, 96, "#ffffff");
  void g;
};
const fxPoster = (p: Pen) => {
  p.poly([[30, 30], [570, 20], [580, 790], [20, 800]], "#f3ead2", 12);
  text(p, "REWARD", 300, 120, 100, "#c0353a");
  text(p, "\u00a320,000", 300, 300, 120, "#2e6fbe");
  text(p, "for a way to", 300, 470, 52);
  text(p, "find a ship", 300, 540, 52);
  text(p, "at sea", 300, 610, 52);
};
const fxChest = (p: Pen) => {
  p.poly([[60, 200], [440, 200], [420, 400], [80, 400]], "#8a5532", 14);
  p.poly([[50, 120], [450, 120], [440, 210], [60, 210]], "#a8703c", 12);
  for (let k = 0; k < 9; k++) p.ell(110 + k * 35, 200 - (k % 3) * 18, 30, 16, GOLD, 6);
  p.poly([[230, 230], [270, 230], [270, 290], [230, 290]], "#e8c45a", 8);
};
const fxMap = (p: Pen, u: number) => {
  const g = p.g;
  p.poly([[20, 40], [580, 20], [590, 400], [30, 420]], "#f0deb0", 12);
  g.fillStyle = "#7fb06a";
  g.beginPath(); g.ellipse(470, 140, 70, 90, 0.3, 0, 7); g.fill(); // home
  g.beginPath(); g.ellipse(90, 300, 60, 80, -0.2, 0, 7); g.fill();
  text(p, "HOME", 470, 150, 34);
  g.setLineDash([18, 14]); g.strokeStyle = "#c0353a"; g.lineWidth = 9; g.beginPath();
  const n = Math.round(30 * u);
  for (let k = 0; k <= n; k++) { const s = k / 30; g.lineTo(450 - 230 * s, 190 + 60 * Math.sin(s * 3)); }
  g.stroke(); g.setLineDash([]);
  if (u > 0.95) text(p, "X", 220, 210, 90, "#c0353a");
};
const fxCar = (p: Pen) => {
  p.poly([[40, 230], [80, 150], [180, 140], [250, 70], [400, 70], [470, 150], [560, 170], [570, 250], [40, 260]], "#e2453c", 14);
  p.poly([[270, 90], [390, 90], [440, 150], [250, 150]], "#bfe3f6", 8);
  for (const x of [150, 450]) { p.ell(x, 260, 55, 55, "#2a2a32", 12); p.ell(x, 260, 22, 22, "#cfd3da", 6); }
};
const fxStopwatch = (p: Pen, a: number) => {
  const g = p.g;
  p.poly([[180, 20], [220, 20], [220, 60], [180, 60]], "#cfd3da", 8);
  p.ell(200, 220, 160, 160, "#e2453c", 14); p.ell(200, 220, 125, 125, "#fbf8ef", 8);
  g.strokeStyle = INK; g.lineWidth = 12; g.lineCap = "round"; g.beginPath(); g.moveTo(200, 220); g.lineTo(200 + 100 * Math.sin(a), 220 - 100 * Math.cos(a)); g.stroke();
};
const fxSteam = (p: Pen) => { for (const [x, y, r] of [[80, 220, 60], [150, 150, 75], [240, 100, 90], [330, 160, 60]] as const) p.ell(x, y, r, r * 0.85, "#f4f4f8", 10); };
const fxBag = (p: Pen) => {
  p.poly([[150, 90], [250, 90], [230, 140], [330, 220], [350, 380], [50, 380], [70, 220], [170, 140]], "#c9a46a", 14);
  p.poly([[140, 80], [260, 80], [255, 110], [145, 110]], "#8a5532", 8);
  text(p, "\u00a3", 200, 280, 140, GOLD);
};
const fxSeaClock = (p: Pen, k: number) => {
  // H1..H3: brass boxes with dials and balance arms
  const g = p.g, s = 1 - k * 0.12;
  p.poly([[100, 120], [400, 120], [400, 420], [100, 420]].map(([x, y]) => [250 + (x - 250) * s, 270 + (y - 270) * s] as [number, number]), "#e0b64a", 14);
  p.ell(250, 260, 80 * s, 80 * s, "#fbf8ef", 8);
  g.strokeStyle = GOLD_D; g.lineWidth = 12; g.beginPath(); g.moveTo(120, 140); g.lineTo(380, 400); g.moveTo(380, 140); g.lineTo(120, 400); g.stroke();
  p.ell(250, 260, 80 * s, 80 * s, "#fbf8ef", 8);
};
const fxPage = (p: Pen, n: number) => { p.poly([[20, 20], [280, 20], [280, 320], [20, 320]], "#fbf8ef", 12); p.poly([[20, 20], [280, 20], [280, 80], [20, 80]], "#e2453c", 8); text(p, String(1730 + n * 5), 150, 200, 76); };
const fxSplashBig = (p: Pen, u: number) => fxSplash(p, u);
const fxRay = (p: Pen) => { const g = p.g, gr = g.createRadialGradient(250, 250, 10, 250, 250, 250); gr.addColorStop(0, "rgba(255,220,140,.75)"); gr.addColorStop(1, "rgba(255,200,120,0)"); g.fillStyle = gr; g.fillRect(0, 0, 500, 500); };

const fx = (out: Stage, key: string, cw: number, ch: number, draw: (p: Pen) => void, at: V3, w: number, h: number, extra: Partial<FxPlace> = {}) =>
  out.fx.push({ key, cw, ch, draw, x: at[0], y: at[1], z: at[2], w, h, ...extra });
const pop = (t: number, t0: number) => { const u = (t - t0) * FPS; return u < 0 ? 0 : u < 4 ? (u / 4) * 1.15 : u < 7 ? 1.15 - 0.05 * (u - 4) : 1; };
const burst = (out: Stage, key: string, t: number, t0: number, at: V3, size: number, col = "#fff3b0") => {
  if (t < t0 || t > t0 + 0.5) return;
  const k = Math.round((t - t0) * 18);
  fx(out, key + k, 500, 500, (p) => fxBurst(p, k / 9, col), at, size, size);
};
const steam = (out: Stage, t: number, head: V3, s = 1) => {
  for (const side of [-1, 1]) {
    const u = (t * 1.6 + (side > 0 ? 0.5 : 0)) % 1;
    fx(out, "steam", 420, 300, fxSteam, [head[0] + side * (0.38 + 0.25 * u) * s, head[1] + (0.1 + 0.5 * u) * s, head[2] + 0.05], 0.4 * s * (0.6 + 0.6 * u), 0.29 * s * (0.6 + 0.6 * u));
  }
};

// ---------------- the cast per shot ----------------
const HERO = (hair = "#6b4226", skin = HEAD) => W(1, hero(hair, skin), "hero" + hair + skin);
const OLD = "#eeeeee";
const sway = (t: number, k = 0) => 0.05 * Math.sin(t * 2.2 + k);
const experts = (out: Stage, cam: CamInfo, t: number, mode: "laugh" | "stern", xs: number[]) => {
  xs.forEach((x, i) => {
    const z = -0.5 - (i % 2) * 0.5;
    person(out, cam, t, W(20 + i, EXPERT(i), "ex" + i), HA(x, 0.02, z),
      mode === "laugh" ? { mode: "stand", expr: i % 3 === 1 ? "grin" : "laugh", wave: Math.sin(t * 9 + i * 1.7), headTilt: 0.08 * Math.sin(t * 10 + i) }
        : { mode: "stand", expr: "stern", look: 0.5 });
  });
};

export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  const deck = (x: number, z: number) => cam.deck(x, z);
  switch (id) {
    case 1:
      person(out, cam, t, HERO(), SH(0, 0.04, 0), { mode: "stand", expr: "grin", headTilt: sway(t) });
      fx(out, "watch12", 400, 460, (p) => fxWatch(p, 10, 10), SH(0.1, 1.05, 0.3), 0.32, 0.37);
      burst(out, "gl1", t, 0.9, SH(0.12, 1.05, 0.35), 0.45);
      break;
    case 2: experts(out, cam, t, "laugh", [-3.2, -2.0, -0.8, 0.4, 1.6, 2.8]);
      for (const [t0, x, y] of [[2.6, -2.4, 2.6], [3.1, 0.2, 2.8], [3.6, 2.2, 2.6]] as const) if (t > t0) fx(out, "ha" + x, 500, 300, (p) => fxBang(p, "HA!", "#ffd23a", 170), HA(x, y, 0), 0.9 * pop(t, t0), 0.54 * pop(t, t0), { rot: 0.15 * Math.sin(x) });
      break;
    case 3:
      person(out, cam, t, W(20, EXPERT(0), "ex0"), HA(0, 0.02, -0.4), { mode: "stand", expr: "grin", look: 0.3, wave: t > 5.5 ? Math.sin(t * 7) : undefined, headTilt: 0.06 * Math.sin(t * 5) });
      person(out, cam, t, W(21, EXPERT(1), "ex1"), HA(-1.4, 0.02, -1.2), { mode: "stand", expr: "laugh", wave: Math.sin(t * 9) });
      fx(out, "q3", 300, 300, fxQ, HA(0.55, 2.4, -0.3), 0.4 * pop(t, 5.0), 0.4 * pop(t, 5.0));
      break;
    case 4:
      experts(out, cam, t, "laugh", [-1.6, -0.2, 1.2]);
      fx(out, "haha", 500, 300, (p) => fxBang(p, "HA HA!", "#ffd23a", 140), HA(0.2, 2.9, 0), 1.6 * pop(t, 6.6), 0.96 * pop(t, 6.6));
      break;
    case 5: {
      person(out, cam, t, W(30, CAPTAIN, "cap"), deck(0.2, -0.3), { mode: "stand", expr: "dazed", look: 0.4 }, { roll: cam.roll });
      for (let i = 0; i < 3; i++) person(out, cam, t, W(31 + i, SAILOR(i), "sl" + i), deck(-3 + i * 1.6, 0.4 - i * 0.5), { mode: "stand", expr: i === 1 ? "nervous" : "dazed", look: -0.3 }, { roll: cam.roll });
      if (t > 10.0) for (const [k, x] of [[0, -1.5], [1, 0.4], [2, 2.0]] as const) fx(out, "q" + k, 300, 300, fxQ, (() => { const d = deck(x, -0.2); return [d[0], d[1] + 2.6 + 0.1 * Math.sin(t * 4 + k), d[2]] as V3; })(), 0.6 * pop(t, 10.0 + k * 0.15), 0.6 * pop(t, 10.0 + k * 0.15));
      break;
    }
    case 6: {
      person(out, cam, t, W(30, CAPTAIN, "cap"), deck(0, -0.4), { mode: "stand", expr: "neutral", look: 0.1, headTilt: -0.12 }, { roll: cam.roll });
      const d = deck(0, -0.4);
      fx(out, "star", 400, 400, fxStar, [d[0] - 0.6, d[1] + 3.3, d[2] - 1.0], 0.7 * pop(t, 11.9), 0.7 * pop(t, 11.9));
      if (t > 12.9) fx(out, "arrN", 300, 350, (p) => fxArrow(p, "N", "#3f9a57"), [d[0] + 0.7, d[1] + 2.5, d[2] - 0.2], 0.45 * pop(t, 12.9), 0.52 * pop(t, 12.9));
      for (const [s, t0] of [[-1, 14.1], [1, 14.5]] as const) if (t > t0) fx(out, "arrEW" + s, 300, 350, (p) => fxArrow(p, "?", "#e2453c"), [d[0] + s * 0.9, d[1] + 1.6, d[2] + 0.2], 0.45 * pop(t, t0), 0.52 * pop(t, t0), { rot: -s * Math.PI / 2 });
      break;
    }
    case 7: {
      person(out, cam, t, W(30, CAPTAIN, "cap"), deck(0, -0.2), { mode: "stand", expr: "dazed", wave: Math.sin(t * 5) * 0.5, headTilt: 0.1 * Math.sin(t * 3) }, { roll: cam.roll });
      const d = deck(0, -0.2);
      fx(out, "q7", 300, 300, fxQ, [d[0] + 0.45, d[1] + 2.3 + 0.05 * Math.sin(t * 6), d[2] + 0.1], 0.45 * pop(t, 15.3), 0.45 * pop(t, 15.3));
      break;
    }
    case 8: break;
    case 9:
      if (t > T.crash) {
        fx(out, "crash", 500, 300, (p) => fxBang(p, "CRASH!", "#ff6a3a", 150), SE(-3, 6, -10), 3.6 * pop(t, T.crash), 2.2 * pop(t, T.crash));
        const u = Math.min(1, (t - T.crash) / 0.6);
        fx(out, "spl" + Math.round(u * 10), 800, 800, (p) => fxSplashBig(p, Math.round(u * 10) / 10), SE(1, 1.6, -15.5), 6, 6, { soft: true });
      }
      break;
    case 10:
      person(out, cam, t, W(25, EXPERT(5), "ex5"), HA(0.9, 0.02, -0.2), { mode: "stand", expr: "grin", wave: t > 22.3 ? Math.sin(t * 5) * 0.6 : undefined });
      fx(out, "poster", 600, 820, fxPoster, HA(-0.6, 2.4, -1.0), 1.3 * pop(t, T.reward), 1.78 * pop(t, T.reward));
      fx(out, "chest", 500, 420, fxChest, HA(0.2, 1.15, 0.5), 1.1 * pop(t, 23.2), 0.92 * pop(t, 23.2));
      for (let i = 0; i < 4; i++) person(out, cam, t, W(40 + i, SAILOR(i), "crowd" + i), HA(-2.6 + i * 1.7, 0.02, 2.0 + (i % 2) * 0.6), { mode: "stand", expr: t > 23.3 ? "shock" : "neutral", look: 0 });
      break;
    case 11:
      person(out, cam, t, HERO(), SH(0, 0.04, 0), { mode: "stand", expr: t > T.idea + 0.3 ? "grin" : "neutral", look: 0.2, wave: t > T.idea ? Math.sin(t * 6) * 0.5 : undefined });
      fx(out, "bang11", 500, 300, (p) => fxBang(p, "!", "#ffd23a"), SH(0.5, 2.55, 0.1), 0.7 * pop(t, T.idea), 0.42 * pop(t, T.idea));
      burst(out, "id", t, T.idea, SH(0.5, 2.5, 0.12), 0.9);
      break;
    case 12: {
      const a = t * 1.2;
      fx(out, "arcL", 300, 350, (p) => fxArrow(p, "", "#ffd23a"), GL(-4.8, 0.6 * Math.sin(a), 1), 0.9, 1.05, { rot: Math.PI * 1.15 });
      fx(out, "arcR", 300, 350, (p) => fxArrow(p, "", "#ffd23a"), GL(4.8, -0.6 * Math.sin(a), 1), 0.9, 1.05, { rot: Math.PI * 0.15 });
      break;
    }
    case 13: {
      person(out, cam, t, W(30, CAPTAIN, "cap"), deck(0, -0.4), { mode: "stand", expr: "smile", headTilt: -0.15, look: 0 }, { roll: cam.roll });
      const d = deck(0, -0.4);
      fx(out, "sun12", 500, 500, (p) => fxSun(p, "12:00"), [d[0] - 0.4, d[1] + 3.9, d[2] - 1.6], 1.4 * pop(t, 30.5), 1.4 * pop(t, 30.5));
      break;
    }
    case 14: {
      person(out, cam, t, W(30, CAPTAIN, "cap"), deck(0, -0.2), { mode: "stand", expr: t > 32.9 ? "shock" : "neutral", look: 0.2 }, { roll: cam.roll });
      const d = deck(0, -0.2);
      fx(out, "watch3", 400, 460, (p) => fxWatch(p, 3, 0), [d[0] + 0.12, d[1] + 1.1, d[2] + 0.4], 0.3 * pop(t, 31.75), 0.35 * pop(t, 31.75));
      break;
    }
    case 15: {
      person(out, cam, t, W(30, CAPTAIN, "cap"), deck(0.6, -0.6), { mode: "stand", expr: t > 34.6 ? "grin" : "smile", look: -0.4 }, { roll: cam.roll });
      const d = deck(-0.3, 0.2), u = clamp01((t - 33.5) / 1.3);
      fx(out, "map" + Math.round(u * 30), 610, 440, (p) => fxMap(p, Math.round(u * 30) / 30), [d[0] + 0.3, d[1] + 1.15, d[2] + 0.6], 0.8, 0.58);
      break;
    }
    case 16: {
      const cx = lerp(-7, 7, clamp01((t - 35.5) / 3.2));
      fx(out, "car", 610, 330, fxCar, RO(cx, 0.75, 0), 2.6, 1.4);
      const k = Math.floor(t * 6) % 12;
      fx(out, "sw" + k, 400, 400, (p) => fxStopwatch(p, (k / 12) * Math.PI * 2), RO(cx, 2.2, 0), 0.9, 0.9);
      break;
    }
    case 17:
      person(out, cam, t, HERO(), SH(0, 0.04, 0), { mode: "stand", expr: "stern", look: -0.2, wave: 0.4 });
      fx(out, "q17", 300, 300, fxQ, SH(0.55, 2.45, 0.1), 0.45 * pop(t, 39.05), 0.45 * pop(t, 39.05));
      break;
    case 18:
      person(out, cam, t, HERO(), SH(1.3, 0.04, -2.1), { mode: "stand", expr: "neutral", look: 0.6 });
      break;
    case 19: {
      for (let i = 0; i < 2; i++) person(out, cam, t, W(31 + i, SAILOR(i), "sl" + i), deck(-0.8 - i * 1.4, -0.4 + i * 0.3), { mode: "stand", expr: "dazed", headTilt: 0.15 * Math.sin(t * 3 + i) }, { roll: cam.roll });
      if (t > 43.4) { const d = deck(0.6, 0.6); fx(out, "bang19", 500, 300, (p) => fxBang(p, "?!", "#ffd23a"), [d[0], d[1] + 3.1, d[2]], 0.8 * pop(t, 43.4), 0.48 * pop(t, 43.4)); }
      break;
    }
    case 20: {
      const hair = t < 45.6 ? "#6b4226" : t < 46.4 ? "#9a9a9a" : OLD;
      person(out, cam, t, HERO(hair), SH(0, 0.04, -0.5), { mode: "stand", expr: t < 46.4 ? "stern" : "smile_closed", headTilt: sway(t) });
      for (const [k, t0, x] of [[0, 44.9, -1.5], [1, 45.6, -0.6], [2, 46.3, 1.3]] as const) if (t > t0) fx(out, "sc" + k, 500, 540, (p) => fxSeaClock(p, k), SH(x, 1.35, -1.1), 0.55 * pop(t, t0), 0.6 * pop(t, t0));
      if (t > 46.6) fx(out, "h4", 400, 460, (p) => fxWatch(p, 10, 10), SH(0.4, 1.12, -0.95), 0.28 * pop(t, 46.6), 0.32 * pop(t, 46.6));
      for (let n = 0; n < 6; n++) { const u = (t - 44.6) / 2.6 - n * 0.14; if (u > 0 && u < 0.4) fx(out, "pg" + n, 300, 340, (p) => fxPage(p, n), SH(-1.3 + u * 6, 2.3 + u * 2, 0.4), 0.45, 0.5, { rot: u * 4 }); }
      break;
    }
    case 21: break;
    case 22:
      if (t > 49.8) fx(out, "d81", 600, 300, (p) => fxBang(p, "81 DAYS", "#ffffff", 120), SE(3, 6.5, 5), 3.6 * pop(t, 49.8), 1.8 * pop(t, 49.8));
      break;
    case 23: {
      person(out, cam, t, W(33, SAILOR(2), "sl2"), deck(0, -0.2), { mode: "stand", expr: t > T.five ? "shock" : "neutral", look: 0 }, { roll: cam.roll });
      const d = deck(0, -0.2);
      fx(out, "watchok", 400, 460, (p) => fxWatch(p, 10, 10), [d[0] + 0.12, d[1] + 1.1, d[2] + 0.4], 0.3, 0.35);
      if (t > T.five) fx(out, "fives", 500, 300, (p) => fxBang(p, "5 sec", "#7ccf6a", 150), [d[0] - 0.05, d[1] + 2.45, d[2] + 0.2], 0.75 * pop(t, T.five), 0.45 * pop(t, T.five));
      burst(out, "gl23", t, T.five, [d[0] + 0.22, d[1] + 1.25, d[2] + 0.4], 0.5);
      break;
    }
    case 24: {
      experts(out, cam, t, "stern", [-2.0, -0.8, 0.4]);
      const mad = t > T.purple;
      person(out, cam, t, HERO("#9a9a9a", mad ? PURPLE : HEAD), HA(0.5, 0.02, 1.3), { mode: "stand", expr: mad ? "pained" : "nervous", look: -0.6, wave: mad ? Math.sin(t * 12) : undefined });
      if (mad) steam(out, t, HA(0.5, 1.75, 1.3));
      break;
    }
    case 25:
      person(out, cam, t, W(20, EXPERT(0), "ex0"), HA(-1.0, 0.02, -0.5), { mode: "stand", expr: t > T.luck ? "smile_closed" : "stern", look: 0.3, headTilt: -0.08, wave: t > T.luck ? 0.6 : undefined });
      break;
    case 26:
      person(out, cam, t, W(50, KING, "king"), PA(0, 0.42, -0.85), { mode: "stand", expr: t > 59.2 ? "grin" : "neutral", look: 0 });
      fx(out, "watchK", 400, 460, (p) => fxWatch(p, 10, 10), PA(0.35, 1.55, -0.45), 0.3, 0.34);
      burst(out, "glk", t, 59.0, PA(0.35, 1.6, -0.4), 0.5);
      for (const x of [-2.4, 2.4]) person(out, cam, t, W(51 + (x > 0 ? 1 : 0), SAILOR(x > 0 ? 1 : 0), "guard" + x), PA(x, 0.02, 0.2), { mode: "stand", expr: "stern" });
      break;
    case 27:
      person(out, cam, t, HERO(OLD), PA(0.6, 0.02, 1.4), { mode: "stand", expr: "laugh", wave: Math.sin(t * 8) });
      person(out, cam, t, W(50, KING, "king"), PA(-0.3, 0.42, -0.85), { mode: "stand", expr: "smile" });
      fx(out, "bag", 400, 400, fxBag, PA(0.25, 1.2, 1.7), 0.55 * pop(t, T.prize), 0.55 * pop(t, T.prize));
      burst(out, "glb", t, T.prize, PA(0.25, 1.3, 1.75), 0.8);
      break;
    case 28:
      person(out, cam, t, HERO(OLD), SH(0, 0.04, 0), { mode: "stand", expr: "relief", headTilt: 0.05 * Math.sin(t * 1.5) });
      fx(out, "ray", 500, 500, fxRay, SH(-0.9, 2.6, -0.6), 2.4, 2.4, { soft: true });
      break;
  }
  return out;
};
export const _keep = { smooth };
