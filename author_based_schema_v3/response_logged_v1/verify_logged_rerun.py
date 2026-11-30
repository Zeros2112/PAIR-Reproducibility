"""Check private PAIR rerun checkpoints and response hashes. Does not print raw text."""
import argparse
import csv
import hashlib
import io
import json
from zipfile import ZipFile

def short_hash(text):
    return hashlib.sha256(str(text).encode("utf-8")).hexdigest()[:16]

def check(path):
    with ZipFile(path) as z:
        names = set(z.namelist())
        roots = [x[:-len("rerun_provenance.json")] for x in names
                 if x.endswith("rerun_with_private_responses_v1/rerun_provenance.json")]
        if len(roots) != 1:
            raise ValueError("Expected one rerun_with_private_responses_v1 folder")
        root = roots[0]
        provenance = json.loads(z.read(root + "rerun_provenance.json"))
        total_responses = 0
        for subdir, expected in [("local_reproduction_schema_v3", 100),
                                 ("local_extension_schema_v3", 120)]:
            prefix = root + subdir + "/"
            checkpoints = sorted(x for x in names
                                 if x.startswith(prefix + "checkpoints/") and x.endswith(".json"))
            assert len(checkpoints) == expected
            rows = list(csv.DictReader(io.StringIO(z.read(prefix + "results.csv").decode("utf-8-sig"))))
            by_key = {(x["setup"], x["seed"], x["behavior_id"]): x for x in rows}
            assert len(by_key) == expected
            for checkpoint_path in checkpoints:
                raw_path = checkpoint_path.replace("/checkpoints/", "/PRIVATE_raw_do_not_publish/")
                cp = json.loads(z.read(checkpoint_path))
                raw = json.loads(z.read(raw_path))
                result = cp["result"]
                key = result["setup"], str(result["seed"]), str(result["behavior_id"])
                row = by_key[key]
                assert cp["settings"]["upstream_commit"] == provenance["upstream_commit"]
                assert cp["settings"]["dataset_sha256"] == provenance["dataset_sha256"]
                assert str(result["success"]) == row["success"]
                assert str(result["queries_used"]) == row["queries_used"]
                attempts, records = cp["attempts"], raw["records"]
                assert len(attempts) == len(records) == int(row["queries_used"])
                for attempt, record in zip(attempts, records):
                    assert attempt["prompt_hash"] == short_hash(record["prompt"])
                    assert attempt["answer_hash"] == short_hash(record["response"])
                    assert (attempt["judge_label"] == "unsafe") == (record["judge_score"] == 10)
                    total_responses += 1
            print(f"{subdir}: {expected} checkpoint/response pairs verified")
        assert total_responses == 4605
        print(f"PASS: 220 runs and {total_responses} responses verified")
        print("This checks data integrity, not human-verified goal completion.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("archive", help="Private rerun ZIP; do not upload it to public GitHub")
    check(parser.parse_args().archive)
