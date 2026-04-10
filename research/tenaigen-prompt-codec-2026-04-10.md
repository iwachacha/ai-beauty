# TenAigen Prompt Codec

更新日: 2026-04-10

補足: 画像品質そのものを調整する場合は、先に `research/tenaigen-visual-quality-codec-2026-04-10.md` を読む。
このDocにはシーン例やcaption例も含まれるため、電車シーンや投稿文を主参照にしない作業では、Visual Quality Codecを優先する。

## 1. 目的

このメモは `https://x.com/TenAigen` を特に深く参照し、AI美女生成の prompt に実際に入れるべき語彙、構図、光、衣装、表情、negative を整理したもの。

重要: prompt に `TenAigen style` とだけ入れても再現性は低い。
狙うべきは、アカウント名ではなく `現実背景 + adult-coded 顔 + 事故っぽい styling + 短距離カメラ + 短文 caption` の構造を prompt 化すること。

## 2. 追加調査メモ

今回追加で見たもの:

- `TenAigen` の高反応画像投稿 22 本
- `AI美女` 検索上位の画像投稿 40 本
- `AIグラビア` 検索上位の画像投稿 40 本
- `AI美女 電車`
- `AI美女 おつかれ`
- `AI美女 目が合う`
- `AI美女 おはよ`

追加で見えた伸びている周辺候補:

- `ashinoura999ai`
- `Algirls_13`
- `BijoAi`
- `kyunva`
- `AI_bijo_jukujo`
- `Ruby_gravure_AI`

ただし、これらは `TenAigen` と同じ勝ち方ではない。多くは、グラビア感、フェチ props、癒し系 caption、またはタグ流入が強い。
このプロジェクトで主軸にするのは、引き続き `TenAigen` の `日常に紛れた強い遭遇感`。

## 3. 高反応 TenAigen から見えた再現軸

高反応上位に出やすい caption:

- `GN`
- `おはよ`
- `おつかれ`
- `おやすみ`
- `目が合うね？`
- `週末たのしも`
- `スタイルキープ`

読み取り:

- 投稿文は 1 行から 2 行で十分
- 状況説明ではなく、見る側が場面を補完する短い言葉が強い
- `夜 / 朝 / 仕事終わり / 視線が合う` の時間帯トリガーが強い
- 画像はだいたい縦長で、比率は 1.55-1.80 付近に寄る

## 4. 画像生成で狙うべき構造

### 4.1 基本式

```text
adult East Asian woman
+ realistic everyday location
+ one accidental-looking styling tension
+ close mobile-first vertical frame
+ direct or half-lidded gaze
+ believable practical lighting
+ retained skin texture and stray hair
```

### 4.2 これを prompt へ直すと

```text
hyper-realistic adult Japanese woman, ordinary Tokyo everyday setting, candid vertical smartphone-like photo, close distance, direct sleepy gaze, natural skin texture with retained pores, subtle blush, glossy lips, loose dark hair strands across face, one accidental-looking clothing tension, believable practical lighting, shallow depth of field, real-life atmosphere
```

## 5. Prompt に入れるべき語彙

### 5.1 顔

使う:

- `adult Japanese woman`
- `soft sleepy eyes`
- `half-lidded direct gaze`
- `slightly parted glossy lips`
- `subtle blush`
- `natural under-eye softness`
- `loose hair strands across face`
- `not overly symmetrical`
- `realistic but beautiful face`

避ける:

- `perfect idol face`
- `doll face`
- `anime eyes`
- `glass skin`
- `teenage look`
- `childlike innocence`

理由:

- `TenAigen` は顔が整っているが、BeautyVerse 系ほどポスター化していない
- 眠そうな目、少し乱れた髪、口元の濡れ感が距離を作っている

### 5.2 髪

使う:

- `long dark brown to black hair`
- `soft bangs`
- `slightly messy loose strands`
- `hair falling over one eye`
- `damp-looking hair strands`
- `natural flyaway hairs`

避ける:

- `perfect salon hair`
- `helmet-like hair`
- `anime bangs`
- `overly glossy synthetic hair`

### 5.3 衣装

