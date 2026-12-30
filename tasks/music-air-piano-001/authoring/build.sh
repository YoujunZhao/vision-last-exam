#!/usr/bin/env bash
set -euo pipefail
dest="$(cd "$(dirname "$0")/../environment/assets" && pwd)"
cut_opening() {
  "${FFMPEG:-ffmpeg}" -v error -y -i "$1" -map 0:v:0 -an -sn -dn -map_metadata -1 -map_chapters -1 \
    -vf "fps=30,$2,setsar=1" -frames:v 450 -r 30 -fps_mode cfr \
    -c:v libx264 -threads 4 -crf 18 -preset veryfast -pix_fmt yuv420p "$dest/$3.mp4"
}
cut_opening "$1" "crop=740:610:0:60,scale=666:550" A
cut_opening "$2" "crop=720:900:0:80,scale=576:720" B
