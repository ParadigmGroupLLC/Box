# 字幕ごとにその秒の音を whisper（pywhispercpp）で起こし、字幕と声が合うかを見る（2026-12-23 デイモンド・ジョン）
# 字幕ごとに、その秒の音を起こす。使い方：python3 -I tr_subs.py <wav> <model> <plan.json>
import sys, json, subprocess, numpy as np
from pywhispercpp.model import Model
m = Model(sys.argv[2], n_threads=4, redirect_whispercpp_logs_to=None, print_progress=False, print_realtime=False)
P=json.load(open(sys.argv[3]))
x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
for i,(a,b,t) in enumerate(P['subs'],1):
    seg=x[int(max(0,a-0.05)*16000):int((b+0.05)*16000)]
    seg=np.concatenate([np.zeros(8000,np.float32),seg,np.zeros(8000,np.float32)])
    txt=" ".join(s.text.strip() for s in m.transcribe(seg, language='en'))
    print(f"{i:2d} {a:6.2f}-{b:6.2f} ({b-a:4.2f}) {t}\n      {txt}", flush=True)
