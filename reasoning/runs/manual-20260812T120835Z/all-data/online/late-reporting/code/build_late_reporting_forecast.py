from datetime import date, timedelta
import csv
from pathlib import Path

FORECAST_DATE = date(2026, 8, 12)
CURRENT_WEEK_ENDING = date(2026, 8, 9)
HORIZON_ENDS = {k: CURRENT_WEEK_ENDING + timedelta(days=7 * k) for k in range(5)}

# Central PMFs are [on-time, +1, +2, +3, +4, residual after +4].
# They are elicited from the frozen surveillance/revision evidence described in
# reasoning/2026-08-12_future-underreporting-full.md.
PMFS = {
    ("DRC", "cases"):  [0.360, 0.300, 0.170, 0.090, 0.045, 0.035],
    ("DRC", "deaths"): [0.260, 0.265, 0.215, 0.135, 0.075, 0.050],
    ("Uganda", "cases"):  [0.670, 0.190, 0.075, 0.035, 0.015, 0.015],
    ("Uganda", "deaths"): [0.600, 0.180, 0.100, 0.055, 0.030, 0.035],
}

# Marginal intervals: [lo50, hi50, lo90, hi90] for each PMF component.
INTERVALS = {
    ("DRC", "cases"): {
        0: (0.510, 0.755, 0.355, 0.875), 1: (0.235, 0.365, 0.150, 0.440),
        2: (0.115, 0.215, 0.065, 0.270), 3: (0.055, 0.125, 0.028, 0.165),
        4: (0.022, 0.068, 0.010, 0.095), 5: (0.015, 0.095, 0.004, 0.180),
    },
    ("DRC", "deaths"): {
        0: (0.605, 0.845, 0.450, 0.935), 1: (0.205, 0.315, 0.140, 0.375),
        2: (0.160, 0.265, 0.095, 0.325), 3: (0.090, 0.175, 0.045, 0.225),
        4: (0.045, 0.110, 0.020, 0.155), 5: (0.022, 0.120, 0.007, 0.230),
    },
    ("Uganda", "cases"): {
        0: (0.195, 0.500, 0.080, 0.715), 1: (0.105, 0.285, 0.045, 0.415),
        2: (0.038, 0.115, 0.014, 0.185), 3: (0.015, 0.060, 0.004, 0.100),
        4: (0.005, 0.028, 0.001, 0.055), 5: (0.003, 0.065, 0.001, 0.190),
    },
    ("Uganda", "deaths"): {
        0: (0.245, 0.570, 0.110, 0.770), 1: (0.100, 0.265, 0.040, 0.395),
        2: (0.050, 0.155, 0.018, 0.250), 3: (0.020, 0.100, 0.006, 0.165),
        4: (0.008, 0.055, 0.002, 0.100), 5: (0.007, 0.140, 0.002, 0.300),
    },
}

STILL_INTERVALS = {
    ("DRC", "cases"): {
        1: (0.215, 0.520, 0.090, 0.725), 2: (0.100, 0.350, 0.035, 0.485),
        3: (0.042, 0.210, 0.012, 0.325), 4: (0.015, 0.095, 0.004, 0.180),
    },
    ("DRC", "deaths"): {
        1: (0.340, 0.640, 0.190, 0.795), 2: (0.165, 0.415, 0.065, 0.600),
        3: (0.070, 0.270, 0.025, 0.410), 4: (0.022, 0.120, 0.007, 0.230),
    },
    ("Uganda", "cases"): {
        1: (0.055, 0.290, 0.015, 0.520), 2: (0.020, 0.175, 0.004, 0.340),
        3: (0.007, 0.105, 0.002, 0.245), 4: (0.003, 0.065, 0.001, 0.190),
    },
    ("Uganda", "deaths"): {
        1: (0.100, 0.470, 0.035, 0.650), 2: (0.040, 0.315, 0.012, 0.500),
        3: (0.013, 0.215, 0.004, 0.400), 4: (0.007, 0.140, 0.002, 0.300),
    },
}

HEADER = ["forecast_date", "anchor_date", "current_week_ending", "country",
          "metric", "quantity", "horizon", "horizon_week_ending",
          "median", "lo50", "hi50", "lo90", "hi90"]


