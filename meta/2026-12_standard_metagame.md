# 2026年12月のスタンダードのメタゲーム

調査日: 2026-12-28。ユーザーが賞金イベントの主軸をスタンダードに決めたので調べた（リミテッドは苦手なので選ばない）。

2027年2月2日にArenaのローテーションがあり、6セットがスタンダードから落ちる。使用率の上位では、アゾリウス系モモ、4色コントロール、緑単上陸の落ちる枚数が少ない。ジャンド・サクリファイスはメインの約20枚が落ちる。

## ローテーションと禁止

- Arenaは2027-02-02、紙は2027-01-29のプレリリースから。落ちるのはエルドレインの森、イクサラン：失われし洞窟、カルロフ邸殺人事件、サンダー・ジャンクションの無法者（ビッグスコアを含む）、ブルームバロウ、ダスクモーン：戦慄の館（https://magic.gg/news/metagame-mentor-saying-goodbye-to-six-sets-in-standard-rotation ）
- 2026-11-30の禁止改定では、スタンダードは変更なし。次の発表は「2027年の初め」（https://magic.wizards.com/en/news/announcements/banned-and-restricted-november-30-2026 ）
- 新セットNauctis: The Sunken Realmの発売日は2027-02-05（https://magic.wizards.com/en/news/mtg-arena/announcements-november-16-2026 ）

## MTGOのStandard Challenge（2026-12-14〜12-27）

出典: MTGO公式のデッキリスト（https://www.mtgo.com/decklists/2026/12 ）。`tools/standard_meta.py` で集計した。

- 勝率は全体の平均が57.3%になる。公開されるのは各大会の上位32人までで、負けたデッキの一部が入らないため。50%と比べずに、57.3%と比べる
- 12-19の大会は勝敗のデータが無いので、勝敗の欄に入っていない
- 使用率の低いデッキは試合数が少ない。61〜89試合では、勝率の95%の幅が±10〜12ポイントある
- デッキは主要カードの有無で分類した。アゾリウス系モモにはジェスカイ型を含む
- 落ちる枚数は1デッキの平均
- 赤単アグロの40デッキのうち26は、The Naked Timeを使う型。最初の集計ではこの型を誤って「ボロス・ピクシー系」と書いていたので、2026-12-28に直した。世界選手権で最多だったボロス・ピクシーは、この期間のリストに見つからなかった（The Naked TimeとNurturing Pixieの両方を使う7デッキは、モモも入っているのでモモに数えた）

| デッキ | 数 | 使用率 | 勝敗 | 勝率 | TOP8 | 優勝 | 落ちる枚数（メイン・SB） |
|---|---|---|---|---|---|---|---|
| アゾリウス系モモ | 90 | 16.2% | 305-226 | 57.4% | 29 | 4 | 9.7・4.0 |
| ジャンド・サクリファイス | 60 | 10.8% | 198-136 | 59.3% | 14 | 3 | 20.3・1.4 |
| 4色コントロール | 57 | 10.2% | 166-143 | 53.7% | 12 | 1 | 5.4・2.4 |
| リアニメイト | 50 | 9.0% | 153-123 | 55.4% | 8 | 0 | 17.8・3.1 |
| 赤単アグロ | 40 | 7.2% | 109-94 | 53.7% | 11 | 0 | 15.7・5.7 |
| 緑単上陸 | 37 | 6.6% | 121-94 | 56.3% | 7 | 2 | 4.9・4.9 |
| イゼット・スペレメンタル | 27 | 4.8% | 105-56 | 65.2% | 13 | 1 | 17.9・4.1 |
| その他 | 26 | 4.7% | 78-67 | 53.8% | 5 | 1 | 11.6・4.2 |
| セレズニア・ミケランジェロ | 19 | 3.4% | 60-51 | 54.1% | 7 | 1 | 7.6・6.9 |
| グルール力線 | 19 | 3.4% | 57-49 | 53.8% | 4 | 0 | 28.4・3.9 |
| ディミーア・ミッドレンジ | 18 | 3.2% | 54-48 | 52.9% | 3 | 0 | 26.4・3.4 |
| ライフゲイン | 17 | 3.1% | 52-38 | 57.8% | 5 | 0 | 17.7・2.0 |
| セレズニア上陸 | 15 | 2.7% | 54-36 | 60.0% | 3 | 1 | 6.5・4.7 |
| アゾリウス・コントロール | 14 | 2.5% | 59-30 | 66.3% | 5 | 1 | 16.2・4.4 |
| イゼット・ミッション | 13 | 2.3% | 34-32 | 51.5% | 1 | 0 | 14.8・4.2 |
| イゼット果敢 | 12 | 2.2% | 39-28 | 58.2% | 3 | 1 | 21.1・4.5 |
| ボロス・ドワーフ | 12 | 2.2% | 41-25 | 62.1% | 4 | 1 | 14.0・5.4 |
| イゼット・アグロ | 12 | 2.2% | 53-28 | 65.4% | 5 | 0 | 20.2・6.5 |
| イゼット・マエストロ | 10 | 1.8% | 38-23 | 62.3% | 3 | 0 | 4.9・4.5 |
| ディミーア・コントロール | 5 | 0.9% | 6-10 | 37.5% | 0 | 0 | 15.8・3.8 |
| ティムール全知 | 4 | 0.7% | 23-6 | 79.3% | 2 | 1 | 11.0・2.5 |

