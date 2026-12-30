# 4色コントロール（スタンダード）

- 使用中のリスト: 下の「優勝リスト」。2026-12-28にユーザーが、まず勝っているリストをそのまま使うと決めた。赤単対策型はその後の候補として残す
- 区分: テスト中（`CURRENT_DECKS.md` には未登録）
- 作成: 2026-12-28。ユーザーが「サイドで赤単をガンメタする4色コントロール」を試すと決めた
- 赤単対策型の土台: 2026-12-07のMTGO Standard Challenge 32で優勝した_EzMud1のリスト（9勝1敗、https://www.mtgo.com/decklist/standard-challenge-32-2026-12-0712860553 ）
- 赤単対策型のメイン60枚は土台と同じ。サイドボードは、土台から4枚を火の技の修行（Firebending Lesson）4枚に替えた
- Arenaに取り込むリストは、優勝リストが `decks/4c_control_standard_arena.txt`、赤単対策型が `decks/4c_control_standard_antired_arena.txt`
- 赤単対策型の75枚は大会で使われたものではなく、下のSBプランとあわせて未検証

## 優勝リスト（使用中）

Venom01が2026-12-06と12-11、Rarianが12-12のMTGO Standard Challengeで、同じ75枚を使って優勝した（3回とも8勝1敗。https://www.mtgo.com/decklist/standard-challenge-32-2026-12-1112861736 ほか）。

```
4 Jeskai Revelation
4 Inevitable Defeat
4 Tablet of Discovery
4 Stock Up
3 No More Lies
1 Spell Snare
2 Consult the Star Charts
2 Day of Judgment
2 Fire Magic
2 Flashback
2 Sear
2 Together as One
2 Twinned Vision
4 Great Hall of the Biblioplex
4 Steam Vents
3 Sacred Foundry
2 Gloomlake Verge
2 Hallowed Fountain
2 Shattered Sanctum
1 Cori Mountain Monastery
1 Godless Shrine
1 Mistrise Village
1 Multiversal Passage
1 Stormcarved Coast
1 Sunbillow Verge
1 Sundown Pass
1 Island
1 Plains
```

サイドボード:

```
2 Day of Judgment
2 Emeritus of Ideation
2 Flashfreeze
2 Negate
2 Spell Snare
2 Strategic Betrayal
1 Fire Magic
1 Outrageous Robbery
1 Thor, God of Thunder
```

赤いアグロへのSBプラン（BaseMTGの解説をもとにした案、https://www.basemtg.com/blog/4c-control-standard-deck-guide ）: IN 瞬間凍結2、呪文嵌め2、炎魔法1。OUT フラッシュバック2、Twinned Vision 2、力を一つに1。

## 選んだ理由

MTGpileの30日間の対戦表（2026-12-28時点、https://mtgpile.com/win-matrix?fmt=standard ）で、アゾリウス・モモに58勝41敗、Selesnya Offense（ミケランジェロ型を含む）に14勝5敗。赤単アグロには7勝16敗、緑単上陸には20勝32敗と負け越しているので、サイドボードの枠を使って補う。

## 赤単対策型のメイン（60、未使用）

```
4 Jeskai Revelation
4 Inevitable Defeat
4 Tablet of Discovery
4 Stock Up
3 No More Lies
3 Spell Snare
2 Consult the Star Charts
2 Day of Judgment
2 Fire Magic
2 Flashback
2 Sear
2 Together as One
4 Great Hall of the Biblioplex
4 Steam Vents
3 Sacred Foundry
2 Gloomlake Verge
2 Hallowed Fountain
2 Shattered Sanctum
1 Cori Mountain Monastery
1 Godless Shrine
1 Mistrise Village
1 Multiversal Passage
1 Stormcarved Coast
1 Sunbillow Verge
1 Sundown Pass
1 Island
1 Plains
```

## 赤単対策型のサイドボード（15、未使用）

```
4 Firebending Lesson
2 Beza, the Bounding Spring
2 Flashfreeze
2 Day of Judgment
2 Negate
2 Strategic Betrayal
1 Thor, God of Thunder
```

土台から抜いたのはEmeritus of Ideation 2、Outrageous Robbery 1、炎魔法（Fire Magic）1。Emeritus of IdeationとOutrageous Robberyは遅い対面用なので、4色コントロールのミラーは土台より弱くなる。

### 赤単対策の選び方（テキストと採用枚数に基づく。評価は仮説）

- 1マナの除去を優先した。メインの1マナの除去は炎魔法2枚だけで、相手の1〜2ターン目のクリーチャーに間に合わない。火の技の修行は1マナのインスタントで2点を与える
- 1マナの除去が後手1ターン目までに手札にある確率は、メインの2枚で25%、サイド後の6枚で59%（60枚から8枚を引く計算。マリガンは含めない）
- ライフ回復を対策の中心にしない。赤単アグロが使う陽背骨のオオヤマネコ（Sunspine Lynx）は、プレイヤーのライフ回復を止める
- 打ち消しを増やしすぎない。赤単アグロのサイドの呪詛の壊し屋（Hexing Squelcher、平均1.9枚）は、打ち消されず、ほかの呪文も打ち消されなくする
- 跳ねる春、ベーザ（Beza, the Bounding Spring）は、負けている状況で4/5の体、魚トークン2体、4点回復、1ドローのうち条件を満たしたものをすべて出す。2月に落ちる

