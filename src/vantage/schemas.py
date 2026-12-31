from datetime import datetime, timezone
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

class NormalizedEvent(BaseModel):
    model_config = ConfigDict(extra="forbid")
    event_id: str = Field(min_length=8, max_length=128)
    tenant_id: str = Field(min_length=2, max_length=128)
    sensor_id: str = Field(min_length=2, max_length=128)
    source: Literal["suricata", "zeek"]
    event_type: str = Field(min_length=1, max_length=64)
    observed_at: datetime
    src_ip: str | None = None
    src_port: int | None = Field(default=None, ge=0, le=65535)
    dst_ip: str | None = None
    dst_port: int | None = Field(default=None, ge=0, le=65535)
    protocol: str | None = Field(default=None, max_length=32)
    severity: int | None = Field(default=None, ge=0, le=4)
    summary: str = Field(default="", max_length=1000)
    raw_sha256: str = Field(min_length=64, max_length=64)

class ResponseProposal(BaseModel):
    model_config = ConfigDict(extra="forbid")
    proposal_id: str = Field(min_length=8, max_length=128)
    tenant_id: str
    asset_id: str
    action_type: Literal["isolate_asset", "block_indicator", "disable_account"]
    rationale: str = Field(min_length=10, max_length=2000)
    evidence_event_ids: list[str] = Field(min_length=1, max_length=100)
    impact: Literal["low", "medium", "high", "critical"]
    expires_at: datetime
