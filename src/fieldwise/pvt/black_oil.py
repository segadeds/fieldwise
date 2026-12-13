"""
Black oil property correlations from Guo, Ch. 2.
Validity range (inputs Standing's data covered):
| Input   | Range           | 
|---------|-----------------|
| p       | 130–7,000 psia  | 
| t       | 100–258 °F      | T in °F, not °R
| Rs      | 20–1,425 scf/STB| 
| API     | 16.5–63.8       | 
| gamma_g | 0.59–0.95       | 
"""
from math import exp
import warnings


def oil_sg_from_api(api_deg: float) -> float:
    """Oil specific gravity (water = 1) from API gravity."""
    return 141.5 / (api_deg + 131.5)


def pb_standing_psia(rsb_scf_per_stb: float, gas_sg: float,
                     api_deg: float, t_degf: float) -> float:
    """Bubble point from Standing's Rs equation (Guo Ch. 2), solved for p.
    Pb_psia = 18 * (rsb_scf_per_stb / gamma_g) ** (1/1.2048) / 10**(0.0125 * API) * 10**(0.00091 * t_degF)
    """
    return ((rsb_scf_per_stb/gas_sg)**(1/1.2048)) * (18) / ((10**(0.0125*api_deg)) / (10**(0.00091*t_degf)))


def rs_standing_scf_per_stb(p_psia: float, pb_psia: float, rsb_scf_per_stb: float,
                            gas_sg: float, api_deg: float, t_degf: float) -> float:
    """Solution GOR from Standing (Guo Ch. 2). Capped at rsb above pb.
    Rs_scf_per_stb = gamma_g * [ (p_psia / 18) * 10**(0.0125 * API) / 10**(0.00091 * t_degF) ] ** 1.2048
    """
    if p_psia >= pb_psia:
        return rsb_scf_per_stb
    else:
        return gas_sg * ((p_psia/18) * (10**(0.0125*api_deg) / 10**(0.00091*t_degf)))**1.2048


def bo_standing_rb_per_stb(rs_scf_per_stb: float, gas_sg: float,
                           api_deg: float, t_degf: float) -> float:
    """Oil FVF at or below pb, from Standing (Guo Ch. 2).
    valid at or below pb only
    Bo_rb_per_stb = 0.9759 + 0.00012 * [ Rs_scf_per_stb * (gamma_g / gamma_o) ** 0.5 + 1.25 * t_degF ] ** 1.2
    """
    return 0.9759 + 0.00012 * (rs_scf_per_stb * (gas_sg / oil_sg_from_api(api_deg))**0.5 + 1.25 * t_degf) ** 1.2

def bo_undersat_rb_per_stb(p_psia: float, pb_psia: float,
                           bob_rb_per_stb: float, co_per_psi: float) -> float:
    """Oil FVF above pb, from oil compressibility. valid at or above pb only
    Bo_rb_per_stb = Bob_rb_per_stb * exp(-co_per_psi * (p_psia - pb_psia))
    co is an input, with 1×10⁻⁵ 1/psi as a typical black-oil value"""
    if p_psia < pb_psia:
        raise ValueError(f"Pressure {p_psia} psia is below bubble point {pb_psia} psia. use bo_standing_rb_per_stb instead")
    else:
        return bob_rb_per_stb * exp(-co_per_psi * (p_psia - pb_psia))

def oil_density_lbm_per_ft3(rs_scf_per_stb: float, gas_sg: float,
                            api_deg: float, t_degf: float) -> float:
    """Oil density at or below pb (Ahmed 1989, from Standing; Guo 2nd ed. Eq. 2.5).
    rho_oil_lbm_per_ft3 = (62.4 * gamma_o + 0.0136 * Rs_scf_per_stb * gamma_g) / (0.972 + 0.000147 * [ Rs_scf_per_stb * (gamma_g / gamma_o) ** 0.5 + 1.25 * t_degF ] ** 1.175)
    """
    oil_sg = oil_sg_from_api(api_deg)
    return (62.4*oil_sg+0.0136*rs_scf_per_stb*gas_sg) / (0.972+0.000147*(rs_scf_per_stb*(gas_sg/oil_sg)**0.5+1.25*t_degf)**1.175)

