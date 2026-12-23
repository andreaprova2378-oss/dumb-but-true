// STILLS TEST (dry run of FINALE_muro, no voice).
import "../clean.js";
import { setCast, THREE, Film, tex, actor, hh, LINE, prep } from "../engine.js";
import { scene, groups, G, M, Bag, sky, clouds, E } from "../kit.js";
import { model } from "../models.js"; import * as P from "../parts.js"; import { dead, land, blades } from "../shots.js";
import WW from "../models/wall_wavy.glb"; import WS from "../models/wall_straight.glb"; import PL from "../models/bricks_pile.glb"; import HT from "../models/hut.glb"; import CD from "../models/cards.glb"; import OAK from "../models/oak.glb";
setCast("stick"); const { put, wire, rod, D, fs } = P;
const yo = { id: "wy", topCol: "#ffc83c", hair: "short", hairCol: "#8a4a2a" }, ol = { id: "wo", topCol: "#3a5ab8", hair: "bald", hairCol: "#8a4a2a", moustache: "#8a4a2a", hat: "flat", hatCol: "#2a3f8a" };
const ww = model(WW), ws = model(WS), pl = model(PL), ht = model(HT), cd = model(CD), oaks = [0, 1, 2, 3].map(() => model(OAK)), all = [ww, ws, pl, ht, cd, ...oaks];
const f = (x, z) => (z < -8 ? (-z - 8) * 0.07 : 0) + (z < -8 ? 0.8 * Math.sin(x * 0.14) * Math.min(1, (-z - 8) / 10) : 0);
const field = tex("field", 1024, 1024, (g) => { g.fillStyle = "#9ccf52"; g.fillRect(0, 0, 1024, 1024); for (let k = 0; k < 6000; k++) { g.strokeStyle = `rgba(${hh(k, 7) > 0.5 ? "50,110,60" : "250,240,130"},${0.1 + 0.22 * hh(k, 3)})`; g.lineWidth = 3; const x = 1024 * hh(k, 1), y = 1024 * hh(k, 2); g.beginPath(); g.moveTo(x, y); g.lineTo(x + 8 * (hh(k, 4) - 0.5), y - 14 - 12 * hh(k, 5)); g.stroke(); } });
const gr = G("field"); land(gr, f, field, [-60, 60, -90, 16], 9, 1); blades(gr, f, 8000, [-8, 8, -7, 9], 0.24, ["#4f9a3e", "#8ac04a", "#d8d860"]);
{ const b = new Bag(), L = []; for (let k = 0; k < 60; k++) { const x = -9 + 18 * hh(k, 1), z = -7 + 14 * hh(k, 2), c = ["#ff8a5a", "#fffaf0", "#c88af0", "#ff6a8a"][k % 4]; L.push(rod([x, 0, z], [x, 0.26, z], 0.012, "#4f9a3e"), P.ball(0.055, c, x, 0.28, z)); } b.add(M.two, ...L); b.to(gr); }
G("table"); const TOP = P.prop([P.rb(7, 0.3, 5, "#b06a3c", 0, -0.3, 0, 0.05)]);
const world = () => [[-9, -9, 1.3], [8.5, -11, 1.5], [-3, -24, 1.7], [15, -22, 1.8]].forEach(([x, z, s], k) => put(oaks[k], x, f(x, z) - 0.1, z, k * 1.3, s));
const day = { s0: "#fff0b8", s1: "#8ad2f4", s2: "#3a88dc", fog: "#d0e8e0", near: 34, far: 170, dir: [-0.6, 0.55, 0.5], sun: 3, hemi: 2.3, bounce: "#b0c06a", bloom: 0.24 };
const envs = { day: E(day), storm: E({ ...day, s0: "#6a78b8", s1: "#3a4488", s2: "#1c2258", fog: "#4a5498", near: 10, far: 60, sunCol: "#b8c8ff", sun: 1.9, hemi: 1.7, sky2: "#8a96e0", bounce: "#4a4a88", tint: "#d8dcff", shade: "#5a60a8", bloom: 0.24 }), dawn: E({ ...day, s0: "#ffd890", s1: "#ff9a8a", s2: "#7a5ac0", fog: "#ffc0a0", sunCol: "#ffcc80", sun: 3.4, hemi: 2.0, sky2: "#f0c8f0", dir: [0.7, 0.32, 0.45], tint: "#ffeade" }), room: E({ ...day, s0: "#ffb060", s1: "#e87858", s2: "#a84a6a", fog: "#e87858", near: 60, far: 200 }) };
const A = (from, o) => ({ from, cut: true, group: "field", env: "day", focus: 12, shadow: 14, center: [0, 1, -1], ...o, keys: [[from, ...o.a], [from + 2, ...o.a]] });
const acts = [
  A(0, { a: [[-0.6, 3.5, 4.9], [0.2, 0.75, -1.4], 60], run(S, t) { world(); clouds(S, t, "#ffffff", 6); put(ww, 0.6, 0, -1.5, 0.25, 1); actor(S, yo, [-1.05, 0, 0.3], dead({ mouth: "smile", look: 1 })); actor(S, ol, [0.75, 0, 0.7], { eyes: "squeeze", mouth: "laugh", lean: -0.2, armL: 0.9, foreL: 1.6 }); } }),
  A(2, { a: [[2.7, 1.0, 3.2], [-0.3, 1.0, -1], 60], run(S, t) { world(); clouds(S, t, "#ffffff", 6); put(ws, 0, 0, -0.9, 0, 1); ws.rotation.x = 0.2; actor(S, ol, [0.55, 0, -0.45], { eyes: "wide", mouth: "o", lean: 0.22, armL: 0.8, look: -1 }); put(pl, -1.9, 0, 0.7, 0.4, 0.9); } }),
  A(4, { a: [[0, 7.4, 3.4], [0, 0, -1.2], 60], run(S, t) { world(); put(ww, -2.6, 0, -1.4, 0, 1); put(ws, 5.2, 0, -1.4, 0, 1); put(pl, 1.35, 0, 0.7, 0.3, 0.7); actor(S, yo, [-1.6, 0, 0.6], dead({ armR: 1 }), { size: 1.7 }); actor(S, ol, [2.0, 0, -0.1], dead({ look: -1 }), { size: 1.7 }); } }),
  A(6, { group: "table", env: "room", a: [[0.35, 1.25, 4.3], [0.05, 0.95, 0], 52], shadow: 5, center: [0, 0.5, 0], run(S, t) { put(TOP, 0, 0, 0); put(cd, 0, 0, 0, 0, 1); actor(S, yo, [0.1, -0.55, -1.7], dead({ mouth: "smile", lookY: 1 }), { size: 2.3, ground: -9 }); } }),
  A(8, { env: "storm", a: [[-1.4, 1.9, 4.6], [0.6, 1.0, -1], 62], run(S, t) { world(); clouds(S, t, "#6a74b0", 7); put(ww, -2.4, 0, -0.9, 0.15, 1); put(ws, 4.6, 0, -1.3, -0.1, 1); ws.rotation.x = 0.75; for (let k = 0; k < 90; k++) { const x = -4 + 8 * hh(k, 1), y = 4.6 * hh(k, 2), z = -2 + 4 * hh(k, 3); S.card(D("rain", 40, 300, (g) => { g.strokeStyle = "rgba(210,226,255,.85)"; g.lineWidth = 9; g.beginPath(); g.moveTo(20, 10); g.lineTo(20, 290); g.stroke(); }), [x, y, z], 0.045, 0.42, { mid: true, rot: 0.5, lit: true }); } actor(S, ol, [0.9, 0, 0.5], { eyes: "wide", mouth: "grit", lean: 0.35, armL: 2.4, armR: 2.2 }); } }),
  A(10, { env: "dawn", a: [[-1.6, 2.5, 5.6], [0.35, 0.9, -1.5], 60], run(S, t) { world(); clouds(S, t, "#ffc8b0", 6); put(ww, 0.6, 0, -1.2, 0.15, 1); put(ht, -1.3, 0, -3.3, 0.3, 1.05); put(ws, 4.4, 0.12, 0.2, -0.3, 0.8); ws.rotation.x = 1.45; actor(S, yo, [-1.6, 0, 0.5], dead({ mouth: "smile" })); actor(S, ol, [1.4, 0, 1.2], dead({ mouth: "frown", look: -1 })); } }),
];
wire(acts, 12, () => all.forEach((m) => { m.visible = false; m.rotation.set(0, 0, 0); }));
window.film = new Film({ words: [], acts, groups, envs, scene, sky, total: 360 });
