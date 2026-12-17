# Decisions

## D-001 Units
- oilfield units are used for this project: psi, °F, ft, bbl, STB/d, scf, cp.
- standard pressure and temperature conditions for this project are 14.696psia and 60F
- atmospheric pressure assumed for psig → psia is psia = psig + 14.696

## D-002 Steady state first
- a model with time is much harder to check. Building the steady-state field first means each piece (fluid, well, facility) is tested against a book example before time is added on top. Then, if something looks wrong in Module 4, you know the physics underneath was already right.

## D-003 
-The field values are fictional teaching values, not real data
-datum depth 9,000 ft; 4,000 ÷ 9,000 = 0.44 psi/ft, normal pressure
-temperature check: ~80 °F + 1.3 °F/100 ft × 9,000 ft ≈ 197 °F, so 200 °F fits
-the PI already includes skin (measured from a well test)
-W-6's high GOR assumes a small local gas cap. Not consistent with a fully undersaturated reservoir;    revisit in Module 1
-skin is limited to −7 or more: negative skin is allowed because a stimulated well flows better than an undamaged one, but values below about −7 aren't realistic

## D-004: 
Field extended to 7 wells. W-7 is a sand-prone well. Because of this, the plan's "six wells" checks become "seven wells".

## D-005: Fieldwise bubble point and W-6's gas

- Bubble point: pb = 2,798 psia (Standing, Guo Ch. 2), using Rsb = 600 scf/STB,
  gas_sg = 0.75, API = 32, T = 200 °F.
- pb < p_res (4,000 psia), so the reservoir is undersaturated: no free gas at the start.
- W-6: if its 1,200 scf/STB were all dissolved gas, pb would be 4,974 psia, above
  p_res. That can't be true in the same reservoir.
- So W-6's 1,200 is its PRODUCING GOR. Its oil is the same as the rest of the field
  (Rs = 600); the extra gas is free gas from a small local gas cap at the crest.
- PVT for W-6 uses Rs = 600. The 1,200 is used only for gas rates (Modules 2–3).
- Settles the D-003 "revisit in Module 1" note. The gas cap stays a flagged teaching
  assumption (not strictly in equilibrium with undersaturated oil).

## D-006: Oil viscosity and compressibility

- Oil viscosity: the equations in Guo (2nd ed., 2017), Ch. 2, Eqs. 2.8–2.16, which are
  Standing's curve fits to Beal's data (dead and undersaturated oil) and Chew & Connally's
  data (saturated oil). See LEARNING_LOG.md sections 15–17.
- Why: the tests reproduce Guo's Example Problem 2.1 (Table 2.1, p. 23), so the code must
  use the same equations as the book. The code matches Table 2.1 to 4 significant figures.
- Differs from the plan, which lists Beggs-Robinson and Vasquez-Beggs. McCain Ch. 11
  (2nd ed.) gives viscosity as charts (Figs. 11-13 to 11-15), not those equations. The
  charts are a rough cross-check only (LEARNING_LOG.md section 18.5).
- Dead-oil viscosity is always evaluated at reservoir temperature (200 °F), not 60 °F.
- Oil compressibility: co is an INPUT, not calculated. Neither Guo (definition only,
  Eq. 2.17) nor McCain (chart, Fig. 11-11) gives an equation for it.
- Bo above Pb: McCain Eq. 11-6, Bo = Bob * exp(co * (pb - p)), with co constant between pb
  and p (one average value, read at the middle pressure, as in McCain Example 11-16).
- Fieldwise co = 1e-5 1/psi is an ASSUMED typical value until it is read from McCain
  Fig. 11-11 (Rs 600, gas_sg 0.75, API 32, T 200 °F, p ≈ 3,400 psia).

## D-007: Gas z-factor

- z: Brill and Beggs, from Guo (2nd ed., 2017), Ch. 2, Eqs. 2.45–2.51, p. 28. See
  LEARNING_LOG.md section 23.2.
