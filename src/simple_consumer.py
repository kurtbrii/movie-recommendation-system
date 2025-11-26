""" """

import sys, pathlib

from kafka import KafkaConsumer
from kafka.consumer.fetcher import ConsumerRecord

sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))

from helpers.config import Config
from helpers.logging_config import logger

if __name__ == "__main__":
    logger.info("Starting Kafka consumer...")
    consumer = KafkaConsumer(
        "my_topic",
        bootstrap_servers=[Config.KAFKA_BOOTSTRAP_SERVER],
        group_id="movie-rec-group",
        auto_offset_reset="earliest",  # or 'latest'
        value_deserializer=lambda m: m.decode("utf-8"),  # Example deserializer
    )

    while True:
        consumer.subscribe([Config.USER_EVENT_KAFKA_TOPIC])

        msg: ConsumerRecord
        try:
            for msg in consumer:
                logger.info(
                    f"partition={msg.partition} offset={msg.offset} key={msg.key} value={msg.value}"
                )
                consumer.commit()
        except KeyboardInterrupt:
            logger.warning("Kafka consumer interrupted by user.")
        finally:
            consumer.close()
            logger.info("Kafka consumer closed.")
