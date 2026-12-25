# マーク・ローバー「知らないから、踏み出せる。」案A テンポ版（2026-12-25。「案Aで作る」）
# 元動画：MIT 公式 YouTube（0FGlsuTnt_U）Mark Rober Address to MIT Class of 2023。VP9 1920x1080・29.97fps
#   clip.mkv：ffmpeg -ss 260 -t 225 -i 元.mp4 -vf crop=1440:810:240:110,scale=1020:574（clip = 元−260）
#   作り方はデイモンド・ジョン案C と同じ（plan_rober_segs.py A → setup.py → cut_audio.py → speed.py 1.1）
# 肩書き：本人の言葉（元 117〜122秒「I'm Mark Rober, a former Apple and NASA mechanical engineer who became a YouTuber.」）から
import json
SRC0=260
TITLE="知らないから、踏み出せる。"
HEAD="# ZENSIN 書き出し（マーク・ローバー「知らないから、踏み出せる。」案A テンポ版。元動画 MIT 公式（0FGlsuTnt_U）の卒業式スピーチの 265〜348・469〜481秒。clip.mkv は元 260〜485秒を 1440x810（x 240・y 110）で切り出して 1020x574 に縮めたもの。左右のプロンプターと客席の画は入れない。2026-12-25）"
NAME_JA="マーク・ローバー"
NAME_ROLE="元NASAのエンジニア・YouTuber"
NAME_EN="MARK ROBER"
FIRST_HOLD=2.0
SHOTS=[tuple(x[:2])+((tuple(x[2]) if x[2][0]!="hold" else (x[2][0],x[2][1],tuple(x[2][2]))),) for x in json.load(open("shots.json"))["shots"]]
c=lambda t: t-260
# 字幕の幅（2026-12-25 に測った）：本文の字（120px）は1行8文字、1行目の小さい字（90px）は11文字までしか右の端 1030px に収まらない。
#   言葉は md の案A のまま変えず、改行の位置だけ直した。4行に収まらない5・6・9枚目は、言葉の切れ目で2枚に分けた（a・b）。
#   1枚目は 2026-12-25 の指示「出だしの字幕が少し難しいから言い方を変えて」で「何でも知っている専門家／じゃないことが／【強み】になる／時もある」から変えた（意味は同じ。右の端 749px）
#   10枚目は分けると前半が約1.1秒になるので1枚のまま、「受け入れ」と「前へ」の間の改行を「、」にした（デイモンド案C の「1つ目は、」と同じ扱い）
SUBS=[(c(300.00),"経験がないことが／【強み】になる／時もある"),                            # 1 Sometimes it's an advantage not to be the expert with all the experience.
      (c(265.60),"この先のことをよく／知らないほうが／未来に【前向き】／になれる"),          # 2 Naive optimism means it's easier to be optimistic about your future when you're sort of naive about what lies ahead.
      (c(273.90),"何を知らないのかも／【知らない】時は"),                                    # 3 When you don't know what you don't know.
      (c(276.62),"たとえば、MITに来た／最初の週を／思い出して"),                             # 4 As an example, think back on the first week at MIT.
      (c(280.60),"ここに座るまでに／何回の徹夜と"),                                          # 5a How naive you were about the number of all-nighters
      (c(283.08),"何本のレッドブルが／いるか／【知らなかった】"),                            # 5b and cans of Red Bull that would be required to be sitting where you are right now.
      (c(294.20),"何が必要か、本当に／分かっていたら"),                                      # 6a If you truly understood what would be required,
      (c(296.40),"くじけて【始めて】／さえいなかった／かもしれない"),                        # 6b that discouragement might have prevented you from even starting.
      (c(333.10),"いちばんいいと思う道を／選んで、とにかく／【進む】"),                      # 7 And you pick what you think is the best path and just move forward
      (c(336.52),"富士山の頂上に行く道は／【1本】じゃないと／分かっているから"),             # 8 knowing there's more than one trail that leads to the top of Mount Fuji.
      (c(340.28),"20年後に／何をしていたいか"),                                              # 9a It's okay that you don't know exactly what you want to be doing 20 years from now
      (c(346.08),"何をやりとげたいか／分からなくても／【大丈夫】"),                          # 9b or what you want to have accomplished.
      (c(469.70),"だから、自分を信じて／経験のなさを／受け入れ、前へ／【跳び続けよう】")]     # 10 So have faith in yourself. / Embrace your inexperience and keep taking leaps forward.
