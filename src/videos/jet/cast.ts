// Who stands where in "The Soda Jet". People: white-headed stick cards. Props (TV screens, the jet, prizes, rules, check) are drawn cards.
import * as THREE from "three";
import { Pen, bodyFront, INK, fxBurst, fxContact, fxPuff, Outfit, FrontOpts, Expr } from "../bridge/toon";
import { Place, FxPlace, Stage } from "../bridge/cast";
import { FPS, T, RA, SA, HA, CA, clamp01, smooth, lerp, V3 } from "./story";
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

// ---------------- props ----------------
const rr = (p: Pen, x: number, y: number, w: number, h: number, fill: string, ol = 8) => p.poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], fill, ol);
/** side-view cartoon jump jet facing left on 800 x 320; kid pilot in the bubble (talking when open) */
const fxJet = (p: Pen, kid: boolean, open: boolean) => {
  const g = p.g, body = "#8a9aa6", dark = "#5e6e7a";
  p.poly([[600, 150], [720, 40], [770, 40], [740, 160]], dark, 8);                       // tail fin
  p.poly([[560, 190], [760, 175], [770, 205], [560, 215]], dark, 7);                     // tail plane
  p.poly([[40, 175], [150, 130], [620, 130], [760, 160], [760, 200], [620, 225], [150, 225]], body, 10); // fuselage
  p.poly([[40, 175], [150, 130], [150, 225]], "#d8dde2", 8);                             // nose
  p.ell(300, 205, 70, 34, dark, 8);                                                       // intake
  p.poly([[330, 200], [560, 200], [470, 290], [380, 290]], "#6e7e8a", 9);                // wing
  for (const x of [330, 470]) { p.ell(x, 248, 26, 26, "#3a3a44", 7); }                    // nozzles
  p.ell(225, 130, 80, 48, "#bfe6ff", 9, 180, 360);                                        // canopy
  if (kid) {
    p.ell(225, 110, 34, 32, "#f7f4ee", 6); p.ell(225, 92, 36, 22, "#e2453c", 6, 180, 360);   // head + helmet
    p.ell(212, 108, 5, 7, INK, 0); p.ell(236, 108, 5, 7, INK, 0);
    if (open) p.ell(224, 124, 10, 8, "#7a2a2a", 4); else p.arc(224, 118, 10, 6, 20, 160, 4);
  }
  g.fillStyle = "#c8282e"; g.fillRect(600, 160, 80, 14); g.fillStyle = "#2f4ad8"; g.fillRect(600, 174, 80, 14);
};
const fxTv = (p: Pen, s: "ad" | "worth" | "new" | "kid") => {
  const g = p.g, sky = g.createLinearGradient(0, 0, 0, 300); sky.addColorStop(0, "#5a8aff"); sky.addColorStop(1, "#bfe0ff");
  g.fillStyle = sky; g.fillRect(0, 0, 400, 300);
  g.save(); g.translate(90, 30); g.scale(0.3, 0.3); fxJet(p, true, false); g.restore();
  const big = s === "worth" ? "$30,000,000+" : s === "ad" ? "7,000,000 PTS" : "700,000,000 PTS";
  text(p, s === "worth" ? "WORTH" : "FIGHTER JET", 200, 170, 30, "#ffffff");
  text(p, big, 200, 222, s === "ad" ? 46 : 36, s === "worth" ? "#9fe07a" : "#ffd23a");
  if (s === "kid") { g.save(); g.translate(200, 150); g.rotate(-0.25); rr(p, -170, -40, 340, 80, "#c8282e", 8); text(p, "JUST KIDDING", 0, 3, 46, "#ffffff"); g.restore(); }
  g.fillStyle = "rgba(255,255,255,0.08)"; for (let y = 0; y < 300; y += 6) g.fillRect(0, y, 400, 2); // scanlines
};
const tag = (p: Pen, s: string, x: number, y: number) => { rr(p, x - 110, y - 34, 220, 68, "#ffd23a", 7); text(p, s, x, y + 2, 40); };
const fxShirt = (p: Pen) => {
  p.poly([[110, 70], [160, 50], [240, 50], [290, 70], [350, 130], [305, 165], [280, 140], [280, 300], [120, 300], [120, 140], [95, 165], [50, 130]], "#2f4ad8", 9);
  p.ell(200, 150, 44, 44, "#ffffff", 7); p.ell(200, 150, 44, 22, "#c8282e", 0, 180, 360); p.ell(200, 150, 44, 44, null, 7);
  tag(p, "75 PTS", 200, 345);
};
const fxJacket = (p: Pen) => {
  p.poly([[110, 60], [170, 45], [230, 45], [290, 60], [350, 280], [300, 290], [280, 170], [280, 300], [120, 300], [120, 170], [100, 290], [50, 280]], "#3a2a22", 9);
  p.line([[200, 60], [200, 300]], "#c9a24a", 6); p.poly([[170, 45], [200, 110], [230, 45]], "#5a3e30", 6);
  tag(p, "1,450 PTS", 200, 345);
};
const fxCan = (p: Pen) => { rr(p, 20, 20, 60, 140, "#2f4ad8", 7); p.ell(50, 80, 24, 24, "#ffffff", 5); p.ell(50, 80, 24, 12, "#c8282e", 0, 180, 360); rr(p, 24, 14, 52, 10, "#c9cdd6", 5); };
const fxRules = (p: Pen, hl: number) => {
  rr(p, 20, 20, 460, 640, "#f8f4e6", 10); text(p, "OFFICIAL RULES", 250, 80, 44, "#c8282e");
  const g = p.g; g.fillStyle = "#8a8a9a";
  for (let i = 0; i < 14; i++) { const y = 130 + i * 32; if (i === 9) continue; g.fillRect(50, y, 400 - (i * 37) % 120, 9); }
  const y = 130 + 9 * 32 - 10;
  if (hl > 0) { g.fillStyle = `rgba(255,230,60,${Math.min(1, hl)})`; g.fillRect(36, y - 30, 428, 96); }
  text(p, "SHORT ON POINTS?", 250, y, hl > 0 ? 34 : 16, hl > 0 ? "#1d1a22" : "#6a6a7a");
  text(p, "BUY THEM: 10¢ EACH", 250, y + 40, hl > 0 ? 34 : 16, hl > 0 ? "#c8282e" : "#6a6a7a");
};
const fxMag = (p: Pen) => { const g = p.g; p.line([[190, 190], [280, 280]], "#6a4a2a", 22); g.fillStyle = "rgba(200,230,255,0.35)"; g.beginPath(); g.arc(120, 120, 90, 0, 7); g.fill(); g.strokeStyle = INK; g.lineWidth = 22; g.stroke(); g.strokeStyle = "#c9a24a"; g.lineWidth = 12; g.stroke(); };
const fxMoney = (p: Pen) => { for (let i = 0; i < 6; i++) { rr(p, 30 + (i % 2) * 8, 200 - i * 30, 240, 40, "#5aa85a", 6); text(p, "$", 150 + (i % 2) * 8, 220 - i * 30, 28, "#2a5a2a"); } };
const fxBag = (p: Pen) => { p.ell(150, 190, 100, 90, "#c9a86a", 9); p.poly([[115, 95], [185, 95], [170, 120], [130, 120]], "#c9a86a", 7); text(p, "$", 150, 200, 90, "#2a6a2a"); };
const fxCereal = (p: Pen) => {
  rr(p, 30, 20, 340, 500, "#f2b81a", 10); text(p, "CRUNCHY", 200, 80, 54, "#c8282e"); text(p, "O's", 200, 140, 64, "#c8282e");
  rr(p, 80, 190, 240, 160, "#bfe0ff", 6); p.poly([[100, 350], [100, 260], [150, 290], [150, 260], [200, 290], [200, 230], [230, 230], [230, 290], [300, 290], [300, 350]], "#8a8a96", 6);
  p.g.save(); p.g.translate(200, 430); p.g.rotate(-0.08); p.ell(0, 0, 150, 62, "#c8282e", 8); text(p, "BUY OUR", 0, -18, 34, "#ffffff"); text(p, "FACTORY! 25¢", 0, 22, 34, "#ffd23a"); p.g.restore();
};
const fxEnvelope = (p: Pen) => { rr(p, 20, 40, 360, 220, "#f4ecd2", 9); p.line([[20, 40], [200, 170], [380, 40]], "#c9b890", 7); text(p, "SODA CO.", 200, 220, 34, "#1d1a22"); };
const fxCheck = (p: Pen) => {
  rr(p, 10, 10, 780, 300, "#e8f4e0", 10); const g = p.g; g.strokeStyle = "#9ac89a"; g.lineWidth = 3; for (let y = 40; y < 300; y += 26) { g.beginPath(); g.moveTo(20, y); g.lineTo(780, y); g.stroke(); }
  text(p, "PAY TO: SODA CO.", 280, 90, 44, "#1d1a22"); rr(p, 520, 60, 240, 70, "#ffffff", 6); text(p, "$700,008.50", 640, 96, 40, "#2a6a2a");
  text(p, "FOR: 1 FIGHTER JET", 280, 200, 44, "#c8282e"); p.line([[480, 260], [760, 260]], INK, 5);
};
const fxGavel = (p: Pen) => { p.line([[150, 150], [270, 270]], "#7a4a2a", 20); p.g.save(); p.g.translate(110, 110); p.g.rotate(Math.PI / 4); rr(p, -90, -45, 180, 90, "#5a3420", 9); p.g.restore(); };
const fxBubble = (p: Pen) => { p.ell(250, 110, 230, 95, "#ffffff", 8); p.poly([[90, 170], [60, 250], [150, 185]], "#ffffff", 0); p.line([[90, 178], [60, 250], [140, 190]], INK, 7); text(p, "SURE BEATS", 250, 85, 52); text(p, "THE BUS!", 250, 145, 52, "#e2453c"); };
const fxHa = (p: Pen) => text(p, "HA!", 150, 100, 110, "#ffd23a");

