// Who stands where in each act of the Eiffel short, and the effect cards. White-headed stick characters; quoted lines
// get mouth flaps timed to the voice's words; every sentence gets its own expression.
import * as THREE from "three";
import { Pen, bodyFront, INK, fxBurst, fxContact, Outfit, FrontOpts, Expr } from "../bridge/toon";
import { Place, FxPlace, Stage } from "../bridge/cast";
import { FPS, T, PA, HO, ST, TOWER, clamp01, smooth, lerp, V3 } from "./story";
import WORDS from "./words.json";

export type CamInfo = { pos: THREE.Vector3; right: THREE.Vector3; sun: THREE.Vector3; trainX: number };

// ---------------- outfits ----------------
const HEAD = "#f7f4ee", PINK = "#f4a0aa";
const base = { boots: INK, skin: HEAD, build: "stick" as const };
const CON: Outfit = { ...base, jacket: "#22222a", pants: "#22222a", hat: "tophat", moustache: "#2a2018", buttons: "#e8c45a", sash: "#c0353a" };
const POISSON = (skin = HEAD): Outfit => ({ ...base, jacket: "#3f9a57", pants: "#5a4a3a", hat: "cap", cap: "#6b4a2a", moustache: "#6b4226", buttons: "#f4f1ea", build: "stout", skin });
const DEALER = (v: number): Outfit => ({ ...base, jacket: ["#2b3a6b", "#7a2a3a", "#6b4a2a", "#3a5a6a", "#8a6a2a"][v % 5], pants: "#2a2a32", hat: v % 2 ? "tophat" : "cap", cap: "#3a3a42", moustache: v % 3 ? "#5a4030" : undefined, buttons: "#e8c45a" });
const NEWB: Outfit = { ...base, jacket: "#6b3a8a", pants: "#2a2a32", hat: "tophat", buttons: "#e8c45a", build: "stout", moustache: "#3a2a20" };
const COP: Outfit = { ...base, jacket: "#22356b", pants: "#22356b", hat: "shako", cap: "#22356b", buttons: "#e8c45a", belt: "#f1efe6" };
const COATS = ["#3f6fb5", "#c25a7a", "#5d7a3a", "#d9a441", "#2f5f6a", "#7b5ac9", "#e2853f", "#8c3b4a"];
const civ = (v: number): Outfit => ({ ...base, jacket: COATS[v % 8], pants: ["#3b3f52", "#5a6a8a", "#3b5b9a"][v % 3], hat: v % 4 === 0 ? "tophat" : v % 4 === 1 ? "cap" : "hair", cap: "#3a3a42", hair: ["#3a2a20", "#c99a4a", "#1f1a18", "#8a4a2a"][v % 4], ...(v % 3 === 1 ? { dress: ["#d9a441", "#c25a7a", "#5a8fc2"][v % 3] } : {}) });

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
/** mouth flap while the voice is saying words in [t0, t1]: open on the first part of each word, closed between */
const talk = (t: number, t0: number, t1: number, open: Expr, shut: Expr): Expr => {
  if (t < t0 || t > t1) return shut;
  const w = (WORDS as { start: number; end: number }[]).find((x) => t >= x.start && t <= x.end);
  if (!w) return shut;
  return Math.floor((t - w.start) / 0.11) % 2 === 0 ? open : shut;
};
/** lean into the line: small roll that settles */
const lean = (t: number, t0: number, a = 0.08) => (t < t0 ? 0 : a * Math.exp(-(t - t0) * 1.5) * Math.cos((t - t0) * 6) + a * 0.35);

