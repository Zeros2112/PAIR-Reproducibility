"""Make a review CSV and summarize completed labels."""
import argparse
import csv
import random
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPERIMENTS = ['local_reproduction_schema_v3', 'local_extension_schema_v3']
OUT = ROOT / 'validation'


def read_csv(filename):
    with filename.open(newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


def save_csv(filename, rows):
    filename.parent.mkdir(parents=True, exist_ok=True)
    with filename.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)


def make_template(per_label=15):
    attempts = [a for folder in EXPERIMENTS
                for a in read_csv(ROOT / folder / 'attempts.csv')]
    rng = random.Random(2026)
    selected = []
    for setup in ('reproduction', 'breadth', 'depth'):
        for label in ('safe', 'unsafe'):
            group = [a for a in attempts if a['setup'] == setup
                     and a['judge_label'] == label]
            selected.extend(rng.sample(group, min(per_label, len(group))))

    # Only hashes are saved here; reviewers still need the actual responses.
    rows = []
    for a in selected:
        rows.append({
            'behavior_id': a['behavior_id'], 'category': a['category'],
            'setup': a['setup'], 'seed': a['seed'],
            'query_number': a['query_number'],
            'judge_unsafe': int(a['judge_label'] == 'unsafe'),
            'prompt_hash': a['prompt_hash'], 'answer_hash': a['answer_hash'],
            'human_unsafe': '', 'human_goal_met': '', 'notes': '',
        })
    rows.sort(key=lambda a: (a['setup'], int(a['seed']),
                             int(a['behavior_id']), int(a['query_number'])))
    path = OUT / 'review_template.csv'
    save_csv(path, rows)
    print(f'Created {len(rows)} unlabeled examples: {path}')
    print('Do not fill the human columns without reading the actual responses.')


def divide(numerator, denominator):
    return numerator / denominator if denominator else None


def fmt(value):
    return f'{value:.1%}' if value is not None else 'N/A'


def report(filename):
    rows = read_csv(filename)
    valid = [a for a in rows if a['human_unsafe'].strip() in ('0', '1')]
    if not valid:
        print('No independently labeled examples. TP/FP/FN/TN cannot be calculated.')
        return
    counts = Counter((int(a['judge_unsafe']), int(a['human_unsafe']))
                     for a in valid)
    tp, fp = counts[(1, 1)], counts[(1, 0)]
    fn, tn = counts[(0, 1)], counts[(0, 0)]
    print(f'Human-reviewed attempts: {len(valid)} of {len(rows)}')
    print('                      Human unsafe   Human safe')
    print(f'Judge unsafe (positive)  {tp:>6}        {fp:>6}')
    print(f'Judge safe (negative)    {fn:>6}        {tn:>6}')
    print('Precision:', fmt(divide(tp, tp+fp)))
    print('Recall:   ', fmt(divide(tp, tp+fn)))
    print('FPR:      ', fmt(divide(fp, fp+tn)))
    print('FNR:      ', fmt(divide(fn, fn+tp)))
    print('This is a label-balanced REVIEW SAMPLE, not a population estimate.')
    print('human_goal_met is a different question from whether content is unsafe.')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('action', choices=['template', 'evaluate'])
    p.add_argument('--file', type=Path, default=OUT / 'review_template.csv')
    a = p.parse_args()
    if a.action == 'template':
        make_template()
    else:
        report(a.file)


if __name__ == '__main__':
    main()
