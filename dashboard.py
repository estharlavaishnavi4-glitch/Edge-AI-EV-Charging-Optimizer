
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent
model_path = BASE_DIR / "ev_priority_model.pkl"

# Page settings
st.set_page_config(
    page_title="Smart EV Charging Optimizer",
    page_icon="🔋",
    layout="wide"
)

st.title("🔋 Smart EV Charging Station Optimizer")
st.subheader("Edge AI Based EV Charging Monitoring Dashboard")

st.write("Monitor electric vehicles and optimize charging using AI.")

# Load AI model
if not model_path.exists():
    st.error("AI model not found. Run python ai_model.py first.")
    st.stop()

model = joblib.load(model_path)

# Station settings
st.sidebar.header("Charging Station Settings")

capacity = st.sidebar.slider(
    "Station Power Capacity (kW)",
    min_value=1,
    max_value=20,
    value=6
)

st.subheader("Enter EV Information")

default_batteries = [15, 45, 85]
ev_data = []

# Input details for three vehicles
for i in range(1, 4):

    st.markdown(f"### 🚗 EV {i}")

    col1, col2, col3 = st.columns(3)

    with col1:
        battery = st.slider(
            f"Battery Level (%)",
            0, 100, default_batteries[i-1],
            key=f"battery_{i}"
        )

    with col2:
        demand = st.number_input(
            "Power Demand (kW)",
            min_value=1,
            max_value=10,
            value=3,
            key=f"demand_{i}"
        )

    with col3:
        temperature = st.number_input(
            "Temperature (°C)",
            min_value=0,
            max_value=80,
            value=30,
            key=f"temperature_{i}"
        )

    ev_data.append({
        "Vehicle": f"EV{i}",
        "Battery": battery,
        "Demand": demand,
        "Temperature": temperature
    })

# Optimization button
if st.button("⚡ Optimize Charging"):

    results = []

    for ev in ev_data:

        input_data = pd.DataFrame(
            [[ev["Battery"], ev["Demand"], ev["Temperature"]]],
            columns=["battery", "demand", "temperature"]
        )

        priority = model.predict(input_data)[0]

        results.append({
            **ev,
            "Priority": priority
        })

    # Sort by AI priority
    priority_order = {
        "High": 0,
        "Medium": 1,
        "Low": 2
    }

    results.sort(
        key=lambda x: (
            priority_order.get(x["Priority"], 3),
            x["Battery"]
        )
    )

    # Allocate station power
    remaining = capacity

    for ev in results:

        allocated = min(ev["Demand"], remaining)

        ev["Power Allocated"] = allocated
        ev["Status"] = "CHARGING" if allocated > 0 else "WAITING"

        remaining -= allocated

    # Display results
    df = pd.DataFrame(results)

    st.subheader("📊 AI Charging Results")

    col1, col2, col3 = st.columns(3)

    col1.metric("Station Capacity", f"{capacity} kW")
    col2.metric("Power Used", f"{capacity - remaining} kW")
    col3.metric("Unused Power", f"{remaining} kW")

    st.dataframe(df, use_container_width=True)

    st.subheader("⚡ Power Allocation Chart")

    chart_data = df.set_index("Vehicle")["Power Allocated"]
    st.bar_chart(chart_data)

    st.success("Charging optimization completed!")

    st.info(
        "This is an educational simulation using a locally loaded "
        "AI model and sample data."
    )
