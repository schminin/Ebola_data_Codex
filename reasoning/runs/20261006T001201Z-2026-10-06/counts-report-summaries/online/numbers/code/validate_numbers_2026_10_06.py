"""Independent artifact checks plus seeded reconstruction of every forecast quantile."""
import csv
import hashlib
import importlib.util
import json
import sys
from datetime import date, timedelta
from pathlib import Path

import numpy as np

root = Path(__file__).resolve().parents[2]
d = json.loads((root/sys.argv[1]).read_text())
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
for rel, expected in d['input_hashes'].items():
    assert sha(root/rel) == expected, rel
assert sha(root/d['csv']) == d['csv_sha256']
script = root/'reasoning/code/numbers_forecast_2026-10-06.py'
assert sha(script) == d['code_sha256']
cols = 'forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90'.split(',')
with (root/d['csv']).open() as f:
    reader = csv.DictReader(f)
    assert reader.fieldnames == cols
    rows = list(reader)
assert len(rows) == 16
assert len({(r['metric'], r['type'], r['horizon']) for r in rows}) == 16
lookup = {(r['metric'], r['type'], r['horizon']): r for r in rows}
issued = date.fromisoformat(d['runtime']['forecast_date'])
anchor_date = date.fromisoformat(d['anchor_date'])
first = issued+timedelta(days=1)
while first.weekday() != 6: first += timedelta(days=1)
assert d['targets'] == [(first+timedelta(days=7*h)).isoformat() for h in range(4)]
assert d['ends'] == [(date.fromisoformat(v)-anchor_date).days for v in d['targets']]
assert np.diff([0]+d['ends']).tolist() == [9, 7, 7, 7]
for r in rows:
    assert r['country'] == 'DRC'
    assert r['forecast_date'] == issued.isoformat()
    assert r['anchor_date'] == anchor_date.isoformat()
    assert r['metric'] in ['cases', 'deaths'] and r['type'] in ['new', 'cumulative']
    assert r['horizon'] in ['+1', '+2', '+3', '+4']
    h = int(r['horizon'])-1
    assert r['horizon_date'] == d['targets'][h]
    assert int(r['days_from_anchor']) == d['ends'][h]
    assert all(r[c].isdigit() for c in cols[8:])
    qq = [int(r[c]) for c in cols[8:]]
    assert all(a <= b for a, b in zip(qq, qq[1:]))
for mi, m in enumerate(['cases', 'deaths']):
    for c in cols[8:]:
        cumulative = [int(lookup[m, 'cumulative', f'+{h}'][c]) for h in range(1, 5)]
        assert cumulative[0] >= d['anchor'][mi]
        assert all(a <= b for a, b in zip(cumulative, cumulative[1:]))
        assert cumulative[0] == d['anchor'][mi]+int(lookup[m, 'new', '+1'][c])
spec = importlib.util.spec_from_file_location('forecast', script)
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)
assert model.P == d['parameters']
data = model.read_data(date.fromisoformat(d['runtime']['issue_time_utc'][:10]))
assert max(data).isoformat() == d['anchor_date']
assert data[anchor_date].astype(int).tolist() == d['anchor']
f = model.fit(data, anchor_date)
new, cumulative, _, caps = model.simulate(f, np.array(d['anchor']), d['ends'], d['calibration']['selected']['scale'],
                                        d['parameters']['final_paths'], d['parameters']['final_seed'])
assert np.array_equal(cumulative, np.array(d['anchor'])[None, :, None]+np.cumsum(new, axis=2))
assert np.all(cumulative[:, 1, :] <= cumulative[:, 0, :])
assert caps == d['caps']
for kind, paths in [('new', new), ('cumulative', cumulative)]:
    # Independently index sorted paths using the specified inverse-CDF definition.
    sorted_paths = np.sort(paths, axis=0)
    indices = [(d['parameters']['final_paths']*i+19)//20-1 for i in range(1, 20)]
    q = sorted_paths[indices]
    for mi, m in enumerate(['cases', 'deaths']):
        for h in range(4):
            r = lookup[m, kind, f'+{h+1}']
            assert [int(r[c]) for c in cols[8:]] == q[:, mi, h].tolist()
assert (root/d['report']).is_file()
assert d['path_checks'] == 'passed'
print(json.dumps({'status': 'passed', 'rows': len(rows), 'quantile_cells_reproduced': len(rows)*19,
                  'csv': d['csv'], 'interval_lengths': [9, 7, 7, 7], 'sample_paths': len(new)}))
