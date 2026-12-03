import numpy as np, json
db=np.load("db.npy"); OFF=0
# 話の順：お金は作る人に集まり、取る人からは逃げる → 人には2種類いる → 作る人は豊かさを信じる → 取る人は自分にはできないと思う → まず作る人であれ
PARTS=[(86.20,91.40),(5.30,12.05),(12.85,30.60),(92.10,96.10)]
PRE,POST,CAP,K=0.10,0.14,0.40,0.30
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
print(P2); print(segs); print(len(segs),round(tot,2))
