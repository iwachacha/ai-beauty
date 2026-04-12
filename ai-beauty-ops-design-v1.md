# AI Beauty Ops Design v1

最終更新: 2026-04-10

## 1. 前提変更

この設計は、既存の `ai-beauty-strategy-master.md` を次の前提で再定義したもの。

- Webアプリを先に作る前提は外す
- 必要なのは `運用のための実務システム`
- Codex が使える形で、`ルール整備 / プロンプト資産 / 生成 / 投稿ストック / 自動投稿 / 分析 / 改善` を回せる構成を作る
- できるだけ OSS を活用し、独自実装は薄くする

要するに、目指すものは `AI美女運用チームのローカルOS` である。

Codex の SKILLS / workflow / 固定ルール / 自己改善制御については、 companion doc として [ai-beauty-codex-control-plane.md](C:/ai-beauty/ai-beauty-codex-control-plane.md) を参照する。

## 2. v1 の到達目標

v1 で作るべきものは次。

1. 1キャラを高い再現性で量産できる
2. X 用の `public_safe` 投稿ストックを継続生成できる
3. Fanvue 用の `paid_only` ないし teaser->paid 導線素材を分離管理できる
4. 投稿予定キューから X に自動投稿できる
5. 投稿結果を回収し、キャラ / テンプレ / CTA / 時間帯 / 構図単位で振り返れる
6. 改善内容を次回の prompt / workflow / queue に戻せる

## 3. 先に決めるべき設計思想

### 3.1 システムの主語

このシステムの主語は `画像` ではなく次の 5 つ。

- `Character`
- `Account`
- `Prompt Template`
- `Content Package`
- `Metrics Snapshot`

### 3.2 運用面の分離

面は必ず分ける。

- `X main`
  - 役割: discovery / relationship / routing
  - 原則: SFW寄り、止まる見た目、軽い意味深
- `X alt`
  - 役割: 強い文面テスト、構図テスト、導線差分検証
  - 原則: main より攻めるが、公開面としての安全ラインは守る
- `Fanvue`
  - 役割: 主課金
  - 原則: teaser の続き、継続課金理由、welcome / PTV / renewal

### 3.3 実装方針

独自実装するのは次の薄いレイヤーだけに絞る。

- キャラ定義
- プロンプトテンプレ管理
- ジョブ定義
- 投稿キュー
- メトリクス取り込み
- 改善メモ

生成UI、学習UI、ワークフロー、BI は原則 OSS を使う。

### 3.4 先に織り込むべき運用制約

設計段階で最初から織り込むべき制約がある。

- X は `同一または近似しすぎた内容を複数アカウントへ横流し` するとスパム / platform manipulation 寄りになる
- X の完全自動運用は、Automated label、bio での開示、人間管理アカウントとの紐づけを前提に考える
- X は公式 API 以外のスクレイピングやブラウザ自動操作を使わない
- X の AI 自動返信 / 自動DM は v1 の対象外に置く
- Fanvue は API キー未配布の期間がありうる前提で、半自動でも回る形にしておく

つまり v1 は、`自動投稿はするが、無差別自動反応はしない`、`複数垢でも重複運用はしない` という線で設計する。

## 4. 採用スタック

### 4.1 中核スタック

#### 生成

- `ComfyUI`
  - 役割: 画像生成の本体、ワークフロー保存、API実行
  - 採用理由: ノードベースで分岐しやすく、API化しやすく、後で動画やupscaleにも拡張しやすい

#### 実験用UI

- `stable-diffusion-webui-forge`
  - 役割: 手早い試作、モデル比較、手動実験
  - 採用理由: 実験速度が速く、手動チューニングが楽
  - 備考: 本番バッチ生成の主軸は ComfyUI に寄せる

#### キャラ固定学習

- `kohya-ss/sd-scripts`
  - 役割: LoRA 学習の本命
  - 採用理由: 実績が厚く、Windows 運用とも相性が良い
- `Nerogar/OneTrainer`
  - 役割: GUI中心で回したい時の代替
  - 採用理由: 学習系の一元管理がしやすい

#### 自動化

- `n8n`
  - 役割: スケジュール実行、投稿キュー処理、Webhook、通知
  - 採用理由: source-available で扱いやすく、自ホストしやすく、後で Fanvue や各種 API とも接続しやすい
  - ライセンス備考: 厳密には fair-code / source-available。実務上の使い勝手は非常に高い
