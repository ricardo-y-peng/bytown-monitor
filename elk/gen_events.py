import json
import random
import sys

seed = int(sys.argv[1])
rng = random.Random(seed)
paths = ["/login", "/index.html", "/api/devices", "/api/alerts", "/logout"]
statuses = [200, 200, 200, 200, 301, 404, 500]
with open("events.ndjson", "w", encoding="utf-8") as f:
    for i in range(60 + seed):
        f.write(json.dumps({"index": {"_index": "bytown-events"}}) + "\n")
        f.write(json.dumps({"id": i, "path": rng.choice(paths), "status": rng.choice(statuses), "bytes": rng.randint(100, 5000)}) + "\n")
