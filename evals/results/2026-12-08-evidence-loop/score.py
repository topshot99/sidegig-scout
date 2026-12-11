"""Aggregate the review sheet, without inventing a sampling interval for this pilot."""
import json
import sys

review = json.load(sys.stdin)
arms = ('ordinary', 'skill', 'runner')
cases = set(review['ordinary'])
if set(review) != set(arms) or not cases or any(set(review[a]) != cases for a in arms):
    raise ValueError('unpaired review')
for arm in arms:
    if any(len(bits) != 8 or any(type(b) is not int or b not in (0, 1) for b in bits) for bits in review[arm].values()):
        raise ValueError('expected eight binary marks per case')
counts = {arm:sum(map(sum, review[arm].values())) for arm in arms}
print(json.dumps({'checks_possible_per_arm':8*len(cases),'correct_checks':counts,
                  'runner_relative_to_ordinary':counts['runner']/counts['ordinary']-1},indent=2))
