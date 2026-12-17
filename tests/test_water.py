import pytest

from fieldwise.pvt.water import BW_ASSUMED_RB_PER_STB, mu_w_cp, rho_w_lbm_per_ft3


def test_rho_w_fresh_water():
    assert rho_w_lbm_per_ft3(0.0) == pytest.approx(62.4)


def test_rho_w_fieldwise_brine():
    # Fieldwise assumed salinity: 3 % TDS.
    assert rho_w_lbm_per_ft3(3.0) == pytest.approx(63.84)


def test_mu_w_fieldwise_reservoir():
    assert mu_w_cp(200.0) == pytest.approx(0.3521, rel=1e-3)


def test_mu_w_falls_as_temperature_rises():
    assert mu_w_cp(100.0) > mu_w_cp(200.0)


def test_bw_assumed_is_one():
    assert BW_ASSUMED_RB_PER_STB == 1.0


def test_water_inputs_raise():
    with pytest.raises(ValueError):
        rho_w_lbm_per_ft3(-1.0)
    with pytest.raises(ValueError):
        mu_w_cp(0.0)