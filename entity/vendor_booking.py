from datetime import date

from exception.errors import VendorDoubleBookingError


class VendorBooking:
    def __init__(self, booking_id=0, event=None, vendor=None, cost=0,
                 booking_date=None):
        self._booking_id = booking_id
        self._event = event
        self._vendor = vendor
        self.cost = cost
        self._booking_date = booking_date or date.today()

    @property
    def booking_id(self):
        return self._booking_id

    @booking_id.setter
    def booking_id(self, value):
        self._booking_id = value

    @property
    def event(self):
        return self._event

    @event.setter
    def event(self, value):
        self._event = value

    @property
    def vendor(self):
        return self._vendor

    @vendor.setter
    def vendor(self, value):
        self._vendor = value

    @property
    def booking_date(self):
        return self._booking_date

    @booking_date.setter
    def booking_date(self, value):
        self._booking_date = value

    @property
    def cost(self):
        return self._cost

    @cost.setter
    def cost(self, value):
        if value < 0:
            raise ValueError("Cost cannot be negative")
        self._cost = value

    def confirm(self):
        day = self._event.event_date.date()
        clash = self._vendor.booking_on(day)
        if clash:
            raise VendorDoubleBookingError(
                f"{self._vendor.vendor_name} is already booked for "
                f"{clash.event.event_name} on {day}")
        self._vendor.add_booking(self)
