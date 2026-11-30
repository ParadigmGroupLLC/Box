import numpy as np, json
db=np.load("db.npy"); OFF=0
# 話の順：目標の目的は手に入れることじゃない、どんな人間になるか → それで幸せにも不幸にもなる → すぐ手に入るなら人は大事にしない → 苦労したものほど大事にする → 失敗は人生の一部、成功への踏み石 → 学べば失敗じゃない → 楽な道は探していない、そんなものはない
PARTS=[(73.71,77.71),(78.11,80.40),(53.07,55.53),(57.47,59.13),(67.10,71.19),(8.72,10.78),(11.70,15.73),(16.20,17.42),(17.80,20.31),(81.62,83.27),(84.05,84.87)]
PRE,POST,CAP,K=0.10,0.14,0.40,0.30
s=db; thr=-33.0  # 元の音に完全な無音（−81dB）が混じるので、割合ではなく決まった大きさで判定する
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
