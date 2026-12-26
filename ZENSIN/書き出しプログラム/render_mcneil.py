# ZENSIN 書き出し（マーク・ローバー「知らないから、踏み出せる。」案A テンポ版。元動画 MIT 公式（0FGlsuTnt_U）の卒業式スピーチの 265〜348・469〜481秒。clip.mkv は元 260〜485秒を 1440x810（x 240・y 110）で切り出して 1020x574 に縮めたもの。左右のプロンプターと客席の画は入れない。2026-12-25）
# 元動画：The Knowledge Project Podcast 公式 YouTube（pRXMqm5bMFk）Elon Operates at Impossible Speed - Ex-Tesla President（render_rober.py から。2026-12-26）
# 2026-12-26 ジョン・マクニール：元動画は AV1 3840×2160・24fps。clip.mkv（本人の画 2340x1316・引きの画 1440x810 を切り出して 1020×574 に縮めたもの。24fps）を作ってから使う。司会の画は使う区間に入れない
# 2026-12-22 テンポ版：plan.json の "speed"（1.1）で映像も声と同じ割合で速める（setpts で速めてから 30fps にそろえる）。字幕の秒は速めたあとの秒
# 指示書「最新の仕様」とジョーダン C案（render_jordan_limits_c.py）の形に合わせる：
#  1080×1920、黒背景、16:9 の角丸カード（幅1020・高さ574・半径80・縁70pxを最大55%暗く）、最初の約1.5秒で中央の線から上下に開く
#  字幕は一番上のレイヤー、行頭 x 80、最後の行の下端 y 723。リード白 / 本文クリーム #E9DCC0 / 強調語 白＋黒い発光
#  ロゴ x 中央・y 1188・高さ188・不透明度60%、その下にタイトルと話者名
import os, sys, subprocess, json as _j, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
FPS_NUM, FPS_DEN = 30, 1  # 書き出しは 30fps（元動画は 24fps。fps フィルターでコマを足す）
FPS = FPS_NUM / FPS_DEN
SRC = os.environ.get("SRC", "clip.mkv")
OFF = 0.0  # clip.mkv の秒（clip は元動画の 1650〜1760秒。clip = 元−1650）
SEGS = [tuple(x) for x in _j.load(open("plan.json"))["segs"]]  # 元動画の秒
SPEED = float(_j.load(open("plan.json")).get("speed", 1.0))  # 2026-12-22 テンポ版：映像も声と同じ割合で速める（plan.json の "speed"。字幕の秒は速めたあとの秒）
AUDIO = os.environ.get("AUDIO", "mix.wav")
OUT = sys.argv[1] if len(sys.argv) > 1 else "out.mp4"
LOGO = "logo.png" if os.path.exists("logo.png") else None
if not LOGO: raise SystemExit("logo.png がありません")
ONLY = None
if len(sys.argv) > 2:  # 確認用：指定の秒だけ PNG に書き出す
    ONLY = [float(x) for x in sys.argv[2].split(",")]

CARD_W, CARD_H, CARD_X = 1020, 574, 30
CARD_Y = (H - CARD_H) // 2  # 673
RADIUS, EDGE, EDGE_MAX = 80, 70, 0.55
OPEN_T = 1.5
# 切り出し (w, h, x, y)。src.mp4（1920×1080）の座標
CROP = (1020, 574, 0, 0)  # clip.mkv はもう切り出してある（本人の画は元 3840x2160 の 2340x1316・x 980・y 110、引きの画は 1440x810・x 2400・y 175。番組のロゴ（左上・右上）を外す）
SPK = CROP
WIDE = CROP
# 本人が映らない画の所は、本人の1コマを止めて使う（("hold", clip の秒, 切り出し)）
SHOTS = [(0.0, 1.06, ('hold', 1.09, (1020, 574, 0, 0))), (1.06, 185.85, (1020, 574, 0, 0)), (185.85, 187.885, ('hold', 185.78, (1020, 574, 0, 0))), (187.885, 189.92, ('hold', 189.95, (1020, 574, 0, 0))), (189.92, 225.0, (1020, 574, 0, 0)), (225.0, 200.0, ('hold', 224.93, (1020, 574, 0, 0)))]  # 2台（CAM1・CAM2）。客席と泣き顔に近い所は fill で本人の別の秒
XF = 0.03  # 音のつなぎ目の重なり（cut_audio_sharran.py と同じ）。映像の長さからも引かないと、後ろほど口と声がずれる
MERGE_GAP = 0.25  # 切った間がこれ以下なら、映像は切らずにつなげる（短いつなぎ目が続くとカクカクするため）
MAX_DRIFT = 0.15  # ただし、つないだ間の合計（口と声のずれ）は 0.15秒まで（5コマ足らず）
# 引きの画で覆う所（リールの秒 r0〜r1 を、引きの画の元動画の秒 src から）。短いつなぎ目が残る所を覆う
COVERS = []
def _split_shots(a, b):
    out = []
    for s0, s1, c in SHOTS:
        lo, hi = max(a, s0), min(b, s1)
        if hi - lo > 0.001:
            if isinstance(c[0], str) and c[0] == "hold":  # ("hold", 秒, 切り出し)：その秒の1コマを止めて使う（2026-12-17 ケイメル。区間の頭の 0.2秒だけ前のカメラが残る所）
                out.append((c[1], c[1] + (hi - lo), ("H",) + tuple(c[2]))); continue
            if isinstance(c[0], str):  # 聞き手の画：話者の画の別の所で同じ長さを埋める
                lo, hi, c = c[1] + (lo - s0), c[1] + (hi - s0), (tuple(c[2]) if len(c) > 2 else SPK)
            out.append((lo, hi, c))
    return out
