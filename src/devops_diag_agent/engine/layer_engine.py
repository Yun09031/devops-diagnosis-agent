from __future__ import annotations

from devops_diag_agent.models import LayerResult, LayerStatus


def evaluate_layers(facts: dict[str, bool]) -> list[LayerResult]:
    layers: list[LayerResult] = []

    l1_ok = facts.get("ip_reachable", False)
    layers.append(
        LayerResult(
            layer_id=1,
            name="IP connectivity",
            status=LayerStatus.PASS if l1_ok else LayerStatus.FAIL,
            summary="Client can reach server IP." if l1_ok else "IP path appears unreachable.",
            evidence=[f"ip_reachable={l1_ok}"],
        )
    )

    l2_ok = facts.get("tcp_reachable", False)
    layers.append(
        LayerResult(
            layer_id=2,
            name="TCP port reachability",
            status=LayerStatus.PASS if l2_ok else LayerStatus.FAIL,
            summary="Target TCP port is reachable." if l2_ok else "TCP port is not reachable.",
            evidence=[f"tcp_reachable={l2_ok}"],
        )
    )

    l3_ok = all(
        [
            facts.get("docker_mysql_running", False),
            facts.get("mysql_port_listening", False),
            facts.get("docker_port_mapped", False),
        ]
    )
    layers.append(
        LayerResult(
            layer_id=3,
            name="Service and container runtime",
            status=LayerStatus.PASS if l3_ok else LayerStatus.FAIL,
            summary="Service process and Docker mapping look healthy."
            if l3_ok
            else "Service process, listener, or container mapping is broken.",
            evidence=[
                f"docker_mysql_running={facts.get('docker_mysql_running', False)}",
                f"mysql_port_listening={facts.get('mysql_port_listening', False)}",
                f"docker_port_mapped={facts.get('docker_port_mapped', False)}",
            ],
        )
    )

    l4_ok = all(
        [
            facts.get("firewall_port_open", False),
            facts.get("nat_rule_present", False),
            facts.get("ip_forward_enabled", False),
        ]
    )
    layers.append(
        LayerResult(
            layer_id=4,
            name="Kernel and firewall policy",
            status=LayerStatus.PASS if l4_ok else LayerStatus.FAIL,
            summary="Firewall/NAT/kernel forwarding are consistent."
            if l4_ok
            else "Firewall/NAT/kernel forwarding likely blocks traffic.",
            evidence=[
                f"firewall_port_open={facts.get('firewall_port_open', False)}",
                f"nat_rule_present={facts.get('nat_rule_present', False)}",
                f"ip_forward_enabled={facts.get('ip_forward_enabled', False)}",
            ],
        )
    )

    l5_ok = (not facts.get("mysql_auth_error", False)) and facts.get("mysql_grant_ok", False)
    layers.append(
        LayerResult(
            layer_id=5,
            name="Application auth and config",
            status=LayerStatus.PASS if l5_ok else LayerStatus.FAIL,
            summary="Application-level auth and grants look valid."
            if l5_ok
            else "Account grants/auth plugin/config likely cause failure.",
            evidence=[
                f"mysql_auth_error={facts.get('mysql_auth_error', False)}",
                f"mysql_grant_ok={facts.get('mysql_grant_ok', False)}",
            ],
        )
    )

    return layers

