# The First Promise • S01 Blender asset study v02

17 December 2026 · REVIEW · parent [v01 opening](../S01_v01.md)

Open `/workspace/shared/Promise.blend` on the cloud computer. The **Current File** asset library holds six animated collections with 845 mesh objects. Scrub frames 1–432 or render with F12. Each set has an origin for instancing. The [18-second motion check](review/S01_v02.mp4) uses the existing temporary score. The earlier edit remains the tracked cut.

## What was measured

The left column shows reduced copies of the Cycles renders. The right column shows the same meshes from an offset camera with a gray normal-based material replacing every painted surface. The [score log](review/scores.txt) uses the original lossless render files.

| Painted render | Geometry from another angle | RGB SSIM |
|---|---|---:|
| [![L02](review/render1.jpg)](review/render1.jpg) | ![L02 geometry](review/geometry1.jpg) | 96.09% |
| [![L01A](review/render145.jpg)](review/render145.jpg) | ![L01A geometry](review/geometry145.jpg) | 98.19% |
| [![C01](review/render265.jpg)](review/render265.jpg) | ![C01 geometry](review/geometry265.jpg) | 98.44% |
| [![C02](review/render378.jpg)](review/render378.jpg) | ![C02 geometry](review/geometry378.jpg) | 98.37% |

The [fixed sources](references.py) are the city v01, hall v03 and offering v04 shot previews at 1672 × 941, plus the upper 1024 × 576 pixels of Liora's civilian design. Frame 378 is a costume and portrait check with the design sheet's garden background. A matching final reaction shot and matching individual [wrist insert](review/geometry337.jpg) previews are unavailable. The wrist cuts have no claimed SSIM.

[score.py](score.py) compares exact-size RGB arrays using scikit-image SSIM, 7 × 7 windows, uniform weights and data range 255. Each frame and each of 11 specified regions must exceed 0.80 independently. There is no alignment, resizing or filtering before scoring. The threshold applies to these matching views only. The video is a lower-resolution animation check.

## How the assets work

[model.py](model.py) defines individual cross sections for the terrace roofs, sanctuary, stepped water, clock, gallery, columns, people, costume parts, facial features, hands and props. [scene.py](scene.py) sweeps them into volumes, sculpts the faces, assigns UVs and animates the object groups. The two wrist studies and birds use procedural geometry and colors. The project includes four packed texture atlases and audio. There are no reference-image planes or composited preview frames.

Blender renders a 16-bit object-index pass. [bake.py](bake.py) transfers only the pixels assigned to each visible mesh into its atlas tile and extends nearby colors into hidden regions. The preview paintings supply most color, shading and fine detail. The geometry is hand specified. Reference-view similarity measures reconstruction fidelity with these painted materials. It cannot establish independent geometric accuracy or realistic relighting.

The sets are built for the shot cameras. Off-axis views expose simplified profiles, separated architectural elements, and approximate back surfaces. The characters use limited grouped movement. The wrist studies are separate inserts. Retain the existing review requirement for anatomical continuity, Mara's sightline, Liora's hall staging, acting and final lighting. No new human approval or exhibition clearance is claimed.

## Rebuild

From the repository root with Blender 4.3.2, Python 3.12, NumPy, SciPy, scikit-image, OpenCV and FFmpeg available, run

```sh
production/blender/solids/build.sh --movie
```

Omit `--movie` for the asset library and still tests. The build writes `work/Promise.blend`, `work/native/`, `work/clay*.png`, `work/scores.txt` and optionally `work/S01_v02.mp4`. Cycles uses six samples for native checks and two for motion. Seed 17 controls grouping motion and the original score. No generative prompts or external jobs are used for this derivative.
