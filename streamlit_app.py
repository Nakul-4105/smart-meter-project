import streamlit as st
import pandas as pd
from utils.recommend import LoadRecommender
from sklearn.ensemble import IsolationForest

st.title("⚡ Smart Meter Analyzer for India")

df = pd.read_csv("data/cleaned_consumption.csv")
states = sorted(df["State"].unique())
state = st.selectbox("Select your State/UT", states)

recommender = LoadRecommender("data/cleaned_consumption.csv")
result = recommender.recommend(state)

st.subheader("🔌 Load Recommendation")
st.metric("Average Load (kW)", result["Average kW Load"])
st.write(f"Recommended Voltage: **{result['Recommended Voltage']} V**")
st.write(f"Estimated Current: **{result['Estimated Current (A)']} A**")

st.subheader("📈 Consumption Over Time")
ts = df[df["State"] == state].groupby("Date")["Consumption_MU"].sum().reset_index()
ts.index = pd.to_datetime(ts["Date"])
st.line_chart(ts["Consumption_MU"])

st.subheader("🔍 Anomaly Detection")
if st.button("Show Anomalies"):
    df_state = df[df['State'] == state].copy()
    df_state["Consumption_MU_scaled"] = (df_state["Consumption_MU"] - df_state["Consumption_MU"].mean()) / df_state["Consumption_MU"].std()
    model = IsolationForest(contamination=0.02)
    df_state["Anomaly"] = model.fit_predict(df_state[["Consumption_MU_scaled"]])
    anomalies = df_state[df_state["Anomaly"] == -1]
    st.write(anomalies[["Date", "Consumption_MU"]])
    st.line_chart(df_state.set_index("Date")["Consumption_MU"])
