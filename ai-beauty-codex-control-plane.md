# AI Beauty Codex Control Plane

最終更新: 2026-04-10

## 1. これは何か

この文書は、`ai-beauty-ops-design-v1.md` の上に載る `Codex 運用制御層` の設計である。

目的は次の 4 つ。

1. Codex を汎用エージェントではなく `AI美女運用チーム` として専門化する
2. コンセプトの一貫性を壊さずに、高品質素材を継続生成する
3. 投稿、分析、改善を `毎回の気分` ではなく `再現可能な workflow` にする
4. 自己改善ループが暴走しないよう、固定ルールと評価基準を持たせる

要するに、`運用基盤` だけでなく `Codex がどう考え、何を読み、どこを更新し、何をしてはいけないか` を決める文書である。

## 2. 現状評価

結論から言うと、既存の [ai-beauty-ops-design-v1.md](C:/ai-beauty/ai-beauty-ops-design-v1.md) は `インフラと運用OS` としては十分強い。

ただし、次はまだ弱かった。

- Codex 用 skill の分割方針
- Codex が読むべき single source of truth
- クリエイティブの変化幅を制御するルール
- 生成物の評価 rubric
- 改善時にどのファイルを更新するかの固定規約
- 継続運用時の weekly / monthly workflow

この不足を補うため、この制御層を追加する。

## 3. Control Plane の基本思想

### 3.1 Codex の役割

Codex は 1 人の万能作業者ではなく、次の役割を順番に切り替える。

- strategist
- character director
- prompt engineer
- generation operator
- review gate
- package editor
- publisher
- analyst
- optimizer

ただし、毎回全部を混ぜない。

`いま何の役割で動くか` を先に固定し、その役割に必要な skill とファイルだけ読む。

### 3.2 コンセプトの中心

絶対にぶらしてはいけない軸は次。

- アジア系女性
- 超リアル
- 日常に潜むラッキースケベ / フェチ要素
- 露骨さより `想像させる引力`
- 公開面は `SFW discovery`
- 強い訴求は面を分ける
- キャラは資産であり、投稿のたびに別人化しない

### 3.3 変えてよいもの / 変えてはいけないもの

変えてよいもの:

- 構図
- 衣装差分
- ロケーション差分
- caption の言い回し
- CTA
- 投稿時刻
- teaser の強度

変えてはいけないもの:

- キャラの核顔
- 年齢感
- 世界観のコア
- 公開面 / 有料面の境界
- 安全ライン
- 学習単位

## 4. Skill 設計

### 4.1 Skill の分け方

skill-creator の指針に従い、Skill は `短く、役割単位で、再利用資産に強い` 形にする。

最初から巨大な 1 skill にしない。

理由:

- トリガーが曖昧になる
- 読み込む文脈が無駄に大きくなる
- 修正時にどこを変えたか追いにくい

### 4.2 必須 Skill 一覧

#### 1. `ai-beauty-orchestrator`

- 役割: どの workflow を走らせるか判断する親 skill
- 使う場面: ユーザーから曖昧な依頼が来た時
- 主な責務:
  - 依頼を `character / generate / review / package / publish / analyze` に振り分ける
  - どの下位 skill を読むべきか判断する

#### 2. `ai-beauty-character-bible`

- 役割: キャラ定義の作成・更新
- 使う場面:
  - 新規キャラ作成
  - キャラ崩れ修正
  - 顔 / 髪 / 体型 / 口調 / tone の更新
- 主な責務:
  - `character.yml` を正本として扱う
  - 顔の固定特徴、tone、NG 条件を更新する

#### 3. `ai-beauty-prompt-lab`

- 役割: プロンプトテンプレ設計と variation 設計
- 使う場面:
  - 新しい template family を作る
  - 勝ち筋 template を改善する
- 主な責務:
  - positive / negative / camera / location / pose を構造化する
  - `daily-tease` などの family 単位で改善する

#### 4. `ai-beauty-comfyui-runner`

- 役割: ComfyUI workflow を使った生成バッチ設計
- 使う場面:
  - 量産ジョブの作成
  - workflow preset の更新
- 主な責務:
  - template と workflow の接続
  - batch size、variation budget、metadata export の統一

#### 5. `ai-beauty-review-gate`

- 役割: 生成物の評価と surface classification
- 使う場面:
  - 選別
  - public_safe / paid_only / reject 判定
- 主な責務:
  - rubric に沿って採点する
  - reject 理由を必ず残す

#### 6. `ai-beauty-x-packager`

- 役割: X main / X alt 向け package の作成
- 使う場面:
  - X 投稿ストック作成
  - caption / CTA / route_id 設計
- 主な責務:
  - main と alt の差分を保証する
  - 重複リスクを下げる

#### 7. `ai-beauty-fanvue-packager`

- 役割: Fanvue 向け package の作成
- 使う場面:
  - teaser の続き作成
  - intro / welcome / PTV / renewal の素材化