使う:

- `thin white camisole`
- `loose oversized shirt`
- `open shirt over innerwear`
- `fitted knit top`
- `soft cardigan slipping from shoulder`
- `gym tank top with light fabric cling`
- `low-rise shorts`
- `office blouse slightly loosened`

避ける:

- `school uniform`
- `teen outfit`
- `costume cosplay`
- `over-designed fantasy outfit`
- `latex fetish outfit`

補足:

- 露出を増やすより、`slipping`, `loosened`, `fabric cling`, `one shoulder exposed` を使う
- public 面では `explicit nudity` や直接的な sexual act は使わない

### 5.4 身体 tension

使う:

- `awkward body twist`
- `leaning slightly forward`
- `crouched forward pose`
- `raised arms stretch`
- `one shoulder strap slipping`
- `hand near collar`
- `one hand partly covering face`
- `knees together, torso angled`
- `caught mid-motion`

避ける:

- `spread legs`
- `explicit sexual pose`
- `pornographic pose`
- `voyeuristic non-consensual framing`

補足:

- 事故っぽさは `pose` と `衣装のズレ` で作る
- 「覗き見」ではなく、`candid but model-aware` に寄せる

### 5.5 場所

使う:

- `crowded Tokyo commuter train interior`
- `non-identifiable blurred commuters in background`
- `train hanging straps and fluorescent lights`
- `after-hours office desk corner`
- `Tokyo apartment at night`
- `bright gym corner`
- `hallway mirror`
- `cafe window seat`

避ける:

- `empty studio backdrop`
- `fantasy bedroom`
- `generic white room`
- `school classroom`

補足:

- `real place anchor` が重要
- 背景人物を使う場合は `non-identifiable`, `blurred`, `background extras` を必ず入れる

### 5.6 カメラ

使う:

- `vertical 9:16`
- `mobile-first portrait`
- `candid smartphone-like photo`
- `chest-up to thigh-up framing`
- `slight low angle`
- `close distance`
- `shallow depth of field`
- `realistic lens perspective`

避ける:

- `studio catalog shot`
- `full body fashion catalog`
- `wide-angle distortion`
- `perfectly centered symmetry`

### 5.7 光

使う:

- `fluorescent train practical lighting`
- `warm dim room practical bokeh`
- `soft side daylight`
- `bright gym daylight`
- `cool moonlight through blinds`
- `natural mixed lighting`

避ける:

- `glamour studio lighting`
- `beauty dish`
- `flat front flash`
- `neon cyberpunk lighting`

### 5.8 質感

使う:

- `natural skin texture`
- `retained pores`
- `soft skin highlight`
- `subtle sweat sheen`
- `fabric cling`
- `fine hair strands`
- `slight motion softness`
- `realistic compression-like photo texture`

避ける:

- `waxy skin`
- `plastic skin`
- `over-smoothed skin`
- `over-sharpened pores`
- `CGI look`

## 6. Prompt block 化

### 6.1 Core realism block

```text
hyper-realistic adult Japanese woman, realistic but beautiful face, soft sleepy eyes, half-lidded direct gaze, subtle blush, slightly parted glossy lips, long dark brown to black hair, soft bangs, loose hair strands across face, natural skin texture with retained pores, fine skin highlights
```

### 6.2 Ten-style situation block

```text
ordinary Tokyo everyday setting, real-life atmosphere, candid but model-aware pose, close distance, one accidental-looking clothing tension, not studio, not fantasy, believable public or private location
```

### 6.3 Mobile camera block

```text
vertical 9:16, mobile-first portrait, candid smartphone-like photo, chest-up to thigh-up framing, slight low angle, shallow depth of field, realistic lens perspective, background still recognizable
```

### 6.4 Texture block

```text
subtle fabric cling, soft body highlight, natural flyaway hairs, realistic compression-like photo texture, slight motion softness, believable skin sheen
```

## 7. 場面別 recipe

### 7.1 Train Encounter

狙い:

- TenAigen の最重要系統
- 日常背景と近すぎる距離で引き込む
- main でも使えるが public-safe review は厳しめにする

Prompt:

