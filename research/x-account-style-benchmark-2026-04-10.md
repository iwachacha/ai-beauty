# X Account Style Benchmark

更新日: 2026-04-10

## 1. 目的

このメモは、`TenAigen` を最重要ベンチマークとして、近い強さを持つ周辺アカウントの投稿画像を比較し、今後の prompt 設計と投稿企画に使える reference へ落とし込むためのもの。

主眼は次の 3 つ。

- 何が `TenAigen` を強く見せているのかを言語化する
- 近いアカウントの長所を分解して、どこを借りるべきかを整理する
- Prompt 設計に流し込めるモジュールへ変換する

## 2. 調査範囲

調査日は 2026-04-10。主な対象は次の 5 アカウント。

- `https://x.com/TenAigen`
- `https://x.com/BeautyVerse_Lab`
- `https://x.com/AIGravureLab`
- `https://x.com/oreno_musume`
- `https://x.com/suu2u33`

参照方法:

- 各プロフィールの follower 規模とプロフィール方針を確認
- 各アカウントの画像付き投稿を取得
- 直近画像投稿の定量を比較
- `TenAigen` は代表画像を 4 枚、他は比較用に 1-2 枚ずつ目視確認

サンプル数:

- `TenAigen`: 画像投稿 20 本
- `BeautyVerse_Lab`: 画像投稿 15 本
- `AIGravureLab`: 画像投稿 15 本
- `oreno_musume`: 画像/動画付き投稿 15 本
- `suu2u33`: 画像投稿 15 本

## 3. 結論

`TenAigen` の強さは、単に「美女が綺麗」だからではない。強いのは `現実にありそうな状況` と `ありえないほど都合の良い露出/距離感` が同時に成立している点。

特に重要なのは次の 5 点。

- 1 枚完結の縦長画像で、視線誘導が非常に速い
- 生活感のある背景を残し、完全スタジオ感を避けている
- 顔はかなり可愛いが、BeautyVerse 系ほど整いすぎず、少し「生っぽい」
- 衣装の露出ではなく `状況事故` と `身体のひねり` で色気を作る
- キャプションが極端に短く、説明ではなく `状況のスイッチ` だけを押している

目指すべき方向は `BeautyVerse の技術分析力` ではなく、`TenAigen の状況喚起力`。
ただし prompt の分解精度は `BeautyVerse_Lab` から借り、尖った構図と表情の発火点は `AIGravureLab` と `oreno_musume` から借りるのが良い。

## 4. 定量スナップショット

プロフィール規模。取得日はいずれも 2026-04-10。

| account | followers | notes |
| --- | ---: | --- |
| `TenAigen` | 76,371 | 最重要ベンチマーク |
| `BeautyVerse_Lab` | 15,349 | SFW 明示、prompt 共有型 |
| `AIGravureLab` | 15,233 | 多シチュ運用、Fanvue 導線あり |
| `oreno_musume` | 31,849 | prompt/note 導線が強い |
| `suu2u33` | 968 | 小規模だが tool 実験の参考になる |

直近画像投稿サンプルの定量比較。

| account | median likes | median views | median bookmarks | avg image ratio | median caption length |
| --- | ---: | ---: | ---: | ---: | ---: |
| `TenAigen` | 1,265 | 16,357 | 144 | 1.635 | 24 |
| `BeautyVerse_Lab` | 91 | 11,436 | 34 | 1.451 | 162 |
| `AIGravureLab` | 251 | 7,298 | 26 | 1.784 | 22 |
| `oreno_musume` | 59 | 8,700 | 20 | 1.553 | 120 |
| `suu2u33` | 9 | 953 | 1 | 1.320 | 38 |

読み取り:

- `TenAigen` は `短文` と `縦長 1 枚` の組み合わせで突出
- `BeautyVerse_Lab` は長文説明が多く、技術参考としては優秀だが、欲望アカウントとしての即効性は弱い
- `AIGravureLab` は極端な縦長率が高く、シチュ/フェチの単発フックが強い
- `oreno_musume` は画像より `企画文 + TIPS` で価値を作る比重が大きい

## 5. `TenAigen` の画像分析

### 5.1 何が強いか

`TenAigen` の画像は「高級グラビア」より `遭遇感のあるエロい現実改変` に寄っている。

強さの源泉:

- 電車、ジム、夜部屋、何気ない室内など、場所が一瞬で分かる
- 服が薄い、ずれる、張る、濡れる、食い込むなど、素材で tension を作る
- 顔は真正面か準正面で、カメラと目が合いやすい
- 体はまっすぐ立たず、少し縮こまる、ひねる、前傾する、腕を上げる
- 露出より `気まずい距離` が先に来る

### 5.2 代表サンプルから見える型

