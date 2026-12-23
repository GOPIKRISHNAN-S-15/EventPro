from datetime import datetime

from entity.attendee import Attendee
from entity.event import Event
from entity.general_admission_ticket import GeneralAdmissionTicket
from entity.vendor import Vendor
from entity.vendor_booking import VendorBooking
from entity.venue import Venue
from entity.vip_ticket import VipTicket
from exception.errors import (EventCancellationError, InvalidTicketPriceError,
                              VendorDoubleBookingError, VenueCapacityExceededError)


def main():
    venue = Venue(1, "Small Hall", "Karur", 2)
    music = Event(1, "Music Festival", venue, datetime(2027, 1, 10))
    tech = Event(2, "Tech Talk", venue, datetime(2027, 1, 10))
    gopi = Attendee(1, "Gopi", "Krishnan", "gopi@gmail.com")

    tickets = [
        GeneralAdmissionTicket(1, music, gopi, 500),
        VipTicket(2, music, gopi, 2000, perks=["Front row", "Snacks"]),
    ]
    for ticket in tickets:
        gopi.purchase_ticket(ticket)
        print(ticket.issue())
    print("Seats left:", music.get_remaining_capacity())

    try:
        gopi.purchase_ticket(GeneralAdmissionTicket(3, music, gopi, 500))
    except VenueCapacityExceededError as e:
        print("Error:", e)

    try:
        GeneralAdmissionTicket(4, music, gopi, -10)
    except InvalidTicketPriceError as e:
        print("Error:", e)

    caterer = Vendor(1, "Food World", "Catering")
    VendorBooking(1, music, caterer, 30000).confirm()
    try:
        VendorBooking(2, tech, caterer, 20000).confirm()
    except VendorDoubleBookingError as e:
        print("Error:", e)

    music.cancel()
    try:
        music.cancel()
    except EventCancellationError as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
