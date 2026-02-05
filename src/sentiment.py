from textblob import TextBlob

def get_sentiment_score(text):
    return TextBlob(text).sentiment.polarity

def get_sentiment_label(score):
    if score > 0.1:
        return "positive"
    elif score < -0.1:
        return "negative"
    else:
        return "neutral"

def add_sentiment_columns(df):
    df["sentiment_score"] = df["reviews.text"].apply(get_sentiment_score)
    df["sentiment_label"] = df["sentiment_score"].apply(get_sentiment_label)
    return df
