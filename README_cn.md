# MY-T05-11：CI 日志诊断场景与测试框架

在项目文件夹中使用 Python 3.12 运行以下命令：

```bash
bash scripts/setup.sh
bash scripts/test.sh
bash scripts/demo.sh
```

[English version](README.md)

预期结果：测试通过，演示列出六个 `PASS`，最后显示 `Scenario checks: 6/6 passed`。
故障案例产生非零退出码是预期行为；演示脚本会检查退出码和真实报错是否符合设置。
这六项检查验证的是故障复现，不代表诊断工具已经达到任何准确率。

如果 Python 3.12 不在默认搜索路径，可在第一次设置时指定解释器：

```bash
TRIAGE_PYTHON=/absolute/path/to/python3.12 bash scripts/setup.sh
```

这个项目的目标是把一份保存到本地的 GitLab Python 任务日志转换为有证据的诊断报告。
目前完成的是独立的 CSV 示例程序、六个可重复执行的场景和自动化测试框架；`src/` 中的诊断器尚未实现。
当前日志来自本地命令执行，GitLab 阶段标记由脚本模拟生成。日志不是从 Monash GitLab 下载的记录。

本目录是 [MY-T05-11 小组课程仓库](https://git.infotech.monash.edu/fit2109/fit2109-s2-2026/group-assignment/MY-T05-11)的开发目录。
供老师检查的英文文档保留原文件名，中文版本在扩展名前加 `_cn`，例如 `README_cn.md`。
后续修改文档时应同步更新两种语言版本。

## 查看正常程序

```bash
.venv/bin/python scenario/csv-report/report.py
```

预期输出：

```json
{"items": 6, "rows": 3, "total": "13.00"}
```

程序读取 CSV 中的数量和单价，输出行数、总数量和总金额。示例数据由本项目新建。
它是诊断器未来要分析的目标程序，使用 Python 标准库，没有外部依赖。

## 查看单个场景

```bash
bash scripts/run_case.sh missing_input
```

这个命令会生成真实的 `FileNotFoundError`，并以状态 `1` 结束。
每次运行都复制一份临时项目，并在临时副本中设置故障，原始示例程序不被修改。
演示生成的日志和退出码位于 `artifacts/logs/`；`manifest.json` 记录预期和实际结果。

| 场景 | 预期结果 | 来源 |
| --- | --- | --- |
| `healthy` | 成功，退出码 0 | 本地正常对照 |
| `dependency_failure` | pip 安装失败，退出码 1 | 人为设置不存在的包，禁止访问包索引 |
| `missing_module` | 模块导入失败，退出码 1 | 人为移除自建格式化模块 |
| `missing_input` | 输入文件缺失，退出码 1 | 人为移除输入 CSV |
| `test_failure` | 测试断言失败，退出码 1 | 人为把测试期望总额改为错误值 |
| `unknown_failure` | 原因不明，退出码 7 | 人为设置没有详细诊断信息的失败 |

安装和演示均可离线运行。依赖安装失败案例使用 `--no-index`，不访问互联网，也不安装任何包。

## 技术组合与课程对应

本项目选择的核心组合是 Bash，加上数据处理和自动化测试两项技术。
实现优先采用课程中的方法，Python 部分使用标准库。

| 课程内容 | 本项目的用途 | 当前状态 |
| --- | --- | --- |
| Week 1–2：Bash、重定向、条件、循环、退出状态和引号 | 复制独立场景，组织阶段，失败时跳过后续步骤，保存日志和退出码 | 已实现 |
| Week 10：Data Wrangling，检查输入、提取、转换和汇总 | 将原始日志整理为保留原始行号的报错证据和结构化诊断结果 | 核心日志处理待诊断器阶段实现 |
| Week 11：Python 自动化、`unittest` 和 GitLab CI | 自动核验正常与失败场景，并让课程仓库执行同一套检查 | 本地测试已实现，GitLab runner 待验证 |
| Week 6：`venv` 和可复现环境 | 由 Python 3.12 创建项目环境，排除本机生成的环境文件 | 已实现 |
| Week 4–5：Git 分支、merge request 和 review | 记录各成员的实际开发与独立审查 | 已创建本地场景分支，团队协作待开展 |

Week 8 的日志和调试方法可用于解释诊断依据，作为辅助内容。
CSV 汇总程序是被诊断的目标项目；其数据处理不能替代诊断器本身对 Week 10 技术的运用。

## GitLab 验证

仓库提供初始 `.gitlab-ci.yml`，要求 runner 具备 Python 3.12 和 `venv`。
该配置会执行设置、测试和本地演示，并保留生成的日志。
尚未在小组 Monash GitLab runner 上验证。实际 job 日志应另行保存，注明项目、提交和 job 链接。

## 接下来完成真实观察

先按[观察步骤](docs/real-observation_cn.md)阅读保存的本地执行日志，记录成员实际排查，再由另一位组员独立复现核验。
OBS-002 已保存六个本地受控案例。Tai 已完成正常、缺失输入与断言失败三个案例人工、未计时的日志排查，Jason 已完成这三个案例的成员核验。团队对工作流需求的判断仍待完成，尚未测量诊断器收益。这条观察路线不依赖 GitLab runner；最终仍须在课程服务器上完成干净解压后的运行验证。
实际开发中遇到的失败，记录原始命令、日志、确认原因和排查过程。
人为设置的故障始终保留来源标签，不能写成团队过去真实遇到的事故。
按[实际观察记录](docs/real-observation_cn.md)记录，并由另一位组员核验。

## 项目结构

```text
scripts/               设置 演示 测试与场景执行脚本
scenario/csv-report/   独立编写的目标程序与示例输入
scenario/cases.json    故障来源 预期分类 退出码与证据
tests/                 自动化测试
src/                   后续诊断器实现位置
docs/scenario.md       场景说明
docs/real-observation.md  团队实际观察记录
docs/evidence/obs-002/  已保存的本地日志、退出码及执行来源
docs/ai-use.md         AI 辅助工作及人工核验状态
artifacts/             本机生成的日志和临时文件 不进入版本控制
```

README 和 `docs/` 中的每份文档均配有以 `_cn.md` 结尾的中文版本。
范围、来源和核验状态详见[场景说明](docs/scenario_cn.md)与 [AI 使用记录](docs/ai-use_cn.md)。
