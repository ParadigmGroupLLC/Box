import numpy as np, json
db=np.load("db.npy"); OFF=0
# 話の順（「12の要素」から）：事業には12の要素があり、利益のレバーと呼ぶ → 大事なのは価格・商品・客層・利益・仕組み・人 → たいていは価格と客層 → 相場ではなく価値で値段をつける → 利益になるお客を増やす → 自分が入らなくても、右腕が進められる
PARTS=[(4.00,6.40),(9.96,11.20),(22.80,30.75),(46.50,52.85),(57.74,63.30),(66.30,70.18),(70.66,78.00),(78.34,79.80),(79.86,88.78),(89.16,96.44),(101.26,108.58)]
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
