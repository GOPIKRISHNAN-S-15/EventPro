from dao.interfaces import ITicketService
from dao.memory_store import MemoryStore


class TicketService(ITicketService):
    def __init__(self):
        self._store = MemoryStore("ticket_id")

    def get_ticket_by_id(self, ticket_id):
        return self._store.get(ticket_id)

    def get_all_tickets(self):
        return self._store.all()

    def add_ticket(self, ticket):
        if any(t.ticket_id == ticket.ticket_id for t in self._store.all()):
            raise ValueError(f"ticket_id {ticket.ticket_id} already exists")
        ticket.attendee.purchase_ticket(ticket)
        self._store.add(ticket)

    def update_ticket(self, ticket):
        self._store.update(ticket)

    def delete_ticket(self, ticket_id):
        ticket = self._store.delete(ticket_id)
        ticket.event.release_seat()
