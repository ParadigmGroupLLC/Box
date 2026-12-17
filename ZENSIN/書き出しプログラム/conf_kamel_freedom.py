# ジョージ・ケイメル「お金の自由は、数字じゃない。」（2026-12-17）
SRC0=2900
TITLE="お金の自由は、数字じゃない。"
HEAD="# ZENSIN 書き出し（ジョージ・ケイメル「お金の自由は、数字じゃない。」。元動画 The School of Greatness「What RICH People Know About Wealth That Nobody Taught You ／ George Kamel」（Oxe8sxjAtTk）の 48:50〜49:15 のあたり。clip.mp4 は、元動画の 2900〜3040秒を 3840x2160 から 1920x1080 に縮小したもの。使う区間は話者だけの画（正面と寄りの2台）。正面の画は、左の窓の文字（GREATNESS）と右下のマグカップが入らないよう、左380px・下225pxを外して 1520x855 で切り出す。寄りの画は、左端のぼけた窓の文字を外して 1780x1001。焼き込みの文字なし。2026-12-17）"
FIRST_HOLD=2.0
NAME_JA="ジョージ・ケイメル"
NAME_ROLE="お金の専門家"
NAME_EN="GEORGE KAMEL"
# 画（clip の秒、シーン検出と一覧の画で確かめた）：0.50〜5.38 聞き手、5.38〜24.82 話者（正面）、24.82〜27.94 聞き手、27.94〜30.41 話者（正面）、30.41〜45.80 話者（寄り）、
#   45.80〜74.66 話者（正面）、74.66〜77.66 聞き手、77.66〜80.54 話者、80.54〜82.58 聞き手、82.58〜98.52 話者（正面）、98.52〜106.98 話者（寄り）、106.98〜114.87 話者（正面）、
#   114.87〜119.45 聞き手、119.45〜121.71 話者、121.71〜127.29 聞き手、127.3〜 人名（Dr Arthur Brooks）の焼き込みの図。聞き手と図の所は使わない
# 30.21〜30.41（「I」の出だし）は正面の画が 0.2秒だけ残るので、寄りの画の 30.45秒の1コマを止めて使う。106.97〜107.00 も同じく、正面の 107.02秒の1コマ
SHOTS=[(0.0,30.42,("hold",30.45,(1780,1001,140,0))),(30.42,45.80,(1780,1001,140,0)),(45.80,106.90,(1520,855,380,0)),(106.90,107.00,("hold",107.02,(1520,855,380,0))),(107.00,200.0,(1520,855,380,0))]
# SUBS の秒は clip.mp4 の秒（語の立ち上がり。voice_env.py・refine_sub_starts.py で声の始まりに合わせた）。or do I have options? は1.4秒しかないので、次の So it's option, it's margin, it's the freedom とまとめて1枚にした。冒頭（43.12〜）を先に置き、そのあと 30.21〜 の流れに戻る
SUBS=[(43.12,"お金の自由を、／ただの数字だと／思ったら【的外れ】"),
      (46.91,"数字より大きなもの。／私にとっては、／【安心】のこと"),
      (32.75,"大金があっても／心の安らぎがない／人は【多い】"),
      (38.81,"人間関係はうまくいかず／家族にも／【嫌われる】"),
      (48.80,"だから、お金の自由とは／生活のために／【働くしかない】"),
      (53.98,"それとも、選べるのか。／選べること、／ゆとり、【自由】"),
      (58.68,"住みたい所に住み、／やりたいことを／【やれる】こと"),
      (63.26,"支払いや給料に／【しばられず】に"),
      (90.84,"だから、稼ぎより／少なく暮らす／ことが【大切】"),
      (106.98,"私にとってお金の自由は／人生のすみずみに／【安心】を生むこと"),
      (111.60,"人生のすべてで、／もっと【健やか】で／いられるように")]
