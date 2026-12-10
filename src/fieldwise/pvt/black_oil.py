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