- Pseudo-criticals: from gas gravity (LEARNING_LOG.md section 21). Fieldwise gas is
  assumed SWEET (no N2, CO2 or H2S), so no Wichert-Aziz correction is applied.
- Why Brill-Beggs:
  - It gives z directly, with no iteration. Nothing can stop early or return an unsolved
    answer.
  - For Fieldwise it agrees with Hall-Yarborough and the Standing-Katz chart to within
    about 0.02. At 4,000 psia and 200 °F: Brill-Beggs 0.886, Hall-Yarborough 0.899,
    chart 0.88. At the separator (164.7 psia): both about 0.98.
  - It is in Guo, so the tests can reproduce Guo's Example Problem 2.4 (Table 2.4).
- Differs from the plan, which lists Dranchuk-Abou-Kassem. Guo gives Brill-Beggs and
  Hall-Yarborough, not DAK.
- Validity (commonly quoted; Guo gives none): Tpr 1.2–2.4, ppr up to about 13.
  Fieldwise: Tpr = 1.645 at 200 °F, ppr = 0.25 (separator) to 6.0 (reservoir). Inside.
  The code warns outside this range, and raises an error for Tpr <= 0.92, where the
  square root in A fails.
- Hall-Yarborough is not coded for now. It stays a cross-check (LEARNING_LOG.md
  section 23.3).

## D-008: Produced water properties

- Density: Guo (2nd ed., 2017), Ch. 2, Eq. 2.69, rho_w = 62.4 + 0.48 * Cs (lbm/ft3, standard
  conditions; Cs = total dissolved solids in %).
- Viscosity: Guo Eq. 2.70, mu_w = 70.42 / t (cp, t in °F). Rough: ignores salinity and pressure.
- Fieldwise salinity: Cs = 3 % (30,000 ppm). An ASSUMED typical brine value (fictional field).
  Gives rho_w = 63.84 lbm/ft3.
- Bw: an ASSUMED input, Bw = 1.0 rb/STB (same approach as co in D-006). Guo gives only the
  definition (Eq. 2.71) and says Bw is "very close to one". McCain Ch. 16's correlation gives
  about 1.03 at 4,000 psia and 200 °F, so the assumption is about 3 % low.
- Guo gives no validity ranges and no worked example for water, so the tests check the
  equations against known values instead of a book example.

## D-009: Module 1 gate (book checks)

Gate: "every correlation matches its worked example within a stated tolerance, and the
Fieldwise bubble point is recorded in DECISIONS.md." Checked on 17 Dec 2026, 85 tests passing.

- Book checks in the tests:
  - Oil gravity, oil density, dead/saturated/undersaturated oil viscosity: Guo Example 2.1,
    Table 2.1 (rel 1e-3).
  - Bo above pb: McCain Example 11-12 (rel 1e-3).
  - z (Brill-Beggs): Guo Table 2.4 (rel 2e-3; the table rounds ppr and Tpr).
  - Gas viscosity (mu1 and Dempsey): Guo Table 2.3 (rel 1e-3 and 5e-3).
  - Gas density: Guo Table 2.5 (rel 1e-3).
- No worked example in Guo Ch. 2, so checked against Fieldwise values only:
  - Standing pb, Rs, Bo below pb. Example 2.1's pb (2,745 psia) is given lab data; Standing
    gives 2,215 psia for that oil (about 19 % lower), so it can't be a test.
  - Pseudo-criticals from gas gravity (Eqs. 2.22-2.23) and Bg (Eq. 2.62).
  - Water density and viscosity (D-008).
- Fieldwise bubble point: recorded in D-005 (2,798 psia).
- Book slips found: Table 2.4's Tpr (1.95) doesn't match its 180 °F input (gives 1.85);
  Table 2.5's inputs don't match the text of Example 2.5.
- Result: gate passed. Module 2 can start.
- Still open (not part of the gate): the Standing functions list their validity range in
  the module docstring but don't warn; co is still the assumed 1e-5 1/psi.
