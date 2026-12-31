# Operations

## Sensor integration sequence
1. Configure Suricata EVE JSON and Zeek JSON logs on an authorised lab network.
2. Deploy a dedicated collector with read-only access to log files.
3. Validate parser compatibility against installed sensor versions.
4. Publish through authenticated local IPC or mTLS.
5. Verify backpressure, disk limits, deduplication and restart recovery.
6. Only then enable outbound cloud forwarding.

This starter ingests sample event objects. It does not configure sensors, capture traffic, scan networks or discover assets.

## Production checklist
- [ ] OIDC and mTLS with certificate rotation
- [ ] Server-side tenant/site mapping
- [ ] Durable tenant-aware database and queue
- [ ] Secrets manager; no secrets in repository/images
- [ ] Signed, expiring policy bundles
- [ ] Offline buffer limits and reconnect tests
- [ ] Tamper-evident audit trail
- [ ] Rate limits and schema versioning
- [ ] Backups and restore drills
- [ ] Threat model and independent security review
- [ ] Enforcement adapter separately approved and tested
