// "The Great Stink" world: Westminster on the Thames (Parliament, clock tower, terrace, embankment, sewage pipes,
// houses, the brown river), the committee room, and Bazalgette's brick sewer.
import * as THREE from "three";
import { Batch, V, lam, boxGeo, quad } from "../bridge/build";
import { ctex, planksHD } from "../bridge/paint";
import { LIGHTS, LOOK, LightPreset } from "../bridge/lights";
import { TONE, CHAR, untone } from "../bridge/shade";
import { NOINK } from "../bridge/ink";
import { Pool, Actor, Fx } from "../bridge/cast";
import { FPS, ACTS, Act, SetName, RIVER, ROOM, TUNNEL, camAt, V3 } from "./story";
import { stage } from "./cast";

const stoneTex = () => ctex("skStone", 512, 512, (g) => { g.fillStyle = "#cdbb94"; g.fillRect(0, 0, 512, 512); g.strokeStyle = "#a8966e"; g.lineWidth = 4; for (let y = 0; y < 512; y += 64) { g.beginPath(); g.moveTo(0, y); g.lineTo(512, y); g.stroke(); for (let x = (y / 64) % 2 ? 0 : 64; x < 512; x += 128) { g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + 64); g.stroke(); } } });
const facadeTex = () => ctex("skFacade", 1024, 512, (g) => {
  g.fillStyle = "#d8bf86"; g.fillRect(0, 0, 1024, 512);
  for (let x = 0; x < 1024; x += 64) { g.fillStyle = "#c2a86e"; g.fillRect(x, 0, 10, 512); }
  for (let x = 18; x < 1024; x += 64) for (const y of [70, 210, 350]) { g.fillStyle = "#4a4a5a"; g.beginPath(); g.moveTo(x, y + 90); g.lineTo(x, y + 18); g.lineTo(x + 18, y); g.lineTo(x + 36, y + 18); g.lineTo(x + 36, y + 90); g.fill(); g.fillStyle = "#e8d6a4"; g.fillRect(x + 16, y + 10, 4, 80); }
  g.fillStyle = "#b89a5e"; g.fillRect(0, 0, 1024, 26);
});
const clockTex = () => ctex("skClock", 256, 256, (g) => { g.fillStyle = "#c9a24a"; g.fillRect(0, 0, 256, 256); g.fillStyle = "#f4f1e0"; g.beginPath(); g.arc(128, 128, 104, 0, 7); g.fill(); g.strokeStyle = "#1d1a22"; g.lineWidth = 8; g.stroke(); for (let k = 0; k < 12; k++) { const a = (k / 12) * Math.PI * 2; g.fillStyle = "#1d1a22"; g.fillRect(128 + 86 * Math.cos(a) - 4, 128 + 86 * Math.sin(a) - 4, 8, 8); } g.lineWidth = 10; g.beginPath(); g.moveTo(128, 128); g.lineTo(128, 60); g.moveTo(128, 128); g.lineTo(178, 140); g.stroke(); });
const waterTex = () => ctex("skWaves", 512, 512, (g) => { g.fillStyle = "#d8d8d8"; g.fillRect(0, 0, 512, 512); g.strokeStyle = "#b8b8a0"; g.lineWidth = 7; g.lineCap = "round"; for (let k = 0; k < 40; k++) { const x = (k * 197) % 512, y = (k * 113) % 512; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 22, y - 12, x + 44, y); g.stroke(); } });
const brickTex = () => ctex("skBrick", 512, 512, (g) => { g.fillStyle = "#8a4a32"; g.fillRect(0, 0, 512, 512); g.fillStyle = "#6a3424"; for (let y = 0; y < 512; y += 32) { g.fillRect(0, y, 512, 4); for (let x = (y / 32) % 2 ? 0 : 32; x < 512; x += 64) g.fillRect(x, y, 4, 32); } for (let k = 0; k < 200; k++) { g.fillStyle = k % 2 ? "#9a5a3a" : "#7a4028"; g.fillRect((k * 97) % 512, (k * 61) % 512, 20, 8); } });
const panelTex = () => ctex("skPanel", 512, 512, (g) => { g.fillStyle = "#3a5a3a"; g.fillRect(0, 0, 512, 512); g.strokeStyle = "#2a4a2a"; g.lineWidth = 10; for (let x = 0; x < 512; x += 128) for (let y = 0; y < 512; y += 170) g.strokeRect(x + 14, y + 14, 100, 140); g.fillStyle = "#c9a24a"; g.fillRect(0, 300, 512, 8); });
const houseTex = () => ctex("skHouse", 512, 256, (g) => { g.fillStyle = "#9a7a5a"; g.fillRect(0, 0, 512, 256); for (let x = 20; x < 512; x += 64) for (const y of [40, 140]) { g.fillStyle = "#2e3440"; g.fillRect(x, y, 30, 48); g.fillStyle = "#e8e0c8"; g.fillRect(x - 3, y + 48, 36, 5); } });

