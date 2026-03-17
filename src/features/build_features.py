import pandas as pd

RAW_PATH = "data/raw/movies_metadata.csv"
PROCESSED_PATH = "data/processed/movies.csv"

def process():

    movies = pd.read_csv(RAW_PATH, low_memory=False)

    movies = movies[['title','overview','genres']]

    movies = movies.dropna()

    movies.to_csv(PROCESSED_PATH, index=False)

    print("Processed dataset saved")

if __name__ == "__main__":
    process()