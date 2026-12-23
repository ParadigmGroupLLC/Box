# 字幕の各行の右端（px）を出す。使い方：python3 -I width.py render.py "行1／行2" ...
import sys
src=open(sys.argv[1]).read().split('# ---- 固定のレイヤー')[0]
src=src.replace('if not LOGO: raise SystemExit("logo.png がありません")','')
src=src.replace('SEGS = [tuple(x) for x in _j.load(open("plan.json"))["segs"]]','SEGS=[]').replace('SPEED = float(_j.load(open("plan.json")).get("speed", 1.0))','SPEED=1.0')
src=src.replace("_P=_j.load(open('plan.json'))","_P={'subs':[]}")
g={'__name__':'w'}; sys_argv=sys.argv; sys.argv=['x']
exec(compile(src,'render_head','exec'),g)
for t in sys_argv[2:]:
    items=g['layout'](t); rows={}
    for x,base,txt,k,size,col in items: rows.setdefault(base,[]).append((x,txt,size))
    out=[]
    for base,r in sorted(rows.items()):
        x,txt,size=r[-1]; out.append(int(x+g['text_width'](txt,size)))
    top=min(rows)-max(s for _,_,s in rows[min(rows)])*0.86
    print(('OK ' if max(out)<=1030 else 'NG ')+t, out, 'top', int(top))
