from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from devops_diag_agent.models import RuleMatch


def load_rules(path: str) -> list[dict[str, Any]]:
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    return data.get("rules", [])


def _conditions_match(conditions: dict[str, Any], facts: dict[str, Any]) -> bool:
    for key, expected in conditions.items():
        if facts.get(key) != expected:
            return False
    return True


def match_rules(rules: list[dict[str, Any]], facts: dict[str, Any]) -> list[RuleMatch]:
    matches: list[RuleMatch] = []
    for rule in rules:
        conditions = rule.get("conditions", {})
        if not _conditions_match(conditions, facts):
            continue

        matches.append(
            RuleMatch(
                rule_id=rule.get("id", "unknown"),
                title=rule.get("title", "untitled rule"),
                probable_root_cause=rule.get("root_cause", "undetermined"),
                confidence=float(rule.get("confidence", 0.6)),
                remediation_steps=rule.get("remediation", []),
                risks=rule.get("risks", []),
            )
        )

    return sorted(matches, key=lambda item: item.confidence, reverse=True)

