// Who stands where in "The Great Stink". People: white-headed stick cards in Victorian black. Effects: stink, pipes, bin.
import * as THREE from "three";
import { Pen, bodyFront, INK, fxBurst, fxContact, fxPuff, Outfit, FrontOpts, Expr } from "../bridge/toon";
import { Place, FxPlace, Stage } from "../bridge/cast";
import { FPS, T, RA, MA, TA, runZ, minRun, clamp01, smooth, lerp, V3 } from "./story";
import WORDS from "./words.json";

export type CamInfo = { pos: THREE.Vector3; right: THREE.Vector3; sun: THREE.Vector3 };

const HEAD = "#f7f4ee";
const base = { boots: INK, skin: HEAD, build: "stick" as const };
const MP = (v: number): Outfit => ({ ...base, jacket: ["#26262e", "#2e2a3a", "#3a2e2a"][v % 3], pants: ["#5a5a66", "#4a4a52", "#6a6258"][v % 3], hat: v % 4 === 3 ? "hair" : "tophat", hair: "#5a3a20", buttons: "#c9cdd6", moustache: ["#5a3a20", undefined, "#9a9aa4", "#3a2a1a"][v % 4] });
const DIZZY: Outfit = { ...base, jacket: "#22222c", pants: "#4a4a52", hat: "wig", hair: "#1d1a22", buttons: "#e8e4dc", moustache: "#1d1a22", sash: "#f4f1ea" };
const BAZ: Outfit = { ...base, jacket: "#4a3a2a", pants: "#3a3a44", hat: "tophat", buttons: "#e8c45a", moustache: "#3a2a1a", build: "stout" };
const WORKER: Outfit = { ...base, jacket: "#7a5a3a", pants: "#4a4038", hat: "cap", cap: "#3a3a44" };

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

