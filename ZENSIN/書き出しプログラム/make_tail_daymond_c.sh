# 案C「時間は、取り戻せない。」の終わりを延ばした版（44秒。2026-12-23）を作る手順（作業フォルダ workC2 で）
# ユーザーの指示「Cの最後終わりが早いから言い切って少したったらにして」による
set -e
S=$(dirname "$0")
# 1) 声と字幕の秒（plan_daymond_segs.py の案C 最後の区間は 2724.645 まで。「first」を言い切る所）
bash $S/build_voice_daymond.sh C conf_daymond_time_c.py 1.1
cp cutA.wav cutA_voice.wav; cp plan.json plan_voice.json
# 2) 声の後に約1.0秒（44.2秒＝1326コマまで）。映像は元の続き（本人の画のまま）。最後の字幕は最後まで
python3 -I -c "
import json
P=json.load(open('plan_voice.json')); T=44.2; ext=T-P['total']
P['segs'][-1][1]=round(P['segs'][-1][1]+ext*P['speed']+0.15,3)  # 映像は少し長めに読み、音の長さで切る
P['subs'][-1][1]=T; P['total']=T
json.dump(P,open('plan.json','w'),ensure_ascii=False)"
# 3) 延ばした所の声は無音（元の続きの「Because the time…」は入れない）
ffmpeg -loglevel error -y -i cutA_voice.wav -af apad=whole_dur=44.2 cutA.wav
# 4) 音：値は 43秒版と同じ。BGM は最後の 0.8秒で小さく
DUCK="3.0,8.0,-3;16.0,20.0,-3;31.5,36.5,-6" CH=2.71 BGM_FADEOUT=0.8 FADEOUT=0.10 python3 -I mix_bgm.py 6.5 0 0 0 0.3 0
# 5) 書き出し
CRF=0 PRESET=ultrafast SRC=clip.mkv AUDIO=mix_bgm.wav python3 -I render.py lossless.mp4
