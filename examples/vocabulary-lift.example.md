# Illustrative Vocabulary Lift

Example user request: "把我们的新用户引导做得更顺滑一点，最好能提升留存。"

The response below is an illustration, not a captured host run.

---

**目标复述（我的理解）：** 你想改善新用户引导，让用户更快获得核心价值，并最终提升留存。

**尚未开始：** 我还没有开始改动引导或分析数据。

### Domain vocabulary (10 terms)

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

### Requirement rewrite

以 14 天内新用户 Activation rate 为主指标，降低 Onboarding funnel 中 Drop-off rate 最大的步骤耗时并缩短 TTFV；先用统一的 Instrumentation/event taxonomy 获取分步骤的 Funnel step conversion 和 Cohort retention，再通过 A/B test 验证改动是否在改善 Activation rate 的同时不损害留存和客服成本。

**问题 2 — 验证：** 你愿意把"新用户在 14 天内完成首次核心动作"的 Activation rate 作为这次引导改动的验收主指标吗？
