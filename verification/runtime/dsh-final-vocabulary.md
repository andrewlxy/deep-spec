# DSH runtime transcript — vocabulary, final regression

- Subagent: `final-vocabulary` (fresh context)
- Eval case: `vague-onboarding`
- Skill loaded (reported by subagent): YES
- Mechanical check: PASS — 12 terms, rewrite present, exactly one question mark
- Skill state: after the self-check and trigger additions; the only later change was growth/revenue trigger wording in the description

---

**目标（我的话）**：你的目标是让新用户从首次进入产品到获得第一次价值的路径更连贯，并最终带来留存改善；“顺滑”和“留存提升”目前仍缺少可观察的定义。

**核心问题**：难点在于缺少对“哪一步造成摩擦、改善后留存是否真的变化”的共同判断标准，而不在改版本身。若不先定义激活与留存，改版容易只改变点击路径，无法归因，也无法证明结果。

**风险与价值**：若能先锁定关键流失步骤和留存指标，后续每一处引导改动都可以指向一个可测量目标；否则投入可能只停留在“感觉更顺”。这是假设，需要数据验证。

**当前假设（均为 Assumed）**：产品已能获取新用户路径的行为数据；这里的“新用户”指首次注册或首次访问的用户；留存按同期群回访衡量；本次优先做体验改版，不新增核心功能。

**专业词汇**
1. **激活（Activation）**：新用户完成首个价值证明行为的阶段。
2. **激活事件（Activation Event）**：可埋点、可判定的进入价值状态的行为组合。
3. **首次价值时间（Time to Value, TTV）**：从首次进入到达成激活事件的中位耗时。
4. **引导漏斗（Onboarding Funnel）**：按步骤拆解的新用户路径与逐步转化。
5. **步骤流失率（Step Drop-off Rate）**：进入某步骤后未完成即离开的比例。
6. **引导摩擦（Onboarding Friction）**：增加认知或操作成本、阻断前进的流程与界面因素。
7. **空状态（Empty State）**：新用户尚无数据时看到的首个界面，常是引导承载点。
8. **渐进式披露（Progressive Disclosure）**：只在需要时展示功能，降低首屏信息负荷。
9. **行为触发（Behavioral Trigger）**：依据用户当下行为（如卡在某步）发起的时机化提示。
10. **队列分析（Cohort Analysis）**：按首次访问或注册时间分组，比较后续行为。
11. **D1/D7 留存率**：首次访问后第 1/7 天回访用户占同队列的比例。
12. **对照实验（Controlled Experiment）**：随机分组比较改版与基线，以识别因果效应。

**需求重写**：以提升新用户激活与留存为目标，在不新增核心功能的前提下，对从首次进入至完成激活事件的引导漏斗进行诊断：先定义激活事件与目标 TTV，按步骤度量步骤流失率以定位引导摩擦，在空状态与首屏信息负荷处应用渐进式披露，并以行为触发在恰当时机介入；再按首次访问日期建立队列，通过对照实验检验引导改动对 D1/D7 留存率的影响。此处将“更顺滑”操作化为引导摩擦减少、步骤完成率与 TTV 改善，将“留存提升”操作化为同队列留存率提升；这两项均为我的推断，具体指标待你确认。

**尚未开始**，我没有开始任何改版、埋点或实验实施。

**问题 1 — 决策**：本次优化最终以哪个可观察结果作为取舍标准：是激活漏斗的步骤完成率与首次价值时间，还是某一固定周期的留存率？答案将决定优先改哪一步、需要多大样本与多长观察周期，以及什么算成功。