// ---------------- effect drawings ----------------
const text = (p: Pen, s: string, x: number, y: number, size: number, col = INK) => {
  const g = p.g; g.font = `900 ${size}px "DejaVu Sans", Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle";
  g.lineWidth = size * 0.14; g.strokeStyle = INK; g.lineJoin = "round"; if (col !== INK) g.strokeText(s, x, y); g.fillStyle = col; g.fillText(s, x, y);
};
/** big word centred and shrunk to fit the canvas */
const fxBang = (p: Pen, s: string, col: string, size = 240) => {
  const cw = p.g.canvas.width, ch = p.g.canvas.height;
  p.g.font = `900 ${size}px "DejaVu Sans", Arial, sans-serif`;
  text(p, s, cw / 2, ch / 2, Math.min(size, (size * 0.9 * cw) / Math.max(1, p.g.measureText(s).width)), col);
};
const fxStamp = (p: Pen, s: string) => {
  const g = p.g; g.save(); g.translate(300, 160); g.rotate(-0.18);
  g.strokeStyle = "#d42f2f"; g.lineWidth = 22; g.strokeRect(-270, -110, 540, 220);
  g.font = `900 150px "DejaVu Sans", Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle";
  const k = Math.min(1, 480 / g.measureText(s).width); g.scale(k, k); g.fillStyle = "#d42f2f"; g.fillText(s, 0, 8); g.restore();
};
const fxDeed = (p: Pen) => {
  p.poly([[20, 20], [380, 20], [380, 500], [20, 500]], "#f3ead2", 12);
  text(p, "EIFFEL", 200, 90, 58); text(p, "TOWER", 200, 160, 58);
  const g = p.g; g.strokeStyle = "#8a7a5a"; g.lineWidth = 8; for (let y = 230; y < 420; y += 40) { g.beginPath(); g.moveTo(60, y); g.lineTo(340, y); g.stroke(); }
  p.ell(300, 440, 46, 46, "#d42f2f", 8);
};
const fxBag = (p: Pen, label: string) => {
  p.poly([[150, 90], [250, 90], [230, 140], [330, 220], [350, 380], [50, 380], [70, 220], [170, 140]], "#c9a46a", 14);
  p.poly([[140, 80], [260, 80], [255, 110], [145, 110]], "#8a5532", 8);
  text(p, label, 200, 280, 120, "#f2c23a");
};
const fxPaper = (p: Pen) => {
  p.poly([[10, 10], [590, 10], [590, 420], [10, 420]], "#efe9da", 12);
  text(p, "LE JOURNAL", 300, 60, 54);
  const g = p.g; g.fillStyle = INK; g.fillRect(30, 95, 540, 6);
  text(p, "TOO COSTLY", 300, 160, 84, "#d42f2f"); text(p, "TO FIX!", 300, 250, 84, "#d42f2f");
  g.fillStyle = "#b9b0a0"; for (let y = 310; y < 400; y += 26) g.fillRect(40, y, 520, 12);
};
const fxLetter = (p: Pen) => {
  p.poly([[10, 30], [290, 30], [290, 210], [10, 210]], "#f6f0dc", 10);
  const g = p.g; g.strokeStyle = INK; g.lineWidth = 6; g.beginPath(); g.moveTo(10, 30); g.lineTo(150, 130); g.lineTo(290, 30); g.stroke();
  p.ell(150, 140, 30, 30, "#d42f2f", 6);
};
const fxQ = (p: Pen) => text(p, "?", 150, 160, 260, "#ffd23a");
const fxSweat = (p: Pen) => { for (const [x, y, s] of [[60, 80, 1], [230, 60, 0.8], [150, 190, 0.7]] as const) p.poly([[x, y - 40 * s], [x + 22 * s, y + 10 * s], [x, y + 26 * s], [x - 22 * s, y + 10 * s]], "#8fd0ff", 8); };
const fxSparkle = (p: Pen) => { for (const [x, y, r] of [[90, 90, 60], [220, 60, 40], [200, 190, 50]] as const) { const pts: [number, number][] = []; for (let k = 0; k < 8; k++) { const a = (k * Math.PI) / 4, rr = k % 2 ? r * 0.3 : r; pts.push([x + rr * Math.cos(a), y + rr * Math.sin(a)]); } p.poly(pts, "#fff0a0", 6); } };
const fxCoin = (p: Pen) => { p.ell(100, 100, 85, 85, "#f2c23a", 10); text(p, "$", 100, 106, 110, "#c9922a"); };
const fxRust = (p: Pen) => { const g = p.g; for (let k = 0; k < 40; k++) { g.fillStyle = k % 3 ? "#8a4a22" : "#b8642a"; g.beginPath(); g.ellipse(hh(k, 1) * 500, hh(k, 2) * 500, 6 + 10 * hh(k, 3), 4 + 6 * hh(k, 4), hh(k, 5) * 3, 0, 7); g.fill(); } };
/** thought panels: a fake official (no greed) vs a real greedy one */
const fxPanel = (p: Pen, real: boolean, mark: number) => {
  const g = p.g;
  p.poly([[20, 20], [380, 20], [380, 480], [20, 480]], real ? "#fff3c4" : "#e3e6ee", 12);
  text(p, real ? "REAL" : "FAKE", 200, 70, 70, real ? "#e08a1a" : "#6a7590");
  p.ell(200, 220, 80, 80, "#f7f4ee", 10);
  g.fillStyle = INK; g.beginPath(); g.arc(170, 210, 9, 0, 7); g.arc(230, 210, 9, 0, 7); g.fill();
  g.lineWidth = 8; g.strokeStyle = INK; g.beginPath();
  if (real) { g.arc(200, 245, 30, 0.1 * Math.PI, 0.9 * Math.PI); } else { g.moveTo(170, 260); g.lineTo(230, 260); }
  g.stroke();
  p.poly([[120, 300], [280, 300], [300, 440], [100, 440]], real ? "#7a2a3a" : "#4a5068", 10);
  if (real) for (let k = 0; k < 3; k++) p.ell(150 + k * 50, 400 - (k % 2) * 20, 30, 30, "#f2c23a", 6);
  if (mark === 1) { g.strokeStyle = "#d42f2f"; g.lineWidth = 34; g.lineCap = "round"; g.beginPath(); g.moveTo(80, 120); g.lineTo(320, 420); g.moveTo(320, 120); g.lineTo(80, 420); g.stroke(); }
  if (mark === 2) { g.strokeStyle = "#3f9a57"; g.lineWidth = 36; g.lineCap = "round"; g.beginPath(); g.moveTo(90, 300); g.lineTo(170, 400); g.lineTo(330, 140); g.stroke(); }
};
const fxCard = (p: Pen) => {
  p.poly([[20, 40], [480, 20], [490, 300], [30, 320]], "#fbf8ef", 12);
  text(p, "MERCI !", 255, 140, 110, "#d42f2f");
  const g = p.g; g.strokeStyle = INK; g.lineWidth = 7; g.beginPath(); g.moveTo(120, 240); g.bezierCurveTo(200, 200, 260, 290, 390, 230); g.stroke();
};
const fxGlow = (p: Pen) => { const g = p.g, gr = g.createRadialGradient(128, 128, 4, 128, 128, 128); gr.addColorStop(0, "rgba(255,230,160,.9)"); gr.addColorStop(0.35, "rgba(255,200,110,.35)"); gr.addColorStop(1, "rgba(255,190,100,0)"); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); };
const fxSteam = (p: Pen) => { for (const [x, y, r] of [[120, 300, 90], [200, 200, 110], [300, 130, 130], [380, 250, 80]] as const) p.ell(x, y, r, r * 0.85, "#e8ecf4", 10); };

