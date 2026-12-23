// 3D animals (city/animals.py). beast(S, "cat", [x, y, z], { yaw, size, look: [x, y], tail: 0..1, wag, flap, rot }) inside run(): they hide by themselves at the next act.
import { THREE } from "./engine.js"; import { parse, wmat } from "./world.js";
import CAT from "./city/an_cat.bin"; import CATH from "./city/an_cat_head.bin"; import TAIL from "./city/an_tail.bin"; import GULL from "./city/an_gull.bin"; import PIG from "./city/an_pigeon.bin"; import WING from "./city/an_wing.bin"; import SHEEP from "./city/an_sheep.bin"; import DOG from "./city/an_dog.bin"; import DOGH from "./city/an_dog_head.bin"; import RAB from "./city/an_rabbit.bin";
const geo = new Map(), part = (b, col = "#ffffff") => { if (!geo.has(b)) geo.set(b, parse(b)); const g = new THREE.Group(), P = geo.get(b); for (const k in P) { const m = new THREE.Mesh(P[k], wmat(k, "", col)); m.castShadow = m.receiveShadow = true; g.add(m); } return g; };
const tailG = (cols) => { const root = new THREE.Group(), segs = []; let p = root; cols.forEach((c, i) => { const s = part(TAIL, c); s.position.y = i ? 0.1 : 0; p.add(s); segs.push(s); p = s; }); root.segs = segs; return root; };
const O = "#f4983c", D = "#c8641e", RING = [O, O, D, O, D, O, D, O, "#fff6e4"];
const put = (root, o, x, y, z) => { o.position.set(x, y, z); root.add(o); return o; };
const MAKE = {
  cat: (g) => { g.add(part(CAT)); g.head = put(g, part(CATH), 0, 0.56, 0.03); g.tail = put(g, tailG(RING), 0.20, 0.10, -0.24); },
  tail: (g) => { g.tail = tailG(RING); g.add(g.tail); }, // only the tail, for a cat behind something
  gull: (g) => { g.add(part(GULL)); g.wings = [-1, 1].map((s) => { const w = put(g, part(WING, "#dfe4f0"), s * 0.07, 0.25, 0.02); w.scale.x = s; return w; }); },
  pigeon: (g) => { g.add(part(PIG)); g.wings = [-1, 1].map((s) => { const w = put(g, part(WING, "#8a9ac8"), s * 0.07, 0.25, 0.02); w.scale.x = s; return w; }); },
  sheep: (g) => g.add(part(SHEEP)), rabbit: (g) => g.add(part(RAB)), dog: (g) => { g.add(part(DOG)); g.head = put(g, part(DOGH), 0, 0.64, 0.07); },
};
export const beast = (S, kind, [x, y, z], { yaw = 0, pitch = 0, roll = 0, size = 1, look = [0, 0], tail = 0.6, wag = 0, flap = null } = {}) => {
  if (S.rec) return; const P = (S.beasts ??= {})[kind] ??= [], i = (S.bn[kind] = (S.bn[kind] ?? 0) + 1) - 1; let g = P[i];
  if (!g) { g = P[i] = new THREE.Group(); g.rotation.order = "YXZ"; MAKE[kind](g); S.scene.add(g); }
  g.visible = true; g.position.set(x, y, z); g.rotation.set(pitch, yaw, roll); g.scale.setScalar(size);
  if (g.head) g.head.rotation.set(-look[1], look[0], 0);
  // tail 0 = lying on the ground around the body, 1 = straight up like a flag; wag bends the tip
  if (g.tail) { const solo = kind === "tail"; g.tail.rotation.set(solo ? 0 : -(1 - tail) * 1.35, 0, solo ? 0 : -0.9 * (1 - tail)); g.tail.segs.forEach((s, k) => { if (k) s.rotation.set(solo ? 0 : 0.10, 0, (solo ? 0.13 * Math.sin(k * 0.9 + 0.6) : -0.16 * (1 - tail)) + wag * (0.05 + 0.035 * k)); }); }
  if (g.wings) g.wings.forEach((w, k) => { const s = k ? 1 : -1; if (flap === null) { w.rotation.set(0, s * 1.35, 0); w.position.y = 0.24; } else w.rotation.set(0, 0, s * (0.15 + 0.85 * Math.sin(flap))); });
  return g; };
