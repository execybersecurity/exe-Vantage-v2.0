# 24-week engineering roadmap

Timeline begins only after the CyberGuard source audit and repository baseline are accepted.

| Weeks | Phase | Deliverables | Exit evidence |
|---|---|---|---|
| 1–2 | Discovery/reuse audit | CyberGuard code map, threat model, dependency inventory | Architecture decision record |
| 3–4 | Core platform | API contracts, identity model, tenant-aware persistence design, CI | Schema review and isolation tests |
| 5–6 | Local gateway | Linux service, health, config, local queue | Offline restart and queue tests |
| 7–8 | Suricata | EVE collector and parser | Lab fixtures and replay tests |
| 9–10 | Zeek | conn/dns/notice parsers | Parser coverage and correlation tests |
| 11–12 | Asset inventory | Passive observations, confidence and expiry | Authorised lab inventory report |
| 13–14 | Event pipeline | Durable queue, cloud sync, dedupe and backpressure | Outage/reconnect and tenant tests |
| 15–16 | Detection/cases | Correlation and incident lifecycle | Reproducible detections with evidence |
| 17–18 | AI advisory | Read-only evidence retrieval and structured analysis | Prompt-injection and groundedness tests |
| 19–20 | Guarded response | Typed proposals, policy and four-eyes approval | Scope, role, expiry and action-hash tests |
| 21–22 | Verify/rollback | Simulated executor, health checks and rollback plan | Fault injection and recovery evidence |
| 23–24 | Pilot readiness | Observability, packaging, docs and independent review | Go/no-go report and pilot plan |

Release gates: week 4 trust model; week 10 sensor provenance; week 14 offline resilience; week 18 read-only AI; week 22 approval/rollback simulation; week 24 independent security review. Failed isolation, authorisation or rollback tests block progression.
