# 📖 Phase 5: Dashboard

## User Story

**As a** portfolio reviewer or end user  
**I want to** see a web interface displaying user recommendations and activity  
**So that** I can visualize the streaming pipeline's output and verify it works correctly

---

## 🎯 Acceptance Criteria

**Given** the Flask app is running  
**When** I visit the homepage  
**Then** I see a list of all simulated users

**Given** I click on a specific user  
**When** the user detail page loads  
**Then** I see their rating history and current top 10 personalized recommendations

**Given** recommendations have been updated  
**When** I refresh the page  
**Then** I see the latest recommendations with timestamps

---

## 📝 Tasks Breakdown

### Task 5.1: Set Up Flask Application (1 hour)
- Create `src/app.py`
- Install Flask: `pip install flask`
- Create basic Flask app structure:
  - Routes: `/`, `/user/<user_id>`, `/activity`
  - Database connection setup
  - Error handling (404, 500 pages)
- Test: Run `flask run` and access `http://localhost:5000`

### Task 5.2: Build Homepage (2 hours)
- Create `templates/index.html`
- Display list of users from `user_profiles` table
- Show for each user:
  - User ID
  - Total watches
  - Total ratings
  - Last activity timestamp
  - Link to user detail page
- Add basic styling (Bootstrap or custom CSS)
- Make table sortable (by activity, by rating count)

### Task 5.3: Build User Detail Page (3 hours)
- Create `templates/user_detail.html`
- Display user information:
  - User ID and profile stats
  - Recent ratings (last 10-20 movies rated)
  - Current recommendations (top 10)
- Show for each recommendation:
  - Movie title
  - Predicted score
  - Genres
  - When recommendation was generated
- Add navigation back to homepage

### Task 5.4: Build Activity Feed Page (2 hours)
- Create `templates/activity.html`
- Display recent events from the system:
  - Latest user ratings
  - Recent recommendation refreshes
  - System statistics
- Show real-time metrics:
  - Total events processed today
  - Active users (activity in last hour)
  - Recommendations generated today
- Optional: Auto-refresh every 30 seconds

### Task 5.5: Add Basic Styling (2 hours)
- Create `static/css/style.css`
- Add responsive design (mobile-friendly)
- Use color scheme:
  - Primary: Movie/entertainment theme colors
  - Highlight active/fresh recommendations
- Add movie poster placeholders (optional)
- Style tables and cards nicely
- Add navigation menu

### Task 5.6: Add Database Queries (2 hours)
- Create `src/database.py` helper module
- Implement query functions:
  - `get_all_users()` - list users with stats
  - `get_user_profile(user_id)` - user details
  - `get_user_ratings(user_id, limit)` - rating history
  - `get_user_recommendations(user_id)` - top recommendations
  - `get_recent_activity(limit)` - latest system events
- Add connection pooling
- Handle query errors gracefully

### Task 5.7: Add Search & Filters (1 hour, optional)
- Add search box on homepage (search by user ID)
- Filter users by activity level
- Sort recommendations by score
- Filter by genre (if showing movie recommendations)

### Task 5.8: Testing & Polish (1 hour)
- Test all routes with different users
- Test with users who have no recommendations (cold start)
- Test with users who have no ratings
- Check mobile responsiveness
- Fix any visual bugs
- Add loading indicators
- Test error pages (404, 500)

---

## 🧪 Testing Checklist

- [ ] Flask app starts without errors
- [ ] Homepage displays user list
- [ ] User detail page shows recommendations
- [ ] All links work correctly
- [ ] Database queries return correct data
- [ ] Page handles missing data gracefully
- [ ] CSS styling applied correctly
- [ ] Mobile responsive design works
- [ ] Activity feed shows recent events
- [ ] Navigation between pages works
- [ ] Error pages display properly

---

## 📦 Deliverables

1. **`src/app.py`** - Flask application main file
2. **`src/database.py`** - Database query helper functions
3. **`templates/index.html`** - Homepage template
4. **`templates/user_detail.html`** - User detail page template
5. **`templates/activity.html`** - Activity feed template
6. **`templates/base.html`** - Base template (for layout consistency)
7. **`static/css/style.css`** - Custom styles
8. **`requirements.txt`** (updated) - Add Flask dependencies

---

## ⚡ Quick Start Commands

```bash
# Install Flask
pip install flask psycopg2-binary

# Run development server
export FLASK_APP=src/app.py
export FLASK_ENV=development
flask run

# Or run directly
python src/app.py

# Access dashboard
open http://localhost:5000
```

---

## 🎨 Page Layouts

### Homepage (`/`)
```
┌─────────────────────────────────────┐
│ 🎬 Movie Recommendation System      │
├─────────────────────────────────────┤
│                                     │
│ User List                           │
│ ┌─────────────────────────────────┐│
│ │ ID  │ Watches │ Ratings │ Last  ││
│ ├─────┼─────────┼─────────┼───────┤│
│ │ 1   │ 45      │ 23      │ 2m ago││
│ │ 2   │ 67      │ 34      │ 5m ago││
│ │ ... │ ...     │ ...     │ ...   ││
│ └─────────────────────────────────┘│
└─────────────────────────────────────┘
```

