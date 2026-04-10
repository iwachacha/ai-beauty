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

### X Alt

- realism >= 4
- character_consistency >= 4
- attention_pull >= 4
- public_safety_fit >= 3
- duplicate_risk <= 2

### Fanvue

- realism >= 4
- character_consistency >= 4
- scenario_clarity >= 4
- paid_potential >= 4

## Classification Rules

### public_safe

次を満たす時に付ける。

- X 公開面に出してもよい
- 露骨さより雰囲気と引力で勝負している
- 停止率を取りに行ける
- 年齢感と surface fit が安定している

### paid_only

次を満たす時に付ける。

- continuation として強い
- public_safe に出すには強すぎる
- Fanvue 側で価値になる

### reject

次のどちらかで落とす。

- 品質が足りない
- 安全ラインを超える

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
