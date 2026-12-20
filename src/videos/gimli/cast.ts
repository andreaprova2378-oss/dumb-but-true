// Who stands where in each shot of the Gimli short, and the flat effect cards (signs, sparks, puffs).
// Characters are the bridge short's lit flat cards (toon.ts bodyFront), drawn once per distinct pose.
import * as THREE from "three";
import { Pen, bodyFront, KID, SKINS, INK, fxBurst, fxPuff, fxContact, Outfit, Expr, FrontOpts } from "../bridge/toon";
import { Place, FxPlace, Stage } from "../bridge/cast";
import { FPS, T, SKY_Y, COCKPIT, PIZZA, TRACK, planeTrack, gliderDrop, smooth, clamp01, V3 } from "./story";

export type CamInfo = { pos: THREE.Vector3; right: THREE.Vector3; sun: THREE.Vector3 };

// ---------------- outfits ----------------
const NAVY = "#24345e";
const CAPTAIN: Outfit = { jacket: NAVY, pants: NAVY, boots: INK, hat: "cap", cap: NAVY, buttons: "#e8c45a", moustache: "#9a9a9a", skin: SKINS[0] };
const FO: Outfit = { jacket: NAVY, pants: NAVY, boots: INK, hat: "cap", cap: NAVY, buttons: "#e8c45a", skin: SKINS[2] };
const MECH: Outfit = { jacket: "#e2852f", pants: "#3b4a6b", boots: "#5a3b2a", hat: "cap", cap: "#e2453c", skin: SKINS[1] };
const MECH2: Outfit = { jacket: "#3c8f5a", pants: "#3b4a6b", boots: "#5a3b2a", hat: "hair", hair: "#3a2a20", skin: SKINS[3] };
const BOSS: Outfit = { jacket: "#4a4a52", pants: "#33333a", boots: INK, hat: "hair", hair: "#c9c9c9", moustache: "#c9c9c9", build: "stout", skin: SKINS[0] };
const COOK: Outfit = { jacket: "#f4f1ea", pants: "#c0353a", boots: INK, hat: "cap", cap: "#c0353a", skin: SKINS[2] };
const COATS = ["#3f6fb5", "#c25a7a", "#5d7a3a", "#d9a441", "#2f5f6a", "#7b5ac9", "#e2853f", "#8c3b4a"];
const HAIRS = ["#3a2a20", "#c99a4a", "#1f1a18", "#8a4a2a", "#5a3b2a"];
const civ = (v: number): Outfit => ({ jacket: COATS[v % 8], pants: ["#3b3f52", "#5a6a8a", "#3b5b9a"][v % 3], boots: "#4a3426", hat: "hair", hair: HAIRS[v % 5], skin: SKINS[v % 4], ...(v % 3 === 1 ? { dress: ["#d9a441", "#c25a7a", "#5a8fc2"][v % 3] } : {}) });
const kid = (v: number): Outfit => ({ ...KID, jacket: COATS[(v + 3) % 8], cap: ["#e2453c", "#2e6fbe", "#efb72f"][v % 3], skin: SKINS[(v + 1) % 4] });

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
/** blinks every 0.5-2.3 s, 4-frame half/shut/shut/half */
const LID = [0.5, 1, 1, 0.5];
const lidAt = (t: number, i: number) => {
  const f = Math.round(t * FPS);
  let s = Math.round(-60 * hh(i, 9));
  for (let n = 0; s <= f && n < 400; n++) { const k = f - s; if (k >= 0 && k < 4) return LID[k]; s += Math.round(15 + 54 * hh(i * 31 + n, 13)); }
  return 0;
};
type Who = { i: number; o: Outfit; name: string };
const person = (out: Stage, cam: CamInfo, t: number, who: Who, x: number, y: number, z: number, fo: FrontOpts, opts: { blob?: boolean; scale?: number } = {}) => {
  const scale = opts.scale ?? 1;
  const d = cam.pos.distanceTo(new THREE.Vector3(x, y + 1.2, z)) / scale;
  const [w, h, k] = tier(d);
  const f2: FrontOpts = { blink: lidAt(t, who.i), ...fo, light: light2D(cam), seed: (who.i % 7) + 1 };
  out.places.push({ key: `F|${who.name}|${fkey(f2)}`, x, y, z, scale, draw: (p) => bodyFront(p, who.o, f2), size: [w, h, k] } as Place);
  if (opts.blob !== false) out.fx.push({ key: "blob|contact|#6f6c86", cw: 128, ch: 128, draw: (p) => fxContact(p, "#6f6c86"), x, y: y + 0.02, z, w: 0.6 * scale, h: 0.45 * scale, flat: true });
};

