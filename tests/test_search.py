from jobfeed.feed import load, fresher_feed, search, is_fresher

JOBS = load()


def test_search_defaults_to_fresher_feed_newest_first():
    r = search(JOBS)
    assert r and all(is_fresher(j) for j in r)
    dates = [j["posted_on"] for j in r]
    assert dates == sorted(dates, reverse=True)


def test_search_city_ignores_case_and_aliases():
    assert search(JOBS, city="pune") == search(JOBS, city="PUNE")
    assert search(JOBS, city="Bangalore") == search(JOBS, city="Bengaluru")
    assert all(j["city"] == "New Delhi" for j in search(JOBS, city="Delhi"))


def test_search_role_contains_is_case_insensitive():
    r = search(JOBS, role_contains="ANALYST")
    assert r and all("analyst" in j["title"].lower() for j in r)


def test_blank_filters_are_ignored_and_unknown_city_is_empty():
    assert search(JOBS, city="", role_contains="  ") == search(JOBS)
    assert search(JOBS, city="Atlantis") == []


def test_fresher_only_false_returns_more():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))


def test_senior_duplicate_does_not_hide_fresher_post():
    senior = {"id": "1", "company": "A", "title": "Dev", "city": "Pune", "experience": "5+ years", "posted_on": "2026-11-01", "url": "u"}
    fresh = dict(senior, id="2", experience="Fresher")
    assert [j["id"] for j in fresher_feed([senior, fresh])] == ["2"]
