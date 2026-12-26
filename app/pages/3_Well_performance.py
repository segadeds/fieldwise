"""Well performance: inflow (IPR) for each Fieldwise well (Module 2, Week 6).

Tubing (VLP) and the operating point are added in Week 8.
"""

from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from fieldwise.config import load_field
from fieldwise.pvt.black_oil import pb_standing_psia
from fieldwise.wells.inflow import q_oil_composite_stbd

FIELD_YAML = Path(__file__).resolve().parents[2] / "field.yaml"

st.set_page_config(page_title="Well performance", page_icon="🛢️", layout="wide")
st.title("Well performance")
st.caption("Learning exercise only. Fictional field. Not a design tool.")

field = load_field(FIELD_YAML)
res = field.reservoir

# Bubble point from the Module 1 PVT code (Standing), not typed in. D-005: 2,798 psia.
pb_psia = pb_standing_psia(res.gor_scf_per_stb, res.gas_sg, res.api_deg, res.t_res_degf)

# --- Inputs ------------------------------------------------------------------
st.sidebar.header("Well inputs")
wells_by_name = {w.name: w for w in field.wells}
well_name = st.sidebar.selectbox("Well", list(wells_by_name))
well = wells_by_name[well_name]

# The slider starts just above pb: the composite IPR needs p_res > pb.
# Plain Vogel (p_res below pb) comes later, when Module 4 depletes the reservoir.
p_res_min_psia = float(np.ceil((pb_psia + 50) / 50) * 50)
p_res_psia = st.sidebar.slider(
    "Average reservoir pressure (psia)",
    p_res_min_psia,
    4500.0,
    float(res.p_res_psia),
    50.0,
)
st.sidebar.caption(
    f"Bubble point {pb_psia:,.0f} psia (Standing, D-005). "
    "Below it the reservoir would be two-phase, which this page doesn't model yet."
)
show_all = st.sidebar.checkbox("Show all wells on the chart", value=False)

pi_stbd_per_psi = well.pi_stbd_per_psi


# --- Physics -----------------------------------------------------------------
def ipr_curve(pi, p_res):
    """IPR points from pwf = p_res (no flow) down to pwf = 0 (largest rate)."""
    pwf_psia = np.linspace(p_res, 0.0, 200)
    q_stbd = np.array([q_oil_composite_stbd(pi, p_res, pb_psia, p) for p in pwf_psia])
    return q_stbd, pwf_psia


q_stbd, pwf_psia = ipr_curve(pi_stbd_per_psi, p_res_psia)
q_at_pb_stbd = q_oil_composite_stbd(pi_stbd_per_psi, p_res_psia, pb_psia, pb_psia)
q_max_stbd = q_oil_composite_stbd(pi_stbd_per_psi, p_res_psia, pb_psia, 0.0)

# --- Chart -------------------------------------------------------------------
fig = go.Figure()
if show_all:
    for w in field.wells:
        if w.name == well_name:
            continue
        q_w, pwf_w = ipr_curve(w.pi_stbd_per_psi, p_res_psia)
        fig.add_trace(
            go.Scatter(
                x=q_w, y=pwf_w, mode="lines", name=w.name,
                line={"width": 1, "color": "lightgray"},
            )
        )

fig.add_trace(
    go.Scatter(
        x=q_stbd, y=pwf_psia, mode="lines", name=f"{well_name} IPR",
        line={"width": 3},
        hovertemplate="q = %{x:,.0f} STB/d<br>pwf = %{y:,.0f} psia<extra></extra>",
    )
)
fig.add_hline(
    y=pb_psia, line_dash="dash", line_color="firebrick",
    annotation_text=f"bubble point {pb_psia:,.0f} psia",
    annotation_position="top right",
)
fig.add_trace(
    go.Scatter(
        x=[q_at_pb_stbd], y=[pb_psia], mode="markers", name="Straight line ends",
        marker={"size": 10, "color": "firebrick"},
    )
)
fig.update_layout(
    xaxis_title="Oil rate, q (STB/d)",
    yaxis_title="Flowing bottomhole pressure, pwf (psia)",
    yaxis_range=[0, 4600],
    xaxis_rangemode="tozero",
    height=550,
    legend={"orientation": "h", "y": -0.2},
)

left, right = st.columns([3, 2])
with left:
    st.plotly_chart(fig, width="stretch")

with right:
    st.subheader(well_name)
    st.dataframe(
        pd.DataFrame(
            {
                "Value": [
                    f"{pi_stbd_per_psi:.1f}",
                    f"{well.skin:g}",
                    f"{q_at_pb_stbd:,.0f}",
                    f"{q_max_stbd:,.0f}",
                ]
            },
            index=[
                "PI (STB/d/psi), measured",
                "Skin",
                "Rate at pwf = pb (STB/d)",
                "Rate at pwf = 0 (STB/d)",
            ],
        ),
        width="stretch",
    )
    st.markdown(
        """
**How to read it**
- Above the dashed line only oil flows, so the IPR is straight with slope −1/PI.
- Below it, gas comes out of the oil near the well and the curve bends
  (composite IPR: straight line, then Vogel).
- Where the well actually flows depends on its tubing (VLP), added in Week 8.
"""
    )

with st.expander("Assumptions and validity"):
    st.markdown(
        f"""
- Composite IPR, Guo (2nd ed., 2017), Ch. 3, sections 3.5–3.6.
- PI is the **measured** value from `field.yaml`; it already includes the current
  skin (D-003). Skin is shown but not used in the calculation yet.
- PI is held constant: pseudo-steady state, single-phase above pb.
- Vogel (below pb) is an empirical fit for solution-gas-drive reservoirs.
- Reservoir pressure must stay above pb ({pb_psia:,.0f} psia).
- W-6's extra free gas (producing GOR 1,200 scf/STB, D-005) is not modelled in the IPR.
- Rate at pwf = 0 is a theoretical limit; no real well can reach it.
- Oil rate only; water cut is not applied yet.
"""
    )
