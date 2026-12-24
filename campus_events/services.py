"""Business rules for campus event registration.

Every public method validates its input first and raises ``ValueError``
with a clear message when the input is not acceptable. The command-line
interface only prints those messages; it does not repeat the rules.
"""

from campus_events.models import Event
from campus_events.repository import EventRepository

MAX_TITLE_LENGTH = 120
MAX_NAME_LENGTH = 80
MAX_CAPACITY = 10_000


def _clean_text(value: object, label: str, max_length: int) -> str:
    """Return ``value`` stripped, or raise ValueError if it is unusable.

    Rejects non-strings, empty/whitespace-only text, text longer than
    ``max_length`` and control characters (which could corrupt terminal
    output or logs).
    """
    if not isinstance(value, str):
        raise ValueError(f"{label} must be text.")
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"{label} must not be empty.")
    if len(cleaned) > max_length:
        raise ValueError(f"{label} must be at most {max_length} characters.")
    if any(ord(character) < 32 for character in cleaned):
        raise ValueError(f"{label} must not contain control characters.")
    return cleaned


class RegistrationService:
    """Add events, list them, and register or cancel students.

    The service owns the validation rules. Storage is delegated to an
    :class:`EventRepository`, which can be injected for testing.
    """

    def __init__(self, repository: EventRepository | None = None) -> None:
        """Create the service, optionally with a supplied repository."""
        self._repository = repository or EventRepository()

    # -- administrator -------------------------------------------------
    def add_event(self, title: str, capacity: int) -> Event:
        """Add a new event and return it with its unique ID.

        Args:
            title: Non-empty event title (max 120 characters).
            capacity: Whole number of seats, from 1 to 10,000.

        Raises:
            ValueError: If the title is empty/too long or the capacity is
                not a positive whole number in range. ``bool`` is rejected
                even though Python treats it as an ``int``.
        """
        clean_title = _clean_text(title, "Event title", MAX_TITLE_LENGTH)
        if isinstance(capacity, bool) or not isinstance(capacity, int):
            raise ValueError("Capacity must be a whole number.")
        if capacity < 1 or capacity > MAX_CAPACITY:
            raise ValueError(f"Capacity must be between 1 and {MAX_CAPACITY}.")
        return self._repository.add(clean_title, capacity)

    # -- viewing --------------------------------------------------------
    def list_events(self) -> list[Event]:
        """Return all events, including full ones, ordered by ID."""
        return self._repository.all()

    def list_available_events(self) -> list[Event]:
        """Return only events that still have at least one seat left."""
        return [event for event in self._repository.all() if not event.is_full]

    # -- student actions ------------------------------------------------
    def register_student(self, event_id: int, student_name: str) -> Event:
        """Register ``student_name`` for the event ``event_id``.

        Names are compared case-insensitively after stripping spaces, so
        ``"Ali"`` and ``" ali "`` count as the same student.

        Returns:
            The updated event.

        Raises:
            ValueError: If the name is empty, the event ID is invalid or
                unknown, the student is already registered, or the event
                has reached its capacity.
        """
        name = _clean_text(student_name, "Student name", MAX_NAME_LENGTH)
        event = self._get_event_or_raise(event_id)
        if any(existing.casefold() == name.casefold()
               for existing in event.registrations):
            raise ValueError(f"{name} is already registered for this event.")
        if len(event.registrations) >= event.capacity:
            raise ValueError("This event is full; no seats are left.")
        event.registrations.append(name)
        return event

    def cancel_registration(self, event_id: int, student_name: str) -> Event:
        """Cancel one student's registration and free the seat.

        Returns:
            The updated event.

        Raises:
            ValueError: If the name is empty, the event ID is invalid or
                unknown, or the student was not registered.
        """
        name = _clean_text(student_name, "Student name", MAX_NAME_LENGTH)
        event = self._get_event_or_raise(event_id)
        for existing in event.registrations:
            if existing.casefold() == name.casefold():
                event.registrations.remove(existing)
                return event
        raise ValueError(f"{name} is not registered for this event.")

    # -- helper ---------------------------------------------------------
    def _get_event_or_raise(self, event_id: int) -> Event:
        """Return the event for ``event_id`` or raise a clear ValueError."""
        if isinstance(event_id, bool) or not isinstance(event_id, int):
            raise ValueError("Event ID must be a whole number.")
        event = self._repository.get(event_id)
        if event is None:
            raise ValueError(f"No event exists with ID {event_id}.")
        return event
