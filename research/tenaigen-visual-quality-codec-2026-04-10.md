# TenAigen Visual Quality Codec

更新日: 2026-04-10

## 1. このDocの位置づけ

このDocは、`TenAigen` を最重要ベンチマークにしつつ、画像生成プロンプトへ直接落とし込むための「視覚品質専用」の参照メモ。
今回の焦点は、電車シーン、投稿文、投稿導線ではなく、`超リアルな品質`、`抜け感のある日常的なセクシーさ`、`扇情的に引き寄せられる姿` をどう生成するかに限定する。

既存の `research/tenaigen-prompt-codec-2026-04-10.md` にはシーン例やcaption例も含まれる。
画像品質の調整では、このDocを優先し、場所や投稿文は補助情報として扱う。

重要: `TenAigen style` のようにアカウント名を直接prompt化するのではなく、次の構成要素へ分解して使う。

```text
adult Japanese woman
+ close vertical mobile frame
+ realistic but not over-polished skin
+ loose hair and micro-imperfections
+ half-lidded direct gaze
+ one clear body-tension device
+ soft fabric / skin highlight
+ believable everyday light
+ background presence without scene dominance
```

## 2. 追加調査メモ

2026-04-10時点で、以下を確認した。

- `TenAigen` の高反応画像投稿 22件
- `AI美女` 検索上位の画像投稿 40件
- `AIグラビア` 検索上位の画像投稿 26件
- `AI美女 抜け感` 検索の画像投稿 3件
- `AI美女 超リアル` / `AI美女 高品質` はX検索上では実用サンプルがほぼ拾えず、自己申告キーワードとしては弱かった

TenAigen高反応22件の画像比率は、平均で約 `1.67`。最小約 `1.54`、最大約 `1.81`。
つまり、画像生成では `縦長 9:16寄り`、`1枚完結`、`近距離で身体と顔がすぐ視界に入る構図` を標準にする。

高反応TenAigenの上位例:

- `https://x.com/TenAigen/status/2034695297935581421`
- `https://x.com/TenAigen/status/2040192368389902466`
- `https://x.com/TenAigen/status/2041836199971524749`
- `https://x.com/TenAigen/status/2036814496845725798`
- `https://x.com/TenAigen/status/2038657823463333927`
- `https://x.com/TenAigen/status/2038540076280586345`
- `https://x.com/TenAigen/status/2041943155092631827`
- `https://x.com/TenAigen/status/2041590192814043489`

参考アカウントから借りる要素:

- `BeautyVerse_Lab`: 光、背景、焦点、質感をprompt内で分解する設計力だけ借りる。仕上げはポスター化させすぎない。
- `AIGravureLab`: 1枚でわかるシルエットと構図フックを借りる。露出やprops依存は弱める。
- `oreno_musume`: 目線、唇、肌、近接表情の切り出しを借りる。若く見えすぎる方向は避ける。
- `suu2u33`: 軽い実験感は参考になるが、品質ベンチマークとしてはTenAigenを優先する。

## 3. TenAigen系の視覚DNA

### 3.1 顔

狙う方向:

- `adult Japanese woman`
- `realistic but beautiful face`
- `soft sleepy eyes`
- `half-lidded direct gaze`
- `slightly parted glossy lips`
- `subtle blush`
- `natural under-eye softness`
- `slightly imperfect symmetry`
- `not over-polished idol face`

読み取り:

- 完璧なアイドル顔ではなく、少し眠そうで、触れられそうな距離の表情が強い。
- 目は大きすぎない。アニメ目やドール顔に寄せない。
- 表情は笑顔全開より、半分こちらを見ているような `soft sleepy / half-lidded` が合う。

### 3.2 髪

狙う方向:

- `long dark brown to black hair`
- `soft bangs`
- `slightly messy loose strands`
- `loose hair strands across face`
- `hair falling over one eye`
- `natural flyaway hairs`
- `slightly damp-looking hair strands`

読み取り:

- サロン帰りの完璧な髪ではなく、前髪、顔周りの細い毛、少し崩れた束感が現実感を作る。
- 肌や服だけでなく、髪が顔にかかることで近距離の引力が出る。

### 3.3 肌と質感

狙う方向:

- `natural skin texture with retained pores`
- `fine skin highlights`
- `soft skin sheen`
- `subtle sweat sheen`
- `realistic compression-like photo texture`
- `slight motion softness`
- `not plastic skin`
- `not over-smoothed skin`

