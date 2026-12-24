"""Command-line interface for the Campus Event Registration prototype.

The CLI only collects input and prints results. All rules (empty names,
duplicates, capacity, unknown IDs) are checked in ``services.py``, so the
same behaviour is tested without simulating a terminal.
"""

from campus_events.models import Event
from campus_events.services import RegistrationService

MENU = """
Campus Event Registration
1. Add event (administrator)
2. List events
3. Register for an event
4. Cancel a registration
5. Exit
"""


def format_events(events: list[Event]) -> str:
    """Return one readable line per event, or a message if there are none."""
    if not events:
        return "No events have been added yet."
    lines = []
    for event in events:
        status = "FULL" if event.is_full else f"{event.seats_left} seat(s) left"
        lines.append(
            f"[{event.event_id}] {event.title} - "
            f"{len(event.registrations)}/{event.capacity} registered ({status})"
        )
    return "\n".join(lines)


def _read_event_id() -> int:
    """Ask for an event ID and convert it, raising ValueError if not a number."""
    raw = input("Event ID: ").strip()
    try:
        return int(raw)
    except ValueError:
        raise ValueError("Event ID must be a whole number.") from None


def run(service: RegistrationService | None = None) -> None:
    """Run the menu loop until the user chooses Exit.

    Side effects: reads from the terminal and prints feedback. Invalid
    input prints the service's error message and returns to the menu
    instead of crashing.
    """
    service = service or RegistrationService()
    # Two sample events so a first-time user sees something to register for.
    if not service.list_events():
        service.add_event("Python Workshop", 30)
        service.add_event("Career Fair", 100)

    while True:
        print(MENU)
        choice = input("Choose an option (1-5): ").strip()
        try:
            if choice == "1":
                title = input("Event title: ")
                capacity_raw = input("Capacity: ").strip()
                try:
                    capacity = int(capacity_raw)
                except ValueError:
                    raise ValueError("Capacity must be a whole number.") from None
                event = service.add_event(title, capacity)
                print(f"Event added with ID {event.event_id}: {event.title}")
            elif choice == "2":
                print(format_events(service.list_events()))
            elif choice == "3":
                print(format_events(service.list_available_events()))
                event_id = _read_event_id()
                name = input("Student name: ")
                event = service.register_student(event_id, name)
                print(f"Registered for '{event.title}'. "
                      f"{event.seats_left} seat(s) left.")
            elif choice == "4":
                event_id = _read_event_id()
                name = input("Student name: ")
                event = service.cancel_registration(event_id, name)
                print(f"Registration cancelled for '{event.title}'.")
            elif choice == "5":
                print("Goodbye.")
                return
            else:
                print("Please choose a number from 1 to 5.")
        except ValueError as error:
            print(f"Error: {error}")
