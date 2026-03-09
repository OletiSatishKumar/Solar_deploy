import streamlit as st
import numpy as np
import pickle

# =====================================================
# LOAD TRAINED MODEL
# =====================================================
MODEL_PATH = "output/models/solar_power_xgboost.pkl"

with open(MODEL_PATH, "rb") as f:
    xgb_model = pickle.load(f)

# =====================================================
# PAGE CONFIG
# =====================================================
st.set_page_config(page_title="Solar Power Prediction", layout="centered")

st.title("☀️ Solar Power Generation Prediction Dashboard")
st.write(
    "Predict solar AC power generation using sensor and weather data."
)

# =====================================================
# INPUT SECTION
# =====================================================
st.subheader("Enter Sensor & Weather Inputs")

irradiation = st.slider("Irradiation", 0.0, 1.5, 0.5)
ambient_temp = st.number_input("Ambient Temperature (°C)", 10.0, 50.0, 28.0)
module_temp = st.number_input("Module Temperature (°C)", 10.0, 80.0, 40.0)

hour = st.slider("Hour of Day", 0, 23, 12)
day_of_year = st.slider("Day of Year", 1, 365, 150)
month = st.slider("Month", 1, 12, 6)

# =====================================================
# FEATURE ENGINEERING
# =====================================================
temp_diff = module_temp - ambient_temp
irr_temp_ratio = irradiation / (module_temp + 1)

X_new = np.array([[
    irradiation,
    ambient_temp,
    module_temp,
    temp_diff,
    irr_temp_ratio,
    hour,
    day_of_year,
    month
]])

# =====================================================
# PREDICTION
# =====================================================
if st.button("Predict Solar Power"):

    prediction = xgb_model.predict(X_new)[0]

    st.success(f"Predicted AC Power: {prediction:.2f} kW")

    st.subheader("Feature Summary")
    st.write({
        "TEMP_DIFF": round(temp_diff, 2),
        "IRR_TEMP_RATIO": round(irr_temp_ratio, 4)
    })

# =====================================================
# FOOTER
# =====================================================
st.markdown("---")
st.caption("Explainable AI Solar Prediction System")