#### A. 通勤/公共空間 lucky-sukebe 型

参考:

- `https://x.com/TenAigen/status/2041836199971524749`

観察:

- 満員電車という非常に強い現実背景
- 白い薄手トップス、ストラップ落ち、ローライズ気味の下半身で事故感がある
- 顔は脱力気味、少し酔っているような半開き感
- 周囲の一般人が写ることで「本当にそこにいそう」が成立

Prompt に落とすときの核:

- `crowded commuter train interior`
- `fluorescent practical lighting`
- `thin white camisole slipping off one shoulder`
- `awkward body twist`
- `slightly sleepy direct gaze`
- `real Tokyo commute atmosphere`

#### B. 夜部屋/私的空間 intimacy 型

参考:

- `https://x.com/TenAigen/status/2038657823463333927`

観察:

- 暗い背景、暖かいボケ、開いたシャツ、ランジェリー
- 手で顔の一部を隠し、全部は見せない
- しゃがみ気味の前傾で、胸と顔の両方に視線が流れる
- 露骨というより「夜の距離の近さ」が主役

Prompt に落とすときの核:

- `dim warm room lighting`
- `open shirt over lace bra`
- `crouched forward pose`
- `one hand partly covering face`
- `night intimacy`
- `soft bokeh practicals`

#### C. 運動/汗/ストレッチ型

参考:

- `https://x.com/TenAigen/status/2038540076280586345`

観察:

- ジムらしき背景、腕上げ、脇見せ、湿った白トップス
- 明るい昼光とハイライトで肌が発光して見える
- 目線は強いが、表情は無表情寄り
- 動きの途中を止めたような姿勢が「見てしまった感」を作る

Prompt に落とすときの核:

- `bright gym daylight`
- `raised arms stretch pose`
- `thin damp white top`
- `soft sweat sheen`
- `caught mid-stretch`
- `subtle fitness background blur`

#### D. 低角度フェチ寄せ型

参考:

- `https://x.com/TenAigen/status/2041590192814043489`

観察:

- 足先を大きく前に出す低角度
- 黒衣装と桃色ライトでやや作り物寄り
- かなりフェチ寄りだが、顔の支配力は維持されている

示唆:

- これは main の中心ではなく `alt の実験枠`
- `TenAigen` の本丸は、ここまで強いフェチではなく `日常背景 + 事故っぽい色気`

### 5.3 `TenAigen` の visual DNA

顔:

- 黒髪または濃い茶髪
- 目は大きいが BeautyVerse ほど完璧ではなく、少し眠そう
- リップは濡れ感がある
- チークはうっすら赤み
- 顔にかかる細い毛束が多い

肌:

- つるつる完璧肌ではなく、少しだけ生っぽい
- ただし毛穴を強く出しすぎず、SNS で映える滑らかさは保つ
- 白飛びは避けるが、ハイライトは強め

髪:

- ロング中心
- ストレートか緩いウェーブ
- 前髪ありの比率が高い
- 濡れ束、乱れ毛、顔かかりで距離感を作る

体:

- スレンダー寄りだが胸と腰のメリハリは強い
- ボディラインは `姿勢` で作り、筋肉表現は軽め
- 脚は縦長に見せるが不自然な脚長にはしない

カメラ:

- 縦長 9:16 に近い比率
- 近距離 chest-up から thigh-up が中心
- 軽いローアングルや body twist が多い
- 明確な単焦点ライクだが、スマホの遭遇感も残る

光:

- 公共空間では蛍光灯や車内灯
- 夜は暖色 practical
- 昼はやわらかい逆光またはサイド光
- 露骨なスタジオライティングは避ける

背景:

- 完全に溶かしすぎない
- 何の場所か一目で分かる程度に残す
- 背景が「現実感の証拠」になっている

## 6. 他アカウントから借りるべきもの

### 6.1 `BeautyVerse_Lab`

参考:

- `https://x.com/BeautyVerse_Lab/status/2039474271513432421`
- `https://x.com/BeautyVerse_Lab/status/2040089621607182362`

長所:

- 光、背景、視線、レンズ、質感を言葉へ分解する能力が高い
- 夕景、月光、植物、ブラインド影など、`環境光の名前` が明確
- prompt の構造が整理されている

弱点:

- 顔が整いすぎてポスター寄り
- 生活感より完成度が前に出る
- キャプションが長く、欲望アカウントの即効性は弱い

借りるべき要素:

- lighting block の記述粒度
- background block の整理
- `focal point / environmental lighting / background design` の三分割

### 6.2 `AIGravureLab`

参考:

- `https://x.com/AIGravureLab/status/2038073663233327443`
- `https://x.com/AIGravureLab/status/2037690947316887618`

