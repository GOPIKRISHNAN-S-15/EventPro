from abc import ABC, abstractmethod


class IVenueService(ABC):
    @abstractmethod
    def get_venue_by_id(self, venue_id):
        pass

    @abstractmethod
    def get_all_venues(self):
        pass

    @abstractmethod
    def add_venue(self, venue):
        pass

    @abstractmethod
    def update_venue(self, venue):
        pass

    @abstractmethod
    def delete_venue(self, venue_id):
        pass


class IEventService(ABC):
    @abstractmethod
    def get_event_by_id(self, event_id):
        pass

    @abstractmethod
    def get_all_events(self):
        pass

    @abstractmethod
    def add_event(self, event):
        pass

    @abstractmethod
    def update_event(self, event):
        pass

    @abstractmethod
    def delete_event(self, event_id):
        pass

    @abstractmethod
    def cancel_event(self, event_id):
        pass


class IAttendeeService(ABC):
    @abstractmethod
    def get_attendee_by_id(self, attendee_id):
        pass

    @abstractmethod
    def get_all_attendees(self):
        pass

    @abstractmethod
    def add_attendee(self, attendee):
        pass

    @abstractmethod
    def update_attendee(self, attendee):
        pass

    @abstractmethod
    def delete_attendee(self, attendee_id):
        pass

    @abstractmethod
    def register(self, attendee):
        pass


class ITicketService(ABC):
    @abstractmethod
    def get_ticket_by_id(self, ticket_id):
        pass

    @abstractmethod
    def get_all_tickets(self):
        pass

    @abstractmethod
    def add_ticket(self, ticket):
        pass

    @abstractmethod
    def update_ticket(self, ticket):
        pass

    @abstractmethod
    def delete_ticket(self, ticket_id):
        pass


class IVendorService(ABC):
    @abstractmethod
    def get_vendor_by_id(self, vendor_id):
        pass

    @abstractmethod
    def get_all_vendors(self):
        pass

    @abstractmethod
    def add_vendor(self, vendor):
        pass

    @abstractmethod
    def update_vendor(self, vendor):
        pass

    @abstractmethod
    def delete_vendor(self, vendor_id):
        pass


class IVendorBookingService(ABC):
    @abstractmethod
    def get_vendor_booking_by_id(self, vendor_booking_id):
        pass

    @abstractmethod
    def get_all_vendor_bookings(self):
        pass

    @abstractmethod
    def add_vendor_booking(self, vendor_booking):
        pass

    @abstractmethod
    def update_vendor_booking(self, vendor_booking):
        pass

    @abstractmethod
    def delete_vendor_booking(self, vendor_booking_id):
        pass

    @abstractmethod
    def book(self, booking):
        pass
