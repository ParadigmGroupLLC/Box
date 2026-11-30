#!/bin/bash
# トニー・ロビンズの A〜E：場面を切り出して、精度の高い書き起こしと音の大きさの表を作る
cd /tmp/claude-0/-home-user-Box/040acad2-6470-5d27-96c4-1c28d2fc55c2/scratchpad
prep(){ d=$1; ss=$2; t=$3
  mkdir -p $d; cp courage/*.py courage/logo.png courage/intro.wav courage/bgm.wav $d/
  ( cd $d
    ffmpeg -v error -y -ss $ss -t $t -i ../tony/src.mp4 -c:v prores_ks -profile:v 2 -c:a pcm_s16le clip.mov
    ffmpeg -v error -y -i clip.mov -vn -ac 1 -ar 16000 audio16k.wav
    python3 tr2.py audio16k.wav clip > tr.log 2>&1
    python3 - <<'PY'
import subprocess,numpy as np
a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i','clip.mov','-vn','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
n=len(a)//480; np.save('db.npy',20*np.log10(np.sqrt(np.mean(a[:n*480].reshape(n,480)**2,axis=1))+1e-9))
PY
    echo $ss > src_off.txt; echo ok > prep.done )
}
prep tonyA 2400 115
prep tonyB 2305 72
prep tonyC 6065 72
prep tonyD 4745 90
prep tonyE 4230 122
echo all > tony/prep.done
