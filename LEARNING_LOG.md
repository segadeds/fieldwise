# FIELDWISE Learning Log

## Week 1: How an oil field produces

**Source:** Guo, Lyons & Ghalambor, *Petroleum Production Engineering* (1st ed., 2007), Ch. 1, sections 1.1–1.9, and Economides et al., *Petroleum Production Systems* (2nd ed.), Ch. 1. Confirm the chapter numbers against your editions.
**Status:** Learning exercise only. The FIELDWISE twin is not a design tool.

---

## 1. The big picture

A production engineer's job is to get as much oil and gas out as possible, at a reasonable cost.

The fluid follows this path:

**Reservoir → Well → Wellhead → Gathering → Separator → Export**

Each step changes the pressure, temperature or composition of the fluid. The twin will model these steps one at a time.

---

## 2. Reservoir

A reservoir is rock that holds hydrocarbons (HC) and lets them flow. Sandstone and carbonates often do both. Shale has some porosity, so it can hold oil, but its permeability is very low, so the oil cannot flow out easily.

**How we find it:** well logs and seismic surveys give clues about likely zones before drilling. Logs are clues, not proof.
- **Resistivity log:** salty water conducts electricity well, so it reads low resistivity. Hydrocarbons read high resistivity. Fresh water also reads high, so a high reading is not always HC.
- **SP (spontaneous potential) log:** it deflects from the shale baseline when it passes permeable rock like sandstone. It shows where fluid can flow, not whether that fluid is HC.

**Five things to know about any reservoir:**

| Term | Plain meaning | Typical unit |
|---|---|---|
| Porosity (φ) | Share of the rock that is empty space (pores). The pores can hold oil, gas or water. | fraction (0 to 1) or % |
| Permeability (k) | How easily fluid flows through the pores. High porosity does not guarantee high permeability. | md (millidarcy) |
| Thickness / pay height (h) | How thick the productive rock is. | ft |
| Saturation (S) | Share of the pore space filled by each fluid. | fraction |
| Areal extent (A) | How much ground area the reservoir covers. | acres |

**Saturation:** Pores usually hold more than one fluid. Saturations add up to 1: `So + Sw + Sg = 1` (oil, water, gas). Knowing the saturation before development tells you how much of the pore space is actually oil.

**Two kinds of water:**
- **Connate water** was trapped in the pores when the rock formed. It sits with the oil in the same reservoir and mostly cannot be produced.
- **An aquifer** is a large, separate body of water-filled rock next to the reservoir. It can push oil toward the wells (water drive).

**Original oil in place:** area is one input. You need all of these together:

```
N_stb = 7758 * A_acres * h_ft * phi * (1 - Sw) / Bo_rb_per_stb
```

- 7758 converts acre-ft to barrels.
- `Bo` is the oil formation volume factor: reservoir barrels per stock-tank barrel (oil shrinks as it comes to the surface).
- **Assumption:** the reservoir is a simple block with uniform properties. Real reservoirs are not.

---

## 3. Well

Wells are drilled down to the reservoir depth. They can be vertical or horizontal, and a field can have many.

- **Casing:** steel pipe cemented into the hole. It is run in stages and each stage supports the next.
- **Intermediate string:** optional. Only needed when extra formations must be protected or isolated.
- **Production casing and tubing:** the last stage, which reaches the reservoir. The fluid flows up the tubing.

**Completion types:** open hole, slotted liner, gravel pack, and cemented casing with perforations.

---

## 4. Well productivity

The productivity index (J) tells you how much a well produces for each psi of pressure drop.

```
J = q / (P - Pwf)
```

| Symbol | Meaning | Unit |
|---|---|---|
| J | productivity index | STB/D/psi |
| q | flow rate | STB/D |
| P | average reservoir pressure | psi |
| Pwf | flowing bottomhole pressure | psi |
| P − Pwf | drawdown | psi |

J belongs to the reservoir and the well. It depends on things like permeability (k) and pay height (h). Lowering Pwf makes the drawdown bigger, so the **rate q goes up**, but J stays the same. What production engineers optimise is the rate, by managing Pwf.

**J is constant only when:**
- One fluid phase is flowing (no free gas).
- Flow has settled (pseudo-steady state).
- Pwf stays **above** the bubble point.

Below the bubble point the line curves, so you use an IPR curve instead (for example Vogel).

Reservoir pressure is roughly constant only over short times. It falls as the field is depleted, unless water or gas injection supports it.

**Bubble point:**
- Above the bubble point, all the gas is dissolved in the oil. The oil is *undersaturated*.
- Below it, gas comes out of the oil. There is free gas in the reservoir and the oil is *saturated*.

**GOR (gas-oil ratio, in scf/STB) by fluid type:**
- Gas wells: above 100,000 scf/STB
- Condensate wells: 5,000 to 100,000 scf/STB
- Oil wells: below 5,000 scf/STB

These cut-offs are rules of thumb and differ between books. Fluids are also classed by more than GOR. Check the table in your book and note the page.

---

## 5. Wellhead

The wellhead holds the valves that control flow. This is a concept summary; real sites follow their own written procedures and permits to work.

Flow path through the tree: **master valve → wing valve → choke → flowline**.

- **Master valve:** isolates the well from the surface.
  - To open: check that the downstream valves are open. Open the master valve a little and wait until the hissing stops, which means the pressure has equalised. Then open it fully.
  - Shut down in the opposite order.