def row(forecast_date, anchor_date, country, metric, quantity, horizon, pmf_idx):
    med = PMFS[(country, metric)][pmf_idx]
    lo50, hi50, lo90, hi90 = INTERVALS[(country, metric)][pmf_idx]
    return [forecast_date.isoformat(), anchor_date.isoformat(),
            CURRENT_WEEK_ENDING.isoformat(), country, metric, quantity,
            str(horizon) if horizon == 0 else f"+{horizon}",
            HORIZON_ENDS[horizon].isoformat(),
            f"{med:.3f}", f"{lo50:.3f}", f"{hi50:.3f}",
            f"{lo90:.3f}", f"{hi90:.3f}"]


def unreported_row(forecast_date, anchor_date, country, metric):
    med = 1.0 - PMFS[(country, metric)][0]
    lo50, hi50, lo90, hi90 = INTERVALS[(country, metric)][0]
    # INTERVALS[0] stores the intended marginal interval for the missing
    # share, while PMFS[0] is the on-time share.
    return [forecast_date.isoformat(), anchor_date.isoformat(),
            CURRENT_WEEK_ENDING.isoformat(), country, metric,
            "unreported_this_week", "0", CURRENT_WEEK_ENDING.isoformat(),
            f"{med:.3f}", f"{lo50:.3f}", f"{hi50:.3f}",
            f"{lo90:.3f}", f"{hi90:.3f}"]


def build_rows():
    rows = []
    for country, anchor in (("DRC", date(2026, 8, 10)), ("Uganda", date(2026, 7, 28))):
        for metric in ("cases", "deaths"):
            pmf = PMFS[(country, metric)]
            rows.append(unreported_row(FORECAST_DATE, anchor, country, metric))
            cumulative = 0.0
            for horizon in range(1, 5):
                cumulative += pmf[horizon]
                rows.append(row(FORECAST_DATE, anchor, country, metric,
                                "late_report_fraction", horizon, horizon))
                # still missing is indexed by residual at the end of horizon;
                # its central value is the current-week missing share minus all
                # subsequent late-report increments through that horizon.
                missing = (1.0 - pmf[0]) - cumulative
                s_lo50, s_hi50, s_lo90, s_hi90 = STILL_INTERVALS[(country, metric)][horizon]
                rows.append([FORECAST_DATE.isoformat(), date(2026, 8, 10).isoformat() if country == "DRC" else date(2026, 7, 28).isoformat(),
                             CURRENT_WEEK_ENDING.isoformat(), country, metric,
                             "still_unreported_fraction", f"+{horizon}",
                             HORIZON_ENDS[horizon].isoformat(), f"{missing:.3f}",
                             f"{s_lo50:.3f}", f"{s_hi50:.3f}", f"{s_lo90:.3f}", f"{s_hi90:.3f}"])
    return rows


def validate(rows):
    assert len(rows) == 36
    assert HEADER == list(HEADER)
    for r in rows:
        vals = list(map(float, r[8:]))
        assert all(0.0 <= v <= 1.0 for v in vals)
        assert vals[3] <= vals[1] <= vals[0] <= vals[2] <= vals[4]
    for country in ("DRC", "Uganda"):
        for metric in ("cases", "deaths"):
            pmf = PMFS[(country, metric)]
            assert abs((1 - pmf[0]) - sum(pmf[1:5]) - pmf[5]) < 1e-9
            still = [(1 - pmf[0]) - sum(pmf[1:h + 1]) for h in range(1, 5)]
            assert all(0 <= x <= 1 for x in still)
            assert all(still[i] >= still[i + 1] for i in range(3))


def main():
    rows = build_rows()
    validate(rows)
    out_dir = Path("forecasts/future_underreporting")
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "2026-08-12_full.csv"
    if out.exists():
        n = 2
        while (out_dir / f"2026-08-12_full_v{n}.csv").exists():
            n += 1
        out = out_dir / f"2026-08-12_full_v{n}.csv"
    with out.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(HEADER)
        writer.writerows(rows)
    print(out)


if __name__ == "__main__":
    main()
