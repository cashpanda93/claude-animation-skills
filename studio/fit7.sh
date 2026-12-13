#!/bin/bash
# Re-encode a finished reel to about 6.3 MB so it fits the Drive connector upload cap (about 7 MB).
# Usage: bash studio/fit7.sh <in.mp4> <out.mp4>
#!/bin/bash
# fit7.sh in.mp4 out.mp4 : two-pass x264 so the file lands near 6.3 MB (Drive connector cap ~7 MB)
in="$1"; out="$2"
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
kb=$(python3 -c "print(int(6.3*8*1024/$d - 128))")
tmp=$(mktemp -d)
ffmpeg -v error -y -i "$in" -c:v libx264 -preset slow -b:v ${kb}k -pass 1 -passlogfile $tmp/p -an -f mp4 /dev/null
ffmpeg -v error -y -i "$in" -c:v libx264 -preset slow -b:v ${kb}k -pass 2 -passlogfile $tmp/p -c:a aac -b:a 128k -movflags +faststart "$out"
rm -rf $tmp