第1週（12-14〜20、275デッキ）から第2週（12-21〜27、282デッキ）への使用率の変化: アゾリウス系モモ14.2%→18.1%、ジャンド・サクリファイス12.4%→9.2%、4色コントロール9.8%→10.6%、リアニメイト10.2%→7.8%、イゼット・スペレメンタル3.6%→6.0%。

別の集計（decklistdata.com、直近30日、1,509リスト）でも、上位5つはアゾリウス・モモ13.2%、4色コントロール11.4%、ジャンド・サクリファイス11.1%、リアニメイト9.3%、上陸8.9%で、顔ぶれが同じだった（https://decklistdata.com/standard ）。このサイトの勝率は、同じページの中でエレメンタルが48.0%と61.3%の2通りになっているので使わない。

## 世界選手権32（2026-11-13〜15、128人）

- 使用率: ボロス・ピクシー18.8%、セレズニア上陸14.8%、ディミーア・コントロール7.8%、セレズニア・ミケランジェロ7.0%、緑単上陸6.3%（https://magic.gg/news/magic-world-championship-32-standard-metagame-breakdown ）
- 勝率: セレズニア・ミケランジェロ59.2%（29勝20敗）、アゾリウス・モモ57.7%（15勝11敗1分）、ボロス・ピクシー55.9%（66勝52敗）、セレズニア上陸42.3%（30勝41敗）、緑単上陸42.1%（16勝22敗）。優勝はイゼット・ミッション（https://magic.gg/news/metagame-mentor-standard-win-rates-and-lessons-from-magic-world-championship-32 ）

## Arenaのランク戦

- 公式が毎週載せる、プラチナ以上のBo3で6連勝以上したデッキのうち、11-30・12-07・12-14の3回分100リストを同じ条件で分類した。最も多いのが赤単アグロの7、次がライフゲインの6で、4色コントロールと緑単上陸は各4、アゾリウス系モモとジャンド・サクリファイスは各3だった。43リストはどの分類にも入らなかった（https://magic.gg/decklists/traditional-standard-ranked-decklists-december-14-2026 ほか2回）
- 使用率は公表されていない。上位デッキへの集中はMTGOより小さく、当たる相手の種類は多いと見られる（推測）
- Bo1は環境が別で、mtgaassistant.netでは白単が5.28%で最多（https://mtgaassistant.net/Meta/Standard-BO1/ 。更新日の表示は無い）

## ローテーション後に残るデッキ

