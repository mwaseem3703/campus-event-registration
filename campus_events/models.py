"""Data model for a campus event.

This module only describes what an event is. It does not decide whether a
registration is allowed; that rule lives in ``services.py`` so the model
stays simple and easy to test.
"""

from dataclasses import dataclass, field


@dataclass
class Event:
    """A single campus event that students can register for.

    Attributes:
        event_id: Unique positive number given to the event when it is added.
        title: Short name of the event, for example ``"Python Workshop"``.
        capacity: Maximum number of students who may register. Always > 0.
        registrations: Student names in the order they registered.
    """

    event_id: int
    title: str
    capacity: int
    registrations: list[str] = field(default_factory=list)

    @property
    def seats_left(self) -> int:
        """Return how many more students can still register (never below 0)."""
        return max(self.capacity - len(self.registrations), 0)

    @property
    def is_full(self) -> bool:
        """Return True when no seat is left for a new registration."""
        return len(self.registrations) >= self.capacity
