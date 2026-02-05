def brand_affinity(df):
    return (
        df.groupby("brand")
          .agg(
              avg_rating=("reviews.rating", "mean"),
              avg_sentiment=("sentiment_score", "mean"),
              review_count=("reviews.rating", "count")
          )
          .sort_values("avg_sentiment", ascending=False)
    )

def category_affinity(df):
    return (
        df.groupby("categories")
          .agg(
              avg_rating=("reviews.rating", "mean"),
              avg_sentiment=("sentiment_score", "mean"),
              review_count=("reviews.rating", "count")
          )
          .sort_values("avg_sentiment", ascending=False)
    )

def recommend_products(df, min_reviews=10, min_rating=4):
    product_stats = (
        df.groupby(["name", "brand"])
          .agg(
              avg_rating=("reviews.rating", "mean"),
              avg_sentiment=("sentiment_score", "mean"),
              review_count=("reviews.rating", "count")
          )
          .reset_index()
    )

    recommendations = product_stats[
        (product_stats["review_count"] >= min_reviews) &
        (product_stats["avg_rating"] >= min_rating)
    ].sort_values("avg_sentiment", ascending=False)

    return recommendations
