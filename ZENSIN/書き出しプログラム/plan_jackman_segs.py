# ヒュー・ジャックマン 案A「いちばんの転機は、失敗の顔をしてやってくる。」（2026-12-28。plan_mcneil_segs.py から）。案の「つなぐ区間」（声の固まり）から、間を 0.13秒（前 0.06・後ろ 0.07）に詰めた区間を作る
# 使い方（作業フォルダで）：python3 -I plan_jackman_segs.py A   → plan.json（clip の秒）と shots.json
# clip.mkv は元 2940〜3220秒（clip = 元−2940）。引きの画を 768x432（x 256・y 60）で切り出し、1020x574 に広げたもの（左下の大学の帯を外す。元 59.94fps のまま）
import numpy as np, json, sys
PLAN=sys.argv[1]
db=np.load("db.npy")
THR=-45.0          # 前の回と同じ値。この回（屋外の式典）は言葉の間が −45〜−70dB。小さい声の頭（例「and」−50〜−60dB）は GAPEND で残す
PRE,POST=0.06,0.07 # 残す間：前 0.06秒・後ろ 0.07秒（あわせて 0.13秒。井上尚弥のテンポ版と同じ）
EXT=0.25
CAP=0.15           # 固まりの中の 0.15秒より長い無音も詰める
c=lambda t: t-2940
# 使う画は全部、引きの画（演台の本人）。元 3020〜3172.54 は使わない（寄りの画と別の話）
SHOT=[(2940.0,3020.0),(3172.54,3220.0)]
TH=np.full(len(db),THR,np.float32)
# 端は、声の大きさ（db.npy）で声の頭と終わりを測り、large-v3-turbo で切り出して起こし直して確かめた秒（2026-12-28）
CARDS=[[(2954.47,2961.37)],          # 1 In fact, usually, they're quiet, subtle, and even more often disguised as failure.
       [(2968.80,2970.50,"E")],      # 2 I was offered a movie.（声は 2969.78 まで。字幕が 1.5秒より短くならないよう、後ろの間を残す。次の「I'm not going to tell you…」は 2970.64 から）
       [(2977.81,2981.48,"E")],      # 3 But when I read the script, I just felt I wasn't right for it.（2981.45〜2981.54 の間で切る。うしろの「I felt it.」は入れない）
       [(2982.55,2985.27,"E")],      # 4 But it was this big opportunity on paper.（うしろの「It was one that I should be thrilled to do.」は入れない）
       [(2987.13,2989.30,"E")],      # 5 It was a huge step for my career.
       [(2989.30,2992.94,"S")],      # 6 So I went against that feeling, and I made the movie.
       [(2993.28,2998.01)],          # 7 And I remember sitting at that premiere, and my palms started to sweat.
       [(2999.02,3001.74)],          # 8 People were laughing right at the point where they were not meant to be laughing.
       [(3002.63,3006.90)],          # 9 The movie was not a hit. The promised franchise never materialized.
       [(3007.17,3012.67)],          # 10 But I learned a painful lesson in listening to that voice inside.
       [(3012.82,3018.89)],          # 11 And actually, I can see now that that ended up creating space for something else.
       [(3204.47,3206.26)],          # 12 My life has not gone the way I thought it would.
       [(3207.02,3212.04,"E")]]      # 13 A lot of the best things that have ever happened to me have been mistakes or failures（「failures」の直後で終える。元 3209.90〜3212.05 を起こすと「mistakes or failures」、〜3212.17 では「…failures or」。うしろの「or random classes…」は入れない）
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
# KEEP：0.13秒より長く残す間（元の秒：残す秒）。5枚目「It was a huge step | for my career.」の間（元 2988.01〜2988.72）は 0.40秒残す。
#   0.13秒に詰めると、5枚目の字幕「キャリアの／【大きな一歩】／だった」が約1.1秒しか出ないため（決まりは約1.5秒以上）
KEEP={2988.01:0.40}
# GAPEND：間の終わりを手前にする（元の秒：終わり）。7枚目「premiere | and my palms」の「and」は小さい声（−50〜−60dB）で 2996.16 から始まる。
#   −45dB で測ると間が 2996.30 までになり、「and」の頭が欠けて、起こすと「premiere, my palms」になった（2026-12-28）
GAPEND={2995.80:2996.14}
out=[]
for a,b in segs:
    v=db[I(a):I(b)]<TH[I(a):I(b)]; cur=a; i=0
    while i<len(v):
        if v[i]:
            j=i
            while j<len(v) and v[j]: j+=1
            p0,p1=a+i/100,a+j/100
            g=[v for kk,v in GAPEND.items() if abs(kk-p0)<0.05]
            if g: p1=min(p1,g[0])
            k=[v for kk,v in KEEP.items() if abs(kk-p0)<0.05]
            if k and p1-p0>k[0]:  # この間は k 秒残す（前後に半分ずつ）
                out.append([round(cur,2),round(p0+k[0]/2,2)]); cur=round(p1-k[0]/2,2); log.append(f"   中の間 {p0:.2f}〜{p1:.2f} を {k[0]}秒に詰めた")
            elif p1-p0>CAP and p0>a+0.05 and p1<b-0.05:
                out.append([round(cur,2),round(p0+POST,2)]); cur=round(p1-PRE,2); log.append(f"   中の間 {p0:.2f}〜{p1:.2f} を詰めた")
            i=j
        else: i+=1
    out.append([round(cur,2),b])
segs=out
print("\n".join(log))
# 画（clip の秒で、clip 全体を切れ目なく分ける）：SHOT の画はそのまま、その外（使わない所）は、前半はその直前・後半はその直後の1コマを止める（この回は全部引きの画で、使う区間は全部 SHOT の中）
#   render の pieces() は短い間をまたいで画をまとめるので、区間の外も含めて全部を覆っておく
CROP=[1020,574,0,0]
CL=[(round(c(a),3),round(c(b),3)) for a,b in SHOT]
END=float(sys.argv[2]) if len(sys.argv)>2 and ':' not in sys.argv[2] else 280.0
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
