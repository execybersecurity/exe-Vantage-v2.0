# Architecture and trust boundaries

## Planes
1. Local data plane: sensors, normalisation, local queue, local policy cache and audit spool.
2. Cloud control plane: tenant administration, signed policy authoring/distribution, incident workspace and optional AI orchestration.
3. Response control plane: proposal, policy evaluation, independent approval, execution adapter (not included), verification and rollback.

## Trust boundaries
- Sensor to gateway: authenticated sensor identity and restricted file/socket permissions.
- Gateway to cloud: outbound mTLS, per-gateway certificate, bounded queues and signed policy bundles.
- Tenant to tenant: tenant scope enforced in API, persistence, cache, queue and object-store keys.
- AI service: read-only evidence access; no enforcement credentials.
- Approval to execution: separate approver, short-lived approval bound to action hash, target, scope and policy version.

## Offline invariant
During cloud loss, continue local collection, normalisation, bounded durable buffering and only explicitly approved local policies with valid signatures and unexpired validity. Do not invent new AI decisions or accept commands from stale sessions. Reconcile on reconnect without losing source timestamps or audit history.

The current API is a developer demonstrator. Production needs a durable database, queue, gateway agent, certificate lifecycle, signed policy service, tamper-evident audit storage and separately reviewed enforcement adapter.
