"""Read-only reconstruction of an output CSV; default is the initial run.
Run: python -B reasoning/code/validate_underreporting_2026-10-13.py [CSV]
"""
import csv
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
script = Path(__file__).with_name('underreporting_nowcast_2026-10-13.py')
spec = importlib.util.spec_from_file_location('nowcast', script)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
runtime, source_rows, anchor_date = module.read_inputs()
ev = module.evidence(source_rows, anchor_date)
model = module.distribution(ev, module.PARAMETERS)
path = Path(sys.argv[1]) if len(sys.argv) > 1 else module.ROOT / 'forecasts/underreporting/2026-10-13_full.csv'
suffix = path.stem.removeprefix('2026-10-13_full')
audit_path = module.ROOT / f'reasoning/code/2026-10-13_underreporting-audit{suffix}.json'
audit = json.loads(audit_path.read_text())
assert hashlib.sha256(module.SOURCE.read_bytes()).hexdigest() == audit['source_sha256']
assert hashlib.sha256(script.read_bytes()).hexdigest() == audit['script_sha256']
assert model['quantiles'] == audit['model']['quantiles']
assert (module.ROOT / audit['reasoning_path']).is_file()
check = module.validate(path, model, runtime['forecast_date'], anchor_date)
with (module.ROOT / audit['prior']['path']).open(newline='') as f:
    prior = list(csv.DictReader(f))
old_ev = module.evidence(source_rows, prior[0]['anchor_date'])
old_model = module.distribution(old_ev, module.PARAMETERS)
assert module.csv_rows(old_model, prior[0]['forecast_date'], prior[0]['anchor_date']) == prior
print(json.dumps({'csv': str(path), **check, 'prior_all_cells_reconstructed': True, 'source_and_script_hashes_match': True}))
