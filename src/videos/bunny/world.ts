// "Napoleon vs the Rabbits" world: the château lawn (breakfast, cages, carriage) and a farmyard with hutches.
import * as THREE from "three";
import { Batch, V, lam, boxGeo, quad } from "../bridge/build";
import { ctex, rng } from "../bridge/paint";
import { LIGHTS, LOOK, LightPreset } from "../bridge/lights";
import { TONE, CHAR, untone } from "../bridge/shade";
import { NOINK } from "../bridge/ink";
import { Pool, Actor, Fx } from "../bridge/cast";
import { FPS, ACTS, Act, SetName, LAWN, YARD, T, camAt, V3 } from "./story";
import { stage } from "./cast";

const facadeTex = () => ctex("bnFacade", 1024, 512, (g) => {
  g.fillStyle = "#efe3c8"; g.fillRect(0, 0, 1024, 512);
  for (let x = 40; x < 1024; x += 90) for (const y of [90, 270]) { g.fillStyle = "#3f5a8a"; g.fillRect(x, y, 44, 110); g.fillStyle = "#ffffff"; g.fillRect(x + 20, y, 4, 110); g.fillRect(x, y + 50, 44, 4); g.strokeStyle = "#c9b48a"; g.lineWidth = 6; g.strokeRect(x - 5, y - 5, 54, 120); }
  g.fillStyle = "#d9c6a0"; g.fillRect(0, 230, 1024, 14);
});
const lawnTex = () => ctex("bnLawn", 512, 512, (g) => {
  g.fillStyle = "#6fa84a"; g.fillRect(0, 0, 512, 512);
  for (let y = 0; y < 512; y += 64) { g.fillStyle = (y / 64) % 2 ? "#68a045" : "#76b050"; g.fillRect(0, y, 512, 32); }
  for (let k = 0; k < 500; k++) { g.fillStyle = k % 2 ? "#5f9a40" : "#82bb5a"; g.fillRect((k * 197) % 512, (k * 113) % 512, 3, 7); }
});
const strawTex = () => ctex("bnStraw", 256, 256, (g) => { g.fillStyle = "#d9b65a"; g.fillRect(0, 0, 256, 256); g.strokeStyle = "#c49a3a"; g.lineWidth = 3; for (let k = 0; k < 120; k++) { const x = (k * 37) % 256, y = (k * 53) % 256; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 18, y + 6); g.stroke(); } });
const clothTex = () => ctex("bnCloth", 256, 256, (g) => { g.fillStyle = "#f4efe2"; g.fillRect(0, 0, 256, 256); g.fillStyle = "#e6dcc4"; for (let k = 0; k < 256; k += 32) g.fillRect(0, k, 256, 3); });

const quadUp = (x0: number, x1: number, z0: number, z1: number, u: number, v: number, y = 0) => quad(V(x0, y, z1), V(x1, y, z1), V(x1, y, z0), V(x0, y, z0), u, v);
const cyl = (r0: number, r1: number, h: number, n = 16) => { const g = new THREE.CylinderGeometry(r1, r0, h, n); g.translate(0, h / 2, 0); return g; };
const at = (x: number, y: number, z: number) => new THREE.Matrix4().makeTranslation(x, y, z);
const SET_FOG: Record<SetName, [string, number, number]> = { lawn: ["#cfe3f2", 50, 300], yard: ["#f0c08a", 25, 160] };

const tree = (b: Batch, x: number, z: number, s: number) => {
  b.add(cyl(0.3 * s, 0.22 * s, 3 * s, 8), lam("bnBark", () => ({ color: "#6b4a2a" })), at(x, 0, z));
  for (const [dx, dy, dz, r] of [[0, 4.2, 0, 2.2], [1.3, 3.5, 0.5, 1.5], [-1.2, 3.7, -0.4, 1.6]] as const) b.add(new THREE.IcosahedronGeometry(r * s, 1), lam("bnLeaf", () => ({ color: "#4f8a3a" })), at(x + dx * s, dy * s, z + dz * s));
};
const hedge = (b: Batch, x0: number, x1: number, z: number) => b.add(boxGeo(V(x0, 0, z - 0.5), V(x1, 1.1, z + 0.5)), lam("bnHedge", () => ({ color: "#3f7a3a" })));
const cage = (b: Batch, x: number, z: number, open: boolean) => {
  const wood = lam("bnCrate", () => ({ color: "#a8703c" })), bar = lam("bnBar", () => ({ color: "#6b4a2a" }));
  b.add(boxGeo(V(x - 0.5, 0, z - 0.35), V(x + 0.5, 0.06, z + 0.35)), wood);
  b.add(boxGeo(V(x - 0.5, 0, z - 0.35), V(x + 0.5, 0.6, z - 0.3)), wood);
  for (let k = 0; k <= 6; k++) b.add(boxGeo(V(x - 0.5 + k * 0.166 - 0.02, 0, z + 0.3), V(x - 0.5 + k * 0.166 + 0.02, open ? 0.12 : 0.6, z + 0.35)), bar);
  b.add(boxGeo(V(x - 0.52, 0.6, z - 0.37), V(x + 0.52, 0.66, z + 0.37)), wood);
};

