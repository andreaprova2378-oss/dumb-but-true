// "The Man Who Sold the Eiffel Tower" world: Paris (avenue + the tower), the hotel suite, the night station.
// Dense sets (props near the lens for foreground blur), warm practical lights with glow cards.
import * as THREE from "three";
import { Batch, V, lam, boxGeo, quad, house } from "../bridge/build";
import { ctex, rng, cobbleHD, planksHD, stoneHD } from "../bridge/paint";
import { LIGHTS, LOOK, LightPreset } from "../bridge/lights";
import { TONE, CHAR, untone } from "../bridge/shade";
import { NOINK } from "../bridge/ink";
import { Pool, Actor, Fx } from "../bridge/cast";
import { FPS, ACTS, Act, SetName, PARIS, HOTEL, STATION, TOWER, T, camAt, V3 } from "./story";
import { stage } from "./cast";

// ---------------- textures ----------------
/** iron lattice with an alpha mask: X bracing inside a frame; arch = cut a big arch from the bottom */
const latticeTex = (key: string, arch: boolean) => ctex(key, 512, 512, (g) => {
  g.clearRect(0, 0, 512, 512);
  g.strokeStyle = "#ffffff"; g.lineCap = "square";
  const cells = 6, s = 512 / cells;
  g.lineWidth = 16; g.strokeRect(8, 0, 496, 512);
  g.lineWidth = 7;
  for (let k = 0; k <= cells; k++) { g.beginPath(); g.moveTo(0, k * s); g.lineTo(512, k * s); g.stroke(); }
  for (let k = 0; k < cells; k++) { g.beginPath(); g.moveTo(0, k * s); g.lineTo(512, (k + 1) * s); g.moveTo(512, k * s); g.lineTo(0, (k + 1) * s); g.stroke(); }
  if (arch) { g.globalCompositeOperation = "destination-out"; g.beginPath(); g.moveTo(90, 512); g.lineTo(90, 300); g.quadraticCurveTo(256, 60, 422, 300); g.lineTo(422, 512); g.fill(); g.globalCompositeOperation = "source-over";
    g.lineWidth = 18; g.beginPath(); g.moveTo(90, 512); g.lineTo(90, 300); g.quadraticCurveTo(256, 60, 422, 300); g.lineTo(422, 512); g.stroke(); }
});
const wallpaperTex = () => ctex("eWall", 512, 512, (g) => {
  g.fillStyle = "#8c1f2e"; g.fillRect(0, 0, 512, 512);
  g.fillStyle = "#a32a3a"; for (let x = 0; x < 512; x += 64) g.fillRect(x, 0, 28, 512);
  g.fillStyle = "#e0b64a"; for (let y = 32; y < 512; y += 128) for (let x = 46; x < 512; x += 128) { g.beginPath(); g.moveTo(x, y - 14); g.lineTo(x + 10, y); g.lineTo(x, y + 14); g.lineTo(x - 10, y); g.fill(); }
});
/** the night view from the hotel window: lit tower against a deep blue sky */
const viewTex = () => ctex("eView", 512, 768, (g) => {
  const sky = g.createLinearGradient(0, 0, 0, 768); sky.addColorStop(0, "#0e1638"); sky.addColorStop(1, "#3b4f8f"); g.fillStyle = sky; g.fillRect(0, 0, 512, 768);
  g.fillStyle = "#fff6d8"; for (let k = 0; k < 60; k++) g.fillRect((k * 197) % 512, (k * 113) % 420, 2, 2);
  g.fillStyle = "#ffcf6a"; g.beginPath(); g.moveTo(200, 700); g.lineTo(245, 200); g.lineTo(256, 110); g.lineTo(267, 200); g.lineTo(312, 700); g.lineTo(290, 700); g.quadraticCurveTo(256, 600, 222, 700); g.fill();
  g.fillStyle = "#1d2440"; for (let x = 0; x < 512; x += 60) g.fillRect(x, 640 + ((x / 60) % 3) * 20, 58, 200);
  g.fillStyle = "#ffcf6a"; for (let x = 10; x < 512; x += 30) g.fillRect(x, 700 + ((x / 30) % 4) * 12, 8, 10);
});
const tableclothTex = () => ctex("eCloth", 256, 256, (g) => { g.fillStyle = "#f4efe2"; g.fillRect(0, 0, 256, 256); g.fillStyle = "#e6dcc4"; for (let k = 0; k < 256; k += 32) g.fillRect(0, k, 256, 3); });
const carTex = () => ctex("eCar", 512, 256, (g) => {
  g.fillStyle = "#1f4a3a"; g.fillRect(0, 0, 512, 256);
  g.fillStyle = "#e0b64a"; g.fillRect(0, 40, 512, 8); g.fillRect(0, 200, 512, 8);
  for (let x = 30; x < 512; x += 120) { g.fillStyle = "#ffd98a"; g.fillRect(x, 70, 80, 90); g.fillStyle = "#3a2a20"; g.fillRect(x + 38, 70, 4, 90); }
});

