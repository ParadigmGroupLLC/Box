import numpy as np, json
db=np.load("db.npy"); OFF=0
# エド・マイレット「あなたは、思っているより近い。」
# clip.mp4 の 0 秒 = 元動画の 3985 秒（1:06:25）。3985〜4090秒を 1920x1080 のまま切り出している
# この105秒はまるごと1カット（3990〜4110秒に場面の変わり目はない）。カメラは1台、話者だけが映る
# 使わない所：
#   8.04〜14.87 自分の本（The Power of One More）の宣伝と、本を立て直す一言（Now it's up straight）
#   29.91〜43.35 バスケットボールの例え（reps／slump／my elbow was too far out）。長くなるので今回は外した
#   65.89〜90.82 番組の宣伝（every single week on this show／I'm going to keep bringing you ideas）
#   93.93〜105 政治の話（a political movement）。短く切ると言いたいことが変わるため外した
# 並べ方：結論（あなたは思っているより近い）を先に出し、迷いの中身をならべ、
#   そのあと「でも遠くはない」で折り返して、「決断ひとつ分」のたたみかけ、最後に締め
PARTS=[(43.35,44.46),   # You're much closer than you think.
       (45.00,47.22),   # Trust me. I know it seems miles away.
       (47.59,49.82),   # I know it seems like it's never going to happen for someone like you.
       (50.47,52.21),   # Let me let you know something on the inside.
       (53.03,54.44),   # I thought the same thing about my life.
       (55.19,56.65),   # Most of the people you admire
       (57.00,58.32),   # went through that same self-doubt
       (58.99,62.02),   # went through that same idea of, man, this is not me.
       (62.35,63.45),   # This happens to other people.
       (64.17,65.89),   # I keep doing this and it's not happening.
       (5.45,6.27),     # You're not miles off.
       (16.75,17.75),   # You're one decision away.
       (18.60,19.77),   # Or one new action,
       (20.03,20.98),   # one new adjustment,
       (21.32,22.22),   # one new contact,
       (22.42,23.42),   # one new relationship,
       (23.52,24.14),   # one new thought,
       (24.52,25.30),   # one new idea,
       (27.04,28.15),   # one new deadline away.
       (90.90,93.93)]   # I so deeply believe the world needs you.
PRE,POST,CAP,K=0.10,0.14,0.60,0.30  # 本当の無音だけを詰める
s=db; thr=-42.0  # 元の音に完全な無音が混じるので、割合ではなく決まった大きさで判定する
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
print('区間（詰めたあと）'); 
for a,b in segs: print(f'  {a:6.2f}〜{b:6.2f}  {b-a:5.2f}秒')
print(len(segs),'区間  合計',round(tot,2),'秒')
