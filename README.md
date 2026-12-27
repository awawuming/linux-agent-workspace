# Linux Agent Workspace

面向 Jamie 的 Ubuntu 双系统部署与个人 Agent 工作流。目标是以 OpenCode 作为自举入口，建立可审计、可接续、轻量化的本地科研/软件工程环境。不是重装系统，也不是自建大型 Harness。

## 启动

1. 在 Ubuntu 安装或确认 Git 与 OpenCode（官方文档 https://opencode.ai/docs/）。
2. 登录 GitHub 并获得此私有仓库的访问权；登录模型供应商（在 OpenCode 中使用其当前支持的登录/连接功能）。
3. 克隆本仓库，进入仓库根目录运行 `opencode`。
4. 粘贴 [START.md](START.md)。OpenCode 将读取 AGENTS.md；项目 Skills 位于 .opencode/skills/。若当前版本不自动发现，明确要求逐份读取对应 SKILL.md。
5. 首轮仅诊断，等待用户批准安装计划。后续按 [DEPLOYMENT.md](DEPLOYMENT.md) 执行。
6. 用 [STATE.md](STATE.md) 恢复任务；将实际机器记录保存在本地 ignored 目录。

## 文档
- AGENTS.md：主控、执行、审查职责及强制约束。
- DEPLOYMENT.md：分阶段安装、优先级和验收。
- STATE.md：初始状态与断点模板。
- .opencode/skills：环境诊断、部署、验收和复盘。
- .gitignore：屏蔽本地报告、配置和密钥常见路径。

## 非目标
不修改 Windows、分区/EFI、驱动、网络安全设置；默认不安装 Docker、本地大模型、CUDA Toolkit、完整深度学习依赖。保留既有 Windows 工作环境及主控 AI 讨论后写任务提示词的模式。

此仓库只提供环境部署与治理规范，尚未在目标 Ubuntu 上执行。

## 只读核对技能副本

在仓库根目录执行 `python3 scripts/skill_inventory.py .opencode/skills`。可按需追加已知技能根目录，如 `"$HOME/.claude/skills" "$HOME/.agents/skills"`。仅扫描各根目录下一层的 SKILL.md，不安装、执行或删除技能。输出中的 root1、root2 按传参顺序编号，目录名可能涉及个人信息，结果仅供本地查看。

按文件头的简单 name 字段分组，按 SKILL.md 原始字节比较。同名不同内容需人工检查，换行差异也会计入，附属脚本不参与比较。退出码 0 表示扫描完整且无同名差异，1 表示发现差异，2 表示有跳过项或参数有误。遇到链接、不可读目录、缺失文件或不支持的文件头时先检查 skipped。运行测试用 `python3 -m unittest discover -s tests`。
