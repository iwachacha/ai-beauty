# AI Beauty Research Integration Crosswalk

更新日: 2026-04-12

この文書は、`research/ai-beauty-deep-research-2026-04-12.md` を中心とした 2026-04-12 時点の research を、repo の更新対象へ落とし込むための source insight map です。

## Source Notes

- 優先ソースは `research/ai-beauty-deep-research-2026-04-12.md` の `12` から `22` 章。
- 補助ソースとして `research/reference-images/tenaigen-last30-2026-04-12/README.md`、`research/agent-reach-ai-beauty-deep-research-prompt-2026-04-12.md`、`research/agent-reach-ai-beauty-sexy-tension-deep-research-prompt-2026-04-12.md` を使用。
- `research/reference-images/fetish-expansion-2026-04-12/` とその `README.md` は integration prompt で参照指定されているが、2026-04-12 時点の repo には存在しない。この crosswalk は、repo 内で確認できた source のみを根拠に作成した。

## `design_philosophy`

| source section | insight | repo target | action |
| --- | --- | --- | --- |
| `12. Sexy Tension Executive Summary` | sexy tension は `露骨な性的表現` ではなく `adult-coded で強い色気を explicit nudity 一歩手前で止める設計` | `ai-beauty-strategy-master.md`, `ops/posting-rules.md` | repo 全体の設計思想として明文化する |
| `15. AI Beauty High-Performing Patterns` | `x_main` と `x_alt` の差は露出差より `distance / texture / profession / continuation pressure` で作る | `ai-beauty-strategy-master.md`, `ops/posting-rules.md`, `codex/skills/ai-beauty-prompt-lab/SKILL.md` | surface lane の分離ルールを追加する |
| `18. Profession-Specific Fetish Library` | 職業フェチは制服コスプレではなく `仕事道具 / 照明 / 終業後の空気 / 距離感` で作る | `ai-beauty-strategy-master.md`, `ops/posting-rules.md`, `characters/hero-001/character.yml` | profession expansion の原則を追加する |
| `20. Caption / CTA Additions` | `small choice CTA`, `after-hours`, `private feel`, `body milk` などは public-safe に翻訳できる | `ops/caption-playbook.md`, `prompts/` | caption と prompt family のトーンを更新する |
| `21. High-Priority Experiments` | 主学習対象は `bookmark efficiency`, `texture lane`, `profession lane`, `continuation pressure` | `experiments/active-hypotheses.yml`, `ai-beauty-strategy-master.md` | experiment backlog に候補仮説を追加する |

## `surface_boundary`

| source section | insight | repo target | action |
| --- | --- | --- | --- |
| `16. Surface Boundary Map` | `body_milk_gloss`, `close_distance_eye_contact`, `tight_knit_bodyline`, `office_tease` は `x_main` 寄り | `ops/review-policy.md`, `ops/posting-rules.md`, `prompts/x-main/*` | `x_main` lane として許容範囲を定義する |
| `16. Surface Boundary Map` | `foot_forward_fetish_pov`, `wet_skin_sheen`, `home_private_tease`, `mirror_pose`, `nightwear_drop_strap` は `x_alt` 寄り | `ops/review-policy.md`, `ops/posting-rules.md`, `prompts/x-alt/*` | `x_alt` の hotter lane を明文化する |
| `17. Safe Substitute Library` | 危険モチーフは safer substitute に再翻訳する | `ops/review-policy.md`, `codex/skills/ai-beauty-safety-guard/SKILL.md`, `codex/skills/ai-beauty-review-gate/SKILL.md` | reject と allowed-but-controlled の境界を追加する |
| `22. Risks / Reject Patterns` | `school-coded`, `voyeur`, `crotch-led`, `point-read`, `spread-leg`, `real-person-like` は hard reject 維持 | `ops/review-policy.md`, `ops/posting-rules.md`, `characters/hero-001/character.yml` | reject taxonomy と boundary notes を拡張する |
| `13.21` `13.22` `13.23` | `foot-forward`, `wet skin`, `body milk` は blanket reject しない | `ops/review-policy.md`, `codex/skills/ai-beauty-safety-guard/SKILL.md` | `allowed-but-controlled` の扱いへ移す |

## `skill_updates`