## 赤単対策型のSBプラン（すべて未検証）

| 相手 | IN | OUT | ねらい |
|---|---|---|---|
| 赤単アグロ、イゼット・アグロ | 火の技の修行4、ベーザ2、瞬間凍結（Flashfreeze）2 | フラッシュバック（Flashback）2、力を一つに（Together as One）2、星間航路の助言（Consult the Star Charts）2、ジェスカイの啓示（Jeskai Revelation）2 | 軽い除去で序盤を1対1交換し、ベーザかジェスカイの啓示で逆転する |
| 緑単上陸 | 火の技の修行4、瞬間凍結2、審判の日（Day of Judgment）2 | 呪文嵌め（Spell Snare）3、フラッシュバック2、力を一つに2、星間航路の助言1 | マナクリーチャーと1〜2マナのクリーチャーを除去し、残りを審判の日で除去する |
| アゾリウス・モモ | 火の技の修行4、審判の日2 | フラッシュバック2、力を一つに2、呪文嵌め2 | 空飛ぶ友だち、モモ（Momo, Friendly Flier）を1マナで除去する |
| セレズニア・ミケランジェロ | 火の技の修行4、審判の日2、瞬間凍結2 | フラッシュバック2、力を一つに2、呪文嵌め2、星間航路の助言2 | ミケランジェロとマナクリーチャーを除去し、審判の日で盤面を空にする |
| ジャンド・サクリファイス | 瞬間凍結2、火の技の修行2、戦略的裏切り（Strategic Betrayal）2 | 審判の日2、フラッシュバック2、力を一つに2 | 2マナのクリーチャーを打ち消すか除去し、墓地を追放する |
| リアニメイト | 戦略的裏切り2、否認（Negate）2 | 炎魔法2、審判の日2 | 墓地を追放し、除去とドローで長期戦にする |
| 4色コントロール、アゾリウス・コントロール | 否認2、雷神、ソー（Thor, God of Thunder）1 | 審判の日2、炎魔法1 | ジェスカイの啓示を打ち消す。相手が除去を抜いていればソーで攻撃する |

## 赤単アグロ戦のプレイ（仮説）

- 陽背骨のオオヤマネコは、出たときに基本でない土地の枚数だけダメージを与える。土地26枚のうち24枚が基本でないので、4ターン目に4点前後を受ける。瞬間凍結と喝破（No More Lies）は、このカードのために残す
- 火の技の修行は、キッカーで5点を与えられるので、終盤は5/4の陽背骨のオオヤマネコも除去できる
- 蒸気孔（Steam Vents）などのショックランドは、1ターン目に使う呪文がなければタップインで出し、ライフを残す

## 2027-02-02のローテーション

優勝リストで落ちるのは、喝破3、グルームレイクの境界2、サイドのOutrageous Robbery 1の計6枚。赤単対策型で落ちるのはメインの喝破3、グルームレイクの境界（Gloomlake Verge）2と、サイドのベーザ2の計7枚。

- 喝破の代わりの候補: 対抗刻彫（Countersculpt）、我らは断じて許さぬ！（We Say Thee Nay!）
- ベーザの代わりの候補: 絶望的批評（Terminal Criticism）。{1}{B}のインスタントで、青か赤のクリーチャーを破壊し1点回復する。モモの量子の謎かけ屋（Quantum Riddler）も破壊できる

## 必要なカード

優勝リストで2月以降も残る分は神話レア7（ジェスカイの啓示4、Emeritus of Ideation 2、ソー1）、レア36。以下は赤単対策型の枚数。

2月以降も残る分は神話レア5（ジェスカイの啓示4、ソー1）、レア36、アンコモン19、コモン6。落ちる分は喝破3、グルームレイクの境界2、ベーザ2（神話レア）。蒸気孔のうち2枚は、Archfiend Alterationのリストに入っている。

## 続けるかの判断

ランク戦のBo3で20マッチ使い、赤いデッキに当たった割合と、赤いデッキとの勝敗を記録する。20マッチの間はリストを変えない。赤いデッキが4マッチ以上で、そのうち1勝以下なら、別のデッキに替えるかを相談する。20マッチでは勝率の幅が±20ポイントほどあるので、全体の勝率は目安として扱う。

## 優勝リストの戦績（2026-12-29から、Arena）

| Match # | 相手 | 結果 | 内容（ユーザーの報告） |
|---|---|---|---|
| #124 | ディミーア・リアニメイト | 2-0 勝ち | 未報告 |
| #125 | アゾリウス・コントロール | 2-1 勝ち（負け、勝ち、勝ち） | G1は重い呪文を確定打ち消しで打ち消され、1/1のままのトークンに攻撃されて負けた |
| #126 | 緑単上陸 | 0-2 負け | G1は除去が足りなかった。G2は審判の日を2枚引いたが、マナフラッドで負けた |
| #127 | ボロス・トークン（魔の宇宙病入り） | 2-0 勝ち | 耐えていたら勝った。1/1を2体出す土地と魔の宇宙病を見た。土地はカードテキストからDalkovan Encampmentと推定した |

