import joblib
import pandas as pd

model = joblib.load(
    "models/model.pkl"
)

def predict_student(student_df):

    prediction = model.predict(
        student_df
    )[0]

    probability = model.predict_proba(
        student_df
    )[0][1]

    return prediction, probability


if __name__ == "__main__":

    df = pd.read_csv(
        "data/raw/data.csv",
        sep=";"
    )

    sample = df.drop(
        "Target",
        axis=1
    ).iloc[:1]

    prediction, probability = predict_student(
        sample
    )

    print(
        prediction,
        probability
    )