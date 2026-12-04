#!/bin/bash
# 使い方: bgm_variant.sh <元のフォルダ> <新しいフォルダ> <BGMのwav> <BGM名> <CH> <X> <S> <FIN>
# 映像はそのまま、BGM だけを変えた送付用を作る
S=/tmp/claude-0/-home-user-Box/040acad2-6470-5d27-96c4-1c28d2fc55c2/scratchpad
SRC=$1; D=$2; W=$3; B=$4; CHV=$5; X=$6; SS=$7; FIN=$8
mkdir -p $S/$D && cd $S/$D || exit 1
cp $S/$SRC/mix_bgm.py $S/$SRC/cutA.wav $S/$SRC/intro.wav . ; ln -sf $W bgm.wav
for i in 1 2 3; do
  CH=$CHV python3 mix_bgm.py $X $SS 0 0 $FIN 0 > mix.log 2>&1
  DF=$(grep -o "LUFS diff [-0-9.]*" mix.log | awk '{print $3}')
  echo "try $i X=$X diff=$DF" >> build.log
  [ "$(python3 -c "print(1 if 8.0<=float('$DF')<=9.0 else 0)")" = "1" ] && break
  X=$(python3 -c "print(round(float('$X')+float('$DF')-8.5,1))")
done
echo "MIX CH=$CHV X=$X S=$SS FIN=$FIN diff=$DF" >> build.log; tail -1 mix.log >> build.log
V=$(ls $S/$SRC/*送付用.mp4 | head -1); N=$(basename "$V" | sed "s/_BGM_[A-Za-z]*_送付用.mp4//")
O="${N}_BGM_${B}_送付用.mp4"
ffmpeg -nostdin -v error -y -i "$V" -i mix_bgm.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$O"
ffmpeg -nostdin -hide_banner -nostats -i "$O" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2 >> build.log
ffprobe -v error -show_entries format=duration -of csv=p=0 "$O" >> build.log
ls -l "$O" >> build.log; sha256sum "$O" >> build.log
echo DONE >> build.log