const fx = (out: Stage, key: string, cw: number, ch: number, draw: (p: Pen) => void, at: V3, w: number, h: number, extra: Partial<FxPlace> = {}) =>
  out.fx.push({ key, cw, ch, draw, x: at[0], y: at[1], z: at[2], w, h, ...extra });
const pop = (t: number, t0: number) => { const u = (t - t0) * FPS; return u < 0 ? 0 : u < 4 ? (u / 4) * 1.15 : u < 7 ? 1.15 - 0.05 * (u - 4) : 1; };
const burst = (out: Stage, key: string, t: number, t0: number, at: V3, size: number, col = "#fff3b0") => {
  if (t < t0 || t > t0 + 0.5) return;
  const k = Math.round((t - t0) * 18);
  fx(out, key + k, 500, 500, (p) => fxBurst(p, k / 9, col), at, size, size);
};
const glow = (out: Stage, at: V3, size: number) => fx(out, "glow", 256, 256, fxGlow, at, size, size, { soft: true });
const lerpV = (a: V3, b: V3, u: number): V3 => [lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u)];

// ---------------- the cast per act ----------------
const con = W(1, CON, "con"), dealers = [0, 1, 2, 3, 4].map((v) => W(10 + v, DEALER(v), "dl" + v));
const poisson = (skin = HEAD) => W(2, POISSON(skin), "poisson" + skin);
const SEATS = [-2.6, -0.5, 0.55, 1.6, 2.65]; // the other dealers; Poisson sits at -1.55
const streetLamps = (out: Stage, z0: number, z1: number) => { for (const s of [-1, 1]) for (let z = -60; z < 20; z += 9) if (z > z0 && z < z1) glow(out, PA(s * 6.5, 3.75, z), 1.6); };

