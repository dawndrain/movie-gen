#!/bin/bash
# downscale refs for clip submission (playbook: 1280px frames, 1024px anchors)
set -e
for f in frames/*.png; do
  out="frames_sub/$(basename "$f")"
  [ -f "$out" ] || ffmpeg -nostdin -y -v error -i "$f" -vf "scale=1280:-2" "$out"
done
for f in anchors/*.png; do
  out="anchors_sub/$(basename "$f")"
  [ -f "$out" ] || ffmpeg -nostdin -y -v error -i "$f" -vf "scale=1024:-2" "$out"
done
ls -la frames_sub anchors_sub | head -25
