# Task 1 — Requirements Analysis and Implementation Plan

Scenario: a university needs a small Campus Event Registration application.
Students view available events, register for an event, and cancel a
registration. An administrator adds events. The system validates input,
prevents invalid registrations, and gives clear feedback. A command-line
interface is acceptable.

## 1. Requirements register

| ID | Type | Requirement | Source in scenario |
|---|---|---|---|
| FR-1 | Functional | The system shall let an administrator add an event with a title and a capacity, and shall assign it a unique event ID. | "An administrator should be able to add an event." |
| FR-2 | Functional | The system shall list events with their ID, title, number registered, capacity and seats left. | "Students should be able to view available events." |
| FR-3 | Functional | The system shall register a named student for an existing event that still has a free seat. | "register for an event" |
| FR-4 | Functional | The system shall cancel an existing registration and free the seat. | "cancel a registration" |
| FR-5 | Functional | The system shall reject a registration when the student name is empty, the event ID is invalid or unknown, the student is already registered for that event, or the event is full. | "validate input, prevent invalid registrations" |
| FR-6 | Functional | The system shall show a clear success or error message after every action, without crashing on bad input. | "provide clear feedback" |
| FR-7 | Functional | The system shall distinguish full events from events with seats left when listing availability. | "view **available** events" |
| NFR-1 | Non-functional (quality) | The code shall be modular and readable: data model, storage, business rules and user interface in separate modules with meaningful names and docstrings. | Maintainability; Task 2 design requirement |
| NFR-2 | Non-functional (quality) | Correctness shall be verifiable automatically: an automated pytest suite covering normal, boundary and error cases shall pass locally and in CI on every push. | Tasks 3–4 verification requirement |
| NFR-3 | Non-functional (quality) | The prototype shall run with the Python standard library only (no runtime dependencies, no secrets, no network access). | Small prototype; secure configuration |

Every requirement above was checked back against the scenario. Suggestions
that had no basis in the scenario — user accounts/passwords, payments,
email notifications, a database, a graphical interface — were **not**
added to the register (see the prompt log).

## 2. Two vague requirements rewritten as measurable requirements

**Vague:** "The system should give clear feedback."
**Measurable (FR-6):** For each of the four invalid inputs in FR-5 (empty
name, unknown ID, duplicate, full event), the system raises/prints a
specific message naming the problem, changes no stored data, and returns
to the menu. *Test:* `test_invalid_event_id_is_rejected`,
`test_duplicate_registration_is_rejected`, `test_capacity_limit_is_enforced`
and the scripted CLI test assert the exact message text and that the
program continues.

**Vague:** "The system should prevent invalid registrations."
**Measurable (FR-5):** A registration is accepted only if the name is
non-empty after stripping spaces, the event exists, the same name
(case-insensitive) is not already registered, and the current number of
registrations is strictly less than capacity. In particular, when
registrations already equal capacity, the next registration is rejected
and the count stays equal to capacity. *Test:*
`test_exactly_at_capacity_boundary` registers exactly `capacity`
students, then asserts the next attempt raises `ValueError` and the count
is unchanged.

## 3. Ambiguity found, and clarification

**Ambiguity:** "view available events" can mean (a) list every event, or
(b) list only events that still have seats. If implemented the wrong way,
students would try to register for full events, or full events would
disappear without explanation.

**Clarification question for the client:** "When a student lists events,
should full events be hidden completely, or shown and marked as full?"

**Decision used in this prototype (documented so it can be changed):**
both views exist. `list_events()` shows everything with a `FULL` marker;
`list_available_events()` returns only events with seats left, and the
register flow shows that available list. This satisfies both readings and
is covered by `test_available_events_exclude_full_events`.

A second, smaller ambiguity — is "Ali" the same student as " ali "? — was
resolved by comparing names case-insensitively after stripping spaces.

## 4. Prioritised backlog (MoSCoW)

| Priority | User story | Reason (Must-haves) |
|---|---|---|
| Must | As an administrator, I can add an event with a title and capacity so students have something to register for. | Without events there is nothing to register for; every other story depends on it. |
| Must | As a student, I can view events and seats left so I can choose an event. | Core purpose of the system; also prevents attempts on full events. |
| Must | As a student, I can register for an event with my name. | The central transaction of the scenario. |
| Must | As a student, I can cancel my registration so the seat is freed. | Explicitly required; without it seats are lost forever. |
| Must | As the system, I reject empty names, unknown IDs, duplicates and over-capacity registrations with a clear message. | Explicit validation requirement; protects data integrity. |
| Should | As a student, I see only events with seats left when I start registering. | Improves usability; the full list already works without it. |
| Could | As an administrator, I can see the list of registered students per event. | Useful, but not asked for in the scenario. |
| Won't (this release) | Accounts, passwords, payments, email notifications, database persistence, graphical interface. | Not in the scenario; would add risk and scope to a small prototype. |

## 5. Prompt log and AI item rejected

See `docs/prompt-log.md` for the actual prompts used. One AI-generated
suggestion was **rejected**: adding student accounts with passwords and a
database. The scenario asks for a small prototype with name-based
registration and explicitly allows a CLI; accounts would add credential
storage risk and scope with no requirement behind them. It is recorded as
"Won't (this release)" above instead of being implemented.
