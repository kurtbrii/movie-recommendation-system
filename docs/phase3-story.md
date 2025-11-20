# 📖 Phase 3: Spark Streaming Integration

## User Story

**As a** data engineer building a real-time analytics pipeline  
**I want to** process streaming events from Kafka using Spark Streaming  
**So that** I can aggregate user activity and update profiles in real-time

---

## 🎯 Acceptance Criteria

**Given** events are flowing through Kafka  
**When** Spark Streaming job reads from the topic  
**Then** events are parsed, validated, and aggregated by user

**Given** user activity is aggregated  
**When** the processing window completes (every 30 seconds)  
**Then** the `user_profiles` table in PostgreSQL is updated with latest metrics

---

## 📝 Tasks Breakdown

### Task 3.1: Install PySpark (1 hour)
- Install PySpark and dependencies: `pyspark`, `kafka-python`
- Install Spark Kafka connector JAR files
- Configure PySpark environment variables
- Test basic Spark session creation
- Verify Spark can connect to PostgreSQL

### Task 3.2: Create User Profiles Table (30 min)
- Update `sql/schema.sql` with `user_profiles` table:
  - user_id (PK)
  - total_watches (INT)
  - total_ratings (INT)
  - avg_rating (FLOAT)
  - last_activity (TIMESTAMP)
- Run migration to add table
- Create initial records for all users (or handle on-demand creation)

### Task 3.3: Build Basic Spark Streaming Job (3 hours)
- Write `src/spark_streaming.py`
- Create Spark session with Kafka integration
- Read stream from `user-events` topic
- Parse JSON events into structured data
- Print events to console (validation step)
- Handle deserialization errors

### Task 3.4: Implement Event Validation (2 hours)
- Filter invalid events:
  - Missing required fields (user_id, movie_id, event_type)
  - Invalid event types
  - Out-of-range ratings (not between 1-5)
  - Invalid timestamps
- Log rejected events for debugging
- Count valid vs invalid events
- Create dead-letter queue (optional: send invalid events to separate topic)

### Task 3.5: Add Aggregation Logic (3 hours)
- Group events by user_id in 30-second windows
- Calculate per-user metrics:
  - Count of watch events → total_watches
  - Count of rate events → total_ratings
  - Average rating → avg_rating
  - Latest timestamp → last_activity
- Handle window operations (tumbling windows)
- Test aggregation with sample data

### Task 3.6: Write to PostgreSQL (2 hours)
- Implement `foreachBatch` function to write aggregates
- Use upsert logic (INSERT ... ON CONFLICT UPDATE)
- Batch database writes for efficiency
- Add connection pooling
- Handle database errors gracefully
- Log successful writes

### Task 3.7: Add Error Handling & Logging (1 hour)
- Wrap all operations in try-catch blocks
- Add structured logging (info, warning, error levels)
- Log processing metrics:
  - Events processed per batch
  - Processing time per batch
  - Database write latency
- Create health check endpoint (optional)

### Task 3.8: Integration Testing (2 hours)
- Run full pipeline: Producer → Kafka → Spark → Database
- Verify database updates every 30 seconds
- Test with 1000+ events
- Monitor Spark UI for job progress
- Check for memory leaks or performance degradation
- Test failure recovery (restart Spark job)

---

## 🧪 Testing Checklist

- [ ] PySpark installed and working
- [ ] Spark can read from Kafka topic
- [ ] Events are correctly parsed from JSON
- [ ] Invalid events are filtered out
- [ ] Aggregations calculate correctly
- [ ] Database connection successful
- [ ] User profiles update every 30 seconds
- [ ] No data loss during processing
- [ ] Spark job handles restarts gracefully
- [ ] Logging provides useful debugging info

---

## 📦 Deliverables

1. **`src/spark_streaming.py`** - Main Spark Streaming job
2. **`sql/migrations/add_user_profiles.sql`** - User profiles table schema
3. **`config/spark_config.py`** (optional) - Spark configuration settings
4. **`logs/`** - Directory for Spark application logs

---

## ⚡ Quick Start Commands

