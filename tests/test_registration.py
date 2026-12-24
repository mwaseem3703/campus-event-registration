"""Automated tests for the Campus Event Registration prototype.

The first tests cover the normal paths required by the brief. The later
tests cover boundary and error cases: exactly-at-capacity, duplicate
names that differ only in case/spaces, invalid capacities, and
re-registering after a cancellation.
"""

import pytest

from campus_events.cli import format_events
from campus_events.services import RegistrationService


@pytest.fixture()
def service() -> RegistrationService:
    """Give every test a fresh, empty service so tests cannot interfere."""
    return RegistrationService()


# 1. Event creation and listing -------------------------------------------
def test_add_event_and_list_it(service):
    event = service.add_event("Python Workshop", 30)
    assert event.event_id == 1
    assert [e.title for e in service.list_events()] == ["Python Workshop"]
    assert service.list_available_events() == [event]


def test_available_events_exclude_full_events(service):
    small = service.add_event("Small Seminar", 1)
    service.add_event("Big Talk", 50)
    service.register_student(small.event_id, "Ali")
    available_titles = [e.title for e in service.list_available_events()]
    assert available_titles == ["Big Talk"]


# 2. Successful registration ----------------------------------------------
def test_successful_registration(service):
    event = service.add_event("Career Fair", 2)
    updated = service.register_student(event.event_id, "  Ayesha  ")
    assert updated.registrations == ["Ayesha"]  # spaces are stripped
    assert updated.seats_left == 1


# 3. Duplicate registration ------------------------------------------------
def test_duplicate_registration_is_rejected(service):
    event = service.add_event("Career Fair", 5)
    service.register_student(event.event_id, "Ali")
    with pytest.raises(ValueError, match="already registered"):
        service.register_student(event.event_id, "Ali")


def test_duplicate_with_different_case_and_spaces_is_rejected(service):
    """Boundary case a simple ``name in list`` check would miss."""
    event = service.add_event("Career Fair", 5)
    service.register_student(event.event_id, "Ali Raza")
    with pytest.raises(ValueError, match="already registered"):
        service.register_student(event.event_id, "  ali raza ")


# 4. Invalid event ID --------------------------------------------------------
def test_invalid_event_id_is_rejected(service):
    service.add_event("Career Fair", 5)
    with pytest.raises(ValueError, match="No event exists"):
        service.register_student(999, "Ali")
    with pytest.raises(ValueError, match="whole number"):
        service.register_student("one", "Ali")


# 5. Capacity limit ----------------------------------------------------------
def test_capacity_limit_is_enforced(service):
    event = service.add_event("Small Seminar", 1)
    service.register_student(event.event_id, "Ali")
    with pytest.raises(ValueError, match="full"):
        service.register_student(event.event_id, "Ayesha")


def test_exactly_at_capacity_boundary(service):
    """The capacity-th student succeeds; the next one must fail.

    This is the test that exposes the supplied defect: if the capacity
    check uses ``>`` instead of ``>=``, the third registration below is
    wrongly accepted when registrations already equal capacity.
    """
    event = service.add_event("Workshop", 2)
    service.register_student(event.event_id, "Student One")
    service.register_student(event.event_id, "Student Two")  # now exactly full
    assert event.is_full
    with pytest.raises(ValueError, match="full"):
        service.register_student(event.event_id, "Student Three")
    assert len(event.registrations) == 2


# 6. Cancellation --------------------------------------------------------------
def test_cancellation_frees_a_seat(service):
    event = service.add_event("Small Seminar", 1)
    service.register_student(event.event_id, "Ali")
    service.cancel_registration(event.event_id, "Ali")
    assert event.registrations == []
    assert event.seats_left == 1
    # Another student can now take the freed seat.
    service.register_student(event.event_id, "Ayesha")
    assert event.registrations == ["Ayesha"]


def test_cancel_when_not_registered_is_rejected(service):
    event = service.add_event("Career Fair", 5)
    with pytest.raises(ValueError, match="not registered"):
        service.cancel_registration(event.event_id, "Ghost")


def test_reregister_after_cancelling(service):
    event = service.add_event("Career Fair", 5)
    service.register_student(event.event_id, "Ali")
    service.cancel_registration(event.event_id, "ali")  # case-insensitive
    service.register_student(event.event_id, "Ali")
    assert event.registrations == ["Ali"]


# 7. Input validation ------------------------------------------------------------
@pytest.mark.parametrize("bad_name", ["", "   ", None, 42])
def test_empty_or_invalid_student_name_is_rejected(service, bad_name):
    event = service.add_event("Career Fair", 5)
    with pytest.raises(ValueError):
        service.register_student(event.event_id, bad_name)


@pytest.mark.parametrize("bad_name", ["A" * 81, "Ali\x07Raza"])
def test_overlong_or_control_character_name_is_rejected(service, bad_name):
    """Security boundary: oversized input and terminal control characters."""
    event = service.add_event("Career Fair", 5)
    with pytest.raises(ValueError):
        service.register_student(event.event_id, bad_name)


@pytest.mark.parametrize("bad_capacity", [0, -1, 10_001, 2.5, "30", True])
def test_invalid_capacity_is_rejected(service, bad_capacity):
    with pytest.raises(ValueError):
        service.add_event("Career Fair", bad_capacity)


def test_empty_event_title_is_rejected(service):
    with pytest.raises(ValueError, match="must not be empty"):
        service.add_event("   ", 10)


# 8. CLI formatting ---------------------------------------------------------------
def test_format_events_shows_seats_and_full_status(service):
    event = service.add_event("Workshop", 1)
    assert "1 seat(s) left" in format_events([event])
    service.register_student(event.event_id, "Ali")
    assert "FULL" in format_events([event])
    assert format_events([]) == "No events have been added yet."
