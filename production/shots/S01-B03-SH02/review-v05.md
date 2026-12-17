# S01-B03 · v05 · REVIEW

[Silent preview](shared-glow-v05.mp4) for 014–018s. 96 frames at 24 fps, 1280×720. Uses the v02 hand sheet and v04 dissolve timing, dust, glow trace and pulses. The stationary camera sees the wrist turn from −35° to +35° at constant angular speed. The sleeve stays anchored. Fusion pulses affect light only.

Run python render-v05.py here with NumPy, SciPy, Pillow, FFmpeg and g++ (C++17). The renderer estimates a rounded volume from each silhouette. Hidden surfaces reuse front texture. Sampled start, middle and end poses show the mark moving toward the edge. Side contours and finger depth are approximate. Human review pending.
