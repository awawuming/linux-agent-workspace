---
name: linux-environment-verify
description: Validate installed Linux developer tools, Agent usability, Git worktree isolation, model connectivity and reproducibility with bounded smoke tests.
---
# Verify
Read AGENTS.md. Match checks to the approved stage; no unapproved changes. Report command, expected result, actual result and exit code. Keep evidence sanitized and local.
- CLI: command -v and --version/help; test in new shell if PATH changed. An installed binary is not proof of successful authentication.
- Git: verify local git operation and authorized remote access separately; don't print credential helper contents. Use a disposable, user-approved local repo to test worktree and branch isolation, never existing project branches. Verify tmux isolated session attach/detach without killing existing sessions.
- Agent: verify commands and current project instruction/skill discovery. User-approved minimal harmless model request is required for connectivity pass, otherwise UNKNOWN; don't spend unapproved credits or disclose secrets.
- GPU: report existing nvidia-smi status only; no claim that training works. No CUDA install in this deployment.
- Check disk delta and remaining storage, compare to approved budget. Check handoff from new session with local state.
- Classify PASS / FAIL / BLOCKED / NOT_TESTED per check. Failed or untested required checks preclude a full stage pass. Report rollback and next decision.
