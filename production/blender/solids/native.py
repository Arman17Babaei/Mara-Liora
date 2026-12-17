"""Render direct comparisons at source pixel dimensions."""

from pathlib import Path
import bpy

s = bpy.context.scene
s.cycles.samples = 6
for f in [1, 145, 265, 378]:
    s.render.resolution_x, s.render.resolution_y = (
        (1672, 941) if f != 378 else (1024, 576)
    )
    s.frame_set(f)
    s.render.filepath = str(Path(f"work/native/{f:04d}.png").resolve())
    bpy.ops.render.render(write_still=True)
