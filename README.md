# 真人感改写 · Humanize Writing

中文版 AI 原创技能：识别并改写文本中的 AI 写作套路与重复句式，让文字读起来像真人写的。已实测可用。

An original Chinese AI skill that detects and rewrites AI-style writing patterns — clichés, overused connectors, uniform sentence lengths, formulaic structures — so the text reads like a real person wrote it. Tested and working.

GitHub 仓库 / Repository: https://github.com/lujianjun1978730/humanize-writing

## 功能 / Features

- **AI 味检测 / AI-flavor detection**：自带脚本 `scripts/humanize_check.py`（仅用 Python 标准库），分析套话命中、连接词密度、句长平均值与波动、排比迹象、空洞形容词、段落均匀度，输出 0-100 分评分与逐项改进建议。兼容中文与英文文本，支持 `--json` 输出。
- **按报告改写 / Guided rewriting**：技能文件 `SKILL.md` 给出 AI 味典型特征清单、五条改写原则（保事实保观点、换具体细节、长短句交错、口语化但不粗糙、删冗余）和五步标准流程（检测→出报告→按报告改写→复检对比→交付改写稿+改动说明）。
- **复检验证 / Verification**：改写前后各跑一次检测，用分数变化验证效果。示例文本改写前 52.5 分（AI 味明显），改写后 12 分（真人感较强）。

The bundled script uses only the Python standard library. It reports an AI-flavor score (0-100, higher means more AI-like), per-category breakdowns, and concrete suggestions. The skill file provides the rewrite principles and a five-step workflow, with a before/after re-check to verify the improvement.

## 安装说明 / Installation

**智能体一键安装 / Agent install**：把本仓库地址发给 Muse（或其他智能体），它会按仓库根目录 `AGENT-INSTALL.md` 与 `skill.json` 自动完成安装。Send this repository URL to Muse (or another agent) and it installs automatically following `AGENT-INSTALL.md` and `skill.json`.


### 方式一：作为 Muse 技能安装 / Option 1: Install as a Muse skill

1. 下载本仓库的 ZIP 压缩包并解压。/ Download the ZIP archive of this repository and extract it.
2. 把解压出的 `humanize-writing` 文件夹放到 `~/workspace/custom-skills/humanize-writing/`。/ Move the extracted `humanize-writing` folder to `~/workspace/custom-skills/humanize-writing/`.
3. 确认文件夹内有 `SKILL.md` 文件。/ Confirm that `SKILL.md` exists inside the folder.
4. 在 Muse 对话里直接说「这段话有 AI 味，帮我改得像真人写的」即可触发使用。/ In a Muse conversation, say something like "this text sounds AI-written, make it read like a real person wrote it" to trigger the skill.

### 方式二：直接运行脚本 / Option 2: Run the script directly

环境要求：Python 3.9 或更高版本，无需安装第三方包。/ Requirement: Python 3.9 or later, no third-party packages needed.

```bash
# 检测一段文本 / Check a piece of text
python3 scripts/humanize_check.py check --text "要检测的文本"

# 检测一个文本文件 / Check a text file
python3 scripts/humanize_check.py check 稿子.txt

# 以 JSON 格式输出 / Output as JSON
python3 scripts/humanize_check.py check 稿子.txt --json

# 运行内置演示 / Run the built-in demo
python3 scripts/humanize_check.py demo

# 运行自测 / Run the self-test
python3 scripts/test_humanize_check.py
```

每个子命令都支持 `--help` 查看用法。/ Every subcommand supports `--help`.

## 文件说明 / Files

| 文件 | 说明 |
| --- | --- |
| `SKILL.md` | 技能本体：触发场景、AI 味特征清单、改写原则、标准流程、边界 |
| `scripts/humanize_check.py` | AI 味检测脚本（标准库，check/demo 子命令） |
| `scripts/test_humanize_check.py` | 自测脚本，全部通过时打印「全部通过」 |
| `examples/` | 示例：AI 味原文、改写后文本、改写前后检测报告 |
| `images/` | 中文配图：封面图、使用流程图、改写对照图 |
| `使用说明.txt` | 中文使用说明 |
| `测试记录.md` | 真实测试过程与结果记录 |
| `listing-copy.md` | 上架文案草稿 |

## 示例 / Example

改写前（52.5 分，AI 味明显）：

> 在当今社会，随着科技的发展，人工智能已经扮演着重要角色。值得注意的是……首先……其次……最后……综上所述……

改写后（12 分，真人感较强）：

> 说个我自己的感受：人工智能这两年确实钻进了日常里。开会录音转文字，以前我要听回放记半小时，现在点一下就出稿，错别字还有，但改起来快多了……

完整对照见 `examples/` 文件夹。/ See the `examples/` folder for the full before/after comparison.

## 边界 / Boundaries

- 改写只调整表达，不虚构事实；不帮助伪造经历。/ Rewriting changes expression only; it never invents facts or fabricates experiences.
- 不改动学术诚信相关的归属声明，也不用于把他人成果改写成看似自己的表述。/ It does not alter academic-integrity attribution statements and is not for disguising others' work as one's own.
- 检测评分是风格参考，不是「是否 AI 生成」的鉴定结论。/ The score is a style reference, not a verdict on whether a text was AI-generated.

## 许可 / License

本技能为原创作品，可自由使用与修改。/ This is an original work; free to use and modify.
