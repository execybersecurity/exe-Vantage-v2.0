# Security model

- Production identity: gateway mTLS certificate plus OIDC user identity.
- Tenant/site assignment is resolved server-side from registered identity. Never trust tenant IDs or roles in telemetry payloads.
- Enforce tenant ownership on every API, worker, cache, queue and object reference; add cross-tenant negative tests.
- Separate sensor-read, event-publish, policy-fetch, audit-append, AI-read and remediation identities.
- AI has no shell, firewall or endpoint credentials.
- Validate event size, schema, timestamps and sensor identity. Preserve raw evidence and hashes; deduplicate within tenant scope.
- High/critical actions require an authenticated requester, distinct approver, short-lived approval bound to immutable action hash/target/scope/policy version, step-up authentication, audit and rollback plan.
- Default deny on invalid signature, expired policy, tenant mismatch, malformed action or unavailable approval.
- Detection and evidence collection remain available even when response is disabled.

## Starter limitations
`X-Demo-Tenant` is a development-only selector, not authentication. The in-memory store is not durable or multi-worker safe. There is no mTLS, OIDC, production database isolation, AI connector, enforcement adapter or rollback executor. Do not expose this API to the public internet.
