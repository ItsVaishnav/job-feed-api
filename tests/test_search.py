from jobfeed.feed import is_fresher, load, search


def test_search_filters_by_city_alias_and_role():
    jobs = [
        {"company": "A", "title": "Data Analyst", "city": "PUNE", "experience": "0-2 yrs", "posted_on": "2026-11-10", "url": "https://x/1"},
        {"company": "B", "title": "Junior Data Analyst", "city": "pune", "experience": "Fresher", "posted_on": "2026-11-20", "url": "https://x/2"},
        {"company": "C", "title": "Senior Data Analyst", "city": "Pune", "experience": "3-5 years", "posted_on": "2026-11-25", "url": "https://x/3"},
        {"company": "D", "title": "Backend Engineer", "city": "bangalore", "experience": "1-3 years", "posted_on": "2026-11-22", "url": "https://x/4"},
    ]
    res = search(jobs, city="pune", role_contains="analyst")
    assert [r["company"] for r in res] == ["B", "A"]
    assert all(r["city"] == "Pune" for r in res)

    blr = search(jobs, city="Bengaluru")
    assert [r["company"] for r in blr] == ["D"]
    assert blr[0]["city"] == "Bengaluru"


def test_search_fresher_only_false_includes_experienced():
    jobs = [
        {"company": "A", "title": "Data Analyst", "city": "Pune", "experience": "0-2 yrs", "posted_on": "2026-11-10", "url": "https://x/1"},
        {"company": "C", "title": "Senior Data Analyst", "city": "Pune", "experience": "3-5 years", "posted_on": "2026-11-25", "url": "https://x/3"},
    ]
    res = search(jobs, city="Pune", role_contains="analyst", fresher_only=False)
    assert [r["company"] for r in res] == ["C", "A"]


def test_search_on_real_dataset_sorted_newest_first():
    jobs = load("data/jobs.json")
    res = search(jobs, city="Pune", role_contains="analyst")
    assert len(res) > 0
    assert all(r["city"] == "Pune" for r in res)
    assert all("analyst" in r["title"].lower() for r in res)
    assert all(is_fresher(r) for r in res)
    dates = [r["posted_on"] for r in res]
    assert dates == sorted(dates, reverse=True)
