from dataclasses import dataclass
from fastapi import Header, HTTPException

@dataclass(frozen=True)
class Principal:
    tenant_id: str
    subject: str
    roles: frozenset[str]

def demo_principal(x_demo_tenant: str | None = Header(default=None, alias="X-Demo-Tenant")) -> Principal:
    # DEVELOPMENT ONLY: replace with verified OIDC/mTLS identity.
    if not x_demo_tenant:
        raise HTTPException(status_code=401, detail="Missing development tenant context")
    if len(x_demo_tenant) > 128 or any(c not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_" for c in x_demo_tenant):
        raise HTTPException(status_code=400, detail="Invalid tenant identifier")
    return Principal(x_demo_tenant, "demo-operator", frozenset({"viewer", "analyst"}))
