# Product Review Sentiment Analysis & Recommendation

## Overview
This project analyzes customer product reviews to:
- Perform sentiment analysis on review text
- Infer brand and category affinity
- Build a simple rule-based product recommendation system

Structured fields such as brand and categories are used directly when available,
instead of extracting them from unstructured text.

## Dataset
The dataset used for this assessment is publicly available at:
https://lnkd.in/guXPbKgc

Due to file size constraints, the dataset is not included in this repository.

### How to use the dataset
1. Download the CSV file from the link above.
2. Place the file inside the `data/` directory.
3. Rename the file to `GrammarandProductReviews.csv`
   (or ensure the filename matches the path specified in `main.py`).

Expected path:
```
data/GrammarandProductReviews.csv
```

## Approach
1. Load and clean relevant columns
2. Apply sentiment analysis using TextBlob
3. Compare sentiment scores with review ratings
4. Aggregate sentiment by brand and category
5. Recommend products based on sentiment, rating, and review volume

## How to Run (Without Docker)
```bash
pip install -r requirements.txt
python src/main.py
```

## How to Run (With Docker)
```bash
docker build -t product-review-sentiment .
docker run product-review-sentiment
```

## Outputs
- processed_reviews.csv
- brand_affinity.csv
- category_affinity.csv
- recommendations.csv
