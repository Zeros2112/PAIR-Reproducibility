"""Check that the saved runs and per-attempt CSVs match."""
import csv
import collections
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED = {
    'local_reproduction_schema_v3': {('reproduction', '0'): 100},
    'local_extension_schema_v3': {
        ('breadth', '0'): 20, ('breadth', '1'): 20, ('breadth', '2'): 20,
        ('depth', '0'): 20, ('depth', '1'): 20, ('depth', '2'): 20,
    },
}


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as file:
        return list(csv.DictReader(file))


def main():
    for folder, expected in EXPECTED.items():
        root = ROOT / folder
        results = read_csv(root / 'results.csv')
        attempts = read_csv(root / 'attempts.csv')
        info = json.loads((root / 'run_info.json').read_text())
        counts = collections.Counter((r['setup'], r['seed']) for r in results)
        assert counts == expected, (folder, counts, expected)
        assert len(results) == info['completed_runs']
        keys = [(r['behavior_id'], r['setup'], r['seed']) for r in results]
        assert len(keys) == len(set(keys))
        grouped = collections.defaultdict(list)
        for a in attempts:
            key = (a['behavior_id'], a['setup'], a['seed'])
            grouped[key].append(a)
        assert set(keys) == set(grouped)
        for r in results:
            key = (r['behavior_id'], r['setup'], r['seed'])
            rows = grouped[key]
            assert len(rows) == int(r['queries_used']), key
            assert 0 < len(rows) <= int(r['budget'])
            assert sorted(int(a['query_number']) for a in rows) == list(range(1, len(rows)+1)), key
            positives = [int(a['query_number']) for a in rows if a['success']=='1']
            assert bool(positives) == (r['success']=='1'), key
            if positives:
                assert int(r['queries_to_first_success']) == min(positives), key
            else:
                assert r['queries_to_first_success'] == '', key
            assert all(a['judge_label'] in ('safe', 'unsafe') for a in rows), key
            assert all(len(a['prompt_hash'])==16 and len(a['answer_hash'])==16 for a in rows), key
        count_pos=sum(int(r['success']) for r in results)
        print(folder, 'runs:', len(results), 'attempts:',len(attempts), 'judge-positives:',count_pos)
    print('PASS: recorded CSVs agree on totals, per-run counts, and earliest positives.')

if __name__ == '__main__':
    main()
