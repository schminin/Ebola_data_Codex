import csv
import math
import os
from datetime import date, timedelta

FORECAST_DATE = "2026-09-08"
ANCHOR = {"DRC": ("2026-09-05", 6604, 3175), "Uganda": ("2026-07-28", 20, 2)}
HORIZON_DATES = ["2026-09-13", "2026-09-20", "2026-09-27", "2026-10-04"]
CURRENT_WEEK_ENDING = "2026-09-06"
NEIGHBOURS = [
    "Republic of the Congo", "Central African Republic", "South Sudan",
    "Rwanda", "Burundi", "Tanzania", "Zambia", "Angola", "Kenya"
]

ROOT = "/work"

def days_between(a, b):
    return (date.fromisoformat(b) - date.fromisoformat(a)).days

def frame(country, h):
    ad = ANCHOR[country][0]
    return [FORECAST_DATE, ad, str(days_between(ad, HORIZON_DATES[h]))]

def write_rows(relpath, header, rows):
    base = os.path.join(ROOT, relpath)
    os.makedirs(os.path.dirname(base), exist_ok=True)
    path = base
    if os.path.exists(path):
        stem, ext = os.path.splitext(path)
        n = 2
        while os.path.exists(f"{stem}_v{n}{ext}"):
            n += 1
        path = f"{stem}_v{n}{ext}"
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    return path

def cumulative_rows(anchor, weekly, bands):
    out = []
    sums = [0, 0, 0, 0, 0]
    for k, vals in enumerate(weekly):
        out.append(vals)
        for i, v in enumerate(bands[k]):
            sums[i] += v
    return out, sums

# Numbers: each tuple is median, lo50, hi50, lo90, hi90.
case_new = {
    "DRC": [(520,390,680,250,950),(510,360,690,210,1050),(500,330,700,180,1150),(490,300,720,150,1250)],
    "Uganda": [(1,0,3,0,7),(1,0,4,0,9),(1,0,5,0,11),(1,0,6,0,14)],
}
death_new = {
    "DRC": [(250,150,410,80,710),(245,135,415,70,790),(235,125,420,55,860),(225,110,430,45,940)],
    "Uganda": [(0,0,1,0,3),(0,0,1,0,4),(1,0,2,0,5),(0,0,2,0,6)],
}

numbers_header = ["forecast_date","anchor_date","days_from_anchor","country","metric","type","horizon","horizon_date","median","lo50","hi50","lo90","hi90"]
numbers = []
for country in ["DRC", "Uganda"]:
    for metric, weekly in [("cases", case_new[country]), ("deaths", death_new[country])]:
        anchor_value = ANCHOR[country][1 if metric == "cases" else 2]
        cumulative = [anchor_value]
        for vals in weekly:
            cumulative.append(cumulative[-1] + vals[0])
        band_cum = [[anchor_value]*4]
        running = [0]*4
        for vals in weekly:
            for i, v in enumerate(vals[1:]):
                running[i] += v
            band_cum.append([anchor_value + running[i] for i in range(4)])
        for h in range(4):
            fr = frame(country, h)
            vals = weekly[h]
            numbers.append(fr + [country,metric,"new",f"+{h+1}",HORIZON_DATES[h]] + list(vals))
            numbers.append(fr + [country,metric,"cumulative",f"+{h+1}",HORIZON_DATES[h]] + [cumulative[h+1]] + band_cum[h+1])

# Turning points: mutually exclusive regimes followed by their sum.
tp = {
    "DRC": {
        "cases": [[.43,.57,.25,.23,.09],[.38,.62,.28,.27,.07],[.34,.66,.30,.30,.06],[.30,.70,.32,.33,.05]],
        "deaths":[[.56,.44,.20,.21,.03],[.51,.49,.22,.24,.03],[.47,.53,.24,.26,.03],[.43,.57,.26,.28,.03]],
    },
    "Uganda": {
        "cases": [[.43,.57,.32,.16,.09],[.39,.61,.34,.18,.09],[.36,.64,.36,.19,.09],[.33,.67,.38,.20,.09]],
        "deaths":[[.58,.42,.25,.14,.03],[.54,.46,.27,.16,.03],[.50,.50,.29,.18,.03],[.46,.54,.31,.20,.03]],
    },
}
tp_header = ["forecast_date","anchor_date","days_from_anchor","country","metric","event","horizon","horizon_date","probability"]
tp_rows = []
events = ["continued_trend","any_substantial_change","plateau","peak_decline","reacceleration"]
for country in ["DRC", "Uganda"]:
    for metric in ["cases", "deaths"]:
        for h, probs in enumerate(tp[country][metric]):
            fr = frame(country, h)
            for ev, p in zip(events, probs):
                tp_rows.append(fr + [country,metric,ev,f"+{h+1}",HORIZON_DATES[h],f"{p:.2f}"])

