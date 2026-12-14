# 玻尔科学空间 · 引言与相关工作写作 / v3.0

## 好任务

把文献的适用范围写成领域共识容易造成虚假创新。对每条空白和贡献分别寻找前人依据和本文依据。

## 好作品

将本目录放在 Agent 可读取处，加载 [SKILL.md](SKILL.md)。向 Agent 提供材料及目标，指定“使用 introduction-writing 按原任务交付可复核结果”。先按任务定位原件，按技能正文处理，调用本目录的 [run.py](run.py) 辅助复核，再按任务格式提交。脚本与示例由本项目提供，Python 3.10+，无需联网。仅使用标准库，无需安装额外包。

工作 JSON 中 sources 由原件独立导出，按来源 ID、段落或行 ID 两级保存原文。rows 每行含唯一 id、text 与 evidence 数组，每条证据用 source_id、paragraph_id 和逐字 quote。输出 records 中的 start/end 为原段 Python 字符半开区间，index 用于反查。expected 可列应覆盖的索引键。flags 报告缺项、重复和错引，命中文字后仍需判断是否支持。 role 用 background、related、gap、contribution，group 为比较维度。gap 填 limitations，contribution 填 own_anchor。

把每个实质性背景句和相关工作比较句挂到相应证据。完整引言设 full_intro 为 true，检查四种角色。自有材料的来源键列入 own_sources；贡献行写 own_anchor 为“来源ID:段落ID”，并附同处直接引文。只存在于相关文献中的结果不得列作本文贡献。先交可连读的正文，证明表独立保存。

### 最小调用示例（合成演示）

输入见 [example.json](example.json)。从本目录运行 `python run.py example.json > audit.json`。示例数据为 UTF-8，运行时在工作区另存同结构的真实输入。

## 好效果

示例返回 G1 的原文区间和分组。移除限制条件会出现空白依据提示，替换原引文会出现错引警告。

将本研究的定位指向不存在的段落，即使有其他论文支持，也会触发核查。

这里只记录微型功能测试。没有组织方固定案例或基础 Agent 的本地对照，不能据此推算正式分数。复核时固定输入版本、工具和时间预算，统计错误条目、可定位条目与应处理总数，记录重跑及人工处理成本。更换语料时保留原始 ID 和版本，更新示例副本并重跑，逐条记录误报与漏报。程序异常时检查输入键、路径和编码，按 SKILL.md 人工复核受影响的部分。

## 仓库版本

根目录为第三版参赛文件。references/ 保留旧版参考资料，第三版运行无需加载。
