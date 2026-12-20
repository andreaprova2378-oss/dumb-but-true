// "The Pig War" world: San Juan Island (farm, potato garden, flags, cannon line, shore, bay with the fleet, party
// meadow, the pig's grave) and the Kaiser's study.
import * as THREE from "three";
import { Batch, V, lam, boxGeo, quad } from "../bridge/build";
import { ctex, planksHD } from "../bridge/paint";
import { LIGHTS, LOOK, LightPreset } from "../bridge/lights";
import { TONE, CHAR, untone } from "../bridge/shade";
import { NOINK } from "../bridge/ink";
import { Pool, Actor, Fx } from "../bridge/cast";
import { makeShip } from "../clock/world";
import { FPS, ACTS, Act, SetName, ISLE, BERLIN, P, SHIPS, shipX, shipOn, camAt, V3 } from "./story";
import { stage } from "./cast";

const meadowTex = () => ctex("pgMeadow", 512, 512, (g) => {
  g.fillStyle = "#79a64e"; g.fillRect(0, 0, 512, 512);
  for (let k = 0; k < 900; k++) { g.fillStyle = ["#6a9a44", "#86b25a", "#5f8f3e", "#93bb62"][k % 4]; g.fillRect((k * 197) % 512, (k * 113) % 512, 3, 8); }
  for (let k = 0; k < 40; k++) { g.fillStyle = k % 2 ? "#f4f1ea" : "#ffd23a"; g.beginPath(); g.arc((k * 331) % 512, (k * 157) % 512, 3, 0, 7); g.fill(); }
});
const soilTex = () => ctex("pgSoil", 256, 256, (g) => {
  g.fillStyle = "#6b4a30"; g.fillRect(0, 0, 256, 256);
  for (let y = 0; y < 256; y += 32) { g.fillStyle = "#5a3d26"; g.fillRect(0, y, 256, 10); }
  for (let k = 0; k < 300; k++) { g.fillStyle = k % 2 ? "#7a5638" : "#4e3420"; g.fillRect((k * 97) % 256, (k * 53) % 256, 4, 3); }
});
const sandTex = () => ctex("pgSand", 256, 256, (g) => { g.fillStyle = "#e4d3a8"; g.fillRect(0, 0, 256, 256); for (let k = 0; k < 400; k++) { g.fillStyle = k % 2 ? "#d6c290" : "#efe2bc"; g.fillRect((k * 97) % 256, (k * 61) % 256, 3, 2); } });
const waveTex = () => ctex("pgWaves", 512, 512, (g) => {
  g.fillStyle = "#d8d8d8"; g.fillRect(0, 0, 512, 512);
  g.strokeStyle = "#ffffff"; g.lineWidth = 7; g.lineCap = "round";
  for (let k = 0; k < 40; k++) { const x = (k * 197) % 512, y = (k * 113) % 512; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 22, y - 12, x + 44, y); g.stroke(); }
});
const usFlag = () => ctex("pgUS", 380, 200, (g) => {
  for (let k = 0; k < 13; k++) { g.fillStyle = k % 2 ? "#ffffff" : "#c8282e"; g.fillRect(0, (k * 200) / 13, 380, 200 / 13 + 1); }
  g.fillStyle = "#2a3f7a"; g.fillRect(0, 0, 160, 108); g.fillStyle = "#ffffff";
  for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++) { g.beginPath(); g.arc(14 + c * 26 + (r % 2) * 6, 12 + r * 21, 4, 0, 7); g.fill(); }
});
const ukFlag = () => ctex("pgUK", 380, 200, (g) => {
  g.fillStyle = "#1f3a7a"; g.fillRect(0, 0, 380, 200);
  g.lineCap = "butt";
  for (const [w, c] of [[44, "#ffffff"], [16, "#c8282e"]] as const) { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); g.moveTo(0, 0); g.lineTo(380, 200); g.moveTo(380, 0); g.lineTo(0, 200); g.stroke(); }
  g.fillStyle = "#ffffff"; g.fillRect(160, 0, 60, 200); g.fillRect(0, 70, 380, 60);
  g.fillStyle = "#c8282e"; g.fillRect(172, 0, 36, 200); g.fillRect(0, 82, 380, 36);
});
const deFlag = () => ctex("pgDE", 300, 200, (g) => { for (const [k, c] of [[0, "#1d1a22"], [1, "#f4f1ea"], [2, "#c8282e"]] as const) { g.fillStyle = c; g.fillRect(0, (k * 200) / 3, 300, 68); } });
const paperTex = () => ctex("pgWall", 512, 512, (g) => {
  g.fillStyle = "#7a2a2e"; g.fillRect(0, 0, 512, 512);
  g.fillStyle = "#8c3436"; for (let y = 0; y < 512; y += 64) for (let x = (y / 64) % 2 ? 32 : 0; x < 512; x += 64) { g.beginPath(); g.ellipse(x + 16, y + 32, 10, 18, 0, 0, 7); g.fill(); }
  g.fillStyle = "#c9a24a"; g.fillRect(0, 380, 512, 10);
});
const portraitTex = () => ctex("pgPortrait", 256, 320, (g) => {
  g.fillStyle = "#c9a24a"; g.fillRect(0, 0, 256, 320); g.fillStyle = "#3a4a3a"; g.fillRect(22, 22, 212, 276);
  g.fillStyle = "#f7f4ee"; g.beginPath(); g.ellipse(128, 130, 52, 58, 0, 0, 7); g.fill();
  g.fillStyle = "#22324e"; g.fillRect(64, 196, 128, 102); g.fillStyle = "#f4f1ea"; g.fillRect(88, 150, 80, 14);
});
const graveTex = () => ctex("pgGrave", 256, 128, (g) => { g.fillStyle = "#6b4a30"; g.fillRect(0, 0, 256, 128); for (let k = 0; k < 80; k++) { g.fillStyle = k % 2 ? "#7a5638" : "#5a3d26"; g.fillRect((k * 37) % 256, (k * 23) % 128, 5, 4); } });

