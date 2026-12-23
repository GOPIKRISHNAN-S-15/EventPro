from abc import ABC, abstractmethod
from datetime import datetime

from exception.errors import InvalidTicketPriceError


class Ticket(ABC):
    ticket_type = ""

    def __init__(self, ticket_id=0, event=None, attendee=None, price=0,
                 purchase_date=None):
        self._ticket_id = ticket_id
        self._event = event
        self._attendee = attendee
        self.price = price
        self._purchase_date = purchase_date or datetime.now()
        self._refunded = False

    @property
    def ticket_id(self):
        return self._ticket_id

    @ticket_id.setter
    def ticket_id(self, value):
        self._ticket_id = value

    @property
    def event(self):
        return self._event

    @event.setter
    def event(self, value):
        self._event = value

    @property
    def attendee(self):
        return self._attendee

    @attendee.setter
    def attendee(self, value):
        self._attendee = value

    @property
    def purchase_date(self):
        return self._purchase_date

    @purchase_date.setter
    def purchase_date(self, value):
        self._purchase_date = value

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise InvalidTicketPriceError(f"Price cannot be negative: {value}")
        self._price = value

    @property
    def refunded(self):
        return self._refunded

    @abstractmethod
    def issue(self):
        pass

    def refund(self):
        if self._refunded:
            raise ValueError("Ticket already refunded")
        self._refunded = True
        return self._price
