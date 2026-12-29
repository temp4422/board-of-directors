<p align="left">
  <img src="./icon.svg" alt="Cognitive Board of Directors" width="72" height="72" />
</p>

# Cognitive Board of Directors (`/bod`)

A single, self-contained, harness-agnostic Agent Skill implementing a strict **3-stage Cognitive Board of Directors** pipeline across isolated subagents. It turns any rough question, plan, or decision into a **KISS one-paragraph verdict** backed by anonymized adversarial veto review and a saved audit log.

---

## Pipeline

```mermaid
flowchart LR
    In["/bod <prompt>"] --> S0["Step 0: Mini-Grill + Fact Grounding"]
    S0 --> S1
    subgraph S1["Stage 1: 4 Isolated Parallel Lenses"]
        CEO["Strategic CEO"]
        Math["Analytical Mathematician"]
        Realist["Pragmatic Realist"]
        History["Historical Contextualist"]
    end
    S1 --> Shuffle["Gate 1 (>=3/4) + Shuffle & Anonymize (Brief A–D)"]
    Shuffle --> S2
    subgraph S2["Stage 2: 2 Parallel Veto Critics"]
        Tactical["Tactical Veteran"]
        PreMortem["Pre-Mortem Analyst"]
    end
    S2 --> G2["Gate 2 (>=1/2): STATUS: VETO | CLEAR"]
    G2 --> S3["Stage 3: Flagship Synthesizer (Isolated)"]
    S3 --> Out["1 KISS Paragraph + Status Line + ~/.bod/runs/ Log"]
```

---

## Usage

There is one command and zero flags or subcommands:

```text
/bod <your thought, idea, or question>
```

- **Automatic Mini-Grill:** If your intent or real-world constraints (time, budget, scope) are unclear, `/bod` replies once with a 1-sentence sharper restatement and 2–4 brief `➡️`-defaulted questions, then launches the Board immediately on your reply.
- **Automatic Skip:** If your prompt is already specific—or you naturally say *"just run it"*—it skips straight to Stage 1.
- **Output:** Chat shows only **one plain-English paragraph** opening with `GO:`, `CONDITIONAL GO:`, or `BLOCKED (VETO):` (preserving every active veto safeguard and a realistic timeframe when relevant), plus **one compact status line** with models used, veto count, any `[DEGRADED: ...]` warning, and the full audit log path (`~/.bod/runs/<YYYY-MM-DD-HHMM>-<short-slug>.md` when writable).

---

## Dynamic Model Routing

- **Zero hardcoded version IDs:** At runtime, `/bod` discovers native host models (via `orchestrator_capabilities` when available, or the active subagent tool schema), randomly deals distinct models across Stage 1, routes Stage 2 critics to a different model family when ≥2 exist, and runs Stage 3 on the newest primary flagship.
- **Soft Antigravity efficiency lean:** When running on the `antigravity` host, `/bod` leans Stage 1 and Stage 3 toward quota-efficient primary lines (`neon`/`helium`) and Stage 2 toward another Antigravity family (e.g. Claude) when available—adapting freely as models or limits change.
- **Resilient fallback:** Failed or rate-limited seats retry once on another native model with quorum continuation (`≥3/4` Stage 1, `≥1/2` Stage 2). Single-model hosts run all 7 seats as fresh zero-history isolated subagents; chat-only apps disclose `[DEGRADED: SINGLE-CONTEXT]`.

---

## Installation

### 1. Workspace Discovery (Configured)
[.agents/skills.json](./.agents/skills.json) registers `skills/` automatically inside this repository. `skills/bod/SKILL.md` sets `disable-model-invocation: true`, so it only fires when you explicitly invoke `/bod`.

### 2. Optional Global Symlink (All Projects)
Run from the repository root to make `/bod` available across Antigravity, Codex, and OpenCode via `~/.agents/skills/`:

```bash
mkdir -p ~/.agents/skills && ln -sfn "$PWD/skills/bod" ~/.agents/skills/bod
```

Optional symlink for Claude Code:

```bash
mkdir -p ~/.claude/skills && ln -sfn "$PWD/skills/bod" ~/.claude/skills/bod
```

*(Note: Codex and OpenCode ignore `disable-model-invocation: true` in `SKILL.md` frontmatter; to enforce explicit-only invocation there, set `policy.allow_implicit_invocation: false` in `agents/openai.yaml` for Codex or `"permission": { "skill": { "bod": "deny" } }` in `opencode.json` for OpenCode.)*

### 3. Gemini App / Gems
Copy and paste [skills/bod/SKILL.md](./skills/bod/SKILL.md) directly into a Gemini Gem's instructions or a new chat. Because the `/bod`-only gate lives strictly in YAML frontmatter, Gemini runs normal messages cleanly in explicitly labeled `[DEGRADED: SINGLE-CONTEXT]` mode with no tools or filesystem required.
