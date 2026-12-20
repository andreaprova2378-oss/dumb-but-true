// Who stands where in each act of the Emu War short. People are the white-headed stick cards; emus are drawn cards
// (running cycle, moods: smug / shock / happy, optional army helmet) so the flock can be large and cheap.
import * as THREE from "three";
import { Pen, bodyFront, INK, fxBurst, fxContact, Outfit, FrontOpts, Expr } from "../bridge/toon";
import { Place, FxPlace, Stage } from "../bridge/cast";
import { FPS, T, FA, DA, RO, clamp01, smooth, lerp, V3 } from "./story";
import WORDS from "./words.json";

export type CamInfo = { pos: THREE.Vector3; right: THREE.Vector3; sun: THREE.Vector3; truckX: number };

// ---------------- outfits ----------------
const HEAD = "#f7f4ee", PURPLE = "#9b5ad6";
const base = { boots: INK, skin: HEAD, build: "stick" as const };
const KHAKI = "#8a7a4a";
const MAJOR = (skin = HEAD): Outfit => ({ ...base, jacket: KHAKI, pants: "#6b5a3a", hat: "cap", cap: "#5a4a2a", moustache: "#5a3a20", buttons: "#e8c45a", belt: "#5a3620", build: "stout", skin });
const SOLDIER = (v: number): Outfit => ({ ...base, jacket: KHAKI, pants: "#6b5a3a", hat: "cap", cap: "#5a4a2a", belt: "#5a3620", buttons: "#c9b98a", moustache: v ? undefined : "#3a2a20" });
const FARMER = (v: number): Outfit => ({ ...base, jacket: ["#3f6fb5", "#c25a3a", "#5d7a3a"][v % 3], pants: "#4a4f5a", hat: "cap", cap: ["#d9b65a", "#8a5a2a", "#c9a46a"][v % 3], moustache: v % 2 ? "#6b4226" : undefined });

// ---------------- people ----------------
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

