import numpy as np, json
db=np.load("db.npy"); OFF=0
# 話の順：フック（自分を誇れる生き方を）→ 本編（人に振り回されなくなると元気が戻る → 人がどう思うかは変えられない → 自分が自分をどう思うか → 自分を誇れる生き方をすれば、人の悪い評価は気にならない）
# clip.mov の 0 秒 = 元動画の 1115 秒。頭の弱い「And」（3.92）は使わず「when」（4.79）から。フックも「And」を外して「when」（24.62）から。最後の「opinion.」のあとの司会のあいづち（32.72〜）は入れない。呼びかけの「Lewis,」（26.36〜26.86）はカット
PARTS=[(24.62,26.36),(26.86,28.30),(4.70,26.36),(26.86,32.56)]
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
