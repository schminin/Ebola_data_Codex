BEGIN {
  FS = OFS = ","
  expected = "forecast_date,anchor_date,days_from_anchor,country,metric,event,horizon,horizon_date,probability"
}
function magnitude(x) { return x < 0 ? -x : x }
NR == 1 {
  if ($0 != expected) { print "bad header"; error = 1 }
  next
}
{
  key = $4 SUBSEP $5 SUBSEP $7
  n[$4]++
  rows++
  probability[key SUBSEP $6] = $9 + 0
  seen[key SUBSEP $6] = 1
  if ($9 + 0 < 0 || $9 + 0 > 1) { print "out-of-range row " NR; error = 1 }
}
END {
  if (rows != 80) { print "expected 80 rows, found " rows; error = 1 }
  for (country in n) if (n[country] != 40) { print country " has " n[country] " rows"; error = 1 }
  for (key in probability) {
    split(key, part, SUBSEP)
    base = part[1] SUBSEP part[2] SUBSEP part[3]
    if (checked[base]++) continue
    for (i in required) {}
    if (!(base SUBSEP "continued_trend" in seen) || !(base SUBSEP "any_substantial_change" in seen) || !(base SUBSEP "plateau" in seen) || !(base SUBSEP "peak_decline" in seen) || !(base SUBSEP "reacceleration" in seen)) { print "missing event for " base; error = 1; continue }
    if (magnitude(probability[base SUBSEP "continued_trend"] + probability[base SUBSEP "any_substantial_change"] - 1) > .01) { print "continued/change incoherent for " base; error = 1 }
    if (magnitude(probability[base SUBSEP "any_substantial_change"] - probability[base SUBSEP "plateau"] - probability[base SUBSEP "peak_decline"] - probability[base SUBSEP "reacceleration"]) > .01) { print "regime incoherent for " base; error = 1 }
  }
  for (h = 1; h <= 4; h++) {
    horizon = "+" h
    for (country in n) if (probability[country SUBSEP "deaths" SUBSEP horizon SUBSEP "any_substantial_change"] > probability[country SUBSEP "cases" SUBSEP horizon SUBSEP "any_substantial_change"] + .000001) { print "death change exceeds cases for " country " " horizon; error = 1 }
  }
  if (error) exit 1
  print "PASS: 80 rows; 40 rows per country; coherent event sums; bounded probabilities; death-change constraint met."
}
