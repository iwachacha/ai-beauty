# Character Roster Guide

この repo は `1アカウント1キャラ` を前提にしつつ、複数の character cluster を持てる。

## Operating Rule

- 1 つの character cluster は `x_main`, `x_alt`, `fanvue` を同一人物で持つ
- `settings/ops-config.yml` の `active_character` は、その時点で編集・生成・review の中心に置く character を指す
- `settings/account-roster.yml` は cluster 単位の運用設計を持つ
- 別 character の canon, prompt, asset, caption を混ぜない
- 複数 cluster を回しても、1 投稿と 1 package は必ず 1 character canon に固定する

## Current Roster

| character_id | status | cluster | concept |
| --- | --- | --- | --- |
| `hero-001` | active | `airi-jp-core` | Tokyo after-hours lifestyle beauty |
| `hero-002` | incubating | `minseo-kr-core` | Seoul night-chic gallery beauty |
| `hero-003` | incubating | `linxue-cn-core` | Shanghai editorial soft-power beauty |

## Directory Contract

各 character directory には最低限次を置く。

- `character.yml`
- `face_refs/`
- `outfit_refs/`
- `location_refs/`

reference 素材がまだ無い段階でも、directory は先に作っておく。

## Canon Density Rule

`character.yml` は見た目メモだけで終わらせない。実運用では次まで揃って初めて `同じ人が暮らしている` 状態を保ちやすい。

- `worldbuilding`: 職業、週次の生活導線、持ち物
- `lifestyle_system`: よくいる場所、私生活の癖、生活リズム
- `wardrobe_capsule`: 仕事服、私服、alt 用の衣装群
- `camera_bias`: その人らしく見える構図、避ける構図
- `voice_guide`: caption の温度感、よく使う言い回し、禁止語彙
- `continuity_contract`: `x_main -> x_alt -> fanvue` をつなぐ時に崩してはいけないもの

複数 cluster を回す場合は、顔だけでなく `都市`, `職業`, `光`, `服`, `語彙`, `route` の組み合わせでも別人化する。
