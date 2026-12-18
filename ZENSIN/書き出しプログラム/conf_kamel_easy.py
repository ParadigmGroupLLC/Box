# ジョージ・ケイメル「お金持ちは見える。豊かさは見えない。」やさしい字幕の版（2026-12-18）。conf_kamel_visible.py（2026-12-17）から、字幕の言葉だけを差し替えた
# 理由：オーナー「日本語訳が難しい」。区間・秒・長さ・BGM・DUCK・画の切り出し・タイトル・肩書き・字幕の出る秒は conf_kamel_visible.py と同じ
# はみ出し（右端 1030px を超える行）を直した所：1・3・5（改行の位置。3と5は読点を足した）、7（改行の位置と強調を【しかない】に）、8（3行目を「ゆとりがあること」に）、10（最後の「こと」を外した）
SRC0=2900
TITLE="お金持ちは見える。豊かさは見えない。"
HEAD="# ZENSIN 書き出し（ジョージ・ケイメル「お金持ちは見える。豊かさは見えない。」。元動画 The School of Greatness「What RICH People Know About Wealth That Nobody Taught You ／ George Kamel」（Oxe8sxjAtTk）の 1:05:02〜1:05:08（冒頭）と 48:50〜50:15 のあたり。clip.mkv は、元動画の 2900〜3040秒（clip 0〜140秒）と 3896〜3912秒（clip 140〜156秒）を 3840x2160 から 1920x1080 に縮小してつないだもの。使う区間は話者だけの画（正面と寄りの2台）。正面の画は、左の窓の文字（GREATNESS）と右下のマグカップが入らないよう、左380px・下225pxを外して 1520x855 で切り出す。寄りの画は、左端のぼけた窓の文字を外して 1780x1001。焼き込みの文字なし。2026-12-17）"
FIRST_HOLD=2.0
NAME_JA="ジョージ・ケイメル"
NAME_ROLE="お金の専門家"
NAME_EN="GEORGE KAMEL"
# 画（clip の秒、シーン検出と一覧の画で確かめた）：0.50〜5.38 聞き手、5.38〜24.82 話者（正面）、24.82〜27.94 聞き手、27.94〜30.41 話者（正面）、30.41〜45.80 話者（寄り）、
#   45.80〜74.66 話者（正面）、74.66〜77.66 聞き手、77.66〜80.54 話者、80.54〜82.58 聞き手、82.58〜98.52 話者（正面）、98.52〜106.98 話者（寄り）、106.98〜114.87 話者（正面）、
#   114.87〜119.45 聞き手、119.45〜121.71 話者、121.71〜127.29 聞き手、127.3〜 人名（Dr Arthur Brooks）の焼き込みの図。聞き手と図の所は使わない
# 140〜156（元動画 3896〜3912）：冒頭の2枚。145.964（元 3901.96）で司会→本人（正面）、151.595（元 3907.59）で本人→司会に切りかわる。使うのは 146.00〜151.53 の本人（正面）だけ
# 42.45〜42.70 は、2枚目と3枚目のあいだに足した 0.25秒の間（音は本人の寄りの画の無音）。画は 43.13秒（寄り）の1コマを止めて使う
# 30.21〜30.41（「I」の出だし）は正面の画が 0.2秒だけ残るので、寄りの画の 30.45秒の1コマを止めて使う。106.97〜107.00 も同じく、正面の 107.02秒の1コマ
SHOTS=[(0.0,30.42,("hold",30.45,(1780,1001,140,0))),(30.42,42.42,(1780,1001,140,0)),(42.42,42.80,("hold",43.13,(1780,1001,140,0))),(42.80,45.80,(1780,1001,140,0)),(45.80,106.90,(1520,855,380,0)),(106.90,107.00,("hold",107.02,(1520,855,380,0))),(107.00,140.0,(1520,855,380,0)),(140.0,160.0,(1520,855,380,0))]
# SUBS の秒は conf_kamel_visible.py と同じ。clip.mp4 の秒（語の立ち上がり。voice_env.py・refine_sub_starts.py で声の始まりに合わせた）。or do I have options? は1.4秒しかないので、次の So it's option, it's margin, it's the freedom とまとめて1枚にした。冒頭（43.12〜）を先に置き、そのあと 30.21〜 の流れに戻る
SUBS=[(146.00,"お金持ちは見える。でも／本当の豊かさは／【見えない】"),
      (149.06,"だから多くの人は／【モノ】を見て／お金持ちだと思う"),
      (43.12,"お金の自由を、ただの／数字と思うなら／【大まちがい】"),
      (46.91,"本当はもっと大きい。／私にとっては／【安心】のこと"),
      (32.75,"大金があっても、心が／休まらない人は／【たくさん】いる"),
      (38.81,"まわりとうまくいかず／家族にも／【好かれない】"),
      (48.80,"お金の自由とは何か。／食べるために働く／【しかない】のか"),
      (53.98,"それとも、仕事を／【選べる】のか。／ゆとりがあること"),
      (58.68,"住みたい所に住み／やりたいことが／【できる】こと"),
      (63.26,"支払いや給料に／【しばられない】"),
      (90.84,"だから、稼ぐより／少なく使うことが／【大切】"),
      (106.98,"私にとってお金の自由は／毎日の暮らしに／【安心】があること"),
      (111.60,"そうすれば毎日を／もっと【元気】に／過ごせるから")]
