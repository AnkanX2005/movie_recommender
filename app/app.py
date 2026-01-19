import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import streamlit as st
import pandas as pd
from src.preprocessing import clean_dataset, combine_features
from src.similarity import compute_similarity
from src.recommender import recommend_movies


st.title('🎬 Content-Based Movie Recommender')


@st.cache_data
def load_data():
    return pd.read_csv('data/imdb_movies.csv')


df = load_data()
df = clean_dataset(df)
df = combine_features(df)


similarity = compute_similarity(df)


movie = st.selectbox("Select a Movie", df['names'].values)

if st.button("Recommend"):
    results = recommend_movies(movie, df, similarity)
    if results is not None:
        st.dataframe(results)
    else:
        st.error("Movie not found")
