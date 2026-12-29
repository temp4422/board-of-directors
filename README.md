<p align="left">
  <img src="./icon.svg" alt="Cognitive Board of Directors" width="72" height="72" />
</p>

# Cognitive Board of Directors (Agent Skills)

A portable Markdown skill suite implementing the **Cognitive Board of Directors** strict 3-stage decision pipeline across isolated sub-agents. Designed **Antigravity-first** (T3 Code `delegate_task` + `invoke_subagent`) with cross-model and cross-harness routing (`Agent`, `spawn_agent`, OpenCode, Claude, Codex).

---

## Architecture: 3-Stage Fan-Out / Veto / Gather

Running all six personas in one prompt causes cross-persona anchoring, sycophancy, and diluted vetoes. This pipeline enforces strict context isolation across three stages and fail-fast gates:

```mermaid
flowchart LR
    Goal["User Goal / Decision"] --> S1
    subgraph S1["Stage 1: Isolated Parallel Analysis"]
        CEO["Strategic CEO"]
        Math["Analytical Mathematician"]
        Ethics["Ethical Philosopher"]
        History["Historical Contextualist"]
    end
    CEO --> G1["Fail-Fast Gate 1 (4/4 Non-Empty)"]
    Math --> G1
    Ethics --> G1
    History --> G1
    G1 -->|"Raw Goal + CEO + Math only"| S2
    subgraph S2["Stage 2: Parallel Adversarial Veto"]
        Tactical["Tactical Veteran"]
        PreMortem["Pre-Mortem Analyst"]
    end
    Tactical --> G2["Fail-Fast Gate 2 (STATUS: VETO or CLEAR)"]
    PreMortem --> G2
    G2 -->|"All 6 Briefs + Active Vetoes"| S3["Stage 3: Board Synthesizer (Flagship)"]
    S3 --> Out["Master Directive + Routing Summary"]
```

---

## Included Skills

| Skill | Invocation | Calls | When to Use |
| :--- | :--- | :--- | :--- |
| **[board-of-directors](./skills/board-of-directors/SKILL.md)** | Model or user | 7 (4 + 2 + 1) | Full high-stakes strategic, architectural, or product decisions requiring all six lenses and Master Directive synthesis. |
| **[board-veto](./skills/board-veto/SKILL.md)** | Model or user | 2 (parallel) | Fast adversarial pre-mortem & execution stress-test (**Tactical Veteran** + **Pre-Mortem Analyst**) on an already-drafted plan or spec. |
| **[board-audit](./skills/board-audit/SKILL.md)** | User-only (`/board-audit`) | 7 (live test) | Verify context isolation, veto fidelity, prompt-drift hygiene, and live model availability with a poisoned-assumption query. |

Shared single-source-of-truth references live under `skills/board-of-directors/references/`:
- [directors.md](./skills/board-of-directors/references/directors.md) — Role charters, mental models, and 150–250 word guardrails.
- [harness-routing.md](./skills/board-of-directors/references/harness-routing.md) — Goal-based model routing profiles and dispatch mechanics.
- [master-directive.md](./skills/board-of-directors/references/master-directive.md) — Stage 3 output contract, routing summary footer, and fail-fast gates.

---

## Goal-Based Routing Profiles

| Profile | Best For | Stage 1 (CEO & Math) | Stage 1 (Ethics & History) | Stage 2 (Veto Critics) | Stage 3 (Synthesizer) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`antigravity-default`** | Standard decisions (80/20 cost/quality) | `gemini-4-neon` (`high`) | `gemini-4-hydrogen` (`medium`) | `gemini-4-hydrogen` (`medium`) | `gemini-4-neon` (`high`) |
| **`antigravity-type1`** | Irreversible Type 1 bets & migrations | `gemini-4-neon` (`high`) | `gemini-4-hydrogen` (`high`) | `gemini-4-neon` (`high`) | `gemini-4-neon` (`xhigh`) |
| **`antigravity-fast`** | Reversible Type 2 & quick scoping | `gemini-4-neon` (`medium`) | `gemini-4-hydrogen` (`low`) | `gemini-4-hydrogen` (`low`) | `gemini-4-neon` (`medium`) |
| **`antigravity-cross-model`** | Anti-groupthink cross-family critique | `gemini-4-neon` (`high`) | `gemini-4-hydrogen` (`medium`) | Tactical: `claude-sonnet-5-5`, Pre-Mortem: `claude-opus-5-5` | `gemini-4-neon` (`high`) |

See [harness-routing.md](./skills/board-of-directors/references/harness-routing.md) for cross-harness routing (`opencode`, `claudeAgent`, `codex`, standalone `invoke_subagent`).

---

## Installation & Discovery

### 1. Workspace Discovery & Mandatory Project Rule (Already Configured)
- [.agents/skills.json](./.agents/skills.json) registers `skills/` automatically whenever an Antigravity session opens inside `/Users/user/dev/board-of-directors`.
- [AGENTS.md](./AGENTS.md) (imported by [CLAUDE.md](./CLAUDE.md) for Claude Code) enforces that **every question or information request in this project must go through the full 3-stage `board-of-directors` pipeline**, while exempting dispatched Board subagents to prevent recursion.

### 2. Global Installation (All Projects)
Symlink the three skills into `~/.agents/skills/` (shared by Antigravity via `~/.gemini/config/skills`, Codex, and OpenCode):

```bash
mkdir -p ~/.agents/skills
ln -sfn /Users/user/dev/board-of-directors/skills/board-of-directors ~/.agents/skills/board-of-directors
ln -sfn /Users/user/dev/board-of-directors/skills/board-veto ~/.agents/skills/board-veto
ln -sfn /Users/user/dev/board-of-directors/skills/board-audit ~/.agents/skills/board-audit
```

Optional symlinks for Claude Code (`~/.claude/skills/`):

```bash
mkdir -p ~/.claude/skills
ln -sfn ~/.agents/skills/board-of-directors ~/.claude/skills/board-of-directors
ln -sfn ~/.agents/skills/board-veto ~/.claude/skills/board-veto
ln -sfn ~/.agents/skills/board-audit ~/.claude/skills/board-audit
```

---

## Example Prompts

- **Default Board Review:**
  > Consult the board on whether we should split our monolith into two services before Q3, or keep a modular monolith for the next 12 months.
- **High-Stakes Type 1 / Cross-Model Board:**
  > Run `board-of-directors` using `antigravity-cross-model` on this database migration RFC: `@docs/rfc-db-split.md`.
- **Fast 2-Agent Veto Check:**
  > Run `board-veto` on our launch checklist in `@LAUNCH.md` and tell me if anything triggers a `STATUS: VETO`.
- **Verify Isolation & Model Routing:**
  > `/board-audit`
