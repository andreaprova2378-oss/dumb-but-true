// "The Emu War" world: wheat farm with windmill and gum trees, the dam at sunset, the red dirt road with the truck.
import * as THREE from "three";
import { Batch, V, lam, boxGeo, quad } from "../bridge/build";
import { ctex, rng } from "../bridge/paint";
import { LIGHTS, LOOK, LightPreset } from "../bridge/lights";
import { TONE, CHAR, untone } from "../bridge/shade";
import { NOINK } from "../bridge/ink";
import { Pool, Actor, Fx } from "../bridge/cast";
import { FPS, ACTS, Act, SetName, FARM, DAM, ROAD, T, camAt, V3 } from "./story";
import { stage } from "./cast";

const wheatTex = () => ctex("emWheat", 512, 256, (g) => {
  g.clearRect(0, 0, 512, 256);
  for (let k = 0; k < 70; k++) {
    const x = (k * 7.3) % 512, h = 150 + ((k * 37) % 90), lean = ((k * 13) % 21) - 10;
    g.strokeStyle = k % 3 ? "#d9a441" : "#c48a2e"; g.lineWidth = 5; g.beginPath(); g.moveTo(x, 256); g.quadraticCurveTo(x + lean * 0.4, 256 - h * 0.5, x + lean, 256 - h); g.stroke();
    g.fillStyle = k % 2 ? "#f2c96a" : "#e8b44e"; g.beginPath(); g.ellipse(x + lean, 256 - h - 18, 9, 24, lean * 0.03, 0, 7); g.fill();
  }
});
const dirtTex = () => ctex("emDirt", 512, 512, (g) => {
  g.fillStyle = "#c4683a"; g.fillRect(0, 0, 512, 512);
  for (let k = 0; k < 900; k++) { g.fillStyle = k % 3 ? "#b85e34" : "#d27a48"; g.fillRect((k * 197) % 512, (k * 113) % 512, 6 + (k % 5), 4 + (k % 4)); }
});
const fieldTex = () => ctex("emField", 512, 512, (g) => {
  g.fillStyle = "#d1a04a"; g.fillRect(0, 0, 512, 512);
  for (let y = 0; y < 512; y += 16) { g.fillStyle = (y / 16) % 2 ? "#c8963f" : "#dcae58"; g.fillRect(0, y, 512, 8); }
});
const houseTex = () => ctex("emHouse", 512, 256, (g) => {
  g.fillStyle = "#e9dcc0"; g.fillRect(0, 0, 512, 256);
  g.strokeStyle = "#cdbd9c"; g.lineWidth = 3; for (let y = 10; y < 256; y += 20) { g.beginPath(); g.moveTo(0, y); g.lineTo(512, y); g.stroke(); }
  g.fillStyle = "#3f6a8a"; g.fillRect(60, 90, 70, 80); g.fillRect(380, 90, 70, 80); g.fillStyle = "#7a4a2a"; g.fillRect(220, 110, 70, 146);
});

const quadUp = (x0: number, x1: number, z0: number, z1: number, u: number, v: number, y = 0) => quad(V(x0, y, z1), V(x1, y, z1), V(x1, y, z0), V(x0, y, z0), u, v);
const cyl = (r0: number, r1: number, h: number, n = 16) => { const g = new THREE.CylinderGeometry(r1, r0, h, n); g.translate(0, h / 2, 0); return g; };
const at = (x: number, y: number, z: number) => new THREE.Matrix4().makeTranslation(x, y, z);
const SET_FOG: Record<SetName, [string, number, number]> = { farm: ["#e8c99a", 40, 260], dam: ["#e8a27a", 30, 200], road: ["#e8c99a", 40, 260] };

