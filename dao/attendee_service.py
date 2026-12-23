from dao.interfaces import IAttendeeService
from dao.memory_store import MemoryStore
from exception.errors import DuplicateAttendeeError


class AttendeeService(IAttendeeService):
    def __init__(self):
        self._store = MemoryStore("attendee_id")

    def get_attendee_by_id(self, attendee_id):
        return self._store.get(attendee_id)

    def get_all_attendees(self):
        return self._store.all()

    def register(self, attendee):
        self._check_email(attendee)
        self._store.add(attendee)

    def add_attendee(self, attendee):
        self.register(attendee)

    def update_attendee(self, attendee):
        self._check_email(attendee)
        self._store.update(attendee)

    def delete_attendee(self, attendee_id):
        self._store.delete(attendee_id)

    def _check_email(self, attendee):
        for other in self._store.all():
            same = other.email.lower() == attendee.email.lower()
            if same and other.attendee_id != attendee.attendee_id:
                raise DuplicateAttendeeError(f"{attendee.email} is already registered")
