import pandas as pd
import os

# 대상 영화 목록
target_movies = ["왕과 사는 남자", "명량", "기생충", "사도", "올빼미", "남산의 부장들", "헤어질 결심"]

base_path = "/Users/me/icb6/antigravity_project/project_s_movie/project_all/data"
output_path = "/Users/me/icb6/antigravity_project/project_s_movie/project_movie_all2/data"

def get_col(df, candidates):
    for c in candidates:
        if c in df.columns:
            return c
    return None

# 1. movie_details_integrated.csv (Master 데이터 대체)
master_df = pd.read_csv(f"{base_path}/movie_details_integrated.csv")
col = get_col(master_df, ['movieNm', 'movie_title', 'movie_kor'])
if col:
    master_filtered = master_df[master_df[col].isin(target_movies)]
    master_filtered.to_csv(f"{output_path}/movie_master.csv", index=False)
    print(f"Saved movie_master.csv: {len(master_filtered)} rows using column {col}")
else:
    print(f"Error: Could not find movie name column in master_df. Columns: {master_df.columns}")

# 2. boxoffice_daily_integrated.csv
audience_df = pd.read_csv(f"{base_path}/boxoffice_daily_integrated.csv")
col = get_col(audience_df, ['movieNm', 'movie_title', 'movie_kor'])
if col:
    audience_filtered = audience_df[audience_df[col].isin(target_movies)]
    audience_filtered.to_csv(f"{output_path}/kobis_audience.csv", index=False)
    print(f"Saved kobis_audience.csv: {len(audience_filtered)} rows using column {col}")

# 3. naver_datalab_integrated.csv
datalab_df = pd.read_csv(f"{base_path}/naver_datalab_integrated.csv")
col = get_col(datalab_df, ['movieNm', 'movie_title', 'movie_kor', 'keyword'])
if col:
    datalab_filtered = datalab_df[datalab_df[col].isin(target_movies)]
    datalab_filtered.to_csv(f"{output_path}/naver_datalab.csv", index=False)
    print(f"Saved naver_datalab.csv: {len(datalab_filtered)} rows using column {col}")

# 4. news_sentiment_integrated.csv (이건 전체 복사)
if os.path.exists(f"{base_path}/news_sentiment_integrated.csv"):
    sentiment_df = pd.read_csv(f"{base_path}/news_sentiment_integrated.csv")
    sentiment_df.to_csv(f"{output_path}/news_sentiment.csv", index=False)
    print(f"Saved news_sentiment.csv: {len(sentiment_df)} rows")

# 5. processed 데이터
processed_path = f"{base_path}/all_movies_processed_integrated.csv"
if os.path.exists(processed_path):
    processed_df = pd.read_csv(processed_path)
    processed_df.to_csv(f"{output_path}/unified_7_movies_data.csv", index=False)
    print(f"Saved unified_7_movies_data.csv: {len(processed_df)} rows")

# 6. 리뷰 데이터 (watcha_reviews_popular_integrated.csv)
reviews_path = f"{base_path}/watcha_reviews_popular_integrated.csv"
if os.path.exists(reviews_path):
    reviews_df = pd.read_csv(reviews_path)
    col = get_col(reviews_df, ['movieNm', 'movie_title', 'movie_kor'])
    if col:
        reviews_filtered = reviews_df[reviews_df[col].isin(target_movies)]
        reviews_filtered.to_csv(f"{output_path}/reviews.csv", index=False)
        print(f"Saved reviews.csv: {len(reviews_filtered)} rows using column {col}")
