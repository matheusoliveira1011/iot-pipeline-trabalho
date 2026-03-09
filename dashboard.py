import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

engine = create_engine("postgresql://postgres:postgres@localhost:5432/iot")

st.title("Dashboard IoT - Temperatura")

query = "SELECT * FROM temperature_readings"
df = pd.read_sql(query, engine)

st.subheader("Dados brutos")
st.dataframe(df.head())

if "device_id" in df.columns and "temperature" in df.columns:
    fig = px.box(df, x="device_id", y="temperature", title="Distribuição de Temperatura por Dispositivo")
    st.plotly_chart(fig)

if "timestamp" in df.columns:
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df_hour = df.groupby(df["timestamp"].dt.hour)["temperature"].mean().reset_index()

    fig2 = px.line(df_hour, x="timestamp", y="temperature", title="Temperatura Média por Hora")
    st.plotly_chart(fig2)