- `Huginn`
  - 役割: 厳密に OSS へ寄せたい場合の自動化代替
  - 採用理由: MIT ライセンスで self-host しやすい

#### X 連携補助

- `XMCP`
  - 役割: X API を MCP ツールとして AI クライアントから直接叩くための公式 MCP サーバ
  - 採用理由: Codex / Cursor / MCP クライアントと相性が良く、検索、ユーザー参照、投稿作成などを自然言語から扱いやすい
  - 制約: streaming / webhook 系は対象外、トークン永続化が弱いので、常駐バッチの唯一の実行基盤にはしない
- `xurl`
  - 役割: X API 用の公式 CLI 補助
  - 採用理由: トークン付きの手動検証や API 疎通確認に向く

#### 分析

- `DuckDB`
  - 役割: ローカル分析DB
  - 採用理由: 速い、軽い、CSV/Parquet を直接読める
- `Metabase`
  - 役割: ダッシュボード可視化
  - 採用理由: SQLベースで十分強く、運用KPIの定点観測に向く

#### レビュー / 選別

- `FiftyOne`
  - 役割: 生成済み画像の可視化、ラベル付け、選別、重複確認
  - 採用理由: 視覚データセットの確認に強く、`public_safe / paid_only / reject` の実務レビュー基盤として相性が良い

### 4.2 補助スタック

- `Python scripts`
  - 役割: 生成ジョブ投入、メタデータ整形、画像採番、投稿テキスト生成、指標取込
- `SQLite`
  - 役割: 小さな運用台帳
  - 備考: v1 は SQLite、分析は DuckDB に同期で十分
- `Git`
  - 役割: prompt / character / workflow 定義の版管理
- `FFmpeg`
  - 役割: 静止画セットからの縦動画化、トランスコード、投稿用動画組み立て
  - 備考: 本格 video generation の前に `短尺動画の最低限レイヤー` を作るのに向く
- `Kutt`
  - 役割: self-hosted 短縮URLとクリック統計
  - 備考: `X -> Fanvue` 導線の attribution を強くしたい場合の補助。必須ではない

## 5. 外部接続方針

### 5.1 X

X は公式 API 前提でつなぐ。

- 投稿
  - テキスト
  - 画像添付
  - 予約投稿キュー処理
- 取得
  - 自アカウント投稿の公開指標
  - entitlement がある場合は `Get Post analytics` を使った impressions / likes / replies / reposts / bookmarks / url_clicks / profile_visits 相当の回収
  - entitlement がある場合は `Account Activity API` / Webhooks で mentions やイベントを受け取る
  - 取れない指標は手動転記または管理画面エクスポートを補助

方針として、`X 自動投稿は v1 で実装対象` にしてよい。

ただし、次は設計に明記して守る。

- 完全自動アカウントにする場合は Automated label と disclosure を前提化する
- 複数アカウントに同一または近似しすぎた投稿を流さない
- 自動 reply / 自動DM / auto-like / auto-follow は v1 非対象
- 投稿後の評価は `ポーリングのみ` ではなく、`Webhook + 定期再取得` を前提にしておく
- 自アカウント以外の X Content を保存する場合は、削除要求や停止に追随できる構造にする

#### XMCP の位置づけ

`XMCP` は考慮対象に入れるべきであり、むしろかなり有用。

ただし、役割を分ける。

- `XMCP を使う場面`
  - Codex など MCP 対応クライアントからの対話型 X 操作
  - 投稿案の最終確認後にそのまま投稿する
  - X 検索、ユーザー確認、下書き検証、手動寄りの運用
- `XMCP に寄せすぎない場面`
  - n8n からの完全無人バッチ
  - webhook / streaming 前提の監視
  - 長期トークン保持や常駐ワーカー

つまり、X 連携は 2 層で考える。

- `agent layer`
  - XMCP
  - Docs MCP
  - 手動確認、探索、対話型投稿
- `ops layer`
  - Python or direct API client
  - SQLite queue
  - scheduler / retries / metrics ingest

この分離が最も現実的。

### 5.2 Fanvue

Fanvue は `将来の正式 API 連携を見据えつつ、v1 は半自動` が安全。

理由:

- 公式の Developer Platform は存在する
- ただし一般向け API キーは段階的提供で、即時に全員が使える前提ではない

よって v1 の方針は次。

- `Fanvue package` を自動生成する
- 投稿本文、タイトル、タグ、画像束、導線メモを一式で出す
- API キーが取得できた時点で n8n or Python から接続する
- API 未提供の間は `半自動投稿` にとどめる
- API 未提供の期間でも、売上や subscriber の指標を手動エクスポートで取り込めるようにする
- intro / welcome / PTV / renewal を `投稿素材` と同格の first-class asset として持つ

