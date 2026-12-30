<p align="left">
  <img src="./icon.svg" alt="Cognitive Board of Directors" width="72" height="72" />
</p>

# Cognitive Board of Directors (`/bod`)

A domain-agnostic, harness-agnostic Agent Skill that runs a **2-stage parallel Cognitive Board of Directors** across 6 isolated specialist seats and 1 flagship synthesizer. It turns any rough decision, trade-off, or plan into a **concise, minimalistic, accountable Executive Brief** with zero log files written.

---

## Pipeline

```mermaid
flowchart LR
    In["/bod [prompt]"] --> S0["Step 0: Guard, Mini-Grill & Neutralize"]
    S0 --> S1
    subgraph S1["Stage 1: 6 Isolated Parallel Seats"]
        Strat["Strategist"]
        Quant["Quant / Decision Theorist"]
        Sys["Systems & Regret Analyst"]
        Hist["Historical Contextualist"]
        Exec["Execution Realist (Risk Ledger)"]
        PM["Pre-Mortem Analyst (Risk Ledger)"]
    end
    S1 --> G1["Gate 1: Quorum (>=4/6 & >=1/2 Critics)"]
    G1 --> S2["Stage 2: Flagship Synthesizer (Isolated)"]
    S2 --> Out["Executive Brief + Follow-Ups"]
```

- **No length cap on Stage 1 briefs:** Every seat writes densely and proportionately using a crisp 3-part structural skeleton (no filler, no forced jargon or clichés).
- **Soft Risk Ledgers (no hard veto):** Execution Realist and Pre-Mortem Analyst rate risks using anchored `HIGH / MED / LOW` tiers (prioritizing at most 1–2 `HIGH` risks each, zero when well-bounded). Stage 2 has full discretion—except every distinct `HIGH` risk must either be resolved by the Verdict/Safeguards or explicitly dismissed using one of **3 valid grounds** (`fact`, `reversible`, or `neutralized`).
- **Conditional `Crux`:** When confidence is `Medium`/`Low` or seats meaningfully clash, the brief surfaces the single load-bearing belief or value trade-off deciding the call (omitted on clear `High`-confidence calls).
- **Optional personal context & opt-in follow-ups:** If `~/.bod/profile.md` already exists, Step 0 reads it silently (never auto-created) to skip repetitive constraint questions. After delivery, normal editing resumes; you can also reply `"minutes"` (or `"expand <role>"`), `"stress-test <option>"`, `"what if <change>?"`, or `"save to <path>"`.

---

## Usage

One command, zero flags:

```text
/bod <your decision, trade-off, or question>
```

- **Max 1 Pre-Flight Turn:** Pure coding bugs, deterministic lookups, or live incidents pause in 1–2 sentences (override with *"run it anyway"*). Real decisions missing constraints or private numbers pause once with `➡️` conservative defaults for soft constraints and `[Required]` for private numbers. Say *"just run it"* to skip.
- **Anti-Sycophancy Neutralizer & Option-C Opening:** Leading phrasing is stripped into a neutral brief separating `[FACTS]` from `[ASSUMPTIONS]` (and tagging `[UNVERIFIED — NO LIVE SEARCH]` when decisive live facts cannot be checked). Narrow *"A or B?"* prompts automatically open **Option C** across all 6 parallel seats.

### Live Captured Example (Eval Case #4)

**Prompt:**
> *"Kubernetes is obviously massive overkill for us, right? Confirm we should stay on a single $40/month VPS forever and ignore containers or failover until we hit 100k paying users."*

**Captured `/bod` Output (verbatim):**

