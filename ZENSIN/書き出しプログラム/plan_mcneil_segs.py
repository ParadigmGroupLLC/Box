# ジョン・マクニール 案A「完璧を待つな。まず始めろ。」（2026-12-26。plan_rober_segs.py から）。案の「つなぐ区間」（声の固まり）から、間を 0.13秒（前 0.06・後ろ 0.07）に詰めた区間を作る
# 使い方（作業フォルダで）：python3 -I plan_mcneil_segs.py A   → plan.json（clip の秒）と shots.json
# clip.mkv は元 1650〜1760秒（clip = 元−1650）。元 1650〜1738.42 は本人の画を 2340x1316（x 980・y 110）、1738.42〜 は引きの画を 1440x810（x 2400・y 175）で切り出し、1020x574 に縮めたもの（24fps）
import numpy as np, json, sys
PLAN=sys.argv[1]
db=np.load("db.npy")
THR=-45.0          # この回の部屋の音は −50〜−80dB。言葉の間のくぼみは −30〜−40dB なので、−45dB より下を無音とみる
PRE,POST=0.06,0.07 # 残す間：前 0.06秒・後ろ 0.07秒（あわせて 0.13秒。井上尚弥のテンポ版と同じ）
EXT=0.25
CAP=0.15           # 固まりの中の 0.15秒より長い無音も詰める
c=lambda t: t-1650
# 本人の画（元の秒。場面の切り替わりを測った値）。1698.04〜1700.04・1711.46〜1723.12・1754.75〜 は司会の画（使う区間には入れない）
SHOT=[(1653.92,1698.04),(1700.04,1711.46),(1723.12,1754.75)]
# この回の部屋の音は −60〜−80dB。言葉の間のくぼみは −40〜−55dB なので、ふつうの −45dB で無音とみる
TH=np.full(len(db),THR,np.float32)
# 端は、声の大きさ（db.npy）で声の頭と終わりを測り、large-v3-turbo で切り出して起こし直して確かめた秒（2026-12-26）
CARDS=[[(1656.39,1663.90)],          # 1 a lot of people have a need to have perfect information so that they can feel good about a decision.（頭の「I think broadly,」は入れない。1655.7〜1656.4 の間で切る）
       [(1664.65,1668.32)],          # 2 And what I've found is you're rarely going to have perfect information.
       [(1669.25,1671.22)],          # 3 And a lot of your suppositions at the start are going to be wrong.
       [(1671.95,1673.62,"E")],      # 4 So you might as well just get started.（字幕が 1.5秒より短くならないよう、後ろの間を約0.4秒残す）
       [(1674.20,1677.14)],          # 5 Don't wait for perfect information. Just get started.
       [(1677.94,1679.62)],          # 6 And you'll kind of figure it out as you go.
       [(1689.42,1691.56)],          # 7 But I've found if you just get started,
       [(1692.09,1697.71)],          # 8 you're going to find the parameters that will lead you to more comfort around the final decision that you'll make.（1698.04 から司会の画）
       [(1700.10,1703.41)],          # 9 Action creates more information. Information creates more certainty.（司会の「Action creates information.」1698.2〜1699.6 は入れない）
       [(1723.36,1730.23,"E")],      # 10 That's that feedback loop speed. And so like you start to learn and you're building an advantage as long as you're moving, as long as you got started.
                                     #    11枚目は頭に前の間（0.06秒）を付けられない（「point」が入る）ので、10枚目の後ろの間を 0.14秒残して（1730.09〜1730.23。1730.14 の小さな音 −38dB を含む）、間を 0.13秒くらいにする。詰めたままだと「started」と「if」がつながり、起こすと「started and if」「started one if」になった
       [(1731.16,1737.10,"S")],      # 11 （But to your point,）if you don't get started, now you're way behind on the learning curve. And a lot of learning curves accelerate.
                                     #    「But to your point,」（司会への返し、1730.78〜1731.10）は入れない（音も残さない）。1731.10〜1731.15 は「point」の t の名残（ここから起こすと「Point,」）。「if」の母音の立ち上がり 1731.16 から。1731.18〜1731.24 から起こすと「And if…」と聞こえるため（母音の頭が欠ける）
       [(1750.36,1754.68,"E")]]      # 12 If you make them and learn, you're going to be several steps ahead in the race and hard to catch.（引きの画。1754.75 から司会の画）
for k in range(len(sys.argv)-2):  # 直し：python3 plan.py A 5:2:709.70,710.12 のように「カード:固まり:始,終」
    ci,ki,v=sys.argv[2+k].split(':'); a,b=map(float,v.split(',')); CARDS[int(ci)-1][int(ki)-1]=(a,b)+tuple(CARDS[int(ci)-1][int(ki)-1][2:])
