"""In-memory storage for events.

Keeping storage in its own class is the Repository pattern: the service
asks the repository for events instead of managing a dictionary itself.
A database could replace this class later without changing the service.
"""

from campus_events.models import Event


class EventRepository:
    """Store events in memory and hand out unique event IDs."""

    def __init__(self) -> None:
        """Create an empty repository; the first event gets ID 1."""
        self._events: dict[int, Event] = {}
        self._next_id = 1

    def add(self, title: str, capacity: int) -> Event:
        """Create and store a new event.

        Args:
            title: Already-validated event title.
            capacity: Already-validated positive capacity.

        Returns:
            The stored :class:`Event`, including its new unique ID.
        """
        event = Event(event_id=self._next_id, title=title, capacity=capacity)
        self._events[event.event_id] = event
        self._next_id += 1
        return event

    def get(self, event_id: int) -> Event | None:
        """Return the event with ``event_id``, or None if it does not exist."""
        return self._events.get(event_id)

    def all(self) -> list[Event]:
        """Return every stored event, ordered by event ID."""
        return [self._events[key] for key in sorted(self._events)]