長所:

- シチュエーションの hook が速い
- フルボディ寄りで分かりやすい
- 比率がかなり縦長で、モバイルで目に入りやすい
- 一発ネタの強さがある

弱点:

- 露出と props に頼る比率が高い
- キャラ蓄積より単発消費向き
- 露骨に寄りすぎると Ten 系の「引き寄せられる自然さ」から離れる

借りるべき要素:

- scenario library の広さ
- 単発 hook の作り方
- 全身で分かる一撃性

### 6.3 `oreno_musume`

参考:

- `https://x.com/oreno_musume/status/2037707165646090720`
- `https://x.com/oreno_musume/status/2041547513053036602`

長所:

- 顔アップ、眼差し、頬、口元など `局所表情` の切り取りが強い
- 画像だけでなく `どう攻めたか` の naming が上手い
- `extreme close up` の使い方が明快

弱点:

- 投稿文が長めで、main 運用にそのままは使いづらい
- 一部 youthful な印象が強くなりやすい

借りるべき要素:

- 表情系 prompt token
- close-up の焦点設計
- `弱点 / 攻略法 / TIPS` のような企画言語

### 6.4 `suu2u33`

参考:

- `https://x.com/suu2u33/status/2040728320871157816`

長所:

- tool 実験の速度
- モバイル完結の軽さ

弱点:

- 品質と一貫性はベンチマーク層に届いていない

借りるべき要素:

- tool ごとの差分をすばやく試す姿勢

## 7. Prompt 設計へ落とす

### 7.1 目指す prompt の骨格

`TenAigen` 寄りにしたい場合、prompt は次の 6 層で考える。

1. `character realism`
2. `situation anchor`
3. `body tension`
4. `camera distance / angle`
5. `lighting anchor`
6. `texture + micro-imperfection`

### 7.2 ベースモジュール

#### Character realism block

使いたい方向:

- adult Japanese woman
- long dark hair
- soft sleepy eyes
- glossy lips
- subtle blush
- realistic skin with retained pores
- slight hair strands across face

避けたい方向:

- doll face
- over-symmetrical idol face
- anime eyes
- glass skin only
- teen-coded innocence

#### Situation anchor block

強い順で候補:

- crowded commuter train
- after-hours office
- apartment night room
- bright gym corner
- hallway mirror
- cafe window seat

重要:

- 背景は `ぼかす` のではなく `何の場所かだけ分かる` 程度に残す

#### Body tension block

よく効くもの:

- one shoulder strap slipping
- awkward body twist
- raised arms stretch
- leaning slightly forward
- knees together with torso angled
- hand near hem or collar
- crouched pose with direct gaze

#### Camera block

推奨:

- vertical 9:16
- chest-up to thigh-up
- eye-level or slight low angle
- shallow depth of field
- candid smartphone realism or soft full-frame realism

避ける:

- centered studio symmetry
- catalog posing
- ultra-wide distortion unless intentional alt test

#### Lighting block

推奨:

- fluorescent train practicals
- warm room practical bokeh
- soft side daylight
- cool moonlight with blind shadow only for close-up tests

避ける:

- flat front flash
- over-polished studio beauty dish look

#### Texture block

推奨:

- realistic pores
- light moisture sheen
- fabric cling
- subtle stray hairs
- soft under-eye shadow
- fine skin highlight

避ける:

- waxy skin
- over-sharpened pores
- zero-flyaway perfect salon hair

### 7.3 すぐ使える prompt 方向性

#### Template A: Commuter Lucky Tease

```text
hyper-realistic adult Japanese woman, long dark hair with loose strands across face, slightly sleepy direct gaze, subtle blush, glossy lips, realistic smooth skin with retained pores, thin white camisole slipping off one shoulder, low-rise shorts, awkward body twist, crowded Tokyo commuter train interior, visible passengers and hanging straps, fluorescent practical lighting, candid smartphone photo realism, vertical 9:16, shallow depth of field, real atmosphere, soft lucky-sukebe tension
```

#### Template B: After-Hours Intimacy

```text
hyper-realistic adult Japanese woman, open oversized shirt over delicate bra, crouched forward pose, one hand partly covering face, long dark wavy hair, half-lidded gaze, warm dim room lighting, soft practical bokeh, realistic skin texture, subtle body sheen, intimate night mood, cinematic but believable, vertical 9:16
```

#### Template C: Gym Stretch

```text
hyper-realistic adult Japanese woman, raised arms stretch pose, damp thin white athletic top, fitted shorts, soft sweat sheen, bright gym daylight, blurred fitness equipment in background, direct gaze, toned but soft body line, realistic pores and highlights, vertical 9:16, candid mid-stretch realism
```

