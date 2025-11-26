import re
import sys
from pathlib import Path
import csv
from datetime import datetime

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from helpers.config import Config
from helpers.logging_config import logger


conn = Config.db_connnect_psycopg2()
logger.info("Connected to PostgreSQL database")
cursor = conn.cursor()

with open("data/movies.csv", "r", encoding="ISO-8859-1") as file:
    logger.info("Reading movies.csv file")
    reader = csv.DictReader(file)
    for row in reader:
        logger.info(f"Inserting movie: {row}")
        QUERY = "INSERT INTO movies (movie_id, title, release_year, genres) VALUES (%s, %s, %s, %s)"
        raw_title = row.get("title", "") or ""
        year_match = re.search(r"\((\d{4})\)\s*$", raw_title)
        release_year = int(year_match.group(1)) if year_match else None
        title_only = (
            raw_title[: year_match.start()].strip() if year_match else raw_title.strip()
        )

        data_to_insert = (
            int(row.get("movieId")),
            title_only,
            release_year if release_year else None,
            row.get("genres", None),
        )
        cursor.execute(QUERY, data_to_insert)
conn.commit()
logger.info("Committed changes to PostgreSQL database")


with open("data/ratings.csv", "r", encoding="ISO-8859-1") as file:
    logger.info("Reading ratings.csv file")
    reader = csv.DictReader(file)
    for row in reader:
        QUERY = "INSERT INTO ratings (user_id, movie_id, rating, rated_at) VALUES (%s, %s, %s, %s);"
        data_to_insert = (
            int(row.get("userId")),
            int(row.get("movieId")),
            float(row.get("rating", 0)),
            datetime.fromtimestamp(int(row.get("timestamp", 0))),
        )
        logger.info(f"Inserting rating: {data_to_insert}")

        cursor.execute(QUERY, data_to_insert)
conn.commit()

conn.close()