const HERO: Outfit = { ...base, jacket: "#2fa8a0", pants: "#3a4a8a", hat: "cap", cap: "#e2453c" };
const FRIEND = (v: number): Outfit => ({ ...base, jacket: ["#8a3ab8", "#e8873a", "#3a8a4a"][v % 3], pants: "#2a2a3a", hat: "hair", hair: ["#1d1a22", "#c9922a", "#6a3a1a"][v % 3] });
const SUIT = (v: number): Outfit => ({ ...base, jacket: ["#2a2a3a", "#3a3a5a", "#4a3a2a", "#2a3a3a", "#5a2a2a"][v % 5], pants: "#1d1a22", buttons: "#c9a24a", hat: "hair", hair: ["#6a6a72", "#1d1a22", "#c9a24a", "#e8e8ec", "#5a3a1a"][v % 5], moustache: v % 2 ? "#4a3020" : undefined });
const BOSS: Outfit = { ...SUIT(0), jacket: "#c8282e", build: "stout", moustache: "#e8e8ec", hair: "#e8e8ec" };
const JUDGE: Outfit = { ...base, jacket: "#1d1a22", pants: "#1d1a22", hat: "hair", hair: "#5a3a1a", dress: "#1d1a22" };
const STUDENT = (v: number): Outfit => ({ ...base, jacket: ["#e2453c", "#f2b81a", "#2f4ad8", "#8a3ab8"][v % 4], pants: "#3a4a8a", hat: v % 2 ? "cap" : "hair", cap: "#1d1a22", hair: "#6a3a1a", build: "kid" });
const hero = W(1, HERO, "hero"), f1 = W(2, FRIEND(0), "fr1"), f2 = W(3, FRIEND(1), "fr2");
const can = (out: Stage, at: V3, rot = 0, s = 1) => fx(out, "can", 100, 180, fxCan, at, 0.11 * s, 0.2 * s, { rot });
const tv = (out: Stage, s: "ad" | "worth" | "new" | "kid") => fx(out, "tv" + s, 400, 300, (p) => fxTv(p, s), RA(1.3, 1.06, -2.44), 1.0, 0.75, { fixed: true } as Partial<FxPlace>);
const has = (out: Stage, t: number, t0: number, at: V3, k: number) => { if (t > t0 && t < t0 + 1.6) { const u = pop(t, t0); fx(out, "ha", 300, 200, fxHa, [at[0], at[1] + 0.25 * clamp01((t - t0) * 2), at[2]], 0.6 * u, 0.4 * u, { rot: 0.2 * Math.sin(t * 9 + k) }); } };

