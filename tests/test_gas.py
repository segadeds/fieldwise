
import pytest

from fieldwise.pvt.gas import (
    bg_ft3_per_scf,
    mu1_hc_cp,
    mu_g_cp,
    pseudo_critical_from_sg,
    rho_g_lbm_per_ft3,
    z_brill_beggs,
)

# --- Fieldwise inputs (field.yaml) -------------------------------------------
GAMMA_G = 0.75
T_RES_DEGF = 200.0
P_RES_PSIA = 4000.0


PPC_EXPECTED_PSIA = 665.6
TPC_EXPECTED_DEGR = 401.0
Z_FIELDWISE_EXPECTED = 0.886          # Brill-Beggs at 4,000 psia, 200 degF
BG_EXPECTED_FT3_PER_SCF = 0.004135     # 0.0283 * z * T_degR / p, z = 0.886
RHO_G_EXPECTED_LBM_PER_FT3 = 13.86     # 28.97 * gamma_g * p / (z * 10.73 * T_degR), z = 0.886

# --- Guo Example 2.4, Table 2.4 (p. 29) --------------------------------------
# Table 2.4 prints ppr and Tpr rounded (7.17, 1.95), so z from these rounded
# inputs differs from the table's 0.9960 by about 0.2 %. Tolerance is rel=2e-3.
# Note: Tpr = 1.95 does not match the stated inputs (180 degF, Tpc 345 degR gives
# Tpr = 1.85). So this test feeds the table's ppr and Tpr straight into z.
EX24_PPR = 7.17
EX24_TPR = 1.95
EX24_Z_BRILL_BEGGS = 0.9960


def test_pseudo_critical_from_sg():
    ppc_psia, tpc_degR = pseudo_critical_from_sg(GAMMA_G)
    assert ppc_psia == pytest.approx(PPC_EXPECTED_PSIA, rel=1e-3)
    assert tpc_degR == pytest.approx(TPC_EXPECTED_DEGR, rel=1e-3)


def test_z_brill_beggs_matches_guo_example_2_4():
    # Use the book's ppr and Tpr directly, so this tests z only
    # (not the pseudo-critical step).
    z = z_brill_beggs(EX24_PPR, EX24_TPR)
    assert z == pytest.approx(EX24_Z_BRILL_BEGGS, rel=2e-3)


def test_z_brill_beggs_fieldwise_reservoir():
    ppc_psia, tpc_degR = pseudo_critical_from_sg(GAMMA_G)
    ppr = P_RES_PSIA / ppc_psia
    tpr = (T_RES_DEGF + 459.67) / tpc_degR
    z = z_brill_beggs(ppr, tpr)
    assert z == pytest.approx(Z_FIELDWISE_EXPECTED, rel=2e-3)


def test_z_goes_to_one_at_low_pressure():
    # Ideal-gas limit: as ppr -> 0, z -> 1.
    z = z_brill_beggs(0.01, 1.645)
    assert z == pytest.approx(1.0, abs=0.005)


def test_bg_fieldwise_reservoir():
    bg = bg_ft3_per_scf(Z_FIELDWISE_EXPECTED, P_RES_PSIA, T_RES_DEGF)
    assert bg == pytest.approx(BG_EXPECTED_FT3_PER_SCF, rel=1e-3)


def test_gas_density_fieldwise_reservoir():
    rho = rho_g_lbm_per_ft3(GAMMA_G, Z_FIELDWISE_EXPECTED, P_RES_PSIA, T_RES_DEGF)
    assert rho == pytest.approx(RHO_G_EXPECTED_LBM_PER_FT3, rel=1e-3)


def test_z_brill_beggs_warns_outside_tpr_range():
    # Tpr 1.1 is below the commonly quoted range (1.2-2.4), but the maths still works.
    with pytest.warns(UserWarning):
        z_brill_beggs(2.0, 1.1)


def test_z_brill_beggs_raises_below_tpr_0_92():
    # Below Tpr = 0.92 the square root in A fails.
    with pytest.raises(ValueError):
        z_brill_beggs(2.0, 0.9)


def test_z_brill_beggs_raises_for_negative_ppr():
    with pytest.raises(ValueError):
        z_brill_beggs(-1.0, 1.645)


def test_bg_and_density_raise_for_zero_pressure():
    with pytest.raises(ValueError):
        bg_ft3_per_scf(0.886, 0.0, 200.0)
    with pytest.raises(ValueError):
        rho_g_lbm_per_ft3(0.75, 0.886, 0.0, 200.0)

def test_mu1_hc_matches_guo_table_2_3():
    # Uncorrected (hydrocarbon) gas viscosity at 14.7 psia, gamma_g 0.65, 180 degF.
    assert mu1_hc_cp(0.65, 180.0) == pytest.approx(0.012174, rel=1e-3)


def test_mu_g_matches_guo_example_2_3():
    # Table 2.3 gives the corrected mu1 for its sour gas, so feed it in directly.
    ppr = 10000.0 / 697.164
    tpr = (180.0 + 459.67) / 345.357
    assert mu_g_cp(0.013380, ppr, tpr) == pytest.approx(0.035843, rel=5e-3)


def test_mu_g_fieldwise_reservoir():
    mu1 = mu1_hc_cp(0.75, 200.0)
    assert mu1 == pytest.approx(0.012065, rel=1e-3)
    ppc_psia, tpc_degR = pseudo_critical_from_sg(0.75)
    mu_g = mu_g_cp(mu1, 4000.0 / ppc_psia, (200.0 + 459.67) / tpc_degR)
    assert mu_g == pytest.approx(0.02348, rel=2e-3)


def test_mu_g_returns_mu1_below_ppr_1():
    # Separator (ppr ~0.25): Dempsey is outside its range, so mu_g = mu1.
    assert mu_g_cp(0.012065, 0.25, 1.645) == pytest.approx(0.012065)

def test_gas_density_matches_guo_table_2_5():
    # Guo Table 2.5 (p. 30): 2,000 psia, 200 degF, gamma_g 0.7, z 0.836184 -> 6.849296 lbm/ft3.
    # (Example 2.5's text says 0.65 / 5,000 psia / 180 degF; the table shows these inputs.)
    rho = rho_g_lbm_per_ft3(0.7, 0.836184, 2000.0, 200.0)
    assert rho == pytest.approx(6.849296, rel=1e-3)