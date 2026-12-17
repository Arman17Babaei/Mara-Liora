"""Isolate visible pigment for each part. Fill hidden texels from nearest visible pigment."""

from pathlib import Path
import sys
import cv2, numpy as np
from model import build
from references import refs

out = Path("work/maps")
out.mkdir(exist_ok=True, parents=True)
for index, ref in enumerate(refs, 1):
    image = cv2.imread(str(ref))
    if index == 4:
        image = image[:576]
    h, w = image.shape[:2]
    parts = build(index)
    labels = np.full((h, w), -1, np.int32)
    crops = {}
    for i in sorted(
        range(len(parts)), key=lambda i: parts[i][1] - parts[i][2], reverse=True
    ):
        name, y, r, rows, kind, rig = parts[i]
        p = np.array(
            [(l, t) for t, l, _ in rows] + [(u, t) for t, _, u in reversed(rows)]
        ) * [w / 800, h / 450]
        a, b = p.min(0).astype(int).clip(0)
        c, d = np.minimum(p.max(0).astype(int) + 2, [w, h])
        crops[i] = (a, b, c, d)
        cv2.fillPoly(labels, [np.rint(p).astype("int32")], i)
    if "--visible" in sys.argv:
        labels = (
            cv2.imread(str(out / f"id{index}.png"), cv2.IMREAD_UNCHANGED)[
                :, :, 0
            ].astype(np.int32)
            - 1
        )
    for i, (a, b, c, d) in crops.items():
        tile = image[b:d, a:c].copy()
        outside = (labels[b:d, a:c] != i).astype("uint8")
        if not tile.size or outside.all():
            tile = np.full((2, 2, 3), [72, 98, 145], np.uint8)
        else:
            _, ids = cv2.distanceTransformWithLabels(
                outside, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL
            )
            tile = tile[outside == 0][ids - 1]
        cv2.imwrite(str(out / f"{index}_{i}.png"), tile)
    np.save(
        out / f"{index}.npy",
        np.array([crops[i] for i in range(len(parts))]) / [w, h, w, h],
    )
    # Shelf pack maps so each set needs only one material.
    offsets = np.zeros((len(parts), 4))
    x = y = row = 0
    tiles = []
    for i in sorted(crops, key=lambda i: crops[i][1] - crops[i][3]):
        tile = cv2.imread(str(out / f"{index}_{i}.png"))
        th, tw = tile.shape[:2]
        if x + tw + 4 > 4096:
            x = 0
            y += row
            row = 0
        offsets[i] = [x + 2, y + 2, tw, th]
        tiles.append((x, y, cv2.copyMakeBorder(tile, 2, 2, 2, 2, cv2.BORDER_REPLICATE)))
        row = max(row, th + 4)
        x += tw + 4
    atlas = np.zeros((y + row, 4096, 3), np.uint8)
    for x, y, tile in tiles:
        atlas[y : y + len(tile), x : x + tile.shape[1]] = tile
    cv2.imwrite(str(out / f"paint{index}.png"), atlas)
    np.save(out / f"offset{index}.npy", offsets / [4096, len(atlas), 4096, len(atlas)])
