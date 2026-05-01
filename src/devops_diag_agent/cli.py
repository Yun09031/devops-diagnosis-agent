from __future__ import annotations

import argparse
from pathlib import Path

from devops_diag_agent.collectors.system_collectors import load_command_outputs, normalize_signals
from devops_diag_agent.engine.layer_engine import evaluate_layers
from devops_diag_agent.engine.reasoner import load_rules, match_rules
from devops_diag_agent.engine.remediation import build_markdown_report
from devops_diag_agent.models import DiagnosisResult


def run_analysis(input_dir: str, output_path: str | None = None) -> DiagnosisResult:
    raw = load_command_outputs(input_dir)
    facts = normalize_signals(raw)
    layers = evaluate_layers(facts)

    rules_path = Path(__file__).resolve().parent / "rules" / "mysql_docker_rules.yaml"
    rules = load_rules(str(rules_path))
    matches = match_rules(rules, facts)

    result = DiagnosisResult(
        scenario="mysql-over-docker",
        layers=layers,
        facts=facts,
        matches=matches,
    )

    report = build_markdown_report(result)
    if output_path:
        Path(output_path).write_text(report, encoding="utf-8")
    else:
        print(report)
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="DevOps layered diagnostic agent.")
    sub = parser.add_subparsers(dest="command", required=True)

    analyze = sub.add_parser("analyze", help="Analyze command outputs from an input directory.")
    analyze.add_argument("--input", required=True, help="Path to command outputs directory.")
    analyze.add_argument("--output", required=False, help="Path to markdown output report.")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "analyze":
        run_analysis(input_dir=args.input, output_path=args.output)


if __name__ == "__main__":
    main()

