#!/bin/sh
set -e; cd "$(dirname "$0")"; mkdir -p out
python3 build/make_audio.py
ffmpeg -v error -y -i out/audio.wav -c:a aac -b:a 160k out/audio.m4a
python3 build/inject.py
python3 build/render_frames.py 0 465      # split in two calls only if your shell has a 300 s limit
python3 build/render_frames.py 465 930
sh build/encode.sh
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of csv=p=0 out/film.mp4
