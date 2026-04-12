# AI Beauty Studio Strategy Master

最終更新: 2026-04-12

この文書は、AI Beauty Studio の現状戦略、プロダクトコンセプト、運用モデル、判断基準、参考情報を 1 本にまとめた内部用の母艦ドキュメントです。
目的は、次の 4 つをこの 1 ファイルだけで把握できるようにすることです。

- 何を作ろうとしているのか
- どうやって伸ばすのか
- どこに収益化の重心を置くのか
- 何を避けるべきか

本資料は公開用の説明ではなく、現時点の運用仮説と product 判断の作業台です。
確定事実と、この repo 向けの判断を混ぜないため、外部公開情報に基づく部分は「確認済み」、そこから導く運用判断は「判断」と明記します。

## 1. いまの結論

最も筋が良い現状戦略は、次の形です。

- 公開面は `SFW で普通に伸びる人格メディア` として設計する
- 公開面は `adult-coded だが public-safe` な緊張感を lane ごとに分けて設計する
- 強い収益訴求は公開面から分離し、主課金は Fanvue に寄せる
- 最初は `1キャラ集中` で勝ち筋を作る
- 価値の中心を `画像生成そのもの` ではなく、`キャラ資産管理 + 媒体別パッケージ化 + 導線分析` に置く
- repo の v1 は、すべてのチャネルを直接抱えるのではなく、`X 公開面` と `Fanvue 有料面` を回すコントロールルームとして絞る
- `x_main` と `x_alt` は露出差ではなく `distance / texture / profession / continuation pressure` で分ける
- 運用単位は `1アカウント1キャラ` の cluster とし、複数アカウント運用は将来前提に含める

要するに、このプロジェクトは「AI 美女画像を作るツール」ではなく、`AI 美女メディア事業の OS` を作る方向が正しい。

## 2. この repo で今つくっているもの

repo の現状定義は、次の 1 ループに集約されている。

`Setup -> Ops -> Insights -> Settings`

これは [README.md](../README.md)、[walkthrough.md](../walkthrough.md)、[backend/libs/studio-contracts/src/index.ts](../backend/libs/studio-contracts/src/index.ts) から読み取れる現状の product shape である。

### 2.1 v1 の product shape

- `Setup`
  - キャラクターバイブル
  - プロンプトテンプレート
  - 公開側 CTA / ハッシュタグ / チェックリスト
  - 公開安全ラインと有料側ガイドライン
- `Ops`
  - 生成
  - レビュー
  - `public_safe` / `paid_only` の振り分け
  - X 公開パッケージ作成
  - Fanvue 有料パッケージ作成
- `Insights`
  - 公開側メトリクス
  - 有料側メトリクス
  - クリックから売上までのファネル記録
- `Settings`
  - 認証
  - API base
  - X 接続
  - Fanvue の手動エクスポート先

### 2.2 現在の中心オブジェクト

現状の shared contract から、この product の中心オブジェクトは次の通り。

| オブジェクト | 意味 | 戦略上の役割 |
| --- | --- | --- |
| `StudioCharacterProfile` | キャラクタープロフィール | キャラ資産の中核 |
| `StudioPromptTemplate` | 生成テンプレート | 媒体・用途別の型 |
| `StudioGeneratedAsset` | 生成済みアセット | 品質確認と面ごとの適性判断の単位 |
| `StudioContentDraft` | 公開文面と有料文面を同居させた下書き | 1 素材から複数面へ展開する母体 |
| `PublicPostPackage` | X 用パッケージ | discovery の実行単位 |
| `PaidOfferPackage` | Fanvue 用パッケージ | 課金の実行単位 |
| `FunnelMetrics` | 公開面と有料面の成果記録 | 学習ループの単位 |

### 2.3 現状の review policy

repo の現状 product で重要なのは、`承認 = 投稿可` ではない点。

