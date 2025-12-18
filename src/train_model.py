# src/train_model.py
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE
from xgboost import XGBClassifier
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix
from joblib import dump

BASE = Path(__file__).resolve().parents[1]
df = pd.read_csv(BASE / "data" / "processed" / "cleaned.csv")

# Simple feature selection: drop ID if present and target
if 'ID' in df.columns:
    df = df.drop(columns=['ID'])
X = df.drop(columns=['default.payment.next.month'])
y = df['default.payment.next.month']

# Train test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# Scaling numeric features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Handle imbalance with SMOTE on training only
sm = SMOTE(random_state=42)
X_train_res, y_train_res = sm.fit_resample(X_train_scaled, y_train)

# Train XGBoost with basic params (you can hyperparam tune)
model = XGBClassifier(use_label_encoder=False, eval_metric='logloss', random_state=42, n_jobs=-1)
model.fit(X_train_res, y_train_res)

# Evaluate
y_pred = model.predict(X_test_scaled)
print(classification_report(y_test, y_pred))
print("ROC AUC:", roc_auc_score(y_test, model.predict_proba(X_test_scaled)[:,1]))
print("Confusion matrix:\n", confusion_matrix(y_test, y_pred))

# Save model + scaler
models_dir = BASE / "models"
models_dir.mkdir(exist_ok=True)
dump(model, models_dir / "xgb_model.joblib")
dump(scaler, models_dir / "scaler.joblib")
print("Saved model and scaler.")
