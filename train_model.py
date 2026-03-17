import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pickle

movies = pd.read_csv("processed_movies.csv")

movies['overview'] = movies['overview'].fillna('')

tfidf = TfidfVectorizer(stop_words="english")

tfidf_matrix = tfidf.fit_transform(movies['overview'])

similarity = cosine_similarity(tfidf_matrix)

pickle.dump(similarity, open("similarity.pkl","wb"))
pickle.dump(movies, open("movies.pkl","wb"))

print("Model training completed")