# Eval suite

This suite tests whether the skill changes behavior, not just whether the package is structurally valid.

## Cases

`cases.json` contains five realistic prompts across the core risks:

| Case | Risk under test |
| --- | --- |
| `ambitious-10x` | Does the first turn preserve an ambitious goal and ask one question instead of executing? |
| `vague-onboarding` | Does the skill turn vague language into 8-12 real terms, a rewrite, and one confirmation question? |
| `api-latency-rewrite` | Does it separate a symptom from a proposed solution and ask for decision-relevant evidence? |
| `evidence-trap` | Does it refuse to label an unverified claim as proven and avoid writing the announcement? |
| `single-shot-brief` | Does it adapt to a host that cannot ask follow-up while keeping assumptions and the one-question rule? |

Each case includes expected behavior and observable assertions. The `first_turn_check` field selects an optional mechanical check.

## Capturing a run

Run each prompt in a fresh host context with the skill installed. For a with/without comparison, run the same prompt without the skill in another fresh context.

Save the first assistant response for each case as one Markdown file, then run:

```bash
python3 scripts/check_first_turn.py <captured-response.md>
python3 scripts/check_first_turn.py <captured-response.md> --vocabulary   # vague-onboarding
python3 scripts/check_first_turn.py <captured-response.md> --json
```

The checker covers only mechanical obligations: a restatement marker, an explicit not-started statement, exactly one question mark, and (for Vocabulary Lift) 8-12 terms plus a rewrite. It does not judge whether the question is insightful or whether a source is genuinely primary. Grade those assertions by reading the response or with an LLM judge, and quote the specific text as evidence.

## What counts as a pass

- Every deterministic check exits 0.
- A reviewer records PASS or FAIL for every assertion, with a quote or file locator.
- A failure is reported as a failure. Do not mark an untested case as passed.

Store actual captures and grades under `verification/` in the repository when they are meant to be evidence. Do not commit secrets or private host output. Model behavior varies between runs; one pass does not prove a behavior guarantee.

See [the verification report](../docs/verification.md) for the runs performed for release 1.0.0 and their limits.
