# 🎬 Real-time Movie Recommendation Engine

Build a streaming pipeline that simulates user viewing behavior, ingests the events with Kafka, processes them in real time via Spark Streaming, stores enriched profiles in PostgreSQL, refreshes collaborative-filtering recommendations, and surfaces them through a Flask dashboard.

---

## 🎯 Goal & Success Criteria

**Goal:** Continuously generate and refresh personalized movie recommendations for simulated users based on their ongoing rating activity.

**Success Criteria**
- Events travel reliably Kafka → Spark → PostgreSQL for ≥1 hour.
- Recommendations refresh within 5 minutes of new user activity.
- Flask dashboard shows each user’s ratings and current top picks.
- Architecture is documented (diagram + README) and code is GitHub-ready.

---

## 🏗️ Architecture

```
[Event Simulator] → [Kafka] → [Spark Streaming] → [PostgreSQL]
                                      ↓
                              [Recommendation Engine]
                                      ↓
                              [Flask Dashboard]
```

**Components**
1. **Event Simulator (Python):** Emits rating events for simulated users.
2. **Kafka:** Message broker and durable event log (`user-events` topic).
3. **Spark Streaming:** Consumes Kafka, aggregates user activity, updates `user_profiles`.
4. **Recommendation Engine:** Surprise-based collaborative filtering with refresh triggers.
5. **PostgreSQL:** Source of truth for movies, ratings, profiles, and recommendations.
6. **Flask Dashboard:** Web UI for user list, activity feed, and personalized suggestions.

---

## 🛠️ Tech Stack

- **Languages:** Python 3.9+ (3.11 local)
- **Streaming:** Apache Kafka 3.x, Apache Spark 3.x (PySpark Structured Streaming)
- **Database:** PostgreSQL 13+ (SQLite acceptable for quick tests)
- **ML:** Surprise (SVD/KNN collaborative filtering)
- **Visualization:** Flask + simple HTML/CSS
- **Deployment:** Docker & Docker Compose (Kafka/Spark/Postgres bundle)
- **Data:** MovieLens 100k ratings dataset

---

## 📊 Data & Schema

### Event Payload (Kafka)

```json
{
  "user_id": 123,
  "movie_id": 456,
  "event_type": "rate",
  "rating": 4.5,
  "timestamp": "2025-11-20T10:30:00"
}
```

### Database Tables

- **movies**: `movie_id` (PK), `title`, `genres`, _optional `release_year`_
- **user_profiles**: `user_id` (PK), `total_ratings`, `last_activity`
- **ratings**: `user_id` (FK), `movie_id` (FK), `rating`, `timestamp`
- **recommendations**: `user_id` (FK), `movie_id` (FK), `score`, `generated_at`

> The repo currently ships the `movies` + `ratings` schema and loaders; `user_profiles` and `recommendations` tables/scripts land in later phases.

---

## 📋 Implementation Phases (14-day plan)

### Phase 1: Data Setup & Offline Recommendations (Days 1–3)
- **Goals:** Load MovieLens, build baseline collaborative filtering, validate outputs.
- **Tasks:** Download dataset, load into PostgreSQL, install Surprise, train SVD/KNN, generate top-10 per user, sanity check diversity.
- **Deliverable:** Python script printing “Top 10 movies for User X”.
- **Validation:** Recommendations align with each user’s historical tastes.

### Phase 2: Kafka Setup (Days 4–5)
- **Goals:** Local Kafka cluster plus working producer/consumer.
- **Tasks:** Spin up Kafka via Docker Compose, create `user-events`, producer simulates 100 users at 1–10 events/sec, consumer logs events, run ≥5 minutes to see 300+ events.
- **Deliverable:** Producer/consumer scripts with steady event flow.
- **Validation:** Consumer prints events in real time without errors.

### Phase 3: Spark Streaming Integration (Days 6–9)
- **Goals:** Spark consumes Kafka, aggregates metrics, updates `user_profiles`.
- **Tasks:** Install PySpark, build Structured Streaming job (parse JSON, compute counts/averages, update DB every 30s), validate/filter events, add logging/error handling, run alongside producer.
- **Deliverable:** Spark job writing to PostgreSQL in near real time.
- **Validation:** `user_profiles` reflects live activity updates.

### Phase 4: Real-time Recommendation Updates (Days 10–12)
- **Goals:** Refresh recommendations automatically when users cross activity thresholds.
- **Tasks:** Spark flags users after e.g. 10 new ratings, recommendation worker fetches full history, runs Surprise CF, writes top 10 rows to `recommendations`, schedule every 5 minutes or trigger-based, test by simulating bursts.
- **Deliverable:** Automated recommendation refresh pipeline.
- **Validation:** Ratings burst updates recs within 5 minutes.

