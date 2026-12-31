# Deep Spec

**A portable plugin for the moment before execution.** It turns a vague or ambitious request into a decision-ready, evidence-backed brief: restate first, ask one high-leverage question at a time, lift unclear language into real domain terms, go deeper rather than bigger, and prove results instead of merely declaring them done.

[简体中文](README.zh-CN.md)

This repository is an Agent Skill packaged as a cross-platform plugin. The canonical behavior lives in one place: [`skills/deep-spec/SKILL.md`](skills/deep-spec/SKILL.md). The host-specific files only adapt that skill to each client.

## What it changes

| Default agent behavior | With Deep Spec |
| --- | --- |
| Assumes, then builds | Restates the goal and the problem first; does not start yet |
| Asks five questions at once | Asks the single question that most changes the plan, then waits |
| Accepts vague words such as "better" or "smoother" | Offers 8-12 real domain terms, then rewrites the requirement |
| Adds scope when stuck | Looks for mechanism, constraint, counterexample, and expert practice |
| Treats plausible prose as proof | Labels Observed, Derived, Assumed, Unverified and records checks |
| Writes "done" | Shows the acceptance evidence, or says "Not verified" |

It is designed for requirements work, research planning, architecture decisions, product discovery, strategy, and any task where being wrong early is expensive. It is unnecessary for a one-line answer or a request whose success criteria are already fully specified; on those tasks, do not invoke it.

## Quick start

No MCP server, account, API key, or network access is required. Python 3.9+ is optional for the local checks.

### OpenAI: ChatGPT / Codex

The package uses the root `plugin.json` (Agent Plugins 1.0.0 schema) and the standard root `skills/` directory.

From this repository checkout:

```bash
codex plugin marketplace add /absolute/path/to/deep-spec
codex plugin add deep-spec@deep-spec
codex plugin list
```

From GitHub, after publication:

```bash
codex plugin marketplace add andrewlxy/deep-spec
codex plugin add deep-spec@deep-spec
```

