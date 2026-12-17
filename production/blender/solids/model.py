"""Cross sections in camera design units. Depth grows away from the viewer."""

from math import cos, sin, pi


def build(index):
    parts = []

    def solid(name, y, r, rows, kind="round", rig=""):
        parts.append((name, y, r, rows, kind, rig))

    def block(name, x, t, w, h, y, r, rig=""):
        solid(name, y, r, [(t, x, x + w), (t + h, x, x + w)], "square", rig)

    def ball(name, x, z, w, h, y, r, rig=""):
        solid(
            name,
            y,
            r,
            [
                (
                    z - h * cos(i * pi / 16),
                    x - w * sin(i * pi / 16),
                    x + w * sin(i * pi / 16),
                )
                for i in range(17)
            ],
            "round",
            rig,
        )

    def column(x, t, h, w, y):
        solid(
            "Fluted limestone",
            y,
            w,
            [
                (t, x - w * 1.35, x + w * 1.35),
                (t + 5, x - w * 1.35, x + w * 1.35),
                (t + 9, x - w, x + w),
                (t + h - 9, x - w, x + w),
                (t + h - 6, x - w * 1.22, x + w * 1.22),
                (t + h, x - w * 1.22, x + w * 1.22),
            ],
        )

    def arch(x, z, w, h, y, r):
        for d in (-1, 1):
            rows = []
            for j in range(13):
                a = j * pi / 24
                u = x + d * w
                v = x + d * w * sin(a)
                rows.append((z - h * cos(a), min(u, v), max(u, v)))
            solid("Arch springer", y, r, rows, "square")

    def witness(x, z, k, y, label="Citizen"):
        rig = f"{label} {x}"
        ball("Head", x, z, 10 * k, 12 * k, y, 10 * k, rig)
        solid(
            label,
            y,
            12 * k,
            [
                (z + a * k, x - b * k, x + b * k)
                for a, b in [(8, 6), (15, 15), (35, 18), (55, 14), (85, 19), (112, 20)]
            ],
            "round",
            rig,
        )

    if index == 1:
        # Skyline, stepped streets and canal banks
        solid("Sky vault", 770, 240, [(-50, -150, 950), (205, -150, 950)], "vault")
        solid(
            "Upper valley",
            480,
            85,
            [(138, -30, 830), (215, -30, 830), (451, -30, 830)],
            "floor",
        )
        solid(
            "Canal",
            215,
            55,
            [
                (239, 442, 607),
                (267, 431, 652),
                (291, 500, 714),
                (354, 600, 803),
                (439, 810, 861),
            ],
            "floor",
        )
        for x, t, w, h in [
            (-10, 59, 76, 108),
            (61, 58, 43, 60),
            (104, 79, 49, 59),
            (147, 93, 49, 43),
            (174, 69, 50, 59),
            (222, 99, 36, 49),
            (252, 92, 41, 53),
            (68, 119, 135, 65),
            (120, 164, 92, 47),
            (190, 150, 71, 57),
            (260, 139, 61, 57),
            (315, 167, 61, 54),
            (661, 80, 54, 76),
            (702, 68, 67, 56),
            (758, 32, 55, 87),
            (735, 207, 80, 130),
        ]:
            y = 545 - 1.6 * (t + h)
            block("Terrace", x, t, w, h, y, w * 0.29)
            solid(
                "Copper roof",
                y,
                w * 0.31,
                [(t - 6, x + 6, x + w - 6), (t + 5, x - 2, x + w + 2)],
                "square",
            )
        for x, z, w in [(78, 61, 23), (272, 100, 10), (280, 228, 27), (309, 213, 28)]:
            ball("Cupola", x, z, w, 0.73 * w, 174, w)
            solid("Drum", 175, w, [(z, x - w, x + w), (z + 32, x - w, x + w)])
        for k in range(3):
            w = 90 + k * 40
            t = [65, 116, 146][k]
            solid(
                "Sanctum tier",
                245,
                w * 0.68,
                [
                    (t - 5, 580 - w * 0.75, 580 + w * 0.75),
                    (t + 6, 580 - w, 580 + w),
                    (t + 31, 580 - w, 580 + w),
                    (t + 36, 580 - w * 0.94, 580 + w * 0.94),
                ],
            )
        for x in range(499, 672, 18):
            column(x, 78, 70, 2.4, 114)
        for side in (-1, 1):
            solid(
                "Crown crescent",
                100,
                4,
                [
                    (
                        51 - 28 * cos(a),
                        *sorted(
                            [
                                583 + side * (4 + 24 * sin(a)),
                                583 + side * (7 + 27 * sin(a)),
                            ]
                        ),
                    )
                    for a in [j * pi / 20 for j in range(21)]
                ],
            )
            for j in range(5):
                x = 582 + side * (61 + j * 9)
                block(
                    "Water stair",
                    x - 24 - j * 2,
                    149 + 14 * j,
                    49 + j * 4,
                    16,
                    104 - 16 * j,
                    14,
                    "Water",
                )
        solid(
            "Processional stair", 107, 29, [(150, 568, 596), (234, 537, 634)], "floor"
        )
        solid(
            "Belvedere",
            -12,
            54,
            [(172, 52, 58), (187, 19, 88), (208, -7, 109), (218, -9, 109)],
        )
        for x in [9, 34, 81, 101]:
            column(x, 215, 65, 4, -21)
        for x in [22, 57, 91]:
            arch(x, 242, 19, 24, -20, 6)
        for j in range(7):
            x = 186 + j * 19
            column(x, 271 - 3 * j, 47, 2, -65)
        solid(
            "Covered walk",
            -72,
            21,
            [(243, 280, 311), (252, 212, 316), (274, 164, 216), (291, 159, 180)],
            "square",
        )
        for x, z in [(473, 323), (615, 379), (404, 253)]:
            k = (z - 200) / 125
            block(
                "Tram",
                x - 19 * k,
                z - 9 * k,
                38 * k,
                18 * k,
                -135,
                12 * k,
                "Transit" + str(x),
            )
        for x, z, k in [
            (104, 296, 0.23),
            (116, 297, 0.22),
            (134, 342, 0.33),
            (151, 342, 0.31),
            (252, 300, 0.15),
            (267, 301, 0.15),
            (545, 235, 0.13),
            (472, 375, 0.22),
            (526, 393, 0.22),
            (540, 396, 0.22),
        ]:
            witness(x, z, k, -175)
        for x, z, r in [
            (27, 346, 56),
            (767, 438, 53),
            (119, 234, 19),
            (335, 288, 22),
            (394, 265, 14),
            (446, 274, 14),
            (486, 297, 14),
            (627, 350, 17),
            (676, 368, 21),
            (713, 292, 12),
            (397, 183, 17),
            (25, 164, 27),
        ]:
            block("Trunk", x - 2, z, 4, r * 1.9, -180, 3)
            for j in range(5):
                a = 2 * pi * j / 5
                ball(
                    "Canopy",
                    x + r * 0.62 * cos(a),
                    z + r * 0.6 * sin(a),
                    0.77 * r,
                    0.68 * r,
                    -207 - j,
                    r * 0.61,
                    "Wind",
                )
        for x, z, r in [(258, 349, 32), (385, 389, 55), (375, 234, 11)]:
            ball("Fountain lip", x, z, r, r * 0.29, -114, r)
            ball("Jet", x, z - r * 0.45, 2, r * 0.46, -184, 2, "Water")
    if index in (2, 3):
        wide = index == 2
        floor = 249 if wide else 264
        solid(
            "Garden horizon",
            690,
            185,
            [(-20, -100, 900), (floor + 12, -100, 900)],
            "vault",
        )
        solid("Polished nave", 410, 50, [(floor, -60, 860), (460, -60, 860)], "floor")
        if wide:
            block("East wall", 609, -10, 205, 296, 300, 35)
            block("Vault", -20, -45, 840, 56, 410, 85)
            for x1, x2, t in [
                (17, 112, 108),
                (125, 184, 153),
                (209, 275, 177),
                (275, 356, 184),
                (356, 445, 185),
                (445, 522, 184),
                (522, 585, 169),
                (585, 621, 128),
            ]:
                arch(
                    (x1 + x2) / 2, t, (x2 - x1) / 2, t - 10 if x1 == 17 else 36, 305, 23
                )
                column(x1, t, 258 - t, 8 if x1 > 130 else 12, 269)
                if x1 > 115:
                    block("Gallery", x1, -1, x2 - x1, t - 32, 389, 43)
            for x in [207, 310, 486, 590, 646]:
                solid(
                    "Gonfalon",
                    229,
                    4,
                    [(29, x - 11, x + 11), (192, x - 11, x + 11), (213, x, x)],
                    "square",
                    "Banners",
                )
            ball("Clock bezel", 725, 105, 36, 43, 201, 8)
            ball("Dais", 402, 310, 119, 20, 104, 75)
            block("Altar", 390, 272, 25, 42, 8, 11)
            witness(395, 213, 0.84, 42, "Mara")
            for x in [272, 282, 295, 314, 327, 474, 486, 507, 520]:
                witness(x, 234, 0.36, 176)
            for x, z, k, y in [
                (10, 292, 1.66, -161),
                (124, 324, 1.98, -190),
                (216, 301, 1.93, -167),
                (271, 317, 2.04, -148),
                (551, 270, 1.26, -104),
                (594, 291, 1.64, -158),
                (654, 291, 1.62, -131),
                (700, 322, 1.83, -206),
                (782, 264, 1.61, -123),
                (760, 327, 2.39, -275),
                (11, 336, 2.04, -283),
                (68, 318, 2.87, -325),
                (183, 380, 2.29, -354),
                (628, 322, 1.91, -249),
            ]:
                witness(x, z, k, y, "Liora" if x == 628 else "Witness")
            for x, z, w in [(44, 195, 53), (171, 243, 40), (651, 236, 21)]:
                ball("Garden", x, z, w, w * 0.81, 115, w)
        else:
            for x in [68, 255, 548, 730]:
                column(x, 27, 246, 24, 401)
                ball("Sconce", x, 129, 12, 30, 364, 11)
            for x in [169, 630]:
                block("Pier", x - 73, -5, 146, 273, 497, 50)
                solid(
                    "Standard",
                    350,
                    5,
                    [(-5, x - 31, x + 31), (128, x - 31, x + 31), (178, x, x)],
                    "square",
                    "Banners",
                )
            for x in [57, 90, 120, 168, 210, 603, 648, 700, 739]:
                witness(x, 208, 1.1, 232)
    if index in (3, 4):
        mara = index == 3
        if not mara:
            solid("Garden sky", 680, 150, [(-30, -100, 900), (470, -100, 900)], "vault")
            column(62, -20, 500, 49, 330)
            block("Porch", 109, -15, 98, 480, 469, 69)
            solid(
                "Banner",
                299,
                5,
                [(-10, 137, 196), (405, 137, 196), (450, 168, 168)],
                "square",
                "Banners",
            )
            for x, t, r in [(606, 242, 74), (730, 124, 50), (773, 356, 61)]:
                ball("Dome", x, t, r, r * 0.49, 470, r)
                solid("Pavilion", 470, r, [(t, x - r, x + r), (t + 220, x - r, x + r)])
            for j in range(10):
                ball(
                    "Bougainvillea", 20 + j * 24, 135 - j * 20, 60, 89, 181, 54, "Wind"
                )
                ball("Rose", 537 + j * 12, 360 + 4 * j, 37, 42, 210, 35, "Wind")
        solid(
            "Bodice",
            35,
            83,
            (
                [
                    (178, 369, 425),
                    (204, 295, 475),
                    (235, 266, 499),
                    (338, 272, 499),
                    (450, 248, 527),
                ]
                if mara
                else [
                    (213, 365, 438),
                    (259, 303, 497),
                    (323, 330, 505),
                    (436, 348, 490),
                    (462, 345, 500),
                ]
            ),
            "round",
            "Breath",
        )
        solid(
            "Neck",
            0,
            35,
            [(127, 363, 429), (186, 365, 427), (228, 348, 441), (251, 381, 435)],
            "round",
            "Breath",
        )
        ball("Chignon", 397, 94, 72 if mara else 92, 77 if mara else 85, 19, 78, "Head")
        if not mara:
            ball("Braid", 328, 252, 55, 80, 40, 44, "Breath")
        solid(
            "Jaw and cheekbones",
            -40,
            56,
            (
                [
                    (57, 377, 430),
                    (85, 358, 448),
                    (116, 357, 450),
                    (152, 366, 437),
                    (182, 387, 422),
                    (190, 401, 414),
                ]
                if mara
                else [
                    (50, 389, 439),
                    (80, 359, 463),
                    (128, 358, 462),
                    (154, 376, 453),
                    (181, 408, 435),
                    (184, 419, 430),
                ]
            ),
            "face",
            "Head",
        )
        for side in (-1, 1):
            x = 398 + side * (58 if mara else 73)
            ball("Temple curl", x, 102, 13, 39, -49, 19, "Head")
        if mara:
            solid(
                "Draped collar",
                -53,
                21,
                [(178, 357, 365), (205, 282, 353), (232, 318, 389), (268, 381, 406)],
                "round",
                "Breath",
            )
            solid(
                "Stole",
                -53,
                17,
                [(199, 439, 458), (219, 444, 485), (431, 437, 485)],
                "square",
                "Breath",
            )
            ball("Medallion", 466, 238, 15, 16, -75, 6, "Breath")
            solid(
                "Left sleeve",
                8,
                52,
                [
                    (212, 470, 487),
                    (242, 464, 510),
                    (342, 485, 542),
                    (380, 489, 563),
                    (456, 485, 572),
                ],
                "round",
                "Breath",
            )
            solid(
                "Right sleeve",
                0,
                69,
                [
                    (207, 285, 308),
                    (248, 263, 338),
                    (298, 223, 341),
                    (352, 193, 328),
                    (459, 183, 302),
                ],
                "round",
                "Breath",
            )
            solid(
                "Cuff",
                -93,
                50,
                [
                    (306, 236, 300),
                    (319, 214, 348),
                    (353, 189, 339),
                    (395, 193, 294),
                    (453, 183, 281),
                ],
                "round",
                "Grip",
            )
            ball("Right metacarpals", 367, 346, 40, 26, -129, 26, "Grip")
            ball("Left palm", 486, 371, 39, 19, -130, 34, "Receive")
            ball("Left thumb", 509, 351, 15, 15, -149, 13, "Receive")
            for i in range(4):
                ball(
                    "Left digit",
                    476 + i * 5,
                    374 + i * 3,
                    27 - i * 2,
                    5,
                    -154 - i * 3,
                    7,
                    "Receive",
                )
            solid(
                "Mercy Thorn",
                -167,
                7,
                [
                    (346, 424, 438),
                    (355, 233, 497),
                    (362, 236, 493),
                    (366, 412, 477),
                    (371, 444, 470),
                ],
                "round",
                "Grip",
            )
            for i, x in enumerate([351, 366, 381, 395]):
                ball("Right digit", x, 358, 8.6, 22 + i % 2 * 2, -181, 9, "Grip")
            for x, t in [(212, 339), (224, 324), (253, 331), (288, 344)]:
                for j in range(5):
                    a = j * pi * 2 / 5
                    ball(
                        "Ivory petal",
                        x + 7 * cos(a),
                        t + 6 * sin(a),
                        4,
                        5,
                        -181,
                        4,
                        "Grip",
                    )
            solid(
                "Basin",
                -309,
                117,
                [(425, 340, 468), (432, 228, 568), (441, 203, 594), (460, 206, 589)],
            )
        else:
            solid(
                "Left linen",
                41,
                29,
                [(259, 471, 495), (350, 477, 507), (413, 468, 524), (461, 476, 542)],
                "round",
                "Breath",
            )
            solid(
                "Right linen",
                -12,
                44,
                [
                    (245, 305, 324),
                    (290, 279, 344),
                    (374, 264, 342),
                    (418, 253, 330),
                    (457, 254, 318),
                ],
                "round",
                "Breath",
            )
            solid(
                "Lapel",
                -68,
                13,
                [(207, 354, 367), (249, 302, 379), (303, 378, 418), (365, 413, 424)],
                "round",
                "Breath",
            )
    if index == 1:
        for x, t, n, y in [
            (0, 80, 4, 162),
            (86, 125, 7, 141),
            (121, 174, 6, 112),
            (152, 199, 6, 89),
            (192, 83, 2, 205),
            (324, 177, 3, 111),
            (732, 255, 4, -66),
        ]:
            for j in range(n):
                xx = x + j * 16
                column(xx, t, 28, 2, y)
                arch(xx + 8, t + 10, 8, 10, y, 3)
                block("Window reveal", xx + 2, t + 11, 11, 15, y + 5, 3)
            block("Cornice", x - 3, t - 3, n * 16 + 6, 4, y, 5)
        for j in range(9):
            arch(508 + j * 18, 93, 9, 10, 113, 3)
            arch(508 + j * 18, 131, 9, 10, 111, 3)
        for j in range(12):
            block(
                "Marble tread", 562 - j * 2, 154 + j * 6, 39 + j * 4, 6, 89 - 7 * j, 6
            )
        for x, z, w in [(48, 366, 24), (227, 370, 57), (380, 429, 78)]:
            for i in range(9):
                column(x - w + i * w / 4, z + i * 2, 21, 2, -231)
    if index == 2:
        for i in range(46):
            x = 125 + i * 12
            t = 115 - ((x - 400) / 34) ** 2
            column(x, t - 13, 23, 2, 216)
            block("Rail", x - 6, t + 9, 13, 6, 213, 5)
        for x in [325, 365, 393, 428, 471]:
            column(x, 61, 57, 4, 234)
        for x in [39, 254, 355, 444, 522, 624, 680, 786]:
            ball("Lantern", x, 204, 6, 15, 203, 7)
        for x in [107, 677, 732, 784]:
            column(x, 179, 93, 5, 205)
    if index in (3, 4):
        # Sculpted facial and costume landmarks. Each strand has a swept cross section.
        for j in range(5):
            if mara:
                rows = [
                    (21 + 8 * j, 390, 409),
                    (32 + 9 * j, 359, 403),
                    (54 + 8 * j, 342, 373),
                    (86 + 5 * j, 328, 351),
                    (102 + 6 * j, 337, 344),
                ]
            else:
                rows = [
                    (17 + 7 * j, 387, 408),
                    (31 + 8 * j, 353, 403),
                    (57 + 8 * j, 324, 367),
                    (93 + 6 * j, 307, 344),
                    (111 + 7 * j, 326, 337),
                ]
            solid("Braided lock", -49 - j * 4, 15, rows, "round", "Head")
            mid = 411 if mara else 420
            solid(
                "Swept fringe",
                -59 - j * 4,
                14,
                [(t, 2 * mid - b, 2 * mid - a) for t, a, b in rows],
                "round",
                "Head",
            )
        for d in (-1, 1):
            cx = (412 if mara else 426) + d * 22
            t = (130 if mara else 109) + d * 2
            ball("Brow", cx, t - 11, 16, 3, -92, 5, "Head")
            ball("Eyelids", cx, t, 14, 4 if mara else 6, -90, 8, "Head")
            ball("Ear", cx + d * 23, t + 9, 7, 15, -44, 7, "Head")
        ball(
            "Upper lip",
            405 if mara else 422,
            167 if mara else 152,
            16,
            3,
            -92,
            6,
            "Head",
        )
        ball(
            "Lower lip",
            405 if mara else 422,
            171 if mara else 157,
            13,
            3,
            -91,
            6,
            "Head",
        )
        if mara:
            for j in range(4):
                solid(
                    "Cowl folds",
                    -75 - j * 2,
                    9,
                    [
                        (184 + j * 7, 347 - j * 16, 363 - j * 13),
                        (211 + j * 8, 366 - j * 9, 388 - j * 6),
                        (223 + j * 12, 390, 412),
                        (226 + j * 12, 406, 428),
                    ],
                    "round",
                    "Breath",
                )
            for x in [68, 255, 548, 730]:
                for t in (40, 52, 232):
                    solid(
                        "Carved moulding",
                        398,
                        32,
                        [
                            (t, x - 31, x + 31),
                            (t + 5, x - 32, x + 32),
                            (t + 9, x - 26, x + 26),
                        ],
                    )
            for j in range(5):
                x = 46 + j * 166
                arch(x, 61, 81, 73, 453, 41)
        else:
            for j in range(4):
                solid(
                    "Sleeve gathering",
                    -54,
                    9,
                    [
                        (369 + j * 16, 296, 305),
                        (393 + j * 16, 260, 321),
                        (398 + j * 16, 259, 281),
                    ],
                    "round",
                    "Breath",
                )
    return parts
