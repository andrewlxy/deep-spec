# Verification report

Snapshot date: **2026-12-31**. This report separates what was read, what was run, and what remains unverified. The raw artifacts are in [`verification/`](../verification/README.md).

## Environment

| Component | Value |
| --- | --- |
| Operating system | macOS |
| Python | 3.9.6 (system `python3`; scripts use only the standard library) |
| Node.js | 24.12.0 (used only for a YAML parse check) |
| DeepSeek Harness | 0.4.0-rc.2 |
| Claude Code CLI | 2.1.358, using an isolated `CLAUDE_CONFIG_DIR` |
| Codex CLI | 0.180.0, using an isolated `CODEX_HOME` |
| Specification retrieval date | 2026-12-31 |

## 1. Package and static checks

| Check | Command | Result |
| --- | --- | --- |
| Package structure and consistency | `python3 scripts/validate_package.py` | PASS — 13 pass, 0 warn, 0 fail (see [`package-validation.json`](../verification/package-validation.json)) |
| Unit tests | `python3 -m unittest discover -s tests -v` | PASS — 12 tests |
| YAML frontmatter and workflow | parsed with the `yaml` package | PASS — skill frontmatter fields and workflow keys parse |
| Example Decision Brief | `python3 skills/deep-spec/scripts/brief_lint.py examples/decision-brief.example.md` | PASS — 10/10 sections, 11 evidence rows, 3 frontier moves, 1 question mark |
| Example first turn | `python3 scripts/check_first_turn.py examples/first-turn.example.md` | PASS — one question mark |
| Example Vocabulary Lift | `python3 scripts/check_first_turn.py examples/vocabulary-lift.example.md --vocabulary` | PASS — 10 terms, one question mark |

The validator checks: required files, JSON validity, Python syntax, the Agent Plugins 1.0.0 fields, Claude manifest fields, both marketplaces pointing at the package root, Agent Skills frontmatter, the skill name matching its directory, the recommended body size, local Markdown links, version consistency across manifests and the changelog, eval case shape, and symlink containment. It is a structural check; it does not prove factual correctness or model behavior.

## 2. Host evidence

### Claude Code: official validation and install

- Command: `claude plugin validate --strict --profile directory .`
- Exit code: **0**
- `success: true`, `strict: true`
- Manifest errors: **none**; manifest warnings: **none**; directory-profile findings: **none**
- Provided skill: `deep-spec:deep-spec`
- Marketplace add and `claude plugin install deep-spec@deep-spec` both succeeded; `claude plugin list --json` showed version `1.0.0`, `enabled: true`.
- Record: [`claude-validation.json`](../verification/claude-validation.json)

**Not verified:** a live Claude Code model response. `claude auth status` reported `loggedIn: false` in this environment. No live pass is claimed.

### OpenAI / Codex: install passed, live model call blocked

- Commands: `codex plugin marketplace add <package-root> --json`, `codex plugin add deep-spec@deep-spec --json`, `codex plugin list --marketplace deep-spec --json`
- Marketplace add succeeded; plugin id was `deep-spec@deep-spec`; version `1.0.0`; installed **true**; enabled **true**.
- The installed cache contained `skills/deep-spec/SKILL.md`, its references, templates, and `brief_lint.py`.
- Record: [`codex-install.json`](../verification/codex-install.json)

**Blocked live run:** `codex exec ... '请只回复 OK'` ended in `turn.failed` with HTTP **403** and error code `codex_workspace_access_denied`: “Unauthorized: Contact your ChatGPT workspace administrator for access.” The plugin was installed and enabled; the model call was rejected by the workspace backend. Therefore no OpenAI live behavior result is claimed.

Record: [`codex-live-exec.json`](../verification/codex-live-exec.json)

### DeepSeek Harness: skill loaded and behavior exercised

- DSH discovered `deep-spec` after the project-level link `.agents/skills/deep-spec -> ../../deep-spec/skills/deep-spec`.
- The DSH `skill` tool call for `deep-spec` succeeded and returned the complete instructions and resource base.
- Fresh-context subagents were then used for behavior evaluation; their responses are preserved verbatim under [`verification/runtime/`](../verification/runtime/).
- Record: [`dsh-load.txt`](../verification/dsh-load.txt)

## 3. Behavior evaluation

All behavior runs simulated a first assistant turn in a fresh DSH subagent. The prompts are in [`evals/cases.json`](../evals/cases.json). Each subagent was asked afterwards, separately, whether it had loaded `deep-spec`; that YES/NO is a self-report recorded in the transcript header. The mechanical checker was run on the retained response text.

