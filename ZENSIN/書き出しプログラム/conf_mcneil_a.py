# ジョン・マクニール「完璧を待つな。まず始めろ。」案A テンポ版（2026-12-26。「①で」）
# 元動画：The Knowledge Project Podcast 公式 YouTube（pRXMqm5bMFk）「Elon Operates at Impossible Speed - Ex-Tesla President」。AV1 3840x2160・24fps
#   clip.mkv：元 1650〜1760秒。1650〜1738.42 は crop=2340:1316:980:110、1738.42〜 は crop=1440:810:2400:175（引きの画）、どちらも scale=1020:574（clip = 元−1650）
#   作り方はマーク・ローバー案A と同じ（plan_mcneil_segs.py A → setup.py → cut_audio.py → speed.py 1.1）
# 肩書き：番組公式の題「Ex-Tesla President」と、公式の説明文「Jon McNeill is the former President of Tesla and the co-founder and CEO of DVx Ventures.」（YouTube の検索結果の説明文で確かめた。2026-12-26）から
import json
SRC0=1650
TITLE="完璧を待つな。まず始めろ。"
HEAD="# ZENSIN 書き出し（ジョン・マクニール「完璧を待つな。まず始めろ。」案A テンポ版。元動画 The Knowledge Project Podcast 公式（pRXMqm5bMFk）の 1656〜1755秒。clip.mkv は元 1650〜1760秒を本人の画 2340x1316（x 980・y 110）・引きの画 1440x810（x 2400・y 175）で切り出して 1020x574 に縮めたもの。番組のロゴ（左上・右上）と司会の画は入れない。2026-12-26）"
NAME_JA="ジョン・マクニール"
NAME_ROLE="元テスラ社長"
NAME_EN="JON MCNEILL"
FIRST_HOLD=2.0
SHOTS=[tuple(x[:2])+((tuple(x[2]) if x[2][0]!="hold" else (x[2][0],x[2][1],tuple(x[2][2]))),) for x in json.load(open("shots.json"))["shots"]]
c=lambda t: t-1650
# 字幕の幅：本文の字（120px）は1行8文字、1行目の小さい字（90px）は11文字、強調（156px）は6文字までしか右の端 1030px に収まらない。
#   言葉は md の案A のまま変えず、改行の位置と【】の位置だけ直した。
#   4枚目（だったら、とにかく【始めれば】いい）と12枚目（【何歩も先】を行き）は、強調が1行に入らないので【】の位置を変えた
#   8枚目は「最後の決断に自信が持てる」が1行に入らないので4行にした。10枚目と11枚目は4行に収まらないので、言葉の切れ目で2枚に分けた（a・b）
SUBS=[(c(1656.39),"多くの人は決断に／安心したくて／【完璧な情報】／を求める"),            # 1 a lot of people have a need to have perfect information so that they can feel good about a decision.
      (c(1664.65),"でも、完璧な情報が／そろうことは／【めったにない】"),                 # 2 And what I've found is you're rarely going to have perfect information.
      (c(1669.25),"最初の思い込みの多くは／【間違っている】"),                           # 3 And a lot of your suppositions at the start are going to be wrong.
      (c(1671.95),"だったら、とにかく／【始めれば】いい"),                               # 4 So you might as well just get started.
      (c(1674.20),"完璧な情報を【待つな】／まず始めろ"),                                 # 5 Don't wait for perfect information. Just get started.
      (c(1677.94),"やりながら／【分かってくる】"),                                       # 6 And you'll kind of figure it out as you go.
      (c(1689.42),"始めてしまえば"),                                                     # 7 But I've found if you just get started,
      (c(1692.09),"最後の決断に／自信が持てる／【手がかり】が／見えてくる"),               # 8 you're going to find the parameters that will lead you to more comfort around the final decision that you'll make.
      (c(1700.10),"行動が、情報を生み／情報が【確かさ】／を生む"),                       # 9 Action creates more information. Information creates more certainty.
      (c(1723.36),"それが、学びの／【速さ】"),                                           # 10a That's that feedback loop speed. And so like you start to learn
      (c(1726.30),"始めて動いている限り／差はひらいていく"),                             # 10b and you're building an advantage as long as you're moving, as long as you got started.
      (c(1731.16),"始めなければ、学びで／【大きく遅れる】"),                             # 11a if you don't get started, now you're way behind on the learning curve.
      (c(1734.85),"学びは、／加速するから"),                                             # 11b And a lot of learning curves accelerate.
      (c(1750.36),"失敗して学べば／【何歩も先】を行き／追いつかれない")]                 # 12 If you make them and learn, you're going to be several steps ahead in the race and hard to catch.