- **Swab valve:** at the top of the tree. It gives a straight path down into the well for wireline or coiled-tubing work (for example fishing).
- **Needle valve:** a small valve where a pressure gauge is connected, used to read or bleed pressure.
- **Wing / flow valve:** on the side of the tree. The flow leaves the tree here and then passes through the choke, which sits just after it.

---

## 6. Choke

The choke is a narrow opening that limits flow and sets the rate.

- **Size:** given in 64ths of an inch. A "32/64" choke is 0.5 in.
- **Where:** at the surface, or at the bottom of the well (bottomhole).

A choke raises Pwf, so the drawdown gets smaller and the rate goes down. Chokes are used to *control* the rate and to protect the well, for example to limit sand production or water coning.

A bottomhole choke moves the pressure drop and the cooling down into the warm part of the well, which lowers the hydrate risk at surface. Its drawback is that it is hard to change, so the surface choke is the usual choice.

**Why the heater goes on first:** when gas expands across the choke, it gets cold (Joule-Thomson cooling). Cold gas with water under pressure can form **hydrates**, ice-like solids that block the line. Oil can also drop **wax** when it cools. The heater, upstream of the choke, keeps the fluid warm enough to avoid both.

---

## 7. Gathering, separator, export

After the choke, the fluid goes through the inlet manifold, the separator and other equipment. They process and handle the fluids before export.

---

## 8. The production system as one pressure chain (Guo Ch. 1)

### 8.1 The pressure chain

```
Reservoir pressure (P) → Bottomhole pressure (Pwf) → Wellhead pressure (Pwh) → Separator pressure (Psep)
   highest                                                                          lowest
```

**Why the oil flows at all:** fluid always moves from high pressure to low pressure. The reservoir pressure is the "push", and the separator pressure is the "back-pressure" at the end of the line. The total pressure available to move the oil is **P − Psep**.

**What sets the rate:** every part of the system uses up some of that pressure. The well settles at the one rate where all the pressure drops added together equal exactly P − Psep. If you change any one part (a bigger choke, a lower separator pressure, damaged rock), the rate moves to a new balance. This is the idea behind nodal analysis (Module 2) and the network solve (Module 3).

### 8.2 Where the pressure gets used up

| Part | What causes the pressure drop |
|---|---|
| Reservoir rock and near-wellbore | Friction as fluid squeezes through the pores toward the well. Damage near the well (skin) adds extra loss. |
| Tubing | Mostly the **weight of the fluid column** that must be lifted to surface, plus friction against the pipe wall. In oil wells the weight part is usually the bigger one. |
| Choke | A deliberate, sharp drop through a small opening, used to control the rate. |
| Flowline to the separator | Friction along the pipe, plus any uphill sections. |

### 8.3 Units (Guo section 1.9)

Production engineering mostly uses **oilfield (US) units**: psi, °F, ft, bbl, STB/d, scf, cp. The textbook correlations are published in these units, so FIELDWISE uses them too, with the unit in every variable name.

| Item | Meaning | Why it matters |
|---|---|---|
| **psia vs psig** | psia is absolute pressure (measured from vacuum). psig is gauge pressure (measured from the atmosphere). `psia = psig + 14.696` | Correlations need **psia**. A gauge reads psig. Mixing them gives about a 15 psi error, which is large at low pressures such as separators. |
| **°F vs °R** | °R (Rankine) is absolute temperature. `°R = °F + 459.67` | Gas equations (PV = ZnRT) need absolute temperature. Using °F in them gives wrong answers. |
| **Standard conditions** | 14.696 psia and 60 °F | A "stock-tank barrel" or "standard cubic foot" only means something at a stated pressure and temperature, because gas volume changes with both. |

**Assumptions to remember:**
- `psia = psig + 14.696` uses standard atmospheric pressure. Real atmospheric pressure varies a little with elevation and weather.
- Some regions and contracts use 14.65 or 14.73 psia as the standard pressure. Always check which one a data source uses.


---

## Week 3: Fluid types and black-oil properties (Module 1)

**Source:** McCain, *The Properties of Petroleum Fluids* (2nd ed.), Ch. 5 (the five reservoir fluids) and Ch. 8 (black oils: definitions); Guo Ch. 2, sections 2.1–2.2. Confirm the chapter numbers against your editions.
**Status:** Learning exercise only. The FIELDWISE twin is not a design tool.

---

## 9. The five reservoir fluids (McCain Ch. 5)

Five types of fluid can be found in hydrocarbon reservoirs:

1. Black oil
2. Volatile oil
3. Retrograde gas
4. Wet gas
5. Dry gas

**FIELDWISE focus:** black oil only. It is the fluid the fictional field is based on, and it is what this learning plan needs.

---

## 10. Black oil

Black oil is also called **low-shrinkage oil**. It is mainly made of heavier hydrocarbons (C7+). When the lighter components come out of solution, most of the oil's volume is still kept, so it does not shrink much.

**Rules of thumb for black oil:**

| Property | Typical value | Unit |
|---|---|---|
| Initial producing GOR | below 2,000 | scf/STB |
| Stock-tank API gravity | below 45 | °API |
| Bo | below 2.0 | rb/STB |

