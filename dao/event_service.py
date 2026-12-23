from dao.interfaces import IEventService
from dao.memory_store import MemoryStore
from exception.errors import EventNotFoundError


class EventService(IEventService):
    def __init__(self):
        self._store = MemoryStore("event_id")

    def get_event_by_id(self, event_id):
        try:
            return self._store.get(event_id)
        except ValueError as e:
            raise EventNotFoundError(f"Event {event_id} not found") from e

    def get_all_events(self):
        return self._store.all()

    def add_event(self, event):
        self._store.add(event)

    def update_event(self, event):
        self.get_event_by_id(event.event_id)
        self._store.update(event)

    def delete_event(self, event_id):
        self.get_event_by_id(event_id)
        self._store.delete(event_id)

    def cancel_event(self, event_id):
        self.get_event_by_id(event_id).cancel()
