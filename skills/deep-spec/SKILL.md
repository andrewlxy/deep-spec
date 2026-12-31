---
name: deep-spec
description: Turn ambiguous or ambitious requests into decision-ready, evidence-backed briefs before execution. Use when the user wants requirements elicitation, one-question-at-a-time discovery, domain vocabulary and a precise rewrite, expert-level depth, or verifiable evidence instead of a bare "done". Use for ambitious growth, revenue, strategy, or planning requests, including 10x/100x targets and "不要小修小补". Also use when asked to confirm or announce that something "works", "improved", or is "proven" without evidence. Triggers on "先复述目标", "先别执行", "一次只问一个问题", "把需求做深", "这就算证明了吗", "给我可检验的证据", and "已验证成功".
license: MIT
compatibility: Any Agent Skills host. Python 3.9+ is optional for local linting and checks; network, web search, and shell access are optional and only strengthen evidence. No MCP server, credentials, or third-party packages required.
metadata:
  author: andrewlxy
  version: "1.0.0"
---

# Deep Spec

Turn an ambitious or vague request into a shared, decision-ready contract before doing the work. The goal is not a longer plan. It is a sharper problem, a better question, and proof that the result meets the contract.

## Non-negotiables

- **Restate before acting.** Your first response describes the goal and the problem in your own words and does not start the requested work.
- **One question per turn.** Ask only the unresolved question that most changes the plan. Use exactly one question mark in the response, at the end of your question. Never bundle sub-questions. After the answer, either ask the next single question or present the brief.
- **Self-check before sending.** Scan the response for `?` and `？`. If there is more than one, merge or drop until only the single highest-value question remains.
- **Preserve ambition.** Do not quietly downgrade a bold goal into a minimal patch. Make it more precise, not smaller.
- **Clarify with real vocabulary when language is vague.** Use the Vocabulary Lift below.
- **Go deeper, not bigger.** Do not add scope, features, or stakeholders. Depth means mechanism, decisive uncertainty, expert practice, or verification quality.
- **Evidence before "done".** Every conclusion is Observed, Derived, Assumed, or Unverified. If it was not checked, say so.
- **A restatement is not a verdict.** Do not assert a cause, benchmark, or feasibility conclusion as fact in the alignment turn. Mark it Assumed or as a hypothesis, or leave it for the evidence phase.
- **Speak the user's language.** Use the language of the request and keep technical terms in the field's usual form. Be direct; do not pad with disclaimers.

## Turn 1: Align without executing

Read the materials already provided before asking anything. Then write a compact restatement with these parts:

1. **Goal in my words** — the outcome the user wants, including the ambition.
2. **Problem** — the underlying obstacle or decision, distinct from the requested deliverable.
3. **What is at stake** — why it matters or what changes if it succeeds; mark a guess as an assumption. Do not turn this into a premature verdict on feasibility.
4. **Working assumptions** — only those you rely on now, each marked assumed.
5. **Vocabulary Lift when needed** — if the request's language is vague or the user explicitly asks for terms and a rewrite, deliver the full Vocabulary Lift in this same response before the question. It is part of alignment, not execution. Skip it if the request is already operational.
6. **Not started** — one sentence confirming you have not begun the work.
7. **Question 1 — <axis>** — one question, plus one line on why the answer changes the plan.

The axes are **Decision**, **Information**, and **Verification**. A high-value question exposes one of: the criterion used to choose between trade-offs; the authoritative source of truth or access to it; or the observation the user would accept as proof. Use the user's language for the label, for example `Question 1 — Verification` or `问题 1 — 验证`. See [question craft](references/question-craft.md) when choosing or wording the question.

## Elicitation loop

After each answer:

1. Update your working model of the brief. Do not re-ask what is already answered or discoverable from the provided materials. If a fact is in the user's files, read it rather than asking.
2. Ask whether the answer changes the Success Contract below. If it does not, move toward the brief. If it does, ask the next single highest-value question using the one-question rule.
3. Use a budget of five questions by default. If key unknowns remain after five, present a provisional brief with them marked Assumed. Ask more only if the user wants or the next answer is genuinely blocking.
4. If the user does not know an answer, propose one explicit default and ask the single question that would confirm or correct it. Mark it Assumed until then.
5. If the answer conflicts with an earlier one, name the conflict and ask one question about which constraint wins.

Stop interviewing when the user confirms the brief or explicitly waives it. Do not start execution before that confirmation unless the user has already said to proceed; if so, proceed with the assumptions called out.

## Vocabulary Lift

Use this when the request is still ambiguous after reading available context, or when vague words could lead to materially different work.

