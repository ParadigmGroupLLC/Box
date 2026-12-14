# モーガン・ハウセル「稼ぎより先に、欲を増やすな。」（2026-12-14）
SRC0=1260
TITLE="稼ぎより先に、欲を増やすな。"
HEAD="# ZENSIN 書き出し（モーガン・ハウセル「稼ぎより先に、欲を増やすな。」。元動画 The Diary of a CEO「The Savings Expert: \"Do Not Buy A House!\" Do THIS Instead! - Morgan Housel」（2023-11-06）の 21:12〜22:17 のあたり。clip.mp4 は、元動画の 1260〜1345秒を 3840x2160 から 1920x1080 に縮小したもの。使う区間は話者だけの画（2台のカメラ）。76.60 からの2人が映る引きの画は話者の画で埋める。焼き込みの文字・番組ロゴなし。2026-12-14）"
FIRST_HOLD=2.0
NAME_JA="モーガン・ハウセル"
NAME_ROLE="作家"
NAME_EN="MORGAN HOUSEL"
# clip の 14.92〜24.00 は横からのカメラ、それ以外は正面のカメラ（どちらも話者だけ）。76.60〜84.68 は2人が映る引きの画（聞き手が映る）
SHOTS=[(0.0,76.55,(1920,1080,0,0)),(76.55,84.68,("fill",70.0)),(84.68,200.0,(1920,1080,0,0))]
# SUBS の秒は clip.mp4 の秒（語の立ち上がり）。冒頭（25.92〜）を先に置き、そのあと 10.93〜 の流れに戻る
SUBS=[(25.95,"期待が／収入より／【早く】増えると"),
      (29.60,"いつまでも、お金に／【満足】できない"),
      (11.50,"何でも持っている人に／たくさん出会う"),
      (13.54,"お金も、家族も／健康も、美しさも"),
      (16.64,"何もかもあるのに／【幸せ】じゃない"),
      (19.18,"持ったぶんだけ、／【期待】も上がる。／それ以上のことも"),
      (31.16,"いくら稼いでも。／年に10億ドル／稼いだとしても"),
      (34.17,"11億ドル欲しかったら／お金が【足りない】／貧しいと感じる"),
      (38.72,"その逆もある。／年に5万ドルでも"),
      (42.89,"4万ドルで十分な人は／【大満足】。／最高の気分だ"),
      (59.34,"収入を増やすことも／できなくはない"),
      (61.76,"もちろん、野心を持って／賢く、自分で／事業を起こせる"),
      (64.37,"でも、もっと／思いどおりに／できることがある"),
      (66.00,"頭の中で、こう決める。／欲しがるのを／【減らそう】と"),
      (73.16,"まったく簡単じゃない。／でも、完全に／【自分しだい】だ")]

# ---- この回の作り方のメモ（ここから下は tony_setup.py では使わない） ----
# 元動画：Google ドライブ 17DuId6O6jYAxpX7FVpQBoA3zsMEwP3iW（3,292,737,053 バイト、3840x2160・AV1・25fps・7046.07秒）
# 書き出しの土台：前の回（grover_mood）の render.py・cut_audio.py・mix_bgm.py・finish.sh をそのまま写した。
#   変えた所は eq=gamma=1.08:saturation=1.08（指示書「最新の仕様」の値。前の回は 1.04 / 1.05）だけ
# 区間の切り出し（plan_segs.py の PARTS、clip の秒）。間は 0.6秒より長い所だけを詰める（PRE 0.10・POST 0.14・しきい値 -42dB）
PARTS=[(25.92,31.02),   # 冒頭：if your expectations rise faster than your income, you're never gonna be happy with your money.（前の「So」25.72〜25.90 は外す）
       (10.93,24.98),   # And you go through life seeing so many people who have everything, ... they might rise above it.
       (31.10,45.74),   # No matter how much money you make, you can make a billion dollars a year. ... They feel great.
       (59.31,69.60),   # It's not that you can't control raising your income. ... I'm going to try to want less.
       (73.14,76.58)]   # It's not easy at all, but you have total control over doing it.（76.60 から2人が映る引きの画）
# 外したところ：46.30〜58.74 managing your own expectations ... raising your investing returns（投資の話に聞こえるため）、
#   70.12〜72.78 That's just a mental exercise that's not to say it's easy.（次の文と同じ中身）、76.82〜 聞き手の質問
# 詰めたあとの区間（plan.json の segs、clip の秒。元動画の秒は +1260）：
#   [25.92,28.91] [29.63,31.02] [10.93,24.98] [31.10,42.49] [42.89,45.74] [59.31,69.60] [73.14,76.58]  合計 46.22秒
# 字幕の出だしは voice_env.py・refine_sub_starts.py で声の始まりに合わせた（3枚目は「go」から。2枚目を1.5秒以上出すため）
# 音：CH=56 python3 -I mix_bgm.py -10.4 13.3 0 0 0.5 0（BGM Motivational、曲の13.3秒から。前の回と同じ）
# 仕上げ：finish.sh（CRF18 の送付用）。本番版は render.py の書き出し（CRF14）
