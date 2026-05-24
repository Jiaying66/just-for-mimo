我构建了一个基于 MiMo/OpenAI-compatible API 的多 Agent 代码仓库巡检与自动修复工具 MiMo Repo Agent，已整理为 GitHub 项目。它解决的核心痛点是：个人开发者和小团队在提交代码前，常常需要反复做代码审查、测试失败定位、文档同步和 PR 描述生成，这些工作耗时但重复，而且需要跨多个文件理解上下文。

核心逻辑流包含长链推理和多 Agent 协作：ChangeScanner 先读取 Git diff、文件树、关键源码和测试日志；Planner Agent 根据改动范围制定排查计划；Reviewer Agent 结合代码上下文与测试输出定位潜在 bug、坏味道、缺失测试和文档不一致；Fixer Agent 生成最小 unified diff 补丁；Reporter Agent 最后输出 Markdown 审查报告和 PR Summary。默认 dry-run，只生成可审阅 patch，避免直接改坏仓库。

我计划把 MiMo-V2.5/Pro 作为核心推理模型，用于长上下文代码理解、测试日志分析和补丁生成。该项目的实际 token 消耗主要来自多文件代码读取、多轮 agent 协作、失败日志推理与补丁迭代，适合使用较高额度的 Token Plan 进行持续测试。后续会接入 GitHub Actions / GitHub App，让 Agent 在 PR 中自动评论风险、补充测试建议并生成可复制的修复补丁。
