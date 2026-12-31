from datetime import datetime, timedelta, timezone
from vantage.schemas import ResponseProposal
from vantage.policy import evaluate_proposal

def test_high_impact_is_never_executable_in_preview():
    p = ResponseProposal(proposal_id="proposal-0001", tenant_id="tenant-a", asset_id="host-1",
        action_type="isolate_asset", rationale="Contain a validated threat after review.",
        evidence_event_ids=["event-0001"], impact="critical",
        expires_at=datetime.now(timezone.utc)+timedelta(minutes=5))
    d = evaluate_proposal(p, frozenset({"analyst"}))
    assert d.allowed is False and d.requires_human_approval is True
