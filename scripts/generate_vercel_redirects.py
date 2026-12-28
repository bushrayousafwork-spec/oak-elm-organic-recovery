import csv
import json
from pathlib import Path
from urllib.parse import urlsplit, parse_qsl

ROOT = Path(__file__).resolve().parents[1]
MAP_FILE = ROOT / "url-map.csv"
OUTPUT_FILE = ROOT / "vercel.json"

redirects = []

with MAP_FILE.open(encoding="utf-8-sig", newline="") as file:
    rows = csv.DictReader(file)

    for row in rows:
        old_url = row["old_url"]
        new_url = row["new_url"]

        parsed = urlsplit(old_url)

        rule = {
            "source": parsed.path,
            "destination": new_url,
            "permanent": False
        }

        query_conditions = [
            {
                "type": "query",
                "key": key,
                "value": value
            }
            for key, value in parse_qsl(
                parsed.query,
                keep_blank_values=True
            )
        ]

        if query_conditions:
            rule["has"] = query_conditions

        redirects.append(rule)

config = {
    "$schema": "https://openapi.vercel.sh/vercel.json",
    "redirects": redirects
}

OUTPUT_FILE.write_text(
    json.dumps(config, indent=2),
    encoding="utf-8"
)

print(f"Generated {len(redirects)} redirect rules.")
print(f"File: {OUTPUT_FILE}")