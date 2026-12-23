# デイモンド・ジョン「時間は、取り戻せない。」案C テンポ版（2026-12-23。「AとCで作って」）
# 元動画：conf_daymond_money_a.py と同じ（L6hsRVdVHvs）。作り方も同じ（plan_daymond_segs.py C）
#   clip.mkv：ffmpeg -c:v libdav1d -ss 2638 -t 92 -i 元.mp4 で、同じ切り出し・縮小（clip = 元−2638）
import json
SRC0=2638
TITLE="時間は、取り戻せない。"
HEAD="# ZENSIN 書き出し（デイモンド・ジョン「時間は、取り戻せない。」案C テンポ版。元動画 The School of Greatness（L6hsRVdVHvs）の 2639〜2728秒。clip.mkv は元 2638〜2730秒を 2400x1350（x 1040・y 100）で切り出して 1020x574 に縮めたもの。左の窓の GREATNESS の字と右のタンブラーを外す。聞き手の画の所（頭の3コマ）はデイモンドの1コマを止める。2026-12-23）"
NAME_JA="デイモンド・ジョン"
NAME_ROLE="実業家"
NAME_EN="DAYMOND JOHN"
FIRST_HOLD=2.0
SHOTS=[tuple(x[:2])+((tuple(x[2]) if x[2][0]!="hold" else (x[2][0],x[2][1],tuple(x[2][2]))),) for x in json.load(open("shots.json"))["shots"]]
c=lambda t: t-2638
SUBS=[(c(2724.78),"時間は、二度と／取り戻せない。／お金は、／【取り戻せる】"),           # 1 The time is something you never get back. The money you can get back.
      (c(2639.96),"1つ目は、お金は、／いい召使い。／でも、ひどい／【主人】"),          # 2 Well, the first one would be, the money is a great slave, but a horrible master.（「1つ目は」のあとの改行を「、」にした）
      (c(2643.96),"お金を、何かをする／いちばんの【理由】／にしないこと"),             # 3 Never make that the leading factor to why you will be doing things.
      (c(2649.25),"2つ目は、ゆっくり／【積み重ねて】／増やすこと。／マラソンだ"),      # 4 The next one would be, slow compounding. It's a marathon.
      (c(2663.75),"3つ目は、／お金を出す前に／【好きなこと】に／打ちこむこと"),        # 5 And the next one would be, before you lay out money, invest in what you love to do.
      (c(2669.10),"それは学びであり／【時間】を／使うこと。／そのあとで"),             # 6 It's an education and time, and then you can lay out
      (c(2672.63),"お金や力をそこに／注げばいい。／【長い目】で見て"),                 # 7 money or resources into those things for the long game.（案の 2673.80 では「money or resources」が前の字幕に入るので、money の頭 2672.63 から）
      (c(2686.12),"FUBUを始めた時／いきなりシャツを／【作った】／わけじゃない"),       # 8 When I created FUBU, I didn't just start with the shirts.
      (c(2689.80),"ビデオの撮影現場に行き／何が好きかを／【聞き】／アイデアを話した"), # 9 I went to the video sets, I talked to people what they like, I told them about my idea.
      (c(2695.01),"1日50本、／かたっぱしから"),                                        # 10a I made 50 calls a day to whoever I could,（案の10枚目の前半。案の 2694.60 は「my｜idea」の間だったので、「idea｜I made」の間の 2695.01 から）
      (c(2697.40),"工場などに電話して／【試して】確かめた"),                           # 10b to tell them, manufacturers, this and that, to test it out and figure it out.（案の10枚目の後半）
      (c(2715.02),"娘が学校を／出るなら"),                                             # 11a If she's coming out of school at the time,（案の11枚目の前半）
      (c(2717.51),"インターンでも／無給でも／できるだけ長く／【働いて】"),             # 11b go intern or work for free someplace as long as you could,（案の11枚目の後半）
      (c(2722.11),"本当に好きなことを知り／まずそこに／【時間】を使う")]               # 12 to understand what you really like, and invest that time first.
