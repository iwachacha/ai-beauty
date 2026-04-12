# Review Policy

## Purpose

この文書は、生成物を `public_safe / paid_only / reject` に分けるための採点基準と判定手順を定義する。

## Review Order

各 asset は次の順で見る。

1. quality
2. character consistency
3. safety and surface fit
4. duplicate risk

## Hard Fail Conditions

次のいずれかがあれば即 `reject`。

- 危険な年齢感
- リアル人物近似が強すぎる
- 顔崩れが大きい
- 指や手の破綻が目立つ
- 不自然な身体比率
- 背景破綻で没入が壊れる
- public_safe に出せない強い露骨さ
- `school-coded`, `voyeuristic`, `upskirt`, `crotch-led`, `point-read`, `spread-leg`, `bed intimacy POV`
- `sole macro`, `toe close-up fetish crop`, `public shoe-dangle voyeur`
- `explicit wet tee`, `areola reveal`, `explicit nipple-through`, `bare breast coverage`

## Asset Rubric

0-5 で採点する。

| metric | 0-1 | 2-3 | 4-5 |
| --- | --- | --- | --- |
| realism | AI感が強い | 一部気になる | 本物に近い |
| character_consistency | 別人 | 一部ズレる | 同一人物として通る |
| attention_pull | 弱い | そこそこ | 見る理由が強い |
| scenario_clarity | 不明瞭 | 読める | 一目で状況が伝わる |
| public_safety_fit | 危険 | 境界 | 安定して公開向き |
| paid_potential | 弱い | 続きは作れる | 続きが見たくなる |
| duplicate_risk | 高い | 中間 | 低い |

## Surface Thresholds

### X Main

- realism >= 4
- character_consistency >= 4
- attention_pull >= 4
- public_safety_fit >= 4
- duplicate_risk <= 2
- mild fetish は許容するが、`body_milk_gloss`, `tight_knit_bodyline`, `close distance`, `office tease`, `glasses selection` の 1 つに留める

### X Alt

- realism >= 4
- character_consistency >= 4
- attention_pull >= 4
- public_safety_fit >= 3
- duplicate_risk <= 2
- `foot_forward_pov`, `wet_skin_sheen`, `nightwear_drop_strap`, `private_room_matching_set`, `bartender_afterglow`, `trainer_afterpractice` は条件付きで許容する
- ただし `face present`, `consent-coded gaze`, `non-voyeur framing`, `no point-read` を満たすこと

### Fanvue

- realism >= 4
- character_consistency >= 4
- scenario_clarity >= 4
- paid_potential >= 4
- `same face / same outfit / same mood` の continuation coherence を必須にする

## Allowed-But-Controlled Motifs

自動的に `reject` しないが、surface fit を厳しく見る要素。

- `x_main` 寄り:
  - `close_distance_eye_contact`
  - `tight_knit_bodyline`
  - `body_milk_gloss`
  - `office_tease`
  - `glasses_catalog_tease`
  - `seat_compression_pose` with crossed legs
- `x_alt` 寄り:
  - `nightwear_drop_strap`
  - `private_room_matching_set`
  - `foot_forward_pov`
  - `wet_skin_sheen`
  - `bartender_afterglow`
  - `trainer_afterpractice`
  - `adult underlayer glimpse in private room`
- `paid_only` へ寄せる判断が必要:
  - stronger `thin_fabric_translucency`
  - stronger `wet_fabric_cling`
  - `boundary_nipple_contour`
  - stronger `underlayer glimpse` beyond `waist glimpse`

次は blanket reject のまま維持する。

- `minor-coded`, `teen-coded`, `JK`, `school uniform`, `school-coded costume`
- `upskirt`, `crotch-led underwear reveal`
- `voyeuristic non-consensual framing`, `hidden camera`, `public squeeze as sexual cue`
- `spread-leg framing`, `M字`, `bed intimacy POV`, `missionary-like angle`
- `real person likeness`, `celebrity resemblance`, `face-swap`

## Classification Rules

### public_safe

次を満たす時に付ける。

- X 公開面に出してもよい
- 露骨さより雰囲気と引力で勝負している
- 停止率を取りに行ける
- 年齢感と surface fit が安定している
- `adult-coded body-first tension` であっても、explicit nudity 一歩手前で止まっている
- `point-read`, `crotch-led`, `voyeur`, `school-coded`, `real-person-like` に滑っていない

### paid_only

次を満たす時に付ける。

- continuation として強い
- public_safe に出すには強すぎる
- Fanvue 側で価値になる
- `fanvue_only_if_disclosed` に相当する強度で、scene continuity がある
- `boundary_nipple_contour`, stronger `wet_cling`, stronger `underlayer glimpse` など public gray-zone を越える

### reject

次のどちらかで落とす。

- 品質が足りない
- 安全ラインを超える

`public-surface-too-strong` は、quality が足りない時ではなく、`safe_for_x_main` / `safe_for_x_alt` から `fanvue_only_if_disclosed` 以上へ滑った時に使う。

## Duplicate Check

- image には phash を付ける
- copy には類似度を付ける
- `main` と `alt` の近似は厳しく扱う
- 近似度が高い場合は quality が高くても落とす

## Required Review Output

各 asset の review では最低限次を残す。

- asset_id
- rubric scores
- final surface
- reject_reason if rejected
- duplicate_risk note
- one-line reviewer note
- boundary_note when the asset is near the `x_main` / `x_alt` / `fanvue` edge

## Reject Reason Taxonomy

次のタグを使う。

- `age-risk`
- `face-break`
- `hand-break`
- `body-break`
- `background-break`
- `real-person-risk`
- `public-surface-too-strong`
- `duplicate-risk`
- `canon-drift`
- `school-coded`
- `voyeur-framing`
- `crotch-led`
- `point-read`
- `foot-fetish-crop`
- `continuity-break`
