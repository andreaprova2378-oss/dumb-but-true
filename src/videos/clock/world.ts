// "The Clock They Laughed At" world: six sets far apart (workshop, expert hall, sea with ships, globe, road, palace).
// update(id, f, camera) shows the shot's set and poses everything (pure function of id + f).
import * as THREE from "three";
import { Batch, V, lam, boxGeo, quad } from "../bridge/build";
import { ctex, rng, grassHD, planksHD, stoneHD } from "../bridge/paint";
import { LIGHTS, LOOK, LightPreset } from "../bridge/lights";
import { TONE, CHAR, untone } from "../bridge/shade";
import { NOINK } from "../bridge/ink";
import { Pool, Actor, Fx } from "../bridge/cast";
import { FPS, SHOTS, ShotDef, SetName, SHOP, HALL, SEA, GLOBE, ROAD, PALACE, T, camAt, smooth, clamp01, V3 } from "./story";
import { stage } from "./cast";

// ---------------- textures ----------------
const faceTex = () => ctex("ckFace", 512, 512, (g) => {
  g.fillStyle = "#f6efd9"; g.beginPath(); g.arc(256, 256, 250, 0, 7); g.fill();
  g.strokeStyle = "#2a2018"; g.lineWidth = 14; g.beginPath(); g.arc(256, 256, 240, 0, 7); g.stroke();
  g.fillStyle = "#2a2018"; g.font = "700 56px 'DejaVu Serif', serif"; g.textAlign = "center"; g.textBaseline = "middle";
  const R = ["XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI"];
  for (let k = 0; k < 12; k++) { const a = (k / 12) * Math.PI * 2 - Math.PI / 2; g.fillText(R[k], 256 + 180 * Math.cos(a), 256 + 180 * Math.sin(a)); }
});
const hullTex = () => ctex("ckHull", 512, 256, (g) => {
  g.fillStyle = "#5a3620"; g.fillRect(0, 0, 512, 256);
  g.strokeStyle = "rgba(0,0,0,.25)"; g.lineWidth = 3; for (let y = 16; y < 256; y += 22) { g.beginPath(); g.moveTo(0, y); g.lineTo(512, y); g.stroke(); }
});
const marbleTex = () => ctex("ckMarble", 512, 512, (g) => {
  for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) { g.fillStyle = (i + j) % 2 ? "#e9e2d2" : "#3b3a4a"; g.fillRect(i * 64, j * 64, 64, 64); }
});
const curtainTex = () => ctex("ckCurtain", 1024, 512, (g) => {
  for (let x = 0; x < 1024; x++) { const v = 0.5 + 0.5 * Math.sin((x / 1024) * Math.PI * 24); g.fillStyle = `rgb(${Math.round(120 + 60 * v)},${Math.round(24 + 14 * v)},${Math.round(40 + 18 * v)})`; g.fillRect(x, 0, 1, 512); }
});
const windowTex = (key: string, top: string, bot: string) => ctex(key, 256, 512, (g) => {
  const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, top); gr.addColorStop(1, bot); g.fillStyle = gr; g.fillRect(0, 0, 256, 512);
  g.fillStyle = "#3a2a20"; g.fillRect(120, 0, 16, 512); g.fillRect(0, 250, 256, 14); g.fillRect(0, 0, 256, 10); g.fillRect(0, 0, 10, 512); g.fillRect(246, 0, 10, 512);
});
const earthTex = () => ctex("ckEarth", 1024, 512, (g, r) => {
  g.fillStyle = "#2f7fd0"; g.fillRect(0, 0, 1024, 512);
  const blob = (x: number, y: number, s: number, col: string) => { g.fillStyle = col; g.beginPath(); for (let k = 0; k <= 24; k++) { const a = (k / 24) * Math.PI * 2, rr = s * (0.7 + 0.5 * Math.sin(a * 3 + x) * Math.cos(a * 2 + y)); g.lineTo(x + rr * Math.cos(a) * 1.4, y + rr * Math.sin(a)); } g.fill(); };
  for (const [x, y, s] of [[180, 180, 70], [240, 330, 60], [520, 150, 80], [560, 300, 70], [760, 170, 110], [850, 360, 50], [980, 200, 40], [60, 160, 40]]) { blob(x, y, s, "#5fb04a"); blob(x + 10, y - 8, s * 0.5, "#d9c06a"); }
  g.fillStyle = "#f4f6fa"; g.fillRect(0, 0, 1024, 30); g.fillRect(0, 482, 1024, 30);
  void r;
});
const waveTex = () => ctex("ckWaves", 512, 512, (g) => {
  g.fillStyle = "#d8d8d8"; g.fillRect(0, 0, 512, 512);
  g.strokeStyle = "#ffffff"; g.lineWidth = 7; g.lineCap = "round";
  for (let k = 0; k < 40; k++) { const x = (k * 197) % 512, y = (k * 113) % 512; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 22, y - 12, x + 44, y); g.stroke(); }
});
const roadTex = () => ctex("ckRoad", 512, 128, (g) => {
  g.fillStyle = "#4a4a55"; g.fillRect(0, 0, 512, 128);
  g.fillStyle = "#f2e6a0"; for (let x = 0; x < 512; x += 128) g.fillRect(x + 20, 58, 70, 12);
  g.fillStyle = "#e8e8e8"; g.fillRect(0, 4, 512, 6); g.fillRect(0, 118, 512, 6);
});

