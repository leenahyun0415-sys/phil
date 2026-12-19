"""List a screener work dir's markets, one line each, sorted by end date.

Usage: python3 strategy/tools/pool.py <work_dir> [--before ISO] [--grep WORD]
Read-only; used in step 5 to see the whole screened pool, not only collect's
top divergences (the screener ranks, it does not gate).
"""
import glob
import json
import sys

args = sys.argv[1:]
work = args[0]
before = args[args.index("--before") + 1] if "--before" in args else "9999"
word = args[args.index("--grep") + 1].lower() if "--grep" in args else ""
rows = []
for f in sorted(glob.glob(f"{work}/batch-*.json")):
    rows.extend(json.load(open(f))["markets"])
rows.sort(key=lambda m: m.get("end_date") or "")
for m in rows:
    end = (m.get("end_date") or "")[:16]
    if end >= before or word not in m.get("question", "").lower():
        continue
    px = ",".join(f"{k[:14]}={v}" for k, v in (m.get("market_prices") or {}).items())
    print(m["market_id"], end, f"liq={m.get('liquidity')}", px, "|", m.get("question", "")[:100])
