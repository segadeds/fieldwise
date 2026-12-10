"""Tests for the Standing black-oil correlations (Guo Ch. 2).

These check the physics (shape and limits), so they don't depend on a
worked example. Fieldwise inputs: Rsb = 600 scf/STB, gas_sg = 0.75,
API = 32, T = 200 degF (see field.yaml and DECISIONS.md D-005).
"""

import pytest

from fieldwise.pvt.black_oil import (
    oil_sg_from_api,
    pb_standing_psia,
    rs_standing_scf_per_stb,
)

# Fieldwise fluid
RSB_SCF_PER_STB = 600
GAS_SG = 0.75
API_DEG = 32
T_DEGF = 200


@pytest.fixture
def pb_psia():
    return pb_standing_psia(RSB_SCF_PER_STB, GAS_SG, API_DEG, T_DEGF)


def rs_at(p_psia, pb_psia):
    """Short helper: Fieldwise Rs at a given pressure."""
    return rs_standing_scf_per_stb(
        p_psia, pb_psia, RSB_SCF_PER_STB, GAS_SG, API_DEG, T_DEGF
    )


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
