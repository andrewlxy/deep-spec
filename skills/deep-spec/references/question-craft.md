# Question craft

The question is the steering wheel of this skill. A good question changes the brief, the plan, or the evidence. A weak question only fills a form.

## Choose the single question

First remove questions already answered by the conversation or the provided materials. If the answer can be found safely in a file, repository, page, or local tool, look it up instead of asking. Then score the remaining candidates:

- **Leverage:** Would the answer change the Success Contract, the plan, or the acceptance evidence?
- **Uncertainty:** How much do we actually not know?
- **Cost to answer:** Can the user answer quickly from memory, or does it require research?
- **Cost of being wrong:** What happens if we guess incorrectly?

Ask the unresolved question that most changes the plan. A useful heuristic is:

> leverage × uncertainty ÷ cost to answer

The exact arithmetic is not important. The discipline is choosing one question instead of asking everything that feels useful.

## The three axes

| Axis | What it uncovers | Typical cue | Question pattern |
| --- | --- | --- | --- |
| **Decision** | The outcome, trade-off, veto, or person who decides | "I am not sure whether to choose A or B" | "When X and Y conflict, which result do you want to protect, and what would justify trading it away?" |
| **Information** | The source of truth, its owner, freshness, and access | "We have data... somewhere" | "Which source is authoritative for this decision today, and who can give access to it?" |
| **Verification** | The observation or threshold the user would accept as proof, or use to reject the result | "It works if it feels better" | "What result would make you reject this even if the demo looked good?" |

These are not the only possible questions, but every question should be traceable to at least one of them. If a question is about neither how a choice is made, where truth lives, nor how success is checked, it needs a strong reason.

## Wording rules

- Ask one thing. A sentence with "and" that asks two things is two questions; split it and keep only the most valuable one.
- Use the user's language. Keep domain terms in their usual standard form.
- State why the answer changes the plan in one short sentence before the question.
- Offer concrete options only when they really reduce ambiguity. You may mark one recommendation, but still ask a single question.
- Make the question easy to answer from memory. Ask for an observable phenomenon or an actual decision, not for a self-description.
- End the message with exactly one question mark (or `？`). Do not add rhetorical questions or "Does that make sense?" as a second one.
- Avoid leading questions that reveal the answer you want. Use "which" or "what" before "don't you agree".
- Do not ask for information you were already given. Re-reading the context is cheaper than making the user repeat themselves.
- Do not ask the user to do research you can do yourself with available tools.

## Examples

**Weak:** "Could you share your budget, timeline, team, current stack, and success metrics?"

Why weak: five questions bundled, likely answered in different ways, and no prioritization.

**Better (Decision):** "If you cannot have both initial revenue and a free tier at launch, which one should this plan protect first, and what would justify relaxing it?"

**Better (Information):** "Which dataset is authoritative for the churn number you want to move, and can I inspect its raw event log?"

**Better (Verification):** "What observed change would make you say this onboarding fix worked even if the conversion dashboard moved by only a little?"

**Weak:** "Are you sure you don't want a rewrite?"

Why weak: leading, binary, and usually a disguised proposal.

**Better:** "What evidence would make a rewrite worth the cost compared with fixing the current bottleneck?"

## Handle the answer

1. Repeat the answer in one short line in your own words so the user can catch a misunderstanding.
2. Put it on the relevant axis and update the Success Contract.
3. If the answer creates a contradiction, name the conflict and ask one question about which constraint wins.
4. If the user says "I do not know", propose one explicit default, mark it **Assumed**, and ask the single question that would confirm or correct it.
5. If the answer reveals new ambiguity, consider a Vocabulary Lift before asking another question.
6. After an answer, ask only the next question or present the brief. Do not re-ask the previous one.

## When to stop

- Stop when the Success Contract is decision-ready: outcome, decision, acceptance evidence, constraints, and non-goals are stated or explicitly assumed.
- Stop at five questions by default. Present a provisional brief and mark what remains unknown. The user may ask you to continue digging.
- Stop immediately if the user confirms the brief or says to proceed. Switch from asking to executing; do not continue interviewing once the gate is passed.
- If the user only asks for an exploratory conversation, stop at the brief and label it as thinking rather than a plan.

## Anti-patterns

- A list of numbered or bulleted questions.
- Multiple question marks in one message.
- "Can you tell me more?" without saying which decision the answer changes.
- Asking for permission instead of an objective criterion.
- Asking about preferences when an outcome measure is more stable.
- Re-asking answered questions, or asking for facts already in the files.
- Deferring an explicit request for a Vocabulary Lift behind another question. The lift is part of alignment; deliver it, then ask one confirmation question.
- Continuing to ask after the user has said "go".
- Making the user choose between options that you invented without saying what would decide between them.
- Following the budget mechanically; a high-value answer can justify one more question, and five weak answers never justify stopping early.