const quadUp = (x0: number, x1: number, z0: number, z1: number, u: number, v: number, y = 0) => quad(V(x0, y, z1), V(x1, y, z1), V(x1, y, z0), V(x0, y, z0), u, v);
const cyl = (r0: number, r1: number, h: number, n = 16) => { const g = new THREE.CylinderGeometry(r1, r0, h, n); g.translate(0, h / 2, 0); return g; };
const at = (x: number, y: number, z: number) => new THREE.Matrix4().makeTranslation(x, y, z);
const hh = (i: number, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };

const pine = (b: Batch, x: number, z: number, s: number) => {
  b.add(cyl(0.22 * s, 0.16 * s, 1.4 * s, 7), lam("pgBark", () => ({ color: "#5a3a24" })), at(x, 0, z));
  for (const [y, r, h] of [[1.0, 1.7, 2.4], [2.5, 1.3, 2.1], [3.8, 0.9, 1.8]] as const) b.add(new THREE.ConeGeometry(r * s, h * s, 8), lam("pgPine", () => ({ color: "#2f6a44" })), at(x, (y + h / 2) * s, z));
};
const cannon = (b: Batch, x: number, z: number) => {
  const iron = lam("pgIron", () => ({ color: "#2c2f38" })), wood = lam("pgCarriage", () => ({ color: "#7a4a2a" }));
  b.add(boxGeo(V(x - 0.22, 0.25, z - 0.55), V(x + 0.22, 0.5, z + 0.25)), wood);
  b.add(new THREE.CylinderGeometry(0.1, 0.15, 1.3, 12).rotateX(Math.PI / 2), iron, at(x, 0.6, z + 0.25));
  for (const s of [-1, 1]) b.add(new THREE.CylinderGeometry(0.28, 0.28, 0.07, 16).rotateZ(Math.PI / 2), lam("pgWheel", () => ({ color: "#5a3a24" })), at(x + s * 0.27, 0.28, z));
};
const flagPole = (b: Batch, x: number, z: number, h: number, tex: () => THREE.Texture, w = 3, fh = 1.6) => {
  b.add(cyl(0.08, 0.06, h, 8), lam("pgPole", () => ({ color: "#f4f1ea" })), at(x, 0, z));
  const g = new THREE.PlaneGeometry(w, fh, 10, 2), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) p.setZ(i, 0.18 * Math.sin((p.getX(i) / w + 0.5) * Math.PI * 2) * (p.getX(i) / w + 0.5));
  g.computeVertexNormals();
  b.add(g.translate(w / 2, 0, 0), lam("pgFlag" + w + fh + x, () => ({ map: tex(), side: THREE.DoubleSide })), at(x + 0.06, h - fh / 2 - 0.1, z));
};
const SET_FOG: Record<SetName, [string, number, number]> = { isle: ["#c8dcef", 70, 420], berlin: ["#3a2a2a", 30, 120] };

