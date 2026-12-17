"""Publish animated collections to the asset browser and verify packed dependencies."""

import bpy
import numpy as np
from pathlib import Path

s = bpy.context.scene
s.frame_set(1)
for col in bpy.data.collections:
    col.asset_mark()
    root = next(o for o in col.objects if o.parent is None)
    col.instance_offset = root.location
    col.asset_data.description = (
        f"The First Promise, S01 • {col.name}. Camera-specific animated set."
    )
    col.asset_data.tags.new("The First Promise")
    meshes = [o for o in col.objects if o.type == "MESH"]
    assert meshes and all(
        np.ptp(np.array(o.bound_box), axis=0).min() > 0 for o in meshes
    ), col.name
    print(
        col.name,
        len(meshes),
        "meshes",
        sum(len(o.data.polygons) for o in meshes),
        "faces",
    )
for area in bpy.context.screen.areas:
    if area.type == "VIEW_3D":
        sh = area.spaces.active.shading
        sh.type = "SOLID"
        sh.light = "FLAT"
        sh.color_type = "TEXTURE"
        for mat in bpy.data.materials:
            if mat.use_nodes:
                for node in mat.node_tree.nodes:
                    if node.type == "TEX_IMAGE":
                        mat.node_tree.nodes.active = node
assert len([i for i in bpy.data.images if i.source == "FILE" and i.packed_file]) == 4
bpy.ops.wm.save_as_mainfile(
    filepath=str(Path("work/Promise.blend").resolve()), compress=True
)
