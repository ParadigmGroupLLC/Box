import numpy as np, json
db=np.load("db.npy"); OFF=0
# 話の順（⑤ 成功に、天才はいらない。）：作り話は「天才でないと成功しない」→ 本当は、人のやり方をまねて、たしかな仕組みを続けること → 退屈でも続ければ成功しやすい → 知り合いの億万長者の例（会社を買い、仕組みを入れ、問題を直して売った）→ 失敗するのは新しいものを追いかけ続けるから、続けたからではない
PARTS=[(86.90,100.15),(100.15,105.51),(3.30,14.56),(15.80,21.08),(21.50,49.64),(105.51,109.52),(109.88,113.50)]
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
