"""Build the opening from the repository root with Blender 4.3."""

import bpy as b, math, random
from math import sin, cos, pi
from mathutils import Vector
from pathlib import Path

b.ops.wm.read_factory_settings(use_empty=True)
s = b.context.scene
s.render.engine = "CYCLES"
s.cycles.use_denoising = False
s.cycles.max_bounces = 0
s.render.use_persistent_data = True
s.render.resolution_percentage = 100
s.render.fps = 24
s.frame_end = 432
s.view_settings.view_transform = "Standard"
random.seed(17)


def material(name):
    m = b.data.materials.new(name)
    m.use_nodes = True
    n = m.node_tree.nodes
    e = n.new("ShaderNodeEmission")
    link = m.node_tree.links.new
    link(e.outputs[0], n.get("Material Output").inputs[0])
    return m, n, e, link


paint, n, e, link = material("Amber rim | violet shade")
a = n.new("ShaderNodeVertexColor")
a.layer_name = "Pigment"
link(a.outputs[0], e.inputs[0])


def obj(name, data, parent, pos):
    o = b.data.objects.new(name, data)
    group.objects.link(o)
    o.parent = parent
    o.location = pos
    return o


def empty(name, parent=None, pos=(0, 0, 0)):
    return obj(name, None, parent, pos)


def keys(o, path, i, *pairs):
    for f, v in pairs:
        getattr(o, path)[i] = v
        o.keyframe_insert(data_path=path, index=i, frame=f)


def turn(o, *pairs, i=1):
    keys(o, "rotation_euler", i, *pairs)


def move(o, i, *pairs):
    keys(o, "location", i, *pairs)


def stage(name, x):
    global group
    group = b.data.collections.new(name)
    s.collection.children.link(group)
    return empty(name, None, (x, 0, 0))


def shot(root, f, w, z=0, end=None, x=0):
    d = b.data.cameras.new(root.name)
    d.type = "ORTHO"
    d.ortho_scale = w
    c = obj(root.name + " camera", d, root, (x, -12, z))
    c.rotation_euler.x = pi / 2
    marker = s.timeline_markers.new(root.name, frame=f)
    marker.camera = c
    if end:
        d.keyframe_insert("ortho_scale", frame=f)
        d.ortho_scale = end[1]
        d.keyframe_insert("ortho_scale", frame=end[0])
    if f == 1:
        s.camera = c


def mesh(p, name, pos, v, faces, col):
    m = b.data.meshes.new(name)
    m.from_pydata(v, [], faces)
    o = obj(name, m, p, pos)
    if isinstance(col, str):
        m.materials.append(paint)
        attr = m.color_attributes.new(
            name="Pigment", type="FLOAT_COLOR", domain="POINT"
        )
        rgb = [(int(col[j : j + 2], 16) / 255) ** 2.2 for j in (0, 2, 4)]
        for pt, c in zip(m.vertices, attr.data):
            x, y, z = pt.normal
            k = max(0, -0.55 * x - 0.62 * y + 0.55 * z)
            rim = max(0, -0.84 * x + 0.54 * z) ** 6
            c.color = (
                *(
                    rgb[j] * (0.38 + 0.78 * k)
                    + (0.014, 0.004, 0.021)[j]
                    + rim * (0.85, 0.29, 0.055)[j]
                    for j in range(3)
                ),
                1,
            )
        for face in m.polygons:
            face.use_smooth = True
    else:
        m.materials.append(col)
    return o


def rings(p, name, pos, rows, col, N=24):
    v = [
        (rx * cos(i * 2 * pi / N), y + ry * sin(i * 2 * pi / N), z)
        for z, rx, ry, y in rows
        for i in range(N)
    ]
    faces = [
        (j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i)
        for j in range(len(rows) - 1)
        for i in range(N)
    ]
    return mesh(p, name, pos, v, faces, col)


def oval(p, pos, r, col, name="oval", N=16):
    return rings(
        p,
        name,
        pos,
        [
            (r[2] * sin(t), r[0] * cos(t), r[1] * cos(t), 0)
            for t in [(i / 10 - 0.5) * pi for i in range(11)]
        ],
        col,
        N,
    )


