import numpy as np, json
db=np.load("db.npy"); OFF=0
# マイケル・ジョーダン C案（2026-12-20）。clip.mkv は元動画（XLzBMGXfK4c）の3か所をつないだもの：
#   clip 0〜100 = 元 340〜440（clip = 元−340）、clip 100〜200 = 元 1100〜1200（clip = 元−1000）、clip 200〜322 = 元 1270〜1392（clip = 元−1070）
# (始まり, 終わり, 間を詰めるか)。clip の秒
PARTS=[(305.95,310.62,True),   # 1 Because limits, like fears, are often just an illusion.（元 1375.95〜1380.62。次の Thank you の前で切る）
       (303.85,305.65,False),  # 2 Never say never.（元 1373.85〜1375.65。声は約0.9秒。字幕を約1.8秒見せるため、うしろの間（会場の音）を詰めずに残す）
       (43.20,48.75,True),     # 3 Leroy Smith was a guy, when I got cut, he made the team on the varsity team.（元 383.20〜388.75。次の And he's here tonight の前）
       (57.82,60.02,True),     # 4 But he started the whole process for me（元 397.82〜400.02。because when he made the team and I didn't, は切る）
       (62.10,68.95,True),     # 5・6 I wanted to prove not just to Leroy Smith, not just to myself, but to the coach who actually picked Leroy over me,（元 402.10〜408.95。続きの I wanted to make sure… は使わない）
       (138.98,142.55,True),   # 7 Oh, scoring champion can't win an NBA title.（元 1138.98〜1142.55）
       (148.82,157.97,True),   # 8・9・10 You know, I had to listen to all this. And that put so much wood on that fire that it kept me each and every day trying to get better as a basketball player.（元 1148.82〜1157.97。あいだの Magic Johnson / Larry Bird… は切る。次の Now, の前）
       (293.60,298.10,True)]   # 11 One day you might look up and see me playing the game at 50.（元 1363.60〜1368.10。このあとの客席の笑いは入れない）
PRE,POST,CAP,K=0.10,0.14,0.60,0.30  # 前の版と同じ（本当の無音だけを詰める）
s=db; thr=-38.0  # 前の版と同じ。会場の音が -40〜-45dB あるので、-38dB より下を無音とみる
idx=lambda t:int(round((t-OFF)*100))
P2=[]
for A,B,C in PARTS:
    if not C: P2.append((A,B,C)); continue
    v=s[idx(A):idx(B)]>=thr; on=np.nonzero(v)[0]
    if len(on)==0: P2.append((A,B,C)); continue
    a=max(A,A+on[0]/100-PRE); b=min(B,A+on[-1]/100+0.01+POST)
    P2.append((round(a,2),round(b,2),C))
segs=[]
for A,B,C in P2:
    if not C: segs.append((A,B)); continue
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
