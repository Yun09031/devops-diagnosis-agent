from devops_diag_agent.engine.layer_engine import evaluate_layers
from devops_diag_agent.models import LayerStatus


def test_layer_verdicts_for_port_not_mapped_case() -> None:
    facts = {
        "ip_reachable": True,
        "tcp_reachable": False,
        "docker_mysql_running": True,
        "mysql_port_listening": True,
        "docker_port_mapped": False,
        "firewall_port_open": True,
        "nat_rule_present": False,
        "ip_forward_enabled": True,
        "mysql_auth_error": False,
        "mysql_grant_ok": True,
    }
    layers = evaluate_layers(facts)
    assert layers[0].status == LayerStatus.PASS
    assert layers[1].status == LayerStatus.FAIL
    assert layers[2].status == LayerStatus.FAIL
    assert layers[4].status == LayerStatus.PASS

