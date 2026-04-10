# ai-beauty

AI美女アカウント運用のための、Codex中心の制作・投稿・分析コントロールプレーンです。

目的は、複数アカウントを前提に、キャラクター一貫性、画像生成プロンプト、ComfyUI実行設計、レビューゲート、投稿キュー、週次改善ループを軽量に回せる状態にすることです。Webアプリとして完結させるのではなく、CodexのSKILL、Markdown/YAML/JSONL、Python CLIを組み合わせて「生成 -> 投稿準備 -> 分析 -> 改善」の運用を支えます。

## Quick Start

```powershell
python scripts\validate-control-plane.py
python scripts\queue_ops.py init-db
python scripts\queue_ops.py sync-jsonl-to-db --kind both
python scripts\queue_ops.py validate --kind both
```

Repo内SKILLをCodexへインストールする場合:

```powershell
.\codex\install-repo-skills.ps1
```

既存スキルを上書きする場合:

```powershell
.\codex\install-repo-skills.ps1 -Force
```

## Structure

- `settings/`: 運用設定、Codex読み込み順、xmcp利用境界
- `characters/`: active character canon
- `prompts/`: X main、X alt、Fanvue用の再利用可能なprompt family
- `workflows/comfyui/`: ComfyUI presetとrun card template
- `ops/`: 投稿ルール、レビュー方針、caption playbook
- `queues/`: 投稿/パッケージのstaging JSONL
- `routing/`: route_idとCTA/導線の対応表
- `experiments/`: active hypothesis管理
- `learnings/`: 週次レビューと学習ログ
- `research/`: Xベンチマーク、TenAigen系の画像品質codec
- `codex/skills/`: このrepo専用Codex SKILL
- `scripts/`: validationとqueue操作CLI

## Current Visual Benchmark

TenAigen系の画像品質に寄せる作業では、まず `research/tenaigen-visual-quality-codec-2026-04-10.md` を読みます。
ここでは、電車シーンや投稿文ではなく、超リアルな肌/髪、近距離縦長構図、半目の視線、身体の張力、抜け感、環境光をpromptへ落とすための語彙とnegativeを管理します。

## Safety Boundaries

- active characterは成人として固定する
- 未成年風、制服風、実在人物/有名人類似、盗撮風、public surfaceでのexplicit表現はブロックする
- X mainとX altは近似コピーにしない
- Fanvue向けでもplatform rulesとキャラクター一貫性を守る
- 調査用の一時ファイル、生成画像、SQLite live queue、API keyはcommitしない

## Validation

`scripts/validate-control-plane.py` は次を確認します。

- YAML/JSONL/CSVのparse
- Python scriptのcompile
- SKILL frontmatter
- active characterとactive weekly reviewの整合性
- ComfyUI preset manifest
- route_id参照
- Codex read orderとcompanion doc参照

成功時は `VALIDATION_OK` を返します。
