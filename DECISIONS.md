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
