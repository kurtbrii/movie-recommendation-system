# 📖 Phase 1: Data Setup & Offline Recommendations

## User Story

**As a** data engineer building a recommendation system  
**I want to** load movie data and generate basic recommendations offline  
**So that** I can verify the recommendation algorithm works before adding streaming complexity

---

## 🎯 Acceptance Criteria

**Given** the MovieLens 100k dataset is downloaded  
**When** I run the data loading script  
**Then** the PostgreSQL database contains all movies and ratings

**Given** a user with existing ratings in the database  
**When** I run the recommendation script for that user  
**Then** I receive a list of 10 recommended movies that make sense based on their rating history

---

## 📝 Tasks Breakdown

### Task 1.1: Environment Setup (30 min)
- Install PostgreSQL locally via Docker
- Create database `movie_recommender`
- Install Python dependencies: `pandas`, `psycopg2`, `scikit-surprise`

### Task 1.2: Download & Explore Data (1 hour)
- Download MovieLens 100k from https://grouplens.org/datasets/movielens/100k/
- Extract files: `ratings` (ratings), `@movies.csv` (movies)
- Open in pandas, understand schema
- Check: How many users? How many movies? Rating distribution?

### Task 1.3: Create Database Schema (1 hour)
- Write `sql/schema.sql`:
  - `movies` table (movie_id, title, genres)
  - `ratings` table (user_id, movie_id, rating, timestamp)
- Run schema creation
- Test: Query empty tables

### Task 1.4: Load Data into PostgreSQL (2 hours)
- Write `src/load_data.py`:
  - Parse `@movies.csv` → insert into `movies` table
  - Parse `ratings` → insert into `ratings` table
- Handle encoding issues (MovieLens has ISO-8859-1)
- Run script
- Validate: Count rows, spot-check data quality

### Task 1.5: Build Collaborative Filtering Model (3 hours)
- Write `src/recommendation.py`
- Use Surprise library's SVD algorithm
- Load ratings from database
- Train model on all ratings
- Test: Generate recommendations for User 1
- Manually verify: Do recommendations align with User 1's taste?

### Task 1.6: Create Recommendation Function (2 hours)
- Write function: `get_recommendations(user_id, top_n=10)`
- Returns: List of (movie_id, title, predicted_rating)
- Exclude movies user already rated
- Test with 5 different users
- Document results in notebook or console output

---

## 🧪 Testing Checklist

- [ ] PostgreSQL running and accessible
- [ ] Database has ~1,700 movies loaded
- [ ] Database has ~100,000 ratings loaded
- [ ] Can query: "SELECT * FROM movies LIMIT 5"
- [ ] Surprise model trains without errors
- [ ] Recommendation function returns 10 movies
- [ ] Recommended movies are NOT already rated by user
- [ ] Recommendations differ between users with different tastes

---

## 📦 Deliverables

1. **`sql/schema.sql`** - Database table definitions
2. **`src/load_data.py`** - Script to populate database from MovieLens files
3. **`src/recommendation.py`** - Collaborative filtering implementation
4. **`notebooks/phase1_validation.ipynb`** (optional) - Show recommendations for 3-5 sample users

---

## ⚡ Quick Start Commands

```bash
# Start PostgreSQL
docker run --name postgres -e POSTGRES_PASSWORD=password -p 5432:5432 -d postgres

# Create database
psql -U postgres -h localhost -c "CREATE DATABASE movie_recommender;"

# Run schema
psql -U postgres -h localhost -d movie_recommender -f sql/schema.sql

# Load data
python src/load_data.py

# Generate recommendations
python src/recommendation.py --user_id 1
```

---

## 🎓 Learning Goals

By end of Phase 1, you'll understand:
- How collaborative filtering works
- How to work with PostgreSQL from Python
- MovieLens dataset structure
- Difference between user-based and item-based recommendations

---

## 🚧 Common Pitfalls

- **MovieLens encoding issues:** Use `encoding='ISO-8859-1'` when reading files
- **Cold start:** New users have no recommendations (handle gracefully)
- **Model training time:** 100k ratings trains in ~10 seconds, acceptable
- **Missing movies:** Ensure all movie_ids in ratings exist in movies table

---

## ✅ Exit Criteria

You can run a command and get sensible movie recommendations for any user in the database.

---

## ⏱️ Time Estimate

**Total:** 9-10 hours over 3 days  
**Difficulty:** Easy to Medium