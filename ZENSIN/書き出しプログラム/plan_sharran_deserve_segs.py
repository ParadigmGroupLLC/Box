import numpy as np, json
db=np.load("db.npy"); OFF=0
# 話の順：冒頭の一言 → deserve とは → コービー → タイガー・オプラ → 定義 → コービーの例 → あなたも同じ → 締めの一言
PARTS=[(8.05,15.95),(15.95,20.05),(20.15,21.35),(21.35,25.0),(25.95,29.9),(30.7,38.45),(38.7,44.9),(45.15,49.3),(49.3,52.95),(53.3,60.8)]
PRE,POST,CAP,K=0.10,0.14,0.40,0.30
s=db; fl=np.percentile(s,10); pk=np.percentile(s,90); thr=fl+K*(pk-fl)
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
print(P2); print(segs); print(len(segs),round(tot,2))
