# Depth and evidence

## Deeper, not bigger

"Bigger" adds scope: more features, more stakeholders, more sections. "Deeper" reduces uncertainty about the thing that already matters. The best depth move is the one that most changes whether the plan can be right.

### Depth moves

Choose one to three of these per brief. They are not a checklist to perform in full.

1. **Explain the mechanism.** What causes the current result? Draw the causal chain and find the step with the largest leverage.
2. **Find the binding constraint.** Which limit, bottleneck, policy, or incentive actually determines the outcome? Confirm it with a measurement, not an assumption.
3. **Look for the strongest counterexample.** What evidence would embarrass the plan? Read negative results, failure postmortems, or the worst cohort.
4. **Start from the reference class.** What does the base rate say happens to similar projects, interventions, or markets? How is this case different?
5. **Measure before changing.** Establish a baseline with the same instrument you will use to judge the result. "Before" is part of the evidence.
6. **Design the smallest discriminating experiment.** What is the cheapest test that would change the decision one way or the other?
7. **Compare with the best existing solution.** What do the strongest current practitioners or products do, and why does it fail or succeed here?
8. **Read the primary artifact.** Inspect the spec, code, dataset, paper, contract, or log rather than a summary of it.
9. **Run a pre-mortem.** Assume the plan failed. What are the most plausible causes, and which can be checked now?
10. **Check incentives and failure modes.** Who benefits from the current result? What does the system reward? Where do edge cases break it?

For each selected move, record: why it matters, the primary source / method / tool, the artifact or measurement it produces, and the falsifier. A move without a falsifier is a research topic, not a check.

## Primary sources first

Use secondary sources to find leads. Use primary sources to justify conclusions.

| Field | Primary material to inspect | Objective evidence to produce |
| --- | --- | --- |
| Software | Language and protocol specs, source at a pinned commit, issue tracker, tests | Reproducible test output, benchmark, trace, profile, diff |
| Product and growth | Raw event logs, funnel definitions, experiment assignment, cohort data, customer interviews | Reproduced funnel query, experiment result with confidence interval, retention table |
| Science and research | Original papers, methods, data and code, pre-registrations, replications | Reanalysis, measured effect with uncertainty, independent replication status |
| Business and finance | Audited filings, contracts, invoices, cohort economics, primary interviews | Reconciled unit-economics model, cohort margin, variance against source |
| Law and policy | Statutes, regulations, cases, official records, effective dates | Citation with version and effective date, verification against official text |
| Health and medicine | Regulatory approvals, clinical guidelines, primary trials, systematic reviews | Appraisal against guideline, reported effect and uncertainty, applicability caveats |

Always record a locator:

- web: URL, page title, retrieval date;
- document: file path and line range or section number;
- code: repository, commit SHA, path, and lines;
- data: dataset name, version or hash, query, and row counts;
- experiment: hypothesis, assignment method, sample size, metric, result;
- local tool: exact command, exit code, and relevant output.

If you cannot access the source, write **Unverified** and ask for the exact artifact or name the procedure needed. Do not fill the gap with confident prose.

## Evidence labels

| Label | Meaning | Required support |
| --- | --- | --- |
| **Observed** | You read, ran, measured, or inspected it | Locator and the observed result |
| **Derived** | A conclusion follows from cited Observed facts | Cited facts and the inference |
| **Assumed** | A working premise, not yet checked | How it will be tested or what would change it |
| **Unverified** | Not checked or not accessible | What is missing and why it matters |

Use these labels in the brief and Evidence Ledger. A confident tone is not evidence. A citation you did not read is not Observed.

## Acceptance evidence

Acceptance evidence is falsifiable when someone else could run the check and possibly get a failure. It names the object, the measure, the threshold or observation, and the conditions.

- **Weak:** "The app is faster."
- **Better:** "On build `abc123`, p95 server latency for `GET /search` is below 300 ms over 10,000 sequential requests, measured with the same load-test script as baseline `main@def456` (baseline 480 ms)."
- **Weak:** "Users are happier."
- **Better:** "CSAT on the post-checkout survey rises by at least 5 points over four weeks against the previous period, with no more than 2 point drop in response rate; raw responses and query are attached."

When a threshold is genuinely unknown, say so and propose a measurement that will set it. Do not invent certainty.

Prefer checks that are:

- **Falsifiable:** a defined failure is possible;
- **Independent:** not judged only by the thing being evaluated;
- **Reproducible:** another person can repeat them;
- **Proportionate:** cheap enough to run before declaring success;
- **Outcome-relevant:** measure the promised outcome, not an easy proxy.

## Evidence Ledger and the "done" gate

Every material claim gets one row:

| Claim | Status | Evidence / locator | Check / reproduce | Result |
| --- | --- | --- | --- | --- |
| What is asserted | Observed / Derived / Assumed / Unverified | Source, path, command, or "none" | Exact check or procedure | PASS / FAIL / NOT RUN / n/a |

The gate is:

1. Write the claim in plain language.
2. State the check that could falsify it.
3. Run the check, or record it as not run.
4. Record the result and where to find it.
5. Only then use language such as "done", "fixed", or "works".

If a check failed, say so and report the failure; a failed check is evidence. If a check was not run, write "Not verified". Never use "should work" as a result.

## Reasoning hygiene

- Separate observation from interpretation. Put the raw fact first, then the inference.
- Name the reference class before forecasting a rate or outcome.
- Look for selection bias, survivorship, missing denominators, and stale baselines.
- Prefer the least convenient measurement; it is more likely to test the plan.
- When two sources conflict, check primary text, version, and effective date.
- Distinguish "no evidence of X" from "evidence of no X".
- After execution, report failures and missing checks with the same prominence as passes.
