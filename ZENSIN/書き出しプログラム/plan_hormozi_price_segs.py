import numpy as np, json
db=np.load("db.npy"); OFF=0
# ホルモジ②「欲しいものの値段は、変えられない。」
# clip.mov の 0 秒 = 元動画の 3720 秒（62:00）。0〜80秒を 4K のまま切り出している
# 場面の変わり目は 0.20 と 11.54 の2か所だけ。11.54秒から最後までホルモジ1人の映像が続く（聞き手は映らない）
# 話の順：フック（値段は変えられない）→ 本編（好きなものと引きかえる覚悟→若い人はここでつまずく→
#   「時間が」「失敗が」「こわい」→だから足を止めて部屋にこもる→まず「自分のせいだ」と言う→
#   今あるものは全部自分のせい→自分のせいなら自分で変えられる→自分のものでないと変えられない→全部を引き受ける）
# 入れないもの：司会の質問（0〜11.3）、言いよどみの「of basically」（28.55〜29.05）、
#   「So that's number one.」（61.0〜）と「The second thing is」（63.38〜、次の話に移るため）
PARTS=[(17.74,24.20),(12.36,16.15),(24.42,28.52),(29.05,44.30),(44.98,48.45),
       (49.50,51.28),(51.44,54.20),(54.50,57.00),(58.22,60.80)]
PRE,POST,CAP,K=0.10,0.14,0.60,0.30  # ②は話の間（ま）が長いので、本当の無音だけを詰める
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
