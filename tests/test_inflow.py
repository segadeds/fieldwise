"""Tests for wells/inflow.py (straight-line and composite IPR).

Expected values are worked out from the equations in Guo (2nd ed., 2017), Ch. 3,
sections 3.5-3.6, for Fieldwise: p_res = 4,000 psia, pb = 2,798 psia (D-005).
Fieldwise is fictional; these are teaching values, not design values.
"""

import pytest

from fieldwise.wells.inflow import (
    pi_from_test_stbd_per_psi,
    q_oil_composite_stbd,
    q_oil_straight_stbd,
)

P_RES_PSIA = 4000.0
PB_PSIA = 2798.0
REL = 1e-3  # same tolerance as Module 1


# --- Straight line (pwf at or above pb) ---------------------------------------


def test_straight_line_w1():
    q = q_oil_straight_stbd(3.5, P_RES_PSIA, 3000.0)
    assert q == pytest.approx(3500.0, rel=REL)


def test_straight_line_shut_in_gives_zero():
    # pwf = p_res: no drawdown, no flow
    assert q_oil_straight_stbd(2.0, P_RES_PSIA, P_RES_PSIA) == pytest.approx(0.0)


# --- Composite IPR -------------------------------------------------------------


@pytest.mark.parametrize(
    ("pi_stbd_per_psi", "pwf_psia", "expected_q_stbd"),
    [
        (3.5, 3000.0, 3500.0),  # W-1, above pb: must equal the straight line
        (3.5, 2798.0, 4207.0),  # W-1, at pb: both pieces meet
        (3.5, 2000.0, 6646.0),  # W-1, below pb
        (3.5, 0.0, 9647.6),  # W-1, pwf = 0: the largest possible rate
        (0.6, 1000.0, 1491.9),  # W-5, weak well
        (2.0, 4000.0, 0.0),  # W-2, shut in
        (2.0, 1500.0, 4464.8),  # W-2, below pb
    ],
)
def test_composite_values(pi_stbd_per_psi, pwf_psia, expected_q_stbd):
    q = q_oil_composite_stbd(pi_stbd_per_psi, P_RES_PSIA, PB_PSIA, pwf_psia)
    assert q == pytest.approx(expected_q_stbd, rel=REL, abs=1e-9)


def test_composite_matches_straight_line_above_pb():
    q_straight = q_oil_straight_stbd(2.0, P_RES_PSIA, 3500.0)
    q_comp = q_oil_composite_stbd(2.0, P_RES_PSIA, PB_PSIA, 3500.0)
    assert q_comp == pytest.approx(q_straight, rel=1e-12)


def test_composite_is_continuous_at_pb():
    # Just above and just below pb should give almost the same rate (no jump)
    q_above = q_oil_composite_stbd(3.5, P_RES_PSIA, PB_PSIA, PB_PSIA + 0.01)
    q_below = q_oil_composite_stbd(3.5, P_RES_PSIA, PB_PSIA, PB_PSIA - 0.01)
    assert q_above == pytest.approx(q_below, rel=1e-4)


def test_composite_rate_rises_as_pwf_falls():
    pwfs = [4000.0, 3500.0, 2798.0, 2000.0, 1000.0, 0.0]
    rates = [q_oil_composite_stbd(2.0, P_RES_PSIA, PB_PSIA, p) for p in pwfs]
    assert rates == sorted(rates)


# --- PI from a well test ---------------------------------------------------------


def test_pi_from_test_above_pb():
    # W-2 test at 3,200 psia: q = 2.0 * 800 = 1,600 STB/d
    pi = pi_from_test_stbd_per_psi(1600.0, P_RES_PSIA, PB_PSIA, 3200.0)
    assert pi == pytest.approx(2.0, rel=REL)


def test_pi_from_test_below_pb_round_trip():
    # W-2 at pwf = 2,000 psia makes 3,797.7 STB/d on the composite IPR.
    # Feeding that test point back in must return the PI we started with.
    pi = pi_from_test_stbd_per_psi(3797.7, P_RES_PSIA, PB_PSIA, 2000.0)
    assert pi == pytest.approx(2.0, rel=REL)


@pytest.mark.parametrize("pwf_psia", [3500.0, 2798.0, 2000.0, 500.0])
def test_pi_round_trip_any_pwf(pwf_psia):
    q = q_oil_composite_stbd(2.5, P_RES_PSIA, PB_PSIA, pwf_psia)
    pi = pi_from_test_stbd_per_psi(q, P_RES_PSIA, PB_PSIA, pwf_psia)
    assert pi == pytest.approx(2.5, rel=1e-9)


# --- Errors ----------------------------------------------------------------------


@pytest.mark.parametrize(
    "func",
    [
        lambda: q_oil_straight_stbd(2.0, P_RES_PSIA, 4100.0),
        lambda: q_oil_composite_stbd(2.0, P_RES_PSIA, PB_PSIA, 4100.0),
        lambda: pi_from_test_stbd_per_psi(1000.0, P_RES_PSIA, PB_PSIA, 4100.0),
    ],
)
def test_pwf_above_p_res_raises(func):
    with pytest.raises(ValueError):
        func()


@pytest.mark.parametrize(
    "func",
    [
        lambda: q_oil_straight_stbd(2.0, P_RES_PSIA, -10.0),
        lambda: q_oil_composite_stbd(2.0, P_RES_PSIA, PB_PSIA, -10.0),
        lambda: pi_from_test_stbd_per_psi(1000.0, P_RES_PSIA, PB_PSIA, -10.0),
    ],
)
def test_negative_pwf_raises(func):
    with pytest.raises(ValueError):
        func()


def test_p_res_below_pb_raises():
    # p_res < pb is plain Vogel, not covered yet
    with pytest.raises(ValueError):
        q_oil_composite_stbd(2.0, 2500.0, PB_PSIA, 1000.0)
    with pytest.raises(ValueError):
        pi_from_test_stbd_per_psi(1000.0, 2500.0, PB_PSIA, 1000.0)
