import json
from fastapi import FastAPI, Depends, Request, HTTPException
from .tenancy import Principal, demo_principal
from .parsers import parse_suricata, parse_zeek_conn
from .store import store
from .schemas import ResponseProposal
from .policy import evaluate_proposal

app = FastAPI(title=".exe VANTAGE API", version="0.2.0",
              description="Hybrid network defence and guarded-response engineering preview.")

@app.get("/health")
def health():
    return {"status": "ok", "service": "exe-vantage", "mode": "development"}

async def payload(request: Request):
    body = await request.body()
    if len(body) > 262144: raise HTTPException(413, "Event payload too large")
    try: data = json.loads(body)
    except Exception as exc: raise HTTPException(400, "Invalid JSON") from exc
    if not isinstance(data, dict): raise HTTPException(400, "Expected JSON object")
    return data

@app.post("/v1/events/suricata")
async def suricata(request: Request, p: Principal = Depends(demo_principal)):
    event = parse_suricata(await payload(request), p.tenant_id, "demo-suricata")
    added = store.add(event)
    return {"accepted": True, "duplicate": not added, "event_id": event.event_id, "tenant_id": p.tenant_id}

@app.post("/v1/events/zeek/conn")
async def zeek(request: Request, p: Principal = Depends(demo_principal)):
    event = parse_zeek_conn(await payload(request), p.tenant_id, "demo-zeek")
    added = store.add(event)
    return {"accepted": True, "duplicate": not added, "event_id": event.event_id, "tenant_id": p.tenant_id}

@app.get("/v1/events")
def events(p: Principal = Depends(demo_principal)):
    return {"items": [e.model_dump(mode="json") for e in store.list_for_tenant(p.tenant_id)]}

@app.post("/v1/response/proposals/evaluate")
def evaluate(proposal: ResponseProposal, p: Principal = Depends(demo_principal)):
    if proposal.tenant_id != p.tenant_id:
        raise HTTPException(403, "Tenant mismatch")
    d = evaluate_proposal(proposal, p.roles)
    return {"proposal_id": proposal.proposal_id, "allowed_to_execute": False,
            "requires_human_approval": d.requires_human_approval,
            "reason": d.reason, "execution_adapter": "disabled"}