# ---- この回の作り方のメモ（ここから下は setup.py では使わない） ----
# 元動画：Google ドライブ 1xAf0tgcMdEEoiYTIhPUXJgcZO8ucUXmk（1,575,995,240 バイト、3840x2160・AV1・23.976fps・5398.78秒。AAC 44.1kHz ステレオ）
# 書き出しの土台：前の回（zahrai_action）の render.py・cut_audio.py・mix_bgm.py・finish.sh・setup.py・plan_segs.py を写した。mix_bgm.py は mix_bgm_zahrai_action.py と同じ
#   変えた所：render.py に「1コマを止める」画（SHOTS の ("hold", 秒, 切り出し)）を足した（render_kamel_freedom.py）。SPK=(1520,855,380,0)・CLOSE=(1780,1001,140,0)
#   eq=gamma=1.08:saturation=1.08 は前の回と同じ
# （前の版）clip.mp4：ffmpeg -ss 2900 -t 140 -i source.mp4 -vf scale=1920:1080:flags=lanczos -c:v libx264 -crf 12（音はそのまま）
# 区間の切り出し（plan_segs.py の PARTS、clip の秒）。間は 0.6秒より長い所だけを詰める（PRE 0.10・POST 0.14・しきい値 -42dB）
PARTS=[(146.00,148.50),  # 新しい冒頭（案1）1枚目：Rich is visible. Wealth is invisible.（元動画 3902.00〜3904.50。前は「guess what?」（〜3901.62）と司会→本人の切りかえ（3901.96））
       (149.01,151.53),  # 2枚目：And so stuff equals rich to a lot of people.（元動画 3905.01〜3907.53。あいだの 148.6〜148.95（元 3904.6〜3904.95）の「Mm.」という小さな声は外す。後は本人→司会の切りかえ（3907.59）と「It showcases」（3907.72〜））
       (42.45,42.70),    # 間：2枚目の「people.」と3枚目の「When」がすき間なくつながり、BGM の上で「When」が聞こえにくい（large・base とも「You think」になった）ため、0.25秒の間を足す。音は 42.40〜42.95 の無音（Their family doesn't like them. と And so のあいだ）。画は 43.13秒の1コマを止める
       (43.12,48.14),    # 3枚目（前の版の冒頭）：When you think financial freedom is just a number, you have missed the mark completely. It is so much more than that. I think it comes down to peace for me
       (30.15,42.40),    # because you see a lot of people with billions of dollars who have no peace in their lives. They don't have good relationships. Their family doesn't like them.
       (48.20,67.75),    # And so financial freedom is, do I have to do what I'm doing to get by? or do I have options? ... without being beholden to payments or a paycheck.
       (90.50,93.30),    # And that's why living on less than you make is so important.
       (106.97,114.80)]  # So to me, financial freedom is creating that level of peace in every corner of your life so that you can be healthier in every corner of your life.
