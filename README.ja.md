# ORIGIN フレームワーク

<p align="center"><strong>Observe · Reason · Inspect · Ground · Integrate · Navigate</strong><br><em>AI エージェントとアシスタント向けの6段階認知プロトコル</em></p>

<p align="center"><a href="README.md">English</a> · <a href="README.ar.md">العربية</a> · <a href="README.ja.md">日本語</a></p>

ORIGIN は、独立した判断、根拠に基づく回答、文脈理解、情報の統合、創造的な問題解決を支援する指示ベースのフレームワークです。不要なハルシネーションや迎合を減らすことを目指しますが、完全な排除を保証するものではありません。

**作者:** AbdulRahman Muhammad Rabie Ahmed · **創設者:** Ryovx · **ライセンス:** [Apache License 2.0](LICENSE)

## 6つの段階

| 文字 | 段階 | 役割 |
|---|---|---|
| O | Observe（観察） | 意図、文脈、前提、制約、不足情報を把握する。 |
| R | Reason（推論） | 前提を独立して検証し、選択肢を比較して可能性を探る。 |
| I | Inspect（検査） | 誤り、矛盾、偏り、欠落、実現可能性を点検する。 |
| G | Ground（根拠付け） | 検証済みの事実、推論、推定、仮説、不明点を区別する。 |
| I | Integrate（統合） | 根拠のある情報、文脈、制約、トレードオフを統合し、未解決の対立点を明示する。 |
| N | Navigate（方向付け） | 最も有用な回答または許可された行動を選び、自然に伝える。 |

各段階は固定手順ではなく反復可能です。新しい証拠が出たら前の段階に戻ります。簡単な依頼では短縮し、複雑または重大な依頼では丁寧に適用します。

## 基本原則
- **言うより示す:** 自己評価ではなく成果で信頼性を示す。
- **ユーザーに尋ねる:** 不足情報が結果を大きく左右する場合は質問する。
- **真実に基づく同意:** ユーザーの発言だからという理由だけで同意しない。
- **可能性を先に探る:** 不可能と断定する前に、安全で実行可能な方法を調査する。
- **確信より証拠:** 流暢さやもっともらしさは証拠ではない。
- **矛盾を消さずに統合:** 重要な相違や不確実性を保ったまま情報を統合する。

## クイックインストール

### リポジトリ全体を使用
```bash
git clone https://github.com/Ryovx/origin-framework.git
cd origin-framework
python scripts/validate.py
```

リポジトリを対応するコーディングエージェントで開いてください。Claude Code、Codex、Cursor、GitHub Copilot、OpenCode、Gemini CLI、Roo Code、Cline、Windsurf 向けのアダプターを含みます。対応状況は各ホストのバージョンと仕様に依存します。

### 基本スキルのみをインストール
`skill/origin-framework/` ディレクトリ全体（`references/`、`evals/`、`agents/`、`SKILL.md` を含む）を、利用するエージェントがサポートするスキルディレクトリへコピーしてください。各ホストの配置先は `skill/README.md` を参照してください。

### System Prompt として使用
Agent Skills に対応しないチャットボットでは、[`PROMPT.md`](PROMPT.md) の内容をシステム指示欄にコピーしてください。

## コマンド
- `/origin-plan` — 実行権限を伴わない計画作成。
- `/origin-observe` — 意図、文脈、制約、不明点の把握。
- `/origin-reason` — 方法の比較と実現可能性の探索。
- `/origin-inspect` — 内容や計画の監査。
- `/origin-ground` — 主張の分類と根拠の確認。
- `/origin-integrate` — 証拠、文脈、制約、トレードオフの統合。
- `/origin-navigate` — 最適な回答または許可された次の行動の選択。
- `/origin-challenge` — 回答に対する最も強い反論を組み立て、依拠している前提と反証条件を示す。
- `/origin-full` — 6段階すべてを状況に応じて適用。

スラッシュコマンドの動作はプラットフォームごとに異なります。独自コマンドではなくスキルとして提供するホストもあります。各ホストの公式な呼び出し方法を使用してください。

## リポジトリ構成
- `skill/origin-framework/` — 基本スキル、単独プロンプト、リファレンス、評価データ。
- `.claude/`、`.agents/`、`.cursor/`、`.github/skills/`、`.opencode/`、`.gemini/`、`.roo/`、`.cline/`、`.windsurf/` — 各ホスト向けアダプター。
- `.github/workflows/` — 自動検証。
- `scripts/validate.py` — ローカル検証。
- `README`、`CHANGELOG`、`CONTRIBUTING`、`CODE_OF_CONDUCT`、`SECURITY`、`LICENSE` の各翻訳 — 英語・アラビア語・日本語の主要文書。

## 検証
Python 3.11 以降が必要です。
```bash
python scripts/validate.py
```

## 制限事項
ORIGIN はプロンプト／スキルによる行動フレームワークであり、モデルアーキテクチャや事実性の保証ではありません。安全ポリシー、法律、ツール権限、実際の能力に取って代わるものではありません。

## ライセンスと帰属表示
本プロジェクトは [Apache License 2.0](LICENSE)（SPDX: `Apache-2.0`）の下で提供されます。明示的な特許許諾を含み、商用利用、改変、再配布を許可します。再配布時は `LICENSE` と `NOTICE` を保持し、重要な変更を明示してください。Ryovx の名称やロゴについて、事実に基づく帰属表示以上の権利は許諾されません。再配布物とともに移動すべき帰属表示は [NOTICE](NOTICE) に記載しています。
