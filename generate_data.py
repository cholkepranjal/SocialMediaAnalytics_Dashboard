
import pandas as pd


# Load original Kaggle dataset
df = pd.read_csv("dataset/raw_social_media.csv")

print("Original dataset:", df.shape)


# 1. Introduce mixed date formats
df["timestamp"] = df["timestamp"].astype(str)

df.loc[0, "timestamp"] = "15-01-2025 10:30"
df.loc[1, "timestamp"] = "02/16/2025 02:45 PM"
df.loc[2, "timestamp"] = "2025/03/17 18:20:00"


# 2. Introduce compact engagement numbers
for column in ["likes_count", "shares_count", "comments_count"]:
    df[column] = df[column].astype(object)

df.loc[0, "likes_count"] = "1.2K"
df.loc[1, "likes_count"] = "3M"
df.loc[2, "likes_count"] = "5K"
df.loc[3, "likes_count"] = "2.5M"


# 3. Introduce missing values
df.loc[10, "mentions"] = None
df.loc[20, "mentions"] = None


# 4. Introduce duplicate record
duplicate_row = df.iloc[[0]]

df = pd.concat(
    [df, duplicate_row],
    ignore_index=True
)


# Save messy dataset separately
df.to_csv(
    "dataset/messy_social_media.csv",
    index=False
)


print("\nMessy dataset created successfully!")
print("Messy dataset shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nSample compact numbers:")
print(df["likes_count"].head(5))
