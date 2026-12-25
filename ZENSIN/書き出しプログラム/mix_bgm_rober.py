# マーク・ローバー 案A テンポ版（2026-12-25）の音。mix_bgm_daymond.py と同じ中身（効果音なし）。作業フォルダで mix_bgm.py として使う
# BGM：Coldplay「Clocks」の歌の前の前奏だけ（edit_bgm_clocks_rober_a.py で bgm.wav を組む。曲の 14.96秒のドラムの入りが、リールの 31.40秒）
#   DUCK="0.0,3.0,2;10.0,15.2,-2;21.4,23.0,3;23.3,25.9,-3.5;26.2,27.7,2;28.0,31.75,-4.5;31.0,31.75,-5;32.1,35.7,-1.5;36.0,37.6,-5;37.6,41.8,-8.5" CH=31.40 FADEOUT=0.10 BGM_FADEOUT=1.5 python3 -I mix_bgm.py -9.5 0 0 0 0.3 0
#   2〜5枚目（リール 3.3〜21.3秒）の声の下には会場の音楽（ホ調。E・A・B・G）があり、Clocks（E♭・B♭m・Fm）と半音ずれてにごる。ここは BGM がほかより約3〜5dB 小さくなるようにした（3・4枚目は −2dB）。会場の音楽は消していない
#   6b・10枚目は本人の声が約5dB 小さいので、BGM を −3.5dB・−8.5dB。1枚目は +2dB
#   28.0〜31.75秒は −4.5dB（31.0〜31.75秒はさらに −5dB）：ドラムの入り（31.40秒）が「Mount Fuji」の ji に重なり、BGM 入りで起こすと「Fuchs」になったため。ji の後（31.75秒）から上げる
#   声と BGM の差は全体で 14.1dB（LUFS）。会場の音楽の所と Fuji の所をのぞく4秒ごとは 8.3〜11.8dB
import subprocess,re,numpy as np,sys
def run(a): subprocess.run(a,check=True)
def lufs(f):
    e=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1])
