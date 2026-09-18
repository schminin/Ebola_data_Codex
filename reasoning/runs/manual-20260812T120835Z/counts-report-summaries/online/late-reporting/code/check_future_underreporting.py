import csv
import sys
from collections import defaultdict

path = sys.argv[1]
header = ['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90']
with open(path, newline='') as f:
    rows = list(csv.DictReader(f))
assert list(rows[0]) == header
assert len(rows) == 36
groups = defaultdict(list)
for r in rows:
    vals = [float(r[x]) for x in header[-5:]]
    assert 0 < vals[0] < 1 and 0 < vals[3] and vals[4] < 1
    assert vals[3] <= vals[1] <= vals[0] <= vals[2] <= vals[4]
    groups[(r['country'], r['metric'])].append(r)
assert {c for c, m in groups} == {'DRC', 'Uganda'} and all(len(x) == 9 for x in groups.values())
for key, g in groups.items():
    missing = next(float(r['median']) for r in g if r['quantity'] == 'unreported_this_week')
    late = [float(r['median']) for r in g if r['quantity'] == 'late_report_fraction']
    rem = sorted((int(r['horizon']), float(r['median'])) for r in g if r['quantity'] == 'still_unreported_fraction')
    assert abs(missing - sum(late) - rem[-1][1]) <= .001
    running = missing
    for l, (_, left) in zip(late, rem):
        running -= l
        assert abs(running - left) <= .001
    assert all(rem[i][1] >= rem[i+1][1] for i in range(3))
print(f'validated {len(rows)} rows across {len(groups)} country-metric groups')
