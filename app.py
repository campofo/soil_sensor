import streamlit as st
import pandas as pd
import requests
import altair as alt
import plotly.graph_objects as go
from streamlit_autorefresh import st_autorefresh
import joblib
import numpy as np
from config import (
    DASHBOARD_CONFIG, 
    API_CONFIG, 
    SENSOR_CONFIG, 
    ML_CONFIG, 
    VISUALIZATION_CONFIG,
    get_api_url,
    get_moisture_status
)
# === Config ===
st.set_page_config(
    page_title=DASHBOARD_CONFIG["PAGE_TITLE"], 
    layout=DASHBOARD_CONFIG["LAYOUT"]
)
st.title(DASHBOARD_CONFIG["MAIN_TITLE"])

st_autorefresh(interval=SENSOR_CONFIG["UPDATE_INTERVAL"])

API_URL = get_api_url()

# === Fetch data ===
@st.cache_data(ttl=API_CONFIG["CACHE_TTL"])
def fetch_data():
    try:
        response = requests.get(API_URL, timeout=API_CONFIG["TIMEOUT"])
        response.raise_for_status()
        return pd.DataFrame(response.json())
    except Exception as e:
        st.error(f"Error fetching data: {e}")
        return pd.DataFrame()

df = fetch_data()

# === Load ML model ===
model = joblib.load(ML_CONFIG["MODEL_FILES"]["PREDICTOR"])
label_encoder = joblib.load(ML_CONFIG["MODEL_FILES"]["LABEL_ENCODER"])

# === If data available ===
if df.empty:
    st.warning("No sensor data available yet.")
else:
    # Preprocess
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df.set_index('timestamp', inplace=True)
    latest = df.iloc[-1]

    # === Moisture interpretation ===
    # Using config function for moisture status

    # === Latest values ===
    st.subheader("📊 Latest Sensor Readings")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("🌡 Temperature", f"{latest['temperature']} °C")
        st.metric("💧 Humidity", f"{latest['humidity']} %")
    with col2:
        st.metric("🪴 Moisture", latest['moisture'])
        st.success(f"Soil Status: {get_moisture_status(latest['moisture'])}")

    # === Gauge Charts ===
    st.subheader("🎯 Gauges (Latest Readings)")
    col1, col2 = st.columns(2)

    with col1:
        fig1 = go.Figure(go.Indicator(
            mode="gauge+number",
            value=latest['humidity'],
            title={'text': VISUALIZATION_CONFIG["GAUGE_CHARTS"]["HUMIDITY"]["TITLE"]},
            gauge={'axis': {'range': [VISUALIZATION_CONFIG["GAUGE_CHARTS"]["HUMIDITY"]["MIN"], VISUALIZATION_CONFIG["GAUGE_CHARTS"]["HUMIDITY"]["MAX"]]}}
        ))
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        fig2 = go.Figure(go.Indicator(
            mode="gauge+number",
            value=latest['moisture'],
            title={'text': VISUALIZATION_CONFIG["GAUGE_CHARTS"]["MOISTURE"]["TITLE"]},
            gauge={'axis': {'range': [VISUALIZATION_CONFIG["GAUGE_CHARTS"]["MOISTURE"]["MIN"], VISUALIZATION_CONFIG["GAUGE_CHARTS"]["MOISTURE"]["MAX"]]}}
        ))
        st.plotly_chart(fig2, use_container_width=True)

    # === ML Prediction: Suitable Plants ===
    st.subheader("🌿 Suitable Plants & Viability Score")
    input_data = np.array([[latest['temperature'], latest['moisture'], latest['humidity']]])
    probabilities = model.predict_proba(input_data)[0]

    plant_classes = label_encoder.inverse_transform(np.arange(len(probabilities)))
    viability_df = pd.DataFrame({
        "Plant": plant_classes,
        "Viability Score (%)": (probabilities * 100).round(2)
    })
    viability_df = viability_df[viability_df["Viability Score (%)"] > ML_CONFIG["VIABILITY_THRESHOLD"]]
    viability_df = viability_df.sort_values(by="Viability Score (%)", ascending=False)

    if not viability_df.empty:
        st.dataframe(viability_df.reset_index(drop=True))

        st.bar_chart(viability_df.set_index("Plant"))
    else:
        st.warning("⚠️ No suitable plants found for the current conditions.")

    # === Trend Visualization ===
    st.subheader("📈 Humidity & Moisture Trends")
    df_reset = df.reset_index()[['timestamp', 'humidity', 'moisture']]

    base = alt.Chart(df_reset).encode(x='timestamp:T')

    line_humidity = base.mark_line(color=VISUALIZATION_CONFIG["CHART_COLORS"]["HUMIDITY"]).encode(
        y=alt.Y('humidity:Q', axis=alt.Axis(title='Humidity (%)'))
    )
    line_moisture = base.mark_line(color=VISUALIZATION_CONFIG["CHART_COLORS"]["MOISTURE"]).encode(
        y=alt.Y('moisture:Q', axis=alt.Axis(title='Moisture', titleColor='green'))
    )

    st.altair_chart(
        alt.layer(line_humidity, line_moisture).resolve_scale(y='independent'),
        use_container_width=True
    )

    # === Raw data ===
    with st.expander("📋 View All Sensor Data"):
        st.dataframe(df)

st.caption("Dashboard powered by Streamlit, Altair, Plotly, and PythonAnywhere 🐍")