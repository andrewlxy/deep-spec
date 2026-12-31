# Design

## Stance

Deep Spec is deliberately small in surface area and demanding in behavior. Four choices shape the package:

1. **One canonical skill.** The protocol lives in `skills/deep-spec/SKILL.md`. Manifests only tell each host that this skill exists; they do not fork its behavior.
2. **Depth over feature count.** There is no MCP server, hook, web service, or required package. The leverage comes from better questions, clearer terms, stronger sources, and falsifiable acceptance evidence.
3. **Progressive disclosure.** The host loads a name and description first, the full protocol on activation, and references or templates only when the relevant move is needed.
4. **Evidence by construction.** Claim labels, an Evidence Ledger, and deterministic checks make it harder to write "done" without showing what was checked.

## The problem it targets

An eager agent can produce a plausible artifact that answers the wrong question. Common failure modes are:

- silently shrinking an ambitious goal to a minimal patch;
- asking a broad interview list or guessing at facts the user never confirmed;
- turning vague language into confident implementation without a shared definition;
- producing a longer plan instead of a sharper decision;
- citing summaries, or inventing evidence, rather than inspecting primary material;
- reporting "done" from code that was never run or tested.

Deep Spec intervenes at the cheapest place: before execution and after each answer. It treats a question as an intervention: only ask if the answer would change the plan. It treats an acceptance criterion as a contract: if no observation could falsify it, it is not evidence.

## Flow

```text
User request
    |
    v
Turn 1: restate goal + problem, mark assumptions, say "not started", ask ONE question
    |
    v
Elicitation loop  <------->  Vocabulary Lift (only when language is vague)
  Decision / Information / Verification
  one question per turn, five-question default budget
    |
    v
Decision Brief: Success Contract + Expert Frontier + Execution plan + Evidence Ledger
    |
    +-- user wants thinking only --> stop at the brief
    |
    +-- user confirms / already authorized --> execute
                                                  |
                                                  v
                                   Evidence report: Observed, Derived,
                                   Assumed, Unverified; checks and results
```

The brief is a gate, not a bureaucratic detour: once confirmed, the skill should execute rather than keep interviewing.

## Traceability: seven directives to implementation

| User directive | What the skill does | Where it lives | How this package checks it |
| --- | --- | --- | --- |
| 1. Set an ambitious goal; no minimal change or patch work | Preserve ambition; make it precise, not smaller | `SKILL.md` → Non-negotiables; Success Contract → Outcome | Eval `ambitious-10x`; human/LLM assertion review |
| 2. Restate the goal and problem first; do not execute | Turn 1 restatement with an explicit "not started" line; Brief Gate before execution | `SKILL.md` → Turn 1, Brief Gate; `assets/*.template*.md` | `check_first_turn.py`; `examples/first-turn.example.md`; Eval assertions |
| 3. Ask one question at a time; surface decision, information, verification | One labelled question per turn; three axes; five-question budget; stop when decision-ready | `SKILL.md` → Elicitation loop; `references/question-craft.md` | `check_first_turn.py` enforces exactly one question mark; unit test; evals |
| 4. If unclear, give 8-12 domain terms then rewrite the requirement | Vocabulary Lift: 8-12 terms with operational meanings, a rewritten requirement, one confirmation question | `SKILL.md` → Vocabulary Lift; `references/vocabulary-lift.md` | `check_first_turn.py --vocabulary`; Eval `vague-onboarding` |
| 5. Go deeper, not bigger; expert moves, primary material, methods/tools, objective evidence | 1-3 Expert Frontier moves with primary sources, artifacts, and falsifiers | `SKILL.md` → Go deeper; `references/depth-and-evidence.md`; Brief template → Expert frontier | `brief_lint.py` requires 1-3 five-column moves; Eval assertions; human review |
| 6. Every conclusion is evidence-backed and inspectable | Observed / Derived / Assumed / Unverified labels; Evidence Ledger; no "done" without a check | `SKILL.md` → Evidence discipline; Brief template → Evidence ledger | `brief_lint.py` validates statuses and required support; verification report records real host checks |
| 7. Turn the prompt into a reusable skill | A portable Agent Skill with references, templates, evals, and host adapters | This repository; `references/original-prompt.zh-CN.md` records provenance | `validate_package.py`; unit tests; host loading tests |