export class World {
  root = new THREE.Group();
  private sets: Record<SetName, THREE.Group> = { isle: new THREE.Group(), berlin: new THREE.Group() };
  private pool = new Pool(); private actors: Actor[] = []; private fxs: Fx[] = [];
  private hemi: THREE.HemisphereLight; private sun: THREE.DirectionalLight;
  private sky: THREE.Mesh; private skyMat: THREE.ShaderMaterial; private disc: THREE.Mesh;
  private fog = new THREE.Fog("#bccbec", 25, 420);
  private sunCache = new Map<number, THREE.Vector3>();
  private ships: THREE.Group[] = []; private grave = new THREE.Group(); private party = new THREE.Group(); private stay = new THREE.Group();
  private water: THREE.MeshLambertMaterial | null = null;
  private frustum = new THREE.Frustum(); private m4 = new THREE.Matrix4(); private v = new THREE.Vector3(); private sph = new THREE.Sphere();

  constructor() {
    const R = this.root;
    for (const k of Object.keys(this.sets) as SetName[]) R.add(this.sets[k]);
    this.skyMat = new THREE.ShaderMaterial({
      uniforms: { c0: { value: new THREE.Color() }, c1: { value: new THREE.Color() }, c2: { value: new THREE.Color() }, c3: { value: new THREE.Color() }, c4: { value: new THREE.Color() }, e: { value: new THREE.Vector4() }, lo: { value: 0 } },
      vertexShader: "varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
      fragmentShader: `uniform vec3 c0, c1, c2, c3, c4; uniform vec4 e; uniform float lo; varying vec3 vP;
        void main(){ float el = asin(clamp(normalize(vP).y, -1.0, 1.0)) + lo;
          vec3 c = mix(c0, c1, smoothstep(0.0, e.x, el)); c = mix(c, c2, smoothstep(e.x, e.y, el));
          c = mix(c, c3, smoothstep(e.y, e.z, el)); c = mix(c, c4, smoothstep(e.z, e.w, el)); gl_FragColor = vec4(c, 1.0); }`,
      side: THREE.BackSide, depthWrite: false, fog: false,
    });
    this.sky = new THREE.Mesh(new THREE.SphereGeometry(1100, 48, 24), this.skyMat);
    this.sky.renderOrder = -1; this.sky.frustumCulled = false; this.sky.layers.set(NOINK); R.add(this.sky);
    this.disc = new THREE.Mesh(new THREE.CircleGeometry(45, 48), new THREE.MeshBasicMaterial({ color: "#ffe0a0", fog: false, depthWrite: false }));
    this.disc.layers.set(NOINK); this.disc.renderOrder = -1; R.add(this.disc);
    this.hemi = new THREE.HemisphereLight("#cfe6ff", "#6c5c8c", 1.1);
    this.sun = new THREE.DirectionalLight("#fff0d6", 2.6);
    this.sun.castShadow = true; this.sun.shadow.mapSize.set(4096, 4096);
    R.add(this.hemi, this.sun, this.sun.target);
    this.buildIsle(); this.buildBerlin();
  }

