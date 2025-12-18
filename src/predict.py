# src/predict.py
import pandas as pd
from joblib import load
from pathlib import Path


BASE = Path(__file__).resolve().parents[1]
model = load(BASE / "models" / "xgb_model.joblib")
scaler = load(BASE / "models" / "scaler.joblib")

def predict_sample(sample_dict):
    df = pd.DataFrame([sample_dict])
    X = scaler.transform(df)
    pred = model.predict(X)[0]
    prob = model.predict_proba(X)[0,1]
    return {"prediction": int(pred), "probability": float(prob)}

if __name__ == "__main__":
    sample = {
        "LIMIT_BAL":200000, "SEX":1, "EDUCATION":2, "MARRIAGE":1, "AGE":30,
        "PAY_0":0, "PAY_2":0, "PAY_3":0, "PAY_4":0, "PAY_5":0, "PAY_6":0,
        "BILL_AMT1":5000, "BILL_AMT2":4000, "BILL_AMT3":3000, "BILL_AMT4":2000, "BILL_AMT5":1000, "BILL_AMT6":0,
        "PAY_AMT1":2000, "PAY_AMT2":1500, "PAY_AMT3":1000, "PAY_AMT4":900, "PAY_AMT5":800, "PAY_AMT6":700
    }
    print(predict_sample(sample))
