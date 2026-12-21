// Who stands where in "The Bat Bomb". People: white-headed stick cards. Bats, fire, the letter, the bomb, the fridge: drawn cards.
import * as THREE from "three";
import { Pen, bodyFront, INK, fxBurst, fxContact, fxPuff, Outfit, FrontOpts } from "../bridge/toon";
import { Place, FxPlace, Stage } from "../bridge/cast";
import { FPS, T, P, OA, CA, TA, LA, BA, clamp01, smooth, lerp, V3 } from "./story";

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
  if (f2.phase !== undefined) f2.phase = Math.round(f2.phase * 8) / 8;
  out.places.push({ key: `F|${who.name}|${fkey(who.o)}|${fkey(f2)}`, x, y, z, scale: 1, roll: opts.roll, draw: (p) => bodyFront(p, who.o, f2), size: [w, h, k] } as Place);
  if (opts.blob !== false) out.fx.push({ key: "blob|contact|#6f6c86", cw: 128, ch: 128, draw: (p) => fxContact(p, "#6f6c86"), x, y: y + 0.02, z, w: 0.6, h: 0.45, flat: true });
};
const text = (p: Pen, s: string, x: number, y: number, size: number, col = INK, font = '900 SIZEpx "DejaVu Sans", Arial, sans-serif') => {
  const g = p.g; g.font = font.replace("SIZE", String(size)); g.textAlign = "center"; g.textBaseline = "middle";
  g.lineWidth = size * 0.14; g.strokeStyle = INK; g.lineJoin = "round"; if (col !== INK) g.strokeText(s, x, y); g.fillStyle = col; g.fillText(s, x, y);
};
const fx = (out: Stage, key: string, cw: number, ch: number, draw: (p: Pen) => void, at: V3, w: number, h: number, extra: Partial<FxPlace> & { fixed?: boolean } = {}) =>
  out.fx.push({ key, cw, ch, draw, x: at[0], y: at[1], z: at[2], w, h, ...extra } as FxPlace);
const pop = (t: number, t0: number) => { const u = (t - t0) * FPS; return u < 0 ? 0 : u < 4 ? (u / 4) * 1.15 : u < 7 ? 1.15 - 0.05 * (u - 4) : 1; };
const burst = (out: Stage, key: string, t: number, t0: number, at: V3, size: number, col = "#fff3b0", len = 0.5) => {
  if (t < t0 || t > t0 + len) return;
  const k = Math.round(((t - t0) / len) * 9);
  fx(out, key + k, 500, 500, (p) => fxBurst(p, k / 9, col), at, size, size);
};
const rr = (p: Pen, x: number, y: number, w: number, h: number, fill: string, ol = 8) => p.poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], fill, ol);

