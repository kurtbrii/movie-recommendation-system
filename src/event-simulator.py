"""
User Event Simulator

This script simulates user events and sends them to a Kafka topic.

sample user events
{
    "user_id": 1,
    "movie_id": 1,
    "event_type": "rate",
    "rating": 4.5,
    "timestamp": "2025-11-20T14:32:15"
}
"""

import time
import random
import sys, pathlib
from datetime import datetime

from sqlalchemy import text

sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))

from config import Config


if __name__ == "__main__":

    engine = Config.db_connnect_sqlalchemy()
    engine.connect()

    with engine.connect() as conn:
        max_movie_id = conn.execute(
            text("SELECT MAX(movie_id) FROM movies")
        ).fetchone()[0]

    while True:

        user_id = random.randint(1, 100)
        EVENT_TYPE = "rate"
        rating = random.uniform(1.0, 5.0)
        timestamp = datetime.now().isoformat()
        event = {
            "user_id": user_id,
            "movie_id": random.randint(1, max_movie_id),
            "event_type": EVENT_TYPE,
            "rating": rating,
            "timestamp": timestamp,
        }
        print(event)
        time.sleep(1)
