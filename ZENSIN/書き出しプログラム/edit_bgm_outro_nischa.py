# BGM「Outro」（M83）をニーシャ・シャー（2026-12-29）の長さに合わせて組む。edit_bgm_outro_inoue.py（2026-12-22 井上尚弥）と同じ作り。outro.wav → bgm.wav（リールの 0秒＝bgm.wav の 0秒）
# 前半：曲の 6.0〜37.45秒（歌のない静かな前半。シンセの持続音だけ。6.2秒あたりで音が入る）を +11dB して使う（そのままだとサビより約12dB小さく、声の下でほとんど聞こえないため）
# ニーシャ・シャー：リールの 24.44秒（9枚目「…emailed my manager」と10枚目「and I said, I'm turning down that bonus」の間の声のない所、24.41〜24.55秒）で、曲の 148.80秒（サビ）へ切りかえる。
#   前半は曲の 6.0〜30.44秒。最後は曲の約 157.3秒
# 以下は井上尚弥のときの説明（値だけ変えた）
# 後半：リールの 31.45秒で、曲の 148.80秒（サビ。148.81秒で低い音（20〜150Hz）が約11dB 上がり、低音とドラムが入る。拍は約1.1秒ごと）へ切りかえる
#   31.45秒は、8枚目「…3月9日は」と9枚目「5階級制覇／WBCフェザー級／【チャンピオン】…」の間（声のない所、31.39〜31.58秒）。
#   話がいちばん上がる「チャンピオンになる姿を」の頭でサビに入り、そのまま最後の「キャリアにとってのゴール」まで続く。サビの 148〜202秒に歌はない（12/15 の記録）
# つなぎ目は 0.05秒の等パワーで重ねる
import numpy as np, subprocess, sys
SR = 48000
src = sys.argv[1] if len(sys.argv) > 1 else 'outro.wav'
a = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', src, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2)
i = lambda t: int(round(t * SR))
A0, HIT, B0, TOTAL, GAIN = 6.0, 24.44, 148.80, 33.5, 8.0  # 前半は +8dB（井上は +11dB。+11 だとサビとほぼ同じ大きさになり、山が立たないため）
XF = int(0.05 * SR)
p1 = a[i(A0):i(A0 + HIT) + XF] * (10 ** (GAIN / 20))
p2 = a[i(B0):i(B0 + TOTAL - HIT)]
th = np.linspace(0, np.pi / 2, XF, dtype=np.float32)[:, None]
out = np.concatenate([p1[:-XF], p1[-XF:] * np.cos(th) + p2[:XF] * np.sin(th), p2[XF:]])
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', 'bgm.wav'], input=out.astype(np.float32).tobytes(), check=True)
print('bgm.wav', round(len(out) / SR, 2), '秒。サビの入り＝', HIT, '秒（曲の', B0, '秒）')
