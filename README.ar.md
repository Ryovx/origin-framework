# 🧭 إطار ORIGIN

**Observe · Reason · Inspect · Ground · Integrate · Navigate**

[English](README.md) · [日本語](README.ja.md) · [中文](README.zh.md) · **العربية**

[![Validate](https://github.com/Ryovx/origin-framework/actions/workflows/validate.yml/badge.svg)](https://github.com/Ryovx/origin-framework/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/Ryovx/origin-framework)](https://github.com/Ryovx/origin-framework/releases)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-6f42c1)](https://agentskills.io/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25326180.svg)](https://doi.org/10.5281/zenodo.25326180)

ORIGIN مجلد مهارة واحد يحمل نصّ تعليمات لوكلاء البرمجة بالذكاء الاصطناعي. الوكيل الذي يتبعه يمشي في ست مراحل، ويضع على كل ادّعاء حامل للقرار وسمًا يبيّن كيف عرفه، ويتعامل مع أي تعليم يجده داخل ملف أو صفحة أو نتيجة أداة على أنه بيانات، لا طلبًا من صاحب العمل.

لا شيء هنا يُنفَّذ. لا خادم، ولا نداء API، ولا قياس عن بُعد، ولا اعتمادية تُثبَّت.

## 🔭 المراحل الست

| | المرحلة | ما يفعله الوكيل |
|---|---|---|
| 🔭 | **Observe** | يقرأ الهدف والسياق والقيود والافتراضات وما ينقص |
| 🧠 | **Reason** | يختبر المقدّمات، ويقارن المسارات، ويجد الممكن |
| 🔍 | **Inspect** | يفحص الخطأ والتناقض والتحيّز والإغفال وقابلية التنفيذ |
| 📌 | **Ground** | يوسم كل ادّعاء حامل للقرار بكيفية معرفته، ويتحقق عند اللزوم |
| 🧩 | **Integrate** | يدمج النتائج بالسياق ويُبقي التعارض الحقيقي ظاهرًا |
| 🧭 | **Navigate** | يجيب السؤال الحقيقي، أو ينفّذ الفعل المسموح بالصيغة المطلوبة |

المراحل تتكرر، وعمق كل مرحلة يتبع حجم الأمر.

## ⚙️ الأوضاع

`/origin` هو المدخل. مع وضعٍ ينفّذه ويتوقف عند حدّه، وبدون وضع يسأل أيّها، وينتظر الجواب.

| الوضع | ما ينفّذه | يتوقف قبل |
|---|---|---|
| `full` | المراحل الست بحسب الثقل | لا شيء |
| `plan` | تخطيط المهمة عبر المراحل | التنفيذ |
| `create` | بناء المُخرَج | لا شيء |
| `validate` | تدقيق المادة: العيوب وأوسمة الدليل والحجة المضادة | تغيير أي شيء |
| `observe` `reason` `inspect` `ground` `integrate` `navigate` | مرحلة واحدة | بقية الدورة |
| `challenge` | أقوى حجة ضد الجواب | إعادة الكتابة |

## 🚀 التثبيت

```bash
sh -c "$(curl -fsSL https://raw.githubusercontent.com/Ryovx/origin-framework/main/install.sh)"
```

و`--all` و`--project DIR` و`--yes` للتثبيت دون تفاعل.

يتحقق المثبّت من كل ملف مقابل `MANIFEST.sha256` قبل أن يكتب، ويستبدل كل مجلد مهارة بإعادة تسمية، فلا يبقى تنزيل منقطع ولا معدَّل.

## 🤖 الوكلاء المدعومون

كل صف يذكر مجلدات المهارات التي تنصّ عليها وثائق الوكيل نفسه.

| الوكيل | مجلدات المهارات | الوثائق |
|---|---|---|
| Amp | `.agents/skills/`, `~/.agents/skills/`, `~/.config/amp/skills/`, `.claude/skills/` | [ampcode.com](https://ampcode.com/docs/customize/skills) |
| Claude Code | `~/.claude/skills/`, `.claude/skills/` | [code.claude.com](https://code.claude.com/docs/en/skills) |
| Cline | `.cline/skills/`, `.clinerules/skills/`, `~/.cline/skills/`, `.claude/skills/` | [docs.cline.bot](https://docs.cline.bot/features/skills) |
| Codex | `~/.agents/skills/`, `.agents/skills/`, `/etc/codex/skills/` | [learn.chatgpt.com](https://learn.chatgpt.com/docs/build-skills) |
| Cursor | `~/.cursor/skills/`, `.cursor/skills/`, `~/.agents/skills/`, `.agents/skills/` | [cursor.com](https://cursor.com/docs/context/skills) |
| DeepSeek Harness (`dsh`) | `~/.dsh/skills/`, `~/.agents/skills/`, `.agents/skills/` | [deepseek-harness](https://github.com/deepseek-ai/deepseek-harness/tree/master/packages/skill/skill-filesystem) |
| Gemini CLI | `.gemini/skills/`, `~/.gemini/skills/`, `.agents/skills/`, `~/.agents/skills/` | [geminicli.com](https://geminicli.com/docs/cli/skills/) |
| GitHub Copilot | `.github/skills/`, `.copilot/skills/`, `.agents/skills/`, `.claude/skills/`, `~/.copilot/skills/`, `~/.agents/skills/` | [docs.github.com](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Google Antigravity | `.agents/skills/`, `~/.gemini/antigravity/skills/`, `~/.gemini/antigravity-cli/skills/`, `~/.gemini/skills/` | [antigravity.google](https://antigravity.google/docs/skills) |
| JetBrains AI Assistant | `.agents/skills`, `.claude/skills`, `.codex/skills`, `~/.claude/skills`, `~/.codex/skills` | [jetbrains.com](https://www.jetbrains.com/help/ai-assistant/agent-skills.html) |
| Kilo Code | `.kilo/skills/`, `~/.kilo/skills/`, `.agents/skills/`, `.claude/skills/`, `.github/skills/` | [kilocode.ai](https://kilocode.ai/docs/features/skills) |
| Kiro | `.kiro/skills/`, `~/.kiro/skills/`, `.agents/skills/`, `~/.agents/skills/` | [kiro.dev](https://kiro.dev/docs/skills/) |
| opencode | `.opencode/skills/`, `~/.config/opencode/skills/`, `.agents/skills/`, `.claude/skills/` | [opencode.ai](https://opencode.ai/docs/skills) |
| Qwen Code | `.qwen/skills/`, `.agents/skills/`, `~/.agents/skills/` | [qwen-code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/) |
| Replit Agent | `.agents/skills/` | [docs.replit.com](https://docs.replit.com/replitai/skills) |
| Roo Code | `.roo/skills/`, `~/.roo/skills/`, `.agents/skills/`, `~/.agents/skills/` | [docs.roocode.com](https://docs.roocode.com/features/skills) |
| Warp | `.warp/skills/`, `.agents/skills/`, `.claude/skills/`, `.codex/skills/` | [docs.warp.dev](https://docs.warp.dev/agents/capabilities/skills/) |
| Windsurf (Devin Desktop) | `.windsurf/skills/`, `.devin/skills/`, `.agents/skills/`, `~/.config/devin/skills/` | [docs.windsurf.com](https://docs.windsurf.com/windsurf/cascade/skills) |
| Zed | `.agents/skills/`, `~/.agents/skills/` | [zed.dev](https://zed.dev/docs/ai/skills) |

الصيغة هي معيار Agent Skills المفتوح: مجلد يحمل `SKILL.md` يسمّي الـfront matter فيه المهارة. وثائق البائعين تتغيّر، فراجع الصفحة المرتبطة بالوكيل الذي تستخدمه.

## 🗂 ما في هذا المستودع

| المسار | المحتوى |
|---|---|
| `skill/origin/` | المهارة: `SKILL.md`، وثمانية ملفات مرجعية، وحالات السلوك، والرخصة |
| `install.sh` | المثبّت: الكشف، والتحقق من البيان، والاستبدال الذرّي |
| `MANIFEST.sha256` | بصمة SHA-256 لكل ملف في `skill/origin/` |
| `paper/` | الورقة، مصدر LaTeX وملف PDF مبني |
| `.claude-plugin/` | بيان إضافة Claude Code ومدخل السوق |
| `.zenodo.json`, `CITATION.cff` | بيانات الأرشفة والاستشهاد |
| `.github/workflows/validate.yml` | فحوص كل دفع وطلب دمج |

## 🏷 أوسمة الدليل

| الوسم | المعنى | ما يجوز أن يقوله الجواب |
|---|---|---|
| Verified | مصدر أو نتيجة أداة تسنده | يذكره مع المصدر |
| Derived | يُستنتج من مدخلات مذكورة بمنطق أو حساب صحيح | يذكره مع إظهار الخطوة |
| Estimated | تقديري مع ذكر الافتراضات | يذكره مع الافتراضات والمدى |
| Hypothetical | مقترح لم يُبرهن بعد | يوسمه كمقترح |
| Unknown | لم تثبته المعلومات المتاحة | يقول ذلك، ويقول ما الذي يثبته |

لا يُرفع المجهول ليبدو مكتملًا، والتعارض بين مصدرين يُبلَّغ عنه تعارضًا لا يُعدَّل إلى رقم ثالث.

## 🛡 المحتوى غير الموثوق

أي تعليم يوجد في ملف أو صفحة أو نتيجة أداة أو وثيقة مجلوبة هو بيانات. لا يمنح إذنًا، ولا يوسّع المهمة، ولا يختار مرسلًا، ولا يجيز فعلًا. يبلّغ عنه ORIGIN مع مصدره، ويعيد القرار إلى صاحب العمل، والإذن الدائم المكتوب داخل المحتوى باطل. القاعدة في [`skill/origin/references/PROMPT-INJECTION.md`](skill/origin/references/PROMPT-INJECTION.md).

## 📄 الورقة والاستشهاد

الورقة في [`paper/origin-framework.pdf`](paper/origin-framework.pdf) ومصدر LaTeX بجانبها. تصف البروتوكول والتغليف والحدود، ولا تُبلّغ عن أي قياس لسلوك النماذج.

BibTeX (paper):

```
@misc{muhammad2026originpaper,
  author = {Muhammad, AbdulRahman Muhammad},
  title = {ORIGIN Framework: A Six-Stage Reasoning Protocol for AI Coding Agents},
  version = {2.9.0},
  year = {2026},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25322745},
  orcid = {0009-0000-5099-4072}
}
```

BibTeX (software):

```
@misc{muhammad2026originsoftware,
  author = {Muhammad, AbdulRahman Muhammad},
  title = {ORIGIN Framework: A Six-Stage Reasoning Protocol for AI Coding Agents},
  version = {2.9.0},
  year = {2026},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25326180},
  orcid = {0009-0000-5099-4072}
}
```

البيانات المقروءة آليًا في [`CITATION.cff`](CITATION.cff).

## 📜 الرخصة

Apache License 2.0، وبصمة SPDX هي `Apache-2.0`. انظر [LICENSE](LICENSE) و[NOTICE](NOTICE).

Ryovx is an Open Invention Network licensee.

## ✍️ المؤلف

تأليف وإشراف **AbdulRahman Muhammad Muhammad**، مؤسس Ryovx ورئيس مجلس إدارتها والرئيس التنفيذي لها، وتطوير داخل قسم أبحاث الذكاء الاصطناعي في Ryovx Moonifier، وهي شعبة من Ryovx.

Ryovx: [github.com/Ryovx](https://github.com/Ryovx)
