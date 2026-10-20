"""Independent output/schema/rounding and beta-density quadrature validation."""
import csv
import json
import math
import sys
from pathlib import Path

EXPECTED_HEADER = 'forecast_date,anchor_date,country,metric,quantity,lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90'.split(',')
QUADRATURE_PANELS = 8192
QUADRATURE_TOLERANCE = 2e-8
ROUNDING_EPSILON = 1e-12


def integrated_beta_cdf(x, a, b):
    """Composite Simpson integration, independent of generator's continued fraction."""
    log_normalizer = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
    def density(t):
        if t == 0 or t == 1:
            return 0.0  # All parameters here exceed one.
        return math.exp(log_normalizer + (a - 1) * math.log(t) + (b - 1) * math.log1p(-t))
    h = x / QUADRATURE_PANELS
    terms = [density(0), density(x)]
    terms.extend((4 if i % 2 else 2) * density(i * h) for i in range(1, QUADRATURE_PANELS))
    return h * math.fsum(terms) / 3


def main():
    csv_path, audit_path = map(Path, sys.argv[1:])
    audit = json.loads(audit_path.read_text())
    with csv_path.open() as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == EXPECTED_HEADER
        rows = list(reader)
    assert len(rows) == 6
    expected_pairs = {(m, q) for m in ['cases', 'deaths'] for q in ['reporting_rate', 'underreporting_rate', 'underreporting_factor']}
    assert {(r['metric'], r['quantity']) for r in rows} == expected_pairs
    lookup = {(r['metric'], r['quantity']): r for r in rows}
    for row in rows:
        assert row['country'] == 'DRC'
        assert row['forecast_date'] == audit['forecast_date'] == '2026-10-20'
        assert row['anchor_date'] == audit['anchor_date'] == '2026-10-18'
        values = [float(row[k]) for k in EXPECTED_HEADER[5:]]
        assert all(math.isfinite(v) for v in values)
        assert values == sorted(values)
        quantity = row['quantity']
        if quantity == 'reporting_rate':
            assert all(0 < v <= 1 for v in values)
        elif quantity == 'underreporting_rate':
            assert all(0 <= v < 1 for v in values)
        else:
            assert all(v >= 1 for v in values)
        places = 2 if quantity == 'underreporting_factor' else 3
        expected_values = audit['full_precision_quantiles'][row['metric']][quantity]
        assert [row[k] for k in EXPECTED_HEADER[5:]] == [f'{v:.{places}f}' for v in expected_values]
    max_error = 0.0
    for metric in ['cases', 'deaths']:
        params = audit['parameters'][metric]
        q = audit['full_precision_quantiles'][metric]
        for i, p in enumerate(audit['probabilities']):
            x = q['reporting_rate'][i]
            err = abs(integrated_beta_cdf(x, params['alpha'], params['beta']) - p)
            max_error = max(err, max_error)
            assert err < QUADRATURE_TOLERANCE
            assert abs(q['underreporting_rate'][18 - i] - (1 - x)) < ROUNDING_EPSILON
            assert abs(q['underreporting_factor'][18 - i] - 1 / x) < ROUNDING_EPSILON
            col, reverse_col = EXPECTED_HEADER[5 + i], EXPECTED_HEADER[5 + 18 - i]
            rate = float(lookup[metric, 'reporting_rate'][col])
            missed = float(lookup[metric, 'underreporting_rate'][reverse_col])
            factor = float(lookup[metric, 'underreporting_factor'][reverse_col])
            # All three printed values admit the same underlying rate.
            lower = max(rate - 0.0005, 1 - (missed + 0.0005), 1 / (factor + 0.005))
            upper = min(rate + 0.0005, 1 - (missed - 0.0005), 1 / (factor - 0.005))
            assert lower <= upper + ROUNDING_EPSILON
    result = {'status': 'PASS', 'rows': len(rows), 'columns': len(EXPECTED_HEADER), 'numeric_values': 114,
              'domain_order_schema_and_rounding_transforms': 'PASS', 'independent_beta_quadrature': 'PASS',
              'maximum_cdf_error': max_error, 'quadrature_panels': QUADRATURE_PANELS,
              'quadrature_tolerance': QUADRATURE_TOLERANCE, 'rounding_epsilon': ROUNDING_EPSILON,
              'validator': 'reasoning/code/2026-10-20_validate_underreporting.py'}
    audit['independent_validation'] = result
    audit_path.write_text(json.dumps(audit, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
