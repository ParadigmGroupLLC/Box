# マイケル・ジョーダン「限界は、たいてい思い込みだ。」C案（2026-12-20）
# 元動画：2009年9月 バスケットボール殿堂の殿堂入りスピーチ（OfficialHoophall「Michael Jordan's Basketball Hall of Fame Enshrinement Speech」、XLzBMGXfK4c）の 6:23・18:59・22:43 のあたり
# 作りは前の版（conf_jordan_limits.py）と同じ（setup.py・plan_segs.py・cut_audio.py・mix_bgm.py・render.py。render は render_jordan_limits.py をそのまま使う）。違う所：
#   ・clip.mkv は元動画の3か所をつないだもの（縮小なし、libx264 -crf 12、音は pcm 48kHz）。
#       clip 0〜100 = 元 340〜440（clip = 元−340）／clip 100〜200 = 元 1100〜1200（clip = 元−1000）／clip 200〜322 = 元 1270〜1392（clip = 元−1070）
#     3か所とも、元動画とのずれは音（相互相関）・画（コマの差）とも 0 コマ
#   ・6:23（元 378.33〜414.17）と 18:59（元 1139.10〜1165.80）は、締めくくりより寄った正面のカメラ（顔が大きい）。左右に幕の殿堂のロゴ、右下に殿堂のマーク（透かし、x 960〜1080・y 560〜680）
#   ・6:23 のリロイ・スミスの話（元 383〜409）は、本人の目がうるんで、ずっと泣き顔に近い（ネットで広まった泣き顔の画像に近い表情）→ 画は全部、締めくくりの本人がうつむいて原稿を読む所で埋めた
#   ・18:59 は笑顔の所（元 1139〜1142.5）と、うつむく所（元 1153.4〜1156.7）は本人の画のまま。目を細めて泣き顔に近い所（元 1148.8〜1152.8、1156.7〜1158）は埋めた
#   ・Never say never（元 1373.85〜）は前の版と同じく客席の画なので埋めた。Because の頭（〜1376.77）も客席なので埋めた
#   ・効果音（前の版の intro.wav）は入れない
# 作り方（作業フォルダで。setup.py・cut_audio.py・voice_env.py・refine_sub_starts.py は前の版と同じもの。render.py は render_jordan_limits.py をそのまま使う）：
#   ffmpeg -ss 340 -t 100 -i 元.mp4 -ss 1100 -t 100 -i 元.mp4 -ss 1270 -t 122 -i 元.mp4 -filter_complex "（3つの画と音を setpts/asetpts でそろえて concat）" -r 30 -c:v libx264 -crf 12 -c:a pcm_s16le clip.mkv
#   clipaudio.wav（48kHz）→ mkdb.py → plan_jordan_limits_c_segs.py → setup.py conf → cut_audio.py → voice_env.py・refine_sub_starts.py（直しなし）
#   → edit_bgm_clocks_jordan_c.py → DUCK="0.0,5.0,3" CH=29.577 FADEOUT=0.12 mix_bgm_jordan_limits_c.py -7.0 5.037 0 0 0.3 0 → SRC=clip.mkv AUDIO=mix_bgm.wav render.py
SRC0=0
TITLE="限界は、たいてい思い込みだ。"
HEAD="# ZENSIN 書き出し（マイケル・ジョーダン「限界は、たいてい思い込みだ。」C案。元動画 OfficialHoophall「Michael Jordan's Basketball Hall of Fame Enshrinement Speech」（XLzBMGXfK4c）の 6:23・18:59・22:43 のあたり。clip.mkv は元動画の 340〜440・1100〜1200・1270〜1392秒をつないだもの（1280x720・30fps）。右下の殿堂のマーク（透かし）を外すため、どのカメラも高さ 495〜540 で上から切り出す。泣き顔に近い所と客席の所は、画だけ本人のうつむいた別の秒で埋める。焼き込みの字幕なし。2026-12-20）"
NAME_JA="マイケル・ジョーダン"
NAME_ROLE="元プロバスケットボール選手"
NAME_EN="MICHAEL JORDAN"
# 切り出し（16:9 のまま。高さ 495〜540 で、右下のマーク y 560〜 を外す）
CAM1=(950,534,155,0)   # 締めくくりの正面（元 1298.00〜1341.30）
CAM1b=(880,495,195,0)  # 締めくくりの少し寄った正面（元 1343.50〜1372.17）
CAM2=(944,531,115,0)   # 締めくくりの少し右から（元 1376.77〜）。前の版の (960,540,95,0) では、左の幕のロゴの金色のふち（x 105 まで）が左端に少し出たので、x 115 から切る
CAM1L=(920,518,180,0)  # CAM1 のうち元 1298〜1304.5：左の幕のロゴの金色のふちが x 172 まで、右のロゴが x 1120 から出るので狭く切る（1回目の書き出しの検品で、左端にふちが見えた）
CAM1bL=(850,478,230,0) # CAM1b のうち元 1363〜1366：左のロゴのふちが x 220 まで、右のロゴが x 1180 から（同じく左端にふちが見えた）
CAMB=(960,540,100,0)   # 18:59 の寄った正面（元 1139.10〜1165.80）。左のロゴ（x 90 まで）と右のロゴ（x 1150 から）を外す。カメラが少し右へ動くが、本人は x 520〜880 に収まる
# 埋めに使う所（どれも本人がうつむいて原稿を読む所。顔の一覧で確かめた。リールの音では使っていない秒。同じ秒を2回使わない）：
#   元 1298.00〜1299.00、1302.00〜1304.10、1305.90〜1307.80、1312.40〜1318.00、1321.40〜1328.40、1332.20〜1336.30、1346.00〜1348.40、1350.70〜1352.10、1357.00〜1359.70
SHOTS=[(43.2,48.8,("fill",242.4,CAM1)),     # 元 383.2〜388.8（Leroy Smith was a guy… varsity team。泣き顔に近い）→ 元 1312.4〜
       (57.7,60.1,("fill",276.0,CAM1b)),    # 元 397.7〜400.1（But he started the whole process for me。泣き顔に近い）→ 元 1346.0〜
       (62.0,69.0,("fill",251.4,CAM1)),     # 元 402.0〜409.0（I wanted to prove… picked Leroy over me。泣き顔に近い）→ 元 1321.4〜
       (138.9,139.12,("hold",139.12,CAMB)), # 元 1138.9〜1139.12：1139.10 までは客席（別の人）の画なので、本人の最初の1コマを止めて使う
       (139.12,142.7,CAMB),                 # 元 1139.12〜1142.7（Oh, scoring champion can't win an NBA title。笑顔）
       (148.7,152.8,("fill",262.2,CAM1)),   # 元 1148.7〜1152.8（I had to listen to all this. And that put so much wood on that fire。目を細めて泣き顔に近い）→ 元 1332.2〜
       (152.8,156.7,CAMB),                  # 元 1152.8〜1156.7（that it kept me each and every day trying。うつむく）
       (156.7,158.1,("fill",280.7,CAM1b)),  # 元 1156.7〜1158.1（to get better as a basketball player。眉を寄せて泣き顔に近い）→ 元 1350.7〜
       (293.4,295.6,CAM1bL),                 # 元 1363.4〜1365.6（One day you might look up。うつむく。前の版と同じ）
       (295.6,298.3,("fill",287.0,CAM1b)),  # 元 1365.6〜1368.3（and see me playing the game at 50。顔を上げる）→ 元 1357.0〜
       (303.7,305.8,("fill",232.0,CAM1L)),   # 元 1373.7〜1375.8（Never say never。客席）→ 元 1302.0〜
       (305.8,306.77,("fill",228.0,CAM1L)),  # 元 1375.8〜1376.77（Because の頭。客席）→ 元 1298.0〜
       (306.77,309.15,CAM2),                # 元 1376.77〜1379.15（limits, like fears, are often just。本人がうつむいて読む。前の版と同じ）
       (309.15,311.0,("fill",235.9,CAM1))]  # 元 1379.15〜1381（an illusion。顔を上げる）→ 元 1305.9〜
