class Attendee:
    def __init__(self, attendee_id=0, first_name="", last_name="", email=""):
        self._attendee_id = attendee_id
        self._first_name = first_name
        self._last_name = last_name
        self._email = email
        self._tickets = []

    @property
    def attendee_id(self):
        return self._attendee_id

    @attendee_id.setter
    def attendee_id(self, value):
        self._attendee_id = value

    @property
    def first_name(self):
        return self._first_name

    @first_name.setter
    def first_name(self, value):
        self._first_name = value

    @property
    def last_name(self):
        return self._last_name

    @last_name.setter
    def last_name(self, value):
        self._last_name = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        self._email = value

    @property
    def tickets(self):
        return list(self._tickets)

    def purchase_ticket(self, ticket):
        ticket.event.sell_ticket(ticket)
        self._tickets.append(ticket)
