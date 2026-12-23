from datetime import datetime

from dao.attendee_service import AttendeeService
from dao.event_service import EventService
from dao.report_generator import ReportGenerator
from dao.ticket_service import TicketService
from dao.vendor_booking_service import VendorBookingService
from entity.attendee import Attendee
from entity.event import Event
from entity.general_admission_ticket import GeneralAdmissionTicket
from entity.vendor import Vendor
from entity.vendor_booking import VendorBooking
from entity.venue import Venue
from exception.errors import (DuplicateAttendeeError, EventNotFoundError,
                              VendorDoubleBookingError)


def main():
    events, attendees = EventService(), AttendeeService()
    tickets, bookings = TicketService(), VendorBookingService()

    venue = Venue(1, "Hall", "Karur", 2)
    music = Event(1, "Music Festival", venue, datetime(2027, 1, 10))
    tech = Event(2, "Tech Talk", venue, datetime(2027, 1, 10))
    events.add_event(music)
    events.add_event(tech)

    gopi = Attendee(1, "Gopi", "Krishnan", "gopi@gmail.com")
    attendees.register(gopi)
    tickets.add_ticket(GeneralAdmissionTicket(1, music, gopi, 500))
    tickets.add_ticket(GeneralAdmissionTicket(2, tech, gopi, 800))

    caterer = Vendor(1, "Food World", "Catering")
    bookings.book(VendorBooking(1, music, caterer, 30000))

    try:
        attendees.register(Attendee(2, "Test", "User", "gopi@gmail.com"))
    except DuplicateAttendeeError as e:
        print("Error:", e)
    try:
        events.get_event_by_id(99)
    except EventNotFoundError as e:
        print("Error:", e)
    try:
        bookings.book(VendorBooking(2, tech, caterer, 20000))
    except VendorDoubleBookingError as e:
        print("Error:", e)

    sold = tickets.get_all_tickets()
    booked = bookings.get_all_vendor_bookings()
    print("Top events:", [(e.event_name, total) for e, total
                          in ReportGenerator.get_top_grossing_events(sold, 3)])
    print("Near capacity:", [e.event_name for e
                             in ReportGenerator.get_venues_near_capacity(events.get_all_events(), 40)])
    print("Vendor use:", ReportGenerator.get_vendor_utilization(booked))
    print("Monthly sales:", ReportGenerator.get_monthly_ticket_sales(sold))
    print("Profit:", ReportGenerator.get_event_profitability(events.get_all_events(), sold, booked))
    print("Repeat:", [a.first_name for a in ReportGenerator.get_repeat_attendees(sold, 1)])


if __name__ == "__main__":
    main()
