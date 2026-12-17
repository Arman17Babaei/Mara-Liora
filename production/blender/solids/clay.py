"""Audit shape without pigment from a second viewpoint."""

import bpy as b
from pathlib import Path
from mathutils import Vector

s = b.context.scene
s.cycles.samples = 3
m = b.data.materials.new("Unpainted stone")
m.use_nodes = True
n = m.node_tree.nodes
link = m.node_tree.links.new
e = n.new("ShaderNodeEmission")
op = n.new("ShaderNodeVectorMath")
op.operation = "DOT_PRODUCT"
op.inputs[1].default_value = (-0.43, -0.62, 0.65)
link(n.new("ShaderNodeNewGeometry").outputs["Normal"], op.inputs[0])
gain = n.new("ShaderNodeMath")
gain.operation = "MULTIPLY_ADD"
gain.inputs[1].default_value = 0.67
gain.inputs[2].default_value = 0.18
link(op.outputs["Value"], gain.inputs[0])
link(gain.outputs[0], e.inputs[0])
link(e.outputs[0], n.get("Material Output").inputs[0])
s.view_layers[0].material_override = m
for f in (1, 145, 265, 378, 337):
    s.frame_set(f)
    c = s.camera
    c.animation_data_clear()
    c.data.animation_data_clear()
    pivot = Vector((0, 0, 0))
    c.location = (4, -12, 1.9)
    c.rotation_euler = (pivot - c.location).to_track_quat("-Z", "Y").to_euler()
    c.data.ortho_scale *= 1.24
    s.render.filepath = str(Path(f"work/clay{f}.png").resolve())
    b.ops.render.render(write_still=True)