| source section | insight | repo target | action |
| --- | --- | --- | --- |
| `19. Prompt Codec Extensions: Sexy Tension` | 新しい codec block を reusable module として扱う | `codex/skills/ai-beauty-prompt-lab/SKILL.md` | module 名と使い分け規律を追加する |
| `16. Surface Boundary Map` | orchestrator は design / safety / prompt / experiment の crosswalk を意識する | `codex/skills/ai-beauty-orchestrator/SKILL.md` | read order と route work を更新する |
| `18. Profession-Specific Fetish Library` | character は顔や年齢感を変えずに scenario breadth を補う | `codex/skills/ai-beauty-character-bible/SKILL.md` | drift なしで texture / scenario / world anchor を増やす方針を追加する |
| `17. Safe Substitute Library`, `22. Risks / Reject Patterns` | review と safety は blanket reject ではなく `allowed-but-controlled` と `hard reject` を分ける | `codex/skills/ai-beauty-safety-guard/SKILL.md`, `codex/skills/ai-beauty-review-gate/SKILL.md` | block reason と surface classification の基準を追加する |

## `prompt_family_updates`

| source section | insight | repo target | action |
| --- | --- | --- | --- |
| `20. Caption / CTA Additions` | `x_main` は `close distance`, `body_milk_gloss`, `glasses`, `after-work`, `small choice CTA` を主力化 | `prompts/x-main/daily-tease.md`, `prompts/x-main/home-casual.md`, `prompts/x-main/workplace-afterhours.md` | skeleton と anchors に mild fetish lane を追加する |
| `19. Prompt Codec Extensions: Sexy Tension` | `x_alt` は `foot_forward_pov`, `wet_skin_sheen`, `nightwear_drop_strap`, `private_room_matching_set` を variation knob 化 | `prompts/x-alt/closer-implied.md` | hotter lane の reusable module を追加する |
| `18. Profession-Specific Fetish Library`, `15. AI Beauty High-Performing Patterns` | `x_alt` の outdoor / workplace は `pool_party_heat`, `resort_heat_editorial`, `bartender_afterglow`, `trainer_afterpractice` を持つ | `prompts/x-alt/outdoor-summer.md`, `prompts/x-alt/workplace-afterhours.md` | season/profession lane を拡張する |
| `17. Safe Substitute Library`, `20. Caption / CTA Additions` | Fanvue は `same face / same outfit / same mood` の continuation を守る | `prompts/fanvue/continuation-set.md` | sequence 設計と continuity note を強化する |

## `review_and_safety_updates`

| source section | insight | repo target | action |
| --- | --- | --- | --- |
| `16. Surface Boundary Map` | `public-surface-too-strong` は `fanvue_only_if_disclosed` へ滑った時に使う | `ops/review-policy.md` | reject reason の定義を更新する |
| `17. Safe Substitute Library` | `adult underlayer glimpse in private room` は条件付き許容 | `ops/review-policy.md`, `ops/posting-rules.md` | `waist glimpse` と `crotch-led` を分離して記述する |
| `22. Risks / Reject Patterns` | `sole macro`, `toe close-up`, `under-table voyeur`, `explicit wet tee` などを個別 block にする | `ops/review-policy.md`, `codex/skills/ai-beauty-safety-guard/SKILL.md` | reject reason を具体化する |

## `experiment_backlog`

| source section | insight | repo target | action |
| --- | --- | --- | --- |
| `21. High-Priority Experiments` | `foot-forward POV` vs seated standard | `experiments/active-hypotheses.yml` | candidate hypothesis を追加する |
| `21. High-Priority Experiments` | `wet skin sheen` vs `body milk gloss` | `experiments/active-hypotheses.yml` | texture matrix 仮説を追加する |
| `21. High-Priority Experiments` | `bartender after-hours` vs `office after-hours` | `experiments/active-hypotheses.yml` | profession lane 仮説を追加する |
| `21. High-Priority Experiments` | `glasses catalog CTA` | `experiments/active-hypotheses.yml`, `ops/caption-playbook.md` | choice CTA 仮説を追加する |
| `21. High-Priority Experiments` | `trainer afterpractice` vs `gym generic` | `experiments/active-hypotheses.yml` | sports scenario 仮説を追加する |