// ---------------- the bat ----------------
type BatEx = "sleep" | "grin" | "shock" | "smug" | "worry";
type BatO = { flap: number; ex: BatEx; bomb?: boolean; timer?: number; hang?: boolean };
const FUR = "#6a4a6e", WING = "#4a3256", MUZ = "#a6829e";
/** 400 x 320 card, body centre (200,175). flap 0 up, 1 mid, 2 down, 3 folded */
const fxBat = (p: Pen, o: BatO) => {
  const g = p.g;
  g.save();
  if (o.hang) { g.translate(200, 160); g.rotate(Math.PI); g.translate(-200, -160); }
  if (o.flap < 3) {
    const s = [1, 0.35, -0.45][o.flap], yt = 135 - 115 * s;
    for (const m of [1, -1]) {
      const X = (x: number) => (m > 0 ? x : 400 - x);
      const pts: [number, number][] = [[X(155), 140], [X(100), 132 - 55 * s], [X(18), yt], [X(40), yt + 55 + 10 * s], [X(70), yt + 62 + 25 * s], [X(100), 175 + 10 * (1 - s)], [X(125), 190], [X(158), 205]];
      p.poly(pts, WING, 7);
      for (const k of [3, 4, 5]) p.line([[X(155), 145], pts[k]], "#2e1e38", 4, false);
    }
  } else for (const m of [1, -1]) { const X = (x: number) => (m > 0 ? x : 400 - x); p.poly([[X(152), 130], [X(128), 185], [X(140), 238], [X(168), 210]], WING, 7); }
  p.ell(200, 182, 52, 60, FUR, 8);
  for (const m of [-1, 1]) p.poly([[200 + m * 22, 78], [200 + m * 44, 18], [200 + m * 50, 82]], FUR, 7);
  for (const m of [-1, 1]) p.poly([[200 + m * 27, 70], [200 + m * 42, 34], [200 + m * 43, 76]], "#d68aa6", 0);
  p.ell(200, 112, 50, 46, FUR, 8);
  p.ell(200, 130, 28, 18, MUZ, 5);
  p.ell(193, 124, 4, 3, INK, 0); p.ell(207, 124, 4, 3, INK, 0);
  // eyes
  const ey = 100;
  if (o.ex === "sleep") { for (const m of [-1, 1]) p.arc(200 + m * 20, ey + 4, 12, 7, 20, 160, 6); }
  else {
    const r = o.ex === "shock" ? 21 : 17;
    for (const m of [-1, 1]) {
      p.ell(200 + m * 20, ey, r * 0.85, r, "#ffffff", 6);
      const pr = o.ex === "shock" ? 4 : 8;
      p.ell(200 + m * 18, ey + 3, pr, pr + 1, INK, 0);
      if (o.ex === "smug") p.poly([[200 + m * 20 - 17, ey - 18], [200 + m * 20 + 17, ey - 18], [200 + m * 20 + 17, ey - 1], [200 + m * 20 - 17, ey - 1]], FUR, 0), p.line([[200 + m * 20 - 16, ey - 1], [200 + m * 20 + 16, ey - 1]], INK, 5, false);
      if (o.ex === "worry") p.line([[200 + m * 8, ey - 22], [200 + m * 30, ey - 14]], INK, 5, false);
    }
  }
  // mouth
  if (o.ex === "shock") p.ell(200, 150, 10, 12, "#7a2a3a", 5);
  else if (o.ex === "worry") p.arc(200, 154, 12, 6, 200, 340, 5);
  else if (o.ex !== "sleep") { p.ell(200, 143, 22, 13, "#7a2a3a", 5, 0, 180); for (const m of [-1, 1]) p.poly([[200 + m * 14, 144], [200 + m * 8, 144], [200 + m * 11, 156]], "#ffffff", 3); }
  else p.arc(200, 146, 8, 4, 20, 160, 4);
  // feet
  for (const m of [-1, 1]) p.line([[200 + m * 16, 238], [200 + m * 18, 256]], INK, 6, false);
  if (o.bomb) {
    p.line([[150, 196], [250, 196]], "#e8d8a0", 9);
    rr(p, 158, 205, 84, 38, "#c8282e", 7); p.ell(158, 224, 10, 19, "#a81e24", 6); p.ell(242, 224, 10, 19, "#a81e24", 6);
    if (o.timer !== undefined) {
      p.ell(200, 224, 15, 15, "#ffffff", 4);
      const a = o.timer * Math.PI * 2 - Math.PI / 2; p.line([[200, 224], [200 + Math.cos(a) * 11, 224 + Math.sin(a) * 11]], INK, 3, false);
    }
  }
  g.restore();
};
const flapAt = (t: number, k = 0, rate = 9) => Math.floor(t * rate + k) % 3;
const bat = (out: Stage, t: number, at: V3, o: Partial<BatO> & { ex: BatEx }, size = 0.3, k = 0, rot = 0) => {
  const b: BatO = { flap: o.flap ?? flapAt(t, k), ex: o.ex, bomb: o.bomb, timer: o.timer === undefined ? undefined : Math.round(o.timer * 12) / 12, hang: o.hang };
  fx(out, "bat" + fkey(b), 400, 320, (p) => fxBat(p, b), at, size, size * 0.8, { rot });
};
/** a flock card: 9 small flapping silhouettes on 600 x 400 */
const fxFlock = (p: Pen, seed: number, ph: number) => {
  for (let i = 0; i < 9; i++) {
    const x = 60 + hh(i, seed) * 480, y = 60 + hh(i, seed + 7) * 280, s = 0.55 + hh(i, seed + 3) * 0.55, up = (ph + i) % 2 === 0 ? -1 : 0.6;
    p.poly([[x - 50 * s, y - 30 * s * up], [x - 14 * s, y - 4 * s], [x, y - 14 * s], [x + 14 * s, y - 4 * s], [x + 50 * s, y - 30 * s * up], [x + 16 * s, y + 10 * s], [x, y + 18 * s], [x - 16 * s, y + 10 * s]], "#2e1e38", 4);
    p.ell(x - 5 * s, y - 2 * s, 3 * s, 3 * s, "#ffd23a", 0); p.ell(x + 5 * s, y - 2 * s, 3 * s, 3 * s, "#ffd23a", 0);
  }
};
const flock = (out: Stage, t: number, seed: number, at: V3, w: number) => { const ph = Math.floor(t * 10 + seed) % 2; fx(out, `fl${seed % 6}_${ph}`, 600, 400, (p) => fxFlock(p, seed % 6, ph), at, w, w * 0.66); };
/** hanging bats on a ceiling strip, 600 x 220 */
const fxHang = (p: Pen, seed: number) => {
  for (let i = 0; i < 8; i++) {
    const x = 40 + i * 72 + hh(i, seed) * 20, y = 10, l = 70 + hh(i, seed + 2) * 50, r = 22 + hh(i, seed + 4) * 8;
    p.ell(x, y + l * 0.6, r, l * 0.55, FUR, 5); p.poly([[x - r + 4, y + l * 1.0], [x - r - 6, y + l * 1.2], [x - 6, y + l * 1.05]], FUR, 4); p.poly([[x + r - 4, y + l * 1.0], [x + r + 6, y + l * 1.2], [x + 6, y + l * 1.05]], FUR, 4);
    p.arc(x - 8, y + l * 0.85, 5, 3, 200, 340, 3); p.arc(x + 8, y + l * 0.85, 5, 3, 200, 340, 3);
  }
};

