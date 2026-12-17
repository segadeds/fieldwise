"""
Produced water properties. Guo (2nd ed.) Ch. 2, section 2.4.
"""

BW_ASSUMED_RB_PER_STB = 1.0   # assumed; Guo: "very close to one". See D-008.


def rho_w_lbm_per_ft3(cs_pct):
    """Produced water (brine) density at standard conditions (lbm/ft3).

    rho_w = 62.4 + 0.48 * Cs,  Cs = total dissolved solids in percent (3 for 3 %)
    """
    if cs_pct < 0:
        raise ValueError(f"Salinity {cs_pct} % is invalid. Must be >= 0.")
    return 62.4 + 0.48 * cs_pct


def mu_w_cp(t_degF):
    """Produced water viscosity (cp).

    mu_w = 70.42 / t_degF

    Ignores salinity and pressure.
    """
    if t_degF <= 0:
        raise ValueError(f"Temperature {t_degF} degF is invalid. Must be > 0.")
    return 70.42 / t_degF