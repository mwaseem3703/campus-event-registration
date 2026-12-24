"""Smoke test for the interactive menu, using scripted keyboard input."""

from campus_events.cli import run
from campus_events.services import RegistrationService


def test_menu_add_register_cancel_and_errors(monkeypatch, capsys):
    answers = iter([
        "2",                 # list the two sample events
        "1", "Hackathon", "2",   # administrator adds an event (ID 3)
        "3", "3", "Ali",         # register Ali for it
        "3", "999", "Ayesha",    # invalid event ID -> clear error, no crash
        "3", "abc",              # non-numeric event ID -> clear error
        "4", "3", "Ali",         # cancel Ali's registration
        "1", "Bad Event", "abc", # non-numeric capacity -> clear error
        "9",                     # invalid menu choice
        "5",                     # exit
    ])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))

    run(RegistrationService())

    output = capsys.readouterr().out
    assert "Python Workshop" in output
    assert "Event added with ID 3: Hackathon" in output
    assert "Registered for 'Hackathon'" in output
    assert "No event exists with ID 999" in output
    assert "Event ID must be a whole number" in output
    assert "Registration cancelled for 'Hackathon'" in output
    assert "Capacity must be a whole number" in output
    assert "Please choose a number from 1 to 5" in output
    assert "Goodbye." in output
