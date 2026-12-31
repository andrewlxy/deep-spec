# Decision Brief: Make Deep Spec portably loadable across three agent hosts

- **Status:** executed — partial acceptance; gaps documented
- **Language:** English
- **Owner:** andrewlxy
- **Last updated:** 2026-12-31

## 1. Goal restatement

Ship the user's seven-point ambitious inquiry method as one Agent Skills plugin package that can be discovered and used from ChatGPT/Codex, Claude Code, and DeepSeek Harness, while staying structurally usable by any Agent Skills host. The goal is not to build three copies and not to add features that do not make the method more rigorous.

## 2. Problem and stakes

The original ChatGPT plugin URL required a login and could not be inspected. A portable package is valuable only if the same `SKILL.md` is the single source of truth and each host actually loads it. A package that is only a prompt dump would repeat the original failure of calling something "done" without evidence; a package that is only three manifests would prove nothing about behavior.

## 3. Success contract

| Field | Contract |
| --- | --- |
| Outcome (observable) | A public repository contains one canonical skill, three host manifests/marketplace entry points, validators, and an evidence report; the package can be installed and loaded on the three primary hosts. |
| Decision it informs | Whether to adopt this package as the reusable method for ambitious requirements work. |
| Acceptance evidence | The package validator and unit tests pass; Claude Code's official validator passes; Codex installs and enables the plugin; DSH discovers and loads the skill and produces an alignment-first response with one question; any live host behavior that credentials or workspace access block is recorded as Unverified. |
| Constraints | No MCP server, hooks, credentials, or third-party runtime dependencies; scripts use only the Python 3.9+ standard library; public repository under `andrewlxy`. |
| Non-goals | Public directory submission, live behavior tests on every Agent Skills client, fine-tuning a particular model, or adding tools that are not needed for the method. |

## 4. Decision rules and trade-offs

- Prefer one canonical skill over per-host copies. Host-specific files exist only for manifests and marketplaces, and their shared metadata must stay in sync.
- When a host cannot be logged in, use its official structural validator and label live behavior Unverified. Do not infer a live pass from a valid manifest.
- Prefer depth over breadth: prove the first-turn contract and evidence discipline before adding integrations.
- A failing official check vetoes release until it is fixed or the limitation is explicitly documented.

## 5. Information sources

| Source | Type | Status | Locator / access |
| --- | --- | --- | --- |
| OpenAI plugin packaging guide | primary | Observed | https://developers.openai.com/plugins/build/plugins (retrieved 2026-12-31) |
| Agent Plugins 1.0.0 manifest schema | primary | Observed | https://agent-plugins.org/schemas/1.0.0/plugin.schema.json (retrieved 2026-12-31) |
| Agent Skills specification | primary | Observed | https://agentskills.io/specification (retrieved 2026-12-31) |
| Claude Code plugin and marketplace references | primary | Observed | https://code.claude.com/docs/en/plugins-reference and https://code.claude.com/docs/en/plugins/marketplace-reference (retrieved 2026-12-31) |
| DSH skill discovery implementation | primary | Observed | DSH 0.4.0-rc.2, `@deepseek-ai/dsh-skill-filesystem/lib/index.js` lines 107-112 and 1021-1036 |

## 6. Expert frontier

| Move | Why it matters | Primary source / method / tool | Produces | Falsifier |
| --- | --- | --- | --- | --- |
| Validate with official host CLIs instead of relying on our own schema checker | Our checker could share the same misreading of a spec as the package | Install Claude Code 2.1.358 and Codex CLI 0.180.0; run `claude plugin validate --strict --profile directory` and the Codex marketplace/install commands | Exit codes and raw validation output | An official CLI rejects the manifest or cannot see the skill |
| Test routing and the first-turn contract in a fresh context | A valid manifest does not prove that a model will find the skill or obey the one-question rule | Run a fresh Codex CLI context and a DSH subagent with trigger language; capture the responses; run `scripts/check_first_turn.py` | Transcripts plus deterministic check results | The skill is not loaded, the response asks several questions, or it starts execution before alignment |
| Load from a clean fetched copy | Relative links and marketplace paths often break only after packaging or publication | Fetch the published repository into a fresh temporary directory; run validation and install from there; compare with local results | Clean-clone command output and checksums | A path works locally but fails in the clean copy |

