import numpy as np, json
db=np.load("db.npy"); OFF=0
# ホルモジ④「そのランチ代は、2時間分の労働。」
# clip.mov の 0 秒 = 元動画の 2195 秒（36:35）。0〜120秒を 4K のまま切り出している
# 場面の変わり目と、誰が映るか（clip の秒）：
#   0〜19.42 話者 ／ 19.42〜21.82 聞き手 ／ 21.82〜24.16 話者 ／ 24.16〜26.76 聞き手
#   26.76〜31.43 話者 ／ 31.43〜33.97 2人の引き ／ 33.97〜40.41 話者
#   40.41〜42.41 聞き手 ／ 42.41〜69.40 話者 ／ 69.40〜70.90 聞き手 ／ 70.90〜 話者
# 話の順：フック（払うお金が働いた時間に見えてきた）→ 最低賃金で働いていた → 同僚は昼を買いに行く →
#   ついて行って12ドル →「それ、2時間分だよ」→ 働くのは5時間だけ・税引きあとのお金 →
#   毎回なら手元に残るのは3時間分 → 働いた分が半分になる → 変えなきゃいけない → 締め（お金の第一の決まり）
# 入れないもの：店名（Smoothie King・Coce）、「blender tender」、時給6.75ドルの一言（聞き手が映る所にかかるため）、
#   聞き手のあいづち（Peanut butter mood／Let's go, man／Exactly）、言いよどみ（And this is two.／And every time I, I go to eat lunch out）
# 40.41〜41.70 だけ聞き手が映る。「それ、2時間分だよ」は聞き手の言葉で、この一言がこの回の山なので残した
PARTS=[(6.92,12.05),(15.80,17.46),(27.00,30.60),(34.00,41.70),(42.45,48.65),
       (49.80,54.55),(54.74,58.70),(62.42,64.15),(108.58,111.10)]
PRE,POST,CAP,K=0.10,0.14,0.60,0.30  # ②と同じく、本当の無音だけを詰める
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