// ---------------- helpers ----------------
const quadUp = (x0: number, x1: number, z0: number, z1: number, u: number, v: number, y = 0) => quad(V(x0, y, z1), V(x1, y, z1), V(x1, y, z0), V(x0, y, z0), u, v);
const cyl = (r0: number, r1: number, h: number, n = 24) => { const g = new THREE.CylinderGeometry(r1, r0, h, n); g.translate(0, h / 2, 0); return g; };
const at = (x: number, y: number, z: number) => new THREE.Matrix4().makeTranslation(x, y, z);
const GLOWM = () => lam("eBulb", () => ({ color: "#fff1b8", emissive: "#ffc04a", emissiveIntensity: 1.3 }));
const SET_FOG: Record<SetName, [string, number, number]> = { paris: ["#2c3a6e", 40, 220], hotel: ["#3a1f2e", 12, 45], station: ["#1f2a52", 18, 90] };

export class World {
  root = new THREE.Group();
  private sets: Record<SetName, THREE.Group> = { paris: new THREE.Group(), hotel: new THREE.Group(), station: new THREE.Group() };
  private pool = new Pool(); private actors: Actor[] = []; private fxs: Fx[] = [];
  private hemi: THREE.HemisphereLight; private sun: THREE.DirectionalLight;
  private sky: THREE.Mesh; private skyMat: THREE.ShaderMaterial; private stars: THREE.Points;
  private fog = new THREE.Fog("#bccbec", 25, 420);
  private sunCache = new Map<number, THREE.Vector3>();
  private towerMat: THREE.MeshLambertMaterial[] = []; private train = new THREE.Group(); private door!: THREE.Mesh;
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
    const r = rng(7), sp: number[] = [];
    for (let i = 0; i < 1400; i++) { const a = r() * Math.PI * 2, el = Math.asin(0.08 + 0.92 * r()); sp.push(900 * Math.cos(el) * Math.cos(a), 900 * Math.sin(el), 900 * Math.cos(el) * Math.sin(a)); }
    const sg = new THREE.BufferGeometry(); sg.setAttribute("position", new THREE.Float32BufferAttribute(sp, 3));
    this.stars = new THREE.Points(sg, new THREE.PointsMaterial({ color: "#fff6d8", size: 2.2, sizeAttenuation: false, fog: false, depthWrite: false }));
    this.stars.layers.set(NOINK); this.stars.renderOrder = -1; this.stars.frustumCulled = false; R.add(this.stars);
    this.hemi = new THREE.HemisphereLight("#cfe6ff", "#6c5c8c", 1.1);
    this.sun = new THREE.DirectionalLight("#fff0d6", 2.6);
    this.sun.castShadow = true; this.sun.shadow.mapSize.set(4096, 4096);
    R.add(this.hemi, this.sun, this.sun.target);
    this.buildParis(); this.buildHotel(); this.buildStation();
  }

  private buildParis() {
    const b = new Batch(), P = this.sets.paris, [px, , pz] = PARIS;
    b.add(quadUp(px - 120, px + 120, pz - 140, pz + 60, 30, 50, 0.0), lam("cobbleHD", () => ({ map: cobbleHD() })));
    // avenue of houses framing the tower
    let i = 0;
    for (const s of [-1, 1]) for (let z = -44; z < 30; i++) {
      const w = 8 + (i * 37 % 4), h = 12 + (i * 53 % 5);
      house(b, px + s * 13, pz + z + w / 2, s < 0 ? Math.PI / 2 : -Math.PI / 2, w, 9, h, i + 3, 0);
      z += w + 0.05;
    }
    // the tower: stacked square frustums of alpha lattice, platforms, spire
    const [tx, , tz] = TOWER;
    const tiers: [number, number, number, number, boolean][] = [[0, 16, 15, 7.5, true], [16, 30, 6.6, 3.8, false], [30, 52, 3.2, 1.0, false], [52, 60, 0.9, 0.35, false]];
    tiers.forEach(([y0, y1, r0, r1, arch], k) => {
      const m = lam("eTower" + k, () => ({ map: latticeTex("eLat" + k + arch, arch), alphaTest: 0.5, side: THREE.DoubleSide, color: "#a8683a" })) as THREE.MeshLambertMaterial;
      this.towerMat.push(m);
      const g = new THREE.CylinderGeometry(r1, r0, y1 - y0, 4, 1, true).rotateY(Math.PI / 4).translate(0, (y0 + y1) / 2, 0);
      const mesh = new THREE.Mesh(g, m); mesh.position.set(tx, 0, tz); mesh.castShadow = true; P.add(mesh);
    });
    const plat = lam("eTowerP", () => ({ color: "#7a4a2a" }));
    b.add(boxGeo(V(tx - 8.6, 15.4, tz - 8.6), V(tx + 8.6, 16.6, tz + 8.6)), plat);
    b.add(boxGeo(V(tx - 4.2, 29.5, tz - 4.2), V(tx + 4.2, 30.4, tz + 4.2)), plat);
    b.add(boxGeo(V(tx - 1.3, 51.6, tz - 1.3), V(tx + 1.3, 52.6, tz + 1.3)), plat);
    b.add(cyl(0.12, 0.04, 5, 8), plat, at(tx, 60, tz));
    for (let k = 0; k < 24; k++) { const a = (k / 24) * Math.PI * 2; b.add(new THREE.SphereGeometry(0.28, 8, 6), GLOWM(), at(tx + 8.7 * Math.cos(a), 16.8, tz + 8.7 * Math.sin(a))); }
    b.add(new THREE.SphereGeometry(0.6, 12, 8), GLOWM(), at(tx, 64.5, tz));
    // café terrace near the lens (foreground), lamps, trees
    const iron = lam("eIron", () => ({ color: "#2d3340" })), red = lam("eAwning", () => ({ color: "#c0353a" })), wood = lam("eWood", () => ({ color: "#8a5532" }));
    for (const [x, z] of [[2.2, 2.6], [-2.4, 2.4], [2.8, 0.4], [-3.0, -0.6], [1.9, -48.5], [-1.6, -47.4]] as const) {
      b.add(cyl(0.38, 0.38, 0.04, 16), wood, at(px + x, 0.72, pz + z)); b.add(cyl(0.04, 0.04, 0.72, 8), iron, at(px + x, 0, pz + z));
      b.add(new THREE.ConeGeometry(1.2, 0.5, 12).translate(0, 2.3, 0), red, at(px + x, 0, pz + z)); b.add(cyl(0.03, 0.03, 2.3, 6), iron, at(px + x, 0, pz + z));
      for (const s of [-1, 1]) b.add(boxGeo(V(px + x + s * 0.55 - 0.18, 0.42, pz + z - 0.18), V(px + x + s * 0.55 + 0.18, 0.46, pz + z + 0.18)), wood);
    }
    for (const s of [-1, 1]) for (let z = -60; z < 20; z += 9) {
      b.add(cyl(0.07, 0.07, 3.6, 8), iron, at(px + s * 6.5, 0, pz + z));
      b.add(new THREE.SphereGeometry(0.22, 10, 8), GLOWM(), at(px + s * 6.5, 3.75, pz + z));
      b.add(cyl(0.18, 0.18, 3.2, 8), wood, at(px + s * 9.2, 0, pz + z + 4)); b.add(new THREE.IcosahedronGeometry(1.8, 1), lam("eLeaf", () => ({ color: "#4f8a4a" })), at(px + s * 9.2, 4.2, pz + z + 4));
    }
    b.build(P);
  }

  private buildHotel() {
    const b = new Batch(), H = this.sets.hotel, [hx, , hz] = HOTEL;
    const wall = lam("eWallM", () => ({ map: wallpaperTex() })), wood = lam("eWoodD", () => ({ color: "#5a3420" })), gold = lam("eGold", () => ({ color: "#e0b64a" }));
    b.add(boxGeo(V(hx - 8, -0.05, hz - 4), V(hx + 8, 0.03, hz + 6)), lam("eFloor", () => ({ map: planksHD() })));
    b.add(quadUp(hx - 4.5, hx + 4.5, hz - 2.5, hz + 2.5, 1, 1, 0.035), lam("eRug", () => ({ color: "#2e3f8a" })));
    b.add(boxGeo(V(hx - 8, 0, hz - 4.3), V(hx - 1.0, 4.8, hz - 4)), wall);
    b.add(boxGeo(V(hx + 3.0, 0, hz - 4.3), V(hx + 8, 4.8, hz - 4)), wall);
    b.add(boxGeo(V(hx - 1.0, 0, hz - 4.3), V(hx + 3.0, 0.9, hz - 4)), wall);
    b.add(boxGeo(V(hx - 1.0, 4.1, hz - 4.3), V(hx + 3.0, 4.8, hz - 4)), wall);
    b.add(quad(V(hx - 1.0, 0.9, hz - 4.6), V(hx + 3.0, 0.9, hz - 4.6), V(hx + 3.0, 4.1, hz - 4.6), V(hx - 1.0, 4.1, hz - 4.6)), new THREE.MeshBasicMaterial({ map: viewTex(), fog: false }));
    for (const x of [-1.0, 0.95, 2.9]) b.add(boxGeo(V(hx + x - 0.06, 0.9, hz - 4.05), V(hx + x + 0.06, 4.1, hz - 3.95)), gold);
    for (const s of [-1, 1]) b.add(quad(V(hx + (s < 0 ? -1.7 : 3.0), 0.2, hz - 3.9), V(hx + (s < 0 ? -1.0 : 3.7), 0.2, hz - 3.9), V(hx + (s < 0 ? -1.0 : 3.7), 4.6, hz - 3.9), V(hx + (s < 0 ? -1.7 : 3.0), 4.6, hz - 3.9)), lam("eCurt", () => ({ color: "#c43a3a" })));
    for (const s of [-1, 1]) b.add(boxGeo(V(hx + s * 8 - 0.3, 0, hz - 4), V(hx + s * 8 + 0.3, 4.8, hz + 6)), wall);
    b.add(boxGeo(V(hx - 8, 0, hz - 3.98), V(hx + 8, 0.9, hz - 3.9)), wood); // wainscot
    // door on the left wall (opens in act H)
    this.door = new THREE.Mesh(new THREE.BoxGeometry(0.08, 2.4, 1.2).translate(0, 1.2, 0.6), wood); this.door.position.set(hx - 7.65, 0.03, hz - 0.8); H.add(this.door);
    b.add(boxGeo(V(hx - 7.72, 0, hz - 0.9), V(hx - 7.68, 2.5, hz + 0.5)), lam("eDark", () => ({ color: "#1d1418" })));
    // long table with cloth, candles, glasses, plates; chairs
    b.add(boxGeo(V(hx - 3, 0.82, hz - 1.6), V(hx + 3, 0.9, hz - 0.4)), lam("eCloth", () => ({ map: tableclothTex() })));
    b.add(boxGeo(V(hx - 3, 0.5, hz - 1.62), V(hx + 3, 0.82, hz - 0.38)), lam("eCloth", () => ({ map: tableclothTex() })));
    for (let k = -2; k <= 2; k++) {
      b.add(cyl(0.05, 0.05, 0.25, 8), gold, at(hx + k * 1.2 + 0.6, 0.9, hz - 1.0)); b.add(cyl(0.02, 0.02, 0.18, 6), lam("eWax", () => ({ color: "#f4efe0" })), at(hx + k * 1.2 + 0.6, 1.15, hz - 1.0));
      b.add(new THREE.SphereGeometry(0.03, 8, 6).scale(1, 1.8, 1), GLOWM(), at(hx + k * 1.2 + 0.6, 1.37, hz - 1.0));
    }
    for (let k = -2; k <= 3; k++) {
      const x = hx + k * 1.05 - 0.5;
      b.add(cyl(0.16, 0.16, 0.015, 16), lam("ePlate", () => ({ color: "#ffffff" })), at(x, 0.9, hz - 1.3));
      b.add(cyl(0.035, 0.05, 0.16, 10), lam("eGlass", () => ({ color: "#bfe3f6" })), at(x + 0.22, 0.9, hz - 1.15));
      b.add(boxGeo(V(x - 0.25, 0, hz - 2.25), V(x + 0.25, 0.48, hz - 1.75)), lam("eChair", () => ({ color: "#7a2a3a" })));
      b.add(boxGeo(V(x - 0.25, 0.48, hz - 2.3), V(x + 0.25, 1.35, hz - 2.2)), lam("eChair", () => ({ color: "#7a2a3a" })));
    }
    // chandelier
    b.add(new THREE.TorusGeometry(1.0, 0.06, 8, 32).rotateX(Math.PI / 2), gold, at(hx, 3.4, hz - 1.0));
    b.add(cyl(0.03, 0.03, 1.4, 6), gold, at(hx, 3.4, hz - 1.0));
    for (let k = 0; k < 8; k++) { const a = (k / 8) * Math.PI * 2; b.add(new THREE.SphereGeometry(0.07, 8, 6), GLOWM(), at(hx + Math.cos(a), 3.55, hz - 1.0 + Math.sin(a))); }
    // writing desk (act C) with lamp, papers, inkwell; armchair; paintings; plants
    b.add(boxGeo(V(hx - 5.4, 0.72, hz - 0.3), V(hx - 3.8, 0.78, hz + 0.6)), wood);
    for (const [x, z] of [[-5.35, -0.25], [-3.9, -0.25], [-5.35, 0.5], [-3.9, 0.5]]) b.add(boxGeo(V(hx + x, 0, hz + z), V(hx + x + 0.06, 0.72, hz + z + 0.06)), wood);
    b.add(cyl(0.08, 0.04, 0.45, 10), gold, at(hx - 5.1, 0.78, hz - 0.15)); b.add(new THREE.ConeGeometry(0.2, 0.2, 14, 1, true).translate(0, 1.32, 0), lam("eShade", () => ({ color: "#3f7a5a", side: THREE.DoubleSide })), at(hx - 5.1, 0, hz - 0.15));
    b.add(new THREE.SphereGeometry(0.06, 8, 6), GLOWM(), at(hx - 5.1, 1.24, hz - 0.15));
    b.add(cyl(0.05, 0.05, 0.08, 10), lam("eInk", () => ({ color: "#1d1a22" })), at(hx - 4.0, 0.78, hz + 0.1));
    for (const x of [-6.2, 5.4]) { b.add(boxGeo(V(hx + x - 0.7, 1.6, hz - 3.98), V(hx + x + 0.7, 3.2, hz - 3.9)), gold); b.add(boxGeo(V(hx + x - 0.58, 1.72, hz - 3.9), V(hx + x + 0.58, 3.08, hz - 3.86)), lam("ePaint" + x, () => ({ color: x < 0 ? "#3f5a8a" : "#6a8a4a" }))); }
    for (const x of [-7.2, 6.9, 4.6]) { b.add(cyl(0.25, 0.2, 0.5, 12), lam("ePot", () => ({ color: "#c9955a" })), at(hx + x, 0, hz - 3.4)); b.add(new THREE.IcosahedronGeometry(0.55, 1), lam("eLeaf", () => ({ color: "#4f8a4a" })), at(hx + x, 0.95, hz - 3.4)); }
    b.build(H);
  }

  private buildStation() {
    const b = new Batch(), S = this.sets.station, [sx, , sz] = STATION;
    b.add(boxGeo(V(sx - 40, -0.6, sz - 1.2), V(sx + 40, 0.0, sz + 6)), lam("ePlatform", () => ({ map: stoneHD("ePlatHD", ["#c9c2b4", "#beb6a6", "#d3ccbe", "#b4ac9c"], "#8a8274") })));
    b.add(boxGeo(V(sx - 40, -0.7, sz - 1.25), V(sx + 40, 0.02, sz - 1.0)), lam("eEdge", () => ({ color: "#e0b64a" })));
    b.add(quadUp(sx - 60, sx + 60, sz - 8, sz - 1.2, 30, 3, -0.6), lam("eBallast", () => ({ color: "#5a5048" })));
    for (const z of [-2.0, -3.0]) b.add(boxGeo(V(sx - 60, -0.6, sz + z - 0.05), V(sx + 60, -0.5, sz + z + 0.05)), lam("eRail", () => ({ color: "#9aa0aa" })));
    // roof on iron columns, lamps, bench, luggage, clock, back wall
    const iron = lam("eIron", () => ({ color: "#2d3340" }));
    for (let x = -24; x <= 24; x += 6) { b.add(cyl(0.1, 0.1, 5, 8), iron, at(sx + x, 0, sz + 2.6)); b.add(boxGeo(V(sx + x - 0.25, 3.6, sz + 2.35), V(sx + x + 0.25, 3.7, sz + 2.85)), iron); b.add(new THREE.SphereGeometry(0.2, 10, 8), GLOWM(), at(sx + x, 3.45, sz + 2.6)); }
    b.add(boxGeo(V(sx - 40, 5, sz - 4), V(sx + 40, 5.2, sz + 6)), lam("eRoof", () => ({ color: "#3a4256" })));
    b.add(boxGeo(V(sx - 40, 0, sz + 5.6), V(sx + 40, 5, sz + 6)), lam("eStWall", () => ({ map: stoneHD("eStWallHD", ["#b98f6a", "#ad8460", "#c29a74", "#a37a58"], "#7a5a42") })));
    b.add(boxGeo(V(sx - 2.2, 0.42, sz + 3.6), V(sx - 0.4, 0.5, sz + 4.1)), lam("eWood", () => ({ color: "#8a5532" })));
    for (const [x, z, w, h, c] of [[-0.6, 0.5, 0.6, 0.4, "#8a3a2a"], [-0.2, 0.7, 0.45, 0.3, "#3a5a8a"], [4.2, 0.4, 0.7, 0.45, "#6b4a2a"]] as const) b.add(boxGeo(V(sx + x, 0, sz + z), V(sx + x + w, h, sz + z + 0.35)), lam("eBag" + c, () => ({ color: c })));
    b.build(S);
    // the train (moves in act F): carriages with lit windows, a locomotive at the right
    const tb = new Batch();
    for (let k = 0; k < 4; k++) {
      const x0 = -18 + k * 9.6;
      tb.add(boxGeo(V(x0, -0.3, -3.8), V(x0 + 9.2, 3.0, -1.4)), lam("eCar", () => ({ map: carTex() })));
      tb.add(new THREE.CylinderGeometry(1.25, 1.25, 9.2, 16, 1, false, 0, Math.PI).rotateZ(Math.PI / 2).rotateX(Math.PI / 2).translate(x0 + 4.6, 3.0, -2.6), lam("eCarRoof", () => ({ color: "#2a2f3a" })));
    }
    tb.add(cyl(1.3, 1.3, 7, 20).rotateZ(-Math.PI / 2), lam("eLoco", () => ({ color: "#22252e" })), at(20.6, 1.4, -2.6));
    tb.add(cyl(0.35, 0.45, 1.5, 12), lam("eLoco", () => ({ color: "#22252e" })), at(25.5, 2.4, -2.6));
    tb.add(boxGeo(V(18.2, -0.3, -3.9), V(21, 3.4, -1.3)), lam("eLocoCab", () => ({ color: "#7a1a2a" })));
    tb.build(this.train); this.train.position.set(sx, 0, sz); S.add(this.train);
  }

  private shotSun(id: number, s: Act, L: LightPreset) {
    let v = this.sunCache.get(id);
    if (v) return v;
    let fx = 0, fz = 0;
    for (let f = s.a; f < s.b; f += 3) { const c = camAt(id, f), x = c.look[0] - c.pos[0], z = c.look[2] - c.pos[2], n = Math.hypot(x, z) || 1; fx += x / n; fz += z / n; }
    const n = Math.hypot(fx, fz) || 1; fx /= n; fz /= n;
    const indoor = s.set !== "paris";
    const az = THREE.MathUtils.degToRad(indoor ? 150 : s.light === "golden" ? 200 : L.az), el = THREE.MathUtils.degToRad(indoor ? 55 : s.light === "golden" ? 22 : L.el);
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
    // tower: rusty brown by day, lit gold at night
    for (const m of this.towerMat) { untone(s.light === "night" ? "#ffb04a" : "#9a5a32", m.color); m.emissive.set(s.light === "night" ? "#7a3a10" : "#000000"); }
    // train pulls out in act F; police open the door in act H
    const tu = Math.max(0, t - T.train);
    this.train.position.x = STATION[0] + (id === 6 ? 0.9 * tu * tu : 0);
    this.door.rotation.y = id === 8 ? -1.6 * Math.min(1, Math.max(0, (t - T.police + 0.3) / 0.25)) : 0;
    // ---- light rig ----
    const sunDir = this.shotSun(id, s, L);
    this.hemi.color.set(L.sky); this.hemi.groundColor.set(L.ground); this.hemi.intensity = L.hemiI * (s.set === "hotel" ? 1.6 : s.set === "station" ? 1.3 : 1);
    this.sun.color.set(s.set === "hotel" ? "#ffcf8a" : L.sunCol); this.sun.intensity = L.sunI * (s.set === "hotel" ? 0.8 : 1);
    let Rr = THREE.MathUtils.clamp(dist * 1.15 + 7, 10, 95);
    if (s.set === "paris" && s.light === "golden") Rr = 80;
    this.sun.position.copy(focus).addScaledVector(sunDir, 220); this.sun.target.position.copy(focus);
    const sc = this.sun.shadow.camera;
    sc.left = -Rr; sc.right = Rr; sc.top = Rr; sc.bottom = -Rr; sc.near = 20; sc.far = 480; sc.updateProjectionMatrix();
    this.sun.shadow.bias = L.bias; this.sun.shadow.normalBias = L.normalBias * (Rr / 12);
    const warm = s.set === "hotel";
    TONE.uLitCol.value.set(...(warm ? [1.25, 0.98, 0.78] as [number, number, number] : L.lit)); TONE.uShadeCol.value.set(...(warm ? [0.32, 0.16, 0.3] as [number, number, number] : L.shade)); TONE.uShadeLift.value.set(...L.lift);
    TONE.uLambert.value = L.lambert; TONE.uSideK.value = L.sideK; TONE.uTerm.value = L.term; TONE.uBounce.value.set(...K.bounce); TONE.uSat.value = K.sat;
    CHAR.uCharTint.value.set(...(warm ? [1.08, 0.97, 0.88] as [number, number, number] : L.charTint)); CHAR.uCharShade.value = L.charShade; CHAR.uGrad.value = L.charGrad;
    CHAR.uBodyGrad.value = L.bodyGrad; CHAR.uSideTint.value.set(...L.sideTint);
    const su = this.skyMat.uniforms;
    K.sky.c.forEach((h, i) => untone(h, su["c" + i].value));
    const e = K.sky.e.map((deg) => THREE.MathUtils.degToRad(deg));
    su.e.value.set(e[1], e[2], e[3], e[4]); su.lo.value = 0;
    this.sky.position.copy(cam.position); this.stars.position.copy(cam.position);
    this.stars.visible = s.light === "night" && s.set === "paris";
    const sf = SET_FOG[s.set];
    untone(s.light === "golden" ? "#e8b07a" : sf[0], this.fog.color); this.fog.near = sf[1]; this.fog.far = s.light === "golden" ? 400 : sf[2];
    scene.fog = this.fog; scene.background = null;
    // ---- cast + effects ----
    const right = V(0, 0, 0).setFromMatrixColumn(cam.matrixWorld, 0);
    const st = stage(id, t, { pos: cam.position, right, sun: sunDir, trainX: this.train.position.x - STATION[0] });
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
