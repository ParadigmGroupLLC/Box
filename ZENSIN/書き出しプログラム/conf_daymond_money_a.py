# デイモンド・ジョン「お金は、いい召使い。でも、ひどい主人。」案A テンポ版（2026-12-23。「AとCで作って」）
# 元動画：The School of Greatness（Lewis Howes）「Daymond John」の回（YouTube L6hsRVdVHvs）。AV1 3840×2160・23.976fps、AAC 44.1kHz、4528.05秒
#   1,477,949,571バイト、sha256 851ce535…c2a1b8
# 区間と字幕の言葉は デイモンド・ジョン_区間と字幕案_2026-12-23.md の案Aのとおり。作りは井上尚弥のテンポ版（conf_inoue_challenger_tempo.py）とジョーダン C案と同じ
# 作り方（作業フォルダで。setup.py・cut_audio.py・mkdb.py・voice_env.py・refine_sub_starts.py は前の回と同じもの。speed.py は speed_inoue_tempo.py、render.py は render_daymond.py）：
#   ffmpeg -c:v libdav1d -ss 685 -t 85 -i 元.mp4 -c:v libdav1d -ss 2640 -t 10 -i 元.mp4 -filter_complex
#     "[0:v]crop=2400:1350:1040:100,scale=1020:574:flags=lanczos,setsar=1,setpts=PTS-STARTPTS[v0];[0:a]aresample=48000,asetpts=PTS-STARTPTS[a0];（[1] も同じ）;[v0][a0][v1][a1]concat=n=2:v=1:a=1"
#     -c:v libx264 -crf 10 -c:a pcm_s16le clip.mkv   （clip 0〜85 = 元 685〜770、clip 85〜95 = 元 2640〜2650）
#   clipaudio.wav（48kHz）→ mkdb.py → plan_daymond_segs.py A → RENDER=render.py setup.py conf → cut_audio.py → speed.py 1.1
#   → voice_env.py・refine_sub_starts.py → edit_bgm_experience_daymond_a.py → mix（mix_bgm_daymond_money_a.py の頭の値）→ SRC=clip.mkv AUDIO=mix_bgm.wav render.py
import json
SRC0=0
TITLE="お金は、いい召使い。でも、ひどい主人。"
HEAD="# ZENSIN 書き出し（デイモンド・ジョン「お金は、いい召使い。でも、ひどい主人。」案A テンポ版。元動画 The School of Greatness（L6hsRVdVHvs）の 687〜768・2643〜2647秒。clip.mkv は元 3840x2160 を 2400x1350（x 1040・y 100）で切り出して 1020x574 に縮めたもの。左の窓の GREATNESS の字と右のタンブラーを外す。聞き手の画の所はデイモンドの1コマを止める。2026-12-23）"
NAME_JA="デイモンド・ジョン"
NAME_ROLE="実業家"
NAME_EN="DAYMOND JOHN"
FIRST_HOLD=2.0
SHOTS=[tuple(x[:2])+((tuple(x[2]) if x[2][0]!="hold" else (x[2][0],x[2][1],tuple(x[2][2]))),) for x in json.load(open("shots.json"))["shots"]]  # plan_daymond_segs.py が作る
c=lambda t: t-685 if t<1000 else t-2555  # 元の秒 → clip の秒
# SUBS：元の秒（声の始まり）。言葉は案Aのとおり。右の端 1030px に収まるよう改行を足した所と、2枚に分けた所（3枚目）がある（md に書いた）
SUBS=[(c(703.70),"お金は、いい召使い。／でも、ひどい／【主人】"),                       # 1 Money is a great slave, but a horrible master.
      (c(687.92),"売上が初めて／1億ドルになった時／こう【言えば】／よかった"),         # 2 When I first doing the $100 million, I would have said,（強調をせまくした：【言えばよかった】→【言えば】）
      (c(693.03),"このお金は、／明日【なくなる】。／どうすれば"),                     # 3a This is going away tomorrow. How can I（案の3枚目の前半。【】を足した）
      (c(696.33),"お金に【働いて】／もらえるか"),                                     # 3b find a way to make this money work for me?（案の3枚目の後半。強調をせまくした：【働いてもらえる】→【働いて】）
      (c(698.90),"ちょうどその頃／ある人から／すてきな【言葉】を／もらった"),         # 4 Because somebody had given me the gift of a great statement at that time.
      (c(707.30),"でも、ちゃんと／【分かって】／いなかった"),                         # 5 And I didn't fully comprehend that.
      (c(712.17),"お金のために動くと／お金が主人になり／あなたは【召使い】／になる"), # 6 If you do things for money, it's your master. You're the slave.
      (c(718.69),"すぐに使い果たすか／【まちがった】／場所に／行きついてしまう"),     # 7 And you will either run through it too soon, find yourself in the wrong place（強調をせまくした：【まちがった場所】→【まちがった】）
      (c(725.10),"そして、お金は／【喜び】をくれない"),                               # 8 because of it, and it won't bring you joy.
      (c(726.90),"でも、お金を／召使いにして／自分のために／【働かせれば】"),         # 9 But if money is the slave and you put it to work for you,
      (c(759.90),"正しいやり方で／【未来】に燃料を／入れられる"),                     # 10 you know that you're fueling your future with the right way,
      (c(764.88),"追いかけ続けずにすむ。／だって、／どこまでいけば／【十分】なんだ？"),  # 11 not always chasing. Because when is enough enough?（案の 765.49 では「not always」が前の字幕に入るので、not の頭 764.88 から。764.26 からでは「way」が後ろの字幕に入った）
      (c(2643.96),"お金を、何かをする／いちばんの【理由】／にしないこと")]             # 12 Never make that the leading factor to why you will be doing things.
