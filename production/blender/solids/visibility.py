"""Render flat object indices from Blender to identify occluded texture regions."""

import bpy as b
from pathlib import Path

s = b.context.scene
s.view_settings.view_transform = "Raw"
s.render.dither_intensity = 0
s.render.image_settings.color_depth = "16"
s.render.filter_size = 0.01
s.cycles.samples = 1
m = b.data.materials.new("Coverage")
m.use_nodes = True
n = m.node_tree.nodes
link = m.node_tree.links.new
e = n.new("ShaderNodeEmission")
op = n.new("ShaderNodeMath")
op.operation = "DIVIDE"
op.inputs[1].default_value = 65535
link(n.new("ShaderNodeObjectInfo").outputs["Object Index"], op.inputs[0])
link(op.outputs[0], e.inputs[0])
link(e.outputs[0], n.get("Material Output").inputs[0])
s.view_layers[0].material_override = m
for i, f in enumerate((1, 145, 265, 378), 1):
    s.frame_set(f)
    s.render.resolution_x, s.render.resolution_y = (1672, 941) if i < 4 else (1024, 576)
    s.render.filepath = str(Path(f"work/maps/id{i}.png").resolve())
    b.ops.render.render(write_still=True)
