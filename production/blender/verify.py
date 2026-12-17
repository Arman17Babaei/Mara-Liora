"""Run inside Blender with the packed S01 file open."""

import bpy

scene = bpy.context.scene
assert scene.render.fps == 24 and (scene.frame_start, scene.frame_end) == (1, 432)
assert sorted(m.frame for m in scene.timeline_markers) == [
    1,
    145,
    265,
    337,
    354,
    362,
    370,
    378,
]
assert all(i.packed_file for i in bpy.data.images if i.source == "FILE")
assert bpy.data.sounds[0].packed_file
for group in bpy.data.collections:
    animated = [o for o in group.objects if o.animation_data]
    assert animated, group.name
    print(group.name, len(animated), "animated objects")
for frame, name in [
    (1, "L02"),
    (145, "L01A"),
    (265, "C01"),
    (337, "Mara"),
    (354, "Liora"),
    (362, "Mara"),
    (370, "Liora"),
    (378, "C02"),
]:
    scene.frame_set(frame)
    assert scene.camera.name.startswith(name), (frame, scene.camera.name)
