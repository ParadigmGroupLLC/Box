# ZENSIN ハイライト 横長 3:1（1920×640）：3つの場面を横に並べ、BGM の拍に合わせて順に切りかえる
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
FPS=30; BEAT=60/130.95; SONG0=14.935
W,H=1920,640; TW,TH=640,532; SH=H-TH
CROPH=898  # リールの y=300〜1198 を使う（わくの下に重なる小さいロゴの手前で切る）
src=dict(l.strip().split(' ',1) for l in open('list.txt'))
# 列ごとの（キー, リールの中の開始秒, 拍の数）
# 同じ話者・同じ場所の場面が、同時に並ばないように組んである
TILES=[[('kanjo',0.60,3),('tonyD',0.60,3),('skip',0.60,3),('tonyB',0.60,5)],
       [('tonyA',0.60,4),('sell',5.00,3),('tonyE',0.60,3),('kanjo',2.70,4)],
       [('deserve',0.60,5),('courage',0.60,3),('tonyC',0.60,3),('sharran',0.60,3)]]
END_BEATS=5
def fr(b): return int(round(b*BEAT*FPS))
os.makedirs('wparts',exist_ok=True)
R=44
mask=Image.new('RGBA',(1080,CROPH),(0,0,0,0)); md=ImageDraw.Draw(mask)
md.rectangle((30,CROPH-R,1050,CROPH),fill=(0,0,0,255))
md.rounded_rectangle((30,CROPH-3*R,1050,CROPH-1),radius=R,fill=(0,0,0,0))
mask.save('wparts/mask.png')
tracks=[]
for ti,tile in enumerate(TILES):
    b=0; parts=[]
    for ci,(k,t0,nb) in enumerate(tile):
        n=fr(b+nb)-fr(b); b+=nb
        out=f'wparts/t{ti}_{ci}_{k}.mp4'
        vf=(f"[0:v]fps=30,crop=1080:{CROPH}:0:300[c];[c][1:v]overlay=0:0[m];"
            "[m]scale=w='2*trunc(320*(1+0.07*max(0,1-n/7)))':h=-2:eval=frame,"
            f"crop={TW}:{TH},eq=brightness='0.20*max(0,1-n/4)':eval=frame,format=yuv420p[v]")
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(t0),'-i',src[k],'-loop','1','-i','wparts/mask.png','-an','-filter_complex',vf,'-map','[v]',
                        '-frames:v',str(n),'-c:v','libx264','-crf','12','-preset','medium',out],check=True)
        parts.append(out)
    assert b==14
    open(f'wparts/c{ti}.txt','w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',f'wparts/c{ti}.txt','-c','copy',f'wparts/track{ti}.mp4'],check=True)
    tracks.append(f'wparts/track{ti}.mp4')
SERIF="/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"; CREAM=(233,220,192)
logo=Image.open('logo.png').convert('RGBA')
# 下の帯（ロゴと合言葉）
strip=Image.new('RGBA',(W,SH),(0,0,0,255)); d=ImageDraw.Draw(strip)
f1=ImageFont.truetype(SERIF,40); f2=ImageFont.truetype(SERIF,30)
lh=SH-16; lg=logo.resize((int(logo.width*lh/logo.height),lh),Image.LANCZOS)
t1='ZENSIN＝前進。'; t2='やる気が戻る言葉を、毎日。'
w1=d.textlength(t1,font=f1); w2=d.textlength(t2,font=f2); gap=28
tot=lg.width+gap+w1+gap+w2; x=(W-tot)/2
strip.alpha_composite(lg,(int(x),8)); x+=lg.width+gap
d.text((x,(SH-40)/2-8),t1,font=f1,fill=CREAM+(255,)); x+=w1+gap
d.text((x,(SH-30)/2-4),t2,font=f2,fill=(255,255,255,255))
strip.save('wparts/strip.png')
nMain=fr(14)
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',tracks[0],'-i',tracks[1],'-i',tracks[2],'-i','wparts/strip.png',
  '-filter_complex',f'[0:v][1:v][2:v]hstack=inputs=3[h];[h]pad={W}:{H}:0:0:black[p];[p][3:v]overlay=0:{TH},format=yuv420p[v]',
  '-map','[v]','-frames:v',str(nMain),'-c:v','libx264','-crf','12','wparts/main.mp4'],check=True)
# 終わりのカード
total=fr(14+END_BEATS); nE=total-nMain
os.makedirs('wendf',exist_ok=True)
g1=ImageFont.truetype(SERIF,110); g2=ImageFont.truetype(SERIF,46)
LG=logo.resize((int(logo.width*380/logo.height),380),Image.LANCZOS)
for j in range(nE):
    a=min(1,j/8); a2=min(1,max(0,(j-8)/8))
    im=Image.new('RGB',(W,H),(0,0,0)); ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    w1=d.textlength(t1,font=g1); w2=d.textlength(t2,font=g2); gp=70
    tot=LG.width+gp+max(w1,w2); x=int((W-tot)/2)
    l2=LG.copy(); l2.putalpha(l2.getchannel('A').point(lambda v:int(v*a)))
    ov.alpha_composite(l2,(x,(H-380)//2))
    d.text((x+LG.width+gp,190),t1,font=g1,fill=CREAM+(int(255*a),))
    d.text((x+LG.width+gp+6,360),t2,font=g2,fill=(255,255,255,int(255*a2)))
    im.paste(ov,(0,0),ov); im.save(f'wendf/{j:03d}.png')
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-framerate','30','-i','wendf/%03d.png','-vf',"eq=brightness='0.20*max(0,1-n/4)':eval=frame,format=yuv420p",'-c:v','libx264','-crf','12','wparts/end.mp4'],check=True)
open('wparts/all.txt','w').write("file 'main.mp4'\nfile 'end.mp4'\n")
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i','wparts/all.txt','-c','copy','wvideo.mp4'],check=True)
dur=total/FPS
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',f'{SONG0:.3f}','-t',f'{dur:.3f}','-i','../deserve/clocks.wav',
  '-af',f'afade=t=in:d=0.03,afade=t=out:st={dur-0.6:.3f}:d=0.6,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000','-ar','48000','wbgm.wav'],check=True)
OUT='ZENSIN_ハイライト_横長3対1_1920x640_BGM_Clocks.mp4'
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i','wvideo.mp4','-i','wbgm.wav','-c:v','libx264','-crf','17','-preset','slow','-pix_fmt','yuv420p','-r','30',
  '-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],check=True)
print('frames',total,'dur',dur)
