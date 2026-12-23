from entity.ticket import Ticket


class VipTicket(Ticket):
    ticket_type = "VIP"

    def __init__(self, ticket_id=0, event=None, attendee=None, price=0,
                 purchase_date=None, perks=()):
        super().__init__(ticket_id, event, attendee, price, purchase_date)
        self._perks = tuple(perks)

    @property
    def perks(self):
        return self._perks

    def issue(self):
        return f"VIP ticket #{self.ticket_id}: Rs.{self.price}, perks: {', '.join(self._perks)}"