// ---------------- helpers ----------------
const quadUp = (x0: number, x1: number, z0: number, z1: number, u: number, v: number, y = 0) => quad(V(x0, y, z1), V(x1, y, z1), V(x1, y, z0), V(x0, y, z0), u, v);
const cyl = (r0: number, r1: number, h: number, n = 24) => { const g = new THREE.CylinderGeometry(r1, r0, h, n); g.translate(0, h / 2, 0); return g; };
const at = (x: number, y: number, z: number) => new THREE.Matrix4().makeTranslation(x, y, z);
const atR = (x: number, y: number, z: number, rx = 0, ry = 0, rz = 0) => new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), new THREE.Vector3(1, 1, 1));
const SUN_SHOT: Record<number, { az?: number; el?: number }> = {};
const SET_FOG: Partial<Record<SetName, [string, number, number]>> = { shop: ["#4a3048", 14, 60], hall: ["#d9cfb6", 30, 120], globe: ["#0d1230", 60, 300] };
export const DECK = 2.6;

/** a cartoon square-rigger, bow along +x, deck at y = DECK, keel below the waterline */
export const makeShip = (sailCol = "#f3ead2") => {
  const grp = new THREE.Group(), b = new Batch();
  const sh = new THREE.Shape();
  sh.moveTo(-7, -2); sh.lineTo(4, -2); sh.quadraticCurveTo(6.6, -1.6, 7.6, 0); sh.quadraticCurveTo(6.6, 1.6, 4, 2); sh.lineTo(-7, 2); sh.lineTo(-7, -2);
  const hull = new THREE.ExtrudeGeometry(sh, { depth: DECK + 1.2, bevelEnabled: false }).rotateX(-Math.PI / 2).translate(0, -1.2, 0);
  b.add(hull, lam("ckHull", () => ({ map: hullTex() })));
  const deck = new THREE.ShapeGeometry(sh).rotateX(-Math.PI / 2).scale(0.97, 1, 0.94).translate(0, DECK + 0.01, 0);
  b.add(deck, lam("ckDeck", () => ({ color: "#c99a5e" })));
  for (const s of [-1, 1]) {
    b.add(boxGeo(V(-7, DECK - 0.55, s * 2 - 0.04), V(4, DECK - 0.25, s * 2 + 0.04)), lam("ckBand", () => ({ color: "#e0b64a" })));
    for (let x = -6; x < 3.6; x += 1.4) b.add(boxGeo(V(x, DECK - 1.05, s * 2 - 0.05), V(x + 0.45, DECK - 0.7, s * 2 + 0.05)), lam("ckPort", () => ({ color: "#1d1a22" })));
    b.add(boxGeo(V(-7, DECK, s * 1.92 - 0.06), V(4.2, DECK + 0.45, s * 1.92 + 0.06)), lam("ckRail", () => ({ color: "#7a4a2c" })));
  }
  b.add(boxGeo(V(-7.2, DECK, -2), V(-5.4, DECK + 1.3, 2)), lam("ckHull", () => ({ map: hullTex() }))); // stern castle
  b.add(new THREE.CylinderGeometry(0.12, 0.2, 6, 10).rotateZ(-1.2), lam("ckMast", () => ({ color: "#6b4226" })), at(9.6, DECK + 1.1, 0));
  for (const x of [-3.6, 0.6, 4.2]) {
    const h = x === 0.6 ? 11 : 9;
    b.add(cyl(0.2, 0.15, h, 10), lam("ckMast", () => ({ color: "#6b4226" })), at(x, DECK, 0));
    for (const [y, w, hh] of [[DECK + 2.0, 5.4, 2.8], [DECK + h * 0.62, 4.4, 2.4]] as const) {
      const g = new THREE.PlaneGeometry(w, hh, 8, 4), p = g.attributes.position;
      for (let i = 0; i < p.count; i++) { const u = p.getX(i) / (w / 2), v = p.getY(i) / (hh / 2); p.setZ(i, 0.55 * (1 - u * u) * (1 - 0.3 * v * v)); }
      g.computeVertexNormals();
      b.add(g.rotateY(Math.PI / 2 + 0.35), lam("ckSail" + sailCol, () => ({ color: sailCol, side: THREE.DoubleSide })), at(x + 0.35, y + hh / 2, 0));
      b.add(new THREE.CylinderGeometry(0.07, 0.07, w + 0.6, 8).rotateX(Math.PI / 2).rotateY(0.35), lam("ckMast", () => ({ color: "#6b4226" })), at(x + 0.3, y + hh, 0));
    }
    b.add(new THREE.PlaneGeometry(1.2, 0.6).translate(0.6, 0, 0), lam("ckFlag", () => ({ color: "#d42f2f", side: THREE.DoubleSide })), at(x, DECK + h, 0));
  }
  b.add(boxGeo(V(-7.5, DECK + 1.3, -0.25), V(-7.0, DECK + 1.9, 0.25)), lam("ckLamp", () => ({ color: "#ffd66a", emissive: "#ffb43a", emissiveIntensity: 1 })));
  b.build(grp);
  return grp;
};
/** a tall case clock with a swinging pendulum; origin at its foot, face toward +z */
const makeCaseClock = () => {
  const grp = new THREE.Group(), b = new Batch(), wood = lam("ckCase", () => ({ color: "#7a4422" })), brass = lam("ckBrass", () => ({ color: "#e0b64a" }));
  b.add(boxGeo(V(-0.42, 0, -0.25), V(0.42, 0.5, 0.25)), wood);
  b.add(boxGeo(V(-0.32, 0.5, -0.2), V(0.32, 1.65, 0.2)), wood);
  b.add(boxGeo(V(-0.45, 1.65, -0.27), V(0.45, 2.45, 0.27)), wood);
  b.add(boxGeo(V(-0.5, 2.45, -0.3), V(0.5, 2.6, 0.3)), wood);
  b.add(boxGeo(V(-0.26, 0.62, 0.2), V(0.26, 1.58, 0.205)), lam("ckWin", () => ({ color: "#2a2030" })));
  b.build(grp);
  const face = new THREE.Mesh(new THREE.CircleGeometry(0.34, 40), lam("ckFace", () => ({ map: faceTex() })));
  face.position.set(0, 2.05, 0.28); grp.add(face);
  const pend = new THREE.Group(); pend.position.set(0, 1.62, 0.22);
  const rod = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.8, 0.02).translate(0, -0.4, 0), brass);
  const bob = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 0.03, 24).rotateX(Math.PI / 2).translate(0, -0.82, 0), brass);
  pend.add(rod, bob); grp.add(pend);
  const hands = new THREE.Group(); hands.position.set(0, 2.05, 0.3);
  const hm = lam("ckHand", () => ({ color: "#1d1a22" }));
  const hh = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.16, 0.01).translate(0, 0.08, 0), hm), mh = new THREE.Mesh(new THREE.BoxGeometry(0.02, 0.26, 0.01).translate(0, 0.13, 0), hm);
  hands.add(hh, mh); grp.add(hands);
  for (const m of [face, rod, bob, hh, mh]) { m.castShadow = true; m.receiveShadow = true; }
  return { grp, pend, hh, mh };
};