| デッキ | 主に落ちるカード | 公式コラムの見立て |
|---|---|---|
| アゾリウス系モモ | フラッドファームの境界（Floodfarm Verge）、蒸気核の学者（Steamcore Scholar） | 核の空飛ぶ友だち、モモ（Momo, Friendly Flier）、大空の賢人（Sage of the Skies）、量子の謎かけ屋（Quantum Riddler）は残り、少し形を変えて存続する |
| セレズニア・ミケランジェロ | ハッシュウッドの境界（Hushwood Verge）、脚当ての補充兵（Pawpatch Recruit） | メインで落ちるのはこの2種類だけで、良い状態で残る |
| 緑単上陸 | 寓話の小道（Fabled Passage） | 脱出トンネル（Escape Tunnel）とエルフの小道（Elven Passage）が残るので存続するが、少し遅くなる |
| 4色コントロール | 喝破（No More Lies）、グルームレイクの境界（Gloomlake Verge） | コントロールは良い状態で残る |
| ジャンド・サクリファイス | 強欲な掠め盗り（Greedy Freebooter）、陽気な哀歌（Lively Dirge）、花盛りの湿地（Blooming Marsh）、塔の点火（Torch the Tower） | 損失は大きいが、2マナのクリーチャーが残るので上位に残る可能性がある |
| イゼット・スペレメンタル | Hearth Elementalなど | 今の形では存続できない |

落ちるカードは上の集計、見立ては次の2つの記事による: https://magic.gg/news/metagame-mentor-saying-goodbye-to-six-sets-in-standard-rotation 、https://magic.gg/news/metagame-mentor-the-most-important-cards-from-2026-for-post-rotation-standard

## デッキ選択への影響（Claudeの分析。仮説）

- 第一候補はアゾリウス系モモ。使用率、TOP8の数（144のうち29）、優勝の数（18のうち4）がどれも最多で、ローテーション後も核が残る。弱点は、MTGOの勝率57.4%が平均の57.3%と変わらないことと、最多のデッキなので対策されやすいこと
- 次の候補はセレズニア・ミケランジェロ。世界選手権の勝率が高く、落ちるカードも少ない。MTGOの勝率54.1%は平均より低いが、111試合なので±9ポイントの幅がある
- 4色コントロールは落ちる枚数が少ないが、勝率53.7%が平均より低い
- イゼット・スペレメンタル（65.2%）とアゾリウス・コントロール（66.3%）は勝率が高いが、メインの16〜18枚が落ちる。1月だけ使うデッキになる
- ユーザーがこれらのデッキを使った戦績は無い。どのデッキがユーザーに合うかは、このデータでは決められない

## アゾリウス・モモのリスト（2026-12-18 Standard Challenge 32、1位、kasa、8勝1敗）

出典: https://www.mtgo.com/decklist/standard-challenge-32-2026-12-1812862640 。SBのSpider-Senseは、MTGOとThrough the Omenpathsでは Detect Intrusion という名前になっている。Arenaに取り込めないときは Detect Intrusion に書き換える。

```
4 Momo, Friendly Flier
4 Sage of the Skies
4 Quantum Riddler
4 Starfield Shepherd
4 Steamcore Scholar
1 Guiding Hydra
1 Nurturing Pixie
1 The Wondrous Wasp
4 Practiced Offense
4 Daydream
4 Springleaf Drum
2 Erode
2 Seam Rip
4 Floodfarm Verge
4 Hallowed Fountain
3 Gleaming Bastion
2 Multiversal Passage
7 Plains
1 Island

3 Clarion Conqueror
2 Seam Rip
2 Spell Pierce
2 Spider-Sense
2 The Theorist, Jace Beleren
1 Avatar's Wrath
1 Disdainful Stroke
1 Ghost Vacuum
1 Settle the Wreckage
```

2月2日に落ちるのは、メインの蒸気核の学者4、フラッドファームの境界4、Nurturing Pixie 1と、SBのDisdainful Stroke 1、Ghost Vacuum 1。

## 賞金イベントの日程

- Arena Championship 15は2027-07-10〜11、スタンダード。最初のQualifier Weekendは2027-01-23〜24で、ローテーションの前にあたる。その月のフォーマットは公式ページでは確かめられなかった（https://magic.wizards.com/en/news/mtg-arena/premier-play-2027 、https://magic.wizards.com/en/news/mtg-arena/qualifier-play-ins-and-qualifier-weekend-information ）
- Arena Pro Tour Qualifierの1回目は2027-01-15〜17。構築とだけ発表されていて、フォーマットと参加費は未発表（同じpremier-play-2027のページ）
