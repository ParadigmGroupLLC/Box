# ヒュー・ジャックマン 作り直し「最高の出来事は、失敗の顔をしてやってくる。」（2026-12-28。「この案で作り直す」）
# 37秒の案A は「インパクトがないし、結論、理由、例、結論の文じゃないから聞き手は分かりずらいし、字幕も読みにくい」で作り直し。
#   並びは 結論（1・2）→ 理由（3・4）→ 例（5〜11）→ 結論（12）。字幕は1枚2行まで、【】は1枚に1つ
# 元動画：Ball State University 公式 YouTube（DsBnQdnEliA）の卒業式スピーチ。AV1 1280x720・59.94fps
#   clip.mkv：元 2940〜3220秒（clip = 元−2940）。引きの画は crop=768:432:256:60、寄りの画（元 3086.98〜3172.536）は crop=1024:576:128:0。どちらも scale=1020:574
#   作り方：plan_jackman_b_segs.py B → setup.py → cut_audio.py → speed.py 1.1（build_voice_jackman_b.sh）
# 肩書き：学長の紹介「an actor, producer, and philanthropist」（元 32分27秒ごろ）から
import json
SRC0=2940
TITLE="最高の出来事は、失敗の顔をしてやってくる。"
HEAD="# ZENSIN 書き出し（ヒュー・ジャックマン「最高の出来事は、失敗の顔をしてやってくる。」作り直し。元動画 Ball State University 公式（DsBnQdnEliA）の卒業式スピーチ。結論 3204〜3212・理由 2954〜2961・例 3020〜3132・結論 3172〜3177秒。clip.mkv は元 2940〜3220秒を画ごとに切り出して 1020x574 にしたもの。2026-12-28）"
NAME_JA="ヒュー・ジャックマン"
NAME_ROLE="俳優"
NAME_EN="HUGH JACKMAN"
FIRST_HOLD=2.2  # setup.py は1倍の秒で 2.2秒にする。1.1倍に速めると 2.0秒（1枚目を約2秒見せる決まり）
SHOTS=[tuple(x[:2])+((tuple(x[2]) if x[2][0]!="hold" else (x[2][0],x[2][1],tuple(x[2][2]))),) for x in json.load(open("shots.json"))["shots"]]
c=lambda t: t-2940
# 字幕の幅：本文の字（120px）は1行8文字、1行目の小さい字（90px）は11文字、強調（156px）は6文字までしか右の端 1030px に収まらない。
#   案の言葉で収まらない字幕は、意味を変えずに言葉を少し短くした（md の「字幕の直し」に、案の言葉と並べて書いた）
SUBS=[(c(3204.47),"人生は思いどおりに／【いかなかった】"),        # 1【結論】My life has not gone the way I thought it would.
      (c(3207.02),"最高の出来事の多くは／【失敗】だった"),        # 2 A lot of the best things that have ever happened to me have been mistakes or failures
      (c(2954.47),"人生のサインは静かで、／さりげない"),          # 3【理由】In fact, usually, they're quiet, subtle,（案：人生のサインは／静かで、さりげない。改行の位置だけ）
      (c(2958.30),"そして【失敗】の顔で／やってくる"),            # 4 and even more often disguised as failure.
      (c(3020.22),"あるミュージカルの話を／【断った】"),          # 5【例】Years before, I was offered a musical in Australia … and I turned it down
      (c(3054.78),"その舞台で、最高の役を／【別の人】が演じた"),  # 6 I was watching one of the greatest roles I have ever seen being played by someone else,（案：…演じていた）
      (c(3065.85),"心の声を聞かなかった／【痛み】を知った"),      # 7 I felt the pain of not having listened to that voice inside,
      (c(3071.30),"そして決めた。いつも／【直感】に従う"),        # 8 I told myself that I would always listen to my gut（案：そして決めた／いつも【直感】に従う。「。」を足して改行の位置を変えた）
      (c(3077.58),"ブロードウェイの話には／【即答】した"),        # 9 So when they called about doing the show on Broadway, I said yes straight away.（案：次にブロードウェイの話が来た時／【即答】した）
      (c(3125.22),"ある映画監督が観に来て／電話をくれた"),        # 10 When he came and saw it one night, I got a call from him saying,（案：ある映画監督が舞台を観て／電話をくれた）
      (c(3128.88),"アカデミー賞の司会を／頼まれ、【受けた】"),    # 11 we want you to host the Oscars. And I did.（案：【アカデミー賞】の司会を／頼まれ、引き受けた）
      (c(3172.45),"まちがいでさえ／【最高】の出来事に")]          # 12【結論】And let's also embrace that even the mistakes may turn out to be the best thing that ever happened to us.（案：まちがいでさえ／【最高の出来事】になりうる）
