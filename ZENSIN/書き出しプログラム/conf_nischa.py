# ニーシャ・シャー「いちばんのリスクは、辞めることじゃない。」（2026-12-29。案は ZENSIN/ニーシャ・シャー_区間と字幕案_2026-12-29.md、「この案で作る」）
#   並びは 結論（1）→ 理由（2〜5）→ 例（6〜10）→ 結論（11・12）。字幕は1枚2行まで、【】は1枚に1つ
# 元動画：The Diary Of A CEO（NxTsA72O5x0、2025-07-21）。AV1 3840x2160・25fps。ドライブ 1YzYKNE7DjmtFepqzA_6TOpEqsqCUzNBo
#   clip.mkv：元 6735〜6860秒（clip 0〜125）と 元 7288〜7310秒（clip 125〜147）をつないだもの。どちらも crop=2160:1215:600:120,scale=1020:574
#   作り方：plan_nischa_segs.py N → setup.py → cut_audio.py → speed.py 1.1（build_voice_nischa.sh）
# 肩書き：番組冒頭の紹介「the former high-profile investment banker turned financial mentor」（元 16.4秒ごろ）から
import json
SRC0=6735
TITLE="いちばんのリスクは、辞めることじゃない。"
HEAD="# ZENSIN 書き出し（ニーシャ・シャー「いちばんのリスクは、辞めることじゃない。」。元動画 The Diary Of A CEO（NxTsA72O5x0）。結論 6821〜6824・理由 6755〜6785・例 6741〜6820と7292〜7306・結論 6823〜6830秒。clip.mkv は元 6735〜6860秒と7288〜7310秒を切り出して 1020x574 にしたもの。2026-12-29）"
NAME_JA="ニーシャ・シャー"
NAME_ROLE="元投資銀行員"
NAME_EN="NISCHA SHAH"
FIRST_HOLD=2.2  # setup.py は1倍の秒で 2.2秒にする。1.1倍に速めると 2.0秒（1枚目を約2秒見せる決まり）
SHOTS=[tuple(x[:2])+((tuple(x[2]) if x[2][0]!="hold" else (x[2][0],x[2][1],tuple(x[2][2]))),) for x in json.load(open("shots.json"))["shots"]]
c=lambda t: (t-6735) if t<7000 else (t-7163)
# 字幕の幅：本文の字（120px）は1行8文字、1行目の小さい字（90px）は11文字、強調（156px）は6文字まで。12枚とも右の端 1030px に収まる（sub_width_check.py。いちばん長い行で 1000px）
SUBS=[(c(6821.37),"いちばんのリスクは、／【退職】じゃない"),        # 1【結論】The biggest risk isn't quitting my job.
      (c(6755.58),"目の前では、いつも／【エサ】が揺れる"),        # 2【理由】There's always going to be a carrot waved in front of your face.
      (c(6764.99),"気をそらして、あなたを／今の道に【留める】"),  # 3 And it's going to be a distraction to keep you on the default path.
      (c(6777.08),"ちょっと待て。／あと2か月【待て】"),          # 4 Hey, just wait. Just wait another two months
      (c(6779.86),"もう1年、5年、10年／【60歳】まで待て"),        # 5 and then wait another year and another year and five years and ten years and just wait till you're 60.
      (c(6850.18),"肩書きが、私そのもの。／【9年】銀行にいた"),  # 6【例】My title was my identity. / I'd worked in banking for nine years
      (c(6741.49),"最大のボーナスの交渉に／【何か月】もかけた"),  # 7 the biggest bonus of my career. I negotiated it. I spent months negotiating it.
      (c(6812.75),"計算すると、ローンも／【生活費】も払える"),    # 8 I ran my numbers. / I thought, it still covers my mortgage. It covers my basic living expenses.
      (c(7292.41),"いちばんつらい日は、／【上司】に伝えた朝"),    # 9 The hardest day was that morning when I emailed my manager
      (c(7300.98),"そのボーナスは断る。／【銀行】を辞める"),      # 10 and I said, I'm turning down that bonus. / I'm leaving banking.
      (c(6823.62),"一生に一度のチャンスを／【逃す】ことだ"),      # 11【結論】The biggest risk is letting this once-in-a-lifetime opportunity pass me by
      (c(6827.98),"その道がどこへ続くか／【知らない】まま")]      # 12 and never knowing where that path could have taken me.
