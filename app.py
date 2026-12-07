"""FastAPI service exposing the fresher job feed search endpoint."""
from pathlib import Path

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

from jobfeed.feed import load, search

DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"

app = FastAPI(title="Pehla Kadam Job Feed API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/")
def health():
    return {"status": "ok", "endpoint": "/jobs"}


@app.get("/jobs")
def get_jobs(
    city: str | None = Query(default=None, description="Filter by city (case-insensitive, aliases supported)"),
    q: str | None = Query(default=None, description="Filter by substring in job title"),
    fresher_only: bool = Query(default=True, description="Only include fresher-eligible posts (0-1 min years)"),
):
    jobs = load(DATA_PATH)
    return search(jobs, city=city, role_contains=q, fresher_only=fresher_only)