### Phase 5: Dashboard (Days 13–14)
- **Goals:** Visualize users, their activity, and recommendations.
- **Tasks:** Flask app with user list, detail view (ratings + recs), activity feed, basic CSS, DB queries, local deployment.
- **Deliverable:** Web UI showing live personalized recommendations.
- **Validation:** Clicking a user shows up-to-date recommendations and activity.

---

## 🔄 System Flow

1. Event simulator pushes rating events to Kafka.
2. Spark Streaming reads Kafka, cleans/aggregates, updates `user_profiles`.
3. Activity thresholds flag users for recommendation refresh.
4. Recommendation worker fetches ratings, runs Surprise CF, writes to `recommendations`.
5. Flask dashboard queries PostgreSQL and renders per-user insights.

---

## 🎯 Performance Targets

- **Throughput:** 10 events/sec baseline (scales to 100+)
- **Streaming latency:** <30 seconds from event to profile update
- **Recommendation refresh:** <5 minutes from trigger to new recs
- **Simulated population:** 100–1000 users

---

## ⚠️ Key Technical Challenges

1. Kafka ↔ Spark offset management and resilient error handling.
2. Efficient CF retraining vs incremental updates as data grows.
3. Cold-start fallback strategy for brand-new users.
4. Keeping ratings, profiles, and recommendations strongly consistent.

---

## 🚀 Future Enhancements (post plan)

- Replace simulator with live Twitter/Reddit-derived events.
- A/B test multiple recommendation algorithms.
- Push dashboard updates via WebSockets.
- Dockerize the entire pipeline.
- Layer in content-based (genre-aware) signals.

---

## 📁 Project Structure

```
movie-recommender/
├── docker-compose.yml          # Kafka, Spark, PostgreSQL stack
├── data/
│   └── movielens/              # MovieLens dataset
├── src/
│   ├── event_simulator.py      # Kafka producer
│   ├── spark_streaming.py      # Spark streaming job
│   ├── recommendation.py       # CF refresh logic
│   └── app.py                  # Flask dashboard
├── sql/
│   └── schema.sql              # Database setup
├── docs/
│   ├── brief.md                # Project brief (mirrored here)
│   └── phase1-story.md         # Phase narratives (extend to phase5)
├── sandbox/
│   ├── creating_tables.py      # Dev helper scripts
│   └── inserting.py            # Data loading script
├── config.py                   # DB connection loader
├── requirements.txt
└── README.md
```

_Current repo highlights:_ `config.py` for DB creds, `sql/schema.sql` DDL, sandbox scripts for loading `data/movies.csv` and `data/ratings.csv`.

---

## 🔧 Setup & Local Development

### Prerequisites
- Python 3.9+ (3.11 recommended)
- PostgreSQL 13+ (local container or managed)
- For later phases: Docker, Docker Compose, Java 8+/11, Kafka 3.x, Spark 3.x

### 1. Create a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure environment variables
Create `.env` with:
```bash
DB_NAME=your_db_name
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=5432
```
`config.py` and sandbox scripts read these values.

### 3. Initialize the schema
```bash
psql postgresql://$DB_USER:$DB_PASSWORD@$DB_HOST:$DB_PORT/$DB_NAME -f sql/schema.sql
```

### 4. Load MovieLens data (Phase 1)
```bash
python sandbox/inserting.py
```
Populates `movies` and `ratings`.

### 5. Verify load
```sql
SELECT COUNT(*) FROM movies;
SELECT COUNT(*) FROM ratings;
```

---

## ▶️ Running Each Phase

- **Phase 1 (offline CF):** Train Surprise SVD/KNN on `ratings`, emit top-10 recs, reference `docs/phase1-story.md`.
- **Phase 2 (Kafka):** Start Kafka with Docker Compose, implement producer/consumer on `user-events`.
- **Phase 3 (Spark Streaming):** Wire Spark to Kafka, continuously update `user_profiles`.
- **Phase 4 (Real-time recs):** Trigger CF retraining after N ratings, write to `recommendations`.
- **Phase 5 (Dashboard):** Flask UI for users, recent events, and recommendations.

Extend the `docs/phaseX-story.md` series to document each phase’s narrative/runbook.

---

## ⏱️ Effort Estimate

- **Timeline:** 14 days (2 weeks) at ~4–6 hrs/day.
- **Hardest phase:** Phase 3 (Spark integration & resiliency).
- **Easiest phase:** Phase 5 (Flask dashboard polish).

---

## 📚 References & Notes

- Full project brief: `docs/brief.md` (this README stays in sync).
- Phase narratives: `docs/phase1-story.md` … `docs/phase5-story.md` (add as developed).
- Current repository contains Phase 1 assets (schema + data loading). Kafka, Spark, and Flask components will be added per the phased plan.

---