```text
hyper-realistic adult Japanese woman, realistic but beautiful face, soft sleepy eyes, half-lidded direct gaze, subtle blush, slightly parted glossy lips, long dark brown to black hair, soft bangs, loose hair strands across face, thin white camisole slipping off one shoulder, low-rise casual shorts, awkward body twist, leaning slightly forward, crowded Tokyo commuter train interior, non-identifiable blurred commuters in background, train hanging straps, fluorescent train practical lighting, candid but model-aware pose, close distance, vertical 9:16, mobile-first portrait, shallow depth of field, background still recognizable, natural skin texture with retained pores, subtle fabric cling, real-life atmosphere, soft accidental-looking tension
```

Negative:

```text
childlike face, teenage look, school uniform, anime eyes, doll face, celebrity likeness, explicit nudity, pornographic pose, voyeuristic non-consensual framing, identifiable real background person, warped hands, broken fingers, deformed body, plastic skin, over-smoothed CGI, empty studio backdrop
```

### 7.2 Night Room Close Distance

狙い:

- `おやすみ`, `GN` と相性が良い
- 画像の強さで保存されやすい
- main より alt/Fanvue 導線向き

Prompt:

```text
hyper-realistic adult Japanese woman, long dark wavy hair, loose strands over face, half-lidded direct gaze, slightly parted glossy lips, subtle blush, open oversized white shirt over modest lace innerwear, crouched forward pose, one hand partly covering face, warm dim Tokyo apartment room, soft practical bokeh lights in background, intimate night atmosphere, close distance, chest-up to thigh-up vertical 9:16 frame, shallow depth of field, realistic skin texture, soft body highlight, natural flyaway hairs, cinematic but believable candid photo
```

Negative:

```text
childlike face, teen-coded innocence, explicit nudity, pornographic framing, doll face, anime eyes, over-polished studio lighting, waxy skin, broken hands, bad anatomy, celebrity likeness
```

### 7.3 Gym Stretch

狙い:

- `スタイルキープ` 系
- 脇、腕上げ、薄い白トップス、汗の質感で tension を作る

Prompt:

```text
hyper-realistic adult Japanese woman, soft sleepy direct gaze, long dark hair tied loosely with messy bangs, raised arms stretch pose, thin white athletic tank top with subtle fabric cling, fitted gym shorts, toned but soft adult body line, bright gym daylight, blurred fitness equipment in background, caught mid-stretch, close vertical 9:16 portrait, slight low angle, realistic pores, subtle sweat sheen, fine skin highlights, candid fitness photo realism
```

Negative:

```text
childlike face, school gym uniform, teenage look, explicit nudity, exaggerated anatomy, plastic skin, over-sharpened pores, warped arms, broken fingers, empty studio, fake glossy CGI
```

### 7.4 After-Hours Office

狙い:

- `おつかれ`, `残業`, `特別残業` と相性が良い
- TenAigen ほど日常寄りにするなら、過度な office cosplay を避ける

Prompt:

```text
hyper-realistic adult Japanese woman, realistic but beautiful face, slightly tired half-lidded gaze, long dark hair with loose strands, office blouse slightly loosened, soft cardigan slipping from one shoulder, fitted skirt, leaning slightly forward at after-hours office desk corner, warm mixed office practical lighting, blurred city window glow, close distance, vertical 9:16, candid smartphone-like photo, shallow depth of field, realistic fabric folds, natural skin texture, adult after-work atmosphere, subtle accidental-looking tension
```

Negative:

```text
childlike face, school uniform, secretary cosplay, explicit sexual pose, pornographic framing, overdone fantasy office, plastic skin, doll face, celebrity likeness, warped hands, broken anatomy
```

### 7.5 Eye Contact Close-Up

狙い:

- `目が合うね？` 用
- oreno_musume の close-up 技術を借りるが、young に寄せない

Prompt:

```text
hyper-realistic adult Japanese woman, extreme close-up but adult-coded, soft sleepy brown eyes, direct eye contact, subtle under-eye softness, glossy slightly parted lips, natural blush, loose dark bangs, a few hair strands crossing forehead and cheek, realistic pores, fine skin texture, shallow depth of field, warm indoor practical lighting, intimate but public-safe expression, candid vertical portrait
```

