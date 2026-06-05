import pandas as pd
import joblib

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

df = pd.read_csv(
    "data/raw/data.csv",
    sep=";"
)

df["Target"] = df["Target"].apply(
    lambda x: 1 if x == "Dropout" else 0
)

X = df.drop(
    "Target",
    axis=1
)

y = df["Target"]

model = joblib.load(
    "models/model.pkl"
)

preds = model.predict(X)

print(
    "Accuracy:",
    accuracy_score(y, preds)
)

print(
    "Precision:",
    precision_score(y, preds)
)

print(
    "Recall:",
    recall_score(y, preds)
)

print(
    "F1:",
    f1_score(y, preds)
)