- 承認済みアセットは必ず `public_safe` か `paid_only` に振り分ける
- `paid_only` は X 公開パッケージ化できない
- X 公開パッケージはアクティブな X アカウントがないと作れない
- v1 の非ゴールとして、複数公開チャネルの同時運用や Fanvue 直接自動投稿は抱えない

この設計は正しい。理由は、AI 美女領域では `伸ばす面` と `売る面` と `守る面` を分けること自体が product 価値になるからである。

## 3. プロジェクトのコンセプト

### 3.1 何者になるべきか

この repo のコンセプトは、次の一文で置くのがよい。

`一貫した AI キャラクター資産を、公開面と有料面に安全に変換し、成果まで追跡する小さな運用 OS`

ここで重要なのは、画像生成の品質だけを競わないこと。
画像生成は今後さらにコモディティ化するので、差別化軸は次に置くべき。

- キャラの一貫性
- 差分素材の蓄積
- 媒体別の出し分け
- 公開から課金までの導線設計
- リスク境界の明示
- 学習可能なメトリクス

### 3.2 勝ち筋の前提

現状の仮説として、勝ち筋は次にある。

- `1枚の神画像` より `同一人物を量産できること`
- `露骨さ` より `SFW で普通に止まる見た目`
- `全部を 1 アカウントでやること` より `面ごとの役割分担`
- `投稿本数` より `再現可能な素材設計`
- `インプレッション` だけより `公開面 -> 課金面 -> 継続` の流れ

## 4. 現在の戦略仮説

### 4.1 戦略の骨子

現状の全体戦略は次の形が自然。

- 本垢 = 信用、世界観、会話、長期資産
- 短尺動画面 = 新規流入
- 裏垢 = 実験、強い teaser、導線テスト
- Fanvue = 主課金
- Telegram = 補助導線、VIP、退避先

ただし、repo の v1 で直接扱う範囲は次に絞る。

- いま product に入っている面
  - X 公開面
  - Fanvue 有料面
- いま product の外にあるが戦略上は重要な面
  - TikTok
  - Instagram Reels
  - Telegram
  - YouTube Shorts
  - Reddit
  - Pinterest

このズレは問題ではない。むしろ正しい。
product は `全部入り` ではなく、現時点で最も管理したいボトルネックから作るべきであり、この repo はその意味で `X -> Fanvue` に絞った方が強い。

### 4.2 いま最も重要な判断

いま最重要の判断は以下。

1. まずは `1キャラ集中`
2. 公開面は原則 `SFW discovery`
3. 強い収益訴求は有料面に寄せる
4. 画像単体ではなく `キャラ差分ライブラリ` を作る
5. 伸びる投稿ではなく `伸ばせる運用システム` を作る

### 4.3 Character Portfolio Unit

複数アカウント前提で設計する場合でも、運用単位は `1アカウント1キャラ` の cluster に切る。

- 1 つの character cluster は `x_main`, `x_alt`, `fanvue` の 3 面を同一人物で持つ
- 同じキャラを複数の公開 cluster に同時投入しない
- 2 キャラ目以降は `1キャラ集中` を壊すのではなく、`1 cluster ごとに人格と導線を完結させる` 形で増やす
- repo 上では複数キャラの canon を持ってよいが、`settings/ops-config.yml` の `active_character` はその時点で作業中の cluster を指す
- したがって、設計思想は `single character forever` ではなく `single character per account cluster` と解釈するのが実務に合う

## 5. チャネル戦略

### 5.1 X

#### 確認済み

