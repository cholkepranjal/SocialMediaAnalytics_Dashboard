
from cleaning import load_dataset, clean_dataset

from analysis import (
    extract_social_media_data,
    apply_sentiment_analysis,
    calculate_engagement,
    analyze_posting_time,
    analyze_platform_category
)

from visualization import (
    engagement_trend,
    sentiment_distribution,
    posting_time_heatmap
)


# =====================================
# MAIN PROJECT EXECUTION
# =====================================

def run_project():

    print("\n================================")
    print("SOCIAL MEDIA ANALYTICS TOOL")
    print("================================")

    # Step 1: Load and clean dataset
    print("\nSTEP 1: DATA CLEANING")

    raw_df = load_dataset()

    cleaned_df = clean_dataset(raw_df)

    cleaned_df.to_csv(
        "dataset/cleaned_social_media.csv",
        index=False
    )

    # Step 2: Regex extraction
    print("\nSTEP 2: REGEX EXTRACTION")

    df = extract_social_media_data()

    # Step 3: Sentiment analysis
    print("\nSTEP 3: SENTIMENT ANALYSIS")

    df = apply_sentiment_analysis(df)

    # Step 4: Engagement calculation
    print("\nSTEP 4: ENGAGEMENT ANALYSIS")

    df = calculate_engagement(df)

    # Step 5: Posting time analysis
    print("\nSTEP 5: POSTING TIME ANALYSIS")

    df, day_analysis, hour_analysis = analyze_posting_time(df)

    # Step 6: Platform and category analysis
    print("\nSTEP 6: PLATFORM AND CATEGORY ANALYSIS")

    platform_analysis, category_analysis = analyze_platform_category(df)

    # Step 7: Save final dataset
    df.to_csv(
        "dataset/sentiment_analyzed_dataset.csv",
        index=False
    )

    # Step 8: Generate charts
    print("\nSTEP 7: GENERATING CHARTS")

    engagement_trend(df)

    sentiment_distribution(df)

    posting_time_heatmap(df)

    print("\n================================")
    print("PROJECT EXECUTION COMPLETED!")
    print("================================")


if __name__ == "__main__":

    run_project()
