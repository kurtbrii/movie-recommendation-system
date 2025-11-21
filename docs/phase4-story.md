# 📖 Phase 4: Real-time Recommendation Updates

## User Story

**As a** data engineer building a recommendation system  
**I want to** automatically update recommendations when users show significant activity  
**So that** recommendations stay fresh and relevant based on latest user behavior

---

## 🎯 Acceptance Criteria

**Given** a user has rated 10 or more new movies  
**When** the activity threshold is detected by Spark  
**Then** the user is flagged for recommendation refresh

**Given** a user is flagged for refresh  
**When** the recommendation update job runs  
**Then** new personalized recommendations are calculated and stored in the database within 5 minutes

---

## 📝 Tasks Breakdown

### Task 4.1: Add Recommendations Table (30 min)
- Update `sql/schema.sql` with `recommendations` table:
  - user_id (FK to user_profiles)
  - movie_id (FK to movies)
  - score (predicted rating)
  - generated_at (timestamp)
- Add composite primary key (user_id, movie_id)
- Create indexes for faster lookups
- Run migration script

### Task 4.2: Create Refresh Trigger Table (1 hour)
- Create `user_refresh_queue` table:
  - user_id (PK)
  - trigger_reason (VARCHAR: 'rating_threshold', 'manual', etc.)
  - created_at (timestamp)
  - processed (BOOLEAN, default FALSE)
- Users added here when they need recommendation refresh
- Processed flag prevents duplicate processing

### Task 4.3: Update Spark Job with Trigger Logic (2 hours)
- Modify `src/spark_streaming.py`
- Add threshold detection:
  - Track rating count per user in current session
  - When user hits 10 ratings, insert into `user_refresh_queue`
- Alternative: Check delta from last refresh
- Log trigger events for monitoring
- Handle edge cases (user already in queue)

### Task 4.4: Build Recommendation Update Script (4 hours)
- Write `src/update_recommendations.py`
- Poll `user_refresh_queue` for unprocessed users
- For each user:
  - Fetch all their ratings from database
  - Load existing collaborative filtering model
  - Generate top 10 recommendations
  - Calculate prediction scores
  - Exclude already-rated movies
- Write recommendations to `recommendations` table
- Mark user as processed in queue

### Task 4.5: Implement Incremental Model Updates (3 hours)
- **Option A: Full retrain (simpler)**
  - Load all ratings from database
  - Data includes MovieLens historical ratings + simulated streaming ratings
  - Retrain Surprise model
  - Generate recommendations for flagged users
  - Slower but accurate
  
- **Option B: Incremental update (advanced)**
  - Load base model from disk
  - Update with new ratings only
  - Faster but more complex
  
- Choose Option A for proof-of-concept
- Document Option B as future enhancement

### Task 4.6: Schedule Recommendation Updates (2 hours)
- **Option A: Cron job**
  - Run `update_recommendations.py` every 5 minutes
  - Simple but less real-time
  
- **Option B: Continuous loop**
  - Script polls queue every 30 seconds
  - More responsive
  
- **Option C: Trigger-based (advanced)**
  - Database trigger notifies script
  - Most real-time but complex
  
- Implement Option B (polling every 60 seconds)
- Add graceful shutdown handling

### Task 4.7: Add Cold Start Handling (2 hours)
- For new users with < 5 ratings:
  - Fall back to popular movies (highest avg rating, most ratings)
  - Or use content-based filtering (genre preferences)
- Add logic in recommendation script
- Store fallback recommendations with flag
- Test with simulated new users

### Task 4.8: Integration Testing (2 hours)
- Run full pipeline: Producer → Kafka → Spark → Queue → Recommendations
- Simulate user rating 15 movies
- Verify user appears in refresh queue
- Verify recommendations update within 5 minutes
- Check recommendation quality (do they make sense?)
- Test with multiple users simultaneously
- Monitor database table sizes

---

## 🧪 Testing Checklist

- [ ] Recommendations table created successfully
- [ ] Refresh queue table exists
- [ ] Spark job detects rating threshold correctly
- [ ] Users added to queue when threshold hit
- [ ] Recommendation script reads from queue
- [ ] Collaborative filtering generates valid recommendations
- [ ] Recommendations written to database
- [ ] Processed flag updated after completion
- [ ] Cold start users get fallback recommendations
- [ ] System handles multiple users in queue
- [ ] Recommendations refresh within 5 minutes
- [ ] Old recommendations are overwritten/deleted

---

## 📦 Deliverables

1. **`sql/migrations/add_recommendations.sql`** - Recommendations and queue tables
2. **`src/update_recommendations.py`** - Recommendation refresh script
3. **`src/spark_streaming.py`** (updated) - Added trigger logic
4. **`scripts/run_recommendation_updater.sh`** - Wrapper script for continuous running

---

## ⚡ Quick Start Commands

