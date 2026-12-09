# 背景（青い壁と白い文字）だけをぼかす。話者は色で見分けてそのまま残す
# 使い方: python3 blurbg.py 入力.png 出力.png   /  python3 blurbg.py --video
import sys, numpy as np
from PIL import Image, ImageFilter
CROP=(1020,574,540,94)   # clip.mp4 からの切り出し（render.py の SPK と同じ）
MIC=(405,478,550,574)    # マイクの札（話者の手前にあるので別に指定）x0,y0,x1,y1
def mask_of(a):
    R=a[:,:,0].astype(np.int16); G=a[:,:,1].astype(np.int16); B=a[:,:,2].astype(np.int16)
    blue  = (B-R) > 30                       # 青い壁
    white = (np.minimum(np.minimum(R,G),B) > 150) & (abs(R-B) < 40)   # 白い文字・白い壁
    m = (blue|white).astype(np.float32)
    mi = Image.fromarray((m*255).astype(np.uint8))
    # 小さな穴を埋めてから、ふちをやわらげる
    mi = mi.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(3))
    m = np.asarray(mi).astype(np.float32)/255
    # マイクの札は必ずぼかす（ふちは少しずつ）
    x0,y0,x1,y1=MIC
    mm=np.zeros_like(m); mm[y0:y1, x0:x1]=1.0
    mm=np.asarray(Image.fromarray((mm*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))).astype(np.float32)/255
    m=np.maximum(m, mm)
    return np.clip(m,0,1)
# DARK: 背景を暗くする倍率。ぼかしただけだと背景が均一に明るくなり、
# 字幕の明暗比が 3.5対1 から 2.4対1 まで落ちました。0.65 倍で 5.1対1 に戻ります。
DARK=0.65
def apply(a, radius=22, dark=DARK):
    m=mask_of(a)
    bl=np.asarray(Image.fromarray(a).filter(ImageFilter.GaussianBlur(radius))).astype(np.float32)*dark
    out=a.astype(np.float32)*(1-m[:,:,None]) + bl*m[:,:,None]
    return out.astype(np.uint8)
if __name__=='__main__' and len(sys.argv)>2 and sys.argv[1]!='--video':
    a=np.asarray(Image.open(sys.argv[1]).convert('RGB'))
    Image.fromarray(apply(a)).save(sys.argv[2])
    print('書いた',sys.argv[2])

def make_video(src='clip.mp4', out='clip_blur.mp4', fps='30'):
    import subprocess, time
    w,h,x,y=CROP
    rd=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-i',src,'-vf',f'crop={w}:{h}:{x}:{y}',
        '-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=10**8)
    wr=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24',
        '-s',f'{w}x{h}','-r',fps,'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','12',
        '-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    n=w*h*3; i=0; t0=time.time()
    while True:
        b=rd.stdout.read(n)
        if len(b)<n: break
        wr.stdin.write(apply(np.frombuffer(b,np.uint8).reshape(h,w,3)).tobytes())
        i+=1
        if i%300==0: print(i,'コマ', round(time.time()-t0,1),'秒',flush=True)
    wr.stdin.close(); wr.wait(); rd.wait()
    print('できた',out,i,'コマ',round(time.time()-t0,1),'秒')
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='--video':
    make_video()