つまり、`完全自動の主戦場はまず X`、`Fanvue は package 自動生成 + 投稿半自動化` で始める。

## 6. ディレクトリ設計

```text
/ai-beauty
  /characters
    /hero-001
      character.yml
      face_refs/
      outfit_refs/
      location_refs/
  /prompts
    /x-main
    /x-alt
    /fanvue
    /video
  /workflows
    /comfyui
      /base
      /x-main
      /fanvue
  /content_stock
    /hero-001
      /2026-04
        /raw
        /selected
        /rejected
        /x-main
        /x-alt
        /fanvue
        /video
  /queues
    x-posts.jsonl
    fanvue-packages.jsonl
  /routing
    route-map.csv
  /review
    fiftyone/
  /video
    templates/
    renders/
  /analytics
    /sql
    /exports
    /reports
  /ops
    posting-rules.md
    review-policy.md
    caption-playbook.md
  /scripts
    generate_jobs/
    queue_ops/
    metrics_ingest/
  /data
    beauty_ops.sqlite
    beauty_analytics.duckdb
```

## 7. データ設計

### 7.1 Account

`Account` は `キャラ` とは別に持つ。

- account_id
- platform
- handle
- role
  - `x_main`
  - `x_alt`
  - `fanvue`
- timezone
- automation_level
  - `manual`
  - `scheduled`
  - `semi_auto`
- disclosure_mode
- link_strategy
- max_similarity_score
- cadence_policy
- active

### 7.2 Character

`character.yml` に最低限持つ項目:

- id
- 表示名
- 想定年齢帯
- 顔の固定特徴
- 髪型
- 体型
- 肌トーン
- メイク
- 世界観
- 口調
- main 用トーン
- alt 用トーン
- paid 用トーン
- NG 条件

### 7.3 Prompt Template

テンプレは `文章` ではなく `構造化` する。

- template_id
- platform
- use_case
- positive_prompt
- negative_prompt
- shot_type
- lens
- location
- outfit
- pose_family
- emotion
- public_safe_default
- cta_style

### 7.4 Asset

各生成物に必ず残す。

- asset_id
- character_id
- workflow_id
- template_id
- seed
- sampler
- steps
- cfg
- model
- lora_set
- created_at
- review_status
- surface
  - `public_safe`
  - `paid_only`
  - `reject`
- phash
- similarity_group
- moderation_notes
- tags
- source_file
- preview_file

### 7.5 Content Package

投稿単位ではなく package 単位で管理する。

- package_id
- account_id
- platform
- character_id
- asset_ids
- caption
- cta
- hashtag_set
- route_id
- link_strategy
- uniqueness_hash
- scheduled_at
- publish_status
- published_post_id
- experiment_tags

### 7.6 Metrics Snapshot

- package_id
- captured_at
- source
- confidence
- likes
- replies
- reposts
- bookmarks
- views
- link_clicks
- profile_visits
- conversions
- renewals
- revenue

## 8. 生成パイプライン設計

### 8.1 1回の生成バッチ

1バッチは次の単位で回す。

- 1 character
- 1 template family
- 1 platform intent
- 8 to 32 variations

### 8.2 ワークフローの基本段

ComfyUI 側の標準段は次。

1. character reference 読み込み
2. model + LoRA + optional face consistency nodes
3. prompt injection
4. pose / camera / framing variation
5. batch generation
6. upscale / face-detail fix
7. metadata export
8. stock folder 保存

### 8.3 生成テンプレの最初の柱

v1 は次の 4 テンプレだけでよい。

- `daily-tease`
  - 日常の延長にラッキースケベ感を乗せる
- `workplace-afterhours`
  - 仕事終わり、残業、秘匿感
- `home-casual`
  - 部屋着、ソファ、洗面所、ベッド脇
- `outdoor-summer`
  - 水着未満から teaser に寄せやすい構図

### 8.4 動画の最小レイヤー

v1 でいきなり高度な video generation を主軸にしなくてよい。

最初は次の順で十分強い。

1. 生成済み静止画セットを確保する
2. close-up / mid / detail の差分を束ねる
3. FFmpeg で縦動画テンプレに流し込む
4. 必要な時だけ ComfyUI 側の動画系 workflow に広げる

この順にすると、画像の勝ち筋を壊さずに短尺動画面へ拡張できる。

