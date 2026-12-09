import json,subprocess,numpy as np,sys
P=json.load(open('plan.json')); OFF=0; SR=48000; XF=int(0.03*SR)
a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i','clipaudio.wav','-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
out=np.zeros((0,2),np.float32)
for s,e in P['segs']:
    i0=int(round((s-OFF)*SR)); i1=int(round((e-OFF)*SR)); seg=a[i0:i1].copy()
    if len(out)>=XF and len(seg)>=XF:
        r=np.linspace(0,1,XF,dtype=np.float32)[:,None]
        out[-XF:]=out[-XF:]*(1-r)+seg[:XF]*r; seg=seg[XF:]
    out=np.concatenate([out,seg])
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s16le','cutA.wav'],input=out.tobytes(),check=True)
print('len',len(out)/SR)
