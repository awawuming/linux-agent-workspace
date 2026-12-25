---
name: linux-environment-retro
description: Capture evidence-based deployment retrospectives, failure causes and handoff state; propose reusable improvements without blindly adding rules.
---
# Retro
Read AGENTS.md and local state. Separate verified observations, hypotheses, and suggestions.
1. Summarize goals, actual outcomes, test evidence, unresolved risks and changed files.
2. Identify failure root causes with evidence; distinguish environment, configuration, user decision, model/provider and skill failures.
3. Propose smallest durable change (documentation, test, guardrail or skill) only if it prevents recurring issues. Keep task-specific one-off details in local state, not universal rules.
4. Record rollback, remaining budget, next exact step and prerequisites in .local/state.md. Label whether self-reviewed or independently reviewed.
5. Ask for approval before changing shared skills/rules or publishing. Never upload local diagnostics, credentials, or personal configuration. Preserve the human + lead AI discussion workflow.
