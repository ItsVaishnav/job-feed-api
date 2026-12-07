# Notes

- **What broke:** `normalize_city` looked up raw mixed-case city names against lowercase `CITY_ALIASES`, `min_years` returned `nums[-1]` (highest number instead of lowest), and `dedupe` was case-sensitive and did not ignore `?utm_source=feed` tracking parameters.
- **What changed:** Lowercased alias lookup in `normalize_city`, switched `min_years` to `min(...)`, normalized `(company, title, city)` + stripped `utm_*` URL query params in `dedupe`, added `search(jobs, city, role_contains, fresher_only)` in `jobfeed/feed.py` (sorted newest first by `posted_on`), and added a FastAPI `GET /jobs` endpoint in `app.py` with tests in `tests/test_search.py`.
- **What I threw away / limits:** Skipped the frontend UI (picked the backend track), avoided fuzzy title matching in `dedupe` to prevent false positives, and deployed on Render free tier (`https://job-feed-api.onrender.com`) so cold starts may take ~30s.
