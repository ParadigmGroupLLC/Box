# 声と字幕の秒を作る（作業フォルダで）：bash build_voice_jackman.sh（ヒュー・ジャックマン案A。build_voice_mcneil.sh から。2026-12-28）
# 作業フォルダには clip.mkv・db.npy（clip.mkv の声の大きさ。10ms ごと、250〜3500Hz）を置く
# 道具（setup.py・cut_audio.py・speed.py・voice_env.py・refine_sub_starts.py）は、2026-12-28 からこのフォルダに置いている
set -e
P=$(cd "$(dirname "$0")" && pwd); T=$P
rm -f cut1.wav
cp $P/render_jackman.py render.py
python3 -I $P/plan_jackman_segs.py A > plan_log.txt
RENDER=render.py python3 -I $T/setup.py $P/conf_jackman_a.py > setup_log.txt
python3 -I $T/cut_audio.py
python3 -I $T/speed.py 1.1 > /dev/null
python3 -I $T/voice_env.py . > venv.txt
python3 -I $T/refine_sub_starts.py .
python3 -I -c "
import json;P=json.load(open('plan_refined.json'));O=json.load(open('plan.json'));P['subs'][0][0]=0.0
# 2枚目（1b）と6枚目（5「キャリアの…」）は、声の始まりへの寄せ（refine_sub_starts.py）をしない。2枚目は 2.0秒（FIRST_HOLD）のまま、6枚目は「It」の頭から（寄せると「It was」の頭が字幕より先に出て、字幕も短くなる）
for i in (1,5): P['subs'][i][0]=O['subs'][i][0]; P['subs'][i-1][1]=round(O['subs'][i][0]-0.03,2)
json.dump(P,open('plan.json','w'),ensure_ascii=False)
for a,b,t in P['subs']: print(f'{a:6.2f} {b:6.2f} {b-a:4.2f} {t}')
print('total',P['total'],'speed',P['speed'])"
ffmpeg -loglevel error -y -i cutA.wav -ac 1 -ar 16000 t11.wav