## 9. レビュー設計

### 9.1 3段階レビュー

各 asset は次の順に見る。

1. `quality`
  - 顔崩れ
  - 指
  - 皮膚テクスチャ
  - 背景破綻
2. `character consistency`
  - 同一人物感
  - 髪 / 顔 / 体型のズレ
3. `surface classification`
  - public_safe
  - paid_only
  - reject

### 9.2 review 基準

`public_safe`

- X の公開面に出してもよい
- 第一印象が露骨すぎない
- 停止率は高いが凍結リスクを無理に上げない

`paid_only`

- teaser の続きとして有効
- 公開面に出すには強すぎる
- Fanvue 側の素材として保持

`reject`

- 品質破綻
- 年齢感が危険
- リアル人物への近似が強すぎる
- 露骨さではなく不自然さで不快

### 9.3 重複・近似チェック

複数アカウント運用では、品質より先に `重複リスク` を管理する。

- 画像は phash で近似判定する
- caption は類似度で判定する
- `main` と `alt` では、画像か文面のどちらか一方ではなく、原則両方に差分を入れる
- 同一キャラでも `目的が異なる面` として見えるレベルまで変える

ここは戦略上だけでなく、X の automation / spam ルール上も重要。

## 10. 投稿ストック設計

### 10.1 ストック単位

ストックは `画像1枚` ではなく、次のように束ねる。

- single hero shot
- 4枚カルーセル
- before/after variation
- close-up + mid-shot セット
- teaser + continuation set

### 10.2 キューの考え方

実運用では `SQLite を正本` にする。

- SQLite
  - live queue
  - publish state
  - retries
  - post ids
- JSONL
  - bootstrap
  - import / export
  - 手修正

つまり JSONL は便利な交換形式であり、`実行時の唯一の真実` にはしない。

`queues/x-posts.jsonl`

- account
- package_id
- scheduled_at
- priority
- retry_count

`queues/fanvue-packages.jsonl`

- package_id
- publish_ready
- requires_manual_publish
- assets_dir
- post_copy
- cta_copy

### 10.3 投稿頻度

最初の推奨値:

- X main: 2-4/day
- X alt: 1-3/day
- Fanvue: 1-2/day もしくは package 単位

ただし本数ではなく `素材残量` と `勝率` で調整する。

## 11. 自動投稿設計

### 11.1 X 自動投稿

n8n または Python ジョブで次を行う。

1. 指定時刻にキューから 1 package 取得
2. 画像の存在チェック
3. 重複 / 近似チェック
4. caption 文字数チェック
5. route_id と attribution mode を付与
6. 投稿
7. post_id を保存
8. Webhook 受信を有効にしつつ、10分後、1時間後、24時間後に指標取得予約

### 11.2 Fanvue 半自動投稿

v1 は次を自動化する。

1. package 生成
2. 画像束の出力
3. 本文、タグ、導線文面の出力
4. readiness check
5. 投稿待ちリスト化

API アクセスが取れたら次に進む。

6. n8n webhook or Python client で投稿
7. 投稿IDと売上指標を回収

### 11.3 非ゴールとして切るもの

v1 では次をやらない。

- X の自動返信
- X の自動DM
- 自動いいね / 自動フォロー
- 複数アカウントへの同時同文クロスポスト

## 12. 分析設計

### 12.1 Attribution

North Star を本当に追うには、`どの package がどの conversion を生んだか` を最低限追えないといけない。

そのため attribution は 2 層で持つ。

- `hard attribution`
  - package 単位の route_id
  - 短縮URLや campaign link
  - alt / teaser / CTA テスト向け
- `soft attribution`
  - profile link 導線
  - pinned post
  - 日別 / 週別 campaign window
  - main アカウント向け

metrics には source と confidence を持たせ、`確定値` と `推定値` を混ぜて扱わない。

### 12.2 North Star

North Star は次。

`X package あたりの paid conversion と renewal`

### 12.3 必ず切る分析軸

- character
- account
- template
- shot_type
- outfit
- location
- time_slot
- caption_type
- CTA_type
- route_id
- asset surface

### 12.4 毎週見る問い

- どの構図が profile visit を増やしたか
- どの caption が click を増やしたか
- どの teaser 群が subscribe を増やしたか
- どの package 群が renewal に寄与したか
- どの時間帯が main と alt で差があるか
- どの route 設計が hard attribution で強かったか

### 12.5 ダッシュボード

Metabase には最低限次を置く。

