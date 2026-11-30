# 使い方: python3 ../tony/phrases.py 開始秒 終了秒 [無音の最短秒=0.10]
# clip の音を、無音（-42dB より小さい所）で区切り、区切りごとに書き起こす。言葉の正しい位置を出すための道具
import sys,subprocess,numpy as np,wave,struct
from pywhispercpp.model import Model
T0,T1=float(sys.argv[1]),float(sys.argv[2]); MIN=float(sys.argv[3]) if len(sys.argv)>3 else 0.10
import os; db=np.load('db.npy'); q=db<float(os.environ.get('THR','-42'))
a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i','audio16k.wav','-f','f32le','-'],capture_output=True).stdout,np.float32)
i=int(T0*100); cuts=[T0]
while i<int(T1*100):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if (j-i)/100>=MIN: cuts.append((i/100,j/100))
        i=j
    else: i+=1
segs=[]; cur=T0
for c in cuts[1:]:
    if c[0]-cur>0.15: segs.append((cur,c[0]))
    cur=c[1]
if T1-cur>0.15: segs.append((cur,T1))
m=Model('/tmp/claude-0/-home-user-Box/040acad2-6470-5d27-96c4-1c28d2fc55c2/scratchpad/whisper/ggml-large-v3-turbo.bin',n_threads=4,language='en',print_progress=False,print_realtime=False)
out=open('phrases.tsv','a')
for s,e in segs:
    x=a[int((s-0.05)*16000):int((e+0.05)*16000)]
    x=np.concatenate([np.zeros(8000,np.float32),x,np.zeros(8000,np.float32)])
    t=' '.join(g.text.strip() for g in m.transcribe(x))
    line=f'{s:.2f}\t{e:.2f}\t{t}'; print(line,flush=True); out.write(line+'\n')
