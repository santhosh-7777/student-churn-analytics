import streamlit as st
import pandas as pd
import joblib

st.title("📊 Analytics Dashboard")

df = pd.read_csv(
    "data/raw/data.csv",
    sep=";"
)

total_students = len(df)

dropout_students = len(
    df[df["Target"] == "Dropout"]
)

dropout_rate = round(
    dropout_students / total_students * 100,
    2
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Students",
    total_students
)

col2.metric(
    "Dropout Students",
    dropout_students
)

col3.metric(
    "Dropout Rate",
    f"{dropout_rate}%"
)

st.subheader(
    "Dataset Preview"
)

st.dataframe(df.head())

model = joblib.load(
    "models/model.pkl"
)

importance_df = pd.DataFrame({
    "Feature":
    df.drop("Target", axis=1).columns,

    "Importance":
    model.feature_importances_
})

importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

st.subheader(
    "Top Dropout Factors"
)

st.bar_chart(
    importance_df.head(10).set_index("Feature")
)