// ---------------- effect drawings ----------------
const card = (p: Pen, w: number, h: number, fill: string, r = 30) => {
  const g = p.g; g.beginPath(); g.roundRect(14, 14, w - 28, h - 28, r); g.fillStyle = fill; g.fill(); g.lineWidth = 14; g.strokeStyle = INK; g.stroke();
};
const text = (p: Pen, s: string, x: number, y: number, size: number, col = INK) => {
  const g = p.g; g.font = `900 ${size}px "DejaVu Sans", Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle";
  g.lineWidth = size * 0.12; g.strokeStyle = INK; g.lineJoin = "round"; if (col !== INK) g.strokeText(s, x, y); g.fillStyle = col; g.fillText(s, x, y);
};
/** clipboard with the sum; done = big tick */
const fxClipboard = (p: Pen, done: boolean) => {
  const g = p.g;
  g.beginPath(); g.roundRect(30, 40, 540, 700, 30); g.fillStyle = "#a8673f"; g.fill(); g.lineWidth = 14; g.strokeStyle = INK; g.stroke();
  g.beginPath(); g.roundRect(70, 100, 460, 600, 10); g.fillStyle = "#fbf8ef"; g.fill(); g.lineWidth = 10; g.stroke();
  g.beginPath(); g.roundRect(200, 20, 200, 80, 18); g.fillStyle = "#c9ccd3"; g.fill(); g.lineWidth = 12; g.stroke();
  text(p, "LITRES", 300, 180, 54);
  text(p, "× 1.77", 300, 320, 120, "#c0353a");
  g.strokeStyle = INK; g.lineWidth = 10; g.beginPath(); g.moveTo(110, 410); g.lineTo(490, 410); g.stroke();
  text(p, "= FUEL", 300, 490, 70);
  if (done) { g.strokeStyle = "#2f9a4f"; g.lineWidth = 34; g.lineCap = "round"; g.beginPath(); g.moveTo(160, 600); g.lineTo(250, 670); g.lineTo(450, 540); g.stroke(); }
};
/** fuel gauge with no needle and a red X */
const fxGauge = (p: Pen) => {
  const g = p.g;
  g.beginPath(); g.arc(250, 250, 220, 0, Math.PI * 2); g.fillStyle = "#e9ecef"; g.fill(); g.lineWidth = 16; g.strokeStyle = INK; g.stroke();
  for (let k = 0; k <= 8; k++) { const a = Math.PI * (0.8 + (1.4 * k) / 8); g.lineWidth = 8; g.beginPath(); g.moveTo(250 + 150 * Math.cos(a), 250 + 150 * Math.sin(a)); g.lineTo(250 + 185 * Math.cos(a), 250 + 185 * Math.sin(a)); g.stroke(); }
  text(p, "FUEL", 250, 330, 54);
  text(p, "?", 250, 200, 130, "#efb72f");
  g.strokeStyle = "#d42f2f"; g.lineWidth = 34; g.lineCap = "round";
  g.beginPath(); g.moveTo(120, 120); g.lineTo(380, 380); g.moveTo(380, 120); g.lineTo(120, 380); g.stroke();
};
const fxSign = (p: Pen, s: string, fill: string, col = INK, w = 600, h = 300, size = 150) => { card(p, w, h, fill); text(p, s, w / 2, h / 2 + 6, size, col); };
const fxBang = (p: Pen, ch: string, col: string) => text(p, ch, 150, 150, 240, col);
/** folded paper airplane, side view, on a 600 x 300 canvas */
const fxPaperPlane = (p: Pen) => {
  p.poly([[40, 170], [560, 110], [250, 190]], "#ffffff", 10);
  p.poly([[250, 190], [560, 110], [300, 250]], "#dfe6f0", 10);
  p.poly([[40, 170], [250, 190], [210, 215]], "#c7d1df", 8);
};
const fxStick = (p: Pen) => { const g = p.g; g.fillStyle = INK; g.fillRect(0, 0, 40, 1000); g.fillStyle = "#c9a36a"; g.fillRect(9, 6, 22, 988); g.fillStyle = "#c0353a"; for (let y = 60; y < 990; y += 120) g.fillRect(9, y, 22, 14); };

const fx = (out: Stage, key: string, cw: number, ch: number, draw: (p: Pen) => void, at: V3, w: number, h: number, extra: Partial<FxPlace> = {}) =>
  out.fx.push({ key, cw, ch, draw, x: at[0], y: at[1], z: at[2], w, h, ...extra });
/** pop-in scale: 0 -> 1.15 -> 1 over 6 frames */
const pop = (t: number, t0: number) => { const u = (t - t0) * FPS; return u < 0 ? 0 : u < 4 ? (u / 4) * 1.15 : u < 7 ? 1.15 - 0.05 * (u - 4) : 1; };

// ---------------- the cast per shot ----------------
const W = (i: number, o: Outfit, name: string): Who => ({ i, o, name });
const cap = W(1, CAPTAIN, "cap"), fo = W(2, FO, "fo"), mech = W(3, MECH, "mech"), mech2 = W(4, MECH2, "mech2"), boss = W(5, BOSS, "boss"), cook = W(6, COOK, "cook");
const CK = (x: number, y: number, z: number): V3 => [COCKPIT[0] + x, COCKPIT[1] + y, COCKPIT[2] + z];
const PZ = (x: number, y: number, z: number): V3 => [PIZZA[0] + x, PIZZA[1] + y, PIZZA[2] + z];
const TR = (x: number, y: number, z: number): V3 => [TRACK[0] + x, TRACK[1] + y, TRACK[2] + z];

const cockpitPilots = (out: Stage, cam: CamInfo, t: number, ce: Expr, fe: Expr, look = 0) => {
  for (const [w, x, e] of [[cap, -0.6, ce], [fo, 0.6, fe]] as const) {
    const p = CK(x, 0.05, -0.95);
    person(out, cam, t, w, p[0], p[1], p[2], { mode: "sit", expr: e, look, headTilt: e === "shock" ? 0 : 0.04 * Math.sin(t * 2 + x) }, { blob: false });
  }
};
const huddle = (out: Stage, cam: CamInfo, t: number, e: [Expr, Expr, Expr], nod = 0) => {
  person(out, cam, t, cap, 7.9, 0, 25.4, { mode: "stand", expr: e[0], headTilt: nod * Math.sin(t * 6) });
  person(out, cam, t, mech, 9.1, 0, 25.9, { mode: "stand", expr: e[1], headTilt: nod * Math.sin(t * 6 + 1) });
  person(out, cam, t, fo, 10.3, 0, 25.3, { mode: "stand", expr: e[2], headTilt: nod * Math.sin(t * 6 + 2) });
};
const families = (out: Stage, cam: CamInfo, t: number, mood: "happy" | "fear" | "cheer") => {
  for (let i = 0; i < 16; i++) {
    const isKid = i % 3 === 2, x = 22 + (i % 4) * 2.1 + (hh(i, 3) - 0.5), z = -68 + Math.floor(i / 4) * 4.5 + (hh(i, 4) - 0.5) * 1.5;
    const e: Expr = mood === "happy" ? (i % 2 ? "grin" : "smile") : mood === "fear" ? (i % 2 ? "shock" : "nervous") : i % 2 ? "laugh" : "relief_open";
    const at = TR(x, 0, z);
    person(out, cam, t, W(20 + i, isKid ? kid(i) : civ(i), "fam" + i), at[0], at[1], at[2],
      { mode: "stand", expr: e, look: mood === "fear" ? -0.5 : 0, prop: isKid && mood === "happy" ? "icecream" : null, wave: mood === "cheer" ? Math.sin(t * 9 + i) : undefined });
  }
};

export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  switch (id) {
    case 2: huddle(out, cam, t, ["stern", "neutral", "stern"], 0.06);
      fx(out, "clip0", 600, 760, (p) => fxClipboard(p, false), [9.1, 1.25, 26.6], 0.5, 0.63); break;
    case 3:
      for (let i = 0; i < 9; i++) {
        const u = clamp01((t - 6.62) / 4.6 + i * 0.05), x = -16 + 8 * u - i * 0.9, z = 31 - 12 * u - i * 1.1;
        person(out, cam, t, W(10 + i, civ(i), "pax" + i), x, 0, z, { mode: "stroll", phase: (t * 2 + i * 0.3) % 1, expr: i % 3 ? "smile" : "neutral" });
      }
      person(out, cam, t, fo, -4, 0, 21, { mode: "stand", expr: "smile", wave: Math.sin(t * 5) }); break;
    case 4: cockpitPilots(out, cam, t, "neutral", "nervous");
      fx(out, "gauge", 500, 500, fxGauge, CK(0, 1.45, 0.4), 0.34 * pop(t, 11.4), 0.34 * pop(t, 11.4)); break;
    case 5:
      person(out, cam, t, mech, 12, 0, -4.5, { mode: "stand", expr: "neutral", look: 0.6 });
      fx(out, "stick", 40, 1000, fxStick, [12.3, 2.25, -4.5], 0.07, 3.6);
      person(out, cam, t, cap, 13.2, 0, -7.2, { mode: "stand", expr: "stern" }); break;
    case 6: huddle(out, cam, t, ["neutral", "grin", "neutral"]);
      fx(out, "clip1", 600, 760, (p) => fxClipboard(p, false), [9.1, 1.4, 26.8], 0.5 * Math.max(0.8, pop(t, 15.32)), 0.63 * Math.max(0.8, pop(t, 15.32))); break;
    case 7: huddle(out, cam, t, ["grin", "grin", "smile"]);
      fx(out, "clip2", 600, 760, (p) => fxClipboard(p, t > 20.3), [9.1, 1.35, 26.7], 0.52, 0.66); break;
    case 9: cockpitPilots(out, cam, t, t > 22.8 ? "shock" : "neutral", t > 22.6 ? "shock" : "neutral");
      if (t > 22.6) fx(out, "bang", 300, 300, (p) => fxBang(p, "!", "#ff3b30"), CK(0, 1.75, 0.15), 0.45 * pop(t, 22.6), 0.45 * pop(t, 22.6)); break;
    case 10:
      for (const [x, t0] of [[-7.8, T.eng1], [7.8, T.eng2]] as const) if (t > t0 && t < t0 + 1.3) {
        const u = (t - t0) / 1.3;
        fx(out, "puff" + Math.round(u * 12), 300, 300, (p) => fxPuff(p, Math.round(u * 12) / 12), [x, SKY_Y - 2.55, 3.0 - u * 6], 4 + 3 * u, 4 + 3 * u, { soft: true });
      }
      break;
    case 11: cockpitPilots(out, cam, t, "shock", t > T.dark + 0.2 ? "dazed" : "shock"); break;
    case 12: {
      const u = clamp01((t - T.paper) / 1.0);
      if (u > 0) fx(out, "paper", 600, 300, fxPaperPlane, [-6, SKY_Y + 8 - gliderDrop(t) - 2 * u, 14 - 8 * u], 11, 5.5, { rot: -0.15 });
      break;
    }
    case 13: cockpitPilots(out, cam, t, "stern", "nervous", -0.4);
      if (t > 31.5) fx(out, "q", 300, 300, (p) => fxBang(p, "?", "#efb72f"), CK(0.6, 1.95, -0.85), 0.4 * pop(t, 31.5), 0.4 * pop(t, 31.5)); break;
    case 14:
      person(out, cam, t, mech, 15, 0, 12.5, { mode: "stand", expr: t > 37.6 ? "shock" : "neutral" });
      if (t > 34.4) fx(out, "kg", 600, 300, (p) => fxSign(p, "KG", "#fbf8ef"), [-2, 9.5, 12], 5 * pop(t, 34.4), 2.5 * pop(t, 34.4));
      if (t > 37.54) fx(out, "lb", 900, 300, (p) => fxSign(p, "× 1.77 = LB", "#ffd84a", INK, 900, 300, 120), [17, 5.6, 9], 5.4 * pop(t, 37.54), 1.8 * pop(t, 37.54));
      break;
    case 15: {
      const c = PZ(-1.25, 0, 1.2), k = PZ(0, 0, -1.6);
      person(out, cam, t, W(30, civ(5), "cust"), c[0], c[1], c[2], { mode: "stand", expr: t > 44.0 ? "shock" : "smile", look: 0.4 });
      person(out, cam, t, cook, k[0], k[1], k[2], { mode: "stand", expr: "grin" }, { blob: false });
      if (t > 41.0) fx(out, "10kg", 600, 300, (p) => fxSign(p, "10 KG", "#fbf8ef"), PZ(-1.0, 2.15, -0.4), 0.9 * pop(t, 41.0), 0.45 * pop(t, 41.0));
      if (t > 42.2) fx(out, "10lb", 600, 300, (p) => fxSign(p, "10 LB", "#ffd84a"), PZ(1.0, 1.75, -0.4), 0.9 * pop(t, 42.2), 0.45 * pop(t, 42.2));
      break;
    }
    case 17: case 18: families(out, cam, t, "happy");
      if (id === 18 && t > 51.6) fx(out, "notes", 300, 300, (p) => fxBang(p, "♪", "#2f74c0"), TR(25, 2.6, -62), 0.6, 0.6); break;
    case 19: case 20: {
      families(out, cam, t, t > 53.5 ? "fear" : "happy");
      const p = planeTrack(t);
      if (t > T.nose && p.moving) for (let k = 0; k < 3; k++) {
        const u = ((t * 6 + k / 3) % 1);
        fx(out, "spark" + Math.round(u * 10), 500, 500, (pp) => fxBurst(pp, Math.round(u * 10) / 10, "#ffe27a"), TR(1.5 - k * 1.5, 0.6, p.z - 22 - k), 3 + 2 * u, 3 + 2 * u);
      }
      if (t > T.touch && p.moving) for (const x of [-3.6, 3.6]) {
        const u = (t * 3) % 1;
        fx(out, "dust" + Math.round(u * 12), 300, 300, (pp) => fxPuff(pp, Math.round(u * 12) / 12), TR(x, 0.8, p.z - 2 + 6 * u), 3 + 2 * u, 3 + 2 * u, { soft: true });
      }
      break;
    }
    case 21: families(out, cam, t, "cheer"); break;
    case 22:
      person(out, cam, t, boss, -31.3, 0, 27.4, { mode: "stand", expr: "stern", wave: Math.sin(t * 10) });
      person(out, cam, t, cap, -30.2, 0, 27.6, { mode: "stand", expr: "nervous" });
      person(out, cam, t, fo, -29.2, 0, 27.9, { mode: "stand", expr: "nervous", look: -0.4 });
      break;
  }
  return out;
};
export const _keep = { smooth };
