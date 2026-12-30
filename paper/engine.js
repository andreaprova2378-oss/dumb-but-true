// Paper engine: the channel's own look. A pop-up paper diorama (three.js, soft light, cut-paper edges) with cut-out
// puppets (coloured skin, white sticker border), one-word captions and torn-paper transitions between acts.
import { alive, record, idOf } from "./live.js";
import * as THREE from "three";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
export { THREE };
export const FPS = 30, W = 1080, H = 1920;
export const V = (x, y, z) => new THREE.Vector3(x, y, z);
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (x) => { x = clamp(x); return x * x * (3 - 2 * x); };
export const ramp = (t, a, b) => smooth((t - a) / (b - a));
export const back = (x) => { x = clamp(x); const c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2; }; // overshoot pop
export const hh = (i, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
export const mixc = (a, b, t) => "#" + new THREE.Color(a).convertLinearToSRGB().lerp(new THREE.Color(b).convertLinearToSRGB(), t).convertSRGBToLinear().getHexString();
/** clean look (no paper: no grain, no edges, no white sticker border, whip transitions): a video imports ../clean.js before the engine */
const CLEAN = !!globalThis.CLEAN;
export let LINE = CLEAN ? "#1c1220" : "#40263a";

// ---------------- canvas textures ----------------
const texs = new Map(), inFrame = new Set(); // inFrame: puppets drawn in this frame
export const tex = (key, w, h, draw, repeat) => {
  let t = texs.get(key);
  if (!t) {
    const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h);
    t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
    if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; }
    if (key[0] === "P") t.onUpdate = () => { c.width = c.height = 0; }; // it is on the graphics card now: free the canvas (400 people = 1 GB)
    texs.set(key, t);
  } else if (key[0] === "P") { texs.delete(key); texs.set(key, t); } // keep recently used puppets last
  if (key[0] === "P") inFrame.add(key);
  return t;
};
/** puppet drawings are new almost every frame: drop the oldest ones, or a long render runs out of memory; a crowd that stands still is kept, so it is drawn once and not at every frame */
const evict = () => { const keep = inFrame.size + 26; inFrame.clear(); const ks = [...texs.keys()].filter((k) => k[0] === "P"); for (const k of ks.slice(0, Math.max(0, ks.length - keep))) { const t = texs.get(k); t.dispose(); t.image.width = t.image.height = 0; texs.delete(k); } };
/** gouache-like mottling: soft strokes around a base colour */
export const gouache = (g, w, h, base, n = 260, amt = 0.1, seed = 1, long = 1) => {
  if (CLEAN) amt *= 0.3;
  g.fillStyle = base; g.fillRect(0, 0, w, h);
  for (let i = 0; i < n; i++) {
    const x = hh(i, seed) * w, y = hh(i, seed + 1) * h, r = (0.03 + 0.09 * hh(i, seed + 2)) * w, l = hh(i, seed + 3) > 0.5;
    g.fillStyle = l ? `rgba(255,244,220,${amt * hh(i, seed + 4)})` : `rgba(50,24,70,${amt * hh(i, seed + 4)})`;
    for (const ox of [0, -w, w]) for (const oy of [0, -h, h]) { g.beginPath(); g.ellipse(x + ox, y + oy, r * long, r * 0.45, 0.2 * (hh(i, 9) - 0.5), 0, 7); g.fill(); }
  }
};
const grainTex = () => tex("grain", 512, 512, (g) => {
  const d = g.createImageData(512, 512);
  for (let i = 0; i < 512 * 512; i++) { const x = i % 512, y = i >> 9; let v = 128 + (hh(i, 3) - 0.5) * 46 + 9 * Math.sin(y * 0.9 + 3 * Math.sin(x * 0.02)) * hh(y, 5); d.data.set([v, v, v, 255], i * 4); }
  g.putImageData(d, 0, 0);
  g.strokeStyle = "rgba(255,255,255,.35)"; for (let k = 0; k < 260; k++) { g.lineWidth = 1; g.beginPath(); const x = hh(k, 1) * 512, y = hh(k, 2) * 512; g.moveTo(x, y); g.quadraticCurveTo(x + 8, y + 5 * hh(k, 4), x + 16 * hh(k, 5), y + 9); g.stroke(); }
}, true);

// ---------------- paper material ----------------
const U = { uGrain: { value: null }, uGrainAmt: { value: CLEAN ? 0 : 0.16 }, uEdge: { value: CLEAN ? 0 : 1 } };
export const paper = (opt = {}) => {
  U.uGrain.value ??= grainTex();
  const m = new THREE.MeshLambertMaterial({ vertexColors: true, ...opt, side: opt.side ?? THREE.FrontSide });
  m.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, U);
    sh.vertexShader = sh.vertexShader.replace("#include <common>", "#include <common>\nattribute vec4 fdim; varying vec4 vF; varying vec3 vWP; varying vec3 vWN;")
      .replace("#include <project_vertex>", `#include <project_vertex>
        vF = fdim; vec4 wp = vec4(transformed,1.0); vec3 wn = normal;
        #ifdef USE_INSTANCING
        wp = instanceMatrix * wp; wn = mat3(instanceMatrix) * wn;
        #endif
        vWP = (modelMatrix * wp).xyz; vWN = normalize(mat3(modelMatrix) * wn);`);
    sh.fragmentShader = sh.fragmentShader.replace("#include <common>", "#include <common>\nvarying vec4 vF; varying vec3 vWP; varying vec3 vWN; uniform sampler2D uGrain; uniform float uGrainAmt, uEdge;")
      .replace("#include <color_fragment>", `#include <color_fragment>
        vec3 an = abs(vWN); vec2 guv = an.y > .6 ? vWP.xz : an.x > an.z ? vWP.zy : vWP.xy;
        float dist = length(vWP - cameraPosition);
        float gs = dist < 6. ? 1.6 : dist < 25. ? .5 : .12;
        diffuseColor.rgb *= 1.0 + (texture2D(uGrain, guv * gs).r - .5) * uGrainAmt * 2.;
        if (uEdge < .5) { float fr = 1. - abs(dot(normalize(cameraPosition - vWP), vWN)); diffuseColor.rgb = diffuseColor.rgb * (.86 + .2 * vWN.y) + vec3(.16, .13, .1) * fr * fr * fr; diffuseColor.rgb = pow(diffuseColor.rgb, vec3(1.08)); if (vF.z > 0.) { vec2 q = min(vF.xy, vF.zw - vF.xy); float e = min(q.x, q.y), px = max(fwidth(vF.x), fwidth(vF.y)), lw = clamp(px * 1.7, .012, .07); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.012, .006, .014), (1. - smoothstep(lw * .55, lw, e)) * .8 * smoothstep(70., 22., dist)); } }
        if (vF.z > 0. && uEdge > .5) {                                   // cut-paper edge: thin dark outline, pale worn rim inside it
          vec2 q = min(vF.xy, vF.zw - vF.xy); float e = min(q.x, q.y), px = max(fwidth(vF.x), fwidth(vF.y));
          float lw = max(.012, px * 1.1), rim = max(.05, px * 3.2);
          diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb * 1.22 + .05, (1. - smoothstep(rim * .5, rim, e)) * .75);
          diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb * vec3(.34,.24,.36), (1. - smoothstep(lw * .5, lw, e)) * .85 * smoothstep(160., 40., dist));
        }`);
  };
  m.customProgramCacheKey = () => "paper1";
  return m;
};
const setCol = (g, c) => { const k = new THREE.Color(c), n = g.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) a.set([k.r, k.g, k.b], i * 3); g.setAttribute("color", new THREE.BufferAttribute(a, 3)); return g; };
/** make any geometry usable by paper(): vertex colour + (optional) edge coordinates */
export const prep = (g, col = "#ffffff") => {
  if (!g.attributes.fdim) g.setAttribute("fdim", new THREE.BufferAttribute(new Float32Array(g.attributes.position.count * 4), 4));
  return setCol(g.index ? g.toNonIndexed() : g, col);
};
/** box standing on y0 with paper edges; tile = metres per texture repeat (0 = stretch once) */
export const box = (w, h, d, col, x = 0, y = 0, z = 0, ry = 0, tile = 0, rz = 0) => {
  const g = new THREE.BoxGeometry(w, h, d), uv = g.attributes.uv, f = new Float32Array(24 * 4), dims = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]];
  for (let i = 0; i < 24; i++) { const [a, b] = dims[i >> 2], u = uv.getX(i), v = uv.getY(i); f.set([u * a, v * b, a, b], i * 4); if (tile) uv.setXY(i, (u * a) / tile, (v * b) / tile); }
  g.setAttribute("fdim", new THREE.BufferAttribute(f, 4));
  g.translate(0, h / 2, 0); if (rz) g.rotateZ(rz); if (ry) g.rotateY(ry); g.translate(x, y, z);
  return prep(g, col);
};
/** flat polygon list [[a,b,c,d]...] as quads with edges (roofs, ramps) */
export const quad = (a, b, c, d, col, tile = 0) => {
  const g = new THREE.BufferGeometry(), w = a.distanceTo(b), h = b.distanceTo(c), P = [a, b, c, a, c, d], Q = [[0, 0], [1, 0], [1, 1], [0, 0], [1, 1], [0, 1]];
  g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(P.flatMap((p) => [p.x, p.y, p.z])), 3));
  g.setAttribute("uv", new THREE.BufferAttribute(new Float32Array(Q.flatMap(([u, v]) => tile ? [(u * w) / tile, (v * h) / tile] : [u, v])), 2));
  g.setAttribute("fdim", new THREE.BufferAttribute(new Float32Array(Q.flatMap(([u, v]) => [u * w, v * h, w, h])), 4));
  g.computeVertexNormals(); return setCol(g, col);
};
export const merged = (list, mat, shadow = true) => { const m = new THREE.Mesh(mergeGeometries(list), mat); m.castShadow = m.receiveShadow = shadow; return m; };
/** extruded cardboard sheet from an outline in x/z, thickness h upwards from y0 */
export const sheet = (pts, h, col, y0 = 0) => {
  const s = new THREE.Shape(pts.map(([x, z]) => new THREE.Vector2(x, -z)));
  const g = new THREE.ExtrudeGeometry(s, { depth: h, bevelEnabled: false }); g.rotateX(-Math.PI / 2); g.translate(0, y0, 0);
  return prep(g, col);
};

// ---------------- cards (cut-out drawings) ----------------
/** white sticker border + paper shading around whatever draw() paints */
export const sticker = (key, w, h, draw, border = 13, s = 1) => (CLEAN && (border = 0), tex)(`${key}@${s}`, w * s, h * s, (g) => {
  const a = document.createElement("canvas"); a.width = w * s; a.height = h * s; const q = a.getContext("2d"); q.scale(s, s); q.lineJoin = q.lineCap = "round"; draw(q, w, h);
  q.setTransform(1, 0, 0, 1, 0, 0); q.globalCompositeOperation = "source-atop";
  const gr = q.createLinearGradient(0, 0, w * s, h * s * 0.35); gr.addColorStop(0, "rgba(255,240,205,.14)"); gr.addColorStop(0.45, "rgba(255,255,255,0)"); gr.addColorStop(1, "rgba(60,20,80,.2)"); q.fillStyle = gr; q.fillRect(0, 0, w * s, h * s);
  if (border) {
    const b = document.createElement("canvas"); b.width = w * s; b.height = h * s; const e = b.getContext("2d");
    for (let k = 0; k < 28; k++) e.drawImage(a, Math.cos((k / 28) * 6.2832) * border * s, Math.sin((k / 28) * 6.2832) * border * s);
    e.globalCompositeOperation = "source-in"; e.fillStyle = "#fff8ea"; e.fillRect(0, 0, w * s, h * s);
    g.drawImage(b, 0, 0);
  }
  g.drawImage(a, 0, 0);
});
const cardGeo = new THREE.PlaneGeometry(1, 1); cardGeo.translate(0, 0.5, 0);
const midGeo = new THREE.PlaneGeometry(1, 1);
/** drawings keep their own flat colours but fall into the shadow of the scene (roof, tree, big object); u.sun = towards the sun, u.shade = colour of the shadow */
const cardMat = (u) => { const m = new THREE.MeshLambertMaterial({ transparent: true, alphaTest: 0.35, side: THREE.DoubleSide }), k = (m.userData.k = { value: 1 }); m.onBeforeCompile = (s) => {
  Object.assign(s.uniforms, { uSun: u.sun, uShade: u.shade, uK: k });
  s.vertexShader = "uniform vec3 uSun;\n" + s.vertexShader.replace("#include <shadowmap_vertex>", "#include <shadowmap_vertex>\n#if NUM_DIR_LIGHT_SHADOWS > 0\nvDirectionalShadowCoord[0] = directionalShadowMatrix[0] * vec4(worldPosition.xyz + uSun * 0.7, 1.);\n#endif"); // sampled 0.7 m towards the sun: never its own shadow
  s.fragmentShader = "uniform vec3 uShade; uniform float uK;\n" + s.fragmentShader.replace("#include <shadowmap_pars_fragment>", "#include <shadowmap_pars_fragment>\n#include <shadowmask_pars_fragment>").replace(/vec3 outgoingLight = [^;]+;/, "vec3 outgoingLight = diffuseColor.rgb * mix(vec3(1.), mix(uShade, vec3(1.), getShadowMask()), uK);");
}; return m; };
/** per-frame pool of cards: S.card(texture, pos, w, h, opts) */
export class Stage {
  constructor(scene) { this.scene = scene; this.pool = []; this.n = 0; this.tint = new THREE.Color("#ffffff"); this.lit = { sun: { value: new THREE.Vector3(0, 1, 0) }, shade: { value: new THREE.Color("#8f86b8") } }; }
  begin() { this.n = 0; this.bn = {}; }
  card(t, [x, y, z], w, h, o = {}) {
    let m = this.pool[this.n];
    if (!m) { m = new THREE.Mesh(cardGeo, cardMat(this.lit)); m.receiveShadow = true; m.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, alphaTest: 0.5, side: THREE.DoubleSide }); this.pool.push(m); this.scene.add(m); }
    this.n++;
    m.receiveShadow = !(o.who && this.clean); m.visible = true; m.geometry = o.mid ? midGeo : cardGeo; m.material.map = t; m.customDepthMaterial.map = t; m.material.alphaTest = o.soft ? 0.004 : 0.35; m.material.depthWrite = !o.soft;
    m.material.userData.k.value = o.lit || o.soft || o.mid ? 0 : 1; m.material.opacity = o.opacity ?? 1; m.material.fog = o.fog ?? true; m.castShadow = !o.soft && o.shadow !== false; m.renderOrder = o.order ?? (o.soft ? 5 : 0);
    m.material.color.copy(o.lit ? new THREE.Color("#ffffff") : this.tint); if (o.color) m.material.color.multiply(new THREE.Color(o.color));
    m.position.set(x, y, z); m.scale.set(o.flip ? -w : w, h, 1); m.rotation.set(0, 0, 0);
    if (o.flat) { m.rotation.set(-Math.PI / 2, 0, o.rot ?? 0); }
    else if (o.yaw !== undefined) { m.rotation.order = "YXZ"; m.rotation.set(o.pitch ?? 0, o.yaw, o.rot ?? 0); }
    else { m.rotation.order = "YXZ"; m.rotation.set(o.full ? Math.asin(clamp((y - this.cam.position.y) / this.cam.position.distanceTo(m.position), -1, 1)) : 0, Math.atan2(this.cam.position.x - x, this.cam.position.z - z), o.rot ?? 0); }
    m.updateMatrixWorld(); m.material.needsUpdate = m.userData.t === undefined; m.userData.t = 1;
    return m;
  }
  /** soft contact shadow on the ground */
  blob(x, y, z, r, a = 0.4) { this.card(tex("blob", 128, 128, (g) => { const q = g.createRadialGradient(64, 64, 4, 64, 64, 62); q.addColorStop(0, "rgba(40,16,60,.9)"); q.addColorStop(1, "rgba(40,16,60,0)"); g.fillStyle = q; g.fillRect(0, 0, 128, 128); }), [x, y + 0.03, z], r * 2, r * 1.3, { flat: true, mid: true, soft: true, opacity: a, lit: true, order: 1 }); }
  end() { for (const k in this.beasts) this.beasts[k].forEach((g, i) => { g.visible = i < (this.bn[k] ?? 0); }); for (let i = this.n; i < this.pool.length; i++) this.pool[i].visible = false; }
}

// ---------------- puppets ----------------
const rr = (g, x, y, w, h, r) => { g.beginPath(); g.roundRect(x, y, w, h, r); };
const ell = (g, x, y, a, b, rot = 0, s = 0, e = 7) => { g.beginPath(); g.ellipse(x, y, a, b, rot, s, e); };
/** fill with a hard shadow down-right: together with the stroke the line is thin top-left and thick bottom-right, like a brush */
export const fillInk = (g, fill, k) => { g.fillStyle = fill; if (CLEAN && k) { const m = g.getTransform(); g.shadowColor = LINE; g.shadowOffsetX = k * Math.hypot(m.a, m.b); g.shadowOffsetY = k * 1.35 * Math.hypot(m.a, m.b); } g.fill(); g.shadowColor = "transparent"; g.shadowOffsetX = g.shadowOffsetY = 0; };
const ink = (g, fill, lw = 9) => { if (fill) fillInk(g, fill, lw >= 7 ? lw * 1.05 : 0); if (lw) { g.strokeStyle = LINE; g.lineWidth = lw; g.stroke(); } };
let STICK = false, HAND = false, UP = 1; // UP = size of head and body above the hips: 0.86 gives legs 35% of the height (it was 26%, Rick about 40%)
const upY = (y) => 122 + (y - 122) * UP;
/** "puppet" (our paper people) or "stick" (stickman: round white head, line limbs). Call once at the top of a video. */
/** long: longer legs, people who stand still stand still (live.js). Films before "roof" were posed on the short legs: do not add it there */
/** setCast("stick", 2, true) = "pure" people (30/12, study 24): really round head, one even plum line, thin limbs, ball hands, plain line feet */
let PURE = false;
export const setCast = (style, long, pure = false) => { PURE = globalThis.PURE = pure; STICK = style === "stick"; UP = long === 2 ? 0.79 : long ? 0.86 : 1; HAND = long === 2; if (HAND) LINE = pure ? "#2a1626" : "#000000"; globalThis.CALM = !!long; };
/** o = who (skin, top, topCol, pants, hair, hairCol, glasses, moustache, old, scarf...), p = pose. 700 x 1000 units, soles at y 965. */
const btn = (g, x, y, c = "#ffe9b0", r = 9) => { ell(g, x, y, r, r); ink(g, c, 5); }, seam = (g, pts, w = 6, c = "rgba(30,10,40,.55)") => { g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.strokeStyle = c; g.lineWidth = w; g.stroke(); };
const collar = (g, c) => { for (const s of [-1, 1]) { g.beginPath(); g.moveTo(350, 482); g.lineTo(350 + s * 66, 430); g.lineTo(350 + s * 84, 474); g.lineTo(350 + s * 34, 520); g.closePath(); ink(g, c, 7); } };
/** head drawn by hand (setCast("stick", 2)): slightly crooked, line thick on one side and thin on the other; who = same head in every frame */
/** who.head: jaw pear long egg wide (default round). Only the lower half changes, so every hat still fits */
const HEAD = { long: (k) => [0.96, 1 + 0.24 * k], pear: (k) => [1 + 0.20 * k, 1 + 0.05 * k], egg: (k) => [1 - 0.15 * k, 1 + 0.17 * k], wide: (k) => [1.10, 0.95 + 0.02 * k], jaw: (k, c, s) => { const q = lerp(1, 1 / (c ** 4 + s ** 4) ** 0.25, 0.8 * Math.min(1, k * 2)); return [q, q * (1 + 0.04 * k)]; } };
const handHead = (g, id, skin, shape) => {
  if (PURE) { ell(g, 350, 289, 176, 170); g.fillStyle = LINE; g.fill(); ell(g, 350, 289, 163, 157); ink(g, skin, 0); return; }
  let h = 7; for (const c of String(id)) h = (h * 31 + c.charCodeAt(0)) % 997; const a = h % 7, b = h % 5, th = 0.75 + 0.35 * Math.sin(h); // thick side: low right, a little different for each
  const loop = (cut) => { g.beginPath(); for (let k = 0; k <= 72; k++) { const t = k * Math.PI / 36, R = 178 * (1 + 0.028 * Math.sin(2 * t + a) + 0.018 * Math.sin(3 * t + b)) - (cut ? 7 + 17 * (0.5 + 0.5 * Math.cos(t - th)) ** 1.5 : 0); const [kx, ky] = HEAD[shape]?.(Math.max(0, Math.sin(t)), Math.cos(t), Math.sin(t)) ?? [1, 1]; g.lineTo(350 + R * kx * Math.cos(t), 289 + R * ky * 0.985 * Math.sin(t)); } g.closePath(); };
  loop(0); g.fillStyle = LINE; g.fill(); loop(1); ink(g, skin, 0); };