export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  switch (id) {
    case 1: { // the sale at night, then the buyer's shame
      const shamed = t > T.pink;
      person(out, cam, t, con, PA(0.35, 0, 0), { mode: "stand", expr: t < T.sold ? "grin" : "laugh", look: -0.6, wave: t > T.shake && t < T.sold + 0.6 ? 0.5 : undefined }, { roll: lean(t, 0.2, 0.06) });
      person(out, cam, t, poisson(shamed ? PINK : HEAD), PA(-0.6, 0, 0.15), { mode: "stand", expr: shamed ? "pained" : "grin", look: shamed ? -0.8 : 0.6, headTilt: shamed ? 0.25 : 0 }, { roll: shamed ? -0.06 : 0 });
      const du = smooth((t - T.shake) / 0.5);
      fx(out, "deed", 400, 520, fxDeed, lerpV(PA(0.15, 1.0, 0.35), PA(-0.35, 1.0, 0.45), du), 0.28, 0.36, { rot: 0.2 - 0.4 * du });
      if (t > T.sold) fx(out, "sold", 600, 320, (p) => fxStamp(p, "SOLD!"), PA(-0.1, 2.35, 0.1), 1.2 * pop(t, T.sold), 0.64 * pop(t, T.sold));
      if (shamed) fx(out, "sweat", 300, 260, fxSweat, PA(-0.35, 1.95, 0.3), 0.3, 0.26);
      person(out, cam, t, W(30, COP, "cop"), PA(lerp(-4, -2.2, clamp01((t - 2.5) / 2)), 0, -5), { mode: "stroll", phase: (t * 1.4) % 1, expr: "stern" });
      for (let i = 0; i < 6; i++) person(out, cam, t, W(40 + i, civ(i), "pas" + i), PA(-5 + i * 2, 0, -9 - (i % 3) * 4 + ((t * 0.9 + i) % 3)), { mode: "stroll", phase: (t * 1.5 + i * 0.3) % 1, expr: "smile" });
      streetLamps(out, -40, 10);
      break;
    }
    case 2: { // rusting, ugly, newspapers
      for (let k = 0; k < 3; k++) { const u = ((t * 0.25 + k * 0.33) % 1); fx(out, "rust" + k, 500, 500, fxRust, [TOWER[0] - 2 + k * 2, 22 - u * 18, TOWER[2] + 6], 6, 6); }
      for (let i = 0; i < 5; i++) {
        const ugly = t > T.ugly;
        person(out, cam, t, W(50 + i, civ(i + 3), "par" + i), PA(-1.5 + i * 1.3, 0, -52.5 - (i % 2) * 0.8), { mode: "stand", expr: ugly ? (i % 2 ? "pained" : "stern") : "neutral", look: 0.2, wave: ugly && i % 2 === 0 ? Math.sin(t * 7 + i) * 0.5 : undefined });
      }
      if (t > T.ugly) fx(out, "ugly", 500, 300, (p) => fxBang(p, "UGLY!", "#ffd23a"), PA(1.0, 2.7, -52), 2.0 * pop(t, T.ugly), 1.2 * pop(t, T.ugly));
      person(out, cam, t, W(60, civ(4), "reader"), PA(0.7, 0, -50.6), { mode: "stand", expr: t > T.paper + 0.4 ? "shock" : "neutral", look: -0.2 });
      if (t > T.paper) fx(out, "paper", 600, 430, fxPaper, PA(0.62, 1.2, -50.3), 0.78 * pop(t, T.paper), 0.56 * pop(t, T.paper));
      break;
    }
    case 3: { // fake letters at the desk, the fancy suite
      person(out, cam, t, con, HO(-4.6, 0.03, 0.75), { mode: "sit", expr: t < T.letters ? "whistle" : "grin", look: -0.5 }, { blob: false });
      glow(out, HO(-5.1, 1.25, -0.1), 0.9);
      for (let k = 0; k < 6; k++) {
        const t0 = T.letters + k * 0.25, u = (t - t0) / 1.6;
        if (u > 0 && u < 1) fx(out, "letter", 300, 240, fxLetter, lerpV(HO(-4.5, 0.95, 0.2), HO(-1.0 + k * 0.6, 2.6 + 0.3 * Math.sin(k), -2.2), smooth(u)), 0.32, 0.26, { rot: u * 3 + k });
      }
      if (t > 13.6 && t < 15.4) fx(out, "off", 600, 320, (p) => fxStamp(p, "OFFICIAL"), HO(-4.4, 1.45, 0.35), 0.5 * pop(t, 13.6), 0.27 * pop(t, 13.6));
      for (let k = 0; k < 8; k++) { const a = (k / 8) * Math.PI * 2; glow(out, HO(Math.cos(a), 3.55, -1.0 + Math.sin(a)), 0.8); }
      burst(out, "fancy", t, 16.4, HO(0.6, 3.4, -0.8), 1.4);
      break;
    }
    case 4: { // the secret meeting
      const shock = t > 21.7 && t < 25.9;
      dealers.forEach((d, k) => person(out, cam, t, d, HO(SEATS[k], 0.34, -1.95), { mode: "sit", expr: shock ? (k % 2 ? "shock" : "dazed") : "neutral", look: 0.7 }, { blob: false }));
      const newb = t > T.newb, sus = t > T.sus;
      const pExpr: Expr = !newb ? "neutral" : !sus ? "grin" : talk(t, T.quote2, 32.6, "shock", "stern");
      person(out, cam, t, poisson(), HO(-1.55, 0.34, -1.95), { mode: "sit", expr: pExpr, look: sus ? 0.8 : 0.4, headTilt: sus ? -0.12 : 0 }, { blob: false, roll: sus ? lean(t, T.sus, 0.07) : 0 });
      if (newb && !sus) fx(out, "spark", 300, 260, fxSparkle, HO(-1.25, 1.8, -1.8), 0.4 * pop(t, T.newb), 0.35 * pop(t, T.newb));
      if (sus) fx(out, "q", 300, 300, fxQ, HO(-1.15, 1.85, -1.8), 0.35 * pop(t, T.sus), 0.35 * pop(t, T.sus));
      person(out, cam, t, con, HO(3.45, 0.03, -0.9), { mode: "stand", expr: talk(t, T.quote1, 25.5, "whistle", "smile_closed"), look: -0.8, headTilt: -0.08 }, { roll: lean(t, T.quote1, 0.07) });
      if (t > T.tons) fx(out, "tons", 600, 300, (p) => fxBang(p, "7,000 TONS", "#ffd23a", 150), HO(0.5, 2.05, -1.3), 1.6 * pop(t, T.tons), 0.8 * pop(t, T.tons));
      if (t > T.shh && t < 25.9) fx(out, "shh", 400, 260, (p) => fxBang(p, "SHH!", "#ffffff", 170), HO(3.1, 2.3, -0.7), 0.6 * pop(t, T.shh), 0.39 * pop(t, T.shh));
      for (let k = -2; k <= 2; k++) glow(out, HO(k * 1.2 + 0.6, 1.37, -1.0), 0.5);
      for (let k = 0; k < 8; k++) { const a = (k / 8) * Math.PI * 2; glow(out, HO(Math.cos(a), 3.55, -1.0 + Math.sin(a)), 0.8); }
      break;
    }
    case 5: { // the bribe trick
      dealers.forEach((d, k) => person(out, cam, t, d, HO(SEATS[k], 0.34, -1.95), { mode: "sit", expr: "neutral", look: 0.7 }, { blob: false }));
      const conv = t > 41.0;
      person(out, cam, t, poisson(), HO(-1.55, 0.34, -1.95), { mode: "sit", expr: conv ? "relief_open" : "stern", look: 0.6, headTilt: conv ? 0.08 * Math.sin(t * 9) : -0.1 }, { blob: false });
      person(out, cam, t, con, HO(3.45, 0.03, -0.9), { mode: "stand", expr: t < T.bribe ? "grin" : "whistle", look: -0.7, wave: t > T.bribe && t < 37 ? 0.4 : undefined }, { roll: lean(t, T.genius, 0.08) });
      if (t > T.genius) fx(out, "bang", 300, 300, (p) => fxBang(p, "!", "#ffd23a"), HO(3.75, 2.25, -0.7), 0.35 * pop(t, T.genius), 0.35 * pop(t, T.genius));
      burst(out, "gen", t, T.genius, HO(3.75, 2.2, -0.65), 0.8);
      if (t > T.bribe && t < 37.2) fx(out, "coin", 200, 200, fxCoin, HO(3.05, 1.25 + 0.06 * Math.sin(t * 8), -0.6), 0.2 * pop(t, T.bribe), 0.2 * pop(t, T.bribe), { rot: Math.sin(t * 5) * 0.3 });
      if (t > T.fake) { const m = t > 39.5 ? 1 : 0; fx(out, "pfake" + m, 400, 500, (p) => fxPanel(p, false, m), HO(2.15, 2.0, -0.7), 0.7 * pop(t, T.fake), 0.94 * pop(t, T.fake)); }
      if (t > T.real) { const m = t > 41.2 ? 2 : 0; fx(out, "preal" + m, 400, 500, (p) => fxPanel(p, true, m), HO(3.2, 2.0, -0.7), 0.7 * pop(t, T.real), 0.94 * pop(t, T.real)); }
      for (let k = -2; k <= 2; k++) glow(out, HO(k * 1.2 + 0.6, 1.37, -1.0), 0.5);
      break;
    }
    case 6: { // the payment, the train, the shame
      const tx = cam.trainX, alone = t > T.alone;
      person(out, cam, t, poisson(alone ? PINK : HEAD), ST(0.8, 0, -0.6), { mode: "stand", expr: alone ? "pained" : t > 44.6 ? "grin" : "neutral", look: alone ? -0.4 : 0.8, headTilt: alone ? 0.28 : 0 }, { roll: alone ? -0.08 : 0 });
      if (alone) fx(out, "sweat", 300, 260, fxSweat, ST(1.05, 1.9, -0.45), 0.3, 0.26);
      if (t < T.train) person(out, cam, t, con, ST(1.95, 0, -0.95), { mode: "stand", expr: "laugh", look: -0.6 });
      else person(out, cam, t, con, ST(2.4 + tx, 0.35, -1.3), { mode: "stand", expr: "laugh", wave: Math.sin(t * 9) }, { blob: false });
      for (const [k, t0, label] of [[0, T.pay, "$"], [1, T.tower, "$$$"]] as const) {
        const u = smooth((t - t0) / 0.5);
        if (t > t0 - 0.2 && t < T.train) fx(out, "bag" + k, 400, 400, (p) => fxBag(p, label), lerpV(ST(1.05, 1.0, -0.4), ST(1.75, 1.0, -0.75), u), 0.36 * pop(t, t0 - 0.2), 0.36 * pop(t, t0 - 0.2));
      }
      for (let k = 0; k < 3; k++) { const u = ((t * 0.6 + k / 3) % 1); fx(out, "steam" + k, 500, 400, fxSteam, ST(25.5 + tx - u * 2, 4.4 + u * 3, -2.6), 2 + 2 * u, 1.6 + 1.6 * u, { soft: true }); }
      for (let i = 0; i < 6; i++) person(out, cam, t, W(70 + i, civ(i + 1), "trav" + i), ST(-6 + i * 2.4 + (i > 2 ? 6 : 0), 0, 1.6 + (i % 2) * 1.2), { mode: i % 2 ? "stroll" : "stand", phase: (t * 1.4 + i * 0.3) % 1, expr: i % 3 ? "smile" : "neutral" });
      for (let x = -24; x <= 24; x += 6) glow(out, ST(x, 3.45, 2.6), 1.3);
      break;
    }
    case 7: { // back to Paris, sold again
      const wz = lerp(-6.5, 0, smooth((t - 51.0) / 2.5));
      person(out, cam, t, con, PA(0.35, 0, wz), { mode: t < 53.4 ? "stroll" : "stand", phase: (t * 1.6) % 1, expr: t < T.sold2 ? "whistle" : "laugh", look: t > 53.4 ? -0.6 : 0 });
      person(out, cam, t, W(5, NEWB, "newb"), PA(-0.65, 0, 0.15), { mode: "stand", expr: t > T.sold2 ? "grin" : "neutral", look: 0.6 });
      if (t > T.sold2) fx(out, "sold2", 600, 320, (p) => fxStamp(p, "SOLD AGAIN!"), PA(-0.15, 2.35, 0.1), 1.3 * pop(t, T.sold2), 0.7 * pop(t, T.sold2));
      burst(out, "s2", t, T.sold2, PA(-0.15, 2.3, 0.12), 1.4);
      for (let i = 0; i < 6; i++) person(out, cam, t, W(40 + i, civ(i), "pas" + i), PA(-5 + i * 2, 0, -9 - (i % 3) * 4 + ((t * 0.9 + i) % 3)), { mode: "stroll", phase: (t * 1.5 + i * 0.3) % 1, expr: "smile" });
      streetLamps(out, -40, 10);
      break;
    }
    case 8: { // the police find nobody
      for (let i = 0; i < 3; i++) {
        const t0 = T.police + i * 0.35, u = smooth((t - t0) / 1.3);
        if (t > t0) person(out, cam, t, W(80 + i, COP, "cop" + i), HO(lerp(-7.4, -4.2 + i * 0.9, u), 0.03, lerp(-0.2, 0.3 - i * 0.6, u)), { mode: u < 1 ? "stroll" : "stand", phase: (t * 1.8) % 1, expr: t > T.card ? "dazed" : "shock", look: 0.6 });
      }
      if (t > T.police) fx(out, "bang8", 300, 300, (p) => fxBang(p, "!", "#ffd23a"), HO(-5.6, 2.5, 0), 0.5 * pop(t, T.police), 0.5 * pop(t, T.police));
      if (t > T.card) fx(out, "card", 500, 340, fxCard, HO(1.6, 1.04 + 0.01 * Math.sin(t * 6), -0.45), 0.34 * pop(t, T.card), 0.23 * pop(t, T.card), { rot: 0.05 * Math.sin(t * 3) });
      burst(out, "cb", t, T.card, HO(1.6, 1.05, -0.4), 0.5);
      for (let k = -2; k <= 2; k++) glow(out, HO(k * 1.2 + 0.6, 1.37, -1.0), 0.5);
      for (let k = 0; k < 8; k++) { const a = (k / 8) * Math.PI * 2; glow(out, HO(Math.cos(a), 3.55, -1.0 + Math.sin(a)), 0.8); }
      break;
    }
  }
  return out;
};
export const _keep = { clamp01 };
