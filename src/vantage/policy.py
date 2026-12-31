from dataclasses import dataclass
from datetime import datetime, timezone
from .schemas import ResponseProposal

@dataclass(frozen=True)
class Decision:
    allowed: bool
    requires_human_approval: bool
    reason: str

def evaluate_proposal(proposal: ResponseProposal, roles: frozenset[str]) -> Decision:
    if proposal.expires_at <= datetime.now(timezone.utc):
        return Decision(False, False, "Proposal expired")
    if not ({"analyst", "admin"} & roles):
        return Decision(False, False, "Actor lacks analyst role")
    return Decision(False, True, "Starter release is proposal-only; enforcement adapter is disabled")
