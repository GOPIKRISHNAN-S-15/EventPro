from dao.interfaces import IVenueService
from dao.memory_store import MemoryStore


class VenueService(IVenueService):
    def __init__(self):
        self._store = MemoryStore("venue_id")

    def get_venue_by_id(self, venue_id):
        return self._store.get(venue_id)

    def get_all_venues(self):
        return self._store.all()

    def add_venue(self, venue):
        self._store.add(venue)

    def update_venue(self, venue):
        self._store.update(venue)

    def delete_venue(self, venue_id):
        self._store.delete(venue_id)
