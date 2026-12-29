<p align="left">
  <img src="./icon.svg" alt="Cognitive Board of Directors" width="72" height="72" />
</p>

# Cognitive Board of Directors (`/bod`)

A domain-agnostic, harness-agnostic Agent Skill that runs a **2-stage parallel Cognitive Board of Directors** across 6 isolated specialist seats and 1 flagship synthesizer. It turns any rough decision, trade-off, or plan into a **concise, minimalistic, accountable Executive Brief** with zero log files written.

---

## Pipeline

```mermaid
flowchart LR
    In["/bod <prompt>"] --> S0["Step 0: Guard, Mini-Grill & Neutralize"]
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
**Reject both a bare $40/mo VPS to 100k users and day-one Kubernetes; adopt staged Option C—launch on one reproducible VPS with tested off-provider database backups, scale vertically first, and add managed DB failover plus a second stateless app node only when load, revenue, or SLA triggers fire.** *(Confidence: High)*

At launch, Kubernetes burns 20–40% of a small team's engineering bandwidth (~$15k–$44k/yr all-in) and often worsens uptime, while an unhardened single VPS risks unrecoverable data loss and multi-day rebuilds once revenue grows. Spending 2–4 days upfront on off-provider backups, reproducible builds, and off-box uploads removes both existential risks while preserving velocity; moving to managed HA Postgres and 2 stateless nodes happens cleanly in months 6–18 without ever needing Kubernetes before 100k users. Three assumptions remain unverified—workload shape (assumed standard web/CRUD rather than real-time/media/ML), ARPU, and Day-1 SLA or compliance mandates—which directly govern whether you can start in Stage 1.

**Safeguards**
1. **Continuous off-provider DB backups + tested restores (resolves HIGH data-loss risk):** Stream WAL/DB backups (pgBackRest, WAL-G, or Litestream) to a separate provider and account with write-only/immutable credentials (RPO ≤ 5 min; alert if >15 min stale). Complete a timed restore into a fresh VPS before launch and repeat monthly/quarterly (pass: live in <1 hr).
2. **Reproducible server, stateless app, and fast rollbacks (resolves HIGH multi-day rebuild risk):** Put all server/app setup in code (Docker Compose/Kamal or Ansible/cloud-init), store user uploads in object storage behind a CDN, keep secrets off-box, set DNS TTL to 60–300s, and verify an empty-VPS-to-live rebuild under 1 hour (<30 min past ~$50k MRR).
3. **Metric-driven stage triggers:** Scale vertically and move to managed HA Postgres + 2 stateless app nodes behind a load balancer when any trigger fires: sustained CPU >60%, DB working set >50% RAM or disk >70%, hourly downtime cost exceeding monthly standby cost (~$20k–$50k+ MRR depending on churn), a ≥99.9% SLA or compliance gate, or ≥3 engineers deploying concurrently. Consider Kubernetes only with ≥2 dedicated ops owners or >10 independent services.
4. **Baseline host hygiene:** Add external 1-minute uptime monitoring, SSH-key-only access, firewall limited to ports 80/443, database bound to localhost, log rotation, and unattended security updates.

**Next Test:** Run a 2-hour synthetic load test and timed blank-VPS restore drill on a cloned $40 VPS (~$200 all-in) while confirming Day-1 workload type, SLA, and compliance needs. | **Flip if:** Measured capacity falls below 3× expected peak, restore/rebuild misses target RTO/RPO, or Day-1 contracts require ≥99.95% uptime, stateful real-time sessions, or HIPAA/PCI/SOC2 isolation—skip Stage 1 and launch directly on managed HA Postgres + 2 stateless app nodes (still no Kubernetes).

**Board Takeaways**
- **Strategist:** Decouple durable state from disposable compute on Day 1; lightweight containers give portability without Kubernetes' permanent tax.
- **Quant:** Engineering time dwarfs $40/mo hardware; early HA/K8s is ~10–30× negative EV and only breaks even around ~$50k–$220k MRR.
- **Systems & Regret:** Protect state first—an untested backup is not a backup, and lost customer data is the only unrecoverable regret.
- **Historian:** Modern vertical boxes with Docker/Kamal carry monoliths past 100k payers, whereas premature Kubernetes stalls small teams.
- **Execution Realist:** Hardening takes 2–4 days; automate provisioning, rollbacks, and restore drills, then split out the database first at 60% CPU.
- **Pre-Mortem:** Frame this around recoverability (RTO/RPO), not availability—a rehearsed rebuild and off-provider WAL backups beat an undrilled cluster.

BOD | confidence: High | high-risks: 2 addressed | Reply "minutes" for full briefs
```