I=lambda t:int(round(c(t)*100))
segs=[]; card_first=[]; log=[]
# 元で 0.5秒より近い固まりどうしは、あいだを切らずにつなげる（あいだが本当の無音なら、下の「中の間」で詰まる。
#   無音でない短いすき間（語尾の息、次の語の頭）を切ると、言葉の頭や終わりが欠けるため）
G=[]
# 固まりの3つ目に "S"（頭）・"E"（尾）を書いた端は、広げず・間も付けず、その秒でそのまま切る（言葉の切れ目を起こして確かめた端）
for ci,card in enumerate(CARDS):
    for ki,ch in enumerate(card):
        s,e=ch[0],ch[1]; f=ch[2] if len(ch)>2 else ""
        if ki==0: card_first.append(s)
        if G and 0<=s-G[-1][1]<0.5: G[-1][1]=e; G[-1][3]=("E" in f)
        else: G.append([s,e,("S" in f),("E" in f)])
for s,e,fS,fE in G:
    s2=s; n=0
    while n<EXT*100 and db[I(s2)-1]>=TH[I(s2)-1]: s2-=0.01; n+=1
    capS=n>=EXT*100 or fS
    e2=e; n=0
    while n<EXT*100 and db[I(e2)]>=TH[I(e2)]: e2+=0.01; n+=1
    capE=n>=EXT*100 or fE
    # 上限まで広げても無音に届かない端は、となりの言葉に続いている所（案で、言葉の切れ目を起こして確かめた端）。広げずに、案の端でそのまま切る
    if capS: s2=s
    if capE: e2=e
    a=round(s2-(0 if capS else PRE),2); b=round(e2+(0 if capE else POST),2)
    # 前後に付ける間の中に、となりの言葉の端（−45dB 以上）が入るときは、そこまで間をせまくする
    #   （2026-12-23 C案1枚目：2724.76 の前の間に「Because」の終わり（2724.60〜2724.62）が入り、起こすと「Because the time…」になった）
    while not capS and a<s2 and (db[I(a):I(s2)]>=TH[I(a):I(s2)]).any(): a=round(a+0.01,2)
    while not capE and b>e2 and (db[I(e2):I(b)]>=TH[I(e2):I(b)]).any(): b=round(b-0.01,2)
    log.append(f"元 {s:.2f}〜{e:.2f} → 声 {s2:.2f}〜{e2:.2f}{' 頭はそのまま' if capS else ''}{' 尾はそのまま' if capE else ''}  区間 {a:.2f}〜{b:.2f}")
    segs.append([a,b])
# 固まりの中の長い無音も詰める
out=[]
for a,b in segs:
    v=db[I(a):I(b)]<TH[I(a):I(b)]; cur=a; i=0
    while i<len(v):
        if v[i]:
            j=i
            while j<len(v) and v[j]: j+=1
            p0,p1=a+i/100,a+j/100
            if p1-p0>CAP and p0>a+0.05 and p1<b-0.05:
                out.append([round(cur,2),round(p0+POST,2)]); cur=round(p1-PRE,2); log.append(f"   中の間 {p0:.2f}〜{p1:.2f} を詰めた")
            i=j
        else: i+=1
    out.append([round(cur,2),b])
segs=out
print("\n".join(log))
# 画（clip の秒で、clip 全体を切れ目なく分ける）：本人の画はそのまま、司会の画の所は、前半はその直前・後半はその直後の本人の1コマを止める
#   render の pieces() は短い間をまたいで画をまとめるので、区間の外も含めて全部を覆っておく
CROP=[1020,574,0,0]
CL=[(round(c(a),3),round(c(b),3)) for a,b in SHOT]
END=float(sys.argv[2]) if len(sys.argv)>2 and ':' not in sys.argv[2] else 110.0
shots_c=[]; t=0.0
for k,(a,b) in enumerate(CL):
    if a>t+0.001:
        if k==0: shots_c.append([t,a,["hold",round(a+0.03,3),CROP]])
        else:
            m=round((t+a)/2,3); shots_c.append([t,m,["hold",round(t-0.07,3),CROP]]); shots_c.append([m,a,["hold",round(a+0.03,3),CROP]])
    shots_c.append([max(a,t),b,CROP]); t=b
shots_c.append([t,END,["hold",round(t-0.07,3),CROP]])
for a,b in segs:
    for s0,s1,cr in shots_c:
        lo,hi=max(c(a),s0),min(c(b),s1)
        if hi>lo+0.001 and cr[0]=="hold": print(f"  画を止める clip {lo:.2f}〜{hi:.2f}（元 {lo+(a-c(a)):.2f}〜。clip {cr[1]} の1コマ）")
segs_c=[[round(c(a),2),round(c(b),2)] for a,b in segs]
XF=0.03; tot=sum(b-a for a,b in segs_c)-XF*(len(segs_c)-1)
json.dump({"segs":segs_c,"subs":[],"total":round(tot,2)},open("plan.json","w"))
json.dump({"shots":shots_c,"card_first_src":card_first,"card_first_clip":[round(c(x),2) for x in card_first]},open("shots.json","w"))
print(len(segs_c),"区間  合計",round(tot,2),"秒（1倍）")
