# BGM「To Build a Home」（The Cinematic Orchestra）をデイモンド・ジョン 案C テンポ版の長さに合わせて組む（2026-12-23）。tbah.wav → bgm.wav（リールの 0秒＝bgm.wav の 0秒）
# 使うのは、歌が終わったあとの終わりの所（曲の 309.57〜354.2秒）だけ。歌は曲の 0〜約300秒（whisper で起こして確かめた。300秒より後は「Music」としか起こされない）
# 前半：曲の 309.57〜312.28秒（静かなピアノ。約 −40dB）を +12dB して使う（そのままだと声の下でほとんど聞こえないため）
# 後半：曲の 312.28秒から（312.30秒で低い音とドラムが入り、約 −15dB になる）。リールの 2.71秒＝2枚目「1つ目は、お金は、…」の声の直前で入る
#   1枚目「時間は、二度と取り戻せない…」は静かなピアノの上、教えの1つ目から曲が大きくなる。曲の終わり（352〜354秒で静かになる）が、リールの最後の一言にかかる
# つなぎ目は 0.05秒の等パワーで重ねる
import numpy as np, subprocess, sys
SR = 48000
src = sys.argv[1] if len(sys.argv) > 1 else 'tbah.wav'
a = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', src, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2)
i = lambda t: int(round(t * SR))
A0, HIT, GAIN = 309.57, 312.28, 12.0
XF = int(0.05 * SR)
p1 = a[i(A0):i(HIT) + XF] * (10 ** (GAIN / 20))
p2 = a[i(HIT):]
th = np.linspace(0, np.pi / 2, XF, dtype=np.float32)[:, None]
out = np.concatenate([p1[:-XF], p1[-XF:] * np.cos(th) + p2[:XF] * np.sin(th), p2[XF:]])
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', 'bgm.wav'], input=out.astype(np.float32).tobytes(), check=True)
print('bgm.wav', round(len(out) / SR, 2), '秒。曲が入る所＝', round(HIT - A0, 2), '秒（曲の', HIT, '秒）')