# Spillover structural prior. Values are cumulative through each horizon.
imported = {
    "Republic of the Congo":[.006,.012,.019,.027],
    "Central African Republic":[.010,.022,.037,.056],
    "South Sudan":[.018,.038,.064,.095],
    "Rwanda":[.016,.034,.056,.082],
    "Burundi":[.012,.026,.044,.066],
    "Tanzania":[.014,.030,.050,.074],
    "Zambia":[.004,.009,.015,.022],
    "Angola":[.003,.007,.011,.016],
    "Kenya":[.020,.043,.070,.102],
}
local = {
    "Republic of the Congo":[.002,.005,.009,.014],
    "Central African Republic":[.003,.008,.014,.022],
    "South Sudan":[.006,.014,.026,.040],
    "Rwanda":[.005,.012,.022,.034],
    "Burundi":[.004,.010,.018,.029],
    "Tanzania":[.004,.010,.019,.030],
    "Zambia":[.001,.003,.005,.008],
    "Angola":[.001,.002,.004,.006],
    "Kenya":[.006,.015,.028,.045],
}
spread_header = ["forecast_date","anchor_date","days_from_anchor","source_countries","neighbour_country","event","horizon","horizon_date","probability"]
spread_rows = []
sources = "DRC;Uganda"
for n in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
    for ev, vals in [("imported_case", imported if n != "ANY_NEIGHBOUR" else None), ("local_transmission", local if n != "ANY_NEIGHBOUR" else None)]:
        for h in range(4):
            if n == "ANY_NEIGHBOUR":
                src = imported if ev == "imported_case" else local
                p = 1 - math.prod(1 - src[x][h] for x in NEIGHBOURS)
            else:
                p = vals[n][h]
            spread_rows.append(frame("DRC", h) + [sources,n,ev,f"+{h+1}",HORIZON_DATES[h],f"{p:.3f}"])

# Underreporting: one reporting-rate distribution per country/metric, then exact transforms.
rr = {
    "DRC": {"cases":(.520,.380,.650,.220,.800), "deaths":(.620,.480,.740,.300,.870)},
    "Uganda": {"cases":(.750,.630,.850,.480,.940), "deaths":(.820,.700,.900,.580,.970)},
}
under_header = ["forecast_date","anchor_date","country","metric","quantity","median","lo50","hi50","lo90","hi90"]
under_rows = []
for country in ["DRC", "Uganda"]:
    for metric in ["cases", "deaths"]:
        med, lo50, hi50, lo90, hi90 = rr[country][metric]
        distributions = [
            ("reporting_rate", [med,lo50,hi50,lo90,hi90]),
            ("underreporting_rate", [1-med,1-hi50,1-lo50,1-hi90,1-lo90]),
            ("underreporting_factor", [1/med,1/hi50,1/lo50,1/hi90,1/lo90]),
        ]
        for quantity, vals in distributions:
            prec = 3 if quantity != "underreporting_factor" else 2
            under_rows.append([FORECAST_DATE,ANCHOR[country][0],country,metric,quantity] + [f"{v:.{prec}f}" for v in vals])

# Late reporting: incremental backfill fractions plus residuals. Medians satisfy the identity exactly.
late_medians = {
    "DRC": {"cases":(.740,[.120,.070,.040,.020]), "deaths":(.620,[.110,.060,.035,.020])},
    "Uganda": {"cases":(.620,[.160,.090,.050,.030]), "deaths":(.500,[.140,.080,.050,.030])},
}
late_bands = {
    "DRC": {"cases":(.64,.82,.45,.92), "deaths":(.52,.72,.34,.84)},
    "Uganda": {"cases":(.52,.72,.30,.86), "deaths":(.38,.62,.20,.78)},
}
late_header = ["forecast_date","anchor_date","current_week_ending","country","metric","quantity","horizon","horizon_week_ending","median","lo50","hi50","lo90","hi90"]
late_rows = []
for country in ["DRC", "Uganda"]:
    for metric in ["cases", "deaths"]:
        u, increments = late_medians[country][metric]
        l50, h50, l90, h90 = late_bands[country][metric]
        # For each horizon, central residual is an exact cumulative subtraction.
        cumulative_late = 0
        for h in range(5):
            if h == 0:
                vals = (u,l50,h50,l90,h90)
                late_rows.append([FORECAST_DATE,ANCHOR[country][0],CURRENT_WEEK_ENDING,country,metric,"unreported_this_week",0,CURRENT_WEEK_ENDING] + [f"{v:.3f}" for v in vals])
            else:
                inc = increments[h-1]
                cumulative_late += inc
                vals = (inc, max(0, inc-.04), min(1, inc+.04), max(0, inc-.09), min(1, inc+.09))
                residual = u - cumulative_late
                rvals = (residual, max(0, residual-.07), min(1, residual+.07), max(0, residual-.16), min(1, residual+.16))
                date_h = HORIZON_DATES[h-1]
                late_rows.append([FORECAST_DATE,ANCHOR[country][0],CURRENT_WEEK_ENDING,country,metric,"late_report_fraction",f"+{h}",date_h] + [f"{v:.3f}" for v in vals])
                late_rows.append([FORECAST_DATE,ANCHOR[country][0],CURRENT_WEEK_ENDING,country,metric,"still_unreported_fraction",f"+{h}",date_h] + [f"{v:.3f}" for v in rvals])

paths = {}
paths["numbers"] = write_rows("forecasts/all/numbers/2026-09-08_full.csv", numbers_header, numbers)
paths["turning_points"] = write_rows("forecasts/all/turning_points/2026-09-08_full.csv", tp_header, tp_rows)
paths["spread"] = write_rows("forecasts/all/spread/2026-09-08_full.csv", spread_header, spread_rows)
paths["underreporting"] = write_rows("forecasts/all/underreporting/2026-09-08_full.csv", under_header, under_rows)
paths["future_underreporting"] = write_rows("forecasts/all/future_underreporting/2026-09-08_full.csv", late_header, late_rows)

for k, v in paths.items():
    print(k, v)
print("aggregate_imported_plus4", 1-math.prod(1-imported[n][-1] for n in NEIGHBOURS))
print("aggregate_local_plus4", 1-math.prod(1-local[n][-1] for n in NEIGHBOURS))
