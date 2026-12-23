class Vendor:
    def __init__(self, vendor_id=0, vendor_name="", service_type=""):
        self._vendor_id = vendor_id
        self._vendor_name = vendor_name
        self._service_type = service_type
        self._bookings = []

    @property
    def vendor_id(self):
        return self._vendor_id

    @vendor_id.setter
    def vendor_id(self, value):
        self._vendor_id = value

    @property
    def vendor_name(self):
        return self._vendor_name

    @vendor_name.setter
    def vendor_name(self, value):
        self._vendor_name = value

    @property
    def service_type(self):
        return self._service_type

    @service_type.setter
    def service_type(self, value):
        self._service_type = value

    @property
    def bookings(self):
        return list(self._bookings)

    def is_available(self, date):
        return all(b.event.event_date.date() != date for b in self._bookings)

    def booking_on(self, date):
        return next((b for b in self._bookings if b.event.event_date.date() == date), None)

    def remove_booking(self, booking):
        if booking in self._bookings:
            self._bookings.remove(booking)

    def add_booking(self, booking):
        self._bookings.append(booking)
