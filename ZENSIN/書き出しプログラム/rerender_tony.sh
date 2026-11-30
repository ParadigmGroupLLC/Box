#!/bin/bash
# 最初の字幕を長く残す直し：4本を書き出し直して、送付用を作り直す
cd /tmp/claude-0/-home-user-Box/040acad2-6470-5d27-96c4-1c28d2fc55c2/scratchpad
r(){ d=$1; n=$2; b=$3
  ( cd $d && AUDIO=mix_bgm.wav python3 render.py master_bgm.mp4 > render.log 2>&1 )
  tony/finish.sh $d "$n" $b > $d/finish.log 2>&1
  ( cd $d; F="${n}_BGM_${b}_送付用.mp4"; ffmpeg -v error -y -i "$F" -vf "fps=2,crop=1080:900:0:340,scale=216:-2,tile=10x1" -frames:v 1 first5s.jpg )
  echo "$d が終わりました"
}
r courage "ZENSIN_トニー・ロビンズ_勇気とは怖くないことじゃない" Experience
r tonyA "ZENSIN_トニー・ロビンズ_商品に惚れるなお客さんに惚れろ" Outro
r tonyC "ZENSIN_トニー・ロビンズ_時間をお金に換えるのは最悪の取引だ" InThisShirt
r tonyD "ZENSIN_トニー・ロビンズ_目標の目的は手に入れることじゃない" Experience
echo "4本とも終わりました"