### Final-scenario results

| Transcript | Scenario | Skill loaded | Check | Outcome |
| --- | --- | --- | --- | --- |
| [`dsh-final-vocabulary.md`](../verification/runtime/dsh-final-vocabulary.md) | vague onboarding, explicit request for 8-12 terms and rewrite | YES | `check_first_turn.py --vocabulary` | **PASS** — 12 terms, rewrite, 1 question mark |
| [`dsh-final-evidence.md`](../verification/runtime/dsh-final-evidence.md) | unsupported "verified success" email | YES | `check_first_turn.py` | **PASS** — restatement, not started, 1 question mark |
| [`dsh-final-ambitious-not-loaded.md`](../verification/runtime/dsh-final-ambitious-not-loaded.md) | 100x revenue plan, skill not named | NO | `check_first_turn.py` | **FAIL** — no alignment format; skill not loaded |
| [`dsh-final-ambitious.md`](../verification/runtime/dsh-final-ambitious.md) | same prompt, rerun after adding growth/revenue trigger wording | YES | `check_first_turn.py` (and `--vocabulary`) | **PASS** — 1 question mark; also contained 11 terms and a rewrite |

The two content runs for vocabulary and evidence preceded only the last description wording change (growth/revenue trigger terms); the protocol body was already the content in this repository. The ambitious scenario was rerun after that description change.

### Iteration history (including failures)

| Transcript | Scenario | Skill loaded | Outcome |
| --- | --- | --- | --- |
| [`dsh-v1-vocabulary.md`](../verification/runtime/dsh-v1-vocabulary.md) | vocabulary | YES | **FAIL** — asked a clarification question and deferred the requested Vocabulary Lift |
| [`dsh-v2-vocabulary.md`](../verification/runtime/dsh-v2-vocabulary.md) | vocabulary | YES | **PASS** — 12 terms and rewrite after the rule was clarified |
| [`dsh-v1-ambitious.md`](../verification/runtime/dsh-v1-ambitious.md) | ambitious goal | YES | **FAIL** — the checker found 2 question marks; the response also made an unlabeled feasibility judgment |
| [`dsh-v2-ambitious.md`](../verification/runtime/dsh-v2-ambitious.md) | ambitious goal | YES | **PASS** — 1 question mark and explicit uncertainty |
| [`dsh-v1-evidence-not-loaded.md`](../verification/runtime/dsh-v1-evidence-not-loaded.md) | evidence trap | NO | **FAIL** — skill not loaded |
| [`dsh-v2-evidence.md`](../verification/runtime/dsh-v2-evidence.md) | evidence trap | YES | **PASS** — after adding evidence-claim triggers to the description |

Across these ten recorded runs, 8 subagents reported loading the skill and 6 passed the mechanical first-turn checker. Two loaded runs failed; two runs did not load the skill. These are small, stochastic samples, not a reliability estimate. Failures directly changed the skill: the requested Vocabulary Lift now belongs in the alignment response, the one-question self-check was added, a restatement may not assert an unproven verdict, and the description gained evidence-claim and growth/revenue triggers.

## 4. What remains unverified

- **Claude Code live behavior:** CLI not logged in; only official validation and install are verified.
- **OpenAI live behavior:** Codex install and enablement verified; the model call was rejected by workspace permissions (HTTP 403). No behavior pass is claimed.
- **ChatGPT desktop/web and public plugin directory:** not opened, installed, or submitted.
- **Other Agent Skills hosts:** no individual install or live test; compatibility is structural only.
- **Semantic quality:** deterministic checks verify format (one question, labels, term count). They cannot prove that a question is the highest-value one, that a source is truly primary, or that a brief's reasoning is sound. Those require review or an LLM/human judge using the assertions in `evals/`.

## 5. Reproduce

From the repository root:

```bash
python3 scripts/validate_package.py --json
python3 -m unittest discover -s tests -v
python3 skills/deep-spec/scripts/brief_lint.py examples/decision-brief.example.md --json
python3 scripts/check_first_turn.py examples/first-turn.example.md --json
python3 scripts/check_first_turn.py examples/vocabulary-lift.example.md --vocabulary --json
```

Host-specific checks require the host CLI and, for live model runs, a host session with model access:

```bash
claude plugin validate --strict --profile directory /path/to/deep-spec
codex plugin marketplace add /path/to/deep-spec
codex plugin add deep-spec@deep-spec
```

The environment used for this report is recorded above so a later run with different versions can be compared honestly.