## 7. Execution plan

1. Write the canonical skill, manifests, templates, scripts, tests, and documentation.
2. Run the local validator, brief linter, transcript checker, and unit tests.
3. Install the official CLIs and run Claude structural validation and Codex install/runtime checks.
4. Install the skill into the DSH project skill root and verify discovery plus a fresh-context response.
5. Publish to GitHub and repeat validation from a clean fetched copy.

## 8. Risks and assumptions

- **Assumption:** Codex's existing local login can run a fresh evaluation without asking for new credentials. *Test:* `codex login status` and a minimal `codex exec` run.
- **Assumption:** DSH will discover a new project skill from `.agents/skills` without a restart. *Test:* inspect the skill catalog or spawn a fresh agent after installation.
- **Risk:** Claude Code is not logged in in this environment, so live model behavior there cannot be tested. *Mitigation:* run the official validator and label live behavior Unverified.
- **Risk:** Other Agent Skills clients may implement optional frontmatter or discovery details differently. *Mitigation:* state structural compatibility only and avoid optional fields beyond the standard.

## 9. Evidence ledger

| Claim | Status | Evidence / locator | Check / reproduce | Result |
| --- | --- | --- | --- | --- |
| Agent Plugins 1.0.0 requires `$schema` and `name`, permits an `extensions` object, and discovers skills from root `skills/` | Observed | `https://agent-plugins.org/schemas/1.0.0/plugin.schema.json` and OpenAI packaging guide, retrieved 2026-12-31 | Read the schema and packaging guide; compare with `plugin.json` | PASS |
| Claude Code reads `.claude-plugin/plugin.json`, scans `skills/` by default, and validates with `claude plugin validate` | Observed | https://code.claude.com/docs/en/plugins-reference, retrieved 2026-12-31 | Read the manifest reference; run the official validator | PASS |
| DSH scans both `.dsh/skills` and `.agents/skills`, with user roots under the home directory | Observed | DSH 0.4.0-rc.2 bundled source, `dsh-skill-filesystem/lib/index.js` lines 107-112 and 1021-1036 | Inspect the installed source; verify discovery in a fresh session | PASS |
| One standard `SKILL.md` can serve as the single source for the portable plugin and the host-specific adapters | Derived | The three specifications above all consume Agent Skills folders; only manifests differ | Compare the required fields and directory layouts in the cited sources | n/a |
| Claude Code official validation and install pass | Observed | `verification/claude-validation.json` | `claude plugin validate --strict --profile directory .` and install from the repo marketplace | PASS |
| Codex installs and enables the plugin | Observed | `verification/codex-install.json` | Add the local marketplace, install `deep-spec@deep-spec`, list the installed entry | PASS |
| Codex produces a live first-turn response through `codex exec` | Unverified | `verification/codex-live-exec.json` | Fresh `codex exec` run, then `scripts/check_first_turn.py` | BLOCKED — HTTP 403 workspace access |
| Claude Code produces a live first-turn response | Unverified | CLI auth status | Run a fresh Claude Code session with the skill enabled and check the first response | BLOCKED — CLI not logged in |
| DSH discovers the installed skill | Observed | `verification/dsh-load.txt` | Install under `.agents/skills`, invoke the skill in DSH, inspect the returned resource base | PASS |
| DSH fresh-context responses follow the final first-turn contract | Observed | `verification/first-turn-checks.txt` and `verification/runtime/` | Run three scenarios in fresh subagents, then `scripts/check_first_turn.py` | PASS for vocabulary, evidence, and ambitious-after-trigger phrasing; one routing miss retained |
| Auto-triggering on an unlabeled ambitious prompt is reliable | Unverified | `verification/runtime/dsh-final-ambitious-not-loaded.md` and `dsh-v1-ambitious.md` | Repeated fresh-context runs and mechanical checks | VARIABLE — one routing miss, one double-question failure; improved after rewrites, not guaranteed |

**Status legend:** Observed = read, ran, measured, or inspected; Derived = inference from cited Observed facts; Assumed = working premise; Unverified = not checked.

## 10. Next question

If Claude Code or ChatGPT is logged in later, what first-turn evidence from those hosts would change the adoption decision?