// ---------------- props ----------------
const fxFire = (p: Pen, ph: number) => {
  const w = (k: number, a: number) => Math.sin(ph * 1.7 + k * 2.1) * a;
  const flame = (sc: number, col: string, ol: number) => {
    const pts: [number, number][] = [];
    for (let i = 0; i <= 10; i++) { const a = Math.PI * (i / 10), r = 130 * sc; pts.push([150 - Math.cos(a) * r + w(i, 6), 380 - Math.sin(a) * r * 0.9]); }
    pts.push([150 + 110 * sc + w(11, 10), 230 - 40 * sc], [150 + 60 * sc + w(12, 14), 160 - 120 * sc], [150 + 30 * sc, 260 - 60 * sc], [150 + w(13, 16), 60 - 30 * sc], [150 - 35 * sc, 250 - 60 * sc], [150 - 70 * sc + w(14, 14), 140 - 110 * sc], [150 - 115 * sc + w(15, 10), 240 - 40 * sc]);
    p.poly(pts, col, ol);
  };
  flame(1.0, "#ff5a1a", 8); flame(0.72, "#ff9a2a", 0); flame(0.42, "#ffe05a", 0);
};
const fire = (out: Stage, t: number, at: V3, s: number, k = 0, grow = 1) => { const ph = Math.floor(t * 12 + k * 3) % 6; fx(out, "fire" + ph, 300, 400, (p) => fxFire(p, ph), [at[0], at[1] + s * 0.62 * grow, at[2]], s * 0.75 * grow, s * grow); };
const smoke = (out: Stage, t: number, at: V3, s: number, k = 0) => { for (let i = 0; i < 2; i++) { const ph = ((t * 0.5 + i / 2 + k * 0.3) % 1), u = Math.round(ph * 8) / 8; fx(out, "sm" + u, 300, 300, (pp) => fxPuff(pp, u), [at[0] + i * s * 0.3, at[1] + s * (0.8 + ph * 1.6), at[2]], s * (0.7 + ph), s * (0.7 + ph), { soft: true }); } };
const fxLetter = (p: Pen) => {
  rr(p, 16, 16, 368, 488, "#f8f2e0", 9);
  text(p, "THE WHITE HOUSE", 200, 64, 26, "#2a3a6a"); p.line([[60, 92], [340, 92]], "#2a3a6a", 3, false);
  text(p, "THIS MAN", 200, 170, 58, "#1d1a22"); text(p, "IS NOT", 200, 240, 58, "#1d1a22"); text(p, "A NUT.", 200, 312, 64, "#c8282e");
  const g = p.g; g.fillStyle = "#9a9aa8"; for (let i = 0; i < 3; i++) g.fillRect(60, 370 + i * 22, 280 - i * 50, 7);
  text(p, "- The President", 230, 462, 30, "#2a3a6a", 'italic 700 SIZEpx "DejaVu Serif", serif');
};
const fxEnvelope = (p: Pen) => { rr(p, 20, 40, 360, 220, "#f4ecd2", 9); p.line([[20, 40], [200, 170], [380, 40]], "#c9b890", 7); const g = p.g; for (let x = 24; x < 376; x += 40) { g.fillStyle = (x / 40) % 2 < 1 ? "#c8282e" : "#2f4ad8"; g.fillRect(x, 236, 20, 18); } rr(p, 300, 60, 54, 60, "#e2453c", 4); };
const fxHa = (p: Pen) => text(p, "HA!", 150, 100, 110, "#ffd23a");
const has = (out: Stage, t: number, t0: number, at: V3, k: number) => { if (t > t0 && t < t0 + 1.4) { const u = pop(t, t0); fx(out, "ha", 300, 200, fxHa, [at[0], at[1] + 0.2 * clamp01((t - t0) * 2), at[2]], 0.5 * u, 0.33 * u, { rot: 0.2 * Math.sin(t * 9 + k) }); } };
const fxCanister = (p: Pen) => {
  p.poly([[100, 410], [62, 330], [62, 110], [138, 110], [138, 330]], "#8a9298", 8);
  for (const y of [160, 230, 300]) p.line([[62, y], [138, y]], "#5e666c", 5, false);
  p.poly([[62, 120], [20, 30], [62, 60]], "#5e666c", 7); p.poly([[138, 120], [180, 30], [138, 60]], "#5e666c", 7); p.poly([[92, 110], [100, 18], [108, 110]], "#5e666c", 6);
  rr(p, 70, 180, 60, 40, "#ffd23a", 5); p.ell(88, 200, 6, 6, INK, 0); p.ell(112, 200, 6, 6, INK, 0);
};
const fxChute = (p: Pen) => { const g = p.g; p.ell(200, 130, 190, 110, "#f4f1e8", 8, 180, 360); for (let k = 0; k < 4; k++) { g.fillStyle = "#e2453c"; g.beginPath(); g.moveTo(200, 20); g.ellipse(200, 130, 190, 110, 0, Math.PI + (k * 2 + 1) * Math.PI / 8, Math.PI + (k * 2 + 2) * Math.PI / 8); g.fill(); } p.ell(200, 130, 190, 110, null, 8, 180, 360); p.line([[10, 130], [200, 255], [390, 130]], INK, 4, false); p.line([[110, 130], [200, 255], [290, 130]], INK, 3, false); };
const fxCake = (p: Pen, n: number) => {
  rr(p, 40, 170, 320, 110, "#f4c6d8", 8); rr(p, 70, 110, 260, 64, "#fff4f8", 7);
  for (let x = 50; x < 360; x += 44) p.ell(x, 172, 20, 12, "#ffffff", 4, 0, 180);
  rr(p, 20, 278, 360, 16, "#c9cdd6", 5);
  for (let i = 0; i < n; i++) { const x = 100 + i * 50; rr(p, x - 8, 50, 16, 62, "#7ac8f0", 4); p.poly([[x, 12], [x + 10, 36], [x, 48], [x - 10, 36]], "#ffb02a", 4); }
};
/** a birthday candle with bat wings, 300 x 260 */
const fxCandleBat = (p: Pen, up: boolean) => {
  const s = up ? 1 : -0.4;
  for (const m of [1, -1]) { const X = (x: number) => (m > 0 ? x : 300 - x); p.poly([[X(135), 140], [X(80), 120 - 40 * s], [X(10), 110 - 80 * s], [X(40), 160 - 30 * s], [X(80), 170], [X(135), 180]], WING, 6); }
  rr(p, 132, 90, 36, 140, "#7ac8f0", 6); const g = p.g; g.fillStyle = "#ffffff"; for (let y = 100; y < 220; y += 30) g.fillRect(134, y, 32, 10);
  p.ell(142, 130, 6, 7, "#ffffff", 3); p.ell(158, 130, 6, 7, "#ffffff", 3); p.ell(143, 132, 3, 3, INK, 0); p.ell(159, 132, 3, 3, INK, 0);
  p.poly([[150, 22], [168, 62], [150, 86], [132, 62]], "#ff9a2a", 5); p.poly([[150, 46], [158, 66], [150, 78], [142, 66]], "#ffe05a", 0);
};
const fxFridge = (p: Pen, open: boolean) => {
  const g = p.g;
  if (!open) { rr(p, 20, 20, 260, 530, "#eef2f4", 9); p.line([[20, 190], [280, 190]], "#b8c0c6", 6, false); rr(p, 236, 80, 18, 80, "#9aa2a8", 5); rr(p, 236, 240, 18, 140, "#9aa2a8", 5); return; }
  rr(p, 20, 20, 260, 530, "#cfe8f6", 9);
  for (let s = 0; s < 4; s++) {
    const y = 140 + s * 110;
    rr(p, 30, y, 240, 10, "#9ab8c8", 4);
    rr(p, 40, y - 26, 220, 26, "#e8f6ff", 4);
    for (let i = 0; i < 3; i++) { const x = 75 + i * 75; p.ell(x, y - 48, 22, 30, FUR, 5); for (const m of [-1, 1]) p.poly([[x + m * 10, y - 74], [x + m * 22, y - 92], [x + m * 22, y - 66]], FUR, 4); p.arc(x - 8, y - 52, 5, 3, 20, 160, 3); p.arc(x + 8, y - 52, 5, 3, 20, 160, 3); }
  }
  g.fillStyle = "rgba(255,255,255,0.25)"; g.fillRect(30, 30, 240, 40);
};
const fxZ = (p: Pen) => { text(p, "z", 60, 140, 70, "#bfe6ff"); text(p, "z", 120, 90, 90, "#bfe6ff"); text(p, "Z", 190, 50, 110, "#bfe6ff"); };
const fxEyes = (p: Pen, open: number) => {
  const g = p.g; g.fillStyle = "#120e16"; g.fillRect(0, 0, 300, 600);
  for (let i = 0; i < 9; i++) { const x = 50 + hh(i, 4) * 200, y = 80 + hh(i, 5) * 440; for (const m of [-1, 1]) { if (open > 0.5) p.ell(x + m * 13, y, 9, 11, "#ffd23a", 0); else p.line([[x + m * 13 - 8, y], [x + m * 13 + 8, y]], "#ffd23a", 4, false); } }
};
const fxDoor = (p: Pen) => { rr(p, 10, 10, 180, 580, "#8a5a32", 8); const g = p.g; g.fillStyle = "#6e4424"; for (let x = 50; x < 190; x += 45) g.fillRect(x, 14, 6, 572); p.ell(160, 300, 10, 10, "#c9a24a", 4); };
const fxSteam = (p: Pen, k: number) => { for (let i = 0; i < 3; i++) p.ell(60 + i * 40 + k * 8, 160 - i * 50, 30 + i * 8, 24 + i * 6, "#ffffff", 5); };