def pieces():
    """映像の切れ端 [(a, b, crop)]（元動画の秒）"""
    V = [(a, b - (XF if i < len(SEGS) - 1 else 0)) for i, (a, b) in enumerate(SEGS)]
    G = []  # [始まり, 長さ, 元の終わり, 口と声のずれ]
    for a, b in V:
        gap = a - G[-1][2] if G else 0
        # 2026-12-22 井上尚弥：短い間を続けてつなぐと、映像が声より遅れていく（ずれ＝つないだ間の合計）。ずれが MAX_DRIFT を超えるときは映像も切って合わせ直す
        if G and 0 < gap <= MERGE_GAP + XF and G[-1][3] + gap <= MAX_DRIFT: G[-1][1] += b - a; G[-1][2] = b; G[-1][3] += gap
        else: G.append([a, b - a, b, 0.0])
    base = []
    for a, d, _, _ in G: base += _split_shots(a, a + d)
    # 引きの画で覆う
    out, t = [], 0.0
    covers = sorted(COVERS)
    for lo, hi, c in base:
        d = hi - lo; t0, t1 = t, t + d; t = t1
        cur = t0
        for r0, r1, src in covers:
            if r1 <= cur or r0 >= t1: continue
            if r0 > cur: out.append((lo + (cur - t0), lo + (r0 - t0), c))
            cs, ce = max(r0, cur), min(r1, t1)
            out.append((src + (cs - r0), src + (ce - r0), WIDE))
            cur = ce
        if cur < t1: out.append((lo + (cur - t0), hi, c))
    # 長さ0の切れ端を捨て、元動画で続いている切れ端は1つにまとめる
    res = []
    for lo, hi, c in out:
        if hi - lo < 0.5 / FPS: continue
        if res and res[-1][2] == c and abs(res[-1][1] - lo) < 0.002: res[-1] = (res[-1][0], hi, c)
        else: res.append((lo, hi, c))
    return res

CREAM = (233, 220, 192)
WHITE = (255, 255, 255)
SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
INTER = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"
SZ_LEAD, SZ_BODY, SZ_EMPH = 90, 120, 156  # 720基準 60/80/104 の1.5倍
SZ_QUOTE = 86  # 「」つきのセリフは横一列にする（2026-12-08 の指示）。12文字でも幅 950 に収まる大きさ
TRACK = -0.07
X0, BOTTOM = 80, 723

fonts = {}
def font(size, path=SERIF, index=0):
    k = (size, path, index)
    if k not in fonts:
        fonts[k] = ImageFont.truetype(path, size, index=index)
    return fonts[k]

# ---- 字幕（リールの秒）。行は「／」、強調語は【】、最重要語は《》 ----
import json as _j
_P=_j.load(open('plan.json'))
SUBS=[tuple(x) for x in _P['subs']]
TITLE = "知らないから、踏み出せる。"
NAME_JA = "マーク・ローバー"
NAME_ROLE = "元NASAのエンジニア・YouTuber"
NAME_EN = "MARK ROBER"

