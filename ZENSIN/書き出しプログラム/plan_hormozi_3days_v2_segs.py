import numpy as np, json
db=np.load("db.npy"); OFF=0
# ホルモジ⑤「3日で、3か月分の仕事をした。」1分版（2026-12-08 の指示「何を伝えたいのかわかりにくいから1分の動画で直して」）
# clip.mov の 0 秒 = 元動画の 4140 秒。0〜92秒を 4K のまま切り出している（前回は 4148 秒から80秒だった）
# 場面の変わり目（clip の秒）：34.20／41.61／85.59／91.09
#   0〜34.20 話者 ／ 34.20〜41.61 2人の引き ／ 41.61〜85.59 話者 ／ 85.59〜91.09 聞き手
# ★ 27.9〜32.4 は、元動画に焼き込まれた他チャンネルの登録ボタン（人名入り）が画面の下に出る。
#   カードの切り取り（SPK=2880x1620+720+180）に入ってしまうので、この範囲は使わない。
#   前回の版はここを使っていて、出来上がりの 14.0〜15.6秒に白い箱が映り込んでいた
# 前回わかりにくかった点の直し：
#   (1) 話の前提「人より多く動く人が、多く結果を出す」を頭に足した（5.10〜9.40）
#   (2) 「12の作業 × 週1回 ＝ 3か月」という計算を字幕で言い切るようにした
#   (3) 締めに「何をあきらめるか決める → 環境を変える → 欲しいもの以外を消す」を足した（71.20〜85.30）
# 入れないもの：言いよどみ「distracting, they're distracting」（66.42〜67.28 を飛ばす）、
#   聞き手の「Can we do it today?」、27.9〜32.4（登録ボタンが映る範囲）
PARTS=[(49.80,51.85),(5.10,9.40),(13.50,23.40),(24.34,26.70),(32.88,34.42),
       (36.50,40.45),(42.70,47.65),(51.80,58.85),(61.50,66.42),(67.28,68.85),
       (71.20,85.30)]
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
