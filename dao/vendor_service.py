from dao.interfaces import IVendorService
from dao.memory_store import MemoryStore


class VendorService(IVendorService):
    def __init__(self):
        self._store = MemoryStore("vendor_id")

    def get_vendor_by_id(self, vendor_id):
        return self._store.get(vendor_id)

    def get_all_vendors(self):
        return self._store.all()

    def add_vendor(self, vendor):
        self._store.add(vendor)

    def update_vendor(self, vendor):
        self._store.update(vendor)

    def delete_vendor(self, vendor_id):
        self._store.delete(vendor_id)
