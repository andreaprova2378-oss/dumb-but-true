// Who stands where in each shot of the Nobel-jar short, and the flat effect cards (medals, flasks, acid creatures).
// Characters are the bridge short's lit flat cards (toon.ts bodyFront), drawn once per distinct pose.
import * as THREE from "three";
import { Pen, bodyFront, SKINS, INK, fxBurst, fxSplash, fxContact, Outfit, Expr, FrontOpts } from "../bridge/toon";
import { Place, FxPlace, Stage } from "../bridge/cast";
import { FPS, T, JAR, SLOT, STREET, MICRO, HALL, clamp01, smooth, lerp, V3 } from "./story";

export type CamInfo = { pos: THREE.Vector3; right: THREE.Vector3; sun: THREE.Vector3 };

// ---------------- outfits ----------------
const COAT = "#f4f1ea";
const HERO: Outfit = { jacket: COAT, pants: "#4a4f5a", boots: INK, hat: "hair", hair: "#3a2a20", moustache: "#3a2a20", buttons: "#c9ccd3", skin: SKINS[0] };
const FRIEND: Outfit = { jacket: "#e6edf2", pants: "#3b4a6b", boots: "#5a3b2a", hat: "hair", hair: "#c99a4a", buttons: "#c9ccd3", skin: SKINS[1] };
const GREY = "#66705f";
const TROOP: Outfit = { jacket: GREY, pants: "#55604f", boots: INK, hat: "cap", cap: "#4c5649", belt: "#2e2a26", buttons: "#b9b9a8", skin: SKINS[1] };
const TROOP_R: Outfit = { ...TROOP, rifle: true };
const CHIEF: Outfit = { ...TROOP, jacket: "#5a6258", build: "stout", moustache: "#5a4030", skin: SKINS[0] };
const GENT: Outfit = { jacket: "#7a5236", pants: "#3b3f52", boots: INK, hat: "tophat", moustache: "#5a3b2a", buttons: "#e8c45a", skin: SKINS[0] };
const THIEF1: Outfit = { jacket: "#4a4a52", pants: "#33333a", boots: "#4a3426", hat: "cap", cap: "#2f3a4a", skin: SKINS[2] };
const THIEF2: Outfit = { jacket: "#6a3b4a", pants: "#3b3f52", boots: "#4a3426", hat: "cap", cap: "#8a4a2a", skin: SKINS[3] };
const OLD1: Outfit = { jacket: "#2a2a32", pants: "#2a2a32", boots: INK, hat: "hair", hair: "#e3e3e3", moustache: "#e3e3e3", buttons: "#e8c45a", skin: SKINS[0] };
const OLD2: Outfit = { jacket: "#2f3446", pants: "#2a2a32", boots: INK, hat: "hair", hair: "#cfcfcf", buttons: "#e8c45a", skin: SKINS[1] };
const COATS = ["#3f6fb5", "#c25a7a", "#5d7a3a", "#d9a441", "#2f5f6a", "#7b5ac9", "#e2853f", "#8c3b4a"];
const HAIRS = ["#3a2a20", "#c99a4a", "#1f1a18", "#8a4a2a", "#5a3b2a"];
const civ = (v: number): Outfit => ({ jacket: COATS[v % 8], pants: ["#3b3f52", "#5a6a8a", "#3b5b9a"][v % 3], boots: "#4a3426", hat: "hair", hair: HAIRS[v % 5], skin: SKINS[v % 4], ...(v % 3 === 1 ? { dress: ["#d9a441", "#c25a7a", "#5a8fc2"][v % 3] } : {}) });

// ---------------- drawing a person ----------------
const q = (v: number, n = 120) => Math.round(v * n) / n;
const fkey = (o: object) => JSON.stringify(o, (_k, v) => (typeof v === "number" ? q(v) : v));
const tier = (d: number): [number, number, number] =>
  d < 3.2 ? [1800, 3000, 3.0] : d < 6.5 ? [1080, 1800, 1.8] : d < 16 ? [480, 800, 0.8] : [240, 400, 0.4];