  private buildIsle() {
    const b = new Batch(), L = this.sets.isle, [ox, , oz] = ISLE;
    // ground: meadow to the shore, a sand slope, the bay
    b.add(quadUp(ox - 300, ox + 300, oz - 400, oz + 6.5, 140, 190, -0.02), lam("pgMeadowM", () => ({ map: meadowTex() })));
    b.add(quad(V(ox - 300, -0.4, oz + 16), V(ox + 300, -0.4, oz + 16), V(ox + 300, 0.0, oz + 6.2), V(ox - 300, 0.0, oz + 6.2), 150, 3), lam("pgSandM", () => ({ map: sandTex() })));
    this.water = lam("pgWater", () => { const m = waveTex(); m.wrapS = m.wrapT = THREE.RepeatWrapping; m.repeat.set(80, 60); return { color: "#2a8fc9", map: m }; }) as THREE.MeshLambertMaterial;
    const wm = new THREE.Mesh(new THREE.PlaneGeometry(900, 700).rotateX(-Math.PI / 2), this.water);
    wm.position.set(ox, -0.12, oz + 360); wm.receiveShadow = true; L.add(wm);
    // far mountains with snow caps
    for (const [x, z, s] of [[-160, -260, 90], [-40, -300, 120], [90, -270, 100], [220, -320, 140], [-260, -330, 110]] as const) {
      b.add(new THREE.ConeGeometry(s, s * 0.8, 9), lam("pgMount", () => ({ color: "#6d7fa6" })), at(ox + x, s * 0.4 - 6, oz + z));
      b.add(new THREE.ConeGeometry(s * 0.3, s * 0.24, 9), lam("pgSnow", () => ({ color: "#f4f6fb" })), at(ox + x, s * 0.8 - 6 - s * 0.12 + 0.5, oz + z));
    }
    // Cutlar's cabin
    const logs = lam("pgLogs", () => ({ color: "#8a5a34" })), roof = lam("pgRoof", () => ({ color: "#5a3a2a" }));
    b.add(boxGeo(V(ox - 9.5, 0, oz - 9), V(ox - 5.5, 2.4, oz - 6)), logs);
    b.add(new THREE.CylinderGeometry(0.01, 2.9, 1.6, 4).rotateY(Math.PI / 4).scale(1.0, 1, 0.78).translate(ox - 7.5, 3.2, oz - 7.5), roof);
    b.add(boxGeo(V(ox - 7.9, 0, oz - 6.02), V(ox - 7.1, 1.7, oz - 5.96)), lam("pgDoor", () => ({ color: "#4a2a1a" })));
    b.add(boxGeo(V(ox - 9.1, 1.0, oz - 6.02), V(ox - 8.4, 1.6, oz - 5.96)), lam("pgWin", () => ({ color: "#ffd98a", emissive: "#ffb43a", emissiveIntensity: 0.4 })));
    b.add(boxGeo(V(ox - 6.4, 2.2, oz - 8.6), V(ox - 5.9, 4.2, oz - 8.1)), lam("pgChim", () => ({ color: "#8a8a92" })));
    // the potato garden: soil, plant rows (gap on the path the pig uses), fence
    b.add(quadUp(ox - 2.2, ox + 3.2, oz - 4.4, oz - 1.0, 3, 2, 0.0), lam("pgSoilM", () => ({ map: soilTex() })));
    for (const z of [-4.0, -3.4, -1.9, -1.35]) for (let x = -1.9; x <= 3.0; x += 0.55) {
      if (Math.abs(x - 0.5) < 0.4 && z > -2) continue;
      b.add(new THREE.IcosahedronGeometry(0.2 + 0.06 * hh(x * 10, z), 0).scale(1, 0.75, 1), lam("pgPlant", () => ({ color: "#4f9a3a" })), at(ox + x, 0.12, oz + z));
    }
    const post = lam("pgPost", () => ({ color: "#9a7448" }));
    for (let x = -2.3; x <= 3.31; x += 0.7) for (const z of [-4.5]) b.add(boxGeo(V(ox + x - 0.04, 0, oz + z - 0.04), V(ox + x + 0.04, 0.8, oz + z + 0.04)), post);
    b.add(boxGeo(V(ox - 2.3, 0.6, oz - 4.52), V(ox + 3.3, 0.66, oz - 4.48)), post);
    for (const x of [-2.3, 3.3]) for (let z = -4.5; z <= -0.9; z += 0.7) b.add(boxGeo(V(ox + x - 0.04, 0, oz + z - 0.04), V(ox + x + 0.04, 0.8, oz + z + 0.04)), post);
    // the two flags on the island
    flagPole(b, ox + 3.9, oz - 6, 7, usFlag); flagPole(b, ox - 2.9, oz - 6, 7, ukFlag);
    // the American cannon line + tents + flag
    for (let k = 0; k < 14; k++) cannon(b, ox + 17 + k * 1.3, oz + 4.6);
    for (let k = 0; k < 28; k++) b.add(new THREE.SphereGeometry(0.28, 8, 6).scale(1.3, 0.6, 0.9), lam("pgBag", () => ({ color: "#c9b48a" })), at(ox + 16.4 + k * 0.67, 0.15, oz + 5.6));
    for (let k = 0; k < 6; k++) b.add(new THREE.CylinderGeometry(0.01, 1.4, 1.6, 4).rotateY(Math.PI / 4).scale(1, 1, 0.9).translate(ox + 18 + k * 3, 0.8, oz - 1.5), lam("pgTent", () => ({ color: "#f1ece0" })));
    flagPole(b, ox + 26, oz + 0.5, 6.5, usFlag, 2.2, 1.2);
    // the long stay: crates, one cannon
    const crate = lam("pgCrate", () => ({ color: "#a8703c" }));
    const sb = new Batch();
    for (const x of [7.5, 8.5]) sb.add(boxGeo(V(ox + x - 0.3, 0, oz + 2.8), V(ox + x + 0.3, 0.34, oz + 3.3)), crate);
    sb.add(cyl(0.05, 0.05, 1.6, 8), post, at(ox + 8, 0, oz + 2.35));
    cannon(sb, ox + 9.6, oz + 2.4);
    sb.build(this.stay); L.add(this.stay);
    // pines: a ring of forest that keeps clear of the action
    const clear = (x: number, z: number) => z > 3 || (x > 14 && x < 38 && z > -5) || Math.hypot(x + 22, z - 2) < 7 || Math.hypot(x - 8, z - 3) < 5 || (x > -11 && x < 8 && z > -11) || (x > 5 && x < 21 && z > -7);
    for (let k = 0; k < 260; k++) {
      const a = hh(k, 1) * Math.PI * 2, r = 9 + hh(k, 2) * 80, x = Math.cos(a) * r, z = Math.sin(a) * r - 6;
      if (clear(x, z)) continue;
      pine(b, ox + x, oz + z, 1.1 + hh(k, 3) * 1.4);
    }
    b.build(L);
    // the fleet
    for (let k = 0; k < SHIPS.length; k++) { const s = makeShip(k % 2 ? "#e9dfc6" : "#f3ead2"); this.ships.push(s); L.add(s); }
    // the grave (after the shot)
    const gb = new Batch();
    gb.add(new THREE.SphereGeometry(0.5, 16, 8).scale(1.1, 0.32, 0.7), lam("pgGraveM", () => ({ map: graveTex() })), at(5.2, 0, -2.5));
    gb.add(boxGeo(V(5.16, 0, -2.99), V(5.24, 0.5, -2.93)), post);
    gb.build(this.grave); this.grave.position.set(ox, 0, oz); L.add(this.grave);
    // the party: a long table, lantern poles and a lantern string (lit by night)
    const pb = new Batch(), cloth = lam("pgCloth", () => ({ color: "#f4efe2" }));
    pb.add(boxGeo(V(-24.2, 0.72, -0.25), V(-19.8, 0.8, 0.55)), cloth);
    pb.add(boxGeo(V(-24.2, 0.4, -0.27), V(-19.8, 0.72, 0.57)), cloth);
    for (let k = 0; k < 4; k++) pb.add(boxGeo(V(-23.6 + k * 1.1, 0, 0.6), V(-23.2 + k * 1.1, 0.34, 1.0)), crate);
    for (let k = 0; k < 6; k++) pb.add(cyl(0.05, 0.06, 0.16, 8), lam("pgMug", () => ({ color: "#d9b65a" })), at(-23.8 + k * 0.75, 0.8, 0.15));
    for (const x of [-25.2, -18.8]) pb.add(cyl(0.05, 0.05, 2.8, 8), post, at(x, 0, 1.2));
    for (let k = 0; k < 7; k++) { const x = -25 + k * 1.0, y = 2.55 - 0.35 * Math.sin((k / 6) * Math.PI); pb.add(new THREE.SphereGeometry(0.11, 10, 8), lam("pgLantern" + (k % 3), () => ({ color: ["#ffb43a", "#ff6a5a", "#ffe08a"][k % 3], emissive: ["#ffb43a", "#ff6a5a", "#ffe08a"][k % 3], emissiveIntensity: 2.2 })), at(x, y, 1.2)); }
    pb.build(this.party); this.party.position.set(ox, 0, oz); L.add(this.party);
  }

