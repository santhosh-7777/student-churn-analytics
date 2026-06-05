import pandas as pd

def load_data(path):
    return pd.read_csv(path, sep=";")

def transform_target(df):
    df["Target"] = df["Target"].apply(
        lambda x: 1 if x == "Dropout" else 0
    )
    return df

def preprocess_data(path):

    df = load_data(path)

    df = transform_target(df)

    return df

if __name__ == "__main__":

    df = preprocess_data(
        "data/raw/data.csv"
    )

    print(df.head())