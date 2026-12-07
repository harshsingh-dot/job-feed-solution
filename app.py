"""GET /jobs?city=Pune&q=analyst  ->  JSON list, newest first.
Optional: fresher_only=false to include experienced posts too."""
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load()


@app.get("/")
def index():
    return jsonify(status="ok", try_=request.host_url + "jobs?city=Pune&q=analyst")


@app.get("/jobs")
def jobs():
    fresher_only = request.args.get("fresher_only", "true").strip().lower() not in ("false", "0", "no")
    return jsonify(search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q"), fresher_only=fresher_only))


if __name__ == "__main__":
    app.run(debug=True)
