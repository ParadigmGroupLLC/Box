import numpy as np, json
db=np.load("db.npy"); OFF=0
# 話の順：努力の量と稼ぐ額はほぼ関係ない → 努力で金持ちになれるなら職人はもっと稼いでいる → でもそうなっていない → 私は働き者タイプ → 「よく働くね」と言われてうれしいのは危ない合図 → 優先順位・線引き・人に任せることができていないということ
PARTS=[(7.26,10.80),(11.80,17.20),(17.75,18.60),(30.15,32.60),(33.20,34.60),(36.95,43.30),(47.40,48.95),(49.55,58.15)]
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
