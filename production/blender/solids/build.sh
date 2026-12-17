#!/usr/bin/env bash
# Run from repository root. Full movie optional via ./build.sh --movie
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
src=production/blender/solids
mkdir -p work/{native,motion,maps}
python3 production/blender/sound.py
python3 "$src/bake.py"
blender -b --python-exit-code 1 -P "$src/scene.py" -P "$src/visibility.py"
python3 "$src/bake.py" --visible
blender -b --python-exit-code 1 -P "$src/scene.py" -P "$src/catalog.py"
blender -b work/Promise.blend --python-exit-code 1 -P production/blender/verify.py \
    -P "$src/native.py" -P "$src/clay.py"
python3 "$src/score.py" | tee work/scores.txt
if [[ ${1:-} == --movie ]]; then
    blender -b work/Promise.blend --python-exit-code 1 -P "$src/motion.py"
    ffmpeg -y -v error -framerate 24 -start_number 1 -i work/motion/%04d.png \
        -i work/score.wav -t 18 -c:v libx264 -crf 20 -pix_fmt yuv420p \
        -c:a aac -b:a 160k -movflags +faststart work/S01_v02.mp4
fi
