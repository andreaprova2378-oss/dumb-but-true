// "The Bat Bomb" world (made from the jet world): dentist office at night, bat cave, wood-and-paper town, army lab hut, desert test base.
import * as THREE from "three";
import { Batch, V, lam, boxGeo, quad } from "../bridge/build";
import { ctex, planksHD } from "../bridge/paint";
import { LIGHTS, LOOK, LightPreset } from "../bridge/lights";
import { TONE, CHAR, untone } from "../bridge/shade";
import { NOINK } from "../bridge/ink";
import { Pool, Actor, Fx } from "../bridge/cast";
import { FPS, ACTS, Act, SetName, OFFICE, CAVE, TOWN, LAB, BASE, camAt, V3 } from "./story";
import { stage } from "./cast";

const quadUp = (x0: number, x1: number, z0: number, z1: number, u: number, v: number, y = 0) => quad(V(x0, y, z1), V(x1, y, z1), V(x1, y, z0), V(x0, y, z0), u, v);
const cyl = (r0: number, r1: number, h: number, n = 16) => { const g = new THREE.CylinderGeometry(r1, r0, h, n); g.translate(0, h / 2, 0); return g; };
const at = (x: number, y: number, z: number) => new THREE.Matrix4().makeTranslation(x, y, z);
const hh = (i: number, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
const SET_FOG: Record<SetName, [string, number, number]> = { office: ["#1a1830", 30, 120], cave: ["#140f22", 8, 40], town: ["#e8b890", 40, 260], lab: ["#2a2418", 30, 120], base: ["#f0b88a", 60, 420] };
const tileTex = () => ctex("btTile", 256, 256, (g) => { g.fillStyle = "#e8f0ee"; g.fillRect(0, 0, 256, 256); g.fillStyle = "#b8c8c8"; for (let k = 0; k <= 256; k += 64) { g.fillRect(k - 2, 0, 4, 256); g.fillRect(0, k - 2, 256, 4); } });
const officeWallTex = () => ctex("btOWall", 512, 512, (g) => { g.fillStyle = "#4a8a8a"; g.fillRect(0, 0, 512, 512); g.fillStyle = "#3e7a7a"; for (let x = 0; x < 512; x += 48) g.fillRect(x, 0, 16, 512); g.fillStyle = "#e8e0cc"; g.fillRect(0, 300, 512, 14); });
const rockTex = () => ctex("btRock", 512, 512, (g) => { g.fillStyle = "#4a3a52"; g.fillRect(0, 0, 512, 512); for (let k = 0; k < 260; k++) { g.fillStyle = ["#3a2c44", "#5a4862", "#43344c"][k % 3]; const x = (k * 197) % 512, y = (k * 113) % 512; g.beginPath(); g.ellipse(x, y, 18 + (k % 5) * 6, 10 + (k % 3) * 5, k, 0, 7); g.fill(); } });
const woodTex = () => ctex("btWood", 512, 512, (g) => { g.fillStyle = "#8a5a32"; g.fillRect(0, 0, 512, 512); g.fillStyle = "#6e4424"; for (let y = 0; y < 512; y += 40) g.fillRect(0, y, 512, 5); g.fillStyle = "#9a6a3e"; for (let k = 0; k < 60; k++) g.fillRect((k * 83) % 512, (k * 47) % 512, 40, 3); });
const paperTex = () => ctex("btPaper", 256, 256, (g) => { g.fillStyle = "#f4ead0"; g.fillRect(0, 0, 256, 256); g.fillStyle = "#6e4424"; for (let k = 0; k <= 256; k += 64) { g.fillRect(k - 5, 0, 10, 256); g.fillRect(0, k - 5, 256, 10); } });
const roofTex = () => ctex("btRoof", 256, 256, (g) => { g.fillStyle = "#3a4258"; g.fillRect(0, 0, 256, 256); g.fillStyle = "#2a3044"; for (let x = 0; x < 256; x += 22) g.fillRect(x, 0, 6, 256); });
const dirtTex = () => ctex("btDirt", 256, 256, (g) => { g.fillStyle = "#8a6a4a"; g.fillRect(0, 0, 256, 256); for (let k = 0; k < 500; k++) { g.fillStyle = k % 2 ? "#7a5c3e" : "#9a7a58"; g.fillRect((k * 53) % 256, (k * 29) % 256, 3, 3); } });
const sandTex = () => ctex("btSand", 512, 512, (g) => { g.fillStyle = "#d8a86a"; g.fillRect(0, 0, 512, 512); for (let k = 0; k < 900; k++) { g.fillStyle = ["#c8985a", "#e4b87a", "#c08e52"][k % 3]; g.fillRect((k * 197) % 512, (k * 113) % 512, 4, 3); } });
const planksTex = () => ctex("btPlanks", 512, 512, (g) => { g.fillStyle = "#a8784a"; g.fillRect(0, 0, 512, 512); g.fillStyle = "#7a5432"; for (let x = 0; x < 512; x += 64) g.fillRect(x, 0, 6, 512); for (let k = 0; k < 30; k++) { g.beginPath(); g.ellipse((k * 131) % 512, (k * 71) % 512, 6, 10, 0, 0, 7); g.fill(); } });
const diplomaTex = () => ctex("btDiploma", 256, 200, (g) => { g.fillStyle = "#c9a24a"; g.fillRect(0, 0, 256, 200); g.fillStyle = "#f8f0dc"; g.fillRect(14, 14, 228, 172); g.fillStyle = "#8a8a9a"; for (let y = 60; y < 160; y += 22) g.fillRect(40, y, 176, 7); g.fillStyle = "#c8282e"; g.beginPath(); g.arc(200, 150, 18, 0, 7); g.fill(); });
const toothTex = () => ctex("btTooth", 256, 320, (g) => { g.fillStyle = "#3a9ad8"; g.fillRect(0, 0, 256, 320); g.fillStyle = "#ffffff"; g.strokeStyle = "#1d1a22"; g.lineWidth = 10; g.beginPath(); g.moveTo(60, 80); g.quadraticCurveTo(128, 40, 196, 80); g.quadraticCurveTo(220, 160, 180, 260); g.lineTo(150, 200); g.lineTo(106, 200); g.lineTo(76, 260); g.quadraticCurveTo(36, 160, 60, 80); g.fill(); g.stroke(); g.fillStyle = "#1d1a22"; g.beginPath(); g.arc(104, 120, 9, 0, 7); g.arc(152, 120, 9, 0, 7); g.fill(); });
const cone = (r: number, h: number, n = 7) => { const g = new THREE.ConeGeometry(r, h, n); g.translate(0, -h / 2, 0); return g; }; // tip down: stalactite
const coneUp = (r: number, h: number, n = 7) => { const g = new THREE.ConeGeometry(r, h, n); g.translate(0, h / 2, 0); return g; };
/** triangular prism roof along x: width w (z), height h, length L */
const prism = (L: number, w: number, h: number) => { const g = new THREE.CylinderGeometry(1, 1, L, 3); g.rotateZ(Math.PI / 2); g.rotateX(-Math.PI / 2); g.scale(1, h / 1.5, w / 1.732); g.translate(0, h / 3, 0); return g; };
export class World {
  root = new THREE.Group();
  private sets: Record<SetName, THREE.Group> = { office: new THREE.Group(), cave: new THREE.Group(), town: new THREE.Group(), lab: new THREE.Group(), base: new THREE.Group() };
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
    this.buildOffice(); this.buildCave(); this.buildTown(); this.buildLab(); this.buildBase();
  }

  private buildOffice() {
    const b = new Batch(), [ox, , oz] = OFFICE;
    b.add(quadUp(ox - 5, ox + 5, oz - 3.5, oz + 6, 8, 8, 0), lam("btTileM", () => ({ map: tileTex() })));
    const wall = lam("btOWallM", () => ({ map: officeWallTex() }));
    b.add(boxGeo(V(ox - 5, 0, oz - 3.8), V(ox + 5, 3.2, oz - 3.5)), wall);
    b.add(boxGeo(V(ox - 5.3, 0, oz - 3.8), V(ox - 5, 3.2, oz + 6)), wall);
    b.add(boxGeo(V(ox + 5, 0, oz - 3.8), V(ox + 5.3, 3.2, oz + 6)), wall);
    // night window, diplomas, tooth poster
    b.add(boxGeo(V(ox - 3.6, 1.2, oz - 3.48), V(ox - 2.2, 2.6, oz - 3.44)), lam("btWin", () => ({ color: "#2a3a7a", emissive: "#3a5ad8", emissiveIntensity: 0.9 })));
    b.add(boxGeo(V(ox - 3.7, 1.15, oz - 3.44), V(ox - 2.1, 1.22, oz - 3.36)), lam("btSill", () => ({ color: "#e8e0cc" })));
    for (const [x, y] of [[0.6, 2.2], [1.25, 2.2], [0.95, 1.65]] as [number, number][]) b.add(quad(V(ox + x - 0.25, y - 0.2, oz - 3.46), V(ox + x + 0.25, y - 0.2, oz - 3.46), V(ox + x + 0.25, y + 0.2, oz - 3.46), V(ox + x - 0.25, y + 0.2, oz - 3.46), 1, 1), lam("btDipM", () => ({ map: diplomaTex() })));
    b.add(quad(V(ox - 1.6, 1.4, oz - 3.46), V(ox - 0.9, 1.4, oz - 3.46), V(ox - 0.9, 2.28, oz - 3.46), V(ox - 1.6, 2.28, oz - 3.46), 1, 1), lam("btToothM", () => ({ map: toothTex() })));
    // dental chair (teal), lamp arm with a glowing disc
    const chair = lam("btChair", () => ({ color: "#2fa8a0" })), metal = lam("btMetal", () => ({ color: "#c9cdd6" }));
    b.add(cyl(0.18, 0.12, 0.3, 12), metal, at(ox - 1.0, 0, oz - 1.85));
    b.add(boxGeo(V(ox - 1.35, 0.3, oz - 2.05), V(ox - 0.65, 0.45, oz - 1.35)), chair);
    b.add(boxGeo(V(ox - 1.35, 0.45, oz - 2.25), V(ox - 0.65, 1.25, oz - 2.05)), chair);
    b.add(boxGeo(V(ox - 1.15, 1.25, oz - 2.25), V(ox - 0.85, 1.45, oz - 2.1)), chair);
    b.add(cyl(0.035, 0.035, 2.3, 8), metal, at(ox - 1.9, 0, oz - 2.6));
    b.add(boxGeo(V(ox - 1.9, 2.25, oz - 2.62), V(ox - 1.05, 2.3, oz - 2.58)), metal);
    b.add(cyl(0.22, 0.16, 0.12, 16), lam("btLamp", () => ({ color: "#fff4d0", emissive: "#ffe8a0", emissiveIntensity: 1.8 })), at(ox - 1.05, 2.12, oz - 2.6));
    // desk + green lamp + tool tray
    const desk = lam("btDesk", () => ({ color: "#6a3e24" }));
    b.add(boxGeo(V(ox + 1.2, 0.75, oz - 3.2), V(ox + 2.8, 0.82, oz - 2.4)), desk);
    b.add(boxGeo(V(ox + 1.25, 0, oz - 3.15), V(ox + 1.6, 0.75, oz - 2.45)), desk);
    b.add(boxGeo(V(ox + 2.4, 0, oz - 3.15), V(ox + 2.75, 0.75, oz - 2.45)), desk);
    b.add(cyl(0.18, 0.08, 0.16, 12), lam("btDeskLamp", () => ({ color: "#3a8a4a", emissive: "#ffd070", emissiveIntensity: 0.9 })), at(ox + 2.4, 1.1, oz - 2.9));
    b.add(cyl(0.02, 0.02, 0.3, 6), metal, at(ox + 2.4, 0.82, oz - 2.9));
    b.add(boxGeo(V(ox - 0.4, 0.95, oz - 1.95), V(ox - 0.05, 0.98, oz - 1.7)), metal);
    b.add(cyl(0.03, 0.03, 0.95, 6), metal, at(ox - 0.22, 0, oz - 1.82));
    b.build(this.sets.office);
  }

  private buildCave() {
    const b = new Batch(), [ox, , oz] = CAVE, rock = lam("btRockM", () => ({ map: rockTex() }));
    b.add(quadUp(ox - 8, ox + 8, oz - 30, oz + 6, 6, 12, 0), rock);
    b.add(boxGeo(V(ox - 7, 0, oz - 30), V(ox - 4.5, 7, oz + 6)), rock);
    b.add(boxGeo(V(ox + 4.5, 0, oz - 30), V(ox + 7, 7, oz + 6)), rock);
    b.add(boxGeo(V(ox - 7, 6.2, oz - 30), V(ox + 7, 7.5, oz + 6)), rock);
    // back wall with a glowing mouth (dusk outside)
    b.add(boxGeo(V(ox - 7, 0, oz - 30.5), V(ox - 1.8, 7, oz - 30)), rock);
    b.add(boxGeo(V(ox + 1.8, 0, oz - 30.5), V(ox + 7, 7, oz - 30)), rock);
    b.add(boxGeo(V(ox - 1.8, 3.6, oz - 30.5), V(ox + 1.8, 7, oz - 30)), rock);
    b.add(boxGeo(V(ox - 1.8, 0, oz - 31.2), V(ox + 1.8, 3.6, oz - 31.0)), lam("btMouth", () => ({ color: "#ff9a5a", emissive: "#ff8a4a", emissiveIntensity: 1.4 })));
    for (let k = 0; k < 46; k++) { const x = (hh(k, 1) - 0.5) * 8.6, z = -hh(k, 2) * 28 + 4, h = 0.4 + hh(k, 3) * 1.4; b.add(cone(0.12 + hh(k, 4) * 0.25, h), rock, at(ox + x, 6.25, oz + z)); }
    for (let k = 0; k < 24; k++) { const x = (hh(k, 5) - 0.5) * 8.4, z = -hh(k, 6) * 28 + 3, h = 0.3 + hh(k, 7) * 1.0; if (Math.abs(x) < 1.2) continue; b.add(coneUp(0.15 + hh(k, 8) * 0.3, h), rock, at(ox + x, 0, oz + z)); }
    b.build(this.sets.cave);
  }

  private buildTown() {
    const b = new Batch(), [ox, , oz] = TOWN;
    b.add(quadUp(ox - 300, ox + 300, oz - 300, oz + 300, 100, 100, 0), lam("btDirtM", () => ({ map: dirtTex() })));
    const wood = lam("btWoodM", () => ({ map: woodTex() })), paper = lam("btPaperM", () => ({ map: paperTex(), emissive: "#ffb860", emissiveIntensity: 0.25 })), roof = lam("btRoofM", () => ({ map: roofTex() }));
    for (let i = -4; i <= 4; i++) for (let j = 0; j < 6; j++) {
      const x = i * 4.2 + (j % 2) * 1.2, z = -2.4 - j * 4.6, w = 3.0 + hh(i + 9, j) * 0.6, d = 2.6, hgt = 2.2 + hh(i, j + 3) * 0.3;
      if (j === 0 && i === 0) { /* the hero house: front at z = -1.25 */ }
      b.add(boxGeo(V(ox + x - w / 2, 0, oz + z - d / 2), V(ox + x + w / 2, hgt, oz + z + d / 2)), wood);
      b.add(quad(V(ox + x - w * 0.35, 0.5, oz + z + d / 2 + 0.01), V(ox + x + w * 0.35, 0.5, oz + z + d / 2 + 0.01), V(ox + x + w * 0.35, hgt - 0.35, oz + z + d / 2 + 0.01), V(ox + x - w * 0.35, hgt - 0.35, oz + z + d / 2 + 0.01), 2, 1), paper);
      b.add(prism(w + 0.8, d + 1.0, 1.3), roof, at(ox + x, hgt, oz + z));
      b.add(boxGeo(V(ox + x - w / 2 - 0.4, hgt - 0.08, oz + z - d / 2 - 0.5), V(ox + x + w / 2 + 0.4, hgt, oz + z + d / 2 + 0.5)), lam("btEave", () => ({ color: "#2a2230" })));
    }
    for (let k = 0; k < 12; k++) { const x = (hh(k, 11) - 0.5) * 70, z = -30 - hh(k, 12) * 30; b.add(cyl(0.25, 0.2, 3, 6), lam("btBark", () => ({ color: "#5a3a22" })), at(ox + x, 0, oz + z)); b.add(new THREE.IcosahedronGeometry(2.0, 1), lam("btLeaf", () => ({ color: "#3e7a3a" })), at(ox + x, 4.0, oz + z)); }
    for (let k = 0; k < 6; k++) b.add(new THREE.SphereGeometry(1, 16, 10).scale(26 + k * 3, 12 + hh(k, 2) * 8, 20), lam("btHill", () => ({ color: "#5a7a6a" })), at(ox - 90 + k * 36, 0, oz - 140 - hh(k, 3) * 40));
    b.build(this.sets.town);
  }

  private buildLab() {
    const b = new Batch(), [ox, , oz] = LAB, pl = lam("btPlanksM", () => ({ map: planksTex() }));
    b.add(quadUp(ox - 5, ox + 5, oz - 3.5, oz + 6, 4, 4, 0), lam("btLabFloor", () => ({ map: planksHD() })));
    b.add(boxGeo(V(ox - 5, 0, oz - 3.8), V(ox + 5, 3.0, oz - 3.5)), pl);
    b.add(boxGeo(V(ox - 5.3, 0, oz - 3.8), V(ox - 5, 3.0, oz + 6)), pl);
    b.add(boxGeo(V(ox + 5, 0, oz - 3.8), V(ox + 5.3, 3.0, oz + 6)), pl);
    // workbench + hanging lamp
    const bench = lam("btBench", () => ({ color: "#5a3a22" }));
    b.add(boxGeo(V(ox - 1.4, 0.85, oz - 1.95), V(ox + 0.8, 0.92, oz - 1.05)), bench);
    for (const x of [-1.35, 0.7]) for (const z of [-1.9, -1.15]) b.add(boxGeo(V(ox + x, 0, oz + z), V(ox + x + 0.07, 0.85, oz + z + 0.07)), bench);
    b.add(cyl(0.01, 0.01, 1.0, 4), lam("btWire", () => ({ color: "#1d1a22" })), at(ox - 0.3, 2.0, oz - 1.5));
    b.add(cyl(0.28, 0.08, 0.2, 16), lam("btShade", () => ({ color: "#3a5a3a" })), at(ox - 0.3, 1.85, oz - 1.5));
    b.add(new THREE.SphereGeometry(0.07, 10, 8), lam("btBulb", () => ({ color: "#fff4d0", emissive: "#ffd890", emissiveIntensity: 2.2 })), at(ox - 0.3, 1.84, oz - 1.5));
    // shelves with jars, crates
    b.add(boxGeo(V(ox - 4.2, 1.6, oz - 3.5), V(ox - 3.0, 1.65, oz - 3.2)), bench);
    for (let k = 0; k < 4; k++) b.add(cyl(0.08, 0.08, 0.22, 10), lam("btJar", () => ({ color: "#8ac8c0" })), at(ox - 4.1 + k * 0.3, 1.65, oz - 3.35));
    for (let k = 0; k < 3; k++) b.add(boxGeo(V(ox + 2.8 + k * 0.1, k * 0.5, oz - 3.3), V(ox + 3.4 + k * 0.1, k * 0.5 + 0.5, oz - 2.7)), lam("btCrate", () => ({ color: "#9a7a48" })));
    b.build(this.sets.lab);
  }

  private buildBase() {
    const b = new Batch(), [ox, , oz] = BASE;
    b.add(quadUp(ox - 400, ox + 400, oz - 400, oz + 400, 140, 140, 0), lam("btSandM", () => ({ map: sandTex() })));
    // mesas far away
    for (let k = 0; k < 7; k++) { const x = -150 + k * 50 + hh(k, 1) * 20, z = -160 - hh(k, 2) * 60, w = 20 + hh(k, 3) * 25, h = 14 + hh(k, 4) * 14; b.add(boxGeo(V(ox + x - w, 0, oz + z - 10), V(ox + x + w, h, oz + z + 10)), lam("btMesa", () => ({ color: "#b0644a" }))); }
    // hangar: half cylinder along z
    const hg = new THREE.CylinderGeometry(4, 4, 11, 20, 1, false, -Math.PI / 2, Math.PI); hg.rotateX(Math.PI / 2);
    b.add(hg, lam("btHangar", () => ({ color: "#9aa4a8" })), at(ox - 9, 0, oz - 15));
    b.add(boxGeo(V(ox - 12.5, 0, oz - 9.45), V(ox - 5.5, 3.6, oz - 9.4)), lam("btHangarDoor", () => ({ color: "#4a545a" })));
    // control tower
    const steel = lam("btSteel", () => ({ color: "#6a6a72" }));
    for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]] as [number, number][]) b.add(boxGeo(V(ox + 9 + x * 1.1 - 0.1, 0, oz - 20 + z * 1.1 - 0.1), V(ox + 9 + x * 1.1 + 0.1, 6, oz - 20 + z * 1.1 + 0.1)), steel);
    b.add(boxGeo(V(ox + 7.6, 6, oz - 21.4), V(ox + 10.4, 8.2, oz - 18.6)), lam("btTowerCab", () => ({ color: "#e8e0cc" })));
    b.add(boxGeo(V(ox + 7.55, 6.9, oz - 18.58), V(ox + 10.45, 7.8, oz - 18.55)), lam("btTowerWin", () => ({ color: "#2a3a4a" })));
    // barracks: three long huts
    for (let k = 0; k < 3; k++) { const x = 1 + k * 3.4; b.add(boxGeo(V(ox + x, 0, oz - 13), V(ox + x + 2.6, 2.0, oz - 7.5)), lam("btBarr", () => ({ color: "#d8d0b8" }))); b.add(prism(2.6, 6.0, 0.9).rotateY(Math.PI / 2), lam("btBarrRoof", () => ({ color: "#5a6a4a" })), at(ox + x + 1.3, 2.0, oz - 10.25)); for (let w = 0; w < 4; w++) b.add(boxGeo(V(ox + x + 0.3 + w * 0.55, 0.9, oz - 7.49), V(ox + x + 0.6 + w * 0.55, 1.4, oz - 7.47)), lam("btBarrWin", () => ({ color: "#2a3a4a" }))); }
    // fuel tank on legs
    const tk = new THREE.CylinderGeometry(1.0, 1.0, 4.2, 20); tk.rotateZ(Math.PI / 2);
    b.add(tk, lam("btTank", () => ({ color: "#d8dce4" })), at(ox - 5, 2.1, oz - 4.5));
    for (const x of [-1.6, -0.5, 0.6, 1.6]) { const rg = new THREE.CylinderGeometry(1.04, 1.04, 0.12, 20); rg.rotateZ(Math.PI / 2); b.add(rg, lam("btTankRing", () => ({ color: "#7a828c" })), at(ox - 5 + x, 2.1, oz - 4.5)); }
    for (const x of [-1.5, 1.5]) for (const z of [-0.6, 0.6]) b.add(boxGeo(V(ox - 5 + x - 0.06, 0, oz - 4.5 + z - 0.06), V(ox - 5 + x + 0.06, 1.3, oz - 4.5 + z + 0.06)), steel);
    b.add(boxGeo(V(ox - 7.05, 2.0, oz - 3.5), V(ox - 2.95, 2.2, oz - 3.45)), lam("btTankStripe", () => ({ color: "#c8282e" })));
    // the bat hut (door = card in cast.ts), front at z = -1.25
    b.add(boxGeo(V(ox - 3.2, 0, oz - 3.6), V(ox - 0.8, 2.3, oz - 1.3)), lam("btHut", () => ({ map: planksTex() })));
    b.add(prism(2.8, 2.9, 0.8), lam("btHutRoof", () => ({ color: "#4a3a2a" })), at(ox - 2, 2.3, oz - 2.45));
    b.add(boxGeo(V(ox - 2.45, 0, oz - 1.32), V(ox - 1.55, 1.85, oz - 1.28)), lam("btHutDark", () => ({ color: "#120e16" })));
    // the general's car (olive staff car)
    const olive = lam("btCar", () => ({ color: "#5a6a3a" })), blk = lam("btTire", () => ({ color: "#1d1a22" }));
    b.add(boxGeo(V(ox + 3.6, 0.35, oz + 0.0), V(ox + 6.4, 0.95, oz + 1.25)), olive);
    b.add(boxGeo(V(ox + 4.3, 0.95, oz + 0.1), V(ox + 5.7, 1.45, oz + 1.15)), olive);
    b.add(boxGeo(V(ox + 4.4, 1.0, oz + 1.151), V(ox + 5.6, 1.38, oz + 1.16)), lam("btCarWin", () => ({ color: "#2a3a4a" })));
    for (const x of [4.1, 5.9]) for (const z of [-0.02, 1.27]) b.add(cyl(0.34, 0.34, 0.2, 14).rotateX(Math.PI / 2), blk, at(ox + x, 0.34, oz + z));
    b.add(boxGeo(V(ox + 3.55, 0.6, oz + 0.15), V(ox + 3.6, 0.8, oz + 1.1)), lam("btGrill", () => ({ color: "#c9cdd6" })));
    // wooden poles + sandbags around
    for (let k = 0; k < 8; k++) b.add(cyl(0.08, 0.08, 4, 6), lam("btPoleW", () => ({ color: "#5a3a22" })), at(ox - 14 + k * 4.5, 0, oz - 26));
    b.build(this.sets.base);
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
    if (s.set === "base" || s.set === "town") Rr = Math.max(Rr, 24);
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
    this.disc.visible = s.set === "base" || s.set === "town";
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
