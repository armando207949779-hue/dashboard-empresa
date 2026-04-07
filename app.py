# Dashboard básico conectado a Google Sheets

import pandas as pd
import streamlit as st

# CONFIG
SHEET_ID = "19_jRh6M-F-rZRXyEyi9HL01sg2XFyad1tk0KA9TINck"
URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv"

# CARGA DATOS
df = pd.read_csv(URL)

# TÍTULO
st.title("Dashboard Producción")

# KPIs
st.subheader("KPIs")
st.write("Ventas totales:", df["Ventas"].sum())
st.write("Costos totales:", df["Costos"].sum())

# FILTRO
empresa = st.selectbox("Selecciona empresa", df["Empresa"].unique())
df_filtrado = df[df["Empresa"] == empresa]

# GRÁFICO
st.subheader("Ventas por día")
st.line_chart(df_filtrado.set_index("Fecha")["Ventas"])

# TABLA
st.subheader("Datos")
st.dataframe(df_filtrado)