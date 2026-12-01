# ZENSIN ハイライト（見本）：これまでのリールの冒頭の一言を、BGM の2拍ごとにつなぐ
import subprocess, os, json, sys
from PIL import Image, ImageDraw, ImageFont
import numpy as np
FPS=30; BEAT=60/130.95; SONG0=14.935
src=dict(l.strip().split(' ',1) for l in open('list.txt'))
# (キー, リールの中の開始秒)
CUTS=[('kanjo',0.60),('tonyA',0.60),('sharran',0.60),('tonyD',0.60),('ford',0.55),
      ('tonyE',0.60),('skip',0.60),('courage',0.60),('sell',5.00),('tonyB',0.60)]
END_BEATS=5
def fr(t): return int(round(t*FPS))
starts=[fr(i*2*BEAT) for i in range(len(CUTS)+1)]
total=fr((len(CUTS)*2+END_BEATS)*BEAT)
os.makedirs('parts',exist_ok=True)
parts=[]
for i,(k,t0) in enumerate(CUTS):
    n=starts[i+1]-starts[i]
    out=f'parts/{i:02d}_{k}.mp4'
    # 切りかえの瞬間に、少し寄ってから戻す＋白く光らせる
    vf=("fps=30,scale=w='2*trunc(540*(1+0.07*max(0,1-n/7)))':h=-2:eval=frame,"
        "crop=1080:1920,eq=brightness='0.20*max(0,1-n/4)':eval=frame,format=yuv420p")
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(t0),'-i',src[k],'-an','-vf',vf,
                    '-frames:v',str(n),'-c:v','libx264','-crf','14','-preset','medium',out],check=True)
    parts.append(out)
# 終わりのカード
f0=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss','3','-i',src['tonyA'],'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
import io
ref=Image.open(io.BytesIO(f0)).convert('RGB'); BG=ref.getpixel((20,1800))
print('bg',BG)
SERIF="/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
CREAM=(233,220,192)
logo=Image.open('logo.png').convert('RGBA'); logo=logo.resize((logo.width*2,logo.height*2),Image.LANCZOS)
nE=total-starts[-1]
os.makedirs('endf',exist_ok=True)
f1=ImageFont.truetype(SERIF,92); f2=ImageFont.truetype(SERIF,44)
for j in range(nE):
    a=min(1,j/8)
    im=Image.new('RGB',(1080,1920),BG)
    ov=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(ov)
    lg=logo.copy(); lg.putalpha(lg.getchannel('A').point(lambda v:int(v*a)))
    ov.alpha_composite(lg,((1080-lg.width)//2,620))
    t1='ZENSIN＝前進。'; w=d.textlength(t1,font=f1)
    d.text(((1080-w)/2,1060),t1,font=f1,fill=CREAM+(int(255*a),))
    a2=min(1,max(0,(j-8)/8))
    t2='やる気が戻る言葉を、毎日。'; w=d.textlength(t2,font=f2)
    d.text(((1080-w)/2,1210),t2,font=f2,fill=(255,255,255,int(255*a2)))
    im.paste(ov,(0,0),ov); im.save(f'endf/{j:03d}.png')
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-framerate','30','-i','endf/%03d.png','-vf',"eq=brightness='0.20*max(0,1-n/4)':eval=frame,format=yuv420p",'-c:v','libx264','-crf','14','parts/99_end.mp4'],check=True)
parts.append('parts/99_end.mp4')
open('concat.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
dur=total/FPS
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i','concat.txt','-c','copy','video.mp4'],check=True)
# 音：BGM だけ。−14 LUFS あたりにそろえ、最後の 0.6 秒で消す
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',f'{SONG0:.3f}','-t',f'{dur:.3f}','-i','../deserve/clocks.wav',
  '-af',f'afade=t=in:d=0.03,afade=t=out:st={dur-0.6:.3f}:d=0.6,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000','-ar','48000','bgm.wav'],check=True)
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i','video.mp4','-i','bgm.wav','-c:v','libx264','-crf','18','-preset','slow','-pix_fmt','yuv420p','-r','30',
  '-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','ZENSIN_ハイライト_見本_BGM_Clocks.mp4'],check=True)
print('frames',total,'dur',dur,'starts',starts)
