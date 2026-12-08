import numpy as np, json
db=np.load("db.npy"); OFF=0
# ホルモジ①「失うものがない人が、一番強い。」
# clip.mov の 0 秒 = 元動画の 1880 秒（0〜100秒を切り出し）。4K のまま切り出している
# 話の順：フック（全部失ってもゼロに戻るだけ）→ 本編（お金はいるのか→今あるものを使う→持ち物より工夫する力→自力で成功した人も同じ場所にいた→同じ材料しかない＝失うものもない→だから一番手ごわい→見落とされている点→何度でも挑める→最初に選んだものが最後だと思っている→私も9つ目でやっとうまくいった）
# 入れないもの：宝くじのたとえ（51.3〜59、かけごとの絵が出るため）、洗車・芝刈りの具体例（59〜63、話が散るため）、
#   聞き手のあいづち「Yeah.」（24.1〜24.5／84.5〜85.0）、言い直しの「First rule.」「uh,」、言いよどみ（77.9〜78.6 の「And it took me,」）
# 40.0〜42.2秒のあたりは、番組の元の編集で聞き手が映る（カメラは2台）。字幕はそのまま出る
PARTS=[(47.32,49.75),(14.62,16.78),(19.82,21.22),(25.95,29.80),(30.19,35.45),
       (35.96,43.28),(43.56,46.42),(50.06,51.32),(63.82,67.45),(69.80,77.90),(78.60,83.20)]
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