These cut-offs are rules of thumb, not hard limits.

---

## 11. Key terms

### 11.1 Bubble point (Pb)

The bubble point is the pressure at which gas dissolved in the reservoir oil starts to come out of solution as pressure falls at reservoir temperature.
- Above Pb, the oil is **undersaturated** (all the gas is dissolved).
- At and below Pb, the oil is **saturated** (free gas appears).

Unit: psia.

### 11.2 Solution gas-oil ratio (Rs)

Rs is the volume of gas dissolved in the oil, per stock-tank barrel. Unit: scf/STB.
- **Above Pb, Rs is constant.** All the gas the oil has is already dissolved, so raising the pressure has no extra gas to put into solution.
- **Below Pb, Rs falls.** As pressure drops, some of the gas comes out of solution.

### 11.3 Oil formation volume factor (Bo)

Bo is the volume of oil at reservoir conditions needed to make 1 stock-tank barrel. Unit: rb/STB.
- **Bo is usually greater than 1** because the oil loses its dissolved gas and shrinks on the way to the stock tank.
- **For black oils, Bo is below 2 rb/STB.**
- **Bo is largest at Pb.** At Pb the oil holds all its gas (the most it ever holds), and it is at the lowest pressure it can be while still holding that gas, so it is compressed the least.
  - Above Pb, rising pressure squeezes the oil, so Bo falls slightly (oil compressibility).
  - Below Pb, gas leaves the oil, so the oil shrinks and Bo falls.

---

## 12. Equations

```
Rs_scf_per_stb = V_gas_liberated_scf / V_oil_stock_tank_stb
Bo_rb_per_stb  = V_oil_reservoir_rb  / V_oil_stock_tank_stb
```

- **Rs vs producing GOR:** the first equation is the definition of solution GOR (Rs), meaning the gas that was dissolved in the oil. The *producing* GOR measured at the separator can be higher than Rs below Pb, because free gas in the reservoir also flows to the well.
- Both ratios use stock-tank (standard) conditions: 14.696 psia and 60 °F (see section 8.3).

---

## 13. Correlations for estimating Rs and Bo (Standing)

