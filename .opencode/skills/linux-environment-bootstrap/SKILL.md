---
name: linux-environment-bootstrap
description: Plan and execute approved lightweight Ubuntu developer and coding-agent installation stages; reuse existing tools, protect dual boot, track disk, and provide rollback.
---
# Bootstrap
Read AGENTS.md and DEPLOYMENT.md. Consume prior audit results; recheck stale assumptions. No installation until user approves specific scope and commands.
- Choose smallest dependency graph; verify official documentation, architecture, existing binaries and versions. Prefer existing apt/user runtime managers; use package simulation when supported and capture estimated download and installed sizes. Warn if apt proposes removals or upgrades beyond scope; stop.
- Present exact commands, sources, target paths, cumulative disk estimate and rollback. For vendor scripts, download to a temporary file, inspect before execution, verify official checksums if available. Avoid shell pipes from network, root agents, global config overwrites and credential reads.
- Execute only approved steps, in order. Back up existing configs before writes. Record versions, paths, exit codes, changed files and disk before/after. Reuse installs when compatible.
- Agent routing: don't let multiple managers overwrite the same config. Auth is human-operated; no secret transfer between agents. Avoid installing GUI tools unless justified.
- Stop after three evidence-driven failures, permission changes, unexpected removals, disk budget breach or unapproved actions. Do not bypass blockers. Use linux-environment-verify then update local state and await next approval.
