# 声と字幕の秒を作る（作業フォルダで）：bash build_voice_mcneil.sh <道具のフォルダ>（ジョン・マクニール案A。build_voice_rober.sh から。2026-12-26）
# 道具のフォルダには setup.py・cut_audio.py・speed.py・voice_env.py・refine_sub_starts.py（ローバーの回と同じもの）を置く
set -e
P=$(dirname "$0"); T=${1:-.}
rm -f cut1.wav
cp $P/render_mcneil.py render.py
python3 -I $P/plan_mcneil_segs.py A > plan_log.txt
RENDER=render.py python3 -I $T/setup.py $P/conf_mcneil_a.py > setup_log.txt
python3 -I $T/cut_audio.py
python3 -I $T/speed.py 1.1 > /dev/null
python3 -I $T/voice_env.py . > venv.txt
python3 -I $T/refine_sub_starts.py .
python3 -I -c "
import json;P=json.load(open('plan_refined.json'));P['subs'][0][0]=0.0;json.dump(P,open('plan.json','w'),ensure_ascii=False)
for a,b,t in P['subs']: print(f'{a:6.2f} {b:6.2f} {b-a:4.2f} {t}')
print('total',P['total'],'speed',P['speed'])"
ffmpeg -loglevel error -y -i cutA.wav -ac 1 -ar 16000 t11.wav
