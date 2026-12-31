# Vocabulary Lift

Vague language is expensive because two reasonable people can hear different tasks. When a request contains words such as "smoother", "better", "faster", "scalable", "AI-powered", or "premium" without an operational meaning, first raise the vocabulary, then rewrite the requirement.

## When to use it

Use a Vocabulary Lift when:

- the request is still ambiguous after you have read the available context; or
- the vague word could lead to materially different work; or
- the user cannot yet name an outcome, measure, or source of truth; or
- the domain has precise standard terms that prevent confusion.

Do not use it when the request is already operational. Extra terminology would add noise and delay the work.

## Output shape

Respond in the user's language and use this order:

1. **Domain vocabulary (8-12 terms):** a list or table with the term, a one-line operational meaning, and why it matters here.
2. **Requirement rewrite:** one tight paragraph using those terms. State what you inferred or changed.
3. **One question:** ask whether the rewrite preserves the user's intent, or ask the single point that would change the rewrite.

Keep one question mark in the message. The rewrite is a proposal for alignment, not a claim that you already understand perfectly.

## How to choose the terms

- Use terms a practitioner in that field actually uses in specs, measurements, papers, or code. Avoid generic business buzzwords.
- Choose terms that change what is measured, built, or rejected. "Latency" is useful; "synergy" is not.
- Keep standard English terms when they are the usual form in the user's field, even in a Chinese answer.
- Prefer 8-12 terms. More is a glossary dump; fewer is usually a translation, not a lift.
- Define each term in one line. Do not write a textbook entry.
- Make the terms mutually distinct. Synonyms inflate the count without adding precision.
- If the user's domain is unfamiliar, read an authoritative source first and cite where the vocabulary comes from. Do not fabricate jargon.

## Worked example (Chinese request)

**User:** "把我们的新用户引导做得更顺滑一点，最好能提升留存。"

**Domain vocabulary (10 terms):**

| Term | 操作定义 | 为什么影响这件事 |
| --- | --- | --- |
| Activation rate（激活率） | 新用户在一段时间内完成关键价值动作的比例 | 把"更顺滑"变成可衡量的结果 |
| Time to first value（TTFV） | 从首次使用到第一次获得核心价值的时间 | 捕捉引导中最慢的环节 |
| Onboarding funnel（引导漏斗） | 从注册到激活的关键步骤及每一步转化 | 定位流失发生在哪里 |
| Drop-off rate（流失率） | 在某一漏斗步骤停止前进的用户比例 | 决定优先修哪一步 |
| Aha moment（价值时刻） | 用户第一次完整体验到产品核心价值的事件 | 让"激活"有可观察的行为定义 |
| Funnel step conversion（步骤转化率） | 相邻两步之间的完成比例 | 把体验问题拆成可比较的指标 |
| Instrumentation / event taxonomy（埋点与事件分类） | 统一记录用户行为的事件名、属性和时间 | 没有它就无法复现和比较 |
| Cohort retention（同期群留存） | 同一批新用户在未来各周期的回访或付费比例 | 判断引导是否带来长期价值 |
| Empty state（空状态） | 用户尚无数据或尚未完成动作时的界面 | 常见的第一步障碍 |
| A/B test（对照实验） | 随机分流并比较两个版本因果效果的方法 | 区分改动效果与正常波动 |

**Requirement rewrite:** "以 14 天内新用户 Activation rate 为主指标，降低 Onboarding funnel 中 Drop-off rate 最大的步骤耗时并缩短 TTFV；先用统一的 Instrumentation/event taxonomy 获取分步骤的 Funnel step conversion 和 Cohort retention，再通过 A/B test 验证改动是否在改善 Activation rate 的同时不损害留存和客服成本。"

**One question:** "你愿意把“新用户在 14 天内完成首次核心动作”的 Activation rate 作为这次引导改动的验收主指标吗？"

This is not a promise that these metrics are the right ones for every business. The vocabulary makes the proposal specific enough to accept, reject, or correct.

## Failure modes

- Eight synonyms with no consequences.
- Buzzwords that no practitioner would recognize as a standard term.
- Definitions that are longer than the rewrite itself.
- Rewriting without asking the user to confirm the meaning.
- Hiding assumptions in the rewrite instead of stating what changed.
- Using the same vocabulary on every task. Terms must come from the field in front of you.
- Asking about more than one thing after the rewrite.
- Treating the vocabulary list as the deliverable when the user asked for work. It is a step toward a shared contract.