# 声：-14.5 LUFS ＋リミッター
run(['ffmpeg','-loglevel','error','-y','-i','cutA.wav','-ac','2','-ar','48000','-c:a','pcm_s16le','v0.wav'])
li,_=lufs('v0.wav')
run(['ffmpeg','-loglevel','error','-y','-i','v0.wav','-af',f'volume={-14.5-li}dB,alimiter=limit=0.84:attack=5:release=50:level=disabled','-c:a','pcm_s16le','vA.wav'])
D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','vA.wav'],capture_output=True,text=True).stdout)
import os
FO=float(os.environ.get('FADEOUT','0.6'))  # C案：最後のフェードアウトの長さ（at 50. を消さないよう短くできる）
BFO=float(os.environ.get('BGM_FADEOUT','2.0'))  # 2026-12-23 案C の終わりを延ばした版：BGM だけのフェードアウトの長さ（ふだんは 2.0秒）
CH=float(os.environ.get('CH','148.5'))  # 曲がいちばん盛り上がる所（曲の秒）
X=float(sys.argv[1]); S=float(sys.argv[2])
DL=float(sys.argv[3])  # BGM を入れ始めるリールの秒（曲は S 秒目から）
FIN=float(sys.argv[5]) if len(sys.argv)>5 else 1.5  # BGM のフェードインの長さ
HEAD=10**((float(sys.argv[6]) if len(sys.argv)>6 else 0)/20)  # 曲の出だし（静かな所）だけさらに上げる量（dB）
# DUCK="a,b,dB"：リールの a〜b 秒だけ BGM を下げる（前後 0.3 秒でなめらかに）。2026-12-10 46秒版で、曲の盛り上がりが「keep pushing off」に被ったため
_d=os.environ.get('DUCK'); _f=(lambda a,b,g:f"volume='if(lt(t,{a-0.3:.2f}),1,if(lt(t,{a:.2f}),1-(1-{g:.4f})*(t-{a-0.3:.2f})/0.3,if(lt(t,{b:.2f}),{g:.4f},if(lt(t,{b+0.3:.2f}),{g:.4f}+(1-{g:.4f})*(t-{b:.2f})/0.3,1))))':eval=frame,"); DK=''.join(_f(float(r.split(',')[0]),float(r.split(',')[1]),10**(float(r.split(',')[2])/20)) for r in _d.split(';')) if _d else ''  # 「a,b,dB;c,d,dB」で何か所でも（2026-12-15 Outroサビ版）
ms=int(DL*1000); PRE=10**(float(sys.argv[4])/20) if len(sys.argv)>4 else 1.0  # サビの前だけ上げる量（dB）
run(['ffmpeg','-loglevel','error','-y','-i','vA.wav','-ss',str(S),'-t',str(D-DL),'-i','bgm.wav','-filter_complex',
 f"[1:a]aformat=channel_layouts=stereo,volume={X}dB,adelay={ms}|{ms},volume='if(lt(t,{CH-S+DL-10:.2f}),{PRE},if(lt(t,{CH-S+DL:.2f}),{PRE}+(1-{PRE})*(t-{CH-S+DL-10:.2f})/10,1))':eval=frame,volume='if(lt(t,{DL+8:.2f}),{HEAD},if(lt(t,{DL+10:.2f}),{HEAD}+(1-{HEAD})*(t-{DL+8:.2f})/2,1))':eval=frame,{DK}afade=t=in:st={DL}:d={FIN},afade=t=out:st={D-BFO}:d={BFO},apad=whole_dur={D}[b];[b][0:a]sidechaincompress=threshold=0.05:ratio=3:attack=20:release=300[bd]",
 '-map','[bd]','-c:a','pcm_s16le','bdA.wav'])
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout,np.float32)
v=load('vA.wav'); b=load('bdA.wav'); sr=8000
print('voice-bgm dB per 4s:',end=' ')
for t0 in range(0,int(D)-3,4):
    s=slice(t0*sr,(t0+4)*sr); db=lambda x:20*np.log10(np.sqrt(np.mean(x[s]**2))+1e-9)
    print(f'{t0}:{db(v)-db(b):.1f}', end='  ')
print('\nLUFS diff', round(lufs('vA.wav')[0]-lufs('bdA.wav')[0],1))
# C案：効果音（intro.wav）は入れない
run(['ffmpeg','-loglevel','error','-y','-i','vA.wav','-i','bdA.wav','-filter_complex','[0:a][1:a]amix=inputs=2:duration=first:normalize=0[m]','-map','[m]','-c:a','pcm_s16le','premix.wav'])
pi,_=lufs("premix.wav"); g=-13.9-pi  # 2026-12-23 デイモンド・ジョン：-13.4 では mp4 で -13.6 LUFS になったので -13.9 に
run(['ffmpeg','-loglevel','error','-y','-i','premix.wav','-af',f'volume={g}dB,alimiter=limit=0.76:attack=5:release=50:level=disabled,afade=t=in:d={os.environ.get('FADEIN','0.08')},afade=t=out:st={D-FO}:d={FO}','-c:a','pcm_s16le','mix_bgm.wav'])
# BGMなし版
run(['ffmpeg','-loglevel','error','-y','-i','vA.wav','-filter_complex','[0:a]anull[m]','-map','[m]','-c:a','pcm_s16le','premix0.wav'])
pi,_=lufs('premix0.wav')
run(['ffmpeg','-loglevel','error','-y','-i','premix0.wav','-af',f'volume={-14.0-pi}dB,alimiter=limit=0.84:attack=5:release=50:level=disabled,afade=t=in:d=0.08,afade=t=out:st={D-0.6}:d=0.6','-c:a','pcm_s16le','mix_nobgm.wav'])
print('final bgm',lufs('mix_bgm.wav'),'nobgm',lufs('mix_nobgm.wav'),'dur',D)
