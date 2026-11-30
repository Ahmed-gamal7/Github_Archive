# Github_Archive
built a ETL pipeline. Downloading a hourly Download hourly files with Python, land the raw JSON, flatten into staging, load a star schema

## extract data from website with API
Part A: Download

Download one small old hourly file (the 2015-01-01-12 one) from GH Archive into a data/raw folder.
Download it in chunks instead of loading it all into memory.
Write to a temporary name first and rename it only when the download is complete.
If the file already exists, skip the download.

Part B: Inspect

Read the .gz file line by line, parsing each line as one JSON event.
Count the total events, the events per type, and any lines that fail to parse.
Collect the top-level keys across all events.
For each event type, collect the keys that appear inside payload.
Print one or two sample events nicely formatted.
