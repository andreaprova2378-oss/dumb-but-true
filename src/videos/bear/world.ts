// "Wojtek" world: the Monte Cassino front (monastery on its mountain, guns, truck, crates), the desert camp in Iran
// (tents, dunes, mountains) and the port (quay, steamship, gangplank).
import * as THREE from "three";
import { Batch, V, lam, boxGeo, quad } from "../bridge/build";
import { ctex, planksHD } from "../bridge/paint";
import { LIGHTS, LOOK, LightPreset } from "../bridge/lights";
import { TONE, CHAR, untone } from "../bridge/shade";
import { NOINK } from "../bridge/ink";
import { Pool, Actor, Fx } from "../bridge/cast";
import { FPS, ACTS, Act, SetName, FRONT, CAMP, PORT, camAt, V3 } from "./story";
import { stage } from "./cast";

const fieldTex = () => ctex("bwField", 512, 512, (g) => {
  g.fillStyle = "#8c9a58"; g.fillRect(0, 0, 512, 512);
  for (let k = 0; k < 900; k++) { g.fillStyle = ["#7d8c4c", "#9aa866", "#a89a62", "#6f7e44"][k % 4]; g.fillRect((k * 197) % 512, (k * 113) % 512, 4, 7); }
  for (let k = 0; k < 30; k++) { g.fillStyle = "#6b5a3a"; g.beginPath(); g.ellipse((k * 331) % 512, (k * 157) % 512, 14, 8, 0, 0, 7); g.fill(); }
});
const sandTex = () => ctex("bwSand", 512, 512, (g) => {
  g.fillStyle = "#e2c48a"; g.fillRect(0, 0, 512, 512);
  g.strokeStyle = "#d1ae72"; g.lineWidth = 4; for (let k = 0; k < 60; k++) { const x = (k * 197) % 512, y = (k * 113) % 512; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 30, y - 8, x + 60, y); g.stroke(); }
  for (let k = 0; k < 500; k++) { g.fillStyle = k % 2 ? "#ecd29e" : "#d6b67c"; g.fillRect((k * 97) % 512, (k * 61) % 512, 3, 2); }
});
const waveTex = () => ctex("bwWaves", 512, 512, (g) => {
  g.fillStyle = "#d8d8d8"; g.fillRect(0, 0, 512, 512); g.strokeStyle = "#ffffff"; g.lineWidth = 7; g.lineCap = "round";
  for (let k = 0; k < 40; k++) { const x = (k * 197) % 512, y = (k * 113) % 512; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 22, y - 12, x + 44, y); g.stroke(); }
});
const hullTex = () => ctex("bwHull", 1024, 256, (g) => {
  g.fillStyle = "#5a6070"; g.fillRect(0, 0, 1024, 256); g.fillStyle = "#b8322e"; g.fillRect(0, 200, 1024, 56);
  g.fillStyle = "#f4f1ea"; g.fillRect(0, 0, 1024, 14);
  for (let x = 40; x < 1000; x += 70) { g.fillStyle = "#1d1a22"; g.beginPath(); g.arc(x, 70, 12, 0, 7); g.fill(); g.strokeStyle = "#c9cdd6"; g.lineWidth = 4; g.stroke(); }
});
const quadUp = (x0: number, x1: number, z0: number, z1: number, u: number, v: number, y = 0) => quad(V(x0, y, z1), V(x1, y, z1), V(x1, y, z0), V(x0, y, z0), u, v);
const cyl = (r0: number, r1: number, h: number, n = 16) => { const g = new THREE.CylinderGeometry(r1, r0, h, n); g.translate(0, h / 2, 0); return g; };
const at = (x: number, y: number, z: number) => new THREE.Matrix4().makeTranslation(x, y, z);
const hh = (i: number, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
const KHAKI = "#7d7448";

const truck = (b: Batch, x: number, z: number) => {
  const body = lam("bwTruck", () => ({ color: "#6f6a40" })), dark = lam("bwTyre", () => ({ color: "#26262e" }));
  b.add(boxGeo(V(x - 2.4, 0.55, z - 0.95), V(x + 0.6, 0.75, z + 0.95)), body);
  b.add(new THREE.CylinderGeometry(1.0, 1.0, 3.0, 16, 1, false, 0, Math.PI).rotateZ(Math.PI / 2).rotateX(-Math.PI / 2).scale(1, 1.3, 1).translate(x - 0.9, 0.75, z), lam("bwCanvas", () => ({ color: "#9a8f5e" })));
  b.add(boxGeo(V(x + 0.6, 0.55, z - 0.9), V(x + 2.0, 1.95, z + 0.9)), body);
  b.add(boxGeo(V(x + 1.3, 1.3, z - 0.92), V(x + 1.95, 1.8, z + 0.92)), lam("bwGlass", () => ({ color: "#9fc0d6" })));
  for (const [dx, s] of [[-1.7, -1], [-1.7, 1], [1.3, -1], [1.3, 1]] as const) b.add(new THREE.CylinderGeometry(0.45, 0.45, 0.3, 16).rotateX(Math.PI / 2), dark, at(x + dx, 0.45, z + s * 0.9));
};
const gun = (b: Batch, x: number, z: number) => {
  const g = lam("bwGun", () => ({ color: "#5d5a3a" }));
  b.add(new THREE.CylinderGeometry(0.08, 0.11, 2.2, 12).rotateX(Math.PI / 2 - 0.25), g, at(x, 0.9, z - 0.9));
  b.add(boxGeo(V(x - 0.7, 0.25, z - 0.1), V(x + 0.7, 1.2, z + 0.02)), g);
  b.add(boxGeo(V(x - 0.15, 0.2, z), V(x + 0.15, 0.45, z + 1.8)), g);
  for (const s of [-1, 1]) b.add(new THREE.CylinderGeometry(0.45, 0.45, 0.14, 16).rotateZ(Math.PI / 2), lam("bwTyre", () => ({ color: "#26262e" })), at(x + s * 0.8, 0.45, z));
};
const crates = (b: Batch, x: number, z: number, n: number) => { const w = lam("bwCrate", () => ({ color: "#9a6a3a" })); for (let k = 0; k < n; k++) b.add(boxGeo(V(x + (k % 3) * 0.6, Math.floor(k / 3) * 0.34, z), V(x + (k % 3) * 0.6 + 0.55, Math.floor(k / 3) * 0.34 + 0.32, z + 0.36)), w); };
const tent = (b: Batch, x: number, z: number, s = 1, door = true) => {
  b.add(new THREE.CylinderGeometry(0.01, 1.6 * s, 2.0 * s, 4, 1).rotateY(Math.PI / 4).scale(1.4, 1, 1).translate(x, s, z), lam("bwTent", () => ({ color: "#b8a66e" })));
  if (door) b.add(new THREE.PlaneGeometry(0.9 * s, 1.4 * s).translate(x, 0.7 * s, z + 1.14 * s), lam("bwTentDoor", () => ({ color: "#3a3424", side: THREE.DoubleSide })));
};
const SET_FOG: Record<SetName, [string, number, number]> = { front: ["#d9c9a8", 40, 260], camp: ["#f0dcb4", 60, 380], port: ["#c8dcef", 70, 420] };

export class World {
  root = new THREE.Group();
  private sets: Record<SetName, THREE.Group> = { front: new THREE.Group(), camp: new THREE.Group(), port: new THREE.Group() };
  private pool = new Pool(); private actors: Actor[] = []; private fxs: Fx[] = [];
  private hemi: THREE.HemisphereLight; private sun: THREE.DirectionalLight;
  private sky: THREE.Mesh; private skyMat: THREE.ShaderMaterial; private disc: THREE.Mesh;
  private fog = new THREE.Fog("#bccbec", 25, 420);
  private sunCache = new Map<number, THREE.Vector3>();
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
    this.buildFront(); this.buildCamp(); this.buildPort();
  }

  private buildFront() {
    const b = new Batch(), [ox, , oz] = FRONT;
    b.add(quadUp(ox - 300, ox + 300, oz - 400, oz + 200, 150, 150, -0.02), lam("bwFieldM", () => ({ map: fieldTex() })));
    // Monte Cassino: the mountain and the monastery on top
    const rock = lam("bwMount", () => ({ color: "#8a8a6a" }));
    b.add(new THREE.ConeGeometry(70, 46, 10).scale(1.4, 1, 1), rock, at(ox - 8, 22, oz - 150));
    b.add(new THREE.ConeGeometry(90, 34, 9).scale(1.6, 1, 1), lam("bwMount2", () => ({ color: "#7d8a6a" })), at(ox + 120, 16, oz - 200));
    b.add(new THREE.ConeGeometry(80, 30, 9).scale(1.6, 1, 1), lam("bwMount2", () => ({ color: "#7d8a6a" })), at(ox - 150, 14, oz - 190));
    const wall = lam("bwAbbey", () => ({ color: "#ece4d2" })), roof = lam("bwAbbeyRoof", () => ({ color: "#b8643a" }));
    b.add(boxGeo(V(ox - 26, 40, oz - 160), V(ox + 10, 49, oz - 140)), wall);
    b.add(boxGeo(V(ox - 14, 49, oz - 156), V(ox - 2, 55, oz - 146)), wall);
    b.add(new THREE.CylinderGeometry(0.01, 9, 4, 4).rotateY(Math.PI / 4).scale(1.4, 1, 0.8).translate(ox - 8, 57, oz - 151), roof);
    for (let k = 0; k < 9; k++) b.add(boxGeo(V(ox - 24 + k * 3.8, 43, oz - 139.95), V(ox - 22.8 + k * 3.8, 46, oz - 139.9)), lam("bwAbbeyWin", () => ({ color: "#4a4a5a" })));
    // the front: broken trees, sandbags, rocks, gun, truck, crate stacks
    const bark = lam("bwDead", () => ({ color: "#4a3a2a" }));
    for (let k = 0; k < 40; k++) {
      const x = (hh(k, 1) - 0.5) * 80, z = -8 - hh(k, 2) * 60;
      if (Math.abs(x) < 8 && z > -14) continue;
      b.add(cyl(0.14, 0.08, 2 + hh(k, 3) * 3, 6).rotateZ((hh(k, 4) - 0.5) * 0.5), bark, at(ox + x, 0, oz + z));
    }
    for (let k = 0; k < 24; k++) b.add(new THREE.DodecahedronGeometry(0.3 + hh(k, 5) * 0.6, 0).scale(1, 0.6, 1), lam("bwRock", () => ({ color: "#9a9478" })), at(ox + (hh(k, 6) - 0.5) * 30, 0.05, oz - 4 - hh(k, 7) * 20));
    for (let k = 0; k < 22; k++) b.add(new THREE.SphereGeometry(0.3, 8, 6).scale(1.3, 0.6, 0.9), lam("bwBag", () => ({ color: "#c9b48a" })), at(ox + 1.5 + k * 0.62, 0.15, oz - 5.2));
    gun(b, ox + 4.2, oz - 4.4); gun(b, ox + 8.5, oz - 5.5);
    truck(b, ox - 5.2, oz - 2.5);
    crates(b, ox + 0.9, oz - 3.25, 0); crates(b, ox - 2.2, oz - 3.6, 6); crates(b, ox + 5.4, oz - 3.0, 5);
    b.build(this.sets.front);
  }

  private buildCamp() {
    const b = new Batch(), [ox, , oz] = CAMP;
    b.add(quadUp(ox - 300, ox + 300, oz - 400, oz + 200, 120, 120, -0.02), lam("bwSandM", () => ({ map: sandTex() })));
    for (let k = 0; k < 14; k++) b.add(new THREE.SphereGeometry(6 + hh(k, 1) * 10, 16, 8).scale(1.6, 0.25, 1), lam("bwDune", () => ({ color: "#dcb880" })), at(ox + (hh(k, 2) - 0.5) * 160, -1, oz - 25 - hh(k, 3) * 60));
    for (const [x, z, s] of [[-120, -230, 90], [10, -260, 120], [150, -240, 100], [-250, -280, 110]] as const) b.add(new THREE.ConeGeometry(s, s * 0.55, 7).scale(1.5, 1, 1), lam("bwDesertMt", () => ({ color: "#b88a5e" })), at(ox + x, s * 0.27 - 4, oz + z));
    for (const [x, z] of [[-3, -4], [1.5, -5.5], [6, -4.5], [8, -2], [-6.5, -2.5], [12, -4.6], [16, -3]] as const) tent(b, ox + x, oz + z, x === 8 ? 1.1 : 1, x !== 8);
    truck(b, ox - 8, oz - 6); truck(b, ox + 18, oz - 7);
    for (const x of [3.6, 4.4]) b.add(boxGeo(V(ox + x - 0.3, 0, oz - 1.4), V(ox + x + 0.3, 0.34, oz - 0.9)), lam("bwCrate", () => ({ color: "#9a6a3a" })));
    for (const [x, z] of [[-14, -10], [-18, -6], [22, -12]] as const) { b.add(cyl(0.18, 0.12, 4.5, 6), lam("bwPalm", () => ({ color: "#8a6a42" })), at(ox + x, 0, oz + z)); for (let k = 0; k < 6; k++) { const a = (k / 6) * Math.PI * 2; b.add(new THREE.ConeGeometry(0.35, 2.4, 4).rotateZ(Math.PI / 2 + 0.5).rotateY(a), lam("bwFrond", () => ({ color: "#5a8a3a" })), at(ox + x + Math.cos(a) * 1.0, 4.3, oz + z - Math.sin(a) * 1.0)); } }
    b.build(this.sets.camp);
  }

  private buildPort() {
    const b = new Batch(), [ox, , oz] = PORT, P = this.sets.port;
    // quay (planks) at y 0.3, the harbour water below it
    b.add(boxGeo(V(ox - 40, -0.9, oz - 5.5), V(ox + 40, 0, oz + 30)), lam("bwQuay", () => ({ map: planksHD() })));
    this.water = lam("bwWater", () => { const m = waveTex(); m.wrapS = m.wrapT = THREE.RepeatWrapping; m.repeat.set(80, 60); return { color: "#2a7fb0", map: m }; }) as THREE.MeshLambertMaterial;
    const wm = new THREE.Mesh(new THREE.PlaneGeometry(900, 700).rotateX(-Math.PI / 2), this.water);
    wm.position.set(ox, -0.7, oz - 355); wm.receiveShadow = true; P.add(wm);
    for (let k = 0; k < 8; k++) b.add(cyl(0.18, 0.22, 0.5, 10), lam("bwBollard", () => ({ color: "#2c2f38" })), at(ox - 14 + k * 4, 0, oz - 4.9));
    crates(b, ox + 3, oz - 2.5, 6); crates(b, ox - 6, oz - 3.2, 5);
    for (let k = 0; k < 4; k++) b.add(cyl(0.28, 0.28, 0.8, 12), lam("bwBarrel", () => ({ color: "#7a4a2a" })), at(ox + 6 + k * 0.62, 0, oz - 1.2));
    // the transport ship: hull along x, deck at y 2.4, bow at +x
    const sh = new THREE.Shape();
    sh.moveTo(-16, -3); sh.lineTo(10, -3); sh.quadraticCurveTo(15, -2, 17, 0); sh.quadraticCurveTo(15, 2, 10, 3); sh.lineTo(-16, 3); sh.quadraticCurveTo(-18, 0, -16, -3);
    const hull = new THREE.ExtrudeGeometry(sh, { depth: 3.6, bevelEnabled: false }).rotateX(-Math.PI / 2).translate(0, -1.2, 0);
    b.add(hull.translate(ox, 0, oz - 9.2), lam("bwHullM", () => ({ map: hullTex() })));
    b.add(new THREE.ShapeGeometry(sh).rotateX(-Math.PI / 2).translate(ox, 2.41, oz - 9.2), lam("bwDeck", () => ({ color: "#b89a6a" })));
    const white = lam("bwSuper", () => ({ color: "#f1ece0" }));
    b.add(boxGeo(V(ox - 6, 2.4, oz - 11.2), V(ox + 4, 5.0, oz - 7.2)), white);
    b.add(boxGeo(V(ox - 3, 5.0, oz - 10.6), V(ox + 2, 6.6, oz - 7.8)), white);
    for (let x = -5.5; x < 4; x += 1.1) b.add(boxGeo(V(ox + x, 3.4, oz - 7.18), V(ox + x + 0.5, 3.9, oz - 7.16)), lam("bwWinS", () => ({ color: "#3a4a5a" })));
    b.add(cyl(0.9, 0.9, 4.2, 18), lam("bwFunnel", () => ({ color: "#1d1a22" })), at(ox - 0.5, 6.6, oz - 9.2));
    b.add(cyl(0.92, 0.92, 0.6, 18), lam("bwFunnelBand", () => ({ color: "#c8282e" })), at(ox - 0.5, 9.4, oz - 9.2));
    for (const x of [-11, 9]) b.add(cyl(0.12, 0.08, 9, 8), lam("bwMast", () => ({ color: "#6b5a4a" })), at(ox + x, 2.4, oz - 9.2));
    // gangplank from the quay (z -1.6) up to the rail (z -5.6)
    const gp = new THREE.BoxGeometry(1.0, 0.08, 4.7).rotateX(Math.atan2(2.4, 4.0)).translate(0, 1.2, -3.9);
    b.add(gp.translate(ox, 0, oz), lam("bwPlank", () => ({ color: "#8a6a42" })));
    b.build(P);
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
    if (this.water?.map) this.water.map.offset.set((t * 0.004) % 1, (t * 0.01) % 1);
    // ---- light rig ----
    const sunDir = this.shotSun(id, s, L);
    this.hemi.color.set(L.sky); this.hemi.groundColor.set(L.ground); this.hemi.intensity = L.hemiI;
    this.sun.color.set(L.sunCol); this.sun.intensity = L.sunI;
    let Rr = THREE.MathUtils.clamp(dist * 1.15 + 7, 10, 95);
    if (id === 4 || id === 6) Rr = Math.max(Rr, 30);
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
    this.disc.visible = s.light === "golden";
    if (this.disc.visible) { const d = new THREE.Vector3(-sunDir.x, 0.12, -sunDir.z).normalize(); this.disc.position.copy(cam.position).addScaledVector(d, 950); this.disc.lookAt(cam.position); }
    const sf = SET_FOG[s.set];
    untone(s.light === "golden" ? "#f0c89a" : sf[0], this.fog.color); this.fog.near = sf[1]; this.fog.far = sf[2];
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
export const _keepK = KHAKI;
