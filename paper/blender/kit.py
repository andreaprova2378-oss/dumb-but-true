"""Object workshop: model in Blender (headless, `pip install bpy`), paint with procedural wood/stone/cloth, bake colour x soft shadow into one texture, export a GLB for the film engine.
Whole films are NOT rendered here (Cycles on 2 CPUs: 10+ s a frame)."""
import bpy, math, os, random, numpy as np
from mathutils import Vector as Ve
def start(): bpy.ops.wm.read_factory_settings(use_empty=True); random.seed(4)
def srgb(h): return tuple(((int(h[i:i+2], 16) / 255 + 0.055) / 1.055) ** 2.4 if int(h[i:i+2], 16) > 10 else int(h[i:i+2], 16) / 255 / 12.92 for i in (1, 3, 5)) + (1,)
def mat(name, a, b=None, scale=(1, 1, 1), noise=6, planks=0, axis="z", gap="#2a1812"):
    """painted surface: colour a drifting to b along stretched noise; planks = board height in metres, each board its own tone, dark gap between"""
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; p = next(x for x in n if x.type == "BSDF_PRINCIPLED"); p.inputs["Roughness"].default_value = 1
    g = n.new("ShaderNodeNewGeometry"); mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = scale; l.new(g.outputs["Position"], mp.inputs["Vector"])
    t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = noise; t.inputs["Detail"].default_value = 5; l.new(mp.outputs["Vector"], t.inputs["Vector"])
    r = n.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = 0.38, 0.62; r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = srgb(a), srgb(b or a); l.new(t.outputs[0], r.inputs[0]); out = r.outputs[0]
    if planks:
        s = n.new("ShaderNodeSeparateXYZ"); l.new(g.outputs["Position"], s.inputs[0]); d = n.new("ShaderNodeMath"); d.operation = "DIVIDE"; d.inputs[1].default_value = planks; l.new(s.outputs[axis.upper()], d.inputs[0])
        f = n.new("ShaderNodeMath"); f.operation = "FLOOR"; l.new(d.outputs[0], f.inputs[0]); w = n.new("ShaderNodeTexWhiteNoise"); w.noise_dimensions = "1D"; l.new(f.outputs[0], w.inputs["W"])
        h = n.new("ShaderNodeHueSaturation"); mr = n.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = 0.72, 1.2; l.new(w.outputs["Value"], mr.inputs["Value"]); l.new(mr.outputs[0], h.inputs["Value"]); l.new(out, h.inputs["Color"])
        q = n.new("ShaderNodeMath"); q.operation = "FRACT"; l.new(d.outputs[0], q.inputs[0]); c = n.new("ShaderNodeMath"); c.operation = "LESS_THAN"; c.inputs[1].default_value = 0.13; l.new(q.outputs[0], c.inputs[0])
        x = n.new("ShaderNodeMix"); x.data_type = "RGBA"; l.new(c.outputs[0], x.inputs["Factor"]); l.new(h.outputs[0], x.inputs["A"]); x.inputs["B"].default_value = srgb(gap); out = x.outputs["Result"]
        x.inputs[6].default_value = (1, 1, 1, 1); l.new(h.outputs[0], x.inputs[6]); x.inputs[7].default_value = srgb(gap); out = x.outputs[2]
    l.new(out, p.inputs["Base Color"]); return m
def mesh(name, verts, faces, m, smooth=True, solid=0, bevel=0):
    d = bpy.data.meshes.new(name); d.from_pydata(verts, [], faces); d.update(); o = bpy.data.objects.new(name, d); bpy.context.collection.objects.link(o); d.materials.append(m)
    for f in d.polygons: f.use_smooth = smooth
    if solid: k = o.modifiers.new("s", "SOLIDIFY"); k.thickness = solid; k.offset = 0
    if bevel: k = o.modifiers.new("b", "BEVEL"); k.width = bevel; k.segments = 2; k.limit_method = "ANGLE"
    return o
def grid(name, f, nu, nv, m, **k): return mesh(name, [f(u / nu, v / nv) for u in range(nu + 1) for v in range(nv + 1)], [(u * (nv + 1) + v, (u + 1) * (nv + 1) + v, (u + 1) * (nv + 1) + v + 1, u * (nv + 1) + v + 1) for u in range(nu) for v in range(nv)], m, **k)
def box(c, s, m, rot=(0, 0, 0), bevel=0.02):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c, rotation=rot); o = bpy.context.object; o.scale = s; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(m); k = o.modifiers.new("b", "BEVEL"); k.width = min(bevel, min(s) * 0.4); k.segments = 2; return o
def rod(a, b, r, m, r2=None, n=10):
    a, b = Ve(a), Ve(b); d = b - a; bpy.ops.mesh.primitive_cone_add(vertices=n, radius1=r, radius2=r if r2 is None else r2, depth=d.length, location=(a + b) / 2, rotation=d.to_track_quat("Z", "Y").to_euler()); o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def rope(pts, r, m):
    c = bpy.data.curves.new("rope", "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; c.bevel_resolution = 1; s = c.splines.new("POLY"); s.points.add(len(pts) - 1)
    for q, p in zip(s.points, pts): q.co = (*p, 1)
    o = bpy.data.objects.new("rope", c); bpy.context.collection.objects.link(o); c.materials.append(m); return o
def bake(out, size=2048, ao=0.75, samples=24, png=None):
    """join everything, unwrap, bake colour and ambient shadow, save <out>.glb"""
    for o in list(bpy.context.scene.objects): o.select_set(o.type in ("MESH", "CURVE")); 
    bpy.context.view_layer.objects.active = next(o for o in bpy.context.selected_objects); bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); o = bpy.context.object; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=0.0015); bpy.ops.object.mode_set(mode="OBJECT")
    s = bpy.context.scene; s.render.engine = "CYCLES"; s.cycles.samples = samples; s.render.bake.margin = 6; s.world = s.world or bpy.data.worlds.new("w"); s.world.light_settings.distance = 1.2; px = []
    for kind in ("DIFFUSE", "AO"):
        im = bpy.data.images.new(kind, size, size); im.colorspace_settings.name = "sRGB" if kind == "DIFFUSE" else "Non-Color"
        for m in o.data.materials: t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.image = im; m.node_tree.nodes.active = t
        s.cycles.samples = 4 if kind == "DIFFUSE" else samples; bpy.ops.object.bake(type=kind, **({"pass_filter": {"COLOR"}} if kind == "DIFFUSE" else {})); a = np.empty(size * size * 4, np.float32); im.pixels.foreach_get(a); px.append(a.reshape(-1, 4))
    c = px[0]; k = 1 - ao * (1 - px[1][:, :1]); c[:, :3] *= k * np.array([1, 1, 1]) + (1 - k) * np.array([0.30, 0.20, 0.50]) # shadows go blue-violet like Rick, never brown or grey
    im = bpy.data.images.new("baked", size, size); im.pixels.foreach_set(c.reshape(-1)); im.file_format = "JPEG"; im.filepath_raw = out + ".jpg"; im.save()
    m = bpy.data.materials.new("baked"); m.use_nodes = True; t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(out + ".jpg"); m.node_tree.links.new(t.outputs[0], next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Base Color"])
    o.data.materials.clear(); o.data.materials.append(m); 
    for f in o.data.polygons: f.material_index = 0
    bpy.ops.export_scene.gltf(filepath=out + ".glb", export_format="GLB", use_selection=True, export_image_format="JPEG", export_jpeg_quality=88); os.remove(out + ".jpg"); print("baked", out, len(o.data.polygons), "faces", os.path.getsize(out + ".glb") // 1024, "KB")