合計3勝1敗。赤いデッキ1回（1勝）、モモ0回、ディスカード系0回。2026-12-30に、ユーザーがしばらく優勝リストを調整せずに使うと決めた。#124〜#127はすべて優勝リストで対戦した。

緑単上陸のG2の盤面（スクリーンショット）: 自分は土地12枚と発見の石板2枚を引き、呪文は6枚だった。この75枚で20枚中14枚以上が土地か発見の石板になる確率は約3%（計算）で、分散による負けに分類する。相手の場には、クリーチャー3体のほかに、土のベンダーの位に至る（Earthbender Ascension）が2枚あった。クエスト・カウンターは12個と7個だった。

## 緑単上陸への調整案（2026-12-29、仮説、未検証）

- サイドの瞬間凍結を2枚から4枚に増やす案。抜くのはOutrageous Robbery 1とEmeritus of Ideation 1。緑単上陸（MTGpileで20勝32敗）と赤単アグロ（7勝16敗）の両方に入れられる
- 瞬間凍結を後手の3ターン目までに引く確率は、2枚で31%、4枚で53%（60枚から10枚を引く計算）
- 審判の日では、エンチャントの土のベンダーの位に至るが残る。土の技でクリーチャーになった土地は、破壊されてもタップ状態で戻り、上陸を誘発する

```
4 Flashfreeze
2 Day of Judgment
2 Negate
2 Spell Snare
2 Strategic Betrayal
1 Emeritus of Ideation
1 Fire Magic
1 Thor, God of Thunder
```

IN: 瞬間凍結4、審判の日2、戦略的裏切り2。OUT: 呪文嵌め1、フラッシュバック2、Twinned Vision 2、力を一つに2、星間航路の助言1。

- 瞬間凍結、喝破、不可避の敗北は、土のベンダーの位に至ると氷耕しの探検家（Icetill Explorer）に優先して使う
- 戦略的裏切りは相手の墓地も追放するので、氷耕しの探検家が墓地の寓話の小道（Fabled Passage）を繰り返しプレイするのを止める

## アゾリウス・コントロールのJace's Machinationsへの対応（2026-12-29、カードテキストに基づく仮説）

- 採用枚数: 12月のMTGOのアゾリウス・コントロール29デッキのうち28デッキがメインに入れ、平均2.8枚。3枚入っていれば、1枚以上引く確率は12枚見た時点で49%、14枚で56%
- 効果: 3マナのインスタント。忠誠度8のジェイス・トークン（-1で諜報1、-3で1ドロー）を作り、そのターンは自分のジェイスの忠誠度能力をインスタントのタイミングで起動できる。同じパーマネントの忠誠度能力は1ターンに1回だけ（Scryfallの裁定）
- 忠誠度は、The Theorist, Jace Beleren（以下、理論家ジェイス）には乗らない。トークンだけに乗る（Scryfallの裁定）
- 理論家ジェイスがいないときは、打ち消しを使わない。理論家ジェイスの忠誠度が6以上で、相手が3マナを出せるときは、自分のターンに-6（3ドローし、手札の枚数だけ全クリーチャーに+1/+1カウンター）を起動されることを想定する
- 打ち消しと不可避の敗北は、理論家ジェイスに優先して使う

## 相手ごとの最も強い動き（2026-12-30、カードテキストから計算。頻度は未計算）

| 相手 | 動き | 止めるカード |
|---|---|---|
| アゾリウス・モモ | 1ターン目モモ、2ターン目にバネ葉の太鼓から大空の賢人とそのコピー、3ターン目に練習を積んだ攻撃で飛行11点 | 1ターン目のモモに炎魔法。並んだら審判の日 |
| 赤単アグロ | 2ターン目に魔の宇宙病、3ターン目にカーク船長と士官トークンが速攻で7点 | カーク船長に喝破か瞬間凍結、焼きつけ |
| 緑単上陸 | 3ターン目に苔生まれのハイドラ、4ターン目に強靭形態の調和者をワープして寓話の小道で12点トランプル | ハイドラが1/1のうちに炎魔法で除去（相手の4ターン目の土地が出る前） |
| ジャンド・サクリファイス | 2ターン目までに宝物2個、3ターン目に生体工学の専門家。以後は宝物1個につき3点 | 専門家に焼きつけか呪文嵌め |
| ディミーア・リアニメイト | 2ターン目に欺瞞を想起、4ターン目にスーペリア・スパイダーマンで欺瞞をコピー（青青黒黒なら手札破壊とバウンスの両方） | スーペリアに喝破。サイド後は戦略的裏切り |
| アゾリウス・コントロール | 4ターン目に理論家ジェイス。毎ターン追加の1ドローと1/1トークン | ジェイスに喝破か不可避の敗北。トークンに炎魔法 |
| 4色コントロール（ミラー） | 3ターン目に発見の石板、5ターン目にジェスカイの啓示 | 石板を喝破で打ち消す |
