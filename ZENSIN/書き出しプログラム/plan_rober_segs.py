# マーク・ローバー テンポ版（2026-12-25。plan_daymond_segs.py から）。案の「つなぐ区間」（声の固まり）から、間を 0.13秒（前 0.06・後ろ 0.07）に詰めた区間を作る
# 使い方（作業フォルダで）：python3 -I plan_rober_segs.py A   → plan.json（clip の秒）と shots.json
# 声の固まりの端は、帯域をしぼった声の包絡で決めたもの。全体の音量（db.npy、10ms）で −45dB を下回るまで外へ広げてから（最大 0.25秒）、前後の間を付ける
import numpy as np, json, sys
PLAN=sys.argv[1]
db=np.load("db.npy")
THR=-45.0          # この回の部屋の音は −50〜−80dB。言葉の間のくぼみは −30〜−40dB なので、−45dB より下を無音とみる
PRE,POST=0.06,0.07 # 残す間：前 0.06秒・後ろ 0.07秒（あわせて 0.13秒。井上尚弥のテンポ版と同じ）
EXT=0.25
CAP=0.15           # 固まりの中の 0.15秒より長い無音も詰める
# 2026-12-25 マーク・ローバー案A「知らないから、踏み出せる。」：plan_daymond_segs.py と同じ作り。clip.mkv は元 260〜485秒（clip = 元−260）
#   元動画 MIT 公式（0FGlsuTnt_U）VP9 1920x1080・29.97fps を 1440x810（x 240・y 110）で切り出し、1020x574 に縮めたもの
c=lambda t: t-260
# 本人の正面の画（元の秒）。445.85〜449.92 は客席の画（使う区間には入らない）
SHOT=[(261.06,445.85),(449.92,485.0)]
# 元 260〜290秒は、声の下に会場の音楽（と笑い声）が −40〜−46dB で入っている。ここは −39dB より下を無音とみる（−45dB では間が1つも詰まらない）
TH=np.full(len(db),THR,np.float32); TH[0:int(30*100)]=-39.0
CARDS=[[(300.00,303.60)],            # 1 Sometimes it's an advantage not to be the expert with all the experience.
       [(265.60,273.60)],            # 2 Naive optimism means it's easier to be optimistic about your future when you're sort of naive about what lies ahead.
       [(273.90,276.20)],            # 3 When you don't know what you don't know.
       [(276.60,279.90)],            # 4 As an example, think back on the first week at MIT.
       [(280.60,287.20)],            # 5 How naive you were about the number of all-nighters and cans of Red Bull that would be required to be sitting where you are right now.
       [(294.20,299.20)],            # 6 If you truly understood what would be required, that discouragement might have prevented you from even starting.
       [(333.10,336.30)],            # 7 And you pick what you think is the best path and just move forward
       [(336.50,339.62,"E")],    # 8（案の 339.20 では Fuji の ji（339.30〜339.56）が落ちる。large で起こし直して 339.62 まで延ばした）
       # 8 knowing there's more than one trail that leads to the top of Mount Fuji.
       [(340.30,347.80)],            # 9 It's okay that you don't know exactly what you want to be doing 20 years from now or what you want to have accomplished.
       [(469.70,471.06,"E"),(477.58,480.60,"E")]]  # 10（yourself の f は 471.06 まで弱く続く）  # 10 So have faith in yourself. / Embrace your inexperience and keep taking leaps forward.（forward は 480.24〜480.50。d まで入れて 480.60 で切る。481.34 から次の音）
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
# 画（clip の秒で、clip 全体を切れ目なく分ける）：本人の画はそのまま、客席の画の所は、前半はその直前・後半はその直後の本人の1コマを止める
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
