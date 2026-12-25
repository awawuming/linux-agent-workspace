---
name: linux-environment-audit
description: Read-only inventory of Ubuntu Linux, dual-boot constraints, storage, GPU and existing developer/agent tools before environment deployment or migration.
---
# Audit
Read AGENTS.md first. Stage 0 only. Do not install or sudo.
- Read /etc/os-release; run uname -m, df -h /, df -h "$HOME", free -h, lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS. Record sanitized results; don't mount or write other partitions.
- Check command -v and version/help for git, gh, curl, tmux, rg, fd/fdfind, jq, python3, uv, node, npm, opencode, codex, claude. Check nvidia-smi if present (failure/absence does not justify driver changes). Never dump complete env or credential files.
- Identify package managers and existing user-managed runtimes without adding repositories. If needed, perform bounded HTTPS connectivity checks to official endpoints, without printing authentication headers, proxy URLs or tokens. Do not infer provider API functionality from network reachability.
- Report measured free disk, RAM, architecture, existing tools vs missing, blockers, and exact proposed commands, dependencies, cumulative space budget and rollback. Mark UNKNOWN where evidence missing.
- Produce .local/state.md/diagnostic summary after read-only system checks (workspace-local notes only). Stop for approval before Stage 1.