# 外したところ：23.3〜27.1 聞き手の問い（What does true financial freedom look like to you?。聞き手の画）、67.8〜90.4 資産が収入の代わりになる話（不労所得・不動産・インデックスの 10%。投資の勧めに聞こえ、数字もあるため）、
#   74.66〜82.58 聞き手の画、93.3〜106.9 数字の例（a million dollars・100,000・1〜2年分の現金・株の売りどき）、114.87〜 聞き手の画、127.3〜 人名の焼き込みの図
# （前の版）詰めたあとの区間（plan.json の segs、clip の秒。元動画の秒は +2900）：
#   [43.12,48.14] [30.21,38.09] [38.77,42.40] [48.20,67.75] [90.50,93.30] [106.97,114.80]  合計 46.56秒（リールの頭 0・4.99・12.84・16.44・35.96・38.73）
# 字幕の出だしは voice_env.py・refine_sub_starts.py で声の始まりに合わせた。いちばん短い字幕は 2.41秒（1.5秒未満なし）
# （前の版）音：DUCK="33.9,35.6,-5" CH=65.75 python3 -I mix_bgm.py -9.3 65.55 3.79 0 0.3 0
#   BGM「Be My Calm」（モチベBGM、Drive 14lkFXhxHeZdmQyS2x_o8Kg01SFlIEoKN）の 65.55秒から、リールの 3.79秒（2枚目の字幕）で 0.3秒かけて入れる。曲のドロップ（65.75秒）がリールの約3.99秒に来る
#   冒頭の1枚（3.79秒まで）は声と出だしの音だけ。声と BGM の差は 8.7dB。33.9〜35.6 を -5dB 下げたのは「or a paycheck」が base で「for a paycheck」と聞こえたため
#   （65.75 から始めた版では -12dB まで下げても直らず、曲の頭を 0.2秒前にずらして DUCK -5 で直った）。結果 -13.5 LUFS・ピーク -2.3 dBTP
# （前の版）仕上げ：送付用 CRF=22 bash finish.sh …（7,909,001 バイト）。予約用は CRF23（7,192,895 バイト。CRF28 だと 4,769,425 バイトで、8MB の目安より小さすぎるため 23 にした）。本番版は render.py の書き出し（CRF14）
# ---- 案1の作り直しで足したメモ（2026-12-17） ----
# clip.mkv：元動画を ffmpeg の -ss で範囲読みし（ドライブの直リンク、Range 対応）、2900〜3040秒（A）と 3896〜3912秒（B）をそれぞれ scale=1920:1080:flags=lanczos・libx264 -crf 12・音は pcm_s16le で書き出し、
#   concat demuxer（-c copy）でつないだ。B の 0秒は clip の 140.000秒（音の相互相関で確かめた）。clip の秒 → 元動画の秒は、140秒未満は +2900、140秒以上は +3756
# plan_segs.py：無音だけの区間（42.45〜42.70 の間）は、そのまま残すように1行足した（if len(on)==0: P2.append((A,B)); continue）
# render：render_kamel_freedom.py と同じ中身（setup.py が TITLE・SHOTS・1行目を書きかえる）。SRC=clip.mkv をつけて動かす
# 詰めたあとの区間（plan.json の segs、clip の秒）：[146.00,148.50] [149.01,151.53] [42.45,42.70] [43.12,48.14] [30.21,38.09] [38.77,42.40] [48.20,67.75] [90.50,93.30] [106.97,114.80]  合計 51.74秒（動画 51.73秒）
# 音：DUCK="39.08,40.78,-12" CH=65.75 python3 -I mix_bgm.py -9.3 65.63 2.40 0 0.12 0
#   BGM「Be My Calm」の 65.63秒から、リールの 2.40秒（1枚目の声の終わりのあと）で 0.12秒かけて入れる。ドロップの入り（曲の 65.75秒）がリールの 2.52秒（2枚目の字幕の出だし）に来る
#   39.08〜40.78 を -12dB 下げたのは、base の型で「or a paycheck」が「for a paycheck」と聞こえたため（-5・-8・-9・-10 では直らなかった）。結果 -13.5 LUFS・ピーク -2.3 dBTP。声と BGM の差 8.7dB
# 仕上げ：本番版は render の書き出し（CRF14）、送付用 CRF22、予約用 CRF23（ffmpeg -c:v libx264 -preset medium -pix_fmt yuv420p -c:a copy -movflags +faststart）