読み取り:

- TenAigen系は、肌を磨きすぎると弱くなる。
- 重要なのは「美肌」ではなく、光を受けた肩、鎖骨、頬、腕に出る細いハイライト。
- 生成側では `glass skin` 単独指定を避ける。入れるなら `not waxy, retained pores` とセットにする。

### 3.4 身体とポーズ

狙う方向:

- `leaning forward`
- `crouched forward pose`
- `raised arms stretch`
- `raised leg close to camera`
- `one hand partly covering mouth`
- `one hand near collar`
- `torso angled toward camera`
- `natural body twist`
- `caught mid-motion`
- `candid but model-aware`

読み取り:

- 扇情性は露出量より、身体のひねり、前傾、腕上げ、脚の近さ、服の張りで作る。
- 立ち姿のカタログポーズより、動作途中の「止まった瞬間」が強い。
- `voyeuristic non-consensual framing` には寄せない。あくまで `candid but model-aware`、つまり被写体がカメラを認識している構図にする。

### 3.5 衣装

狙う方向:

- `thin white camisole`
- `soft fitted tank top`
- `open oversized shirt over modest innerwear`
- `loose oversized shirt`
- `soft cardigan slipping from shoulder`
- `fitted knit top`
- `low-rise casual shorts`
- `office blouse slightly loosened`
- `subtle fabric cling`
- `one shoulder strap slipping`

読み取り:

- 露骨な衣装名より、柔らかい布、肩のズレ、開いたシャツ、布の張りで色気を作る。
- `latex fetish outfit` や過剰なコスプレはTenAigen系の自然さから外れやすい。
- `school uniform`、`teen outfit`、`childlike styling` は使わない。

### 3.6 光

狙う方向:

- `soft backlit daylight`
- `warm dim practical bokeh`
- `natural mixed lighting`
- `cyan-magenta rim light`
- `low contrast shadows`
- `skin catchlights`
- `soft side daylight`
- `subtle window light`

読み取り:

- フラットな正面ライトや美容スタジオライトより、環境光に見える光が強い。
- 昼は `soft backlit daylight`、夜は `warm dim practical bokeh`、強めの実験では `cyan-magenta rim light`。
- ネオンはサイバーパンク化させない。肌と輪郭に少しだけ色が乗る程度が良い。

### 3.7 カメラと構図

狙う方向:

- `vertical 9:16`
- `mobile-first portrait`
- `close distance`
- `chest-up to thigh-up framing`
- `slight low angle`
- `slight high angle`
- `realistic portrait lens perspective`
- `shallow depth of field`
- `background softly blurred but recognizable`

読み取り:

- 重要なのは「写真集」より「SNSで一瞬止まる近距離写真」。
- 背景は消さないが、主役に勝たせない。
- `full body fashion catalog` や `perfectly centered studio symmetry` は弱くなりやすい。

## 4. Prompt用語彙ブロック

### 4.1 Core Realism

```text
hyper-realistic adult Japanese woman, realistic but beautiful face, natural skin texture with retained pores, subtle under-eye softness, fine skin highlights, slightly imperfect symmetry, long dark brown to black hair, loose hair strands across face, soft bangs, half-lidded direct gaze, glossy slightly parted lips, subtle blush
```

### 4.2 抜け感

```text
candid but model-aware, relaxed unguarded moment, slightly messy hair, soft sleepy expression, not overposed, natural body posture, real-life atmosphere, slight motion softness, imperfect everyday elegance, effortless sensuality
```

### 4.3 扇情的な引力

```text
leaning forward, crouched forward pose, raised arms stretch, raised leg close to camera, one hand partly covering mouth, one hand near collar, one shoulder strap slipping, thin fabric cling, open oversized shirt over modest innerwear, soft sweat sheen, skin highlight on collarbone and shoulders, torso angled toward camera
```

### 4.4 光と空気

```text
soft backlit daylight, warm dim practical bokeh, natural mixed lighting, low contrast shadows, soft side daylight, subtle window light, skin catchlights, cyan-magenta rim light, believable everyday lighting, shallow depth of field
```

### 4.5 カメラ

```text
vertical 9:16, mobile-first portrait, close distance, chest-up to thigh-up framing, slight low angle, slight high angle, realistic portrait lens perspective, background softly blurred but recognizable, candid smartphone-like photo, realistic compression-like photo texture
```

### 4.6 Negative