# SUBS：clip の秒（声の始まり）。C案の言葉（決まったもの。言葉は変えていない）。1枚に強調【】は1か所、1行14文字まで
# 1回目の書き出しで、5枚が右端 1030px を超えた（すべての【始まり】だった 1296px、リロイにも、自分にも 1196px、選んだ【コーチ】にも 1073px、【ぜんぶ】聞かされた 1073px、【うまくなろう】と 1062px）。
# 指示書の「収まらない時は縮めずに行を増やす」に合わせて、言葉はそのままで改行を足した（うまくなろう の1枚だけは「と」を次の行へ移した）
SUBS=[(306.10,"限界も、恐れも／たいていは／【思い込み】だ"),             # Because limits, like fears, are often just an illusion.
      (303.90,"「絶対にない」とは／【言うな】"),                         # Never say never.
      (43.30,"私が代表チームから／落とされたとき／リロイは【入った】"),  # Leroy Smith was a guy, when I got cut, he made the team on the varsity team.
      (57.90,"でも、それが／すべての【始まり】／だった"),                 # But he started the whole process for me
      (62.20,"【見せて】やりたかった／リロイにも、／自分にも"),           # I wanted to prove not just to Leroy Smith, not just to myself,
      (66.30,"私ではなく、リロイを／選んだ／【コーチ】にも"),             # but to the coach who actually picked Leroy over me.
      (139.10,"「点取り屋は／【優勝】できない」と／言われた"),          # Oh, scoring champion can't win an NBA title.
      (148.90,"そんな声を／【ぜんぶ】／聞かされた"),                       # You know, I had to listen to all this.
      (150.40,"その声が／火に【薪】をくべた"),                           # And that put so much wood on that fire
      (153.45,"おかげで毎日／【うまくなろう】／とし続けられた"),         # that it kept me each and every day trying to get better as a basketball player.
      (293.75,"いつか、【50歳】で／プレーする私を／見るかもしれない")]   # One day you might look up and see me playing the game at 50.
