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
