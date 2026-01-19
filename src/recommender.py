import pandas as pd
import numpy as np

def recommend_movies(title, df, similarity_matrix, top_n=5):
    if title not in df['names'].values:
        return None

    # Get index of the movie
    idx = df[df['names'] == title].index[0]

    # Similarity scores
    sim_scores = list(enumerate(similarity_matrix[idx]))

    # Sort by similarity score
    sim_scores = sorted(sim_scores, key=lambda x: float(x[1]), reverse=True)

    # Exclude the movie itself
    sim_scores = sim_scores[1:top_n + 1]

    movie_indices = [i[0] for i in sim_scores]

    return df.iloc[movie_indices][
        ['names', 'genre', 'score']
    ]