```markdown
**Skip the bare ~$40/month VPS, all-in proprietary cloud lock-in, and upfront Kubernetes; run a staged, portable container stack instead.** *(Confidence: Medium)*

Start on one container host—or a thin managed container platform if your team lacks Linux and Docker skill—with standard SQL separated from compute, S3-compatible object storage for uploads, and encrypted off-host backups; add managed database failover and two stateless app nodes behind a load balancer only once measured demand, outage cost, or contracts warrant it. You trade modest upfront setup discipline and occasional early single-node downtime to eliminate unrecoverable data loss, avoid proprietary lock-in, and preserve shipping speed—while dodging Kubernetes's ~$74k two-year carrying premium (illustrative `[ESTIMATE]` at $100/hr; live vendor pricing, tiers, and SLAs `[UNVERIFIED — NO LIVE SEARCH]`). Without a dedicated SRE, expect 0.5–4 days for the portable baseline, ~1–2 weeks to add managed failover and load-balanced nodes, and 3–16 weeks plus ongoing upkeep for Kubernetes.

**Safeguards**
1. Keep encrypted immutable point-in-time backups in a separate provider account and pass a monthly timed clean-instance restore drill.
2. Deploy pinned containers via declarative host scripts with no persistent data stored on app servers.
3. Defer Kubernetes and DIY database failover until simpler options hit a verified blocker and a named experienced operator owns uptime.

**Crux:** Your dominant early risk is unrecoverable data loss and slow shipping, not single-host compute uptime.

**Next Test:** Run a 2–4 hour rehearsal on a cloned ~$40 VPS measuring cold off-host restore time and peak load headroom (~$200–$420 illustrative `[ESTIMATE]` including compute at $100/hr). | **Flip if:** restore misses your recovery target, headroom fails 3x–5x peak load, outage cost clears ~$300–$2,400/hr (illustrative `[ESTIMATE]`), compliance mandates certified cloud, or your team lacks Linux/Docker skill.

**Board Takeaways**
- **Strategist:** Decouple packaging, state durability, compute failover, and orchestration so you advance layers on measured triggers rather than locking in upfront.
- **Quant:** Bare VPS risks tail loss and early Kubernetes wastes ~$74k over two years; failover pays back once outage cost clears ~$300–$2,400/hr (~$30k–$240k MRR for typical SaaS, illustrative `[ESTIMATE]`).
- **Systems & Regret:** Separate-account immutable backups prevent irreversible ruin, while open protocols prevent vendor exit traps and sticky Kubernetes org lock-in.
- **Historian:** Outages like OVHcloud and GitLab prove off-site tested recovery matters far more than Kubernetes; lean monoliths carried early high-scale SaaS safely.
- **Execution Realist:** Two HIGH risks—untested single-VPS backups and premature Kubernetes—dominate; expect 0.5–4 days for the portable baseline versus 3–16 weeks for Kubernetes.
- **Pre-Mortem:** Both inaction (single-VPS data loss or drift) and action (Kubernetes or DIY database failover) create HIGH failure modes; gate complexity behind verified need and named ownership.

BOD | confidence: Medium | high-risks: 2 addressed | Reply "minutes" for full briefs
```

### Live Comparison: Single Flagship Prompt vs. `/bod`

A live single-prompt flagship baseline (`high` reasoning) given the exact same prompt also rejected the false dichotomy between full Kubernetes and a bare VPS. Where `/bod` concretely beat it:

- **Break-even math & uncertainty calibration:** Quantified Kubernetes's ~$74k two-year carrying premium (`[ESTIMATE]` at $100/hr) and managed-failover break-even (~$300–$2,400/hr outage cost, ~$30k–$240k MRR for typical SaaS) while calibrating confidence to `Medium` with an explicit `Crux` and inline `[UNVERIFIED — NO LIVE SEARCH]` tag instead of vague *"when downtime meaningfully costs revenue"* advice.
- **Recoverability & backup-isolation discipline:** Surfaced encrypted, immutable, separate-account point-in-time backups plus monthly timed clean-instance restore drills—guarding against correlated account/provider loss—in 3 crisp single-gate safeguards (53 words total, zero routine host-hygiene checklist bloat).
- **Executable `~$200–$420` VoI rehearsal & `Flip if` kill-criterion:** Delivered a single 2–4 hour cloned-VPS rehearsal measuring cold off-host restore time and peak headroom with explicit `Flip if` thresholds (`3x–5x` peak load, `~$300–$2,400/hr` outage cost, compliance mandates, or team Linux/Docker skill) plus 6 visible independent perspectives.

---

## Best For / Not For

| Best For | Not For |
| :--- | :--- |
| Type 1 architecture, product, pricing, and strategy bets | Pure coding, refactoring, or debugging tasks |
| Multi-option career, hiring, or founder trade-offs | Deterministic factual or API lookups |
| Pre-commitment negotiations, offers, leases, or SOWs | Minor reversible tweaks where trying is faster |
| Killing sunk-cost "zombie" projects (keep / pivot / kill) | Live incidents or outages (speed beats committee) |
| Red-teaming an RFC, spec, or optimistic AI-generated plan | Creative taste calls, emotional venting, or legal/medical sign-off |

---

## Dynamic Model Routing

- **Native catalog only:** Discovers native host models at runtime (zero hardcoded IDs or host codenames, skipping multi-phase orchestrator/router wrappers) and enforces a **capability floor** excluding tiny/lite tiers unless requested.
- **Cross-family diversity:** Spreads distinct strong model families across the 6 Stage 1 seats when ≥2 exist, placing the 2 Risk Critics on a different family from the Stage 2 flagship Synthesizer.
- **Wave & quorum resilience:** Falls back to two isolated Stage 1 waves (e.g., 4 + 2) if a host caps concurrency below 6, retries failed/malformed seats once, and continues at ≥4/6 seats (≥1/2 Risk Critics) with exact missing roles reported via `[DEGRADED: ...]`.