const hashId = (id) => { let h = 7; for (const c of String(id)) h = (h * 31 + c.charCodeAt(0)) % 997; return h; };
const line = (g, pts, w = 9, c = LINE) => { g.beginPath(); g.moveTo(...pts[0]); for (let i = 1; i < pts.length; i++) pts[i].length === 4 ? g.quadraticCurveTo(...pts[i]) : g.lineTo(...pts[i]); g.strokeStyle = c; g.lineWidth = w; g.lineCap = g.lineJoin = "round"; g.stroke(); };
/** face of setCast("stick", 2): never symmetric (one brow higher, crooked mouth off centre), pupils slide under a lid that stays still.
 *  eyes open half angry wide happy closed squeeze | mouth flat smile smirk frown press half teeth o open laugh grit | who.bags = tired, who.brows = thickness */
const handFace = (g, o, skin, eyes, brow, mouth, look, lookY) => {
  if (PURE) { const k = clamp(look, -1.2, 1.2), j = clamp(lookY, -1.2, 1.2); g.translate(350 + k * 46, 300 + j * 20); g.scale(1.13 - 0.17 * Math.abs(k), 1.13 - 0.07 * Math.abs(j)); g.translate(-350, -300); g.fillStyle = "rgba(255,130,120,.34)"; for (const q of [-1, 1]) { ell(g, 350 + q * 104, 356, 25, 15); g.fill(); } look *= 0.45; lookY *= 0.45; }
  const h = hashId(o.id), sd = h % 2 ? 1 : -1, ex = 48 + h % 5, ey = 298, px = look * 20, py = lookY * 11, fat = o.brows ?? 0.85 + (h % 6) * 0.1, calm = Math.max(0, 1 - Math.abs(brow) * 1.6);
  for (const s of [-1, 1]) { const x = 350 + s * ex;
    if (eyes === "happy") line(g, [[x - 25, ey + 8], [x, ey - 30, x + 25, ey + 8]], 11);
    else if (eyes === "closed") line(g, [[x - 25, ey], [x, ey + 16, x + 25, ey - 1]], 10);
    else if (eyes === "squeeze") line(g, [[x + s * 24, ey - 18], [x - s * 16, ey], [x + s * 24, ey + 18]], 11);
    else if (eyes === "wide") { ell(g, x, ey, 40 + s * sd * 3, 42 + s * sd * 3); g.fillStyle = "#fff"; g.fill(); g.strokeStyle = LINE; g.lineWidth = 8; g.stroke(); ell(g, x + px * 1.1, ey + py * 1.3, 12, 13); g.fillStyle = LINE; g.fill(); }
    else { const lid = eyes === "half" || eyes === "angry", a = eyes === "angry" ? s * -0.30 : s * sd * 0.05 + 0.02;
      g.save(); if (lid) { g.translate(x, ey - 5); g.rotate(a); g.beginPath(); g.rect(-60, 0, 120, 60); g.clip(); g.rotate(-a); g.translate(-x, 5 - ey); } ell(g, x + px, ey + py, 18, lid ? 25 : 27); g.fillStyle = LINE; g.fill(); g.restore();
      if (lid) { g.save(); g.translate(x, ey - 5); g.rotate(a); line(g, [[-32, 1], [0, -4, 33, 0]], 8); g.restore(); } }
    if (o.bags) line(g, [[x - 18, ey + 34], [x, ey + 42, x + 18, ey + 33]], 4, "rgba(60,30,80,.55)");
    const up = s === sd ? 1 : 0; g.save(); g.translate(x + s * 4 + px * 0.25, ey - (eyes === "wide" ? 74 : 50) - up * calm * 15 - Math.max(0, -brow) * 10); g.rotate(s * -brow * 0.42 + calm * (up ? s * 0.13 : s * -0.10)); g.scale(s, 1);
    g.beginPath(); g.moveTo(-31, 1); g.quadraticCurveTo(-4, -15 * fat, 33, -1); g.quadraticCurveTo(2, 1, -27, 11 * fat); g.closePath(); g.fillStyle = LINE; g.fill(); g.lineWidth = 4; g.lineJoin = "round"; g.strokeStyle = LINE; g.stroke(); g.restore(); }
  if (o.eyep) { line(g, [[186, 214], [350 + ex, ey - 24]], 11); line(g, [[350 + ex, ey - 24], [516, 330]], 11); g.beginPath(); g.moveTo(350 + ex - 46, ey - 36); g.lineTo(350 + ex + 46, ey - 30); g.quadraticCurveTo(350 + ex + 44, ey + 44, 350 + ex, ey + 46); g.quadraticCurveTo(350 + ex - 44, ey + 40, 350 + ex - 46, ey - 36); g.closePath(); g.fillStyle = LINE; g.fill(); }
  if (o.glasses) { g.strokeStyle = o.glasses; for (const s of [-1, 1]) { rr(g, 350 + s * (ex + 3) - 44, ey - 38, 88, 76, 30); if (o.shades) { g.fillStyle = "#14101c"; g.fill(); } g.lineWidth = 9; g.stroke(); } line(g, [[342, ey - 6], [350, ey - 12, 358, ey - 6]], 8, o.glasses); }
  g.save(); g.translate(350 + sd * 9 + look * 10, o.sbeard ? 432 : o.moustache ? 416 : 392); g.rotate(sd * -0.08); g.scale(sd, 1); g.lineCap = g.lineJoin = "round";
  const hole = (rx, ry, teeth, tongue) => { const lips = () => { g.beginPath(); g.moveTo(-rx, -8); g.quadraticCurveTo(0, -14, rx, -12); g.bezierCurveTo(rx * 1.05, ry * 1.3, -rx * 0.8, ry * 1.4, -rx, -8); g.closePath(); }; lips(); g.fillStyle = "#4a1024"; g.fill(); g.save(); g.clip(); if (tongue) { ell(g, rx * 0.1, ry * 1.05, rx * 0.6, ry * 0.5); g.fillStyle = "#e8606e"; g.fill(); } if (teeth) { g.fillStyle = "#fffdf5"; g.fillRect(-rx, -20, rx * 2, 9 + ry * 0.28); } g.restore(); lips(); g.strokeStyle = LINE; g.lineWidth = 8; g.stroke(); };
  if (mouth === "flat") { g.beginPath(); g.moveTo(-19, 2); g.quadraticCurveTo(0, -5, 22, -4); g.quadraticCurveTo(4, 6, -19, 5); g.closePath(); g.fillStyle = LINE; g.fill(); g.strokeStyle = LINE; g.lineWidth = 4; g.stroke(); }
  if (mouth === "smile") line(g, [[-24, -5], [0, 20, 29, -9]], 9);
  if (mouth === "smirk") { line(g, [[-20, 5], [12, 10, 32, -12]], 9); line(g, [[30, -19], [40, -14, 38, -4]], 5); }
  if (mouth === "frown") line(g, [[-25, 11], [-2, -14, 27, 8]], 9);
  if (mouth === "press") { line(g, [[-25, 0], [0, 4, 25, -2]], 10); line(g, [[-31, -7], [-28, 0, -32, 6]], 5); line(g, [[31, -9], [28, -2, 32, 4]], 5); }
  if (mouth === "half") hole(18, 9, false, false);
  if (mouth === "teeth") { hole(38, 17, false, false); g.save(); g.beginPath(); g.moveTo(-36, -7); g.quadraticCurveTo(0, -13, 36, -11); g.quadraticCurveTo(34, 18, 0, 20); g.quadraticCurveTo(-28, 18, -36, -7); g.fillStyle = "#fffdf5"; g.fill(); g.clip(); for (const k of [-20, -5, 10, 24]) line(g, [[k, -20], [k + 1, 24]], 3); g.restore(); }
  if (mouth === "o") { ell(g, 0, 4, 15, 20, 0.1); g.fillStyle = "#4a1024"; g.fill(); g.strokeStyle = LINE; g.lineWidth = 8; g.stroke(); }
  if (mouth === "open") hole(30, 25, true, true);
  if (mouth === "laugh") { g.translate(0, -8); hole(50, 42, true, true); }
  if (mouth === "grit") { rr(g, -38, -17, 78, 31, 10); g.fillStyle = "#fffdf5"; g.fill(); g.strokeStyle = LINE; g.lineWidth = 7; g.stroke(); line(g, [[-36, -1], [-18, -5], [0, 1], [20, -4], [38, 0]], 4); for (const k of [-19, 0, 20]) line(g, [[k, -15], [k, 12]], 3); }
  g.restore(); };
