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

**Source:** Guo, Lyons & Ghalambor (1st ed., 2007), Ch. 2 (oil viscosity: Standing's equations). Add the section and equation numbers from your copy. Oil compressibility correlation (section 18.2): McCain (2nd ed.), Ch. 11 (Vasquez & Beggs), unless Guo gives one; if he does, use his and cite it.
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

**Standing's fit to Beal's data (Guo Ch. 2):**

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

**Standing's fit to Chew & Connally's data (Guo Ch. 2):**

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

**Standing's fit to Beal's data (Guo Ch. 2):**

```
mu_o_cp = mu_ob_cp + 0.001 * (p_psia - pb_psia) * (0.024 * mu_ob_cp**1.6 + 0.38 * mu_ob_cp**0.56)
```

- Valid only for **p > Pb**. At p = Pb the second term is zero, so μo = μob. That is the check for your code.
- p and Pb in **psia** (section 8.3).

---

## 18. Oil compressibility (co)

### 18.1 Definition

Oil compressibility is how much the oil's volume shrinks for each psi of extra pressure, at constant temperature. Unit: **1/psi**.

```
co = -(1 / Bo) * (dBo / dp)   at constant T
```

- **Why the minus sign:** above Pb, raising the pressure squeezes the oil, so Bo falls (dBo/dp is negative). The minus sign makes co a positive number.
- **This form applies above Pb only.** Below Pb, gas comes out of solution as pressure falls, which changes the volume far more than squeezing the liquid does. That needs a different equation.
- **Why the twin needs it:** above Pb, section 13.2 no longer gives Bo (section 13.4). Bo is found from its bubble point value (Bob) and co instead.

### 18.2 Vasquez & Beggs correlation for co (McCain Ch. 11)

> **NOT YET VERIFIED.** Sections 18.2 and 18.3 were added by Claude, not taken from my reading. Check them against McCain Ch. 11 (or another book) and note the page before using them in code or tests. The definition in 18.1 and the constant-co Bo form also appear in PetroWiki, "Isothermal compressibility of oil".

```
A_co = (-1433 + 5 * Rsb_scf_per_stb + 17.2 * t_degF - 1180 * gamma_g_100 + 12.61 * API_deg) / 1e5

co_per_psi = A_co / p_psia
```

- `gamma_g_100` is the gas gravity at a separator pressure of 100 psig. **Assumption:** Fieldwise uses gas_sg = 0.75 here, without correcting it for separator conditions.
- t in **°F**, p in **psia**, Rsb in scf/STB.
- `A_co` is named so it doesn't clash with `A_exp` (section 15) or `a` (section 16).

### 18.3 co is NOT constant

`p` sits in the denominator: **co = A_co / p**. So co gets smaller as the pressure rises. It is not constant between Pb and p.

**Option 1: constant co (approximation).** Pick one co value, for example at p or at the average of Pb and p:

```
Bo_rb_per_stb = Bob_rb_per_stb * exp(co_per_psi * (pb_psia - p_psia))
```

**Option 2: exact for this correlation.** Put co = A_co / p into the definition and integrate from Pb to p:

```
-(dBo / Bo) = A_co * (dp / p)
ln(Bo / Bob) = -A_co * ln(p / pb)

Bo_rb_per_stb = Bob_rb_per_stb * (pb_psia / p_psia) ** A_co
```

- At p = Pb both give Bo = Bob. That is the check for your code.
- Liquids are only slightly compressible, so co is small (of the order of 10⁻⁵ 1/psi) and Bo changes only a little above Pb. For Fieldwise the two options differ by well under 1 %. The exact form is no harder to code, so prefer it.

### 18.4 How black_oil.py handles co now

- *(Fill in: does the Week 3 undersaturated Bo calculate co, or use an assumed number? If assumed, what value and where did it come from?)*

---

## 19. Assumptions and validity range

- The viscosity equations are empirical fits to measured oil samples. A lab PVT report for the actual oil takes priority.
- Black oil only.
- Units: t in °F, p in psia, Rs in scf/STB, μ in cp, co in 1/psi.
- μod is evaluated at reservoir temperature (section 15).
- Errors stack up through the chain μod → μob → μo. Dead oil viscosity is the least reliable step (errors of tens of percent are common).
- The three viscosity equations come from two different data sets (Beal; Chew & Connally), and from a different data set than Standing's Rs, Pb and Bo.
- Gas gravity in the co correlation is not corrected to 100 psig separator conditions (section 18.2).

Commonly quoted data ranges:

| Equation | Input | Commonly quoted range | Fieldwise | Inside? |
|---|---|---|---|---|
| Dead oil (μod), Beal | t | 98–250 °F | 200 | yes |
| Dead oil (μod), Beal | API | 10–52 | 32 | yes |
| Saturated (μob), Chew & Connally | Rs | 51–3,544 scf/STB | 600 | yes |
| Saturated (μob), Chew & Connally | t | 72–292 °F | 200 | yes |
| Undersaturated (μo), Beal | p | up to about 5,500 psia | up to 4,000 | yes |
| co, Vasquez & Beggs | p | about 140–9,500 psia | 2,798–4,000 | yes |
| co, Vasquez & Beggs | API | about 15–60 | 32 | yes |
| co, Vasquez & Beggs | gas gravity | about 0.51–1.35 | 0.75 | yes |

Confirm the co ranges against McCain Ch. 11 and note the page.

---

## 20. Self-check questions (answer in your own words)

1. Why does dissolved gas make oil *less* viscous, but higher pressure above Pb makes it *more* viscous?
   - *(Your answer)*
2. At what pressure is Fieldwise oil easiest to flow, and why does that matter for a well producing near the bubble point?
   - *(Your answer)*