/** a field of wheat: crossed alpha cards, skipping clearings */
const wheat = (b: Batch, o: V3, x0: number, x1: number, z0: number, z1: number, clear: [number, number, number][]) => {
  const r = rng(Math.round(o[0] + x0 * 7 + z0 * 13)), m = lam("emWheatM", () => ({ map: wheatTex(), alphaTest: 0.5, side: THREE.DoubleSide }));
  for (let x = x0; x < x1; x += 1.6) for (let z = z0; z < z1; z += 1.1) {
    const px = x + r() * 0.8, pz = z + r() * 0.6;
    if (clear.some(([cx, cz, cr]) => Math.hypot(px - cx, pz - cz) < cr)) continue;
    const h = 0.55 + 0.25 * r(), w = 1.8, a = r() * 3;
    for (const da of [0, Math.PI / 2]) {
      const c = Math.cos(a + da) * w / 2, s = Math.sin(a + da) * w / 2;
      b.add(quad(V(o[0] + px - c, 0, o[2] + pz - s), V(o[0] + px + c, 0, o[2] + pz + s), V(o[0] + px + c, h, o[2] + pz + s), V(o[0] + px - c, h, o[2] + pz - s)), m);
    }
  }
};
const gumTree = (b: Batch, x: number, z: number, s: number) => {
  b.add(cyl(0.25 * s, 0.15 * s, 4 * s, 8), lam("emBark", () => ({ color: "#e8e0d0" })), at(x, 0, z));
  for (const [dx, dy, dz, r] of [[0, 4.6, 0, 1.8], [1.2, 4.0, 0.4, 1.3], [-1.1, 4.2, -0.3, 1.4]] as const) b.add(new THREE.IcosahedronGeometry(r * s, 1), lam("emLeaf", () => ({ color: "#6f9a5a" })), at(x + dx * s, dy * s, z + dz * s));
};