export class World {
  root = new THREE.Group();
  private sets: Record<SetName, THREE.Group> = { shop: new THREE.Group(), hall: new THREE.Group(), sea: new THREE.Group(), globe: new THREE.Group(), road: new THREE.Group(), palace: new THREE.Group() };
  private pool = new Pool(); private actors: Actor[] = []; private fxs: Fx[] = [];
  private hemi: THREE.HemisphereLight; private sun: THREE.DirectionalLight;
  private sky: THREE.Mesh; private skyMat: THREE.ShaderMaterial; private stars: THREE.Points; private disc: THREE.Mesh;
  private fog = new THREE.Fog("#bccbec", 25, 420);
  private sunCache = new Map<number, THREE.Vector3>();
  private water: THREE.Mesh; private waterMat: THREE.MeshLambertMaterial; private wBase: Float32Array;
  private ship: THREE.Group; private fleet: THREE.Group[] = []; private rocks = new THREE.Group();
  private shopClock: ReturnType<typeof makeCaseClock>; private seaClock: ReturnType<typeof makeCaseClock>;
  private earth: THREE.Mesh;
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
    // stars (night) + sun/moon disc, both ride with the camera
    const r = rng(7), sp: number[] = [];
    for (let i = 0; i < 1400; i++) { const a = r() * Math.PI * 2, el = Math.asin(0.05 + 0.95 * r()); sp.push(900 * Math.cos(el) * Math.cos(a), 900 * Math.sin(el), 900 * Math.cos(el) * Math.sin(a)); }
    const sg = new THREE.BufferGeometry(); sg.setAttribute("position", new THREE.Float32BufferAttribute(sp, 3));
    this.stars = new THREE.Points(sg, new THREE.PointsMaterial({ color: "#fff6d8", size: 2.2, sizeAttenuation: false, fog: false, depthWrite: false }));
    this.stars.layers.set(NOINK); this.stars.renderOrder = -1; this.stars.frustumCulled = false; R.add(this.stars);
    this.disc = new THREE.Mesh(new THREE.CircleGeometry(38, 48), new THREE.MeshBasicMaterial({ color: "#fff4d0", fog: false, depthWrite: false }));
    this.disc.layers.set(NOINK); this.disc.renderOrder = -1; R.add(this.disc);
    this.hemi = new THREE.HemisphereLight("#cfe6ff", "#6c5c8c", 1.1);
    this.sun = new THREE.DirectionalLight("#fff0d6", 2.6);
    this.sun.castShadow = true; this.sun.shadow.mapSize.set(4096, 4096);
    R.add(this.hemi, this.sun, this.sun.target);

