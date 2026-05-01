from __future__ import annotations

from pathlib import Path


def _read_text(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="ignore")


def load_command_outputs(input_dir: str) -> dict[str, str]:
    base = Path(input_dir)
    return {
        "ping": _read_text(base / "ping.txt"),
        "test_net_connection": _read_text(base / "test_net_connection.txt"),
        "docker_ps": _read_text(base / "docker_ps.txt"),
        "ss": _read_text(base / "ss.txt"),
        "firewall_cmd": _read_text(base / "firewall_cmd.txt"),
        "iptables_nat": _read_text(base / "iptables_nat.txt"),
        "sysctl": _read_text(base / "sysctl.txt"),
        "mysql_log": _read_text(base / "mysql_log.txt"),
        "mysql_grants": _read_text(base / "mysql_grants.txt"),
    }


def normalize_signals(raw: dict[str, str]) -> dict[str, bool]:
    ping = raw.get("ping", "").lower()
    tnc = raw.get("test_net_connection", "").lower()
    docker_ps = raw.get("docker_ps", "").lower()
    ss = raw.get("ss", "").lower()
    firewall_cmd = raw.get("firewall_cmd", "").lower()
    iptables_nat = raw.get("iptables_nat", "").lower()
    sysctl = raw.get("sysctl", "").lower()
    mysql_log = raw.get("mysql_log", "").lower()
    mysql_grants = raw.get("mysql_grants", "").lower()

    return {
        "ip_reachable": "ttl=" in ping or "reply from" in ping,
        "tcp_reachable": ("tcp test succeeded" in tnc) or ("tcp connect" in tnc and "succeeded" in tnc),
        "docker_mysql_running": ("mysql" in docker_ps) and ("up" in docker_ps),
        "mysql_port_listening": ":3306" in ss and "listen" in ss,
        "docker_port_mapped": (":3306->3306" in docker_ps) or ("0.0.0.0:3306->3306" in docker_ps),
        "firewall_port_open": ("3306/tcp" in firewall_cmd) or ("not running" in firewall_cmd),
        "nat_rule_present": ("dport 3306" in iptables_nat) or ("to:172." in iptables_nat),
        "ip_forward_enabled": "net.ipv4.ip_forward = 1" in sysctl,
        "mysql_auth_error": ("access denied" in mysql_log)
        or ("authentication plugin" in mysql_log)
        or ("host" in mysql_log and "is not allowed" in mysql_log),
        "mysql_grant_ok": ("grant all" in mysql_grants)
        or ("user, host" in mysql_grants and "%" in mysql_grants),
    }

