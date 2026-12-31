<!--
Deep Spec decision brief.
Keep it compact. Complete the Success Contract before execution and the
Evidence Ledger after execution. Run scripts/brief_lint.py before calling it final.
-->

# Decision Brief: {{title}}

- **Status:** draft
- **Language:** {{language}}
- **Owner:** {{owner}}
- **Last updated:** {{YYYY-MM-DD}}

## 1. Goal restatement

{{Restate the user's goal and its ambition in your own words.}}

## 2. Problem and stakes

{{What obstacle or decision sits behind the request, and what changes if it succeeds or fails?}}

## 3. Success contract

| Field | Contract |
| --- | --- |
| Outcome (observable) | {{What will be visibly different in the world?}} |
| Decision it informs | {{Which decision or next move will this change?}} |
| Acceptance evidence | {{Measure, test, observation, and threshold that would prove it.}} |
| Constraints | {{Time, budget, tools, policy, or other limits.}} |
| Non-goals | {{What is deliberately out of scope.}} |

## 4. Decision rules and trade-offs

{{How shall competing outcomes be weighted? Who decides? What would veto the plan?}}

## 5. Information sources

| Source | Type | Status | Locator / access |
| --- | --- | --- | --- |
| {{Source name}} | {{primary / secondary / stakeholder}} | {{Observed / Assumed / Unverified}} | {{URL, path, dataset, or owner}} |

## 6. Expert frontier

> One to three moves a top practitioner would make that the user did not ask for. Deeper, not bigger.

| Move | Why it matters | Primary source / method / tool | Produces | Falsifier |
| --- | --- | --- | --- | --- |
| {{Move}} | {{Mechanism or decision at risk}} | {{What to read, run, or inspect}} | {{Artifact or measurement}} | {{What result would prove it wrong}} |

## 7. Execution plan

1. {{Smallest decisive step first.}}
2. {{Next step, with the check that gates it.}}

## 8. Risks and assumptions

- **Assumption:** {{...}} — *Test:* {{how to confirm or falsify it}}.
- **Risk:** {{...}} — *Mitigation:* {{...}}.

## 9. Evidence ledger

| Claim | Status | Evidence / locator | Check / reproduce | Result |
| --- | --- | --- | --- | --- |
| {{Claim}} | {{Observed / Derived / Assumed / Unverified}} | {{URL, file:line, command, or "none"}} | {{Command or procedure}} | {{PASS / FAIL / NOT RUN / n/a}} |

**Status legend:** Observed = read, ran, measured, or inspected; Derived = inference from cited Observed facts; Assumed = working premise; Unverified = not checked.

## 10. Next question

{{One highest-value question, ending with exactly one question mark.}}