/** small things that tell the job, drawn on the clothes. who.bits = [...] or the usual ones of the costume */
const BITS = {
  stripes: (g, o, b) => { g.fillStyle = o.stripe ?? "#fff4dc"; for (let y = 470; y < b; y += 56) g.fillRect(180, y, 340, 27); },
  folds: (g, o, b) => { const c = "rgba(20,6,40,.34)"; line(g, [[262, 540], [280, 560, 284, 590]], 6, c); line(g, [[438, 548], [424, 566, 420, 596]], 6, c); line(g, [[268, b - 62], [292, b - 74, 300, b - 98]], 6, c); line(g, [[430, b - 58], [408, b - 66, 402, b - 88]], 5, c); g.fillStyle = "rgba(255,250,230,.20)"; const h = hashId(o.id); for (let k = 0; k < 12; k++) { ell(g, 250 + (h * 13 + k * 71) % 200, 500 + (h * 7 + k * 53) % 220, 3 + k % 4, 2, k); g.fill(); } },
  pen: (g) => { rr(g, 384, 556, 54, 54, 8); ink(g, "rgba(20,6,40,.14)", 6); line(g, [[398, 562], [398, 530]], 9); line(g, [[398, 560], [398, 534]], 5, "#d8322f"); line(g, [[412, 562], [413, 536]], 9); line(g, [[412, 560], [413, 540]], 5, "#5aa0e8"); },
  name: (g, o) => { g.save(); g.translate(296, 566); g.rotate(-0.06); rr(g, -38, -21, 76, 42, 5); ink(g, "#fffdf5", 6); g.fillStyle = o.tag ?? "#d8322f"; g.fillRect(-35, -18, 70, 8); if (o.name) { g.fillStyle = LINE; g.font = "27px 'Lilita One'"; g.textAlign = "center"; g.fillText(o.name, 0, 15); } else line(g, [[-20, 5], [-8, 1], [2, 7], [20, 3]], 4); g.restore(); },
  belt: (g, o, b) => { g.fillStyle = LINE; g.fillRect(180, b - 58, 340, 40); g.fillStyle = o.belt ?? "#6a4028"; g.fillRect(180, b - 52, 340, 28); rr(g, 328, b - 62, 46, 48, 6); ink(g, "#f4c83c", 6); rr(g, 341, b - 49, 20, 22, 3); ink(g, "#6a4028", 4); },
  keys: (g, o, b) => { line(g, [[270, b - 34], [272, b - 78]], 5, "#c8ced8"); g.beginPath(); g.arc(270, b - 88, 15, 0, 7); g.strokeStyle = LINE; g.lineWidth = 12; g.stroke(); g.strokeStyle = "#f4c83c"; g.lineWidth = 6; g.stroke(); },
  badge: (g) => { g.beginPath(); for (let k = 0; k < 10; k++) { const R = k % 2 ? 14 : 30, a = k * Math.PI / 5; g.lineTo(300 + R * Math.sin(a), 552 - R * Math.cos(a)); } g.closePath(); ink(g, "#f4c83c", 6); ell(g, 300, 552, 7, 7); ink(g, "#d8322f", 3); },
  radio: (g) => { rr(g, 396, 522, 34, 56, 7); ink(g, "#3a4256", 6); line(g, [[404, 522], [404, 492]], 7); for (const y of [542, 552, 562]) line(g, [[405, y], [421, y]], 3, "#c8ced8"); },
  patch: (g, o, b) => { g.save(); g.translate(416, b - 74); g.rotate(0.14); rr(g, -24, -22, 48, 44, 5); ink(g, o.patch ?? "#e8a03c", 5); g.setLineDash([7, 7]); rr(g, -18, -16, 36, 32, 3); g.strokeStyle = "#fffaf0"; g.lineWidth = 3; g.stroke(); g.restore(); },
  ruler: (g) => { g.save(); g.translate(330, 598); g.rotate(-0.12); g.fillStyle = "#f4c83c"; g.strokeStyle = LINE; g.lineWidth = 5; g.beginPath(); g.rect(-8, -44, 17, 48); g.fill(); g.stroke(); for (const y of [-34, -24, -14]) line(g, [[-7, y], [0, y]], 3); g.restore(); line(g, [[318, 604], [382, 604]], 6); },
  stain: (g, o, b) => { g.fillStyle = "rgba(30,16,20,.40)"; for (const [x, y, a] of [[300, b - 60, 18], [322, b - 48, 9], [286, b - 40, 7]]) { ell(g, x, y, a, a * 0.7, 0.4); g.fill(); } },
  chain: (g) => { line(g, [[366, 640], [396, 672, 424, 640]], 8); line(g, [[366, 640], [396, 672, 424, 640]], 4, "#f4c83c"); line(g, [[408, 634], [440, 630]], 6); },
  square: (g) => { g.beginPath(); g.moveTo(388, 566); g.lineTo(398, 540); g.lineTo(410, 560); g.lineTo(424, 538); g.lineTo(434, 566); g.closePath(); ink(g, "#fffdf5", 5); line(g, [[384, 568], [438, 566]], 6); },
  medal: (g) => { g.beginPath(); g.moveTo(278, 520); g.lineTo(306, 520); g.lineTo(300, 562); g.lineTo(284, 562); g.closePath(); ink(g, "#d8322f", 5); ell(g, 292, 576, 17, 17); ink(g, "#f4c83c", 5); },
  strap: (g, o, b) => { line(g, [[420, 440], [250, b]], 30); line(g, [[420, 440], [250, b]], 18, o.strap ?? "#8a5a34"); for (let k = 0; k < 7; k++) btn(g, 404 - k * 23, 470 + k * 38, "#f4c83c", 3); },
  flour: (g, o, b) => { g.fillStyle = "rgba(255,252,240,.85)"; for (const [x, y, a] of [[296, 520, 13], [318, 540, 7], [420, 600, 16], [400, 624, 7], [310, b - 70, 18], [336, b - 52, 8]]) { ell(g, x, y, a, a * 0.7, 0.4); g.fill(); } },
  cable: (g, o, b) => { const c = "rgba(20,6,40,.30)", l = "rgba(255,250,225,.30)"; for (let x = 196; x < 510; x += 17) for (let y = 470; y < b - 26; y += 15) { line(g, [[x - 7, y], [x, y + 9], [x + 7, y]], 3, c); line(g, [[x - 6, y + 5], [x, y + 13], [x + 6, y + 5]], 2, l); } for (const x of [298, 402]) for (let y = 486; y < b - 40; y += 40) { ell(g, x, y + 16, 15, 20, 0.5); g.strokeStyle = LINE; g.lineWidth = 5; g.stroke(); } g.fillStyle = "rgba(20,6,40,.22)"; g.fillRect(180, b - 30, 340, 40); },
  tweed: (g, o, b) => { for (let y = 446; y < b; y += 13) for (let x = 190; x < 512; x += 18) line(g, [[x, y], [x + 9, y + ((x / 18 | 0) % 2 ? 8 : -8)]], 3, (y / 13 | 0) % 2 ? "rgba(255,245,215,.28)" : "rgba(20,6,40,.34)"); },
  plaid: (g, o, b) => { const c = o.plaid ?? "#fff0d0"; g.globalAlpha = 0.38; g.fillStyle = c; for (let x = 200; x < 510; x += 52) g.fillRect(x, 430, 15, 320); for (let y = 456; y < b; y += 52) g.fillRect(180, y, 340, 15); g.globalAlpha = 0.5; g.fillStyle = LINE; for (let x = 226; x < 510; x += 52) g.fillRect(x, 430, 4, 320); for (let y = 482; y < b; y += 52) g.fillRect(180, y, 340, 4); g.globalAlpha = 1; },
  bib: (g, o, b) => { for (const k of [-1, 1]) line(g, [[350 + k * 62, 560], [350 + k * 88, 440]], 20, o.trim ?? "#fff6e4"); g.beginPath(); g.moveTo(278, 552); g.lineTo(422, 552); g.quadraticCurveTo(452, 650, 446, b + 10); g.lineTo(254, b + 10); g.quadraticCurveTo(248, 650, 278, 552); g.closePath(); ink(g, o.trim ?? "#fff6e4", 7); for (let k = 0; k < 7; k++) { ell(g, 288 + k * 21, 556, 11, 9); ink(g, "#fffdf8", 4); } rr(g, 306, 640, 88, 52, 12); ink(g, null, 5); for (const [x, y] of [[330, 600], [372, 604], [350, 620]]) { ell(g, x, y, 6, 6); g.fillStyle = "#e8506a"; g.fill(); } },
  pin: (g) => { btn(g, 300, 540, "#d8322f", 11); line(g, [[296, 540], [304, 540]], 3, "#fff"); },
};
const JOB = { hivis: ["name", "radio"], shirt: ["pen", "name", "belt"], vest: ["chain", "square"], overalls: ["ruler", "patch", "stain"], uniform: ["badge", "radio", "keys"], blazer: ["pin"], gown: ["medal"], knit: ["patch"] };
/** a hat used as a bucket */
const SCOOP = (g, c, k) => { g.save(); g.scale(k, k); ell(g, 0, -52, 66, 17); ink(g, "#8fe0f4", 7); g.beginPath(); g.moveTo(-70, -56); g.quadraticCurveTo(-64, 26, 0, 30); g.quadraticCurveTo(64, 26, 70, -56); g.quadraticCurveTo(0, -30, -70, -56); g.closePath(); ink(g, c, 8); g.fillStyle = "rgba(255,250,235,.85)"; for (const [x, y] of [[-34, -14], [6, -8], [36, -20]]) { ell(g, x, y, 7, 7); g.fill(); } g.restore(); };
/** thing in the right hand (pose.item): drawn around the hand */
const ITEM = {
  scoop1: (g) => SCOOP(g, "#e8a03c", 1.5), scoop2: (g) => SCOOP(g, "#7a5aa8", 1.5), tricorn: (g) => SCOOP(g, "#2c2438", 1.5),
  wrench: (g) => { line(g, [[0, 26], [0, -92]], 30); line(g, [[0, 26], [0, -92]], 17, "#aeb6c4"); g.beginPath(); g.moveTo(-30, -92); g.lineTo(-32, -136); g.lineTo(-13, -144); g.lineTo(-11, -114); g.lineTo(11, -114); g.lineTo(13, -144); g.lineTo(32, -136); g.lineTo(30, -92); g.quadraticCurveTo(0, -72, -30, -92); g.closePath(); ink(g, "#c8ced8", 7); },
  cup: (g) => { g.beginPath(); g.moveTo(-30, -62); g.lineTo(30, -62); g.lineTo(22, 16); g.lineTo(-22, 16); g.closePath(); ink(g, "#fffdf5", 7); g.beginPath(); g.moveTo(-28, -40); g.lineTo(28, -40); g.lineTo(24, -8); g.lineTo(-24, -8); g.closePath(); ink(g, "#b8783c", 5); rr(g, -35, -76, 70, 17, 6); ink(g, "#3a2a3c", 6); },
  clip: (g) => { g.rotate(-0.12); rr(g, -56, -104, 112, 136, 8); ink(g, "#b8783c", 7); g.fillStyle = "#fffdf5"; g.fillRect(-45, -90, 90, 112); rr(g, -22, -114, 44, 22, 6); ink(g, "#aeb6c4", 6); for (let k = 0; k < 5; k++) { line(g, [[-20, -70 + k * 18], [32 - k % 2 * 14, -70 + k * 18]], 4); line(g, [[-38, -71 + k * 18], [-34, -67 + k * 18], [-28, -76 + k * 18]], 4, k < 3 ? "#3a9a5a" : "#d8322f"); } },
  sword: (g) => { g.rotate(0.25); g.beginPath(); g.moveTo(-13, -30); g.lineTo(-13, -210); g.lineTo(0, -240); g.lineTo(13, -210); g.lineTo(13, -30); g.closePath(); ink(g, "#d8e2f0", 7); line(g, [[0, -40], [0, -200]], 4, "rgba(40,60,90,.4)"); rr(g, -48, -36, 96, 18, 8); ink(g, "#f4c83c", 6); rr(g, -9, -20, 18, 50, 7); ink(g, "#8a4a30", 6); ell(g, 0, 36, 13, 13); ink(g, "#f4c83c", 6); },
  spear: (g) => { g.rotate(0.04); g.beginPath(); g.moveTo(0, 250); g.lineTo(0, -220); g.strokeStyle = LINE; g.lineWidth = 20; g.stroke(); g.strokeStyle = "#a8703c"; g.lineWidth = 9; g.stroke(); g.beginPath(); g.moveTo(0, -300); g.lineTo(24, -238); g.lineTo(0, -210); g.lineTo(-24, -238); g.closePath(); ink(g, "#d8e2f0", 7); },
  fire: (g) => { rr(g, -9, -70, 18, 110, 6); ink(g, "#8a5a34", 6); g.beginPath(); g.moveTo(-26, -70); g.quadraticCurveTo(-40, -130, 0, -176); g.quadraticCurveTo(40, -130, 26, -70); g.closePath(); ink(g, "#ff9a2a", 6); g.beginPath(); g.moveTo(-12, -72); g.quadraticCurveTo(-18, -108, 2, -136); g.quadraticCurveTo(20, -104, 12, -72); g.closePath(); g.fillStyle = "#ffe27a"; g.fill(); },
  quill: (g) => { g.rotate(0.4); g.beginPath(); g.moveTo(0, 26); g.quadraticCurveTo(-40, -90, 6, -190); g.quadraticCurveTo(46, -90, 0, 26); g.closePath(); ink(g, "#fffaf0", 7); line(g, [[0, 26], [4, -160]], 5); },
  pliers: (g) => { g.rotate(0.3); for (const k of [-1, 1]) { g.save(); g.rotate(k * 0.16); rr(g, -9, -8, 18, 74, 9); ink(g, "#e8382e", 6); g.beginPath(); g.moveTo(0, -8); g.quadraticCurveTo(k * 26, -40, k * 4, -78); g.lineTo(-k * 4, -78); g.closePath(); ink(g, "#b8c0cc", 6); g.restore(); } },
  crowbar: (g) => { g.rotate(0.35); g.beginPath(); g.moveTo(0, 70); g.lineTo(0, -150); g.quadraticCurveTo(0, -196, 46, -186); g.lineCap = "round"; g.strokeStyle = LINE; g.lineWidth = 28; g.stroke(); g.strokeStyle = "#7a8aa4"; g.lineWidth = 13; g.stroke(); },
  slice: (g) => { g.rotate(-0.5); g.beginPath(); g.moveTo(-52, -120); g.quadraticCurveTo(0, -146, 52, -120); g.lineTo(0, 10); g.closePath(); ink(g, "#f8c848", 7); g.beginPath(); g.moveTo(-58, -116); g.quadraticCurveTo(0, -164, 58, -116); g.quadraticCurveTo(0, -134, -58, -116); g.closePath(); ink(g, "#d8943c", 7); for (const [x, y] of [[-16, -98], [18, -90], [0, -54]]) { ell(g, x, y, 13, 12); ink(g, "#d8382e", 5); } },
  torch: (g) => { g.rotate(-1.1); rr(g, -14, -58, 28, 88, 8); ink(g, "#3a4256", 7); g.beginPath(); g.moveTo(-14, -58); g.lineTo(-26, -90); g.lineTo(26, -90); g.lineTo(14, -58); g.closePath(); ink(g, "#d8322f", 7); ell(g, 0, -90, 26, 8); ink(g, "#fff3b0", 6); btn(g, 0, -34, "#f4c83c", 5); },
  bag: (g) => { g.beginPath(); g.arc(0, 22, 24, Math.PI, 0); g.strokeStyle = LINE; g.lineWidth = 12; g.stroke(); rr(g, -66, 22, 132, 92, 12); ink(g, "#7a4a2c", 8); line(g, [[-64, 58], [64, 58]], 5); rr(g, -13, 48, 26, 22, 4); ink(g, "#f4c83c", 5); for (const s of [-1, 1]) { rr(g, s * 44 - 7, 24, 14, 88, 3); ink(g, "#5a3420", 4); } },
  pistol: (g) => { g.scale(1.45, 1.45); rr(g, -15, -96, 26, 92, 6); ink(g, "#3a4256", 7); rr(g, -9, -118, 14, 26, 4); ink(g, "#8a94a8", 5); g.beginPath(); g.moveTo(-13, -14); g.lineTo(14, -14); g.lineTo(42, 24); g.lineTo(14, 36); g.closePath(); ink(g, "#8a5230", 7); g.beginPath(); g.arc(22, -24, 14, 0, 7); g.strokeStyle = LINE; g.lineWidth = 6; g.stroke(); },
  knitting: (g) => { for (const k of [-1, 1]) { line(g, [[k * 10, 26], [-k * 48, -78]], 12); line(g, [[k * 10, 26], [-k * 48, -78]], 5, "#f4c83c"); } rr(g, -52, -22, 104, 120, 10); ink(g, "#5ab0a0", 7); for (let y = 0; y < 5; y++) line(g, [[-44, -6 + y * 22], [-22, 2 + y * 22], [0, -6 + y * 22], [22, 2 + y * 22], [44, -6 + y * 22]], 6, y % 2 ? "#fff4dc" : "#ff8ab4"); },
  rolling: (g) => { g.rotate(0.25); line(g, [[0, 40], [0, -168]], 20); line(g, [[0, 36], [0, -164]], 10, "#c8463a"); rr(g, -29, -132, 58, 132, 16); ink(g, "#e2b070", 8); line(g, [[-12, -112], [-12, -24]], 6, "rgba(255,250,230,.6)"); line(g, [[12, -100], [10, -60]], 4, "rgba(90,40,20,.4)"); },
  fork: (g) => { line(g, [[0, 30], [0, -96]], 15); line(g, [[0, 26], [0, -92]], 6, "#dfe6f0"); for (const k of [-1, 1]) line(g, [[0, -90], [k * 16, -98, k * 16, -132]], 9); g.save(); g.translate(0, -128); g.rotate(0.5); rr(g, -42, -15, 84, 30, 15); ink(g, "#b8502c", 6); g.restore(); },
  scissors: (g) => { g.rotate(0.35); for (const k of [-1, 1]) { g.save(); g.rotate(k * 0.24); line(g, [[0, -10], [0, -112]], 24); line(g, [[0, -14], [0, -108]], 12, "#dfe6f0"); g.beginPath(); g.arc(k * -13, 22, 20, 0, 7); g.strokeStyle = LINE; g.lineWidth = 17; g.stroke(); g.strokeStyle = "#d8322f"; g.lineWidth = 9; g.stroke(); g.restore(); } btn(g, 0, -12, "#f4c83c", 6); },
  donut: (g) => { ell(g, 0, -30, 48, 44); ink(g, "#d8924a", 7); ell(g, 0, -34, 40, 34); ink(g, "#ff8ab0", 5); ell(g, 0, -32, 13, 11); ink(g, "#fffaf0", 5); for (let k = 0; k < 9; k++) { const a = k * 0.7; line(g, [[27 * Math.cos(a), -33 + 23 * Math.sin(a)], [33 * Math.cos(a + 0.2), -33 + 28 * Math.sin(a + 0.2)]], 5, ["#fffdf5", "#5aa0e8", "#f4c83c"][k % 3]); } g.beginPath(); g.moveTo(28, -76); g.arc(40, -62, 21, 2.2, 5.6); g.fillStyle = "#fffaf0"; },
  loot: (g) => { g.beginPath(); g.moveTo(-20, 14); g.bezierCurveTo(-96, 60, -92, 168, 0, 170); g.bezierCurveTo(92, 168, 96, 60, 20, 14); g.closePath(); ink(g, "#c8a468", 8); rr(g, -26, -2, 52, 22, 8); ink(g, "#7a4a2c", 6); g.fillStyle = LINE; g.font = "92px 'Lilita One'"; g.textAlign = "center"; g.fillText("$", 0, 136); for (const k of [-1, 1]) { g.save(); g.translate(k * 22, 6); g.rotate(k * 0.5); rr(g, -14, -44, 28, 44, 3); ink(g, "#7ac07a", 5); g.restore(); } },
  shovel: (g) => { g.rotate(-0.38); line(g, [[0, -96], [0, 120]], 24); line(g, [[0, -92], [0, 116]], 11, "#c8904e"); line(g, [[-26, -98], [26, -98]], 22); line(g, [[-23, -98], [23, -98]], 10, "#a8683c"); g.beginPath(); g.moveTo(-36, 112); g.lineTo(36, 112); g.lineTo(34, 178); g.quadraticCurveTo(20, 212, 0, 222); g.quadraticCurveTo(-20, 212, -34, 178); g.closePath(); ink(g, "#b8c0d0", 8); line(g, [[0, 124], [0, 176]], 6); },
  lemon: (g) => { line(g, [[8, -40], [26, -118]], 11); line(g, [[8, -40], [26, -116]], 5, "#d8322f"); g.beginPath(); g.moveTo(-34, -84); g.lineTo(34, -84); g.lineTo(25, 16); g.lineTo(-25, 16); g.closePath(); ink(g, "#eaf6ff", 7); g.beginPath(); g.moveTo(-31, -62); g.lineTo(31, -62); g.lineTo(23, 13); g.lineTo(-23, 13); g.closePath(); g.fillStyle = "#ffe04a"; g.fill(); ell(g, -30, -84, 21, 21); ink(g, "#ffd020", 6); },
  pencil: (g) => { g.rotate(0.5); line(g, [[0, 34], [0, -56]], 20); line(g, [[0, 26], [0, -56]], 10, "#f4c83c"); line(g, [[0, -56], [0, -66]], 11, "#ff8ab4"); },
  lens: (g) => { line(g, [[0, 26], [0, -34]], 24); line(g, [[0, 24], [0, -34]], 12, "#8a4a2a"); g.beginPath(); g.arc(0, -76, 42, 0, 7); g.fillStyle = "rgba(190,230,255,.55)"; g.fill(); g.strokeStyle = LINE; g.lineWidth = 17; g.stroke(); g.strokeStyle = "#f4c83c"; g.lineWidth = 8; g.stroke(); },
  phone: (g) => { g.rotate(0.15); rr(g, -24, -72, 48, 88, 9); ink(g, "#1c1826", 6); g.fillStyle = "#9fe0ff"; g.fillRect(-17, -62, 34, 62); },
};
/** hats with their own ornament */
const wob = (g, x0, y0, x1, y1, h, n, c = "#fffdf8", w = 8) => { g.beginPath(); const L = Math.hypot(x1 - x0, y1 - y0), a = Math.atan2(y1 - y0, x1 - x0); g.save(); g.translate(x0, y0); g.rotate(a); g.beginPath(); g.moveTo(0, -h / 2 + 4); for (let k = 0; k < n; k++) g.quadraticCurveTo((k + 0.5) * L / n, -h / 2 - 11, (k + 1) * L / n, -h / 2 + 3); g.quadraticCurveTo(L + 14, 0, L, h / 2 - 4); for (let k = n; k > 0; k--) g.quadraticCurveTo((k - 0.5) * L / n, h / 2 + 11, (k - 1) * L / n, h / 2 - 4); g.quadraticCurveTo(-14, 0, 0, -h / 2 + 4); g.closePath(); ink(g, c, w); g.restore(); }; // band of white fur
/** Santa's fur coat, belt, big beard (who.sbeard), fake beard on a string (who.fake), boots (who.boots): 25/12 */
const santaCoat = (g, o, bot, back) => { g.fillStyle = "rgba(70,0,30,.20)"; g.beginPath(); g.moveTo(262, 520); g.quadraticCurveTo(284, 580, 270, 640); g.lineTo(252, 640); g.fill(); g.beginPath(); g.moveTo(440, 520); g.quadraticCurveTo(420, 580, 432, 640); g.lineTo(450, 640); g.fill(); if (!back) wob(g, 350, 440, 350, bot, 44, 7); g.fillStyle = LINE; g.fillRect(180, bot - 96, 340, 48); g.fillStyle = "#3a2a36"; g.fillRect(180, bot - 90, 340, 12); if (!back) { rr(g, 312, bot - 108, 76, 72, 10); ink(g, "#ffc93c", 8); rr(g, 332, bot - 90, 36, 36, 5); ink(g, "#1c1220", 6); g.fillStyle = "#fff4c0"; g.fillRect(320, bot - 100, 34, 7); g.fillStyle = "#ffc93c"; g.fillRect(346, bot - 76, 26, 8); } wob(g, 206, bot - 14, 494, bot - 14, 40, 8); wob(g, 262, 456, 438, 456, 34, 6); };
const santaHat = (g, o, back) => { const c = o.hatCol ?? "#d8262a"; g.beginPath(); g.moveTo(196, 196); g.bezierCurveTo(206, 60, 320, -8, 430, 14); g.bezierCurveTo(540, 34, 584, 120, 580, 214); g.bezierCurveTo(556, 170, 520, 140, 486, 134); g.quadraticCurveTo(500, 164, 504, 200); g.closePath(); ink(g, c, 10); line(g, [[430, 40], [500, 70, 540, 130]], 7, "rgba(80,0,30,.45)"); line(g, [[300, 60], [360, 34, 410, 44]], 9, "rgba(255,255,255,.35)"); line(g, [[470, 128], [440, 96, 396, 92]], 7, "rgba(80,0,30,.45)"); ell(g, 580, 230, 36, 36); ink(g, "#fffdf8", 9); line(g, [[566, 222], [578, 214, 590, 222]], 5, "rgba(120,130,170,.6)"); wob(g, 184, 200, 516, 200, 58, 7, "#fffdf8", 9); };
const santaBeard = (g, o, look) => { const c = o.sbeard; g.beginPath(); g.moveTo(180, 268); g.quadraticCurveTo(150, 320, 172, 356); g.quadraticCurveTo(140, 392, 178, 424); g.quadraticCurveTo(168, 474, 220, 486); g.quadraticCurveTo(232, 536, 284, 530); g.quadraticCurveTo(312, 582, 354, 560); g.quadraticCurveTo(402, 578, 420, 528); g.quadraticCurveTo(474, 532, 484, 482); g.quadraticCurveTo(532, 470, 522, 422); g.quadraticCurveTo(560, 390, 528, 354); g.quadraticCurveTo(550, 318, 520, 268); g.bezierCurveTo(508, 330, 480, 356, 420, 356); g.quadraticCurveTo(350, 348, 280, 356); g.bezierCurveTo(220, 356, 192, 330, 180, 268); g.closePath(); ink(g, c, 10); for (const q of [[[232, 430], [262, 462, 300, 452]], [[300, 500], [330, 526, 362, 510]], [[400, 470], [438, 472, 456, 440]], [[210, 370], [218, 398, 246, 404]], [[490, 372], [480, 400, 452, 404]]]) line(g, q, 6, "rgba(110,120,170,.55)"); };
const santaStache = (g, c) => { for (const s of [1, -1]) { g.beginPath(); g.moveTo(350, 366); g.bezierCurveTo(350 + s * 30, 340, 350 + s * 92, 356, 350 + s * 122, 392); g.bezierCurveTo(350 + s * 130, 410, 350 + s * 112, 416, 350 + s * 100, 406); g.bezierCurveTo(350 + s * 76, 424, 350 + s * 22, 418, 350, 386); g.closePath(); ink(g, c, 8); } ell(g, 350, 362, 23, 19); ink(g, "#ffb0a0", 8); };
const fakeBeard = (g, tilt) => { for (const s of [-1, 1]) line(g, [[350 + s * 170, 296], [350 + s * 172, 400, 350 + s * 92, 452]], 5); g.beginPath(); g.moveTo(254, 440); g.quadraticCurveTo(350, 482, 446, 440); g.quadraticCurveTo(476, 470, 446, 500); g.quadraticCurveTo(440, 548, 396, 548); g.quadraticCurveTo(372, 598, 340, 572); g.quadraticCurveTo(300, 590, 290, 544); g.quadraticCurveTo(250, 540, 254, 498); g.quadraticCurveTo(226, 468, 254, 440); g.closePath(); ink(g, "#fffdf8", 9); for (const q of [[[284, 500], [306, 524, 330, 512]], [[380, 520], [410, 516, 416, 490]]]) line(g, q, 5, "rgba(110,120,170,.6)"); };
const boot = (g, hx, hy, mx, my, x, y, k, fat, c) => { const w = fat ? 60 : 34, b = fat ? 1.45 : 1; g.beginPath(); g.moveTo(hx, hy); g.quadraticCurveTo(mx, my, x, y - 60 * b); g.lineCap = "round"; g.strokeStyle = LINE; g.lineWidth = w + 14; g.stroke(); g.strokeStyle = c; g.lineWidth = w; g.stroke(); g.save(); g.translate(x, y + 6); g.scale(k * b, b); g.beginPath(); g.moveTo(-24, -62); g.lineTo(24, -62); g.lineTo(26, -26); g.quadraticCurveTo(70, -26, 72, 6); g.quadraticCurveTo(72, 14, 60, 14); g.lineTo(-24, 14); g.closePath(); ink(g, "#2a2230", 8); line(g, [[30, -14], [50, -14, 58, -2]], 5, "rgba(255,255,255,.55)"); g.restore(); wob(g, x - 28 * b, y - 62 * b, x + 28 * b, y - 62 * b, 22 * b, 4, "#fffdf8", 7); };
const HATS = {
  nemes: (g, o) => { const A = o.hatCol ?? "#ffc93c", Z = o.hatTrim ?? "#2a5ac8"; for (const s of [-1, 1]) { const X = (x) => 350 + s * x; g.beginPath(); g.moveTo(X(150), 190); g.bezierCurveTo(X(236), 250, X(250), 380, X(214), 500); g.lineTo(X(128), 500); g.bezierCurveTo(X(176), 420, X(186), 330, X(160), 250); g.closePath(); ink(g, A); g.save(); g.clip(); g.strokeStyle = Z; g.lineWidth = 15; for (let y = 230; y < 520; y += 42) { g.beginPath(); g.moveTo(X(100), y + 22); g.lineTo(X(260), y - 6); g.stroke(); } g.restore(); } g.beginPath(); g.moveTo(178, 236); g.bezierCurveTo(176, 70, 524, 70, 522, 236); g.quadraticCurveTo(350, 180, 178, 236); g.closePath(); ink(g, A); g.save(); g.clip(); g.strokeStyle = Z; g.lineWidth = 15; for (const x of [-140, -70, 0, 70, 140]) { g.beginPath(); g.moveTo(350 + x * 0.55, 80); g.lineTo(350 + x * 1.1, 240); g.stroke(); } g.restore(); g.beginPath(); g.moveTo(176, 238); g.quadraticCurveTo(350, 178, 524, 238); g.lineTo(518, 262); g.quadraticCurveTo(350, 208, 182, 262); g.closePath(); ink(g, "#ffe27a", 7); ell(g, 350, 176, 24, 34); ink(g, "#e8483a"); ell(g, 350, 150, 13, 13); ink(g, "#ffe27a", 6); },
  fur: (g, o) => { const c = o.hatCol ?? "#7a5236", f = o.hatTrim ?? "#e8d8bc"; g.beginPath(); g.moveTo(186, 210); g.bezierCurveTo(180, 40, 520, 40, 514, 210); g.closePath(); ink(g, c); for (const s of [-1, 1]) { g.beginPath(); g.moveTo(350 + s * 160, 196); g.quadraticCurveTo(350 + s * 214, 290, 350 + s * 178, 372); g.quadraticCurveTo(350 + s * 140, 340, 350 + s * 150, 210); g.closePath(); ink(g, f); } for (let k = 0; k < 8; k++) { ell(g, 196 + k * 44, 200 - 12 * Math.sin(k / 7 * Math.PI), 32, 30); ink(g, f, 6); } },
  gat: (g, o) => { const c = o.hatCol ?? "#2a2430"; ell(g, 350, 200, 256, 40); ink(g, c); g.save(); g.clip(); for (let k = -8; k <= 8; k++) line(g, [[350 + k * 20, 170], [350 + k * 34, 242]], 3, "rgba(255,255,255,.16)"); g.restore(); g.beginPath(); g.moveTo(254, 196); g.lineTo(272, 52); g.quadraticCurveTo(350, 34, 428, 52); g.lineTo(446, 196); g.quadraticCurveTo(350, 222, 254, 196); g.closePath(); ink(g, c); g.fillStyle = o.hatTrim ?? "#8a6ad0"; g.beginPath(); g.moveTo(256, 172); g.quadraticCurveTo(350, 196, 444, 172); g.lineTo(446, 196); g.quadraticCurveTo(350, 222, 254, 196); g.fill(); line(g, [[292, 70], [282, 150]], 6, "rgba(255,255,255,.22)"); },
  rice: (g, o) => { const c = o.hatCol ?? "#e8c468"; g.beginPath(); g.moveTo(96, 222); g.quadraticCurveTo(240, 128, 350, 34); g.quadraticCurveTo(460, 128, 604, 222); g.quadraticCurveTo(350, 262, 96, 222); g.closePath(); ink(g, c); g.save(); g.clip(); for (let k = -9; k <= 9; k++) line(g, [[350 + k * 3, 40], [350 + k * 31, 260]], 4, "rgba(110,60,10,.34)"); for (let k = 1; k < 5; k++) line(g, [[350 - 58 * k, 40 + 44 * k], [350, 62 + 46 * k, 350 + 58 * k, 40 + 44 * k]], 5, "rgba(110,60,10,.4)"); g.fillStyle = "rgba(60,20,50,.22)"; g.beginPath(); g.moveTo(370, 30); g.lineTo(620, 230); g.lineTo(430, 260); g.fill(); g.restore(); },
  knot: (g, o) => { ell(g, 350, 84, 44, 40); ink(g, o.hairCol ?? "#2a2028"); rr(g, 308, 108, 84, 24, 10); ink(g, o.hatCol ?? "#c8382e", 7); line(g, [[286, 92], [414, 76]], 13); line(g, [[288, 92], [412, 77]], 5, "#f4c83c"); },
  board: (g, o) => { rr(g, 236, 96, 228, 86, 14); ink(g, "#2a2030"); g.fillStyle = "#f4c83c"; g.fillRect(242, 146, 216, 16); g.beginPath(); g.moveTo(150, 82); g.lineTo(206, 52); g.lineTo(494, 52); g.lineTo(550, 82); g.lineTo(546, 104); g.lineTo(154, 104); g.closePath(); ink(g, "#3a2a44"); g.fillStyle = "#f4c83c"; g.fillRect(160, 88, 380, 9); for (let k = 0; k < 7; k++) { const x = 176 + k * 58, n = Math.abs(k - 3) < 2 ? 3 : 5; line(g, [[x, 104], [x, 104 + n * 20]], 4); for (let j = 0; j < n; j++) { ell(g, x, 116 + j * 20, 8, 8); ink(g, j % 2 ? "#f4c83c" : "#e8382e", 3); } } },
  turban: (g, o) => { const c = o.hatCol ?? "#fff4e0"; if (o.drape) { g.beginPath(); g.moveTo(186, 190); g.quadraticCurveTo(120, 330, 170, 470); g.quadraticCurveTo(214, 450, 206, 330); g.lineTo(210, 210); g.closePath(); ink(g, c, 8); } g.beginPath(); g.moveTo(170, 226); g.bezierCurveTo(110, 60, 250, 6, 350, 16); g.bezierCurveTo(470, 4, 590, 60, 530, 226); g.quadraticCurveTo(350, 170, 170, 226); g.closePath(); ink(g, c); g.save(); g.clip(); for (const [a, b] of [[[150, 190], [300, 60, 470, 20]], [[180, 230], [360, 120, 560, 70]], [[250, 230], [420, 170, 560, 140]], [[540, 200], [420, 90, 210, 40]]]) line(g, [a, b], 7, "rgba(60,20,50,.42)"); g.fillStyle = "rgba(255,255,255,.22)"; ell(g, 270, 80, 80, 34, -0.4); g.fill(); g.restore(); if (o.gem) { ell(g, 350, 128, 24, 28); ink(g, o.gem, 7); ell(g, 342, 118, 7, 8); g.fillStyle = "#fff"; g.fill(); } },
  pirate: (g, o) => { const c = o.hatCol ?? "#2c2438"; g.beginPath(); g.moveTo(204, 190); g.bezierCurveTo(214, 40, 486, 40, 496, 190); g.closePath(); ink(g, c); g.beginPath(); g.moveTo(84, 196); g.quadraticCurveTo(120, 74, 238, 96); g.quadraticCurveTo(350, 8, 462, 96); g.quadraticCurveTo(580, 74, 616, 196); g.quadraticCurveTo(480, 226, 350, 212); g.quadraticCurveTo(220, 226, 84, 196); g.closePath(); ink(g, c); line(g, [[102, 184], [136, 92, 240, 112], [350, 28, 460, 112], [564, 92, 598, 184]], 9, o.hatTrim ?? "#f4c23c"); ell(g, 350, 126, 31, 28); ink(g, "#fffaf0", 6); rr(g, 334, 144, 32, 20, 5); ink(g, "#fffaf0", 5); for (const s of [-1, 1]) { ell(g, 350 + s * 12, 126, 8, 9); g.fillStyle = LINE; g.fill(); } },
  bandana: (g, o) => { const c = o.hatCol ?? "#e8a03c"; g.beginPath(); g.moveTo(512, 208); g.quadraticCurveTo(590, 190, 604, 250); g.quadraticCurveTo(566, 240, 540, 250); g.quadraticCurveTo(580, 280, 560, 316); g.quadraticCurveTo(520, 270, 504, 232); g.closePath(); ink(g, c, 8); g.beginPath(); g.moveTo(176, 236); g.bezierCurveTo(168, 62, 532, 62, 524, 236); g.quadraticCurveTo(350, 176, 176, 236); g.closePath(); ink(g, c); g.fillStyle = "rgba(255,250,235,.85)"; for (const [x, y] of [[230, 172], [290, 126], [352, 148], [410, 118], [464, 172], [346, 104]]) { ell(g, x, y, 11, 11); g.fill(); } line(g, [[182, 222], [350, 164, 518, 222]], 5, "rgba(30,10,40,.5)"); },
  souwester: (g, o) => { const c = o.hatCol ?? "#f4bc28"; g.beginPath(); g.moveTo(212, 190); g.bezierCurveTo(216, 36, 484, 36, 488, 190); g.closePath(); ink(g, c); line(g, [[350, 72], [350, 176]], 6, "rgba(120,60,10,.55)"); line(g, [[270, 92], [250, 130, 246, 178]], 5, "rgba(120,60,10,.45)"); line(g, [[430, 92], [450, 130, 454, 178]], 5, "rgba(120,60,10,.45)"); g.beginPath(); g.moveTo(104, 238); g.quadraticCurveTo(200, 150, 350, 160); g.quadraticCurveTo(500, 150, 596, 238); g.quadraticCurveTo(480, 200, 350, 206); g.quadraticCurveTo(220, 200, 104, 238); g.closePath(); ink(g, c); line(g, [[262, 112], [290, 92, 326, 90]], 9, "rgba(255,255,240,.6)"); },
  shower: (g) => { g.beginPath(); g.moveTo(174, 220); for (const [x, y] of [[150, 120], [240, 50], [350, 30], [460, 50], [550, 120], [526, 220]]) g.quadraticCurveTo(x, y, x + (350 - x) * 0.06, y + 10); g.quadraticCurveTo(350, 170, 174, 220); g.closePath(); ink(g, "#bfeaf4"); g.fillStyle = "#fffdf5"; for (const [x, y] of [[230, 140], [300, 92], [380, 126], [450, 96], [470, 168], [286, 160]]) { ell(g, x, y, 15, 15); g.fill(); } for (let k = 0; k < 9; k++) { ell(g, 186 + k * 41, 214 - 34 * Math.sin((k / 8) * Math.PI), 23, 16); ink(g, "#fffdf5", 5); } },
  helm: (g, o) => { g.beginPath(); g.moveTo(178, 330); g.bezierCurveTo(150, 60, 550, 60, 522, 330); g.lineTo(486, 336); g.quadraticCurveTo(500, 226, 350, 218); g.quadraticCurveTo(200, 226, 214, 336); g.closePath(); ink(g, o.hatCol ?? "#a8b6ca"); line(g, [[350, 92], [350, 214]], 8); g.save(); g.translate(350, 176); g.rotate(-0.05); rr(g, -150, -34, 300, 62, 20); ink(g, mixc(o.hatCol ?? "#a8b6ca", "#ffffff", 0.35), 7); for (let k = -4; k <= 4; k++) { rr(g, k * 28 - 5, -16, 10, 28, 4); g.fillStyle = LINE; g.fill(); } g.restore(); if (o.crest) { g.beginPath(); g.moveTo(340, 96); g.bezierCurveTo(330, -40, 520, -60, 560, 60); g.bezierCurveTo(520, 30, 470, 40, 440, 76); g.bezierCurveTo(410, 60, 380, 70, 362, 98); g.closePath(); ink(g, o.crest, 8); } },
  pillbox: (g, o) => { g.save(); g.translate(362, 150); g.rotate(0.10); g.translate(-350, -150); g.beginPath(); g.moveTo(232, 186); g.lineTo(238, 78); g.quadraticCurveTo(350, 46, 462, 78); g.lineTo(468, 186); g.quadraticCurveTo(350, 150, 232, 186); g.closePath(); ink(g, o.hatCol); g.beginPath(); g.moveTo(232, 186); g.lineTo(234, 150); g.quadraticCurveTo(350, 114, 466, 150); g.lineTo(468, 186); g.quadraticCurveTo(350, 150, 232, 186); g.closePath(); ink(g, o.hatTrim ?? "#f4c83c", 6); ell(g, 350, 78, 106, 22); ink(g, o.hatCol, 7); ell(g, 350, 60, 13, 11); ink(g, "#f4c83c", 5); g.restore(); },
  cone: (g, o) => { g.save(); g.translate(350, 150); g.rotate(-0.14); g.translate(-350, -150); g.beginPath(); g.moveTo(258, 176); g.lineTo(350, -44); g.lineTo(442, 176); g.quadraticCurveTo(350, 204, 258, 176); g.closePath(); ink(g, o.hatCol ?? "#ffd23a"); g.save(); g.clip(); g.fillStyle = o.hatTrim ?? "#e8382e"; for (const [x, y] of [[300, 150], [372, 160], [420, 120], [336, 90], [376, 60], [348, 10], [318, 40]]) { ell(g, x, y, 15, 15); g.fill(); } g.restore(); ell(g, 350, -44, 26, 24); ink(g, "#fffaf0", 6); g.restore(); },
  kepi: (g, o) => { g.beginPath(); g.moveTo(196, 196); g.quadraticCurveTo(180, 96, 168, 84); g.quadraticCurveTo(350, 18, 536, 80); g.quadraticCurveTo(520, 110, 506, 196); g.quadraticCurveTo(350, 158, 196, 196); g.closePath(); ink(g, o.hatCol); line(g, [[176, 92], [350, 50, 528, 90]], 5, "rgba(255,255,255,.35)"); g.beginPath(); g.moveTo(194, 200); g.quadraticCurveTo(350, 160, 508, 200); g.lineTo(505, 166); g.quadraticCurveTo(350, 124, 194, 166); g.closePath(); ink(g, o.hatTrim ?? "#1a1626", 6); g.beginPath(); g.moveTo(206, 198); g.quadraticCurveTo(350, 160, 498, 198); g.quadraticCurveTo(450, 238, 350, 234); g.quadraticCurveTo(250, 238, 206, 198); g.closePath(); ink(g, "#14101c", 7); line(g, [[240, 212], [350, 190, 440, 208]], 5, "rgba(255,255,255,.4)"); ell(g, 356, 112, 29, 31); ink(g, "#f4c83c", 6); g.beginPath(); for (let k = 0; k < 10; k++) { const R = k % 2 ? 8 : 18, a = k * Math.PI / 5; g.lineTo(356 + R * Math.sin(a), 112 - R * Math.cos(a)); } g.closePath(); g.fillStyle = "#fffdf5"; g.fill(); },
  hard: (g, o) => { g.beginPath(); g.moveTo(186, 208); g.bezierCurveTo(182, 36, 518, 36, 514, 208); g.closePath(); ink(g, o.hatCol); for (const x of [298, 350, 402]) line(g, [[x, 204], [350 + (x - 350) * 0.8, 130, 350 + (x - 350) * 0.6, 88]], 7, "rgba(20,6,40,.45)"); g.beginPath(); g.moveTo(160, 206); g.quadraticCurveTo(350, 168, 560, 212); g.quadraticCurveTo(566, 232, 540, 230); g.quadraticCurveTo(350, 200, 172, 230); g.closePath(); ink(g, o.hatCol, 8); rr(g, 316, 126, 66, 52, 12); ink(g, "#3a4256", 6); ell(g, 349, 152, 18, 18); ink(g, "#fff3b0", 5); line(g, [[222, 170], [262, 178]], 6, "rgba(90,50,20,.6)"); line(g, [[444, 118], [470, 142]], 5, "rgba(90,50,20,.6)"); },
  fedora: (g, o) => { g.save(); g.translate(350, 180); g.rotate(-0.07); g.translate(-350, -180); g.beginPath(); g.moveTo(214, 192); g.bezierCurveTo(222, 80, 236, 40, 290, 34); g.quadraticCurveTo(340, 62, 396, 30); g.bezierCurveTo(462, 34, 478, 90, 486, 192); g.closePath(); ink(g, o.hatCol); g.beginPath(); g.moveTo(214, 190); g.lineTo(219, 142); g.quadraticCurveTo(350, 118, 481, 142); g.lineTo(486, 190); g.closePath(); ink(g, o.hatTrim ?? "#d8322f", 6); g.beginPath(); g.moveTo(446, 162); g.quadraticCurveTo(464, 84, 520, 46); g.quadraticCurveTo(528, 108, 462, 166); g.closePath(); ink(g, o.feather ?? "#5ac0a0", 6); line(g, [[454, 162], [486, 104, 516, 56]], 4); g.beginPath(); g.moveTo(108, 196); g.quadraticCurveTo(350, 150, 596, 186); g.quadraticCurveTo(604, 214, 560, 216); g.quadraticCurveTo(350, 196, 140, 228); g.quadraticCurveTo(100, 220, 108, 196); g.closePath(); ink(g, o.hatCol); g.restore(); },
  straw: (g, o) => { const c = o.hatCol ?? "#f2c860"; g.beginPath(); g.moveTo(216, 190); g.bezierCurveTo(222, 60, 280, 34, 350, 44); g.bezierCurveTo(430, 30, 480, 70, 486, 190); g.closePath(); ink(g, c); g.save(); g.clip(); for (let y = 52; y < 190; y += 13) for (let x = 210; x < 495; x += 20) line(g, [[x, y + (x / 20 | 0) % 2 * 6], [x + 13, y + 6 - (x / 20 | 0) % 2 * 6]], 3, "rgba(130,70,20,.5)"); g.restore(); g.beginPath(); g.moveTo(212, 190); g.lineTo(217, 144); g.quadraticCurveTo(350, 122, 483, 144); g.lineTo(488, 190); g.closePath(); ink(g, o.hatTrim ?? "#d8322f", 6);
    g.beginPath(); g.moveTo(92, 214); g.quadraticCurveTo(200, 158, 350, 168); g.quadraticCurveTo(500, 156, 612, 196); g.lineTo(596, 214); g.lineTo(606, 226); g.lineTo(560, 226); g.quadraticCurveTo(350, 196, 150, 238); g.lineTo(136, 226); g.lineTo(116, 236); g.closePath(); ink(g, c); for (let k = 0; k < 20; k++) { const x = 130 + k * 23, y = 204 - 26 * Math.sin((k / 19) * Math.PI); line(g, [[x, y], [x + 13, y + (k % 2 ? 12 : -3)]], 3, "rgba(130,70,20,.5)"); }
    line(g, [[584, 206], [628, 188, 640, 214]], 5, "#b8863a"); g.beginPath(); g.moveTo(236, 160); g.quadraticCurveTo(196, 84, 214, 22); g.quadraticCurveTo(262, 70, 254, 160); g.closePath(); ink(g, "#fffaf0", 6); line(g, [[245, 158], [228, 90, 216, 34]], 4); },
  chef: (g, o) => { for (const [x, y, a] of [[262, 82, 62], [350, 50, 72], [438, 82, 62]]) { ell(g, x, y, a, a * 0.9); ink(g, "#fffdf5", 8); } g.beginPath(); g.moveTo(222, 202); g.lineTo(230, 104); g.lineTo(470, 104); g.lineTo(478, 202); g.quadraticCurveTo(350, 170, 222, 202); g.closePath(); ink(g, "#fffdf5", 8); g.fillStyle = "#fffdf5"; g.fillRect(238, 76, 224, 44); for (const x of [276, 316, 360, 404, 440]) line(g, [[x, 176], [x + (350 - x) * 0.06, 116]], 5, "rgba(60,40,90,.35)"); },
};
/** clothes drawn on the torso (x 238-462, y 440-bot, already clipped): one per job, so people are told apart by the body too. trim = second colour */
const WARD = {
  parka: (g, o, b) => { const f = o.fur ?? "#f4ecdc"; line(g, [[350, 470], [350, b]], 9); for (let y = 500; y < b; y += 22) line(g, [[344, y], [356, y]], 4, "#ffe9b0"); for (const s of [-1, 1]) { rr(g, 350 + s * 62 - 32, 612, 64, 58, 10); ink(g, null, 7); line(g, [[350 + s * 62 - 30, 630], [350 + s * 62 + 30, 630]], 5); } if (o.arm) { rr(g, 384, 520, 52, 38, 4); o.arm(g, 384, 520, 52, 38); rr(g, 384, 520, 52, 38, 4); ink(g, null, 6); } for (let k = 0; k < 9; k++) { const a = (k - 4) * 0.26; ell(g, 350 + 118 * Math.sin(a), 432 + 34 * Math.cos(a), 25, 21, a); ink(g, f, 6); } },
  hanfu: (g, o, b) => { const c = o.trim ?? "#fff4dc"; line(g, [[432, 428], [396, 500, 344, 560]], 44); line(g, [[432, 428], [396, 500, 344, 560]], 28, c); line(g, [[268, 428], [310, 540, 416, 652]], 46); line(g, [[268, 428], [310, 540, 416, 652]], 29, c); g.fillStyle = LINE; g.fillRect(150, 634, 400, 66); g.fillStyle = o.belt ?? "#3a3560"; g.fillRect(150, 642, 400, 50); rr(g, 322, 640, 44, 54, 6); ink(g, o.trim ?? "#ffd23c", 6); },
  hivis: (g, o, b) => { seam(g, [[350, 480], [350, b]]); collar(g, mixc(o.topCol, "#ffffff", 0.35)); for (const s of [-1, 1]) { g.beginPath(); g.moveTo(350 + s * 150, 430); g.lineTo(350 + s * 58, 430); g.quadraticCurveTo(350 + s * 34, 540, 350 + s * 14, 600); g.lineTo(350 + s * 14, b + 20); g.lineTo(350 + s * 180, b + 20); g.closePath(); ink(g, o.trim ?? "#ffe21f", 8); g.save(); g.clip(); g.fillStyle = "#ff7a2a"; g.fillRect(180, 604, 340, 46); g.fillStyle = "#f4f8ff"; g.fillRect(180, 614, 340, 26); g.fillRect(350 + s * 78 - 13, 430, 26, 190); g.restore(); } },
  shirt: (g, o, b) => { seam(g, [[350, 500], [350, b]]); for (let k = 0; k < 3; k++) btn(g, 350, 560 + k * 58, "#fffaf0", 7); rr(g, 384, 548, 52, 56, 8); ink(g, null, 6); collar(g, o.trim ?? mixc(o.topCol, "#ffffff", 0.35)); },
  vest: (g, o, b) => { g.fillStyle = o.trim ?? "#fffaf0"; g.beginPath(); g.moveTo(268, 430); g.lineTo(350, 600); g.lineTo(432, 430); g.closePath(); g.fill(); seam(g, [[268, 430], [350, 600], [432, 430]], 9, LINE); seam(g, [[350, 600], [350, b]], 7, LINE); for (let k = 0; k < 3; k++) btn(g, 368, 628 + k * 36); collar(g, "#fffaf0"); if (o.tie) { g.beginPath(); g.moveTo(350, 500); g.lineTo(300, 476); g.lineTo(300, 524); g.closePath(); g.moveTo(350, 500); g.lineTo(400, 476); g.lineTo(400, 524); g.closePath(); ink(g, o.tie, 6); btn(g, 350, 500, o.tie, 11); } },
  overalls: (g, o, b) => { const c = o.trim ?? "#4a6ab0"; for (const s of [-1, 1]) { g.beginPath(); g.moveTo(350 + s * 44, 560); g.lineTo(350 + s * 78, 430); g.strokeStyle = LINE; g.lineWidth = 34; g.stroke(); g.strokeStyle = c; g.lineWidth = 20; g.stroke(); } g.beginPath(); g.moveTo(286, 556); g.lineTo(414, 556); g.lineTo(424, 640); g.lineTo(520, 660); g.lineTo(520, b + 20); g.lineTo(180, b + 20); g.lineTo(180, 660); g.lineTo(276, 640); g.closePath(); ink(g, c, 8); rr(g, 318, 588, 64, 46, 8); ink(g, null, 6); for (const s of [-1, 1]) btn(g, 350 + s * 48, 568, "#ffd23c", 9); },
  uniform: (g, o, b) => { seam(g, [[350, 470], [350, b]]); for (const s of [-1, 1]) for (let k = 0; k < 3; k++) btn(g, 350 + s * 34, 530 + k * 44, "#e4e8f0", 8); g.fillStyle = "#1a1626"; g.fillRect(180, 652, 340, 34); rr(g, 324, 644, 52, 50, 8); ink(g, "#e4e8f0", 7); rr(g, 300, 432, 100, 42, 14); ink(g, mixc(o.topCol, "#000000", 0.25), 7); for (const s of [-1, 1]) { rr(g, 350 + s * 92 - 24, 446, 48, 20, 8); ink(g, "#e4e8f0", 5); } },
  blazer: (g, o, b) => { g.beginPath(); g.moveTo(284, 430); g.lineTo(350, 620); g.lineTo(416, 430); g.closePath(); ink(g, "#ffffff", 7); g.beginPath(); g.moveTo(336, 462); g.lineTo(364, 462); g.lineTo(372, 566); g.lineTo(350, 598); g.lineTo(328, 566); g.closePath(); ink(g, o.tie ?? "#3a6ad0", 6); for (const s of [-1, 1]) { seam(g, [[350 + s * 62, 430], [350 + s * 92, 512], [350 + s * 2, 628], [350 + s * 2, b]], 22, LINE); seam(g, [[350 + s * 62, 430], [350 + s * 92, 512], [350 + s * 2, 628]], 11, o.trim ?? "#3a6ad0"); } g.beginPath(); g.moveTo(396, 566); g.lineTo(440, 566); g.lineTo(438, 600); g.lineTo(418, 618); g.lineTo(398, 600); g.closePath(); ink(g, o.trim ?? "#3a6ad0", 6); btn(g, 350, 668); },
  gown: (g, o, b) => { g.beginPath(); g.moveTo(300, 430); g.lineTo(286, b + 10); g.lineTo(414, b + 10); g.lineTo(400, 430); g.closePath(); ink(g, o.trim ?? "#6a5a72", 7); for (const s of [-1, 1]) { g.beginPath(); g.moveTo(350 + s * 56, 430); g.lineTo(350 + s * 74, b); g.strokeStyle = LINE; g.lineWidth = 34; g.stroke(); g.strokeStyle = "#c8323c"; g.lineWidth = 20; g.stroke(); } rr(g, 306, 440, 88, 32, 10); ink(g, "#fffdf5", 7); },
  knit: (g, o, b) => { const c = o.trim ?? "#fffaf0"; for (let y = 520; y < 560; y += 38) { g.beginPath(); for (let k = 0; k <= 12; k++) g.lineTo(190 + k * 27, y + (k % 2 ? 22 : 0)); g.strokeStyle = c; g.lineWidth = 13; g.stroke(); } for (let k = 0; k < 6; k++) { g.fillStyle = c; g.beginPath(); g.moveTo(216 + k * 54, 596); g.lineTo(230 + k * 54, 612); g.lineTo(216 + k * 54, 628); g.lineTo(202 + k * 54, 612); g.fill(); } for (let x = 214; x < 490; x += 20) seam(g, [[x, b - 34], [x, b]], 5); seam(g, [[190, b - 36], [510, b - 36]], 6); g.beginPath(); g.moveTo(284, 436); g.quadraticCurveTo(350, 500, 416, 436); g.strokeStyle = LINE; g.lineWidth = 30; g.stroke(); g.strokeStyle = c; g.lineWidth = 17; g.stroke(); },
};
/** real legs (29/12, after the references): who.trousers = colour, who.skin2 = ankles, who.shoes; who.skirt = colour of a long skirt; who.tunic = the shirt goes on below the belt. Sleeves and hands: who.sleeve */
const dressLegs = (g, o, p, L, sx, sq, turn, FAT) => { const skin = o.tint ?? "#fffaf0", kn = hashId(o.id) % 2 ? 1 : -1, c = o.trousers ?? "#5a4a6a", sh = o.shoes ?? "#3a2a2c", K = FAT > 1.2 ? 1.25 : FAT < 0.85 ? 0.88 : 1; g.save(); g.translate(350, 760); g.rotate(-turn); g.translate(-350, -760); g.translate(350, 122); g.scale(1 / UP, 1 / UP); g.translate(-350, -122);
  const hy = upY(690), leg = (hx, kx, ky, fx, fy, d, back) => { const Q = (t) => [(1 - t) ** 2 * hx + 2 * t * (1 - t) * kx + t * t * fx, (1 - t) ** 2 * hy + 2 * t * (1 - t) * ky + t * t * fy], A = [], B = [], end = o.skirt ? 1 : 0.86, w = (t) => (30 - 13 * t) * K; for (let i = 0; i <= 10; i++) { const t = end * i / 10, [x, y] = Q(t), [a, b] = Q(t + 0.01), m = Math.hypot(a - x, b - y) || 1; A.push([x - (b - y) / m * w(t), y + (a - x) / m * w(t)]); B.push([x + (b - y) / m * w(t), y - (a - x) / m * w(t)]); }
    const [ax, ay] = Q(0.84); line(g, [[ax, ay], [fx, fy - 4]], 21 * K); if (o.tint || o.trousers) line(g, [[ax, ay], [fx, fy - 4]], 12 * K, skin);
    g.beginPath(); g.moveTo(fx - d * 15 * K, fy + 9); g.quadraticCurveTo(fx - d * 19 * K, fy - 17, fx + d * 3, fy - 16); g.quadraticCurveTo(fx + d * 38 * K, fy - 10, fx + d * 41 * K, fy + 9); g.closePath(); g.lineJoin = "round"; ink(g, sh, 7);
    if (o.skirt) return; g.beginPath(); A.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); B.reverse().forEach(([x, y]) => g.lineTo(x, y)); g.closePath(); g.lineJoin = "round"; ink(g, c, 8); g.save(); g.clip(); const s = Q(0.5); g.fillStyle = "rgba(40,16,60,.22)"; g.beginPath(); g.moveTo(hx + 8, hy); g.quadraticCurveTo(kx + 9, ky, fx + 6, fy); g.lineTo(fx + 60, fy); g.lineTo(hx + 60, hy); g.fill(); g.restore(); line(g, [[s[0] - 12, s[1] - 6], [s[0], s[1] + 3, s[0] + 9, s[1] - 3]], 4, "rgba(20,6,40,.4)"); const q0 = A[10], q1 = B[0], r0 = A[9], r1 = B[1]; line(g, [r0, r1], 5); };
  if (p.cross) { for (const d of [1, -1]) { const P = () => { g.beginPath(); g.moveTo(350 - d * 26 * FAT, hy + 6); g.quadraticCurveTo(350 - d * 150 * FAT, hy + 52, 350 - d * 96 * FAT, hy + 88); g.quadraticCurveTo(350 - d * 40, hy + 104, 350 + d * 46, hy + 92); }; g.lineCap = "round"; ell(g, 350 + d * 66, hy + 94, 25, 15); ink(g, sh, 7); P(); g.strokeStyle = LINE; g.lineWidth = 56 * K; g.stroke(); P(); g.strokeStyle = c; g.lineWidth = 42 * K; g.stroke(); } }
  else [[-42 * FAT, L[0], sx], [42 * FAT, L[1], -sx]].forEach(([x, up, dx]) => { const hx = 350 + x * 0.62; let kx, ky, fx, fy, d = Math.sign(p.knee || x); if (p.feet || sq) { const F = p.feet?.[x < 0 ? 0 : 1] ?? [0, 0]; fx = 350 + x + F[0]; fy = 942 - F[1] - sq; const D = Math.hypot(fx - hx, fy - hy) || 1, b = Math.sqrt(Math.max(0, 262 ** 2 - D * D)) * 0.95, nx = (fy - hy) / D, ny = -(fx - hx) / D, e = nx * d < 0 ? -1 : 1; kx = (hx + fx) / 2 + e * nx * b; ky = (hy + fy) / 2 + e * ny * b; } else { fx = 350 + x + dx; fy = 942 - up; kx = 350 + x + dx * 0.75 + Math.sign(x) * 5 + kn * 3; ky = (hy + fy) / 2 - up * 0.35; } leg(hx, kx, ky, fx, fy, d); });
  if (o.skirt) { const f = p.feet ?? [[0, 0], [0, 0]], m = (f[0][0] + f[1][0]) / 2, hb = 900 - sq; const P = () => { g.beginPath(); g.moveTo(350 - 74 * FAT, hy - 24); g.quadraticCurveTo(350 - 92 * FAT, (hy + hb) / 2, 350 - 128 * FAT + m, hb); for (let k = 0; k < 6; k++) g.quadraticCurveTo(350 + (-128 + (k + 0.5) * 42.7) * FAT + m, hb + 14, 350 + (-128 + (k + 1) * 42.7) * FAT + m, hb); g.quadraticCurveTo(350 + 92 * FAT, (hy + hb) / 2, 350 + 74 * FAT, hy - 24); g.closePath(); }; P(); ink(g, o.skirt, 8); g.save(); P(); g.clip(); g.fillStyle = o.skirt2 ?? "rgba(255,250,225,.55)"; g.fillRect(100, hb - 40, 500, 13); g.fillRect(100, hb - 18, 500, 7); g.fillStyle = "rgba(40,16,60,.24)"; g.fillRect(350 + 36 * FAT, 500, 200, 500); for (const x of [-44, 4, 50]) line(g, [[350 + x * 0.7, hy + 30], [350 + x * 1.5 + m, hb - 50]], 5, "rgba(20,6,40,.35)"); g.restore(); }
  if (o.tunic) { g.beginPath(); g.moveTo(350 - 84 * FAT, hy - 40); g.lineTo(350 - 98 * FAT, hy + 62); g.quadraticCurveTo(350, hy + 82, 350 + 98 * FAT, hy + 62); g.lineTo(350 + 84 * FAT, hy - 40); g.closePath(); ink(g, o.tunic === true ? o.topCol : o.tunic, 8); g.save(); g.clip(); g.fillStyle = "rgba(40,16,60,.24)"; g.fillRect(350 + 30 * FAT, hy - 60, 200, 200); g.restore(); line(g, [[346, hy - 10], [352, hy + 74]], 6); }
  g.restore(); };
