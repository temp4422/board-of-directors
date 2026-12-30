#!/usr/bin/env python3
"""Zero-dependency structural, parity, and regression checks for /bod."""

from __future__ import annotations

import ast
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from evals.grade_output import grade_brief  # noqa: E402

SKILL = ROOT / "skills" / "bod" / "SKILL.md"
ADR_TEMPLATE = ROOT / "skills" / "bod" / "references" / "adr-template.md"
OPENAI_YAML = ROOT / "skills" / "bod" / "agents" / "openai.yaml"
STANDALONE = ROOT / "STANDALONE.md"
EVALS = ROOT / "evals" / "cases.md"
EVALS_JSON = ROOT / "evals" / "evals.json"
GRADE_OUTPUT = ROOT / "evals" / "grade_output.py"
README = ROOT / "README.md"
ICON = ROOT / "icon.svg"
LICENSE = ROOT / "LICENSE"

ROLE_NAMES = [
    "Strategist",
    "Quant / Decision Theorist",
    "Systems & Regret Analyst",
    "Historical Contextualist",
    "Execution Realist",
    "Pre-Mortem Analyst",
]

REQUIRED_BRIEF_MARKERS = [
    "**Safeguards**",
    "**Crux:**",
    "**Next Test:**",
    "**Board Takeaways**",
    "high-risks: <none | N addressed | N addressed, K dismissed | K dismissed>",
    "[PROFILE]",
    "*Option C check:*",
    "Core Analysis",
]

SEVERITY_MARKERS = ["`HIGH`", "`MED`", "`LOW`"]

BANNED_PATTERNS = [
    (r"150[–-]200|75[–-]120|250[–-]350", "arbitrary word-range cap"),
    (r"STATUS:\s*VETO|BLOCKED \(VETO\)", "retired hard-veto syntax"),
    (r"Ethical Philosopher|Tactical Veteran|Pragmatic Realist", "retired role name"),
    (r"\b(?:gemini-\d|claude-(?:opus|sonnet|haiku)-\d|gpt-\d|o[134]-)", "hardcoded versioned model ID"),
    (r"BOD \|.*models:", "model info leaked in footer"),
    (r"high-risks:\s*0/0", "ambiguous 0/0 risk counter"),
]


def fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def main() -> int:
    errors: list[str] = []

    required_files = (SKILL, ADR_TEMPLATE, OPENAI_YAML, STANDALONE, EVALS, EVALS_JSON, GRADE_OUTPUT, README, ICON, LICENSE)
    for path in required_files:
        if not path.is_file():
            fail(errors, f"Missing required file: {path.relative_to(ROOT)}")

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1

    skill_text = SKILL.read_text(encoding="utf-8")
    openai_text = OPENAI_YAML.read_text(encoding="utf-8")
    standalone_text = STANDALONE.read_text(encoding="utf-8")
    evals_text = EVALS.read_text(encoding="utf-8")
    readme_text = README.read_text(encoding="utf-8")

    # 1. Frontmatter & Codex policy
    if (
        "name: bod" not in skill_text
        or "disable-model-invocation: true" not in skill_text
        or "license: MIT" not in skill_text
    ):
        fail(errors, "SKILL.md missing required frontmatter (name: bod, license: MIT, disable-model-invocation: true)")
    if "references/adr-template.md" not in skill_text:
        fail(errors, "SKILL.md missing reference to references/adr-template.md")
    if "allow_implicit_invocation: false" not in openai_text:
        fail(errors, "agents/openai.yaml missing policy.allow_implicit_invocation: false")

    # 1b. skills/ cleanliness (only bod allowed) & stray duplicate check
    skills_entries = sorted(p.name for p in (ROOT / "skills").iterdir() if p.name != ".DS_Store")
    if skills_entries != ["bod"]:
        fail(errors, f"skills/ must contain only 'bod', found: {skills_entries}")
    if (ROOT / "directors_summary.md").exists():
        fail(errors, "Stray duplicate file directors_summary.md must be removed")
    agents_skills_dir = ROOT / ".agents" / "skills"
    if agents_skills_dir.exists():
        vendored = sorted(p.name for p in agents_skills_dir.iterdir() if p.name != ".DS_Store")
        if vendored:
            fail(errors, f".agents/skills/ must not contain vendored third-party skills: {vendored}")
    if (ROOT / "skills-lock.json").exists():
        fail(errors, "skills-lock.json must be removed from the public repository")
    adr_text = ADR_TEMPLATE.read_text(encoding="utf-8")
    if "[PROFILE]" in adr_text:
        fail(errors, "adr-template.md must not auto-export [PROFILE] by default")

    # 1c. evals/evals.json schema & evals/grade_output.py syntax check
    try:
        evals_data = json.loads(EVALS_JSON.read_text(encoding="utf-8"))
        entries = evals_data.get("evals")
        if evals_data.get("skill_name") != "bod" or not isinstance(entries, list) or len(entries) != 12:
            fail(errors, "evals/evals.json must have skill_name='bod' and exactly 12 eval entries")
        else:
            for item in entries:
                if (
                    not isinstance(item, dict)
                    or not item.get("id")
                    or not item.get("prompt")
                    or not item.get("expected_output")
                    or not isinstance(item.get("expectations"), list)
                    or len(item["expectations"]) == 0
                ):
                    fail(errors, f"evals/evals.json invalid entry: {item!r}")
    except (json.JSONDecodeError, OSError) as exc:
        fail(errors, f"evals/evals.json invalid JSON: {exc}")

    try:
        ast.parse(GRADE_OUTPUT.read_text(encoding="utf-8"), filename=str(GRADE_OUTPUT))
    except SyntaxError as exc:
        fail(errors, f"evals/grade_output.py syntax error: {exc}")

    # 2. SVG XML validity
    try:
        ET.parse(ICON)
    except ET.ParseError as exc:
        fail(errors, f"icon.svg invalid XML: {exc}")

    # 3. README relative links
    md_links = re.findall(r"\[[^\]]+\]\((\./[^)#]+)\)", readme_text)
    img_links = re.findall(r'src="(\./[^"]+)"', readme_text)
    for rel in md_links + img_links:
        if not (ROOT / rel).exists():
            fail(errors, f"Broken README link: {rel}")

    # 4. SKILL.md <-> STANDALONE.md parity
    for role in ROLE_NAMES:
        if role not in skill_text:
            fail(errors, f"SKILL.md missing role: {role}")
        if role not in standalone_text:
            fail(errors, f"STANDALONE.md missing role: {role}")

    for marker in REQUIRED_BRIEF_MARKERS:
        if marker not in skill_text:
            fail(errors, f"SKILL.md missing brief marker: {marker}")
        if marker not in standalone_text:
            fail(errors, f"STANDALONE.md missing brief marker: {marker}")

    for sev in SEVERITY_MARKERS:
        if sev not in skill_text:
            fail(errors, f"SKILL.md missing severity anchor: {sev}")
        if sev not in standalone_text:
            fail(errors, f"STANDALONE.md missing severity anchor: {sev}")

    # 5. STANDALONE.md single-context safety checks
    for pat, label in [
        (r"Explicit-only \(/bod\)|Run only when explicitly invoked", "/bod-only refusal trap"),
        (r'Reply "minutes"|`"minutes"`', 'false "minutes" stored-trace promise'),
    ]:
        if re.search(pat, standalone_text):
            fail(errors, f"STANDALONE.md contains {label}")

    # 6. OpenCode config check in README
    if re.search(r'"bod"\s*:\s*"deny"', readme_text) or '"effect": "deny"' in readme_text:
        fail(errors, 'README.md still uses blocking "deny" instead of "ask" for OpenCode')

    # 7. Global regression scan
    targets = [SKILL, ADR_TEMPLATE, OPENAI_YAML, STANDALONE, EVALS, README, ICON]
    for path in targets:
        text = path.read_text(encoding="utf-8")
        for pat, label in BANNED_PATTERNS:
            match = re.search(pat, text)
            if match:
                fail(errors, f"{path.relative_to(ROOT)} contains {label}: {match.group(0)!r}")

    # 8. README Live Captured Example grading check (case_id=4)
    readme_example_match = re.search(
        r"### Live Captured Example.*?```markdown\n(.*?)\n```",
        readme_text,
        re.DOTALL,
    )
    if not readme_example_match:
        fail(errors, "README.md missing fenced markdown block under '### Live Captured Example'")
    else:
        readme_report = grade_brief(readme_example_match.group(1), case_id=4)
        if readme_report["summary"]["failed"] > 0:
            failed_items = [
                f"{item['text']} ({item['evidence']})"
                for item in readme_report["expectations"]
                if not item["passed"]
            ]
            fail(errors, f"README.md Live Captured Example failed grade_brief(case_id=4): {'; '.join(failed_items)}")

    # 9. Synthetic unit self-tests for evals/grade_output.py
    def make_brief(
        safeguards: str = "1. Add encrypted off-host backups and run a timed blank-host restore drill.",
        footer: str = 'BOD | confidence: High | high-risks: 1 addressed | Reply "minutes" for full briefs',
        rationale: str = "Short rationale covering core trade-offs and realistic timelines cleanly.",
        option_c_line: str = "",
    ) -> str:
        extra = f"\n{option_c_line}\n" if option_c_line else "\n"
        return (
            "**Ship staged containers with verified off-host backups.** *(Confidence: High)*\n\n"
            f"{rationale}\n\n"
            "**Safeguards**\n"
            f"{safeguards}\n"
            f"{extra}"
            "**Next Test:** Run a 2-hour restore drill on a cloned host. | **Flip if:** Restore exceeds 1 hour.\n\n"
            "**Board Takeaways**\n"
            "- **Strategist:** Decouple state from compute.\n"
            "- **Quant:** Off-host backups beat tail loss.\n"
            "- **Systems & Regret:** Protect customer data first.\n"
            "- **Historian:** Redundant monoliths scale far.\n"
            "- **Execution Realist:** Hardening takes 2-5 days.\n"
            "- **Pre-Mortem:** Rehearse restores before launch.\n\n"
            f"{footer}\n"
        )

    self_tests = [
        (
            "valid 1 addressed, 1 dismissed",
            make_brief(
                safeguards=(
                    "1. Add encrypted off-host backups and verify restore.\n"
                    "Dismissed HIGH risk (Pre-Mortem): [reversible] Feature flag reverts in under one minute."
                ),
                footer='BOD | confidence: High | high-risks: 1 addressed, 1 dismissed | Reply "minutes" for full briefs',
            ),
            True,
        ),
        (
            "mismatched footer K=0 with 1 dismissal line",
            make_brief(
                safeguards=(
                    "1. Add encrypted off-host backups and verify restore.\n"
                    "Dismissed HIGH risk (Pre-Mortem): [reversible] Feature flag reverts in under one minute."
                ),
                footer='BOD | confidence: High | high-risks: 1 addressed | Reply "minutes" for full briefs',
            ),
            False,
        ),
        (
            "hand-waved dismissal missing valid tag",
            make_brief(
                safeguards=(
                    "1. Add encrypted off-host backups and verify restore.\n"
                    "Dismissed HIGH risk (Pre-Mortem): Manageable with careful monitoring."
                ),
                footer='BOD | confidence: High | high-risks: 1 addressed, 1 dismissed | Reply "minutes" for full briefs',
            ),
            False,
        ),
        (
            "inline hygiene checklist and >38w clause-packed safeguard",
            make_brief(
                safeguards=(
                    "1. Containerize the stateless app immediately while automating encrypted off-host backups, "
                    "add MFA, external monitoring, and an off-box runbook, configure billing alerts, enable "
                    "log rotation, verify SSH-key-only access on ports 80/443, and run unattended security updates weekly."
                ),
            ),
            False,
        ),
        (
            "undefined bare Option B leak",
            make_brief(
                rationale="This avoids the risks of Option B without needing a full rewrite right now.",
            ),
            False,
        ),
        (
            "valid STANDALONE single-context footer",
            make_brief(
                footer='BOD | confidence: High | high-risks: 1 addressed | Reply "deep-dive" for full breakdown | [SINGLE-CONTEXT]',
            ),
            True,
        ),
    ]
    for name, sample, expect_pass in self_tests:
        rep = grade_brief(sample, case_id=4)
        did_pass = rep["summary"]["failed"] == 0
        if did_pass != expect_pass:
            fail(
                errors,
                f"grade_output self-test '{name}' expected pass={expect_pass}, got pass={did_pass} "
                f"(summary={rep['summary']})",
            )

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1

    print(
        f"Checked {len(required_files)} files, {len(md_links) + len(img_links)} README links, "
        f"{len(ROLE_NAMES)} role parity checks, README live example, and {len(self_tests)} grader self-tests."
    )
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
