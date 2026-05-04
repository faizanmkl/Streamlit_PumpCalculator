import streamlit as st

# Page title
st.set_page_config(page_title="Power Pump Calculator")

st.title("⚡ Power Pump Calculator")

st.write("""
This application calculates the power required for a pump.
""")

# User Inputs
flow_rate = st.number_input(
    "Enter Flow Rate (m³/s)",
    min_value=0.0,
    value=0.05,
    step=0.01
)

head = st.number_input(
    "Enter Head Height (m)",
    min_value=0.0,
    value=20.0,
    step=1.0
)

efficiency = st.number_input(
    "Enter Efficiency (%)",
    min_value=1.0,
    max_value=100.0,
    value=80.0,
    step=1.0
)

# Constants
density = 1000      # kg/m³ for water
gravity = 9.81      # m/s²

# Calculate button
if st.button("Calculate Power"):

    # Convert efficiency to decimal
    efficiency_decimal = efficiency / 100

    # Power calculation
    power_watts = (
        density * gravity * flow_rate * head
    ) / efficiency_decimal

    power_kw = power_watts / 1000
    horsepower = power_watts / 746

    # Results
    st.success("Calculation Completed Successfully")

    st.subheader("Results")

    st.write(f"### Power in Watts: {power_watts:.2f} W")
    st.write(f"### Power in Kilowatts: {power_kw:.2f} kW")
    st.write(f"### Horsepower: {horsepower:.2f} HP")

# Formula section
st.markdown("---")

st.subheader("Formula Used")

st.latex(r"P = \frac{\rho g Q H}{\eta}")

st.write("""
Where:

- P = Power (Watts)
- ρ = Density of liquid (kg/m³)
- g = Gravity (9.81 m/s²)
- Q = Flow Rate (m³/s)
- H = Head Height (m)
- η = Efficiency
""")