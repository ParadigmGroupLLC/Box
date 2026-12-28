# cut_audio.py：plan.json の区間（clip の秒）を clip.mkv の音から切り出し、つなぎ目を 0.03秒重ねて cutA.wav にする（2026-12-28 にここに置いた。
#   scratchpad に置いていたものが消えたので、cut_audio_mel_proud.py などと同じ作りで書き直した。元は clip.mov、ここでは SRC（ふだん clip.mkv））
import json,subprocess,numpy as np,os
P=json.load(open('plan.json')); SR=48000; XF=int(0.03*SR); SRC=os.environ.get('SRC','clip.mkv')
a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',SRC,'-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
out=np.zeros((0,2),np.float32)
for s,e in P['segs']:
    i0=int(round(s*SR)); i1=int(round(e*SR)); seg=a[i0:i1].copy()
    if len(out)>=XF and len(seg)>=XF:
        r=np.linspace(0,1,XF,dtype=np.float32)[:,None]
        out[-XF:]=out[-XF:]*(1-r)+seg[:XF]*r; seg=seg[XF:]
    out=np.concatenate([out,seg])
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s16le','cutA.wav'],input=out.tobytes(),check=True)
print('len',len(out)/SR)