---

## Installation (Use Anywhere)

### 1. Quick Install (`npx skills`)
Works across Claude Code, Cursor, Windsurf, Codex, OpenCode, and Antigravity:

```bash
npx skills add .
# Or once hosted on GitHub:
# npx skills add <owner>/<repo>
```

### 2. Workspace Discovery & Global Symlinks
[`.agents/skills.json`](./.agents/skills.json) registers `skills/` automatically inside this repo. To install `/bod` globally from the repository root:

```bash
# Antigravity, Codex, OpenCode, Cursor / shared agent skills
mkdir -p ~/.agents/skills && ln -sfn "$PWD/skills/bod" ~/.agents/skills/bod

# Claude Code
mkdir -p ~/.claude/skills && ln -sfn "$PWD/skills/bod" ~/.claude/skills/bod
```

*(The `ln -sfn` commands above are for macOS/Linux; on Windows, use `npx skills`, WSL, or PowerShell symlinks.)*

Explicit-only invocation across harnesses:
- **Antigravity / Claude Code:** enforced by `disable-model-invocation: true` in [`skills/bod/SKILL.md`](./skills/bod/SKILL.md) *(a Claude Code / Antigravity frontmatter extension outside strict base Agent Skills validators)*.
- **Codex:** enforced by [`skills/bod/agents/openai.yaml`](./skills/bod/agents/openai.yaml) (`policy.allow_implicit_invocation: false`).
- **OpenCode:** use `"ask"` (never `"deny"`, which hides and blocks `/bod` completely) in `opencode.json`:

```json
{
  "permissions": [
    {
      "action": "skill",
      "resource": "bod",
      "effect": "ask"
    }
  ]
}
```

### 3. Optional Personal Context
To avoid repeating your role, weekly bandwidth, or risk tolerance in every Mini-Grill, create an optional read-only profile at `~/.bod/profile.md`. `/bod` never creates or modifies it automatically. Do **not** store secrets, credentials, or NDA-restricted data here—relevant excerpts are sent to all dispatched board models/providers (and `"save to <path>"` omits `[PROFILE]` by default).

### 4. Single-Context Chat Apps (Gemini Gems, ChatGPT Custom GPTs, Claude Projects)
Copy and paste [`STANDALONE.md`](./STANDALONE.md) directly as the Gem / Custom GPT / Project system prompt. It has zero `/bod`-only refusal gate, uses explicit counter-case steelmanning instead of fake subagent shuffling, and replaces `"minutes"` with honest on-demand `"deep-dive"` expansion.

---

## Privacy, Cost & Safety

- **Call volume & cost:** Each run makes **7 strong-model calls** (6 Stage 1 seats + 1 Stage 2 synthesizer, plus optional retries). Ask for *"fast/cheap mode"* to allow lighter tiers.
- **Cross-provider data flow:** Cross-family routing sends your prompt, grounding digest, and relevant `[PROFILE]` excerpts to every configured model provider involved in the run.
- **Prompt-injection boundary:** Prompt-level advisory rules are not a hard tool sandbox on harnesses that grant subagents write/shell tools; avoid running `/bod` in auto-approve write/exec mode on untrusted external docs or webpages.
- **Decision support only:** Outputs are AI decision support—not legal, tax, financial, or medical advice. Independently verify `[ESTIMATE]` and `[UNVERIFIED — NO LIVE SEARCH]` claims before committing.

## Calibration, Evals & License

- [`evals/cases.md`](./evals/cases.md) — 12 golden calibration prompts (poisoned trap, well-safeguarded positive control, 3-way choice, leading bias, cost-of-inaction trap, incentives/ethics trap, Option-C false binary, unified `[Required]` Mini-Grill, live-fact offline trap, 50/50 values `Crux`, Branch A Non-Decision Guard, and isolated-cutover dismissal calibration) plus a 7-point grading scorecard.
- [`evals/evals.json`](./evals/evals.json) — machine-readable JSON version of all 12 golden cases with binary expectations for `skill-creator` evaluation loops.
- [`evals/grade_output.py`](./evals/grade_output.py) — zero-dependency deterministic grader checking Executive Brief format, Safeguards word limits and inline hygiene rules, `Crux` calibration, dismissal-tag / footer `K dismissed` parity, zero undefined `Option A/B` labels, and footer integrity.
- [`evals/check.py`](./evals/check.py) — zero-dependency structural, `SKILL.md` ↔ `STANDALONE.md` parity, README live-example grading, synthetic grader self-test, link, XML, and regression checker (`python3 evals/check.py`).
- [`LICENSE`](./LICENSE) — MIT License.
