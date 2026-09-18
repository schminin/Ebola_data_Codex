"""Build and validate the 2026-09-08 recoverable late-report forecast."""
from csv import DictWriter
from pathlib import Path
from datetime import date, timedelta

OUT = Path("forecasts/future_underreporting/2026-09-08_full.csv")
HEAD = [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric",
    "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50",
    "lo90", "hi90",
]

# Each tuple is median, lo50, hi50, lo90, hi90.  Medians are a coherent
# occurrence-week report-delay PMF; intervals are marginal uncertainty bounds.
S = {
    ("DRC", "cases"): {
        "anchor": "2026-09-05", "u": (.640,.550,.730,.430,.840),
        "late": [(.280,.210,.350,.130,.470),(.170,.120,.230,.060,.320),(.090,.050,.140,.020,.230),(.050,.020,.090,.005,.160)],
        "still": [(.360,.230,.530,.080,.720),(.190,.100,.320,.030,.510),(.100,.040,.200,.010,.370),(.050,.015,.120,.002,.260)],
    },
    ("DRC", "deaths"): {
        "anchor": "2026-09-05", "u": (.750,.660,.830,.520,.910),
        "late": [(.270,.200,.340,.120,.450),(.200,.130,.280,.070,.400),(.130,.070,.200,.030,.310),(.070,.025,.130,.008,.230)],
        "still": [(.480,.330,.620,.160,.780),(.280,.150,.430,.050,.620),(.150,.060,.280,.020,.470),(.080,.025,.170,.007,.340)],
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-28", "u": (.920,.830,.960,.650,.990),
        "late": [(.150,.070,.240,.020,.370),(.160,.080,.250,.020,.400),(.120,.050,.210,.010,.350),(.090,.030,.170,.005,.300)],
        "still": [(.770,.590,.890,.320,.960),(.610,.390,.790,.150,.930),(.490,.270,.700,.060,.880),(.400,.180,.630,.030,.830)],
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-28", "u": (.950,.880,.980,.720,.990),
        "late": [(.120,.040,.220,.005,.350),(.140,.050,.250,.008,.400),(.120,.035,.220,.005,.350),(.090,.020,.180,.002,.300)],
        "still": [(.830,.630,.940,.360,.985),(.690,.440,.850,.180,.960),(.570,.310,.760,.080,.930),(.480,.200,.700,.030,.880)],
    },
}

week0 = date(2026, 9, 6)
rows = []
for (country, metric), v in S.items():
    def add(quantity, horizon, vals):
        end = week0 if horizon == 0 else week0 + timedelta(days=7*horizon)
        rows.append(dict(zip(HEAD, [
            "2026-09-08", v["anchor"], week0.isoformat(), country, metric,
            quantity, str(horizon) if horizon == 0 else f"+{horizon}", end.isoformat(),
            *[f"{x:.3f}" for x in vals],
        ])))
    add("unreported_this_week", 0, v["u"])
    for h, vals in enumerate(v["late"], 1): add("late_report_fraction", h, vals)
    for h, vals in enumerate(v["still"], 1): add("still_unreported_fraction", h, vals)

assert len(rows) == 36 and list(rows[0]) == HEAD
for key, v in S.items():
    u = v["u"][0]
    late = [x[0] for x in v["late"]]
    still = [x[0] for x in v["still"]]
    assert abs(u - sum(late) - still[-1]) < 1e-9, key
    assert all(abs(still[k] - (u - sum(late[:k + 1]))) < 1e-9 for k in range(4)), key
    assert all(still[k] >= still[k + 1] for k in range(3)), key
    for vals in [v["u"], *v["late"], *v["still"]]:
        med, lo50, hi50, lo90, hi90 = vals
        assert 0 <= lo90 <= lo50 <= med <= hi50 <= hi90 <= 1, (key, vals)

OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="") as f:
    writer = DictWriter(f, fieldnames=HEAD)
    writer.writeheader()
    writer.writerows(rows)
print(f"wrote {OUT} ({len(rows)} rows)")