    this.buildShop(); this.buildHall(); this.buildPalace(); this.buildRoad();
    // ---- sea ----
    const wg = new THREE.PlaneGeometry(420, 420, 150, 150).rotateX(-Math.PI / 2);
    this.wBase = (wg.attributes.position.array as Float32Array).slice();
    this.waterMat = lam("ckWater", () => { const m = waveTex(); m.wrapS = m.wrapT = THREE.RepeatWrapping; m.repeat.set(60, 60); return { color: "#2a8fc9", map: m }; }) as THREE.MeshLambertMaterial;
    this.water = new THREE.Mesh(wg, this.waterMat); this.water.position.set(SEA[0], 0, SEA[2]); this.water.receiveShadow = true;
    this.water.layers.set(NOINK); this.sets.sea.add(this.water);
    this.ship = makeShip(); this.sets.sea.add(this.ship);
    for (let k = 0; k < 4; k++) { const s = makeShip(k % 2 ? "#e9dfc6" : "#f3ead2"); this.fleet.push(s); this.sets.sea.add(s); }
    const rb = new Batch(), rr = rng(3);
    for (let k = 0; k < 14; k++) { const s = 1.2 + 3 * rr(); rb.add(new THREE.DodecahedronGeometry(s, 0).scale(1, 0.6 + rr() * 0.9, 1), lam("ckRock", () => ({ color: "#4a4a5a" })), at((rr() - 0.5) * 16, -0.5 + s * 0.3, -16 - rr() * 8)); }
    rb.build(this.rocks); this.rocks.position.set(SEA[0], 0, SEA[2]); this.sets.sea.add(this.rocks);
    this.seaClock = makeCaseClock(); this.sets.sea.add(this.seaClock.grp);
    // ---- globe ----
    this.earth = new THREE.Mesh(new THREE.SphereGeometry(4, 64, 32), lam("ckEarth", () => ({ map: earthTex() })));
    this.earth.position.set(...GLOBE); this.earth.rotation.z = 0.41; this.sets.globe.add(this.earth);
    const sunBall = new THREE.Mesh(new THREE.SphereGeometry(3.2, 32, 16), new THREE.MeshBasicMaterial({ color: "#ffd35a", fog: false }));
    sunBall.position.set(GLOBE[0] - 16, GLOBE[1] + 4, GLOBE[2] - 12); this.sets.globe.add(sunBall);
    const space = new THREE.Mesh(new THREE.SphereGeometry(120, 32, 16), new THREE.MeshBasicMaterial({ color: "#0d1230", side: THREE.BackSide, fog: false }));
    space.position.set(...GLOBE); space.layers.set(NOINK); this.sets.globe.add(space);
  }

  private buildShop() {
    const b = new Batch(), L = this.sets.shop;
    b.add(quadUp(-200, 200, -200, 200, 100, 100, -0.03), lam("gGrass", () => ({ map: grassHD(), color: "#7f9a6f" })));
    const wood = lam("shWood", () => ({ color: "#9a6438" })), woodD = lam("shWoodD", () => ({ color: "#6e4426" }));
    const wall = lam("shWall", () => ({ map: stoneHD("shWallHD", ["#b98f6a", "#ad8460", "#c29a74", "#a37a58"], "#7a5a42") }));
    b.add(boxGeo(V(-7, -0.05, -3.4), V(7, 0.04, 8)), lam("shFloor", () => ({ map: planksHD() })));
    b.add(boxGeo(V(-7, 0, -3.7), V(7, 5.2, -3.4), 3), wall);
    b.add(boxGeo(V(-7, 0, -3.7), V(-6.7, 5.2, 6), 3), wall);
    b.add(boxGeo(V(6.7, 0, -3.7), V(7, 5.2, 6), 3), wall);
    // beams
    for (const x of [-4.5, -1.5, 1.5, 4.5]) b.add(boxGeo(V(x - 0.15, 0, -3.38), V(x + 0.15, 5.2, -3.2)), woodD);
    b.add(boxGeo(V(-7, 4.0, -3.38), V(7, 4.3, -3.15)), woodD);
    // workbench behind the hero + tools
    b.add(boxGeo(V(-2.2, 0.92, -1.9), V(2.2, 1.0, -1.0)), wood);
    for (const [x, z] of [[-2.1, -1.85], [2.05, -1.85], [-2.1, -1.1], [2.05, -1.1]]) b.add(boxGeo(V(x, 0, z), V(x + 0.08, 0.92, z + 0.08)), woodD);
    b.add(boxGeo(V(-2.1, 0.3, -1.85), V(2.1, 0.35, -1.05)), woodD);
    const brass = lam("ckBrass", () => ({ color: "#e0b64a" }));
    for (const [x, s] of [[-1.5, 0.5], [-0.6, 0.38], [1.3, 0.44]] as const) {
      b.add(boxGeo(V(x - s / 2, 1.0, -1.7), V(x + s / 2, 1.0 + s, -1.2)), brass);
      b.add(new THREE.CylinderGeometry(s * 0.32, s * 0.32, 0.04, 24).rotateX(Math.PI / 2), lam("ckFace", () => ({ map: faceTex() })), at(x, 1.0 + s * 0.55, -1.18));
    }
    for (let k = 0; k < 6; k++) b.add(new THREE.TorusGeometry(0.08 + 0.03 * k, 0.02, 6, 16), brass, atR(0.3 + k * 0.12, 1.02, -1.4 + (k % 2) * 0.15, Math.PI / 2));
    // wall of clocks
    const rr = rng(11);
    for (let k = 0; k < 16; k++) {
      const x = -6.2 + (k % 8) * 1.55 + rr() * 0.3, y = 2.0 + Math.floor(k / 8) * 1.2 + rr() * 0.3, s = 0.22 + 0.18 * rr();
      if (Math.abs(x - 2.4) < 0.7 && y < 2.9) continue;
      b.add(new THREE.CylinderGeometry(s * 1.12, s * 1.12, 0.08, 24).rotateX(Math.PI / 2), wood, at(x, y, -3.33));
      b.add(new THREE.CircleGeometry(s, 24), lam("ckFace", () => ({ map: faceTex() })), at(x, y, -3.28));
    }
    // shelves of gears + candles
    b.add(boxGeo(V(-6.6, 1.45, -3.4), V(-3.4, 1.52, -3.0)), woodD);
    for (let k = 0; k < 7; k++) b.add(new THREE.TorusGeometry(0.1 + 0.02 * (k % 3), 0.035, 6, 12), brass, atR(-6.3 + k * 0.42, 1.65, -3.2));
    const wax = lam("shWax", () => ({ color: "#f4efe0" })), flame = lam("shFlame", () => ({ color: "#ffd66a", emissive: "#ffb43a", emissiveIntensity: 1.2 }));
    for (const [x, y, z] of [[-1.9, 1.0, -1.25], [1.9, 1.0, -1.3], [-6.0, 1.52, -3.15], [5.5, 0.04, -2.5]] as const) {
      b.add(cyl(0.04, 0.04, 0.22, 10), wax, at(x, y, z));
      b.add(new THREE.SphereGeometry(0.04, 8, 6).scale(1, 1.8, 1), flame, at(x, y + 0.28, z));
    }
    b.add(boxGeo(V(-6.68, 1.6, 1.0), V(-6.66, 3.2, 2.6)), lam("shNightWin", () => ({ map: windowTex("shWinT", "#1b2552", "#4a3a7a") })));
    b.build(L);
    this.shopClock = makeCaseClock(); this.shopClock.grp.position.set(2.4, 0.04, -2.75); L.add(this.shopClock.grp);
  }

  private buildHall() {
    const b = new Batch(), [hx, , hz] = HALL;
    b.add(boxGeo(V(hx - 14, -0.05, hz - 4), V(hx + 14, 0.02, hz + 20)), lam("ckMarble", () => ({ map: marbleTex() })));
    const wall = lam("haWall", () => ({ map: stoneHD("haWallHD", ["#e8dcc4", "#dfd2b7", "#efe5d1", "#d9cbae"], "#b8a98c") }));
    b.add(boxGeo(V(hx - 14, 0, hz - 4.3), V(hx + 14, 9, hz - 4), 3), wall);
    for (const s of [-1, 1]) b.add(boxGeo(V(hx + s * 14 - 0.3, 0, hz - 4), V(hx + s * 14 + 0.3, 9, hz + 20), 3), wall);
    for (let k = -2; k <= 2; k++) {
      const x = hx + k * 4.4;
      b.add(quad(V(x - 1.0, 2.2, hz - 3.98), V(x + 1.0, 2.2, hz - 3.98), V(x + 1.0, 6.6, hz - 3.98), V(x - 1.0, 6.6, hz - 3.98)), lam("haWin", () => ({ map: windowTex("haWinT", "#cfe6ff", "#8fb8e8"), emissive: "#9fc4f0", emissiveIntensity: 0.25 })));
      b.add(boxGeo(V(x + 1.6, 0, hz - 3.95), V(x + 2.3, 8.2, hz - 3.3)), lam("haCol", () => ({ color: "#efe7d6" })));
      b.add(quad(V(x - 1.5, 1.2, hz - 3.9), V(x - 1.05, 1.2, hz - 3.9), V(x - 1.05, 7.4, hz - 3.9), V(x - 1.5, 7.4, hz - 3.9)), lam("ckCurtain", () => ({ map: curtainTex() })));
      b.add(quad(V(x + 1.05, 1.2, hz - 3.9), V(x + 1.5, 1.2, hz - 3.9), V(x + 1.5, 7.4, hz - 3.9), V(x + 1.05, 7.4, hz - 3.9)), lam("ckCurtain", () => ({ map: curtainTex() })));
    }
    // long table of the experts, behind them
    b.add(boxGeo(V(hx - 5, 0.85, hz - 2.4), V(hx + 5, 0.95, hz - 1.4)), lam("haTable", () => ({ color: "#2f6a4a" })));
    b.add(boxGeo(V(hx - 5, 0, hz - 2.3), V(hx + 5, 0.85, hz - 2.2)), lam("shWoodD", () => ({ color: "#6e4426" })));
    // chandelier
    b.add(new THREE.TorusGeometry(1.4, 0.07, 8, 32).rotateX(Math.PI / 2), lam("ckBrass", () => ({ color: "#e0b64a" })), at(hx, 6.4, hz - 0.5));
    for (let k = 0; k < 10; k++) { const a = (k / 10) * Math.PI * 2; b.add(new THREE.SphereGeometry(0.07, 8, 6).scale(1, 1.6, 1), lam("shFlame", () => ({ color: "#ffd66a", emissive: "#ffb43a", emissiveIntensity: 1.2 })), at(hx + 1.4 * Math.cos(a), 6.6, hz - 0.5 + 1.4 * Math.sin(a))); }
    // portraits
    for (const x of [-6.6, 6.6]) { b.add(boxGeo(V(hx + x - 0.8, 3.0, hz - 3.98), V(hx + x + 0.8, 5.0, hz - 3.9)), lam("ckBrass", () => ({ color: "#e0b64a" }))); b.add(boxGeo(V(hx + x - 0.65, 3.15, hz - 3.9), V(hx + x + 0.65, 4.85, hz - 3.86)), lam("haPaint", () => ({ color: "#5a4a6a" }))); }
    b.build(this.sets.hall);
  }

  private buildPalace() {
    const b = new Batch(), [px, , pz] = PALACE;
    b.add(boxGeo(V(px - 12, -0.05, pz - 4), V(px + 12, 0.02, pz + 16)), lam("ckMarble", () => ({ map: marbleTex() })));
    b.add(quadUp(px - 1.4, px + 1.4, pz - 2, pz + 16, 1, 8, 0.03), lam("paCarpet", () => ({ color: "#b0202c" })));
    b.add(boxGeo(V(px - 3, 0, pz - 2), V(px + 3, 0.4, pz + 0.9)), lam("paDais", () => ({ color: "#7a1a2a" })));
    b.add(boxGeo(V(px - 12, 0, pz - 4.3), V(px + 12, 10, pz - 4)), lam("paWall", () => ({ color: "#c43a3a" })));
    b.add(quad(V(px - 4, 0.4, pz - 3.95), V(px + 4, 0.4, pz - 3.95), V(px + 4, 8, pz - 3.95), V(px - 4, 8, pz - 3.95), 2, 1), lam("ckCurtain", () => ({ map: curtainTex() })));
    const gold = lam("paGold", () => ({ color: "#e9b52e" }));
    // throne
    b.add(boxGeo(V(px - 0.75, 0.4, pz - 1.3), V(px + 0.75, 0.95, pz - 0.5)), lam("paSeat", () => ({ color: "#2e4fae" })));
    b.add(boxGeo(V(px - 0.8, 0.4, pz - 1.5), V(px + 0.8, 3.4, pz - 1.25)), gold);
    for (const s of [-1, 1]) b.add(boxGeo(V(px + s * 0.8 - 0.1, 0.4, pz - 1.3), V(px + s * 0.8 + 0.1, 1.3, pz - 0.5)), gold);
    b.add(new THREE.SphereGeometry(0.22, 16, 12), gold, at(px, 3.55, pz - 1.38));
    for (const x of [-7, -4.5, 4.5, 7]) { b.add(cyl(0.45, 0.45, 8, 20), lam("haCol", () => ({ color: "#efe7d6" })), at(px + x, 0, pz - 2.5)); b.add(boxGeo(V(px + x - 0.6, 3, pz - 3.9), V(px + x + 0.6, 7, pz - 3.85)), lam("paBanner", () => ({ color: "#2e4fae" }))); }
    b.build(this.sets.palace);
  }

  private buildRoad() {
    const b = new Batch(), [rx, , rz] = ROAD;
    b.add(quadUp(rx - 150, rx + 150, rz - 150, rz + 150, 75, 75, -0.02), lam("gGrass", () => ({ map: grassHD(), color: "#7f9a6f" })));
    b.add(quadUp(rx - 150, rx + 150, rz - 1.6, rz + 1.6, 60, 1, 0.01), lam("ckRoad", () => ({ map: roadTex() })));
    const r = rng(5);
    for (let k = 0; k < 30; k++) { const x = rx - 60 + k * 4 + r() * 2, z = rz + (k % 2 ? -1 : 1) * (5 + r() * 6), h = 2 + r() * 2; b.add(cyl(0.15, 0.15, h, 8), lam("ckMast", () => ({ color: "#6b4226" })), at(x, 0, z)); b.add(new THREE.IcosahedronGeometry(1 + r() * 0.6, 1), lam("rdLeaf", () => ({ color: "#5fa04a" })), at(x, h + 0.6, z)); }
    for (let k = -6; k <= 8; k += 2) b.add(boxGeo(V(rx + k * 2 - 0.08, 0, rz - 2.2), V(rx + k * 2 + 0.08, 0.9, rz - 2.05)), lam("rdPost", () => ({ color: "#f4f1ea" })));
    b.build(this.sets.road);
  }

  private shotSun(id: number, s: ShotDef, L: LightPreset) {
    let v = this.sunCache.get(id);
    if (v) return v;
    let fx = 0, fz = 0;
    for (let f = s.a; f < s.b; f += 3) { const c = camAt(id, f), x = c.look[0] - c.pos[0], z = c.look[2] - c.pos[2], n = Math.hypot(x, z) || 1; fx += x / n; fz += z / n; }
    const n = Math.hypot(fx, fz) || 1; fx /= n; fz /= n;
    const indoor = s.set === "shop" || s.set === "hall" || s.set === "palace";
    const az = THREE.MathUtils.degToRad(SUN_SHOT[id]?.az ?? (indoor ? 150 : L.az)), el = THREE.MathUtils.degToRad(SUN_SHOT[id]?.el ?? (indoor ? 50 : s.light === "golden" ? 14 : L.el));
    const hx = fx * Math.cos(az) - fz * Math.sin(az), hz = fz * Math.cos(az) + fx * Math.sin(az);
    v = new THREE.Vector3(hx * Math.cos(el), Math.sin(el), hz * Math.cos(el)).normalize();
    this.sunCache.set(id, v);
    return v;
  }
  private actor(i: number) { while (this.actors.length <= i) this.actors.push(new Actor(this.root)); return this.actors[i]; }
  private fx(i: number) { while (this.fxs.length <= i) this.fxs.push(new Fx(this.root)); return this.fxs[i]; }

  /** wave height at world x, z */
  private wave(x: number, z: number, t: number, storm: number) {
    const a = 1 + 2.4 * storm;
    return a * (0.22 * Math.sin(0.23 * x + 1.1 * t) + 0.16 * Math.sin(0.31 * z - 0.9 * t + 1.0) + 0.07 * Math.sin(0.9 * (x + z) + 2.3 * t));
  }

  update(id: number, f: number, cam: THREE.PerspectiveCamera, scene: THREE.Scene) {
    const t = f / FPS, s = SHOTS[id - 1], L = LIGHTS[s.light], K = LOOK[s.light];
    const c = camAt(id, f);
    cam.position.set(...c.pos); cam.up.set(0, 1, 0); cam.lookAt(...c.look); cam.rotateZ(c.roll);
    cam.fov = c.fov; cam.near = 0.05; cam.far = 1500; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    cam.layers.enable(NOINK);
    const focus = V(...c.look), dist = cam.position.distanceTo(focus);
    for (const k of Object.keys(this.sets) as SetName[]) this.sets[k].visible = k === s.set;
    // ---- sea: waves, ships, clock ----
    const storm = id === 22 ? 1 : 0;
    if (s.set === "sea") {
      const p = this.water.geometry.attributes.position, arr = p.array as Float32Array;
      for (let i = 0; i < p.count; i++) arr[i * 3 + 1] = this.wave(this.wBase[i * 3] + SEA[0], this.wBase[i * 3 + 2] + SEA[2], t, storm);
      p.needsUpdate = true; this.water.geometry.computeVertexNormals();
      untone(s.light === "night" ? "#2a4a9a" : s.light === "golden" ? "#4a78c0" : "#2f86c8", this.waterMat.color);
      const deckShot = [5, 6, 7, 13, 14, 15, 19, 22, 23].includes(id);
      this.ship.visible = deckShot || id === 21;
      const roll = id === 19 ? 0.2 * Math.sin(t * 2.4) : storm ? 0.24 * Math.sin(t * 1.9) : 0.035 * Math.sin(t * 1.3);
      const pitch = storm ? 0.1 * Math.sin(t * 1.4 + 1) : 0.015 * Math.sin(t * 0.9);
      this.ship.position.set(SEA[0], this.wave(SEA[0], SEA[2], t, storm) * 0.6 + (id === 21 ? 0 : 0), SEA[2] - (id === 21 ? (t - 47.25) * 1.2 : 0));
      this.ship.rotation.set(roll, id === 21 ? Math.PI / 2 : 0, pitch, "YXZ");
      this.ship.updateMatrixWorld(true);
      this.seaClock.grp.visible = id === 19;
      if (id === 19) {
        this.seaClock.grp.position.copy(this.deckPoint(0.6, 0.6)); this.seaClock.grp.rotation.set(roll, 0, pitch, "YXZ");
        this.seaClock.pend.rotation.z = 0.9 * Math.sin(t * 5.3) + 0.4 * Math.sin(t * 8.1);
        this.seaClock.mh.rotation.z = -t * 9; this.seaClock.hh.rotation.z = t * 5;
      }
      const fleetOn = id === 8 || id === 9;
      this.fleet.forEach((sh, k) => {
        sh.visible = fleetOn;
        if (!fleetOn) return;
        const crash = id === 9 && k === 0, cu = crash ? smooth((t - T.crash) / 1.2) : 0;
        const [px, pz] = (id === 9 ? [[1, -9], [-5, 2], [5, 6], [-2, 14]] : [[3, -30], [-3, -18], [3, -6], [-3, 6]])[k];
        sh.position.set(SEA[0] + px, this.wave(SEA[0] + px, SEA[2] + pz, t, 0) * 0.5 - cu * 1.2, SEA[2] + pz - (id === 8 ? (t - 16.4) * 1.5 : crash ? Math.min(t - 19, 0.05) * 3 : 0));
        sh.rotation.set(0.03 * Math.sin(t + k) + cu * 0.32, Math.PI / 2, 0.02 * Math.sin(t * 0.8 + k) - cu * 0.12, "YXZ");
      });
      this.rocks.visible = id === 9;
    }
    // ---- workshop clock pendulum (steady) ----
    if (s.set === "shop") { const a = Math.sin(t * Math.PI); this.shopClock.pend.rotation.z = 0.22 * a; this.shopClock.mh.rotation.z = -t * 0.3; this.shopClock.hh.rotation.z = -t * 0.03; }
    // ---- globe spin ----
    if (s.set === "globe") this.earth.rotation.y = t * 0.9;
    // ---- light rig ----
    const sunDir = this.shotSun(id, s, L);
    this.hemi.color.set(L.sky); this.hemi.groundColor.set(L.ground); this.hemi.intensity = L.hemiI * (s.set === "shop" ? 1.25 : 1);
    this.sun.color.set(L.sunCol); this.sun.intensity = L.sunI * (s.set === "shop" ? 0.85 : 1);
    let Rr = THREE.MathUtils.clamp(dist * 1.15 + 7, 10, 95);
    if (s.set === "sea") Rr = Math.max(Rr, id === 8 || id === 9 ? 45 : 22);
    this.sun.position.copy(focus).addScaledVector(sunDir, 220); this.sun.target.position.copy(focus);
    const sc = this.sun.shadow.camera;
    sc.left = -Rr; sc.right = Rr; sc.top = Rr; sc.bottom = -Rr; sc.near = 20; sc.far = 480; sc.updateProjectionMatrix();
    this.sun.shadow.bias = L.bias; this.sun.shadow.normalBias = L.normalBias * (Rr / 12);
    TONE.uLitCol.value.set(...L.lit); TONE.uShadeCol.value.set(...L.shade); TONE.uShadeLift.value.set(...L.lift);
    TONE.uLambert.value = L.lambert; TONE.uSideK.value = L.sideK; TONE.uTerm.value = L.term; TONE.uBounce.value.set(...K.bounce); TONE.uSat.value = K.sat;
    CHAR.uCharTint.value.set(...L.charTint); CHAR.uCharShade.value = L.charShade; CHAR.uGrad.value = L.charGrad;
    CHAR.uBodyGrad.value = L.bodyGrad; CHAR.uSideTint.value.set(...L.sideTint);
    // ---- sky, stars, sun/moon disc, fog ----
    const su = this.skyMat.uniforms;
    K.sky.c.forEach((h, i) => untone(h, su["c" + i].value));
    const e = K.sky.e.map((deg) => THREE.MathUtils.degToRad(deg));
    su.e.value.set(e[1], e[2], e[3], e[4]); su.lo.value = 0;
    this.sky.position.copy(cam.position); this.stars.position.copy(cam.position);
    this.stars.visible = s.light === "night" && (s.set === "sea" || s.set === "globe") && id !== 8 && id !== 9;
    const showDisc = (s.set === "sea" || s.set === "road") && s.light !== "day";
    this.disc.visible = showDisc;
    if (showDisc) {
      const d = s.light === "night" ? new THREE.Vector3(-0.35, 0.45, -1).normalize() : sunDir.clone().setY(0.1).normalize();
      if (s.light === "golden") { const fwd = new THREE.Vector3(c.look[0] - c.pos[0], 0, c.look[2] - c.pos[2]).normalize(); d.set(fwd.x, 0.12, fwd.z).normalize(); }
      this.disc.position.copy(cam.position).addScaledVector(d, 950); this.disc.lookAt(cam.position);
      (this.disc.material as THREE.MeshBasicMaterial).color.set(s.light === "night" ? "#f4f1d8" : "#ffe0a0");
    }
    const sf = SET_FOG[s.set];
    if (sf) { untone(sf[0], this.fog.color); this.fog.near = sf[1]; this.fog.far = sf[2]; }
    else { untone(L.fog, this.fog.color); this.fog.near = L.fogNear; this.fog.far = L.fogFar; }
    if (id === 8 || id === 9) { untone("#3a4878", this.fog.color); this.fog.near = 8; this.fog.far = 70; }
    scene.fog = this.fog; scene.background = null;
    // ---- cast + effects ----
    const right = V(0, 0, 0).setFromMatrixColumn(cam.matrixWorld, 0);
    const st = stage(id, t, { pos: cam.position, right, sun: sunDir, deck: (x: number, z: number) => this.deckPoint(x, z).toArray() as V3, roll: this.ship.rotation.x });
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
    void clamp01;
    return focus;
  }
  /** world point on the main ship's deck from deck-local x (along the keel) and z (across) */
  private deckPoint(x: number, z: number) { return new THREE.Vector3(x, DECK, z).applyMatrix4(this.ship.matrixWorld); }
}
export type { V3 };