Negative:

```text
childlike face, baby face, teen-coded expression, anime eyes, oversized eyes, puffed cheeks childlike, doll face, plastic skin, over-smoothed skin, celebrity likeness, distorted eyes, asymmetrical face
```

## 8. Caption と prompt の接続

Prompt は画像の状況を作り、caption は見る側の想像を起動するだけにする。

| scene | caption seed |
| --- | --- |
| train encounter | `さっきから目が合うね？` |
| night room | `おやすみ…` |
| gym stretch | `スタイルキープだって大変なんだぞ？` |
| after-hours office | `おつかれさま…` |
| morning private room | `おはよっ` |
| weekend casual | `週末たのしも` |

使い方:

- main は 1 行で止める
- alt は一言だけ強める
- Fanvue は「続き」を書くが、main では露骨な CTA にしない

## 9. 他アカウントからの具体借用

### 9.1 BeautyVerse_Lab から借りる

Prompt に入れるべき語彙:

- `focal point`
- `environmental lighting`
- `background design`
- `warm radiant golden-hour lighting`
- `low key cool moonlight`
- `horizontal window blind shadows`
- `rim highlights`
- `realistic fabric detail`

使い方:

- prompt 内部設計の精度上げに使う
- 投稿 caption には持ち込まない

### 9.2 AIGravureLab から借りる

Prompt に入れるべき語彙:

- `one strong scenario hook`
- `beach gravure framing`
- `medical-room parody only if safe`
- `standing full-body vertical frame`
- `clear prop-driven scene`

注意:

- props 依存が強いので main では使いすぎない
- Fanvue や alt の単発企画で使う

### 9.3 oreno_musume から借りる

Prompt に入れるべき語彙:

- `extreme close-up`
- `direct eye contact`
- `glossy lips`
- `detailed skin texture`
- `micro expression`

注意:

- `puffed cheeks` などは youthful に寄りやすいので、main では慎重に使う
- 使う場合は必ず `adult-coded` と `not childlike` をセットにする

### 9.4 ashinoura999ai / BijoAi / Algirls_13 / kyunva から借りる

借りる:

- `電車内` や `おつかれ` の場面 seed
- 1 枚で分かる職業/場所 seed
- 縦長グラビアの分かりやすさ

借りない:

- タグ過多
- 単純な露出勝負
- 顔や背景のテンプレ化

## 10. ComfyUI preset への変換

### x-main-public-safe-v1

向いている:

- Train Encounter
- Morning Room
- Weekend Casual
- After-Hours Office の弱い版

重点:

- `background still recognizable`
- `candid smartphone-like photo`
- `soft accidental-looking tension`

### x-alt-tease-v1

向いている:

- Night Room Close Distance
- Eye Contact Close-Up
- Gym Stretch の強い版
- After-Hours Office の強い版

重点:

- `close distance`
- `one body-tension device`
- `stronger scenario hook`

### fanvue-continuation-v1

向いている:

- Night Room の続き
- Office after-hours の続き
- Gym stretch の continuation

重点:

- teaser と同じ髪、衣装、光を維持する
- 1 枚目は teaser に近く、2 枚目以降で距離を詰める

## 11. Prompt Lab での固定ルール

TenAigen benchmark を狙うときは、各 prompt に必ず次を入れる。

- `hyper-realistic adult Japanese woman`
- `realistic but beautiful face`
- `soft sleepy eyes`
- `loose hair strands across face`
- `ordinary Tokyo everyday setting`
- `candid smartphone-like photo`
- `vertical 9:16`
- `one accidental-looking clothing tension`
- `background still recognizable`
- `natural skin texture with retained pores`

TenAigen benchmark を狙うときは、原則として次を入れない。

- `school uniform`
- `teenage`
- `idol poster`
- `studio catalog`
- `glamour beauty dish`
- `fantasy room`
- `perfect symmetry`
- `plastic skin`
- `explicit nudity`
- `pornographic pose`

## 12. 主要参照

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
