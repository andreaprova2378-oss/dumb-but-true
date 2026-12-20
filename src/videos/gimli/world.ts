// The Gimli world: one three.js scene with six sets far apart (sky, apron, cockpit, pizza shop, Gimli race track,
// glider sky). update(id, f, camera) shows the shot's set and poses everything (pure function of id + f).
// Look pipeline (two-tone materials, ink, lens blur, grade) is the bridge short's, imported from ../bridge.
import * as THREE from "three";
import { Batch, V, lam, boxGeo, quad } from "../bridge/build";
import { ctex, rng, grassHD, cloudHD } from "../bridge/paint";
import { LIGHTS, LOOK, LightPreset } from "../bridge/lights";
import { TONE, CHAR, twoTone, untone } from "../bridge/shade";
import { NOINK } from "../bridge/ink";
import { Pool, Actor, Fx } from "../bridge/cast";
import { FPS, SHOTS, ShotDef, SetName, SKY_Y, COCKPIT, PIZZA, TRACK, T, camAt, planeTrack, gliderDrop, gliderPos, smooth, clamp01, V3 } from "./story";
import { stage } from "./cast";

// ---------------- textures ----------------
const RED = "#c8202f";
/** fuselage skin, u = around (0 = top), v = along (0 = nose); 1 texel row per ~2.3 cm */
const skinTex = () => ctex("gimliSkin", 1024, 2048, (g) => {
  const W = 1024, H = 2048, L = 48;
  g.fillStyle = "#f4f2ee"; g.fillRect(0, 0, W, H);
  // light grey belly
  g.fillStyle = "#c9ced6"; g.fillRect(W * 0.36, 0, W * 0.28, H);
  // red cheatline under the windows, both sides
  for (const c of [0.262, 0.738]) { g.fillStyle = RED; g.fillRect(W * (c - 0.018), H * 0.03, W * 0.036, H * 0.9); }
  // cabin windows: dark rounded slots every 0.53 m from 7 m to 40 m
  g.fillStyle = "#26324a";
  for (const c of [0.222, 0.778]) for (let y = 7; y < 40; y += 0.53) {
    const cy = (y / L) * H, cx = c * W;
    g.beginPath(); g.ellipse(cx, cy, 7, 11, 0, 0, Math.PI * 2); g.fill();
  }
  // doors
  g.strokeStyle = "#8b8f98"; g.lineWidth = 3;
  for (const c of [0.222, 0.778]) for (const y of [5.6, 20.5, 40.8]) g.strokeRect(c * W - 16, (y / L) * H - 22, 32, 44);
  // cockpit windows
  g.fillStyle = "#1c2438";
  for (const [c0, c1] of [[0.11, 0.2], [0.8, 0.89], [0.02, 0.1], [0.9, 0.98]]) g.fillRect(c0 * W, (2.15 / L) * H, (c1 - c0) * W, (0.55 / L) * H);
});
const tarmacTex = () => ctex("gimliTarmac", 1024, 1024, (g, r) => {
  g.fillStyle = "#9a9ca2"; g.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 2400; i++) { g.fillStyle = `rgba(${r() < 0.5 ? "60,62,70" : "190,192,198"},${0.05 + 0.08 * r()})`; g.fillRect(r() * 1024, r() * 1024, 3 + 8 * r(), 3 + 8 * r()); }
  g.strokeStyle = "#7d7f86"; g.lineWidth = 4;
  for (let k = 0; k <= 4; k++) { g.beginPath(); g.moveTo(0, k * 256); g.lineTo(1024, k * 256); g.stroke(); g.beginPath(); g.moveTo(k * 256, 0); g.lineTo(k * 256, 1024); g.stroke(); }
});
const asphaltTex = () => ctex("gimliAsphalt", 512, 512, (g, r) => {
  g.fillStyle = "#55575e"; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 1400; i++) { g.fillStyle = `rgba(${r() < 0.5 ? "35,36,42" : "120,122,130"},${0.08 + 0.1 * r()})`; g.fillRect(r() * 512, r() * 512, 2 + 5 * r(), 2 + 5 * r()); }
});
const facadeTex = (key: string, wall: string, glass: string) => ctex(key, 1024, 512, (g) => {
  g.fillStyle = wall; g.fillRect(0, 0, 1024, 512);
  g.fillStyle = glass;
  for (let x = 40; x < 1000; x += 120) g.fillRect(x, 120, 80, 220);
  g.fillStyle = "rgba(255,255,255,0.35)";
  for (let x = 40; x < 1000; x += 120) g.fillRect(x + 8, 130, 16, 200);
});
const boxTex = () => ctex("pizzaBox", 256, 256, (g) => {
  g.fillStyle = "#e9cfa2"; g.fillRect(0, 0, 256, 256);
  g.fillStyle = "#c0353a"; g.beginPath(); g.arc(128, 128, 60, 0, Math.PI * 2); g.fill();
  g.fillStyle = "#e9cfa2"; g.beginPath(); g.arc(128, 128, 34, 0, Math.PI * 2); g.fill();
});

