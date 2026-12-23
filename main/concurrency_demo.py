import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

from dao.refund_service import RefundService
from dao.report_generator import ReportGenerator
from entity.attendee import Attendee
from entity.event import Event
from entity.general_admission_ticket import GeneralAdmissionTicket
from entity.vendor import Vendor
from entity.venue import Venue
from exception.errors import VenueCapacityExceededError


def stamp(label):
    print(f"{datetime.now():%H:%M:%S.%f}  {label}")


def slow(value):
    time.sleep(0.5)  # pretend this is a database or network call
    return value


def main():
    event = Event(1, "Music Festival", Venue(1, "Hall", "Karur", 10), datetime(2027, 1, 10))
    buyers = [Attendee(i, "User", str(i), f"user{i}@mail.com") for i in range(1, 16)]
    tickets = [GeneralAdmissionTicket(a.attendee_id, event, a, 500) for a in buyers]

    def buy(ticket):
        try:
            ticket.attendee.purchase_ticket(ticket)
            return ticket
        except VenueCapacityExceededError:
            return None

    stamp("Ticket sale start")
    with ThreadPoolExecutor(max_workers=8) as pool:
        sold = [t for t in pool.map(buy, tickets) if t]
    stamp(f"Ticket sale end: {len(sold)} sold, {len(tickets) - len(sold)} rejected")

    stamp("Refund start")
    result = RefundService(pay_back=slow).process_bulk_refund(sold)
    stamp(f"Refund end: {len(result['success'])} ok, {len(result['failed'])} failed")

    vendors = [Vendor(i, f"Vendor {i}", "Catering") for i in range(1, 6)]
    day = event.event_date.date()
    stamp("Vendor sweep start")
    with ThreadPoolExecutor() as pool:
        free = list(pool.map(lambda v: slow(v.is_available(day)), vendors))
    stamp(f"Vendor sweep end: {sum(free)} of {len(vendors)} available")

    stamp("Dashboard start")
    with ThreadPoolExecutor() as pool:
        jobs = {
            "sales": pool.submit(slow, len(sold)),
            "seats left": pool.submit(slow, event.get_remaining_capacity()),
            "vendors": pool.submit(slow, len(vendors)),
            "profit": pool.submit(slow, ReportGenerator.get_event_profitability([event], sold, [])),
        }
        dashboard = {name: job.result() for name, job in jobs.items()}
    stamp(f"Dashboard end: {dashboard}")


if __name__ == "__main__":
    main()