/** leg of 30/12 evening (measured on Rick): one thick black brush stroke, wide at the hip and thin at the ankle, a real knee, a round shoe with a sole. d = where the toe points */
const inkLeg = (g, hx, hy, kx, ky, fx, fy, d, FAT, shoe) => {
  if (PURE) { line(g, [[hx, hy], [kx, ky, fx, fy + 2], [fx + d * 34, fy + 8]], 13); return; } const K = FAT > 1.2 ? 1.3 : FAT < 0.85 ? 0.86 : 1, Q = (t) => [(1 - t) ** 2 * hx + 2 * t * (1 - t) * kx + t * t * fx, (1 - t) ** 2 * hy + 2 * t * (1 - t) * ky + t * t * (fy - 6)], A = [], B = []; for (let i = 0; i <= 14; i++) { const t = i / 14, [x, y] = Q(t), [a, b] = Q(t + 0.01), m = Math.hypot(a - x, b - y) || 1, w = (13.5 - 4.5 * t + 1.6 * Math.exp(-((t - 0.5) ** 2) / 0.012)) * K; A.push([x - (b - y) / m * w, y + (a - x) / m * w]); B.push([x + (b - y) / m * w, y - (a - x) / m * w]); }
  g.beginPath(); [...A, ...B.reverse()].forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); g.lineJoin = "round"; g.fillStyle = LINE; g.fill(); ell(g, hx, hy, 13.5 * K, 13.5 * K); g.fill();
  g.beginPath(); g.moveTo(fx - d * 17 * K, fy + 7); g.quadraticCurveTo(fx - d * 23 * K, fy - 19, fx - d * 2, fy - 20); g.quadraticCurveTo(fx + d * 16 * K, fy - 21, fx + d * 26 * K, fy - 13); g.quadraticCurveTo(fx + d * 47 * K, fy - 11, fx + d * 45 * K, fy + 7); g.closePath(); ink(g, shoe ?? "#2a2230", 7); if (shoe) line(g, [[fx - d * 12 * K, fy + 3], [fx + d * 38 * K, fy + 3]], 4, "rgba(255,255,255,.55)"); };
