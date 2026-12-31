import hashlib, json
from datetime import datetime, timezone
from .schemas import NormalizedEvent

def _digest(raw: dict) -> str:
    return hashlib.sha256(json.dumps(raw, sort_keys=True, separators=(",", ":"), default=str).encode()).hexdigest()

def parse_suricata(raw: dict, tenant_id: str, sensor_id: str) -> NormalizedEvent:
    alert = raw.get("alert") or {}
    uid = raw.get("flow_id") or raw.get("tx_id") or _digest(raw)[:24]
    event_type = str(raw.get("event_type", "unknown"))[:64]
    return NormalizedEvent(
        event_id=f"suricata-{uid}-{event_type}", tenant_id=tenant_id, sensor_id=sensor_id,
        source="suricata", event_type=event_type,
        observed_at=raw.get("timestamp") or datetime.now(timezone.utc),
        src_ip=raw.get("src_ip"), src_port=raw.get("src_port"),
        dst_ip=raw.get("dest_ip"), dst_port=raw.get("dest_port"),
        protocol=raw.get("proto"), severity=alert.get("severity"),
        summary=str(alert.get("signature") or event_type)[:1000], raw_sha256=_digest(raw))

def parse_zeek_conn(raw: dict, tenant_id: str, sensor_id: str) -> NormalizedEvent:
    ts = raw.get("ts")
    if ts is None: observed = datetime.now(timezone.utc)
    elif isinstance(ts, (int, float)): observed = datetime.fromtimestamp(ts, tz=timezone.utc)
    else: observed = datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
    uid = str(raw.get("uid") or _digest(raw)[:24])
    return NormalizedEvent(
        event_id=f"zeek-{uid}-conn", tenant_id=tenant_id, sensor_id=sensor_id,
        source="zeek", event_type="conn", observed_at=observed,
        src_ip=raw.get("id.orig_h"), src_port=raw.get("id.orig_p"),
        dst_ip=raw.get("id.resp_h"), dst_port=raw.get("id.resp_p"),
        protocol=raw.get("proto"), summary=f"Zeek connection: {raw.get('service') or raw.get('proto') or 'unknown'}",
        raw_sha256=_digest(raw))
