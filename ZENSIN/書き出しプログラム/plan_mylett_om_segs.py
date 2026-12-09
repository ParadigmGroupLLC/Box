import numpy as np, json
db=np.load("db.npy"); OFF=0
# エド・マイレット「1日ひとつが、30年で9,000に。」（One More の複利）
# clip.mp4 の 0 秒 = 元動画の 480 秒。480〜668秒を 1920x1080 のまま切り出している
# 白いソファの第3のセット。壁ロゴ・マイクの札・透かしなし
# 境界の理由（語単位の書き起こしとコマ単位の差分で決めた）：
#   58.69 開始 = 「same」の立ち上がり。56.8 まで番組側の箱（300 MORE PHONE CALLS…）が出ているため、
#                「You give me two average people that walk in a room,」は使えない
#   78.94 終了 = 「win?」の終わり。79.10 に番組側のジャンプカット（寄りに切りかわる）があるため、
#                「You stack the odds in your favor.」はここでは使わない（Bの終わりに同じ言葉がある）
#   92.82 開始 = 「300」の頭。92.93（whisperの語頭）ちょうどで切ると
#   「three」の子音が欠けて「100」に聞こえる（切り出し音の文字起こしで確認。
#   92.84 なら 300、92.88 だと 100 に化けるので、余裕をみて 92.82）。
#   直前は makes の語尾がわずかに入るだけ。91.8〜92.2 が場面転換のディゾルブで、
#                「How about a golfer? One of them makes」はにじんだ画に重なるため使えない
#   105.42 終了 = 「favor.」の終わり。直後に間がなく「How about at the gym?」が始まる
#   140.78 開始 = 「This is what I like to call compound pounding.」の直前。140.53 に番組側のパンチイン
#   149.12 終了 = 「activity.」の終わり。149.2 から岩の差し込みへのディゾルブが始まる
# 12/9 17:19 指示「1分の動画にしていいからもう少し具体的にやるべきことも入れながら」を受けて、
# ジムで毎日1分の話（106.5〜129.7）を追加した。約59秒になる。
#   111.18 終了 = 「46.」の終わり。直後の「Do you know what that starts to do to you?
#                 You start knowing you're different. You start knowing you obliterate standards.」
#                 （約6秒の繰り返し）は割愛。111.14〜111.22 のどこで切っても 46 は欠けないことを確認済み
#   117.24 開始 = 「You start knowing you can break through.」の頭。直前 standards. の尻尾は入らない
#   129.65 終了 = 「life.」の終わり。129.88 以降だと次語 Nevermind の頭が漏れて
#                 「Never is what I like…」に化ける（境界シミュレーションで確認。129.55〜129.75 は安全）
PARTS=[(58.69,78.94),    # Same ability ... One makes 9,000 more contacts. Who's going to win?
       (92.82,111.18),   # 300 more swings ... How about at the gym? ... supposed to be 45, you do 46.
       (117.24,129.65),  # You start knowing you can break through. ... mindset for the rest of your life.
       (140.78,149.12)]  # This is what I like to call compound pounding. ... massive activity.
PRE,POST,CAP,K=0.10,0.14,0.60,0.30  # 本当の無音だけを詰める
s=db; thr=-42.0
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
print('区間（詰めたあと）')
for a,b in segs: print(f'  {a:6.2f}〜{b:6.2f}  {b-a:5.2f}秒')
print(len(segs),'区間  合計',round(tot,2),'秒')
