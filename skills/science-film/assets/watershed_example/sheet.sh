#!/bin/bash
# quick sheet: bash sheet.sh t1 t2 ...  -> ~/.cache/hb_film/sheet.png
cd "$(dirname "$0")" && python3 timeline.py at "$@" && rm -rf ~/.cache/hb_film/t2 && Rscript 03_render.R ~/.cache/hb_film/t2 1920 1080 64 | tail -1 && python3 04_compose.py stills ~/.cache/hb_film/t2 ~/.cache/hb_film/sheet.png "$@"
