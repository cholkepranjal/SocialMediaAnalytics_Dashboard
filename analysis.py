
import re
import pandas as pd
import numpy as np


# =====================================
# 1. REGEX EXTRACTION FUNCTIONS
# =====================================

def extract_hashtags(text):
    return re.findall(r"#\w+", str(text))


def extract_mentions(text):
    return re.findall(r"@\w+", str(text))


def extract_urls(text):
    return re.findall(r"https?://\S+", str(text))


# =====================================
# 2. APPLY REGEX TO DATASET
# =====================================

def extract_social_media_data(df=None, save_output=True):

    # Load the existing dataset if no DataFrame is provided
    if df is None:
        df = pd.read_csv("dataset/cleaned_social_media.csv")
    else:
        df = df.copy()

    df["extracted_hashtags"] = df["text_content"].apply(
        extract_hashtags
    )

    df["extracted_mentions"] = df["text_content"].apply(
        extract_mentions
    )

    df["extracted_urls"] = df["text_content"].apply(
        extract_urls
    )

    print("\n--- REGEX EXTRACTION RESULTS ---")

    print(df[
        [
            "text_content",
            "extracted_hashtags",
            "extracted_mentions",
            "extracted_urls"
        ]
    ].head(10))

    print("\nTotal Hashtags:",
          df["extracted_hashtags"].apply(len).sum())

    print("Total Mentions:",
          df["extracted_mentions"].apply(len).sum())

    print("Total URLs:",
          df["extracted_urls"].apply(len).sum())

    # Save only when requested
    if save_output:
        df.to_csv(
            "dataset/regex_analyzed_dataset.csv",
            index=False
        )

        print("\nRegex extraction completed successfully!")

    return df


# =====================================
# 3. DICTIONARY-BASED SENTIMENT ANALYSIS
# =====================================

positive_words = {
    "amazing", "excellent", "great", "good",
    "love", "best", "happy", "wonderful",
    "awesome", "fantastic", "perfect", "enjoy",
    "beautiful", "satisfied", "recommend"
}

negative_words = {
    "bad", "terrible", "worst", "poor",
    "hate", "disappointed", "awful", "boring",
    "waste", "broken", "angry", "sad",
    "useless", "subpar", "bummed"
}


def analyze_sentiment(text):

    words = re.findall(r"\b\w+\b", str(text).lower())

    positive_count = sum(
        1 for word in words if word in positive_words
    )

    negative_count = sum(
        1 for word in words if word in negative_words
    )

    if positive_count > negative_count:
        return "Positive"

    elif negative_count > positive_count:
        return "Negative"

    else:
        return "Neutral"


def apply_sentiment_analysis(df):

    df = df.copy()

    df["calculated_sentiment"] = df["text_content"].apply(
        analyze_sentiment
    )

    print("\n--- SENTIMENT DISTRIBUTION ---")

    print(df["calculated_sentiment"].value_counts())

    return df


# =====================================
# 4. ENGAGEMENT ANALYSIS
# =====================================

def calculate_engagement(df):

    df = df.copy()

    numeric_columns = [
        "likes_count",
        "shares_count",
        "comments_count"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        ).fillna(0)

    df["total_engagement"] = (
        df["likes_count"]
        + df["shares_count"]
        + df["comments_count"]
    )

    print("\n--- ENGAGEMENT ANALYSIS ---")

    print("Total Likes:", df["likes_count"].sum())
    print("Total Shares:", df["shares_count"].sum())
    print("Total Comments:", df["comments_count"].sum())

    print(
        "Total Engagement:",
        df["total_engagement"].sum()
    )

    print(
        "Average Engagement:",
        round(df["total_engagement"].mean(), 2)
    )

    print(
        "Median Engagement:",
        np.median(df["total_engagement"])
    )

    return df


# =====================================
# 5. POSTING TIME ANALYSIS
# =====================================

def analyze_posting_time(df):

    df = df.copy()

    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        errors="coerce"
    )

    df["posting_hour"] = df["timestamp"].dt.hour
    df["posting_day"] = df["timestamp"].dt.day_name()

    day_analysis = df.groupby("posting_day").agg(
        total_posts=("post_id", "count"),
        total_engagement=("total_engagement", "sum"),
        average_engagement=("total_engagement", "mean")
    ).reset_index()

    print("\n--- ENGAGEMENT BY DAY ---")

    print(
        day_analysis.sort_values(
            "total_engagement",
            ascending=False
        )
    )

    hour_analysis = df.groupby("posting_hour").agg(
        total_posts=("post_id", "count"),
        total_engagement=("total_engagement", "sum"),
        average_engagement=("total_engagement", "mean")
    ).reset_index()

    print("\n--- ENGAGEMENT BY HOUR ---")

    print(
        hour_analysis.sort_values(
            "average_engagement",
            ascending=False
        ).head(10)
    )

    return df, day_analysis, hour_analysis


# =====================================
# 6. PLATFORM AND CATEGORY ANALYSIS
# =====================================

def analyze_platform_category(df):

    platform_analysis = df.groupby("platform").agg(
        total_posts=("post_id", "count"),
        total_engagement=("total_engagement", "sum"),
        average_engagement=("total_engagement", "mean")
    ).reset_index()

    print("\n--- PLATFORM PERFORMANCE ---")

    print(
        platform_analysis.sort_values(
            "average_engagement",
            ascending=False
        )
    )

    category_analysis = df.groupby("topic_category").agg(
        total_posts=("post_id", "count"),
        total_engagement=("total_engagement", "sum"),
        average_engagement=("total_engagement", "mean")
    ).reset_index()

    print("\n--- CONTENT CATEGORY PERFORMANCE ---")

    print(
        category_analysis.sort_values(
            "average_engagement",
            ascending=False
        )
    )

    return platform_analysis, category_analysis


# =====================================
# 7. MAIN EXECUTION
# =====================================

if __name__ == "__main__":

    test_posts = [
        "This product is amazing and wonderful",
        "The service is terrible and disappointing",
        "I bought a new laptop yesterday"
    ]

    print("\n--- SENTIMENT ANALYSIS TEST ---")

    for post in test_posts:

        result = analyze_sentiment(post)

        print("Post:", post)
        print("Sentiment:", result)
        print()

    df = extract_social_media_data()

    df = apply_sentiment_analysis(df)

    df = calculate_engagement(df)

    df, day_analysis, hour_analysis = analyze_posting_time(df)

    platform_analysis, category_analysis = analyze_platform_category(df)

    df.to_csv(
        "dataset/sentiment_analyzed_dataset.csv",
        index=False
    )

    day_analysis.to_csv(
        "reports/engagement_by_day.csv",
        index=False
    )

    hour_analysis.to_csv(
        "reports/engagement_by_hour.csv",
        index=False
    )

    platform_analysis.to_csv(
        "reports/platform_analysis.csv",
        index=False
    )

    category_analysis.to_csv(
        "reports/category_analysis.csv",
        index=False
    )

    print("\nFinal analyzed dataset saved successfully!")
    print("Analysis reports saved successfully!")
