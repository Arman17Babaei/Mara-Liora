#!/usr/bin/env bash
# Run from repository root with Blender 4.3, Python (NumPy/SciPy) and FFmpeg.
set -euo pipefail
mkdir -p work/frames
python3 production/blender/sound.py
blender -b --python-exit-code 1 -P production/blender/opening.py
blender -b work/S01.blend -o "$PWD/work/frames/" -a
ffmpeg -v error -y -framerate 24 -start_number 1 -i work/frames/%04d.png \
    -i work/score.wav -t 18 -c:v libx264 -crf 16 -pix_fmt yuv420p \
    -c:a aac -b:a 160k -movflags +faststart work/S01_v01.mp4
