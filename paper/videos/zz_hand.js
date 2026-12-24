// People of setCast("stick", 2): jobs, faces, moving eyes. node film.mjs zz_hand stills 0,30,60 out ; frames 90-210 = the eyes move
import "../clean.js"; import "../wide.js"; import { setCast, Film, actor, THREE } from "../engine.js"; import { scene, G, E, sky } from "../kit.js";
setCast("stick", 2); const g = G("w"); g.add(new THREE.Mesh(new THREE.PlaneGeometry(90, 90).rotateX(-Math.PI / 2), new THREE.MeshLambertMaterial({ color: "#c8b8a0" })));
const J = [
  { id: "guard", topCol: "#2f4a86", top: "uniform", hat: "kepi", hatCol: "#2a4278", hair: "side", hairCol: "#2a2430", moustache: "#3a2a24" },
  { id: "plumb", topCol: "#e8a03c", top: "overalls", trim: "#3f62a8", hat: "hard", hatCol: "#f4c83c", hair: "side", hairCol: "#8a4a2a", bags: 1 },
  { id: "crook", topCol: "#4a4458", top: "vest", trim: "#f4ead8", tie: "#d8322f", hat: "fedora", hatCol: "#5a5068", hair: "side", hairCol: "#2a2430" },
  { id: "clerk", topCol: "#5ab0a0", top: "shirt", hair: "bun", hairCol: "#9a5a34", glasses: "#d8322f", name: "SUE" },
  { id: "cook", topCol: "#fbf2dc", top: "shirt", bits: ["stain", "name"], name: "GUS", hat: "chef", hair: "side", hairCol: "#2a2430", beard: "#6a3a24" },
  { id: "boss", topCol: "#8a3a4a", top: "blazer", trim: "#f4c83c", tie: "#2a2238", hair: "bald", hairCol: "#8a8494", bags: 1 }];
const EN = E({ s0: "#e4f2ff", s1: "#86c2f6", s2: "#3a78d8", fog: "#cfe2f4", dir: [0.5, 0.6, -0.6], shade: "#d4c4e4" }), NI = E({ s0: "#6a78d0", s1: "#4450a8", s2: "#303a80", fog: "#5a66b8", dir: [0.5, 0.6, -0.6], shade: "#c0b8e4", tint: "#dfe4ff" });
const act = (k, to, keys, run, env = EN) => ({ from: k, to, cut: true, group: "w", env: () => env, keys, near: 6, focus: 30, run }), P = { size: 1.95 };
const POSE = [{ eyes: "half", mouth: "flat", look: -0.7, armR: 0.5, foreR: 1.9, item: "torch" }, { eyes: "half", mouth: "press", look: 0.6, armR: 0.5, foreR: 1.7, item: "wrench" }, { eyes: "half", mouth: "smirk", look: 0.7, armR: 0.15, foreR: 0.1, item: "bag" }, { eyes: "open", mouth: "half", look: 0.5, armR: 0.35, foreR: 2.0, item: "clip" }, { eyes: "angry", mouth: "frown", brow: 0.5, armR: 0.5, foreR: 1.9, item: "cup" }, { eyes: "wide", mouth: "o", brow: -0.5, look: -0.7, armR: 0.5, foreR: 1.9, item: "phone" }];
const row = (S, a) => [0, 1, 2].forEach((i) => actor(S, J[a + i], [(1 - i) * 0.98, 0, 0], POSE[a + i], P));
const F = [["half", "flat", 0], ["half", "smirk", 0], ["angry", "press", 0.7], ["open", "half", 0], ["wide", "o", -0.6], ["happy", "laugh", -0.3], ["squeeze", "grit", 0.4], ["open", "teeth", -0.4], ["closed", "frown", -0.6]];
const LOOK = [[0, 0, "half", "flat"], [0.5, 1, "half", "flat"], [1.2, -1, "half", "smirk"], [1.9, 0, "open", "half"], [2.4, 1, "wide", "o"], [3.1, 0, "half", "press"], [3.6, -1, "angry", "press"]];
window.film = new Film({ words: [], scene, sky, groups: { w: g }, envs: {}, total: 210, acts: [
  act(0, 1, [[0, [0, 1.05, -8.4], [0, 0.98, 0], 34]], (S) => row(S, 0)), act(1, 2, [[1, [0, 1.05, -8.4], [0, 0.98, 0], 34]], (S) => row(S, 3), NI),
  act(2, 3, [[2, [0, 1.55, -9.2], [0, 1.55, 0], 34]], (S) => F.forEach(([e, m, b], i) => actor(S, { ...J[[3, 2, 1][i % 3]], id: "f" + i, hat: null, hair: ["side", "short", "side"][i % 3], glasses: null, bags: 0 }, [(1 - i % 3) * 1.02, 2.35 - Math.floor(i / 3) * 1.18 - 1.1, -i * 0.012], { eyes: e, mouth: m, brow: b, look: [0.5, -0.6, 0.2][i % 3] }, { size: 1.95, live: false }))),
  act(3, 7, [[3, [0.4, 1.45, -5.4], [0.02, 1.36, 0], 34]], (S, t) => { let k = LOOK[0]; for (const l of LOOK) if (t - 3 >= l[0]) k = l; actor(S, J[2], [0.62, 0, 0], { eyes: k[2], mouth: k[3], look: k[1], brow: k[2] === "angry" ? 0.7 : k[2] === "wide" ? -0.7 : 0, armR: 0.15, item: "bag" }, P); actor(S, J[0], [-0.40, 0, 0.3], { eyes: k[2] === "wide" ? "angry" : "half", mouth: "flat", look: -k[1], armR: 0.5, foreR: 1.9, item: "torch" }, P); })] });
