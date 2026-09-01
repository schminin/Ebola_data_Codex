Created:

- [Forecast CSV](/work/forecasts/turning_points/2026-09-01_full.csv)
- [Reasoning note](/work/reasoning/2026-09-01_turning-point-forecast-full.md)

Countries assessed: DRC and Uganda.

Anchors:

- DRC: 6,100 cases; 2,950 deaths — 2026-08-30.
- Uganda: 20 cases; 2 deaths — 2026-07-28.

DRC is most consistent with continued decline/`peak_decline`; substantial-change probabilities across +1→+4 are 0.62→0.77 for cases and 0.49→0.67 for deaths. Uganda remains most likely `continued_trend` (quiescence), with case substantial-change probabilities of 0.24→0.31, principally `reacceleration`; deaths are 0.10→0.16. The DRC turn may partly reflect reporting incompleteness and revisions, while Uganda’s apparent plateau is especially uncertain because the frozen dashboard has no observations after July 28.

Self-check passed: 80 rows total, 40 per country; schema, bounds, coherence, anchor tracing, and death≤case constraints all passed.