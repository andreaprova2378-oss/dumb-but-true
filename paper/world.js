// The Blender city in the film: city/*.bin (geometry with baked soft shadow in the vertex colours) + painted textures. Ink lines come from the depth in post().
import { THREE, hh } from "./engine.js";
import { scene } from "./kit.js";
import brick from "./city/tex/brick.jpg"; import plaster from "./city/tex/plaster.jpg"; import stone from "./city/tex/stone.jpg"; import asphalt from "./city/tex/asphalt.jpg"; import slab from "./city/tex/slab.jpg"; import gravel from "./city/tex/gravel.jpg"; import wood from "./city/tex/wood.jpg"; import metal from "./city/tex/metal.jpg"; import leaf from "./city/tex/leaf.jpg"; import plain from "./city/tex/plain.jpg"; import stripe from "./city/tex/stripe.jpg"; import far1 from "./city/tex/far1.jpg"; import far2 from "./city/tex/far2.jpg"; import far3 from "./city/tex/far3.jpg"; import glass from "./city/tex/glass.jpg"; import paperT from "./city/tex/paper.jpg"; import shingle from "./city/tex/shingle.jpg"; import marble from "./city/tex/marble.jpg"; import damask from "./city/tex/damask.jpg";
const SRC = { brick, plaster, stone, asphalt, slab, gravel, wood, metal, leaf, plain, stripe, far1, far2, far3, glass, glasslit: glass, paper: paperT, shingle, marble, damask }; globalThis.READY ??= [];
const TX = new Map(); export const image = (src, rep = true) => { let t = TX.get(src); if (!t) { t = new THREE.Texture(); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; const im = new Image(); READY.push(new Promise((ok, no) => { im.onload = () => { t.image = im; t.needsUpdate = true; ok(); }; im.onerror = no; })); im.src = src; TX.set(src, t); } return t; };
/** shared light of the world: night 0..1 (lit windows, lamps), sky colours for the reflections in glass and car paint */
export const WU = { uNight: { value: 0 }, uSkyA: { value: new THREE.Color("#cfe8ff") }, uSkyB: { value: new THREE.Color("#3f7fd0") }, uSunD: { value: new THREE.Vector3(0, 1, 0) }, uSunC: { value: new THREE.Color("#fff2d0") } };
const MATS = new Map();
/** kind: "" matt, "glass" window, "lit" window that glows at night, "bulb", "car" glossy paint, "pane" see-through car glass, "chrome" */
export const wmat = (map, kind = "", col = "#ffffff", o = {}) => { const key = map + kind + col + JSON.stringify(o); if (MATS.has(key)) return MATS.get(key);
  const m = new THREE.MeshLambertMaterial({ map: map ? image(SRC[map] ?? map, !o.once) : null, vertexColors: o.vc ?? true, color: col, side: o.side ?? THREE.FrontSide, transparent: kind === "pane" || !!o.alpha || !!o.fade, opacity: kind === "pane" ? 0.32 : 1, alphaTest: o.alpha ? 0.4 : o.fade ? 0.02 : 0, depthWrite: kind !== "pane" });
  const K = { "": 0, glass: 1, lit: 2, bulb: 3, car: 4, pane: 5, chrome: 6, cloth: 7, tint: 8 }[kind]; m.onBeforeCompile = (s) => { Object.assign(s.uniforms, WU);
    s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vP; varying vec3 vN;").replace("#include <project_vertex>", `#include <project_vertex>
      { vec4 q = vec4(transformed, 1.); vec3 n = objectNormal;
      #ifdef USE_INSTANCING
      q = instanceMatrix * q; n = mat3(instanceMatrix) * n;
      #endif
      vP = (modelMatrix * q).xyz; vN = mat3(modelMatrix) * n; }`);
    s.fragmentShader = s.fragmentShader.replace("#include <common>", `#include <common>\nvarying vec3 vP; varying vec3 vN; uniform float uNight; uniform vec3 uSkyA, uSkyB, uSunD, uSunC;
      vec3 skyR(vec3 r){ vec3 c = mix(uSkyA, uSkyB, smoothstep(0., .7, r.y)); float h = fract(sin(floor(atan(r.x, r.z) * 7.) * 12.9) * 437.5) * .28 + .02; return r.y < h ? mix(vec3(.22, .2, .28), uSkyA, .25) * (r.y < 0. ? .8 : 1.) : c; }`)
      .replace(/vec3 outgoingLight = [^;]+;/, `$&
      { vec3 N = normalize(vN), Vd = normalize(vP - cameraPosition); if (dot(N, Vd) > 0.) N = -N; vec3 r = reflect(Vd, N); float f = pow(1. - max(0., dot(-Vd, N)), 4.), sp = pow(max(0., dot(r, uSunD)), 140.);
      ${K === 1 || K === 2 ? `outgoingLight = mix(outgoingLight * .8, skyR(r) * diffuseColor.rgb * 1.5, .5 + .4 * f) + uSunC * sp * .8; ${K === 2 ? "outgoingLight = mix(outgoingLight, vec3(1.5, 1.02, .5) * (.55 + .6 * diffuseColor.b), uNight * .9);" : "outgoingLight *= 1. - .3 * uNight;"}` : ""}
      ${K === 3 ? "outgoingLight = mix(vec3(.9), vec3(3., 2.3, 1.3), uNight);" : ""}
      ${K === 8 ? "outgoingLight = diffuseColor.rgb * 1.35;" : ""}
      ${K === 4 ? "outgoingLight += skyR(r) * (.07 + .6 * f) + uSunC * sp * 1.4;" : ""}
      ${K === 5 ? "outgoingLight = skyR(r) * 1.1 + uSunC * sp * .5; diffuseColor.a = clamp(.13 + .6 * f + .3 * sp, 0., .85); float st = fract((vP.x + vP.y * 1.3 + vP.z) * .9); diffuseColor.a += .1 * step(.3, st) * step(st, .4);" : ""}
      ${K === 7 ? "outgoingLight += diffuseColor.rgb * vec3(.34, .31, .30) * (1. - .75 * uNight);" : ""}
      ${K === 6 ? "outgoingLight = skyR(r) * .95 + uSunC * sp * 2.;" : ""} ${K === 0 ? "{ vec3 c = vP * 2.3; float n1 = sin(c.x * 1.7 + sin(c.y * 2.1)) * sin(c.y * 1.3 + sin(c.z * 1.9)) * sin(c.z * 1.5 + sin(c.x * 1.1)); vec3 e = vP * 21.; float n2 = sin(e.x + sin(e.y * .7)) * sin(e.y * 1.1 + sin(e.z * .8)) * sin(e.z * .9 + sin(e.x * .6)); outgoingLight *= 1. + .09 * n1 + .035 * n2; } outgoingLight += diffuseColor.rgb * uSkyA * f * .10;" : ""} }`); };
  m.customProgramCacheKey = () => "w" + K; MATS.set(key, m); return m; };
export const parse = (bytes) => { const b = bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength), hl = new DataView(b).getUint32(0, true), H = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, hl))), out = {}; let o = 4 + hl;
  for (const k in H) { const [n, ni] = H[k], g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(b, o, n * 3), 3)); o += n * 12; g.setAttribute("uv", new THREE.BufferAttribute(new Float32Array(b, o, n * 2), 2)); o += n * 8; g.setAttribute("normal", new THREE.BufferAttribute(new Int8Array(b, o, n * 4), 4, true)); o += n * 4;
    const c = new Uint8Array(b, o, n * 4), f = new Float32Array(n * 3), q = new THREE.Color(); for (let i = 0; i < n; i++) { q.setRGB(c[i * 4] / 255, c[i * 4 + 1] / 255, c[i * 4 + 2] / 255, THREE.SRGBColorSpace); f[i * 3] = q.r; f[i * 3 + 1] = q.g; f[i * 3 + 2] = q.b; } g.setAttribute("color", new THREE.BufferAttribute(f, 3)); o += n * 4; g.setIndex(new THREE.BufferAttribute(new Uint32Array(b, o, ni), 1)); o += ni * 4; out[k] = g; } return out; };
export const world = (bytes, { shadow = true, kinds = {} } = {}) => { const g = new THREE.Group(), P = parse(bytes); for (const k in P) { const kind = kinds[k] ?? { glass: "glass", glasslit: "lit", bulb: "bulb", glow: "tint", gloss: "car", paper: "car", marble: "car" }[k] ?? "", m = new THREE.Mesh(P[k], wmat(["bulb", "glow", "gloss"].includes(k) ? "plain" : k, kind)); m.name = k; m.castShadow = shadow && !["asphalt", "slab"].includes(k); m.receiveShadow = true; g.add(m); } scene.add(g); return g; };
