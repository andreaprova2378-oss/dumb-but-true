// Test sheet of the two monsters (monsters.js)
import "../clean.js"; import "../wide.js"; import { setCast, THREE, Film, actor, V } from "../engine.js"; import { scene, G, E, timing, sky } from "../kit.js"; import { WU, world } from "../world.js"; import { silbon, krampus, monstersOff, chain, thing } from "../monsters.js"; import WORDS from "../../whistle/voice/words.json";
setCast("stick", 2); const g = G("w"), fl = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.MeshLambertMaterial({ color: "#5a6ab0" })); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; g.add(fl);
const nite = E({ lift: [0.006, 0.010, 0.034], face: "#fffaf2", s0: "#5270c8", s1: "#26398a", s2: "#101a52", fog: "#4059a8", near: 26, far: 170, dir: [0.5, 0.6, 0.62], sun: 2.7, hemi: 1.7, sky2: "#9ab0fa", bounce: "#9a90c8", sunCol: "#e8ecff", shade: "#a8b0e4", tint: "#f6f6ff", bloom: 0.3 });
const HE = { id: "tst", topCol: "#e8a23c", top: "knit", trim: "#fff4dc", hat: "beanie", hatCol: "#d8322e" };
const sh = [
  [[0, 2.3, 7.4], [0, 1.95, 0], 38, (S) => { silbon(S, [-1.0, 0, 0], { yaw: 0.25 }); krampus(S, [1.25, 0, 0], { yaw: -0.2 }); actor(S, HE, [0.15, 0, 1.0], {}, { size: 1.95 }); }],
  [[0, 3.3, 2.6], [0, 3.3, 0], 34, (S) => silbon(S, [0, 0, 0], { yaw: 0.2, head: [0, 0, 0.06] })],
  [[0, 2.5, 2.7], [0, 2.35, 0], 36, (S) => krampus(S, [0, 0, 0], { yaw: 0.15 })],
  [[-4.5, 2.2, 4.5], [0, 1.9, 0], 40, (S) => { silbon(S, [0, 0, 0], { yaw: -0.2, lean: 0.25, feet: [[0.2, 0, 0.75], [-0.2, 0.25, -0.75, 0.7]], hip: 0.2 }); }],
  [[4.0, 2.2, -4.5], [0, 1.5, 0], 40, (S) => { krampus(S, [0, 0, 0], { yaw: 0, mouth: "roar", lean: 0.2, hip: 0.2, a: [0.9, 2.6, 0.5], ha: "fist" }); chain(S, [[0.9, 2.6, 0.5], [1.6, 2.4, 1.0], [1.5, 1.2, 1.4], [2.2, 0.6, 1.4]], 1.3); }],
  [[0, 2.0, 6], [0, 1.8, 0], 42, (S) => { silbon(S, [-1.3, 0, 0], { yaw: 0.9, sack: 0, mouth: "shock", lean: -0.2, a: [-0.4, 2.8, 0.8] }); krampus(S, [1.1, 0, 0], { yaw: -0.9, mouth: "sad", b: [0.4, 1.4, 0.8], hb: "fist" }); thing(S, "birch", [0.4, 1.4, 0.8], { rot: [0.4, 0, 0.5] }); }],
];
window.film = new Film({ words: WORDS, scene, sky, groups: { w: g }, envs: {}, total: sh.length * 30, acts: sh.map(([p, l, f, r], i) => ({ from: i, to: i + 1, group: "w", env: () => nite, keys: [[i, p, l, f]], run: (S) => { S.clean = true; WU.uNight.value = 0.7; monstersOff(); r(S); }, focus: 90, near: 3, shadow: 6, center: [0, 1.5, 0], cut: true })) });
