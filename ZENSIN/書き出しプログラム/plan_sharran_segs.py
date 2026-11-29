import numpy as np, json
db=np.load("db.npy"); OFF=890
# 話の順：冒頭の一言 → 5年間の転売 → 現金が回らない → 友だちの二世帯住宅 → 5倍 → 税金 → まとめ
PARTS=[(904.35,907.25),(934.78,936.75),(940.55,945.95),(960.95,966.30),(968.05,970.65),(970.65,978.65),
       (981.85,983.62),(984.50,989.68),(989.68,992.70),(995.45,999.70),(1042.55,1052.95)]
PRE,POST,CAP,K=0.07,0.09,0.20,0.30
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
print(P2); print(len(segs),round(tot,2))
