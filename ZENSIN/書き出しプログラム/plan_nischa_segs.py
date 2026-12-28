# ニーシャ・シャー「いちばんのリスクは、辞めることじゃない。」（2026-12-29。「この案で作る」。plan_jackman_b_segs.py から）。結論→理由→例→結論の順に、元の区間を並べかえてつなぐ。間は 0.13秒（前 0.06・後ろ 0.07）
# 使い方（作業フォルダで）：python3 -I plan_nischa_segs.py N   → plan.json（clip の秒）と shots.json
# 元動画：The Diary Of A CEO（NxTsA72O5x0）AV1 3840x2160・25fps。clip.mkv は2つの窓をつないだもの（どちらも crop=2160:1215:600:120,scale=1020:574。H.264 CRF10・音 48kHz）：
#   clip 0〜125 ＝ 元 6735〜6860（clip = 元−6735）、clip 125〜147 ＝ 元 7288〜7310（clip = 元−7163）
import numpy as np, json, sys
PLAN=sys.argv[1]
db=np.load("db.npy")
THR=-45.0          # 前の回と同じ値。この回（スタジオ）は言葉の間が −75〜−90dB。小さい声の頭（10枚目の「And」−64dB など）は "S" でその秒から切る
PRE,POST=0.06,0.07 # 残す間：前 0.06秒・後ろ 0.07秒（あわせて 0.13秒。井上尚弥のテンポ版と同じ）
EXT=0.25
CAP=0.15           # 固まりの中の 0.15秒より長い無音も詰める
c=lambda t: (t-6735) if t<7000 else (t-7163)
# 画の切り替わり（元の秒。scdet で測り、0.5秒ごとのコマを並べて確かめた）：6752.24 本人→聞き手、6754.08 聞き手→本人、7292.40 聞き手→本人
# SHOT の外（聞き手の画と、2つの窓のあいだ）は使わない。外にかかるときは、前半はその直前・後半はその直後の1コマを止める
SHOT=[(6735.0,6752.24),(6754.08,6860.0),(7292.40,7310.0)]
TH=np.full(len(db),THR,np.float32)
# 端は、声の大きさ（db.npy）で声の頭と終わりを測り、large-v3-turbo で切り出して起こし直して確かめた秒（2026-12-29）
#   単語ごとの起こし（words.py）の秒は、この回は 0.4〜1秒ずれていた。案の秒から、声の大きさで測り直した
CARDS=[[(6821.37,6823.62,"E")],      # 1【結論】The biggest risk isn't quitting my job.（すぐあとに「The biggest risk is…」が続く。6823.62 で切ると「…my job」だけ、6823.80 だと「…my job, (The)」）
       [(6755.58,6758.78)],          # 2【理由】There's always going to be a carrot waved in front of your face.（6758.55 で切ると「face」が欠ける）
       [(6764.99,6768.33)],          # 3 And it's going to be a distraction to keep you on the default path.
       [(6777.08,6784.58,"E")],      # 4・5 Hey, just wait. Just wait another two months and then wait another year and another year and five years and ten years and just wait till you're 60.（前の「(It) was just telling me,」は入れない。声は 6777.10 から）
       [(6850.18,6851.87),(6852.83,6854.36,"E")],  # 6【例】My title was my identity. ＋ I'd worked in banking for nine years（前の「I,」6848.0〜6848.47 は入れない。6854.57 から「and I could…」）
       [(6741.49,6746.60,"SE")],     # 7 the biggest bonus of my career. I negotiated it. I spent months negotiating it.（前の「just before」の終わりが 6741.42 まで。6741.30 からだと「…fore the」が混じる。6746.66 から「And two months…six-figure…」）
       [(6812.75,6813.58,"E"),(6815.66,6819.99)],  # 8 I ran my numbers. ＋ I thought, it still covers my mortgage. It covers my basic living expenses.（あいだの「It was an 84% pay cut.」は入れない）
       [(7292.41,7298.12,"SE")],     # 9 The hardest day was that morning when I emailed my manager（7292.40 まで聞き手の画。「The」は 7292.44 から。7298.12 のあとに「to get on a Zoom call」）
       [(7300.98,7303.31),(7304.53,7306.30,"E")],  # 10 and I said, I'm turning down that bonus. ＋ I'm leaving banking.（「and」は −64dB の小さい声で 7301.02 から。前の「Zoom call」は 7300.46 まで。7306.45 から「That was the hardest」）
       [(6823.62,6830.42,"SE")]]    # 11・12【結論】The biggest risk is letting this once-in-a-lifetime opportunity pass me by and never knowing where that path could have taken me.（「me.」の直後で終える。「me」の終わりは小さい声で 6830.3 ごろまで続く。6830.16 で切ると「…could have taken」になった。6830.98 から「That was the biggest risk.」）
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
# KEEP：0.13秒より長く残す間（元の秒：残す秒）。この回はなし
KEEP={}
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
END=float(sys.argv[2]) if len(sys.argv)>2 and ':' not in sys.argv[2] else 147.0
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
