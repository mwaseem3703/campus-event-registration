# Task 2 — Design, Design Principle, and AI Code Review

## Structure (separation of responsibilities)

| Module | Responsibility | It does NOT do |
|---|---|---|
| `campus_events/models.py` | The `Event` dataclass: id, title, capacity, registrations, `seats_left`, `is_full`. | No validation rules, no I/O. |
| `campus_events/repository.py` | In-memory storage (`EventRepository`): assigns unique IDs, stores and returns events. | No business rules. |
| `campus_events/services.py` | `RegistrationService`: add/list/register/cancel plus **all** validation (empty names, invalid IDs, duplicates, capacity). | No printing, no `input()`. |
| `campus_events/cli.py` | Menu loop: reads input, calls the service, prints success/error messages. | No rules of its own. |
| `main.py` | Entry point only. | — |
| `tests/` | pytest suite for the service and a scripted CLI smoke test. | — |

Because the rules live in the service, they are tested directly without
simulating a terminal, and the CLI cannot accidentally bypass them.

## Design principle / pattern applied

**Repository pattern + Single Responsibility Principle.** Storage is
hidden behind `EventRepository`; the service depends on that small
interface (`add`, `get`, `all`) instead of a raw dictionary. If the
university later wants a database, only the repository changes — the
service, CLI and tests stay the same. Each module also has one reason to
change: model (data shape), repository (storage), service (rules),
CLI (presentation).

## AI review of the code — one suggestion accepted, one rejected

**Accepted:** "Normalise names before the duplicate check — strip spaces
and compare case-insensitively, otherwise `Ali` and ` ali ` both
register." This was a real defect in the first version. It was accepted,
implemented in `register_student`/`cancel_registration` using
`str.casefold()`, and locked in with
`test_duplicate_with_different_case_and_spaces_is_rejected` and
`test_reregister_after_cancelling`.

**Rejected (modified):** "Replace the in-memory repository with SQLite
now so registrations survive restarts." Rejected for this prototype: the
scenario does not require persistence, and a database would add file
handling, schema and failure modes that the brief does not ask to verify.
The Repository pattern already isolates storage, so SQLite can be added
later by replacing one class. The suggestion was recorded as a future
"Could" instead of implemented.

## Git evidence

The repository history (see `evidence/git-log.txt` and the GitHub commits
page) shows the work in meaningful steps: requirements and model first,
then the service and CLI, then tests and CI, then the defect
demonstration and its fix, then documentation and evidence.
