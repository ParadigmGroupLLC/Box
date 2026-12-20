# BGM「Clocks」を C案の長さに合わせて組む（2026-12-20 ジョーダン C案。edit_bgm_clocks_jordan.py と同じ組み方で、最後だけ 13.0→12.0 秒）
# 出だし（ピアノだけ、0〜14.957秒）のあと、後半の4小節（7.647〜14.957秒）を2回くり返し、3回目からそのまま曲の続き（14.957秒〜、バンドが入る）へ進む。
# 組んだ曲の 29.577 秒でバンドが入る（14.957＋7.31×2）。リールでは組んだ曲の 5.037 秒から使うので、バンドの入りはリールの 24.54 秒
# （9枚目「その声が／火に【薪】をくべた」の出だし＝声の始まり）。歌（曲の 29.6 秒から）は入らない（リールの最後は元の曲の約 25.7 秒）。
# つなぎ目は 0.04秒の等パワーで重ねる。clocks.wav → bgm.wav
import numpy as np, subprocess
SR = 48000
a = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', 'clocks.wav', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2)
ENT, L = 14.957, 7.31   # バンドが入る秒、4小節の長さ
B0 = ENT - L
XF = int(0.04 * SR)
i = lambda t: int(round(t * SR))
parts = [a[:i(ENT)], a[i(B0):i(ENT)], a[i(B0):i(ENT)], a[i(B0):i(B0) + i(L) + i(12.0)]]
out = parts[0].copy()
for p in parts[1:]:
    pre = a[i(B0) - XF:i(B0)]
    th = np.linspace(0, np.pi / 2, XF, dtype=np.float32)[:, None]
    out[-XF:] = out[-XF:] * np.cos(th) + pre * np.sin(th)
    out = np.concatenate([out, p])
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', 'bgm.wav'], input=out.astype(np.float32).tobytes(), check=True)
