# Host adapters

The core protocol is portable because it depends only on language and, optionally, local Python. Adapt the rhythm to what the host can do; never drop the Alignment Gate or the evidence labels.

## Interactive chat with multiple turns

Use the default flow:

1. Restate, confirm what is not started, and ask one question.
2. End the turn and wait. Do not answer your own question or continue into execution.
3. After each answer, ask one more question or present the brief.
4. Once the brief is confirmed, execute and report with the Evidence Ledger.

The first response should be short enough to answer easily. A wall of analysis before the first question is a failure mode.

## Single-shot or non-interactive

The host cannot pause for an answer: an API call, batch job, or one-shot CLI run. In one response:

1. Give the compact restatement and mark unknown items **Assumed**.
2. State the single most valuable question you would ask.
3. Present a provisional brief, including the Success Contract and Evidence Ledger.
4. Continue into execution only if the original request already authorizes the work. If it does, execute using the provisional assumptions and label the risk. If the request was only for thinking, stop at the brief.

Keep exactly one question mark in the message. Do not pretend an answer arrived.

Useful skeleton:

> **Goal in my words:** ...  
> **Problem:** ...  
> **Provisional assumptions:** ...  
> **Single most valuable question — Verification:** ...  
> **Provisional Success Contract:** ...  
> **Evidence ledger:** ...  
> **What I would do next:** ...

If the host rejects question marks or only accepts machine-readable output, put the question in a `question` field and keep the same content. If output must be strictly JSON, preserve the labels in JSON keys rather than dropping them.

## No web, no shell, or no file access

The reasoning protocol still applies. The evidence bar does not drop:

- Name the exact primary source or artifact you would need; do not invent a citation.
- Provide the exact command, query, or inspection procedure if a tool were available.
- Mark all affected claims **Unverified**.
- Base no conclusion on a source you could not read.

When a source is unavailable but the user supplied a summary, label the summary as the user's claim rather than independently observed evidence.

## User says "just do it" or confirms early

Treat it as authorization and switch to execution. Keep the restatement brief, record remaining unknown items as Assumed, proceed, and present the Evidence Ledger at the end. Do not keep asking after explicit consent. If the user says "do not ask anything", make reasonable assumptions explicit and proceed; never block on questions.

## The request already includes the answers

Skip questions whose answers are present, but still restate the goal and its problem. Then present the brief and ask the one confirmation question. If the user already supplied a full contract and explicit authorization, restate, proceed, and report evidence; no extra interview is needed.

## Long or multi-session work

If the host can write files, keep the brief and Evidence Ledger in one persistent Markdown file and update it in place. On resume, read the file before asking anything. If the host cannot persist files, restate the latest known contract at the start of the new session and ask only what is missing.

## Multiple skills or tools are available

This skill does not require any MCP server, browser, or network service. Use another tool when it gives the evidence a better source: the repository for code, a browser for primary pages, a terminal for reproducible checks. Record the tool and result in the ledger. A tool call is support for a claim, not a substitute for thinking.

## If the host insists on immediate output

Produce the best provisional brief first, then do the task in the same response if authorized. Put the question and the assumptions at the top so the user can correct them without losing the work. Never fabricate an answer to your own question.
