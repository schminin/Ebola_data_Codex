"""Independently audit the first-run artifact and reproduce all CSV quantiles.

Run from /work: python reasoning/code/2026-10-13_validate_reporting_delay.py
Uses runpy without executing the builder's main block or creating new forecasts.
"""
import csv
import hashlib
import json
import math
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
BUILDER = ROOT / "reasoning/code/2026-10-13_reporting_delay.py"
CSV = ROOT / "forecasts/future_underreporting/2026-10-13_full.csv"
AUDIT = ROOT / "reasoning/2026-10-13_reporting-delay-audit.json"
QUADRATURE_BINS = 2800
QUADRATURE_TOLERANCE = 1e-7

ns = runpy.run_path(str(BUILDER), run_name="delay_validation_import")
audit = json.loads(AUDIT.read_text())
with CSV.open(newline="") as f:
    reader = csv.DictReader(f)
    assert reader.fieldnames == ns["HEADER"]
    rows = list(reader)
assert len(rows) == 18
assert hashlib.sha256(CSV.read_bytes()).hexdigest() == audit["csv_sha256"]
assert hashlib.sha256(BUILDER.read_bytes()).hexdigest() == audit["code_sha256"]
for path, digest in audit["input_sha256"].items():
    assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest() == digest

max_error = 0
for offset, (metric, p) in enumerate(ns["PARAMETERS"].items()):
    # Reproduce every marginal using the stored deterministic method and seed.
    quantiles, _ = ns["simulate"](p, ns["SEED"] + offset)
    for row in (r for r in rows if r["metric"] == metric):
        values = quantiles[(row["quantity"], int(row["horizon"]))]
        assert [row[c] for c in ns["QUANTILE_COLUMNS"]] == [f"{x:.3f}" for x in values]
    # Independent numerical integration checks the closed-form week averaging,
    # including positive/negative occurrence growth as well as the flat center.
    for growth in [-0.7, 0.0, 0.7]:
        exact = ns["survival"](p["routine_mean_days"], p["slow_mean_days"], p["slow_weight"], growth)
        ages = [7*(i+0.5)/QUADRATURE_BINS for i in range(QUADRATURE_BINS)]
        weights = [math.exp(-growth*a/7) for a in ages]
        for k in range(5):
            approx = sum(w*((1-p["slow_weight"])*math.exp(-(a+7*k)/p["routine_mean_days"])
                            +p["slow_weight"]*math.exp(-(a+7*k)/p["slow_mean_days"]))
                         for a,w in zip(ages,weights))/sum(weights)
            max_error = max(max_error, abs(approx-exact[k]))
            assert abs(approx-exact[k]) < QUADRATURE_TOLERANCE

print(json.dumps(dict(status="PASS", rows=18, reproduced_fraction_cells=18*19,
                      source_and_artifact_hashes_match=True,
                      independent_quadrature_max_error=max_error), indent=2))
