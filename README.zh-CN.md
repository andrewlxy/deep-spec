# Deep Spec（深问）

**一个用于“动手之前”的跨平台插件。** 它把模糊或野心勃勃的请求变成一份可决策、可验收的简报：先复述目标与问题，每次只问一个最能改变方案的问题；表达不清时用 8-12 个真正的领域术语重写需求；让任务更深而不是更大；最后用证据证明结果，而不是只说“已完成”。

[English](README.md)

这是一个以 Agent Skills 规范为核心、打包成跨平台插件的技能。真正需要维护的行为只有一份：[`skills/deep-spec/SKILL.md`](skills/deep-spec/SKILL.md)。各平台的文件只是适配层。

## 它改变什么

| 默认的代理行为 | 使用 Deep Spec 之后 |
| --- | --- |
| 先假设，再开工 | 先复述目标与问题，不急着执行 |
| 一次抛出五个问题 | 只问一个最影响方案的问题，然后等待 |
| 接受“更好”“更顺滑”这类模糊词 | 给出 8-12 个领域术语，再用专业语言重写需求 |
| 卡住时扩大范围、加功能 | 找机制、找约束、找反例、看顶级专家怎么做 |
| 把看似合理的文字当证据 | 区分观察、推导、假设、未验证，并记录检查 |
| 直接写“完成” | 给出验收证据，否则明确写“未验证” |

它适合需求澄清、研究规划、架构决策、产品发现、策略判断，以及任何“早期做错代价很高”的任务。如果只是问一句就能得到答案，或者成功标准已经完全写清，不必调用它。

## 快速开始

不需要 MCP 服务器、账号、API Key 或网络访问。本地的校验脚本可选使用 Python 3.9+。

### OpenAI：ChatGPT / Codex

插件使用根目录的 `plugin.json`（Agent Plugins 1.0.0 规范）和标准的根目录 `skills/`。

在本仓库目录运行：

```bash
codex plugin marketplace add /absolute/path/to/deep-spec
codex plugin add deep-spec@deep-spec
codex plugin list
```

从 GitHub 安装（发布后）：

```bash
codex plugin marketplace add andrewlxy/deep-spec
codex plugin add deep-spec@deep-spec
```

