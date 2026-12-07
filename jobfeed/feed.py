"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, os, re

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "jobs.json")

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path=DATA_PATH):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join(city.split())
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None  # "0-2 yrs" -> 0, "5+ years" -> 5

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def _norm(text):
    return " ".join(text.split()).lower()

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city).
    Case, extra spaces and city aliases are ignored. URLs (and their tracking params) are not part of the key."""
    seen, out = set(), []
    for j in jobs:
        k = (_norm(j["company"]), _norm(j["title"]), normalize_city(j["city"]))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def _clean(jobs, fresher_only=True):
    # Filter BEFORE dedupe: the same company/title/city is often posted at several
    # experience levels, and a senior post listed first must not hide the fresher one.
    kept = [j for j in jobs if is_fresher(j)] if fresher_only else list(jobs)
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(kept)]

def fresher_feed(jobs):
    return _clean(jobs, fresher_only=True)

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Clean the feed, filter by city (alias/case-insensitive) and title substring
    (case-insensitive), and return it newest first. None or blank filters are ignored."""
    out = _clean(jobs, fresher_only)
    if city and city.strip():
        want = normalize_city(city)
        out = [j for j in out if j["city"] == want]
    if role_contains and role_contains.strip():
        q = _norm(role_contains)
        out = [j for j in out if q in _norm(j["title"])]
    return sorted(out, key=lambda j: (j["posted_on"], j["id"]), reverse=True)