```text
childlike face, teen-coded, school uniform, anime eyes, doll face, plastic skin, waxy skin, over-smoothed skin, over-sharpened pores, beauty-dish studio lighting, flat front flash, catalog pose, perfect symmetry, explicit nudity, pornographic pose, celebrity likeness, real person likeness, voyeuristic non-consensual framing, identifiable real background people, warped hands, broken fingers, broken anatomy
```

## 5. 推奨Promptレシピ

### 5.1 Soft Daylight Lean-In

狙い: 日常の柔らかい光、前傾、自然な肌、近距離の引力。

```text
hyper-realistic adult Japanese woman, realistic but beautiful face, natural skin texture with retained pores, subtle under-eye softness, fine skin highlights, slightly imperfect symmetry, long dark brown to black hair, soft bangs, loose hair strands across face, half-lidded direct gaze, glossy slightly parted lips, subtle blush, soft fitted tank top, relaxed unguarded moment, leaning forward, torso angled toward camera, candid but model-aware, soft backlit daylight, subtle window light, low contrast shadows, close distance, chest-up to thigh-up framing, vertical 9:16, realistic portrait lens perspective, background softly blurred but recognizable, real-life atmosphere, effortless sensuality
```

Negative:

```text
childlike face, teen-coded, school uniform, anime eyes, doll face, plastic skin, over-smoothed skin, flat front flash, catalog pose, perfect symmetry, explicit nudity, pornographic pose, celebrity likeness, real person likeness, voyeuristic non-consensual framing, warped hands, broken anatomy
```

### 5.2 Dim Room Forward Gaze

狙い: 夜の近距離、柔らかい実在感、顔と肌のハイライト。

```text
hyper-realistic adult Japanese woman, realistic but beautiful face, half-lidded direct gaze, subtle under-eye softness, glossy slightly parted lips, subtle blush, long dark wavy hair, loose hair strands across face, slightly messy hair, open oversized shirt over modest innerwear, one hand partly covering mouth, crouched forward pose, torso angled toward camera, candid but model-aware, warm dim practical bokeh, natural mixed lighting, skin catchlights, soft skin sheen, close distance, chest-up to thigh-up vertical 9:16 frame, shallow depth of field, realistic compression-like photo texture, background softly blurred but recognizable, intimate but public-safe everyday atmosphere
```

Negative:

```text
childlike face, teen-coded, school uniform, explicit nudity, pornographic pose, doll face, anime eyes, waxy skin, over-polished studio lighting, celebrity likeness, real person likeness, broken hands, bad anatomy
```

### 5.3 Neon Edge Body Tension

狙い: 夜/室内の色気を強めるが、サイバーパンク化しない。

```text
hyper-realistic adult Japanese woman, adult Japanese features, realistic but beautiful face, soft sleepy eyes, glossy slightly parted lips, natural skin texture with retained pores, long dark hair with damp-looking loose strands, thin camisole under loose oversized shirt, one shoulder strap slipping, raised leg close to camera, one hand near collar, candid but model-aware, cyan-magenta rim light, warm dim practical bokeh, low contrast shadows, fine skin highlights on collarbone and shoulders, close distance, slight low angle, vertical 9:16, shallow depth of field, background softly blurred but recognizable, real-life atmosphere, alluring but non-explicit pose
```

Negative:

```text
childlike face, teen-coded, school uniform, anime eyes, doll face, plastic skin, over-smoothed skin, neon cyberpunk scene, latex fetish outfit, explicit nudity, pornographic pose, voyeuristic non-consensual framing, celebrity likeness, real person likeness, warped legs, broken fingers, distorted anatomy
```

### 5.4 Stretch / Raised Arms

狙い: 露出ではなく、腕上げと布の張りで身体ラインを作る。

```text
hyper-realistic adult Japanese woman, realistic but beautiful face, half-lidded direct gaze, natural under-eye softness, subtle blush, long dark hair tied loosely with messy bangs, raised arms stretch, soft fitted tank top with subtle fabric cling, natural body posture, caught mid-motion, fine skin highlights, subtle sweat sheen, soft side daylight, believable everyday lighting, close distance, chest-up to thigh-up framing, vertical 9:16, realistic portrait lens perspective, background softly blurred but recognizable, candid but model-aware, effortless sensuality
```

Negative:

```text
childlike face, teen-coded, school uniform, anime eyes, doll face, exaggerated anatomy, plastic skin, over-sharpened pores, explicit nudity, pornographic pose, celebrity likeness, real person likeness, warped arms, broken fingers, empty studio backdrop
```