在 ChatGPT 桌面端的 Plugins Directory 中，把本仓库添加为 marketplace，然后安装 **Deep Spec**。仓库同时提供 `.agents/plugins/marketplace.json` 和旧版兼容的 `.claude-plugin/marketplace.json`；OpenAI 客户端优先使用前者。可移植目录结构见 [OpenAI 打包文档](https://developers.openai.com/plugins/build/plugins)。

### Claude Code

仓库包含 `.claude-plugin/plugin.json`、`.claude-plugin/marketplace.json` 和标准的 `skills/`。

```bash
claude plugin marketplace add andrewlxy/deep-spec
claude plugin install deep-spec@deep-spec
```

本地开发时可以直接从目录加载：

```bash
claude --plugin-dir /absolute/path/to/deep-spec
```

用官方校验器验证清单和组件：

```bash
claude plugin validate --strict --profile directory /absolute/path/to/deep-spec
```

### DeepSeek Harness（DSH）

DSH 会直接扫描技能根目录。在仓库根目录、macOS 或 Linux 上：

```bash
mkdir -p .agents/skills
ln -s "$(pwd)/skills/deep-spec" .agents/skills/deep-spec
```

Windows 上把 `skills\deep-spec` 复制到 `.agents\skills\deep-spec`。DSH 会扫描项目的 `.dsh/skills`、`.agents/skills`，以及主目录下的对应位置。下一次会话即可按名称调用 `deep-spec`，或用它描述里的触发词。本版本交付的是技能本身，不需要额外的 DSH bundle 清单。

### 其他支持 Agent Skills 的宿主

把 [`skills/deep-spec/`](skills/deep-spec/) 复制到该宿主的技能目录；若宿主支持 Agent Plugins，也可以安装整个插件包。入口始终是 [`SKILL.md`](skills/deep-spec/SKILL.md)，`references/`、`assets/`、`scripts/` 只在需要时加载。

## 怎么用

在支持技能调用的宿主里按名称调用，或者直接写：

> 用 Deep Spec。动手之前，先用你自己的话复述我的目标和我要解决的问题，然后每次只问我一个问题。

常见触发语还有“先复述目标”“先别执行”“一次只问一个问题”“把需求做深”。  

默认交互刻意保持短：第一轮回复包含目标复述、明确的“尚未开始”，以及恰好一个问题。你回答之后，它要么问下一个单一问题，要么提交决策简报。简报包含：

- **成功契约**：可观察结果、影响的决策、验收证据、约束、非目标；
- **1-3 个专家前沿动作**：顶级实践者会做而你没要求的事，附一手来源、方法、工具和证伪条件；
- **证据台账**：每条主张标明观察、推导、假设或未验证；
- **下一个问题**。

示例见 [`examples/first-turn.example.md`](examples/first-turn.example.md)、[`examples/vocabulary-lift.example.md`](examples/vocabulary-lift.example.md) 和 [`examples/decision-brief.example.md`](examples/decision-brief.example.md)。

## 包里有什么

```text
deep-spec/
├── plugin.json                          # Agent Plugins 1.0.0 可移植清单
├── .claude-plugin/plugin.json           # Claude Code 清单
├── .claude-plugin/marketplace.json      # Claude Code / 旧版兼容 marketplace
├── .agents/plugins/marketplace.json     # OpenAI marketplace
├── skills/deep-spec/
│   ├── SKILL.md                         # 唯一的行为事实源
│   ├── references/                      # 提问、术语、深度证据、宿主适配、原始提示词
│   ├── assets/                          # 中英文决策简报模板
│   └── scripts/brief_lint.py            # 已保存简报的结构检查
├── evals/                               # 5 个真实场景评测用例与断言
├── examples/                            # 首轮回复、术语重写、完整简报示例
├── scripts/                             # 整包校验器与首轮约束检查器
├── tests/                               # 只依赖 Python 标准库的单元测试
├── docs/                                # 设计、兼容性与实证报告
└── .github/workflows/validate.yml       # 多平台、多 Python 版本的 CI
```

## 自己验证

在仓库根目录运行：

```bash
python3 scripts/validate_package.py
python3 -m unittest discover -s tests -v
python3 skills/deep-spec/scripts/brief_lint.py examples/decision-brief.example.md
python3 scripts/check_first_turn.py examples/first-turn.example.md
python3 scripts/check_first_turn.py examples/vocabulary-lift.example.md --vocabulary
```

校验器检查的是结构，不是真伪：清单字段、技能 frontmatter、本地链接、版本一致性、JSON/Python 语法，以及协议章节是否齐全。行为是否有效，另由 [评测套件](evals/README.md) 检验。

当前已经实际加载了哪些宿主、哪些只是官方校验器或结构兼容，记录在 [`docs/verification.md`](docs/verification.md) 和[兼容性矩阵](docs/compatibility.md)。

## 限制与非目标

- Deep Spec 是推理与证据协议，不是事实核查机器。模型仍可能问出弱问题或误读来源；记录与证据台账让你更容易审查。
- 它不携带 MCP 服务器、hooks、网络调用、遥测或隐藏状态。宿主没有浏览或执行能力时，它不能凭空完成检查，必须把相关主张标为未验证。
- 宿主支持是有证据的，但不均匀。OpenAI Codex、Claude Code、DeepSeek Harness 是主要目标；其他 Agent Skills 宿主只在明确说明的范围内结构兼容。
- 没有向 ChatGPT、Claude 或任何其他公开目录提交发布。已做与未做见[兼容性文档](docs/compatibility.md)。
- 不能保证模型每次都按同样方式执行。请在你自己的场景中评测，尤其是“一次只问一个问题”和证据标签。

## 设计来源

Deep Spec 依据以下一手规范和文档构建，检索日期为 2026-12-31：

- [Agent Skills 规范](https://agentskills.io/specification)：`SKILL.md`、frontmatter、渐进披露。
- [OpenAI 插件打包文档](https://developers.openai.com/plugins/build/plugins)与 [Agent Plugins 1.0.0 schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json)：可移植 `plugin.json`、根 `skills/`、OpenAI 扩展元数据。
- [Claude Code 插件清单参考](https://code.claude.com/docs/en/plugins-reference)与 [marketplace 参考](https://code.claude.com/docs/en/plugins/marketplace-reference)：`.claude-plugin/plugin.json`、相对路径 marketplace、`claude plugin validate`。
- DSH 0.4.0-rc.2 内置 skill filesystem 源码：项目与用户的技能根目录、`SKILL.md` 发现规则。

原始七条提示词及其与实现的映射见 [`skills/deep-spec/references/original-prompt.zh-CN.md`](skills/deep-spec/references/original-prompt.zh-CN.md)，设计取舍见 [`docs/design.md`](docs/design.md)。

## 许可

[MIT](LICENSE)
