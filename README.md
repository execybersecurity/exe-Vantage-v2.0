# .exe VANTAGE
### See the signal. Govern the response. Keep control.

**Hybrid Network Defence & Guarded Response** by .exe Cybersecurity Solutions.

> An alert is not a defence. A decision without control is another vulnerability.

VANTAGE extends the EXE CyberGuard direction with a local-first network security plane, optional cloud management, evidence-centred analysis and policy-governed response proposals.

## Release status
**Engineering preview — not production-ready.** This repository is a safe starter foundation. It does not perform inline packet blocking, change host firewalls, run shell commands, scan networks or autonomously remediate endpoints. Response actions are proposal-only. No live EXE CyberGuard integration or deployment is claimed.

## Architecture
- **Local plane:** Suricata/Zeek telemetry collection, parsing, durable queue (production requirement), local policy cache and audit continuity.
- **Cloud plane:** tenant administration, signed policy distribution, incident workspace, reporting and optional AI analysis.
- **Response plane:** typed proposal → policy evaluation → independent approval → separately reviewed executor → verification → rollback.

Local detection, buffering and policy evaluation must continue during cloud outages. Cloud connectivity is an enhancement, not a prerequisite for local visibility.

## Repository layout
```text
.github/workflows/ci.yml
branding/BRAND.md
branding/vantage-mark.svg
docs/ARCHITECTURE.md
docs/SECURITY-MODEL.md
docs/DATA-CONTRACTS.md
docs/OPERATIONS.md
docs/ROADMAP-24-WEEKS.md
examples/
src/vantage/
tests/
Dockerfile
docker-compose.yml
pyproject.toml
SECURITY.md
```

## Quick start
Requires Python 3.11+.
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
uvicorn vantage.api:app --reload
```
Open http://127.0.0.1:8000/docs

The `X-Demo-Tenant` header is a development-only tenant selector, **not authentication**. Do not expose this API publicly. Production requires OIDC, gateway mTLS, server-side tenant mapping, RBAC, durable tenant-aware storage and managed secrets.

## Tests
```bash
pytest
```
Tests cover parser normalisation, tenant-scoped event visibility, deduplication and approval guardrails. They are not a penetration test, security certification or deployment evidence.

## Sample ingestion
```bash
curl -X POST http://127.0.0.1:8000/v1/events/suricata -H "Content-Type: application/json" -H "X-Demo-Tenant: lab-tenant" --data-binary @examples/suricata-eve.sample.json
curl -X POST http://127.0.0.1:8000/v1/events/zeek/conn -H "Content-Type: application/json" -H "X-Demo-Tenant: lab-tenant" --data-binary @examples/zeek-conn.sample.json
```
Only ingest telemetry from networks and systems for which the operator has explicit authority. These endpoints accept event records; they do not initiate discovery or scanning.

## Principles
1. Evidence before inference.
2. Tenant identity comes from authenticated gateway registration, never untrusted payload fields.
3. AI is read-only and cannot execute remediation.
4. Fail closed on identity, signature, scope or approval uncertainty.
5. High-impact actions require a separate human approver.
6. Reversible response requires preconditions, verification and rollback.
7. Local operation must survive cloud outages.

## Brand
**.exe VANTAGE** — *See the signal. Govern the response. Keep control.*
Campaign line: *The network moves faster than the dashboard.*
See `branding/BRAND.md`.

© .exe Cybersecurity Solutions (Pty) Ltd. All rights reserved.
https://www.execybersecurity.co.za
info@execybersecurity.co.za
"# exe-Vantage-v2.0" 
