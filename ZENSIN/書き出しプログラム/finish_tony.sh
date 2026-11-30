#!/bin/bash
# 使い方: finish.sh <作業フォルダ> <ファイル名のもと> <BGMの名前>
# master_bgm.mp4 から、送付用（BGM あり・なし）を作り、音と絵を確かめる
set -e
cd /tmp/claude-0/-home-user-Box/040acad2-6470-5d27-96c4-1c28d2fc55c2/scratchpad/$1
N="$2"; B="$3"
A="${N}_BGM_${B}_送付用.mp4"; Z="${N}_BGMなし_送付用.mp4"
ffmpeg -v error -y -i master_bgm.mp4 -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a copy -movflags +faststart "$A"
# 2026-11-30 の指示で、BGM なしの版は作らない。作るときだけ NOBGM=1 をつける
[ "$NOBGM" = "1" ] && ffmpeg -v error -y -i "$A" -i mix_nobgm.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart "$Z"
for f in "$A" $([ "$NOBGM" = "1" ] && echo "$Z"); do
  echo "== $f"; ls -l "$f" | awk '{print $5}'
  ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate -of csv=p=0 "$f" | tr '\n' ' '; echo
  ffmpeg -hide_banner -nostats -i "$f" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+I:|Peak:" | tail -2 | tr '\n' ' '; echo
done
ffmpeg -v error -y -i "$A" -vn -ac 1 -ar 16000 fin16.wav
python3 tr2.py fin16.wav fin > /dev/null 2>&1; cat fin_sent.tsv