def line(p, pts, r, col, name="stroke"):
    v = []
    faces = []
    for j, pt in enumerate(pts):
        d = (
            Vector(pts[min(j + 1, len(pts) - 1)]) - Vector(pts[max(0, j - 1)])
        ).normalized()
        u = d.orthogonal().normalized()
        q = d.cross(u)
        radius = r[j] if isinstance(r, list) else r
        for i in range(10):
            t = i * pi / 5
            v.append(Vector(pt) + radius * (cos(t) * u + sin(t) * q))
            if j:
                k = (j - 1) * 10 + i
                l = (j - 1) * 10 + (i + 1) % 10
                faces.append((k, l, l + 10, k + 10))
    return mesh(p, name, (0, 0, 0), v, faces, col)


gold = "edab43"
cream = "ffdfa5"
wine = "941734"
hair = "421923"
ink = "23101c"
skin = "e69060"
olive = "747033"
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from model import build

s.cycles.samples = 4
s.render.filter_size = 0.85
s.render.resolution_x = 960
s.render.resolution_y = 540
s.render.filepath = "//solid/"
folder = Path("work/maps")


def surface(index):
    mat, n, shader, link = material("Paint and directional fill " + str(index))
    tex = n.new("ShaderNodeTexImage")
    tex.image = b.data.images.load(str((folder / f"paint{index}.png").resolve()))
    tex.image.pack()
    link(tex.outputs[0], shader.inputs[0])
    geo = n.new("ShaderNodeNewGeometry")
    dot = n.new("ShaderNodeVectorMath")
    dot.operation = "DOT_PRODUCT"
    link(geo.outputs["Normal"], dot.inputs[0])
    dot.inputs[1].default_value = (-0.63, -0.44, 0.64)
    gain = n.new("ShaderNodeMath")
    gain.operation = "MULTIPLY_ADD"
    gain.inputs[1].default_value = 0.22
    gain.inputs[2].default_value = 0.92
    link(dot.outputs["Value"], gain.inputs[0])
    link(gain.outputs[0], shader.inputs[1])
    return mat


def sculpt(x, t, index):
    # Local bridge, tip, lips, eye sockets and brow planes.
    def g(cx, ct, w, h):
        return math.exp(-(((x - cx) / w) ** 2) - ((t - ct) / h) ** 2)

    if index == 4:
        x -= 12
    return (
        14 * g(415, 129, 8, 27)
        + 11 * g(415, 144, 11, 7)
        + 5 * g(406, 165, 21, 6)
        + 7 * g(405, 182, 21, 9)
        + sum(5 * g(u, 111, 19, 7) - 7 * g(u, 129, 14, 9) for u in (390, 436))
    )


def loft(parent, part, crop, uvbox, mat, index):
    name, y, r, rows, kind, rig = part
    a, t0, c, t1 = crop
    u, v, w, h = uvbox
    ox = sum(rows[0][1:]) / 2
    oz = rows[0][0]
    vertices = []
    faces = []
    coords = []
    n = 64 if kind == "face" else 24
    count = 0
    for j, (z, l, right) in enumerate(rows):
        steps = (
            1
            if not j
            else max(1, math.ceil((z - rows[j - 1][0]) / (2 if kind == "face" else 26)))
        )
        for k in range(1, steps + 1):
            t, left, end = [
                p + (q - p) * k / steps for p, q in zip(rows[j - 1], rows[j])
            ]
            radius = max(0.04, (end - left) * 0.5)
            center = (end + left) * 0.5
            for i in range(n):
                theta = 2 * pi * i / n
                dx = cos(theta)
                dy = sin(theta)
                if kind in ("square", "floor"):
                    f = max(abs(dx), abs(dy))
                    dx /= f
                    dy /= f
                x = center + radius * dx
                depth = r * dy
                if kind == "floor":
                    depth -= (t - oz) * 1.33
                if kind == "vault":
                    depth -= 0.00044 * (x - 400) ** 2
                if kind in ("round", "face"):
                    depth *= min(1, max(0.02, radius / r))
                if kind == "face" and dy < 0:
                    depth -= sculpt(x, t + (20 if index == 4 else 0), index) * (-dy)
                vertices.append(((x - ox) / 80, depth / 80, (oz - t) / 80))
                coords.append(
                    (
                        u + w * (x / 800 - a) / max(c - a, 0.0001),
                        1 - v - h * (t / 450 - t0) / max(t1 - t0, 0.0001),
                    )
                )
                if count:
                    q = count * n + i
                    k2 = count * n + (i + 1) % n
                    faces.append((q, k2, k2 - n, q - n))
            count += 1
    faces.extend([tuple(range(n)), tuple(reversed(range((count - 1) * n, count * n)))])
    o = mesh(
        parent, name, ((ox - 400) / 80, y / 80, (225 - oz) / 80), vertices, faces, mat
    )
    uv = o.data.uv_layers.new()
    for loop in o.data.loops:
        uv.data[loop.index].uv = coords[loop.vertex_index]
    for poly in o.data.polygons:
        poly.use_smooth = kind not in ("floor", "square") and len(poly.vertices) == 4
    return o


