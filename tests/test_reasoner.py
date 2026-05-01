from devops_diag_agent.engine.reasoner import load_rules, match_rules


def test_match_mysql_port_not_mapped_rule() -> None:
    rules = load_rules("src/devops_diag_agent/rules/mysql_docker_rules.yaml")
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
    matches = match_rules(rules, facts)
    assert matches
    assert matches[0].rule_id == "MYSQL_DOCKER_PORT_NOT_MAPPED"

