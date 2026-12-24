# Task 4 — Security Review and AI-Use Declaration

## Documentation check (item 16)

Every module, class and public function has a docstring. They were
verified against the code: parameters, return values, the `ValueError`
conditions and side effects (for example, the CLI reading/printing, and
registration mutating the event's list) are stated where they occur.
`README.md` documents how to run the app, run the tests and read the
evidence files.

## Security / risk review (item 17) — risks found and corrections applied

1. **Unsafe / unvalidated input.** A CLI that trusts typed input can store
   empty names, negative or absurd capacities, non-numeric IDs, very long
   strings, or terminal control characters that corrupt output/logs.
   *Corrections:* all input is validated in one place
   (`services._clean_text` and the capacity/ID checks): names and titles
   are stripped, must be non-empty, are length-limited (80/120
   characters), control characters are rejected, capacity must be a whole
   number from 1 to 10,000 (`bool` explicitly rejected), and event IDs
   must be whole numbers that exist. The CLI converts numbers with
   `int()` inside `try/except` and never uses `eval`/`exec`. Tests cover
   each case, including overlong and control-character names.

2. **Excessive permissions / exposed secrets in CI.** A workflow with
   default write permissions, or secrets printed in logs, would put the
   repository at risk. *Corrections:* `.github/workflows/tests.yml`
   declares least-privilege `permissions: contents: read`, uses no
   secrets at all (the tests need none), pins actions to major versions
   (`actions/checkout@v4`, `actions/setup-python@v5`), and installs only
   the two test dependencies from `requirements-dev.txt`. `.gitignore`
   excludes `.env`, virtual environments and coverage output so local
   secrets/artifacts are not committed by accident.

3. **Duplicate / over-capacity registrations (integrity risk).** Checked
   as a data-integrity risk: duplicates are compared case-insensitively
   and the capacity check is `len(registrations) >= capacity`, verified
   by the boundary test and the defect demonstration.

No passwords, tokens or personal data are stored by the application; it
keeps only event titles and the names students type, in memory.

## CI pipeline (items 18–19)

`.github/workflows/tests.yml` runs on every push and pull request: it
checks out the code, installs Python 3.13, installs
`requirements-dev.txt`, and runs `python -m pytest -q`. The pipeline was
demonstrated rejecting the supplied capacity defect (failing run) and
succeeding after the fix (passing run); the run URLs/screenshots are in
the submitted report and the local equivalents are in `evidence/`.

## AI-use declaration (item 20)

I used an AI assistant (Muse) as permitted by the brief: to extract and
structure requirements, draft the modular implementation and tests, help
diagnose the capacity defect, and draft documentation and the CI
workflow. I inspected the output, ran the application and the full test
suite myself, captured the failing and passing evidence, and rejected or
corrected suggestions that did not fit the scenario (accounts/database;
exact-match duplicate check). I can explain the submitted code: the model
holds event data, the repository stores events and assigns IDs, the
service enforces every validation rule, and the CLI only handles input
and output.

**One AI-generated item manually verified:** the GitHub Actions workflow
YAML. I checked it line by line — trigger (`push`/`pull_request`),
least-privilege permissions, Python 3.13 setup, dependency install and
the `pytest` command — and then verified it by real pipeline runs
(failing with the defect, passing after the fix) rather than trusting
that it was correct.