```bash
# Add user_profiles table
psql -U postgres -h localhost -d movie_recommender -f sql/migrations/add_user_profiles.sql

# Run Spark Streaming job
spark-submit \
  --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0 \
  --driver-memory 2g \
  --executor-memory 2g \
  src/spark_streaming.py

# Or using Python directly
python src/spark_streaming.py

# Monitor Spark UI
open http://localhost:4040

# Check database updates
psql -U postgres -h localhost -d movie_recommender \
  -c "SELECT * FROM user_profiles ORDER BY last_activity DESC LIMIT 10;"
```

---

## 📊 Aggregation Example

**Input events (30-second window):**
```json
{"user_id": 5, "event_type": "watch", "movie_id": 100, "timestamp": "..."}
{"user_id": 5, "event_type": "watch", "movie_id": 101, "timestamp": "..."}
{"user_id": 5, "event_type": "rate", "movie_id": 100, "rating": 4.5, "timestamp": "..."}
{"user_id": 5, "event_type": "rate", "movie_id": 101, "rating": 3.5, "timestamp": "..."}
```

**Output (database update):**
```sql
user_id: 5
total_watches: 2
total_ratings: 2
avg_rating: 4.0
last_activity: 2025-11-20T14:35:22
```

---

## 🎓 Learning Goals

By end of Phase 3, you'll understand:
- Spark Streaming fundamentals (DStreams/Structured Streaming)
- Kafka-Spark integration and offset management
- Window operations for stream aggregation
- Writing streaming results to databases
- Error handling in distributed systems
- Monitoring Spark jobs via Web UI

---

## 🚧 Common Pitfalls

- **Kafka connector issues:** Ensure correct Spark-Kafka package version matches Spark version
- **Serialization errors:** Kafka sends bytes, must decode to string then parse JSON
- **Window semantics:** Understand tumbling vs sliding windows
- **Database connection pooling:** Don't create new connection per record (use batching)
- **Checkpoint directory:** Spark needs checkpoint dir for fault tolerance
- **Memory issues:** Monitor driver/executor memory, adjust if OOM errors occur
- **Offset management:** Understand Spark's Kafka offset handling (auto-commit vs manual)

---

## 🔍 Debugging Tips

### Check Spark Logs
```bash
# View Spark application logs
tail -f logs/spark-streaming.log
```

### Monitor Kafka Consumer Lag
```bash
docker exec -it kafka kafka-consumer-groups.sh \
  --bootstrap-server localhost:9092 \
  --describe \
  --group spark-streaming-group
```

### Verify Database Updates
```sql
-- Check if profiles are updating
SELECT user_id, total_watches, total_ratings, last_activity 
FROM user_profiles 
ORDER BY last_activity DESC 
LIMIT 20;

-- Check update frequency
SELECT 
  DATE_TRUNC('minute', last_activity) as minute,
  COUNT(*) as users_updated
FROM user_profiles
GROUP BY minute
ORDER BY minute DESC;
```

---

## 🏗️ Architecture Flow

```
Kafka Topic (user-events)
         ↓
Spark Streaming (read stream)
         ↓
Parse JSON → Validate Events
         ↓
Window Aggregation (30s tumbling windows)
         ↓
Calculate Metrics per User
         ↓
Batch Write to PostgreSQL (foreachBatch)
         ↓
user_profiles table updated
```

---

## ✅ Exit Criteria

- Spark job runs continuously without crashes
- Database shows user profiles updating every 30 seconds
- Processing latency under 30 seconds (events appear in DB quickly)
- System handles 10 events/second throughput
- Logs clearly show processing progress and any errors

---

## ⏱️ Time Estimate

**Total:** 14-16 hours over 4 days  
**Difficulty:** Hard (most challenging phase)

---

## 🎯 Success Metrics

- **Processing latency:** Events processed within 30 seconds
- **Throughput:** Handle 10+ events/second sustained
- **Uptime:** Spark job runs for 1+ hour without manual intervention
- **Data accuracy:** User profile metrics match event counts (verify with manual calculation)
- **Error rate:** < 1% of events rejected due to validation errors