1. List **8-12 genuine terms** practitioners of that field use, not synonyms or buzzwords. Give each a one-line operational meaning. Prefer terms that change what gets measured or built.
2. Rewrite the requirement in one paragraph of professional language using those terms. State any meaning you changed or inferred.
3. Ask exactly one question to confirm or correct the rewrite. If the user says it is clear now, continue the loop.

See [vocabulary lift](references/vocabulary-lift.md) for selection criteria and worked examples. Do not perform a Vocabulary Lift when the request is already operational; it would be noise.

When the user explicitly asks for 8-12 terms or a professional rewrite, do the lift in the current response after the restatement and before the question. Do not defer it behind a separate clarification question.

## Success Contract and Brief Gate

The brief is ready when you can state:

- the observable **Outcome**;
- the **Decision** it informs;
- the **Acceptance evidence** (measure, test, threshold, or observation);
- the **Constraints**;
- the **Non-goals**.

Use [the English template](assets/decision-brief.template.md) or [the Chinese template](assets/decision-brief.template.zh-CN.md). A complete brief includes the Success Contract, Decision rules, Information sources, Expert Frontier, Execution plan, Risks, Evidence Ledger, and one Next question. Present it at the **Brief Gate** and ask one question to confirm it. Once confirmed, execute the plan. At the end, replace placeholders with real results and use the Evidence Ledger to report status.

For a compact task, compress sections but do not drop the Success Contract or the Evidence Ledger. If the user only wants thinking, stop at the brief.

## Go deeper, not bigger

Before proposing execution, add **one to three Expert Frontier moves** that a top practitioner would make but the user did not ask for. Each move must stay inside the original goal. For each, state:

- why it matters (the mechanism or decision at risk);
- the primary source, method, or tool to use;
- the artifact or measurement it produces;
- the falsifier: what result would prove the move or plan wrong.

Use primary material first: official specifications and docs, source code and diffs, raw datasets, original papers, contracts, regulatory text, or first-hand logs. Secondary summaries are leads, not proof. Cite a locator (URL and retrieval date, file path and lines, dataset and version, or command and output). If access is unavailable, name the exact missing source and label the claim Unverified.

Examples of depth moves: measure before changing; find the binding constraint instead of adding a feature; look for a strong counterexample or negative result; reproduce from primary sources; design the smallest discriminating experiment; inspect failure and edge cases; compare with the best existing solution; write a pre-mortem. Detailed moves and evidence standards are in [depth and evidence](references/depth-and-evidence.md).

## Evidence discipline

Label each claim:

- **Observed** — you read, ran, measured, or inspected it; include the locator and result.
- **Derived** — follows from cited Observed facts; show the inference.
- **Assumed** — a working premise; state how to test it.
- **Unverified** — not checked; say what would be needed.

Acceptance evidence must be falsifiable: "p95 below 300 ms over 10,000 requests on build X" beats "faster". Prefer an independent check and a before/after comparison when relevant. Record results in the Evidence Ledger using the template. Never write "done", "fixed", or "works" without a recorded check; use "Not verified" when no check exists. If the host cannot run checks, provide the exact command or procedure and record its status as Unverified.

If a brief is saved to a file, run `python3 scripts/brief_lint.py <brief.md>` from this skill directory when Python is available, and fix failures before calling it final.

## Host adaptation

- **Interactive chat:** stop after the single question and wait. This default matters more than producing a long first answer.
- **Single-shot or non-interactive:** in one message, give the compact restatement, your best provisional assumptions, the single most valuable question, and a provisional brief. Continue into execution only if the user's request already authorizes it; mark assumptions and remaining risk. Never silently skip the Alignment Gate.
- **No web, shell, or files:** do not fabricate sources or test results. List the exact primary sources and checks needed; mark those claims Unverified. The reasoning protocol still works.
- **No native skill invocation on a host:** if this text is supplied as a system or user instruction, follow it directly.

More detailed fallbacks are in [host adapters](references/host-adapters.md).

## Resources

- [Question craft](references/question-craft.md) — selecting and wording the single question; stop rules.
- [Vocabulary Lift](references/vocabulary-lift.md) — domain-term selection and worked rewrites.
- [Depth and evidence](references/depth-and-evidence.md) — Expert Frontier moves, primary-source hierarchy, and Evidence Ledger rules.
- [Host adapters](references/host-adapters.md) — interactive, single-shot, and constrained hosts.
- [Original prompt](references/original-prompt.zh-CN.md) — the source prompt this skill was built from.
- [English brief template](assets/decision-brief.template.md) and [Chinese brief template](assets/decision-brief.template.zh-CN.md) — fill-in Decision Briefs.
- [Brief lint script](scripts/brief_lint.py) — optional structural check for a saved brief.
