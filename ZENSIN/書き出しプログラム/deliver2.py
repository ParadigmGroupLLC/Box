# 使い方: python3 deliver2.py dconf.py   （作業フォルダの中で実行）
# 記録ファイル（リポジトリ）と、オフィス用の報告・チャットの JSON を作り、書き出しプログラムを保存する
import json,sys,runpy,subprocess,shutil,os
C=runpy.run_path(sys.argv[1])
now=subprocess.check_output(['date','-u','+%Y-%m-%dT%H:%M:%SZ']).decode().strip()
P=json.load(open('plan.json')); subs=P['subs']; tot=P['total']
EN=C['EN']; RIGHTS=C.get('RIGHTS','ルイス・ハウズの番組'); assert len(EN)==len(subs)
KEY=C['KEY']; T=C['TITLE']; slug=C['SLUG']; SP=C['SPEAKER']; RO=C['ROLE']; SRC=C['SOURCE']; DAY=C['DAY']
tail='''＼目標に向かうあなたの背中を押す／
ZENSIN＝前進。
やる気が戻る言葉とリールを、毎日届けています。

📌 保存して、くじけそうな日に見返してください
💬 今日の小さな一歩を、コメントで教えてください
👉 フォローすると、明日の言葉も届きます

焦らなくて大丈夫。休むことも、前進のうちです。
名言は、話した人の名前を書いて紹介しています。'''
plain=lambda s:s.replace('【','').replace('】','').replace('《','').replace('》','')
PR='/home/user/Box/ZENSIN/書き出しプログラム/'
for a,b in [('render.py',f'render_{KEY}.py'),('plan_segs.py',f'plan_{KEY}_segs.py'),('conf.py',f'conf_{KEY}.py'),('plan.json',f'plan_{KEY}.json'),('cut_audio.py',f'cut_audio_{KEY}.py'),('mix_bgm.py',f'mix_bgm_{KEY}.py')]: shutil.copy(a,PR+b)
shutil.copy('deliver2.py',PR+'deliver2.py')
md=[f"# ZENSIN「{T}」字幕とキャプション（{DAY}）","",f"- 元の動画：{SRC} の {C['WHERE']}",f"- 話者：{SP}（{RO}）",f"- 長さ：{tot:.1f}秒（縦 1080×1920・{C.get('FPS_JA','29.97')}コマ）"]
md+=[f"- {x}" for x in C['NOTES_MD']]
md+=[f"- 音：{C['AUDIO']}","","## 字幕","","| 秒 | 英語（書き起こし） | 字幕 |","|---|---|---|"]
for (a,b,t),e in zip(subs,EN): md.append(f"| {a:.2f} | {e} | {plain(t)} |")
md+=["","## キャプション（Instagram 用）",""]
for h,one,tag in C['CAPS']: md+=[f"### {h}","```",f"“{SP}” {RO}",f"「{one}」","",tail,"",f"#ZENSIN #モチベーション #{tag}","```",""]
md+=["- TikTok：「言葉とリールを」→「言葉と動画を」","- YouTube：さらに「フォローすると」→「チャンネル登録すると」",f"- 注意：決まり「話者名は使用権を確認するまで出さない」と、キャプションの話者名がぶつかる。映像は{RIGHTS}のもの。使用権は確かめていない","","## 書き出しプログラム","",f"`ZENSIN/書き出しプログラム/` の `render_{KEY}.py`、`plan_{KEY}_segs.py`、`conf_{KEY}.py`、`plan_{KEY}.json`、`cut_audio_{KEY}.py`、`mix_bgm_{KEY}.py`。共通の道具は `tony_setup.py`、`deliver2.py`、`finish_tony.sh`。",f"音は `{C['MIXCMD']}` で作った。",""]
open(f'/home/user/Box/ZENSIN/{slug}_字幕とキャプション_'+DAY+'.md','w').write('\n'.join(md))
L=[C['LEAD'],"","【できた動画】",f"・題：{T}",f"・話者：{SP}（{RO}）",f"・長さ：{tot:.1f}秒／縦 1080×1920／{C.get('FPS_JA','29.97')}コマ",f"・元の動画：{SRC} の {C['WHERE']}",f"・BGM：{C['BGM_JA']}",f"・音：{C['AUDIO']}（目安の内です）","","【どう詰めたか】"]+[f"・{x}" for x in C['HOW']]+["",f"【字幕（{len(subs)}枚）】"]
for (a,b,t),e in zip(subs,EN): L.append(f"・{a:.2f}秒：{plain(t).replace('／',' ／ ')}（英語：{e}）")
L+=["","【キャプション3案（Instagram 用）】","ちがうのは、一言とハッシュタグの3つ目だけです。そのあとに、いつもの決まった文（＼目標に向かうあなたの背中を押す／ から「名言は、話した人の名前を書いて紹介しています。」まで）を続けます。"]
for h,one,tag in C['CAPS']: L.append(f"・{h}「{one}」／ハッシュタグの3つ目：{tag}")
L+=[f"・{x}" for x in C['CAPNOTE']]+["","【確かめてほしいこと】"]+[f"・{x}" for x in C['CHECK']]+["","【このあと】"]+[f"・{x}" for x in C['NEXT']]+["","【注意】",f"・映像は{RIGHTS}のものです。使用権は確かめていません。","・決まり「話者名は使用権を確認するまで出さない」と、キャプションの話者名がぶつかります（いつもの注意）。"]
body='\n'.join(L); assert '#' not in body and '|' not in body, [l for l in L if '#' in l or '|' in l]
json.dump({"agent":"zensin-video","at":now,"team":"zensin","title":C['RTITLE'],"body":body},open('report.json','w'),ensure_ascii=False)
json.dump({"at":now,"from":"claude","report":C['RID'],"team":"zensin","to":"zensin-team","attachments":C['ATT'],"text":C['CHAT']},open('chat.json','w'),ensure_ascii=False)
print(now,len(body))
