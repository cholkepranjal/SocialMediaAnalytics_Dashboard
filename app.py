
from flask import Flask, render_template
import pandas as pd
import os

app = Flask(__name__)


# =====================================
# LOAD DASHBOARD DATA
# =====================================

def load_dashboard_data():

    dataset_path = "dataset/sentiment_analyzed_dataset.csv"

    df = pd.read_csv(dataset_path)

    total_posts = len(df)

    total_likes = int(df["likes_count"].sum())

    total_shares = int(df["shares_count"].sum())

    total_comments = int(df["comments_count"].sum())

    total_engagement = int(df["total_engagement"].sum())

    average_engagement = round(
        df["total_engagement"].mean(), 2
    )

    sentiment_counts = (
        df["calculated_sentiment"]
        .value_counts()
        .to_dict()
    )

    platform_data = (
        df.groupby("platform")["total_engagement"]
        .sum()
        .sort_values(ascending=False)
        .to_dict()
    )

    category_data = (
        df.groupby("topic_category")["total_engagement"]
        .sum()
        .sort_values(ascending=False)
        .to_dict()
    )

    recent_posts = df[
        [
            "platform",
            "text_content",
            "calculated_sentiment",
            "total_engagement"
        ]
    ].head(10).to_dict(orient="records")

    return {
        "total_posts": total_posts,
        "total_likes": total_likes,
        "total_shares": total_shares,
        "total_comments": total_comments,
        "total_engagement": total_engagement,
        "average_engagement": average_engagement,
        "sentiment_counts": sentiment_counts,
        "platform_data": platform_data,
        "category_data": category_data,
        "recent_posts": recent_posts
    }


# =====================================
# DASHBOARD ROUTE
# =====================================

@app.route("/")
def dashboard():

    data = load_dashboard_data()

    return render_template(
        "dashboard.html",
        data=data
    )


# =====================================
# RUN APPLICATION
# =====================================

if __name__ == "__main__":
    app.run(debug=True)
