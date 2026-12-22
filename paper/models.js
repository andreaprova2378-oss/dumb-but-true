// Objects made in Blender (paper/blender/*.py -> paper/models/*.glb), loaded before the first frame (film.mjs waits for globalThis.READY).
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { THREE, paper, prep } from "./engine.js";
import { scene } from "./kit.js";
globalThis.READY ??= [];
/** cast: false = room shells (walls and roof let the sun in). glb bytes -> hidden Group in the scene; put(m, x, y, z, ry, scale) places it, like a prop */
export const model = (bytes, { cast = true } = {}) => {
  const g = new THREE.Group(); g.visible = false; g.rotation.order = "YXZ"; scene.add(g);
  READY.push(new GLTFLoader().parseAsync(bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength), "").then((r) => r.scene.traverse((o) => {
    if (!o.isMesh) return; const map = o.material.map; map.anisotropy = 8; const geo = prep(o.geometry.index ? o.geometry.toNonIndexed() : o.geometry); if (geo.attributes.fdim) geo.attributes.fdim.array.fill(0);
    const m = new THREE.Mesh(geo, paper({ map, side: THREE.DoubleSide })); m.castShadow = cast; m.receiveShadow = true; g.add(m);
  })));
  return g;
};
