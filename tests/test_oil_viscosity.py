"""Tests for the oil viscosity correlations (Guo Ch. 2, Standing's fits).

Expected values are from the Week 4 hand calculation (LEARNING_LOG.md, Task 2),
not from the code. Fieldwise inputs: API = 32, T = 200 degF, Rsb = 600 scf/STB,
pb = 2,798 psia (DECISIONS.md D-005, D-006).
"""

import warnings

import pytest

from fieldwise.pvt.black_oil import (
    dead_oil_viscosity_cp,
    saturated_oil_viscosity_cp,
    undersaturated_oil_viscosity_cp,
)

# Fieldwise fluid
API_DEG = 32
T_DEGF = 200
RSB_SCF_PER_STB = 600
PB_PSIA = 2798

# Hand-calculated values (Task 2)
MU_OD_CP = 1.823
MU_OB_CP = 0.6411


# --- Fieldwise values -------------------------------------------------------


def test_fieldwise_dead_oil_viscosity():
    assert dead_oil_viscosity_cp(API_DEG, T_DEGF) == pytest.approx(MU_OD_CP, rel=1e-3)


def test_fieldwise_bubble_point_viscosity():
    mu_ob_cp = saturated_oil_viscosity_cp(MU_OD_CP, RSB_SCF_PER_STB)
    assert mu_ob_cp == pytest.approx(MU_OB_CP, rel=1e-3)


@pytest.mark.parametrize(
    "p_psia, mu_o_expected_cp",
    [(3400, 0.8266), (4000, 1.011)],
)
def test_fieldwise_undersaturated_viscosity(p_psia, mu_o_expected_cp):
    mu_o_cp = undersaturated_oil_viscosity_cp(MU_OB_CP, p_psia, PB_PSIA)
    assert mu_o_cp == pytest.approx(mu_o_expected_cp, rel=1e-3)


# --- Physics checks ----------------------------------------------------------


def test_dissolved_gas_thins_the_oil():
    # Gas in solution lowers viscosity, so mu_ob < mu_od.
    assert saturated_oil_viscosity_cp(MU_OD_CP, RSB_SCF_PER_STB) < MU_OD_CP


def test_no_gas_gives_mu_od_to_the_0992():
    # With Rs = 0: a = 0 and b = 0.68 + 0.25 + 0.062 = 0.992.
    # Rs = 0 is outside the data range, so a warning is expected here.
    with pytest.warns(UserWarning):
        mu_cp = saturated_oil_viscosity_cp(MU_OD_CP, 0)
    assert mu_cp == pytest.approx(MU_OD_CP**0.992)


def test_undersaturated_equals_mu_ob_at_pb():
    # At p = pb the pressure term is zero, so the curve has no jump.
    assert undersaturated_oil_viscosity_cp(MU_OB_CP, PB_PSIA, PB_PSIA) == pytest.approx(
        MU_OB_CP
    )


def test_undersaturated_viscosity_rises_with_pressure():
    mu_3400_cp = undersaturated_oil_viscosity_cp(MU_OB_CP, 3400, PB_PSIA)
    mu_4000_cp = undersaturated_oil_viscosity_cp(MU_OB_CP, 4000, PB_PSIA)
    assert MU_OB_CP < mu_3400_cp < mu_4000_cp


def test_hotter_oil_is_thinner():
    assert dead_oil_viscosity_cp(API_DEG, 220) < dead_oil_viscosity_cp(API_DEG, 180)


# --- Guards: errors for impossible inputs ------------------------------------


def test_dead_oil_rejects_non_positive_api():
    with pytest.raises(ValueError):
        dead_oil_viscosity_cp(0, T_DEGF)


@pytest.mark.parametrize("mu_od_cp, rs_scf_per_stb", [(0, 600), (1.8, -10)])
def test_saturated_rejects_bad_inputs(mu_od_cp, rs_scf_per_stb):
    with pytest.raises(ValueError):
        saturated_oil_viscosity_cp(mu_od_cp, rs_scf_per_stb)


def test_undersaturated_rejects_pressure_below_pb():
    with pytest.raises(ValueError):
        undersaturated_oil_viscosity_cp(MU_OB_CP, 2000, PB_PSIA)


def test_undersaturated_rejects_non_positive_mu_ob():
    with pytest.raises(ValueError):
        undersaturated_oil_viscosity_cp(0, 3000, PB_PSIA)


# --- Guards: warnings outside the validity range -----------------------------


def test_dead_oil_warns_at_stock_tank_temperature():
    # 60 degF is the classic mistake: mu_od must use reservoir temperature.
    with pytest.warns(UserWarning):
        dead_oil_viscosity_cp(API_DEG, 60)


def test_saturated_warns_for_low_rs():
    with pytest.warns(UserWarning):
        saturated_oil_viscosity_cp(MU_OD_CP, 20)


def test_undersaturated_warns_above_range():
    with pytest.warns(UserWarning):
        undersaturated_oil_viscosity_cp(MU_OB_CP, 6000, PB_PSIA)


def test_no_warnings_for_fieldwise_inputs():
    # Fieldwise sits inside every range (LEARNING_LOG.md section 19),
    # so any warning here would be a false alarm.
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        mu_od_cp = dead_oil_viscosity_cp(API_DEG, T_DEGF)
        mu_ob_cp = saturated_oil_viscosity_cp(mu_od_cp, RSB_SCF_PER_STB)
        undersaturated_oil_viscosity_cp(mu_ob_cp, 4000, PB_PSIA)


# --- Book check: Guo et al., 2nd ed. (2017), Example Problem 2.1, Table 2.1, p. 23 ---
# Inputs: API = 35, T = 140 degF, Rs = 600 scf/STB, pb = 2,745 psia, p = 4,475 psia.
# Book answers: mu_od = 2.7956 cp, mu_ob = 0.8498 cp, mu_o = 1.4819 cp.


def test_guo_example_2_1_dead_oil_viscosity():
    assert dead_oil_viscosity_cp(35, 140) == pytest.approx(2.7956, rel=1e-3)


def test_guo_example_2_1_bubble_point_viscosity():
    # Starts from the book's mu_od, so this test checks only Eqs. 2.10-2.15.
    assert saturated_oil_viscosity_cp(2.7956, 600) == pytest.approx(0.8498, rel=1e-3)


def test_guo_example_2_1_undersaturated_viscosity():
    # Starts from the book's mu_ob, so this test checks only Eq. 2.16.
    mu_o_cp = undersaturated_oil_viscosity_cp(0.8498, 4475, 2745)
    assert mu_o_cp == pytest.approx(1.4819, rel=1e-3)
