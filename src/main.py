from load_data import load_and_clean_data
from sentiment import add_sentiment_columns
from recommend import brand_affinity, category_affinity, recommend_products

def main():
    csv_path = "data/GrammarandProductReviews.csv" 

    df = load_and_clean_data(csv_path)
    df = add_sentiment_columns(df)

    brands = brand_affinity(df)
    categories = category_affinity(df)
    recommendations = recommend_products(df)

    df.to_csv("processed_reviews.csv", index=False)
    brands.to_csv("brand_affinity.csv")
    categories.to_csv("category_affinity.csv")
    recommendations.to_csv("recommendations.csv")

    print("Pipeline executed successfully.")

if __name__ == "__main__":
    main()
