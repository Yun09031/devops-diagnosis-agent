from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class LayerStatus(str, Enum):
    PASS = "pass"
    FAIL = "fail"
    UNKNOWN = "unknown"


@dataclass
class LayerResult:
    layer_id: int
    name: str
    status: LayerStatus
    summary: str
    evidence: list[str] = field(default_factory=list)


@dataclass
class RuleMatch:
    rule_id: str
    title: str
    probable_root_cause: str
    confidence: float
    remediation_steps: list[str]
    risks: list[str] = field(default_factory=list)


@dataclass
class DiagnosisResult:
    scenario: str
    layers: list[LayerResult]
    facts: dict[str, Any]
    matches: list[RuleMatch]

    @property
    def failing_layers(self) -> list[LayerResult]:
        return [item for item in self.layers if item.status == LayerStatus.FAIL]

