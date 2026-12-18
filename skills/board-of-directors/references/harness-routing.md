# Harness Routing & Goal-Based Model Selection

Select the routing profile matched to the user's goal stakes and available subagent/orchestration harness. Verify exact model IDs at runtime rather than assuming retired models (never use `gemini-1.5-pro`).

---

## 1. Goal-Based Routing Profiles (Antigravity-First)

All profiles below use verified Antigravity model IDs (`gemini-4-neon`, `gemini-4-hydrogen`, `claude-opus-5-5`, `claude-sonnet-5-5`).

| Profile | When to Select | Stage 1: CEO & Math | Stage 1: Ethics & History | Stage 2: Tactical & Pre-Mortem | Stage 3: Synthesizer |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`antigravity-default`** *(Default)* | Standard engineering, product, or strategy decisions requiring 80/20 cost/quality leverage | `gemini-4-neon` (`thought_level: "high"`) | `gemini-4-hydrogen` (`thought_level: "medium"`) | `gemini-4-hydrogen` (`thought_level: "medium"`) | `gemini-4-neon` (`thought_level: "high"`) |
| **`antigravity-type1`** | Irreversible Type 1 bets: major migrations, security/financial commitments, org or career pivots | `gemini-4-neon` (`thought_level: "high"`) | `gemini-4-hydrogen` (`thought_level: "high"`) | `gemini-4-neon` (`thought_level: "high"`) | `gemini-4-neon` (`thought_level: "xhigh"`) |
| **`antigravity-fast`** | Reversible Type 2 decisions, quick option scoping, or tight token/latency budgets | `gemini-4-neon` (`thought_level: "medium"`) | `gemini-4-hydrogen` (`thought_level: "low"`) | `gemini-4-hydrogen` (`thought_level: "low"`) | `gemini-4-neon` (`thought_level: "medium"`) |
| **`antigravity-cross-model`** | High-stakes anti-groupthink review where Stage 2 critics must come from a different model family than Stage 1 | `gemini-4-neon` (`thought_level: "high"`) | `gemini-4-hydrogen` (`thought_level: "medium"`) | Tactical: `claude-sonnet-5-5` (`high`), Pre-Mortem: `claude-opus-5-5` (`high`) | `gemini-4-neon` (`thought_level: "high"`) |

### Cross-Harness Routing (Explicit User Request Only)

When the user explicitly requests routing seats to another harness (for example `opencode`, `claudeAgent`, or `codex`), check `orchestrator_capabilities` first:
- Route requested seats to that `providerInstanceId` and model **only** when `canRunChildTask: true` and the model is available.
- If a requested provider or model is unavailable (e.g., disabled, unauthenticated, or CLI missing), report the constraint clearly and ask or stop. Never silently fall back or switch providers when a user asked for a specific one.

---

## 2. Harness Dispatch Mechanics (Ordered by Capability)

Pick the highest-capability dispatch mechanism available in your current runtime:

### Tier 1: T3 Code Orchestration (`delegate_task` MCP — Primary)

Use `delegate_task` whenever available so every seat gets exact model IDs, `thought_level` options, or cross-harness routing:
1. **Capability check (once per thread):** Call `orchestrator_capabilities` once before the first `delegate_task` call to verify `canRunChildTask: true` and confirm exact model IDs and option names (`target.options`). Re-check only on an error or explicit provider change.
2. **Parallel stage dispatch:** Issue all `delegate_task` calls for the active stage in a **single turn** (`4` calls in Stage 1, `2` calls in Stage 2, `1` call in Stage 3):
   - `mode: "async"`
   - `isolation: "shared"` (advisory read-only work needs no separate worktree)
   - `role`: `"research"` for Stage 1, `"review"` for Stage 2, `"general"` for Stage 3
   - `title`: `"Stage 1 — Strategic CEO"`, `"Stage 2 — Pre-Mortem Analyst"`, etc.
   - `target`: `{ "providerInstanceId": "<provider>", "model": "<model-id>", "options": { "thought_level": "<level>" } }`
3. **Reactive wait:** After dispatching a stage's parallel `delegate_task` calls, end your turn and wait for completion notifications. Follow each running delegate's `next` field—never poll `task_status`, sleep, or set timers.
4. **Retries:** To retry a failed or malformed seat, launch a fresh `delegate_task` with the same seat charter and explicit format correction rather than continuing a broken thread.

### Tier 2: Standalone Antigravity (`invoke_subagent` — When `t3-code` MCP Is Absent)

When `delegate_task` is unavailable in Antigravity:
1. Dispatch all agents in the current stage simultaneously via parallel `invoke_subagent` calls with `TypeName: "research"` (when workspace files are read-only context) or `TypeName: "self"`, and distinct `Role` labels (`"Strategic CEO"`, `"Tactical Veteran"`, etc.).
2. Map model tiers to `invoke_subagent` `Model` values:
   - Flagship seats -> `Model: "pro"`
   - Specialist seats -> `Model: "flash"` (or `"flash_lite"` when using `antigravity-fast`)
3. End the turn after launching a stage and wait for reactive wakeup.
4. Only use `run_workflow` if the user explicitly asks for a workflow; never invoke `swarm` unprompted.

### Tier 3: Claude Code (`Agent`)

When running in Claude Code without T3 orchestration:
1. Issue parallel foreground `Agent` calls (`run_in_background: false`) per stage so contexts stay strictly isolated.
2. Map model tiers:
   - Flagship seats -> `model: "opus"` (or `"sonnet"` in fast mode)
   - Specialist seats -> `model: "sonnet"` (or `"haiku"` in fast mode)

### Tier 4: Codex (`spawn_agent`)

When running in Codex:
1. Issue parallel `spawn_agent` calls per stage and wait for all seats in the stage before advancing to the next gate.
2. Pass the same isolated prompt structure and word budgets.

### Tier 5: Degraded Single-Context Fallback (Last Resort Only)

If **no** subagent or delegation tool exists in the active harness:
- **Stop and warn the user** before proceeding: single-context simulation violates Stage 1 isolation and weakens adversarial veto independence.
- Run a sequential single-context pass only after explicit user confirmation, clearly labeling the output as `[DEGRADED: SINGLE-CONTEXT SIMULATION]`.
