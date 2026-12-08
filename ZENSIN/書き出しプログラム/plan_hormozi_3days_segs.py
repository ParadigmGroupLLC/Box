import numpy as np, json
db=np.load("db.npy"); OFF=0
# ホルモジ⑤「3日で、3か月分の仕事をした。」
# clip.mov の 0 秒 = 元動画の 4148 秒（69:08）。0〜80秒を 4K のまま切り出している
# 場面の変わり目と、誰が映るか（clip の秒）：
#   0〜26.19 話者 ／ 26.19〜33.60 2人の引き ／ 33.60〜77.58 話者 ／ 77.58〜 聞き手
# 使ったのは話者が映る所だけ。2人の引きも聞き手も入れていない
# 話の順：フック（3日で3か月分）→ ある部門を任された → 初日に「で、どうする？」→「いつまでに？」→
#   「来週の会議までに」→「何時間かかる？」→「4時間くらい」→ その日の4時間後に終わっていた →
#   「今夜は何ができる？」→ 12の作業を週1回なら → 20倍の速さで進んだ → 速さではなく、むだを消すこと
# 入れないもの：2人の引きにかかる所（26.19〜33.60 の「Can we do it today?／Exactly.／it's noon.／
#   Let's meet at four.／I'll give you an extra hour」）、言いよどみ（So in a company,／I don't know,／
#   And he said this thing.／So we just moved the b... along.／And so a lot of people think that）
# 「正午だから4時に会おう」の一言は 2人の引きにかかるので外した。かわりに字幕で「その日の4時間後」と出している
PARTS=[(41.94,43.90),(6.80,10.30),(10.70,15.40),(16.46,17.50),(17.54,20.45),
       (20.50,22.46),(24.70,26.18),(35.40,36.84),(37.04,39.70),(44.04,50.45),(53.50,56.44)]
PRE,POST,CAP,K=0.10,0.14,0.60,0.30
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
print(segs); print(len(segs),round(tot,2))
