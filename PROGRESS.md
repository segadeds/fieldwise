# Progress

## Week 1 (Module 0) — done
- Read: Guo Ch. 1, PPS Ch. 1. Summary in LEARNING_LOG.md
- Built: repo, uv project, smoke test, CI (green)

## Week 2
- created units.py, streams.py, field.yaml + config.py, Field overview page, deployed the app at
 https://fieldwise-twin.streamlit.app/

## Week 3 (Module 1)
- Done:
  - Read McCain Ch. 5 and Ch. 8, Guo (2nd ed., 2017) Ch. 2.1–2.2. Summary in LEARNING_LOG.md (sections 9–13).
  - Fieldwise bubble point: 2,798 psia (Standing) → reservoir undersaturated. Recorded in D-005.
  - W-6: 1,200 scf/STB treated as producing GOR (local gas cap); Rs = 600. Settles D-003 note.
  - pvt/black_oil.py: oil gravity, pb, Rs, Bo (below and above pb), oil density.
- What broke:
  - Undersaturated Bo gave a wrong number below pb. Added a ValueError guard.
  - CI went red twice from ruff style errors. Now run `uv run ruff check .` before pushing.
- What I learned:
  -check learning log

## Week 4 (Module 1)
- Done:
  - Read Guo (2nd ed.) 2.2.4–2.2.5 and McCain Ch. 11 (Bo above pb, co, viscosity). Summary in LEARNING_LOG.md sections 14–19.
  - pvt/black_oil.py: dead, saturated and undersaturated oil viscosity (Standing, Guo Eqs. 2.8–2.16), with range warnings.
  - Tests match Guo Example 2.1 (Table 2.1) and McCain Example 11-12. 64 tests passing.
  - D-006: viscosity correlation choice; co is an input (assumed 1e-5 1/psi).
- What broke:
  - Dead-oil viscosity gave 3,022 cp (brackets, and * instead of **).
  - Saturated viscosity crashed: missing * before a bracket.
  - Hand calc: sign error in a gave μob > μod. The "what do I expect?" check would have caught it.
  - Warnings used print, so tests couldn't catch them. Switched to warnings.warn.
- What I learned:
  - Tests first: write the expected hand values before the code.
- Open:
  - Read Fieldwise co from McCain Fig. 11-11 (replace the 1e-5 assumption).
