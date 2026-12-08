# deliver2.py 用の設定（メル・ロビンズ「本当に止まっている人なんて、いない。」 2026-12-07）
EN=[
"Nobody's actually stuck.",
"And when that tension rises up inside you,",
"I've known when I've been struggling.",
"I've known when I'm in the wrong job.",
"I've known when I'm not taking care of myself.",
"And I'm in tension with myself.",
"People who are stuck have woken up a little bit",
"and they're like, I'm not happy where I am.",
"But you're not quite sure what to do about it",
"or worse, you don't have hope that it's going to work. And so when you say,",
"what would you like to do about it?",
"You've now just exposed the gap between",
"what they actually want and what they're doing.",
"And you're awakening intrinsic motivation.",
"That's it. Back off.",
"Don't try to coach them. Don't tell them what to do.",
"Don't try to control them. Just back off.",
"Just listen and say, okay. Yeah, great.",
"You got to celebrate any small thing you see.",
"You got to model the behavior change.",
"And when you let them be who they are",
"and you let them change on their own timeline,",
"then you've just created the space for positive change to happen.",
"When you do it this way and you let them,",
"you're also communicating, I believe you can.",
]
KEY="mel_stuck60"
TITLE="本当に止まっている人なんて、いない。"
SLUG="本当に止まっている人なんていない_1分版"
SPEAKER="メル・ロビンズ"
ROLE="作家・講演家"
SOURCE="Lewis Howes のチャンネル「Mel Robbins: The “Let Them Theory”…」 https://www.youtube.com/watch?v=9OsNWnZJXrs"
DAY="2026-12-08"
WHERE="1:02:00〜1:05:20 のあたり（フックは 1:02:23ごろの一言）"
NOTES_MD=[
"12/8 の指示「この動画の解決策が短いから1分くらいの動画にして入れれる？」で、12/7 に作った 35.3秒の版に、解決策のつづき（1:03:00〜1:05:20）を足して 60.2秒にした",
"足した中身：一歩引く → 教えようとしない・指図しない・思いどおりにしようとしない → ただ聞いて「そうか、いいね」 → どんな小さなことでも喜ぶ → 自分がやってみせる → 相手をそのままでいさせ、その人のペースで変わらせる → いい変化が起きる余地ができる → 「あなたならできる」と伝わる",
"（もとの版の説明）12/7 の指示「１４５で3本作って」で、台本⑤として制作した（台本は ZENSIN/台本案_メル・ロビンズ別パート_2026-12-07.md）",
"フックは、本編の途中の一言「Nobody's actually stuck.」（1:02:23ごろ）を冒頭に置いた。前の「Like」は外した",
"本編の冒頭は「And when that tension rises up inside you,」（1:02:00）。最後は「intrinsic motivation.」の直後で終える。そのあとの司会のあいづち「Yes」は入れていない",
"切った所：お酒と「walking red flag」の話、司会との「intention」の言葉遊び、2回目の「nobody's actually stuck」、あいづち（Yep・Yes）、長い間（0.4秒以上の無音）",
"切った所（足した分）：司会のあいづち（Nothing・Absolutely nothing・Yeah）、2回目の「Back off」の重なり、「you better wait three to six months」の脇道",
"画面：カメラは2台。寄りの画はいつもの枠で、左下の番組の看板を外した。足した分のうち、69〜80秒（一歩引く）と 105秒あたり（やってみせる）は引きのカメラなので、引きの画の中の本人を切り出して使った",
"切ったあとの音は、区間ごとに書き起こし直して、司会の声が混ざっていないことを確かめた",
"字幕は文字の幅に収まるように言いかえた（例：「コントロールしない」を3行に分けた、「そうか、いいね」を2行に分けた）",
]
AUDIO="BGM あり −13.6 LUFS・ピーク −1.4"
CAPS=[
("①【おすすめ】","本当に止まっている人なんて、いない。","一歩"),
("④","見守るほうが、人は変わる。","人間関係"),
("②","止まっているんじゃない。目が覚めかけているだけ。","前向き"),
("③","じゃあ、どうしたい？","自分軸"),
]
MIXCMD="CH=56 python3 mix_bgm.py -10.4 13.3 0 0 0.5 0"
LEAD="指示「この動画の解決策が短いから1分くらいの動画にして入れれる？」を受けて、⑤「本当に止まっている人なんて、いない。」を 60.2秒に作り直しました。解決策のつづき（1:03:00〜1:05:20）を足しています。"
HOW=[
"前半（0〜35.3秒）は 12/7 の版のままです。フック「本当に止まっている人なんていない」から、「じゃあ、どうしたい？」で内側からやる気が目覚める、までです",
"後半（35.4〜60.2秒）が足した分です。元動画の 1:03:00〜1:05:20 から、解決策の3つ（一歩引く・小さな変化を喜ぶ・自分がやってみせる）と、その締め（相手のペースで変わらせると、あなたならできると伝わる）をつなぎました",
"足した分で切った所：司会のあいづち（Nothing・Absolutely nothing・Yeah）、2回目の「Back off」の重なり、「3〜6か月待て」の脇道、「お酒を注ぎながら、お酒をやめろとは言えない」のたとえ（お酒の話なので外しました）、職場の散歩のたとえ（長いので外しました）",
"切ったあとの音は、区間ごとに書き起こし直して、司会の声が混ざっていないことを確かめました",
"字幕は25枚です。足した分は、言い切りが続くので1枚を短めにしています",
"画面：カメラは2台です。足した分のうち「一歩引く／教えようとしない」（元の 69〜80秒）と「自分がやってみせる」（元の 105秒あたり）は引きのカメラなので、引きの画の中の本人を切り出して使いました",
"文字のはみ出しの警告はゼロです。幅に収めるため言いかえました（「コントロールしない」を3行に分け、「そうか、いいね」を2行に分けました）",
]
CAPNOTE=[
"TikTok は「言葉とリールを」を「言葉と動画を」に、YouTube はさらに「フォローすると」を「チャンネル登録すると」にかえます",
]
CHECK=[
"35.3秒から先が足した分です。前半からのつなぎ目（35.4秒あたり）が自然に見えるか",
"寄りの画から引きの画に切りかわる所（36.9秒・45.4秒）が気にならないか",
"元の話は「身近な人をどう変えるか」です。字幕では主語を出さず、自分にも相手にも読めるようにしました。これでよいか",
"最後は「あなたならできると伝わる」の直後で終えています（静止画で延ばしていません）",
]
NEXT=[
"35.3秒の版（12/7 の z-20261207-mel5）も、消さずに残してあります。どちらを使うか決めてください",
"投稿する場合は、日時を指示してください。いつもの3か所（Instagram・TikTok・YouTube）で Metricool の予約案を用意します",
]
RTITLE="リール完成（1分版）：本当に止まっている人なんて、いない。（メル・ロビンズ）"
RID="z-20261208-mel5-60s"
ATT=[{"id":"7675713eff6a3e3c2c523b5730f69aff","name":"ZENSIN_メル・ロビンズ_本当に止まっている人なんていない_1分版_BGM_Motivational_送付用.mp4","type":"video/mp4","size":15126685}]
CHAT="⑤「本当に止まっている人なんて、いない。」の1分版ができました。動画を添付します。長さ60.2秒・縦1080×1920・BGMあり（Motivational）。解決策のつづき（一歩引く・小さな変化を喜ぶ・自分がやってみせる・相手のペースで変わらせる）を足しています。キャプションは4案で、おすすめは①です。くわしくは報告 z-20261208-mel5-60s にあります。"
BGM_JA="Motivational（曲の 13.3秒から）"