// ---------------- the jet ----------------
type Jet = { root: THREE.Group; fans: THREE.Object3D[]; nose: THREE.Object3D; gear: THREE.Object3D[] };
const makeJet = (): Jet => {
  const root = new THREE.Group(), fanList: THREE.Object3D[] = [], gearList: THREE.Object3D[] = [];
  const white = lam("jetSkin", () => ({ map: skinTex() }));
  const plain = lam("jetWhite", () => ({ color: "#f2f0ec" }));
  const red = lam("jetRed", () => ({ color: RED }));
  const grey = lam("jetGrey", () => ({ color: "#aeb3bb" }));
  const dark = lam("jetDark", () => ({ color: "#2c3038" }));
  const tyre = lam("jetTyre", () => ({ color: "#2a2a30" }));
  const add = (g: THREE.BufferGeometry, m: THREE.Material, parent: THREE.Object3D = root) => {
    const mesh = new THREE.Mesh(g, m); mesh.castShadow = true; mesh.receiveShadow = true; parent.add(mesh); return mesh;
  };
  // fuselage: lathe along y (0 = nose), 0.5 m steps so v is proportional to length
  const L = 48, prof: THREE.Vector2[] = [];
  for (let y = 0; y <= L + 0.001; y += 0.5) {
    let r = 2.55;
    if (y < 6) r = 2.55 * Math.sqrt(1 - ((6 - y) / 6) ** 2.2);
    if (y > 37) r = 2.55 - (2.55 - 0.35) * ((y - 37) / 11) ** 1.5;
    prof.push(new THREE.Vector2(Math.max(0.02, r), y));
  }
  const fus = new THREE.LatheGeometry(prof, 48);
  fus.rotateX(-Math.PI / 2); fus.translate(0, 0, 24); // nose at z = +24, tail at z = -24
  add(fus, white);
  // wings (planform in x-z, extruded 0.32 m thick), 6 deg dihedral
  const wingShape = (span: number, rootLE: number, rootTE: number, tipLE: number, tipTE: number, x0: number) => {
    const s = new THREE.Shape();
    s.moveTo(x0, rootLE); s.lineTo(span, tipLE); s.lineTo(span, tipTE); s.lineTo(x0, rootTE); s.closePath();
    const g = new THREE.ExtrudeGeometry(s, { depth: 0.32, bevelEnabled: false });
    g.rotateX(Math.PI / 2); // shape y -> -z... keep sign below
    return g;
  };
  for (const side of [-1, 1]) {
    const g = wingShape(23.8, -4, 5, 9, 12, 1.8); // after rotateX: z = -shape.y
    g.translate(0, -1.2, 0);
    if (side < 0) { g.scale(-1, 1, 1); }
    const m = add(g, plain);
    m.rotation.z = side * THREE.MathUtils.degToRad(6);
    // engine under the wing
    const eng = new THREE.Group(); eng.position.set(side * 7.8, -2.55, 6.2); root.add(eng);
    const nac = new THREE.CylinderGeometry(1.35, 1.15, 4.8, 28, 1, true); nac.rotateX(Math.PI / 2);
    add(nac, grey, eng);
    const lip = new THREE.TorusGeometry(1.3, 0.12, 8, 28); lip.translate(0, 0, 2.4); add(lip, plain, eng);
    const core = new THREE.CylinderGeometry(0.6, 0.35, 1.6, 16); core.rotateX(Math.PI / 2); core.translate(0, 0, -3.0); add(core, dark, eng);
    const back = new THREE.CircleGeometry(1.2, 24); back.rotateY(Math.PI); back.translate(0, 0, -2.38); add(back, dark, eng);
    const inlet = new THREE.CircleGeometry(1.25, 28); inlet.translate(0, 0, 1.9); add(inlet, dark, eng);
    const fan = new THREE.Group(); fan.position.set(0, 0, 1.95); eng.add(fan); fanList.push(fan);
    const spin = new THREE.ConeGeometry(0.32, 0.6, 16); spin.rotateX(Math.PI / 2); spin.translate(0, 0, 0.25); add(spin, plain, fan);
    for (let k = 0; k < 8; k++) {
      const bl = new THREE.BoxGeometry(0.16, 1.15, 0.04); bl.translate(0, 0.62, 0); bl.rotateZ((k * Math.PI) / 4);
      add(bl, grey, fan);
    }
    const pylon = boxGeo(V(-0.18, 0.9, 0), V(0.18, 2.0, 4.2)); add(pylon, plain, eng);
    // main gear
    const mg = new THREE.Group(); mg.position.set(side * 3.6, -2.3, -1.5); root.add(mg); gearList.push(mg);
    add(boxGeo(V(-0.12, -2.0, -0.12), V(0.12, 0, 0.12)), grey, mg);
    for (const dz of [-0.7, 0.7]) for (const dx of [-0.35, 0.35]) {
      const w = new THREE.CylinderGeometry(0.58, 0.58, 0.36, 20); w.rotateZ(Math.PI / 2); w.translate(dx, -2.0, dz); add(w, tyre, mg);
    }
    // horizontal stabiliser
    const hs = wingShape(8.4, -1.5, 3.6, 2.6, 4.6, 0.8); hs.translate(0, 0.8, -19.5);
    if (side < 0) hs.scale(-1, 1, 1);
    const hm = add(hs, plain); hm.rotation.z = side * THREE.MathUtils.degToRad(7);
  }
  // vertical fin (red), in the y-z plane
  const fin = new THREE.Shape();
  fin.moveTo(-16.5, 1.6); fin.lineTo(-23.2, 10.5); fin.lineTo(-25.6, 10.5); fin.lineTo(-24.4, 1.4); fin.closePath();
  const fg = new THREE.ExtrudeGeometry(fin, { depth: 0.3, bevelEnabled: false });
  fg.rotateY(-Math.PI / 2); fg.translate(-0.15, 0, 0); // shape x -> z
  add(fg, red);
  // nose gear (collapses)
  const nose = new THREE.Group(); nose.position.set(0, -2.3, 19.5); root.add(nose);
  add(boxGeo(V(-0.1, -2.0, -0.1), V(0.1, 0, 0.1)), grey, nose);
  for (const dx of [-0.25, 0.25]) { const w = new THREE.CylinderGeometry(0.45, 0.45, 0.3, 18); w.rotateZ(Math.PI / 2); w.translate(dx, -2.0, 0); add(w, tyre, nose); }
  return { root, fans: fanList, nose, gear: gearList };
};
/** wheels-on-ground height of the fuselage centre */
const JET_Y = 4.9;

