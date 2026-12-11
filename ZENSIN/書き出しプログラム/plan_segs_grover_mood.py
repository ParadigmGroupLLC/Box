import numpy as np, json
db=np.load("db.npy"); OFF=0
# ティム・グローバー「気分に、決めさせるな。」（2026-12-11）
# clip.mp4 の 0 秒 = 元動画（O_00ysamInM）の 3600 秒。3600〜3720秒を 3840x2160 → 1920x1080（lanczos）で切り出している
# 境界は、語ごとの文字起こし（cl_words.tsv）と db.npy の無音で決めた
PARTS=[(38.52,42.45),   # success and winning is what you do despite how you feel.（前の「is」は 38.08〜38.36。外して success から始める）
       (43.45,46.90),   # Despite how, it's despite.
       (76.85,83.65),   # So I got this battle ... every single day between what's in here and what's in here.（76.85〜78.08 は2人が映る引きの画）
       (85.50,90.25),   # （前の「I got,」は外す）if I let my feelings win all the time, I wouldn't be sitting here with you.
       (92.30,97.10),   # I wouldn't be working with the clients that I have.
       (97.10,112.30)]  # I can't let my feelings always dictate how I'm going to show up because I'm not only showing up for myself, I'm showing up for so many other people.
# 外したところ：56.06〜58.80 It's taking action...（聞き手の画・話し手が聞き手の可能性）、59.07〜61.78 F my feelings（下品な言葉）、68.16〜76.80（聞き手の発言と相づち）
PRE,POST,CAP,K=0.10,0.14,0.60,0.30  # 本当の無音だけを詰める
s=db; thr=-42.0
idx=lambda t:int(round((t-OFF)*100))
P2=[]
for A,B in PARTS:
    v=s[idx(A):idx(B)]>=thr; on=np.nonzero(v)[0]
    a=max(A,A+on[0]/100-PRE); b=min(B,A+on[-1]/100+0.01+POST)
    P2.append((round(a,2),round(b,2)))
segs=[]
for A,B in P2:
    v=s[idx(A):idx(B)]<thr; cur=A; i=0
    while i<len(v):
        if v[i]:
            j=i
            while j<len(v) and v[j]: j+=1
            p0,p1=A+i/100,A+j/100
            if p1-p0>CAP and p0>A+0.05 and p1<B-0.05:
                segs.append((round(cur,2),round(p0+POST,2))); cur=round(p1-PRE,2)
            i=j
        else: i+=1
    segs.append((round(cur,2),B))
tot=sum(b-a for a,b in segs)
json.dump({'segs':segs,'subs':[],'total':tot},open('plan.json','w'))
print('区間（詰めたあと）')
for a,b in segs: print(f'  {a:6.2f}〜{b:6.2f}  {b-a:5.2f}秒')
print(len(segs),'区間  合計',round(tot,2),'秒')