// ---------------- emus ----------------
type Mood = "smug" | "shock" | "happy";
/** an emu on a 300 x 420 canvas, facing right (dir 1) or left (-1); run phase 0..3 (or -1 standing) */
const fxEmu = (p: Pen, phase: number, mood: Mood, dir: number, helmet: boolean) => {
  const g = p.g;
  g.save(); if (dir < 0) { g.translate(300, 0); g.scale(-1, 1); }
  const legA = phase < 0 ? 0 : [0.5, 0.15, -0.45, 0.15][phase], legB = phase < 0 ? 0 : -legA;
  for (const [a, col] of [[legB, "#4a3a30"], [legA, "#5a4636"]] as const) {
    const hx = 130, hy = 250, kx = hx + Math.sin(a) * 50, ky = hy + 70, fx = kx - Math.sin(a + 0.6) * 30, fy = 395;
    p.line([[hx, hy], [kx, ky], [fx, fy]], col, 14); p.line([[fx, fy], [fx + 26, fy]], col, 10);
  }
  // body: shaggy feather ball
  const pts: [number, number][] = [];
  for (let k = 0; k < 40; k++) { const a = (k / 40) * Math.PI * 2, r = (k % 2 ? 1 : 0.9); pts.push([130 + 105 * r * Math.cos(a), 200 + 72 * r * Math.sin(a)]); }
  p.poly(pts, "#5a4636", 9);
  g.strokeStyle = "#7a6450"; g.lineWidth = 6; for (let k = 0; k < 6; k++) { g.beginPath(); g.moveTo(70 + k * 25, 170); g.quadraticCurveTo(80 + k * 25, 205, 65 + k * 25, 240); g.stroke(); }
  // neck + head
  p.line([[200, 170], [225, 110], [222, 70]], "#7a8fa8", 26);
  p.ell(230, 62, 34, 30, "#8a9fb8", 9);
  p.poly([[258, 60], [298, 70], [258, 80]], "#3a3030", 6);
  if (helmet) { p.poly([[196, 48], [204, 22], [232, 12], [258, 22], [266, 48]], "#5a6a3a", 8); }
  // eye: smug half-lid, shock wide, happy arc
  if (mood === "shock") { p.ell(236, 58, 15, 17, "#ffffff", 5); p.ell(239, 58, 6, 7, INK, 0); }
  else if (mood === "happy") { g.strokeStyle = INK; g.lineWidth = 6; g.beginPath(); g.arc(236, 62, 10, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); }
  else { p.ell(236, 60, 13, 13, "#ffffff", 5); p.ell(240, 63, 6, 6, INK, 0); p.poly([[220, 50], [252, 52], [252, 60], [220, 60]], "#8a9fb8", 4); g.strokeStyle = INK; g.lineWidth = 5; g.beginPath(); g.moveTo(220, 46); g.lineTo(252, 40); g.stroke(); }
  g.restore();
};
const EMU_W = 1.15, EMU_H = 1.6;
const emu = (out: Stage, at: V3, t: number, o: { run?: number; mood?: Mood; dir?: number; helmet?: boolean; s?: number } = {}) => {
  const phase = o.run === undefined ? -1 : Math.floor(t * o.run * 4 + (at[0] * 3.1 + at[2] * 1.7)) & 3, mood = o.mood ?? "smug", dir = o.dir ?? 1, s = o.s ?? 1;
  const hop = phase < 0 ? 0 : 0.05 * Math.abs(Math.sin(t * o.run! * 6 + at[0]));
  out.fx.push({ key: `emu|${phase}|${mood}|${dir}|${!!o.helmet}`, cw: 300, ch: 420, draw: (p) => fxEmu(p, phase, mood, dir, !!o.helmet), x: at[0], y: at[1] + EMU_H * s / 2 + hop, z: at[2], w: EMU_W * s, h: EMU_H * s });
  out.fx.push({ key: "blob|contact|#6f6c86", cw: 128, ch: 128, draw: (p) => fxContact(p, "#6f6c86"), x: at[0], y: at[1] + 0.02, z: at[2], w: 0.8 * s, h: 0.5 * s, flat: true });
};
/** a flock scattered around a centre; flee > 0 pushes each bird outwards from the centre */
const flock = (out: Stage, t: number, c: V3, n: number, r: number, seed: number, o: { flee?: number; run?: number; mood?: Mood; drift?: V3 } = {}) => {
  for (let k = 0; k < n; k++) {
    const a = hh(k, seed) * Math.PI * 2, d = r * Math.sqrt(hh(k, seed + 1)), fl = (o.flee ?? 0) * (1 + hh(k, seed + 2));
    const dr = o.drift ?? [0, 0, 0];
    const x = c[0] + (d + fl) * Math.cos(a) + dr[0], z = c[2] + (d + fl) * Math.sin(a) + dr[2];
    emu(out, [x, c[1], z], t, { run: o.run, mood: o.mood ?? (k % 3 ? "smug" : "happy"), dir: Math.cos(a) * (o.flee ? 1 : -1) >= 0 ? 1 : -1 });
  }
};

