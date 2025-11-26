from typing import List, Dict

from helpers.config import Config
import pandas as pd
from sqlalchemy import text
from surprise import Dataset, Reader, SVD


RATINGS_QUERY = "SELECT user_id, movie_id, rating FROM ratings"

UNRATED_QUERY = text(
    """
    SELECT movie_id 
    FROM movies 
    WHERE movie_id NOT IN (
        SELECT movie_id FROM ratings WHERE user_id = :user_id
    )
"""
)


def load_ratings(engine) -> pd.DataFrame:
    """Load all user/movie ratings needed for training."""
    return pd.read_sql(RATINGS_QUERY, engine)


def train_svd_model(ratings_df: pd.DataFrame) -> SVD:
    """Train an SVD model on the provided ratings."""
    reader = Reader(rating_scale=(0.5, 5.0))
    data = Dataset.load_from_df(ratings_df[["user_id", "movie_id", "rating"]], reader)
    trainset = data.build_full_trainset()
    model = SVD()
    model.fit(trainset)
    return model


def fetch_unrated_movie_ids(engine, user_id: int) -> List[int]:
    """Return movie IDs the user has not rated yet."""
    unrated_df = pd.read_sql(UNRATED_QUERY, engine, params={"user_id": user_id})
    return unrated_df["movie_id"].tolist()


def predict_top_n_for_user(
    model: SVD, user_id: int, movie_ids: List[int], top_n: int = 10
) -> List[Dict]:
    """Generate top-N movie predictions for a given user."""
    predictions = []
    for movie_id in movie_ids:
        prediction = model.predict(user_id, movie_id)
        predictions.append({"movie_id": movie_id, "predicted_rating": prediction.est})

    predictions.sort(key=lambda x: x["predicted_rating"], reverse=True)
    return predictions[:top_n]


def generate_recommendations(user_id: int = 1, top_n: int = 10) -> List[Dict]:
    """End-to-end pipeline to generate recommendations for a user."""
    engine = Config.db_connnect_sqlalchemy()
    ratings_df = load_ratings(engine)
    model = train_svd_model(ratings_df)
    unrated_movie_ids = fetch_unrated_movie_ids(engine, user_id)
    return predict_top_n_for_user(model, user_id, unrated_movie_ids, top_n)


if __name__ == "__main__":
    recommendations = generate_recommendations()
    print(recommendations)
