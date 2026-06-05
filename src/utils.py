def calculate_dropout_rate(df):

    dropout_count = len(
        df[df["Target"] == "Dropout"]
    )

    total = len(df)

    return round(
        dropout_count / total * 100,
        2
    )


def get_risk_level(probability):

    if probability > 0.8:
        return "High"

    elif probability > 0.5:
        return "Medium"

    return "Low"