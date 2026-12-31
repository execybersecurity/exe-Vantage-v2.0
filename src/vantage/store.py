from threading import RLock
from .schemas import NormalizedEvent

class InMemoryEventStore:
    # Development adapter only; replace with durable tenant-aware persistence.
    def __init__(self):
        self._events = {}
        self._lock = RLock()
    def add(self, event: NormalizedEvent) -> bool:
        key = (event.tenant_id, event.event_id)
        with self._lock:
            if key in self._events: return False
            self._events[key] = event
            return True
    def list_for_tenant(self, tenant_id: str):
        with self._lock:
            return [e for (tenant, _), e in self._events.items() if tenant == tenant_id]

store = InMemoryEventStore()
