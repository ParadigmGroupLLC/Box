import numpy as np, json
db=np.load("db.npy"); OFF=0
# 話の順：フック（本当に止まっている人なんていない）→ 本編（心の中がざわつくとき → 自分で分かっていた → 止まっている人は少し目が覚めただけ → どうすればいいか分からない → 「じゃあ、どうしたい？」でずれが見える → 内側からのやる気）
# clip.mov の 0 秒 = 元動画の 3718 秒。お酒と「walking red flag」（9.27〜15.30）、司会との「intention」の言葉遊び（26.4〜35.4）、あいづち（Yep・Yes）は入れない。フックは「Like」を外して「Nobody's」（25.24）から
PARTS=[(25.24,26.34),(2.80,8.95),(15.30,24.44),(35.40,47.14),(47.60,59.04),(60.20,62.33)]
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
