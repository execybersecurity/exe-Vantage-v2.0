from vantage.parsers import parse_zeek_conn

def test_zeek_parser():
    e = parse_zeek_conn({"ts":1735689600,"uid":"Cabc","id.orig_h":"192.0.2.1",
                         "id.orig_p":50000,"id.resp_h":"198.51.100.2",
                         "id.resp_p":443,"proto":"tcp","service":"ssl"}, "tenant-a", "z1")
    assert e.source == "zeek" and e.dst_port == 443
