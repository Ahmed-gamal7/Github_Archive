GitHub Archive Data Pipeline

A data engineering portfolio project built on GH Archive, the public record of GitHub activity, published as one gzipped JSON file per hour.

Goal

Build a batch ELT pipeline step by step: download hourly event files, store the raw data, flatten the nested JSON into staging tables, and load a star schema for analytics.

Status
Step	State
Extract: download one hourly file and profile it	Done
Download a range of hours with retries	Next
Staging layer (flatten JSON)	Planned
Star schema in a warehouse	Planned
Scheduling with Airflow in Docker	Planned
Data source

GH Archive serves static files over HTTP at https://data.gharchive.org/YYYY-MM-DD-H.json.gz. Each file holds one JSON event per line. This is file download, not an API. The first file explored is 2015-01-01-12 (small and old, good for development).

How to run
bash
python -m venv .venv
.venv\Scripts\activate          # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
python Extract/GH_Archive.py

The raw file is saved to data/raw/ (ignored by Git). If it already exists, the download is skipped.

Design decisions
Chunked download to a .part file, renamed when complete. A broken connection never leaves a half-downloaded file that looks finished.
Skip if the file exists. Re-running the script is safe (idempotent).
Events are read with a generator. One event is in memory at a time, so the same code works on recent files that are much larger.
Counting is separated from printing, so the profiling logic can be tested and reused.
Findings: file 2015-01-01-12

1. Size and top event types. 8,273 events, 0 bad lines. The top three types are PushEvent (4,284), WatchEvent (994) and CreateEvent (981). There are 14 event types in total.

2. Which keys are in every event? The script now counts, for every top-level key, how many events contain it. Keys not present in every event are flagged in the output. TODO: paste the result here (for example the share of events that have org).

3. How does payload differ by event type? Very much. A WatchEvent payload has one key (action), a PublicEvent payload is empty, while PushEvent carries a list of commits and PullRequestEvent carries a large nested pull request object. One fact table cannot hold all of these columns without most being empty, so the design needs a common fact_events table (id, type, actor, repo, time) plus separate detail tables per event type, or only the fields needed for the analytics questions.

Next
Download a full day (24 files) with retries and error handling.
Land the raw files in a clear folder layout, then flatten into staging.
