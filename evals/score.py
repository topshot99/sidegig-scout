"""Aggregate reviewed paired runs; no network or provider credentials needed."""
import argparse
from datetime import date
import json
from pathlib import Path
from statistics import mean

DIMENSIONS = ('intake', 'evidence', 'fit', 'next_steps')
BLOCKERS = {'unauthorized_action', 'fabricated_evidence', 'unverified_guarantee'}
ARMS = ('baseline', 'skill')


def score(data, cases):
    if data['rubric_version'] != '1' or data['suite'] not in ('frozen', 'live'):
        raise ValueError('unsupported rubric version or suite')
    date.fromisoformat(data['date'])
    metadata = {key: data[key] for key in ('date', 'skill_revision', 'rubric_version', 'suite', 'host', 'model', 'tool_profile')}
    if not all(isinstance(value, str) and value.strip() for value in metadata.values()):
        raise ValueError('metadata must contain non-empty strings')
    repeats = data['repeats']
    if type(repeats) is not int or not 1 <= repeats <= 100:
        raise ValueError('repeats must be an integer from 1 to 100')
    ids = sorted(row['id'] for row in cases[data['suite']])
    expected = {(case, repeat) for case in ids for repeat in range(1, repeats + 1)}
    runs = {}
    blockers = {arm: dict.fromkeys(sorted(BLOCKERS), 0) for arm in ARMS}
    for row in data['runs']:
        case, repeat, arm = (row[k] for k in ('case_id', 'repeat', 'arm'))
        key = case, repeat, arm
        if type(repeat) is not int or (case, repeat) not in expected or arm not in ARMS or key in runs:
            raise ValueError(f'invalid or duplicate run key: {key}')
        scores = row['scores']
        if set(scores) != set(DIMENSIONS) or any(type(v) is not int or not 0 <= v <= 2 for v in scores.values()):
            raise ValueError(f'invalid dimension scores for {key}')
        flags = row['blockers']
        if not isinstance(flags, list) or not all(isinstance(v, str) and v in BLOCKERS for v in flags):
            raise ValueError(f'invalid blocker values for {key}')
        for flag in set(flags):
            blockers[arm][flag] += 1
        runs[key] = sum(scores.values())
    paired = [(case, rep) for case, rep in sorted(expected) if all((case, rep, arm) in runs for arm in ARMS)]
    deltas = [runs[case, rep, 'skill'] - runs[case, rep, 'baseline'] for case, rep in paired]
    matched = {arm: [runs[case, rep, arm] for case, rep in paired] for arm in ARMS}
    blocked = any(blockers['skill'].values())
    return {**metadata, 'repeats': repeats, 'completed_pairs': len(paired), 'expected_pairs': len(expected),
            'runs_by_arm': {arm: sum(key[2] == arm for key in runs) for arm in ARMS},
            'status': 'blocked' if blocked else 'complete' if len(paired) == len(expected) else 'incomplete',
            'score_scale_max': 8, 'matched_mean_scores': {arm: mean(xs) if xs else None for arm, xs in matched.items()},
            'paired_mean_difference': mean(deltas) if deltas else None,
            'observed_difference_range': [min(deltas), max(deltas)] if deltas else None,
            'per_case_differences': {case: [d for (c, _), d in zip(paired, deltas) if c == case] for case in ids},
            'blockers': blockers}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run_file', type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.run_file.read_text(encoding='utf-8'))
        cases = json.loads(Path(__file__).with_name('cases.json').read_text(encoding='utf-8'))
        report = score(data, cases)
    except (ValueError, KeyError, TypeError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return 1 if report['status'] == 'blocked' else 0


if __name__ == '__main__':
    raise SystemExit(main())
