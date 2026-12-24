# Campus Event Registration

A small command-line prototype for a university: an administrator adds
events, students view available events, register for an event, and cancel
a registration. Invalid input (empty names, unknown event IDs, duplicate
registrations, full events) is rejected with a clear message.

Student: Muhammad Waseem (SP24-BSE-053), COMSATS University Islamabad,
Vehari Campus.

## Run the application

Requires Python 3.13/3.14 (the code also runs on 3.12). No runtime
dependencies — standard library only.

```bash
python main.py
```

Menu: 1) Add event 2) List events 3) Register 4) Cancel 5) Exit.
Two sample events are loaded so the first run is not empty.

## Run the tests

```bash
pip install -r requirements-dev.txt
python -m pytest -v
python -m pytest -q --cov=campus_events --cov-report=term-missing
```

## Project layout

| Path | Purpose |
|---|---|
| `campus_events/models.py` | `Event` dataclass (data only). |
| `campus_events/repository.py` | In-memory storage, unique IDs (Repository pattern). |
| `campus_events/services.py` | `RegistrationService` — all business/validation rules. |
| `campus_events/cli.py` | Menu interface; input/output only. |
| `main.py` | Entry point. |
| `tests/` | pytest suite (normal, boundary and error cases). |
| `docs/` | Requirements, prompt log, design/AI review, defect & coverage, security & AI declaration. |
| `evidence/` | Captured terminal output: CLI demo, passing tests, coverage, defect failing/passing, git log. |
| `.github/workflows/tests.yml` | CI: Python 3.13 + pytest on every push. |

## Assignment map

- Task 1 (requirements, backlog, prompt log): `docs/requirements.md`, `docs/prompt-log.md`
- Task 2 (design, AI review, Git): `campus_events/`, `docs/design-and-ai-review.md`, commit history
- Task 3 (tests, defect, coverage): `tests/`, `docs/defect-and-coverage.md`, `evidence/`
- Task 4 (docs, security, CI, AI declaration): docstrings, `docs/security-and-ai-declaration.md`, `.github/workflows/tests.yml`
