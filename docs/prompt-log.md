# Prompt Log

AI assistant used: Muse (Meta AI), in the student's chat, 24 December 2026.
The brief permits AI as an assistant; every output below was inspected,
run and tested before being kept.

## Prompt 1 — the assignment brief (actual prompt sent by the student)

The student pasted the full assignment instructions into the chat:
"Attempt all four tasks… A university needs a small Campus Event
Registration application. Students should be able to view available
events, register for an event, and cancel a registration. An administrator
should be able to add an event…" (Tasks 1–4, 20 numbered items, as issued.)

## Prompt 2 — where the work should happen (actual follow-up)

The student then said (Roman Urdu, paraphrased in English): "GitHub is
logged in in my browser — do whatever GitHub work is needed there. If
files are needed for VS Code, give them to me, VS Code is available. Tell
me the flow of how the work will be done; I will keep watching and doing
my own work alongside."

## How the AI output was verified, not just accepted

- Requirements were extracted, then each one was checked against the
  scenario text; unsupported suggestions (accounts, payments, database,
  GUI) were rejected — see `docs/requirements.md` section 5.
- The generated code was run: the CLI was exercised end-to-end
  (`evidence/cli-demo.txt`) and the pytest suite was executed
  (`evidence/pytest-passing.txt`), not assumed correct.
- The supplied capacity defect was deliberately introduced, the failing
  test was captured (`evidence/defect-failing.txt`), the code was
  corrected, and the same test was rerun successfully
  (`evidence/defect-passing.txt`).
- Coverage was measured with pytest-cov (`evidence/coverage.txt`) and its
  limits are discussed in `docs/defect-and-coverage.md`.
- The GitHub Actions workflow was checked by real pipeline runs: a
  failing run with the defect present and a passing run after the fix
  (URLs/screenshots in the report).

## AI item rejected or corrected

- **Rejected:** student accounts/passwords + database persistence.
  Reason: no requirement in the scenario; adds credential-storage risk
  and scope. Recorded as "Won't (this release)".
- **Corrected:** an early duplicate check compared names exactly, so
  `"Ali"` and `" ali "` would both register. It was changed to a
  case-insensitive comparison after stripping spaces, with a regression
  test (`test_duplicate_with_different_case_and_spaces_is_rejected`).
