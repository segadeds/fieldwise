"""Fluid lab: Fieldwise oil and gas properties against pressure (Module 1)."""

import re
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from plotly.subplots import make_subplots

from fieldwise.config import load_field
from fieldwise.pvt.black_oil import (
    bo_standing_rb_per_stb,
    bo_undersat_rb_per_stb,
    dead_oil_viscosity_cp,
    pb_standing_psia,
    rs_standing_scf_per_stb,
    saturated_oil_viscosity_cp,
    undersaturated_oil_viscosity_cp,
)
from fieldwise.pvt.gas import (
    bg_ft3_per_scf,
    mu1_hc_cp,
    mu_g_cp,
    pseudo_critical_from_sg,
    rho_g_lbm_per_ft3,
    z_brill_beggs,
)
from fieldwise.units import psig_to_psia

FIELD_YAML = Path(__file__).resolve().parents[2] / "field.yaml"
CO_ASSUMED_PER_PSI = 1e-5  # assumed oil compressibility, DECISIONS.md D-006
DEGF_TO_DEGR = 459.67

st.set_page_config(page_title="Fluid lab", page_icon="🛢️", layout="wide")
st.title("Fluid lab")
st.caption("Learning exercise only. Not a design tool.")

field = load_field(FIELD_YAML)
res = field.reservoir
p_sep_psia = psig_to_psia(field.facility.p_sep_psig)

# --- Inputs ----------------------------------------------------------------
st.sidebar.header("Fluid inputs")
api_deg = st.sidebar.slider("Oil gravity (°API)", 15.0, 50.0, float(res.api_deg), 0.5)
rsb_scf_per_stb = st.sidebar.slider(
    "Solution GOR, Rsb (scf/STB)", 100.0, 1400.0, float(res.gor_scf_per_stb), 10.0
)
gas_sg = st.sidebar.slider("Gas gravity (air = 1)", 0.60, 0.95, float(res.gas_sg), 0.01)
t_degf = st.sidebar.slider("Temperature (°F)", 100.0, 250.0, float(res.t_res_degf), 5.0)
st.sidebar.caption(f"Oil compressibility co = {CO_ASSUMED_PER_PSI:g} 1/psi (assumed, D-006).")


def fluid_at(p_psia, pb_psia, mu_od_cp, mu_ob_cp, bob_rb_per_stb, ppc_psia, tpc_degr):
    """All oil and gas properties at one pressure, using the fieldwise.pvt functions."""
    rs = rs_standing_scf_per_stb(p_psia, pb_psia, rsb_scf_per_stb, gas_sg, api_deg, t_degf)
    if p_psia <= pb_psia:
        bo = bo_standing_rb_per_stb(rs, gas_sg, api_deg, t_degf)
        mu_o = saturated_oil_viscosity_cp(mu_od_cp, rs)
    else:
        bo = bo_undersat_rb_per_stb(p_psia, pb_psia, bob_rb_per_stb, CO_ASSUMED_PER_PSI)
        mu_o = undersaturated_oil_viscosity_cp(mu_ob_cp, p_psia, pb_psia)

    ppr = p_psia / ppc_psia
    tpr = (t_degf + DEGF_TO_DEGR) / tpc_degr
    z = z_brill_beggs(ppr, tpr)
    return {
        "Rs (scf/STB)": rs,
        "Bo (rb/STB)": bo,
        "μo (cp)": mu_o,
        "z": z,
        "Bg (ft³/scf)": bg_ft3_per_scf(z, p_psia, t_degf),
        "Gas density (lbm/ft³)": rho_g_lbm_per_ft3(gas_sg, z, p_psia, t_degf),
        "μg (cp)": mu_g_cp(mu1_hc_cp(gas_sg, t_degf), ppr, tpr),
    }