export class World {
  root = new THREE.Group();
  private sets: Record<SetName, THREE.Group> = { lawn: new THREE.Group(), yard: new THREE.Group() };
  private pool = new Pool(); private actors: Actor[] = []; private fxs: Fx[] = [];
  private hemi: THREE.HemisphereLight; private sun: THREE.DirectionalLight;
  private sky: THREE.Mesh; private skyMat: THREE.ShaderMaterial; private disc: THREE.Mesh;
  private fog = new THREE.Fog("#bccbec", 25, 420);
  private sunCache = new Map<number, THREE.Vector3>();
  private carriage = new THREE.Group();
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
    this.buildLawn(); this.buildYard();
  }

  private buildLawn() {
    const b = new Batch(), L = this.sets.lawn, [lx, , lz] = LAWN;
    b.add(quadUp(lx - 300, lx + 300, lz - 300, lz + 300, 120, 120, -0.02), lam("bnLawnM", () => ({ map: lawnTex() })));
    // the château: two wings and a centre block with slate roofs
    const wall = lam("bnFacadeM", () => ({ map: facadeTex() })), slate = lam("bnSlate", () => ({ color: "#4a5068" }));
    for (const [x0, x1, h] of [[-30, -8, 11], [-8, 8, 14], [8, 30, 11]] as const) {
      b.add(boxGeo(V(lx + x0, 0, lz - 48), V(lx + x1, h, lz - 40)), wall);
      b.add(new THREE.CylinderGeometry(0.01, (x1 - x0) * 0.62, 5, 4, 1).rotateY(Math.PI / 4).scale(1, 1, 0.42).translate(lx + (x0 + x1) / 2, h + 2.5, lz - 44), slate);
    }
    for (const x of [-20, -2, 2, 20]) b.add(boxGeo(V(lx + x - 0.4, 14, lz - 45), V(lx + x + 0.4, 17, lz - 44)), lam("bnChim", () => ({ color: "#b8643a" })));
    // gravel path, hedges, trees
    b.add(quadUp(lx - 1.6, lx + 1.6, lz - 40, lz - 12, 1, 8, 0.0), lam("bnGravel", () => ({ color: "#e0d2b0" })));
    for (const s of [-1, 1]) { hedge(b, lx + s * 2.4, lx + s * 14, lz - 14); hedge(b, lx + s * 2.4, lx + s * 14, lz - 24); }
    for (const [x, z, s] of [[-14, -6, 1.2], [14, -8, 1.3], [-18, 6, 1.4], [16, 8, 1.1], [-24, -16, 1.3], [24, -18, 1.4], [-10, 14, 1.0]] as const) tree(b, lx + x, lz + z, s);
    // breakfast: two tables with cloths, chairs, plates, a pavilion awning
    for (const x of [4, 6.8]) {
      b.add(boxGeo(V(lx + x, 0.75, lz - 4.3), V(lx + x + 2.6, 0.82, lz - 3.4)), lam("bnCloth", () => ({ map: clothTex() })));
      b.add(boxGeo(V(lx + x, 0.4, lz - 4.32), V(lx + x + 2.6, 0.75, lz - 3.38)), lam("bnCloth", () => ({ map: clothTex() })));
      for (let k = 0; k < 4; k++) { b.add(cyl(0.13, 0.13, 0.015, 14), lam("bnPlate", () => ({ color: "#ffffff" })), at(lx + x + 0.35 + k * 0.62, 0.82, lz - 3.85)); b.add(cyl(0.03, 0.045, 0.14, 8), lam("bnGlass", () => ({ color: "#d94a5a" })), at(lx + x + 0.55 + k * 0.62, 0.82, lz - 3.65)); }
    }
    b.add(new THREE.CylinderGeometry(0.01, 6, 1.6, 4).rotateY(Math.PI / 4).scale(1, 1, 0.5).translate(lx + 6.6, 3.8, lz - 3.8), lam("bnAwning", () => ({ color: "#c0353a" })));
    for (const [x, z] of [[2.5, -2.2], [10.7, -2.2], [2.5, -5.4], [10.7, -5.4]]) b.add(cyl(0.06, 0.06, 3.0, 8), lam("bnPole", () => ({ color: "#f4efe2" })), at(lx + x, 0, lz + z));
    // the cages along the field edge (lids open), the farmers' cart
    for (let x = -4; x <= 4; x += 1.3) cage(b, lx + x, lz - 9, true);
    b.add(boxGeo(V(lx - 7.6, 0.6, lz - 9), V(lx - 4.4, 0.75, lz - 7.4)), lam("bnCart", () => ({ color: "#8a5532" })));
    for (const [x, z] of [[-7.0, -9.05], [-5.0, -9.05], [-7.0, -7.35], [-5.0, -7.35]]) b.add(new THREE.CylinderGeometry(0.45, 0.45, 0.08, 16).rotateX(Math.PI / 2), lam("bnWheel", () => ({ color: "#6b4a2a" })), at(lx + x, 0.45, lz + z));
    for (const [x, z] of [[-7.0, -8.6], [-5.8, -8.6], [-6.4, -7.9]]) cage(b, lx + x, lz + z, false);
    b.build(L);
    // the carriage (moves in the last acts)
    const cb = new Batch(), black = lam("bnCoach", () => ({ color: "#1d1a22" })), gold = lam("bnGold", () => ({ color: "#e0b64a" }));
    cb.add(boxGeo(V(-1.3, 0.8, -0.8), V(1.3, 2.3, 0.8)), black);
    cb.add(boxGeo(V(-1.35, 2.3, -0.85), V(1.35, 2.42, 0.85)), gold);
    cb.add(boxGeo(V(-0.5, 1.4, 0.8), V(0.5, 2.0, 0.82)), lam("bnWin", () => ({ color: "#ffd98a" })));
    cb.add(boxGeo(V(-1.33, 1.1, -0.82), V(1.33, 1.16, 0.82)), gold);
    for (const [x, s] of [[-1.0, -1], [-1.0, 1], [1.0, -1], [1.0, 1]] as const) cb.add(new THREE.CylinderGeometry(0.65, 0.65, 0.08, 18).rotateX(Math.PI / 2), lam("bnWheelR", () => ({ color: "#b0202c" })), at(x, 0.65, s * 0.9));
    cb.add(boxGeo(V(1.3, 1.2, -0.06), V(3.6, 1.26, 0.06)), lam("bnCart", () => ({ color: "#8a5532" })));
    cb.build(this.carriage); L.add(this.carriage);
  }

  private buildYard() {
    const b = new Batch(), Y = this.sets.yard, [yx, , yz] = YARD;
    b.add(quadUp(yx - 200, yx + 200, yz - 200, yz + 200, 80, 80, -0.02), lam("bnLawnM", () => ({ map: lawnTex() })));
    b.add(quadUp(yx - 4, yx + 4, yz - 3, yz + 3, 2, 2, 0.0), lam("bnStrawM", () => ({ map: strawTex() })));
    b.add(boxGeo(V(yx - 8, 0, yz - 4.4), V(yx + 8, 4.5, yz - 4)), lam("bnBarn", () => ({ color: "#a8322e" })));
    b.add(boxGeo(V(yx - 8, 4.5, yz - 4.6), V(yx + 8, 4.8, yz - 3.6)), lam("bnBarnTrim", () => ({ color: "#f4efe2" })));
    for (let k = 0; k < 4; k++) { const x = yx - 3.6 + k * 1.8; b.add(boxGeo(V(x - 0.7, 0.4, yz - 3.9), V(x + 0.7, 1.4, yz - 3.0)), lam("bnCrate", () => ({ color: "#a8703c" }))); b.add(boxGeo(V(x - 0.55, 0.55, yz - 3.0), V(x + 0.55, 1.25, yz - 2.98)), lam("bnMesh", () => ({ color: "#4a3a2a" }))); }
    for (let x = -6; x <= 6; x += 1.5) b.add(boxGeo(V(yx + x - 0.06, 0, yz + 4), V(yx + x + 0.06, 1.0, yz + 4.12)), lam("bnPost", () => ({ color: "#8a6a4a" })));
    b.add(boxGeo(V(yx - 6, 0.7, yz + 4.02), V(yx + 6, 0.78, yz + 4.1)), lam("bnPost", () => ({ color: "#8a6a4a" })));
    for (const [x, z, s] of [[-7, 6, 1.0], [8, 2, 1.2]] as const) tree(b, yx + x, yz + z, s);
    b.build(Y);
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
    const cx = LAWN[0] - 8 - (id === 9 ? 3.2 * Math.max(0, t - T.leave) : 0);
    this.carriage.position.set(cx, id === 9 ? 0.04 * Math.abs(Math.sin(t * 8)) : 0, LAWN[2] + 2.6); this.carriage.rotation.set(id === 9 ? 0.02 * Math.sin(t * 9) : 0, Math.PI, 0);
    // ---- light rig ----
    const sunDir = this.shotSun(id, s, L);
    this.hemi.color.set(L.sky); this.hemi.groundColor.set(L.ground); this.hemi.intensity = L.hemiI;
    this.sun.color.set(L.sunCol); this.sun.intensity = L.sunI;
    let Rr = THREE.MathUtils.clamp(dist * 1.15 + 7, 10, 95);
    if (id === 8 || id === 9) Rr = Math.max(Rr, 24);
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
    const st = stage(id, t, { pos: cam.position, right, sun: sunDir, coachX: cx });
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