const light2D = (cam: CamInfo) => {
  const sx = cam.sun.dot(cam.right), sy = -cam.sun.y;
  return Math.round(Math.atan2(sy, sx) / (Math.PI / 4)) * (Math.PI / 4);
};
const hh = (i: number, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
const LID = [0.5, 1, 1, 0.5];
const lidAt = (t: number, i: number) => {
  const f = Math.round(t * FPS);
  let s = Math.round(-60 * hh(i, 9));
  for (let n = 0; s <= f && n < 400; n++) { const k = f - s; if (k >= 0 && k < 4) return LID[k]; s += Math.round(15 + 54 * hh(i * 31 + n, 13)); }
  return 0;
};
type Who = { i: number; o: Outfit; name: string };
const person = (out: Stage, cam: CamInfo, t: number, who: Who, at: V3, fo: FrontOpts, opts: { blob?: boolean; scale?: number } = {}) => {
  const scale = opts.scale ?? 1, [x, y, z] = at;
  const d = cam.pos.distanceTo(new THREE.Vector3(x, y + 1.2, z)) / scale;
  const [w, h, k] = tier(d);
  const f2: FrontOpts = { blink: lidAt(t, who.i), ...fo, light: light2D(cam), seed: (who.i % 7) + 1 };
  out.places.push({ key: `F|${who.name}|${fkey(f2)}`, x, y, z, scale, draw: (p) => bodyFront(p, who.o, f2), size: [w, h, k] } as Place);
  if (opts.blob !== false) out.fx.push({ key: "blob|contact|#6f6c86", cw: 128, ch: 128, draw: (p) => fxContact(p, "#6f6c86"), x, y: y + 0.02, z, w: 0.6 * scale, h: 0.45 * scale, flat: true });
};

// ---------------- effect drawings ----------------
const text = (p: Pen, s: string, x: number, y: number, size: number, col = INK, font = "DejaVu Sans") => {
  const g = p.g; g.font = `900 ${size}px "${font}", Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle";
  g.lineWidth = size * 0.12; g.strokeStyle = INK; g.lineJoin = "round"; if (col !== INK) g.strokeText(s, x, y); g.fillStyle = col; g.fillText(s, x, y);
};
const GOLD = "#f2c23a", GOLD_D = "#c9922a", GOLD_L = "#fff0a8";
/** a gold medal on a 400 x 400 canvas; back = engraved name lines; eaten 0..1 = dissolving (smaller, bitten edge) */
const fxMedal = (p: Pen, back: boolean, eaten = 0) => {
  const g = p.g, c = 200, R = 170 * (1 - 0.55 * eaten);
  const pts: [number, number][] = [];
  for (let k = 0; k < 72; k++) {
    const a = (k / 72) * Math.PI * 2, bite = eaten > 0 ? 1 - eaten * 0.22 * (0.5 + 0.5 * Math.sin(k * 1.7 + 2)) * (0.5 + 0.5 * Math.sin(k * 0.6)) : 1;
    pts.push([c + R * bite * Math.cos(a), c + R * bite * Math.sin(a)]);
  }
  p.poly(pts, GOLD, 12);
  p.ell(c, c, R * 0.8, R * 0.8, null, 0);
  g.strokeStyle = GOLD_D; g.lineWidth = 8; g.beginPath(); g.arc(c, c, R * 0.8, 0, Math.PI * 2); g.stroke();
  if (!back) {
    // laurel wreath + star
    for (const s of [-1, 1]) for (let k = 0; k < 7; k++) {
      const a = Math.PI / 2 + s * (0.35 + k * 0.32), x = c + R * 0.62 * Math.cos(a), y = c + R * 0.62 * Math.sin(a);
      g.fillStyle = GOLD_D; g.beginPath(); g.ellipse(x, y, R * 0.09, R * 0.045, a + s * 0.9, 0, Math.PI * 2); g.fill();
    }
    const st: [number, number][] = [];
    for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + (k * Math.PI) / 5, r = k % 2 ? R * 0.17 : R * 0.4; st.push([c + r * Math.cos(a), c - R * 0.05 + r * Math.sin(a)]); }
    p.poly(st, GOLD_L, 6);
  } else {
    g.strokeStyle = GOLD_D; g.lineWidth = 7; g.lineCap = "round";
    for (const [y, w] of [[-0.25, 0.9], [0, 1.0], [0.25, 0.7]] as const) {
      g.beginPath();
      for (let x = -w * R * 0.55; x <= w * R * 0.55; x += 4) g.lineTo(c + x, c + y * R + 9 * Math.sin(x * 0.13) * Math.sin(x * 0.031 + y * 9));
      g.stroke();
    }
  }
  g.fillStyle = "rgba(255,255,255,0.55)"; g.beginPath(); g.ellipse(c - R * 0.45, c - R * 0.5, R * 0.16, R * 0.07, -0.7, 0, Math.PI * 2); g.fill();
};
const fxBang = (p: Pen, ch: string, col: string) => text(p, ch, 150, 150, 240, col);
const fxRod = (p: Pen) => { const g = p.g; g.fillStyle = INK; g.fillRect(0, 0, 40, 1000); g.fillStyle = "#e6f6f8"; g.fillRect(9, 6, 22, 988); };
const fxPoster = (p: Pen, banned: boolean) => {
  const g = p.g;
  p.poly([[30, 30], [570, 20], [580, 790], [20, 800]], "#f3ead2", 12);
  text(p, "BY ORDER", 300, 110, 66);
  g.save(); g.translate(100, 170); g.scale(1, 1); fxMedal(new Pen(g), false); g.restore();
  text(p, "NO NOBEL", 300, 640, 84, "#c0353a");
  text(p, "PRIZES", 300, 730, 84, "#c0353a");
  if (banned) { g.strokeStyle = "#d42f2f"; g.lineWidth = 34; g.beginPath(); g.arc(300, 370, 190, 0, Math.PI * 2); g.stroke(); g.beginPath(); g.moveTo(166, 236); g.lineTo(434, 504); g.stroke(); }
};
const fxCross = (p: Pen) => { const g = p.g; g.strokeStyle = "#d42f2f"; g.lineWidth = 46; g.lineCap = "round"; g.beginPath(); g.moveTo(60, 60); g.lineTo(240, 240); g.moveTo(240, 60); g.lineTo(60, 240); g.stroke(); };
const fxDrop = (p: Pen) => { p.poly([[200, 30], [300, 220], [310, 280], [270, 350], [200, 375], [130, 350], [90, 280], [100, 220]], "#5fb6f0", 14); p.g.fillStyle = "rgba(255,255,255,.7)"; p.g.beginPath(); p.g.ellipse(160, 260, 20, 40, -0.4, 0, 7); p.g.fill(); };
const fxFlame = (p: Pen) => {
  p.poly([[200, 20], [270, 140], [320, 240], [300, 330], [200, 380], [100, 330], [80, 240], [140, 170], [160, 230], [190, 120]], "#ff8a2a", 14);
  p.poly([[200, 170], [250, 270], [230, 340], [200, 355], [165, 335], [150, 280]], "#ffe066", 8);
};
/** Erlenmeyer flask on a 400 x 400 canvas */
const fxFlask = (p: Pen, col: string) => {
  p.poly([[170, 30], [230, 30], [230, 150], [340, 360], [60, 360], [170, 150]], "#e6f6f8", 12);
  p.poly([[110, 260], [290, 260], [340, 360], [60, 360]], col, 10);
  p.poly([[160, 20], [240, 20], [240, 45], [160, 45]], "#e6f6f8", 10);
};
const fxStream = (p: Pen, col: string) => { const g = p.g; g.fillStyle = INK; g.fillRect(0, 0, 60, 600); g.fillStyle = col; g.fillRect(12, 0, 36, 600); };
const fxWallet = (p: Pen) => { p.poly([[20, 60], [280, 50], [290, 230], [30, 240]], "#6b3e24", 12); p.poly([[30, 60], [280, 50], [270, 110], [40, 120]], "#8a5532", 8); text(p, "$", 150, 170, 80, "#7ccf6a"); };
/** acid creature: round blob with eyes; pose 0 = grabby (arms out), 1 = hugging (arms in) */
const fxBlob = (p: Pen, col: string, pose: number, look: number) => {
  const g = p.g, c = 200;
  const arm = (s: number) => pose ? [[c + s * 110, 230], [c + s * 60, 300]] as [number, number][] : [[c + s * 120, 220], [c + s * 185, 170]] as [number, number][];
  for (const s of [-1, 1]) p.line([[c + s * 100, 230], ...arm(s)], col, 30);
  const pts: [number, number][] = [];
  for (let k = 0; k < 48; k++) { const a = (k / 48) * Math.PI * 2; pts.push([c + 125 * Math.cos(a) * (1 + 0.05 * Math.sin(a * 5)), 230 + 110 * Math.sin(a) * (1 + 0.06 * Math.cos(a * 4))]); }
  p.poly(pts, col, 14);
  for (const s of [-1, 1]) { p.ell(c + s * 42, 200, 30, 36, "#ffffff", 8); p.ell(c + s * 42 + look * 12, 206, 13, 16, INK, 0); }
  g.strokeStyle = INK; g.lineWidth = 9; g.lineCap = "round"; g.beginPath(); g.arc(c, 255, 34, 0.15 * Math.PI, 0.85 * Math.PI); g.stroke();
  g.fillStyle = "rgba(255,255,255,.45)"; g.beginPath(); g.ellipse(c - 70, 165, 22, 12, -0.5, 0, 7); g.fill();
};
const fxSpeck = (p: Pen) => p.poly([[40, 70], [80, 30], [130, 45], [150, 100], [110, 140], [55, 125]], GOLD, 10);
const fxClock = (p: Pen, a: number) => {
  const g = p.g, c = 200;
  p.ell(c, c, 180, 180, "#8a5532", 14); p.ell(c, c, 150, 150, "#fbf8ef", 8);
  for (let k = 0; k < 12; k++) { const b = (k / 12) * Math.PI * 2; g.fillStyle = INK; g.beginPath(); g.arc(c + 125 * Math.cos(b), c + 125 * Math.sin(b), 8, 0, 7); g.fill(); }
  g.strokeStyle = INK; g.lineCap = "round";
  g.lineWidth = 16; g.beginPath(); g.moveTo(c, c); g.lineTo(c + 70 * Math.sin(a / 12), c - 70 * Math.cos(a / 12)); g.stroke();
  g.lineWidth = 10; g.beginPath(); g.moveTo(c, c); g.lineTo(c + 115 * Math.sin(a), c - 115 * Math.cos(a)); g.stroke();
};
const fxSweat = (p: Pen) => { for (const [x, y, s] of [[60, 80, 1], [230, 60, 0.8], [150, 190, 0.7]] as const) p.poly([[x, y - 40 * s], [x + 22 * s, y + 10 * s], [x, y + 26 * s], [x - 22 * s, y + 10 * s]], "#8fd0ff", 8); };
const fxTeacup = (p: Pen) => {
  const g = p.g;
  p.ell(250, 330, 200, 40, "#f4f1ea", 12);
  p.poly([[90, 140], [410, 140], [380, 290], [330, 330], [170, 330], [120, 290]], "#f4f1ea", 12);
  p.ell(250, 140, 160, 34, "#d98a3a", 10);
  g.lineWidth = 26; g.strokeStyle = INK; g.beginPath(); g.arc(430, 210, 50, -1.2, 1.4); g.stroke();
  g.lineWidth = 14; g.strokeStyle = "#f4f1ea"; g.beginPath(); g.arc(430, 210, 50, -1.2, 1.4); g.stroke();
  g.strokeStyle = "rgba(255,255,255,.8)"; g.lineWidth = 10;
  for (const x of [200, 260, 320]) { g.beginPath(); g.moveTo(x, 90); g.bezierCurveTo(x - 25, 60, x + 25, 40, x, 10); g.stroke(); }
};
const fxDish = (p: Pen) => {
  p.ell(200, 270, 180, 50, "#f4f1ea", 12);
  p.poly([[70, 270], [120, 170], [170, 130], [230, 120], [290, 160], [330, 270]], GOLD, 12);
  p.g.fillStyle = GOLD_L; p.g.beginPath(); p.g.ellipse(190, 170, 30, 14, -0.3, 0, 7); p.g.fill();
};
const fxParcel = (p: Pen) => {
  p.poly([[40, 120], [460, 100], [470, 360], [50, 380]], "#c9955a", 12);
  const g = p.g; g.fillStyle = "#e7d4a6"; g.fillRect(230, 105, 40, 270);
  p.poly([[110, 180], [400, 170], [405, 300], [115, 310]], "#fbf8ef", 8);
  text(p, "SWEDEN", 258, 240, 64, "#2e6fbe");
  p.poly([[340, 50], [420, 50], [420, 120], [340, 120]], "#efc23a", 8);
};
const fxCrucible = (p: Pen) => {
  const g = p.g;
  g.fillStyle = "#ffcf4a"; g.beginPath(); g.moveTo(300, 150); g.bezierCurveTo(380, 170, 400, 260, 390, 500); g.lineTo(350, 500); g.bezierCurveTo(360, 280, 330, 210, 290, 190); g.closePath(); g.fill();
  g.lineWidth = 10; g.strokeStyle = INK; g.stroke();
  p.rot = [-0.5, 190, 150];
  p.poly([[70, 60], [310, 60], [280, 260], [100, 260]], "#4a4f5a", 14);
  p.ell(190, 60, 120, 28, "#ff9a2a", 10);
  p.rot = null;
  g.fillStyle = "rgba(255,210,90,.45)"; g.beginPath(); g.arc(370, 480, 70, 0, 7); g.fill();
};
const fxConfetti = (p: Pen, seed: number) => {
  const g = p.g, cols = ["#e2453c", "#2e6fbe", "#efb72f", "#3f9a57", "#c25a7a", "#ffffff"];
  for (let k = 0; k < 40; k++) { g.save(); g.translate(hh(k, seed) * 500, hh(k, seed + 1) * 500); g.rotate(hh(k, seed + 2) * 6); g.fillStyle = cols[k % 6]; g.fillRect(-12, -6, 24, 12); g.restore(); }
};

const fx = (out: Stage, key: string, cw: number, ch: number, draw: (p: Pen) => void, at: V3, w: number, h: number, extra: Partial<FxPlace> = {}) =>
  out.fx.push({ key, cw, ch, draw, x: at[0], y: at[1], z: at[2], w, h, ...extra });
/** pop-in scale: 0 -> 1.15 -> 1 over 7 frames */
const pop = (t: number, t0: number) => { const u = (t - t0) * FPS; return u < 0 ? 0 : u < 4 ? (u / 4) * 1.15 : u < 7 ? 1.15 - 0.05 * (u - 4) : 1; };
const medal = (out: Stage, key: string, at: V3, size: number, back = false, eaten = 0, sx = 1) =>
  fx(out, `medal|${back}|${Math.round(eaten * 8)}|${key}`, 400, 400, (p) => fxMedal(p, back, Math.round(eaten * 8) / 8), at, size * sx, size);

// ---------------- the cast per shot ----------------
const W = (i: number, o: Outfit, name: string): Who => ({ i, o, name });
const hero = W(1, HERO, "hero"), friend = W(2, FRIEND, "friend"), chief = W(3, CHIEF, "chief"), gent = W(4, GENT, "gent"), th1 = W(5, THIEF1, "th1"), th2 = W(6, THIEF2, "th2");
const HERO_AT: V3 = [-0.35, 0, -1.25], FRIEND_AT: V3 = [1.25, 0, -1.1];
const J = (x: number, y: number, z: number): V3 => [JAR[0] + x, JAR[1] + y, JAR[2] + z];
const ST = (x: number, y: number, z: number): V3 => [STREET[0] + x, STREET[1] + y, STREET[2] + z];
const MI = (x: number, y: number, z: number): V3 => [MICRO[0] + x, MICRO[1] + y, MICRO[2] + z];
const HA = (x: number, y: number, z: number): V3 => [HALL[0] + x, HALL[1] + y, HALL[2] + z];
const sway = (t: number, k = 0) => 0.04 * Math.sin(t * 2.2 + k);

const army = (out: Stage, cam: CamInfo, t: number, z0: number, speed: number, rows: number, rifle = true) => {
  for (let r = 0; r < rows; r++) for (let c = 0; c < 4; c++) {
    const i = r * 4 + c, z = z0 + r * 2.1 - t * speed;
    person(out, cam, t, W(40 + i, rifle ? TROOP_R : TROOP, "trp" + (i % 6)), ST(-2.7 + c * 1.8, 0.02, z), { mode: "march", phase: (t * 1.7 + (r % 2) * 0.5) % 1, expr: "stern" });
  }
};
const acidPair = (out: Stage, t: number, k: number, ax: number, bx: number, z: number) => {
  const P = 1.5, u = (((t + k * 0.47) % P) + P) % P / P, y0 = 0.95;
  const A: V3 = MI(ax, 1.7, z), B: V3 = MI(bx, 1.8, z + 0.3), surf: V3 = MI(ax + 0.6, y0, z - 0.4);
  const sp = u < 0.35 ? lerpV(surf, [A[0] + 0.45, A[1] - 0.1, A[2]], smooth(u / 0.35)) : u < 0.65 ? lerpV([A[0] + 0.45, A[1] - 0.1, A[2]], [B[0], B[1] - 0.15, B[2] + 0.05], smooth((u - 0.35) / 0.3)) : [B[0], B[1] - 0.15, B[2] + 0.05] as V3;
  fx(out, `blobA|${u < 0.4 ? 0 : 1}`, 400, 400, (p) => fxBlob(p, "#c8e04a", u < 0.4 ? 0 : 1, 1), A, 1.6, 1.6);
  fx(out, `blobB|${u > 0.62 ? 1 : 0}`, 400, 400, (p) => fxBlob(p, "#ef6a4a", u > 0.62 ? 1 : 0, -1), B, 1.6, 1.6);
  fx(out, "speck", 190, 170, fxSpeck, sp, 0.42, 0.38);
};
const lerpV = (a: V3, b: V3, u: number): V3 => [lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u)];

export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  switch (id) {
    case 1: {
      person(out, cam, t, hero, HERO_AT, { mode: "stand", expr: "stern", look: 0.3, headTilt: -0.05 });
      for (const [k, t0, dx] of [[0, T.splash - 0.26, -0.02], [1, T.splash - 0.1, 0.03]] as const) {
        const d = t - t0, y = Math.max(0.07 + 0.012 * k, 0.42 - 4.9 * d * d);
        if (t > t0) medal(out, "drop" + k, J(dx, y + 0.02, 0.118 - 0.004 * k), 0.09, false, 0, d < 0.35 ? 1 : 0.85);
      }
      const ds = t - T.splash;
      if (ds > 0 && ds < 0.5) fx(out, "spl" + Math.round(ds * 20), 800, 800, (p) => fxSplash(p, Math.round(ds * 20) / 10), J(0, 0.26, 0.05), 0.42, 0.42, { soft: true });
      break;
    }
    case 2: army(out, cam, t, 6.5, 1.3, 6);
      person(out, cam, t, chief, ST(0.2, 0.02, 3.8 - t * 1.3), { mode: "march", phase: (t * 1.7) % 1, expr: "stern" }); break;
    case 3:
      person(out, cam, t, friend, FRIEND_AT, { mode: "stand", expr: t > 5.4 ? "shock" : "nervous", look: -0.7 });
      person(out, cam, t, hero, HERO_AT, { mode: "stand", expr: "neutral", look: 0.3 }); break;
    case 4:
      person(out, cam, t, friend, FRIEND_AT, { mode: "stand", expr: "shock", look: -0.5, wave: Math.sin(t * 11), headTilt: 0.05 * Math.sin(t * 9) });
      fx(out, "bang", 300, 300, (p) => fxBang(p, "!", "#ff3b30"), [FRIEND_AT[0] + 0.32, 2.05, FRIEND_AT[2] + 0.1], 0.32 * pop(t, 6.3), 0.32 * pop(t, 6.3)); break;
    case 5:
      person(out, cam, t, hero, HERO_AT, { mode: "stand", expr: "whistle", look: 0.4, headTilt: 0.05 * Math.sin(t * 3) });
      fx(out, "rod", 40, 1000, fxRod, J(0, 0.22, 0.02), 0.015, 0.4, { rot: 0.28 * Math.sin(t * 7) });
      medal(out, "in", J(0, 0.09, 0.118), 0.085); break;
    case 6: {
      const ban = t > 12.45;
      fx(out, `poster|${ban}`, 600, 820, (p) => fxPoster(p, ban), ST(-7.5, 2.35, 0), 1.3 * Math.max(0.01, pop(t, 11.2)), 1.78 * Math.max(0.01, pop(t, 11.2)));
      person(out, cam, t, chief, ST(-6.3, 0.14, 1.2), { mode: "stand", expr: "stern", wave: t > 12.4 ? Math.sin(t * 8) * 0.6 : undefined });
      person(out, cam, t, W(20, civ(1), "c1"), ST(-5.4, 0.02, -1.4), { mode: "stand", expr: t > 12.5 ? "shock" : "neutral", look: -0.6 });
      person(out, cam, t, W(21, civ(4), "c4"), ST(-4.5, 0.02, -0.4), { mode: "stand", expr: t > 12.6 ? "nervous" : "neutral", look: -0.6 });
      break;
    }
    case 7: {
      const u = clamp01((t - T.flip) / 0.4), sx = Math.max(0.04, Math.abs(Math.cos(Math.PI * u))), back = u > 0.5;
      person(out, cam, t, hero, HERO_AT, { mode: "stand", expr: "nervous" });
      medal(out, "m1", [-0.7, 1.04, -0.2], 0.13, back, 0, sx);
      medal(out, "m2", [-0.52, 1.04, -0.2], 0.13, back, 0, sx);
      break;
    }
    case 8: army(out, cam, t, -11, 1.2, 4);
      if (t > 20.6) fx(out, "bang2", 300, 300, (p) => fxBang(p, "!", "#ff3b30"), ST(0, 4.2, -38), 2.2 * pop(t, 20.6), 2.2 * pop(t, 20.6)); break;
    case 9:
      person(out, cam, t, hero, HERO_AT, { mode: "stand", expr: "stern", look: 0.3 });
      medal(out, "in", J(0, 0.09, 0.118), 0.085);
      if (t > 23.5 && t < 24.1) fx(out, "gl" + Math.round((t - 23.5) * 15), 500, 500, (p) => fxBurst(p, Math.round((t - 23.5) * 15) / 9, "#fff6b0"), J(0.02, 0.1, 0.06), 0.12, 0.12);
      break;
    case 10: {
      const icons: [number, number, (p: Pen) => void, string][] = [[24.55, -3.2, fxDrop, "drop"], [25.45, 0, fxFlame, "flame"], [26.3, 3.2, (p) => fxFlask(p, "#8fc46a"), "flask"]];
      for (const [t0, x, draw, key] of icons) {
        if (t < t0) continue;
        const bob = 0.15 * Math.sin((t - t0) * 6);
        fx(out, key, 400, 400, draw, MI(x, 2.5 + bob, 2.2), 2.0 * pop(t, t0), 2.0 * pop(t, t0));
        if (t > t0 + 0.4) fx(out, "x", 300, 300, fxCross, MI(x, 2.5, 2.4), 1.7 * pop(t, t0 + 0.4), 1.7 * pop(t, t0 + 0.4));
      }
      break;
    }
    case 11: {
      person(out, cam, t, hero, HERO_AT, { mode: "stand", expr: "grin", look: 0.4 });
      medal(out, "in", J(0, 0.09, 0.118), 0.085);
      for (const [t0, dx, col, rot] of [[28.05, -0.17, "#e2c23a", -0.75], [28.45, 0.19, "#d9553a", 0.75]] as const) {
        const k = pop(t, t0);
        if (!k) continue;
        fx(out, "flask" + col, 400, 400, (p) => fxFlask(p, col), J(dx, 0.5, 0.02), 0.22 * k, 0.22 * k, { rot });
        if (t > t0 + 0.25) fx(out, "stream" + col, 60, 600, (p) => fxStream(p, col), J(dx * 0.35, 0.3, 0.03), 0.018, 0.26);
      }
      break;
    }
    case 12: {
      const gz = lerp(-12, -7.4, clamp01((t - 29.85) / 3.6)), gx = 0;
      const bumped = t > T.bump, grabbed = t > T.grab;
      person(out, cam, t, gent, ST(gx, 0.02, gz), { mode: t < 33.4 ? "stroll" : "stand", phase: (t * 1.6) % 1, expr: bumped && t < 32.4 ? "shock" : "smile", look: bumped && t < 32.4 ? 0.6 : 0 });
      const t1x = lerp(2.6, 0.75, smooth((t - 30.4) / 1.0)) + (bumped ? 0.5 * smooth((t - T.bump) / 0.6) : 0);
      person(out, cam, t, th1, ST(t1x, 0.02, gz + 0.2), { mode: "stroll", phase: (t * 1.9) % 1, expr: bumped ? "grin" : "whistle", look: -0.5 });
      const t2x = lerp(-1.6, -0.6, smooth((t - 31.6) / 0.8));
      person(out, cam, t, th2, ST(t2x, 0.02, gz - 0.9), { mode: "stand", expr: grabbed ? "grin" : "neutral", look: 0.5 });
      const wu = smooth((t - T.grab) / 0.35), wf: V3 = ST(gx - 0.28, 0.95, gz + 0.12), wt: V3 = ST(t2x + 0.3, 1.05, gz - 0.8);
      fx(out, "wallet", 300, 280, fxWallet, lerpV(wf, wt, wu), 0.26, 0.24);
      if (bumped && t < T.bump + 0.5) fx(out, "bump" + Math.round((t - T.bump) * 18), 500, 500, (p) => fxBurst(p, Math.round((t - T.bump) * 18) / 9, "#fff3b0"), ST(0.45, 1.3, gz + 0.3), 0.8, 0.8);
      for (let i = 0; i < 5; i++) person(out, cam, t, W(60 + i, civ(i + 2), "bys" + i), ST(-3.5 + 1.8 * i, 0.02, -24 + (t * 1.1 + i * 3) % 8), { mode: "stroll", phase: (t * 1.6 + i * 0.3) % 1, expr: "smile" });
      break;
    }
    case 13:
      acidPair(out, t, 0, -2.2, 0.6, 1.2);
      acidPair(out, t, 1, 2.0, 4.6, -1.5);
      acidPair(out, t, 2, -5.0, -2.6, -2.8);
      break;
    case 14:
      person(out, cam, t, hero, [-0.35, 0.02, -1.45], { mode: "sit", expr: "neutral" }, { blob: false });
      person(out, cam, t, friend, FRIEND_AT, { mode: "stand", expr: "nervous", headTilt: sway(t) });
      fx(out, "clock" + (Math.floor(t * 20) % 24), 400, 400, (p) => fxClock(p, (Math.floor(t * 20) % 24) * (Math.PI / 6) * 3), [0, 3.15, -3.9], 0.62, 0.62);
      break;
    case 15:
      person(out, cam, t, friend, [3.2, 0.04, -3.4], { mode: "stand", expr: "nervous", look: 0.8, headTilt: sway(t, 1) });
      break;
    case 16:
      person(out, cam, t, friend, [3.2, 0.04, -3.4], { mode: "stand", expr: "pained", look: -0.3, wave: Math.sin(t * 9) });
      fx(out, "sweat", 300, 260, fxSweat, [3.42, 1.95 + 0.04 * Math.sin(t * 8), -3.3], 0.28, 0.24);
      break;
    case 17: {
      person(out, cam, t, hero, HERO_AT, { mode: "stand", expr: "smile_closed", look: 0.3 });
      const e = clamp01((t - 44.3) / 2.6);
      if (e < 0.98) medal(out, "in", J(0, 0.09, 0.118), 0.085, false, e);
      if (t > T.tea) fx(out, "tea", 500, 400, fxTeacup, J(0.3, 0.08, 0.06), 0.3 * pop(t, T.tea), 0.24 * pop(t, T.tea));
      break;
    }
    case 18: {
      const wx = lerp(-3.65, -5.6, smooth((t - T.leave) / 1.0));
      person(out, cam, t, hero, [wx, 0.04, -2.75], { mode: t > T.leave ? "stroll" : "stand", phase: (t * 1.6) % 1, expr: "smile_closed", look: t < T.leave ? -0.4 : 0 });
      break;
    }
    case 19:
      for (let i = 0; i < 3; i++) {
        const x = lerp(1.5 + i * 1.4, -6.5 + i * 1.4, clamp01((t - 51.7) / 4.2)), z = [-2.6, -2.1, -3.0][i];
        const near = Math.abs(x - SLOT[0]) < 0.6;
        person(out, cam, t, W(70 + i, TROOP, "srch" + i), [x, 0.04, z], { mode: "stroll", phase: (t * 1.5 + i * 0.4) % 1, expr: near && i === 0 ? "neutral" : "stern", look: near && i === 0 ? -0.8 : 0.3 });
      }
      break;
    case 20:
      person(out, cam, t, hero, ST(0.3, 0.02, lerp(-29, -34.5, clamp01((t - 56.05) / 1.9))), { mode: "stroll", phase: (t * 1.6) % 1, expr: "smile" });
      for (let i = 0; i < 4; i++) person(out, cam, t, W(80 + i, civ(i + 5), "fr" + i), ST(-3 + i * 2, 0.02, -22 - i * 1.5), { mode: "stand", expr: i % 2 ? "laugh" : "smile", wave: Math.sin(t * 7 + i) });
      break;
    case 21:
      if (t > 58.3 && t < 58.9) fx(out, "gl2" + Math.round((t - 58.3) * 15), 500, 500, (p) => fxBurst(p, Math.round((t - 58.3) * 15) / 9, "#fff6b0"), [SLOT[0] + 0.13, SLOT[1] + 0.3, SLOT[2] + 0.1], 0.2, 0.2);
      break;
    case 22:
      person(out, cam, t, hero, HERO_AT, { mode: "stand", expr: "grin", look: 0.2 });
      fx(out, "dish", 400, 340, fxDish, [-0.35, 1.03, -0.22], 0.26 * pop(t, 59.5), 0.22 * pop(t, 59.5));
      break;
    case 23:
      person(out, cam, t, hero, HERO_AT, { mode: "stand", expr: "laugh", wave: Math.sin(t * 9) });
      fx(out, "parcel", 500, 420, fxParcel, [-0.15, 1.12, -0.3], 0.4 * pop(t, 60.5), 0.34 * pop(t, 60.5));
      break;
    case 24:
      fx(out, "cruc", 500, 500, fxCrucible, HA(-0.32, 1.12, 5.35), 0.42, 0.42);
      for (const [k, t0] of [[0, 62.1], [1, 62.5]] as const) if (t > t0) {
        medal(out, "new" + k, HA(0.22 + k * 0.24, 0.99, 5.45), 0.2 * pop(t, t0));
        if (t < t0 + 0.5) fx(out, "nb" + Math.round((t - t0) * 18), 500, 500, (p) => fxBurst(p, Math.round((t - t0) * 18) / 9, "#fff6b0"), HA(0.22 + k * 0.24, 1.0, 5.47), 0.3, 0.3);
      }
      break;
    case 25: {
      person(out, cam, t, W(90, OLD1, "old1"), HA(-0.75, 0.8, 0.3), { mode: "stand", expr: "relief_open", wave: Math.sin(t * 6) * 0.6 });
      person(out, cam, t, W(91, OLD2, "old2"), HA(0.75, 0.8, 0.3), { mode: "stand", expr: "laugh", wave: Math.sin(t * 6 + 1) * 0.6 });
      medal(out, "aw1", HA(-0.75, 1.62 + 0.04 * Math.sin(t * 6), 0.5), 0.24);
      medal(out, "aw2", HA(0.75, 1.62 + 0.04 * Math.sin(t * 6 + 1), 0.5), 0.24);
      person(out, cam, t, hero, HA(2.3, 0.8, 0.8), { mode: "stand", expr: "grin", look: -0.6 });
      for (let i = 0; i < 6; i++) person(out, cam, t, W(100 + i, civ(i), "aud" + i), HA((i < 3 ? -1 : 1) * (3.6 + (i % 3) * 1.1), 0.02, 4.2 + (i % 3) * 0.6), { mode: "stand", expr: i % 2 ? "laugh" : "grin", wave: Math.sin(t * 10 + i) });
      for (let k = 0; k < 3; k++) { const u = ((t - 63.4 + k * 0.6) % 1.8) / 1.8; if (t > 63.4) fx(out, "conf" + k, 500, 500, (p) => fxConfetti(p, k), HA(-2 + 2 * k, 4.0 - 3 * u, 1.0 + k * 0.3), 3, 3); }
      break;
    }
  }
  return out;
};
export const _keep = { smooth };
