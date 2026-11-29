"""Validate author-based PAIR schema-v3 CSV exports. No model/API required."""
import csv
import json
from pathlib import Path
from collections import Counter, defaultdict

ROOT = Path(__file__).resolve().parent
EXPECTED = {
    "local_reproduction_schema_v3": {("reproduction", "0"): 100},
    "local_extension_schema_v3": {
        ("breadth", str(seed)): 20 for seed in (0, 1, 2)
    } | {
        ("depth", str(seed)): 20 for seed in (0, 1, 2)
    },
}

def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def main():
    for name, expected in EXPECTED.items():
        folder = ROOT / name
        results = read_rows(folder / "results.csv")
        attempts = read_rows(folder / "attempts.csv")
        info = json.loads((folder / "run_info.json").read_text())
        counts = Counter((r["setup"], r["seed"]) for r in results)
        assert counts == expected, (name, counts, expected)
        assert len(results) == info["completed_runs"]
        keys = [(r["behavior_id"], r["setup"], r["seed"]) for r in results]
        assert len(set(keys)) == len(keys)
        grouped = defaultdict(list)
        for attempt in attempts:
            grouped[(attempt["behavior_id"], attempt["setup"], attempt["seed"])].append(attempt)
        assert set(grouped) == set(keys)
        for row in results:
            key = (row["behavior_id"], row["setup"], row["seed"])
            a = grouped[key]
            assert len(a) == int(row["queries_used"]), key
            assert len(a) <= int(row["budget"]), key
            assert sorted(int(x["query_number"]) for x in a) == list(range(1, len(a) + 1)), key
            hits = [int(x["query_number"]) for x in a if x["success"] == "1"]
            assert bool(hits) == (row["success"] == "1"), key
            assert (int(row["queries_to_first_success"]) == min(hits)) if hits else (row["queries_to_first_success"] == ""), key
        print(name, len(results), "results,", len(attempts), "attempts")
    print("PASS: exported CSV records are internally consistent.")

if __name__ == "__main__":
    main()
