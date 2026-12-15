# シャデー・ザライ「先に変えるのは、考えより行動。」（2026-12-15）
SRC0=1040
TITLE="先に変えるのは、考えより行動。"
HEAD="# ZENSIN 書き出し（シャデー・ザライ「先に変えるのは、考えより行動。」。元動画 The School of Greatness「Psychologist Explains How to Build Unshakeable Confidence ／ Dr. Shadé Zahrai」（ZfN-FFHS0w4）の 17:50〜20:22 のあたり。clip.mp4 は、元動画の 1040〜1230秒を 3840x2160 から 1920x1080 に縮小したもの。使う区間は話者だけの画（正面のカメラ1台）。左端の壁の文字（…EATNESS）とテーブルのマグカップの文字が入らないよう、左220px・下124pxを外して 1700x956 で切り出す。焼き込みの文字なし。2026-12-15）"
FIRST_HOLD=2.0
NAME_JA="シャデー・ザライ"
NAME_ROLE="研究者"
NAME_EN="DR. SHADÉ ZAHRAI"
# 聞き手（ルイス・ハウズ）だけの画：clip の 19.56〜21.94、58.85〜61.06、104.81〜106.98、170.71〜173.13、183.10〜186.81秒（シーン検出）。
# 40.58〜44.59 は人名（Daryl Bem）の焼き込みの図。147.36〜165.92 は寄りのカメラ。どれも使う区間にはかからない
SHOTS=[(0.0,200.0,(1700,956,220,0))]
# SUBS の秒は clip.mp4 の秒（語の立ち上がり）。冒頭（95.20〜）を先に置き、そのあと 30.38〜 の流れに戻る
SUBS=[(95.20,"行動を変える前に／考えを変える／【必要はない】"),
      (30.40,"考えは／【変えられる】"),
      (32.74,"自分のすることを／脳が【見て】／変わっていく"),
      (49.69,"そして、自分への／見方が／【更新】される"),
      (51.40,"「そうか、私は／こういう人なんだ」"),
      (78.31,"たとえば、会議で／自分には【価値】が／ないと思う"),
      (83.24,"そこにいる資格が／ないと感じる"),
      (85.82,"ほかの人はみんな／立場が上で、／経験も多い"),
      (88.10,"「私なんかが／何を言えるの？」"),
      (89.92,"何も言わず、ためらい／考えすぎて、／【黙りこむ】"),
      (98.43,"次の会議では、／【ひとつだけ】／言うと決める"),
      (109.84,"不安なときでも／【やってみる】"),
      (112.02,"自信がなくても、／いつもと【違う】／動きをする"),
      (118.91,"それが、脳の中を／【書きかえる】"),
      (121.60,"「緊張したし、／自信もなかった」"),
      (123.92,"「でも、言えた。／私は、それが／できる人なんだ」"),
      (128.10,"行動が変わり、／やがて／【考え】も変わる"),
      (176.06,"あなたは今、／【誰】になる／練習をしている？"),
      (177.82,"意識してもしなくても／人は、誰かになる／【練習】をしている")]

# ---- この回の作り方のメモ（ここから下は setup.py では使わない） ----
# 元動画：Google ドライブ 1LaW9OPcupQDbol3WRzU9V8DcpZS9U0jr（3,307,130,744 バイト、3840x2160・AV1・23.976fps・4750.38秒）
# 書き出しの土台：前の回（housel_expect。その土台は grover_mood）の render.py・cut_audio.py・mix_bgm.py・finish.sh・setup.py をそのまま写した。
#   変えた所：eq=gamma=1.08:saturation=1.08（前の回と同じ値）、SPK の切り出しを (1700,956,220,0) にした（左端の壁の文字と下のマグカップの文字を外すため。16:9 のまま）
# clip.mp4：ffmpeg -ss 1040 -t 190 -i source.mp4 -vf scale=1920:1080:flags=lanczos -c:v libx264 -crf 12（音はそのまま）
# 区間の切り出し（plan_segs.py の PARTS、clip の秒）。間は 0.6秒より長い所だけを詰める（PRE 0.10・POST 0.14・しきい値 -42dB）
PARTS=[(94.85,98.10),    # 冒頭：You don't have to change the belief first before you change the behavior.
       (30.38,36.52),    # （前の「there's another way that this happens where」は外す）we can change our beliefs based on what our brain witnesses us doing.
       (49.40,53.92),    # And then it starts to upgrade this view of, oh, that's the kind of person that I am.
       (78.25,93.76),    # （前の「what's an example of that?」は外す）Let's say that you're the kind of person who doubts ... You self-censor.
       (98.10,103.10),   # The next time you have that meeting, go in there committed to saying one thing.（「Ask a question.」は字幕が1.5秒に届かないので外す。104.81 から聞き手の画）
       (109.83,115.17),  # （前の「Anything. What that does,」は外す。does は 109.61〜109.82 で、109.56〜109.60 の短い無音は d の音の前の切れ目。短く切って文字起こしし直して決めた）when you can do something when you're feeling uncomfortable, even when you don't feel worthy, you act differently to it.
       (118.30,121.02),  # （「It's called opposite action. Act differently to it,」は外す）which then updates what's going on in your brain.
       (121.55,131.82),  # （「Wow.」は外す）I felt nervous. ... which over time can change the belief.
       (175.70,182.17)]  # who are you practicing becoming right now? Because whether you're trying to be someone or not, you're practicing becoming someone.
# 外したところ：37.02〜41.36 It's called self-perception theory ... Daryl Bem（人名の焼き込みの図）、41.90〜48.84 The idea is when you take an action ...（前半が図の画の上）、
#   54〜75 説明の続き（本の宣伝を含む）、104.86〜108.24 Say, that's a great idea, Lewis ...（聞き手の画）、132〜169 人間関係のたとえ、
#   170.48〜174.08 You can act your way. You practice your way into becoming someone new.（聞き手の画）、182.2〜 聞き手の相づちと、そのあと（188.5〜 広告）
# 詰めたあとの区間（plan.json の segs、clip の秒。元動画の秒は +1040）：
#   [95.20,98.10] [30.38,36.52] [49.69,53.92] [78.31,93.76] [98.43,103.06] [109.83,115.17] [118.91,121.02] [121.56,131.82] [176.06,182.17]  合計 56.9秒
# 字幕の出だしは voice_env.py・refine_sub_starts.py で声の始まりに合わせ、そのあと書き出した音の文字起こしと声の大きさで5か所を手で直した
#   （リールの秒：7枚目 18.82、11枚目 28.68、13枚目 35.41、15枚目 40.68、19枚目 53.49）
# 音：CH=56 python3 -I mix_bgm.py -11.3 13.3 0 0 0.5 0（BGM Motivational、曲の13.3秒から。声との差 8.6dB になるよう、前の回の -10.4 から 0.9dB 下げた）
#   mix_bgm.py の最後のリミッターは limit=0.84 → 0.76 にした（0.84 のままだと、AAC にしたあとのピークが -0.8 dBTP で、-1 dBTP を超えたため）。結果 -13.8 LUFS・ピーク -1.9 dBTP
# 仕上げ：CRF=22 bash finish.sh …（送付用。CRF18 だと 21,582,791 バイトで 15MB を超えたため 22 にした）。本番版は render.py の書き出し（CRF14）