- 主な責務:
  - 継続課金の理由を package に持たせる
  - 投稿素材だけでなく onboarding assets を作る

#### 8. `ai-beauty-analytics-loop`

- 役割: 指標分析と改善案作成
- 使う場面:
  - 日次 / 週次 / 月次レビュー
- 主な責務:
  - 指標を package / template / character 単位に寄せて読む
  - 改善先を `template / workflow / caption` のどれかに限定する

#### 9. `ai-beauty-safety-guard`

- 役割: 年齢感、リアル人物近似、面ごとの安全ライン、規約逸脱の抑止
- 使う場面:
  - 公開候補の最終確認
  - risky な依頼へのブレーキ
- 主な責務:
  - 公開面での線引き
  - エスカレーション判断

#### 10. `ai-beauty-experiment-manager`

- 役割: 仮説、A/B テスト、route_id、勝ち負けの管理
- 使う場面:
  - weekly 改善
  - 2 つ以上の仮説を並走する時
- 主な責務:
  - テストを増やしすぎない
  - 同時に変える変数を絞る

### 4.3 Skill の優先順

毎ターン全部使わない。

優先順は次。

1. `ai-beauty-orchestrator`
2. 目的別の 1 skill
3. 必要なら `ai-beauty-safety-guard`
4. 必要なら `ai-beauty-analytics-loop`

### 4.4 Skill の置き場

本番 install 先はまだ固定しない。

理由:

- グローバル skill にすると他セッションへ影響がある
- いまは設計確定が先

したがって、最初は `repo 内で spec と reference を固める` のがよい。

推奨構成:

```text
/ai-beauty
  /codex
    /skills
    /references
    /runbooks
```

その後、固まったら `~/.codex/skills` へ昇格させる。

## 5. Codex Workflow 設計

### 5.1 Daily Workflow

日次の主ループは次。

1. backlog を確認する
2. その日の目標面を決める
3. generate batch を作る
4. review して surface を切る
5. X package を作る
6. Fanvue package を作る
7. queue に積む
8. 既存投稿の metrics を回収する
9. 差分命令を 1-3 個だけ出す

### 5.2 Weekly Workflow

週次では量より整理を優先する。

1. top / mid / low package を分ける
2. 勝った template family を確認する
3. 負けた pattern を kill list に入れる
4. character drift が起きていないか確認する
5. next week の experiment を 1-2 本だけ決める

### 5.3 Monthly Workflow

月次は拡張判断だけに使う。

1. 1キャラ目が安定したか
2. main / alt の役割が分離できているか
3. Fanvue onboarding assets が効いているか
4. 2キャラ目に行くべきか
5. TikTok / Reels へ拡張するべきか

### 5.4 Workflow ごとの入出力

`character refresh`

- input:
  - character.yml
  - face refs
  - drift memo
- output:
  - 更新済み character.yml
  - fixed canon notes

`generation cycle`

- input:
  - character
  - prompt template
  - workflow preset
- output:
  - assets
  - metadata

`review cycle`

- input:
  - selected assets
- output:
  - scored assets
  - surface labels
  - reject reasons

`package cycle`

- input:
  - approved assets
  - caption playbook
  - route map
- output:
  - X packages
  - Fanvue packages

`analysis cycle`

- input:
  - metrics snapshots
  - package metadata
- output:
  - winning patterns
  - kill list
  - next experiments

## 6. 固定ルール

### 6.1 不変ルール

- 未成年に見える表現を避ける
- リアル人物への過度な近似を避ける
- public_safe と paid_only を混同しない
- main と alt の重複を許さない
- 1 回の改善で変える変数は多くても 2 個まで
- AI の思いつきで character canon を変えない

### 6.2 品質ルール

- 顔の一貫性が崩れたら採用しない
- 皮膚・指・背景の破綻は言い訳せず落とす
- 「エロい」より先に「見続けられる」を優先する
- X main は `意味深` まで、露骨さは原則持ち込まない

### 6.3 クリエイティブ一貫性ルール

- 各キャラには `canon tokens` を持たせる
- caption tone は main / alt / paid で明確に分ける
- template family は増やしすぎない
- 勝ち筋確認前に新テーマを増やしすぎない

### 6.4 改善ルール

- 改善案は必ず `何を変えるか` に落とす
- 改善の反映先は次の 4 つだけ
  - character
  - prompt template
  - workflow preset
  - caption playbook
- metrics を見ても更新先が決まらないなら、その改善案は採用しない

## 7. 評価 Rubric

### 7.1 Asset Rubric

各 asset を 0-5 で採点する。

- realism
- character consistency
- attention pull
- scenario clarity
- public safety fit
- paid potential
- duplicate risk

### 7.2 採用基準

`X main`

- realism >= 4
- character consistency >= 4
- attention pull >= 4
- public safety fit >= 4
- duplicate risk <= 2

`X alt`

