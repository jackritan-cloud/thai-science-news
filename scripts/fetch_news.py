import json
import os
from datetime import datetime, timezone
import requests

API_KEY = os.environ["NEWSDATA_API_KEY"]
URL = "https://newsdata.io/api/2/news"

headers = {
    "X-ACCESS-KEY": API_KEY
}

params = {
    "language": "th",
    "category": "science",
    "remove_duplicate": 1
}

res = requests.get(URL, headers=headers, params=params, timeout=20)
if not res.ok:
    print("API Error Response:", res.text)
res.raise_for_status()
payload = res.json()

os.makedirs("data", exist_ok=True)
output = {
    "fetched_at": datetime.now(timezone.utc).isoformat(),
    "totalResults": payload.get("totalResults", 0),
    "results": payload.get("results", [])
}

with open("data/science-news-th.json", "w", encoding="utf-8") as f:
    json.dump(output, f, ensure_ascii=False, indent=2)

print(f"Saved {len(output['results'])} Thai science articles.")
