"""Independent CSV/schema/rounding and inverse-CDF numerical validation.

Run with the audit JSON path as the sole argument. Integrates the beta density
by composite Simpson quadrature, independently of the generator's CDF routine.
"""
import csv
import json
import math
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
audit_path = Path(sys.argv[1])
audit = json.loads(audit_path.read_text())
path = ROOT / audit['csv']
labels = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
header = ['forecast_date', 'anchor_date', 'country', 'metric', 'quantity'] + labels
with path.open() as f:
    reader = csv.DictReader(f)
    assert reader.fieldnames == header
    rows = list(reader)
assert len(rows) == 6
mapped = {(r['metric'], r['quantity']): r for r in rows}
assert len(mapped) == 6
assert set(mapped) == {(m, q) for m in ['cases', 'deaths'] for q in
                       ['reporting_rate', 'underreporting_rate', 'underreporting_factor']}


def density_integral(x, a, b, n=12000):
    norm = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b))
    step = x / n
    def f(y):
        return norm * y ** (a - 1) * (1 - y) ** (b - 1)
    total = f(x)
    for k in range(1, n):
        total += (4 if k % 2 else 2) * f(k * step)
    return step * total / 3


max_error = 0.0
for m in ['cases', 'deaths']:
    params = audit['parameters'][m]
    a, b = params['alpha'], params['beta']
    assert abs(a / (a + b) - (params['prior_mean'] + params['net_evidence_update'])) < 1e-12
    r_exact = audit['quantiles_unrounded'][m]['reporting_rate']
    for i, x in enumerate(r_exact):
        err = abs(density_integral(x, a, b) - (i + 1) / 20)
        max_error = max(max_error, err)
        assert err < 1e-8
    for quantity in ['reporting_rate', 'underreporting_rate', 'underreporting_factor']:
        row = mapped[m, quantity]
        assert row['forecast_date'] == audit['forecast_date']
        assert row['anchor_date'] == audit['anchor_date'] and row['country'] == 'DRC'
        digits = 2 if quantity == 'underreporting_factor' else 3
        values = [float(row[k]) for k in labels]
        assert values == sorted(values)
        for i, label in enumerate(labels):
            assert re.fullmatch(r'\d+\.\d{' + str(digits) + r'}', row[label])
            v = values[i]
            if quantity == 'reporting_rate':
                assert 0 < v <= 1
                exact = r_exact[i]
            elif quantity == 'underreporting_rate':
                assert 0 <= v < 1
                exact = 1 - r_exact[18 - i]
            else:
                assert v >= 1
                exact = 1 / r_exact[18 - i]
            assert row[label] == f'{exact:.{digits}f}'
    for i, label in enumerate(labels):
        rate = float(mapped[m, 'reporting_rate'][labels[18-i]])
        missing = float(mapped[m, 'underreporting_rate'][label])
        factor = float(mapped[m, 'underreporting_factor'][label])
        assert abs(rate + missing - 1) <= 0.00100001
        assert max(rate - 0.0005, 1/(factor+0.005)) <= min(rate+0.0005, 1/(factor-0.005)) + 1e-12

result = {'status': 'PASS', 'csv': str(path.relative_to(ROOT)), 'rows': len(rows),
          'columns': len(header), 'transformed_values_checked': 114,
          'independent_beta_quadrature_max_absolute_error': max_error,
          'numerical_quadrature_subintervals': 12000}
output = audit_path.with_name(audit_path.name.replace('-audit', '-validation'))
output.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
