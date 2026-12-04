# ZENSIN 書き出し・横（1920×1080）（コーディー・サンチェス「努力の量で、収入は決まらない。」1分30秒版の横動画。縦の版と、字幕・音・切り方は同じ。Lewis Howes の動画「They're About To Reset the Rules of Wealth — Your Last Chance To Get Ahead Is Now」（2026-09-21、番組では EP 1983）の 54:44〜57:33 から。clip.mov は、元動画の 3280〜3460秒を 4K のまま切り出したもの。引きの画は話者だけを切り出す。2026-12-04）
# 元動画：Lewis Howes のチャンネルの総集編（1920×1080・29.97fps）。1818〜1914 秒を clip.mov にして使う。
# 番組の文字の重ねはない。聞き手が映る所は、話者の画で埋める
# 指示書「最新の仕様」とマイロンの回（render_myron.py）の形に合わせる：
#  1080×1920、黒背景、16:9 の角丸カード（幅1020・高さ574・半径80・縁70pxを最大55%暗く）、最初の約1.5秒で中央の線から上下に開く
#  字幕は一番上のレイヤー、行頭 x 80、最後の行の下端 y 723。リード白 / 本文クリーム #E9DCC0 / 強調語 白＋黒い発光
#  ロゴ x 中央・y 1188・高さ188・不透明度60%、その下にタイトルと話者名
import os, sys, subprocess, json as _j, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1920, 1080  # 横動画（12/4 の指示「これを横動画で作って」）
FPS_NUM, FPS_DEN = 30000, 1001  # 元動画と同じ 29.97fps
FPS = FPS_NUM / FPS_DEN
SRC = "clip.mov"
OFF = 0.0  # clip.mov の秒をそのまま使う（clip.mov の 0 秒 = 元動画の 3280 秒）
SEGS = [tuple(x) for x in _j.load(open("plan.json"))["segs"]]  # 元動画の秒
AUDIO = os.environ.get("AUDIO", "mix.wav")
OUT = sys.argv[1] if len(sys.argv) > 1 else "out.mp4"
LOGO = "logo.png" if os.path.exists("logo.png") else None
ONLY = None
if len(sys.argv) > 2:  # 確認用：指定の秒だけ PNG に書き出す
    ONLY = [float(x) for x in sys.argv[2].split(",")]

CARD_W, CARD_H, CARD_X = 1920, 1080, 0  # 横は映像を画面いっぱいに
CARD_Y = 0
RADIUS, EDGE, EDGE_MAX = 80, 70, 0.55
OPEN_T = 0.0  # 横は開く動きなし
# カメラのカット（元動画の秒）ごとの切り出し (w, h, x, y)。clip.mp4（1920×1080）の座標
SPK = (2880, 1620, 880, 200)  # 話者の寄りの画（4K。左の窓の「GREATNESS」の文字を外す）
MED = (1280, 720, 440, 0)    # 寄りの画（同じカメラを大きく切り出す。つなぎ目ごとに切りかえて、飛んで見えるのをやわらげる）
WIDE = (1760, 990, 80, 45)  # 引きの画（2人と番組のセット）
WIDE_AT = 950.0             # 引きの画を使う元動画の秒（946.19〜957.57 が引き）
# 聞き手（ルイス）が映る所は ("fill", 埋めに使う元動画の秒) で、話者の画の別の所から同じ長さを使う
SHOTS = [(0, 7.14, (2880, 1620, 880, 200)), (7.14, 9.11, ('fill', 5.0)), (9.11, 32.0, (2880, 1620, 880, 200)), (32.0, 34.83, ('fill', 20.0)), (34.83, 42.48, (2880, 1620, 880, 200)), (42.48, 50.65, (1600, 900, 480, 840)), (50.65, 63.56, (2880, 1620, 880, 200)), (63.56, 74.74, (1600, 900, 480, 840)), (74.74, 113.58, (2880, 1620, 880, 200)), (113.58, 124.02, (1600, 900, 480, 840)), (124.02, 133.97, (2880, 1620, 880, 200)), (133.97, 136.4, ('fill', 127.0)), (136.4, 145.55, (1600, 900, 480, 840)), (145.55, 158.73, (2880, 1620, 880, 200)), (158.73, 170.27, (1600, 900, 480, 840)), (170.27, 173.27, (2880, 1620, 880, 200)), (173.27, 200.0, (1600, 900, 480, 840))]  # カメラは1台。つなぎ目ごとに切り出しを切りかえる
XF = 0.03  # 音のつなぎ目の重なり（cut_audio_sharran.py と同じ）。映像の長さからも引かないと、後ろほど口と声がずれる
MERGE_GAP = 0.25  # 切った間がこれ以下なら、映像は切らずにつなげる（短いつなぎ目が続くとカクカクするため）
# 引きの画で覆う所（リールの秒 r0〜r1 を、引きの画の元動画の秒 src から）。短いつなぎ目が残る所を覆う
COVERS = []
def _split_shots(a, b):
    out = []
    for s0, s1, c in SHOTS:
        lo, hi = max(a, s0), min(b, s1)
        if hi - lo > 0.001:
            if isinstance(c[0], str):  # 聞き手の画：話者の画の別の所で同じ長さを埋める
                lo, hi, c = c[1] + (lo - s0), c[1] + (hi - s0), SPK
            out.append((lo, hi, c))
    return out
