# ヒュー・ジャックマン「いちばんの転機は、失敗の顔をしてやってくる。」案A テンポ版（2026-12-28。「案Aで作る」）
# 元動画：Ball State University 公式 YouTube（DsBnQdnEliA）「Ball State Spring 2026 Commencement - Main Ceremony」。AV1 1280x720・59.94fps
#   clip.mkv：元 2940〜3220秒。crop=768:432:256:60,scale=1020:574（引きの画。左下の大学の帯を外す。clip = 元−2940）
#   作り方はジョン・マクニール案A と同じ（plan_jackman_segs.py A → setup.py → cut_audio.py → speed.py 1.1）
# 肩書き：学長の紹介「an actor, producer, and philanthropist」（元 32分27秒ごろ）から
import json
SRC0=2940
TITLE="いちばんの転機は、失敗の顔をしてやってくる。"
HEAD="# ZENSIN 書き出し（ヒュー・ジャックマン「いちばんの転機は、失敗の顔をしてやってくる。」案A テンポ版。元動画 Ball State University 公式（DsBnQdnEliA）の卒業式スピーチの 2954〜3019・3204〜3212秒。clip.mkv は元 2940〜3220秒を 768x432（x 256・y 60）で切り出して 1020x574 に広げたもの。左下の大学の帯は入れない。2026-12-28）"
NAME_JA="ヒュー・ジャックマン"
NAME_ROLE="俳優"
NAME_EN="HUGH JACKMAN"
FIRST_HOLD=2.2  # setup.py は1倍の秒で 2.2秒にする。1.1倍に速めると 2.0秒（1枚目を約2秒見せる決まり）
SHOTS=[tuple(x[:2])+((tuple(x[2]) if x[2][0]!="hold" else (x[2][0],x[2][1],tuple(x[2][2]))),) for x in json.load(open("shots.json"))["shots"]]
c=lambda t: t-2940
# 字幕の幅：本文の字（120px）は1行8文字、1行目の小さい字（90px）は11文字、強調（156px）は6文字までしか右の端 1030px に収まらない。
#   言葉は md の案A のまま変えず、改行の位置だけ直した（【】の位置も変えていない）。
#   1枚目と11枚目は4行に収まらないので、言葉の切れ目で2枚に分けた（a・b）。1b は「and even more often」の頭（元 2957.79〜2958.31 の間のあと）、11b は2つ目の「that」の頭（元 3014.92〜3015.06 の間のあと）
SUBS=[(c(2954.47),"人生の合図は、たいてい／静かで、／さりげなく"),        # 1a In fact, usually, they're quiet, subtle,
      (c(2958.28),"【失敗】の顔をして／やってくる"),                    # 1b and even more often disguised as failure.
      (c(2968.80),"ある映画の／話が来た"),                                                       # 2 I was offered a movie.
      (c(2977.81),"でも台本を読んで／自分には／【合わない】と／感じた"),                         # 3 But when I read the script, I just felt I wasn't right for it.
      (c(2982.55),"条件だけ見れば／大きなチャンス"),                                           # 4 But it was this big opportunity on paper.
      (c(2987.13),"キャリアの／【大きな一歩】／だった"),                                         # 5 It was a huge step for my career.
      (c(2989.30),"だから気持ちに逆らって／【出演した】"),                                     # 6 So I went against that feeling, and I made the movie.
      (c(2993.28),"初日の上映で／手に【汗】がにじんだ"),                                       # 7 And I remember sitting at that premiere, and my palms started to sweat.
      (c(2999.02),"笑う場面じゃない所で／お客さんが／【笑った】"),                               # 8 People were laughing right at the point where they were not meant to be laughing.
      (c(3002.63),"映画は【当たらず】／続編の話も消えた"),                                     # 9 The movie was not a hit. The promised franchise never materialized.
      (c(3007.17),"内なる声を聞く大切さを／【痛い思い】で／学んだ"),                             # 10 But I learned a painful lesson in listening to that voice inside.
      (c(3012.82),"でも今なら分かる"),                                  # 11a And actually, I can see now that
      (c(3015.05),"それが【別の何か】の／場所を／あけてくれた"),          # 11b that ended up creating space for something else.
      (c(3204.47),"人生は／【思いどおり】に／いかなかった"),                                     # 12 My life has not gone the way I thought it would.
      (c(3207.02),"いちばんいいことの／多くは／まちがいや【失敗】／から来た")]                   # 13 A lot of the best things that have ever happened to me have been mistakes or failures
