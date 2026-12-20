// The Nobel-jar world: one three.js scene with four sets far apart (lab, street, micro world inside the jar, the
// ceremony hall). update(id, f, camera) shows the shot's set and poses everything (pure function of id + f).
// Look pipeline (two-tone materials, ink, lens blur, grade) is the bridge short's, imported from ../bridge.
import * as THREE from "three";
import { Batch, V, lam, boxGeo, quad, house } from "../bridge/build";
import { ctex, rng, grassHD, cobbleHD, planksHD, stoneHD, roofHD } from "../bridge/paint";
import { LIGHTS, LOOK, LightPreset } from "../bridge/lights";
import { TONE, CHAR, untone } from "../bridge/shade";
import { NOINK } from "../bridge/ink";
import { Pool, Actor, Fx } from "../bridge/cast";
import { FPS, SHOTS, ShotDef, SetName, STREET, MICRO, HALL, T, camAt, jarAt, smooth, V3 } from "./story";
import { stage } from "./cast";

// ---------------- textures ----------------
const boardTex = () => ctex("nbBoard", 1024, 512, (g) => {
  g.fillStyle = "#2f4a3c"; g.fillRect(0, 0, 1024, 512);
  g.strokeStyle = "rgba(255,255,255,0.08)"; g.lineWidth = 30;
  for (let k = 0; k < 6; k++) { g.beginPath(); g.moveTo(40 + k * 170, 60); g.lineTo(140 + k * 170, 460); g.stroke(); }
  g.fillStyle = "#f1f1e8"; g.font = "700 64px 'DejaVu Sans', sans-serif"; g.textAlign = "left";
  g.fillText("HNO\u2083 + 3 HCl", 60, 130);
  g.font = "700 52px 'DejaVu Sans', sans-serif"; g.fillText("Au  \u2192  ?", 90, 250);
  g.fillText("E = h\u03bd", 600, 330);
  g.strokeStyle = "#f1f1e8"; g.lineWidth = 6;
  g.beginPath(); g.arc(820, 150, 70, 0, Math.PI * 2); g.stroke();
  for (let k = 0; k < 3; k++) { g.beginPath(); g.ellipse(820, 150, 110, 36, k * 1.05, 0, Math.PI * 2); g.stroke(); }
  g.font = "700 40px 'DejaVu Sans', sans-serif"; g.fillText("\u0394x \u0394p \u2265 \u0127/2", 80, 420);
});
/** what you see through the lab window: the street's facades across the road, sky above */
const viewTex = () => ctex("nbView", 512, 512, (g) => {
  const sky = g.createLinearGradient(0, 0, 0, 300); sky.addColorStop(0, "#7fb2e6"); sky.addColorStop(1, "#cfe3f4");
  g.fillStyle = sky; g.fillRect(0, 0, 512, 512);
  const cols = ["#d8a95f", "#c47a5c", "#ecdab2", "#cc9a6c"];
  for (let k = 0; k < 4; k++) {
    const x = k * 130 - 10, top = 150 + (k % 2) * 40;
    g.fillStyle = cols[k]; g.fillRect(x, top, 132, 400);
    g.fillStyle = "#b8644f"; g.beginPath(); g.moveTo(x - 6, top); g.lineTo(x + 66, top - 55); g.lineTo(x + 138, top); g.fill();
    g.fillStyle = "#5b6f9a";
    for (let r = 0; r < 4; r++) for (let c = 0; c < 2; c++) g.fillRect(x + 22 + c * 58, top + 30 + r * 80, 30, 46);
  }
});
const curtainTex = () => ctex("nbCurtain", 1024, 512, (g) => {
  for (let x = 0; x < 1024; x++) {
    const v = 0.5 + 0.5 * Math.sin((x / 1024) * Math.PI * 28);
    g.fillStyle = `rgb(${Math.round(110 + 60 * v)},${Math.round(22 + 14 * v)},${Math.round(40 + 18 * v)})`; g.fillRect(x, 0, 1, 512);
  }
});
const signTex = () => ctex("nbSign", 1024, 160, (g) => {
  g.fillStyle = "#26324a"; g.fillRect(0, 0, 1024, 160);
  g.fillStyle = "#f1dfa6"; g.font = "900 96px 'DejaVu Serif', serif"; g.textAlign = "center"; g.textBaseline = "middle";
  g.fillText("INSTITUTE", 512, 84);
});
const carpetTex = () => ctex("nbCarpet", 256, 256, (g) => {
  g.fillStyle = "#a8222e"; g.fillRect(0, 0, 256, 256);
  g.fillStyle = "#e0b64a"; g.fillRect(0, 0, 14, 256); g.fillRect(242, 0, 14, 256);
});

