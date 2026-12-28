# speed.py：speed_inoue_tempo.py と同じ中身（scratchpad に置いていた speed.py が消えたので、2026-12-28 にここに置いた）
# 2026-12-22 テンポ版：間を詰めた声（cutA.wav）を SPEED 倍に速め（atempo で高さは変えない）、字幕の秒も同じ割合で縮める
# 使い方：python3 -I speed.py 1.1   （cut1.wav に 1倍の声を残し、cutA.wav を速めたものに置きかえる。plan.json に "speed" を書く）
import json,subprocess,sys,shutil,os
SP=float(sys.argv[1])
if not os.path.exists('cut1.wav'): shutil.copy('cutA.wav','cut1.wav')
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','cut1.wav','-af',f'atempo={SP}','-c:a','pcm_s16le','cutA.wav'],check=True)
P=json.load(open('plan.json'))
if 'subs1' not in P: P['subs1']=P['subs']; P['total1']=P['total']
P['speed']=SP; P['total']=round(P['total1']/SP,2)
P['subs']=[[round(a/SP,2),round(b/SP,2),t] for a,b,t in P['subs1']]
json.dump(P,open('plan.json','w'),ensure_ascii=False)
for a,b,t in P['subs']: print(f'{a:6.2f} {b:6.2f} {b-a:4.2f} {t}')
print('total',P['total'])
