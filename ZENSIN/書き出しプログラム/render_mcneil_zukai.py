# ジョン・マクニール 図解入りの版の書き出し（2026-12-26）
# 使い方（clip.mkv・plan.json・shots.json・logo.png・mix.wav がある作業フォルダで）:
#   CRF=0 PRESET=ultrafast python3 書き出しプログラム/render_mcneil_zukai.py 出力.mp4
# 案A を書き出したときの render.py（setup.py が render_mcneil.py＋conf_mcneil_a.py から作ったもの）をそのまま読み、
# カードの中身を作るところ（compose の1行）だけを差しかえて、zukai_mcneil.py の図解を溶け合わせる。
# 字幕・ロゴ・題・肩書き・カードの位置と開き方・音は案A と同じ。図解にはガンマ・彩度の補正（eq）をかけない（映像だけにかかる）
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import zukai_mcneil as ZK

BASE = os.environ.get("BASE", "render.py")
src = open(BASE, encoding="utf-8").read()
old = "    card = fr.astype(np.float32) * dark[:, :, None]\n"
new = ("    z = ZK.frame(t)  # 図解の場面なら (重ねる割合, 図) が返る\n"
       "    src = fr.astype(np.float32)\n"
       "    if z is not None:\n"
       "        za, zimg = z\n"
       "        src = src * (1 - za) + zimg.astype(np.float32) * za\n"
       "    card = src * dark[:, :, None]\n")
assert src.count(old) == 1, "render.py の compose が想定と違います"
src = src.replace(old, new)
exec(compile(src, BASE, "exec"), {"__name__": "__main__", "ZK": ZK, "__file__": os.path.abspath(BASE)})