def parse_line(line, lead, quote=False):
    runs, buf, mode = [], "", None
    plain = "quote" if quote else ("lead" if lead else "body")
    i = 0
    while i < len(line):
        c = line[i]
        if c in "【《":
            if buf: runs.append((buf, plain))
            buf, mode = "", ("emph" if c == "【" else "top")
        elif c in "】》":
            runs.append((buf, mode)); buf, mode = "", None
        else:
            buf += c
        i += 1
    if buf: runs.append((buf, plain))
    return runs

def run_style(kind):
    if kind == "lead": return SZ_LEAD, WHITE
    if kind == "quote": return SZ_QUOTE, CREAM
    if kind == "body": return SZ_BODY, CREAM
    return SZ_EMPH, WHITE  # emph / top

def text_width(s, size):
    f = font(size)
    w = 0
    for ch in s:
        w += f.getlength(ch) + TRACK * size
    return w

def layout(sub):
    """各行の run を、ベースラインそろえで並べる。返り値: [(x, baseline, text, kind, size, color)]"""
    lines = sub.split("／")
    quote = "「" in sub          # 「」つきのセリフは横一列（2026-12-08 の指示）
    rows = []
    for li, line in enumerate(lines):
        runs = parse_line(line, li == 0 and len(lines) > 1, quote)
        asc = max(font(run_style(k)[0]).getmetrics()[0] for _, k in runs)
        desc = max(font(run_style(k)[0]).getmetrics()[1] for _, k in runs)
        rows.append((runs, asc, desc))
    # 下から積む：最後の行の下端（字の下＝ベースライン＋小さめの余白）を BOTTOM に
    items = []
    y_bottom = BOTTOM
    placed = []
    for runs, asc, desc in reversed(rows):
        maxsize = max(run_style(k)[0] for _, k in runs)
        base = y_bottom - int(maxsize * 0.12)
        placed.append((runs, base))
        y_bottom = base - int(maxsize * 0.86) - 4  # 行間をつめる
    for runs, base in reversed(placed):
        x = X0
        for t, k in runs:
            size, col = run_style(k)
            items.append((x, base, t, k, size, col))
            x += text_width(t, size)
        if x > W - 50:
            print("WARN line too wide", sub, x, file=sys.stderr)
    return items

def draw_run(img, x, base, t, size, color, alpha=1.0):
    d = ImageDraw.Draw(img)
    f = font(size)
    asc = f.getmetrics()[0]
    cx = x
    for ch in t:
        d.text((cx, base - asc), ch, font=f, fill=color + (int(255 * alpha),))
        cx += f.getlength(ch) + TRACK * size

def ease_out(p):
    p = min(max(p, 0), 1)
    return 1 - (1 - p) ** 3

def render_sub(sub, t, t0, t1):
    """字幕1つを RGBA で描く（1080×1920）"""
    items = layout(sub)
    base_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    emph_layers = []
    a_in = ease_out((t - t0) / 0.4)
    a_out = 1.0 if t < t1 - 0.3 else max(0.0, (t1 - t) / 0.3)
    alpha = a_in * a_out
    dy = int(20 * (1 - a_in))
    for (x, base, txt, k, size, col) in items:
        if k in ("lead", "body", "quote"):   # 「」つきのセリフは、ふつうの字幕と同じく一度に出す
            draw_run(base_layer, x, base + dy, txt, size, col)
        else:
            delay, dur = (0.15, 0.35) if k == "emph" else (0.22, 0.45)
            p = (t - t0 - delay) / dur
            if p <= 0: continue
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            draw_run(lay, x, base + dy, txt, size, col)
            wfull = text_width(txt, size)
            # 左から右へ描き出し
            reveal = ease_out(p)
            arr = np.array(lay)
            cut = int(x + wfull * reveal + size * 0.15)
            arr[:, cut:, 3] = 0
            lay = Image.fromarray(arr)
            if k == "top":
                s = 1.12 - 0.12 * ease_out(p)
                if s != 1.0:
                    cxm, cym = x + wfull / 2, base + dy - size * 0.4
                    lay = lay.transform((W, H), Image.AFFINE,
                                        (1 / s, 0, cxm - cxm / s, 0, 1 / s, cym - cym / s), resample=Image.BICUBIC)
            glow = max(0.0, min(1.0, (p - 0.7) / 0.3))
            emph_layers.append((lay, glow))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # 通常の文字：薄い黒の影（2段のぼかし）
    a = np.array(base_layer)[:, :, 3]
    sh = Image.fromarray((a * 0.75).astype(np.uint8))
    sh1 = sh.filter(ImageFilter.GaussianBlur(6)); sh2 = sh.filter(ImageFilter.GaussianBlur(18))
    shadow = np.maximum(np.array(sh1), np.array(sh2))
    out = Image.alpha_composite(out, Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [Image.fromarray(shadow)]))
    out = Image.alpha_composite(out, base_layer)
    for lay, glow in emph_layers:
        if glow > 0:
            ga = np.array(lay)[:, :, 3].astype(np.float32)
            g1 = np.array(Image.fromarray(ga.astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))).astype(np.float32)
            g2 = np.array(Image.fromarray(ga.astype(np.uint8)).filter(ImageFilter.GaussianBlur(26))).astype(np.float32)
            gl = np.clip((g1 * 1.6 + g2 * 1.4) * glow, 0, 255).astype(np.uint8)
            out = Image.alpha_composite(out, Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [Image.fromarray(gl)]))
        out = Image.alpha_composite(out, lay)
    if alpha < 1:
        arr = np.array(out); arr[:, :, 3] = (arr[:, :, 3] * alpha).astype(np.uint8); out = Image.fromarray(arr)
    return out