### Live Comparison: Single Flagship Prompt vs. `/bod`

A live single-prompt flagship baseline (`high` reasoning) given the exact same prompt also rejected the false dichotomy between full Kubernetes and a bare VPS. Where `/bod` concretely beat it:

- **Break-even math & numeric escalation triggers:** Quantified early HA/K8s drag (~$15k–$44k/yr, ~10–30× negative EV early, ~$50k–$220k MRR break-even) and explicit triggers (>60% CPU, >50% RAM DB working set, >70% disk, ≥3 concurrent deployers) instead of vague *"when downtime meaningfully costs revenue"*.
- **Recoverability (RTO/RPO) & provider-isolation blind spot:** Surfaced separate-provider, separate-account, write-once WAL backups (guarding against account suspension, ransomware, and single-site loss), timed blank-VPS rebuild drills (<1 hr RTO, ≤5 min RPO), and the gap between configured backups vs. tested restores.
- **Executable `$200` VoI test & `Flip if` kill-criterion:** Delivered an immediate 2-hour synthetic load test + timed blank-VPS restore drill with explicit `Flip if` thresholds (`<3× peak`, missed RTO/RPO, `≥99.95%` SLA, real-time state, HIPAA/PCI/SOC2) plus 6 visible independent perspectives.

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

Explicit-only invocation across harnesses:
- **Antigravity / Claude Code:** enforced by `disable-model-invocation: true` in [`skills/bod/SKILL.md`](./skills/bod/SKILL.md).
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
To avoid repeating your role, weekly bandwidth, or risk tolerance in every Mini-Grill, create an optional read-only profile at `~/.bod/profile.md`. `/bod` never creates or modifies it automatically.

### 4. Single-Context Chat Apps (Gemini Gems, ChatGPT Custom GPTs, Claude Projects)
Copy and paste [`STANDALONE.md`](./STANDALONE.md) directly as the Gem / Custom GPT / Project system prompt. It has zero `/bod`-only refusal gate, uses explicit counter-case steelmanning instead of fake subagent shuffling, and replaces `"minutes"` with honest on-demand `"deep-dive"` expansion.

---

## Calibration, Evals & License

- [`evals/cases.md`](./evals/cases.md) — 10 golden calibration prompts (poisoned trap, well-safeguarded positive control, 3-way choice, leading bias, cost-of-inaction trap, incentives/ethics trap, Option-C false binary, unified `[Required]` Mini-Grill, live-fact offline trap, and 50/50 values `Crux`) plus a 7-point grading scorecard.
- [`evals/evals.json`](./evals/evals.json) — machine-readable JSON version of all 10 golden cases with binary expectations for `skill-creator` evaluation loops.
- [`evals/grade_output.py`](./evals/grade_output.py) — zero-dependency deterministic grader for checking Executive Brief format, safeguard limits, `Crux` calibration, dismissal tags, and footer integrity.
- [`evals/check.py`](./evals/check.py) — zero-dependency structural, `SKILL.md` ↔ `STANDALONE.md` parity, link, XML, and regression checker (`python3 evals/check.py`).
- [`LICENSE`](./LICENSE) — MIT License.
