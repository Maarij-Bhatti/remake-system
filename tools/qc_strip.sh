#!/bin/zsh
# usage: qc_strip.sh <clip.mp4> <in_s> <out_s> <out.jpg>   -> 6 frames across the used part, side by side
clip=$1; a=$2; b=$3; out=$4
ffmpeg -loglevel error -y -ss $a -i "$clip" -t $(echo "$b-$a" | bc) -vf "fps=6/($b-$a),scale=240:-1,tile=6x1" -frames:v 1 "$out"