// ---------------- helpers ----------------
const quadUp = (x0: number, x1: number, z0: number, z1: number, u: number, v: number, y = 0) => quad(V(x0, y, z1), V(x1, y, z1), V(x1, y, z0), V(x0, y, z0), u, v);
const cyl = (r0: number, r1: number, h: number, n = 24, open = false) => { const g = new THREE.CylinderGeometry(r1, r0, h, n, 1, open); g.translate(0, h / 2, 0); return g; };
const at = (x: number, y: number, z: number) => new THREE.Matrix4().makeTranslation(x, y, z);
/** sun per shot: az/el relative to the shot's mean view direction (az 180 = from behind the camera) */
const SUN_SHOT: Record<number, { az?: number; el?: number }> = {
  2: { az: 150, el: 24 }, 6: { az: 140, el: 26 }, 8: { az: 200, el: 22 }, 20: { az: 160, el: 24 },
  24: { az: 150, el: 30 }, 25: { az: 160, el: 32 },
};
const LIQ0 = new THREE.Color("#e9e4a6"), LIQ1 = new THREE.Color("#d9620f");
const SET_FOG: Partial<Record<SetName, [string, number, number]>> = { micro: ["#cfd98f", 6, 70], lab: ["#d9cfb6", 30, 120], hall: ["#6b3a3a", 25, 90] };

/** a glass jar of liquid, origin at its base */
const makeJar = (r: number, h: number, liquid: THREE.Material, fill = 0.72) => {
  const g = new THREE.Group();
  const glass = new THREE.Mesh(cyl(r, r, h, 32, true), new THREE.MeshBasicMaterial({ color: "#dff3f6", transparent: true, opacity: 0.28, depthWrite: false, side: THREE.DoubleSide, fog: false }));
  glass.layers.set(NOINK); glass.renderOrder = 2;
  const liq = new THREE.Mesh(cyl(r * 0.93, r * 0.93, h * fill, 32), liquid); liq.position.y = 0.006;
  const rim = new THREE.Mesh(new THREE.TorusGeometry(r, r * 0.06, 8, 32), lam("jarRim", () => ({ color: "#e8f4f2" }))); rim.rotation.x = Math.PI / 2; rim.position.y = h;
  const base = new THREE.Mesh(cyl(r, r, 0.012, 32), lam("jarRim", () => ({ color: "#e8f4f2" })));
  for (const m of [liq, rim, base]) { m.castShadow = true; m.receiveShadow = true; }
  g.add(glass, liq, rim, base);
  return g;
};

export class World {
  root = new THREE.Group();
  private sets: Record<SetName, THREE.Group> = { lab: new THREE.Group(), street: new THREE.Group(), micro: new THREE.Group(), hall: new THREE.Group() };
  private pool = new Pool();
  private actors: Actor[] = [];
  private fxs: Fx[] = [];
  private hemi: THREE.HemisphereLight; private sun: THREE.DirectionalLight;
  private sky: THREE.Mesh; private skyMat: THREE.ShaderMaterial;
  private fog = new THREE.Fog("#bccbec", 25, 420);
  private sunCache = new Map<number, THREE.Vector3>();
  private heroJar: THREE.Group; private heroLiquid: THREE.MeshLambertMaterial;
  private bubble: THREE.Mesh;
  private frustum = new THREE.Frustum(); private m4 = new THREE.Matrix4(); private v = new THREE.Vector3(); private sph = new THREE.Sphere();

