# ジョン・マクニール「完璧を待つな。まず始めろ。」図解入りの版（2026-12-26。ユーザー「この動画の説明をアニメーションにしたものを入れてみて」）
# 16:9 のカード（1020×574）の中身を、話している所に合わせて図解に差し替える。声・字幕・BGM・長さは変えない
#   D1 11.08〜14.83（5・6枚目）：「完璧な情報」のバーを待つ → ✕ → 人が歩き出す → 歩きながら明かりがつく（わかる）
#   D2 21.55〜24.62（9枚目）：行動 → 情報 → 確かさ の流れ図
#   D3 27.80〜35.22（11〜13枚目）：すぐ始めた人／待った人 の学びの曲線。差がひらき、最後に加速する（目盛りの数字は入れない）
# 字幕の下端（画面 y 723＝カードの y 50）と、ロゴ（画面 y 1188〜＝カードの y 515〜、中央）に重ならないよう、図はカードの y 75〜495・x 90〜930 に収める
# 色：背景は暗い墨色＋薄い方眼、線と文字はクリーム #E9DCC0、強調は白、待った人は灰、差の面は金（字幕と同じ Noto Serif CJK Bold）
import math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

CW, CH = 1020, 574
SS = 2  # 2倍で描いて縮める（線のギザギザを消す）
SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
CREAM = (233, 220, 192); WHITE = (255, 255, 255); GRAY = (140, 134, 122); GOLD = (201, 164, 92)
WIN = [(11.08, 14.83, "d1"), (21.55, 24.62, "d2"), (27.80, 35.22, "d3")]
FADE = 0.18  # 入りと出の溶け合わせ（境目の前後）

_f = {}
def F(sz):
    if sz not in _f: _f[sz] = ImageFont.truetype(SERIF, sz * SS)
    return _f[sz]

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(p): p = clamp(p); return 1 - (1 - p) ** 3          # ease out
def eio(p): p = clamp(p); return p * p * (3 - 2 * p)       # ease in-out
def ei(p): p = clamp(p); return p ** 2.2                   # ease in（加速）

def _bg():
    y, x = np.mgrid[0:CH, 0:CW].astype(np.float32)
    r = np.sqrt(((x - CW / 2) / CW) ** 2 + ((y - CH / 2) / CH) ** 2)
    base = np.stack([30 - 12 * r, 28 - 12 * r, 25 - 11 * r], -1)
    g = ((x % 34) < 1.2) | ((y % 34) < 1.2)
    base = base * (1 - 0.07 * g[..., None]) + np.array(CREAM, np.float32) * 0.07 * g[..., None]
    return np.clip(base, 0, 255).astype(np.uint8)
BG = _bg()

def S(v): return v * SS
def P(x, y): return (x * SS, y * SS)

def text_c(d, cx, cy, s, sz, col, a=1.0):
    f = F(sz); w = f.getlength(s); asc, desc = f.getmetrics()
    d.text((S(cx) - w / 2, S(cy) - (asc + desc) / 2), s, font=f, fill=col + (int(255 * a),))

def line(d, p0, p1, col, w, a=1.0):
    d.line([P(*p0), P(*p1)], fill=col + (int(255 * a),), width=S(w))
    for p in (p0, p1):
        r = w / 2; d.ellipse([S(p[0] - r), S(p[1] - r), S(p[0] + r), S(p[1] + r)], fill=col + (int(255 * a),))

def arrow(d, p0, p1, col, w, prog, a=1.0, head=18):
    if prog <= 0: return
    x = p0[0] + (p1[0] - p0[0]) * prog; y = p0[1] + (p1[1] - p0[1]) * prog
    line(d, p0, (x, y), col, w, a)
    if prog > 0.6:
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); h = head * eo((prog - 0.6) / 0.4)
        pts = [(x, y), (x - h * math.cos(ang - 0.5), y - h * math.sin(ang - 0.5)), (x - h * math.cos(ang + 0.5), y - h * math.sin(ang + 0.5))]
        d.polygon([P(*q) for q in pts], fill=col + (int(255 * a),))

def person(d, x, ground, col, a=1.0, step=0.0):
    # 頭と胴（丸と角丸）。歩くときは少し上下に揺れる
    bob = abs(math.sin(step * math.pi)) * 5
    d.ellipse([S(x - 19), S(ground - 98 - bob), S(x + 19), S(ground - 60 - bob)], fill=col + (int(255 * a),))
    d.rounded_rectangle([S(x - 23), S(ground - 54 - bob), S(x + 23), S(ground - 4 - bob)], S(16), fill=col + (int(255 * a),))

