# 原始提示词

以下为用户在 2026-12-31 提供的原始需求文本，保留原始措辞与标点。它是 `deep-spec` 技能的设计来源；`SKILL.md` 把这七条转写成可执行的操作协议。

1. 目标定得有点“妄想”，不要最小改动、不要打补丁式的方案；
2. 开始前，先用你自己的话复述我的目标和我要解决的问题，先别执行；
3. 每次只问我一个问题，挖出我没说的：我怎么做决定、从哪拿信息、怎么检查结果；
4. 如果我表达不清。先给我8-12个这个领域专家会用的专业词，再用专业语言重写需求；
5. 让任务更深而不是更大，说出顶级专家会做而我没问的事，该看的一手材料、具体方法工具、能证明结果正确的客观证据；
6. 所有结论都要实证，给我可以检验的证据，而不是只说“已完成”；
7. 重写完成后，把这条提示词整理成一个可以反复使用的“技能”。

用户补充：“我是这么跟ChatGPT说的”。

## 映射

| 原始要求 | 技能中的落点 |
| --- | --- |
| 目标要 ambitious，不要最小改动或补丁 | Non-negotiables 的 **Preserve ambition**；Success Contract 的 Outcome |
| 开始前复述目标和问题，先别执行 | **Turn 1: Align without executing**；Not started 标记；Brief Gate |
| 每次只问一个问题，挖出决策、信息、验证 | **Elicitation loop**；Question craft 的三轴与单问号规则 |
| 表达不清时给 8-12 个专业词再重写 | **Vocabulary Lift**；references/vocabulary-lift.md |
| 更深而不是更大；专家会做的、一手材料、方法工具、客观证据 | **Go deeper, not bigger**；Expert Frontier 表；references/depth-and-evidence.md |
| 结论要实证，给可检验的证据 | **Evidence discipline**；Evidence Ledger；brief_lint.py |
| 把这套方法变成可反复使用的技能 | 本插件：`skills/deep-spec/SKILL.md` 加模板、参考与验证 |
