"""Tests for the Standing black-oil correlations (Guo Ch. 2).

These check the physics (shape and limits), so they don't depend on a
worked example. Fieldwise inputs: Rsb = 600 scf/STB, gas_sg = 0.75,
API = 32, T = 200 degF (see field.yaml and DECISIONS.md D-005).
"""

import pytest

from fieldwise.pvt.black_oil import (
    bo_standing_rb_per_stb,
    bo_undersat_rb_per_stb,
    oil_density_lbm_per_ft3,
    oil_sg_from_api,
    pb_standing_psia,
    rs_standing_scf_per_stb,
)

# Fieldwise fluid
RSB_SCF_PER_STB = 600
GAS_SG = 0.75
API_DEG = 32
T_DEGF = 200
CO_PER_PSI = 1e-5  # ASSUMPTION: typical black-oil value until the Week 4 correlation


@pytest.fixture
def pb_psia():
    return pb_standing_psia(RSB_SCF_PER_STB, GAS_SG, API_DEG, T_DEGF)


def rs_at(p_psia, pb_psia):
    """Short helper: Fieldwise Rs at a given pressure."""
    return rs_standing_scf_per_stb(
        p_psia, pb_psia, RSB_SCF_PER_STB, GAS_SG, API_DEG, T_DEGF
    )


def bo_at(p_psia, pb_psia):
    """Short helper: Fieldwise Bo at a given pressure.

    Picks the right equation: Standing at or below pb, compressibility above pb.
    """
    bob_rb_per_stb = bo_standing_rb_per_stb(RSB_SCF_PER_STB, GAS_SG, API_DEG, T_DEGF)
    if p_psia > pb_psia:
        return bo_undersat_rb_per_stb(p_psia, pb_psia, bob_rb_per_stb, CO_PER_PSI)
    return bo_standing_rb_per_stb(rs_at(p_psia, pb_psia), GAS_SG, API_DEG, T_DEGF)


def test_oil_sg_api_10_is_water():
    # The API scale is defined so that 10 degAPI has the same density as water.
    assert oil_sg_from_api(10) == pytest.approx(1.0)


def test_fieldwise_bubble_point(pb_psia):
    # Hand calculation (D-005): pb = 2,798 psia.
    assert pb_psia == pytest.approx(2798, rel=0.001)


@pytest.mark.parametrize("p_psia", [3000, 4000])
def test_rs_capped_above_pb(p_psia, pb_psia):
    # Above pb all the gas is already dissolved, so Rs stays at Rsb.
    assert rs_at(p_psia, pb_psia) == RSB_SCF_PER_STB


def test_rs_falls_below_pb(pb_psia):
    # Below pb gas comes out of solution, so Rs drops as pressure drops.
    assert rs_at(1000, pb_psia) < rs_at(2000, pb_psia) < RSB_SCF_PER_STB


def test_fieldwise_bob():
    # Bo at the bubble point (Rs = Rsb = 600). Below 2.0, as a black oil should be.
    bob_rb_per_stb = bo_standing_rb_per_stb(RSB_SCF_PER_STB, GAS_SG, API_DEG, T_DEGF)
    assert bob_rb_per_stb == pytest.approx(1.346, rel=0.001)


def test_bo_continuous_at_pb(pb_psia):
    # The two Bo equations must meet at pb, so the curve has no jump.
    bob_rb_per_stb = bo_standing_rb_per_stb(RSB_SCF_PER_STB, GAS_SG, API_DEG, T_DEGF)
    bo_above_rb_per_stb = bo_undersat_rb_per_stb(
        pb_psia, pb_psia, bob_rb_per_stb, CO_PER_PSI
    )
    assert bo_above_rb_per_stb == pytest.approx(bob_rb_per_stb)


def test_bo_peaks_at_pb(pb_psia):
    # Below pb gas leaves the oil (shrinks); above pb the oil is squeezed.
    bob_rb_per_stb = bo_at(pb_psia, pb_psia)
    assert bo_at(2000, pb_psia) < bob_rb_per_stb
    assert bo_at(4000, pb_psia) < bob_rb_per_stb


def test_bo_undersat_rejects_below_pb(pb_psia):
    # The compressibility equation is only valid at or above pb.
    with pytest.raises(ValueError):
        bo_undersat_rb_per_stb(2000, pb_psia, 1.346, CO_PER_PSI)


# --- Book check: Guo et al., 2nd ed. (2017), Example Problem 2.1, Table 2.1, p. 23 ---
# Inputs: Rs = 600 scf/STB, gas_sg = 0.77, API = 35, T = 140 degF.
# (The book's pb of 2,745 psia is a measured value, so it is not tested here:
#  Standing's correlation gives about 2,215 psia for these inputs.)


def test_guo_example_2_1_oil_sg():
    assert oil_sg_from_api(35) == pytest.approx(0.8498, rel=0.001)


def test_guo_example_2_1_density():
    rho_oil_lbm_per_ft3 = oil_density_lbm_per_ft3(600, 0.77, 35, 140)
    assert rho_oil_lbm_per_ft3 == pytest.approx(44.90, rel=0.001)


# --- Book check: McCain, 2nd ed., Example 11-12, p. 322 (Eq. 11-6) ---
# Inputs: Bob = 1.467 rb/STB, co = 15.4e-6 1/psi, pb = 2,635 psia, p = 5,015 psia.
# Book answer: Bo = 1.414 rb/STB.


def test_mccain_example_11_12_bo_above_pb():
    bo_rb_per_stb = bo_undersat_rb_per_stb(5015, 2635, 1.467, 15.4e-6)
    assert bo_rb_per_stb == pytest.approx(1.414, rel=1e-3)
