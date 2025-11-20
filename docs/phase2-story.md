# 📖 Phase 2: Kafka Setup

## User Story

**As a** data engineer building a streaming pipeline  
**I want to** set up Kafka to stream user events  
**So that** I can decouple event generation from processing and enable real-time data flow

---

## 🎯 Acceptance Criteria

**Given** Kafka is running locally via Docker  
**When** the event producer generates simulated user events  
**Then** events are successfully published to the Kafka topic

**Given** events are being published to Kafka  
**When** the consumer reads from the topic  
**Then** all events are received and printed to console without data loss

---

## 📝 Tasks Breakdown

### Task 2.1: Install Kafka via Docker (1 hour)
- Create `docker-compose.yml` with Kafka and Zookeeper services
- Start services: `docker-compose up -d`
- Verify Kafka is running: check logs
- Test connectivity to Kafka broker

### Task 2.2: Create Kafka Topic (30 min)
- Create topic `user-events` with 3 partitions
- Configure retention: 7 days
- Verify topic creation: `kafka-topics --list`
- Understand partitions and replication

### Task 2.3: Build Event Simulator Producer (3 hours)
- Write `src/event_simulator.py`
- Generate realistic user events:
  - 100 simulated users (user_id: 1-100)
  - Random movie selections from database
  - Event types: watch, rate, skip
  - Realistic event sequences (watch → complete → rate)
- Send events to Kafka at 1-10 events/second
- Add JSON serialization
- Include error handling and logging

### Task 2.4: Implement User Behavior Logic (2 hours)
- Track per-user state (movies already watched)
- Generate logical event sequences:
  - User watches movie → completes → rates
  - Don't repeat same movie immediately
  - Mix of active (frequent events) and inactive users
- Weight event types realistically (80% watch, 15% rate, 5% skip)
- Add timestamps for each event

### Task 2.5: Build Simple Consumer (1 hour)
- Write `src/simple_consumer.py`
- Subscribe to `user-events` topic
- Read messages in real-time
- Parse JSON and print to console
- Handle offset management
- Add graceful shutdown (Ctrl+C)

### Task 2.6: Test End-to-End Flow (1 hour)
- Run producer and consumer simultaneously
- Verify 300+ events processed in 5 minutes
- Check for data loss or duplicates
- Monitor Kafka metrics (lag, throughput)
- Test failure scenarios (stop/restart consumer)

---

## 🧪 Testing Checklist

- [ ] Docker containers running (Kafka + Zookeeper)
- [ ] Topic `user-events` exists with correct configuration
- [ ] Producer sends events without errors
- [ ] Consumer receives all events in order
- [ ] Event JSON structure matches schema
- [ ] No duplicate or missing events
- [ ] Producer rate: 1-10 events/second achieved
- [ ] Consumer keeps up with producer (no lag)
- [ ] System handles graceful shutdown

---

## 📦 Deliverables

1. **`docker-compose.yml`** - Kafka and Zookeeper setup
2. **`src/event_simulator.py`** - Event producer generating user behavior
3. **`src/simple_consumer.py`** - Basic consumer printing events
4. **`config/kafka_topics.sh`** (optional) - Script to create topics

---

## ⚡ Quick Start Commands

```bash
# Start Kafka and Zookeeper
docker-compose up -d

# Create topic
docker exec -it kafka kafka-topics.sh --create \
  --topic user-events \
  --bootstrap-server localhost:9092 \
  --partitions 3 \
  --replication-factor 1

# List topics
docker exec -it kafka kafka-topics.sh --list \
  --bootstrap-server localhost:9092

# Run producer (separate terminal)
python src/event_simulator.py

# Run consumer (separate terminal)
python src/simple_consumer.py

# Check consumer lag
docker exec -it kafka kafka-consumer-groups.sh \
  --bootstrap-server localhost:9092 \
  --group movie-rec-group \
  --describe
```

---

## 📊 Event Schema Example

```json
{
  "user_id": 42,
  "movie_id": 318,
  "event_type": "rate",
  "rating": 4.5,
  "timestamp": "2025-11-20T14:32:15"
}
```

---

## 🎓 Learning Goals

By end of Phase 2, you'll understand:
- How Kafka brokers and topics work
- Producer-consumer pattern for streaming data
- Partitioning and offset management
- JSON serialization for event streaming
- Basic Kafka monitoring and troubleshooting

---

## 🚧 Common Pitfalls

- **Port conflicts:** Kafka uses 9092, Zookeeper uses 2181 (check if already in use)
- **Serialization errors:** Ensure JSON is valid before sending to Kafka
- **Consumer lag:** If consumer is slow, events pile up (monitor lag)
- **Connection errors:** Check `bootstrap-server` address matches Docker network
- **Offset reset:** Understand `auto.offset.reset` config (earliest vs latest)

---

## 🔍 Validation Steps

### Producer Validation
```bash
# Watch events being produced
docker exec -it kafka kafka-console-consumer.sh \
  --bootstrap-server localhost:9092 \
  --topic user-events \
  --from-beginning
```

### Consumer Validation
```bash
# Check consumer group status
docker exec -it kafka kafka-consumer-groups.sh \
  --bootstrap-server localhost:9092 \
  --describe \
  --group movie-rec-group
```

---

## ✅ Exit Criteria

- Producer generates 300+ events over 5 minutes
- Consumer receives and prints all events without errors
- System runs stably with no crashes
- You understand how to monitor Kafka lag and throughput

---

## ⏱️ Time Estimate

**Total:** 8-9 hours over 2 days  
**Difficulty:** Medium

---

## 🎯 Success Metrics

- **Throughput:** 5-10 events/second sustained
- **Latency:** Events appear in consumer within 1 second
- **Reliability:** Zero data loss over 10-minute test run
- **Uptime:** System runs for 1 hour without intervention