/** black glove: palm, thumb, two finger lines. a = direction of the arm (0 = down) */
const glove = (g, x, y, a, k = 1, side = 1) => { if (PURE) { ell(g, x, y, 19 * k, 19 * k); g.fillStyle = LINE; g.fill(); return; } g.save(); g.translate(x, y); g.rotate(-a); g.scale(k, k); g.fillStyle = LINE; ell(g, 0, 6, 21, 25); g.fill(); ell(g, -side * 19, 0, 9, 16, side * 0.7); g.fill(); for (const q of [-7, 5]) line(g, [[q, 14], [q * 1.2, 27]], 3, "rgba(255,255,255,.38)"); g.restore(); };
export const puppet = (g, o, p) => {
  const { armL = 0.18, armR = 0.18, foreL = 0.1, foreR = 0.1, tilt = 0, lean = 0, eyes = "open", brow = 0, mouth = "flat", look = 0, lookY = 0, step = null, bow = 0, hold = null } = p;
  if (CLEAN && !Object.hasOwn(g, "lineWidth")) { const d = Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype, "lineWidth"); Object.defineProperty(g, "lineWidth", { set(v) { d.set.call(this, v * 1.32); }, get() { return d.get.call(this) / 1.32; } }); }
  const st = o.stick ?? STICK, top = o.topCol, skin = st ? o.tint ?? "#fffaf0" : o.skin, dark = mixc(skin, "#7a2a3a", 0.35);
  const L = step === null ? [0, 0] : [Math.max(0, Math.sin(step)) * 46, Math.max(0, -Math.sin(step)) * 46], sx = step === null ? 0 : Math.cos(step) * (p.stride ?? 34);
  // legs
  if (o.noLegs || (st && HAND && (o.trousers || o.skirt))) ; else if (st && p.cross) for (const d of [1, -1]) { g.beginPath(); g.moveTo(350 - d * 32, 700); g.quadraticCurveTo(350 - d * 60, 800, 350 + d * 20, 806); g.quadraticCurveTo(350 + d * 70, 812, 350 + d * 74, 880); g.strokeStyle = LINE; g.lineWidth = 19; g.stroke(); ell(g, 350 + d * 92, 888, 34, 17); ink(g, LINE, 0); } // sitting in the air, legs crossed
  else if (HAND && st) ; // drawn after the body, see below
  else if (st) [[-46, L[0], sx], [46, L[1], -sx]].forEach(([x, up, dx]) => { const hy = upY(700); g.beginPath(); g.moveTo(350 + x * 0.7 * UP, hy); g.quadraticCurveTo(350 + x + dx * 0.3 + Math.sign(x) * (UP < 1 ? 3 : 8), (hy + 940) / 2 - up * 0.6, 350 + x + dx, 938 - up); g.strokeStyle = LINE; g.lineWidth = HAND ? 15 : 19; g.stroke(); ell(g, 350 + x + dx + Math.sign(x) * 14, 942 - up, HAND ? 27 : 34, HAND ? 13 : 17); ink(g, LINE, 0); });
  else if (!o.robe) [[-58, L[0], sx], [58, L[1], -sx]].forEach(([x, up, dx]) => {
    g.beginPath(); g.moveTo(350 + x * 0.8, 720); g.lineTo(350 + x + dx, 925 - up); g.strokeStyle = LINE; g.lineWidth = 86; g.stroke(); g.strokeStyle = o.shorts ? skin : o.pants; g.lineWidth = 68; g.stroke();
    if (o.shorts) { g.beginPath(); g.moveTo(350 + x * 0.8, 720); g.lineTo(350 + x * 0.88 + dx * 0.45, 822 - up * 0.45); g.strokeStyle = LINE; g.lineWidth = 104; g.stroke(); g.strokeStyle = o.shorts; g.lineWidth = 86; g.stroke(); }
    ell(g, 350 + x + dx + Math.sign(x) * 12, 940 - up, 56, 28); ink(g, o.shoes ?? "#3a2a3c");
  });
  const sq = (p.squat ?? 0) * 150, FAT = o.fat ?? 1, FX = 84 * (FAT - 1); // squat 0..1 bends the knees, feet [[dx, up], [dx, up]] = left and right foot anywhere, who.fat = width of the body
  g.save(); g.translate(0, sq); if (st && UP < 1) { g.translate(350, 122); g.scale(UP, UP); g.translate(-350, -122); } g.translate(350, 760); g.rotate(lean + bow); g.translate(-350, -760);
  const arm = (side, a, f) => {
    const x0 = 350 + side * (112 + FX), y0 = 505, a1 = side * a, x1 = x0 + Math.sin(a1) * 112, y1 = y0 + Math.cos(a1) * 112, a2 = side * (a + f), x2 = x1 + Math.sin(a2) * 112, y2 = y1 + Math.cos(a2) * 112;
    if (st && o.sleeve) { const xs = 350 + side * (80 + FX), hx = x2 + Math.sin(a2) * 24, hy = y2 + Math.cos(a2) * 24, w = FAT > 1.2 ? 1.25 : 1; g.lineCap = "round"; const P = () => { g.beginPath(); g.moveTo(xs, y0); g.quadraticCurveTo(x1, y1, x2, y2); }; ell(g, hx, hy, 23 * w, 22 * w); ink(g, skin, 7); P(); g.strokeStyle = LINE; g.lineWidth = 45 * w; g.stroke(); P(); g.strokeStyle = o.sleeve; g.lineWidth = 31 * w; g.stroke(); return [hx, hy]; }
    if (st) { const xs = 350 + side * (84 + FX); g.beginPath(); g.moveTo(xs, y0); g.quadraticCurveTo(x1, y1, x2 + Math.sin(a2) * 24, y2 + Math.cos(a2) * 24); if (p.rim) { g.strokeStyle = p.rim; g.lineWidth = 23; g.stroke(); } g.strokeStyle = LINE; g.lineCap = "round"; g.lineWidth = (PURE ? 17 : FAT > 1.2 ? 30 : 22) / (CLEAN ? 1.32 : 1); g.stroke(); HAND ? glove(g, x2 + Math.sin(a2) * 24, y2 + Math.cos(a2) * 24, a2, FAT > 1.2 ? 1.2 : 0.95, side) : (ell(g, x2 + Math.sin(a2) * 24, y2 + Math.cos(a2) * 24, 19, 19), ink(g, LINE, 0)); return [x2 + Math.sin(a2) * 24, y2 + Math.cos(a2) * 24]; }
    ell(g, x2 + Math.sin(a2) * 24, y2 + Math.cos(a2) * 24, 36, 34); ink(g, skin);
    for (const [c, w] of [[LINE, 84], [mixc(top, "#5a2a6a", 0.1), 66]]) { g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.lineTo(x2, y2); g.strokeStyle = c; g.lineWidth = w; g.stroke(); }
    ell(g, x0, y0, 11, 11); ink(g, "#e9b94a", 5); // brass puppet pin
    return [x2 + Math.sin(a2) * 24, y2 + Math.cos(a2) * 24];
  };
  if (HAND && st && !o.noLegs && (o.trousers || o.skirt)) dressLegs(g, o, p, L, sx, sq, lean + bow, FAT);
  if (p.fold || p.noArms) ; else { if (armL <= 1.2) arm(-1, armL, foreL); if (armR <= 1.2 && !p.frontR && !p.item) arm(1, armR, foreR); }
  // torso
  const bot = o.robe ? 940 : st ? 736 : 780, bw = o.robe ? 190 : st ? 112 : 158;
  if (FAT !== 1) { g.save(); g.translate(350, 0); g.scale(FAT, 1); g.translate(-350, 0); }
  g.beginPath(); g.moveTo(268, 440); g.bezierCurveTo(215, 450, 212, 520, 350 - bw, bot - 30); g.quadraticCurveTo(350 - bw, bot, 350 - bw + 34, bot); g.lineTo(350 + bw - 34, bot); g.quadraticCurveTo(350 + bw, bot, 350 + bw, bot - 30); g.bezierCurveTo(488, 520, 485, 450, 432, 440); g.closePath(); ink(g, top);
  g.save(); g.clip();
  if (p.back) { if (o.top === "santa") santaCoat(g, o, bot, true); if (!o.top && HAND) for (let k = 0; k < 6; k++) { g.fillStyle = "rgba(255,255,255,.35)"; g.fillRect(150, 470 + k * 62, 400, 24); } if (HAND && o.top === "overalls") { const c = o.trim ?? "#4a6ab0"; for (const [x, y] of [[-78, 78], [78, -78]]) { g.beginPath(); g.moveTo(350 + x, 430); g.lineTo(350 + y * 0.5, 650); g.strokeStyle = LINE; g.lineWidth = 34; g.stroke(); g.strokeStyle = c; g.lineWidth = 20; g.stroke(); } g.beginPath(); g.moveTo(180, 640); g.quadraticCurveTo(350, 612, 520, 640); g.lineTo(520, 760); g.lineTo(180, 760); g.closePath(); ink(g, c, 7); rr(g, 300, 664, 46, 44, 6); ink(g, null, 5); } if (o.top === "hivis") { g.fillStyle = o.trim ?? "#ffe21f"; g.fillRect(180, 430, 340, 330); g.fillStyle = "#ff7a2a"; g.fillRect(180, 604, 340, 46); g.fillStyle = "#f4f8ff"; g.fillRect(180, 614, 340, 26); for (const x of [272, 402]) g.fillRect(x, 430, 26, 180); } if (HAND && o.top === "blazer") { seam(g, [[350, 470], [350, 740]], 8, LINE); seam(g, [[262, 470], [350, 452], [438, 470]], 16, o.trim ?? "#fffaf0"); } if (o.belt || o.top === "happi") { g.fillStyle = o.belt ?? "#3a3560"; g.fillRect(150, 640, 400, 58); } }
  else if (o.top === "suit") {
    g.beginPath(); g.moveTo(290, 430); g.lineTo(350, 610); g.lineTo(410, 430); g.closePath(); ink(g, "#fff6e2", 7);
    g.beginPath(); g.moveTo(335, 455); g.lineTo(365, 455); g.lineTo(374, 570); g.lineTo(350, 602); g.lineTo(326, 570); g.closePath(); ink(g, o.tie ?? "#d8483a", 6);
    for (const s of [-1, 1]) { g.beginPath(); g.moveTo(350 + s * 56, 430); g.lineTo(350 + s * 100, 520); g.lineTo(350 + s * 4, 640); ink(g, null, 8); }
    ell(g, 350, 690, 9, 9); ink(g, "#e9b94a", 4);
  } else if (o.top === "coat") { // long coat, waistcoat, cravat
    g.beginPath(); g.moveTo(286, 430); g.lineTo(300, 800); g.lineTo(400, 800); g.lineTo(414, 430); g.closePath(); ink(g, o.trim ?? "#f2d9a0", 7);
    for (let k = 0; k < 4; k++) { ell(g, 350, 560 + k * 56, 9, 9); ink(g, "#e9b94a", 4); }
    for (const s of [-1, 1]) { g.beginPath(); g.moveTo(350 + s * 62, 430); g.quadraticCurveTo(350 + s * 96, 560, 350 + s * 52, 800); ink(g, null, 9); }
    g.beginPath(); g.moveTo(300, 440); g.quadraticCurveTo(350, 480, 400, 440); g.lineTo(384, 540); g.lineTo(350, 520); g.lineTo(318, 548); g.closePath(); ink(g, "#fffdf5", 7);
  } else if (o.top === "happi" || o.robe) {
    g.beginPath(); g.moveTo(280, 425); g.lineTo(392, 640); g.moveTo(420, 425); g.lineTo(300, 640); g.strokeStyle = LINE; g.lineWidth = 46; g.stroke(); g.strokeStyle = o.trim ?? "#fff1d6"; g.lineWidth = 32; g.stroke();
    g.fillStyle = o.belt ?? "#3a3560"; g.fillRect(150, 640, 400, 58); g.strokeStyle = LINE; g.lineWidth = 7; g.strokeRect(150, 640, 400, 58);
  } else if (o.top === "santa") santaCoat(g, o, bot); else if (WARD[o.top]) { WARD[o.top](g, o, bot); } else if (o.top === "apron") { rr(g, 262, 560, 176, 260, 26); ink(g, o.trim ?? "#fff1d6", 7); rr(g, 300, 640, 100, 66, 14); ink(g, null, 6); }
  else if (o.bib) { rr(g, 268, 520, 164, 128, 12); ink(g, "#fffdf5", 7); g.fillStyle = LINE; g.font = '112px "Lilita One"'; g.textAlign = "center"; g.fillText(o.bib, 350, 624); }
  else { for (let k = 0; k < 6; k++) { g.fillStyle = "rgba(255,255,255,.35)"; g.fillRect(150, 470 + k * 62, 400, 24); } if (CLEAN) { g.beginPath(); g.moveTo(284, 436); g.quadraticCurveTo(350, 500, 416, 436); g.strokeStyle = LINE; g.lineWidth = 26; g.stroke(); g.strokeStyle = mixc(top, "#ffffff", 0.45); g.lineWidth = 13; g.stroke(); } }
  if (HAND && !p.back) for (const k of ["folds", ...(o.bits ?? JOB[o.top] ?? [])]) { g.save(); BITS[k](g, o, bot); g.restore(); }
  if (CLEAN && !p.back) { // volume: light side, dark side, shadow of the head on the chest
    const [sx0, sy0] = p.sun ?? [-0.6, 0.7], q = g.createLinearGradient(350 + sx0 * 130, 0, 350 - sx0 * 130, 0); q.addColorStop(0, "rgba(255,246,220,.22)"); q.addColorStop(0.45, "rgba(40,16,60,0)"); q.addColorStop(1, "rgba(40,16,60,.46)"); g.fillStyle = q; g.fillRect(130, 420, 440, 540);
    g.fillStyle = "rgba(40,16,60,.34)"; ell(g, 350 - sx0 * 24, 440, 128, 46); g.fill(); }
  g.restore(); if (FAT !== 1) g.restore();
  if (HAND && st && !o.noLegs && !p.cross && !o.robe && !o.trousers && !o.skirt) { // legs start inside the shirt, knees a little bent
    const kn = hashId(o.id) % 2 ? 1 : -1; g.save(); g.translate(350, 760); g.rotate(-(lean + bow)); g.translate(-350, -760); g.translate(350, 122); g.scale(1 / UP, 1 / UP); g.translate(-350, -122);
    for (const [x, up, dx] of [[-42 * FAT, L[0], sx], [42 * FAT, L[1], -sx]]) { if (p.feet || sq) { const F = p.feet?.[x < 0 ? 0 : 1] ?? [0, 0], hx = 350 + x * 0.72, hy = upY(733), fx = 350 + x + F[0], fy = 942 - F[1] - sq, d = Math.hypot(fx - hx, fy - hy) || 1, b = Math.sqrt(Math.max(0, 262 ** 2 - d * d)) * 0.9, k = Math.sign(p.knee || x), nx = (fy - hy) / d, ny = -(fx - hx) / d, e = nx * k < 0 ? -1 : 1; if (o.boots) { boot(g, 350 + x * 0.8, hy + 34, (hx + fx) / 2 + e * nx * b * 0.9, (hy + fy) / 2 + e * ny * b * 0.9, fx, fy, p.knee ? Math.sign(p.knee) : Math.sign(x), FAT > 1.2, o.boots); continue; } inkLeg(g, hx, hy, (hx + fx) / 2 + e * nx * b * 1.12 + kn * 6, (hy + fy) / 2 + e * ny * b * 1.12, fx, fy, k, FAT, o.shoes); continue; } const hy = upY(733), fx = 350 + x + dx, fy = 942 - up, kx = 350 + x * 0.9 + dx * 0.75 + kn * (13 + (x * kn > 0 ? 8 : -5)) + up * 0.2, ky = (hy + fy) / 2 - up * 0.35; if (o.boots) { boot(g, 350 + x * 0.8, hy + 34, kx, ky, fx, fy, Math.sign(x), FAT > 1.2, o.boots); continue; } inkLeg(g, 350 + x * 0.72, hy, kx + kn * 9, ky, fx, fy, Math.sign(x), FAT, o.shoes); } g.restore(); }
  if (o.wrap && !p.back) { const [a, b2] = o.wrap; g.save(); g.beginPath(); g.moveTo(392, 470); g.lineTo(446, 474); g.lineTo(452, 640); g.lineTo(392, 640); g.closePath(); ink(g, a, 8); g.clip(); g.fillStyle = b2; for (let y = 500; y < 640; y += 48) g.fillRect(380, y, 90, 22); g.restore(); }
  // head
  g.save(); g.translate(350, 440); g.rotate(tilt); g.translate(-350, -440);
  if (o.hair === "long" || o.hair === "bun") { ell(g, 350, 300, 190, 178); ink(g, o.hairCol); if (o.hair === "bun") { ell(g, 350, 112, 62, 52); ink(g, o.hairCol); } }
  if (!st) for (const s of [-1, 1]) { ell(g, 350 + s * 166, 318, 34, 40); ink(g, skin); }
  g.beginPath(); g.moveTo(190, 280); g.bezierCurveTo(190, 120, 510, 120, 510, 280); g.bezierCurveTo(522, 400, 460, 462, 350, 462); g.bezierCurveTo(240, 462, 178, 400, 190, 280); g.closePath(); if (st && HAND) handHead(g, o.id, skin, o.head); else { if (st) ell(g, 350, 290, 170, 168); ink(g, skin, st ? 12 : 9); }
  g.save(); g.clip();
  if (PURE) { const [sx0, sy0] = p.sun ?? [-0.6, 0.7], q = g.createRadialGradient(350 + sx0 * 78, 290 - sy0 * 78, 90, 350 + sx0 * 40, 290 - sy0 * 40, 232); q.addColorStop(0, "rgba(255,255,255,.55)"); q.addColorStop(0.5, "rgba(210,200,240,0)"); q.addColorStop(0.78, "rgba(130,120,205,.34)"); q.addColorStop(1, "rgba(84,72,170,.62)"); g.fillStyle = q; g.fillRect(150, 80, 400, 400); } else if (CLEAN) { const [sx0, sy0] = p.sun ?? [-0.6, 0.7], q = g.createRadialGradient(350 + sx0 * 62, 290 - sy0 * 62, 70, 350 + sx0 * 26, 284 - sy0 * 26, 206); q.addColorStop(0, "rgba(255,255,255,.5)"); q.addColorStop(0.62, "rgba(200,170,170,0)"); q.addColorStop(1, "rgba(150,120,150,.36)"); g.fillStyle = q; g.fillRect(150, 80, 400, 400); } else { g.fillStyle = "rgba(120,30,70,.10)"; ell(g, 500, 330, 90, 190); g.fill(); } g.fillStyle = "rgba(255,255,255,.16)"; ell(g, 250, 210, 90, 60, -0.5); g.fill();
  g.restore();
  g.fillStyle = `rgba(235,95,90,${st ? 0 : 0.38})`; for (const s of [-1, 1]) { ell(g, 350 + s * 108 + look * 6, 372, 34, 24); g.fill(); }
  if (o.freckles && !p.back) { g.fillStyle = "rgba(190,90,50,.75)"; for (const s of [-1, 1]) for (const [x, y] of [[96, 366], [118, 378], [104, 392]]) { ell(g, 350 + s * x + look * 14, y, 6, 6); g.fill(); } }
  if (o.beard && !p.back) { g.beginPath(); g.moveTo(186, 316); g.bezierCurveTo(196, 380, 250, 372, 290, 384); g.bezierCurveTo(330, 372, 370, 372, 410, 384); g.bezierCurveTo(450, 372, 504, 380, 514, 316); g.bezierCurveTo(530, 440, 460, 508, 350, 508); g.bezierCurveTo(240, 508, 170, 440, 186, 316); g.closePath(); ink(g, o.beard, 9); g.beginPath(); ell(g, 350 + look * 14, 414, 50, 24); g.fillStyle = skin; g.fill(); }
  if (o.sbeard && !p.back) santaBeard(g, o, look);
  if (o.longbeard && !p.back) { const c = o.longbeard, x = 350 + look * 12; g.beginPath(); g.moveTo(x - 78, 392); g.quadraticCurveTo(x - 92, 520, x - 34, 612); g.quadraticCurveTo(x - 6, 664, x + 6, 690); g.quadraticCurveTo(x + 14, 650, x + 40, 604); g.quadraticCurveTo(x + 92, 520, x + 78, 392); g.quadraticCurveTo(x, 440, x - 78, 392); g.closePath(); ink(g, c, 8); for (const k of [-40, -12, 18, 44]) line(g, [[x + k, 450], [x + k * 0.8, 540, x + k * 0.2 + 4, 610]], 5, "rgba(60,50,90,.4)"); }
  // hair + hats
  const hc = o.hairCol, cap = (y, f) => { g.beginPath(); g.moveTo(183, y + 20); g.bezierCurveTo(170, 70, 530, 70, 517, y + 20); f(); g.closePath(); ink(g, hc); };
  if (o.hair === "side") { g.beginPath(); g.moveTo(184, 312); g.bezierCurveTo(150, 90, 330, 70, 440, 120); g.bezierCurveTo(530, 140, 530, 250, 516, 312); g.bezierCurveTo(500, 240, 470, 214, 420, 206); g.bezierCurveTo(330, 232, 240, 210, 262, 178); g.bezierCurveTo(214, 214, 200, 260, 184, 312); g.closePath(); ink(g, hc); }
  if (o.hair === "bald") for (const s of [-1, 1]) { g.beginPath(); g.moveTo(350 + s * 160, 220); g.bezierCurveTo(350 + s * 206, 230, 350 + s * 200, 320, 350 + s * 172, 336); g.bezierCurveTo(350 + s * 160, 300, 350 + s * 150, 260, 350 + s * 160, 220); g.closePath(); ink(g, hc, 7); }
  if (o.hair === "short" || o.hair === "band") cap(240, () => { for (let k = 5; k >= 0; k--) g.quadraticCurveTo(183 + (k + 0.5) * 55.6, 205 + (k % 2) * 34, 183 + k * 55.6, k ? 232 : 260); });
  if (o.hair === "long" || o.hair === "bun") cap(230, () => { g.bezierCurveTo(480, 190, 390, 170, 350, 168); g.bezierCurveTo(300, 170, 215, 190, 183, 250); });
  if (o.hair === "band") { g.save(); g.translate(350, 214); rr(g, -176, -24, 352, 46, 18); ink(g, "#fff6e2", 8); g.fillStyle = "#3f73c4"; for (let k = -2; k <= 2; k++) { ell(g, k * 62, 0, 13, 13); g.fill(); } g.restore(); }
  if (o.hair === "kerchief") { g.beginPath(); g.moveTo(176, 330); g.bezierCurveTo(140, 60, 560, 60, 524, 330); g.bezierCurveTo(500, 230, 430, 196, 350, 196); g.bezierCurveTo(270, 196, 200, 230, 176, 330); g.closePath(); ink(g, o.scarf); g.save(); g.clip(); g.fillStyle = "rgba(255,255,255,.75)"; for (let k = 0; k < 14; k++) { ell(g, 190 + (k * 97) % 330, 110 + (k * 53) % 200, 9, 9); g.fill(); } g.restore(); }
  if (o.hair === "wig") { for (const s of [-1, 1]) for (let k = 0; k < 3; k++) { ell(g, 350 + s * (172 + k * 3), 262 + k * 52, 40, 30); ink(g, hc, 7); } g.beginPath(); g.moveTo(180, 262); g.bezierCurveTo(150, 60, 550, 60, 520, 262); g.bezierCurveTo(480, 200, 430, 186, 350, 188); g.bezierCurveTo(270, 186, 220, 200, 180, 262); g.closePath(); ink(g, hc); }
  g.save(); if (p.hat) { g.translate(350, 215); g.rotate(p.hat); g.translate(-350, -215); } if (p.up) { g.translate(350, 190 - 34 * p.up); g.scale(1, 1 - 0.34 * p.up); g.translate(-350, -190); }
  if (o.hat === "tricorn") { g.beginPath(); g.moveTo(222, 170); g.bezierCurveTo(230, 40, 470, 40, 478, 170); g.closePath(); ink(g, o.hatCol); g.beginPath(); g.moveTo(120, 196); g.quadraticCurveTo(190, 84, 350, 176); g.quadraticCurveTo(510, 84, 580, 196); g.quadraticCurveTo(470, 214, 350, 206); g.quadraticCurveTo(230, 214, 120, 196); g.closePath(); ink(g, o.hatCol); g.beginPath(); g.moveTo(134, 188); g.quadraticCurveTo(200, 104, 350, 188); g.quadraticCurveTo(500, 104, 566, 188); g.strokeStyle = o.hatTrim ?? "#f2c53d"; g.lineWidth = 8; g.stroke(); }
  if (o.hat === "round") { g.beginPath(); g.moveTo(228, 196); g.bezierCurveTo(232, 84, 468, 84, 472, 196); g.closePath(); ink(g, o.hatCol); g.fillStyle = o.hatTrim ?? "#c98a2a"; g.fillRect(232, 162, 236, 26); ell(g, 350, 200, 236, 30); ink(g, o.hatCol); }
  if (o.hat === "bicorne") { g.beginPath(); g.moveTo(96, 214); g.bezierCurveTo(150, 150, 190, 30, 350, 26); g.bezierCurveTo(510, 30, 550, 150, 604, 214); g.quadraticCurveTo(480, 170, 350, 172); g.quadraticCurveTo(220, 170, 96, 214); g.closePath(); ink(g, o.hatCol); g.beginPath(); g.moveTo(112, 208); g.quadraticCurveTo(230, 160, 350, 162); g.quadraticCurveTo(470, 160, 588, 208); g.strokeStyle = "#ffc83a"; g.lineWidth = 11; g.stroke(); ell(g, 350, 100, 30, 30); ink(g, "#e2483d", 7); ell(g, 350, 100, 14, 14); ink(g, "#fffaf0", 5); }
  if (o.hat === "crown") { g.beginPath(); g.moveTo(212, 214); for (const [x, y] of [[188, 70], [262, 138], [306, 40], [350, 126], [394, 40], [438, 138], [512, 70]]) g.lineTo(x, y); g.lineTo(488, 214); g.quadraticCurveTo(350, 176, 212, 214); g.closePath(); ink(g, "#ffc83a"); for (const [x, y] of [[188, 66], [306, 36], [394, 36], [512, 66]]) { ell(g, x, y, 17, 17); ink(g, "#e2483d", 6); } ell(g, 350, 164, 16, 18); ink(g, "#5fb8d8", 6); }
  if (o.plume) { g.beginPath(); g.moveTo(438, 176); g.bezierCurveTo(470, 30, 610, 10, 640, 96); g.bezierCurveTo(600, 80, 560, 110, 548, 158); g.bezierCurveTo(520, 190, 470, 196, 438, 176); g.closePath(); ink(g, o.plume, 8); }
  if (o.hat === "top") { g.beginPath(); g.moveTo(246, 196); g.lineTo(232, 8); g.quadraticCurveTo(350, -14, 468, 8); g.lineTo(454, 196); g.closePath(); ink(g, o.hatCol); g.fillStyle = o.hatTrim ?? "#e2483d"; g.fillRect(246, 140, 208, 34); rr(g, 164, 180, 372, 34, 17); ink(g, o.hatCol); }
  if (o.hat === "mitre") { g.beginPath(); g.moveTo(224, 206); g.lineTo(212, 100); g.quadraticCurveTo(290, 60, 350, -20); g.quadraticCurveTo(410, 60, 488, 100); g.lineTo(476, 206); g.quadraticCurveTo(350, 170, 224, 206); g.closePath(); ink(g, o.hatCol); g.fillStyle = o.hatTrim ?? "#ffc83a"; g.fillRect(336, 20, 28, 156); g.fillRect(296, 78, 108, 26); }
  if (o.hat === "bobby") { g.beginPath(); g.moveTo(204, 196); g.bezierCurveTo(206, 96, 262, 26, 350, 24); g.bezierCurveTo(438, 26, 494, 96, 496, 196); g.closePath(); ink(g, o.hatCol); ell(g, 350, 22, 18, 14); ink(g, "#e4e8f0", 6); g.beginPath(); g.moveTo(160, 212); g.quadraticCurveTo(350, 160, 540, 212); g.quadraticCurveTo(350, 246, 160, 212); g.closePath(); ink(g, o.hatCol); if (!p.back) { g.beginPath(); for (let k = 0; k < 16; k++) { const R = k % 2 ? 24 : 42, a = k * Math.PI / 8; g.lineTo(350 + look * 14 + R * Math.sin(a), 122 - R * Math.cos(a)); } g.closePath(); ink(g, "#e4e8f0", 6); ell(g, 350 + look * 14, 122, 11, 11); ink(g, "#3a6ad0", 4); } }
  if (o.hat === "square") { g.beginPath(); g.moveTo(206, 214); g.lineTo(212, 122); g.lineTo(488, 122); g.lineTo(494, 214); g.quadraticCurveTo(350, 178, 206, 214); g.closePath(); ink(g, o.hatCol); g.beginPath(); g.moveTo(118, 112); g.lineTo(350, 48); g.lineTo(582, 112); g.lineTo(350, 172); g.closePath(); ink(g, o.hatCol); g.beginPath(); g.moveTo(350, 110); g.quadraticCurveTo(520, 104, 532, 220); g.strokeStyle = LINE; g.lineWidth = 15; g.stroke(); g.strokeStyle = o.hatTrim ?? "#ffd23c"; g.lineWidth = 7; g.stroke(); rr(g, 518, 214, 28, 52, 8); ink(g, o.hatTrim ?? "#ffd23c", 6); }
  if (o.hat === "beanie") { g.beginPath(); g.moveTo(182, 238); g.bezierCurveTo(176, 60, 524, 60, 518, 238); g.closePath(); ink(g, o.hatCol); rr(g, 172, 190, 356, 56, 24); ink(g, o.hatTrim ?? mixc(o.hatCol, "#ffffff", 0.3)); for (let x = 196; x < 510; x += 26) seam(g, [[x, 198], [x, 238]], 5); ell(g, 350, 68, 34, 32); ink(g, o.hatTrim ?? "#fffaf0"); }
  if (o.hat === "santa") santaHat(g, o); if (HATS[o.hat]) HATS[o.hat](g, o);
  if (o.hat === "flat") { g.beginPath(); g.moveTo(176, 214); g.bezierCurveTo(150, 60, 470, 40, 530, 190); g.quadraticCurveTo(600, 206, 596, 232); g.quadraticCurveTo(440, 206, 176, 214); g.closePath(); ink(g, o.hatCol); }
  if (o.hat === "bonnet") { g.beginPath(); g.moveTo(170, 330); g.bezierCurveTo(130, 50, 570, 50, 530, 330); g.bezierCurveTo(500, 220, 440, 186, 350, 186); g.bezierCurveTo(260, 186, 200, 220, 170, 330); g.closePath(); ink(g, o.hatCol); for (let k = 0; k < 9; k++) { ell(g, 184 + k * 41.5, 262 - 74 * Math.sin((k / 8) * Math.PI), 24, 18); ink(g, "#fffdf5", 5); } }
  if (o.hair === "helmet") { g.beginPath(); g.moveTo(180, 236); g.bezierCurveTo(180, 50, 520, 50, 520, 236); g.closePath(); ink(g, o.hatCol ?? "#f4c23c"); rr(g, 160, 218, 380, 34, 17); ink(g, o.hatCol ?? "#f4c23c"); g.beginPath(); g.moveTo(350, 92); g.lineTo(350, 216); ink(g, null, 8); }
  if (o.hair === "cap") { g.beginPath(); g.moveTo(182, 240); g.bezierCurveTo(180, 74, 520, 74, 518, 240); g.closePath(); ink(g, o.scarf); rr(g, 210, 222, 330, 34, 17); ink(g, mixc(o.scarf, "#301040", 0.25)); }
  if (o.phones) { g.beginPath(); g.arc(350, 268, 186, Math.PI * 1.02, Math.PI * 1.98); g.strokeStyle = LINE; g.lineWidth = 40; g.stroke(); g.strokeStyle = o.phones; g.lineWidth = 22; g.stroke(); for (const s of [-1, 1]) { rr(g, 350 + s * 184 - 34, 246, 68, 118, 28); ink(g, o.phones); } }
  g.restore();
  if (p.back) { // seen from behind: hair (or hat) covers the head, no face
    if (st && o.hair !== "bald") { ell(g, 350, 290, 172, 170); ink(g, o.hairCol); }
    if (!["kerchief", "helmet", "cap"].includes(o.hair) && o.hair !== "bald") { g.beginPath(); g.moveTo(190, 280); g.bezierCurveTo(180, 110, 520, 110, 510, 280); g.bezierCurveTo(516, 380, 450, 430, 350, 430); g.bezierCurveTo(250, 430, 184, 380, 190, 280); g.closePath(); ink(g, hc); if (o.hair === "band") { rr(g, 176, 212, 348, 46, 16); ink(g, "#fff6e2", 8); g.beginPath(); g.moveTo(350, 236); g.lineTo(300, 320); g.lineTo(334, 326); g.lineTo(350, 236); g.lineTo(404, 316); g.lineTo(374, 330); g.closePath(); ink(g, "#fff6e2", 7); } }
    if (o.hair === "kerchief" || o.hair === "cap") { g.beginPath(); g.moveTo(182, 240); g.bezierCurveTo(180, 330, 230, 420, 350, 420); g.bezierCurveTo(470, 420, 520, 330, 518, 240); g.closePath(); ink(g, o.hair === "cap" ? o.hairCol : o.scarf); if (o.hair === "cap") { rr(g, 180, 214, 340, 36, 14); ink(g, o.scarf); } }
    if (o.hair === "bald") { // bald only on top, hair down to the neck: a thin crescent, or parallel strands, read as a grin
      const hd = mixc(hc, "#2a1840", 0.16); g.beginPath(); g.moveTo(180, 225); g.bezierCurveTo(205, 206, 226, 226, 236, 244); g.bezierCurveTo(262, 280, 310, 288, 350, 288); g.bezierCurveTo(390, 288, 438, 280, 464, 244); g.bezierCurveTo(474, 226, 495, 206, 520, 225); g.bezierCurveTo(534, 320, 504, 396, 456, 430); g.bezierCurveTo(424, 455, 390, 461, 350, 461); g.bezierCurveTo(310, 461, 276, 455, 244, 430); g.bezierCurveTo(196, 396, 166, 320, 180, 225); g.closePath(); ink(g, hd);
      g.save(); g.strokeStyle = LINE; g.lineCap = "round"; g.lineWidth = 7; g.globalAlpha = 0.5; g.beginPath(); for (const [x, y, a, b] of [[282, 282, -10, 30], [404, 288, 8, 36], [226, 372, 16, 34], [468, 352, -10, 40]]) { g.moveTo(x, y); g.quadraticCurveTo(x + a * 0.2, y + b * 0.6, x + a, y + b); } g.stroke(); g.restore();
      g.beginPath(); g.moveTo(316, 460); g.quadraticCurveTo(350, 414, 384, 460); g.closePath(); ink(g, skin, 7); }
    if (o.top === "suit" && o.hair === "bald") { g.strokeStyle = LINE; g.lineCap = "round"; g.lineWidth = 9; g.beginPath(); g.moveTo(258, 476); g.quadraticCurveTo(350, 528, 442, 476); g.stroke(); g.lineWidth = 7; g.beginPath(); g.moveTo(350, 506); g.lineTo(350, 712); g.stroke(); }
    if (o.hair === "helmet") { g.beginPath(); g.moveTo(180, 236); g.bezierCurveTo(180, 50, 520, 50, 520, 236); g.closePath(); ink(g, o.hatCol ?? "#f4c23c"); rr(g, 160, 218, 380, 34, 17); ink(g, o.hatCol ?? "#f4c23c"); g.beginPath(); g.moveTo(350, 92); g.lineTo(350, 216); ink(g, null, 8); }
    if (o.hat === "santa") santaHat(g, o, true);
    if (o.hat === "round") { const e = p.up ?? 0; g.beginPath(); g.moveTo(228, 196 + 40 * e); g.bezierCurveTo(232, 84 + 60 * e, 468, 84 + 60 * e, 472, 196 + 40 * e); g.closePath(); ink(g, o.hatCol); g.fillStyle = o.hatTrim ?? "#c98a2a"; g.fillRect(232, 162 + 40 * e, 236, 26); ell(g, 350, 200 + 40 * e, 236, 30 + 40 * e); ink(g, o.hatCol); }
    g.restore(); if (armL > 1.2) arm(-1, armL, foreL); if (armR > 1.2) arm(1, armR, foreR); g.restore(); return;
  }
  // face: with the life layer it slides over the round head, so the head seems to turn
  g.save(); if (p.slide || p.up) { const U = p.up ?? 0; g.translate(350 + look * (p.slide ? 34 : 24), 300 + (p.slide ? lookY * 15 : 0) - 74 * U); g.scale(1 - 0.10 * Math.abs(look), 1 - 0.20 * U); g.translate(-350, -300); }
  if (o.mask) { g.beginPath(); g.moveTo(184, 282); g.quadraticCurveTo(350, 252, 516, 282); g.lineTo(516, 336); g.quadraticCurveTo(430, 366, 350, 334); g.quadraticCurveTo(270, 366, 184, 336); g.closePath(); g.fillStyle = LINE; g.fill(); }
  const mx = 350 + look * 14, my = 412;
  if (PURE) g.save();
  if (HAND && st && !o.mask) handFace(g, o, skin, eyes, brow, mouth, look, lookY); else {
  const eyeInk = o.mask ? "#fffaf0" : LINE;
  const ex = 64, ey = 312, lx = look * 17, ly = lookY * 12;
  for (const s of [-1, 1]) {
    const x = 350 + s * ex + look * 8;
    if (eyes === "happy") { g.beginPath(); g.arc(x, ey + 12, 28, 3.5, 5.92); g.strokeStyle = eyeInk; g.lineWidth = 12; g.stroke(); }
    else if (eyes === "closed") { g.beginPath(); g.arc(x, ey - 8, 28, 0.45, 2.7); g.strokeStyle = eyeInk; g.lineWidth = 11; g.stroke(); }
    else if (eyes === "squeeze") { g.beginPath(); g.moveTo(x + s * 26, ey - 20); g.lineTo(x - s * 18, ey); g.lineTo(x + s * 26, ey + 20); g.strokeStyle = eyeInk; g.lineWidth = 12; g.stroke(); }
    else {
      const wide = eyes === "wide";
      if (st && !wide && !o.mask) { ell(g, x + lx * 0.7, ey + ly * 0.7, 21, 28); g.fillStyle = LINE; g.fill(); if (eyes === "half" || eyes === "angry") { g.save(); g.translate(x + lx * 0.7, ey - 6); g.rotate(eyes === "angry" ? s * -0.32 : 0); g.fillStyle = skin; g.fillRect(-34, -40, 68, 38); g.fillStyle = LINE; g.fillRect(-32, -7, 64, 10); g.restore(); } }
      else {
      ell(g, x, ey, wide ? 42 : 34, wide ? 46 : 38); ink(g, "#fffdf5", 8);
      ell(g, x + lx, ey + ly, wide ? 12 : 18, wide ? 13 : 20); g.fillStyle = LINE; g.fill(); if (!wide) { ell(g, x + lx - 6, ey + ly - 7, 6, 6); g.fillStyle = "#fff"; g.fill(); }
      if (eyes === "half" || eyes === "angry") { g.save(); ell(g, x, ey, 38, 42); g.clip(); g.translate(x, ey - 6); g.rotate(eyes === "angry" ? s * -0.32 : 0); g.fillStyle = dark; g.fillRect(-60, -70, 120, 66); g.fillStyle = LINE; g.fillRect(-60, -8, 120, 9); g.restore(); }
      }
    }
    g.save(); g.translate(x, ey - (eyes === "wide" ? 72 : 58) - Math.abs(brow) * 4); g.rotate(s * -brow * 0.42); if (CLEAN) { g.beginPath(); g.moveTo(-s * 36, -13); g.quadraticCurveTo(s * 6, -14, s * 40, 2); g.quadraticCurveTo(s * 4, 7, -s * 36, 11); g.closePath(); } else rr(g, -32, -8, 64, st ? 12 : 17, 6); g.fillStyle = st ? LINE : o.browCol ?? (o.hairCol === "#ffffff" ? "#cfc8d6" : o.hairCol ?? LINE); g.fill(); g.strokeStyle = LINE; g.lineWidth = 4; g.stroke(); g.restore();
  }
  if (o.glasses) { for (const s of [-1, 1]) { rr(g, 350 + s * ex + look * 8 - 50, ey - 46, 100, 92, 34); if (o.shades) { g.fillStyle = "#14101c"; g.fill(); g.save(); g.clip(); g.fillStyle = "rgba(255,255,255,.35)"; g.fillRect(350 + s * ex + look * 8 - 40, ey - 60, 16, 120); g.restore(); } g.strokeStyle = o.glasses; g.lineWidth = 11; g.stroke(); } g.beginPath(); g.moveTo(336 + look * 8, ey - 8); g.lineTo(364 + look * 8, ey - 8); g.stroke(); }
  const nx = 350 + look * 16; if (!st) { g.beginPath(); g.moveTo(nx - 13, 352); g.quadraticCurveTo(nx + 26 * (look < 0 ? -1 : 1), 350, nx + 2, 372); g.strokeStyle = dark; g.lineWidth = 9; g.stroke(); }
  if (o.old && !st) { g.strokeStyle = dark; g.lineWidth = 5; for (const s of [-1, 1]) { g.beginPath(); g.arc(350 + s * 70, 372, 34, s > 0 ? 0.1 : 2.2, s > 0 ? 0.95 : 3.04); g.stroke(); } }
  g.strokeStyle = LINE; g.lineWidth = 10;
  const openM = (rx, ry, teeth, tongue) => { g.beginPath(); g.moveTo(mx - rx, my - 10); g.quadraticCurveTo(mx, my - 16, mx + rx, my - 10); g.bezierCurveTo(mx + rx, my + ry * 1.5, mx - rx, my + ry * 1.5, mx - rx, my - 10); g.closePath(); g.fillStyle = "#7a1f36"; g.fill(); g.save(); g.clip(); if (tongue) { ell(g, mx, my + ry, rx * 0.6, ry * 0.5); g.fillStyle = "#f0707a"; g.fill(); } if (teeth) { g.fillStyle = "#fffdf5"; g.fillRect(mx - rx, my - 20, rx * 2, 20); } g.restore(); g.stroke(); };
  if (mouth === "flat") { g.beginPath(); g.moveTo(mx - 26, my); g.lineTo(mx + 26, my - 2); g.stroke(); }
  if (mouth === "smile") { g.beginPath(); g.arc(mx, my - 24, 38, 0.5, 2.64); g.stroke(); }
  if (mouth === "frown") { g.beginPath(); g.arc(mx, my + 32, 36, 3.75, 5.67); g.stroke(); }
  if (mouth === "laugh") openM(62, 44, true, true);
  if (mouth === "open") openM(34, 26, true, false);
  if (mouth === "o") { ell(g, mx, my + 4, 22, 28); g.fillStyle = "#7a1f36"; g.fill(); g.stroke(); }
  if (mouth === "grit") { rr(g, mx - 46, my - 20, 92, 36, 12); ink(g, "#fffdf5", 8); g.beginPath(); for (const k of [-22, 0, 22]) { g.moveTo(mx + k, my - 20); g.lineTo(mx + k, my + 16); } g.lineWidth = 4; g.stroke(); }
  }
  if (p.puff) for (const s of [-1, 1]) { ell(g, 350 + s * 104 + look * 10, 388, 50, 44); g.fillStyle = mixc(skin, "#ff7a8a", 0.35); g.fill(); g.lineWidth = 8; g.beginPath(); g.arc(350 + s * 104 + look * 10, 388, 46, s > 0 ? -0.9 : 2.3, s > 0 ? 1.6 : 4.0); g.stroke(); }
  if (o.sbeard) santaStache(g, o.sbeard); if (o.fake) fakeBeard(g);
  if (o.moustache && !o.sbeard) { for (const s of [-1, 1]) { g.beginPath(); g.moveTo(mx, 382); g.bezierCurveTo(mx + s * 34, 366, mx + s * 62, 384, mx + s * 74, 402); g.bezierCurveTo(mx + s * 40, 408, mx + s * 12, 404, mx, 396); g.closePath(); ink(g, o.moustache, 6); } }
  if (PURE) g.restore();
  g.restore();
  if (p.sweat) { g.beginPath(); g.moveTo(520, 180); g.quadraticCurveTo(552, 236, 520, 240); g.quadraticCurveTo(488, 236, 520, 180); ink(g, "#9fdcf5", 6); }
  if (p.tear) { for (const s of [-1, 1]) { ell(g, 350 + s * 70, 366, 10, 15); ink(g, "#9fdcf5", 5); } }
  g.restore();
  let hand = null;
  if (p.fold) for (const [c, w] of [[LINE, 21]]) { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); g.moveTo(268, 500); g.quadraticCurveTo(214, 610, 300, 632); g.lineTo(438, 590); g.stroke(); g.beginPath(); g.moveTo(432, 500); g.quadraticCurveTo(486, 640, 396, 646); g.lineTo(276, 584); g.stroke(); ell(g, 442, 588, 20, 20); ink(g, LINE, 0); ell(g, 270, 580, 20, 20); ink(g, LINE, 0); } else if (!p.noArms) {
  if (armL > 1.2) arm(-1, armL, foreL); if (armR > 1.2 || p.frontR || p.item) hand = arm(1, armR, foreR); }
  if (hold && hand) hold(g, hand);
  if (p.item && hand) { g.save(); g.translate(...hand); ITEM[p.item](g); g.restore(); ell(g, hand[0], hand[1], 19, 19); ink(g, LINE, 0); }
  g.restore();
};
const q12 = (v) => typeof v === "number" ? Math.round(v * 24) / 24 : v;
/** put a puppet in the scene; poses are quantised so redraws stay cheap. size = height in metres of the 1000-unit card */
export const lastArm = {}; const camR = new THREE.Vector3(), dummy = new THREE.Mesh();
export const actor = (S, who, pos, pose = {}, o = {}) => {
  if (S.rec) { S.rec.set(idOf(S.n, who), { p: pose, pos }); return dummy; }
  const size = o.size ?? 2, d = S.cam.position.distanceTo(V(pos[0], pos[1] + size * 0.6, pos[2])); let L = null;
  if (S.live) { const id = idOf(S.cnt, who); if (o.live !== false) { camR.setFromMatrixColumn(S.cam.matrixWorld, 0); L = alive(S.live, id, pose, pos, size, S.t, [camR.x, camR.z], o.flip); pose = L.p; } }
  lastArm.R = pose.armR; lastArm.F = pose.foreR;
  const p = {}, Q = L ? (d < size * 2.6 ? 96 : d < size * 6 ? 48 : 24) : 24; for (const k in pose) p[k] = typeof pose[k] === "number" ? Math.round(pose[k] * Q) / Q : pose[k];
  if (CLEAN && S.sunXY) p.sun = [(o.flip ? -1 : 1) * S.sunXY[0], S.sunXY[1]]; // face shade follows the sun, in steps so the redraws stay few
  const s = d < size * 2.2 ? 2 : d < size * 6 ? 1 : 0.5;
  const CW = o.wide ?? 700, t = sticker("P" + (who.stick ?? STICK ? "s" : "") + who.id + JSON.stringify(p) + (o.key ?? "") + CW, CW, 1000, (g) => { g.translate((CW - 700) / 2, 0); puppet(g, who, p); }, 12, s);
  if (o.rim) { // light behind a dark shape: the same drawing in one colour, a finger wider. o.side -1 left, 1 right, missing = both
    const r = sticker("P" + (who.stick ?? STICK ? "s" : "") + who.id + JSON.stringify(p) + (o.key ?? "") + o.rim, 700, 1000, (g) => { puppet(g, who, p); g.globalCompositeOperation = "source-in"; g.fillStyle = o.rim; g.fillRect(-900, -900, 3000, 3000); }, 12, s), F = V(0, 0, 0); S.cam.getWorldDirection(F); camR.setFromMatrixColumn(S.cam.matrixWorld, 0);
    for (const k of o.side ? [o.side] : [-1, 1]) S.card(r, [pos[0] + camR.x * k * size * 0.013 + F.x * 0.03, pos[1] - size * 0.027 + (L?.dy ?? 0), pos[2] + camR.z * k * size * 0.013 + F.z * 0.03], size * 0.7 / Math.sqrt(L?.sy ?? 1), size * (L?.sy ?? 1), { flip: o.flip, rot: (o.rot ?? 0) + (L?.rot ?? 0) || o.rot, yaw: o.yaw, full: o.full, shadow: false, lit: true }); }
  S.blob(pos[0], o.ground ?? pos[1], pos[2], size * 0.3, 0.45);
  return S.card(t, [pos[0], pos[1] - size * 0.035 + (L?.dy ?? 0), pos[2]], size * CW / 1000 / Math.sqrt(L?.sy ?? 1), size * (L?.sy ?? 1), { who: 1, flip: o.flip, rot: (o.rot ?? 0) + (L?.rot ?? 0) || o.rot, yaw: o.yaw, full: o.full, shadow: o.shadow, color: o.color ?? S.face });
};
/** world offset of the right hand for a pose with the default lean (to attach props) */
export const handAt = ({ armR = 0.18, foreR = 0.1 }, size = 2, back = false) => { const a = armR + foreR; return [((112 + Math.sin(armR) * 112 + Math.sin(a) * 136) / 1000) * size, ((965 - 505 - Math.cos(armR) * 112 - Math.cos(a) * 136) / 1000 - 0.035 + 0.035) * size]; };
export const blinkAt = (t, i) => { const k = Math.floor(t / 2.7 + hh(i)), s = (t / 2.7 + hh(i) - k) * 2.7; return s < 0.12; };