  constructor() {
    const R = this.root;
    for (const k of Object.keys(this.sets) as SetName[]) R.add(this.sets[k]);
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

    this.buildLab();
    this.buildStreet();
    this.buildMicro();
    this.buildHall();
    // the hero jar (moves between bench and shelf)
    this.heroLiquid = lam("heroLiquid", () => ({ color: LIQ0.clone() })) as THREE.MeshLambertMaterial;
    this.heroJar = makeJar(0.12, 0.3, this.heroLiquid, 0.7);
    this.sets.lab.add(this.heroJar);
    // micro world: a big bubble drifting up
    this.bubble = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 16), new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, opacity: 0.35, depthWrite: false, fog: false }));
    this.bubble.layers.set(NOINK); this.sets.micro.add(this.bubble);
  }

  private buildLab() {
    const b = new Batch(), L = this.sets.lab;
    b.add(quadUp(-200, 200, -200, 200, 100, 100, -0.03), lam("gGrass", () => ({ map: grassHD(), color: "#a9ba8f" })));
    const wall = lam("labWall", () => ({ map: stoneHD("labWallHD", ["#e4d6bb", "#dccdb0", "#e9dcc4", "#d6c6a8"], "#b9a98c") }));
    const wood = lam("labWood", () => ({ color: "#9a6438" })), woodD = lam("labWoodD", () => ({ color: "#6e4426" }));
    b.add(boxGeo(V(-6.5, -0.05, -4.3), V(6.5, 0.04, 7)), lam("labFloor", () => ({ map: planksHD() })));
    // back wall with the window opening (x 2.3..4.1, y 1.15..2.75)
    b.add(boxGeo(V(-6.5, 0, -4.3), V(2.3, 4.4, -4.0), 3), wall);
    b.add(boxGeo(V(4.1, 0, -4.3), V(6.5, 4.4, -4.0), 3), wall);
    b.add(boxGeo(V(2.3, 0, -4.3), V(4.1, 1.15, -4.0), 3), wall);
    b.add(boxGeo(V(2.3, 2.75, -4.3), V(4.1, 4.4, -4.0), 3), wall);
    b.add(boxGeo(V(-6.5, 0, -4.3), V(-6.2, 4.4, 4.0), 3), wall);
    b.add(boxGeo(V(6.2, 0, -4.3), V(6.5, 4.4, 2.0), 3), wall);
    b.add(boxGeo(V(-6.5, 0, -4.0), V(6.5, 0.18, -3.95)), woodD); // skirting
    // window: frame, mullions, sill, the view behind
    const frame = lam("labFrame", () => ({ color: "#f1ece0" }));
    b.add(boxGeo(V(2.25, 1.08, -4.02), V(4.15, 1.16, -3.86)), frame);
    b.add(boxGeo(V(2.25, 2.74, -4.02), V(4.15, 2.82, -3.95)), frame);
    for (const x of [2.25, 3.16, 4.07]) b.add(boxGeo(V(x, 1.15, -4.02), V(x + 0.08, 2.75, -3.95)), frame);
    b.add(boxGeo(V(2.3, 1.92, -4.02), V(4.1, 1.98, -3.95)), frame);
    const view = new THREE.Mesh(quad(V(1.6, 0.6, -6), V(4.8, 0.6, -6), V(4.8, 3.6, -6), V(1.6, 3.6, -6)), new THREE.MeshBasicMaterial({ map: viewTex(), fog: false }));
    L.add(view);
    // blackboard
    b.add(boxGeo(V(-1.45, 1.25, -4.0), V(1.45, 2.65, -3.95)), woodD);
    b.add(quad(V(-1.35, 1.33, -3.94), V(1.35, 1.33, -3.94), V(1.35, 2.57, -3.94), V(-1.35, 2.57, -3.94)), lam("labBoard", () => ({ map: boardTex() })));
    // shelves of jars on the back wall, left
    const r = rng(42), liqs = ["#e2c23a", "#8fc46a", "#5fa8d6", "#c8553f", "#d98a3a", "#b47ad1", "#e9e4a6", "#6cc2b0", "#e07aa0"];
    const glassGeos: THREE.BufferGeometry[] = [];
    for (const y of [0.55, 1.25, 1.95, 2.65]) {
      b.add(boxGeo(V(-6.2, y - 0.04, -3.98), V(-1.7, y, -3.5)), wood);
      for (let x = -6.05; x < -1.85;) {
        const rr = 0.05 + 0.045 * r(), h = 0.14 + 0.2 * r(), cx = x + rr;
        x += 2 * rr + 0.03 + 0.04 * r();
        if (y === 1.25 && Math.abs(cx + 3.0) < 0.2) continue; // the hero jar's slot
        const cz = -3.74 + (r() - 0.5) * 0.1;
        const ci = Math.floor(r() * 99) % liqs.length;
        b.add(cyl(rr * 0.92, rr * 0.92, h * (0.45 + 0.4 * r()), 14), lam("shelfLiq" + ci, () => ({ color: liqs[ci] })), at(cx, y + 0.004, cz));
        b.add(new THREE.TorusGeometry(rr, rr * 0.07, 6, 14).rotateX(Math.PI / 2), lam("jarRim", () => ({ color: "#e8f4f2" })), at(cx, y + h, cz));
        glassGeos.push(cyl(rr, rr, h, 14, true).translate(cx, y, cz));
      }
    }
    for (const x of [-6.2, -3.95, -1.75]) b.add(boxGeo(V(x, 0, -3.98), V(x + 0.06, 2.7, -3.5)), woodD);
    // workbench + stool + a few things on it
    b.add(boxGeo(V(-1.3, 0.9, -0.75), V(1.3, 0.97, 0.15)), wood);
    for (const [x, z] of [[-1.22, -0.68], [1.16, -0.68], [-1.22, 0.02], [1.16, 0.02]]) b.add(boxGeo(V(x, 0, z), V(x + 0.07, 0.9, z + 0.07)), woodD);
    b.add(boxGeo(V(-1.25, 0.25, -0.7), V(1.22, 0.29, 0.1)), woodD);
    b.add(cyl(0.2, 0.2, 0.5, 16), woodD, at(-0.35, 0, -1.45)); // stool
    b.add(boxGeo(V(0.7, 0.97, -0.55), V(1.1, 1.03, -0.4)), woodD); // test tube rack
    for (let k = 0; k < 5; k++) b.add(cyl(0.022, 0.022, 0.16, 10), lam("shelfLiq" + (k % 9), () => ({ color: liqs[k % 9] })), at(0.74 + k * 0.08, 0.99, -0.47));
    b.add(cyl(0.06, 0.04, 0.12, 14), lam("labBrass", () => ({ color: "#c9a04a" })), at(-0.9, 0.97, -0.4)); // burner
    b.add(cyl(0.12, 0.12, 0.02, 20), lam("labDish", () => ({ color: "#f4f1ea" })), at(-0.35, 0.97, -0.25)); // dish
    // a door on the left wall
    b.add(boxGeo(V(-6.22, 0, 1.2), V(-6.12, 2.3, 2.3)), woodD);
    b.build(L);
    const gm = new THREE.Mesh(mergeGeos(glassGeos), new THREE.MeshBasicMaterial({ color: "#dff3f6", transparent: true, opacity: 0.25, depthWrite: false, side: THREE.DoubleSide, fog: false }));
    gm.layers.set(NOINK); gm.renderOrder = 2; L.add(gm);
  }

  private buildStreet() {
    const b = new Batch(), [sx, , sz] = STREET;
    b.add(quadUp(sx - 6, sx + 6, sz - 70, sz + 70, 3, 35, 0.02), lam("cobbleHD", () => ({ map: cobbleHD() })));
    const walk = lam("walkHD", () => ({ map: stoneHD("copeHD", ["#e6dccd", "#ddd3c3", "#ece4d6", "#d6cbba"], "#aea293") }));
    for (const s of [-1, 1]) b.add(boxGeo(V(sx + s * 6 - (s > 0 ? 0 : 1.6), -0.05, sz - 70), V(sx + s * 6 + (s > 0 ? 1.6 : 0), 0.14, sz + 70), 2), walk);
    b.add(quadUp(sx - 60, sx + 60, sz - 120, sz + 120, 30, 60, -0.03), lam("cobbleHD", () => ({ map: cobbleHD() })));
    // houses both sides, facades to the street
    let i = 0;
    for (const s of [-1, 1]) for (let z = -44; z < 70; i++) {
      const w = 7 + (i * 37 % 5), h = 9 + (i * 53 % 6), d = 9;
      house(b, sx + s * (7.6 + d / 2), sz + z + w / 2, s < 0 ? Math.PI / 2 : -Math.PI / 2, w, d, h, i, 0);
      z += w + 0.05;
    }
    // the institute closes the street
    house(b, sx, sz - 58, 0, 24, 12, 13, 7, 0);
    b.add(quad(V(sx - 5, 9.6, sz - 51.9), V(sx + 5, 9.6, sz - 51.9), V(sx + 5, 11.2, sz - 51.9), V(sx - 5, 11.2, sz - 51.9)), lam("nbSign", () => ({ map: signTex() })));
    // street lamps
    const iron = lam("nbIron", () => ({ color: "#2d3340" }));
    for (const s of [-1, 1]) for (let z = -40; z < 60; z += 14) {
      b.add(boxGeo(V(sx + s * 6.5 - 0.06, 0, sz + z - 0.06), V(sx + s * 6.5 + 0.06, 3.6, sz + z + 0.06)), iron);
      b.add(boxGeo(V(sx + s * 6.5 - 0.2, 3.6, sz + z - 0.2), V(sx + s * 6.5 + 0.2, 4.0, sz + z + 0.2)), lam("nbLamp", () => ({ color: "#ffe6a0", emissive: "#ffcf6a", emissiveIntensity: 0.6 })));
    }
    b.build(this.sets.street);
  }

  private buildMicro() {
    const b = new Batch(), [mx, , mz] = MICRO;
    const gold = lam("nbGold", () => ({ color: "#e9b52e" })), goldD = lam("nbGoldD", () => ({ color: "#c9932a" }));
    b.add(cyl(9, 9, 0.7, 64), gold, at(mx, 0, mz));
    b.add(new THREE.TorusGeometry(7.6, 0.18, 10, 64).rotateX(Math.PI / 2), goldD, at(mx, 0.7, mz));
    b.add(cyl(2.6, 2.4, 0.35, 48), goldD, at(mx, 0.7, mz - 1.5));
    const r = rng(9);
    for (let k = 0; k < 40; k++) { const a = (k / 40) * Math.PI * 2; b.add(new THREE.SphereGeometry(0.22 + 0.1 * r(), 10, 8).scale(1.6, 0.5, 0.8).rotateY(-a), goldD, at(mx + 6.4 * Math.cos(a), 0.75, mz + 6.4 * Math.sin(a))); }
    b.add(cyl(60, 60, 0.4, 64), lam("nbJarFloor", () => ({ color: "#d7e3c0" })), at(mx, -0.45, mz));
    b.build(this.sets.micro);
    const liquid = new THREE.Mesh(new THREE.SphereGeometry(80, 32, 16), new THREE.MeshBasicMaterial({ color: "#d4dc95", side: THREE.BackSide, fog: false }));
    liquid.position.set(mx, 0, mz); liquid.layers.set(NOINK); this.sets.micro.add(liquid);
  }

  private buildHall() {
    const b = new Batch(), [hx, , hz] = HALL;
    b.add(boxGeo(V(hx - 30, -0.05, hz - 6), V(hx + 30, 0.02, hz + 30)), lam("hallFloor", () => ({ map: planksHD() })));
    b.add(quadUp(hx - 1.6, hx + 1.6, hz + 3, hz + 28, 1, 8, 0.03), lam("nbCarpet", () => ({ map: carpetTex() })));
    b.add(boxGeo(V(hx - 8, 0, hz - 3), V(hx + 8, 0.8, hz + 3)), lam("hallStage", () => ({ color: "#7a4a2c" })));
    b.add(boxGeo(V(hx - 8.05, 0.7, hz + 2.95), V(hx + 8.05, 0.82, hz + 3.08)), lam("nbGoldD", () => ({ color: "#c9932a" })));
    for (let k = 0; k < 4; k++) b.add(boxGeo(V(hx - 1.2, 0, hz + 3 + k * 0.3), V(hx + 1.2, 0.8 - k * 0.2, hz + 3.3 + k * 0.3)), lam("hallStage", () => ({ color: "#7a4a2c" })));
    b.add(quad(V(hx - 12, 0.8, hz - 2.6), V(hx + 12, 0.8, hz - 2.6), V(hx + 12, 9, hz - 2.6), V(hx - 12, 9, hz - 2.6), 3, 1), lam("nbCurtain", () => ({ map: curtainTex() })));
    b.add(boxGeo(V(hx - 12, 7.6, hz - 2.5), V(hx + 12, 9, hz - 2.3)), lam("nbGoldD", () => ({ color: "#c9932a" })));
    b.add(new THREE.CylinderGeometry(1.5, 1.5, 0.12, 48).rotateX(Math.PI / 2), lam("nbGold", () => ({ color: "#e9b52e" })), at(hx, 4.6, hz - 2.4));
    b.add(new THREE.TorusGeometry(1.25, 0.07, 8, 48), lam("nbGoldD", () => ({ color: "#c9932a" })), at(hx, 4.6, hz - 2.3));
    b.add(boxGeo(V(hx + 2.4, 0.8, hz - 0.6), V(hx + 3.2, 1.95, hz + 0.1)), lam("hallPodium", () => ({ color: "#5a3420" })));
    // side walls of the hall
    for (const s of [-1, 1]) b.add(boxGeo(V(hx + s * 14 - 0.3, 0, hz - 6), V(hx + s * 14 + 0.3, 10, hz + 30), 3), lam("hallWall", () => ({ map: stoneHD("hallWallHD", ["#e6d2b0", "#dcc7a3", "#ead9bb", "#d3bf9a"], "#b49f7c") })));
    // the foundry table of shot 24
    b.add(boxGeo(V(hx - 0.9, 0.85, hz + 5.0), V(hx + 0.9, 0.92, hz + 5.8)), lam("labWoodD", () => ({ color: "#6e4426" })));
    for (const [x, z] of [[-0.85, 5.05], [0.8, 5.05], [-0.85, 5.7], [0.8, 5.7]]) b.add(boxGeo(V(hx + x, 0, hz + z), V(hx + x + 0.05, 0.85, hz + z + 0.05)), lam("labWoodD", () => ({ color: "#6e4426" })));
    b.build(this.sets.hall);
    void roofHD;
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
    const az = THREE.MathUtils.degToRad(SUN_SHOT[id]?.az ?? (s.set === "lab" ? 160 : L.az)), el = THREE.MathUtils.degToRad(SUN_SHOT[id]?.el ?? (s.set === "lab" ? 58 : L.el));
    const hx = fx * Math.cos(az) - fz * Math.sin(az), hz = fz * Math.cos(az) + fx * Math.sin(az);
    v = new THREE.Vector3(hx * Math.cos(el), Math.sin(el), hz * Math.cos(el)).normalize();
    this.sunCache.set(id, v);
    return v;
  }
  private actor(i: number) { while (this.actors.length <= i) this.actors.push(new Actor(this.root)); return this.actors[i]; }
  private fx(i: number) { while (this.fxs.length <= i) this.fxs.push(new Fx(this.root)); return this.fxs[i]; }

  update(id: number, f: number, cam: THREE.PerspectiveCamera, scene: THREE.Scene) {
    const t = f / FPS, s = SHOTS[id - 1], L = LIGHTS[s.light], K = LOOK[s.light];
    // ---- camera ----
    const c = camAt(id, f);
    cam.position.set(...c.pos); cam.up.set(0, 1, 0); cam.lookAt(...c.look); cam.rotateZ(c.roll);
    cam.fov = c.fov; cam.near = 0.05; cam.far = 1500; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    cam.layers.enable(NOINK);
    const focus = V(...c.look), dist = cam.position.distanceTo(focus);
    // ---- sets ----
    for (const k of Object.keys(this.sets) as SetName[]) this.sets[k].visible = k === s.set;
    // ---- the hero jar: position, liquid colour (clear -> orange tea in shot 17, orange after) ----
    this.heroJar.position.set(...jarAt(id, t));
    const o = id < 17 ? 0 : id > 17 ? 1 : smooth((t - T.orange0) / (T.orange1 - T.orange0));
    this.heroLiquid.color.copy(LIQ0).lerp(LIQ1, o);
    // ---- micro bubble ----
    const bu = ((t * 0.35) % 1);
    this.bubble.position.set(MICRO[0] - 4 + 2 * Math.sin(t), 1 + 8 * bu, MICRO[2] - 3);
    this.bubble.scale.setScalar(0.5 + 0.3 * bu);
    // ---- light rig ----
    const sunDir = this.shotSun(id, s, L);
    this.hemi.color.set(L.sky); this.hemi.groundColor.set(L.ground); this.hemi.intensity = L.hemiI * (s.set === "hall" ? 1.3 : 1);
    this.sun.color.set(L.sunCol); this.sun.intensity = L.sunI;
    let Rr = THREE.MathUtils.clamp(dist * 1.15 + 7, 10, 95);
    if (s.set === "street") Rr = Math.max(Rr, 50);
    if (s.set === "lab") Rr = Math.max(Rr, 12);
    this.sun.position.copy(focus).addScaledVector(sunDir, 220); this.sun.target.position.copy(focus);
    const sc = this.sun.shadow.camera;
    sc.left = -Rr; sc.right = Rr; sc.top = Rr; sc.bottom = -Rr; sc.near = 20; sc.far = 480; sc.updateProjectionMatrix();
    this.sun.shadow.bias = L.bias; this.sun.shadow.normalBias = L.normalBias * (Rr / 12);
    TONE.uLitCol.value.set(...L.lit); TONE.uShadeCol.value.set(...L.shade); TONE.uShadeLift.value.set(...L.lift);
    TONE.uLambert.value = L.lambert; TONE.uSideK.value = L.sideK; TONE.uTerm.value = L.term; TONE.uBounce.value.set(...K.bounce); TONE.uSat.value = K.sat;
    CHAR.uCharTint.value.set(...L.charTint); CHAR.uCharShade.value = L.charShade; CHAR.uGrad.value = L.charGrad;
    CHAR.uBodyGrad.value = L.bodyGrad; CHAR.uSideTint.value.set(...L.sideTint);
    // ---- sky + fog ----
    const su = this.skyMat.uniforms;
    K.sky.c.forEach((h, i) => untone(h, su["c" + i].value));
    const e = K.sky.e.map((deg) => THREE.MathUtils.degToRad(deg));
    su.e.value.set(e[1], e[2], e[3], e[4]); su.lo.value = 0;
    this.sky.position.copy(cam.position);
    const sf = SET_FOG[s.set];
    if (sf) { untone(sf[0], this.fog.color); this.fog.near = sf[1]; this.fog.far = sf[2]; }
    else { untone(L.fog, this.fog.color); this.fog.near = L.fogNear; this.fog.far = s.set === "street" ? 260 : L.fogFar; }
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

/** merge non-indexed position-only geometries (the shelf glass) into one */
const mergeGeos = (gs: THREE.BufferGeometry[]) => {
  const arr: number[] = [];
  for (const g of gs) { const p = (g.index ? g.toNonIndexed() : g).attributes.position.array; for (let i = 0; i < p.length; i++) arr.push(p[i]); }
  const out = new THREE.BufferGeometry(); out.setAttribute("position", new THREE.Float32BufferAttribute(arr, 3)); return out;
};
export type { V3 };
