# BGM「Outro」（M83）を井上尚弥 案A テンポ版の長さに合わせて組む（2026-12-22。edit_bgm_outro_inoue.py と同じ組み方で、秒だけ変えた）。outro.wav → bgm.wav（リールの 0秒＝bgm.wav の 0秒）
# 前半：曲の 6.0〜34.24秒（歌のない静かな前半。シンセの持続音だけ。6.2秒あたりで音が入る）を +11dB して使う（そのままだとサビより約12dB小さく、声の下でほとんど聞こえないため）
# 後半：リールの 28.24秒で、曲の 148.80秒（サビ。148.81秒で低い音（20〜150Hz）が約11dB 上がり、低音とドラムが入る。拍は約1.1秒ごと）へ切りかえる
#   28.24秒は、8枚目「…3月9日は」と9枚目「5階級制覇／WBCフェザー級／【チャンピオン】…」の間（声のない所、28.20〜28.35秒）。
#   話がいちばん上がる「チャンピオンになる姿を」の頭でサビに入り、そのまま最後の「キャリアにとってのゴール」まで続く。サビの 148〜202秒に歌はない（12/15 の記録）
# つなぎ目は 0.05秒の等パワーで重ねる
import numpy as np, subprocess, sys
SR = 48000
src = sys.argv[1] if len(sys.argv) > 1 else 'outro.wav'
a = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', src, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2)
i = lambda t: int(round(t * SR))
A0, HIT, B0, TOTAL, GAIN = 6.0, 28.24, 148.80, 43.0, 11.0
XF = int(0.05 * SR)
p1 = a[i(A0):i(A0 + HIT) + XF] * (10 ** (GAIN / 20))
p2 = a[i(B0):i(B0 + TOTAL - HIT)]
th = np.linspace(0, np.pi / 2, XF, dtype=np.float32)[:, None]
out = np.concatenate([p1[:-XF], p1[-XF:] * np.cos(th) + p2[:XF] * np.sin(th), p2[XF:]])
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', 'bgm.wav'], input=out.astype(np.float32).tobytes(), check=True)
print('bgm.wav', round(len(out) / SR, 2), '秒。サビの入り＝', HIT, '秒（曲の', B0, '秒）')