```bash
# Add recommendations tables
psql -U postgres -h localhost -d movie_recommender -f sql/migrations/add_recommendations.sql

# Run recommendation updater (continuous mode)
python src/update_recommendations.py --mode continuous --interval 60

# Or run once
python src/update_recommendations.py --mode once

# Check refresh queue
psql -U postgres -h localhost -d movie_recommender \
  -c "SELECT * FROM user_refresh_queue WHERE processed = FALSE;"

# Check recommendations for a user
psql -U postgres -h localhost -d movie_recommender \
  -c "SELECT u.user_id, m.title, r.score, r.generated_at 
      FROM recommendations r 
      JOIN movies m ON r.movie_id = m.movie_id 
      WHERE r.user_id = 5 
      ORDER BY r.score DESC 
      LIMIT 10;"

# Monitor recommendation refresh rate
psql -U postgres -h localhost -d movie_recommender \
  -c "SELECT COUNT(*) as total_refreshes, 
             AVG(EXTRACT(EPOCH FROM (processed_at - created_at))) as avg_latency_seconds
      FROM user_refresh_queue 
      WHERE processed = TRUE;"
```

---

## 📊 Data Flow Example

**Step 1: User activity triggers refresh**
```
User 42 rates movies: 101, 102, 103, ..., 110 (10 ratings)
          ↓
Spark detects threshold
          ↓
INSERT INTO user_refresh_queue (user_id=42, trigger_reason='rating_threshold')
```

**Step 2: Recommendation updater processes**
```
Poll queue → Find user_id=42
          ↓
Fetch all ratings for user 42
          ↓
Run collaborative filtering
          ↓
Generate top 10 recommendations with scores
          ↓
DELETE FROM recommendations WHERE user_id=42
INSERT INTO recommendations (user_id=42, movie_id=X, score=Y) × 10
          ↓
UPDATE user_refresh_queue SET processed=TRUE WHERE user_id=42
```

---

## 🎓 Learning Goals

By end of Phase 4, you'll understand:
- Trigger-based data processing patterns
- Queue-based job processing
- Incremental vs full model retraining
- Cold start problem and mitigation strategies
- Scheduling background jobs
- Maintaining recommendation freshness

---

## 🚧 Common Pitfalls

- **Race conditions:** Multiple workers processing same user (use database locks or processed flag)
- **Stale queue:** Queue grows faster than processing (monitor queue depth)
- **Model staleness:** Base model never retrained (schedule periodic full retrain)
- **Memory issues:** Loading entire ratings table for retraining (implement sampling or incremental)
- **Duplicate recommendations:** Not clearing old recommendations before inserting new ones
- **Infinite loops:** Threshold triggers continuously if not tracked properly
- **Cold start ignored:** New users get no recommendations (always have fallback)

---

## 🔍 Monitoring Queries

### Queue Health
```sql
-- Check queue backlog
SELECT 
  COUNT(*) FILTER (WHERE processed = FALSE) as pending,
  COUNT(*) FILTER (WHERE processed = TRUE) as completed,
  AVG(EXTRACT(EPOCH FROM (processed_at - created_at))) as avg_processing_time_sec
FROM user_refresh_queue;
```

### Recommendation Coverage
```sql
-- How many users have recommendations?
SELECT 
  COUNT(DISTINCT user_id) as users_with_recommendations
FROM recommendations;

-- Recommendation freshness
SELECT 
  DATE_TRUNC('hour', generated_at) as hour,
  COUNT(DISTINCT user_id) as users_refreshed
FROM recommendations
GROUP BY hour
ORDER BY hour DESC;
```

### Quality Check
```sql
-- Check for users with no recommendations
SELECT up.user_id 
FROM user_profiles up
LEFT JOIN recommendations r ON up.user_id = r.user_id
WHERE r.user_id IS NULL
  AND up.total_ratings >= 5;
```

---

## 🏗️ Architecture Flow

```
User rates 10 movies
         ↓
Spark Streaming (detects threshold)
         ↓
INSERT into user_refresh_queue
         ↓
Recommendation Updater (polls queue)
         ↓
Fetch user ratings from PostgreSQL
         ↓
Run Collaborative Filtering (Surprise)
         ↓
Generate top 10 predictions
         ↓
Write to recommendations table
         ↓
Mark user as processed
```

---

## ⚙️ Configuration Options

**Threshold Settings:**
- Rating count threshold: 10 (adjustable)
- Refresh interval: 60 seconds (adjustable)
- Batch size: Process 10 users per batch

**Model Settings:**
- Algorithm: SVD (or KNN)
- Number of recommendations: 10
- Minimum rating count for collaborative filtering: 5
- Fallback for cold start: Top 20 popular movies

---

## ✅ Exit Criteria

- User rates 10 movies → appears in queue
- Recommendation updater processes queue continuously
- Recommendations update within 5 minutes
- Cold start users get fallback recommendations
- System runs for 1 hour processing multiple users
- Database queries show fresh recommendations

---

## ⏱️ Time Estimate

**Total:** 16-18 hours over 3 days  
**Difficulty:** Medium-Hard

---

## 🎯 Success Metrics

- **Trigger accuracy:** 100% of users hitting threshold are queued
- **Processing latency:** < 5 minutes from trigger to updated recommendations
- **Coverage:** 95%+ of active users have recommendations
- **Freshness:** Recommendations generated within last hour for active users
- **Cold start handling:** 100% of new users get fallback recommendations