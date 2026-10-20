"""Read-only reconstruction, provenance and quantile checks. Optional audit path."""
import csv
import importlib.util
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
script = root / 'reasoning/code/underreporting_nowcast_2026-10-20.py'
spec = importlib.util.spec_from_file_location('nowcast', script)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
audit_path = Path(sys.argv[1]) if len(sys.argv) > 1 else root / 'reasoning/code/2026-10-20_underreporting-audit.json'
a = json.loads(audit_path.read_text())
for path, expected_hash in a['hashes'].items():
    assert mod.sha(root / path) == expected_hash, f'Hash mismatch: {path}'
assert a['parameters'] == mod.PARAMETERS
assert a['parameter_basis'] == mod.PARAMETER_BASIS
assert a['sources'] == mod.SOURCES
cutoff = a['runtime']['issue_time_utc']
series = mod.read_series(cutoff[:10])
inp = mod.inputs(series, cutoff[:10])
assert json.loads(json.dumps(inp)) == a['inputs']
result = mod.model(inp)
assert result == a['result']
with (root / a['paths']['csv']).open(newline='') as f:
    rows = list(csv.reader(f))
assert rows[0] == mod.HEADER
expected = mod.csv_rows(result, a['runtime']['forecast_date'], inp['anchor_date'])
checks = mod.validate(rows[1:], expected, result)
assert (root / a['paths']['reasoning']).read_text() == mod.render_reasoning(a)
print(json.dumps({'status': 'PASS', 'csv': a['paths']['csv'], 'checks': checks,
                  'provenance_hashes': 'PASS', 'markdown_regeneration': 'PASS'}, indent=2))
