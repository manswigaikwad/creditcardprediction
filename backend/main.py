# backend/main.py
from fastapi import FastAPI
from pydantic import BaseModel
from joblib import load
from pathlib import Path



BASE = Path(__file__).resolve().parents[1]
model = load(BASE / "models" / "xgb_model.joblib")
scaler = load(BASE / "models" / "scaler.joblib")

app = FastAPI(title="Credit Default API")

class Sample(BaseModel):
    LIMIT_BAL: float
    SEX: int
    EDUCATION: int
    MARRIAGE: int
    AGE: int
    PAY_0: int
    PAY_2: int       
    PAY_3: int
    PAY_4: int
    PAY_5: int
    PAY_6: int
    BILL_AMT1: float
    BILL_AMT2: float
    BILL_AMT3: float
    BILL_AMT4: float
    BILL_AMT5: float
    BILL_AMT6: float
    PAY_AMT1: float
    PAY_AMT2: float
    PAY_AMT3: float
    PAY_AMT4: float
    PAY_AMT5: float
    PAY_AMT6: float


@app.post("/predict")
def predict(sample: Sample):
    import pandas as pd

    sdict = sample.dict()
    df = pd.DataFrame([sdict])
    X = scaler.transform(df)
    pred = model.predict(X)[0]
    prob = float(model.predict_proba(X)[:,1][0])
    return {"prediction": int(pred), "probability": prob}




