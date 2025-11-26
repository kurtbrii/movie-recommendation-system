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
import json

from kafka import KafkaProducer
from sqlalchemy import text

sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))

from helpers.config import Config
from helpers.logging_config import logger

if __name__ == "__main__":
    logger.info("Starting event simulator...")
    engine = Config.db_connnect_sqlalchemy()
    engine.connect()

    with engine.connect() as conn:
        max_movie_id = conn.execute(
            text("SELECT MAX(movie_id) FROM movies")
        ).fetchone()[0]

    logger.info(f"Maximum movie ID: {max_movie_id}")
    bootstrap_servers = [Config.KAFKA_BOOTSTRAP_SERVER]
    producer = KafkaProducer(
        bootstrap_servers=bootstrap_servers,
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    )

    while True:
        user_id = random.randint(1, 100)
        logger.info(f"Simulating event for user {user_id}...")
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

        logger.info(f"Sending event to Kafka: {event}")
        producer.send(Config.USER_EVENT_KAFKA_TOPIC, value=event)

    # ! for now, it is in infinite loop
    # Ensure all messages are sent before closing the producer
    producer.flush()
    producer.close()
