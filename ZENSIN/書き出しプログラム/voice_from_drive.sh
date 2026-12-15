#!/bin/bash
# 使い方: voice_from_drive.sh <作業フォルダ> <ドライブのファイルID> <clip の0秒＝元動画の秒> <clip の長さ> <ずらすサンプル数>
# 作業フォルダの cutA.wav（BGM なしの声）が消えたときに、ドライブの元動画から作り直す（2026-12-15 シャデー・ザライの BGM 3案で使った）
# - 元動画を丸ごと落とさず、ffmpeg の範囲読み（Range）で音だけを取る（3.3GB の元動画でも数秒）
# - 作業フォルダには plan.json（segs）と cut_audio.py が要る
# - <ずらすサンプル数>：前の完成品の音と合わせるための遅れ（48kHz）。前の完成品の音と相互相関でずれを測って決める。ザライの回は 478（約10ミリ秒）
# - 落とした元の音は 作業フォルダ/src/ に置く（新しい空のフォルダ）
set -e
D=$1; ID=$2; SS=$3; T=$4; DLY=${5:-0}
mkdir -p "$D/src"; cd "$D"
U="https://drive.usercontent.google.com/download?id=$ID&export=download&confirm=t"
ffmpeg -nostdin -v warning -y -ca_file /root/.ccr/ca-bundle.crt -http_proxy "$HTTPS_PROXY" -ss "$SS" -t "$T" -i "$U" -map 0:a:0 -vn -ac 2 -ar 48000 -c:a pcm_s16le src/clipaudio.wav
ffmpeg -nostdin -v error -y -i src/clipaudio.wav -af "adelay=${DLY}S|${DLY}S" -c:a pcm_s16le clipaudio.wav
python3 cut_audio.py
