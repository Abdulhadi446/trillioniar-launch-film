#!/bin/sh
ffmpeg -v error -y -framerate 30 -i out/frames/%04d.jpg -i out/audio.wav -c:v libx264 -pix_fmt yuv420p -crf 16 -preset medium -r 30 -c:a aac -b:a 192k -movflags +faststart -t 31 out/film.mp4
