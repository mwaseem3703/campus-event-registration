# Task 3 — Debugging, Automated Testing, and Quality Assurance

## Test suite (item 11)

`tests/test_registration.py` and `tests/test_cli.py` contain 26 tests
(including parametrised cases), covering every area named in the brief:

- event creation and listing, including available-vs-full listing;
- successful registration (with name stripping);
- duplicate registration, including different case/spaces;
- invalid event ID (unknown ID and non-numeric ID);
- capacity limit, including the exactly-at-capacity boundary;
- cancellation, cancellation of a non-registered student, and
  re-registering after cancelling;
- empty/invalid names, overlong and control-character names, invalid
  capacities (0, negative, too large, float, string, `bool`), empty title;
- CLI formatting and a scripted end-to-end menu test.

Captured passing output: `evidence/pytest-passing.txt` (26 passed).

## Defect demonstration (item 12) — supplied capacity defect

The supplied defect was introduced deliberately: the capacity check in
`RegistrationService.register_student` was changed from

```python
if len(event.registrations) >= event.capacity:   # correct
```

to

```python
if len(event.registrations) > event.capacity:    # defect
```

With `>`, when registrations already **equal** capacity the check is
false, so one extra student is wrongly accepted and the event ends up
over capacity. The boundary test `test_exactly_at_capacity_boundary`
(capacity 2, register two students, assert the third is rejected) fails
against the defective code — captured in `evidence/defect-failing.txt`.
The check was then corrected back to `>=` and the same test passes —
captured in `evidence/defect-passing.txt`. The same defective commit was
pushed to GitHub so the CI pipeline rejected it, and the fix commit made
the pipeline pass (item 19).

## AI diagnosis and verification (item 13)

The AI assistant's initial diagnosis was: "This is an off-by-one error in
the capacity comparison. With `>` the rejection only happens after the
event is already over capacity; it must be `>=` so rejection happens as
soon as registrations reach capacity."

Verification by inspection and test results: reading
`register_student` confirmed the comparison was the only capacity check;
the failing test showed the third registration being accepted at
capacity 2 (registrations became 3), which matches the diagnosis exactly
and no other explanation (the duplicate and ID checks were not involved,
as all three names and the ID were valid). After changing `>` back to
`>=`, the same test passed and the full suite stayed green. The
diagnosis was therefore correct.

## Coverage / quality result (item 14)

`python -m pytest -q --cov=campus_events --cov-report=term-missing`
reports **100% line coverage** of the `campus_events` package
(138 statements, 0 missed) with all 26 tests passing. Full output:
`evidence/coverage.txt`.

What the metric alone does **not** prove: line coverage only shows every
line ran at least once; it does not prove the results were correct. For
example, if `seats_left` returned the wrong number, or the duplicate
check compared the wrong field, coverage could still be 100% while the
behaviour was wrong — only the assertions in the tests check behaviour.
It also says nothing about cases with no test at all, such as two
students registering at exactly the same moment (concurrency), very
large numbers of events (performance), or data surviving a restart
(persistence, out of scope for this prototype).

## Boundary case the first suite could miss (item 15)

The first version of the suite tested duplicates with the identical
string (`"Ali"` twice) and capacity with a single-seat event. It could
miss: (a) duplicates that differ only in case or surrounding spaces, and
(b) the exact boundary where registrations equal capacity — which is
precisely where the supplied defect hides. Added tests:
`test_duplicate_with_different_case_and_spaces_is_rejected`,
`test_exactly_at_capacity_boundary`, `test_reregister_after_cancelling`,
plus overlong/control-character name tests. Updated result: 26 passed,
100% coverage (`evidence/pytest-passing.txt`, `evidence/coverage.txt`).
