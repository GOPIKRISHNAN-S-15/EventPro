import threading
from datetime import datetime

from exception.errors import EventCancellationError, VenueCapacityExceededError


class Event:
    def __init__(self, event_id=0, event_name="", venue=None, event_date=None,
                 tickets_sold=0, status="Scheduled"):
        self._event_id = event_id
        self._event_name = event_name
        self._venue = venue
        self._event_date = event_date or datetime.now()
        self._tickets_sold = tickets_sold
        self._status = status
        self._lock = threading.Lock()

    @property
    def event_id(self):
        return self._event_id

    @event_id.setter
    def event_id(self, value):
        self._event_id = value

    @property
    def event_name(self):
        return self._event_name

    @event_name.setter
    def event_name(self, value):
        self._event_name = value

    @property
    def venue(self):
        return self._venue

    @venue.setter
    def venue(self, value):
        self._venue = value

    @property
    def event_date(self):
        return self._event_date

    @event_date.setter
    def event_date(self, value):
        self._event_date = value

    @property
    def tickets_sold(self):
        return self._tickets_sold

    @property
    def status(self):
        return self._status

    def get_remaining_capacity(self):
        return self._venue.capacity - self._tickets_sold

    def sell_ticket(self, ticket):
        with self._lock:
            if self._status != "Scheduled":
                raise ValueError(f"{self._event_name} is {self._status}")
            if not self._venue.has_available_capacity(1, self._tickets_sold):
                raise VenueCapacityExceededError(f"{self._event_name} is sold out")
            self._tickets_sold += 1

    def release_seat(self):
        with self._lock:
            if self._tickets_sold > 0:
                self._tickets_sold -= 1

    def cancel(self):
        if self._status == "Cancelled" or self._event_date < datetime.now():
            state = "already held" if self._status == "Scheduled" else self._status
            raise EventCancellationError(f"Cannot cancel {self._event_name}: {state}")
        self._status = "Cancelled"
