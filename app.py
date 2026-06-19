import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import time

st.set_page_config(
    page_title="EnergyAlch AI",
    page_icon="⚡",
    layout="wide"
)

# --------------------------------------------------
# Header
# --------------------------------------------------
st.title("⚡ EnergyAlch AI")
st.subheader(
    "Real-Time Energy Monitoring, Optimization & Autonomous Energy Transformation"
)

st.markdown("""
EnergyAlch AI continuously monitors energy consumption across assets,
optimizes operational parameters, recommends energy source transitions,
and simulates efficiency improvements while preserving production quality
and throughput.
""")

# --------------------------------------------------
# Sidebar
# --------------------------------------------------
st.sidebar.header("Control Center")

num_assets = st.sidebar.slider(
    "Number of Assets",
    min_value=3,
    max_value=20,
    value=8
)

optimization_level = st.sidebar.selectbox(
    "Optimization Mode",
    [
        "Balanced",
        "Aggressive Savings",
        "Production Priority",
        "Net-Zero Focus"
    ]
)

refresh = st.sidebar.button("Refresh Simulation")

# --------------------------------------------------
# Generate Asset Data
# --------------------------------------------------
np.random.seed(int(time.time()) % 1000)

assets = [f"Asset-{i+1}" for i in range(num_assets)]

energy = np.random.randint(80, 600, num_assets)
throughput = np.random.randint(70, 100, num_assets)
quality = np.random.randint(92, 100, num_assets)

sources = np.random.choice(
    ["Grid", "Solar", "Wind", "Hybrid"],
    num_assets
)

df = pd.DataFrame({
    "Asset": assets,
    "Energy (kWh)": energy,
    "Throughput (%)": throughput,
    "Quality (%)": quality,
    "Energy Source": sources
})

# --------------------------------------------------
# KPIs
# --------------------------------------------------
total_energy = df["Energy (kWh)"].sum()
avg_quality = df["Quality (%)"].mean()
avg_throughput = df["Throughput (%)"].mean()

c1, c2, c3 = st.columns(3)

c1.metric(
    "Total Energy Consumption",
    f"{total_energy:,} kWh"
)

c2.metric(
    "Avg Production Quality",
    f"{avg_quality:.1f}%"
)

c3.metric(
    "Avg Throughput",
    f"{avg_throughput:.1f}%"
)

st.divider()

# --------------------------------------------------
# Asset Monitoring Table
# --------------------------------------------------
st.subheader("📊 Asset Energy Monitoring")

st.dataframe(
    df,
    use_container_width=True
)

# --------------------------------------------------
# Visualization
# --------------------------------------------------
col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        df,
        x="Asset",
        y="Energy (kWh)",
        color="Energy Source",
        title="Energy Consumption by Asset"
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig2 = px.scatter(
        df,
        x="Throughput (%)",
        y="Quality (%)",
        size="Energy (kWh)",
        color="Energy Source",
        hover_name="Asset",
        title="Production Performance"
    )
    st.plotly_chart(fig2, use_container_width=True)

# --------------------------------------------------
# AI Optimization Engine
# --------------------------------------------------
st.subheader("🧠 EnergyAlch Optimization Engine")

recommendations = []

for _, row in df.iterrows():

    if row["Energy (kWh)"] > 450:
        recommendations.append({
            "Asset": row["Asset"],
            "Recommendation":
                "Reduce peak load by 12% and optimize runtime schedule.",
            "Estimated Savings":
                f"{round(row['Energy (kWh)'] * 0.12, 1)} kWh"
        })

    elif row["Energy Source"] == "Grid":
        recommendations.append({
            "Asset": row["Asset"],
            "Recommendation":
                "Shift 30% load to renewable source.",
            "Estimated Savings":
                f"{round(row['Energy (kWh)'] * 0.08, 1)} kWh"
        })

recommendation_df = pd.DataFrame(recommendations)

if len(recommendation_df):
    st.dataframe(
        recommendation_df,
        use_container_width=True
    )
else:
    st.success("All assets are operating efficiently.")

# --------------------------------------------------
# Energy Transformation Simulation
# --------------------------------------------------
st.subheader("🔄 Transformation Simulator")

renewable_share = st.slider(
    "Renewable Energy Allocation (%)",
    0,
    100,
    50
)

efficiency_gain = st.slider(
    "Operational Efficiency Improvement (%)",
    0,
    30,
    10
)

projected_energy = total_energy * (
    1 - efficiency_gain / 100
)

co2_reduction = (
    total_energy - projected_energy
) * 0.45

st.info(
    f"""
Projected Energy Consumption: {projected_energy:,.0f} kWh

Estimated CO₂ Reduction: {co2_reduction:,.0f} kg

Renewable Energy Share: {renewable_share}%
"""
)

# --------------------------------------------------
# Autonomous Actions
# --------------------------------------------------
st.subheader("🤖 Autonomous Actions")

actions = []

for _, row in df.iterrows():

    if row["Energy (kWh)"] > 500:
        actions.append(
            f"✓ {row['Asset']} schedule optimized to off-peak hours."
        )

    if row["Energy Source"] == "Grid":
        actions.append(
            f"✓ {row['Asset']} transitioned to Hybrid energy profile."
        )

if actions:
    for action in actions:
        st.success(action)
else:
    st.success(
        "No autonomous interventions required."
    )

# --------------------------------------------------
# Sustainability Score
# --------------------------------------------------
st.subheader("🌱 Sustainability Score")

score = max(
    0,
    min(
        100,
        int(
            100
            - (total_energy / (num_assets * 10))
            + renewable_share * 0.3
        )
    )
)

st.progress(score / 100)

st.metric(
    "EnergyAlch Sustainability Index",
    f"{score}/100"
)

# --------------------------------------------------
# Footer
# --------------------------------------------------
st.divider()

st.caption(
    "EnergyAlch AI | Real-Time Energy Intelligence, Optimization, and Sustainable Operations"
)