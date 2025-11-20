# 🎬 Real-time Movie Recommendation Engine - Project Brief

## 🎯 Goal
Build a streaming pipeline that generates movie recommendations based on simulated user viewing behavior using Kafka and Spark Streaming.

## 🏗️ Architecture

```
[Event Simulator] → [Kafka] → [Spark Streaming] → [PostgreSQL]
                                      ↓
                              [Recommendation Engine]
                                      ↓
                              [Flask Dashboard]
```

**Components:**
1. **Event Simulator (Python):** Generates fake user events (watch, rate, skip)
2. **Kafka:** Message broker storing event stream
3. **Spark Streaming:** Processes events, updates user profiles
4. **Recommendation Engine:** Collaborative filtering algorithm
5. **PostgreSQL:** Stores user profiles, movie data, recommendations
6. **Flask Dashboard:** Displays recommendations per user

---

## 🛠️ Tech Stack

- **Languages:** Python 3.9+
- **Streaming:** Apache Kafka 3.x, Apache Spark 3.x (PySpark)
- **Database:** PostgreSQL (or SQLite for simplicity)
- **ML:** Surprise library (collaborative filtering)
- **Visualization:** Flask + basic HTML/CSS
- **Deployment:** Docker, Docker Compose
- **Data:** MovieLens dataset (100k ratings)

---

## 📊 Data Schema

**Events (Kafka messages):**
```json
{
  "user_id": 123,
  "movie_id": 456,
  "event_type": "watch|rate|skip",
  "rating": 4.5,
  "timestamp": "2025-11-20T10:30:00"
}
```

**Database Tables:**

**movies:**
- movie_id (PK)
- title
- genres

**user_profiles:**
- user_id (PK)
- total_watches
- total_ratings
- last_activity

**ratings:**
- user_id (FK)
- movie_id (FK)
- rating
- timestamp

**recommendations:**
- user_id (FK)
- movie_id (FK)
- score
- generated_at

---

## 📋 Implementation Phases

---

### **Phase 1: Data Setup & Offline Recommendations (Days 1-3)**

**Goals:**
- Load MovieLens data
- Build basic collaborative filtering
- Verify recommendations work

**Tasks:**
1. Download MovieLens 100k dataset
2. Load into PostgreSQL (movies, ratings tables)
3. Install Surprise library
4. Train collaborative filtering model (SVD or KNN)
5. Generate recommendations for sample users
6. Validate output makes sense

**Deliverable:** Python script that outputs "Top 10 movies for User X"

**Validation:** Recommendations are diverse and match user's rating history

---

### **Phase 2: Kafka Setup (Days 4-5)**

**Goals:**
- Kafka running locally
- Producer generates events
- Consumer reads events

**Tasks:**
1. Install Kafka via Docker Compose
2. Create topic: `user-events`
3. Write producer script:
   - Simulates 100 users
   - Generates random watch/rate/skip events
   - Sends to Kafka (1-10 events/second)
4. Write simple consumer:
   - Reads from Kafka
   - Prints events to console
5. Run for 5 minutes, verify 300+ events processed

**Deliverable:** Producer/consumer scripts, events flowing through Kafka

**Validation:** Consumer prints events in real-time with no errors

---

### **Phase 3: Spark Streaming Integration (Days 6-9)**

**Goals:**
- Spark reads from Kafka
- Aggregates user activity
- Writes to database

**Tasks:**
1. Install PySpark
2. Create Spark Streaming job:
   - Reads from Kafka topic
   - Parses JSON events
   - Aggregates by user (count watches, average ratings)
   - Updates `user_profiles` table every 30 seconds
3. Add event validation (filter invalid events)
4. Add error handling and logging
5. Run producer + Spark job together

**Deliverable:** Spark job updating database in real-time

**Validation:** Database shows user profiles updating as events arrive

---

### **Phase 4: Real-time Recommendation Updates (Days 10-12)**

**Goals:**
- Trigger recommendation refresh
- Store updated recommendations

**Tasks:**
1. Add logic in Spark job:
   - When user hits threshold (e.g., 10 new ratings), flag for refresh
2. Write recommendation update script:
   - Reads flagged users
   - Pulls their rating history
   - Runs collaborative filtering
   - Writes top 10 recommendations to `recommendations` table
3. Schedule recommendation updates (every 5 minutes or triggered)
4. Test: Simulate user rating 10 movies, verify recommendations update

**Deliverable:** Recommendations automatically refresh based on activity

**Validation:** New ratings change recommendations within 5 minutes

---

### **Phase 5: Dashboard (Days 13-14)**

**Goals:**
- Visualize recommendations
- Show user activity

**Tasks:**
1. Build Flask app:
   - Homepage: List of simulated users
   - User page: Shows their ratings + current recommendations
   - Activity feed: Recent events from database
2. Add basic CSS (optional)
3. Query database for display data
4. Deploy locally

**Deliverable:** Web interface showing recommendations

**Validation:** Click user, see personalized recommendations updating

---

## 🔄 System Flow

1. **Event generation:** Simulator sends watch/rate events to Kafka
2. **Stream processing:** Spark reads events, updates user profiles in PostgreSQL
3. **Recommendation trigger:** When user activity threshold met, flag user
4. **Recommendation calculation:** Separate job reads ratings, runs collaborative filtering
5. **Storage:** New recommendations written to database
6. **Display:** Flask app queries database, shows recommendations

---

## 🎯 Performance Targets

- **Event throughput:** 10 events/second (expandable to 100+)
- **Processing latency:** Events processed within 30 seconds
- **Recommendation refresh:** Within 5 minutes of trigger
- **Simulated users:** 100-1000 users

---

## ⚠️ Key Technical Challenges

1. **Kafka-Spark integration:** Correct offset management, error handling
2. **Collaborative filtering at scale:** Incremental updates vs full retraining
3. **Cold start problem:** New users with no ratings (fallback to popular movies)
4. **Data consistency:** Ensuring ratings and recommendations stay in sync

---

## 🚀 Future Enhancements (post-2 weeks)

- Real Twitter/Reddit data instead of simulation
- A/B testing different recommendation algorithms
- Real-time dashboard updates (WebSockets)
- Dockerize entire pipeline
- Add content-based filtering (genre preferences)

---

## 📁 Project Files Structure

```
movie-recommender/
├── docker-compose.yml          # Kafka, Spark, PostgreSQL
├── data/
│   └── movielens/              # MovieLens dataset
├── src/
│   ├── event_simulator.py      # Kafka producer
│   ├── spark_streaming.py      # Spark job
│   ├── recommendation.py       # Collaborative filtering
│   └── app.py                  # Flask dashboard
├── sql/
│   └── schema.sql              # Database setup
├── requirements.txt
└── README.md
```

---

## ⏱️ Effort Estimate

- **Total:** 14 days (2 weeks)
- **Daily commitment:** 4-6 hours
- **Hardest phase:** Phase 3 (Spark integration)
- **Easiest phase:** Phase 5 (Dashboard)

---

## ✅ Success Criteria

✅ Events flow Kafka → Spark → Database  
✅ Recommendations update based on simulated user behavior  
✅ Dashboard displays personalized recommendations  
✅ System runs for 1 hour without crashing  
✅ Code on GitHub with architecture diagram