const DOC: Outfit = { ...base, jacket: "#f4f4f8", pants: "#3a4a8a", hat: "hair", hair: "#6a6a72", moustache: "#4a3020", buttons: "#9aa2a8" };
const PATIENT: Outfit = { ...base, jacket: "#e8873a", pants: "#2a2a3a", hat: "hair", hair: "#c9922a" };
const SOLDIER: Outfit = { ...base, jacket: "#6a7a4a", pants: "#5a6a3a", hat: "cap", cap: "#5a6a3a", belt: "#4a3a2a" };
const GENERAL = (mad: boolean): Outfit => ({ ...base, jacket: "#5a6a3a", pants: "#4a5a2a", hat: "cap", cap: "#4a5a2a", buttons: "#e8c45a", moustache: "#e8e8ec", build: "stout", skin: mad ? "#c07ac8" : HEAD });
const doc = W(1, DOC, "doc"), pat = W(2, PATIENT, "pat"), sol = W(3, SOLDIER, "sol");

export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  switch (id) {
    case 1: { // the bat with its bomb, the proud dentist
      bat(out, t, P.bat1, { ex: t < T.strap ? "worry" : "shock", bomb: true, flap: flapAt(t, 0, 12) }, 0.46);
      burst(out, "b1", t, T.strap + 0.3, [P.bat1[0], P.bat1[1] - 0.08, P.bat1[2] + 0.02], 0.5, "#ffd23a", 0.45);
      person(out, cam, t, doc, P.dentist, { mode: "stand", expr: t < 2.2 ? "grin" : "laugh", facing: 1, look: 0.3, wave: 0.92 });
      person(out, cam, t, pat, P.patient, { mode: "sit", expr: t > 2.0 ? "shock" : "nervous", facing: 1, look: 0.6 });
      break;
    }
    case 2: { // the cave
      person(out, cam, t, doc, P.caveDoc, { mode: "stand", expr: t < T.seen ? "neutral" : t < 7.0 ? "shock" : "grin", facing: 0, look: 0, headTilt: -0.15 });
      fx(out, "glow", 256, 256, (p) => { const g = p.g, r = g.createRadialGradient(128, 128, 0, 128, 128, 128); r.addColorStop(0, "rgba(255,240,180,0.55)"); r.addColorStop(1, "rgba(255,240,180,0)"); g.fillStyle = r; g.fillRect(0, 0, 256, 256); }, CA(0.2, 1.7, -1.0), 1.6, 1.6, { soft: true });
      for (let k = 0; k < 28; k++) {
        const x = -3.6 + (k % 7) * 1.2 + hh(k, 1) * 0.4, z = -1.5 - Math.floor(k / 7) * 2.8 - hh(k, 2), t0 = T.millions - 0.2 + hh(k, 3) * 0.8;
        if (t < t0) { fx(out, "hang" + (k % 4), 600, 220, (p) => fxHang(p, k % 4), CA(x, 5.75, z), 1.6, 0.58); continue; }
        const u = t - t0; flock(out, t, k, CA(x + Math.sin(u * 2 + k) * 0.6, 5.6 - u * 1.6, z + u * 3.2), 2.4);
      }
      break;
    }
    case 3: { // "It sounded crazy" -> the letter
      const env = t > T.but && t < T.wrote + 0.2, let_ = t >= T.wrote + 0.2;
      person(out, cam, t, pat, P.patient, { mode: "sit", expr: t < T.but ? "laugh" : t > T.quote ? "shock" : "smile", facing: 1, look: 0.5 });
      has(out, t, T.crazy, OA(-0.75, 1.35, -1.7), 1); has(out, t, T.crazy + 0.45, OA(-0.35, 1.2, -1.7), 2);
      person(out, cam, t, doc, P.dentist, { mode: "stand", expr: t < T.but ? "nervous" : t > T.quote ? "grin" : "shock", facing: -1, look: -0.3, wave: let_ ? 0.9 : undefined });
      if (env) { const u = smooth((t - T.but) / (T.wrote + 0.2 - T.but)); fx(out, "env", 400, 300, fxEnvelope, OA(lerp(-2.6, 0.35, u), lerp(2.2, 1.28, u) + 0.2 * Math.sin(u * Math.PI), lerp(-3.0, -0.85, u)), 0.4, 0.3, { rot: (1 - u) * 4 }); }
      if (let_) { const s = Math.min(1, pop(t, T.wrote + 0.2)); fx(out, "letter", 400, 520, fxLetter, P.letter, 0.36 * s, 0.468 * s, { fixed: true }); }
      if (t > T.nut) burst(out, "nut", t, T.nut, [P.letter[0], P.letter[1] - 0.05, P.letter[2] - 0.02], 0.7, "#ffd23a", 0.4);
      break;
    }
    case 4: { // the wood-and-paper town; bats love roofs
      for (let k = 0; k < 4; k++) if (t < 16) flock(out, t, k + 2, TA(-6 + k * 4 + (t - 12.4) * 1.2, 5 - (t - 12.4) * 0.5, -6 - k * 2), 2.2);
      if (t < 14.6) flock(out, t, 1, TA(lerp(-4, 3, (t - 12.4) / 2.2), lerp(6.5, 2.5, (t - 12.4) / 2.2), lerp(6, 1, (t - 12.4) / 2.2)), 1.4);
      if (t > 15.3) for (let i = 0; i < 3; i++) bat(out, t, TA(-0.42 + i * 0.42, 1.95, -0.72), { ex: t > T.roofs ? (i === 1 ? "smug" : "grin") : "sleep", hang: true, flap: 3 }, 0.32, i, 0.05 * Math.sin(t * 2 + i));
      break;
    }
    case 5: { // the bomb falls, the parachute opens, bats into the attics
      const f = clamp01((t - T.pack) / (T.chute - T.pack)), y = t < T.chute ? lerp(26, 13.8, f * f) : lerp(13.8, 12.6, smooth((t - T.chute) / 0.7));
      if (t < T.opens) {
        fx(out, "can", 200, 420, fxCanister, TA(0, y, -7), 1.9, 4.0, { rot: t < T.chute ? 0.08 * Math.sin(t * 5) : 0 });
        if (t > T.chute) { const s = Math.min(1, pop(t, T.chute)); fx(out, "chute", 400, 260, fxChute, TA(0, y + 2.6, -7), 3.6 * s, 2.3 * s); }
      } else {
        burst(out, "open", t, T.opens, TA(0, 12.6, -6.9), 4, "#fff3b0", 0.5);
        fx(out, "chute", 400, 260, fxChute, TA(0, 15.2 + (t - T.opens) * 0.6, -7), 3.6, 2.3);
        for (let k = 0; k < 14; k++) {
          const u = clamp01((t - T.opens) / (1.6 + hh(k, 1) * 0.6)), tx = (hh(k, 2) - 0.5) * 16, tz = -3 - hh(k, 3) * 12;
          if (u >= 1) continue;
          flock(out, t, k, TA(lerp(0, tx, u), lerp(12.4, 2.6, u * u), lerp(-7, tz, u)), lerp(1.6, 1.0, u));
        }
      }
      break;
    }
    case 6: { // the tiny firebomb with a timer; the flying candles
      const tm = (t - T.each) / 3;
      bat(out, t, LA(0, 1.07, -1.5), { ex: t < T.timer ? "grin" : "smug", bomb: true, timer: tm, flap: t < 26 ? flapAt(t) : 3 }, 0.3);
      person(out, cam, t, sol, P.soldier, { mode: "stand", expr: t > T.candles ? "shock" : t > T.like ? "smile" : "neutral", facing: -1, look: -0.4, wave: t > T.cfly ? 0.85 : undefined });
      const lift = t > 29.3;
      fx(out, "cake" + (lift ? 0 : 5), 400, 300, (p) => fxCake(p, lift ? 0 : 5), [P.cake[0], P.cake[1] + 0.14, P.cake[2]], 0.42, 0.315);
      if (lift) for (let i = 0; i < 5; i++) {
        const u = t - 29.3, a = u * 2.4 + i * 1.26, r = Math.min(0.55, u * 0.6);
        fx(out, "cb" + (Math.floor(t * 9 + i) % 2), 300, 260, (p) => fxCandleBat(p, Math.floor(t * 9 + i) % 2 === 0), LA(-0.3 + Math.cos(a) * r, 1.15 + Math.min(0.5, u * 0.45) + 0.08 * Math.sin(a * 2), -1.5 + Math.sin(a) * r * 0.5), 0.2, 0.17);
      }
      break;
    }
    case 7: { // the fridge
      const open = t > T.keep + 0.4;
      person(out, cam, t, sol, LA(0.95, 0, -1.95), { mode: "stand", expr: open ? (t > T.fridge ? "smile_closed" : "smile") : "neutral", facing: 1, look: 0.5, wave: open ? 0.8 : undefined });
      fx(out, "fridge" + open, 300, 570, (p) => fxFridge(p, open), P.fridge, 1.0, 1.9, { fixed: true });
      if (open) { const u = ((t - 31.6) * 0.5) % 1; fx(out, "zz", 260, 200, fxZ, LA(1.75, 1.9 + u * 0.3, -2.1), 0.45, 0.35); }
      break;
    }
    case 8: { // the desert base; the door left open; bats out
      const left = t > T.left;
      const sx = t < 36.0 ? -1.6 : lerp(-1.6, 1.2, smooth((t - 36.0) / 2.2));
      if (t < 38.6) person(out, cam, t, sol, BA(sx, 0, -0.8), { mode: t > 36.0 ? "stroll" : "stand", phase: t * 2, expr: t > 36.0 ? "whistle" : "neutral", facing: t > 36.0 ? 1 : 0, look: 0.5 });
      if (!left) fx(out, "door", 200, 600, fxDoor, BA(-2, 0.93, -1.25), 0.92, 1.86, { fixed: true });
      else fx(out, "doorO", 200, 600, fxDoor, BA(-2.62, 0.93, -1.05), 0.34, 1.86, { fixed: true });
      if (left && t < 40.2) fx(out, "eyes" + (t > T.woke ? 1 : 0), 300, 600, (p) => fxEyes(p, t > T.woke ? 1 : 0), BA(-2, 0.93, -1.27), 0.9, 1.84, { fixed: true });
      person(out, cam, t, W(4, GENERAL(false), "gen"), P.general, { mode: "stand", expr: "smile_closed", facing: -1, look: -0.4 });
      if (t > T.flew - 0.3) for (let k = 0; k < 12; k++) {
        const u = t - (T.flew - 0.3) - k * 0.08; if (u < 0) continue;
        flock(out, t, k, BA(-2 + Math.sin(k * 1.7) * 0.4 * u + u * (hh(k, 1) - 0.3) * 2.5, 1.0 + u * (1.0 + hh(k, 2) * 1.3), -1.1 + u * (0.6 - hh(k, 3) * 2.5)), 0.9 + u * 0.15);
      }
      break;
    }
    case 9: { // fuel tank, hangar, barracks, the general's car
      for (let i = 0; i < 5; i++) bat(out, t, BA(-5.95 + i * 0.48, 0.88, -3.9 + (i % 2) * 0.15), { ex: i === 2 ? "smug" : "grin", hang: true, bomb: true, timer: (t - 41) / 2, flap: 3 }, 0.44, i, 0.06 * Math.sin(t * 3 + i));
      if (t > T.hangar - 0.2) { const g = smooth((t - T.hangar + 0.2) / 0.6); for (let k = 0; k < 3; k++) fire(out, t, BA(-11 + k * 2, 3.2 + (k % 2) * 0.5, -12 - k), 2.8, k, g); smoke(out, t, BA(-9, 5, -14), 5, 1); }
      if (t > T.barracks - 0.3) { const g = smooth((t - T.barracks + 0.3) / 0.5); for (let k = 0; k < 3; k++) fire(out, t, BA(2.3 + k * 3.4, 1.4, -7.4), 2.6, k + 5, g); smoke(out, t, BA(5, 3, -10), 4, 2); }
      if (t > T.tank) fire(out, t, BA(-5, 2.6, -4.3), 2.2, 9, smooth((t - T.tank) / 0.5));
      person(out, cam, t, W(4, GENERAL(false), "gen"), P.general, { mode: "stand", expr: t > T.car - 0.4 ? "shock" : t > T.even ? "nervous" : "smile_closed", facing: -1, look: -0.5, wave: t > T.car - 0.3 ? 0.95 : undefined });
      if (t > T.car - 0.5) { fire(out, t, BA(5.0, 0.9, 1.0), 2.0, 11, smooth((t - T.car + 0.5) / 0.4)); burst(out, "car", t, T.car - 0.5, BA(5, 1.2, 1.3), 2.2, "#ffb02a", 0.5); }
      break;
    }
    case 10: { // the general fumes
      person(out, cam, t, W(4, GENERAL(false), "gen"), P.general, { mode: "stand", expr: t > T.cancelled ? "dazed" : "shock", facing: -1, look: -0.3 });
      const k = Math.floor(t * 6) % 2; fx(out, "steam" + k, 300, 220, (p) => fxSteam(p, k), BA(6.35 + (k ? 0.28 : -0.28), 1.9, 1.3), 0.4, 0.3, { soft: true });
      fire(out, t, BA(5.0, 0.9, 1.0), 2.0, 11); for (let k2 = 0; k2 < 3; k2++) fire(out, t, BA(2.3 + k2 * 3.4, 1.4, -7.4), 2.6, k2 + 5);
      break;
    }
    case 11: { // the winner
      fire(out, t, BA(5.2, 0.7, 0.9), 1.4, 11); smoke(out, t, BA(5.0, 1.4, 0.7), 1.4, 3);
      for (let k = 0; k < 3; k++) fire(out, t, BA(-1 + k * 3.4, 1.4, -7.4), 2.6, k + 5);
      bat(out, t, BA(4.0, 1.13, 0.75), { ex: t > T.was ? "grin" : "smug", hang: false, flap: t > T.was ? flapAt(t, 0, 6) : 3 }, 0.42, 0, 0.04 * Math.sin(t * 2));
      break;
    }
  }
  return out;
};
export const _keep = { fxPuff, INK, smooth, lerp, THREE, FPS, OA, CA, TA, LA, BA } as unknown as { p: FxPlace };
