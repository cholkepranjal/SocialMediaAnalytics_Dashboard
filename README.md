
# Social Media Engagement & Sentiment Analytics Tool

**Group:** G09  
**Project ID:** P19

## 1. Project Overview

The Social Media Engagement & Sentiment Analytics Tool is a Python-based web application designed to analyze social media posts, measure audience engagement, and understand audience sentiment.

The project helps identify platform performance, content category performance, audience reactions, and suitable posting times through data analysis and interactive visualizations.

## 2. Problem Statement

Brands and businesses publish content across multiple social media platforms but often find it difficult to understand audience engagement and opinions.

This project analyzes social media data to identify successful content, measure audience sentiment, compare platform performance, and discover posting patterns.

## 3. Objectives

- Clean and preprocess social media datasets.
- Extract hashtags, mentions, and URLs using regular expressions.
- Convert compact engagement values such as 1.2K and 3M into numeric values.
- Calculate total likes, shares, comments, and engagement.
- Perform dictionary-based sentiment analysis.
- Analyze engagement by posting day and hour.
- Compare social media platforms and content categories.
- Display results through an interactive web dashboard.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Flask | Web application |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical calculations |
| Matplotlib | Data visualization |
| HTML | Webpage structure |
| CSS | Dashboard styling |
| JavaScript | Interactive filters |
| Bootstrap | Responsive interface |
| Regular Expressions | Text extraction |
| Dictionaries | Sentiment analysis |

## 5. Project Features

### Data Cleaning
- Handles missing values.
- Removes duplicate records.
- Processes mixed date formats.
- Converts compact engagement numbers into numeric values.
- Saves the cleaned dataset.

### Regex Extraction
- Extracts hashtags.
- Extracts mentions.
- Extracts URLs from post content.

### Sentiment Analysis
Uses positive and negative keyword dictionaries to classify posts as:
- Positive
- Negative
- Neutral

### Engagement Analysis
Calculates:
- Total likes
- Total shares
- Total comments
- Total engagement
- Average engagement
- Median engagement

### Posting Time Analysis
Analyzes audience engagement by:
- Day of the week
- Hour of the day

### Platform and Category Analysis
Compares engagement across social media platforms and content categories.

### Interactive Dashboard
- Displays key performance indicators.
- Shows sentiment distribution.
- Displays engagement charts.
- Compares platform and category performance.
- Provides platform and sentiment filters for recent posts.
- Includes a reset filters option.

## 6. Project Structure

```text
SocialMediaAnalytics_Dashboard/
│
├── dataset/
│   ├── raw_social_media.csv
│   ├── messy_social_media.csv
│   ├── cleaned_social_media.csv
│   ├── regex_analyzed_dataset.csv
│   └── sentiment_analyzed_dataset.csv
│
├── outputs/
│   ├── engagement_trend.png
│   ├── sentiment_distribution.png
│   └── best_posting_time.png
│
├── reports/
│   ├── engagement_by_day.csv
│   ├── engagement_by_hour.csv
│   ├── platform_analysis.csv
│   └── category_analysis.csv
│
├── templates/
│   └── dashboard.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── images/
│
├── generate_data.py
├── cleaning.py
├── analysis.py
├── visualization.py
├── main.py
├── app.py
├── requirements.txt
└── README.md
```

## 7. Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/cholkepranjal/SocialMediaAnalytics_Dashboard.git
```

### Step 2: Open the project folder

```bash
cd SocialMediaAnalytics_Dashboard
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Generate the messy dataset

```bash
python generate_data.py
```

### Step 7: Run the complete analysis

```bash
python main.py
```

### Step 8: Start the Flask dashboard

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

## 8. Data Visualizations

The project generates three visualizations:


### Execution Screenshots

**1. Data Processing Output**

![Data Processing](reports/screenshots/data_processing.png)

**2. Flask Dashboard Running**

![Dashboard Running](reports/screenshots/dashboard_running.png)


### Engagement Trend
Shows changes in total engagement over time.

![Engagement Trend](outputs/engagement_trend.png)

### Sentiment Distribution
Displays the distribution of positive, negative, and neutral posts.

![Sentiment Distribution](outputs/sentiment_distribution.png)

### Best Posting Time
Shows engagement patterns across days and hours.

![Best Posting Time](outputs/best_posting_time.png)

## 9. Dataset Description

The project uses a social media dataset containing 12,000 records and 28 columns.

The dataset includes:
- Post information such as post ID and timestamp.
- Social media platforms and user locations.
- Text content, hashtags, mentions and keywords.
- Sentiment labels, sentiment scores and emotion types.
- Engagement metrics such as likes, shares, comments and impressions.
- Brand names, product names and campaign details.

A separate messy dataset is generated using `generate_data.py` to demonstrate data preprocessing. It includes mixed date formats, compact numeric values (K/M), missing values and duplicate records.

**Dataset file:** `dataset/raw_social_media.csv`

## 10. Group Members

| Member   | Name                  | Roll Number |
|----------|-----------------------| ------------|
| Member 1 | Pranjal Vasant Cholke | FM1112      |
| Member 2 | Narayan Avhad         | FM1109      |

**Group Number:** G09
**Project ID:** P19

## 11. Future Enhancements

- Add more advanced sentiment classification.
- Support additional social media platforms.
- Provide more detailed engagement reports.
- Add more interactive dashboard features.

## 12. Resume Description

Developed a Social Media Engagement and Sentiment Analytics Tool using Python, Flask, Pandas, NumPy, and Matplotlib to clean social media datasets, extract text features using regular expressions, perform dictionary-based sentiment analysis, analyze engagement patterns, and visualize insights through an interactive web dashboard.



## 13. Project Demo Video

Watch the complete working demonstration of our project:

[Click here to watch the Social Media Analytics Demo](https://drive.google.com/file/d/1-8D7hiNksRmalWZfI0paSmferRsSTkHh/view?usp=sharing)
