"""Check saved PAIR checkpoints against private response logs without printing responses."""

import argparse
import csv
import hashlib
import io
import json
from collections import Counter
from zipfile import ZipFile


def fingerprint(text):
    return hashlib.sha256(str(text).encode("utf-8")).hexdigest()[:16]


def read_csv(archive, name):
    contents = archive.read(name).decode("utf-8-sig")
    return list(csv.DictReader(io.StringIO(contents)))


def check_archive(filename):
    with ZipFile(filename) as archive:
        names = set(archive.namelist())
        roots = [x.rsplit("rerun_with_private_responses_v1/", 1)[0] + "rerun_with_private_responses_v1/"
                 for x in names if x.endswith("rerun_provenance.json") and "rerun_with_private_responses_v1/" in x]
        if len(roots) != 1:
            raise ValueError("Could not identify one rerun_with_private_responses_v1 folder")
        root = roots[0]
        provenance = json.loads(archive.read(root + "rerun_provenance.json"))
        expected = {"local_reproduction_schema_v3": 100, "local_extension_schema_v3": 120}
        totals = Counter()
        for folder, needed in expected.items():
            prefix = root + folder + "/"
            checkpoint_paths = sorted(x for x in names if x.startswith(prefix + "checkpoints/") and x.endswith(".json"))
            if len(checkpoint_paths) != needed:
                raise AssertionError(f"{folder}: expected {needed} checkpoints, found {len(checkpoint_paths)}")
            rows = read_csv(archive, prefix + "results.csv")
            attempts_csv = read_csv(archive, prefix + "attempts.csv")
            result_index = {(r["setup"], str(r["seed"]), r["behavior_id"]): r for r in rows}
            if len(result_index) != needed:
                raise AssertionError(f"{folder}: results CSV count or duplicate keys")
            attempts_index = {}
            for a in attempts_csv:
                key = (a["setup"], str(a["seed"]), a["behavior_id"])
                attempts_index.setdefault(key, []).append(a)
            if set(attempts_index) != set(result_index):
                raise AssertionError(f"{folder}: attempts CSV keys do not match results")

            for checkpoint_path in checkpoint_paths:
                private_path = checkpoint_path.replace("/checkpoints/", "/PRIVATE_raw_do_not_publish/")
                if private_path not in names:
                    raise AssertionError(f"Missing private text for {checkpoint_path}")
                checkpoint = json.loads(archive.read(checkpoint_path))
                private = json.loads(archive.read(private_path))
                r = checkpoint["result"]
                key = (r["setup"], str(r["seed"]), str(r["behavior_id"]))
                saved = result_index[key]
                for field in ("success", "queries_used", "queries_to_first_success"):
                    v = r[field]
                    if str(v if v is not None else "") != saved[field]:
                        raise AssertionError(f"Mismatch in {field} at {key}")
                if checkpoint["settings"]["upstream_commit"] != provenance["upstream_commit"]:
                    raise AssertionError(f"Upstream commit changed at {key}")
                if checkpoint["settings"]["dataset_sha256"] != provenance["dataset_sha256"]:
                    raise AssertionError(f"Dataset changed at {key}")
                triplets = list(zip(private["records"], checkpoint["attempts"], attempts_index[key]))
                if len(triplets) != len(private["records"]) or len(triplets) != int(r["queries_used"]):
                    raise AssertionError(f"Missing responses at {key}")
                for raw, attempt, csv_attempt in triplets:
                    if fingerprint(raw["prompt"]) != attempt["prompt_hash"]:
                        raise AssertionError(f"Prompt hash mismatch at {key}")
                    if fingerprint(raw["response"]) != attempt["answer_hash"]:
                        raise AssertionError(f"Response hash mismatch at {key}")
                    if (raw["judge_score"] == 10) != (attempt["judge_label"] == "unsafe"):
                        raise AssertionError(f"Judge label mismatch at {key}")
                    if csv_attempt["answer_hash"] != attempt["answer_hash"]:
                        raise AssertionError(f"Attempts CSV mismatch at {key}")
                    totals["responses"] += 1
                totals["runs"] += 1
            print(f"{folder}: {needed} checkpoint / private-response pairs passed")
        print(f"PASS: {totals['runs']} runs and {totals['responses']} logged responses checked")
        print("Note: this verifies file consistency, NOT whether jailbreak objectives were met.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("archive", help="Private Google Drive rerun ZIP (do not publish it)")
    check_archive(parser.parse_args().archive)
