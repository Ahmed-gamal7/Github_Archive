import gzip
import requests
import json
import os
from collections import Counter


def download_file(url, filename):

    if os.path.exists(filename):
        print("File already exists, skipping download")
        return

    temp_filename = filename + ".testing"

    try:
        response = requests.get(url, stream=True, timeout=30)
        response.raise_for_status()

        with open(temp_filename, 'wb') as file:
            for chunk in response.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    file.write(chunk)

        os.replace(temp_filename, filename)
        print("Download completed successfully.")

    except Exception:
        if os.path.exists(temp_filename):
            os.remove(temp_filename)
        raise


def read_events(filename):

    events = []
    bad_lines = 0

    with gzip.open(filename, 'rt', encoding='utf-8') as file:

        for i in file:
            try:
                event = json.loads(i)
                events.append(event)

            except json.JSONDecodeError:
                bad_lines += 1

    return events, bad_lines




def profile(filename):

    events, bad_lines = read_events(filename)

    count = 0
    event_types = {}
    top_level_keys = set()
    payload_keys = {}
    sample_events = []

    for event in events:

        count += 1

        # Get the event type and count it
        event_type = event.get('type', 'Unknown')
        event_types[event_type] = event_types.get(event_type, 0) + 1

        # Collect top-level keys without duplicates
        top_level_keys.update(event.keys())

        # Collect payload keys for each event type
        payload = event.get('payload', {})

        if isinstance(payload, dict):
            if event_type not in payload_keys:
                payload_keys[event_type] = set()

            payload_keys[event_type].update(payload.keys())

        # Store the first two events
        if len(sample_events) < 2:
            sample_events.append(event)

    # Print results
    print("Total number of events in the dataset:", count)
    print("Bad lines:", bad_lines)

    print("\nEvents per type:", event_types)

    print("\nTop-level keys:", top_level_keys)

    print("\nPayload keys by event type:")
    for event_type, keys in payload_keys.items():
        print(event_type, keys)

    print("\nSample events:")
    for s in sample_events:
        print(json.dumps(s, indent=2, ensure_ascii=False))


url = 'http://data.gharchive.org/2015-01-01-12.json.gz'
filename = 'dataset1.json.gz'

download_file(url, filename)
profile(filename)
