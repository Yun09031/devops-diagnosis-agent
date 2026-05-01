# DevOps Diagnostic Report - mysql-over-docker

## Layer Verdict
- L1 `IP connectivity`: **PASS** - Client can reach server IP.
  - evidence: `ip_reachable=True`
- L2 `TCP port reachability`: **FAIL** - TCP port is not reachable.
  - evidence: `tcp_reachable=False`
- L3 `Service and container runtime`: **FAIL** - Service process, listener, or container mapping is broken.
  - evidence: `docker_mysql_running=True`
  - evidence: `mysql_port_listening=True`
  - evidence: `docker_port_mapped=False`
- L4 `Kernel and firewall policy`: **FAIL** - Firewall/NAT/kernel forwarding likely blocks traffic.
  - evidence: `firewall_port_open=True`
  - evidence: `nat_rule_present=False`
  - evidence: `ip_forward_enabled=True`
- L5 `Application auth and config`: **PASS** - Application-level auth and grants look valid.
  - evidence: `mysql_auth_error=False`
  - evidence: `mysql_grant_ok=True`

## Probable Root Causes
- `MYSQL_DOCKER_PORT_NOT_MAPPED` (0.95): Docker container is running but 3306 is not mapped -> MySQL container did not publish port 3306 to host.

## Minimal Remediation Steps
1. Recreate container with port mapping: docker run -p 3306:3306 ...
2. Verify mapping via docker ps and test with Test-NetConnection.

## Risk Notes
- Exposing 3306 publicly can increase attack surface. Restrict source IP.
