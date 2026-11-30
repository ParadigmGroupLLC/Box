import numpy as np, json
db=np.load("db.npy"); OFF=0
# 話の順：時間をお金に換えている、それは最悪の取引 → お金持ちは持つ側、消費する側じゃない → 貧しい人は消費する側 → 稼ぎの何割かは一生手をつけないと決める → 増やして一生の収入にする
PARTS=[(28.95,30.13),(30.65,32.54),(14.37,16.62),(17.32,18.29),(19.98,21.63),(44.11,48.21),(52.70,60.28)]
PRE,POST,CAP,K=0.10,0.14,0.40,0.30
s=db; thr=-42.0  # 元の音に完全な無音（−81dB）が混じるので、割合ではなく決まった大きさで判定する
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
