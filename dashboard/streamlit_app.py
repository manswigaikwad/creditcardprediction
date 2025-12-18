# dashboard/streamlit_app.py
import streamlit as st
import pandas as pd
from joblib import load
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
model = load(BASE / "models" / "xgb_model.joblib")
scaler = load(BASE / "models" / "scaler.joblib")

st.title("Credit Card Default Prediction")

col1, col2 = st.columns(2)

with col1:
    limit_bal = st.number_input("Credit limit (LIMIT_BAL)", value=200000)
    age = st.number_input("Age", value=30)
    sex = st.selectbox("Sex (1=male,2=female)", [1,2], index=0)
    education = st.selectbox("Education", [1,2,3,4], index=1)
    marriage = st.selectbox("Marriage", [1,2,3], index=0)
    pay_0 = st.number_input("PAY_0", value=0)

with col2:
    pay_2 = st.number_input("PAY_2", value=0)
    pay_3 = st.number_input("PAY_3", value=0)
    pay_4 = st.number_input("PAY_4", value=0)
    pay_5 = st.number_input("PAY_5", value=0)
    pay_6 = st.number_input("PAY_6", value=0)

st.subheader("Bill Amounts")
col3, col4 = st.columns(2)

with col3:
    bill_amt1 = st.number_input("BILL_AMT1", value=5000)
    bill_amt2 = st.number_input("BILL_AMT2", value=4000)
    bill_amt3 = st.number_input("BILL_AMT3", value=3000)

with col4:
    bill_amt4 = st.number_input("BILL_AMT4", value=2000)
    bill_amt5 = st.number_input("BILL_AMT5", value=1000)
    bill_amt6 = st.number_input("BILL_AMT6", value=0)

st.subheader("Payment Amounts")
col5, col6 = st.columns(2)

with col5:
    pay_amt1 = st.number_input("PAY_AMT1", value=2000)
    pay_amt2 = st.number_input("PAY_AMT2", value=1500)
    pay_amt3 = st.number_input("PAY_AMT3", value=1000)

with col6:
    pay_amt4 = st.number_input("PAY_AMT4", value=900)
    pay_amt5 = st.number_input("PAY_AMT5", value=800)
    pay_amt6 = st.number_input("PAY_AMT6", value=700)

if st.button("Predict", key="predict_btn"):
    sample = {
        "LIMIT_BAL":limit_bal, "SEX":sex, "EDUCATION":education, "MARRIAGE":marriage,
        "AGE":age, "PAY_0":pay_0, "PAY_2":pay_2, "PAY_3":pay_3, "PAY_4":pay_4, "PAY_5":pay_5, "PAY_6":pay_6,
        "BILL_AMT1":bill_amt1, "BILL_AMT2":bill_amt2, "BILL_AMT3":bill_amt3, "BILL_AMT4":bill_amt4, "BILL_AMT5":bill_amt5, "BILL_AMT6":bill_amt6,
        "PAY_AMT1":pay_amt1, "PAY_AMT2":pay_amt2, "PAY_AMT3":pay_amt3, "PAY_AMT4":pay_amt4, "PAY_AMT5":pay_amt5, "PAY_AMT6":pay_amt6
    }
    df = pd.DataFrame([sample])
    X = scaler.transform(df)
    pred = model.predict(X)[0]
    prob = model.predict_proba(X)[0,1]
    
    st.success("Prediction Complete!")
    col_result1, col_result2 = st.columns(2)
    with col_result1:
        st.metric("Prediction", "Default" if pred==1 else "No Default")
    with col_result2:
        st.metric("Probability", f"{prob:.2%}")