# ---- この回の作り方のメモ（ここから下は setup.py では使わない） ----
# 元動画：Google ドライブ 1xAf0tgcMdEEoiYTIhPUXJgcZO8ucUXmk（1,575,995,240 バイト、3840x2160・AV1・23.976fps・5398.78秒。AAC 44.1kHz ステレオ）
# 書き出しの土台：前の回（zahrai_action）の render.py・cut_audio.py・mix_bgm.py・finish.sh・setup.py・plan_segs.py を写した。mix_bgm.py は mix_bgm_zahrai_action.py と同じ
#   変えた所：render.py に「1コマを止める」画（SHOTS の ("hold", 秒, 切り出し)）を足した（render_kamel_freedom.py）。SPK=(1520,855,380,0)・CLOSE=(1780,1001,140,0)
#   eq=gamma=1.08:saturation=1.08 は前の回と同じ
# clip.mp4：ffmpeg -ss 2900 -t 140 -i source.mp4 -vf scale=1920:1080:flags=lanczos -c:v libx264 -crf 12（音はそのまま）
# 区間の切り出し（plan_segs.py の PARTS、clip の秒）。間は 0.6秒より長い所だけを詰める（PRE 0.10・POST 0.14・しきい値 -42dB）
PARTS=[(43.12,48.14),    # 冒頭：When you think financial freedom is just a number, you have missed the mark completely. It is so much more than that. I think it comes down to peace for me
       (30.15,42.40),    # because you see a lot of people with billions of dollars who have no peace in their lives. They don't have good relationships. Their family doesn't like them.
       (48.20,67.75),    # And so financial freedom is, do I have to do what I'm doing to get by? or do I have options? ... without being beholden to payments or a paycheck.
       (90.50,93.30),    # And that's why living on less than you make is so important.
       (106.97,114.80)]  # So to me, financial freedom is creating that level of peace in every corner of your life so that you can be healthier in every corner of your life.
# 外したところ：23.3〜27.1 聞き手の問い（What does true financial freedom look like to you?。聞き手の画）、67.8〜90.4 資産が収入の代わりになる話（不労所得・不動産・インデックスの 10%。投資の勧めに聞こえ、数字もあるため）、
#   74.66〜82.58 聞き手の画、93.3〜106.9 数字の例（a million dollars・100,000・1〜2年分の現金・株の売りどき）、114.87〜 聞き手の画、127.3〜 人名の焼き込みの図
# 詰めたあとの区間（plan.json の segs、clip の秒。元動画の秒は +2900）：
#   [43.12,48.14] [30.21,38.09] [38.77,42.40] [48.20,67.75] [90.50,93.30] [106.97,114.80]  合計 46.56秒（リールの頭 0・4.99・12.84・16.44・35.96・38.73）
# 字幕の出だしは voice_env.py・refine_sub_starts.py で声の始まりに合わせた。いちばん短い字幕は 2.41秒（1.5秒未満なし）
# 音：DUCK="33.9,35.6,-5" CH=65.75 python3 -I mix_bgm.py -9.3 65.55 3.79 0 0.3 0
#   BGM「Be My Calm」（モチベBGM、Drive 14lkFXhxHeZdmQyS2x_o8Kg01SFlIEoKN）の 65.55秒から、リールの 3.79秒（2枚目の字幕）で 0.3秒かけて入れる。曲のドロップ（65.75秒）がリールの約3.99秒に来る
#   冒頭の1枚（3.79秒まで）は声と出だしの音だけ。声と BGM の差は 8.7dB。33.9〜35.6 を -5dB 下げたのは「or a paycheck」が base で「for a paycheck」と聞こえたため
#   （65.75 から始めた版では -12dB まで下げても直らず、曲の頭を 0.2秒前にずらして DUCK -5 で直った）。結果 -13.5 LUFS・ピーク -2.3 dBTP
# 仕上げ：送付用 CRF=22 bash finish.sh …（7,909,001 バイト）。予約用は CRF23（7,192,895 バイト。CRF28 だと 4,769,425 バイトで、8MB の目安より小さすぎるため 23 にした）。本番版は render.py の書き出し（CRF14）
