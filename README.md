# DevOps Fault Diagnosis Agent

A layered diagnostic agent for local development/test environments, focused on quickly locating connectivity issues across MySQL, Redis, Docker, Nginx and surrounding network middleware.

## Why this project

Manual troubleshooting often requires repetitive checks across:
- Service process status
- Port listeners and container mappings
- Host firewall and NAT rules
- Kernel forwarding and VM/network mode
- Application authentication/permission configuration

This project turns those checks into a structured, explainable pipeline and outputs minimal remediation steps.

## Current scope

Implemented and validated first scenario:
- MySQL over Docker diagnostics
- Input evidence from command outputs such as `docker ps`, `ss`, `firewall-cmd`, `tcpdump`, `Test-NetConnection`
- Rule-based root cause inference and markdown report generation

## Architecture (Layered)

1. IP connectivity
2. TCP port reachability
3. Service process + Docker runtime and port mapping
4. Host firewall/iptables/nftables + kernel forwarding/NAT
5. Application-level auth, account grants, config compatibility

Pipeline:
`collect -> normalize -> layered verdict -> rule matching -> minimal remediation -> markdown report`

## Project structure

- `src/devops_diag_agent/cli.py`: CLI entrypoint
- `src/devops_diag_agent/collectors/system_collectors.py`: evidence loader and signal normalization
- `src/devops_diag_agent/engine/layer_engine.py`: five-layer diagnostic evaluation
- `src/devops_diag_agent/engine/reasoner.py`: YAML rule matcher
- `src/devops_diag_agent/engine/remediation.py`: report renderer
- `src/devops_diag_agent/rules/mysql_docker_rules.yaml`: scenario rules
- `examples/mysql_docker_case/input`: sample command outputs
- `examples/mysql_docker_case/output_report.md`: sample expected report

## Quick start

### 1) Install

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -U pip
python -m pip install -e .
```

### 2) Run sample diagnosis

```bash
python -m devops_diag_agent.cli analyze --input examples/mysql_docker_case/input --output examples/mysql_docker_case/output_report.generated.md
```

or:

```bash
devops-diag analyze --input examples/mysql_docker_case/input
```

### 3) Run tests

```bash
python -m pytest
```

## Example output includes

- Layer verdict (`PASS/FAIL`) with evidence
- Probable root causes with confidence
- Minimal remediation steps
- Risk notes for production safety

## Token and usage planning (reference)

- Typical diagnosis: ~5000-10000 tokens per case
- Expected frequency: ~5 cases/day
- Main usage: fault analysis, command explanation, fix script generation, report summary

## Roadmap

- Add Redis/Nginx/Kafka rule packs
- Add active collector mode (optional command execution with safety guardrails)
- Add confidence calibration and multi-rule conflict resolution
- Add JSON output for platform integration

## Publish to GitHub (manual)

```bash
git init
git add .
git commit -m "Initial commit: scaffold DevOps diagnostic agent"
```

Then create a new repository on GitHub and run:

```bash
git remote add origin <your-repo-url>
git branch -M main
git push -u origin main
```

## License

MIT