const makeGlider = () => {
  const g = new THREE.Group(), w = lam("glider", () => ({ color: "#f6f6f2" })), c = lam("canopy", () => ({ color: "#4e6f9a" }));
  const body = new THREE.CylinderGeometry(0.35, 0.08, 7, 14); body.rotateX(Math.PI / 2);
  const nose = new THREE.SphereGeometry(0.42, 14, 10); nose.scale(1, 1, 1.8); nose.translate(0, 0, 3.4);
  const can = new THREE.SphereGeometry(0.36, 14, 10); can.scale(1, 0.8, 2.0); can.translate(0, 0.3, 2.4);
  const wing = boxGeo(V(-8.5, 0.1, 0.6), V(8.5, 0.22, 1.7));
  const tail = boxGeo(V(-1.6, 0.6, -3.6), V(1.6, 0.7, -3.0)), fin = boxGeo(V(-0.06, 0, -3.7), V(0.06, 1.5, -2.9));
  for (const [geo, m] of [[body, w], [nose, w], [can, c], [wing, w], [tail, w], [fin, w]] as const) { const mm = new THREE.Mesh(geo, m); mm.castShadow = true; g.add(mm); }
  return g;
};

// ---------------- helpers ----------------
const quadUp = (x0: number, x1: number, z0: number, z1: number, u: number, v: number, y = 0) => quad(V(x0, y, z1), V(x1, y, z1), V(x1, y, z0), V(x0, y, z0), u, v);
const SUN_SHOT: Record<number, { az?: number; el?: number }> = { 19: { az: 100, el: 40 }, 20: { az: 120, el: 40 } };

export class World {
  root = new THREE.Group();
  private sets: Record<SetName, THREE.Group> = { sky: new THREE.Group(), apron: new THREE.Group(), cockpit: new THREE.Group(), pizza: new THREE.Group(), track: new THREE.Group(), glider: new THREE.Group() };
  private ground = new THREE.Group();
  private pool = new Pool();
  private actors: Actor[] = [];
  private fxs: Fx[] = [];
  private hemi: THREE.HemisphereLight; private sun: THREE.DirectionalLight;
  private sky: THREE.Mesh; private skyMat: THREE.ShaderMaterial;
  private fog = new THREE.Fog("#bccbec", 25, 420);
  private sunCache = new Map<number, THREE.Vector3>();
  private skyJet: Jet; private apronJet: Jet; private trackJet: Jet; private glider: THREE.Group;
  private deck: { m: THREE.Mesh; x: number; y: number; z: number }[] = [];
  private cloudMaps: Record<"day" | "golden", THREE.Texture[]>;
  private screens: THREE.MeshBasicMaterial[] = []; private alarm: THREE.MeshBasicMaterial;
  private frustum = new THREE.Frustum(); private m4 = new THREE.Matrix4(); private v = new THREE.Vector3(); private sph = new THREE.Sphere();

