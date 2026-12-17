"""
Natural gas properties. Guo (2nd ed.) Ch. 2, section 2.3. Method: D-007.
"""

import math
import warnings

DEGF_TO_DEGR = 459.67


def pseudo_critical_from_sg(gamma_g):
    """Pseudo-critical pressure (psia) and temperature (degR) from gas gravity.

    ppc = 709.604 - 58.718 * gamma_g
    Tpc = 170.491 + 307.344 * gamma_g

    Valid: H2S < 3 %, N2 < 5 %, total inorganics < 7 %.
    """
    ppc_psia = 709.604 - 58.718 * gamma_g
    tpc_degR = 170.491 + 307.344 * gamma_g
    return ppc_psia, tpc_degR


def z_brill_beggs(ppr, tpr):
    """Gas compressibility factor z (Brill-Beggs).

    A = 1.39 * (Tpr - 0.92)**0.5 - 0.36 * Tpr - 0.10
    E = 9 * (Tpr - 1)
    B = (0.62 - 0.23 * Tpr) * ppr + (0.066 / (Tpr - 0.86) - 0.037) * ppr**2 + 0.32 * ppr**6 / 10**E
    C = 0.132 - 0.32 * log10(Tpr)
    F = 0.3106 - 0.49 * Tpr + 0.1824 * Tpr**2
    D = 10**F
    z = A + (1 - A) / exp(B) + C * ppr**D

    Valid: Tpr 1.2-2.4, ppr up to 13. Fails for Tpr <= 0.92.
    """
    if tpr <= 0.92:
        raise ValueError(f"Tpr {tpr} is invalid. Must be > 0.92 for Brill-Beggs correlation.")
    if tpr < 1.2 or tpr > 2.4:
        warnings.warn(f"Tpr {tpr} is outside the valid range (1.2-2.4) for Brill-Beggs correlation.", stacklevel=2)
    if ppr > 13:
        warnings.warn(f"ppr {ppr} is outside the valid range (0-13) for Brill-Beggs correlation.", stacklevel=2)
    if ppr < 0:
        raise ValueError(f"ppr {ppr} is invalid. Must be >= 0 for Brill-Beggs correlation.")

    A = 1.39 * (tpr - 0.92)**0.5 - 0.36 * tpr - 0.10
    E = 9 * (tpr - 1)
    B = (0.62 - 0.23 * tpr) * ppr + (0.066 / (tpr - 0.86) - 0.037) * ppr**2 + 0.32 * ppr**6 / 10**E
    C = 0.132 - 0.32 * math.log10(tpr)
    F = 0.3106 - 0.49 * tpr + 0.1824 * tpr**2
    D = 10**F
    z = A + (1 - A) / math.exp(B) + C * ppr**D
    return z


def bg_ft3_per_scf(z, p_psia, t_degF):
    """Gas formation volume factor (ft3/scf).

    Bg = 0.0283 * z * T_degR / p_psia
    """
    if p_psia <= 0:
        raise ValueError(f"Pressure {p_psia} psia is invalid. Must be > 0.")
    t_degR = t_degF + DEGF_TO_DEGR
    return 0.0283 * z * t_degR / p_psia


def rho_g_lbm_per_ft3(gamma_g, z, p_psia, t_degF):
    """Gas density (lbm/ft3).

    rho_g = 28.97 * gamma_g * p_psia / (z * 10.73 * T_degR)
    """
    if p_psia <= 0:
        raise ValueError(f"Pressure {p_psia} psia is invalid. Must be > 0.")
    t_degR = t_degF + DEGF_TO_DEGR
    return 28.97 * gamma_g * p_psia / (z * 10.73 * t_degR)

def mu1_hc_cp(gamma_g, t_degF):
    """Gas viscosity at atmospheric pressure, sweet gas (Carr et al.).

    mu1 = 8.188e-3 - 6.15e-3 * log10(gamma_g) + (1.709e-5 - 2.062e-6 * gamma_g) * t_degF
    """
    return 8.188e-3 - 6.15e-3 * math.log10(gamma_g) + (1.709e-5 - 2.062e-6 * gamma_g) * t_degF


def mu_g_cp(mu1_cp, ppr, tpr):
    """Gas viscosity at pressure (Dempsey correction).

    mu_r = (Dempsey polynomial in ppr and Tpr, a0-a15)
    mu_g = mu1 / Tpr * exp(mu_r)

    Valid: ppr 1-20, Tpr 1.2-3. Below ppr 1, returns mu1.
    """
    if ppr < 1:
        return mu1_cp
    if ppr > 20:
        warnings.warn(f"ppr {ppr} is outside the valid range (1-20) for Dempsey correction.", stacklevel=2)
    if tpr < 1.2 or tpr > 3:
        warnings.warn(f"Tpr {tpr} is outside the valid range (1.2-3) for Dempsey correction.", stacklevel=2)
    a0 = -2.46211820
    a1 = 2.97054714
    a2 = -0.28626405
    a3 = 0.00805420
    a4 = 2.80860949
    a5 = -3.49803305
    a6 = 0.36037302
    a7 = -0.01044324
    a8 = -0.79338568
    a9 = 1.39643306
    a10 = -0.14914493
    a11 = 0.00441016
    a12 = 0.08393872
    a13 = -0.18640885
    a14 = 0.02033679
    a15 = -0.00060958
    mu_r = (a0 + a1*ppr + a2*ppr**2 + a3*ppr**3 + tpr * (a4 + a5*ppr + a6*ppr**2 + a7*ppr**3)
        + tpr**2 * (a8 + a9*ppr + a10*ppr**2 + a11*ppr**3)
        + tpr**3 * (a12 + a13*ppr + a14*ppr**2 + a15*ppr**3)
    )
    mu_g = mu1_cp / tpr * math.exp(mu_r) 
    return mu_g