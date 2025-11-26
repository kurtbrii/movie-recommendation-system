import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from helpers.config import Config

conn = Config.db_connnect_psycopg2()
cursor = conn.cursor()

cursor.execute("SELECT * FROM movies")
print(cursor.fetchall())


cursor.execute(
    """
        CREATE TABLE IF NOT EXISTS movies (
            movie_id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            release_year SMALLINT,
            genres TEXT NOT NULL DEFAULT ''
        );
    """
)


cursor.execute(
    """
        CREATE TABLE IF NOT EXISTS ratings (
            user_id INTEGER NOT NULL,
            movie_id INTEGER NOT NULL,
            rating NUMERIC(2, 1) NOT NULL CHECK (rating >= 0 AND rating <= 5),
            rated_at TIMESTAMP NOT NULL,
            PRIMARY KEY (user_id, movie_id),
            FOREIGN KEY (movie_id) REFERENCES movies (movie_id) ON DELETE CASCADE
        );
    """
)

cursor.execute(
    """
        CREATE INDEX idx_ratings_user_id ON ratings (user_id);
        CREATE INDEX idx_ratings_movie_id ON ratings (movie_id);
    """
)
