
import pandas as pd
import re


# =====================================
# 1. LOAD MESSY DATASET
# =====================================

def load_dataset():

    df = pd.read_csv(
        "dataset/messy_social_media.csv"
    )

    print("Original messy dataset shape:", df.shape)

    return df


# =====================================
# 2. CONVERT COMPACT NUMBERS
# =====================================

def convert_compact_number(value):

    if pd.isna(value):
        return 0

    value = str(value).strip().replace(",", "")

    match = re.fullmatch(
        r"(\d+(?:\.\d+)?)\s*([KkMm]?)",
        value
    )

    if match:

        number = float(match.group(1))
        suffix = match.group(2).upper()

        if suffix == "K":
            number *= 1000

        elif suffix == "M":
            number *= 1000000

        return int(number)

    return 0


# =====================================
# 3. VALIDATE DATASET COLUMNS
# =====================================

def validate_dataset(df):

    required_columns = [
        "post_id",
        "timestamp",
        "platform",
        "text_content",
        "mentions",
        "likes_count",
        "shares_count",
        "comments_count",
        "topic_category",
        "sentiment_label"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:

        raise ValueError(
            "Missing required columns: "
            + ", ".join(missing_columns)
        )

    return True


# =====================================
# 4. CLEAN DATASET
# =====================================

def clean_dataset(df):

    print("\nStarting data cleaning...")

    # Work on a copy
    df = df.copy()

    # Validate required columns
    validate_dataset(df)

    # Remove duplicate records
    before = len(df)

    df = df.drop_duplicates()

    print("Duplicate rows removed:", before - len(df))

    # Remove duplicate post IDs
    before = len(df)

    df = df.drop_duplicates(
        subset=["post_id"]
    )

    print("Duplicate post IDs removed:", before - len(df))

    # Handle missing values
    df["mentions"] = df["mentions"].fillna("")

    df["text_content"] = df["text_content"].fillna("")

    df["platform"] = df["platform"].fillna("Unknown")

    df["topic_category"] = df["topic_category"].fillna("Unknown")

    df["sentiment_label"] = df["sentiment_label"].fillna("Unknown")

    # Convert mixed timestamp formats
    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        format="mixed",
        errors="coerce"
    )

    # Remove invalid timestamps
    before = len(df)

    df = df.dropna(
        subset=["timestamp"]
    )

    print("Invalid timestamps removed:", before - len(df))

    # Convert compact engagement numbers
    numeric_columns = [
        "likes_count",
        "shares_count",
        "comments_count"
    ]

    for column in numeric_columns:

        df[column] = df[column].apply(
            convert_compact_number
        )

    # Clean text columns
    text_columns = [
        "platform",
        "text_content",
        "topic_category",
        "sentiment_label"
    ]

    for column in text_columns:

        df[column] = (
            df[column]
            .astype(str)
            .str.strip()
        )

    # Reset index
    df = df.reset_index(drop=True)

    print("\nData cleaning completed!")

    print("Cleaned dataset shape:", df.shape)

    return df


# =====================================
# 5. MAIN EXECUTION
# =====================================

if __name__ == "__main__":

    df = load_dataset()

    cleaned_df = clean_dataset(df)

    print("\n--- MISSING VALUES AFTER CLEANING ---")

    print(cleaned_df.isnull().sum())

    cleaned_df.to_csv(
        "dataset/cleaned_social_media.csv",
        index=False
    )

    print("\nCleaned dataset saved successfully!")
