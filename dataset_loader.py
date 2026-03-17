import kagglehub
import os

def download_dataset():

    path = kagglehub.dataset_download(
        "rishabhkumar2003/the-movie-database-tmdb-comprehensive-dataset"
    )

    print("Dataset downloaded at:", path)

    files = os.listdir(path)

    print("Dataset files:")
    for f in files:
        print("-", f)

    return path


if __name__ == "__main__":
    download_dataset()