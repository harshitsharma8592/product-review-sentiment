import pandas as pd

def load_and_clean_data(csv_path):
    df = pd.read_csv(csv_path)

    useful_cols = [
        "brand",
        "categories",
        "name",
        "reviews.text",
        "reviews.title",
        "reviews.rating"
    ]

    df = df[useful_cols]
    df = df.dropna(subset=["reviews.text", "reviews.rating"])

    df["reviews.text"] = df["reviews.text"].astype(str)
    df["reviews.title"] = df["reviews.title"].astype(str)

    return df
