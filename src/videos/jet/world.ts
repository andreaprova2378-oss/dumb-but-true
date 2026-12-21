// "The Soda Jet" world (made from the rats world): a 90s living room at night (CRT TV, couch, lamp), the commercial's school yard
// (brick school, yellow bus, prize podiums), the soda company boardroom, and the courtroom.
import * as THREE from "three";
import { Batch, V, lam, boxGeo, quad } from "../bridge/build";
import { ctex, planksHD } from "../bridge/paint";
import { LIGHTS, LOOK, LightPreset } from "../bridge/lights";
import { TONE, CHAR, untone } from "../bridge/shade";
import { NOINK } from "../bridge/ink";
import { Pool, Actor, Fx } from "../bridge/cast";
import { FPS, ACTS, Act, SetName, ROOM, SCHOOL, HQ, COURT, camAt, V3 } from "./story";
import { stage } from "./cast";

const quadUp = (x0: number, x1: number, z0: number, z1: number, u: number, v: number, y = 0) => quad(V(x0, y, z1), V(x1, y, z1), V(x1, y, z0), V(x0, y, z0), u, v);
const cyl = (r0: number, r1: number, h: number, n = 16) => { const g = new THREE.CylinderGeometry(r1, r0, h, n); g.translate(0, h / 2, 0); return g; };
const at = (x: number, y: number, z: number) => new THREE.Matrix4().makeTranslation(x, y, z);
const hh = (i: number, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
const SET_FOG: Record<SetName, [string, number, number]> = { room: ["#1a1830", 30, 120], school: ["#f0c89a", 50, 320], hq: ["#3a3a2a", 30, 120], court: ["#3a2a1a", 30, 120] };
const wallpaperTex = () => ctex("jtPaper", 512, 512, (g) => {
  g.fillStyle = "#2f6f7a"; g.fillRect(0, 0, 512, 512);
  for (let x = 0; x < 512; x += 64) { g.fillStyle = "#3a8290"; g.fillRect(x, 0, 22, 512); }
  for (let k = 0; k < 40; k++) { const x = (k * 97) % 512, y = (k * 151) % 512; g.fillStyle = k % 2 ? "#e85aa0" : "#f2c23a"; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 18, y + 6); g.lineTo(x + 4, y + 20); g.fill(); }
});
const carpetTex = () => ctex("jtCarpet", 256, 256, (g) => { g.fillStyle = "#7a4a6a"; g.fillRect(0, 0, 256, 256); for (let k = 0; k < 700; k++) { g.fillStyle = ["#6a3e5c", "#8a587a", "#734464"][k % 3]; g.fillRect((k * 37) % 256, (k * 91) % 256, 3, 3); } });
const brickTex = () => ctex("jtBrick", 512, 512, (g) => { g.fillStyle = "#b0523a"; g.fillRect(0, 0, 512, 512); g.fillStyle = "#8a3e2a"; for (let y = 0; y < 512; y += 32) { g.fillRect(0, y, 512, 4); for (let x = (y / 32) % 2 ? 0 : 32; x < 512; x += 64) g.fillRect(x, y, 4, 32); } });
const schoolTex = () => ctex("jtSchool", 1024, 512, (g) => {
  g.fillStyle = "#b0523a"; g.fillRect(0, 0, 1024, 512); g.fillStyle = "#8a3e2a"; for (let y = 0; y < 512; y += 24) g.fillRect(0, y, 1024, 3);
  for (let x = 40; x < 1024; x += 110) for (const y of [70, 290]) { g.fillStyle = "#f4ecd2"; g.fillRect(x - 6, y - 6, 82, 132); g.fillStyle = "#7fb8d8"; g.fillRect(x, y, 70, 120); g.fillStyle = "#f4ecd2"; g.fillRect(x + 33, y, 4, 120); g.fillRect(x, y + 58, 70, 4); }
});
const asphaltTex = () => ctex("jtAsphalt", 256, 256, (g) => { g.fillStyle = "#6a6a72"; g.fillRect(0, 0, 256, 256); for (let k = 0; k < 500; k++) { g.fillStyle = k % 2 ? "#5e5e66" : "#76767e"; g.fillRect((k * 53) % 256, (k * 29) % 256, 2, 2); } g.fillStyle = "#f2d23a"; g.fillRect(0, 120, 256, 8); });
const grassTex = () => ctex("jtGrass", 512, 512, (g) => { g.fillStyle = "#6aa84a"; g.fillRect(0, 0, 512, 512); for (let k = 0; k < 900; k++) { g.fillStyle = ["#5a9a3e", "#78b858", "#4e8e38"][k % 3]; g.fillRect((k * 197) % 512, (k * 113) % 512, 3, 8); } });
const panelTex = () => ctex("jtPanel", 512, 512, (g) => { g.fillStyle = "#6a3e24"; g.fillRect(0, 0, 512, 512); g.strokeStyle = "#4e2c18"; g.lineWidth = 10; for (let x = 0; x < 512; x += 128) for (let y = 0; y < 512; y += 170) g.strokeRect(x + 14, y + 14, 100, 140); });
const signTex = (key: string, s: string, bg: string, fg: string) => ctex(key, 1024, 256, (g) => { g.fillStyle = bg; g.fillRect(0, 0, 1024, 256); g.font = '900 150px "DejaVu Sans", Arial, sans-serif'; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = fg; g.fillText(s, 512, 136); });
export class World {
  root = new THREE.Group();
  private sets: Record<SetName, THREE.Group> = { room: new THREE.Group(), school: new THREE.Group(), hq: new THREE.Group(), court: new THREE.Group() };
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
    this.buildRoom(); this.buildSchool(); this.buildHq(); this.buildCourt();
  }

  private buildRoom() {
    const b = new Batch(), [ox, , oz] = ROOM;
    b.add(quadUp(ox - 5, ox + 5, oz - 3.5, oz + 6, 6, 6, 0), lam("jtCarpetM", () => ({ map: carpetTex() })));
    const wall = lam("jtPaperM", () => ({ map: wallpaperTex() }));
    b.add(boxGeo(V(ox - 5, 0, oz - 3.8), V(ox + 5, 3.2, oz - 3.5)), wall);
    b.add(boxGeo(V(ox - 5.3, 0, oz - 3.8), V(ox - 5, 3.2, oz + 6)), wall);
    b.add(boxGeo(V(ox + 5, 0, oz - 3.8), V(ox + 5.3, 3.2, oz + 6)), wall);
    // night window (blue glow) + curtains, warm lamp, posters
    b.add(boxGeo(V(ox - 3.4, 1.1, oz - 3.48), V(ox - 1.8, 2.5, oz - 3.44)), lam("jtWin", () => ({ color: "#2a3a7a", emissive: "#3a5ad8", emissiveIntensity: 0.9 })));
    for (const x of [-3.6, -1.6]) b.add(boxGeo(V(ox + x - 0.2, 0.6, oz - 3.42), V(ox + x + 0.2, 2.7, oz - 3.3)), lam("jtCurtain", () => ({ color: "#e0a03a" })));
    b.add(cyl(0.05, 0.05, 1.5, 8), lam("jtPole", () => ({ color: "#2a2a30" })), at(ox - 2.6, 0, oz - 2.6));
    b.add(cyl(0.32, 0.18, 0.4, 16), lam("jtShade", () => ({ color: "#ffd890", emissive: "#ffb04a", emissiveIntensity: 1.6 })), at(ox - 2.6, 1.45, oz - 2.6));
    b.add(boxGeo(V(ox + 2.6, 1.2, oz - 3.48), V(ox + 3.6, 2.6, oz - 3.44)), lam("jtPoster", () => ({ color: "#e85aa0" })));
    b.add(boxGeo(V(ox + 2.7, 1.3, oz - 3.44), V(ox + 3.5, 2.5, oz - 3.42)), lam("jtPoster2", () => ({ color: "#2a2a44" })));
    // couch
    const sofa = lam("jtSofa", () => ({ color: "#c84a3a" }));
    b.add(boxGeo(V(ox - 1.8, 0, oz - 2.4), V(ox + 0.4, 0.45, oz - 1.5)), sofa);
    b.add(boxGeo(V(ox - 1.8, 0.45, oz - 2.5), V(ox + 0.4, 1.05, oz - 2.2)), sofa);
    for (const x of [-1.95, 0.4]) b.add(boxGeo(V(ox + x, 0, oz - 2.5), V(ox + x + 0.18, 0.7, oz - 1.5)), sofa);
    // coffee table with cans
    b.add(boxGeo(V(ox - 1.2, 0.38, oz - 1.05), V(ox - 0.1, 0.44, oz - 0.55)), lam("jtWood", () => ({ color: "#7a4a2a" })));
    for (const [x, z] of [[-1.15, -1.0], [-0.15, -1.0], [-1.15, -0.6], [-0.15, -0.6]]) b.add(boxGeo(V(ox + x, 0, oz + z), V(ox + x + 0.05, 0.38, oz + z + 0.05)), lam("jtWood", () => ({ color: "#7a4a2a" })));
    // CRT TV on a cabinet (screen = cast card)
    b.add(boxGeo(V(ox + 0.6, 0, oz - 3.2), V(ox + 2.0, 0.55, oz - 2.5)), lam("jtCab", () => ({ color: "#4a2e1e" })));
    b.add(boxGeo(V(ox + 0.65, 0.55, oz - 3.2), V(ox + 1.95, 1.6, oz - 2.47)), lam("jtTv", () => ({ color: "#2a2a30" })));
    b.add(boxGeo(V(ox + 0.78, 0.66, oz - 2.47), V(ox + 1.82, 1.46, oz - 2.45)), lam("jtScreen", () => ({ color: "#4a6ad8", emissive: "#6a8aff", emissiveIntensity: 1.2 })));
    for (const s of [-1, 1]) b.add(cyl(0.01, 0.01, 0.5, 4).rotateZ(s * 0.5), lam("jtPole", () => ({ color: "#2a2a30" })), at(ox + 1.3, 1.6, oz - 2.85));
    b.build(this.sets.room);
  }

  private buildSchool() {
    const b = new Batch(), [ox, , oz] = SCHOOL;
    b.add(quadUp(ox - 300, ox + 300, oz - 300, oz + 300, 120, 120, 0), lam("jtGrassM", () => ({ map: grassTex() })));
    b.add(quadUp(ox - 40, ox + 40, oz - 13, oz + 4, 30, 6, 0.005), lam("jtAsphaltM", () => ({ map: asphaltTex() })));
    b.add(boxGeo(V(ox - 24, 0, oz - 20), V(ox + 24, 8, oz - 14)), lam("jtSchoolM", () => ({ map: schoolTex() })));
    b.add(boxGeo(V(ox - 25, 8, oz - 20.5), V(ox + 25, 8.6, oz - 13.5)), lam("jtRoofS", () => ({ color: "#f4ecd2" })));
    b.add(quad(V(ox - 5, 5.6, oz - 13.9), V(ox + 5, 5.6, oz - 13.9), V(ox + 5, 7.4, oz - 13.9), V(ox - 5, 7.4, oz - 13.9), 1, 1), lam("jtSchoolSign", () => ({ map: signTex("jtSign", "HIGH SCHOOL", "#f4ecd2", "#2a2a44") })));
    b.add(boxGeo(V(ox - 1.4, 0, oz - 13.95), V(ox + 1.4, 3, oz - 13.85)), lam("jtDoor", () => ({ color: "#2f5a8a" })));
    b.add(cyl(0.06, 0.06, 9, 8), lam("jtFlag", () => ({ color: "#d8d8e0" })), at(ox + 8, 0, oz - 12));
    // the yellow school bus
    const bus = lam("jtBus", () => ({ color: "#f2b81a" }));
    b.add(boxGeo(V(ox - 13, 0.45, oz - 9), V(ox - 4, 3.0, oz - 6.6)), bus);
    b.add(boxGeo(V(ox - 13.02, 1.7, oz - 6.6), V(ox - 4.4, 2.5, oz - 6.55)), lam("jtBusWin", () => ({ color: "#2a3a4a" })));
    b.add(boxGeo(V(ox - 13.02, 1.1, oz - 6.6), V(ox - 4, 1.25, oz - 6.54)), lam("jtBusStripe", () => ({ color: "#1d1a22" })));
    for (const x of [-11.5, -6]) b.add(cyl(0.55, 0.55, 0.4, 16).rotateX(Math.PI / 2), lam("jtTire", () => ({ color: "#1d1a22" })), at(ox + x, 0.55, oz - 6.5));
    // prize podiums
    for (const x of [-1.5, 1.5]) { b.add(boxGeo(V(ox + x - 0.5, 0, oz - 0.5), V(ox + x + 0.5, 0.75, oz + 0.5)), lam("jtPodium", () => ({ color: "#2f4ad8" }))); b.add(boxGeo(V(ox + x - 0.55, 0.75, oz - 0.55), V(ox + x + 0.55, 0.82, oz + 0.55)), lam("jtPodiumTop", () => ({ color: "#e8e8f0" }))); }
    for (let k = 0; k < 14; k++) { const x = (hh(k, 1) - 0.5) * 80, z = -24 - hh(k, 2) * 30; b.add(cyl(0.25, 0.2, 3, 6), lam("jtBark", () => ({ color: "#6b4a2a" })), at(ox + x, 0, oz + z)); b.add(new THREE.IcosahedronGeometry(2.2, 1), lam("jtLeaf", () => ({ color: "#4f8a3a" })), at(ox + x, 4.2, oz + z)); }
    b.build(this.sets.school);
  }

  private buildHq() {
    const b = new Batch(), [ox, , oz] = HQ;
    b.add(quadUp(ox - 6, ox + 6, oz - 4, oz + 8, 3, 3, 0), lam("jtFloor", () => ({ map: planksHD() })));
    const wall = lam("jtHqWall", () => ({ color: "#2a4a9a" }));
    b.add(boxGeo(V(ox - 6, 0, oz - 4.3), V(ox + 6, 4.2, oz - 4)), wall);
    b.add(boxGeo(V(ox - 6.3, 0, oz - 4.3), V(ox - 6, 4.2, oz + 8)), wall);
    b.add(boxGeo(V(ox + 6, 0, oz - 4.3), V(ox + 6.3, 4.2, oz + 8)), wall);
    for (const x of [-3.6, 3.6]) b.add(boxGeo(V(ox + x - 1.0, 1.0, oz - 3.98), V(ox + x + 1.0, 3.6, oz - 3.94)), lam("jtHqWin", () => ({ color: "#f4e4b0", emissive: "#ffd98a", emissiveIntensity: 0.9 })));
    b.add(quad(V(ox - 1.0, 2.75, oz - 3.95), V(ox + 1.0, 2.75, oz - 3.95), V(ox + 1.0, 3.3, oz - 3.95), V(ox - 1.0, 3.3, oz - 3.95), 1, 1), lam("jtLogo", () => ({ map: signTex("jtLogoT", "SODA CO.", "#c8282e", "#ffffff") })));
    const wood = lam("jtTable", () => ({ color: "#4a2a18" }));
    b.add(boxGeo(V(ox - 0.7, 0.72, oz - 2.6), V(ox + 0.7, 0.8, oz + 0.4)), wood);
    b.add(boxGeo(V(ox - 0.6, 0, oz - 2.5), V(ox + 0.6, 0.72, oz + 0.3)), wood);
    b.add(cyl(0.35, 0.3, 1.3, 12), lam("jtChair", () => ({ color: "#1d1a22" })), at(ox, 0, oz - 3.3));
    b.build(this.sets.hq);
  }

  private buildCourt() {
    const b = new Batch(), [ox, , oz] = COURT;
    b.add(quadUp(ox - 6, ox + 6, oz - 4.5, oz + 8, 3, 3, 0), lam("jtCFloor", () => ({ map: planksHD() })));
    const wall = lam("jtPanelM", () => ({ map: panelTex() }));
    b.add(boxGeo(V(ox - 6, 0, oz - 4.8), V(ox + 6, 5, oz - 4.5)), wall);
    b.add(boxGeo(V(ox - 6.3, 0, oz - 4.8), V(ox - 6, 5, oz + 8)), wall);
    b.add(boxGeo(V(ox + 6, 0, oz - 4.8), V(ox + 6.3, 5, oz + 8)), wall);
    b.add(boxGeo(V(ox - 2.2, 0, oz - 3.2), V(ox + 2.2, 0.5, oz - 4.4)), lam("jtDais", () => ({ color: "#5a321c" })));
    b.add(boxGeo(V(ox - 1.8, 0, oz - 2.7), V(ox + 1.8, 1.45, oz - 2.3)), lam("jtBench", () => ({ color: "#6a3a1e" })));
    b.add(boxGeo(V(ox - 1.9, 1.45, oz - 2.75), V(ox + 1.9, 1.55, oz - 2.25)), lam("jtBenchTop", () => ({ color: "#4a2814" })));
    b.add(quad(V(ox - 1.1, 2.9, oz - 4.45), V(ox + 1.1, 2.9, oz - 4.45), V(ox + 1.1, 3.5, oz - 4.45), V(ox - 1.1, 3.5, oz - 4.45), 1, 1), lam("jtCourtSign", () => ({ map: signTex("jtCourtT", "COURT", "#c9a24a", "#3a2412") })));
    b.add(cyl(0.05, 0.05, 3.2, 8), lam("jtPole", () => ({ color: "#c9a24a" })), at(ox + 3, 0, oz - 4));
    b.add(boxGeo(V(ox + 3.05, 2.0, oz - 4.0), V(ox + 4.0, 3.0, oz - 3.98)), lam("jtUSFlag", () => ({ color: "#c8282e" })));
    for (const x of [-1.8, 0.4]) { b.add(boxGeo(V(ox + x, 0.72, oz - 0.6), V(ox + x + 1.4, 0.8, oz + 0.2)), lam("jtTable", () => ({ color: "#4a2a18" }))); b.add(boxGeo(V(ox + x + 0.05, 0, oz - 0.55), V(ox + x + 1.35, 0.72, oz + 0.15)), lam("jtTable", () => ({ color: "#4a2a18" }))); }
    b.build(this.sets.court);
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
    if (s.set === "school") Rr = Math.max(Rr, 22);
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
    this.disc.visible = s.light === "golden" && s.set === "school";
    (this.disc.material as THREE.MeshBasicMaterial).color.set(s.light === "night" ? "#f4f1d8" : "#ffe0a0");
    if (this.disc.visible) { const d = new THREE.Vector3(-sunDir.x, s.light === "night" ? 0.35 : 0.12, -sunDir.z).normalize(); this.disc.position.copy(cam.position).addScaledVector(d, 950); this.disc.lookAt(cam.position); this.disc.scale.setScalar(s.light === "night" ? 0.5 : 1); }
    const sf = SET_FOG[s.set];
    untone(sf[0], this.fog.color); this.fog.near = sf[1]; this.fog.far = sf[2];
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
      else if ((p as { fixed?: boolean }).fixed) e2.mesh.rotation.set(0, 0, p.rot ?? 0);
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
