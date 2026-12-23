class Venue:
    def __init__(self, venue_id=0, venue_name="", city="", capacity=1):
        self._venue_id = venue_id
        self._venue_name = venue_name
        self._city = city
        self.capacity = capacity

    @property
    def venue_id(self):
        return self._venue_id

    @venue_id.setter
    def venue_id(self, value):
        self._venue_id = value

    @property
    def venue_name(self):
        return self._venue_name

    @venue_name.setter
    def venue_name(self, value):
        self._venue_name = value

    @property
    def city(self):
        return self._city

    @city.setter
    def city(self, value):
        self._city = value

    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, value):
        if value <= 0:
            raise ValueError("Capacity must be greater than zero")
        self._capacity = value

    def has_available_capacity(self, requested, already_sold):
        return already_sold + requested <= self._capacity
