"""Full-frame RGB SSIM. Fail if any of the four fixed views misses the threshold."""

import cv2
import numpy as np
from skimage.metrics import structural_similarity

from references import refs

scores = []
for f, p in zip([1, 145, 265, 378], refs, strict=True):
    ref = cv2.imread(str(p))
    if f == 378:
        ref = ref[:576]
    img = cv2.imread(f"work/native/{f:04d}.png")
    h, w = img.shape[:2]
    assert ref.shape == img.shape
    score = structural_similarity(ref, img, data_range=255, channel_axis=2)
    print(f, p.name, score)
    scores.append(score)
    regions = {
        1: {
            "Temple": (441, 18, 728, 232),
            "Belvedere": (0, 164, 115, 300),
            "Tram": (573, 347, 650, 408),
        },
        145: {
            "Clock": (687, 54, 768, 154),
            "Mara and altar": (352, 195, 429, 316),
            "East witnesses": (516, 245, 800, 450),
        },
        265: {
            "Mara face": (326, 16, 471, 198),
            "Hands and Mercy Thorn": (192, 308, 541, 396),
            "Basin": (201, 422, 599, 450),
        },
        378: {
            "Liora face": (307, 9, 493, 191),
            "Civilian clothing": (254, 210, 526, 450),
        },
    }
    for name, (l, t, r, b) in regions[f].items():
        selection = np.s_[
            round(t * h / 450) : round(b * h / 450),
            round(l * w / 800) : round(r * w / 800),
        ]
        local = structural_similarity(
            ref[selection], img[selection], data_range=255, channel_axis=2
        )
        print(name, local)
        scores.append(local)
assert min(scores) > 0.8
