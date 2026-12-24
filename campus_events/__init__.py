"""Campus Event Registration prototype package."""

from campus_events.models import Event
from campus_events.services import RegistrationService

__all__ = ["Event", "RegistrationService"]