  private buildBerlin() {
    const b = new Batch(), B = this.sets.berlin, [bx, , bz] = BERLIN;
    b.add(quadUp(bx - 6, bx + 6, bz - 3, bz + 6, 3, 2, 0), lam("pgFloor", () => ({ map: planksHD() })));
    const wall = lam("pgWallM", () => ({ map: paperTex() }));
    b.add(boxGeo(V(bx - 6, 0, bz - 3.3), V(bx + 6, 5, bz - 3)), wall);
    b.add(boxGeo(V(bx - 6.3, 0, bz - 3.3), V(bx - 6, 5, bz + 6)), wall);
    b.add(boxGeo(V(bx + 6, 0, bz - 3.3), V(bx + 6.3, 5, bz + 6)), wall);
    b.add(boxGeo(V(bx + 1.6, 1.2, bz - 3.02), V(bx + 3.0, 3.2, bz - 2.98)), lam("pgWinB", () => ({ color: "#ffe9b8", emissive: "#ffd98a", emissiveIntensity: 0.9 })));
    b.add(quad(V(bx - 2.6, 1.6, bz - 2.96), V(bx - 1.4, 1.6, bz - 2.96), V(bx - 1.4, 3.1, bz - 2.96), V(bx - 2.6, 3.1, bz - 2.96), 1, 1), lam("pgPortraitM", () => ({ map: portraitTex() })));
    // desk + chair
    const wood = lam("pgDesk", () => ({ color: "#5a3420" }));
    b.add(boxGeo(V(bx - 0.6, 0.72, bz - 0.95), V(bx + 1.0, 0.8, bz - 0.35)), wood);
    b.add(boxGeo(V(bx - 0.55, 0, bz - 0.9), V(bx + 0.95, 0.72, bz - 0.4)), wood);
    b.add(cyl(0.05, 0.06, 0.14, 8), lam("pgInk", () => ({ color: "#1d1a22" })), at(bx + 0.7, 0.8, bz - 0.6));
    // easel for the map
    for (const s of [-1, 1]) b.add(boxGeo(V(bx - 0.85 + s * 0.4 - 0.03, 0, bz - 1.2), V(bx - 0.85 + s * 0.4 + 0.03, 1.75, bz - 1.14)), wood);
    // the imperial flag
    flagPole(b, bx - 2.0, bz - 2.4, 3.6, deFlag, 1.4, 0.95);
    b.add(quadUp(bx - 3, bx + 3, bz - 2.5, bz + 2.5, 1, 1, 0.005), lam("pgRug", () => ({ color: "#2a4a6a" })));
    b.build(B);
  }

