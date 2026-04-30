import streamlit as st
import pandas as pd
import joblib
import numpy as np
import plotly.express as px

model = joblib.load("../models/model_rf.pkl")
le = joblib.load("../models/label_encoder.pkl")

st.set_page_config(page_title="Marketing ROI Dashboard", layout="wide")
st.title("Dashboard Marketing ROI ")

st.sidebar.header("Simulation budgétaire")
tv = st.sidebar.slider("Budget TV en Millions", 0.0, 300.0, 100.0)
radio = st.sidebar.slider("Budget Radio en Millions", 0.0, 100.0, 25.0)
social = st.sidebar.slider("Budget Social Media en Millions", 0.0, 100.0, 50.0)
influencer = st.sidebar.selectbox("Type d’influenceur", le.classes_)

budget_total = tv + radio + social

input_dict = {
    'TV': tv,
    'Radio': radio,
    'Social Media': social,
    'Budget_total': budget_total,
    'TV_ratio': tv / budget_total if budget_total > 0 else 0,
    'Radio_ratio': radio / budget_total if budget_total > 0 else 0,
    'Social_ratio': social / budget_total if budget_total > 0 else 0,
    'TV_Radio': tv * radio,
    'Influencer_enc': le.transform([influencer])[0]
}
input_df = pd.DataFrame([input_dict])

prediction = None
if st.button("Lancer la prédiction"):
    prediction = model.predict(input_df)[0]

col1, col2, col3 = st.columns(3)
col1.metric("Budget total en Millions", f"{budget_total:.2f} M")
if prediction is not None:
    roi = prediction / budget_total if budget_total > 0 else 0
    col2.metric("Ventes prédites en Millions", f"{prediction:.2f} M")
    col3.metric("ROI estimé en Millions", f"{roi:.2f} M")
    if roi < 0.08:
        st.error("Avece budget, les ventes risquent d'être trop faibles pour être rentables :( ")
    elif roi < 0.15:
        st.warning("Le retour sur investissement est correct, mais il y a sûrement moyen de faire mieux...")
    else:
        st.success("Bonne nouvelle : la stratégie est efficace, le budget est bien utilisé !!")
else:
    col2.metric("Ventes prédites", "—")
    col3.metric("ROI estimé", "—")

data = pd.DataFrame({
    "Canal": ["TV", "Radio", "Social Media"],
    "Budget": [tv, radio, social]
})
fig = px.bar(data, x="Canal", y="Budget", title="Répartition des budgets")
st.plotly_chart(fig, width="stretch")

st.markdown("Ce dashboard utilise un modèle Random Forest entraîné localement pour prédire les ventes basées sur les budgets marketing")