def glow_layer(lay, strength):
    if strength <= 0: return lay
    al = np.array(lay)[..., 3].astype(np.float32)
    g = np.array(Image.fromarray(al.astype(np.uint8)).filter(ImageFilter.GaussianBlur(S(9)))).astype(np.float32)
    g = np.clip(g * 1.3 * strength, 0, 255).astype(np.uint8)
    out = Image.merge("RGBA", [Image.new("L", lay.size, 255)] * 3 + [Image.fromarray(g)])
    return Image.alpha_composite(out, lay)

# ---- D1：完璧な情報を待つな → 始める → やりながらわかる ----
def d1(t):
    lay = Image.new("RGBA", (S(CW), S(CH)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    GROUND = 410
    # バー（完璧な情報）：ゆっくりしか進まない。✕（待つな）のあと薄くなる
    x0, x1, y0, y1 = 300, 720, 170, 222
    dim = 1 - 0.6 * eo((t - 1.15) / 0.4)
    ap = eo(t / 0.35) * dim
    text_c(d, (x0 + x1) / 2, 125, "完璧な情報", 40, CREAM, ap)
    d.rounded_rectangle([S(x0), S(y0), S(x1), S(y1)], S(26), outline=CREAM + (int(255 * ap),), width=S(5))
    fill = 0.08 + 0.22 * (1 - math.exp(-t / 0.9))  # 進むのがだんだん遅くなる（届かない）
    fx = x0 + 8 + (x1 - x0 - 16) * fill
    d.rounded_rectangle([S(x0 + 8), S(y0 + 8), S(fx), S(y1 - 8)], S(18), fill=CREAM + (int(200 * ap),))
    # 待っているあいだの「…」
    if t < 1.1:
        for i in range(3):
            on = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 7 - i * 0.9))
            r = 6; cx = x1 + 34 + i * 24
            d.ellipse([S(cx - r), S((y0 + y1) / 2 - r), S(cx + r), S((y0 + y1) / 2 + r)], fill=CREAM + (int(255 * ap * on),))
    # ✕（待つな）：11.85「information」のあと
    for k, (p0, p1) in enumerate((((x0 - 14, y0 - 16), (x1 + 14, y1 + 16)), ((x1 + 14, y0 - 16), (x0 - 14, y1 + 16)))):
        pr = eo((t - 0.85 - k * 0.12) / 0.22)
        if pr > 0:
            x = p0[0] + (p1[0] - p0[0]) * pr; y = p0[1] + (p1[1] - p0[1]) * pr
            line(d, p0, (x, y), WHITE, 9, eo(t / 0.35))
    # 地面の点線
    for xx in range(120, 905, 26):
        d.ellipse([S(xx - 2.5), S(GROUND + 2), S(xx + 2.5), S(GROUND + 7)], fill=CREAM + (int(110 * eo(t / 0.35)),))
    # 人：12.33「just get started」から歩き出す
    walk = clamp((t - 1.25) / 2.35)
    px = 160 + 540 * eio(walk) if walk < 1 else 700
    # 明かり（わかる）：人が通ると点く
    lamps = [380, 540, 700]
    LY = GROUND - 122  # 明かりの高さ（人の頭のすぐ上。✕ とは重ならない）
    for i, lx in enumerate(lamps):
        on = eo((px - lx + 30) / 30)  # 人が明かりの下に来たら点ききる
        r = 13
        d.ellipse([S(lx - r), S(LY - r), S(lx + r), S(LY + r)], outline=CREAM + (int(170 * eo(t / 0.35)),), width=S(3))
        if on > 0:
            sub = Image.new("RGBA", lay.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sub)
            sd.ellipse([S(lx - r + 3), S(LY - r + 3), S(lx + r - 3), S(LY + r - 3)], fill=WHITE + (int(255 * on),))
            lay = Image.alpha_composite(lay, glow_layer(sub, on)); d = ImageDraw.Draw(lay)
    if t > 3.0:
        text_c(d, 800, LY - 2, "わかる", 34, WHITE, eo((t - 3.0) / 0.3))
    # 始める：矢印と言葉（人が歩き出すとき）
    a_go = eo((t - 1.2) / 0.3) * (1 - eo((t - 2.4) / 0.4))
    if a_go > 0:
        arrow(d, (px + 40, GROUND - 52), (px + 150, GROUND - 52), WHITE, 7, eo((t - 1.2) / 0.35), a_go)
        text_c(d, px + 95, GROUND + 50, "始める", 36, WHITE, a_go)
    person(d, px, GROUND, CREAM, eo(t / 0.35), step=(px - 160) / 75 if 0 < walk < 1 else 0)
    return lay

