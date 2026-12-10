def oil_sg_from_api(api_deg: float) -> float:
    """Oil specific gravity (water = 1) from API gravity."""
    return 141.5 / (api_deg + 131.5)


def pb_standing_psia(rsb_scf_per_stb: float, gas_sg: float,
                     api_deg: float, t_degf: float) -> float:
    """Bubble point from Standing's Rs equation (Guo Ch. 2), solved for p.
    Pb_psia = 18 * (rsb_scf_per_stb / gamma_g) ** (1/1.2048) * 10**(0.0125 * API) * 10**(0.00091 * t_degF)
    """
    return ((rsb_scf_per_stb/gas_sg)**(1/1.2048)) * (18) / ((10**(0.0125*api_deg)) / (10**(0.00091*t_degf)))


def rs_standing_scf_per_stb(p_psia: float, pb_psia: float, rsb_scf_per_stb: float,
                            gas_sg: float, api_deg: float, t_degf: float) -> float:
    """Solution GOR from Standing (Guo Ch. 2). Capped at rsb above pb.
    Rs_scf_per_stb = gamma_g * [ (p_psia / 18) * 10**(0.0125 * API) / 10**(0.00091 * t_degF) ] ** 1.2048
    """
    if p_psia >= pb_psia:
        return gas_sg * ((pb_psia/18) * (10**(0.0125*api_deg) / 10**(0.00091*t_degf)))**1.2048
    else:
        return rsb_scf_per_stb

print(pb_standing_psia(600, 0.75, 32, 200))
print(rs_standing_scf_per_stb(4000, 4974, 600, 0.75, 32, 200))
