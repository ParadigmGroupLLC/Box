"""区間の案から、テンポ版（中の間は 0.13秒、つなぎ目も 0.13秒、1.1倍）の見込みの長さと、カードごとのリールの秒を出す。
使い方: python3 -I est_rober.py <wav16k> <plans.json>"""
import sys,json,subprocess,numpy as np
wav,pj=sys.argv[1],sys.argv[2]; SP=1.1; GAP=0.13; THR=-45; MINP=0.15
x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',wav,'-af','highpass=f=250,lowpass=f=3500','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
h=160; n=len(x)//h; db=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9)
def dur(a,b):
    s=db[int(a*100):int(b*100)]<THR; d=b-a; i=0
    while i<len(s):
        if s[i]:
            k=i
            while k<len(s) and s[k]: k+=1
            L=(k-i)/100
            if L>MINP and i>0 and k<len(s): d-=L-GAP
            i=k
        else: i+=1
    return d
P=json.load(open(pj))
for name,cards in P.items():
    t=0; print('==',name)
    for c in cards:
        d=sum(dur(a,b) for a,b in c['segs'])+GAP*(len(c['segs'])-1)
        r0=t/SP; t+=d+GAP; r1=(t-GAP)/SP
        print(f"  {r0:5.1f}〜{r1:5.1f}（{r1-r0:.1f}秒）{' ＋ '.join(f'{a:.2f}〜{b:.2f}' for a,b in c['segs'])}  {c['text']}")
    print(f'  合計 約{(t-GAP)/SP:.1f}秒')
