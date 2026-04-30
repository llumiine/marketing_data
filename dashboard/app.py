import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Marketing ROI Dashboard", layout="wide")

st.title(" Marketing ROI Optimization Dashboard")


st.sidebar.header(" Simulation budgétaire")

tv = st.sidebar.slider("Budget TV", 0.0, 300.0, 100.0)
radio = st.sidebar.slider("Budget Radio", 0.0, 100.0, 25.0)
social = st.sidebar.slider("Budget Social Media", 0.0, 100.0, 50.0)
influencer = st.sidebar.selectbox(
    "Type d’influenceur",
    ["Mega", "Macro", "Micro", "Nano"]
)

budget_total = tv + radio + social

prediction = (
    5
    + (tv * 0.04)
    + (radio * 0.08)
    + (social * 0.06)
)

roi = prediction / budget_total if budget_total > 0 else 0

col1, col2, col3 = st.columns(3)

col1.metric(" Budget total", f"{budget_total:.2f} M")
col2.metric(" Ventes prédites", f"{prediction:.2f} M")
col3.metric(" ROI estimé", f"{roi:.2f}")

if st.button(" Lancer la prédiction"):
    st.success(f"Ventes estimées : {prediction:.2f} M")


data = pd.DataFrame({
    "Canal": ["TV", "Radio", "Social Media"],
    "Budget": [tv, radio, social]
})

fig = px.bar(data, x="Canal", y="Budget", title="Répartition des budgets")

st.plotly_chart(fig, use_container_width=True)

st.markdown("### ℹ️ Informations")
st.write("""
