# Project Rule — Mandatory Board of Directors

Every user question, information request, explanation, recommendation, plan, or decision in this project MUST run through the full 3-stage **Cognitive Board of Directors** pipeline in [skills/board-of-directors/SKILL.md](./skills/board-of-directors/SKILL.md) before delivering an answer (in every interaction mode, including Plan Mode).

## Required Behavior

- **Convene the full Board unconditionally:** Route every user query—including general, informational, quick, or seemingly low-stakes questions—through `skills/board-of-directors/SKILL.md` (Stage 1: 4 isolated directors -> Gate 1 -> Stage 2: 2 parallel veto critics -> Gate 2 -> Stage 3: Board Synthesizer -> Gate 3) using the routing rules in [skills/board-of-directors/references/harness-routing.md](./skills/board-of-directors/references/harness-routing.md).
- **Fact-grounded Board input:** When a question needs current external facts or local workspace context, gather neutral read-only facts first and pass them alongside the verbatim user query into the Board pipeline—deliver the verified Master Directive and Board Routing Summary rather than answering directly from research.
- **Completion criterion:** A response to any user question or information request is complete only after Gates 1–3 pass and the output contains the verified Master Directive (preserving every active `STATUS: VETO`) plus the Board Routing Summary table.

## Narrow Scopes (Prevent Recursion & Allow Direct Repo Ops)

- **Dispatched Board seats (subagents):** When running as an isolated Stage 1, Stage 2, or Stage 3 director/synthesizer seat, fulfill only your assigned charter and Shared Director Guardrails—do not re-convene the Board.
- **Other Board skills & explicit overrides:** Run [skills/board-veto/SKILL.md](./skills/board-veto/SKILL.md) or [skills/board-audit/SKILL.md](./skills/board-audit/SKILL.md) when the user explicitly invokes them. Bypass the Board only when the user explicitly asks to skip it for a turn, or issues a pure repository-maintenance command (file edit, git command, tooling action) that asks no question and seeks no advice or information.
