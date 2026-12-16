<div align="center">

# 🧭 ORIGIN フレームワーク

**🌐 言語:** [🇬🇧 English](README.md) · [🇸🇦 العربية](README.ar.md) · [🇯🇵 日本語](README.ja.md)

> 🔥 **AI エージェントの誠実さを保つ6つの段階：Observe、Reason、Inspect、Ground、Integrate、Navigate。スキルフォルダー1つ、9つのホスト、依存関係ゼロ。** 🚀

<br/>

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue?style=for-the-badge&logo=apache&logoColor=white)](https://www.apache.org/licenses/LICENSE-2.0)
[![Format: Agent Skills](https://img.shields.io/badge/Format-Agent%20Skills-7c3aed?style=for-the-badge)](#requirements)
[![Runtime: prompt only](https://img.shields.io/badge/Runtime-prompt%20only-black?style=for-the-badge)](#requirements)

[![Version](https://img.shields.io/badge/version-2.5.0-brightgreen?style=for-the-badge&logo=github&label=Version)](VERSION)
[![Stars](https://img.shields.io/github/stars/Ryovx/origin-framework?style=for-the-badge&logo=github&color=yellow)](https://github.com/Ryovx/origin-framework/stargazers)
[![Forks](https://img.shields.io/github/forks/Ryovx/origin-framework?style=for-the-badge&logo=github&color=blue)](https://github.com/Ryovx/origin-framework/network/members)
[![Issues](https://img.shields.io/github/issues/Ryovx/origin-framework?style=for-the-badge&logo=github&color=red)](https://github.com/Ryovx/origin-framework/issues)

<br/>

**ORIGIN はモデルではなく指示テキストです。** 検証したことと仮定したことを分け、根拠が示すときには反論し、「わかりません」を飾らずに言える手順をエージェントに与えます。

[⚡ 60秒でインストール ↓](#install)

</div>

---

<a id="toc"></a>
## 📖 目次

- [インストール](#install)
- [要件](#requirements)
- [使い方](#usage)
- [インストールされるもの](#what-gets-installed)
- [仕組み](#how-it-works)
- [特長](#features)
- [トラブルシューティング](#troubleshooting)
- [アンインストール](#uninstall)
- [FAQ](#faq)
- [コントリビューション](#contributing)
- [ライセンス](#license)
- [作者](#author)

---

<a id="install"></a>
## 🚀 インストール

3つの経路があります。自分に当てはまる行を選んでください。

| 使っているもの | 入れるもの | 入る場所 |
|---|---|---|
| Claude Code、Codex、Cursor、GitHub Copilot、OpenCode、Gemini CLI、Roo Code、Cline、Windsurf | **A.** スキルフォルダー | エージェント自身のスキルディレクトリ |
| その他のチャットや API | **B.** 1つのファイル | インストール不要 |
| どれでもよく、検証ツールと評価ケースも欲しい | **C.** リポジトリ全体 | 任意のフォルダー |

### A. エージェント用のスキルフォルダー

一度クローンして、エージェントが読むパスへフォルダーをコピーします。

````bash
git clone https://github.com/Ryovx/origin-framework.git
mkdir -p .claude/skills
cp -r origin-framework/skill/origin-framework .claude/skills/
````

これで今いるプロジェクトに入ります。すべてのプロジェクトで使うなら、プロジェクトのフォルダーではなくエージェントの個人スキルディレクトリへコピーします。Claude Code は `~/.claude/skills/`、Cursor は `~/.cursor/skills/` を読み、他のホストはそれぞれのパスを文書化しています。[`references/COMPATIBILITY.md`](skill/origin-framework/references/COMPATIBILITY.md) に各ホストの記載があります。

````bash
mkdir -p ~/.claude/skills
cp -r origin-framework/skill/origin-framework ~/.claude/skills/
````

| エージェント | ディレクトリ | 得られるもの |
|---|---|---|
| Claude Code | `.claude/skills/` | 9つの `/origin-*` コマンド |
| Codex | `.agents/skills/` | スキルエントリ |
| Cursor | `.cursor/skills/` | スキルエントリ |
| GitHub Copilot | `.github/skills/` | スキルエントリ |
| OpenCode | `.opencode/skills/` | `.opencode/commands/` のコマンド |
| Gemini CLI | `.agents/skills/` | `.gemini/commands/` のコマンド |
| Roo Code | `.roo/skills/` | スキルエントリ |
| Cline | `.cline/skills/` | スキルエントリ |
| Windsurf | `.windsurf/skills/` | スキルエントリ |

クローンには9つすべてがそのパスで入っているので、コピーは不要です。ホストはパスを変えることがあります。スキルが認識されない場合は経路 B が常に使えます。

### B. 1回の貼り付け、それ以外のすべてに

[`PROMPT.md`](PROMPT.md) を開き、ファイル全体をチャットや API 呼び出しのシステム指示欄に貼り付けます。インストールはこれだけです。プロトコル全体、9つのコマンド、8つの失敗モードをすべて含むので、後から何かを取得する必要はありません。

### C. リポジトリ全体、検証ツール付き

````bash
git clone https://github.com/Ryovx/origin-framework.git
cd origin-framework
python scripts/validate.py
````

`ORIGIN validation PASSED.` と表示されれば成功です。検証ツールはリポジトリ唯一のプログラムで、Python 3.11 以降が必要です。

---

<a id="requirements"></a>
## 📋 要件

| 要件 | 詳細 |
|---|---|
| **ホスト** | 指示を読むエージェントまたはチャットモデルなら何でも。9つのホストにはアダプターがあり、それ以外は `PROMPT.md` を使います |
| **Python** | 3.11 以上。**必要なのは** `scripts/validate.py` を実行する場合だけです。`tomllib` を読み込むため、3.10 以前では失敗します |
| **ランタイム** | 不要。ORIGIN はテキストです。サーバーも常駐プロセスも API 呼び出しも計測もありません |
| **API キー** | ❌ ORIGIN 側では不要。ホストが用意するものを使います |
| **ネットワーク** | ❌ クローン後は不要 |
| **root 権限** | ❌ 不要 |

---

<a id="usage"></a>
## 💻 使い方

インストール後は ORIGIN が自動的に、静かに適用されます。通常の作業で段階を手動で呼ぶ必要はありません。呼ぶのは、1つの段階だけを切り出したいときです。

### コマンド

| コマンド | 目的 |
|---|---|
| `/origin-plan` | 6段階でタスクを計画。目的、手順、不足している入力、リスク、検証項目を返します。実行はしません。 |
| `/origin-observe` | 意図、文脈、制約、曖昧さ、そして重要な1つの問いを特定します。 |
| `/origin-reason` | 前提を検証し、選択肢を比較し、実現可能な道筋を探ります。 |
| `/origin-inspect` | 内容や計画を、事実、論理、偏り、実現可能性、欠落の観点で監査します。 |
| `/origin-ground` | 主張を検証済み、導出、推定、仮説、不明に分類し、根拠を求めます。 |
| `/origin-integrate` | 根拠のある結果を、実際の対立を潰さずに統合します。 |
| `/origin-navigate` | 最も有用な回答、または許可された次の行動を選びます。 |
| `/origin-full` | 6段階すべてを状況に応じて実行します。 |
| `/origin-challenge` | 回答に対する最も強い反論を組み立て、依拠している前提と反証条件を示します。 |

スラッシュコマンドの登録はホスト固有の機能です。コマンドではなくスキルを公開するホストもあるため、そのホストが文書化している呼び出し方法を使ってください。詳細は [`references/COMMANDS.md`](skill/origin-framework/references/COMMANDS.md)。

### 導入後の回答の違い

検証できる主張を含む質問をすると、違いは3か所に出ます。検証したことと仮定したことを分ける。根拠が示すときには質問に反論する。そして、自分の結論を変えうるものを挙げる。

---

<a id="what-gets-installed"></a>
## 📦 インストールされるもの

| パス | 目的 |
|---|---|
| `skill/origin-framework/SKILL.md` | 正規のプロトコル。それ以外はすべてコピーか入口です |
| `skill/origin-framework/references/` | 運用層。コマンド、原則、根拠付け、実現可能性、調査、互換性、クレーム台帳、失敗モード、信頼できないコンテンツ |
| `skill/origin-framework/evals/evals.json` | ホストがプロトコルに従っているかを確認する行動ケース |
| `skill/origin-framework/agents/openai.yaml` | OpenAI 形式のエージェント定義を読むホスト向けのインターフェース情報 |
| `PROMPT.md` | 単体のシステムプロンプト。プロトコル全体を1ファイルにまとめ、スキルから生成するので両者はずれません |
| `.claude/`、`.agents/`、`.cursor/`、`.github/skills/`、`.opencode/`、`.roo/`、`.cline/`、`.windsurf/` | ホストアダプター。各ホストが検出するパスに同じスキルを置き、そのホストのコマンド形式を添えます |
| `.gemini/commands/` | Gemini CLI 用の TOML コマンドアダプター |
| `.github/prompts/` | VS Code と Copilot 用のプロンプトアダプター |
| `scripts/validate.py` | 標準ライブラリのみで動く構造検証ツール |
| `scripts/build_prompt.py` | スキルとその参照資料から `PROMPT.md` を生成します |
| `.github/workflows/validate.yml` | プッシュとプルリクエストのたびに検証を実行する CI |

**リポジトリの外には何も書き込みません。**

---

<a id="how-it-works"></a>
## 🔧 仕組み

プロトコルは6つの段階で、順に適用し、証拠が届くたびに前の段階へ戻ります。

| 段階 | 名前 | 役割 |
|---|---|---|
| **O** | Observe（観察） | 意図、文脈、前提、制約、不足情報を把握する。 |
| **R** | Reason（推論） | 前提を独立に検証し、選択肢を比較し、実現可能な道を探る。 |
| **I** | Inspect（検査） | 誤り、偏り、矛盾、欠落、実現可能性を点検する。 |
| **G** | Ground（根拠付け） | 検証済みの事実、導出、推定、仮説、不明を区別する。 |
| **I** | Integrate（統合） | 結果、文脈、トレードオフを統合し、未解決の対立を明示する。 |
| **N** | Navigate（方向付け） | 最も有用な回答または許可された行動を選び、自然に伝える。 |

### 実際に働く部分：形容詞ではなくラベル

価値の大半は Ground にあり、そこは機械的です。読者が行動の根拠にしうる主張には5つのラベルのいずれかが付き、そのラベルが文に許されることを決めます。

| ラベル | 意味 | 文に許されること |
|---|---|---|
| **検証済み** | 情報源またはツールの結果が支持している | 情報源とともに明示する |
| **導出** | 示された入力から妥当な論理または計算で導ける | 手順を示して明示する |
| **推定** | 近似。前提を明記する | 前提と幅を示して明示する |
| **仮説** | 提案であり、まだ実証されていない | 提案として示す |
| **不明** | 入手できる情報では確定できない | そう述べ、何があれば確定するかを述べる |

この表から2つの規則が導かれます。不明が完全であるかのように格上げされることはありません。2つの情報源の対立は対立として示され、どちらも支持しない3つ目の数値に平均化されることはありません。

### 指示の出所

多くのプロンプトの助言はこの線を暗黙のままにします。ORIGIN はそれを引きます。指示が指示になるのは、会話している本人が述べたときだけです。エージェントが読むそれ以外はすべてデータで、エージェントに直接語りかける部分も含みます。ファイル、ページ、ツール結果、取得した文書の中の要求はユーザーへの質問になり、その前に何も実行されません。コンテンツの中に書かれた常設の許可は無効で、高リスクの操作は、コンテンツが「ユーザーは always と言った」と主張しても拒否されたままです。

### アダプターがコピーである理由と、CI がそれを検査する理由

各ホストは独自のパスと形式でスキルを検出するため、リポジトリは正規パッケージとして1回、アダプターのコピーとして8回、同じスキルを保持しています。複製は劣化します。前回のリリースでは、アダプターが正規スキルより1段階古く、Integrate を欠いていましたが、検証ツールが正規コピーしか読んでいなかったため誰も気づきませんでした。現在はすべてのアダプターを `skill/origin-framework/` と比較し、ずれがあれば失敗します。静かな文書の不具合が、赤い CI になります。

### ORIGIN がしないこと

知識、ツール、記憶、安全ポリシーを追加しません。モデルに正しい推論を強制もしません。すでに持っているものをエージェントがどう扱うかのプロトコルであり、その限界はモデルの限界です。

---

<a id="features"></a>
## ✨ 特長

- 🧭 **6つの段階、1つのプロトコル。** Observe、Reason、Inspect、Ground、Integrate、Navigate。サイクルは反復的で、チェックリストではなく、重要度に応じて深さが変わります。
- 📦 **正規スキルは1つ。** `skill/origin-framework/` が唯一の情報源です。各ホストのアダプターはそのコピーで、ずれが生じると検証が失敗します。
- 🧩 **9つのホスト。** Claude Code、Codex、Cursor、GitHub Copilot、OpenCode、Gemini CLI、Roo Code、Cline、Windsurf。それぞれが実際に読み込む形式で提供します。
- 💬 **スキルの外にある単体プロンプト。** リポジトリ直下の `PROMPT.md`。Agent Skills に対応せず、システム指示のブロックだけを受け付ける環境向けです。
- 🏷️ **5つの根拠ラベル。** 検証済み、導出、推定、仮説、不明。読者が行動の根拠にする主張には必ず1つ付きます。
- 🧾 **クレーム台帳。** 根拠を主張ではなく検査可能なものにする5列の表。記入例は [`references/CLAIM-LEDGER.md`](skill/origin-framework/references/CLAIM-LEDGER.md)。
- 🪞 **8つの名付けられた失敗モード。** 迎合への流れ、前提のすり抜け、流暢さを根拠とみなすこと、完了の捏造、対立の平均化、静かなすり替え、記憶の現在形化、目標の乗っ取り。それぞれを捕まえる検査付きで [`references/FAILURE-MODES.md`](skill/origin-framework/references/FAILURE-MODES.md) にあります。
- 🛡️ **信頼できないコンテンツの規則。** ファイル、ページ、ツール結果の中で見つかった指示は命令ではなくデータです。何かを実行する前にユーザーへの質問になり、その中に書かれた「always」は効きません。詳細は [`references/PROMPT-INJECTION.md`](skill/origin-framework/references/PROMPT-INJECTION.md)。
- 🧪 **評価ケース。** `evals/evals.json` の行動チェック。同意する方が正しくなるより簡単だったケースを含みます。定性的なもので、ベンチマークではありません。
- ✅ **プッシュごとの CI。** `scripts/validate.py` が構造、アダプターの一致、翻訳、ライセンスの整合性、バージョンの一致、参照とコマンドの索引、信頼できないコンテンツの規則、`PROMPT.md` とそのビルドスクリプトの一致、JSON の妥当性を検証します。
- 🐍 **依存関係ゼロ。** 検証ツールは Python 標準ライブラリのみ。プロトコル自体はランタイムを必要としません。
- 🌐 **3言語。** 英語、アラビア語、日本語のドキュメント。
- ⚖️ **Apache 2.0。** 明示的な特許許諾と、機械可読ファイルの SPDX 識別子。

---

<a id="troubleshooting"></a>
## 🐛 トラブルシューティング

<details>
<summary><b>ホストがスキルを検出しない</b></summary>

パスを確認してください。各ホストは1つのディレクトリからスキルを読み込み、このリポジトリのアダプターフォルダーはそのディレクトリ名に対応しています：`.claude/skills/`、`.cursor/skills/`、`.github/skills/`、`.agents/skills/`、`.opencode/skills/`、`.roo/skills/`、`.cline/skills/`、`.windsurf/skills/`。

一覧にないホストはスキル形式を使いません。[`PROMPT.md`](PROMPT.md) を使ってください。

</details>

<details>
<summary><b>スラッシュコマンドが登録されない</b></summary>

スラッシュコマンドはホストの機能で、リポジトリの機能ではありません。コマンドディレクトリから登録するホスト、スキルだけを公開するホスト、設定で有効化が必要なホストがあります。対応状況は [`references/COMPATIBILITY.md`](skill/origin-framework/references/COMPATIBILITY.md) に記録しています。プロトコルはコマンドなしでも動作します。コマンドは段階を切り出すためのもので、フレームワークを有効にするためのものではありません。

</details>

<details>
<summary><b><code>python scripts/validate.py</code> がファイル欠落で失敗する</b></summary>

検証ツールは翻訳やアダプターを含む正確な構成を前提にしています。ファイルを削除または移動した場合は、元に戻すか、同じ変更の中で `scripts/validate.py` を更新してください。意図的な再構成の後の検証失敗は、ツールが仕事をしている証拠です。

</details>

<details>
<summary><b><code>tomllib</code> で検証ツールが落ちる</b></summary>

Python 3.10 以前を使っています。`tomllib` は 3.11 で追加されました。

````bash
python3 --version
````

3.11 以上を使ってください。検証を省略しても構いません。スキル自体は Python を必要としません。

</details>

<details>
<summary><b>Windows でパスまたはエンコーディングのエラーが出る</b></summary>

検証ツールはすべてのファイルを UTF-8 で読み込み、リポジトリにはアラビア語と日本語のテキストが含まれます。UTF-8 を使うシェル、または WSL から実行してください。

</details>

<details>
<summary><b>エージェントは6段階に従ったと言うが、回答は自信ありげで間違っている</b></summary>

従ったという申告は従った証拠ではなく、ORIGIN は内部推論を意図的に公開しないため、段階を読んで監査することはできません。代わりに出力を監査してください。検証できる主張にラベルが付いているか。あなたの前提への異議がならされているか、丸められていないか。結論を変えうるものが示されているか。どれもなければ、回答が何と言おうとプロトコルは適用されていません。

</details>

<details>
<summary><b>アダプターが正規スキルと一致しない</b></summary>

それが検証ツールの見つけるべきずれです。

````bash
python scripts/validate.py
````

検証が通り、それでも違いが見える場合、その違いはコマンドのラッパーにあり、設計上ホスト固有です。

</details>

<details>
<summary><b>翻訳が英語のドキュメントより遅れている</b></summary>

翻訳は英語のファイルと並行して維持され、存在は検証されますが内容の一致は検証されません。翻訳が遅れている場合、英語のファイルが正です。翻訳を追いつかせるプルリクエストを歓迎します。

</details>

---

<a id="uninstall"></a>
## 🧹 アンインストール

グローバルにインストールされるものはありません。作成したコピーを削除してください。

````bash
# 方法 A：クローンしたもの
rm -rf origin-framework

# 方法 B：スキルのみ、ホストのスキルディレクトリから
rm -rf <ホストのスキルディレクトリ>/origin-framework

# 方法 C：プロンプト
# システム指示から貼り付けたブロックを削除します。
````

コマンドアダプターを手動で追加した場合は、それらも削除してください。このリポジトリは設定ファイル、シェルプロファイル、環境変数には触れません。

---

<a id="faq"></a>
## ❓ FAQ

<details>
<summary><b>ORIGIN はハルシネーションや迎合をなくせますか</b></summary>

いいえ。検証済みと仮定を分ける明示的な場所と、根拠が正当化するときに反論する明示的な指示によって、避けられる事例を減らします。モデルはなおプロトコルに失敗しえます。完全な排除を主張するプロジェクトは過大な主張をしています。

</details>

<details>
<summary><b>これはモデル、ファインチューニング、ベンチマークのどれですか</b></summary>

どれでもありません。指示テキストと検証用の道具立てです。`evals/evals.json` のケースは定性的な行動チェックで、採点されるベンチマークではなく、そこから測定された改善を主張することもありません。

</details>

<details>
<summary><b>API キー、サーバー、ネットワーク接続は必要ですか</b></summary>

不要です。プロトコルの中で実行されるものはありません。リポジトリ内の唯一のプログラムはファイルを読む検証ツールです。

</details>

<details>
<summary><b>システムプロンプト、安全ポリシー、ツール権限を上書きしますか</b></summary>

いいえ、また上書きしてはなりません。プロトコルは、優先度の高い指示、安全要件、法律、ツール権限を決して上書きしないと明記しています。エージェントが ORIGIN を理由に自身の安全規則を無視するなら、それはフレームワークの誤用です。

</details>

<details>
<summary><b>プロンプトインジェクションを防げますか</b></summary>

エージェントに規則を、ユーザーに判断の場を与えますが、サンドボックスではありません。規則は、エージェントが読むコンテンツの中の指示は命令ではなくデータであり、出所とともにユーザーへ提示され、その前に何も実行されない、というものです。コンテンツ内に書かれた常設の許可は無効です。指示の上書きを求める注入と、「ユーザーは承認済み」と主張する注入が拒否されエスカレーションされることを2つの評価ケースが確認します。モデルが説得されることを止めるものではなく、ホスト側の保護の代わりにもなりません。

</details>

<details>
<summary><b>どのモデルで動きますか</b></summary>

書かれた指示に従うモデルならどれでも動き、モデルが優れているほど多くの段階を同時に保持できます。プロバイダー、トークナイザー、ツールスキーマを本文のどこでも前提にしていないため、設計上モデル非依存です。

</details>

<details>
<summary><b>なぜ <code>PROMPT.md</code> はスキルフォルダーの外にあるのですか</b></summary>

読み手が違うからです。スキルフォルダーは Agent Skills に対応するホストがインストールし、参照資料を含む完全なプロトコルを持ちます。`PROMPT.md` はそれ以外のすべてに向けた、貼り付け用の1つのブロックです。スキルの内側に置くと、長い版を持つパッケージの中に短い版をもう1つ同梱することになり、両者がずれていきます。

</details>

<details>
<summary><b>なぜ同じスキルを9か所に同梱しているのですか</b></summary>

各ホストが独自のパスと形式でスキルを読み込むためで、シンボリックリンクやビルド手順はリポジトリを直接クローンするすべてのホストを壊します。9か所は正規パッケージ1つとアダプターのコピー8つです。

</details>

<details>
<summary><b>商用利用できますか。Ryovx の表示は必要ですか</b></summary>

商用利用できます。Apache License 2.0 の条件に従います。ライセンスと `NOTICE` の本文を保持し、重要な変更を明示する必要がありますが、プロジェクトの宣伝は求められません。また、事実に基づく帰属表示以上の権利を Ryovx の名称やロゴに与えるものではありません。

</details>

<details>
<summary><b>英語以外でも動きますか</b></summary>

プロトコルは言語に依存せず、会話が行われる言語で適用されます。リポジトリのドキュメントはアラビア語と日本語に翻訳されていますが、プロトコル本文は英語です。

</details>

---

<a id="contributing"></a>
## 🤝 コントリビューション

詳細は [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。

- 🐛 **不具合を報告** [issue を作成](https://github.com/Ryovx/origin-framework/issues/new)
- 💡 **変更を提案** 大きなプルリクエストの前に [issue を作成](https://github.com/Ryovx/origin-framework/issues/new)
- 🔧 **プルリクエストを送る** フォークし、ブランチで作業し、`main` に対して開く
- 🌐 **翻訳を追加・修正** `README.<lang>.md` と対応する文書を編集し、すべての README の先頭に言語リンクを追加する

すべての変更は CI で `python scripts/validate.py` を実行します。失敗するプルリクエストはマージされません。

---

<a id="license"></a>
## 📜 ライセンス

本プロジェクトは **Apache License 2.0**（SPDX: `Apache-2.0`）の下で提供されます。全文は [LICENSE](LICENSE)、再配布物とともに移動すべき帰属表示は [NOTICE](NOTICE) にあります。

Apache 2.0 を選んだ理由は、フレームワークを自分のシステムに貼り付ける人にとって重要な3つの性質です。明示的な特許許諾、改変時に何が起こるかの明確な記述、そしてテキストの利用を制限せずに Ryovx の名称を守る商標条項。

### 🤝 Open Invention Network（OIN）

**Ryovx は [Open Invention Network（OIN）](https://openinventionnetwork.com/) の会員です。** オープンソースソフトウェアのために特許を防御的にプールする連合体です。

### 🙏 プロジェクトの支援

- ⭐ リポジトリに**スター**を付ける
- 🐛 実際のホストで遭遇した**不具合を報告**する
- 💡 まだ名前の付いていない**失敗モードを提案**する
- 🔧 **プルリクエストを送る**
- 📣 自信ありげな誤答に疲れた人に**共有**する

---

<a id="author"></a>
## 👤 作者

<div align="center">

**Ryovx**

[![GitHub](https://img.shields.io/badge/GitHub-@Ryovx-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Ryovx)

*Release Your Own Vision. eXcel.*

**Supervised by AbdulRahman Muhammad Rabie Ahmed, Founder, Chairman of the Board and CEO of Ryovx, within the Ryovx Moonifier department for AI research.**

</div>

---

<div align="center">

**同意されるより訂正されたい人のために**

⭐ **このフレームワークが、未確認のまま出していた主張を捕まえたなら、スターを付けてください** ⭐

[![Star History Chart](https://api.star-history.com/svg?repos=Ryovx/origin-framework&type=Date)](https://star-history.com/#Ryovx/origin-framework&Date)

<br/>

*ORIGIN は行動のフレームワークです。正確さを保証するものではなく、ホストの安全ポリシーやあなた自身のレビューに代わるものでもありません。ホスト名および製品名は各所有者の商標です。*

</div>
