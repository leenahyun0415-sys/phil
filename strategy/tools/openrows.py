"""Print open forecast rows for given market ids (one line each).

Usage: python3 strategy/tools/openrows.py <market_id> [<market_id> ...]
Read-only; used in step 5 to avoid duplicate records and to see the last read.
"""
import json
import sys

ids = set(sys.argv[1:])
with open("journal/forecasts.jsonl") as f:
    for line in f:
        r = json.loads(line)
        if r.get("market_id") in ids and r.get("status") == "open":
            print(r["id"], r["ts"], r["market_id"], r.get("outcome"),
                  "est", r.get("est_prob"), "mkt", r.get("market_prob_at_record"),
                  "end", r.get("end_date"), "|", r.get("question", "")[:70],
                  "|", (r.get("note") or "")[:160])