// ---------------- effect drawings ----------------
const text = (p: Pen, s: string, x: number, y: number, size: number, col = INK) => {
  const g = p.g; g.font = `900 ${size}px "DejaVu Sans", Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle";
  g.lineWidth = size * 0.14; g.strokeStyle = INK; g.lineJoin = "round"; if (col !== INK) g.strokeText(s, x, y); g.fillStyle = col; g.fillText(s, x, y);
};
const fxBang = (p: Pen, s: string, col: string, size = 240) => {
  const cw = p.g.canvas.width, ch = p.g.canvas.height;
  p.g.font = `900 ${size}px "DejaVu Sans", Arial, sans-serif`;
  text(p, s, cw / 2, ch / 2, Math.min(size, (size * 0.9 * cw) / Math.max(1, p.g.measureText(s).width)), col);
};
/** Lewis gun on a bipod, muzzle to the right, on 600 x 260 */
const fxGun = (p: Pen) => {
  p.poly([[60, 110], [470, 110], [470, 150], [60, 150]], "#3a3f48", 10);
  p.poly([[470, 120], [560, 120], [560, 140], [470, 140]], "#22252e", 8);
  p.ell(250, 90, 80, 22, "#22252e", 8);
  p.poly([[20, 120], [70, 110], [80, 170], [30, 190]], "#7a4a2a", 8);
  p.line([[400, 150], [370, 240]], "#22252e", 10); p.line([[400, 150], [440, 240]], "#22252e", 10);
};
const fxFlash = (p: Pen) => { const pts: [number, number][] = []; for (let k = 0; k < 12; k++) { const a = (k / 12) * Math.PI * 2, r = k % 2 ? 40 : 110; pts.push([128 + r * Math.cos(a), 128 + r * Math.sin(a)]); } p.poly(pts, "#ffd23a", 6); p.ell(128, 128, 30, 30, "#ffffff", 0); };
const fxCrate = (p: Pen, label: string) => { p.poly([[20, 40], [480, 40], [480, 300], [20, 300]], "#a8703c", 12); const g = p.g; g.strokeStyle = "#7a4a2a"; g.lineWidth = 10; for (let y = 105; y < 300; y += 65) { g.beginPath(); g.moveTo(20, y); g.lineTo(480, y); g.stroke(); } text(p, label, 250, 175, 90, "#ffd23a"); };
const fxMarbles = (p: Pen, u: number) => { const cols = ["#e2453c", "#2e6fbe", "#3f9a57", "#efb72f", "#7b5ac9", "#ffffff"]; for (let k = 0; k < 14; k++) { const a = hh(k, 4) * 6.28, d = 30 + 200 * u * hh(k, 5); p.ell(250 + d * Math.cos(a), 250 + d * Math.sin(a), 18, 18, cols[k % 6], 4); } };
const fxSmoke = (p: Pen) => { for (const [x, y, r] of [[120, 280, 80], [200, 190, 100], [290, 120, 90]] as const) p.ell(x, y, r, r * 0.85, "#cfd3da", 10); };
const fxDust = (p: Pen) => { for (const [x, y, r] of [[100, 300, 90], [220, 250, 120], [360, 300, 100]] as const) p.ell(x, y, r, r * 0.6, "#e0a070", 0); };
const fxFeathers = (p: Pen, u: number) => { for (let k = 0; k < 8; k++) { const a = hh(k, 7) * 6.28, d = 40 + 160 * u; p.g.save(); p.g.translate(200 + d * Math.cos(a), 200 + d * Math.sin(a) + 60 * u); p.g.rotate(a + u * 3); p.ell(0, 0, 26, 9, "#5a4636", 4); p.g.restore(); } };
const fxClip = (p: Pen) => { p.poly([[40, 30], [360, 30], [360, 470], [40, 470]], "#c9955a", 12); p.poly([[70, 80], [330, 80], [330, 440], [70, 440]], "#fbf8ef", 8); text(p, "9,860", 200, 190, 80, "#d42f2f"); text(p, "bullets", 200, 260, 44); text(p, "986", 200, 340, 70, "#2e6fbe"); text(p, "emus", 200, 400, 44); };
const fxTitle = (p: Pen, s: string, col: string) => fxBang(p, s, col, 150);

const fx = (out: Stage, key: string, cw: number, ch: number, draw: (p: Pen) => void, at: V3, w: number, h: number, extra: Partial<FxPlace> = {}) =>
  out.fx.push({ key, cw, ch, draw, x: at[0], y: at[1], z: at[2], w, h, ...extra });
const pop = (t: number, t0: number) => { const u = (t - t0) * FPS; return u < 0 ? 0 : u < 4 ? (u / 4) * 1.15 : u < 7 ? 1.15 - 0.05 * (u - 4) : 1; };
const burst = (out: Stage, key: string, t: number, t0: number, at: V3, size: number, col = "#fff3b0") => {
  if (t < t0 || t > t0 + 0.5) return;
  const k = Math.round((t - t0) * 18);
  fx(out, key + k, 500, 500, (p) => fxBurst(p, k / 9, col), at, size, size);
};
const label = (out: Stage, t: number, t0: number, s: string, at: V3, w = 1.0) => { if (t > t0) fx(out, "lb" + s, 500, 220, (p) => fxTitle(p, s, "#ffd23a"), at, w * pop(t, t0), w * 0.44 * pop(t, t0)); };

// ---------------- the cast per act ----------------
const major = (skin = HEAD) => W(1, MAJOR(skin), "major" + skin), sol = [0, 1].map((v) => W(2 + v, SOLDIER(v), "sol" + v));

export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  switch (id) {
    case 1: { // soldiers + gun vs a stampede; the birds win
      const won = t > T.won;
      person(out, cam, t, sol[0], FA(-0.7, 0, 0.5), won ? { mode: "sit", expr: "dazed", headTilt: 0.2 } : { mode: "stand", expr: "stern", look: 0.8 }, { blob: !won });
      person(out, cam, t, major(), FA(-1.5, 0, -0.4), { mode: "stand", expr: won ? "pained" : "stern", look: 0.6, wave: won ? undefined : 0.3 });
      if (!won) { fx(out, "gun", 600, 260, fxGun, FA(-0.1, 0.55, 0.7), 0.9, 0.39); if (Math.floor(t * 15) % 2 === 0) fx(out, "fl", 256, 256, fxFlash, FA(0.42, 0.6, 0.72), 0.3, 0.3); }
      for (let k = 0; k < 14; k++) { const x = 1.2 + ((k * 1.3 + t * 6) % 14) - 4, z = -1.5 - (k % 4) * 1.4; if (!won || k > 3) emu(out, FA(x + 3, 0, z), t, { run: 1.2, mood: k % 3 ? "smug" : "happy", dir: -1 }); }
      if (won) { emu(out, FA(0.35, 0, 0.3), t, { mood: "smug" }); emu(out, FA(1.2, 0, -0.3), t, { mood: "happy", dir: -1 }); label(out, t, T.won, "BIRDS: 1  ARMY: 0", FA(0.3, 2.25, 0.2), 1.5); }
      break;
    }
    case 2: { // farmers' wheat, then 20,000 emus eat it
      for (let i = 0; i < 2; i++) person(out, cam, t, W(10 + i, FARMER(i), "fa" + i), FA(5.4 + i * 1.3, 0, 8 + i * 0.4), { mode: "stand", expr: t > T.eat ? "pained" : t > T.emus ? "shock" : "smile", look: t > T.emus ? -0.6 : 0, wave: t > T.eat ? Math.sin(t * 9 + i) : undefined });
      if (t > T.emus) {
        const u = smooth((t - T.emus) / 2.2);
        flock(out, t, FA(0.5, 0, lerp(-24, -2, u)), 70, 9, 3, { run: u < 1 ? 1 : 0.6, mood: "happy" });
        label(out, t, T.emus + 0.4, "20,000", FA(0, 3.6, -6), 2.4);
      }
      if (t > T.eat) for (let k = 0; k < 4; k++) emu(out, FA(1 + k * 0.9, 0, 4.6 + (k % 2) * 0.5), t, { mood: k % 2 ? "happy" : "smug", dir: k % 2 ? 1 : -1 });
      break;
    }
    case 3: { // the army arrives; the lineup; the boast; the emu's plan
      person(out, cam, t, W(10, FARMER(0), "fa0"), FA(8.2, 0, 6.2), { mode: "stand", expr: t < T.major ? "nervous" : "relief", wave: t < 15.5 ? Math.sin(t * 8) : undefined });
      const conf = t > T.quote;
      person(out, cam, t, major(), FA(11.2, 0, 6.5), { mode: "stand", expr: conf ? talk(t, T.quote, 21.6, "laugh", "grin") : "stern", look: 0.1 }, { roll: conf ? 0.05 : 0 });
      label(out, t, T.major, "1 MAJOR", FA(11.2, 2.5, 6.5), 1.0);
      for (let i = 0; i < 2; i++) person(out, cam, t, sol[i], FA(12.0 + i * 0.7, 0, 6.3), { mode: "stand", expr: "stern", look: -0.3 });
      label(out, t, T.two, "2 SOLDIERS", FA(12.35, 2.35, 6.3), 1.1);
      if (t > T.guns) for (let i = 0; i < 2; i++) fx(out, "gun", 600, 260, fxGun, FA(13.2 + i * 0.1, 0.45 + i * 0.35, 6.6), 0.9 * pop(t, T.guns), 0.39 * pop(t, T.guns));
      label(out, t, T.guns + 0.1, "2 GUNS", FA(13.3, 1.55, 6.6), 0.8);
      if (t > T.bullets) fx(out, "crate", 500, 340, (p) => fxCrate(p, "10,000"), FA(14.1, 0.4, 6.6), 0.9 * pop(t, T.bullets), 0.61 * pop(t, T.bullets));
      if (t > T.plans) emu(out, FA(12.2, 0, 6.9), t, { mood: "smug", dir: -1, s: 0.8 });
      burst(out, "pl", t, T.plans, FA(11.85, 1.6, 7.7), 0.8);
      break;
    }
    case 4: { // the flock splits in every direction; marbles
      const sp = t > T.split ? smooth((t - T.split) / 2.2) : 0;
      flock(out, t, FA(-6, 0, -3), 40, 3.5, 11, { flee: sp * 9, run: sp > 0 ? 1.3 : 0.4, mood: sp > 0 ? "happy" : "smug" });
      const near = smooth((t - 23.6) / 1.8);
      person(out, cam, t, major(), FA(-6.5, 0, lerp(4, 1.0, near)), { mode: near < 1 ? "stroll" : "stand", phase: (t * 1.6) % 1, expr: sp > 0.2 ? "dazed" : "stern", headTilt: sp > 0.2 ? 0.2 * Math.sin(t * 5) : 0 });
      for (let i = 0; i < 2; i++) person(out, cam, t, sol[i], FA(-5.4 + i * 0.8, 0, lerp(4.5, 1.6, near) + i * 0.3), { mode: near < 1 ? "stroll" : "stand", phase: (t * 1.6 + 0.4 * i) % 1, expr: sp > 0.2 ? "dazed" : "stern", headTilt: sp > 0.2 ? -0.2 * Math.sin(t * 6 + i) : 0 });
      if (t > T.marbles) { const u = clamp01((t - T.marbles) / 0.8); fx(out, "mb" + Math.round(u * 10), 500, 500, (p) => fxMarbles(p, Math.round(u * 10) / 10), FA(-6.3, 0.03, 1.6), 1.6, 1.6, { flat: true }); }
      break;
    }
    case 5: { // the ambush at the dam: twelve birds, then the jam
      const hide = DA(-1.2, 0, 0.2);
      person(out, cam, t, major(), DA(-2.0, 0, 0.0), { mode: "stand", expr: t > T.jam ? "pained" : t > T.fire ? "grin" : "whistle", look: 0.8 });
      person(out, cam, t, sol[0], DA(-0.6, 0, 0.3), { mode: "stand", expr: t > T.jam ? "shock" : "stern", look: 0.8 });
      fx(out, "gun", 600, 260, fxGun, [hide[0] + 0.4, 0.55, hide[2] + 0.4], 0.9, 0.39);
      if (t > T.fire && t < T.jam - 0.3 && Math.floor(t * 15) % 2 === 0) fx(out, "fl", 256, 256, fxFlash, [hide[0] + 0.85, 0.6, hide[2] + 0.42], 0.35, 0.35);
      if (t > T.jam) { fx(out, "jam", 500, 220, (p) => fxTitle(p, "JAMMED!", "#ff6a3a"), DA(-0.7, 1.9, 0.4), 1.3 * pop(t, T.jam), 0.57 * pop(t, T.jam)); fx(out, "smk", 400, 400, fxSmoke, [hide[0] + 0.8, 0.9, hide[2] + 0.4], 0.6, 0.6, { soft: true }); }
      const walk = smooth((t - T.walkin) / 2.4), flee = t > T.jam ? smooth((t - T.jam - 0.2) / 1.2) * 8 : 0;
      if (t > 33.2) flock(out, t, DA(lerp(14, 4, walk), 0, -5), 60, 5, 21, { run: flee > 0 ? 1.4 : walk < 1 ? 0.7 : 0, mood: flee > 0 ? "happy" : "smug", flee });
      if (t > T.fire) { const n = Math.min(12, Math.floor((t - T.fire) * 7)); label(out, t, T.fire + 0.2, String(n), DA(2.2, 2.4, -3), 1.0); }
      for (let k = 0; k < 3; k++) { const t0 = T.fire + 0.2 + k * 0.5; if (t > t0 && t < t0 + 0.8) { const u = (t - t0) / 0.8; fx(out, "fe" + Math.round(u * 8), 400, 400, (p) => fxFeathers(p, Math.round(u * 8) / 8), DA(3 + k, 1.0, -4 + k * 0.5), 1.4, 1.4); } }
      break;
    }
    case 6: { // the truck: bumpy, the emus outrun it
      const tx = cam.truckX, ty = 0.06 * Math.abs(Math.sin(t * 9));
      person(out, cam, t, sol[0], [tx - 1.3, 0.85 + ty, ROAD_Z + 0.2], { mode: "stand", expr: "dazed", headTilt: 0.2 * Math.sin(t * 13) }, { blob: false, roll: 0.12 * Math.sin(t * 11) });
      person(out, cam, t, major(), [tx - 2.0, 0.85 + ty, ROAD_Z - 0.3], { mode: "stand", expr: t > T.outrun ? "pained" : "stern", headTilt: 0.15 * Math.sin(t * 9) }, { blob: false, roll: -0.1 * Math.sin(t * 10) });
      fx(out, "gun", 600, 260, fxGun, [tx - 1.0, 1.45 + ty, ROAD_Z + 0.4], 0.9, 0.39, { rot: 0.4 * Math.sin(t * 17) });
      if (Math.floor(t * 15) % 3 === 0) fx(out, "fl", 256, 256, fxFlash, [tx - 0.55, 1.6 + ty + 0.15 * Math.sin(t * 17), ROAD_Z + 0.42], 0.3, 0.3);
      for (let k = 0; k < 9; k++) { const lead = t > T.outrun ? (t - T.outrun) * 2.5 : 0; emu(out, [tx + 1 + k * 1.7 + lead + (k % 2) * 0.6, 0, ROAD_Z + 2.2 + (k % 3) * 0.9], t, { run: 2, mood: k % 2 ? "happy" : "smug" }); }
      fx(out, "dust", 500, 400, fxDust, [tx - 3.4, 0.4, ROAD_Z], 2.6, 1.6, { soft: true });
      break;
    }
    case 7: { // the bullet heap and the count
      person(out, cam, t, major(), FA(-17.3, 0, 3.2), { mode: "stand", expr: t > T.per ? "pained" : "nervous", look: -0.6 });
      if (t > T.count) fx(out, "clip", 400, 500, fxClip, FA(-16.95, 1.05, 3.5), 0.42 * pop(t, T.count), 0.52 * pop(t, T.count));
      if (t > T.per) label(out, t, T.per, "10 PER BIRD", FA(-17.5, 2.15, 3.0), 1.2);
      emu(out, FA(-19.6, 0, 2.4), t, { mood: "smug", dir: 1 });
      break;
    }
    case 8: { // the major salutes an army of emus in helmets
      person(out, cam, t, major(), FA(19.0, 0, 3.6), { mode: "stand", expr: "relief_open", wave: 0.6 });
      for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) emu(out, FA(20 + c * 1.1 + (r % 2) * 0.4, 0, 2.4 - r * 1.2), t, { run: 0.8, mood: "smug", helmet: true, dir: -1 });
      label(out, t, 53.2, "ANY ARMY", FA(21.2, 2.9, 2), 1.6);
      break;
    }
    case 9: { // they're still there
      emu(out, FA(0.05, 0, 0), t, { mood: t > 56.6 ? "happy" : "smug" });
      for (let k = 0; k < 120; k++) { const x = -18 + (k % 20) * 1.9 + hh(k, 3), z = -6 - Math.floor(k / 20) * 2.2 - hh(k, 4); emu(out, FA(x, 0, z), t, { mood: k % 3 ? "smug" : "happy", dir: k % 2 ? 1 : -1 }); }
      break;
    }
  }
  return out;
};
const ROAD_Z = RO(0, 0, 0)[2] - 0.2;
export const _keep = { DA, burst };
