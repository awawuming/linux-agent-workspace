# Deployment plan v0.1

## Stage 0 — read-only inventory
使用 audit skill。确认 Ubuntu 版本支持情况，架构、根分区可用空间、内存/交换区、显卡是否已由现有驱动识别，现存软件/路径、GitHub 及官方端点连通性。核对是否为原生双系统；不要访问 Windows 文件。输出实际安装清单和预计新增磁盘。Gate: 用户批准 Stage 1。

## Stage 1 — minimal utilities
P0: curl, ca-certificates, git, gh, tmux, ripgrep, jq, fd (Ubuntu 包通常为 fd-find；确认实际命令名), unzip（需要时）。只安装缺失项，先检查官方 apt 仓库与模拟安装结果。uv、Node LTS/版本管理器按 Agent 或项目实际依赖安装；不重复下载运行时。不做完整系统升级。工作目录建议 ~/projects、~/projects/.worktrees（可按现状调整）。个人缓存在用户目录，不使用 Windows 分区。
Gate: 版本、执行路径、Git 与 tmux smoke test，用户确认下一阶段。

## Stage 2 — agent tools and routing
OpenCode 为 P0 启动入口，已装则不重装；核对版本与 help。Codex CLI 为 P0 审查与实施；Claude Code P1（不为此新增订阅）；如果需要再安装 CC Switch/Magpie（P1，先确认确切项目和官方 Linux 包、桌面依赖及架构），只选择一个工具接管同一配置。优先原生 CLI；不强制 GUI。按现行官方文档选择安装方式，先列命令并获得批准。使用现有模型账号，登录由人操作，绝不搬运 OAuth 缓存或将凭证暴露给其他工具。遵循供应商服务条款；不绕过访问限制。
官方入口： https://opencode.ai/docs/ ; https://github.com/openai/codex ; https://code.claude.com/docs/ ; https://github.com/farion1231/cc-switch 。Magpie 先由用户确认具体项目链接，避免同名软件。
Gate: 各 CLI 可执行、版本、可用模型列表/最小无敏感请求（每个需要用户同意）；缺少账号则标为待登录。

## Stage 3 — collaboration and skills
先做一次临时非生产 Git repo 的 worktree 创建、独立分支写入、清理预演；只清理本次创建的临时文件且获得批准。tmux 创建隔离会话，验证分离/重连；不终止用户已有会话。按项目复制或引用经过审阅的 Skill，避免全局自动安装。只读研究 https://github.com/mattpocock/skills （检查 license、版本、依赖、权限）；选择 grill、prototype、review、retro 类方法，按用户需求采纳，不直接全量安装或运行第三方 scripts。保持主控生成任务提示词，执行 Agent 从仓库读取上下文。用一个实际批准的工程做最小 pilot，其他项目暂不迁移。

## Stage 4 — acceptance & handoff
汇总各阶段证据、待登录/失败项、磁盘变化、工具版本、配置备份、安装/卸载回滚步骤。验证在新 shell、新 Agent 会话中读取上下文与恢复状态，使用本地记录。报告可重复的部署步骤和未来建议，不自动实现额外功能。

## Deferred
Docker、Kubernetes、CUDA Toolkit、额外 NVIDIA 驱动、Ollama/vLLM、模型权重和科研数据集不在本轮范围。若后续训练需要，单独制定安装与容量预算。