// ---------------- film ----------------
export class Film {
  /** words = words.json; acts = [{ from, to, group, env, keys: [[t, pos, look, fov]...], run(S, t, u) }] */
  constructor({ words, acts, groups, envs, scene, sky, total, keywords = {}, overlay, shake }) {
    Object.assign(this, { words, acts, groups, envs, scene, sky, total, keywords, overlay, shake });
    this.r = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); this.r.setSize(W, H, false);
    this.r.shadowMap.enabled = true; this.r.shadowMap.type = THREE.PCFSoftShadowMap; this.r.toneMapping = THREE.NoToneMapping;
    this.cam = new THREE.PerspectiveCamera(50, W / H, 0.1, 1600);
    this.hemi = new THREE.HemisphereLight("#fff", "#888", 1); this.sun = new THREE.DirectionalLight("#fff", 2); this.sun.castShadow = true; this.sun.shadow.mapSize.set(2048, 2048); this.sun.shadow.bias = -0.0006; this.sun.shadow.normalBias = 0.06; this.sun.shadow.radius = 3;
    this.lamps = Array.from({ length: globalThis.LAMPS ?? 2 }).map(() => { const l = new THREE.PointLight("#fff", 0, 8, 1.6); scene.add(l); return l; }); scene.add(this.hemi, this.sun, this.sun.target); this.S = new Stage(scene); this.S.cam = this.cam; scene.fog = new THREE.Fog("#fff", 10, 100);
    const cv = (w, h) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return c; };
    this.out = cv(W, H); this.g = this.out.getContext("2d"); this.prev = cv(W, H); this.small = cv(W / 4, H / 4);
  }
  actAt(t) { return this.acts.find((a) => t >= a.from && t < a.to) ?? this.acts[this.acts.length - 1]; }
  /** camera of act a at t. a.follow(t) = [x, y, z] rides along with something that moves */
  path(a, t) { const k = this.path0(a, t); if (!a.follow || a.raw) return k; const o = a.follow(t); return [k[0], k[1].map((v, i) => v + o[i]), k[2].map((v, i) => v + o[i]), k[3]]; }
  path0(a, t) {
    if (globalThis.WIDE && !a.raw) { a.raw = 1; let P = [0, 0, 0], L = [0, 0, 0], F = 0, w = 0; for (let i = -5; i <= 5; i++) { const u = clamp(t + i * 0.055, a.from, a.to), k = Math.exp(-i * i / 9), [, p, l, f] = this.path(a, u); P = P.map((v, j) => v + p[j] * k); L = L.map((v, j) => v + l[j] * k); F += f * k; w += k; } a.raw = 0; return [t, P.map((v) => v / w), L.map((v) => v / w), F / w]; } // no velocity steps at the keys
    const K = a.keys, n = K.length; if (n === 1 || t <= K[0][0]) return K[0]; if (t >= K[n - 1][0]) return K[n - 1];
    let i = 0; while (t > K[i + 1][0]) i++; const [A, B] = [K[i], K[i + 1]], x = (t - A[0]) / (B[0] - A[0]), e = 0.35 * x + 0.65 * smooth(x), L = (p, q) => p.map((v, j) => lerp(v, q[j], e));
    return [t, L(A[1], B[1]), L(A[2], B[2]), lerp(A[3], B[3], e)];
  }
  render(a, t, g) {
    const env = typeof a.env === "function" ? a.env(t) : this.envs[a.env], [, p, l, fov] = this.path(a, t), k = this.shake?.(t) ?? 0;
    this.cam.position.set(p[0] + 0.012 * Math.sin(t * 1.3), p[1] + 0.012 * Math.sin(t * 1.9), p[2]); this.cam.fov = fov;
    this.cam.up.set(0, 1, 0); this.cam.lookAt(l[0] + k * Math.sin(t * 71), l[1] + k * Math.sin(t * 93), l[2]); this.cam.rotateZ((a.roll?.(t) ?? 0) + k * 0.05 * Math.sin(t * 57)); this.cam.updateProjectionMatrix(); this.cam.updateMatrixWorld();
    for (const n in this.groups) this.groups[n].visible = a.group.split("+").includes(n);
    this.hemi.color.set(env.sky2); this.hemi.groundColor.set(env.bounce); this.hemi.intensity = env.hemi; this.sun.color.set(env.sunCol); this.sun.intensity = env.sun;
    const R = a.shadow ?? 60, c = V(...(a.center ?? l)), dir = V(...env.dir).normalize(); this.S.lit.sun.value.copy(dir); this.S.lit.shade.value.set(env.shade ?? "#8f86b8"); this.sun.target.position.copy(c); this.sun.position.copy(c).addScaledVector(dir, 300); this.sun.target.updateMatrixWorld();
    const sc = this.sun.shadow.camera; sc.left = sc.bottom = -R; sc.right = sc.top = R; sc.near = 10; sc.far = 700; sc.updateProjectionMatrix(); this.sun.shadow.normalBias = R * 0.0016;
    this.scene.fog.color.set(env.fog); this.scene.fog.near = env.near; this.scene.fog.far = env.far; this.S.tint.set(env.tint ?? "#ffffff"); { const v = dir.clone().transformDirection(this.cam.matrixWorldInverse), A = Math.round(Math.atan2(Math.max(0.25, v.y), v.x) * 4 / Math.PI) * Math.PI / 4; this.S.sunXY = [+Math.cos(A).toFixed(2), +Math.sin(A).toFixed(2)]; }
    this.sky(env, this.cam, t); this.S.scape = env.scape; if (globalThis.LIVE && a.run) { this.S.live = record(this.S, a, t, dummy); this.S.cnt = new Map(); this.S.t = t; } this.lift = env.lift; this.S.face = env.face; this.S.clean = false; this.S.wet = 0; this.S.rays = null; this.S.grade = null; this.lamps.forEach((l) => (l.intensity = 0)); this.S.lamps = this.lamps; this.S.begin(); a.run?.(this.S, t, (t - a.from) / (a.to - a.from)); this.S.end();
    if (CLEAN) this.post(a.focus ?? V(...p).distanceTo(V(...l)), a.near ?? V(...p).distanceTo(V(...l))); else this.r.render(this.scene, this.cam);
    g.globalCompositeOperation = "source-over"; g.filter = "none"; g.drawImage(this.r.domElement, 0, 0);
    // bloom: a small, contrast-boosted, blurred copy added back
    const s = this.small.getContext("2d"); s.globalCompositeOperation = "source-over"; s.filter = "brightness(.78) contrast(3.4) blur(9px)"; s.drawImage(g.canvas, 0, 0, W / 4, H / 4); s.filter = "none";
    g.globalCompositeOperation = "screen"; g.globalAlpha = env.bloom ?? 0.2; g.imageSmoothingQuality = "high"; g.drawImage(this.small, 0, 0, W, H); g.globalAlpha = 1; if (HAND) { g.globalCompositeOperation = "color-burn"; g.fillStyle = "#e6e6e6"; g.fillRect(0, 0, W, H); } g.globalCompositeOperation = "source-over"; // the bloom lifts the blacks: put them back
  }
  /** clean look: ink lines where depth jumps, far background out of focus, richer colour */
  post(focus, near) {
    const P = this.pp ??= (() => { const rt = new THREE.WebGLRenderTarget(W, H, { samples: globalThis.FAST ? 0 : 4, type: THREE.HalfFloatType, depthTexture: new THREE.DepthTexture(W, H, THREE.UnsignedIntType) });
      const m = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { c: { value: rt.texture }, z: { value: rt.depthTexture }, n: { value: 0.1 }, f: { value: 1600 }, foc: { value: 5 }, nr: { value: 3 }, wd: { value: globalThis.WIDE ? 1 : 0 }, lf: { value: new THREE.Vector3(0.024, 0.018, 0.092) }, wt: { value: 0 }, tm: { value: 0 }, th: { value: 1 }, gr: { value: 0 }, pn: { value: 0 }, ry: { value: new THREE.Vector4(0, 0, 0, 0) }, rc: { value: new THREE.Color('#ffffff') }, gs: { value: new THREE.Color('#5f7cc8') }, gh: { value: new THREE.Color('#ffdca4') }, cw: { value: new THREE.Matrix4() }, vm: { value: new THREE.Matrix4() } }, vertexShader: "varying vec2 u; void main(){ u = uv; gl_Position = vec4(position.xy, 0., 1.); }", fragmentShader: `
        uniform sampler2D c, z; uniform float n, f, foc, nr, wd, wt, tm, th; uniform float gr, pn; uniform vec4 ry; uniform vec3 rc, gs, gh; uniform mat4 cw, vm; uniform vec3 lf; varying vec2 u; const vec2 px = vec2(1. / 1080., 1. / 1920.);
        float D(vec2 p){ float q = texture2D(z, p).r * 2. - 1.; return 2. * n * f / (f + n - q * (f - n)); }
        float coc(float d){ if (pn > .5 && d > 1500.) return 0.; return max(smoothstep(foc * 1.8, foc * 4.5, d), .8 * (1. - smoothstep(nr * .30, nr * .46, d))); }
        float hs(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5); } float ns(vec2 p){ vec2 i = floor(p), q = fract(p); q = q * q * (3. - 2. * q); return mix(mix(hs(i), hs(i + vec2(1., 0.)), q.x), mix(hs(i + vec2(0., 1.)), hs(i + 1.), q.x), q.y); }
        // wet road: every pixel at street level looks back along the mirrored ray for what stands there
        vec3 wetRoad(vec3 col, float d){ vec2 A = vec2(th * .5625, th); vec3 W = (cw * vec4((u * 2. - 1.) * A * d, -d, 1.)).xyz, C = cw[3].xyz; if (W.y > .24 || W.y < -.2 || d > 60.) return col;
          vec3 v = normalize(W - C); float a = ns(W.xz * vec2(5., 5.) + tm * 1.7) - .5, b = ns(W.zx * vec2(11., 11.) - tm * 2.3) - .5; vec3 r = reflect(v, normalize(vec3(a * .035, 1., (a + b) * .075))); r.y = abs(r.y); float s = .10; vec3 q = vec3(0.); float hit = 0.;
          for (int i = 0; i < 24; i++) { vec4 V = vm * vec4(W + r * s, 1.); vec2 p = V.xy / -V.z / A * .5 + .5; if (p.x < .0 || p.x > 1. || p.y > 1. || p.y < 0.) break; float e = D(p); if (-V.z > e + .04 && -V.z < e + 1.2 + s * .3) { q = texture2D(c, p).rgb; hit = 1. - smoothstep(.35, .5, abs(p.x - .5)); break; } s *= 1.29; }
          float F = mix(.30, .95, pow(1. - max(-v.y, 0.), 3.)) * mix(.55, 1.15, smoothstep(.3, .62, ns(W.xz * .55))) * wt; return col * (1. - .45 * wt) + min(q, vec3(2.4)) * F * hit; }
        void main(){ float d = D(u), k = coc(d); vec4 c4 = texture2D(c, u); vec3 col = c4.rgb;
          if (k > .03) { vec3 s = col; float w = 1.; for (int i = 1; i < 16; i++) { float a = float(i) * 2.39996, r = sqrt(float(i) / 15.) * 11. * k; vec2 p = u + vec2(cos(a), sin(a)) * r * px; float q = coc(D(p)); q = q * q + .001; s += min(texture2D(c, p).rgb, vec3(1.6)) * q; w += q; } col = s / w; } if (wt > 0.) col = wetRoad(col, d);
          { float y = dot(col, vec3(.3, .59, .11)); col += lf * smoothstep(.003, .02, y) * (1. - smoothstep(.03, .2, y)); } float w0 = 1. / d, o = clamp(16. / d, 1., 2.6), e = 0.; for (int i = 0; i < 4; i++) { vec2 v = (i == 0 ? vec2(1., 0.) : i == 1 ? vec2(0., 1.) : i == 2 ? vec2(.7, .7) : vec2(.7, -.7)) * o * px; e = max(e, (2. * w0 - 1. / D(u + v) - 1. / D(u - v)) / w0); }
          col = mix(col, vec3(.012, .006, .014), smoothstep(mix(.05, .035, wd), mix(.13, .10, wd), e) * .92 * smoothstep(.2, .8, c4.a) * (1. - k) * smoothstep(mix(75., 170., wd), mix(30., 50., wd), d));
          if (ry.z > 0.) { vec3 s = vec3(0.); vec2 q = u, st = (ry.xy - u) / 18. * .9; q += st * hs(u * 913.); float w = 1.; for (int i = 0; i < 18; i++) { vec3 b = texture2D(c, clamp(q, 0., 1.)).rgb; s += max(b - ry.w, 0.) * w; w *= .94; q += st; } col += min(s / 18., vec3(1.2)) * ry.z * rc; }
          col = pow(max(col, 0.), vec3(1. / 2.2)); float g = dot(col, vec3(.3, .59, .11)); col = mix(vec3(g), col, ${globalThis.PURE ? "1.0" : "1.1"}); { vec3 k = min(col, 1.); col = mix(col, k * k * (3. - 2. * k) + col - k, ${globalThis.PURE ? ".08" : ".32"}); } if (gr > 0.) { float y = clamp(dot(col, vec3(.3, .59, .11)), 0., 1.); vec3 t = mix(gs, gh, smoothstep(.12, .78, y)); t /= dot(t, vec3(.3, .59, .11)); col *= mix(vec3(1.), t, gr * (y < .5 ? .30 : .16)); col += (hs(u * 1000. + tm) - .5) * .018 * gr; }
          col *= mix(mix(.84, .95, wd), 1., smoothstep(-.02, .4, u.y)); float m = max(col.r, max(col.g, col.b)); if (m > .82) col *= (.82 + .15 * (1. - exp(-(m - .82) / .15))) / m; gl_FragColor = vec4(col, 1.); }` });
      const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m); q.frustumCulled = false; const s = new THREE.Scene(); s.add(q); const o = { rt, m, s }; if (globalThis.FAST) { o.b = new THREE.WebGLRenderTarget(W, H, { depthBuffer: false }); const fm = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { t: { value: o.b.texture } }, vertexShader: "varying vec2 u; void main(){ u = uv; gl_Position = vec4(position.xy, 0., 1.); }", fragmentShader: `uniform sampler2D t; varying vec2 u; const vec2 px = vec2(1. / 1080., 1. / 1920.); const vec3 L = vec3(.299, .587, .114);
        void main(){ vec3 M = texture2D(t, u).rgb; float a = dot(texture2D(t, u + vec2(-1., -1.) * px).rgb, L), b = dot(texture2D(t, u + vec2(1., -1.) * px).rgb, L), c = dot(texture2D(t, u + vec2(-1., 1.) * px).rgb, L), d = dot(texture2D(t, u + vec2(1., 1.) * px).rgb, L), m = dot(M, L), lo = min(m, min(min(a, b), min(c, d))), hi = max(m, max(max(a, b), max(c, d)));
          if (hi - lo < .06) { gl_FragColor = vec4(M, 1.); return; }
          vec2 v = vec2(-((a + b) - (c + d)), (a + c) - (b + d)); float k = max((a + b + c + d) * .03125, .0078); v = clamp(v / (min(abs(v.x), abs(v.y)) + k), -8., 8.) * px;
          vec3 A = .5 * (texture2D(t, u + v * (1. / 3. - .5)).rgb + texture2D(t, u + v * (2. / 3. - .5)).rgb), B = A * .5 + .25 * (texture2D(t, u - v * .5).rgb + texture2D(t, u + v * .5).rgb); float q = dot(B, L); gl_FragColor = vec4(q < lo || q > hi ? A : B, 1.); }` }); const fq = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), fm); fq.frustumCulled = false; o.fs = new THREE.Scene(); o.fs.add(fq); } return o; })();
    // the contrast curve is clamped at 1: above it turned back and a red lamp made green spots
    P.m.uniforms.foc.value = focus; P.m.uniforms.pn.value = this.S.scape ? 1 : 0; P.m.uniforms.lf.value.set(...(this.lift ?? [0.024, 0.018, 0.092])); P.m.uniforms.nr.value = near; { const U = P.m.uniforms; U.wt.value = this.S.wet ?? 0; U.gr.value = this.S.grade ? 1 : 0; if (this.S.grade) { U.gs.value.set(this.S.grade[0]); U.gh.value.set(this.S.grade[1]); } { const R = this.S.rays; if (R) { const q = V(...R.p).project(this.cam); U.ry.value.set(q.x * 0.5 + 0.5, q.y * 0.5 + 0.5, q.z < 1 ? R.k : 0, R.min ?? 0.8); U.rc.value.set(R.c ?? '#ffffff'); } else U.ry.value.z = 0; } U.tm.value = this.S.t ?? 0; U.th.value = Math.tan(this.cam.fov * Math.PI / 360); U.cw.value.copy(this.cam.matrixWorld); U.vm.value.copy(this.cam.matrixWorldInverse); } this.r.setRenderTarget(P.rt); this.r.render(this.scene, this.cam); if (P.b) { this.r.setRenderTarget(P.b); this.r.render(P.s, this.cam); this.r.setRenderTarget(null); this.r.render(P.fs, this.cam); } else { this.r.setRenderTarget(null); this.r.render(P.s, this.cam); }
  }
  frame(f) {
    evict();
    const t = f / FPS, a = this.actAt(t), i = this.acts.indexOf(a), g = this.g, D = (CLEAN ? 5 : 7) / FPS;
    this.render(a, t, g);
    const n = this.acts[i + 1];
    if (n && !n.cut && n.from - t <= D * 0.5 + 1e-6 || i > 0 && !a.cut && t - a.from < D * 0.5) { // torn-paper wipe centred on the act change
      const A = t < a.from + D * 0.5 && i > 0 ? this.acts[i - 1] : a, B = A === a ? n : a, u = clamp((t - (B.from - D * 0.5)) / D), pg = this.prev.getContext("2d");
      const other = A === a ? B : A; this.render(other, t, pg);
      const from = A === a ? g : pg, to = A === a ? pg : g, dirn = i % 2 ? 1 : -1;
      if (B.dis ?? CLEAN) { g.globalAlpha = 1; if (A === a) { g.globalAlpha = u; g.drawImage(pg.canvas, 0, 0); } else { g.globalAlpha = 1 - u; g.drawImage(pg.canvas, 0, 0); } g.globalAlpha = 1; } // clean films: 5-frame cross-dissolve like Rick; dis: false = whip
      else if (CLEAN) { const e = smooth(u), sh = (e < 0.5 ? -1 : 1) * dirn, d = e < 0.5 ? e * 2 : (1 - e) * 2, src = e < 0.5 ? from : to, k = this.tmp ??= Object.assign(document.createElement("canvas"), { width: W, height: H }), q = k.getContext("2d"), off = d * d * W * 0.55; q.globalCompositeOperation = "source-over"; q.globalAlpha = 1; q.drawImage(src.canvas, 0, 0); const n = 14; for (let j = 0; j < n; j++) { const x = sh * (off + (j / n - 0.5) * off * 0.8), z = 1 + 0.12 * d; g.globalAlpha = 1 / (j + 1); const X = ((x % W) + W) % W; for (const ox of [X - W, X]) g.drawImage(k, ox - (z - 1) * W / 2, -(z - 1) * H / 2, W * z, H * z); } g.globalAlpha = 1; } else {
      const tmp = this.tmp ??= Object.assign(document.createElement("canvas"), { width: W, height: H }), q = tmp.getContext("2d"); q.globalCompositeOperation = "source-over"; q.drawImage(from.canvas, 0, 0);
      g.drawImage(to.canvas, 0, 0);
      const x0 = lerp(-260, W + 260, smooth(u)), X = (x) => dirn > 0 ? x : W - x, edge = (off) => { const r = []; for (let y = -20; y <= H + 20; y += 24) r.push([X(x0 + off + 46 * (hh(y + i * 7, off) - 0.5) + 60 * Math.sin(y * 0.004 + i)), y]); return r; };
      const poly = (c, off) => { const e = edge(off); c.beginPath(); c.moveTo(X(W + 700), -20); e.forEach(([x, y]) => c.lineTo(x, y)); c.lineTo(X(W + 700), H + 20); c.closePath(); };
      g.save(); g.shadowColor = "rgba(30,10,40,.55)"; g.shadowBlur = 40; poly(g, -34); g.fillStyle = "#fff6e4"; g.fill(); g.restore(); g.save(); poly(g, 12); g.clip(); g.drawImage(tmp, 0, 0); g.restore(); }
    }
    const v = this.vig ??= (() => { const c = document.createElement("canvas"); c.width = W; c.height = H; const q = c.getContext("2d"), r = q.createRadialGradient(W / 2, H * 0.47, H * 0.3, W / 2, H * 0.47, H * 0.66); r.addColorStop(0, "rgba(40,10,60,0)"); r.addColorStop(1, "rgba(40,10,60,.42)"); q.fillStyle = r; q.fillRect(0, 0, W, H); return c; })();
    if (!globalThis.WIDE) g.drawImage(v, 0, 0);
    this.overlay?.(g, t); this.caption(g, t);
    return this.out;
  }
  caption(g, t) {
    let i = -1; this.words.forEach((w, k) => { if (w.start - 0.02 <= t) i = k; }); const w = this.words[i]; if (!w || t > w.end + 0.4) return;
    const s = 1 + 0.16 * (1 - clamp((t - w.start + 0.02) / 0.1)), key = this.keywords[w.word.toLowerCase().replace(/[^a-z'-]/g, "")];
    if (CLEAN) this.label(g, w.word, W / 2, 1360, 88 * s, "#ffffff"); else this.label(g, w.word, W / 2, 1360, (key ? 128 : 104) * s, key ?? "#ffffff"); // clean films: plain white like Rick (22/12)
  }
  /** screen text, always inside the safe width */
  label(g, s, x, y, size, col, rot = 0, maxW = 900) {
    g.save(); g.translate(x, y); g.rotate(rot); g.font = `${size}px "Lilita One"`; const w = g.measureText(s).width; if (w > maxW) g.scale(maxW / w, maxW / w);
    g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round"; g.strokeStyle = "#2a1638"; g.lineWidth = size * 0.2; g.shadowColor = "rgba(20,5,30,.45)"; g.shadowOffsetY = size * 0.07; g.strokeText(s, 0, 0); g.shadowColor = "transparent"; g.fillStyle = col; g.fillText(s, 0, 0); g.restore();
  }
}
/** a real lamp: lights sets and people near it. lamp(S, 0 or 1, [x, y, z], colour, strength, reach) in run; two at most, off by themselves at the next act */
export const lamp = (S, i, [x, y, z], col, k = 6, d = 6) => { const l = S.lamps?.[i]; if (!l) return; l.position.set(x, y, z); l.color.set(col); l.intensity = k; l.distance = d; };
