# 团队实际 CI 使用记录

[English version](real-observation.md) · [中文 README](../README_cn.md)

每条记录对应一次实际观察。保留项目、提交和 job 的来源，将人为故障明确标为人为设置。
OBS-001 记录已检查的 GitLab 调度失败，该任务没有执行日志；这不能证明运行时日志诊断痛点已经得到验证。

## OBS-001：没有匹配的 runner，任务未启动

### 来源与职责

- 检查日期：2026 年 10 月 16 日（马来西亚，UTC+8）。
- 浏览器检查执行者：ChatGPT，受 Tai Chen 委托。GitLab 登录账户和历史 pipeline 创建者均为 Tai Chen；这不代表 Tai 在本次检查中完成了计时的人工排查。
- 人工调查者与独立组员核验者：尚未记录；不声称已完成成员核验。
- 仓库：[MY-T05-11](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/group-assignment/MY-T05-11)。
- 分支：`TaiChen_1.0`。
- 提交：`68fc86b6cb59daa8e7881c8e4f92f232a6bcc7f0`。
- Pipeline：[#158170](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/group-assignment/MY-T05-11/-/pipelines/158170)，失败。
- Job：[#484296，scenario_and_tests](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/group-assignment/MY-T05-11/-/jobs/484296)，配置的阶段为 `verify`。
- 历史创建时间：2026 年 10 月 12 日 21:49:21，UTC+8。任务列表显示 job 于 23:00:05 结束，pipeline 页面显示 pipeline 于 23:00:06 结束。
- Job 页面显示的排队时间：1 小时 10 分 43 秒。这是基础设施等待时间，不是人工调查耗时。
- 来源：小组项目已有的 CI 状态。本次检查没有注入故障；六个本地受控案例应另行报告。

### 浏览器证据

以下是 GitLab 页面中的相关原文摘录，不是下载的命令执行日志：

> The job was stuck in pending state with no matching runners available. Check your runner tags or configuration

含义：没有可匹配的 runner，任务一直处于等待状态；需检查 runner 标签或配置。

> This job does not have a trace.

含义：该任务没有执行日志。Pipeline 中的任务链接也将失败描述为 `stuck pending without matching runners`。

由于 GitLab 明确报告没有 trace，无法为该 job 保存原始执行日志或证据行号。本次未观察到 runner 执行器、Python 版本、命令输出、应用退出码、pip 错误或测试失败。仓库配置列出了 `setup.sh`、`test.sh` 和 `demo.sh`，但没有证据表明本 job 执行过它们。

### 检查步骤与其他可用任务

1. 打开小组 pipeline 列表，可见三个历史 pipeline。
2. 打开 #158170 及其 job #484296，将通用的 Failed 状态与具体 runner 提示、没有 trace 的状态对照。
3. 检查另外两个小组 job：pipeline #158160 中的 [#484264](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/group-assignment/MY-T05-11/-/jobs/484264) 被取消，显示排队 16 分 8 秒；pipeline #158150 中的 [#484229](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/group-assignment/MY-T05-11/-/jobs/484229) 被取消，显示排队 16 分 17 秒。页面显示取消状态，没有命令输出；取消原因尚未确定。
4. 直接访问小组 runner 页面返回 404，可见功能菜单中也没有 runner 管理入口。这不能证明 runner 究竟是不存在、离线、受限还是不匹配。
5. 经 Tai 另行授权，仅检查个人课程仓库 [tche0186](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/tche0186/-/pipelines) 的 pipeline 和 job。Pipeline 页面显示 CI/CD 入门界面，[job 页面](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/tche0186/-/jobs) 显示 `All 0`。

本次属于 AI 辅助浏览器检查，不是计时的人工基线试验。没有收集人工诊断耗时或正式搜索步数，也没有重试任务、新建 pipeline、修改 runner 设置、创建 commit 或 push。

### 结论与限制

- **已证实：** 小组确实遇到了 CI 调度失败。仅凭 Failed 状态无法判断应用命令是否运行；本任务详情指出调度问题，并明确说明没有 trace。
- **原因边界：** GitLab 报告没有匹配的 runner，但具体标签或配置原因尚未独立确定。本地 CI 配置没有指定 job 标签，仅凭这一点不能认定失败就是缺少标签造成的。
- **尚未证实：** 冗长日志是否难以调查、拟议的四类运行时错误、人工诊断工作量、诊断器准确率和节省时间。
- **工具边界：** 以执行日志为输入的离线工具，无法从不存在的 trace 诊断该 job。此记录应作为工作流背景和限制，不应计作运行时分类案例，也不能据此宣称原有痛点已得到验证。
- **恢复与成员核验：** 尚未完成。历史 job 仍为失败状态，未观察到成功的替代运行。

### 可选的 GitLab 后续检查

1. 向项目 Maintainer 或教学团队确认可用 runner、所需标签、是否接受无标签任务，以及是否允许在 `TaiChen_1.0` 上运行。不要猜测标签，也不能假定课程服务器账户就等于可用的 GitLab runner。
2. 有合适 runner 后运行正常流程，保留新 job 链接、提交编号和完整原始 trace。若现有配置兼容，不一定需要新 commit；确需修改配置并提交时，仍需另行审批。
3. 从实际开发或明确标注的受控案例中收集运行时失败。真实 runner 的日志可以包含人为故障，但不能把它写成偶然事故。当前 demo 会处理预期失败，因此 demo job 成功不代表每个受控案例都成功。
4. 由一位成员独立阅读不熟悉案例的原始日志，记录证据、步骤和耗时，再由另一位成员核验故障设置与原因。将这项真人观察与 AI 辅助检查、后续冻结的正式评估分别记录。

本地观察不依赖 GitLab 执行。成员观察和核验尚未支持痛点之前，提案应继续保留“日志诊断痛点尚待验证”的状态。

## 现在先做的本地练习

在 `Assignment code` 中完成以下步骤。先由一位组员操作，再由另一位组员复现核验。
这是理解和验证场景的练习，已知故障设置，不计入后续正式诊断计时评估。

1. 按[中文 README](../README_cn.md) 创建 Python 3.12 环境，运行自动测试和六个场景演示。
2. 运行正常程序：`.venv/bin/python scenario/csv-report/report.py`。
   核对三行数据的数量合计为 6、金额合计为 13.00。
3. 运行 `bash scripts/run_case.sh missing_input`。
   该命令仅在临时副本中删除输入 CSV；预期得到 `FileNotFoundError`，退出码为 1。
4. 阅读演示保存的 `artifacts/logs/missing_input.log`，记录真正的异常、缺失文件路径和报错位置。
   说明看到最后一行通用的 job 失败提示后，还需要做哪些检查才能定位到输入文件。
5. 再运行正常程序，确认原始输入和源代码仍然正常；请核验者重复上述步骤。
6. 如实填写下面的观察记录：来源为本地实验，故障为人为设置；GitLab job 链接填写“未运行”。
   写下这次操作是否支持设计中的痛点，以及场景或工具需要怎样调整。

若默认路径没有 Python 3.12，可按[中文 README](../README_cn.md) 的 `TRIAGE_PYTHON` 方式指定解释器。
真实 GitLab 观察应另建一条记录，保留提交编号、job 链接和下载的原始日志。

## 记录内容

- 观察日期：
- 观察者：
- 独立核验者：
- 程序的实际用途：
- 仓库地址：
- 提交编号：
- GitLab job 链接：
- 失败是否人为设置及具体设置：
- 执行命令与环境：
- 原始日志文件位置：
- 实际观察到的错误：
- 为定位原因执行的操作和耗时：
- 经验证的原因及验证办法：
- 如何恢复成功运行：
- 日志诊断工具可以改善的具体步骤：

## 第一次 GitLab 观察

1. 组员先确认示例项目和技术选择，提交到小组 Monash GitLab 仓库。
2. 在 runner 上执行一次正常任务，保存 job 链接和原始日志。
3. 遇到实际失败时保留原始证据，再排查和恢复；若任务成功，如实记录成功。
4. 为扩大测试覆盖添加故障时，填写人为设置及操作方法。
5. 由另一位组员重跑并核验原因，区分观察事实和推测。
