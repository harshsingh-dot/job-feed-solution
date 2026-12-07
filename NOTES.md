# NOTES

1. Broke: `normalize\_city` looked up aliases case-sensitively, so "Bangalore" stayed "Bangalore". Now lowercases the key first.
2. Broke: `min\_years` took the LAST number, so "0-2 yrs" became 2 and freshers were dropped. Now takes the first number.
3. Broke: `dedupe` was case-sensitive and ignored city aliases. Key is now normalised company + title + city; URL/utm params are not in the key.
4. Found beyond the tests: `fresher\_feed` deduped before filtering, and 51 groups share company/title/city at different experience levels, so a senior post could hide the fresher one. Now filter first, then dedupe (176 fresher posts out of 325).
5. Added `search()` in `jobfeed/feed.py` and Flask `GET /jobs?city=\&q=` (JSON list, newest first, `fresher\_only=false` optional). City accepts aliases/any case.
6. Also made `load()` independent of the working directory and added `conftest.py` so pytest works from any folder. Original tests are untouched; I added tests/test\_search.py and tests/test\_api.py.
7. Threw away: URL in the dedupe key (docstring says company+title+city); pagination, DB and auth (out of scope for 60-90 min).
8. Assumptions: "1-3 years" counts as fresher because it accepts 1 year (per `is\_fresher`); dedupe keeps the first listing; ties on posted\_on sorted by id.
9. Could not do: deploy. render.yaml and the gunicorn start command are included but I did not get a live URL. Also no pagination, database or auth.