# ---- 固定のレイヤー（ロゴ・タイトル・話者名） ----
def static_layer():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if LOGO:
        lg = Image.open(LOGO).convert("RGBA")
        h = 188; w = round(lg.width * h / lg.height)
        lg = lg.resize((w, h), Image.LANCZOS)
        a = np.array(lg); a[:, :, 3] = (a[:, :, 3] * 0.6).astype(np.uint8)
        lay.alpha_composite(Image.fromarray(a), ((W - w) // 2, 1188))
    def center(txt, y, f, fill, track=0.0):
        widths = [f.getlength(c) + track * f.size for c in txt]
        x = (W - (sum(widths) - track * f.size)) / 2
        for c, wv in zip(txt, widths):
            d.text((x, y), c, font=f, fill=fill); x += wv
    ts = 56  # 長いタイトルは左右50pxの内側に収まるまで小さくする
    while sum(font(ts).getlength(c) for c in TITLE) > W - 140 and ts > 40: ts -= 1
    center(TITLE, 1415 + (56 - ts) // 2, font(ts), CREAM + (255,))
    # 「元プロ野球選手　イチロー」：肩書きも名前と同じフォント・大きさ（30px）・色（白）。間は全角スペース
    center(NAME_ROLE + "\u3000" + NAME_JA, 1495, font(30), WHITE + (255,))
    center(NAME_EN, 1540, ImageFont.truetype(INTER, 20), (255, 255, 255, 140), track=0.25)
    # タイトルにも薄い影
    a = np.array(lay)[:, :, 3]
    sh = Image.fromarray((a * 0.5).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8))
    base = Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [sh])
    return Image.alpha_composite(base, lay)

# ---- カードのマスク（角丸＋縁を暗く） ----
def card_mask():
    m = Image.new("L", (CARD_W, CARD_H), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, CARD_W - 1, CARD_H - 1), RADIUS, fill=255)
    m4 = m.resize((CARD_W * 4, CARD_H * 4)); m = m4.resize((CARD_W, CARD_H), Image.LANCZOS)
    # 縁からの距離で暗くする
    dist = np.array(m.filter(ImageFilter.GaussianBlur(EDGE / 2))).astype(np.float32) / 255
    dark = 1 - EDGE_MAX * np.clip(1 - dist * 1.0, 0, 1) ** 1.2
    return np.array(m).astype(np.float32) / 255, dark

mask, dark = card_mask()
STATIC = static_layer()

