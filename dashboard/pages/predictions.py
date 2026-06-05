import streamlit as st
import pandas as pd
import joblib

st.title("🎯 Student Churn Prediction")

# Load Model
model = joblib.load("models/model.pkl")

# Load Dataset
df = pd.read_csv(
    "data/raw/data.csv",
    sep=";"
)

st.subheader("Sample Student Prediction")

sample = df.drop(
    "Target",
    axis=1
).iloc[:1]

if st.button("Predict Sample Student"):

    prediction = model.predict(
        sample
    )[0]

    probability = model.predict_proba(
        sample
    )[0][1]

    if probability > 0.8:

        st.error(
            f"⚠ High Risk ({probability:.2%})"
        )

    elif probability > 0.5:

        st.warning(
            f"🟡 Medium Risk ({probability:.2%})"
        )

    else:

        st.success(
            f"🟢 Low Risk ({probability:.2%})"
        )

st.divider()

st.subheader("Bulk Prediction")

uploaded_file = st.file_uploader(
    "Upload Student CSV",
    type=["csv"]
)

if uploaded_file:

    uploaded_df = pd.read_csv(
        uploaded_file,
        sep=";"
    )

    if "Target" in uploaded_df.columns:

        uploaded_df = uploaded_df.drop(
            "Target",
            axis=1
        )

    predictions = model.predict(
        uploaded_df
    )

    probabilities = model.predict_proba(
        uploaded_df
    )[:, 1]

    uploaded_df[
        "Dropout_Risk"
    ] = probabilities

    uploaded_df[
        "Prediction"
    ] = predictions

    uploaded_df["Prediction"] = (
        uploaded_df["Prediction"]
        .map({
            1: "Dropout Risk",
            0: "Likely To Continue"
        })
    )

    st.success(
        "Prediction Completed"
    )

    st.dataframe(
        uploaded_df.head(20)
    )

    csv = uploaded_df.to_csv(
        index=False
    )

    st.download_button(
        label="Download Results",
        data=csv,
        file_name="predictions.csv",
        mime="text/csv"
    )