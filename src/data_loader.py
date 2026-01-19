import pandas as pd

def load_data():
    movies = pd.read_csv("data/imdb_movies.csv")
    return movies