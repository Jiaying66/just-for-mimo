# MiMo Repo Agent

一个基于 MiMo / OpenAI-compatible API 的代码仓库巡检与自动修复 Agent。它面向个人开发者和小团队，解决「代码质量检查、测试失败定位、文档同步、PR 说明生成」这些重复但耗时的问题。

## 核心能力

- 扫描 Git 仓库最近变更，识别潜在 bug、坏味道、缺失测试和文档不一致
- 自动运行测试/静态检查，并把失败日志交给 LLM 进行长链推理分析
- 生成可审阅的修复补丁、单元测试补丁和 PR 描述
- 支持 Planner / Reviewer / Fixer / TestRunner 多 Agent 协作模式
- 默认 dry-run，不会直接覆盖代码；通过 `--apply` 才写入 patch

## 为什么适合 MiMo Orbit 100T Token

这个项目天然消耗大量上下文和推理 token：需要读取多文件代码、理解历史 diff、分析测试日志，并多轮生成补丁。MiMo-V2.5/Pro 的长上下文与 agentic coding 能力适合作为核心推理模型。

## 快速开始

```bash
pip install -e .
export MIMO_API_KEY="your_api_key"
export MIMO_BASE_URL="https://api.mimo.example/v1"   # 替换为实际兼容接口
mimo-repo-agent scan --repo . --dry-run
```

## 示例

```bash
mimo-repo-agent scan --repo ./demo --max-files 20
mimo-repo-agent fix --repo ./demo --issue "pytest failing in test_parser.py" --dry-run
mimo-repo-agent pr-summary --repo ./demo
```

## 架构

```text
Git Repo
  ├─ ChangeScanner: 获取 diff、文件树、依赖信息
  ├─ TestRunner: 运行 pytest / npm test / lint
  ├─ Planner Agent: 制定排查计划
  ├─ Reviewer Agent: 发现风险与改进点
  ├─ Fixer Agent: 生成最小补丁
  └─ Reporter Agent: 输出 Markdown 报告与 PR 描述
```

## 目录结构

```text
src/mimo_repo_agent/
  cli.py          # 命令行入口
  config.py       # API 与运行配置
  llm.py          # MiMo/OpenAI-compatible client
  scanner.py      # 仓库扫描与 diff 抽取
  agents.py       # 多 Agent 编排
  patcher.py      # patch 生成与应用
  reporter.py     # 报告生成
examples/
  sample_report.md
  token_plan_application_cn.md
```

## 开发计划

- [x] 仓库扫描、diff 抽取、测试日志采集
- [x] 多 Agent 编排原型
- [x] Markdown 审查报告生成
- [ ] GitHub App 集成，自动评论 PR
- [ ] 支持 OpenClaw / Claude Code / Cursor 工作流
- [ ] 引入向量索引，支持百万 token 级仓库上下文压缩

## License

MIT