export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  switch (id) {
    case 1: { // the ad on TV; he jumps up
      tv(out, "ad");
      const up = t > 2.5;
      person(out, cam, t, hero, up ? RA(-0.5, 0, -1.2) : RA(-0.7, 0.22, -1.75), { mode: up ? "stand" : "sit", expr: t < 1.2 ? "neutral" : t < T.tried ? "shock" : "grin", facing: up ? -1 : 1, look: up ? -0.4 : 0.6, wave: up ? (t < T.tried ? 0.95 : 0.7 + 0.2 * Math.sin(t * 8)) : undefined });
      if (!up) can(out, RA(-0.35, 0.75, -1.6), 0.2); else can(out, RA(-0.7, lerp(0.8, 0.0, smooth((t - 2.5) / 0.4)), -1.4), (t - 2.5) * 6);
      person(out, cam, t, f1, RA(-1.45, 0.22, -1.85), { mode: "sit", expr: t > 2.5 ? "nervous" : "neutral", facing: 1, look: 0.4 });
      break;
    }
    case 2: { // the commercial: prizes, the jet lands at school
      fx(out, "shirt", 400, 400, fxShirt, SA(-1.5, 1.45, 0), 0.9, 0.9, { rot: 0.05 * Math.sin(t * 3) });
      fx(out, "jacket", 400, 400, fxJacket, SA(1.5, 1.45, 0), 0.9, 0.9, { rot: 0.05 * Math.sin(t * 3 + 1) });
      if (t > T.shirt - 0.1 && t < T.shirt + 0.6) burst(out, "bs", t, T.shirt, SA(-1.5, 1.45, -0.3), 1.6);
      if (t > T.jacket - 0.1 && t < T.jacket + 0.6) burst(out, "bj", t, T.jacket, SA(1.5, 1.45, -0.3), 1.6);
      const u = smooth((t - T.lands) / (T.landed - T.lands)), jy = lerp(10, 1.45, u), talking = talk(t, T.beats, T.price - 0.1, "grin", "grin") === "grin" && t > T.beats && t < T.price && Math.floor(t * 9) % 2 === 0;
      if (t > T.lands - 0.5) {
        fx(out, "jet" + talking, 800, 320, (p) => fxJet(p, true, talking), SA(3.5, jy + 0.05 * Math.sin(t * 7), -6), 7.0, 2.8, { rot: 0.04 * Math.sin(t * 2) * (1 - u) });
        if (u < 1) for (let k = 0; k < 4; k++) { const ph = ((t * 3 + k / 4) % 1); fx(out, "pf" + Math.round(ph * 8), 300, 300, (p) => fxPuff(p, Math.round(ph * 8) / 8), SA(2.3 + k * 0.8, Math.max(0.4, jy - 1.4 - ph * 1.5), -5.6), 1.6 + ph * 1.6, 1.6 + ph * 1.6, { soft: true }); }
        if (t > T.beats - 0.1 && t < T.price) { const b = pop(t, T.beats - 0.1); fx(out, "bubble", 500, 260, fxBubble, SA(2.2, 2.55, -5.9), 1.25 * b, 0.65 * b); }
        burst(out, "land", t, T.landed, SA(3.5, 0.6, -5.5), 5, "#f4ecd2", 0.6);
      }
      for (let i = 0; i < 4; i++) person(out, cam, t, W(10 + i, STUDENT(i), "st" + i), SA(-3.2 + i * 0.7, 0, -4.4 - (i % 2) * 0.5), { mode: "stand", expr: t > T.lands + 0.6 ? (i % 2 ? "shock" : "grin") : "neutral", facing: 1, look: 0.6, wave: t > T.landed ? 0.8 + 0.15 * Math.sin(t * 8 + i) : undefined });
      break;
    }
    case 3: { // friends laugh; the can tower
      person(out, cam, t, hero, RA(0.3, 0, -1.0), { mode: "stand", expr: t > T.laughed ? "nervous" : "grin", facing: -1, look: -0.5 });
      person(out, cam, t, f1, RA(-1.3, 0.22, -1.8), { mode: "sit", expr: t > T.friends ? "laugh" : "smile", facing: 1, look: 0.5, wave: t > T.laughed ? 0.6 + 0.3 * Math.sin(t * 12) : undefined });
      person(out, cam, t, f2, RA(-0.45, 0.22, -1.8), { mode: "sit", expr: t > T.friends + 0.3 ? "laugh" : "smile", facing: 1, look: 0.5 });
      has(out, t, T.laughed, RA(-1.3, 1.55, -1.7), 1); has(out, t, T.laughed + 0.5, RA(-0.75, 1.75, -1.7), 2);
      const n = Math.floor(lerp(4, 60, smooth((t - T.nobody) / 1.8)));
      for (let k = 0; k < n; k++) can(out, RA(-2.25 + (k % 5) * 0.12, 0.1 + Math.floor(k / 5) * 0.2, -2.0 + (k % 2) * 0.02), 0, 1);
      break;
    }
    case 4: { // the fine print
      const hl = clamp01((t - T.buyp) / 0.3);
      person(out, cam, t, hero, RA(0.3, 0, -1.0), { mode: "stand", expr: t > T.ten ? "grin" : t > T.buyp ? "shock" : "neutral", facing: -1, look: -0.3 });
      fx(out, "rules" + Math.round(hl * 4), 500, 680, (p) => fxRules(p, hl), RA(0.05, 1.2, -0.62), 0.5, 0.68);
      const mx = t < T.buyp ? lerp(-0.1, 0.12, (Math.sin(t * 2) + 1) / 2) : lerp(0.08, 0.3, smooth((t - T.buyp) / 0.3)), my = t < T.buyp ? lerp(1.45, 1.1, smooth((t - 21) / 3)) : lerp(1.16, 0.92, smooth((t - T.buyp) / 0.3));
      fx(out, "mag", 300, 300, fxMag, RA(mx, my, -0.55), 0.3, 0.3);
      if (t > T.ten) burst(out, "idea", t, T.ten, RA(0.05, 1.2, -0.78), 1.0, "#ffd23a");
      break;
    }
    case 5: { // the math
      person(out, cam, t, hero, RA(0.3, 0, -1.0), { mode: "stand", expr: t > T.worth ? "shock" : "grin", facing: 1, look: 0.5, wave: t > T.dollars && t < T.worth ? 0.8 : undefined });
      tv(out, t > 29.6 ? "worth" : "ad");
      if (t > T.dollars - 0.2 && t < 29.8) fx(out, "money", 300, 260, fxMoney, RA(0.62, 1.15, -0.9), 0.34 * pop(t, T.dollars - 0.2), 0.3 * pop(t, T.dollars - 0.2));
      break;
    }
    case 6: { // the cereal box comparison
      person(out, cam, t, f2, RA(-0.6, 0, -1.05), { mode: "stand", expr: t > T.factory ? "shock" : "grin", facing: 1, look: 0.4 });
      fx(out, "cereal", 400, 540, fxCereal, RA(-0.35, 1.15, -0.72), 0.46, 0.62, { rot: 0.04 * Math.sin(t * 3) });
      if (t > T.factory) { const u = pop(t, T.factory); fx(out, "coin", 200, 200, (p) => { p.ell(100, 100, 85, 85, "#f2c23a", 10); text(p, "25¢", 100, 106, 64, "#c9922a"); }, RA(-0.05, 0.95, -0.6), 0.14 * u, 0.14 * u, { rot: t * 4 }); }
      break;
    }
    case 7: { // five investors
      person(out, cam, t, hero, RA(0.3, 0, -0.4), { mode: "stand", expr: "grin", facing: 0, wave: 0.85 });
      for (let i = 0; i < 5; i++) { const x = -1.7 + i * 0.6, s = pop(t, 36.3 + i * 0.12); if (s <= 0) continue; person(out, cam, t, W(20 + i, SUIT(i), "inv" + i), RA(x, 0, -1.35 - (i % 2) * 0.2), { mode: "stand", expr: i % 2 ? "grin" : "smile_closed", facing: 0 }); fx(out, "bag", 300, 300, fxBag, RA(x + 0.22, 0.75, -1.2 - (i % 2) * 0.2), 0.5, 0.5); }
      break;
    }
    case 8: { // the check arrives; the boss laughs
      const laugh = t > T.said;
      person(out, cam, t, W(30, BOSS, "boss"), HA(0, 0, -2.85), { mode: "stand", expr: t > T.joke ? "laugh" : laugh ? "grin" : t > T.check ? "shock" : "neutral", facing: 0, wave: laugh ? 0.7 + 0.25 * Math.sin(t * 12) : undefined });
      for (let i = 0; i < 2; i++) person(out, cam, t, W(31 + i, SUIT(i + 1), "ex" + i), HA(i ? 1.05 : -1.05, 0, -1.4), { mode: "stand", expr: t > T.joke ? "laugh" : t > T.check ? "shock" : "neutral", facing: i ? -1 : 1, look: i ? -0.5 : 0.5 });
      if (t < 38.7) { const u = smooth((t - 37.65) / 1.0); fx(out, "env", 400, 300, fxEnvelope, HA(lerp(0.6, 0, u), lerp(1.8, 0.95, u), lerp(1.5, -0.6, u)), 0.45, 0.34, { rot: (1 - u) * 3 }); }
      else fx(out, "check", 800, 320, fxCheck, HA(0, 1.0, -0.6), 0.9 * Math.min(1, pop(t, 38.7)), 0.36 * Math.min(1, pop(t, 38.7)));
      has(out, t, T.joke, HA(-0.35, 2.15, -2.7), 1); has(out, t, T.joke + 0.4, HA(0.45, 2.0, -2.7), 2);
      break;
    }
    case 9: { // the court
      const bang = t > T.agreed && t < T.agreed + 0.25;
      person(out, cam, t, W(40, JUDGE, "judge"), CA(0, 0.5, -3.3), { mode: "stand", expr: t > T.agreed ? "stern" : "neutral", wave: t > T.agreed - 0.4 && t < T.agreed + 0.6 ? 0.9 : undefined });
      fx(out, "gavel", 300, 300, fxGavel, CA(0.5, bang ? 1.7 : 2.1, -2.4), 0.6, 0.6, { rot: bang ? 0.4 : -0.3 });
      burst(out, "bang", t, T.agreed, CA(0.4, 1.6, -2.3), 1.2, "#fff3b0", 0.5);
      person(out, cam, t, hero, CA(-0.9, 0, 0.1), { mode: "stand", expr: t > T.noone ? "pained" : t > T.agreed ? "shock" : "stern", facing: 1, look: 0.5, wave: t < T.agreed ? 0.8 : undefined });
      person(out, cam, t, W(41, SUIT(3), "law"), CA(1.1, 0, 0.1), { mode: "stand", expr: t > T.agreed ? "grin" : "neutral", facing: -1, look: -0.4 });
      break;
    }
    case 10: { // the new commercial: 700 million points... just kidding
      tv(out, t > T.kidding ? "kid" : t > T.sevenH ? "new" : "ad");
      if (t > T.kidding && t < T.kidding + 0.7) burst(out, "kid", t, T.kidding, RA(1.3, 1.06, -2.38), 1.4, "#ff6a5a", 0.6);
      person(out, cam, t, hero, RA(0.1, 0.22, -1.75), { mode: "sit", expr: t > T.kidding + 0.3 ? "dazed" : t > T.sevenH ? "shock" : "neutral", facing: 1, look: 0.6 });
      if (t < T.sevenH + 0.3) can(out, RA(0.4, 0.8, -1.55), 0.2); else can(out, RA(0.45, lerp(0.8, 0.05, smooth((t - T.sevenH - 0.3) / 0.4)), -1.5), (t - T.sevenH) * 5);
      break;
    }
  }
  return out;
};
export const _keep = { clamp01, talk, fxPuff, fxBurst, gag, INK, smooth, lerp, THREE, FPS, WORDS, SA, HA, CA } as unknown as { p: FxPlace };
