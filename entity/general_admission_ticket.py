from entity.ticket import Ticket


class GeneralAdmissionTicket(Ticket):
    ticket_type = "General"

    def issue(self):
        return f"General ticket #{self.ticket_id}: Rs.{self.price}"
