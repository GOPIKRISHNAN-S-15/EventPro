from dao.interfaces import IVendorBookingService
from dao.memory_store import MemoryStore


class VendorBookingService(IVendorBookingService):
    def __init__(self):
        self._store = MemoryStore("booking_id")

    def get_vendor_booking_by_id(self, vendor_booking_id):
        return self._store.get(vendor_booking_id)

    def get_all_vendor_bookings(self):
        return self._store.all()

    def book(self, booking):
        if any(b.booking_id == booking.booking_id for b in self._store.all()):
            raise ValueError(f"booking_id {booking.booking_id} already exists")
        booking.confirm()
        self._store.add(booking)

    def add_vendor_booking(self, vendor_booking):
        self.book(vendor_booking)

    def update_vendor_booking(self, vendor_booking):
        old = self._store.get(vendor_booking.booking_id)
        old.vendor.remove_booking(old)
        try:
            vendor_booking.confirm()
        except Exception:
            old.vendor.add_booking(old)
            raise
        self._store.update(vendor_booking)

    def delete_vendor_booking(self, vendor_booking_id):
        booking = self._store.delete(vendor_booking_id)
        booking.vendor.remove_booking(booking)
