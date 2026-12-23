# デイモンド・ジョン テンポ版（2026-12-23）。案の「つなぐ区間」（声の固まり）から、間を 0.13秒（前 0.06・後ろ 0.07）に詰めた区間を作る
# 使い方（作業フォルダで）：python3 -I plan_daymond_segs.py A|C   → plan.json（clip の秒）と shots.json
# 声の固まりの端は、帯域をしぼった声の包絡で決めたもの。全体の音量（db.npy、10ms）で −45dB を下回るまで外へ広げてから（最大 0.25秒）、前後の間を付ける
import numpy as np, json, sys
PLAN=sys.argv[1]
db=np.load("db.npy")
THR=-45.0          # この回の部屋の音は −50〜−80dB。言葉の間のくぼみは −30〜−40dB なので、−45dB より下を無音とみる
PRE,POST=0.06,0.07 # 残す間：前 0.06秒・後ろ 0.07秒（あわせて 0.13秒。井上尚弥のテンポ版と同じ）
EXT=0.25
CAP=0.15           # 固まりの中の 0.15秒より長い無音も詰める
if PLAN=="A":
    # clip.mkv：clip 0〜85 = 元 685〜770（clip = 元−685）、clip 85〜95 = 元 2640〜2650（clip = 元−2555）
    c=lambda t: t-685 if t<1000 else t-2555
    # デイモンドの画の範囲（元の秒）。この外は聞き手の画なので、いちばん近いデイモンドの1コマを止めて使う
    SHOT=[(686.94,710.08),(712.21,744.58),(751.63,770.00),(2640.05,2679.51)]  # 3つ目の画は 775.15 まで続くが、clip の1つ目は元 770.00 まで
    CARDS=[[(703.70,704.42),(704.56,705.90)],                     # 1 Money is a great slave, but a horrible master.
           [(687.92,690.61)],                                     # 2 when I first doing the $100 million, I would have said,
           [(693.03,696.21),(696.33,698.90)],                     # 3 this is going away tomorrow. How can I find a way to make this money work for me?
           [(698.90,699.39),(699.53,700.91),(701.47,703.53,"E")],  # 4 Because somebody had given me the gift of a great statement at that time.（案の 703.04 では time が入らない。time は 703.08〜703.52。そのあとの「they said」の前で切る）
           [(707.30,707.75),(707.92,709.04),(709.70,710.12)],     # 5 And I didn't fully comprehend that.（that は 709.7〜。案の 709.04 から広げた）
           [(712.17,714.91,"S"),(716.43,717.19),(717.64,718.41)],  # 6 If you do things for money, it's your master. You're the slave.（If は 712.20〜712.23 と短い。つなぎ目の 30ms の重なりで消えないよう 712.17 から）
           [(718.69,719.85),(720.60,723.03),(723.21,724.87)],     # 7 And you will either run through it too soon, find yourself in the wrong place because of it,
           [(725.10,726.80)],                                     # 8 and it won't bring you joy.
           [(726.90,727.13),(727.25,728.91),(729.79,730.96),(731.14,731.85)],  # 9 But if money is the slave and you put it to work for you,
           [(759.90,760.91),(761.12,762.18),(763.42,764.14),(764.26,765.12)],  # 10 you're fueling your future with the right way,（762.18〜763.42 の言い直し「your, your」は切る）
           [(765.49,765.81),(765.98,767.62)],                     # 11 not always chasing. Because when is enough enough?
           [(2643.96,2647.00)]]                                   # 12 Never make that the leading factor to why you will be doing things.（案の 2646.75 では things の s が欠けるので 2647.00 まで。2647.02 から聞き手の「Hmm」）
else:
    c=lambda t: t-2638
    SHOT=[(2640.05,2679.51),(2685.52,2730.50)]
    CARDS=[[(2724.78,2727.75,"S")],   # 1 The time is something you never get back. The money you can get back.（2724.76 より前は Because の終わり。2724.78 からだと2つの起こし方とも「The time…」）
           [(2639.96,2640.92),(2641.63,2642.30),(2642.55,2643.90)],
           [(2643.96,2647.00)],   # things の s まで（2647.02 から聞き手の「Hmm」）
           [(2649.25,2650.14),(2651.90,2653.01),(2653.32,2654.70)],
           [(2663.75,2664.18),(2664.31,2664.90),(2665.23,2666.99),(2667.17,2668.16),(2668.29,2668.83)],
           [(2668.96,2671.76),(2672.63,2673.80)],
           [(2673.80,2675.02),(2675.41,2676.43),(2676.63,2677.56)],
           [(2686.12,2687.26),(2688.27,2689.80)],
           [(2689.80,2689.96),(2690.70,2692.25),(2692.39,2694.60)],
           [(2694.60,2695.22),(2695.39,2699.53),(2700.45,2701.16),(2701.31,2701.84)],   # 10 案の 2700.25〜2700.33 は言い直しの「to」（to, to test）なので外した
           [(2715.02,2717.04),(2717.51,2720.66)],
           [(2722.11,2724.645,"E")]]  # 2026-12-23 終わりを延ばした版：「first」は 2724.64 まで（2724.47 では「fir」で切れていた）。2724.66 から次の「Because」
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
    while n<EXT*100 and db[I(s2)-1]>=THR: s2-=0.01; n+=1
    capS=n>=EXT*100 or fS
    e2=e; n=0
    while n<EXT*100 and db[I(e2)]>=THR: e2+=0.01; n+=1
    capE=n>=EXT*100 or fE
    # 上限まで広げても無音に届かない端は、となりの言葉に続いている所（案で、言葉の切れ目を起こして確かめた端）。広げずに、案の端でそのまま切る
    if capS: s2=s
    if capE: e2=e
    a=round(s2-(0 if capS else PRE),2); b=round(e2+(0 if capE else POST),2)
    # 前後に付ける間の中に、となりの言葉の端（−45dB 以上）が入るときは、そこまで間をせまくする
    #   （2026-12-23 C案1枚目：2724.76 の前の間に「Because」の終わり（2724.60〜2724.62）が入り、起こすと「Because the time…」になった）
    while not capS and a<s2 and db[I(a):I(s2)].max()>=THR: a=round(a+0.01,2)
    while not capE and b>e2 and db[I(e2):I(b)].max()>=THR: b=round(b-0.01,2)
    log.append(f"元 {s:.2f}〜{e:.2f} → 声 {s2:.2f}〜{e2:.2f}{' 頭はそのまま' if capS else ''}{' 尾はそのまま' if capE else ''}  区間 {a:.2f}〜{b:.2f}")
    segs.append([a,b])
# 固まりの中の長い無音も詰める
out=[]
for a,b in segs:
    v=db[I(a):I(b)]<THR; cur=a; i=0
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
# 画（clip の秒で、clip 全体を切れ目なく分ける）：デイモンドの画はそのまま、聞き手の画の所は、前半はその直前・後半はその直後のデイモンドの1コマを止める
#   render の pieces() は短い間をまたいで画をまとめるので、区間の外も含めて全部を覆っておく
CROP=[1020,574,0,0]
CL=[(round(c(a),3),round(c(b),3)) for a,b in SHOT]
END=float(sys.argv[2]) if len(sys.argv)>2 and ':' not in sys.argv[2] else 200.0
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
