#!/bin/bash
# full film: bash render_film.sh out.mp4   (1080p30)
set -e; cd "$(dirname "$0")"; OUT="$1"; D=~/.cache/hb_film/frames_$$; mkdir -p $D
python3 timeline.py fps 30
for p in 1 2 3; do Rscript 03_render.R $D 1920 1080 96 $p 3 > ~/.cache/hb_film/r$p.log 2>&1 & sleep 4; done
python3 04_compose.py video $D "$OUT" 30; wait; rmdir $D 2>/dev/null; ls -la "$(dirname "$OUT")"
