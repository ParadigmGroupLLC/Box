# 使い方: python3 maptime.py 元の秒,元の秒,...  → リールの秒に直す（plan.json の segs を使う）
import json,sys
S=json.load(open('plan.json'))['segs']; XF=0.03
st=[]; t=0.0
for i,(a,b) in enumerate(S):
    st.append(t); t+=b-a-(XF if i<len(S)-1 else 0)
def m(x,k=None):
    best=None
    for i,(a,b) in enumerate(S):
        if a-0.25<=x<=b+0.05 and (k is None or i>=k):
            return max(0.0,round(st[i]+max(0,x-a),2)), i
    return None, None
k=0
for tok in sys.argv[1].split(','):
    x=float(tok); r,i=m(x,None)
    print(f'{x:7.2f} -> {r}  (seg {i})')
print('total',round(t,2))