# Collect every validity warning from the PVT functions and show them once, on the page.
with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")

    pb_psia = pb_standing_psia(rsb_scf_per_stb, gas_sg, api_deg, t_degf)
    mu_od_cp = dead_oil_viscosity_cp(api_deg, t_degf)
    mu_ob_cp = saturated_oil_viscosity_cp(mu_od_cp, rsb_scf_per_stb)
    bob_rb_per_stb = bo_standing_rb_per_stb(rsb_scf_per_stb, gas_sg, api_deg, t_degf)
    ppc_psia, tpc_degr = pseudo_critical_from_sg(gas_sg)
    args = (pb_psia, mu_od_cp, mu_ob_cp, bob_rb_per_stb, ppc_psia, tpc_degr)

    p_grid_psia = np.unique(np.append(np.linspace(15.0, 5000.0, 200), pb_psia))
    curves = pd.DataFrame([fluid_at(p, *args) for p in p_grid_psia])
    curves.insert(0, "p (psia)", p_grid_psia)

    points = {
        f"Reservoir ({res.p_res_psia:,.0f} psia)": res.p_res_psia,
        f"Separator ({p_sep_psia:.1f} psia)": p_sep_psia,
    }
    table = pd.DataFrame({name: fluid_at(p, *args) for name, p in points.items()}).T

# --- Headline numbers ------------------------------------------------------
col1, col2, col3 = st.columns(3)
col1.metric("Bubble point (Standing)", f"{pb_psia:,.0f} psia")
col2.metric("Reservoir pressure", f"{res.p_res_psia:,.0f} psia")
col3.metric(
    "Reservoir state",
    "Undersaturated" if res.p_res_psia > pb_psia else "Saturated",
)

# --- Charts ----------------------------------------------------------------
st.subheader("Properties against pressure")
panels = ["Rs (scf/STB)", "Bo (rb/STB)", "μo (cp)", "z"]
fig = make_subplots(rows=2, cols=2, subplot_titles=panels, horizontal_spacing=0.1)
for i, name in enumerate(panels):
    row, col = divmod(i, 2)
    fig.add_trace(
        go.Scatter(x=curves["p (psia)"], y=curves[name], mode="lines", name=name,
                   showlegend=False),
        row=row + 1, col=col + 1,
    )
    fig.add_vline(x=pb_psia, line_dash="dash", line_color="gray", row=row + 1, col=col + 1)
    fig.update_xaxes(title_text="Pressure (psia)", row=row + 1, col=col + 1)
fig.update_layout(height=650, margin={"t": 40, "b": 40})
st.plotly_chart(fig, width="stretch")
st.caption(f"Dashed line: bubble point, {pb_psia:,.0f} psia.")

# --- Table -----------------------------------------------------------------
st.subheader("Fieldwise fluid at reservoir and separator pressure")
st.dataframe(
    table.style.format({
        "Rs (scf/STB)": "{:.0f}", "Bo (rb/STB)": "{:.3f}", "μo (cp)": "{:.3f}",
        "z": "{:.3f}", "Bg (ft³/scf)": "{:.5f}", "Gas density (lbm/ft³)": "{:.2f}",
        "μg (cp)": "{:.4f}",
    }),
    width="stretch",
)
st.caption(
    "Both rows use the temperature slider. A separator temperature is not in "
    "field.yaml yet, so the separator row is at reservoir temperature (an assumption)."
)

# --- Validity warnings -----------------------------------------------------
# Group repeats of the same warning (same text apart from the numbers) into one line.
groups = {}
for w in caught:
    msg = str(w.message)
    key = re.sub(r"\d[\d.,]*(e-?\d+)?", "#", msg)
    groups.setdefault(key, []).append(msg)
if groups:
    with st.expander(f"Validity warnings ({len(groups)})"):
        st.caption("Inputs outside a correlation's data range. Results there are less reliable.")
        for msgs in groups.values():
            extra = f" (and {len(msgs) - 1} more points)" if len(msgs) > 1 else ""
            st.write(f"- {msgs[0]}{extra}")