# ヒュー・ジャックマン 作り直し（案B「最高の出来事は、失敗の顔をしてやってくる。」。2026-12-28。plan_jackman_segs.py から）。結論→理由→例→結論の順に、元の区間を並べかえてつなぐ。間は 0.13秒（前 0.06・後ろ 0.07）
# 使い方（作業フォルダで）：python3 -I plan_jackman_b_segs.py B   → plan.json（clip の秒）と shots.json
# clip.mkv は元 2940〜3220秒（clip = 元−2940）。画ごとに切り出しを変えて 1020x574 にしたもの（左下の大学の帯を外す。元 59.94fps のまま）：
#   引きの画（〜元 3086.98、元 3172.536〜）は 768x432（x 256・y 60）、寄りの画（元 3086.98〜3172.536。あいだの 3118.40〜3121.18 は客席の画）は 1024x576（x 128・y 0）
import numpy as np, json, sys
PLAN=sys.argv[1]
db=np.load("db.npy")
THR=-45.0          # 前の回と同じ値。この回（屋外の式典）は言葉の間が −45〜−70dB。小さい声の頭（例「and」−50〜−60dB）は GAPEND で残す
PRE,POST=0.06,0.07 # 残す間：前 0.06秒・後ろ 0.07秒（あわせて 0.13秒。井上尚弥のテンポ版と同じ）
EXT=0.25
CAP=0.15           # 固まりの中の 0.15秒より長い無音も詰める
c=lambda t: t-2940
# 画の切り替わり（元の秒。scdet で測り、コマを並べて確かめた）：3086.98 引き→寄り、3118.40 寄り→客席、3121.18 客席→寄り、3172.536 寄り→引き
# SHOT の外は、前半はその直前・後半はその直後の1コマを止める。客席の画（3118.40〜3121.18）は使わない
#   12枚目の頭（3172.45）は寄りの画の終わりの 0.09秒にかかるので、3172.20〜3172.536 を SHOT の外にして、引きの画の最初のコマ（3172.57）を止める
SHOT=[(2940.0,3118.40),(3121.18,3172.20),(3172.536,3220.0)]
TH=np.full(len(db),THR,np.float32)
# 端は、声の大きさ（db.npy）で声の頭と終わりを測り、large-v3-turbo で切り出して起こし直して確かめた秒（2026-12-28）
CARDS=[[(3204.47,3206.26)],          # 1【結論】My life has not gone the way I thought it would.
       [(3207.02,3212.04,"E")],      # 2 A lot of the best things that have ever happened to me have been mistakes or failures（「failures」の直後。〜3212.17 では「…failures or」）
       [(2954.47,2958.30)],          # 3【理由】In fact, usually, they're quiet, subtle,
       [(2958.30,2961.37)],          # 4 and even more often disguised as failure.
       [(3020.22,3023.24),(3027.00,3029.00,"S")],  # 5【例】（声は 3020.26 から）Years before, I was offered a musical in Australia ＋ and I turned it down（あいだの作品名 3023.24〜3027.00 は入れない。
                                     #   3026.94〜3026.98 は「about」の終わり。3027.00〜3027.06 は無音で、「and」は 3027.08 から。3027.00 で切ると、つなぎ目の間が約0.13秒になる）
       [(3054.78,3060.84,"SE")],     # 6 I was watching one of the greatest roles I have ever seen being played by someone else,（頭の前 3054.48〜3054.72 は「stage」。尾の後 3060.86 から「even though」）
       [(3065.85,3069.52,"S")],      # 7 I felt the pain of not having listened to that voice inside,（前の「Again,」は 3065.19〜3065.52。入れない。3065.55〜3066.0 は小さい音だけで、3065.85／3065.95 から起こしても「I felt the pain」）
       [(3071.30,3075.78,"S")],      # 8 I told myself that I would always listen to my gut
       [(3077.58,3080.47,"SE"),(3080.98,3082.32,"SE")],  # 9（「So,」は小さい声で −60dB ほど。3077.0〜3077.6 は無音なので 3077.58 から）So when they called about doing the show on Broadway, ＋ I said yes straight away.（「two years later」3080.47〜3080.97 は入れない。3082.34 から「on the」）
       [(3125.22,3128.88)],          # 10 When he came and saw it one night, I got a call from him saying,（前の「Steven Spielberg」は入れない。声は 3125.24 から）
       [(3128.88,3132.30,"E")],      # 11 we want you to host the Oscars. And I did.（「Oscars」と「And I did.」のあいだの笑いの間は KEEP で残す。3133.38 から「Our minds」）
       [(3172.45,3177.10,"SE")]]     # 12【結論】And let's also embrace that even the mistakes may turn out to be the best thing that ever happened to us.（「us.」の直後で終える）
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
# KEEP：0.13秒より長く残す間（元の秒：残す秒）。11枚目「host the Oscars. | And I did.」のあいだ（客席の笑い）は 0.35秒残す（ひと呼吸おいて「And I did.」）
KEEP={3130.78:0.35}
GAPEND={}  # 間の終わりを手前にする所（元の秒：終わり）。この回はなし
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
# 画（clip の秒で、clip 全体を切れ目なく分ける）：SHOT の画はそのまま、その外（使わない所）は、前半はその直前・後半はその直後の1コマを止める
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