def assemble(index, name, x, start, stop):
    root = stage(name, x)
    shot(root, start, 10, 0, (stop, [8.7, 9.52, 9.81, 9.52][index - 1]))
    mat = surface(index)
    groups = {}
    crops = np.load(folder / f"{index}.npy")
    offsets = np.load(folder / f"offset{index}.npy")
    for part_id, (part, crop, box) in enumerate(
        zip(build(index), crops, offsets, strict=True)
    ):
        rig = part[-1]
        if rig and rig not in groups:
            groups[rig] = empty(rig, root)
        o = loft(groups.get(rig, root), part, crop, box, mat, index)
        o.pass_index = part_id + 1
    mid = (start + stop) // 2
    for rig, o in groups.items():
        pivot = sum((c.location for c in o.children), Vector()) / len(o.children)
        for child in o.children:
            child.location -= pivot
        o.location = pivot
        if rig == "Head" and index == 3:
            turn(o, (265, 0), (284, -0.014), (291, 0.066), (336, 0.032))
            turn(o, (265, 0), (283, 0.025), (291, -0.082), (336, 0.085), i=0)
            move(o, 2, (265, pivot.z), (288, pivot.z + 0.077), (335, pivot.z - 0.041))
        elif rig in ("Grip", "Receive"):
            delta = -0.065 if rig == "Grip" else 0.018
            move(
                o,
                2,
                (265, pivot.z),
                (285, pivot.z + delta),
                (290, pivot.z + delta + 0.04),
                (336, pivot.z + delta),
            )
        elif rig.startswith("Transit"):
            move(o, 0, (start, pivot.x), (stop, pivot.x + 0.24))
            move(o, 2, (start, pivot.z), (stop, pivot.z - 0.1))
        elif rig == "Water":
            move(
                o,
                2,
                *[(f, pivot.z + 0.022 * sin((f - 1) * 0.39)) for f in range(1, 151, 3)],
            )
        else:
            amount = {
                "Head": 0.039,
                "Breath": 0.012,
                "Wind": 0.004,
                "Banners": 0.005,
            }.get(rig, random.uniform(-0.041, 0.041))
            turn(
                o,
                (start, 0),
                (mid + random.randint(-8, 8), amount),
                (stop, -amount * 0.37),
            )
            if rig == "Head":
                turn(o, (start, 0), (stop, -0.087), i=2)
    return root


city = assemble(1, "L02 | evening flight", 0, 1, 144)
move(s.camera, 0, (1, 0), (144, 0.6))
move(s.camera, 2, (1, 0), (144, 0.32))
for j in range(7):
    bird = empty("Swift", city, (0, -4, j * 0.09 + 1.32))
    move(bird, 0, (1, -5 + j * 0.43), (144, 2 + j * 0.45))
    move(
        bird,
        2,
        *[(f, 1.42 + j * 0.105 + 0.22 * sin(f * 0.043 + j)) for f in range(1, 154, 8)],
    )
    oval(bird, (0, 0, 0), (0.09, 0.03, 0.024), ink)
    for side in (-1, 1):
        wing = line(
            bird,
            [(0, 0, 0), (-0.035, 0.09 * side, 0.11), (-0.14, 0.18 * side, 0.15)],
            [0.018, 0.034, 0.001],
            ink,
        )
        turn(
            wing, *[(f, side * sin(f * 0.48 + j) * 1.12) for f in range(1, 150, 3)], i=0
        )
