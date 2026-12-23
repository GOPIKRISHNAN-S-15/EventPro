class MemoryStore:
    """Dictionary storage shared by the in-memory services."""

    def __init__(self, id_field):
        self._items = {}
        self._id_field = id_field

    def get(self, item_id):
        if item_id not in self._items:
            raise ValueError(f"No record with {self._id_field} {item_id}")
        return self._items[item_id]

    def all(self):
        return list(self._items.values())

    def add(self, item):
        item_id = getattr(item, self._id_field)
        if item_id in self._items:
            raise ValueError(f"{self._id_field} {item_id} already exists")
        self._items[item_id] = item

    def update(self, item):
        item_id = getattr(item, self._id_field)
        self.get(item_id)
        self._items[item_id] = item

    def delete(self, item_id):
        item = self.get(item_id)
        del self._items[item_id]
        return item
