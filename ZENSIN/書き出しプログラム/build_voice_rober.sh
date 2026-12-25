# 声と字幕の秒を作る（作業フォルダで）：bash build_voice.sh A conf名 速さ（マーク・ローバー用。build_voice_daymond.sh から）
set -e
S=$(dirname "$0")
rm -f cut1.wav
cp $S/render_rober.py render.py
python3 -I $S/plan_rober_segs.py $1 > plan_log.txt
RENDER=render.py python3 -I $S/setup.py $S/$2 > setup_log.txt
python3 -I $S/cut_audio.py
python3 -I $S/speed.py $3 > /dev/null
python3 -I $S/voice_env.py . > venv.txt
python3 -I $S/refine_sub_starts.py . 
python3 -I -c "
import json;P=json.load(open('plan_refined.json'));P['subs'][0][0]=0.0;json.dump(P,open('plan.json','w'),ensure_ascii=False)
for a,b,t in P['subs']: print(f'{a:6.2f} {b:6.2f} {b-a:4.2f} {t}')
print('total',P['total'],'speed',P['speed'])"
ffmpeg -loglevel error -y -i cutA.wav -ac 1 -ar 16000 t11.wav