def pieces():
    """映像の切れ端 [(a, b, crop)]（元動画の秒）"""
    V = [(a, b - (XF if i < len(SEGS) - 1 else 0)) for i, (a, b) in enumerate(SEGS)]
    G = []  # [始まり, 長さ, 元の終わり]
    for a, b in V:
        if G and 0 < a - G[-1][2] <= MERGE_GAP + XF: G[-1][1] += b - a; G[-1][2] = b
        else: G.append([a, b - a, b])
    base = []
    for a, d, _ in G: base += _split_shots(a, a + d)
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
SZ_LEAD, SZ_BODY, SZ_EMPH = 60, 80, 104  # 横：縦の 2/3
TRACK = -0.07
X0, BOTTOM = 0, 1020  # 横：字幕は下の中央にそろえる（顔に被せない）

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
TITLE = "努力の量で、収入は決まらない。"
NAME_JA = "コーディー・サンチェス"
NAME_ROLE = "投資家・起業家"  # 話者名の前に何者かを書く（11/15 の指示）
NAME_EN = "CODIE SANCHEZ"

def parse_line(line, lead):
    runs, buf, mode = [], "", None
    i = 0
    while i < len(line):
        c = line[i]
        if c in "【《":
            if buf: runs.append((buf, "lead" if lead else "body"))
            buf, mode = "", ("emph" if c == "【" else "top")
        elif c in "】》":
            runs.append((buf, mode)); buf, mode = "", None
        else:
            buf += c
        i += 1
    if buf: runs.append((buf, "lead" if lead else "body"))
    return runs

def run_style(kind):
    if kind == "lead": return SZ_LEAD, WHITE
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
    rows = []
    for li, line in enumerate(lines):
        runs = parse_line(line, li == 0 and len(lines) > 1)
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
        lw = sum(text_width(t, run_style(k)[0]) for t, k in runs)
        x = (W - lw) / 2
        for t, k in runs:
            size, col = run_style(k)
            items.append((x, base, t, k, size, col))
            x += text_width(t, size)
        if x > W - 100:
            print("WARN line too wide", sub, x, file=sys.stderr)
    return items


# ---- 横：字幕を横に広げる（12/4 の指示「横動画の字幕をもっと広げて、3行は長い」） ----
# 1行に入るものは1行に、入らないものは「／」の位置で2行に分ける（左右の幅がいちばんそろう所で）
MAXW = W - 240
JOIN_SP = {"私より稼いでいるはず": "　", "大事なのは": "　"}  # この行のあとは、全角スペースを入れてつなぐ
def _w(line, lead):
    return sum(text_width(t, run_style(k)[0]) for t, k in parse_line(line, lead))
def _join(parts):
    out = ""
    for p in parts:
        if out: out += JOIN_SP.get(out.split("／")[-1].replace("【","").replace("】",""), "")
        out += p
    return out
def widen(sub):
    L = sub.split("／")
    one = _join(L)
    if _w(one, False) <= MAXW: return one
    best = None
    for i in range(1, len(L)):
        a, b = _join(L[:i]), _join(L[i:])
        m = max(_w(a, True), _w(b, False))
        if best is None or m < best[0]: best = (m, a + "／" + b)
    return best[1]
SUBS = [(t0, t1, widen(s)) for t0, t1, s in SUBS]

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
    dy = int(12 * (1 - a_in))
    for (x, base, txt, k, size, col) in items:
        if k in ("lead", "body"):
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
    # 横：ロゴは右上（高さ110・不透明度60%）、タイトルと話者名は左上
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if LOGO:
        lg = Image.open(LOGO).convert("RGBA")
        h = 110; w = round(lg.width * h / lg.height)
        lg = lg.resize((w, h), Image.LANCZOS)
        a = np.array(lg); a[:, :, 3] = (a[:, :, 3] * 0.6).astype(np.uint8)
        lay.alpha_composite(Image.fromarray(a), (W - w - 50, 36))
    def left(txt, x, y, f, fill, track=0.0):
        for c in txt:
            d.text((x, y), c, font=f, fill=fill); x += f.getlength(c) + track * f.size
    left(TITLE, 56, 44, font(44), CREAM + (255,))
    left(NAME_ROLE + "\u3000" + NAME_JA, 58, 108, font(26), WHITE + (255,))
    left(NAME_EN, 60, 148, ImageFont.truetype(INTER, 18), (255, 255, 255, 140), track=0.25)
    a = np.array(lay)[:, :, 3]
    sh = Image.fromarray((a * 0.7).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))
    base = Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [sh])
    return Image.alpha_composite(base, lay)

# ---- カードのマスク（角丸＋縁を暗く） ----
def card_mask():
    # 横：角丸なし。字幕が読みやすいよう、下の 45% をなだらかに暗くする（いちばん下で 55%）
    yy = np.linspace(0, 1, CARD_H)[:, None] * np.ones((1, CARD_W))
    dark = 1 - 0.55 * np.clip((yy - 0.55) / 0.45, 0, 1) ** 1.3
    return np.ones((CARD_H, CARD_W), np.float32), dark.astype(np.float32)
def _old_card_mask():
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
    for i, (a, b, (cw, ch, cx, cy)) in enumerate(P):
        n = round((acc + b - a) * FPS) - round(acc * FPS)
        acc += b - a
        flt.append(f"[{i}:v]fps={FPS_NUM}/{FPS_DEN},trim=end_frame={n},setpts=PTS-STARTPTS,crop={cw}:{ch}:{cx}:{cy},scale={CARD_W}:{CARD_H}:flags=lanczos,setsar=1[v{i}]")
    flt.append("".join(f"[v{i}]" for i in range(len(P))) + f"concat=n={len(P)}:v=1:a=0,eq=gamma=1.04:saturation=1.05,unsharp=5:5:0.3[v]")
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
                        "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
for i, fr in enumerate(frame_reader()):
    if i >= nframes: break
    enc.stdin.write(np.asarray(compose(fr, i / FPS)).tobytes())
    if i % 120 == 0: print(i, "/", nframes, flush=True)
enc.stdin.close(); enc.wait()
print("done", OUT)