hall = assemble(2, "L01A | welcome", 30, 145, 264)
mara = assemble(3, "C01 | offering", 120, 265, 336)
drop = oval(mara, (0.94, -2.62, -2.04), (0.028, 0.026, 0.057), "f5a733", "Plant juice")
keys(drop, "scale", 2, (265, 0), (295, 0), (300, 1), (311, 1), (312, 0))
move(drop, 2, (300, -2.04), (311, -2.58))
liora = assemble(4, "C02 | witness", 150, 378, 432)
# A single renewal envelope drives both P03 instances.
glow, n, e, link = material("P03 | renewal")
e.inputs[0].default_value = (1, 0.39, 0.083, 1)
for f, k in [(265, 0.28), (319, 0.28), (335, 2.4), (401, 2.4), (424, 0.28)]:
    e.inputs[1].default_value = k
    e.inputs[1].keyframe_insert("default_value", frame=f)


def mark(p, pos):
    outline = [
        (-0.09, -0.145),
        (-0.13, -0.08),
        (-0.123, 0.013),
        (-0.06, 0.12),
        (0.068, 0.27),
        (0.055, 0.122),
        (0.093, 0.047),
        (0.065, 0.022),
        (0.096, -0.026),
        (0.073, -0.044),
        (0.075, -0.084),
        (0.01, -0.14),
    ]
    return mesh(
        p,
        "P03 • right inner wrist",
        pos,
        [(0, -0.018, 0)] + [(x, 0, z) for x, z in outline],
        [(0, i + 1, (i + 1) % len(outline) + 1) for i in range(len(outline))],
        glow,
    )


for j in range(2):
    root = stage(["Mara | right", "Liora | right"][j], 60 + j * 30)
    for f in ([337, 362] if not j else [354, 370]):
        shot(root, f, 2.48, 0, (f + 8, 2.42))
    for i in range(-3, 4):
        oval(
            root,
            (i * 0.69, 1.3, 0),
            (0.46, 0.5, 2.1),
            wine if i % 2 else olive,
            "Drapery",
        )
    arm = empty("Supination", root)
    turn(arm, (337, 0.9), (377, 0.97))
    move(arm, 2, (337, -0.03), (377, 0.015))
    rings(
        arm,
        "Palm to cuff",
        (0, 0, 0),
        [
            (-2, 0.53, 0.42, 0),
            (-0.45, 0.39, 0.34, 0),
            (0.34, 0.354, 0.31, 0),
            (0.63, 0.49, 0.33, 0),
            (2, 0.6, 0.35, 0),
        ],
        skin,
    )
    mark(arm, (0, -0.342, 0))
    for z in [0.37, 0.412]:
        line(
            arm,
            [
                (-0.29, -0.19, z),
                (-0.1, -0.307, z - 0.04),
                (0.13, -0.30, z),
                (0.29, -0.19, z + 0.04),
            ],
            [0.002, 0.008, 0.007, 0.001],
            "a54a37",
        )
    for i in range(5):
        oval(
            arm,
            (0, 0, -0.61 - i * 0.195),
            (0.54 + 0.055 * i, 0.49 + 0.04 * i, 0.19),
            [wine, cream][j],
            "Cuff",
        )
    for z in [-0.61, -0.69, -1.02]:
        oval(
            arm,
            (0, 0, z),
            (0.59 if z > -0.8 else 0.69, 0.52 if z > -0.8 else 0.59, 0.024),
            [gold, olive][j],
        )


editor = s.sequence_editor_create()
editor.sequences.new_sound(
    "S01 | temporary mix", str(Path("work/score.wav").resolve()), 1, 1
)
b.ops.file.pack_all()
for area in b.context.screen.areas:
    if area.type == "VIEW_3D":
        area.spaces.active.region_3d.view_perspective = "CAMERA"
        area.spaces.active.overlay.show_overlays = False
b.ops.wm.save_as_mainfile(
    filepath=str(Path("work/S01_v02.blend").resolve()), compress=True
)