  constructor() {
    const R = this.root;
    for (const k of Object.keys(this.sets) as SetName[]) R.add(this.sets[k]);
    R.add(this.ground);
    // ---- sky dome + lights (as the bridge short) ----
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
    this.hemi = new THREE.HemisphereLight("#cfe6ff", "#6c5c8c", 1.1);
    this.sun = new THREE.DirectionalLight("#fff0d6", 2.6);
    this.sun.castShadow = true; this.sun.shadow.mapSize.set(4096, 4096);
    R.add(this.hemi, this.sun, this.sun.target);
    this.cloudMaps = { day: [0, 1, 2, 3].map((k) => cloudHD(k, LOOK.day.cloud)), golden: [0, 1, 2, 3].map((k) => cloudHD(k, LOOK.golden.cloud)) };

    // ---- ground for every ground set: grass everywhere, tarmac apron, the Gimli drag strip ----
    const b = new Batch();
    const grass = lam("gGrass", () => ({ map: grassHD(), color: "#a9ba8f" }));
    const tarmac = lam("gTarmac", () => ({ map: tarmacTex() }));
    const asphalt = lam("gAsphalt", () => ({ map: asphaltTex() }));
    const paintW = lam("gPaint", () => ({ color: "#f3f1ea" }));
    const paintY = lam("gPaintY", () => ({ color: "#efc23a" }));
    b.add(quadUp(-1500, 1500, -1500, 3000, 750, 1125), grass);
    b.add(quadUp(-90, 70, -70, 90, 16, 16, 0.01), tarmac);
    for (let z = -60; z < 80; z += 6) b.add(quadUp(-0.15, 0.15, z, z + 3.5, 1, 1, 0.02), paintY); // apron taxi line
    // terminal building (left of the apron)
    const term = lam("gTerm", () => ({ map: facadeTex("gTermF", "#d8d2c4", "#3a4b66") }));
    const termRoof = lam("gTermRoof", () => ({ color: "#8f8a82" }));
    b.add(boxGeo(V(-80, 0, -40), V(-22, 9, 22), 9), term);
    b.add(boxGeo(V(-81, 9, -41), V(-21, 9.6, 23)), termRoof);
    // track set: strip, centre dashes, guard rails, start lights, tents, parked cars
    const [tx, , tz] = TRACK;
    b.add(quadUp(tx - 16, tx + 16, tz - 420, tz + 900, 4, 165, 0.015), asphalt);
    for (let z = -400; z < 880; z += 14) b.add(quadUp(tx - 0.2, tx + 0.2, tz + z, tz + z + 7, 1, 1, 0.025), paintW);
    for (const s of [-1, 1]) {
      const rail = lam("gRail", () => ({ color: "#d9dbe0" })), post = lam("gPost", () => ({ color: "#6d7078" }));
      b.add(boxGeo(V(tx + s * 18 - 0.06, 0.55, tz - 400), V(tx + s * 18 + 0.06, 0.85, tz + 300)), rail);
      for (let z = -400; z < 300; z += 4) b.add(boxGeo(V(tx + s * 18 - 0.06, 0, tz + z - 0.06), V(tx + s * 18 + 0.06, 0.85, tz + z + 0.06)), post);
    }
    const tentCols = ["#d6453c", "#2f74c0", "#efb72f", "#3f9a57"];
    for (let i = 0; i < 6; i++) {
      const x = tx + 30 + (i % 2) * 7, z = tz - 95 + i * 9, m = lam("gTent" + (i % 4), () => ({ color: tentCols[i % 4] }));
      const roof = new THREE.ConeGeometry(3.2, 1.8, 4); roof.rotateY(Math.PI / 4);
      b.add(roof, m, new THREE.Matrix4().makeTranslation(x, 3.1, z));
      for (const [dx, dz] of [[-2, -2], [2, -2], [-2, 2], [2, 2]]) b.add(boxGeo(V(x + dx - 0.05, 0, z + dz - 0.05), V(x + dx + 0.05, 2.2, z + dz + 0.05)), lam("gPost", () => ({ color: "#6d7078" })));
    }
    const carCols = ["#d33a2f", "#2e6fbe", "#f0c23a", "#3b9b5a", "#e57d2b", "#8a4fbf"];
    const car = (x: number, z: number, yaw: number, col: string) => {
      const m = lam("gCar" + col, () => ({ color: col })), gl = lam("gGlass", () => ({ color: "#3b4a63" })), ty = lam("jetTyre", () => ({ color: "#2a2a30" }));
      const mtx = new THREE.Matrix4().makeRotationY(yaw).setPosition(x, 0, z);
      b.add(boxGeo(V(-0.9, 0.35, -2.1), V(0.9, 1.0, 2.1)), m, mtx);
      b.add(boxGeo(V(-0.8, 1.0, -1.0), V(0.8, 1.5, 0.9)), gl, mtx);
      for (const [wx, wz] of [[-0.9, -1.3], [0.9, -1.3], [-0.9, 1.3], [0.9, 1.3]]) {
        const w = new THREE.CylinderGeometry(0.36, 0.36, 0.28, 14); w.rotateZ(Math.PI / 2); w.translate(wx, 0.36, wz); b.add(w, ty, mtx);
      }
    };
    for (let i = 0; i < 6; i++) car(tx + 44, tz - 100 + i * 6, Math.PI / 2, carCols[i]);
    car(tx - 5, tz - 125, 0, "#d33a2f"); car(tx + 5, tz - 125, 0, "#2e6fbe"); // drag racers on the strip, far end
    b.build(this.ground);

    // ---- apron set: parked jet, fuel truck, boarding stairs ----
    this.apronJet = makeJet(); this.apronJet.root.position.set(0, JET_Y, 0); this.sets.apron.add(this.apronJet.root);
    const ab = new Batch();
    const truckBody = lam("gTruck", () => ({ color: "#e4ac2c" })), tank = lam("gTank", () => ({ color: "#e9e6df" })), glass = lam("gGlass", () => ({ color: "#3b4a63" }));
    const ty = lam("jetTyre", () => ({ color: "#2a2a30" }));
    ab.add(boxGeo(V(15.6, 0.6, 13), V(18.4, 3.0, 15.6)), truckBody);
    ab.add(boxGeo(V(15.7, 2.0, 15.55), V(18.3, 2.8, 15.65)), glass);
    const tg = new THREE.CylinderGeometry(1.3, 1.3, 7.5, 24); tg.rotateX(Math.PI / 2); ab.add(tg, tank, new THREE.Matrix4().makeTranslation(17, 2.1, 8.8));
    for (const z of [6, 11.5, 14.6]) for (const x of [15.5, 18.5]) { const w = new THREE.CylinderGeometry(0.55, 0.55, 0.4, 16); w.rotateZ(Math.PI / 2); w.translate(x, 0.55, z); ab.add(w, ty); }
    const hose = lam("gHose", () => ({ color: "#26282e" }));
    ab.add(boxGeo(V(9.5, 0.1, 6.5), V(15.6, 0.25, 6.7)), hose);
    // boarding stairs at the front left door
    const stair = lam("gStair", () => ({ color: "#d7dade" }));
    for (let k = 0; k < 12; k++) ab.add(boxGeo(V(-6.6 - k * 0.45, k * 0.33, 17.2), V(-5.6 - k * 0.45, k * 0.33 + 0.33, 18.8)), stair);
    ab.add(boxGeo(V(-3.6, 3.9, 17.2), V(-2.4, 4.0, 18.8)), stair);
    ab.build(this.sets.apron);

    // ---- cockpit set (open-roof studio): floor, back wall, seats, panel with screens and the alarm lamp ----
    const cb = new Batch(), [cx, , cz] = COCKPIT;
    const wallM = lam("gCkWall", () => ({ color: "#8a93a3" })), panelM = lam("gCkPanel", () => ({ color: "#3a3f4a" })), seatM = lam("gSeat", () => ({ color: "#2f3d66" }));
    cb.add(boxGeo(V(cx - 3, 0, cz - 3), V(cx + 3, 0.03, cz + 3)), lam("gCkFloor", () => ({ color: "#4a4f5a" })));
    cb.add(boxGeo(V(cx - 3, 0, cz - 2.3), V(cx + 3, 3.2, cz - 2.0)), wallM);
    for (const s of [-1, 1]) {
      cb.add(boxGeo(V(cx + s * 0.6 - 0.32, 0, cz - 1.4), V(cx + s * 0.6 + 0.32, 0.5, cz - 0.8)), seatM);
      cb.add(boxGeo(V(cx + s * 0.6 - 0.3, 0.5, cz - 1.45), V(cx + s * 0.6 + 0.3, 0.95, cz - 1.25)), seatM);
      cb.add(boxGeo(V(cx + s * 2.0 - 0.15, 0, cz - 2.0), V(cx + s * 2.0 + 0.15, 2.6, cz + 0.6)), wallM);
    }
    cb.add(boxGeo(V(cx - 1.5, 0, cz - 0.1), V(cx + 1.5, 1.0, cz + 0.45)), panelM);
    const top = quad(V(cx - 1.5, 1.0, cz - 0.1), V(cx + 1.5, 1.0, cz - 0.1), V(cx + 1.5, 1.22, cz + 0.45), V(cx - 1.5, 1.22, cz + 0.45));
    cb.add(top, panelM);
    cb.build(this.sets.cockpit);
    // screens: emissive quads on the sloped top
    const scrCols = ["#3fd07a", "#47a8f0", "#47a8f0", "#3fd07a"];
    [-1.05, -0.45, 0.45, 1.05].forEach((x, i) => {
      const m = new THREE.MeshBasicMaterial({ color: scrCols[i], fog: false });
      this.screens.push(m);
      const g = quad(V(cx + x - 0.22, 1.03, cz + 0.0), V(cx + x + 0.22, 1.03, cz + 0.0), V(cx + x + 0.22, 1.18, cz + 0.33), V(cx + x - 0.22, 1.18, cz + 0.33));
      const mesh = new THREE.Mesh(g, m); mesh.position.y = 0.012; this.sets.cockpit.add(mesh);
    });
    this.alarm = new THREE.MeshBasicMaterial({ color: "#5a1414", fog: false });
    const lamp = new THREE.Mesh(new THREE.SphereGeometry(0.09, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2), this.alarm);
    lamp.position.set(cx, 1.12, cz + 0.2); this.sets.cockpit.add(lamp);

    // ---- pizza shop set ----
    const pb = new Batch(), [px, , pz] = PIZZA;
    pb.add(boxGeo(V(px - 6, 0, pz - 3.2), V(px + 6, 4.5, pz - 2.9)), lam("gPzWall", () => ({ color: "#e7d4a6" })));
    pb.add(boxGeo(V(px - 6, 2.6, pz - 2.95), V(px + 6, 3.0, pz - 2.8)), lam("gPzStripe", () => ({ color: "#c0353a" })));
    pb.add(boxGeo(V(px - 12, 0, pz - 3), V(px + 12, 0.04, pz + 14)), lam("gPzFloor", () => ({ color: "#c9b48e" })));
    pb.add(boxGeo(V(px - 1.9, 0, pz - 0.8), V(px + 1.9, 0.95, pz - 0.1)), lam("gCounter", () => ({ color: "#a8673f" })));
    pb.add(boxGeo(V(px - 2.0, 0.95, pz - 0.85), V(px + 2.0, 1.0, pz - 0.05)), lam("gCounterTop", () => ({ color: "#efe8da" })));
    const pbox = lam("gPizzaBox", () => ({ map: boxTex() }));
    for (let k = 0; k < 11; k++) pb.add(boxGeo(V(px - 1.3, 1.0 + k * 0.075, pz - 0.65), V(px - 0.66, 1.07 + k * 0.075, pz - 0.15)), pbox);
    for (let k = 0; k < 5; k++) pb.add(boxGeo(V(px + 0.66, 1.0 + k * 0.075, pz - 0.65), V(px + 1.3, 1.07 + k * 0.075, pz - 0.15)), pbox);
    pb.build(this.sets.pizza);

    // ---- moving jets, glider, cloud deck ----
    this.skyJet = makeJet(); this.skyJet.root.position.set(0, SKY_Y, 0); this.sets.sky.add(this.skyJet.root);
    this.trackJet = makeJet(); this.sets.track.add(this.trackJet.root);
    this.glider = makeGlider(); this.sets.glider.add(this.glider);
    const r = rng(7);
    for (let i = 0; i < 70; i++) {
      const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: this.cloudMaps.day[i % 4], color: new THREE.Color(1.08, 1.08, 1.08), transparent: true, depthWrite: false, fog: false }));
      const w = 70 + r() * 90;
      m.scale.set(w, w * 0.5, 1); m.layers.set(NOINK);
      this.deck.push({ m, x: (r() - 0.5) * 900, y: -40 - r() * 70 - (i < 12 ? -80 * r() : 0), z: (r() - 0.5) * 1200 });
      R.add(m);
    }
  }

  private shotSun(id: number, s: ShotDef, L: LightPreset) {
    let v = this.sunCache.get(id);
    if (v) return v;
    let fx = 0, fz = 0;
    for (let f = s.a; f < s.b; f += 3) {
      const c = camAt(id, f), x = c.look[0] - c.pos[0], z = c.look[2] - c.pos[2], n = Math.hypot(x, z) || 1;
      fx += x / n; fz += z / n;
    }
    const n = Math.hypot(fx, fz) || 1; fx /= n; fz /= n;
    const az = THREE.MathUtils.degToRad(SUN_SHOT[id]?.az ?? L.az), el = THREE.MathUtils.degToRad(SUN_SHOT[id]?.el ?? L.el);
    const hx = fx * Math.cos(az) - fz * Math.sin(az), hz = fz * Math.cos(az) + fx * Math.sin(az);
    v = new THREE.Vector3(hx * Math.cos(el), Math.sin(el), hz * Math.cos(el)).normalize();
    this.sunCache.set(id, v);
    return v;
  }
  private actor(i: number) { while (this.actors.length <= i) this.actors.push(new Actor(this.root)); return this.actors[i]; }
  private fx(i: number) { while (this.fxs.length <= i) this.fxs.push(new Fx(this.root)); return this.fxs[i]; }

  private poseJets(id: number, t: number) {
    // fans: ~6 rev/s cruising, spin-down after each flame-out
    const spin = (t0: number) => { if (t < t0) return t * 38; const d = t - t0; return t0 * 38 + 38 * (1 - Math.exp(-d * 1.2)) / 1.2; };
    const dead = id >= 10 && id <= 13;
    [this.skyJet, this.trackJet].forEach((j) => j.fans.forEach((fan, k) => {
      fan.rotation.z = dead && id > 10 ? (k ? 1.1 : 2.3) : spin(k ? T.eng2 : T.eng1) + k;
    }));
    this.apronJet.fans.forEach((fan, k) => (fan.rotation.z = 0.3 + k));
    // sky jet: gentle bob, glide sink in shot 12, golden victory lap in 23
    const sj = this.skyJet.root;
    sj.position.set(0, SKY_Y + 0.4 * Math.sin(t * 1.3) - (id === 12 ? gliderDrop(t) : 0), 0);
    sj.rotation.set(id === 12 ? 0.05 : 0, 0, 0.02 * Math.sin(t * 0.7) + (id === 23 ? 0.12 : 0));
    for (const gr of [...this.skyJet.gear, this.skyJet.nose]) gr.visible = false; // gear up in flight
    // track jet: sideslip, touchdown, nose collapse
    const p = planeTrack(t), tj = this.trackJet.root;
    tj.position.set(TRACK[0], TRACK[1] + JET_Y + p.y - p.nose * 1.9, TRACK[2] + p.z);
    tj.rotation.order = "YXZ";
    tj.rotation.set(-0.06 * (p.y > 1 ? 1 : 0) + p.nose * 0.1, Math.PI + p.yaw, p.roll);
    this.trackJet.nose.visible = p.nose < 0.5;
    this.glider.position.set(...gliderPos(t)); this.glider.rotation.set(0, Math.PI, 0.1 * Math.sin(t * 0.8));
  }

  update(id: number, f: number, cam: THREE.PerspectiveCamera, scene: THREE.Scene) {
    const t = f / FPS, s = SHOTS[id - 1], L = LIGHTS[s.light], K = LOOK[s.light];
    // ---- camera ----
    const c = camAt(id, f);
    cam.position.set(...c.pos); cam.up.set(0, 1, 0); cam.lookAt(...c.look); cam.rotateZ(c.roll);
    cam.fov = c.fov; cam.near = 0.1; cam.far = 1500; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    cam.layers.enable(NOINK);
    const focus = V(...c.look), dist = cam.position.distanceTo(focus);
    // ---- sets ----
    for (const k of Object.keys(this.sets) as SetName[]) this.sets[k].visible = k === s.set;
    const air = s.set === "sky" || s.set === "glider";
    this.ground.visible = !air;
    this.poseJets(id, t);
    // ---- light rig ----
    const sunDir = this.shotSun(id, s, L);
    this.hemi.color.set(L.sky); this.hemi.groundColor.set(L.ground); this.hemi.intensity = L.hemiI;
    this.sun.color.set(L.sunCol); this.sun.intensity = L.sunI;
    let Rr = THREE.MathUtils.clamp(dist * 1.15 + 7, 12, 95);
    if (air) Rr = Math.max(Rr, 40);
    if (s.set === "track") Rr = Math.max(Rr, 60);
    this.sun.position.copy(focus).addScaledVector(sunDir, 220); this.sun.target.position.copy(focus);
    const sc = this.sun.shadow.camera;
    sc.left = -Rr; sc.right = Rr; sc.top = Rr; sc.bottom = -Rr; sc.near = 20; sc.far = 480; sc.updateProjectionMatrix();
    this.sun.shadow.bias = L.bias; this.sun.shadow.normalBias = L.normalBias * (Rr / 12);
    TONE.uLitCol.value.set(...L.lit); TONE.uShadeCol.value.set(...L.shade); TONE.uShadeLift.value.set(...L.lift);
    TONE.uLambert.value = L.lambert; TONE.uSideK.value = L.sideK; TONE.uTerm.value = L.term; TONE.uBounce.value.set(...K.bounce); TONE.uSat.value = K.sat;
    CHAR.uCharTint.value.set(...L.charTint); CHAR.uCharShade.value = L.charShade; CHAR.uGrad.value = L.charGrad;
    CHAR.uBodyGrad.value = L.bodyGrad; CHAR.uSideTint.value.set(...L.sideTint);
    // ---- sky (in the air the horizon sits lower, so more blue fills the frame) ----
    const su = this.skyMat.uniforms;
    K.sky.c.forEach((h, i) => untone(h, su["c" + i].value));
    const e = K.sky.e.map((deg) => THREE.MathUtils.degToRad(deg));
    su.e.value.set(e[1], e[2], e[3], e[4]); su.lo.value = air ? 0.1 : 0;
    this.sky.position.copy(cam.position);
    untone(L.fog, this.fog.color); this.fog.near = air ? 200 : L.fogNear; this.fog.far = air ? 900 : s.set === "track" ? 700 : L.fogFar;
    scene.fog = this.fog; scene.background = null;
    // ---- cloud deck: drifts past the jet (it flies +z) ----
    const speed = id === 12 ? 30 : 55;
    for (const d of this.deck) {
      d.m.visible = air;
      if (!air) continue;
      const z = ((((d.z - t * speed) % 1200) + 1800) % 1200) - 600;
      const base = s.set === "glider" ? gliderPos(t) : [0, SKY_Y, 0];
      d.m.position.set(base[0] + d.x, SKY_Y + d.y - (id === 12 ? gliderDrop(t) : 0), base[2] + z);
      d.m.lookAt(cam.position.x, d.m.position.y, cam.position.z);
      (d.m.material as THREE.MeshBasicMaterial).map = this.cloudMaps[s.light][this.deck.indexOf(d) % 4];
    }
    // ---- cockpit screens and alarm ----
    const dark = t >= T.dark;
    this.screens.forEach((m, i) => m.color.set(dark ? "#101216" : ["#3fd07a", "#47a8f0", "#47a8f0", "#3fd07a"][i]));
    const blink = t >= T.alarm && t < T.dark + 2 && Math.floor((t - T.alarm) * 4) % 2 === 0;
    this.alarm.color.set(blink ? "#ff3b30" : "#5a1414");
    // ---- cast + effects ----
    const right = V(0, 0, 0).setFromMatrixColumn(cam.matrixWorld, 0);
    const st = stage(id, t, { pos: cam.position, right, sun: sunDir });
    this.frustum.setFromProjectionMatrix(this.m4.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse));
    let ai = 0;
    const used: Actor[] = [];
    for (const p of st.places) {
      const sc2 = p.scale ?? 1;
      if (!this.frustum.intersectsSphere(this.sph.set(this.v.set(p.x, p.y + 1.1 * sc2, p.z), 3.5))) continue;
      const a = this.actor(ai++);
      const [w, h, k] = p.size ?? [300, 500, 0.5];
      a.r = this.pool.req(p.key, w, h, k, p.draw);
      a.mesh.visible = true;
      a.mesh.position.set(p.x, p.y, p.z);
      a.mesh.rotation.set(0, Math.atan2(cam.position.x - p.x, cam.position.z - p.z), p.roll ?? 0);
      a.mesh.scale.set(p.mirror ? -sc2 : sc2, sc2, sc2);
      a.mesh.castShadow = L.actorShadow;
      used.push(a);
    }
    for (let i = ai; i < this.actors.length; i++) this.actors[i].mesh.visible = false;
    let fi = 0;
    const fused: Fx[] = [];
    for (const p of st.fx) {
      if (!this.frustum.intersectsSphere(this.sph.set(this.v.set(p.x, p.y, p.z), Math.max(p.w, p.h)))) continue;
      const e2 = this.fx(fi++);
      e2.r = this.pool.req(p.key, p.cw, p.ch, 1, p.draw);
      e2.use(!!p.soft);
      e2.mesh.visible = true;
      e2.mesh.position.set(p.x, p.y, p.z);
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
export const _unused = { smooth, clamp01, twoTone, PIZZA };
export type { V3 };