def frame_reader():
    flt = []
    # 切れ端ごとにコマ数を固定する（つなぎが多いと、コマの端数がたまって映像が音より遅れるため）
    acc = 0.0
    P = pieces()
    for i, (a, b, c) in enumerate(P):
        n = round((acc + (b - a) / SPEED) * FPS) - round(acc * FPS)
        acc += (b - a) / SPEED
        if c[0] == "H":  # 1コマを止める
            cw, ch, cx, cy = c[1:]
            flt.append(f"[{i}:v]fps={FPS_NUM}/{FPS_DEN},trim=end_frame=1,tpad=stop={max(0, n - 1)}:stop_mode=clone,setpts=PTS-STARTPTS,crop={cw}:{ch}:{cx}:{cy},scale={CARD_W}:{CARD_H}:flags=lanczos,setsar=1[v{i}]")
            continue
        cw, ch, cx, cy = c
        flt.append(f"[{i}:v]setpts=(PTS-STARTPTS)/{SPEED},fps={FPS_NUM}/{FPS_DEN},trim=end_frame={n},setpts=PTS-STARTPTS,crop={cw}:{ch}:{cx}:{cy},scale={CARD_W}:{CARD_H}:flags=lanczos,setsar=1[v{i}]")
    flt.append("".join(f"[v{i}]" for i in range(len(P))) + f"concat=n={len(P)}:v=1:a=0,eq=gamma=1.08:saturation=1.08[v]")  # 2026-12-23 デイモンド・ジョン案C と同じ（ガンマ・彩度 1.08）。2026-12-26 マクニール：元は 4K を縮めたもの。unsharp もノイズ減らしもかけない
    cmd = ["ffmpeg", "-loglevel", "error"]
    for a, b, _ in P: cmd += ["-ss", f"{a - OFF:.3f}", "-to", f"{b - OFF + 0.2:.3f}", "-i", SRC]
    cmd += ["-filter_complex", ";".join(flt), "-map", "[v]", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = CARD_W * CARD_H * 3
    while True:
        buf = p.stdout.read(n)
        if len(buf) < n: break
        yield np.frombuffer(buf, np.uint8).reshape(CARD_H, CARD_W, 3)

def compose(fr, t):
    canvas = np.zeros((H, W, 3), np.float32)
    card = fr.astype(np.float32) * dark[:, :, None]
    # 開く動き：中央の細い線から上下に（最初は速く、だんだんゆっくり）
    hh = CARD_H if t >= OPEN_T else max(2, int(CARD_H * ease_out(t / OPEN_T)))
    top = (CARD_H - hh) // 2
    m = np.zeros_like(mask); m[top:top + hh] = mask[top:top + hh]
    if hh < CARD_H:  # 開いている途中も角を丸く
        sub = Image.new("L", (CARD_W, hh), 0)
        ImageDraw.Draw(sub).rounded_rectangle((0, 0, CARD_W - 1, hh - 1), min(RADIUS, hh // 2), fill=255)
        m = np.zeros_like(mask); m[top:top + hh] = np.array(sub).astype(np.float32) / 255
    region = canvas[CARD_Y:CARD_Y + CARD_H, CARD_X:CARD_X + CARD_W]
    canvas[CARD_Y:CARD_Y + CARD_H, CARD_X:CARD_X + CARD_W] = region * (1 - m[:, :, None]) + card * m[:, :, None]
    img = Image.fromarray(canvas.astype(np.uint8)).convert("RGBA")
    img = Image.alpha_composite(img, STATIC)
    for t0, t1, s in SUBS:
        if t0 <= t < t1:
            img = Image.alpha_composite(img, render_sub(s, t, t0, t1))
    return img.convert("RGB")

dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", AUDIO], capture_output=True, text=True).stdout)
nframes = int(dur * FPS)

if ONLY:
    frames = {}
    for i, fr in enumerate(frame_reader()):
        t = i / FPS
        for want in ONLY:
            if abs(t - want) < 0.5 / FPS:
                compose(fr, t).save(f"check_{want:05.2f}.png")
        if t > max(ONLY) + 1: break
    sys.exit(0)

enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                        "-r", f"{FPS_NUM}/{FPS_DEN}", "-i", "-", "-i", AUDIO,
                        "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", os.environ.get("PRESET", "slow"), "-crf", os.environ.get("CRF", "14"), "-pix_fmt", "yuv420p",  # 2026-12-22：CRF=0 PRESET=ultrafast で劣化なしの中間を作り、そこから CRF14・18・23 の3本を作る
                        "-c:a", "aac", "-b:a", "320k",  # 2026-12-22：256k では出だし（0.38秒）だけ true peak が +0.3dBTP に上がった（エンコーダーのくせ。wav は −2.2）。320k で −2.1dBTP
                         "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
for i, fr in enumerate(frame_reader()):
    if i >= nframes: break
    enc.stdin.write(np.asarray(compose(fr, i / FPS)).tobytes())
    if i % 120 == 0: print(i, "/", nframes, flush=True)
enc.stdin.close(); enc.wait()
print("done", OUT)
