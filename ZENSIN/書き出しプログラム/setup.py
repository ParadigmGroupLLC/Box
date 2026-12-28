# setup.py：tony_setup.py と同じ中身（12/26 までの回で scratchpad に置いていた setup.py は消えたので、2026-12-28 にここに置いた）。
#   conf の SUBS（元の秒）を plan.json の区間からリールの秒に直し、render.py の1行目・TITLE・SHOTS・肩書きを書きかえる
# 使い方: python3 ../tony/setup.py conf.py
# conf.py に SUBS=[(元の秒, 字幕)], SHOTS, TITLE, HEAD（render.py の1行目の説明）, SRC0（clip の0秒＝元動画の秒）を書く
import json,sys,re,runpy
C=runpy.run_path(sys.argv[1])
P=json.load(open('plan.json')); S=[(float(a),float(b)) for a,b in P['segs']]; XF=0.03
st=[]; t=0.0
for i,(a,b) in enumerate(S):
    st.append(t); t+=b-a-(XF if i<len(S)-1 else 0)
tot=round(t,2)
K=[0]
def m(x):
    # 字幕は話の順に並んでいるので、前の字幕が入った区間から先だけを探す（フックと本編で同じ秒が2回出てくるとき用）
    for i in range(K[0],len(S)):
        a,b=S[i]
        if a-0.3<=x<=b+0.05: K[0]=i; return max(0.0,round(st[i]+max(0,x-a),2))
    raise SystemExit(f'元の秒 {x} が、残した区間に入っていません')
R=[(m(x),txt) for x,txt in C['SUBS']]
R[0]=(0.0,R[0][1])
FH=C.get('FIRST_HOLD')
if FH and R[1][0]<FH: R[1]=(FH,R[1][1])  # 最初の字幕を FH 秒まで残してから、次に切りかえる（2026-11-30 の指示）
for i in range(1,len(R)): assert R[i][0]>R[i-1][0], (R[i-1],R[i])
P['subs']=[[a,round(R[i+1][0]-0.03,2) if i+1<len(R) else round(tot-0.05,2),txt] for i,(a,txt) in enumerate(R)]
P['segs']=[[a,b] for a,b in S]; P['total']=tot
json.dump(P,open('plan.json','w'),ensure_ascii=False)
for a,b,txt in P['subs']: print(f'{a:6.2f} {b:6.2f} {b-a:4.2f} {txt}')
s=open('render.py').read()
s=re.sub(r'^# ZENSIN 書き出し.*\n', C['HEAD']+'\n', s, count=1, flags=re.M)
s=re.sub(r'clip.mov の 0 秒 = 元動画の \d+ 秒', f"clip.mov の 0 秒 = 元動画の {C['SRC0']} 秒", s)
s=re.sub(r'^SHOTS = \[.*\n', 'SHOTS = '+repr(C['SHOTS']).replace("(1700, 956, 220, 0)",'SPK').replace("(1280, 720, 440, 0)",'MED')+'  # カメラは1台。つなぎ目ごとに切り出しを切りかえる\n', s, count=1, flags=re.M)
s=re.sub(r'^TITLE = .*\n', f"TITLE = {json.dumps(C['TITLE'],ensure_ascii=False)}\n", s, count=1, flags=re.M)
for k in ('NAME_JA','NAME_ROLE','NAME_EN'):
    if k in C: s=re.sub(rf'^{k} = .*$', f'{k} = '+json.dumps(C[k],ensure_ascii=False), s, count=1, flags=re.M)
open('render.py','w').write(s)
print('total',tot)
