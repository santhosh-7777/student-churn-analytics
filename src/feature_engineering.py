import pandas as pd

def create_engagement_score(df):

    if (
        "Curricular units 2nd sem (approved)"
        in df.columns
    ):

        df["engagement_score"] = (
            df["Curricular units 2nd sem (approved)"]
        )

    return df