  private shotSun(id: number, s: Act, L: LightPreset) {
    let v = this.sunCache.get(id);
    if (v) return v;
    let fx = 0, fz = 0;
    for (let f = s.a; f < s.b; f += 3) { const c = camAt(id, f), x = c.look[0] - c.pos[0], z = c.look[2] - c.pos[2], n = Math.hypot(x, z) || 1; fx += x / n; fz += z / n; }
    const n = Math.hypot(fx, fz) || 1; fx /= n; fz /= n;
    const [azd, eld] = s.sun ?? (s.light === "golden" ? [150, 20] : [L.az, L.el]);
    const az = THREE.MathUtils.degToRad(azd), el = THREE.MathUtils.degToRad(eld);
    const hx = fx * Math.cos(az) - fz * Math.sin(az), hz = fz * Math.cos(az) + fx * Math.sin(az);
    v = new THREE.Vector3(hx * Math.cos(el), Math.sin(el), hz * Math.cos(el)).normalize();
    this.sunCache.set(id, v);
    return v;
  }
  private actor(i: number) { while (this.actors.length <= i) this.actors.push(new Actor(this.root)); return this.actors[i]; }
  private fx(i: number) { while (this.fxs.length <= i) this.fxs.push(new Fx(this.root)); return this.fxs[i]; }

