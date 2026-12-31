def test_ingestion_deduplicates_and_is_tenant_scoped(client):
    event = {"timestamp":"2026-12-27T10:00:00Z","event_type":"alert","flow_id":123,
             "src_ip":"192.0.2.1","dest_ip":"198.51.100.2","proto":"TCP",
             "alert":{"signature":"Lab alert","severity":2}}
    h = {"X-Demo-Tenant":"tenant-a"}
    a = client.post("/v1/events/suricata", json=event, headers=h)
    b = client.post("/v1/events/suricata", json=event, headers=h)
    assert a.status_code == 200 and a.json()["duplicate"] is False
    assert b.json()["duplicate"] is True
    other = client.get("/v1/events", headers={"X-Demo-Tenant":"tenant-b"})
    assert other.json()["items"] == []

def test_missing_tenant_rejected(client):
    assert client.get("/v1/events").status_code == 401
