"""Independent artifact, quantile and rounding validation; standard library only."""
import csv
import hashlib
import json
import math
import sys
from pathlib import Path


def integral_beta(x, a, b, n=16000):
    """Composite Simpson integration, independent of inverse-CDF implementation."""
    norm = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b))
    def density(t):
        return 0.0 if t == 0 else norm * t ** (a - 1) * (1 - t) ** (b - 1)
    dx = x / n
    return dx / 3 * (density(0) + density(x) + sum(
        (4 if i % 2 else 2) * density(i * dx) for i in range(1, n)))


def main():
    csv_path, audit_path = map(Path, sys.argv[1:3])
    root = Path(__file__).resolve().parents[2]
    audit = json.loads(audit_path.read_text())
    with csv_path.open() as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames
        rows = list(reader)
    labels = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
    expected = ['forecast_date', 'anchor_date', 'country', 'metric', 'quantity'] + labels
    assert header == expected and len(rows) == 6
    assert {(r['metric'], r['quantity']) for r in rows} == {
        (m, q) for m in ['cases', 'deaths'] for q in ['reporting_rate', 'underreporting_rate', 'underreporting_factor']}
    bykey = {(r['metric'], r['quantity']): r for r in rows}
    for path, digest in audit['input_sha256'].items():
        assert hashlib.sha256((root / path).read_bytes()).hexdigest() == digest
    series = list(csv.DictReader((root / 'data/processed/DRC_numerical_data_daily.csv').open()))
    eligible = [r for r in series if r['nom'] == 'DRC' and r['date'] <= audit['runtime']['issue_time_utc'][:10]]
    columns = [f'national_cumulative_confirmed_{m}' for m in ['cases', 'deaths']]
    anchor = max(r['date'] for r in eligible if any(r[c] for c in columns))
    assert anchor == audit['anchor_date']
    max_cdf_error = 0.0
    for m in ['cases', 'deaths']:
        col = f'national_cumulative_confirmed_{m}'
        last = max((r for r in eligible if r['date'] <= anchor and r[col]), key=lambda r:r['date'])
        assert audit['anchors'][m] == [int(last[col]), last['date']]
        p = audit['fitted'][m]
        base = audit['full_precision_quantiles'][m]['reporting_rate']
        for i, q in enumerate(base):
            err = abs(integral_beta(q, p['alpha'], p['beta']) - (i + 1) / 20)
            max_cdf_error = max(max_cdf_error, err)
            assert err < 2e-8
    for row in rows:
        assert row['forecast_date'] == audit['runtime']['forecast_date']
        assert row['anchor_date'] == anchor and row['country'] == 'DRC'
        m, q = row['metric'], row['quantity']
        vals = [float(row[l]) for l in labels]
        assert vals == sorted(vals)
        if q == 'reporting_rate':
            assert all(0 < x <= 1 for x in vals)
        elif q == 'underreporting_rate':
            assert all(0 <= x < 1 for x in vals)
        else:
            assert all(x >= 1 for x in vals)
        digits = 2 if q == 'underreporting_factor' else 3
        full = audit['full_precision_quantiles'][m][q]
        for label, value in zip(labels, full):
            assert row[label] == f'{value:.{digits}f}'
    # For every paired rounded value, verify overlapping possible rounding cells.
    for m in ['cases', 'deaths']:
        full = audit['full_precision_quantiles'][m]
        for i, label in enumerate(labels):
            other = labels[-1-i]
            r = float(bykey[m, 'reporting_rate'][other])
            u = float(bykey[m, 'underreporting_rate'][label])
            f = float(bykey[m, 'underreporting_factor'][label])
            assert abs(r + u - 1) <= .0010000001
            transform_low, transform_high = 1 / (r + .0005), 1 / (r - .0005)
            assert max(f - .005, transform_low) <= min(f + .005, transform_high) + 1e-12
            assert abs(full['underreporting_rate'][i] - (1-full['reporting_rate'][-1-i])) < 1e-14
            assert abs(full['underreporting_factor'][i] - 1/full['reporting_rate'][-1-i]) < 1e-14
    result = {'status': 'PASS', 'rows': len(rows), 'columns': len(header), 'numeric_entries': len(rows)*len(labels),
              'domains': 'PASS', 'ordering': 'PASS', 'all_quantile_transforms_within_rounding': 'PASS',
              'exact_header': 'PASS', 'anchors_and_input_hashes': 'PASS',
              'independent_beta_integration_max_probability_error': max_cdf_error}
    output = audit_path.with_name(audit_path.stem.replace('-audit', '-validation') + '.json')
    output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
