# マーク・ローバー 案A（出だし修正版）にシャッター音（intro.wav）を足す（2026-12-25 「シャッター音は毎回入れて」）
# workA の premix.wav（声＋BGM）に intro.wav を 0秒から重ね（前の回と同じ amix normalize=0）、mix_bgm.py と同じ最後の処理をする
import subprocess,re,sys,os
def run(a): subprocess.run(a,check=True)
def lufs(f):
    e=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1])
D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','vA.wav'],capture_output=True,text=True).stdout)
FO=0.10
def final(src,out):
    pi,_=lufs(src); g=-13.9-pi
    run(['ffmpeg','-loglevel','error','-y','-i',src,'-af',f'volume={g}dB,alimiter=limit=0.76:attack=5:release=50:level=disabled,afade=t=in:d=0.08,afade=t=out:st={D-FO}:d={FO}','-c:a','pcm_s16le',out])
final('premix.wav','check_old.wav')   # 元の mix_bgm.wav と同じになるかの確認
run(['ffmpeg','-loglevel','error','-y','-i','premix.wav','-i','intro.wav','-filter_complex','[1:a]aformat=sample_rates=48000:channel_layouts=stereo[i];[0:a][i]amix=inputs=2:duration=first:normalize=0[m]','-map','[m]','-c:a','pcm_s16le','premix_s.wav'])
final('premix_s.wav','mix_bgm_s.wav')
print('D',D,'old',lufs('mix_bgm.wav'),'new',lufs('mix_bgm_s.wav'))