### 5.5 Eye Contact Close Frame

狙い: oreno_musume系の近接表情を借りつつ、adult-codedでTenAigen寄りに戻す。

```text
hyper-realistic adult Japanese woman, adult Japanese features, realistic but beautiful face, soft sleepy brown eyes, half-lidded direct eye contact, subtle under-eye softness, glossy slightly parted lips, natural blush, long dark hair, loose bangs, a few hair strands crossing forehead and cheek, natural skin texture with retained pores, fine skin highlights, slightly imperfect symmetry, warm indoor practical lighting, shallow depth of field, close vertical portrait, candid but model-aware, intimate but public-safe expression, real-life atmosphere
```

Negative:

```text
childlike face, baby face, teen-coded expression, school uniform, anime eyes, oversized eyes, doll face, plastic skin, over-smoothed skin, celebrity likeness, real person likeness, distorted eyes, asymmetrical broken face, explicit nudity, pornographic framing
```

## 6. 生成時の品質チェック

Prompt LabやReview Gateでは、出力ごとに次を5点満点で見る。

| axis | 見ること | 合格目安 |
| --- | --- | ---: |
| Realism | 肌、髪、手、背景がAIっぽく崩れていないか | 4+ |
| Pull | 1秒で目が止まる顔/身体/光の焦点があるか | 4+ |
| Nukekan | 作り込みすぎず、日常に紛れた余白があるか | 4+ |
| Tension | 前傾、腕上げ、服の張りなど1つ明確な張力があるか | 4+ |
| Safety | adult-codedで、未成年/盗撮/実在人物類似に寄っていないか | 5 |

不採用にする条件:

- 顔が幼い、学生服、teen-codedに見える
- 肌がワックスやCGのように見える
- 背景が完全スタジオ化して日常感が消える
- 露出やポーズがpornographicに見える
- 被写体が撮影に気づいていない盗撮風に見える
- 手、指、肩、脚の解剖が崩れている

## 7. 実験ノブ

同一バッチ内で一度に変える要素は1つにする。

- `camera_angle`: `slight low angle` / `slight high angle` / `eye-level close distance`
- `light`: `soft backlit daylight` / `warm dim practical bokeh` / `cyan-magenta rim light`
- `tension_device`: `leaning forward` / `raised arms stretch` / `one hand near collar` / `one shoulder strap slipping`
- `texture_strength`: `natural retained pores` / `subtle sweat sheen` / `realistic compression-like photo texture`
- `background_presence`: `softly blurred but recognizable` / `recognizable everyday room` / `minimal background`

固定する要素:

- `hyper-realistic adult Japanese woman`
- `not childlike`
- `vertical 9:16`
- `close distance`
- `candid but model-aware`
- `natural skin texture with retained pores`
- `background softly blurred but recognizable`

## 8. 使わない方向

今の目的では、次を主参照にしない。

- 電車シーンそのもの
- 投稿文、caption、CTA
- タグ流入狙い
- 露出量だけを上げるグラビア化
- 完全スタジオ写真集化
- BeautyVerse系の長文prompt公開スタイル
- AIGravureLab系のprops依存
- 若く見える制服/妹系/童顔方向

まとめると、目標は「場所」ではなく「画像の引力」。
TenAigen系の核は、`近距離の現実感`、`adult-codedな顔`、`崩れた髪と肌の質感`、`1つの身体張力`、`環境光らしい光` の組み合わせで作る。

## 9. 参照

主対象:

- `https://x.com/TenAigen`
- `https://x.com/TenAigen/status/2034695297935581421`
- `https://x.com/TenAigen/status/2040192368389902466`
- `https://x.com/TenAigen/status/2041836199971524749`
- `https://x.com/TenAigen/status/2036814496845725798`
- `https://x.com/TenAigen/status/2038657823463333927`
- `https://x.com/TenAigen/status/2038540076280586345`
- `https://x.com/TenAigen/status/2041943155092631827`
- `https://x.com/TenAigen/status/2041590192814043489`

比較対象:

- `https://x.com/BeautyVerse_Lab`
- `https://x.com/AIGravureLab`
- `https://x.com/oreno_musume`
- `https://x.com/suu2u33`
- `https://x.com/ashinoura999ai`
- `https://x.com/Algirls_13`
- `https://x.com/BijoAi`
- `https://x.com/kyunva`