The correspondence matters because the package is not just "a prompt with a manifest": each directive has an operational home, and most have at least one objective check.

## Package architecture

### Canonical skill

`skills/deep-spec/` contains:

- `SKILL.md`: the compact protocol, loaded when the skill is activated.
- `references/`: deeper guidance, loaded only for the move in progress.
- `assets/`: English and Chinese brief templates.
- `scripts/brief_lint.py`: a standalone structural check that can travel with a copied skill directory.

The skill uses five standard Agent Skills frontmatter fields (`name`, `description`, plus the optional `license`, `compatibility`, and `metadata`) and leaves the experimental `allowed-tools` field unused, so it should not depend on host-specific frontmatter. The body is kept under the recommended approximate 5,000-token ceiling; the validator reports an estimate.

### Host adapters

The package includes only the files each host needs to discover and install the same skill:

| Host family | Package files | Why |
| --- | --- | --- |
| OpenAI / Codex / ChatGPT universal plugin | `plugin.json`, root `skills/`, `.agents/plugins/marketplace.json` | Agent Plugins 1.0.0 portable manifest; root `skills/` discovery; repo marketplace for local distribution |
| Claude Code | `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, root `skills/` | Claude Code reads its manifest from `.claude-plugin/` and scans root `skills/` by default |
| DeepSeek Harness | `skills/deep-spec/SKILL.md` copied or linked into `.agents/skills` or `.dsh/skills` | DSH scans these roots directly and uses the Agent Skills shape |
| Other Agent Skills hosts | `skills/deep-spec/` | Portable `SKILL.md` plus optional resources |

The root `plugin.json` and `.claude-plugin/plugin.json` duplicate a few metadata fields because the specifications differ. `validate_package.py` checks name and version consistency so the duplication cannot drift silently. The marketplace files are pointers, not behavior forks.

### Why no MCP server, hooks, or commands

- The method is procedural, not a connection to an external service.
- MCP and hooks add install-time permissions, runtime dependencies, and host-specific failure modes that would reduce portability.
- More surface area would make the plugin bigger, not deeper.
- A host without tools still benefits from the reasoning protocol. A host with tools uses them to gather better evidence, not because the skill hard-depends on them.

## Script design

The scripts check only what they can check reliably.

| Script | Checks | Does not check |
| --- | --- | --- |
| `scripts/validate_package.py` | Manifest shape, required files, skill frontmatter, protocol headings, local links, JSON/Python syntax, version consistency, eval case shape | Whether a manifest is accepted by a real host, or whether the skill changes model behavior |
| `skills/deep-spec/scripts/brief_lint.py` | Required sections, field presence, 1-3 Expert Frontier moves, status vocabulary, Observed/Derived support, exactly one Next question | Whether the claims are true or the question is insightful |
| `scripts/check_first_turn.py` | Restatement marker, explicit not-started marker, exactly one question mark, optional 8-12 term Vocabulary Lift and rewrite | Whether the restatement is accurate or the question is the highest-value one |

All scripts use only the Python 3.9+ standard library. They have no network dependency and never mutate the package. Errors are actionable. They exit non-zero on failed checks, which makes them usable in CI.

The division is intentional: deterministic scripts cover the mechanical parts; evals and human/LLM grading cover judgment. Passing every script does not prove a good brief. A failed script does prove that the mechanical contract was broken.

## Design risks

- **Rigidity vs. clarity.** Requiring explicit labels ("Goal in my words", "Not started", a question number) improves auditability but can feel mechanical. Labels are short and the user can waive the gate; the instruction says to compress for small tasks.
- **Five-question budget.** Some tasks need more; the skill allows more when requested or blocking. The budget exists to prevent endless interviewing.
- **Vocabulary Lift becoming jargon theatre.** The reference requires genuine terms, operational definitions, and a question that changes the plan; the eval checks count and rewrite but not genuine insight.
- **Host variance.** A host may ignore skill descriptions or not support multiple turns. The host adapter section provides a single-shot behavior and an explicit Unverified path.
- **False confidence from validators.** The README and verification report state clearly that structure is not behavior truth. Live runs are recorded separately from official and local validation.

These risks are recorded rather than hidden. The evidence report for the release shows what was actually verified and what remains a human judgment.
