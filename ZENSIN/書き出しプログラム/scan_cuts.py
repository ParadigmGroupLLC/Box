"""固定カメラ向け。ふだんの画面と違うものが出た瞬間を探す。
使い方: python3 scan_ov3.py <動画> [fps]
画面を上・中・下の3段に分け、各段について「全編の中央値の画」を作り、
そこから大きく外れた時刻を出します。登録バナーや字幕の焼き込み、
別映像への切りかわりが、ここに出ます。
"""
import subprocess, sys, json, numpy as np

src = sys.argv[1]
fps = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0

meta = json.loads(subprocess.run(
    ['ffprobe','-v','error','-select_streams','v:0',
     '-show_entries','stream=width,height','-show_entries','format=duration',
     '-of','json', src], capture_output=True, text=True).stdout)
dur = float(meta['format']['duration'])
W, H = 320, 180          # 縮小して見る
print(f"長さ {dur:.1f}秒 ({dur/60:.1f}分)  {fps}枚/秒 = 約{int(dur*fps)}枚", flush=True)

p = subprocess.Popen(
    ['ffmpeg','-nostdin','-v','error','-i',src,
     '-vf',f'fps={fps},scale={W}:{H},format=gray',
     '-pix_fmt','gray','-f','rawvideo','-'],
    stdout=subprocess.PIPE, bufsize=10**8)

nb = W*H
frames = []
while True:
    buf = p.stdout.read(nb)
    if len(buf) < nb: break
    frames.append(np.frombuffer(buf, np.uint8).reshape(H, W))
    if len(frames) % 2000 == 0:
        print(f"  …{len(frames)}枚 ({len(frames)/fps/60:.1f}分)", flush=True)
p.stdout.close(); p.wait()

A = np.stack(frames)            # (N,180,320) uint8
N = len(A)
print(f"読み込み完了 {N}枚", flush=True)
np.save('mylett_src/frames_gray.npy', A)

bands = {'上': (0, 60), '中': (60, 120), '下': (120, 180)}
report = {}
for name, (y0, y1) in bands.items():
    B = A[:, y0:y1, :].astype(np.int16)
    med = np.median(B, axis=0)                      # ふだんの画
    d = np.abs(B - med).mean(axis=(1, 2))           # 1枚ごとのズレ
    report[name] = d
    thr = np.percentile(d, 50) + 6 * (np.percentile(d, 75) - np.percentile(d, 25) + 0.5)
    idx = np.flatnonzero(d > thr)
    print(f"\n【{name}の段】ふだんからのズレ 中央値{np.median(d):.1f} しきい値{thr:.1f} → {len(idx)}枚が外れ値")
    if len(idx):
        runs = []
        for i in idx:
            t = i / fps
            if runs and t - runs[-1][1] <= 2.0/fps + 0.01:
                runs[-1][1] = t
                runs[-1][2] = max(runs[-1][2], float(d[i]))
            else:
                runs.append([t, t, float(d[i])])
        print(f"  まとまり {len(runs)}区間（上位20）:")
        for s, e, m in sorted(runs, key=lambda r: -r[2])[:20]:
            print(f"    {s:8.1f}〜{e:8.1f}秒  ズレ{m:.1f}")
np.save('mylett_src/dev_bands.npy', np.stack([report['上'], report['中'], report['下']]))
print("\n保存: frames_gray.npy / dev_bands.npy")