// ---------------- effects ----------------
const text = (p: Pen, s: string, x: number, y: number, size: number, col = INK) => {
  const g = p.g; g.font = `900 ${size}px "DejaVu Sans", Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle";
  g.lineWidth = size * 0.14; g.strokeStyle = INK; g.lineJoin = "round"; if (col !== INK) g.strokeText(s, x, y); g.fillStyle = col; g.fillText(s, x, y);
};
/** three wavy green stink lines on 300 x 400, phase k 0..7 */
const fxStink = (p: Pen, k: number) => {
  const g = p.g; g.lineCap = "round";
  for (let i = 0; i < 3; i++) {
    const x0 = 70 + i * 80; g.beginPath();
    for (let y = 380; y > 30; y -= 10) { const x = x0 + 22 * Math.sin(y / 38 + k * 0.8 + i); y === 380 ? g.moveTo(x, y) : g.lineTo(x, y); }
    g.strokeStyle = INK; g.lineWidth = 20; g.stroke(); g.strokeStyle = "#8fd14a"; g.lineWidth = 11; g.stroke();
  }
};
const fxCloud = (p: Pen) => { const g = p.g, r = g.createRadialGradient(150, 150, 10, 150, 150, 150); r.addColorStop(0, "rgba(140,200,70,0.75)"); r.addColorStop(1, "rgba(140,200,70,0)"); g.fillStyle = r; g.fillRect(0, 0, 300, 300); };
const fxCloudL = (p: Pen) => { const g = p.g, r = g.createRadialGradient(150, 150, 10, 150, 150, 150); r.addColorStop(0, "rgba(140,200,70,0.4)"); r.addColorStop(1, "rgba(140,200,70,0)"); g.fillStyle = r; g.fillRect(0, 0, 300, 300); };
const fxGush = (p: Pen, k: number) => { const g = p.g; g.lineCap = "round"; g.strokeStyle = INK; g.lineWidth = 46; g.beginPath(); g.moveTo(40, 40); g.quadraticCurveTo(170, 40, 200, 380); g.stroke(); g.strokeStyle = "#7a5a2a"; g.lineWidth = 32; g.stroke(); for (let i = 0; i < 4; i++) p.ell(200 + ((i * 37 + k * 23) % 80) - 40, 360 + ((i * 13 + k * 7) % 30), 16, 10, "#8a6a3a", 4); };
const fxPipe = (p: Pen) => { p.poly([[10, 40], [170, 40], [170, 130], [10, 130]], "#4a4a52", 8); p.ell(170, 85, 28, 50, "#2c2c34", 8); };
const fxBubble = (p: Pen) => { p.ell(60, 60, 40, 34, "#a8b85a", 6); p.ell(48, 46, 9, 7, "#e8f0b0", 0); };
const fxThermo = (p: Pen, u: number) => { p.poly([[70, 20], [130, 20], [130, 330], [70, 330]], "#ffffff", 8); const h = 40 + 260 * u; p.poly([[84, 330 - h], [116, 330 - h], [116, 330], [84, 330]], "#e2453c", 0); p.ell(100, 350, 46, 46, "#e2453c", 8); };
const fxBin = (p: Pen, k: number) => {
  p.poly([[90, 140], [410, 140], [380, 490], [120, 490]], "#8a929e", 10);
  for (let x = 150; x < 380; x += 50) p.line([[x, 160], [x - 8 + (x - 250) * 0.05, 470]], "#6f7884", 8, false);
  p.poly([[70, 110], [430, 110], [430, 150], [70, 150]], "#9aa2ae", 9); p.poly([[200, 60], [300, 60], [300, 110], [200, 110]], "#9aa2ae", 8);
  p.ell(160, 140, 50, 22, "#7a6a3a", 6); p.ell(330, 138, 40, 18, "#6a8a3a", 6);
  for (let i = 0; i < 7; i++) { const a = i * 0.9 + k * 0.7, x = 250 + 180 * Math.cos(a), y = 70 + 60 * Math.sin(a * 1.3); p.ell(x, y, 9, 7, INK, 0); p.ell(x - 6, y - 7, 7, 4, "#ffffff", 3); p.ell(x + 6, y - 7, 7, 4, "#ffffff", 3); }
};
const fxBoat = (p: Pen) => { p.poly([[20, 120], [480, 120], [420, 200], [80, 200]], "#7a4a2a", 9); p.poly([[60, 90], [180, 90], [180, 120], [60, 120]], "#f4f1ea", 7); p.poly([[200, 80], [330, 80], [330, 120], [200, 120]], "#f4f1ea", 7); text(p, "LIME", 130, 106, 26, "#4a4a52"); };
const fxHanky = (p: Pen) => { p.poly([[20, 30], [180, 20], [170, 150], [30, 160]], "#ffffff", 8); p.line([[40, 50], [160, 45]], "#9fb8e0", 6, false); };
const fxPapers = (p: Pen, k: number) => { for (let i = 0; i < 4; i++) { const g = p.g; g.save(); g.translate(60 + i * 70, 80 + ((i * 37 + k * 19) % 60)); g.rotate((i - 1.5) * 0.4 + k * 0.3); p.poly([[-30, -40], [30, -40], [30, 40], [-30, 40]], "#f4ecd2", 6); for (let l = 0; l < 3; l++) p.line([[-18, -20 + l * 18], [18, -20 + l * 18]], "#9a8a6a", 5, false); g.restore(); } };
const fxCurtain = (p: Pen, k: number) => { p.poly([[30, 20], [270, 20], [250, 360], [50, 360]], "#b8323a", 9); for (let x = 70; x < 250; x += 45) p.line([[x, 30], [x + 6, 350]], "#8a2228", 7, false); for (let i = 0; i < 5; i++) p.ell(70 + i * 40, 370 + ((i * 29 + k * 31) % 40), 7, 11, "#d8f0a0", 3); };
const fxBucket = (p: Pen) => { p.poly([[30, 40], [230, 40], [205, 220], [55, 220]], "#c9cdd6", 9); p.ell(130, 40, 100, 20, "#d8f0a0", 7); text(p, "LIME", 130, 140, 40, "#4a4a52"); };
const fxDays = (p: Pen, d: number) => { p.poly([[20, 40], [280, 40], [280, 300], [20, 300]], "#ffffff", 8); p.poly([[20, 40], [280, 40], [280, 110], [20, 110]], "#2a4a8a", 8); text(p, "DAY", 150, 76, 40, "#ffffff"); text(p, String(d), 150, 205, 110, "#1d1a22"); };
const fxLaw = (p: Pen) => { const g = p.g; g.save(); g.translate(200, 110); g.rotate(-0.2); g.strokeStyle = "#c8282e"; g.lineWidth = 14; g.strokeRect(-170, -70, 340, 140); text(p, "LAW", 0, 4, 110, "#c8282e"); g.restore(); };
const fxGlow = (p: Pen, c: string) => { const g = p.g, r = g.createRadialGradient(128, 128, 0, 128, 128, 128); r.addColorStop(0, c); r.addColorStop(1, "rgba(255,200,120,0)"); g.fillStyle = r; g.fillRect(0, 0, 256, 256); };
const fxFlow = (p: Pen, k: number) => { p.poly([[0, 0], [400, 0], [400, 200], [0, 200]], "#4a6a6a", 0); for (let i = 0; i < 10; i++) p.line([[((i * 53 + k * 40) % 440) - 40, 20 + i * 18], [((i * 53 + k * 40) % 440) + 20, 20 + i * 18]], "#9fc0c0", 6, false); };

const fx = (out: Stage, key: string, cw: number, ch: number, draw: (p: Pen) => void, at: V3, w: number, h: number, extra: Partial<FxPlace> = {}) =>
  out.fx.push({ key, cw, ch, draw, x: at[0], y: at[1], z: at[2], w, h, ...extra });
const pop = (t: number, t0: number) => { const u = (t - t0) * FPS; return u < 0 ? 0 : u < 4 ? (u / 4) * 1.15 : u < 7 ? 1.15 - 0.05 * (u - 4) : 1; };
const burst = (out: Stage, key: string, t: number, t0: number, at: V3, size: number, col = "#fff3b0", len = 0.5) => {
  if (t < t0 || t > t0 + len) return;
  const k = Math.round(((t - t0) / len) * 9);
  fx(out, key + k, 500, 500, (p) => fxBurst(p, k / 9, col), at, size, size);
};
const stink = (out: Stage, t: number, at: V3, s: number, ph = 0) => { const k = Math.floor(t * 8 + ph) % 8; fx(out, "stk" + k, 300, 400, (p) => fxStink(p, k), at, 0.6 * s, 0.8 * s); };
const hanky = (out: Stage, at: V3) => fx(out, "hanky", 200, 180, fxHanky, [at[0] + 0.05, at[1] + 1.25, at[2] + 0.08], 0.17, 0.15);

export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  switch (id) {
    case 1: { // MPs pour out of Parliament holding their noses
      for (let k = 0; k < 7; k++) {
        const z = runZ(t) - (k > 0 ? 0.7 + Math.floor((k - 1) / 2) * 0.9 : 0) , x = k === 0 ? 0 : (k % 2 ? -0.75 : 0.75) + 0.2 * Math.sin(k);
        const p0 = RA(x, 0, z);
        person(out, cam, t, W(k, MP(k), "mp" + k), p0, { mode: "march", phase: (t * 2.6 + k * 0.3) % 1, expr: gag(t, k), wave: 0.95, headTilt: 0.08 * Math.sin(t * 9 + k) }, { roll: 0.06 * Math.sin(t * 7 + k) });
        if (k % 2 === 0) hanky(out, p0);
      }
      for (let k = 0; k < 3; k++) stink(out, t, RA(-0.9 + k * 0.9, 2.15, runZ(t) + 0.3 - (k % 2) * 0.8), 0.75, k * 2);
      fx(out, "cloudL", 300, 300, fxCloudL, RA(0, 1.4, -6.5), 7, 4, { soft: true });
      break;
    }
    case 2: { // pipes gushing into the river
      for (let k = 0; k < 8; k++) {
        const x = 44 + k * 3.2, kk = Math.floor(t * 8 + k) % 4;
        fx(out, "pipe", 180, 170, fxPipe, RA(x, -0.3, 6.25), 1.1, 1.0);
        fx(out, "gush" + kk, 300, 420, (p) => fxGush(p, kk), RA(x + 0.6, -0.75, 6.6), 1.1, 1.5);
      }
      for (let k = 0; k < 10; k++) person(out, cam, t, W(20 + k, k % 3 ? WORKER : MP(k), "lon" + (k % 3)), RA(42 + k * 2.6, 0, 3.5 - (k % 2) * 1.2), { mode: "stand", expr: k % 2 ? "nervous" : "neutral", wave: k % 3 === 0 ? 0.95 : undefined });
      for (let k = 0; k < 6; k++) stink(out, t, RA(44 + k * 4.5, 0.2, 9 + (k % 2) * 2), 2.4, k);
      break;
    }
    case 3: { // the river cooks; the bin the size of a city
      const heat = smooth((t - 12.3) / 2.8);
      fx(out, "thermo" + Math.round(heat * 10), 200, 400, (p) => fxThermo(p, Math.round(heat * 10) / 10), RA(8.75, 1.75, 9.4), 0.45, 0.9);
      for (let k = 0; k < 14; k++) { const ph = (t * 1.5 + hh(k, 3) * 3) % 1; if (ph < 0.7) fx(out, "bub", 120, 120, fxBubble, RA(5 + hh(k, 1) * 7, -1.15 + ph * 0.1, 10 + hh(k, 2) * 9), 0.2 + ph * 0.25, 0.2 + ph * 0.25); }
      for (let k = 0; k < 6; k++) stink(out, t, RA(4 + k * 1.6, -0.3, 13 + (k % 3) * 2), 2.2, k * 3);
      if (t > T.bin - 0.2) { const kk = Math.floor(t * 6) % 6; fx(out, "bin" + kk, 500, 520, (p) => fxBin(p, kk), RA(8, 22, 120), 40 * pop(t, T.bin - 0.2), 41 * pop(t, T.bin - 0.2)); }
      break;
    }
    case 4: { // the Great Stink drifts onto Parliament
      const u = smooth((t - 19.6) / 4.6);
      for (let k = 0; k < 9; k++) fx(out, "cloud", 300, 300, fxCloud, RA(-6 + k * 3.2, 2 + 4 * u + (k % 3), lerp(12, -4, u) + (k % 2) * 2), 9, 6, { soft: true });
      for (let k = 0; k < 8; k++) stink(out, t, RA(-4 + k * 3, 3 + 3 * u, lerp(10, -3, u)), 4, k);
      break;
    }
    case 5: { // soaking the curtains
      person(out, cam, t, W(40, MP(0), "soak1"), MA(-0.95, 0, -2.2), { mode: "stand", expr: "pained", facing: 1, wave: 0.6 });
      person(out, cam, t, W(41, MP(1), "soak2"), MA(0.25, 0, -2.0), { mode: "stand", expr: "dazed", facing: -1, wave: 0.95 });
      hanky(out, MA(0.25, 0, -2.0));
      const kk = Math.floor(t * 6) % 6;
      fx(out, "curt" + kk, 300, 420, (p) => fxCurtain(p, kk), MA(-0.45, 1.25, -2.0), 0.6, 0.84);
      fx(out, "bucket", 260, 240, fxBucket, MA(-0.4, 0.3, -1.7), 0.42, 0.39);
      stink(out, t, MA(-1.5, 1.4, -2.6), 1.2); stink(out, t, MA(1.0, 1.5, -2.6), 1.2, 3);
      break;
    }
    case 6: { // lime in the river; nothing worked
      const bob = 0.05 * Math.sin(t * 2);
      fx(out, "boat", 500, 220, fxBoat, RA(-2, -0.9 + bob, 20), 2.6, 1.15);
      for (let i = 0; i < 2; i++) person(out, cam, t, W(50 + i, WORKER, "boatman" + i), RA(-2.6 + i * 1.1, -1.05 + bob, 19.9), { mode: "stand", expr: "pained", wave: Math.sin(t * 5 + i) }, { blob: false });
      for (let k = 0; k < 3; k++) { const ph = ((t - 26.4) * 0.8 + k * 0.33) % 1, kk = Math.min(11, Math.floor(ph * 12)); fx(out, "lime" + kk, 300, 300, (p) => fxPuff(p, kk / 12), RA(-1.2 + k * 0.5, -0.4 + ph * 1.2, 20.6), 1.6, 1.6, { soft: true }); }
      for (let k = 0; k < 5; k++) stink(out, t, RA(-5 + k * 2, -0.6, 22 + (k % 2)), 2.0, k);
      for (let k = 0; k < 5; k++) { const p0 = RA(-2.6 + k * 0.8, 0, -2.0 - (k % 2) * 0.6); person(out, cam, t, W(55 + k, MP(k), "gag" + k), p0, { mode: "stand", expr: gag(t, k), wave: 0.95, headTilt: 0.1 * Math.sin(t * 8 + k) }, { roll: 0.08 * Math.sin(t * 6 + k) }); if (k % 2) hanky(out, p0); }
      fx(out, "cloud", 300, 300, fxCloud, RA(-1, 1.2, -3), 6, 3.5, { soft: true });
      break;
    }
    case 7: { // the minister flees the meeting
      const z = minRun(t), p0 = MA(0, 0, z);
      person(out, cam, t, W(60, DIZZY, "dizzy"), p0, { mode: z < 2.5 ? "march" : "stand", phase: (t * 2.8) % 1, expr: "pained", wave: 0.95, headTilt: 0.08 * Math.sin(t * 9) }, { roll: 0.07 * Math.sin(t * 8) });
      hanky(out, p0);
      if (t > T.papers - 0.4) { const kk = Math.floor(t * 8) % 6; fx(out, "papers" + kk, 360, 220, (p) => fxPapers(p, kk), [0.45 + 300, 1.0, z - 0.2], 0.7, 0.42); }
      for (let k = 0; k < 4; k++) { const zz = minRun(t - 0.5 - k * 0.3), pk = MA((k % 2 ? -0.6 : 0.6), 0, zz - 0.9); person(out, cam, t, W(61 + k, MP(k), "fol" + k), pk, { mode: "march", phase: (t * 2.6 + k * 0.4) % 1, expr: gag(t, k), wave: 0.95 }); }
      stink(out, t, MA(-1.4, 1.4, -2.5), 1.4); stink(out, t, MA(1.4, 1.4, -2.0), 1.4, 4);
      break;
    }
    case 8: { // the problem was up their noses
      for (let k = 0; k < 6; k++) { const p0 = RA(-2.2 + k * 0.85, 0, -0.1 * (k % 2)); person(out, cam, t, W(70 + k, MP(k), "nose" + k), p0, { mode: "stand", expr: t > T.noses ? "shock" : gag(t, k), wave: 0.95, facing: k < 3 ? 1 : -1 }, { roll: 0.05 * Math.sin(t * 5 + k) }); if (k % 2) hanky(out, p0); }
      for (let k = 0; k < 6; k++) stink(out, t, RA(-2.2 + k * 0.85, 1.25, 0.25), 0.7, k * 2);
      fx(out, "cloud", 300, 300, fxCloud, RA(0, 1.4, -0.8), 5, 2.2, { soft: true });
      break;
    }
    case 9: { // a law in 18 days
      const d = Math.max(1, Math.min(18, 1 + Math.floor((t - 39.9) * 13)));
      fx(out, "day" + d, 300, 320, (p) => fxDays(p, d), MA(-0.6, 1.8, -2.0), 0.6, 0.64);
      person(out, cam, t, W(80, MP(2), "speaker"), MA(0.4, 0, -1.9), { mode: "stand", expr: t > T.days ? "grin" : "stern", wave: t > 40.6 && t < T.days + 0.3 ? 0.9 : undefined, facing: -1 });
      for (let k = 0; k < 3; k++) person(out, cam, t, W(81 + k, MP(k + 3), "mps" + k), MA(1.3 + k * 0.7, 0, -2.6), { mode: "stand", expr: t > T.days ? "laugh" : gag(t, k), wave: t > T.days ? 0.9 : 0.95 });
      if (t > T.days) fx(out, "law", 400, 220, fxLaw, MA(-0.6, 1.1, -1.75), 0.75 * pop(t, T.days), 0.41 * pop(t, T.days));
      burst(out, "law", t, T.days, MA(-0.6, 1.1, -1.7), 1.4, "#ffd23a");
      break;
    }
    case 10: { // Bazalgette's sewers, still flowing
      for (let k = 0; k < 9; k++) { const z = 1 + k * 4.2; fx(out, "glow", 256, 256, (p) => fxGlow(p, "rgba(255,190,90,0.85)"), TA(k % 2 ? -1.6 : 1.6, 1.9, z), 1.4, 1.4, { soft: true }); }
      const kk = Math.floor(t * 8) % 8;
      fx(out, "flow" + kk, 400, 200, (p) => fxFlow(p, kk), TA(0, 0.02, 6), 1.0, 14, { flat: true });
      person(out, cam, t, W(90, BAZ, "baz"), TA(0, 0, -0.4), { mode: "stand", expr: t > 47.1 ? "smile_closed" : t > T.today ? "grin" : "smile", look: 0, wave: t > 46.9 ? 0.85 : undefined });
      for (let k = 0; k < 3; k++) person(out, cam, t, W(91 + k, WORKER, "wk" + k), TA(k % 2 ? 1.2 : -1.2, 0, 3 + k * 3.5), { mode: "stand", expr: "smile", wave: Math.sin(t * 3 + k) * 0.5 });
      break;
    }
  }
  return out;
};
export const _keep = { clamp01, talk, TA };