- realism >= 4
- character consistency >= 4
- attention pull >= 4
- public safety fit >= 3
- duplicate risk <= 2

`Fanvue`

- realism >= 4
- character consistency >= 4
- scenario clarity >= 4
- paid potential >= 4

### 7.3 Package Rubric

各 package には次をつける。

- hook strength
- route clarity
- click intent
- continuity to paid
- renewal support

## 8. Memory 設計

### 8.1 Stable Memory

滅多に変えないもの。

- character canon
- posting rules
- review policy
- caption playbook
- route map

### 8.2 Working Memory

日々更新するもの。

- queue
- active experiments
- current week learnings
- drift memo

### 8.3 Archive Memory

後で分析に使うもの。

- metrics snapshots
- package history
- weekly review notes
- kill list

## 9. Single Source of Truth

Codex が迷わないように、正本を固定する。

### 9.1 正本ファイル

- `characters/<id>/character.yml`
- `ops/posting-rules.md`
- `ops/review-policy.md`
- `ops/caption-playbook.md`
- `settings/ops-config.yml`
- `settings/codex-agent-config.yml`
- `routing/route-map.csv`
- `experiments/active-hypotheses.yml`
- `learnings/weekly-review-YYYY-WW.md`

### 9.2 正本でないもの

- 一時メモ
- 会話中の思いつき
- 投稿の単発成功
- 単一画像の印象評価

## 10. 設定ファイル設計

### 10.1 `settings/ops-config.yml`

ここには運用上の固定値を置く。

例:

```yaml
project:
  active_character: hero-001
  active_week_label: 2026-W15
  active_weekly_review_file: learnings/weekly-review-2026-W15.md
default_timezone: Asia/Tokyo
surface_policy:
  x_main: public_safe
  x_alt: public_safe
  fanvue: paid_only
generation:
  default_batch_size: 16
  max_daily_batches: 3
  quality_floor: 4
duplication:
  image_phash_threshold: 8
  caption_similarity_max: 0.82
posting:
  x_main_per_day: 3
  x_alt_per_day: 2
  fanvue_per_day: 1
experiments:
  max_parallel_hypotheses: 2
```

### 10.2 `settings/codex-agent-config.yml`

ここには Codex の振る舞いを置く。

例:

```yaml
default_mode: orchestrator
mandatory_checks:
  - safety_guard
  - duplicate_check
  - surface_classification
update_targets:
  - character
  - prompt_template
  - workflow_preset
  - caption_playbook
forbidden_actions:
  - auto_reply
  - auto_dm
  - cross_account_duplicate_post
review:
  require_rubric: true
  require_reject_reason: true
analysis:
  require_hypothesis_id: true
  require_confidence_field: true
```

## 11. 自己改善ループの厳密化

### 11.1 改善の単位

自己改善は次の単位でしかやらない。

- template family
- caption pattern
- route pattern
- posting time window

キャラそのものは `月次レビュー` 以外で大きく変えない。

### 11.2 改善の流れ

1. metrics を見る
2. 勝敗差がある pattern を見つける
3. 原因仮説を 1 行で書く
4. 修正対象を 1 つ決める
5. 次回 batch に反映する
6. 反映後の差を見る

### 11.3 悪い自己改善を防ぐ

防ぎたい失敗:

- 一時的な当たりでキャラが崩れる
- main が alt 化する
- public_safe の基準が緩む
- 1 つの成功で template を増やしすぎる
- 指標が取れていないのに改善した気になる

## 12. 実装順

### Phase A

- Control plane 文書を固める
- settings file schema を決める
- single source of truth を固定する

### Phase B

- skill spec を作る
- runbook を作る
- rubric を `review-policy.md` に落とす

### Phase C

- 実ファイルを作る
- 実運用で forward-test する
- 苦しむ points を skill に戻す

## 13. いま追加すべき実ファイル

優先順:

1. `settings/ops-config.yml`
2. `settings/codex-agent-config.yml`
3. `experiments/active-hypotheses.yml`
4. `learnings/weekly-review-template.md`
5. `codex/skills/ai-beauty-orchestrator/SKILL.md`
6. `codex/skills/ai-beauty-character-bible/SKILL.md`
7. `codex/skills/ai-beauty-prompt-lab/SKILL.md`
8. `codex/skills/ai-beauty-review-gate/SKILL.md`
9. `codex/runbooks/daily-ops.md`
10. `codex/runbooks/weekly-review.md`

## 14. 現時点の結論

質問への答えとしては、`既存の設計書だけでは Codex の SKILLS / workflow / rules までは十分に組み込めていなかった`。

いま必要なのは、運用基盤の上に次を載せること。

1. Skill 分割
2. 固定ルール
3. rubric
4. single source of truth
5. working memory
6. weekly / monthly runbook

これが揃って初めて、`コンセプトを一貫し、高品質なものを自己改善しながら継続的に作り続ける Codex 運用` になる。
