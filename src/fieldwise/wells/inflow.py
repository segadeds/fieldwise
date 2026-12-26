"""
Oil flow rate and productivity index calculations (Guo Ch. 2).
"""

def q_oil_straight_stbd(pi_stbd_per_psi, p_res_psia, pwf_psia):
    """Oil flow rate, straight-line approximation (Guo Ch. 2).
    q_oil_stbd = pi_stbd_per_psi * (p_res_psia - pwf_psia)
    """
    if p_res_psia < pwf_psia:
        raise ValueError(f"Reservoir pressure {p_res_psia} psia is below bottom-hole flowing pressure {pwf_psia} psia. Flow rate cannot be negative.")
    if pwf_psia < 0:
        raise ValueError(f"Bottom-hole flowing pressure {pwf_psia} psia is negative. Flow rate cannot be negative.")
    return pi_stbd_per_psi * (p_res_psia - pwf_psia)

def q_oil_composite_stbd(pi_stbd_per_psi, p_res_psia, pb_psia, pwf_psia):
    """Oil flow rate, composite approximation (Guo Ch. 2).
    q_oil_stbd = pi_stbd_per_psi * (p_res_psia - pwf_psia) for p_res > pb
    q_oil_stbd = pi_stbd_per_psi * (p_res_psia - pwf_psia) for p_res <= pb
    """
    qb_oil_stbd = pi_stbd_per_psi * (p_res_psia - pb_psia)        # rate at the bubble point
    qv_oil_stbd = pi_stbd_per_psi * pb_psia / 1.8                 # largest extra rate below it
    if p_res_psia < pwf_psia:
        raise ValueError(f"Reservoir pressure {p_res_psia} psia is below bottom-hole flowing pressure {pwf_psia} psia. Flow rate cannot be negative.")
    if pwf_psia < 0:
        raise ValueError(f"Bottom-hole flowing pressure {pwf_psia} psia is negative. Flow rate cannot be negative.")
    if p_res_psia < pb_psia:
        raise ValueError(f"Reservoir pressure {p_res_psia} psia is below bubble point pressure {pb_psia} psia.")
    if pwf_psia > pb_psia:
        return pi_stbd_per_psi * (p_res_psia - pwf_psia)
    else:
        return qb_oil_stbd + qv_oil_stbd * (1 - 0.2 * (pwf_psia / pb_psia) - 0.8 * (pwf_psia / pb_psia)**2)

def pi_from_test_stbd_per_psi(q_test_stbd, p_res_psia, pb_psia, pwf_test_psia):
    """Productivity index from a test (Guo Ch. 2).
    pi_stbd_per_psi = q_test_stbd / (p_res_psia - pwf_test_psia) for p_res > pb
    pi_stbd_per_psi = q_test_stbd / (p_res_psia - pwf_test_psia) for p_res <= pb
    """
    if p_res_psia < pwf_test_psia:
        raise ValueError(f"Reservoir pressure {p_res_psia} psia is below bottom-hole flowing pressure {pwf_test_psia} psia. Productivity index cannot be negative.")
    if pwf_test_psia < 0:
        raise ValueError(f"Bottom-hole flowing pressure {pwf_test_psia} psia is negative. Productivity index cannot be negative.")
    if p_res_psia < pb_psia:
        raise ValueError(f"Reservoir pressure {p_res_psia} psia is below bubble point pressure {pb_psia} psia.")
    if p_res_psia > pb_psia:
        return q_test_stbd / (p_res_psia - pwf_test_psia)
    if p_res_psia > pb_psia and pwf_test_psia <= pb_psia:
        return q_test_stbd / ((p_res_psia - pb_psia) + (pb_psia / 1.8) * (1 - 0.2 * (pwf_test_psia / pb_psia) - 0.8 * (pwf_test_psia / pb_psia)**2))
    if p_res_psia <= pb_psia:
        q_max_stbd = q_test_stbd / (1 - 0.2 * (pwf_test_psia / p_res_psia) - 0.8 * (pwf_test_psia / p_res_psia)**2)
        return 1.8 * q_max_stbd / p_res_psia