**Source:** Guo Ch. 2 (Standing's correlations). Confirm the equation numbers against your edition.

When there is no lab PVT report, Rs and Bo are estimated from field data with **correlations**: equations fitted to measured oil samples. Standing's are the classic ones for black oil.

### 13.1 Solution GOR (Rs)

```
Rs_scf_per_stb = gamma_g * [ (p_psia / 18) * 10**(0.0125 * API) / 10**(0.00091 * t_degF) ] ** 1.2048
```

### 13.2 Oil formation volume factor (Bo)

```
Bo_rb_per_stb = 0.9759 + 0.00012 * [ Rs_scf_per_stb * sqrt(gamma_g / gamma_o) + 1.25 * t_degF ] ** 1.2
```

### 13.3 Inputs

| Symbol | Meaning | Unit |
|---|---|---|
| p | pressure | psia |
| t | temperature | °F |
| API | stock-tank oil gravity | °API |
| γg (gamma_g) | gas specific gravity | air = 1 |
| γo (gamma_o) | oil specific gravity, `141.5 / (131.5 + API)` | water = 1 |
| Rs | solution gas-oil ratio | scf/STB |

### 13.4 Assumptions and validity range

Guo gives the equations without their limits. The ranges below are the ones commonly
quoted for Standing's original (1947) data set. If your copy of McCain Ch. 11 lists
them, note the page here.

Assumptions:
- Built from California crude oils. Other oils may differ.
- Both equations apply only AT OR BELOW Pb.
  - Above Pb, Rs stays at Rsb (600 scf/STB for Fieldwise); do not use 13.1.
  - Above Pb, Bo needs the undersaturated equation (oil compressibility, section 18), not 13.2.
- gamma_g is the separator gas gravity.
- t is in °F, NOT °R. (Easy mistake: gas equations use °R, this one doesn't.)

Validity range (inputs Standing's data covered):
| Input   | Range           | Fieldwise   | Inside? |
|---------|-----------------|-------------|---------|
| p       | 130–7,000 psia  | up to 4,000 | yes     |
| t       | 100–258 °F      | 200         | yes     |
| Rs      | 20–1,425 scf/STB| 600         | yes     |
| API     | 16.5–63.8       | 32          | yes     |
| gamma_g | 0.59–0.95       | 0.75        | yes     |

---

## Week 4: Oil viscosity and compressibility (Module 1)

**Source:** Guo, Lyons & Ghalambor, *Petroleum Production Engineering* (2nd ed., 2017), Ch. 2: section 2.2.4 (oil viscosity, Eqs. 2.8–2.16, p. 21), section 2.2.5 (oil compressibility, Eq. 2.17, p. 22), Example Problem 2.1 and Table 2.1 (p. 23). McCain, *The Properties of Petroleum Fluids* (2nd ed.), Ch. 11, pp. 321–333: Bo above Pb (Eq. 11-6), co chart (Fig. 11-11), viscosity charts (Figs. 11-13 to 11-15).
**Status:** Learning exercise only. The FIELDWISE twin is not a design tool.
**Choice of equations:** see DECISIONS.md D-006.

---

## 14. Why correlations again

When there is no lab study of the reservoir fluid, correlations are used to estimate the properties we need. Last week, Standing's correlations gave Rs, Pb and Bo (section 13). This week's properties are **viscosity** and **oil compressibility**.

**Viscosity (μ)** is a fluid's resistance to flow. Unit: **cp** (centipoise). Water at room temperature is about 1 cp.

Why it matters for the twin: viscosity sits inside the inflow equation (higher μ means a lower productivity index) and the tubing friction calculation (Module 2).

Reservoir oil has three viscosity values, depending on the pressure. FIELDWISE uses the equations Guo gives in Ch. 2. These are **Standing's curve fits to other people's data**: Beal's data for dead and undersaturated oil, and Chew & Connally's data for saturated oil. So they come from different data sets than Standing's Rs and Bo in section 13, and each has its own validity range (section 19).

| Viscosity | Condition | Data behind the equation | Equation |
|---|---|---|---|
| Dead oil, μod | Gas-free oil at **reservoir temperature** | Beal | Section 15 |
| Saturated (bubble point), μob | p = Pb (oil holding all its gas) | Chew & Connally | Section 16 |
| Undersaturated, μo | p > Pb | Beal | Section 17 |

The three build on each other: μod → μob → μo.

---

## 15. Dead oil viscosity (μod)

Dead oil is oil with **all its dissolved gas removed**, like stock-tank oil. But μod is evaluated at **reservoir temperature** (200 °F for Fieldwise), not at stock-tank temperature (60 °F). It is the starting point for the live-oil viscosities, which are all at reservoir temperature. It depends only on temperature and oil gravity.

**Standing's fit to Beal's data (Guo Eqs. 2.8–2.9):**

```
A_exp    = 10 ** (0.43 + 8.33 / API_deg)
mu_od_cp = (0.32 + 1.8e7 / API_deg**4.53) * (360 / (t_degF + 200)) ** A_exp
```

- t is in **°F**, not °R.
- **Use t_res (200 °F), not 60 °F.** At 60 °F, 360 / (t + 200) is larger than 1, and raising it to the power A_exp makes μod far too high.
- Hotter oil → lower μod. Lighter oil (higher API) → lower μod.
- `A_exp` here is not the same A as in any other section. Keep the names separate in code.

---

## 16. Saturated (bubble point) viscosity (μob)

Bubble point viscosity is the viscosity of the oil at its bubble point, when it holds all of its dissolved gas. The dissolved gas thins the oil, so **μob is lower than μod**.

**Standing's fit to Chew & Connally's data (Guo Eqs. 2.10–2.15):**

```
a = Rs_scf_per_stb * (2.2e-7 * Rs_scf_per_stb - 7.4e-4)

c = 8.62e-5 * Rs_scf_per_stb
d = 1.10e-3 * Rs_scf_per_stb
e = 3.74e-3 * Rs_scf_per_stb

b = 0.68 / 10**c + 0.25 / 10**d + 0.062 / 10**e

mu_ob_cp = 10**a * mu_od_cp ** b
```

- Rs here is the solution GOR **at the bubble point (Rsb)**: 600 scf/STB for Fieldwise.
- With Rs = 0 (no gas), a = 0 and b = 0.992, so μob ≈ μod. That is a useful check for your code.
- The same equations also give saturated viscosity below Pb, if you use the Rs at that pressure.

---

## 17. Undersaturated viscosity (μo)

Undersaturated viscosity is the viscosity when the oil is **above** its bubble point pressure. It is **higher than μob** and rises with pressure. There is no more gas to dissolve, so the extra pressure only compresses the liquid, which raises its viscosity.

So viscosity is **lowest at Pb**, the opposite of Bo, which is highest at Pb (section 11.3).

**Standing's fit to Beal's data (Guo Eq. 2.16):**

```
mu_o_cp = mu_ob_cp + 0.001 * (p_psia - pb_psia) * (0.024 * mu_ob_cp**1.6 + 0.38 * mu_ob_cp**0.56)
```

- Valid only for **p > Pb**. At p = Pb the second term is zero, so μo = μob. That is the check for your code.
- p and Pb in **psia** (section 8.3).

---

## 18. Oil compressibility (co)

### 18.1 Definition (Guo Eq. 2.17; McCain Eq. 8-9)

Oil compressibility is how much the oil's volume shrinks for each psi of extra pressure, at constant temperature. Unit: **1/psi**.

```
co = -(1 / Bo) * (dBo / dp)   at constant T
```

- **Why the minus sign:** above Pb, raising the pressure squeezes the oil, so Bo falls (dBo/dp is negative). The minus sign makes co a positive number.
- **This form applies above Pb only.** Below Pb, gas comes out of solution as pressure falls, which changes the volume far more than squeezing the liquid does. McCain gives a separate chart for that (Fig. 11-12).
- Guo gives only the definition, no correlation: co "is measured from PVT labs" (p. 22).

### 18.2 Bo above the bubble point (McCain Eq. 11-6, p. 321)

Integrate the definition from Pb up to p, holding co constant:

```
Bo_rb_per_stb = Bob_rb_per_stb * exp(co_per_psi * (pb_psia - p_psia))
```

- At p = Pb, Bo = Bob. That is the check for the code.
- **Assumption: co is constant between Pb and p.** McCain uses one average co for the whole pressure range, read at the middle pressure (Example 11-16: p = (5000 + 4000)/2 + 14.7 psia).
- **Book check (McCain Example 11-12, p. 322):** Bob = 1.467 rb/STB, co = 15.4e-6 1/psi, Pb = 2,635 psia, p = 5,015 psia → Bo = 1.414 rb/STB.

### 18.3 Where co comes from

- McCain gives co above Pb as a **chart** (Fig. 11-11, p. 327), not an equation. Inputs: Rs, gas gravity, API, reservoir T and pressure. McCain says its results are "generally low, by as much as 50 percent at high pressures", and get better near Pb (p. 326).
- **Fieldwise co:** still the assumed **1e-5 1/psi** (typical black-oil value). To replace it, read Fig. 11-11 at Rs = 600 scf/STB, gas_sg = 0.75, API = 32, T = 200 °F, and the middle pressure (2,798 + 4,000)/2 ≈ 3,400 psia.

### 18.4 How black_oil.py handles co now

- `bo_undersat_rb_per_stb` takes co as an **input** (it does not calculate it). The Fieldwise tests use the assumed 1e-5 1/psi.

### 18.5 Cross-check: Guo's equations vs McCain's charts

For McCain's oil (API 40.7, T 220 °F, Rs 768 scf/STB, Pb 2,635 psia), Guo's equations and McCain's charts (Examples 11-18 and 11-19) give:

| Property | Guo equations | McCain charts |
|---|---|---|
| μod | 0.64 cp | 1.15 cp |
| μob | 0.28 cp | 0.36 cp |
| μo at 5,015 psia | 0.72 cp | 0.46 cp |

They differ by up to about 50 %. McCain warns that chart viscosities are "only of the correct order of magnitude" (p. 333). This is why viscosity from a correlation is a rough estimate, and lab data take priority.

---

## 19. Assumptions and validity range

- The viscosity equations are empirical fits to measured oil samples. A lab PVT report for the actual oil takes priority.
- Black oil only.
- Units: t in °F, p in psia, Rs in scf/STB, μ in cp, co in 1/psi.
- μod is evaluated at reservoir temperature (section 15).
- Errors stack up through the chain μod → μob → μo. Dead oil viscosity is the least reliable step (errors of tens of percent are common).
- The three viscosity equations come from two different data sets (Beal; Chew & Connally), and from a different data set than Standing's Rs, Pb and Bo.
- co is constant between Pb and p, and for Fieldwise it is an assumed value (sections 18.2–18.3).

Commonly quoted data ranges:

| Equation | Input | Commonly quoted range | Fieldwise | Inside? |
|---|---|---|---|---|
| Dead oil (μod), Beal | t | 98–250 °F | 200 | yes |
| Dead oil (μod), Beal | API | 10–52 | 32 | yes |
| Saturated (μob), Chew & Connally | Rs | 51–3,544 scf/STB | 600 | yes |
| Saturated (μob), Chew & Connally | t | 72–292 °F | 200 | yes |
| Undersaturated (μo), Beal | p | up to about 5,500 psia | up to 4,000 | yes |

Guo gives no validity ranges for the viscosity equations; these come from the original data sets.

---

## Week 5: Natural gas and produced water (Module 1)

**Source:** McCain, *The Properties of Petroleum Fluids* (2nd ed.), Ch. 6 (dry gases); Guo Ch. 2, section 2.3.

**Units in this section:** p in psia and T in **°R** (`°R = °F + 459.67`, section 8.3). The one exception is water viscosity (section 28), which takes °F.

---

## 20. Dry gas and specific gravity

Dry gases are easier to process because they produce no condensate. A dry gas stays all gas in the reservoir and at the separator, so it never reaches its dew point on the way to surface.

**Specific gravity of gas (γg)** is the apparent molecular weight of the gas divided by the molecular weight of air. The apparent molecular weight is the sum of the component molecular weights, each weighted by its mole fraction y.

```
MW_a_lbm_per_lbmol = sum(y_i * MW_i)
gamma_g            = MW_a_lbm_per_lbmol / 28.97
```

---

## 21. Pseudo-critical pressure and temperature

Each compound has a true critical pressure and temperature. The mixture value is called "pseudo"-critical.

**From the gas composition:**

```
ppc_psia = sum(y_i * pc_i_psia)
Tpc_degR = sum(y_i * Tc_i_degR)
```

**From the gas specific gravity:**

```
ppc_psia = 709.604 - 58.718 * gamma_g
Tpc_degR = 170.491 + 307.344 * gamma_g
```

**Validity range:** H2S < 3%, N2 < 5%, total inorganic compounds < 7%.

### 21.1 Correction for impurities (Wichert-Aziz)

```
A = y_H2S + y_CO2
B = y_H2S
eps3_degR = 120 * (A**0.9 - A**1.6) + 15 * (B**0.5 - B**4.0)

Tpc_corr_degR = Tpc_degR - eps3_degR
ppc_corr_psia = ppc_psia * Tpc_corr_degR / (Tpc_degR + B * (1 - B) * eps3_degR)
```

- A and B are mole fractions (0.02, not 2%).
- With no H2S or CO2, eps3 = 0 and nothing changes. That is a useful check for the code.

### 21.2 Mixture pseudo-criticals with impurities included

```
ppc_psia = 678 - 50 * (gamma_g - 0.5) - 206.7 * y_N2 + 440 * y_CO2 + 606.7 * y_H2S
Tpc_degR = 326 + 315.7 * (gamma_g - 0.5) - 240 * y_N2 - 83.3 * y_CO2 + 133.3 * y_H2S
```

### 21.3 Pseudo-reduced pressure and temperature

```
ppr = p_psia / ppc_psia
Tpr = T_degR / Tpc_degR
```

Both have no unit. Using °F for T gives a wrong Tpr.

---

## 22. Gas viscosity (μg), Carr-Kobayashi-Burrows with Dempsey 

Two steps: viscosity at atmospheric pressure (μ1), then a correction to the real pressure.
For sweet gas the N2, CO2 and H2S terms (Eqs. 2.37–2.39) are zero, so μ1 = μ1HC.

```
mu1_cp = 8.188e-3 - 6.15e-3 * log10(gamma_g) + (1.709e-5 - 2.062e-6 * gamma_g) * t_degF

mu_r = a0 + a1*ppr + a2*ppr**2 + a3*ppr**3
     + Tpr    * (a4  + a5*ppr  + a6*ppr**2  + a7*ppr**3)
     + Tpr**2 * (a8  + a9*ppr  + a10*ppr**2 + a11*ppr**3)
     + Tpr**3 * (a12 + a13*ppr + a14*ppr**2 + a15*ppr**3)

mu_g_cp = mu1_cp / Tpr * exp(mu_r)
```

a0 = -2.46211820, a1 = 2.97054714, a2 = -0.28626405, a3 = 0.00805420,
a4 = 2.80860949, a5 = -3.49803305, a6 = 0.36037302, a7 = -0.01044324,
a8 = -0.79338568, a9 = 1.39643306, a10 = -0.14914493, a11 = 0.00441016,
a12 = 0.08393872, a13 = -0.18640885, a14 = 0.02033679, a15 = -0.00060958

- μ1 uses **log10** and T in **°F**. Dempsey uses the natural log (exp).
- **Validity (commonly quoted):** ppr 1–20, Tpr 1.2–3. Below ppr 1 it gives μg < μ1, which is wrong.

## 23. Gas compressibility factor (z)

z shows how much a real gas deviates from an ideal gas at a given pressure and temperature. It has no unit.

```
p_psia * V_ft3 = n_lbmol * z * R * T_degR      # R = 10.73 psia·ft3/(lb-mol·°R)
```

### 23.1 From lab measurements (Guo Eq. 2.44)

```
z = (p1_psia / 14.7) * (V1 / V0)
```

V0 and V1 are the volumes of the same gas at 14.7 psia and at p1, at constant temperature.

With no lab data, z comes from the Standing-Katz chart, or from a correlation that reproduces it. Both correlations below need only ppr and Tpr (section 21.3).

### 23.2 Brill and Beggs (Guo 2nd ed., Eqs. 2.45–2.51, p. 28)

Gives z directly, with no iteration. Guo calls it accurate enough for many engineering calculations.

```
A = 1.39 * (Tpr - 0.92)**0.5 - 0.36 * Tpr - 0.10
E = 9 * (Tpr - 1)
B = (0.62 - 0.23 * Tpr) * ppr + (0.066 / (Tpr - 0.86) - 0.037) * ppr**2 + 0.32 * ppr**6 / 10**E
C = 0.132 - 0.32 * log10(Tpr)
F = 0.3106 - 0.49 * Tpr + 0.1824 * Tpr**2
D = 10**F

z = A + (1 - A) / exp(B) + C * ppr**D
```

- The log in C is **base 10** (`math.log10`, not `math.log`).
- Work out E before B, and F before D, because each feeds the other.
- **Validity range (commonly quoted; Guo's page gives none):** Tpr 1.2 to 2.4, ppr up to about 13. Below Tpr = 0.92 the square root fails.

### 23.3 Hall and Yarborough (Guo 2nd ed., Eqs. 2.52–2.57, p. 28)

Guo describes this one as more accurate. It needs iteration, because Y cannot be written on its own.

```
tr = 1 / Tpr
A  = 0.06125 * tr * exp(-1.2 * (1 - tr)**2)
B  = tr * (14.76 - 9.76 * tr + 4.58 * tr**2)
C  = tr * (90.7 - 242.2 * tr + 42.4 * tr**2)
D  = 2.18 + 2.82 * tr

Solve for Y (the reduced density, between 0 and 1):
f(Y) = (Y + Y**2 + Y**3 - Y**4) / (1 - Y)**3 - A * ppr - B * Y**2 + C * Y**D = 0

z = A * ppr / Y
```

---

## 24. Gas density (ρg)

Gas density depends on pressure and temperature because gas is compressible.

```
rho_g_lbm_per_ft3 = MW_a_lbm_per_lbmol * p_psia / (z * 10.73 * T_degR)
```

---

## 25. Gas formation volume factor (Bg) and expansion factor (E)

Bg is the gas volume at reservoir conditions divided by its volume at standard conditions. E is 1 / Bg.

```
Bg_ft3_per_scf = 0.0283  * z * T_degR / p_psia
Bg_rb_per_scf  = 0.00504 * z * T_degR / p_psia

E_scf_per_ft3 = 35.3   * p_psia / (z * T_degR)
E_scf_per_rb  = 198.32 * p_psia / (z * T_degR)
```

**Check:** 1 / 0.0283 = 35.3, and 35.3 × 5.615 ft³/bbl ≈ 198.

---

## 26. Gas compressibility (cg)

```
cg_per_psi = -(1 / V) * (dV / dp)          at constant T
           = 1 / p_psia - (1 / z) * (dz / dp)
```

- Volume falls as pressure rises, so the minus sign makes cg positive, the same as for co (section 18).
- Don't confuse cg (unit 1/psi) with z (no unit).

---

## 27. Produced water density (ρw)

Pure water is 62.4 lbm/ft³. Produced water is denser because of salts and impurities.

```
rho_w_lbm_per_ft3 = 62.4 + 0.48 * Cs_percent
```

- Cs is dissolved solids in **percent** (20 for 20%), not a fraction or ppm. Read here as percent by weight.
- The result is the brine density at standard conditions.

---

## 28. Water viscosity (μw)

```
mu_w_cp = 70.42 / t_degF
```

- t is in **°F**, not °R.
- **Open:** validity range not noted yet. Check Guo.

---

## 29. Water formation volume factor (Bw) and compressibility (cw)

```
Bw_rb_per_stb = V_reservoir / V_stock_tank
cw_per_psi    = -(1 / V) * (dV / dp)       at constant T
```

These are definitions only.

---

## Week 6: Reservoir deliverability and inflow performance (Module 2)

**Source:** Guo Ch. 3 (reservoir deliverability); PPS Ch. 2 (undersaturated oil reservoirs). Equation numbers and pages not noted yet.
**Status:** Learning exercise only. The FIELDWISE twin is not a design tool.

**Units in this section:** p in psia, t in **hours**, T in **°R** (section 8.3). `log10` is base 10 and `ln` is the natural log.

---

## 30. Reservoir deliverability

Reservoir deliverability is how much oil or gas a reservoir can produce at a given bottomhole pressure. It depends on:

- Reservoir pressure
- Reservoir thickness
- Permeability
- Wellbore radius
- Fluid properties
- Boundary type
- Completion method (vertical, horizontal or multilateral)

---

## 31. Flow regimes

| Regime | What is happening | Boundary |
|---|---|---|
| Transient | The pressure wave has not reached the reservoir boundary. The reservoir acts as if it were infinitely large. | Not felt yet |
| Steady state | Pressure at every point stays constant over time. | Constant pressure (for example a strong aquifer or water injection) |
| Pseudo-steady state | Reservoir pressure falls at a constant rate over time. | No flow |

**Symbols used in sections 32–34:**

| Symbol | Meaning | Unit |
|---|---|---|
| q, qg | oil rate, gas rate | STB/d, Mscf/d |
| k | horizontal permeability | md |
| h | reservoir thickness | ft |
| p_init_psia | initial reservoir pressure | psia |
| pe | pressure at the boundary | psia |
| p_avg (p̄) | average reservoir pressure | psia |
| pwf | flowing bottomhole pressure | psia |
| t | flow time | hours |
| φ | porosity | fraction |
| ct | total compressibility | 1/psi |
| rw, re | wellbore radius, drainage radius | ft |
| S | skin factor | none |
| m(p) | real gas pseudo-pressure | psi²/cp |

---

## 32. Transient flow

**Oil:**

```
q_stb_per_d = k_md * h_ft * (pi_psia - pwf_psia)
              / (162.6 * Bo_rb_per_stb * mu_o_cp
                 * (log10(t_hr) + log10(k_md / (phi * mu_o_cp * ct_per_psi * rw_ft**2)) - 3.23 + 0.87 * S))
```

**Gas:**

```
qg_mscf_per_d = k_md * h_ft * (m(pi) - m(pwf))
                / (1638 * T_degR
                   * (log10(t_hr) + log10(k_md / (phi * mu_g_cp * ct_per_psi * rw_ft**2)) - 3.23 + 0.87 * S))

m(p) = integral from p_base to p of (2 * p / (mu_g * z)) dp
```

- The gas constant is **1638**, not 1.638.
- The gas equation uses **gas** viscosity in the log term.
- `p_base` is a low reference pressure. Some books write it as pb, but it is **not** the bubble point.

---

## 33. Steady-state flow

```
q_stb_per_d = k_md * h_ft * (pe_psia - pwf_psia)
              / (141.2 * Bo_rb_per_stb * mu_o_cp * (ln(re_ft / rw_ft) + S))
```

Here pe is the pressure at the **constant-pressure** boundary.

---

## 34. Pseudo-steady-state flow

**Time for the pressure funnel to reach a circular boundary:**

```
t_pss_hr = 1200 * phi * mu_o_cp * ct_per_psi * re_ft**2 / k_md
```

Before this time, use the transient equations (section 32).

**Oil, using boundary pressure pe (no-flow boundary):**

```
q_stb_per_d = k_md * h_ft * (pe_psia - pwf_psia)
              / (141.2 * Bo_rb_per_stb * mu_o_cp * (ln(re_ft / rw_ft) - 1/2 + S))
```

**Oil, using average reservoir pressure:**

```
q_stb_per_d = k_md * h_ft * (p_avg_psia - pwf_psia)
              / (141.2 * Bo_rb_per_stb * mu_o_cp * (ln(re_ft / rw_ft) - 3/4 + S))
```

- The constant goes with the pressure: **1/2 with pe, 3/4 with p_avg**. Don't mix them.

**Oil, non-circular drainage area:**

```
q_stb_per_d = k_md * h_ft * (p_avg_psia - pwf_psia)
              / (141.2 * Bo_rb_per_stb * mu_o_cp
                 * (0.5 * ln(4 * A_ft2 / (gamma_euler * CA * rw_ft**2)) + S))
```

- `A_ft2` is the drainage area in **ft²**, not acres (1 acre = 43,560 ft²).
- `gamma_euler` = **1.78** (e^0.5772, where 0.5772 is Euler's constant). It is not a specific gravity.
- `CA` is the drainage area shape factor: 31.6 for a circle. With CA = 31.6 this matches the 3/4 equation to within about 0.01 %. That is a useful check for the code.

**Gas:**

```
qg_mscf_per_d = k_md * h_ft * (m(p_avg) - m(pwf))
                / (1424 * T_degR * (ln(re_ft / rw_ft) - 3/4 + S + D * qg_mscf_per_d))
```

- `D` is the non-Darcy flow coefficient, in d/Mscf.
- qg is on both sides, so this needs iteration or a quadratic solution.
- Fieldwise PIs are measured values, so the twin doesn't need k, h or re to get J

---

## 35. Inflow performance relationship (IPR)

The IPR curve shows reservoir deliverability. It plots bottomhole pressure (vertical axis) against production rate (horizontal axis).

```
J_stb_per_d_per_psi = q_stb_per_d / (p_avg_psia - pwf_psia)
```

- Above the bubble point the IPR is a straight line with slope **−1/J**. J is the productivity index (section 4).
- A flatter line means a bigger J and a better well.

---

## 36. IPR for two-phase reservoirs (Vogel)

Below the bubble point the IPR stops being a straight line, and it curves more as pressure falls. Gas comes out of the oil and takes up pore space. This lowers the **relative permeability to oil (kro)**, so the oil rate falls. The rock's own permeability, k, does not change. Losing gas also makes the oil more viscous (section 16).

```
q        = q_max * (1 - 0.2 * (pwf / p_avg) - 0.8 * (pwf / p_avg)**2)
pwf_psia = 0.125 * p_avg_psia * (sqrt(81 - 80 * (q / q_max)) - 1)
q_max    = J * p_avg_psia / 1.8
```

J is the straight-line PI from above the bubble point
- `q_max` is the greatest possible rate, at pwf = 0.
- **Valid only when p_avg is at or below Pb.**
- **Checks for the code:** pwf = p_avg gives q = 0, and pwf = 0 gives q = q_max.

---

## 37. IPR for partial two-phase reservoirs (composite)

Use this when the reservoir pressure is **above** Pb but pwf is **below** it. The curve is a straight line down to Pb, then Vogel below it.

```
qb = J * (p_avg_psia - pb_psia)        # rate at the bubble point
qv = J * pb_psia / 1.8                 # largest extra rate below it

q  = qb + qv * (1 - 0.2 * (pwf / pb) - 0.8 * (pwf / pb)**2)
```

- Don't leave out qb, the straight-line part.
- If pwf is at or above Pb, use `q = J * (p_avg - pwf)` instead.
- **Check for the code:** at pwf = Pb the bracket is zero, so q = qb. Both parts must meet there.
- **Fieldwise:** the reservoir is undersaturated (Pb = 2,798 psia, D-005), so this is the form that applies once pwf drops below Pb.

---

## 38. Building the IPR from a test point

One well test gives a rate `q1` and its flowing bottomhole pressure `pwf1`. Use them to find J, then draw the whole curve.

| Case | Equation |
|---|---|
| p_avg above Pb, pwf1 at or above Pb | `J = q1 / (p_avg - pwf1)` |
| p_avg above Pb, pwf1 below Pb | `J = q1 / ((p_avg - pb) + (pb / 1.8) * (1 - 0.2 * (pwf1 / pb) - 0.8 * (pwf1 / pb)**2))` |
| p_avg at or below Pb (two-phase) | `q_max = q1 / (1 - 0.2 * (pwf1 / p_avg) - 0.8 * (pwf1 / p_avg)**2)`, then `J = 1.8 * q_max / p_avg` |

- **Check for the code:** put pwf1 back into the finished IPR. It must return q1.

---

## 39. Future IPR

Reservoir deliverability falls with time:
- **Transient flow:** the pressure funnel keeps growing.
- **Two-phase reservoirs:** more free gas lowers the relative permeability to oil.

```
Jf = Jp * (kro / (Bo * mu_o))_future / (kro / (Bo * mu_o))_present

q  = (Jf * p_avg_future / 1.8) * (1 - 0.2 * (pwf / p_avg_future) - 0.8 * (pwf / p_avg_future)**2)
```

- f = future, p = present.
- Like Vogel, the second equation needs the future average pressure to be at or below Pb.

---

## 40. Assumptions and validity range

- Oil equations in sections 32–34 are for a single phase: pwf at or above Pb.
- The reservoir is treated as one uniform layer with a vertical well in the centre of its drainage area. The shape factor CA covers other shapes.
- Vogel's equation is an empirical fit for solution-gas-drive reservoirs. It is not exact for other reservoirs.
- J is taken as constant above Pb (section 4).