def dead_oil_viscosity_cp(api_deg: float, t_degf: float) -> float:
    """Dead (gas-free) oil viscosity, cp, at temperature t (use reservoir T).

    Standing's fit to Beal's data, Guo Ch. 2, Eq. 2.xx.
    Valid: t 98-250 degF, API 10-52 (warns outside).
    Raises ValueError if api_deg <= 0.
    """
    if api_deg <= 0:
        raise ValueError(f"API gravity {api_deg} is invalid. Must be > 0.")
    if t_degf < 98 or t_degf > 250:
        warnings.warn(f"Temperature {t_degf} degF is outside the valid range (98-250 degF) for dead oil viscosity correlation.", stacklevel=2)
    if api_deg < 10 or api_deg > 52:
        warnings.warn(f"API gravity {api_deg} is outside the valid range (10-52) for dead oil viscosity correlation.", stacklevel=2)

    A_exp = 10**(0.43 + (8.33 / api_deg))
    return (0.32 + (1.8e7 / (api_deg**4.53))) * (360/(t_degf+200)) ** A_exp

def saturated_oil_viscosity_cp(mu_od_cp: float, rs_scf_per_stb: float) -> float:
    """Saturated oil viscosity, cp, at or below Pb (Rs = Rsb gives mu_ob).

    Standing's fit to Chew & Connally's data, Guo Ch. 2, Eq. 2.xx.
    Valid: Rs 51-3,544 scf/STB, mu_od 0.377-50 cp (warns outside).
    Raises ValueError if mu_od_cp <= 0 or rs_scf_per_stb < 0.
    """
    if mu_od_cp <= 0:
        raise ValueError(f"Dead oil viscosity {mu_od_cp} cp is invalid. Must be > 0.")
    if rs_scf_per_stb < 0:
        raise ValueError(f"Solution GOR {rs_scf_per_stb} scf/STB is invalid. Must be >= 0.")
    if rs_scf_per_stb < 51 or rs_scf_per_stb > 3544:
        warnings.warn(f"Solution GOR {rs_scf_per_stb} scf/STB is outside the valid range (51-3,544 scf/STB) for saturated oil viscosity correlation.", stacklevel=2)
    if mu_od_cp < 0.377 or mu_od_cp > 50:
        warnings.warn(f"Dead oil viscosity {mu_od_cp} cp is outside the valid range (0.377-50 cp) for saturated oil viscosity correlation.", stacklevel=2)

    a = rs_scf_per_stb*(2.2*10**-7*rs_scf_per_stb-7.4*10**-4)
    c = 8.62*10**-5*rs_scf_per_stb
    d = 1.10*10**-3*rs_scf_per_stb
    e = 3.74*10**-3*rs_scf_per_stb
    b = (0.68/10**c)+(0.25/10**d)+(0.062/10**e)
    return 10**a*mu_od_cp**b

def undersaturated_oil_viscosity_cp(
    mu_ob_cp: float, p_psia: float, pb_psia: float
) -> float:
    """Undersaturated oil viscosity, cp, above Pb (equals mu_ob at p = Pb).

    Standing's fit to Beal's data, Guo Ch. 2, Eq. 2.xx.
    Valid: p up to about 5,500 psia (warns above).
    Raises ValueError if mu_ob_cp <= 0 or p_psia < pb_psia.
    """
    if mu_ob_cp <= 0:
        raise ValueError(f"Saturated oil viscosity {mu_ob_cp} cp is invalid. Must be > 0.")
    if p_psia < pb_psia:
        raise ValueError(f"Pressure {p_psia} psia is below bubble point {pb_psia} psia. Use saturated_oil_viscosity_cp instead.")
    if p_psia > 5500:
        warnings.warn(f"Pressure {p_psia} psia is above the valid range (up to about 5,500 psia) for undersaturated oil viscosity correlation.", stacklevel=2)

    return mu_ob_cp + 0.001 * (p_psia - pb_psia) * (0.024 * mu_ob_cp**1.6 + 0.38 * mu_ob_cp**0.56)
