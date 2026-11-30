# 使い方: python3 ../tony/probe.py a-b a-b ...   その区間だけを書き起こして、切る位置が合っているか確かめる
import sys,subprocess,numpy as np
from pywhispercpp.model import Model
a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i','audio16k.wav','-f','f32le','-'],capture_output=True).stdout,np.float32)
m=Model('/tmp/claude-0/-home-user-Box/040acad2-6470-5d27-96c4-1c28d2fc55c2/scratchpad/whisper/ggml-large-v3-turbo.bin',n_threads=4,language='en',print_progress=False,print_realtime=False)
for tok in sys.argv[1:]:
    s,e=map(float,tok.split('-'))
    x=np.concatenate([np.zeros(8000,np.float32),a[int(s*16000):int(e*16000)],np.zeros(8000,np.float32)])
    print(tok,'|',' '.join(g.text.strip() for g in m.transcribe(x)),flush=True)