### 7.4 Negative prompt の考え方

```text
childlike face, teen-coded styling, school uniform, anime eyes, plastic skin, doll face, celebrity likeness, warped hands, broken fingers, broken limbs, over-symmetrical beauty shot, empty studio backdrop, harsh glamour flash, cartoon texture
```

補足:

- 参照アカウントの中には school/uniform 系があるが、これは採用しない
- 目指すべきは `adult-coded realism + situational tease`

## 8. Caption 設計への示唆

`TenAigen` は caption も非常に重要。
画像を説明せず、状況だけを一言で起動している。

よくある型:

- 挨拶 + 少し近い
- 眠い/酔った/急いでる
- 仕事終わり/残業/朝
- 一言 + 余白

方向性:

- `おはよっ`
- `おやすみ…`
- `急いでるから…`
- `さっきから目が合うね？`
- `今日も酔っ払っちゃってる`

避けるべき方向:

- 説明が長い
- prompt 公開文を main の discovery 面に持ち込む
- 露骨な click begging

## 9. 実運用への翻訳

### 9.1 Main account

目標:

- `TenAigen` 寄り
- 生活背景あり
- 短文
- 1 枚完結
- 顔と状況が主役

### 9.2 Alt account

目標:

- `AIGravureLab` と `oreno_musume` の長所を借りる
- close-up、低角度、局所表情、強い scenario をテストする
- ただし adult coding は崩さない

### 9.3 Prompt lab / internal docs

目標:

- `BeautyVerse_Lab` のように lighting / background / focal point の単位で分解する
- main の投稿本文まで長文化しない

## 10. これを真似すると弱くなるポイント

- 単に胸を大きくする
- 背景を消して studio 美人にする
- 肌を磨きすぎて人形化する
- フェチ props に頼りすぎる
- 全投稿を同じ顔アップで回す
- school / teen-coded な方向へ寄せる
- BeautyVerse の長文 prompt 公開スタイルをそのまま main に移植する

## 11. この分析から導く制作ルール

今後の prompt 設計では次を固定ルールにする。

- `adult-coded East Asian woman`
- `vertical mobile-first frame`
- `real place anchor`
- `one clear body-tension device`
- `short caption with situational spark`
- `main は現実寄り、alt は構図寄り`

最終的な理想像は `TenAigen の磁力` を軸にしつつ、`BeautyVerse_Lab の分析力`、`AIGravureLab のフック速度`、`oreno_musume の表情局所戦略` を混ぜたもの。

## 12. 主要ソース

プロフィール:

- `https://x.com/TenAigen`
- `https://x.com/BeautyVerse_Lab`
- `https://x.com/AIGravureLab`
- `https://x.com/oreno_musume`
- `https://x.com/suu2u33`

代表投稿:

- `https://x.com/TenAigen/status/2041836199971524749`
- `https://x.com/TenAigen/status/2038657823463333927`
- `https://x.com/TenAigen/status/2038540076280586345`
- `https://x.com/TenAigen/status/2041590192814043489`
- `https://x.com/BeautyVerse_Lab/status/2039474271513432421`
- `https://x.com/BeautyVerse_Lab/status/2040089621607182362`
- `https://x.com/AIGravureLab/status/2038073663233327443`
- `https://x.com/AIGravureLab/status/2037690947316887618`
- `https://x.com/oreno_musume/status/2037707165646090720`
- `https://x.com/oreno_musume/status/2041547513053036602`
- `https://x.com/suu2u33/status/2040728320871157816`

## 13. 追加深掘り

画像品質そのものの prompt 語彙への変換は、別メモ [tenaigen-visual-quality-codec-2026-04-10.md](C:/ai-beauty/research/tenaigen-visual-quality-codec-2026-04-10.md) を優先する。
シーン例やcaption寄りの補助語彙は [tenaigen-prompt-codec-2026-04-10.md](C:/ai-beauty/research/tenaigen-prompt-codec-2026-04-10.md) にまとめる。

追加調査で特に重要だった点:

- `TenAigen` の高反応投稿では `GN`, `おはよ`, `おつかれ`, `おやすみ`, `目が合う` など短い時間帯/視線トリガーが強い
- 画像比率は 1.55-1.80 付近の縦長が多く、mobile-first で見るべき
- 類似検索では `ashinoura999ai`, `Algirls_13`, `BijoAi`, `kyunva` なども伸びていたが、勝ち方は `TenAigen` と異なる
- 画像品質のpromptでは `hyper-realistic adult Japanese woman`, `natural skin texture with retained pores`, `half-lidded direct gaze`, `candid but model-aware`, `one clear body-tension device`, `vertical 9:16`, `background softly blurred but recognizable` を基本語彙として扱う