const quadUp = (x0: number, x1: number, z0: number, z1: number, u: number, v: number, y = 0) => quad(V(x0, y, z1), V(x1, y, z1), V(x1, y, z0), V(x0, y, z0), u, v);
const cyl = (r0: number, r1: number, h: number, n = 16) => { const g = new THREE.CylinderGeometry(r1, r0, h, n); g.translate(0, h / 2, 0); return g; };
const at = (x: number, y: number, z: number) => new THREE.Matrix4().makeTranslation(x, y, z);
const hh = (i: number, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
const SET_FOG: Record<SetName, [string, number, number]> = { river: ["#d9d0a0", 60, 360], room: ["#3a3a2a", 30, 120], tunnel: ["#1a1410", 6, 40] };
export class World {
  root = new THREE.Group();
  private sets: Record<SetName, THREE.Group> = { river: new THREE.Group(), room: new THREE.Group(), tunnel: new THREE.Group() };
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
    this.buildRiver(); this.buildRoom(); this.buildTunnel();
  }

  private buildRiver() {
    const b = new Batch(), L = this.sets.river, [ox, , oz] = RIVER;
    // terrace + north bank, the embankment wall, the river, the far bank
    b.add(quadUp(ox - 300, ox + 300, oz - 300, oz + 6, 150, 150, 0), lam("skStoneM", () => ({ map: stoneTex() })));
    b.add(boxGeo(V(ox - 300, -1.4, oz + 5.8), V(ox + 300, 0.0, oz + 6.2)), lam("skWall", () => ({ color: "#a8966e" })));
    for (let x = -30; x < 30; x += 2.4) b.add(boxGeo(V(ox + x, 0, oz + 5.75), V(ox + x + 0.25, 0.9, oz + 6.05)), lam("skBal", () => ({ color: "#cdbb94" })));
    b.add(boxGeo(V(ox - 30, 0.9, oz + 5.7), V(ox + 30, 1.0, oz + 6.1)), lam("skBal", () => ({ color: "#cdbb94" })));
    this.water = lam("skWater", () => { const m = waterTex(); m.wrapS = m.wrapT = THREE.RepeatWrapping; m.repeat.set(80, 60); return { color: "#6f6a3a", map: m }; }) as THREE.MeshLambertMaterial;
    const wm = new THREE.Mesh(new THREE.PlaneGeometry(900, 120).rotateX(-Math.PI / 2), this.water);
    wm.position.set(ox, -1.2, oz + 66); wm.receiveShadow = true; L.add(wm);
    b.add(quadUp(ox - 300, ox + 300, oz + 125, oz + 400, 150, 100, -0.6), lam("skStoneM", () => ({ map: stoneTex() })));
    for (let k = 0; k < 30; k++) { const x = -150 + k * 10.5, h = 8 + hh(k, 1) * 10; b.add(boxGeo(V(ox + x, -0.6, oz + 128), V(ox + x + 9.5, h, oz + 136)), lam("skHouseM", () => ({ map: houseTex() }))); b.add(boxGeo(V(ox + x + 2, h, oz + 131), V(ox + x + 3, h + 2.5, oz + 132)), lam("skChim", () => ({ color: "#6a4a3a" }))); }
    // the Houses of Parliament: long gothic front, towers, the clock tower
    const fac = lam("skFacadeM", () => ({ map: facadeTex() })), roof = lam("skRoof", () => ({ color: "#4a5a5a" })), gold = lam("skGold", () => ({ color: "#c9a24a" }));
    b.add(boxGeo(V(ox - 32, 0, oz - 18), V(ox + 22, 13, oz - 6)), fac);
    b.add(new THREE.CylinderGeometry(0.01, 6, 3, 4).rotateY(Math.PI / 4).scale(9.5, 1, 1.4).translate(ox - 5, 14.5, oz - 12), roof);
    for (let x = -30; x <= 20; x += 5) b.add(new THREE.ConeGeometry(0.4, 3.2, 4), gold, at(ox + x, 14.6, oz - 6.2));
    for (const x of [-30, -12, 8]) { b.add(boxGeo(V(ox + x - 1.5, 0, oz - 8), V(ox + x + 1.5, 18, oz - 5)), fac); b.add(new THREE.ConeGeometry(2.2, 4, 4).rotateY(Math.PI / 4), roof, at(ox + x, 20, oz - 6.5)); }
    b.add(boxGeo(V(ox - 0.9, 0, oz - 6.05), V(ox + 0.9, 2.6, oz - 5.95)), lam("skDoor", () => ({ color: "#3a2a1a" })));
    b.add(boxGeo(V(ox + 24, 0, oz - 12), V(ox + 28, 34, oz - 8)), fac);
    for (const [dx, dz, ry] of [[0, 2.02, 0], [0, -2.02, Math.PI], [2.02, 0, Math.PI / 2], [-2.02, 0, -Math.PI / 2]] as const) b.add(new THREE.PlaneGeometry(3.4, 3.4).rotateY(ry).translate(ox + 26 + dx, 29, oz - 10 + dz), lam("skClockM", () => ({ map: clockTex() })));
    b.add(new THREE.ConeGeometry(2.9, 9, 4).rotateY(Math.PI / 4), lam("skSpire", () => ({ color: "#3e5a52" })), at(ox + 26, 38.5, oz - 10));
    b.add(new THREE.ConeGeometry(0.3, 3, 6), gold, at(ox + 26, 44, oz - 10));
    // houses along the north bank downstream (the pipes are effect cards)
    for (let k = 0; k < 12; k++) { const x = 40 + k * 3.4, h = 6 + hh(k, 4) * 5; b.add(boxGeo(V(ox + x, 0, oz - 2), V(ox + x + 3.2, h, oz + 1)), lam("skHouseM", () => ({ map: houseTex() }))); b.add(new THREE.CylinderGeometry(0.01, 2.3, 1.6, 4).rotateY(Math.PI / 4).scale(1, 1, 1.3).translate(ox + x + 1.6, h + 0.8, oz - 0.5), lam("skSlate", () => ({ color: "#4a4a5a" }))); }
    for (let x = 32; x < 80; x += 6) b.add(cyl(0.08, 0.08, 3.2, 8), lam("skLamp", () => ({ color: "#2c2c34" })), at(ox + x, 0, oz + 5.2));
    b.build(L);
  }

  private buildRoom() {
    const b = new Batch(), [ox, , oz] = ROOM;
    b.add(quadUp(ox - 6, ox + 6, oz - 3.4, oz + 8, 3, 3, 0), lam("skFloor", () => ({ map: planksHD() })));
    const wall = lam("skPanelM", () => ({ map: panelTex() }));
    b.add(boxGeo(V(ox - 6, 0, oz - 3.7), V(ox + 6, 5, oz - 3.4)), wall);
    b.add(boxGeo(V(ox - 6.3, 0, oz - 3.7), V(ox - 6, 5, oz + 8)), wall);
    b.add(boxGeo(V(ox + 6, 0, oz - 3.7), V(ox + 6.3, 5, oz + 8)), wall);
    for (const x of [-3.6, 3.6]) {
      b.add(boxGeo(V(ox + x - 0.8, 1.0, oz - 3.42), V(ox + x + 0.8, 3.8, oz - 3.38)), lam("skWin", () => ({ color: "#f4e4b0", emissive: "#ffd98a", emissiveIntensity: 0.8 })));
      for (const s of [-1, 1]) b.add(boxGeo(V(ox + x + s * 1.0 - 0.25, 0.4, oz - 3.36), V(ox + x + s * 1.0 + 0.25, 4.2, oz - 3.2)), lam("skCurtain", () => ({ color: "#a8323a" })));
    }
    const wood = lam("skTable", () => ({ color: "#5a3420" })), green = lam("skBaize", () => ({ color: "#2a5a3a" }));
    for (const s of [-1, 1]) { b.add(boxGeo(V(ox + s * 1.9 - 0.6, 0.72, oz - 3.0), V(ox + s * 1.9 + 0.6, 0.8, oz + 2.0)), green); b.add(boxGeo(V(ox + s * 1.9 - 0.55, 0, oz - 2.95), V(ox + s * 1.9 + 0.55, 0.72, oz + 1.95)), wood); }
    b.add(boxGeo(V(ox - 1.3, 0.72, oz - 2.9), V(ox + 1.3, 0.82, oz - 2.3)), wood);
    b.add(boxGeo(V(ox - 1.25, 0, oz - 2.85), V(ox + 1.25, 0.72, oz - 2.35)), wood);
    for (let k = 0; k < 6; k++) b.add(boxGeo(V(ox - 1.0 + k * 0.35, 0.82, oz - 2.75), V(ox - 0.8 + k * 0.35, 0.86, oz - 2.5)), lam("skPaper", () => ({ color: "#f4ecd2" })));
    b.build(this.sets.room);
  }

  private buildTunnel() {
    const b = new Batch(), [ox, , oz] = TUNNEL;
    const brick = lam("skBrickM", () => { const m = brickTex(); m.wrapS = m.wrapT = THREE.RepeatWrapping; return { map: m, side: THREE.DoubleSide }; });
    const tube = new THREE.CylinderGeometry(2.3, 2.3, 44, 28, 1, true).rotateX(Math.PI / 2);
    const uv = tube.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 6, uv.getY(i) * 12);
    b.add(tube.translate(ox, 0.6, oz + 20), brick);
    b.add(new THREE.CircleGeometry(2.3, 28).translate(ox, 0.6, oz - 2), brick);
    b.add(quadUp(ox - 2.3, ox + 2.3, oz - 2, oz + 42, 2, 18, 0), lam("skWalk", () => ({ map: stoneTex() })));
    for (let k = 0; k < 9; k++) { const z = 1 + k * 4.2, x = k % 2 ? -1.6 : 1.6; b.add(new THREE.SphereGeometry(0.12, 10, 8), lam("skLampT", () => ({ color: "#ffb43a", emissive: "#ffb43a", emissiveIntensity: 2.5 })), at(ox + x, 1.9, oz + z)); }
    b.build(this.sets.tunnel);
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
    if (id === 2 || id === 3 || id === 4) Rr = Math.max(Rr, 40);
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
    this.disc.visible = s.light === "golden" && s.set === "river";
    (this.disc.material as THREE.MeshBasicMaterial).color.set(s.light === "night" ? "#f4f1d8" : "#ffe0a0");
    if (this.disc.visible) { const d = new THREE.Vector3(-sunDir.x, s.light === "night" ? 0.35 : 0.12, -sunDir.z).normalize(); this.disc.position.copy(cam.position).addScaledVector(d, 950); this.disc.lookAt(cam.position); this.disc.scale.setScalar(s.light === "night" ? 0.5 : 1); }
    const sf = SET_FOG[s.set];
    untone(s.set !== "river" ? sf[0] : "#e0c890", this.fog.color); this.fog.near = sf[1]; this.fog.far = sf[2];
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
