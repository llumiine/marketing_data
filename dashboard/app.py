import streamlit as st
import pandas as pd
import plotly.express as px
import requests

st.set_page_config(page_title="Marketing ROI Dashboard", layout="wide")

st.title("Marketing ROI Optimization Dashboard")

# ----------------------
# SIDEBAR INPUT
# ----------------------
st.sidebar.header("Simulation budgétaire")

tv = st.sidebar.slider("Budget TV", 0.0, 300.0, 100.0)
radio = st.sidebar.slider("Budget Radio", 0.0, 100.0, 25.0)
social = st.sidebar.slider("Budget Social Media", 0.0, 100.0, 50.0)

influencer = st.sidebar.selectbox(
    "Type d’influenceur",
    ["Mega", "Macro", "Micro", "Nano"]
)

budget_total = tv + radio + social

# ----------------------
# API CALL
# ----------------------
API_URL = "http://localhost:8081/predict"

prediction = None

if st.button("Lancer la prédiction"):
    try:
        payload = {
            "TV": tv,
            "Radio": radio,
            "Social_Media": social,
            "Influencer": influencer
        }

        response = requests.post(API_URL, json=payload)

        if response.status_code == 200:
            result = response.json()
            prediction = result["prediction"]
        else:
            st.error(f"Erreur API: {response.status_code} - {response.text}")

    except Exception as e:
        st.error(f"Erreur de connexion à l'API: {e}")

# ----------------------
# KPI DISPLAY
# ----------------------
col1, col2, col3 = st.columns(3)

col1.metric("Budget total", f"{budget_total:.2f} M")

if prediction is not None:
    roi = prediction / budget_total if budget_total > 0 else 0

    col2.metric("Ventes prédites", f"{prediction:.2f} M")
    col3.metric("ROI estimé", f"{roi:.2f}")

    # ----------------------
    # ROI INTERPRETATION
    # ----------------------
    if roi < 0.08:
        st.error("ROI faible : stratégie peu rentable")
    elif roi < 0.15:
        st.warning("ROI moyen : optimisation possible")
    else:
        st.success("ROI élevé : stratégie efficace")

else:
    col2.metric("Ventes prédites", "—")
    col3.metric("ROI estimé", "—")

# ----------------------
# CHART
# ----------------------
data = pd.DataFrame({
    "Canal": ["TV", "Radio", "Social Media"],
    "Budget": [tv, radio, social]
})

fig = px.bar(data, x="Canal", y="Budget", title="Répartition des budgets")
st.plotly_chart(fig, use_container_width=True)

# ----------------------
# INFO
# ----------------------
st.markdown("### Informations")
st.write("""
Ce dashboard permet de simuler l’impact des budgets marketing sur les ventes.

Les prédictions sont calculées via une API REST connectée à un modèle de machine learning.
""")