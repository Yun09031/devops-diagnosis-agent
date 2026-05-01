from __future__ import annotations

from devops_diag_agent.models import DiagnosisResult


def build_markdown_report(result: DiagnosisResult) -> str:
    lines: list[str] = []
    lines.append(f"# DevOps Diagnostic Report - {result.scenario}")
    lines.append("")
    lines.append("## Layer Verdict")
    for item in result.layers:
        lines.append(f"- L{item.layer_id} `{item.name}`: **{item.status.value.upper()}** - {item.summary}")
        for ev in item.evidence:
            lines.append(f"  - evidence: `{ev}`")

    lines.append("")
    lines.append("## Probable Root Causes")
    if not result.matches:
        lines.append("- No explicit rule matched. Review raw evidence and extend rules.")
    else:
        for match in result.matches:
            lines.append(
                f"- `{match.rule_id}` ({match.confidence:.2f}): {match.title} -> {match.probable_root_cause}"
            )

    lines.append("")
    lines.append("## Minimal Remediation Steps")
    steps: list[str] = []
    for match in result.matches:
        for step in match.remediation_steps:
            if step not in steps:
                steps.append(step)
    if not steps:
        lines.append("- No automatic remediation generated.")
    else:
        for idx, step in enumerate(steps, start=1):
            lines.append(f"{idx}. {step}")

    lines.append("")
    lines.append("## Risk Notes")
    risks: list[str] = []
    for match in result.matches:
        for risk in match.risks:
            if risk not in risks:
                risks.append(risk)
    if not risks:
        lines.append("- No high-risk change identified.")
    else:
        for risk in risks:
            lines.append(f"- {risk}")

    return "\n".join(lines) + "\n"

