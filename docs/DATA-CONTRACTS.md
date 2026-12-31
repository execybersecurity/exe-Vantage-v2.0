# Canonical event contract

Events preserve stable event ID, tenant and sensor scope, source, event type, observation time, network tuple, severity and SHA-256 digest of canonicalised raw input. Production extensions: schema version, ingest timestamp, gateway/site IDs, source offset, parser version, raw evidence pointer, clock quality, signature state and retention class.

Do not use an IP address alone as a durable asset identity. Correlate time-bounded observations using authorised evidence such as MAC, DHCP, DNS and identity sources. Store confidence and provenance; do not infer a device identity from weak evidence.