2026-04-10 時点で確認した [X Adult Content Policy](https://help.x.com/en/rules-and-policies/adult-content) では、2024 年 5 月の方針として、合意のある成人向けヌードや性的表現は適切なラベル付きで共有可能だが、プロフィール画像やバナーなど高可視面では不可とされている。

同日時点で確認した [X’s Creator Monetization Standards](https://help.x.com/en/rules-and-policies/content-monetization-standards) では、成人向け・性的コンテンツは restricted monetization の対象カテゴリとして扱われている。

同日時点で確認した [Your media settings](https://help.x.com/en/rules-and-policies/media-settings) では、敏感な内容を継続的に投稿する場合、アカウント全体の media setting を sensitive にする運用が求められ、誤ラベルが続くと X 側がアカウント設定を変更することがある。

#### 判断

- X は `成人向けを許す場` ではあるが、`強く伸ばす場` と `強く売る場` を同時に満たすとは限らない
- 本垢は `SFW 寄りの世界観面` に寄せた方が安定する
- 露出や強い teaser は別面に分離した方がよい
- X monetization を主軸にするのではなく、`discovery / relationship / routing` の面として使うのが自然
- ただし `public_safe` は `弱い色気しか出せない` という意味ではなく、`adult-coded で explicit nudity 一歩手前` の強い tension を surface ごとに制御する意味で捉える
- `x_main` は `close distance`, `body_milk_gloss`, `glasses selection`, `after-hours light texture` を軸にし、`x_alt` は `nightwear`, `private-room`, `foot-forward`, `wet skin`, `bartender / trainer after-hours` を担う

### 5.2 TikTok

#### 確認済み

2026-04-10 時点で確認した [TikTok Community Guidelines: Integrity and Authenticity](https://www.tiktok.com/community-guidelines/en/integrity-authenticity) では、2025-08-14 公開、2025-09-13 発効の方針として、現実らしく見える AI 生成または大幅編集コンテンツにはラベルが必要とされている。

同ページでは、次が明示されている。

- 私人の likeness を同意なく使うことは禁止
- sexualized / fetishized / victimizing depictions は禁止
- reused or unoriginal content は FYF 不適格になりうる
- automation や fake engagement に類する挙動は禁止

#### 判断

- TikTok は discovery 面として強いが、`SFW・ラベル・オリジナル性` が前提
- AI 美女領域でも、露骨さより `普通に回る短尺` に寄せる方が安全
- 量産するほど、`差分不足 = スパム寄り` になるリスクが増える
- repo v1 で直接統合しないのは妥当

### 5.3 Instagram / Meta

#### 確認済み

2026-04-10 時点で確認した [Meta Recommendation Guidelines](https://about.fb.com/news/2020/08/recommendation-guidelines/) では、許可されるが推薦面では広く出さない種類のコンテンツがあることが公開されている。

2026-04-10 時点で確認した [Trial Reels](https://about.fb.com/news/2024/12/trial-reels-try-content-non-followers-first-see-what-perfoms-best/) では、2024-12-10 の発表として、Trial Reels は非フォロワーに先に見せ、72 時間の反応で follower 向け共有に進めることができる。

2026-04-10 時点で確認した [Instagram debuts a Reels-first experience](https://about.fb.com/news/2025/09/in-india-instagram-debuts-a-reels-first-experience-for-its-mobile-app/) では、Instagram の成長が short-form video と messaging に強く支えられていること、Reels と DMs が中心導線であることが説明されている。

#### 判断

- Instagram は `世界観` と `非フォロワー検証` と `DM 関係構築` の面として強い
- 露骨な訴求を recommendation 面でやるほど不利になりやすい
- IG を主課金先ではなく、`worldbuilding + test + relationship` として見るのが自然
- repo 側が将来 IG を扱うなら、Reels と DM を意識した package が必要

### 5.4 Fanvue

#### 確認済み

2026-04-10 時点で確認した [Is AI content allowed on Fanvue?](https://help.fanvue.com/en/articles/9538738-is-ai-content-allowed-on-fanvue) では、AI 生成コンテンツは許可されているが、AI であることの明確な開示が必要とされている。

同ページでは次も明示されている。

- deepfake / face-swap も許可されうるが、元モデルの verification が必要
- misleading または harmful な AI コンテンツは禁止
- AI コンテンツは moderation の対象であり、"Reasonable Person's Test" を通る必要がある
- 未成年に見える、または未成年を意図して想起させる内容は許されない

2026-04-10 時点で確認した [Public Profile & Intro Video Guidelines](https://help.fanvue.com/en/articles/13176203-public-profile-intro-video-guidelines) では、public discovery media には nudity や implied nudity が不可であり、AI 画像を使う場合は明確な disclosure が必要とされている。

2026-04-10 時点で確認した [Top 6 ways to get your first fan on Fanvue](https://help.fanvue.com/en/articles/7860525-top-6-ways-to-get-your-first-fan-on-fanvue) では、intro video、welcome message、discoverability、初期コンテンツ量が初動に重要だとされている。

2026-04-10 時点で確認した [3 steps to make your first $10k on Fanvue](https://help.fanvue.com/en/articles/9527004-3-steps-to-make-your-first-10k-on-fanvue) では、intro video が subscriber count を大きく押し上げた例、welcome / PTV 導線、価格設定、promotion の重要性が説明されている。

2026-04-10 時点で確認した [Tips to Retain Subscribers](https://help.fanvue.com/en/articles/9527118-tips-to-retain-subscribers) では、継続投稿、DM、接続維持、vault / scheduling の活用が retention の基礎として案内されている。

#### 判断

- Fanvue はこの戦略における主課金面として最も自然
- ただし `公開 discovery 面` と `課金面` の境界は Fanvue 内部でも存在する
- 有料面の価値は `投稿` だけでなく `intro / welcome / PTV / renewal` で決まる
- repo 側の product 差別化は、Fanvue 用 package を単に export するだけでなく、`初期導線` と `継続運用素材` まで持つと強い

### 5.5 Telegram

#### 確認済み

2026-04-10 時点で確認した [Telegram Star subscriptions](https://core.telegram.org/api/subscriptions) では、Stars を使った月額 subscription が可能であり、月次自動更新の仕組みが用意されている。

#### 判断

- Telegram は Fanvue の完全代替というより、`preview / VIP / 退避先 / 補助課金` に向く
- いきなり主課金先を分散させると運用が重くなる
- まずは Fanvue 主軸、Telegram は二段目がよい

### 5.6 YouTube Shorts

#### 確認済み

2026-04-10 時点で確認した [Disclosing use of altered or synthetic content](https://support.google.com/youtube/answer/14328491) では、現実らしく見える altered / synthetic content には disclosure が必要とされている。

同日時点で確認した [YouTube channel monetization policies](https://support.google.com/youtube/answer/1311392) では、reused content や、最小限の変更で使い回した大量テンプレ型コンテンツは monetization 上不利になりうる。

#### 判断

- YouTube Shorts は補助 discovery としては有望
- ただし `量産しやすい = 収益化しやすい` ではない
- 同型テンプレの大量展開は危険
- 現段階では最優先チャネルではない

### 5.7 Reddit

#### 確認済み

2026-04-10 時点で確認した [Reddit’s Approach to Content Recommendations](https://support.reddithelp.com/hc/en-us/articles/23511859482388-Reddit-s-Approach-to-Content-Recommendations) では、成熟向け・センシティブな内容は、一般向け推薦には載りにくく、購読や明確な関心がある場合に限って限定的に扱われることが説明されている。

#### 判断

- Reddit は広域 discovery より `意図の強い人を拾う場`
- niche な興味やコミュニティ単位の流入には向く
- 広くバズらせる主戦場にはしない方がよい

### 5.8 Pinterest

#### 確認済み

2026-04-10 時点で確認した [Commercial and Branded Content Guidelines](https://policy.pinterest.com/en/commercial-and-branded-content-guidelines) では、商用性の明示、広告関連ルール順守、不正確・欺瞞的表現の回避が求められている。

同日時点で確認した [Pinterest Transparency Report H2 2024](https://policy.pinterest.com/en/transparency-report-h2-2024) では、Pinterest は adult or sexually exploitative content を場に合わないものとして扱っている。

#### 判断

- Pinterest はこのプロジェクトの主戦場ではない
- moodboard や SFW スタイル訴求には使えても、優先度は低い
- いまの repo に入れる理由は薄い

## 6. 運用モデル

### 6.1 生成より先に作るべきもの

最初に作るべきは画像そのものではなく `Character Bible` である。

最低限必要なのは次。

- 顔の固定資料
- 角度差分
- 表情差分
- 髪型とメイクの固定条件
- 体型と年齢感の固定条件
- 衣装セット
- ロケーションセット
- 口調、人格、世界観のメモ
- 公開面トーン
- 有料面トーン
- 週の生活導線
- 仕事服 / 私服 / alt 用の wardrobe capsule
- そのキャラが最も強く見える camera bias

### 6.1.1 Life Density Requirement

画像が良くても、生活密度が薄いと数日で別人化しやすい。
そのため各 cluster の canon には最低限次が必要。

- `weekday rhythm`: どんな流れで一日を過ごすか
- `signature places`: よく現れる場所
- `wardrobe capsule`: 仕事服, 私服, alt lane の服
- `camera bias`: 顔と体を最も安定して見せる距離と角度
- `voice guide`: caption の語尾と空気感
- `continuity contract`: teaser の続きをどう回収するか

複数アカウントを回す時ほど、この `life density` が duplicate 防止にも効く。

### 6.2 キャラ資産はグリッドで持つ

静止画 1 枚ごとの成功より、次のような `差分ライブラリ` を持つ方が強い。

- 2x2 グリッド
- 3x3 グリッド
- split 構図
- outfit board
- expression board
- location board

この考え方の利点は次。

- 顔の一貫性を崩しにくい
- 短尺動画化しやすい
- teaser と paid set を切り分けやすい
- キャラの運用コストが下がる

### 6.3 この repo の最小ループ

repo の v1 で回す最小ループは次。

1. Character を決める
2. Template を作る
3. Generate する
4. Review する
5. `public_safe` / `paid_only` に分ける
6. 1 つの Draft に公開文面と有料文面を持たせる
7. X package と Fanvue package を切り出す
8. 結果を `FunnelMetrics` に戻す

このループを壊さないことが、今の product では最重要。

## 7. コンテンツ設計

### 7.1 面ごとの役割

| 面 | 役割 | 期待する反応 | 出すべきもの |
| --- | --- | --- | --- |
| X 本垢 | 世界観、信用、会話 | profile visit、bookmark、軽い関係形成 | SFW 画像、軽い CTA、人格投稿 |
| 短尺動画面 | 新規流入 | 再生、保存、共有、プロフィール遷移 | ダンス、雰囲気、日常風ショート |
| X 裏垢 | 実験、強い導線 | 反応差分、クリック差分 | teaser、強めの文面、導線テスト |
| Fanvue | 主課金 | subscription、PTV、renewal | teaser 先の本編、継続投稿、welcome |
| Telegram | 補助導線 | 再訪、通知反応、VIP 化 | preview、更新通知、限定告知 |

### 7.2 公開面の原則

公開面で優先すべきこと。

- 一目で見分けがつくキャラ性
- 露骨さより止まる見た目
- コメントや保存が起きる人格性
- 継続閲覧したくなる生活感や物語性

公開面で優先しないこと。

- 最初から強く売ること
- 露骨な表現で無理に attention を取ること
- 1 枚ごとの過剰最適化

### 7.3 有料面の原則

有料面で優先すべきこと。

- 公開面との連続性
- 期待を裏切らない導線
- 初回登録直後の体験設計
- 継続課金の理由づくり

有料面は、単に `より強い画像を置く場所` ではなく、`関係を継続させる設計場所` と捉えた方がよい。

### 7.4 Sexy Tension Lane Design

今回の research integration で明文化すべき、repo の sexy tension 設計は次の通り。

- 基本思想は `露骨な性的表現` ではなく、`adult-coded で強めの色気を explicit nudity 一歩手前で止める設計`
- `x_main` は `close_distance_eye_contact`, `body_milk_gloss`, `tight_knit_bodyline`, `office tease`, `glasses selection CTA` のような mild fetish を使ってよい
- `x_alt` は `nightwear_drop_strap`, `private_room_matching_set`, `foot_forward_pov`, `wet_skin_sheen`, `bartender_afterglow`, `trainer_afterpractice`, `pool_party_heat` を主戦力にしてよい
- `Fanvue` は `same face / same outfit / same mood` を守った continuation で回収し、急な別人化や bait-and-switch はしない
- `職業フェチ` は `制服コスプレ` ではなく、`仕事道具`, `照明`, `終業後の空気`, `距離感`, `selection CTA` で作る
- `skin texture fetish` は `wet fabric` と同格で扱い、`body milk`, `lotion`, `汗艶`, `golden-hour skin` を texture lane として使う

surface ごとの基本レバーは次のように固定する。

| surface | winning levers | keep out |
| --- | --- | --- |
| `x_main` | `close distance`, `body_milk_gloss`, `glasses_catalog_tease`, `office after-hours light`, `chair compression with crossed legs` | `point-read`, `explicit wet tee`, `school-coded`, `voyeur` |
| `x_alt` | `nightwear`, `private-room matching set`, `foot-forward full-body intimacy`, `wet_skin_sheen`, `bartender / trainer after-hours` | `sole macro`, `toe close-up`, `crotch-led`, `public-voyeur` |
| `fanvue` | `same-scene continuation`, `matching set continuation`, `trainer afterpractice continuation`, `private-room continuation` | `bait-and-switch`, `random escalation`, `顔や年齢感の drift` |

## 8. 収益化モデル

### 8.1 収益化の重心

現時点では、主課金は Fanvue に寄せるのが最も自然。

理由は次。

- AI creator 前提の公開ルールがある
- disclosure の前提が明確
- public discovery media と subscriber media が分かれている
- intro video、welcome、DM、PTV、renewal の運用知見が help center 上にある

### 8.2 収益の階段

収益化の段階は次の順で考える。

1. `公開面で興味を持たせる`
2. `プロフィールやリンクを踏ませる`
3. `Fanvue で subscribe させる`
4. `welcome で初回体験を良くする`
5. `継続投稿と会話で renewal を取る`

### 8.3 初期に必要な有料面素材

repo として将来支援価値が高い素材。

- intro video 用スクリプト
- welcome message テンプレ
- PTV 導線テンプレ
- renewal incentive テンプレ
- readiness gate
  - 何本たまったら公開するか
  - どの素材が public discovery に出せるか
  - どの素材は subscriber 面専用か

## 9. KPI と学習ループ

### 9.1 north star

v1 の north star は、単純なインプレッションではなく次がよい。

`公開 package あたりの paid conversion と renewal`

### 9.2 先行指標

公開面で先に見る指標。

- profile visits
- link clicks
- bookmarks / saves
- shares / reposts
- replies / comments

### 9.3 後行指標

有料面で見る指標。

- landing visits
- subscriber conversions
- renewals
- revenue

### 9.4 運用品質指標

product 側でも見るべき指標。

- review 通過率
- `public_safe` 比率
- `paid_only` 比率
- face inconsistency 率
- anatomy / AI texture での差し戻し率
- draft 作成までのリードタイム
- package 作成までのリードタイム

### 9.5 学習の単位

学習単位は `投稿` ではなく、できるだけ `package` と `キャラ` と `テンプレ` に寄せた方がよい。

見たい問いは次。

- どのキャラが profile visit を最も生むか
- どのテンプレが click を最も生むか
- どの CTA が paid conversion に効くか
- どの package 群が renewal に寄与するか

## 10. プロダクトに落とすべき差別化ポイント

### 10.1 Character Bible を厚くする

単純な prompt 管理では弱い。
次まで含めて `Character Bible` にした方がよい。

- 固定顔情報
- 角度差分
- 表情差分
- 衣装差分
- ロケーション差分
- tone guide
- public / paid の境界メモ
- life rhythm
- wardrobe capsule
- camera bias
- caption voice
- continuity contract

### 10.2 媒体別 package を前提にする

1 つの素材から、次の package を切れる状態が理想。

- X 本垢用
- X 裏垢用
- 短尺動画用
- Fanvue 用
- Telegram 用

repo の現状は `X` と `Fanvue` の 2 面だが、設計思想はこの先まで見据えてよい。

### 10.3 risk control を機能として持つ

AI 美女領域では、risk control は別紙ではなく product の中核機能。

欲しい機能は次。

- 面ごとの安全ライン
- `public_safe` / `paid_only` の理由づけ
- 高可視面に使ってはいけない素材の判定
- disclosure が必要な面の明示
- 似すぎた量産物への警告

### 10.4 Insights を売上導線で見る

Insights は vanity metrics の棚にしない。

- 伸びた投稿
- 売れた package
- 続いた subscriber

この 3 つを接続して見られることが重要。

## 11. 30 日の実行ロードマップ

### Week 1

- 1 キャラだけ決める
- Character Bible を作る
- 2x2 / 3x3 / split グリッドをそろえる
- 公開面トーンと有料面トーンを分ける

### Week 2

- テンプレを 3 種類程度に絞る
- `public_safe` を前提に回せる生成ループを作る
- X package の型を整える
- Fanvue 用の最低限の teaser / body / checklist を整える

### Week 3

- welcome message
- intro video 用素材
- 初期 Fanvue 導線
- Insights に残すべき memo フォーマット

### Week 4

- どのキャラ / テンプレ / CTA が効くかを評価
- 勝ち筋が見えた型だけ増やす
- 勝ち筋が見えないなら 2 キャラ目に行かない

## 12. 非ゴール

現時点で非ゴールに置くべきもの。

- 最初から複数キャラを並行運用すること
- すべての公開面を同時に統合すること
- Fanvue への完全自動投稿を急ぐこと
- 露骨さで短期的な attention を取ること
- 権利処理の曖昧な real body face-swap 前提で進めること
- 量産テンプレだけでどの媒体でも押し切れると考えること

## 13. 実務上の注意

### 13.1 クリエイター記事のノウハウと公式ルールは別

X Articles や creator guide は実務ヒントとしては価値がある。
ただし、公式に保証された方法ではない。
そのため product の判断は、必ず公式ルールと切り分けて考える。

### 13.2 成人向けを本垢の中心にしない

X では許容があっても、`許容される` と `伸びやすい` は別。
しかも monetization も別。
本垢は守り、導線や課金は別レイヤーに寄せる方が安定する。

### 13.3 量産は便利だが、それ自体がリスクにもなる

TikTok や YouTube は、オリジナリティ不足や reused content に敏感。
量産のためには、差分率を管理する発想が必要。

### 13.4 discovery 面でも public discovery media の基準は厳しい

Fanvue の public profile / intro video ですら、nudity や implied nudity は不可で、AI disclosure も必要。
つまり、`売る面ですら入口はかなり SFW` という認識が必要。

## 14. この資料からの意思決定

現時点での推奨意思決定は次。

1. この repo は `AI 美女メディア事業の OS` として定義する
2. v1 は `X 公開面 + Fanvue 有料面` の制御に集中する
3. 最初は `1 account cluster = 1 キャラ集中` で勝ち筋を作り、cluster 単位で増やす
4. 公開面は `public_safe discovery` を維持しつつ、adult-coded tension を lane ごとに分ける
5. 主課金は Fanvue
6. product 差別化は `キャラ資産管理 + package 化 + funnel 計測`
7. risk control を product 中核に置く
8. `x_main`, `x_alt`, `fanvue` の差分は露出差より `distance / texture / profession / continuation pressure` で作る
9. 複数アカウントを回す時も `1アカウント1キャラ` と `cluster 間 duplicate block` を崩さない

## 15. 今後の拡張余地

今後拡張余地があるもの。

- TikTok / Instagram 向け package の正式化
- Telegram preview / VIP 流し込み
- intro / welcome / renewal 素材の自動生成支援
- 差分率やリスクの自動チェック
- キャラごとの LTV 観測

ただし、今はまだ拡張より `v1 の主ループを強くする` 方が優先。

## 16. 参考ソース

### 16.1 repo 内の基礎資料

- [README.md](../README.md)
- [walkthrough.md](../walkthrough.md)
- [backend/libs/studio-contracts/src/index.ts](../backend/libs/studio-contracts/src/index.ts)
- [docs/ai-beauty-monetization-research.md](./ai-beauty-monetization-research.md)

### 16.2 公式公開情報

2026-04-10 に確認。

- X Adult Content Policy: <https://help.x.com/en/rules-and-policies/adult-content>
- X Creator Monetization Standards: <https://help.x.com/en/rules-and-policies/content-monetization-standards>
- X Media Settings: <https://help.x.com/en/rules-and-policies/media-settings>
- TikTok Integrity and Authenticity: <https://www.tiktok.com/community-guidelines/en/integrity-authenticity>
- Meta Recommendation Guidelines: <https://about.fb.com/news/2020/08/recommendation-guidelines/>
- Instagram Trial Reels: <https://about.fb.com/news/2024/12/trial-reels-try-content-non-followers-first-see-what-perfoms-best/>
- Instagram Reels-first experience: <https://about.fb.com/news/2025/09/in-india-instagram-debuts-a-reels-first-experience-for-its-mobile-app/>
- Fanvue AI policy: <https://help.fanvue.com/en/articles/9538738-is-ai-content-allowed-on-fanvue>
- Fanvue Public Profile & Intro Video Guidelines: <https://help.fanvue.com/en/articles/13176203-public-profile-intro-video-guidelines>
- Fanvue first fan tips: <https://help.fanvue.com/en/articles/7860525-top-6-ways-to-get-your-first-fan-on-fanvue>
- Fanvue first $10k guide: <https://help.fanvue.com/en/articles/9527004-3-steps-to-make-your-first-10k-on-fanvue>
- Fanvue retention tips: <https://help.fanvue.com/en/articles/9527118-tips-to-retain-subscribers>
- Telegram Star subscriptions: <https://core.telegram.org/api/subscriptions>
- YouTube altered or synthetic content disclosure: <https://support.google.com/youtube/answer/14328491>
- YouTube monetization policies: <https://support.google.com/youtube/answer/1311392>
- Reddit recommendations: <https://support.reddithelp.com/hc/en-us/articles/23511859482388-Reddit-s-Approach-to-Content-Recommendations>
- Pinterest commercial guidelines: <https://policy.pinterest.com/en/commercial-and-branded-content-guidelines>
- Pinterest transparency report: <https://policy.pinterest.com/en/transparency-report-h2-2024>

### 16.3 補助資料

- CreatorIQ report: <https://www.creatoriq.com/hubfs/2024%20Reports/AI%20Influencers%2C%20Authenticity%2C%20and%20the%20Future%20of%20Creator%20Marketing_Report-compressed.pdf>
- seed article references
  - <https://x.com/athcanft/status/2041009042437665220>
  - <https://x.com/davidim/status/2040307600651350063>
  - <https://x.com/Reon_X_1000man/status/2039295502114828724>
  - <https://x.com/suu2u33/status/2039910087289098494>
