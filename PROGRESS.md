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

## Week 5 (Module 1) — Module 1 gate passed
- Done:
  - Read McCain Ch. 6 and Guo (2nd ed.) sections 2.3–2.4 (gas and produced water). Summary in LEARNING_LOG.md sections 20–29.
  - Fieldwise gas at 4,000 psia, 200 °F: z = 0.886 (Brill-Beggs), 0.899 (Hall-Yarborough), 0.88 (Standing-Katz chart). Gas expands about 27 times from reservoir to separator.
  - pvt/gas.py: pseudo-criticals, z (Brill-Beggs), Bg, gas density, gas viscosity (Carr-Kobayashi-Burrows with Dempsey).
  - pvt/water.py: water density and viscosity; Bw assumed 1.0.
  - Tests match Guo Table 2.4 (z), Table 2.3 (gas viscosity) and Table 2.5 (gas density). 85 tests passing.
  - D-007: Brill-Beggs for z (no iteration; Guo, not DAK). Fieldwise gas assumed sweet.
  - D-008: water from Guo Eqs. 2.69–2.70; salinity assumed 3 %; Bw assumed 1.0.
  - Fluid lab page live: sliders, Rs/Bo/μo/z against pressure with pb marked, table at reservoir and separator, validity warnings.
  - D-009: Module 1 gate passed. Lists which correlations have a book check and which Guo gives no example for.
- What broke:
  - Hall-Yarborough spreadsheet kept an old Y (macro didn't run), giving z = 2.4 and 0.09.
  - Low-pressure solve stopped early: f(Y) looked small but was 7 % of A × ppr.
  - Used psig instead of psia for separator gas density.
  - mu_g_cp had no return, so it returned None.
- What I learned:
  - A solver can finish and still be wrong. Check f(Y) against the size of the terms.
  - Book examples can be wrong: Guo Table 2.4's Tpr doesn't match its stated temperature.
  - Correlations vs lab: for Guo Example 2.1's oil, Standing's pb is 2,215 psia against a lab value of 2,745 psia.
- Open:
  - Read Fieldwise co from McCain Fig. 11-11 (still the 1e-5 assumption).
  - Separator temperature is not in field.yaml; the Fluid lab separator row uses reservoir temperature.
  - Standing functions (pb, Rs, Bo, oil density) don't warn outside their validity range yet.

## Week 6 (Module 2)
- Done:
  - Read Guo (2nd ed.) Ch. 3, sections 3.1–3.8 (flow regimes, PI, Vogel,
    composite and future IPR). Summary in LEARNING_LOG.md sections 30–40.
  - wells/inflow.py: straight-line IPR, composite IPR, PI from a test point.
  - tests/test_inflow.py: Fieldwise values, round trip, continuity at pb,
    errors. 110 tests passing.
  - Well performance page: IPR per well, bubble point marked, p_res slider.
- What broke:
  - pi_from_test used p_res vs pb to pick the formula, not pwf_test vs pb,
    so below-pb tests gave the wrong PI (1.90 instead of 2.0). The round-trip
    test caught it.
- What I learned:
  - Lower p_res shortens the straight part of the IPR but doesn't change its
    slope; the Vogel part keeps its shape and the curve shifts left.
- Open:
  - Plain Vogel (p_res below pb) not coded yet; inflow raises an error.
  - Skin shown on the page but not used in the calculation yet.

## Next
- Week 7 (Module 2): PPS Ch. 3 (Vogel) and Ch. 6 (skin).