  update(id: number, f: number, cam: THREE.PerspectiveCamera, scene: THREE.Scene) {
    const t = f / FPS, s = ACTS[id - 1], L = LIGHTS[s.light], K = LOOK[s.light];
    const c = camAt(id, f);
    cam.position.set(...c.pos); cam.up.set(0, 1, 0); cam.lookAt(...c.look); cam.rotateZ(c.roll);
    cam.fov = c.fov; cam.near = 0.05; cam.far = 1500; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    cam.layers.enable(NOINK);
    const focus = V(...c.look), dist = cam.position.distanceTo(focus);
    for (const k of Object.keys(this.sets) as SetName[]) this.sets[k].visible = k === s.set;
    this.grave.visible = id >= 6; this.party.visible = id === 10; this.stay.visible = id === 9;
    for (let k = 0; k < this.ships.length; k++) {
      const sh = this.ships[k], on = shipOn(k, t, id);
      sh.visible = on;
      if (on) { sh.position.set(ISLE[0] + (id === 5 ? shipX(k, t) : SHIPS[k][0]), id === 8 ? 0 : 0.08 * Math.sin(t * 1.3 + k), ISLE[2] + SHIPS[k][1]); sh.rotation.set(0, 0, id === 8 ? 0 : 0.015 * Math.sin(t * 1.1 + k)); }
    }
    if (this.water?.map) this.water.map.offset.set((t * 0.004) % 1, (t * 0.01) % 1);
    // ---- light rig ----
    const sunDir = this.shotSun(id, s, L);
    this.hemi.color.set(L.sky); this.hemi.groundColor.set(L.ground); this.hemi.intensity = L.hemiI;
    this.sun.color.set(L.sunCol); this.sun.intensity = L.sunI;
    let Rr = THREE.MathUtils.clamp(dist * 1.15 + 7, 10, 95);
    if (id === 2 || id === 5 || id === 6) Rr = Math.max(Rr, 40);
    if (id === 8) Rr = Math.max(Rr, 16);
    this.sun.position.copy(focus).addScaledVector(sunDir, 220); this.sun.target.position.copy(focus);
    const sc = this.sun.shadow.camera;
    sc.left = -Rr; sc.right = Rr; sc.top = Rr; sc.bottom = -Rr; sc.near = 20; sc.far = 480; sc.updateProjectionMatrix();
    this.sun.shadow.bias = L.bias; this.sun.shadow.normalBias = L.normalBias * (Rr / 12);
    TONE.uLitCol.value.set(...L.lit); TONE.uShadeCol.value.set(...L.shade); TONE.uShadeLift.value.set(...L.lift);
    TONE.uLambert.value = L.lambert; TONE.uSideK.value = L.sideK; TONE.uTerm.value = L.term; TONE.uBounce.value.set(...K.bounce); TONE.uSat.value = K.sat;
    CHAR.uCharTint.value.set(...L.charTint); CHAR.uCharShade.value = L.charShade; CHAR.uGrad.value = L.charGrad;
    CHAR.uBodyGrad.value = L.bodyGrad; CHAR.uSideTint.value.set(...L.sideTint);
    const su = this.skyMat.uniforms;
    K.sky.c.forEach((h, i) => untone(h, su["c" + i].value));
    const e = K.sky.e.map((deg) => THREE.MathUtils.degToRad(deg));
    su.e.value.set(e[1], e[2], e[3], e[4]); su.lo.value = 0;
    this.sky.position.copy(cam.position);
    this.disc.visible = s.light !== "day" && s.set === "isle";
    (this.disc.material as THREE.MeshBasicMaterial).color.set(s.light === "night" ? "#f4f1d8" : "#ffe0a0");
    if (this.disc.visible) { const d = new THREE.Vector3(-sunDir.x, s.light === "night" ? 0.35 : 0.12, -sunDir.z).normalize(); this.disc.position.copy(cam.position).addScaledVector(d, 950); this.disc.lookAt(cam.position); this.disc.scale.setScalar(s.light === "night" ? 0.5 : 1); }
    const sf = SET_FOG[s.set];
    untone(s.set === "berlin" ? sf[0] : s.light === "golden" ? "#f0b48a" : s.light === "night" ? "#2c3a6e" : sf[0], this.fog.color); this.fog.near = sf[1]; this.fog.far = sf[2];
    scene.fog = this.fog; scene.background = null;
    // ---- cast + effects ----
    const right = V(0, 0, 0).setFromMatrixColumn(cam.matrixWorld, 0);
    const st = stage(id, t, { pos: cam.position, right, sun: sunDir });
    this.frustum.setFromProjectionMatrix(this.m4.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse));
    let ai = 0;
    const used: Actor[] = [];
    for (const p of st.places) {
      const sc2 = p.scale ?? 1;
      if (!this.frustum.intersectsSphere(this.sph.set(this.v.set(p.x, p.y + 1.1 * sc2, p.z), 3.5))) continue;
      const a = this.actor(ai++), [w, h, k] = p.size ?? [300, 500, 0.5];
      a.r = this.pool.req(p.key, w, h, k, p.draw);
      a.mesh.visible = true; a.mesh.position.set(p.x, p.y, p.z);
      a.mesh.rotation.set(0, Math.atan2(cam.position.x - p.x, cam.position.z - p.z), p.roll ?? 0);
      a.mesh.scale.set(p.mirror ? -sc2 : sc2, sc2, sc2); a.mesh.castShadow = L.actorShadow;
      used.push(a);
    }
    for (let i = ai; i < this.actors.length; i++) this.actors[i].mesh.visible = false;
    let fi = 0;
    const fused: Fx[] = [];
    for (const p of st.fx) {
      if (!this.frustum.intersectsSphere(this.sph.set(this.v.set(p.x, p.y, p.z), Math.max(p.w, p.h)))) continue;
      const e2 = this.fx(fi++);
      e2.r = this.pool.req(p.key, p.cw, p.ch, 1, p.draw);
      e2.use(!!p.soft); e2.mesh.visible = true; e2.mesh.position.set(p.x, p.y, p.z);
      if (p.flat) e2.mesh.rotation.set(-Math.PI / 2, 0, p.rot ?? 0);
      else { e2.mesh.quaternion.copy(cam.quaternion); e2.mesh.rotateZ(p.rot ?? 0); }
      e2.mesh.scale.set(p.w, p.h, 1);
      fused.push(e2);
    }
    for (let i = fi; i < this.fxs.length; i++) this.fxs[i].mesh.visible = false;
    this.pool.flush();
    for (const a of used) a.bind();
    for (const e3 of fused) e3.bind();
    return focus;
  }
}
export type { V3 };
export const _keepP = P;
