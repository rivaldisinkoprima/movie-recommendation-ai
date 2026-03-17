import pandas as pd
import os
import kagglehub

def prepare():

    path = kagglehub.dataset_download(
        "rishabhkumar2003/the-movie-database-tmdb-comprehensive-dataset"
    )

    movies = pd.read_csv(
        os.path.join(path, "movies_metadata.csv"),
        low_memory=False
    )

    movies = movies[['title','overview','genres']]

    movies = movies.dropna()

    movies.to_csv("processed_movies.csv", index=False)

    print("Data prepared successfully")

if __name__ == "__main__":
    prepare()