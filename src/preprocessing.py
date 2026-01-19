import pandas as pd




def clean_dataset(df):
    df = df.copy()

    features = ['names', 'overview', 'genre', 'crew', 'score']
    df = df[features]

    df.fillna('', inplace=True)

    return df



def combine_features(df):
    df['combined'] = (
        df['overview'] + ' ' +
        df['genre'] + ' ' +
        df['crew']
    )
    return df