For ChatGPT desktop, add this repository as a marketplace in the Plugins Directory, then install **Deep Spec**. The repo includes both `.agents/plugins/marketplace.json` and the legacy-compatible `.claude-plugin/marketplace.json`; start with the former for OpenAI clients. [OpenAI's packaging guide](https://developers.openai.com/plugins/build/plugins) documents the portable layout.

### Claude Code

The package includes `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, and the standard `skills/` directory.

```bash
claude plugin marketplace add andrewlxy/deep-spec
claude plugin install deep-spec@deep-spec
```

For local development without a marketplace, load the folder directly:

```bash
claude --plugin-dir /absolute/path/to/deep-spec
```

Validate the manifest and components with the official validator:

```bash
claude plugin validate --strict --profile directory /absolute/path/to/deep-spec
```

### DeepSeek Harness

DSH loads skills directly from its skill roots. From the repository root on macOS or Linux:

```bash
mkdir -p .agents/skills
ln -s "$(pwd)/skills/deep-spec" .agents/skills/deep-spec
```

On Windows, copy `skills\deep-spec` to `.agents\skills\deep-spec`. DSH scans project `.dsh/skills` and `.agents/skills`, plus the user equivalents under the home directory. On the next session, invoke `deep-spec` by name or use the trigger language in its description. This release ships the skill; it does not need a DSH bundle manifest.

### Any other Agent Skills host

Copy [`skills/deep-spec/`](skills/deep-spec/) into that host's skill directory, or install the plugin package if the host supports Agent Plugins. The canonical entry point is [`SKILL.md`](skills/deep-spec/SKILL.md); `references/`, `assets/`, and `scripts/` are loaded only when needed.

## Use it

Invoke the skill by name where the host exposes skills, or simply write a trigger such as:

> Use Deep Spec. Before doing anything, restate my goal and the problem, then ask one question at a time.

Other natural triggers include "先复述目标", "先别执行", "一次只问一个问题", "把需求做深", and requests for a decision-ready brief.

The default interaction is deliberately short. The first response contains the restatement, an explicit "not started" line, and exactly one question. After you answer, it either asks the next single question or presents a Decision Brief. A brief includes:

- a **Success Contract**: observable outcome, decision it informs, acceptance evidence, constraints, non-goals;
- **1-3 Expert Frontier moves** a top practitioner would make, with primary sources, methods, tools, and falsifiers;
- an **Evidence Ledger** whose rows are Observed, Derived, Assumed, or Unverified;
- one **Next question**.

See [`examples/first-turn.example.md`](examples/first-turn.example.md) and [`examples/decision-brief.example.md`](examples/decision-brief.example.md).

## What is inside

```text
deep-spec/
├── plugin.json                          # Portable Agent Plugins 1.0.0 manifest
├── .claude-plugin/plugin.json           # Claude Code manifest
├── .claude-plugin/marketplace.json      # Claude Code / legacy-compatible marketplace
├── .agents/plugins/marketplace.json     # OpenAI marketplace
├── skills/deep-spec/
│   ├── SKILL.md                         # Canonical behavior; the single source of truth
│   ├── references/                      # Question craft, vocabulary, depth, hosts, source prompt
│   ├── assets/                          # English and Chinese Decision Brief templates
│   └── scripts/brief_lint.py            # Structural check for a saved brief
├── evals/                               # Five realistic behavior cases and assertions
├── examples/                            # Illustrative first turn, Vocabulary Lift, and brief
├── scripts/                             # Package validator and first-turn checker
├── tests/                               # Python standard-library unit tests
├── docs/                                # Design, compatibility, and verification
└── .github/workflows/validate.yml       # CI across Python versions and OSes
```

## Verify it yourself

From the repository root:

```bash
python3 scripts/validate_package.py
python3 -m unittest discover -s tests -v
python3 skills/deep-spec/scripts/brief_lint.py examples/decision-brief.example.md
python3 scripts/check_first_turn.py examples/first-turn.example.md
python3 scripts/check_first_turn.py examples/vocabulary-lift.example.md --vocabulary
```

The validator checks structure, not truth. It confirms manifest fields, skill frontmatter, local links, version consistency, JSON/Python syntax, and the presence of the protocol sections. Behavior is tested separately with the [eval suite](evals/README.md).

The current evidence, including which hosts were actually loaded and which were only structurally validated, is recorded in [`docs/verification.md`](docs/verification.md) and the [compatibility matrix](docs/compatibility.md).

## Limitations and non-goals

- Deep Spec is a reasoning and evidence protocol, not a fact-checking oracle. A model can still ask a weak question or misread a source; the transcripts and Evidence Ledger make that easier to inspect.
- It adds no MCP server, hooks, network calls, telemetry, or hidden state. It cannot browse or execute checks on a host that does not provide those capabilities; it must label those claims Unverified.
- Host support is evidence-backed but not uniform. OpenAI Codex, Claude Code, and DeepSeek Harness are the primary targets. Other Agent Skills clients are structurally compatible only where explicitly stated.
- Public directory submission to ChatGPT, Claude, or any other marketplace is not part of this repository. See [compatibility](docs/compatibility.md) for what has and has not been done.
- The skill has no guaranteed model-independent behavior. Evaluate it in your own context, especially the one-question rule and evidence labels.

## Design sources

Deep Spec is built from primary specifications and docs, retrieved 2026-12-31:

- [Agent Skills specification](https://agentskills.io/specification) — `SKILL.md`, frontmatter, progressive disclosure.
- [OpenAI plugin packaging guide](https://developers.openai.com/plugins/build/plugins) and the [Agent Plugins 1.0.0 schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json) — portable `plugin.json`, root `skills/`, OpenAI extension metadata.
- [Claude Code plugin manifest reference](https://code.claude.com/docs/en/plugins-reference) and [marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference) — `.claude-plugin/plugin.json`, relative marketplaces, `claude plugin validate`.
- DSH 0.4.0-rc.2 bundled skill filesystem source — project and user skill roots, `SKILL.md` discovery.

The original seven-point prompt and its mapping to the implementation are in [`skills/deep-spec/references/original-prompt.zh-CN.md`](skills/deep-spec/references/original-prompt.zh-CN.md). Design rationale is in [`docs/design.md`](docs/design.md).

## License

[MIT](LICENSE)
