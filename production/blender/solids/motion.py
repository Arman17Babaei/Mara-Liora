"""Render only the active set per cut for the review edit."""

import bpy
from pathlib import Path

s = bpy.context.scene
s.cycles.samples = 2
s.render.resolution_percentage = 80
s.render.filepath = str(Path("work/motion").resolve()) + "/"
markers = sorted(s.timeline_markers, key=lambda m: m.frame)
for m, end in zip(markers, [a.frame for a in markers[1:]] + [433]):
    for c in bpy.data.collections:
        c.hide_render = c not in list(m.camera.users_collection)
    s.frame_start = m.frame
    s.frame_end = end - 1
    bpy.ops.render.render(animation=True)