# ---- D2：行動 → 情報 → 確かさ ----
def d2(t):
    lay = Image.new("RGBA", (S(CW), S(CH)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    cy = 290; bw, bh = 200, 116
    items = [(190, "行動", 0.0), (510, "情報", 0.55), (830, "確かさ", 2.05)]  # 21.55 Action / 22.15 information / 23.6 more certainty
    for i, (cx, s, t0) in enumerate(items):
        p = eo((t - t0) / 0.3)
        if p <= 0: continue
        sc = 0.85 + 0.15 * p
        w, h = bw * sc, bh * sc
        last = i == 2
        col = WHITE if last else CREAM
        sub = Image.new("RGBA", lay.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sub)
        sd.rounded_rectangle([S(cx - w / 2), S(cy - h / 2), S(cx + w / 2), S(cy + h / 2)], S(28), outline=col + (int(255 * p),), width=S(6 if last else 5))
        text_c(sd, cx, cy - 4, s, 52 if not last else 50, col, p)
        if last: sub = glow_layer(sub, 0.55 * eo((t - t0 - 0.2) / 0.4))
        lay = Image.alpha_composite(lay, sub); d = ImageDraw.Draw(lay)
    arrow(d, (300, cy), (398, cy), CREAM, 6, eo((t - 0.3) / 0.3))     # 行動 → 情報
    arrow(d, (620, cy), (718, cy), CREAM, 6, eo((t - 1.3) / 0.35))    # 22.76 Information creates → 確かさ
    return lay

# ---- D3：学びの曲線（すぐ始めた人／待った人）----
OX, OY, XW, YH = 140, 462, 770, 330
K = 2.6
def fcurve(u): u = max(0.0, u); return (math.exp(K * u) - 1) / (math.exp(K) - 1)
def ptA(u): return (OX + XW * u, OY - YH * fcurve(u))
WAIT = 0.36
def ptB(u): return (OX + XW * u, OY - YH * fcurve(u - WAIT))
def u_of(t):
    if t < 2.3: return 0.55 * eio((t - 0.3) / 2.0)
    if t < 2.85: return 0.55
    if t < 5.4: return 0.55 + 0.30 * eio((t - 2.85) / 2.55)
    return 0.85 + 0.15 * ei((t - 5.4) / 1.6)
def _gap(u):
    uu = min(u, 0.93) - 0.06
    return ptB(uu)[1] - ptA(uu)[1]
GAP_T = next(i / 100 for i in range(800) if _gap(u_of(i / 100)) > 62)  # 差の面が「差」の字より広くなる秒
def d3(t):
    lay = Image.new("RGBA", (S(CW), S(CH)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ax = eo(t / 0.45)
    # 軸（数字は入れない）
    line(d, (OX, OY + 12), (OX + (XW + 20) * ax, OY + 12), CREAM, 4, 0.8)  # 軸は線の始まりより 12px 下（待つあいだの点線が軸に埋もれないように）
    line(d, (OX, OY + 12), (OX, OY - (YH + 30) * ax), CREAM, 4, 0.8)
    text_c(d, OX + XW - 10, OY + 38, "時間", 28, CREAM, 0.8 * eo((t - 0.3) / 0.3))
    text_c(d, OX + 48, OY - YH - 18, "学び", 28, CREAM, 0.8 * eo((t - 0.3) / 0.3))
    # 時間の進み（カーソル）：28.1〜30.1 で 0→0.55、30.65〜33.2 で →0.85、33.2〜35.0 で →1.0（加速）
    u = u_of(t)
    N = 90
    # 差の面（金）：待った人が始めたあと、2本の線のあいだ
    if u > WAIT:
        us = [WAIT + (u - WAIT) * i / N for i in range(N + 1)]
        poly = [ptA(v) for v in us] + [ptB(v) for v in reversed(us)]
        ag = 0.32 * eo((t - 2.9) / 0.6)
        if ag > 0:
            sub = Image.new("RGBA", lay.size, (0, 0, 0, 0)); ImageDraw.Draw(sub).polygon([P(*q) for q in poly], fill=GOLD + (int(255 * ag),))
            lay = Image.alpha_composite(lay, sub); d = ImageDraw.Draw(lay)
    # 待った人：待つあいだは灰の点線（軸の上）、そのあと灰の線
    if u > 0:
        uw = min(u, WAIT)
        n = int(uw * XW / 22)
        for i in range(n + 1):
            xx = OX + 22 * i
            if xx > OX + XW * uw: break
            d.ellipse([S(xx - 3), S(OY - 3), S(xx + 3), S(OY + 3)], fill=GRAY + (230,))
        if u > WAIT:
            pts = [ptB(WAIT + (u - WAIT) * i / N) for i in range(N + 1)]
            d.line([P(*q) for q in pts], fill=GRAY + (255,), width=S(7), joint="curve")
    # すぐ始めた人：クリーム→白の太い線
    if u > 0:
        pts = [ptA(u * i / N) for i in range(N + 1)]
        sub = Image.new("RGBA", lay.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sub)
        sd.line([P(*q) for q in pts], fill=WHITE + (255,), width=S(8), joint="curve")
        hx, hy = pts[-1]; sd.ellipse([S(hx - 9), S(hy - 9), S(hx + 9), S(hy + 9)], fill=WHITE + (255,))
        lay = Image.alpha_composite(lay, glow_layer(sub, 0.35)); d = ImageDraw.Draw(lay)
    # ラベル
    la = eo((t - 1.0) / 0.35)
    if la > 0:
        x, y = ptA(0.47); text_c(d, x - 20, y - 52, "すぐ始めた人", 32, WHITE, la)
    lb = eo((t - 1.5) / 0.35)
    if lb > 0: text_c(d, OX + XW * WAIT * 0.5 + 6, OY - 48, "待った人", 30, GRAY, lb)
    # 差（30.65 if you don't get started のあと）
    uu = min(u, 0.93) - 0.06
    (xa, ya), (xb, yb) = ptA(uu), ptB(uu)
    ld = eo((t - GAP_T) / 0.4)  # 差の面が字より広くなってから出す
    if ld > 0:
        sub = Image.new("RGBA", lay.size, (0, 0, 0, 0)); text_c(ImageDraw.Draw(sub), xa + 2, (ya + yb) / 2, "差", 44 + 10 * clamp((u - 0.7) / 0.3), WHITE, ld)
        lay = Image.alpha_composite(lay, glow_layer(sub, 0.5 * ld)); d = ImageDraw.Draw(lay)
    # 加速（33.7〜「learning curves accelerate」）
    lc = eo((t - 6.0) / 0.35)
    if lc > 0:
        hx, hy = ptA(u)
        arrow(d, (hx - 70, hy + 60), (hx - 26, hy + 8), WHITE, 6, eo((t - 6.0) / 0.3), lc, head=16)
        text_c(d, hx - 118, hy + 66, "加速", 34, WHITE, lc)
    return lay

FUN = {"d1": d1, "d2": d2, "d3": d3}

def frame(t):
    """リールの秒 t の図解。返り値 (重ねる割合 0〜1, 1020×574×3 の uint8) か None"""
    for t0, t1, k in WIN:
        if t0 - FADE <= t <= t1 + FADE:
            a = eio((t - (t0 - FADE)) / (2 * FADE)) * (1 - eio((t - (t1 - FADE)) / (2 * FADE)))
            if a <= 0: return None
            lay = FUN[k](max(0.0, t - t0)).resize((CW, CH), Image.LANCZOS)
            base = Image.fromarray(BG).convert("RGBA")
            return a, np.array(Image.alpha_composite(base, lay).convert("RGB"))
    return None

if __name__ == "__main__":  # 確かめ用：各場面の始め・途中・終わりの静止画を並べる
    import sys
    ts = [11.30, 12.10, 12.60, 13.60, 14.70, 21.70, 22.40, 23.10, 24.50, 28.20, 29.80, 31.50, 33.20, 34.60, 35.15]
    ims = []
    for t in ts:
        r = frame(t); im = Image.fromarray(r[1]).resize((510, 287))
        ImageDraw.Draw(im).text((10, 6), f"{t:.2f}", fill=(255, 80, 80))
        ims.append(im)
    sheet = Image.new("RGB", (510 * 3, 287 * 5))
    for i, im in enumerate(ims): sheet.paste(im, ((i % 3) * 510, (i // 3) * 287))
    sheet.save(sys.argv[1] if len(sys.argv) > 1 else "zukai_sheet.jpg", quality=90)
