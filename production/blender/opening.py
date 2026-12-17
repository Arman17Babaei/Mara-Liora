"""Build the opening from the repository root with Blender 4.3."""

import bpy as b, math, random
from math import sin, cos, pi
from mathutils import Vector
from pathlib import Path

b.ops.wm.read_factory_settings(use_empty=True)
s = b.context.scene
s.render.engine = "CYCLES"
s.cycles.samples = 2
s.cycles.use_denoising = False
s.cycles.max_bounces = 0
s.render.use_persistent_data = True
s.render.resolution_x = 768
s.render.resolution_y = 432
s.render.resolution_percentage = 100
s.render.fps = 24
s.frame_end = 432
s.view_settings.view_transform = "Standard"
s.render.filepath = "//frames/"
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


def plate(root, pattern, w, x=0, z=0):
    m, n, e, link = material(pattern)
    t = n.new("ShaderNodeTexImage")
    t.image = b.data.images.load(str(next(Path("production/shots").glob(pattern))))
    t.image.pack()
    link(t.outputs[0], e.inputs[0])
    h = w * 9 / 16
    o = mesh(
        root,
        "Painted cyclorama",
        (x, 5, z),
        [
            (-w / 2, 0, -h / 2),
            (w / 2, 0, -h / 2),
            (w / 2, 0, h / 2),
            (-w / 2, 0, h / 2),
        ],
        [(0, 1, 2, 3)],
        m,
    )
    uv = o.data.uv_layers.new()
    for a, v in zip(uv.data, [(0, 0), (1, 0), (1, 1), (0, 1)]):
        a.uv = v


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
city = stage("L02 | evening flight", 0)
plate(city, "S01-B01*/*png", 10)
shot(city, 1, 9.95, 0, (144, 8.35))
move(s.camera, 0, (1, 0), (144, 0.76))
move(s.camera, 2, (1, 0), (144, 0.43))
for j in range(7):
    bird = empty("Swift", city, (0, -1, j * 0.09 + 1.32))
    move(bird, 0, (1, -5 + j * 0.43), (144, 2 + j * 0.45))
    move(
        bird,
        2,
        *[(f, 1.42 + j * 0.105 + 0.22 * sin(f * 0.043 + j)) for f in range(1, 154, 8)]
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
hall = stage("L01A | welcome", 30)
plate(hall, "S01-B02*/*png", 10)
shot(hall, 145, 9.98, 0, (264, 9.58))


def petals(root, start, end):
    for i in range(34):
        x = random.uniform(-5, 5)
        if abs(x) < 1.1:
            continue
        z = random.uniform(-2, 5)
        o = oval(
            root,
            (x, -2, z),
            (0.054, 0.012, 0.024),
            random.choice(["ff7863", gold, "ffd699"]),
            "Petal",
            8,
        )
        move(o, 2, (start, z), (end, z - 3.1))
        move(
            o,
            0,
            *[(f, x + 0.34 * sin(i + f * 0.06)) for f in range(start, end + 20, 15)]
        )
        turn(o, (start, i), (end, i + 9))
        turn(o, (start, 0), (end, 14), i=0)


petals(city, 1, 144)
petals(hall, 145, 264)
clock = empty("P02 | eight", hall, (4.10, -1, 1.52))
clock.scale.x = 0.81
oval(clock, (0, 0.07, 0), (0.46, 0.045, 0.45), "f2be80", "Dial")
for tick in range(12):
    a = tick * pi / 6
    line(
        clock,
        [(r * sin(a), -0.018, r * cos(a)) for r in (0.341, 0.412)],
        0.014 if tick % 3 else 0.022,
        ink,
    )
for length, angle in [(0.37, -0.075), (0.26, -2 * pi / 3)]:
    hand = line(clock, [(0, 0, 0), (0, 0, length)], [0.026, 0.009], ink)
    turn(hand, (145, angle), (264, 0 if length > 0.3 else angle))
oval(clock, (0, -0.04, 0), (0.045, 0.03, 0.045), gold)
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
    plate(root, "S01-B02*/*png", 22, 4, 0)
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


def portrait(li):
    root = stage("C02 | witness" if li else "C01 | offering", 150 if li else 120)
    start = 378 if li else 265
    stop = 432 if li else 336
    shot(root, start, 4.7 if li else 5.6, 0, (stop, 4.32 if li else 5.46))
    plate(root, "S01-B02*/*png", 14, 3 if li else 0, -2.36)
    body = empty("Breath", root)
    move(
        body,
        2,
        (start, 0),
        (start + 19, 0.035),
        (start + 28, 0.09 if not li else 0.05),
        (stop, -0.025),
    )
    coat = olive if li else wine
    rings(
        body,
        "Bodice",
        (0, 0, 0),
        [
            (-2, 0.71, 0.43, 0),
            (-0.95, 0.74, 0.43, 0),
            (-0.53, 0.91, 0.47, 0),
            (-0.27, 0.85, 0.39, 0),
            (-0.11, 0.36, 0.33, 0),
        ],
        coat,
    )
    oval(body, (0, 0, -0.04), (0.246, 0.24, 0.51), skin)
    if li:
        line(
            body,
            [(0, -0.24, -0.135), (0, -0.42, -0.49), (0, -0.49, -1.7)],
            [0.18, 0.19, 0.23],
            cream,
        )
    for i in range(3):
        z = -0.12 - i * 0.093
        line(
            body,
            [
                (-0.5, 0, z),
                (-0.38, -0.31, z - 0.04),
                (0, -0.49, z - 0.26),
                (0.34, -0.38, z - 0.12),
                (0.47, 0, z),
            ],
            [0.085, 0.11, 0.08, 0.105, 0.07],
            olive if li else cream,
        )
    if not li:
        line(
            body,
            [(0.52, 0, -0.18), (0.56, -0.39, -0.35), (0.57, -0.48, -1.65)],
            0.141,
            cream,
        )
        oval(body, (0.55, -0.535, -0.39), (0.101, 0.04, 0.103), gold)
    head = empty("Gaze", body, (0, -0.07, 0.59))
    turn(
        head,
        (start, -0.16 if li else 0.046),
        (start + 21, -0.076 if li else 0.105),
        (start + 26, -0.04 if li else -0.057),
        (stop, -0.093 if li else 0.13),
    )
    turn(
        head,
        (start, -0.04 if li else 0.11),
        (start + 24, -0.12 if li else 0.24),
        (stop, -0.06 if li else 0.32),
        i=0,
    )
    head.rotation_euler.z = -0.22 if li else 0.1
    rings(
        head,
        "Jaw and cheek planes",
        (0, 0, 0),
        [
            (-0.515, 0.113, 0.144, -0.172),
            (-0.434, 0.233, 0.237, -0.095),
            (-0.252, 0.354, 0.31, -0.049),
            (-0.101, 0.418, 0.37, -0.014),
            (0.12, 0.43, 0.383, 0),
            (0.36, 0.386, 0.34, 0),
            (0.52, 0.246, 0.25, 0),
            (0.57, 0.01, 0.01, 0),
        ],
        skin,
        36,
    )
    oval(head, (0, 0.184, 0.153), (0.512, 0.42, 0.55), hair)
    oval(head, (-0.29, 0.34, 0.47 if not li else -0.35), (0.37, 0.33, 0.36), hair)
    for j in range(5):
        x = -0.412 - 0.016 * j
        line(
            head,
            [
                (x, -0.21, 0.294),
                (x - 0.07, -0.195, 0.078),
                (x + 0.012, -0.19, -0.12),
                (x - 0.056, -0.135, -0.226),
                (x + 0.01, -0.154, -0.4),
            ],
            [0.035, 0.034, 0.022, 0.018, 0.002],
            hair if li or j % 2 else "b78364",
        )
    if not li:
        for z in [0.157, 0.19]:
            line(
                head,
                [(-0.15, -0.351, z), (0, -0.383, z - 0.014), (0.14, -0.354, z)],
                [0.001, 0.005, 0.001],
                "ad573d",
            )
    for side in (-1, 1):
        d = side
        oval(head, (d * 0.405, 0, -0.129), (0.079, 0.067, 0.145), skin)
        oval(head, (d * 0.435, -0.07, -0.26), (0.027, 0.03, 0.055), gold)
        for j in range(7):
            z = j * 0.045
            line(
                head,
                [
                    (0.11, -0.342, 0.358 + z * 0.83),
                    (0.25 * d, -0.335, 0.28 + z),
                    (0.416 * d, -0.225, 0.17 + z),
                    (0.47 * d, -0.125, 0.02 + z),
                    (0.425 * d, -0.09, -0.108 + z),
                    (0.51 * d, 0.06, -0.34 + z),
                ],
                [0.052, 0.085, 0.074, 0.071, 0.047, 0.004],
                ["4c2020", "69291d", "37181b"][j % 3],
            )
        eye = empty("Blink", head, (d * 0.173, -0.361, -0.068))
        eye.rotation_euler.z = 0.35 * d
        oval(eye, (0, 0, 0), (0.121, 0.037, 0.052), "ffe2b7")
        dx = -0.038 if li else -0.009
        oval(eye, (dx, -0.034, 0.009 if li else -0.012), (0.046, 0.015, 0.045), ink)
        oval(eye, (dx - 0.015, -0.05, 0.017), (0.011, 0.005, 0.01), "fffceb")
        line(
            eye,
            [
                (-0.114 * d, -0.012, -0.007),
                (-0.05 * d, -0.036, 0.041),
                (0.042 * d, -0.037, 0.053),
                (0.144 * d, -0.016, 0.031),
            ],
            [0.004, 0.012, 0.017, 0.002],
            ink,
        )
        keys(
            eye,
            "scale",
            2,
            (start, 1),
            (start + 17, 1),
            (start + 21, 0.065),
            (start + 25, 1 if li else 0.08),
            (stop, 1 if li else 0.31),
        )
        brow = line(
            head,
            [
                (-0.126 * d, -0.036, 0),
                (0.028 * d, -0.008, 0.043),
                (0.12 * d, 0.046, 0.017),
            ],
            [0.014, 0.028, 0.004],
            hair,
        )
        brow.location = (d * 0.178, -0.365, 0.044)
        turn(
            brow,
            (start, 0),
            (start + 23, d * (0.04 if li else 0.44)),
            (stop, d * (0 if li else 0.32)),
        )
        if not li:
            line(
                head,
                [(d * 0.22, -0.336, -0.157), (d * 0.32, -0.269, -0.134)],
                [0.007, 0.001],
                "9d4439",
            )
    rings(
        head,
        "Nose",
        (0, -0.365, -0.106),
        [
            (-0.125, 0.023, 0.023, -0.026),
            (-0.095, 0.071, 0.061, -0.026),
            (-0.05, 0.048, 0.067, -0.01),
            (0.141, 0.024, 0.021, 0),
        ],
        skin,
    )
    mouth = line(
        head,
        [
            (-0.136, 0.027, 0.039),
            (-0.047, 0, 0),
            (0, -0.004, 0.006),
            (0.046, 0, 0),
            (0.135, 0.027, 0.039),
        ],
        [0.004, 0.019, 0.016, 0.018, 0.004],
        "942337",
    )
    mouth.location = (0, -0.358, -0.322)
    keys(
        mouth,
        "scale",
        2,
        (start, 0.56),
        (start + 29, 1.18 if li else -0.74),
        (stop, 1 if li else -0.44),
    )
    return root, body


mara, body = portrait(False)
for d in (-1, 1):
    line(
        body,
        [(0.72 * d, 0, -0.4), (0.985 * d, -0.24, -1.17), (0.67 * d, -0.85, -1.045)],
        [0.23, 0.26, 0.25],
        wine,
    )
    oval(body, (0.69 * d, -0.84, -1.056), (0.239, 0.24, 0.201), gold)
right = empty("Healthy right | grip", body, (-0.36, -1, -0.91))
move(right, 2, (265, -0.82), (286, -0.935), (292, -0.972), (336, -0.963))
turn(right, (265, -0.14), (288, 0.02), (336, 0.054))
line(right, [(-0.39, 0.17, -0.17), (-0.14, 0, 0.006), (0, 0, 0)], 0.135, skin)
line(
    right,
    [
        (-0.92, 0, 0.14),
        (-0.55, 0, 0.03),
        (0.23, 0, 0),
        (0.41, 0, -0.079),
        (0.603, 0, -0.067),
        (0.795, 0, 0.064),
    ],
    [0.013, 0.051, 0.056, 0.075, 0.054, 0.003],
    cream,
    "P01 | Mercy Thorn",
)
for j in range(3):
    bloom = empty("Ivory blossom", right, (-0.81 + j * 0.19, 0, 0.125 + j % 2 * 0.085))
    turn(bloom, (265, 0), (289, 0.42), (310, -0.18))
    for k in range(5):
        t = k * 2 * pi / 5
        oval(
            bloom, (0.062 * sin(t), 0, 0.062 * cos(t)), (0.038, 0.041, 0.067), cream
        ).rotation_euler.y = t
    oval(bloom, (0, -0.047, 0), (0.034, 0.024, 0.034), gold)
oval(right, (0, 0.02, 0), (0.195, 0.143, 0.156), skin)
for i in range(4):
    x = i * 0.083 - 0.115
    line(
        right,
        [(x, 0, 0.115), (x, -0.131, 0.072), (x, -0.14, -0.066), (x, -0.05, -0.092)],
        [0.044, 0.049, 0.043, 0.033],
        skin,
    )
left = empty("Scarred left | receive", body, (0.518, -1, -1.106))
turn(left, (265, 0.07), (289, -0.123), (336, -0.08))
oval(left, (0, 0, 0), (0.222, 0.151, 0.093), skin)
for i in range(4):
    y = (i - 2) * 0.059
    line(
        left,
        [(-0.04, y, 0), (-0.186, y, 0.025), (-0.32 + i * 0.019, y, 0.083)],
        [0.039, 0.038, 0.023],
        skin,
    )
line(
    left,
    [(0.093, -0.064, 0), (0.083, -0.113, 0.104), (-0.022, -0.108, 0.145)],
    [0.056, 0.042, 0.024],
    skin,
)
for j in range(3):
    line(
        left,
        [(-0.095 + j * 0.052, -0.14, 0.033), (-0.037 + j * 0.052, -0.157, -0.047)],
        0.008,
        "9f4437",
    )
basin = empty("P05 | basin", mara, (0, -1.45, -1.53))
rings(
    basin,
    "Ceramic",
    (0, 0, 0),
    [
        (-0.4, 0.51, 0.51, 0),
        (0, 0.93, 0.91, 0),
        (0.05, 0.94, 0.92, 0),
        (0.065, 0.87, 0.85, 0),
    ],
    cream,
)
drop = oval(basin, (0.373, 0.45, 0.39), (0.029, 0.032, 0.05), "df8333", "Amber sap")
move(drop, 2, (297, 0.39), (304, 0.38), (313, -0.05))
keys(drop, "scale", 2, (296, 0), (304, 1), (313, 1))
liora, body = portrait(True)
for d in (-1, 1):
    line(body, [(0.72 * d, 0, -0.38), (0.998 * d, 0, -1.56)], [0.184, 0.237], cream)
    for i in range(2):
        guest = empty(
            "C06 | applause", liora, (d * (1.34 + 0.59 * i), 1.6 + i, 0.11 + 0.22 * i)
        )
        oval(guest, (0, 0, 0), (0.295, 0.283, 0.389), ["b26441", skin][i])
        oval(guest, (0, 0.025, 0.19), (0.335, 0.303, 0.302), hair)
        oval(guest, (0, 0, -1.075), (0.558, 0.346, 0.79), [wine, "264c55"][i])
        for side in (-1, 1):
            line(
                guest,
                [
                    (side * 0.045, -0.283, 0.009),
                    (side * 0.109, -0.278, 0.036),
                    (side * 0.169, -0.244, 0.018),
                ],
                [0.006, 0.014, 0.005],
                ink,
            )
        line(
            guest,
            [(-0.107, -0.246, -0.131), (0, -0.256, -0.184), (0.107, -0.246, -0.131)],
            [0.004, 0.021, 0.004],
            wine,
        )
        oval(guest, (0, -0.273, -0.062), (0.038, 0.037, 0.057), ["b26441", skin][i])
        turn(guest, (378, -0.06 * d), (401, 0.08 * d), (432, -0.07 * d))
        for side in (-1, 1):
            arm = empty("Clap", guest, (side * 0.207, -0.42, -1))
            line(arm, [(0, 0, 0), (0, 0, 0.47)], [0.102, 0.074], cream)
            oval(arm, (0, 0, 0.553), (0.065, 0.087, 0.148), skin)
            turn(
                arm,
                *[
                    (f, side * (-0.248 if k % 2 else 0.207))
                    for k, f in enumerate(range(374 + i * 3 + d, 440, 4))
                ]
            )
s.frame_set(1)
editor = s.sequence_editor_create()
editor.sequences.new_sound(
    "S01 | temporary mix", str(Path("work/score.wav").resolve()), 1, 1
)
b.ops.file.pack_all()
for area in b.context.screen.areas:
    if area.type == "VIEW_3D":
        area.spaces.active.region_3d.view_perspective = "CAMERA"
        area.spaces.active.overlay.show_overlays = False
b.ops.wm.save_as_mainfile(filepath=str(Path("work/S01.blend").resolve()), compress=True)
