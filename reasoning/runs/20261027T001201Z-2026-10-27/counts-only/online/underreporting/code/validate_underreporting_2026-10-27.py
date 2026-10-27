"""Read-only reconstruction and artifact validation. Run from repository root."""
import csv
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('nowcast', ROOT / 'reasoning/code/underreporting_nowcast_2026-10-27.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
audit_path = Path(sys.argv[1]) if len(sys.argv) > 1 else max((ROOT / 'reasoning/code').glob('2026-10-27_underreporting-audit*.json'), key=lambda p: p.stat().st_mtime_ns)
a = json.loads(audit_path.read_text())
for path, expected in a['input_sha256'].items():
    assert m.digest(ROOT / path) == expected, path
for kind, expected in a['output_sha256'].items():
    assert m.digest(ROOT / a['paths'][kind]) == expected, kind
series = m.read_series()
e = m.evidence(series, a['runtime']['issue_time_utc'][:10])
assert e == a['evidence']
assert a['parameters'] == m.PARAMETERS
result = m.model(e)
assert result == a['result']
with (ROOT / a['paths']['csv']).open() as f:
    reader = csv.DictReader(f)
    assert reader.fieldnames == m.HEADER
    rows = list(reader)
assert len({(r['metric'], r['quantity']) for r in rows}) == 6
validation = m.validate(rows, e, result, a['runtime']['forecast_date'])
assert validation == a['validation']
with (ROOT / a['prior']['csv_path']).open() as f:
    prior = list(csv.DictReader(f))
pe = m.evidence(series, prior[0]['anchor_date'])
assert m.formatted_rows(prior[0]['forecast_date'], pe, m.model(pe)) == prior
assert a['sensitivity'] == m.sensitivities(e)
print(json.dumps({'audit': str(audit_path), **validation, 'input_and_output_hashes_valid': True, 'prior_reconstruction_exact': True}, indent=2))
