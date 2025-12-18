# src/eda.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]

# Create reports folder if not exists
REPORTS = BASE / "reports"
REPORTS.mkdir(parents=True, exist_ok=True)

# Load cleaned data
df = pd.read_csv(BASE / "data" / "processed" / "cleaned.csv")
print(df.info())

target = "default.payment.next.month"
print(df[target].value_counts(normalize=True))

# Plot distribution
plt.figure(figsize=(8, 6))
sns.countplot(x=target, data=df)
plt.title('Default Distribution')
plt.savefig(REPORTS / "default_dist.png")
plt.close()

# Correlation heatmap
plt.figure(figsize=(12, 10))
numeric_df = df.select_dtypes(include=['number'])
sns.heatmap(numeric_df.corr(), cmap="coolwarm", vmax=1, vmin=-1)
plt.title("Correlation Matrix")
plt.tight_layout()
plt.savefig(REPORTS / "correlation.png")
plt.close()