- 日次投稿数
- account 別 engagement
- template 別勝率
- top packages
- route 別 click / conversion
- X -> Fanvue conversion
- renewal 寄与パターン

## 13. 改善ループ設計

改善は `感想` ではなく `差分命令` に落とす。

例:

- 伏し目 close-up は保存率が高いので `daily-tease` に close-up 派生を追加
- 残業系 caption は click は強いが replies が弱いので CTA を softer に変更
- 強い angle は main で弱いが alt で強いので面ごとに分離

改善結果の反映先は次の 3 つだけにする。

- prompt template
- workflow preset
- caption playbook

## 14. 複数アカウント運用設計

複数アカウント前提でも、最初から複数キャラを同時に立ち上げない。

推奨順:

1. `hero-001`
2. `hero-001 / x-main`
3. `hero-001 / x-alt`
4. `hero-001 / fanvue`
5. その後に 2キャラ目の account cluster

先に増やすべきはキャラ数ではなく `面` である。

## 15. v1 の実装順

### Phase 1

- character 定義ファイル作成
- prompt template 4本作成
- stock フォルダ構成作成
- queue 仕様作成

### Phase 2

- ComfyUI workflow を固定
- Python から batch job 投入
- asset metadata を保存
- review フロー整備

### Phase 3

- X 投稿キュー自動実行
- 指標回収
- DuckDB 取り込み
- Metabase 可視化

### Phase 4

- Fanvue package 自動生成
- intro / welcome / PTV / renewal テンプレ化
- API access が取れたら Fanvue 連携追加

## 16. 現時点の意思決定

現時点で固定してよい判断は次。

1. Webアプリは作らない
2. ローカル中心の運用OSとして設計する
3. 生成本体は `ComfyUI`
4. 学習本体は `kohya-ss/sd-scripts`
5. 自動化は `n8n`
6. 分析は `DuckDB + Metabase`
7. X は v1 から自動投稿対象
8. Fanvue は `package 自動生成 + 半自動投稿` から始める
9. 最初は `1アカウント1キャラ` の cluster に集中する
10. 最初の勝負は `X main + X alt + Fanvue`
11. live queue の正本は SQLite
12. 複数垢の重複防止に phash / 類似度チェックを入れる
13. attribution は route_id と confidence 前提で持つ
14. 完全自動にする X アカウントは disclosure と Automated label を前提化する

## 17. 次に作るファイル

次に作るべき実ファイルはこの順。

1. `characters/hero-001/character.yml`
2. `ops/posting-rules.md`
3. `ops/review-policy.md`
4. `ops/caption-playbook.md`
5. `prompts/x-main/*.md`
6. `prompts/fanvue/*.md`
7. `queues/x-posts.jsonl`
8. `queues/fanvue-packages.jsonl`
9. `scripts/queue_ops/*.py`
10. `analytics/sql/*.sql`
11. `routing/route-map.csv`
12. `video/templates/*.md`
13. `settings/ops-config.yml`
14. `settings/codex-agent-config.yml`
15. `experiments/active-hypotheses.yml`
16. `learnings/weekly-review-YYYY-WW.md`
17. `learnings/weekly-review-template.md`

## 18. 参考 OSS / 公式情報

- ComfyUI: <https://github.com/comfyanonymous/ComfyUI>
- Stable Diffusion WebUI Forge: <https://github.com/lllyasviel/stable-diffusion-webui-forge>
- kohya-ss/sd-scripts: <https://github.com/kohya-ss/sd-scripts>
- OneTrainer: <https://github.com/Nerogar/OneTrainer>
- FiftyOne: <https://github.com/voxel51/fiftyone>
- n8n: <https://github.com/n8n-io/n8n>
- Huginn: <https://github.com/huginn/huginn>
- DuckDB: <https://github.com/duckdb/duckdb>
- Metabase: <https://github.com/metabase/metabase>
- FFmpeg: <https://github.com/FFmpeg/FFmpeg>
- Kutt: <https://github.com/thedevs-network/kutt>
- X API docs: <https://docs.x.com/x-api/introduction>
- X Developer Guidelines: <https://docs.x.com/developer-guidelines>
- X Get Post analytics: <https://docs.x.com/x-api/posts/get-post-analytics>
- X Account Activity API: <https://docs.x.com/x-api/account-activity/introduction>
- Fanvue Creator API key article: <https://help.fanvue.com/en/articles/11363222-creator-settings-request-api-keys>
- Fanvue API docs: <https://api.fanvue.com/docs/welcome>
