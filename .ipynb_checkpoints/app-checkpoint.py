import streamlit as st
import joblib
import pandas as pd

st.title("Credit Risk Prediction App")

model = joblib.load("credit_risk_model.pkl")

st.header("Enter Customer Details")

# ---------- numeric ----------
laufzeit = st.number_input("Duration", 0, 100, 12)
hoehe = st.number_input("Credit Amount", 0, 20000, 1000)
alter = st.number_input("Age", 18, 100, 30)

# ---------- ordinal ----------
rate = st.selectbox("Installment Rate", [1,2,3,4], key="rate")
wohnzeit = st.selectbox("Residence Time", [1,2,3,4], key="wohnzeit")
bishkred = st.selectbox("Existing Credits", [1,2,3,4], key="bishkred")

# ---------- categorical ----------
laufkont = st.selectbox("Account Status", [1,2,3,4], key="laufkont")
sparkont = st.selectbox("Savings", [1,2,3,4], key="sparkont")
beszeit = st.selectbox("Employment", [1,2,3,4], key="beszeit")
moral = st.selectbox("Credit History", [1,2,3,4], key="moral")
verw = st.selectbox("Purpose", list(range(1,11)), key="verw")
famges = st.selectbox("Family Status", [1,2,3,4], key="famges")
buerge = st.selectbox("Guarantor", [1,2,3,4], key="buerge")
verm = st.selectbox("Property", [1,2,3,4], key="verm")
weitkred = st.selectbox("Other Credits", [1,2,3,4], key="weitkred")
wohn = st.selectbox("Housing", [1,2,3], key="wohn")
beruf = st.selectbox("Job", [1,2,3,4], key="beruf")
pers = st.selectbox("People liable", [1,2], key="pers")
telef = st.selectbox("Telephone", [1,2], key="telef")
gastarb = st.selectbox("Foreign worker", [1,2], key="gastarb")

if st.button("Predict"):

    data = pd.DataFrame([{
        "laufkont": laufkont,
        "laufzeit": laufzeit,
        "moral": moral,
        "verw": verw,
        "hoehe": hoehe,
        "sparkont": sparkont,
        "beszeit": beszeit,
        "rate": rate,
        "famges": famges,
        "buerge": buerge,
        "wohnzeit": wohnzeit,
        "verm": verm,
        "alter": alter,
        "weitkred": weitkred,
        "wohn": wohn,
        "bishkred": bishkred,
        "beruf": beruf,
        "pers": pers,
        "telef": telef,
        "gastarb": gastarb
    }])

    pred = model.predict(data)

    if pred[0] == 1:
        st.success("Good Credit Risk")
    else:
        st.error("Bad Credit Risk")