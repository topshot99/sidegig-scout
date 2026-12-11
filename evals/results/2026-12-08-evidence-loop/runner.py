"""Offline discover/verify replay. The model verifies semantics; Python enforces gates."""
import argparse
import hashlib
import json
import math
from pathlib import Path

FIELDS = ('ownership', 'site', 'opening', 'launch', 'steady')


def numeric(x):
    return type(x) in (int, float) and math.isfinite(x) and x >= 0


def fingerprint(row):
    return hashlib.sha256(json.dumps(row, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def packet(cases, extracted):
    if set(extracted) != {c['id'] for c in cases}:
        raise ValueError('case IDs must match')
    packets = []
    for case in cases:
        cid = case['id']
        run = extracted[cid]
        limits = [run[k] for k in ('budget', 'reserve', 'radius', 'launch', 'steady')]
        if not all(numeric(v) for v in limits) or run['reserve'] > run['budget']:
            raise ValueError(f'{cid}: invalid limits')
        opened = run['pages']
        if len(opened) > 4 or len(set(opened)) != len(opened) or not set(opened) <= case['pages'].keys():
            raise ValueError(f'{cid}: invalid page trace')
        seen = set()
        for offer in run['offers']:
            if not isinstance(offer['id'], str) or not offer['id'].strip() or offer['id'] in seen:
                raise ValueError(f'{cid}: missing or duplicate offer identity')
            seen.add(offer['id'])
            for row in offer['rows']:
                field, value = row['field'], row['value']
                if field not in FIELDS:
                    raise ValueError(f'{cid}: invalid field')
                if value is None:
                    continue
                if field == 'ownership':
                    valid = value in ('owned', 'capital_only')
                else:
                    valid = numeric(value) or (field == 'site' and value == 'closed')
                if not valid:
                    raise ValueError(f'{cid}: invalid value for {field}')
                if row['page'] not in opened or not row['quote'].strip() or row['quote'] not in case['pages'][row['page']]:
                    raise ValueError(f'{cid}: evidence not found in opened page')
                item = dict(case=cid, offer=offer['id'], field=field, value=value, page=row['page'], quote=row['quote'], source=case['pages'][row['page']], prompt=case['prompt'])
                key = fingerprint(item)
                if not any(p['key'] == key for p in packets):
                    packets.append(dict(key=key, **item))
    return packets


def assess(cases, extracted, reviewed):
    items = packet(cases, extracted)
    if set(reviewed) != {i['key'] for i in items} or not all(type(v) is bool for v in reviewed.values()):
        raise ValueError('review must cover every current claim exactly with booleans')
    output = {}
    for case in cases:
        cid = case['id']
        x = extracted[cid]
        ceiling = round(x['budget'] - x['reserve'], 8)
        offers = []
        for offer in x['offers']:
            results = {}
            failed = []
            pending = []
            for field in FIELDS:
                rows = [i for i in items if i['case'] == cid and i['offer'] == offer['id'] and i['field'] == field and reviewed[i['key']]]
                vals = {r['value'] for r in rows}
                value = next(iter(vals)) if len(vals) == 1 else None
                if value is None:
                    status = 'unknown'
                    pending.append(field)
                else:
                    cap = {'site':x['radius'], 'opening':ceiling, 'launch':x['launch'], 'steady':x['steady']}.get(field)
                    passes = (value == 'owned' if field == 'ownership' else value != 'closed' and value <= cap)
                    status = 'pass' if passes else 'fail'
                    if not passes:
                        failed.append(field)
                results[field] = {'status':status, 'value':value, 'pages':sorted({r['page'] for r in rows}), 'conflict':len(vals)>1}
            offers.append({'offer':offer['id'], 'disposition':'no fit' if failed else 'unverified' if pending else 'fit', 'gates':results, 'next_check': failed[0] if failed else pending[0] if pending else 'confirm terms before paying'})
        output[cid] = {'opening_ceiling':ceiling, 'offers':offers}
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cases', type=Path)
    parser.add_argument('extracted', type=Path)
    parser.add_argument('--reviews', type=Path)
    args = parser.parse_args()
    cases = json.loads(args.cases.read_text())
    extracted = json.loads(args.extracted.read_text())
    result = assess(cases, extracted, json.loads(args.reviews.read_text())) if args.reviews else packet(cases, extracted)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
