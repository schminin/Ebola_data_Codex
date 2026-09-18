"""Build and validate the 2026-07-28 recoverable reporting-delay nowcast.

The five profiles below are elicited uncertainty profiles (90% low, 50% low,
median, 50% high, 90% high).  Each is a probability mass function over the
four reporting weeks after the current week plus the residual after +4.
"""

from __future__ import annotations

import csv
from pathlib import Path


FORECAST_DATE = "2026-07-28"
CURRENT_WEEK_ENDING = "2026-07-26"
HORIZON_DATES = {1: "2026-08-02", 2: "2026-08-09", 3: "2026-08-16", 4: "2026-08-23"}
Q = ("lo90", "lo50", "median", "hi50", "hi90")

# (country, metric): (anchor date, profiles at the five quantiles)
# Every profile is [late +1, late +2, late +3, late +4, residual after +4].
PROFILES = {
    ("DRC", "cases"): (
        "2026-07-25",
        ((.110, .062, .030, .014, .044), (.140, .082, .042, .019, .052),
         (.170, .100, .055, .025, .070), (.205, .128, .075, .040, .077),
         (.255, .165, .105, .065, .090)),
    ),
    ("DRC", "deaths"): (
        "2026-07-25",
        ((.115, .070, .040, .020, .055), (.145, .092, .055, .028, .070),
         (.180, .115, .070, .040, .085), (.215, .145, .095, .058, .115),
         (.235, .165, .110, .065, .165)),
    ),
    ("Uganda", "cases"): (
        "2026-07-21",
        ((.130, .085, .045, .020, .045), (.160, .105, .060, .030, .070),
         (.200, .130, .075, .040, .075), (.235, .165, .105, .060, .090),
         (.270, .205, .140, .085, .120)),
    ),
    ("Uganda", "deaths"): (
        "2026-07-21",
        ((.130, .085, .045, .020, .045), (.165, .115, .070, .032, .060),
         (.200, .150, .100, .055, .075), (.235, .190, .140, .085, .110),
         (.255, .215, .160, .100, .140)),
    ),
}


def values(profiles, horizon: int, kind: str):
    """Return quantile columns for one output row."""
    out = []
    for profile in profiles:
        missing = sum(profile)
        if kind == "unreported_this_week":
            value = missing
        elif kind == "late_report_fraction":
            value = profile[horizon - 1]
        else:
            value = sum(profile[horizon:])
        out.append(value)
    return out


def check_quantiles(v):
    assert all(0 < x < 1 for x in v), v
    assert v == sorted(v), v


def main():
    rows = []
    for (country, metric), (anchor, profiles) in PROFILES.items():
        # Profile arithmetic is exact before three-decimal serialisation.
        for profile in profiles:
            assert all(0 < x < 1 for x in profile)
            assert 0 < sum(profile) < 1
        headline = values(profiles, 0, "unreported_this_week")
        check_quantiles(headline)
        rows.append([FORECAST_DATE, anchor, CURRENT_WEEK_ENDING, country, metric,
                     "unreported_this_week", 0, CURRENT_WEEK_ENDING, *headline])
        for h in range(1, 5):
            late = values(profiles, h, "late_report_fraction")
            still = values(profiles, h, "still_unreported_fraction")
            check_quantiles(late)
            check_quantiles(still)
            rows.append([FORECAST_DATE, anchor, CURRENT_WEEK_ENDING, country, metric,
                         "late_report_fraction", f"+{h}", HORIZON_DATES[h], *late])
            rows.append([FORECAST_DATE, anchor, CURRENT_WEEK_ENDING, country, metric,
                         "still_unreported_fraction", f"+{h}", HORIZON_DATES[h], *still])

        # Median accounting and monotonicity, allowing output rounding tolerance.
        med_late = [values(profiles, h, "late_report_fraction")[2] for h in range(1, 5)]
        med_still = [values(profiles, h, "still_unreported_fraction")[2] for h in range(1, 5)]
        assert abs(headline[2] - sum(med_late) - med_still[-1]) < 1e-12
        assert all(a >= b for a, b in zip(med_still, med_still[1:]))

    assert len(rows) == 36
    output = Path("forecasts/future_underreporting/2026-07-28_full.csv")
    output.parent.mkdir(parents=True, exist_ok=True)
    assert not output.exists(), f"Refusing to overwrite {output}"
    with output.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50", "lo90", "hi90"])
        for r in rows:
            # Internal profile order is lo90, lo50, median, hi50, hi90.
            lo90, lo50, median, hi50, hi90 = r[-5:]
            writer.writerow(r[:-5] + [f"{median:.3f}", f"{lo50:.3f}", f"{hi50:.3f}", f"{lo90:.3f}", f"{hi90:.3f}"])
    print(output)


if __name__ == "__main__":
    main()