export class World {
  root = new THREE.Group();
  private sets: Record<SetName, THREE.Group> = { farm: new THREE.Group(), dam: new THREE.Group(), road: new THREE.Group() };
  private pool = new Pool(); private actors: Actor[] = []; private fxs: Fx[] = [];
  private hemi: THREE.HemisphereLight; private sun: THREE.DirectionalLight;
  private sky: THREE.Mesh; private skyMat: THREE.ShaderMaterial; private disc: THREE.Mesh;
  private fog = new THREE.Fog("#bccbec", 25, 420);
  private sunCache = new Map<number, THREE.Vector3>();
  private truck = new THREE.Group(); private blades = new THREE.Group();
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
    this.buildFarm(); this.buildDam(); this.buildRoad();
  }

  private ground(b: Batch, o: V3) {
    b.add(quadUp(o[0] - 300, o[0] + 300, o[2] - 300, o[2] + 300, 120, 120, -0.02), lam("emDirtM", () => ({ map: dirtTex() })));
    const r = rng(o[0] + 3);
    for (let k = 0; k < 14; k++) { const a = (k / 14) * Math.PI * 2, d = 120 + 60 * r(); b.add(new THREE.SphereGeometry(30 + 30 * r(), 16, 8).scale(1.6, 0.35, 1), lam("emHill", () => ({ color: "#b8643a" })), at(o[0] + d * Math.cos(a), -2, o[2] + d * Math.sin(a))); }
  }

  private buildFarm() {
    const b = new Batch(), F = this.sets.farm, [fx, , fz] = FARM;
    this.ground(b, FARM);
    b.add(quadUp(fx - 40, fx + 30, fz - 40, fz + 20, 20, 20, -0.01), lam("emFieldM", () => ({ map: fieldTex() })));
    wheat(b, FARM, -30, 26, -30, 16, [[11.5, 6.4, 3.2], [-18, 2, 3.5], [20.5, 2.5, 4.5], [-6.3, 1.0, 2.4], [-6, -2.5, 5], [0, 0, 4.5], [6, 8, 1.6]]);
    b.add(quadUp(fx - 40, fx + 40, fz + 5.4, fz + 7.6, 20, 1, 0.0), lam("emDirtM", () => ({ map: dirtTex() }))); // farm track
    // farmhouse with tin roof + verandah, windmill, water tank, fence, gum trees
    b.add(boxGeo(V(fx + 3, 0, fz - 2), V(fx + 9, 2.8, fz + 2.5)), lam("emHouse", () => ({ map: houseTex() })));
    b.add(new THREE.CylinderGeometry(0.01, 4.6, 1.8, 4, 1).rotateY(Math.PI / 4).scale(1, 1, 0.75).translate(fx + 6, 3.7, fz + 0.25), lam("emTin", () => ({ color: "#9aa4ae" })));
    b.add(boxGeo(V(fx + 3, 2.4, fz + 2.5), V(fx + 9, 2.5, fz + 3.8)), lam("emTin", () => ({ color: "#9aa4ae" })));
    for (const x of [3.1, 6, 8.9]) b.add(boxGeo(V(fx + x - 0.07, 0, fz + 3.7), V(fx + x + 0.07, 2.4, fz + 3.84)), lam("emPost", () => ({ color: "#8a6a4a" })));
    b.add(cyl(1.0, 1.0, 1.8, 20), lam("emTank", () => ({ color: "#b8c0c8" })), at(fx + 10.5, 0, fz - 1));
    const iron = lam("emIron", () => ({ color: "#5a5f6a" }));
    for (const s of [-1, 1]) for (const t of [-1, 1]) b.add(new THREE.CylinderGeometry(0.05, 0.05, 8.2, 6).rotateZ(s * 0.12).rotateX(t * 0.12).translate(fx - 9 + s * 0.5, 4, fz - 8 + t * 0.5), iron);
    this.blades.position.set(fx - 9, 8.2, fz - 7.4);
    for (let k = 0; k < 12; k++) { const m = new THREE.Mesh(new THREE.BoxGeometry(0.22, 1.6, 0.04).translate(0, 0.9, 0), lam("emBlade", () => ({ color: "#e8e4dc" }))); m.rotation.z = (k / 12) * Math.PI * 2; this.blades.add(m); }
    F.add(this.blades);
    for (let x = -30; x < 30; x += 3) { b.add(boxGeo(V(fx + x - 0.06, 0, fz + 16.4), V(fx + x + 0.06, 1.1, fz + 16.52)), lam("emPost", () => ({ color: "#8a6a4a" }))); }
    b.add(boxGeo(V(fx - 30, 0.8, fz + 16.44), V(fx + 30, 0.84, fz + 16.48)), iron); b.add(boxGeo(V(fx - 30, 0.45, fz + 16.44), V(fx + 30, 0.49, fz + 16.48)), iron);
    for (const [x, z, s] of [[14, -4, 1.2], [-12, 10, 1.0], [27, 13, 1.3], [-24, -6, 1.4], [2, -22, 1.5], [26, -2, 1.0]] as const) gumTree(b, fx + x, fz + z, s);
    // the spent cartridges heap of act G
    const brass = lam("emBrass", () => ({ color: "#e0b64a" })), r = rng(99);
    for (let k = 0; k < 220; k++) { const a = r() * Math.PI * 2, d = Math.sqrt(r()) * 1.6, h = (1.6 - d) * 0.6; b.add(cyl(0.035, 0.035, 0.16, 6).rotateZ(r() * 3).rotateX(r() * 3), brass, at(fx - 18 + d * Math.cos(a), h * r(), fz + 2 + d * Math.sin(a))); }
    b.add(new THREE.ConeGeometry(1.7, 0.9, 20).translate(0, 0.45, 0), brass, at(fx - 18, 0, fz + 2));
    b.build(F);
  }

  private buildDam() {
    const b = new Batch(), D = this.sets.dam, [dx, , dz] = DAM;
    this.ground(b, DAM);
    b.add(new THREE.CircleGeometry(9, 40).rotateX(-Math.PI / 2), lam("emWater", () => ({ color: "#3f86c8" })), at(dx + 5, 0.02, dz - 10));
    b.add(new THREE.TorusGeometry(9.2, 0.5, 6, 40).rotateX(Math.PI / 2).scale(1, 0.4, 1), lam("emBank", () => ({ color: "#9a5a32" })), at(dx + 5, 0, dz - 10));
    const r = rng(17);
    for (let k = 0; k < 30; k++) { const x = -14 + r() * 30, z = -24 + r() * 26; if (Math.hypot(x - 5, z + 10) < 10.5) continue; b.add(new THREE.IcosahedronGeometry(0.5 + r() * 0.7, 1).scale(1.3, 0.7, 1.3), lam("emScrub", () => ({ color: "#7a8a4a" })), at(dx + x, 0.2, dz + z)); }
    for (const [x, z, s] of [[-6, -6, 1.2], [12, -18, 1.4], [-10, -16, 1.1]] as const) gumTree(b, dx + x, dz + z, s);
    b.build(D);
  }

  private buildRoad() {
    const b = new Batch(), Rd = this.sets.road, [rx, , rz] = ROAD;
    this.ground(b, ROAD);
    b.add(quadUp(rx - 150, rx + 150, rz - 1.8, rz + 1.8, 75, 1, 0.0), lam("emRoad", () => ({ color: "#d27a48" })));
    for (let x = -60; x < 120; x += 4) b.add(boxGeo(V(rx + x - 0.06, 0, rz + 3.0), V(rx + x + 0.06, 1.0, rz + 3.12)), lam("emPost", () => ({ color: "#8a6a4a" })));
    const r = rng(23);
    for (let k = 0; k < 60; k++) { const x = -60 + r() * 180, z = (r() < 0.5 ? -1 : 1) * (4 + r() * 16); b.add(new THREE.IcosahedronGeometry(0.4 + r() * 0.6, 1).scale(1.3, 0.7, 1.3), lam("emScrub", () => ({ color: "#7a8a4a" })), at(rx + x, 0.2, rz + z)); }
    for (let k = 0; k < 8; k++) gumTree(b, rx - 40 + k * 22, rz - 14 - (k % 3) * 6, 1.2);
    b.build(Rd);
    // the truck: cab, bonnet, mudguards, flatbed, wheels, the gun post
    const tb = new Batch(), green = lam("emTruck", () => ({ color: "#4a6a3a" })), dark = lam("emTyre", () => ({ color: "#22252e" }));
    tb.add(boxGeo(V(-2.4, 0.6, -0.95), V(0.6, 0.85, 0.95)), lam("emBed", () => ({ color: "#8a6a4a" })));
    for (const s of [-1, 1]) tb.add(boxGeo(V(-2.4, 0.85, s * 0.95 - 0.05), V(0.6, 1.25, s * 0.95 + 0.05)), lam("emBed", () => ({ color: "#8a6a4a" })));
    tb.add(boxGeo(V(0.6, 0.6, -0.8), V(1.8, 2.1, 0.8)), green); tb.add(boxGeo(V(1.8, 0.6, -0.6), V(3.2, 1.45, 0.6)), green);
    tb.add(boxGeo(V(0.75, 1.4, -0.81), V(1.65, 1.95, 0.81)), lam("emGlass", () => ({ color: "#bfe3f6" })));
    for (const [x, s] of [[-1.6, -1], [-1.6, 1], [2.4, -1], [2.4, 1]] as const) tb.add(new THREE.CylinderGeometry(0.45, 0.45, 0.3, 16).rotateX(Math.PI / 2), dark, at(x, 0.45, s * 0.85));
    tb.add(cyl(0.05, 0.05, 0.9), lam("emIron", () => ({ color: "#5a5f6a" })), at(-1.2, 0.85, 0));
    tb.build(this.truck); Rd.add(this.truck);
  }

  private shotSun(id: number, s: Act, L: LightPreset) {
    let v = this.sunCache.get(id);
    if (v) return v;
    let fx = 0, fz = 0;
    for (let f = s.a; f < s.b; f += 3) { const c = camAt(id, f), x = c.look[0] - c.pos[0], z = c.look[2] - c.pos[2], n = Math.hypot(x, z) || 1; fx += x / n; fz += z / n; }
    const n = Math.hypot(fx, fz) || 1; fx /= n; fz /= n;
    const az = THREE.MathUtils.degToRad(s.light === "golden" ? 150 : L.az), el = THREE.MathUtils.degToRad(s.light === "golden" ? 20 : L.el);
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
    this.blades.rotation.z = -t * 1.4;
    const tx = ROAD[0] - 6 + (t - T.truck) * 5.5;
    this.truck.position.set(tx, 0.06 * Math.abs(Math.sin(t * 9)), ROAD[2] - 0.2); this.truck.rotation.set(0.04 * Math.sin(t * 13), 0, 0.03 * Math.sin(t * 7));
    // ---- light rig ----
    const sunDir = this.shotSun(id, s, L);
    this.hemi.color.set(L.sky); this.hemi.groundColor.set(L.ground); this.hemi.intensity = L.hemiI;
    this.sun.color.set(L.sunCol); this.sun.intensity = L.sunI;
    let Rr = THREE.MathUtils.clamp(dist * 1.15 + 7, 10, 95);
    if (id === 2 || id === 4 || id === 9) Rr = Math.max(Rr, 30);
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
    untone(s.light === "golden" ? "#f0b48a" : sf[0], this.fog.color); this.fog.near = sf[1]; this.fog.far = sf[2];
    scene.fog = this.fog; scene.background = null;
    // ---- cast + effects ----
    const right = V(0, 0, 0).setFromMatrixColumn(cam.matrixWorld, 0);
    const st = stage(id, t, { pos: cam.position, right, sun: sunDir, truckX: tx });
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
