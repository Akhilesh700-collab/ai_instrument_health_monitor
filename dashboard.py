import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Instrument Health Dashboard")

st.title("AI-Based Instrument Health Monitoring")

df = pd.read_csv("data/sensor_data.csv", header=None)
df.columns = ["Temperature", "Pressure", "Flow"]

st.subheader("Latest Sensor Values")
st.write(df.tail(1))

st.subheader("Live Sensor Trends")
st.line_chart(df)

st.subheader("Statistics")
st.write(df.describe())
