# Verification artifacts

Snapshot date: 2026-12-31. These files support [`docs/verification.md`](../docs/verification.md).

| File | What it records |
| --- | --- |
| `claude-validation.json` | Claude Code 2.1.358 official validator summary, marketplace add and plugin install |
| `codex-install.json` | Codex CLI 0.180.0 marketplace add, plugin install, and installed/enabled result |
| `codex-live-exec.json` | The Codex `exec` attempt that the workspace API rejected with HTTP 403 |
| `dsh-load.txt` | DSH 0.4.0-rc.2 skill discovery and load record |
| `package-validation.json` | Output of `scripts/validate_package.py --json` |
| `brief-lint.json` | Output of `skills/deep-spec/scripts/brief_lint.py --json` on the example brief |
| `unit-tests.txt` | Output of the Python standard-library test suite |
| `first-turn-checks.txt` | Deterministic checks run on the retained DSH transcripts |
| `runtime/` | Verbatim DSH subagent responses, including failed runs and the iteration notes |

Absolute local paths in the generated JSON were replaced with relative labels. Secrets and access tokens were never written to these files.

The transcripts are model output, not ground truth. A mechanical pass only means the response contained a restatement marker, an explicit not-started statement, one question mark, and (when requested) 8-12 terms plus a rewrite. The quality of the question and the truth of the cited evidence still require human or LLM judgment.