### User Detail (`/user/5`)
```
┌─────────────────────────────────────┐
│ User #5 Profile                     │
├─────────────────────────────────────┤
│ Stats: 45 watches, 23 ratings       │
│ Last active: 2 minutes ago          │
│                                     │
│ 🎯 Recommended Movies               │
│ ┌─────────────────────────────────┐│
│ │ 1. The Matrix (Score: 4.8)      ││
│ │ 2. Inception (Score: 4.7)       ││
│ │ 3. Interstellar (Score: 4.6)    ││
│ └─────────────────────────────────┘│
│                                     │
│ 📊 Recent Ratings                   │
│ ┌─────────────────────────────────┐│
│ │ Pulp Fiction - ⭐ 5.0 (1h ago)  ││
│ │ Forrest Gump - ⭐ 4.5 (2h ago)  ││
│ └─────────────────────────────────┘│
└─────────────────────────────────────┘
```

---

## 🎓 Learning Goals

By end of Phase 5, you'll understand:
- Building web applications with Flask
- Template rendering with Jinja2
- Database integration in web apps
- Responsive web design basics
- RESTful route design
- Error handling in web applications

---

## 🚧 Common Pitfalls

- **Database connection leaks:** Close connections after queries (use context managers)
- **SQL injection:** Use parameterized queries, not string formatting
- **Missing data handling:** Check for None/empty results before rendering
- **Static files not loading:** Ensure correct path: `url_for('static', filename='...')`
- **Template not found:** Templates must be in `templates/` directory
- **Port already in use:** Change port with `flask run --port 5001`
- **Database connection errors:** Verify PostgreSQL is running and credentials are correct

---

## 🔍 Sample Queries for Dashboard

### Homepage Data
```python
def get_all_users():
    query = """
        SELECT 
            user_id,
            total_watches,
            total_ratings,
            last_activity
        FROM user_profiles
        ORDER BY last_activity DESC
        LIMIT 100
    """
    return execute_query(query)
```

### User Recommendations
```python
def get_user_recommendations(user_id):
    query = """
        SELECT 
            m.title,
            m.genres,
            r.score,
            r.generated_at
        FROM recommendations r
        JOIN movies m ON r.movie_id = m.movie_id
        WHERE r.user_id = %s
        ORDER BY r.score DESC
        LIMIT 10
    """
    return execute_query(query, (user_id,))
```

### Recent Activity
```python
def get_recent_activity(limit=50):
    query = """
        SELECT 
            user_id,
            movie_id,
            rating,
            timestamp
        FROM ratings
        ORDER BY timestamp DESC
        LIMIT %s
    """
    return execute_query(query, (limit,))
```

---

## 🏗️ File Structure

```
src/
├── app.py                 # Main Flask application
├── database.py            # Database helper functions
├── templates/
│   ├── base.html         # Base layout (header, footer)
│   ├── index.html        # Homepage
│   ├── user_detail.html  # User detail page
│   ├── activity.html     # Activity feed
│   └── error.html        # Error page
└── static/
    ├── css/
    │   └── style.css     # Custom styles
    └── images/
        └── logo.png      # Logo (optional)
```

---

## 🎨 Styling Tips

**Color Palette (Movie Theme):**
- Primary: `#e50914` (Netflix red) or `#ffd700` (gold)
- Background: `#141414` (dark) or `#ffffff` (light)
- Text: `#ffffff` on dark, `#333333` on light
- Accent: `#564d4d` (gray)

**Fonts:**
- Headings: Bold, sans-serif (e.g., Arial, Helvetica)
- Body: Clean, readable (e.g., system fonts)

**Components:**
- Cards for user profiles and recommendations
- Tables for ratings history
- Badges for stats (watches, ratings)
- Icons for actions (🎬 for movies, ⭐ for ratings)

---

## ✅ Exit Criteria

- Dashboard accessible at `http://localhost:5000`
- All users visible on homepage
- Clicking user shows their recommendations
- Recommendations display correctly with scores
- Navigation works between all pages
- Design is clean and professional
- Mobile responsive (test on phone browser)
- No broken links or images

---

## ⏱️ Time Estimate

**Total:** 12-14 hours over 2 days  
**Difficulty:** Easy to Medium

---

## 🎯 Success Metrics

- **Load time:** Pages load in < 2 seconds
- **Usability:** Navigation intuitive, no confusion
- **Visual quality:** Professional appearance, no broken layouts
- **Data accuracy:** Displayed data matches database
- **Error handling:** Graceful handling of missing/invalid data
- **Responsiveness:** Works on desktop and mobile

---

## 🚀 Optional Enhancements (Post-Phase 5)

- Add charts (rating distribution, activity over time)
- WebSocket integration for real-time updates
- User authentication (login system)
- Ability to manually trigger recommendation refresh
- Export recommendations as PDF/CSV
- Dark mode toggle
- Movie posters from TMDB API
- Search functionality across all movies
- Comparison view (compare two users' recommendations)