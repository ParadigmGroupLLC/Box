# BGM「Clocks」（Coldplay）をマーク・ローバー 案A テンポ版の長さに合わせて組む（2026-12-25）。clocks.wav → bgm.wav（リールの 0秒＝bgm.wav の 0秒＝曲の 0秒）
# 歌：whisper（base・large）で起こすと、最初の歌「Lights go out…」は曲の約 29.2秒から。使うのは曲の 0〜約 25.6秒（歌の前の前奏）だけ
# 前奏の作り：曲の 0.35秒から 1小節 1.826秒（約131BPM。前奏の8小節のくり返しを波形の相関で測った）
#   0〜14.96秒：ピアノだけ（約 −14dB）。コードは E♭｜B♭m｜B♭m｜Fm の4小節のくり返し（小節ごとの音の成分で確かめた。2・3小節目は同じ和音）
#   14.96秒：低い音とドラムが入り、約 −9dB に大きくなる（ここを「盛り上がり」として話の山に合わせる）
# 組み方（つなぎ目は小節の頭。頭の直前 0.05秒を等パワーで重ねる。次の小節の頭の一打は、つないだ先のものだけが鳴る）：
#   ① 曲の 0〜14.96秒（ピアノ8小節）
#   ② 曲の 0.35〜4.00秒（ピアノ1・2小節目。E♭→B♭m）
#   ③ 曲の 2.18秒から先（2小節目＝B♭m から。B♭m が3小節続く所が1か所できる）。14.96秒のドラムが、リールの 31.40秒（9枚目「20年後に…」の声の直前）に来る
import numpy as np, subprocess, sys
SR = 48000
src = sys.argv[1] if len(sys.argv) > 1 else 'clocks.wav'
a = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', src, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2)
B, D0 = 14.61 / 8, 0.35
d = lambda k: D0 + k * B
i = lambda t: int(round(t * SR))
SEGS = [(0.0, d(8)), (d(0), d(2)), (d(1), 60.0)]
XF = int(0.05 * SR)
th = np.linspace(0, np.pi / 2, XF, dtype=np.float32)[:, None]
out = None
for k, (s, e) in enumerate(SEGS):
    p = a[max(0, i(s) - (XF if k else 0)):i(e)].copy()
    if out is None: out = p; continue
    out = np.concatenate([out[:-XF], out[-XF:] * np.cos(th) + p[:XF] * np.sin(th), p[XF:]])
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', 'bgm.wav'], input=out.astype(np.float32).tobytes(), check=True)
hit = (d(8) - 0) + (d(2) - d(0)) + (d(8) - d(1))
print('bgm.wav', round(len(out) / SR, 2), '秒。ドラムが入る所＝リールの', round(hit, 2), '秒（曲の', round(d(8), 2), '秒）')
