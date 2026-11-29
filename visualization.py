
import pandas as pd
import matplotlib.pyplot as plt
import os


# Create output folders
os.makedirs("outputs", exist_ok=True)
os.makedirs("static/images", exist_ok=True)


# =====================================
# 1. ENGAGEMENT TREND LINE CHART
# =====================================

def engagement_trend(df, output_folder="outputs",
                     image_folder="static/images"):

    df = df.copy()

    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        errors="coerce"
    )

    daily_engagement = df.groupby(
        df["timestamp"].dt.date
    )["total_engagement"].sum()

    plt.figure(figsize=(12, 5))

    plt.plot(
        daily_engagement.index,
        daily_engagement.values,
        marker="o"
    )

    plt.title("Daily Social Media Engagement Trend")
    plt.xlabel("Date")
    plt.ylabel("Total Engagement")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()

    os.makedirs(output_folder, exist_ok=True)
    os.makedirs(image_folder, exist_ok=True)

    plt.savefig(
        os.path.join(output_folder, "engagement_trend.png")
    )

    plt.savefig(
        os.path.join(image_folder, "engagement_trend.png")
    )

    plt.close()

    print("Engagement trend chart saved!")


# =====================================
# 2. SENTIMENT DISTRIBUTION PIE CHART
# =====================================

def sentiment_distribution(df, output_folder="outputs",
                           image_folder="static/images"):

    sentiment_counts = (
        df["calculated_sentiment"].value_counts()
    )

    plt.figure(figsize=(7, 7))

    plt.pie(
        sentiment_counts.values,
        labels=sentiment_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Social Media Sentiment Distribution")

    plt.tight_layout()

    os.makedirs(output_folder, exist_ok=True)
    os.makedirs(image_folder, exist_ok=True)

    plt.savefig(
        os.path.join(output_folder, "sentiment_distribution.png")
    )

    plt.savefig(
        os.path.join(image_folder, "sentiment_distribution.png")
    )

    plt.close()

    print("Sentiment distribution chart saved!")


# =====================================
# 3. BEST POSTING TIME HEATMAP
# =====================================

def posting_time_heatmap(df, output_folder="outputs",
                         image_folder="static/images"):

    pivot_data = df.pivot_table(
        index="posting_day",
        columns="posting_hour",
        values="total_engagement",
        aggfunc="mean"
    )

    days_order = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]

    pivot_data = pivot_data.reindex(days_order)

    plt.figure(figsize=(14, 6))

    plt.imshow(
        pivot_data.values,
        aspect="auto",
        interpolation="nearest"
    )

    plt.colorbar(label="Average Engagement")

    plt.title("Best Posting Time Analysis")
    plt.xlabel("Posting Hour")
    plt.ylabel("Day of Week")

    plt.xticks(
        range(len(pivot_data.columns)),
        pivot_data.columns
    )

    plt.yticks(
        range(len(pivot_data.index)),
        pivot_data.index
    )

    plt.tight_layout()

    os.makedirs(output_folder, exist_ok=True)
    os.makedirs(image_folder, exist_ok=True)

    plt.savefig(
        os.path.join(output_folder, "best_posting_time.png")
    )

    plt.savefig(
        os.path.join(image_folder, "best_posting_time.png")
    )

    plt.close()

    print("Posting time heatmap saved!")


# =====================================
# 4. MAIN VISUALIZATION EXECUTION
# =====================================

if __name__ == "__main__":

    df = pd.read_csv(
        "dataset/sentiment_analyzed_dataset.csv"
    )

    engagement_trend(df)

    sentiment_distribution(df)

    posting_time_heatmap(df)

    print("\nAll visualization charts created successfully!")
