# Run with: awk -f tmp/validate_numbers_forecast_2026-09-01.awk forecasts/numbers/2026-09-01_full.csv
# Validates schema, quantile ordering, integer/non-negative values, row count,
# horizon dates/days, and cumulative arithmetic against the stated anchors.
BEGIN {
  FS=","; expected_header="forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,median,lo50,hi50,lo90,hi90"
  anchor["DRC,cases"]=5945; anchor["DRC,deaths"]=2862
  anchor["Uganda,cases"]=20; anchor["Uganda,deaths"]=2
  date[1]="2026-09-06"; date[2]="2026-09-13"; date[3]="2026-09-20"; date[4]="2026-09-27"
  days["DRC"]=9; days["Uganda"]=40
}
NR==1 { if ($0 != expected_header) { print "FAIL header"; bad=1 }; next }
{
  rows++
  if (NF != 13) { print "FAIL fields row " NR; bad=1 }
  h=substr($7,2)+0; k=$4 "," $5; id=k "," h
  if ($1 != "2026-09-01" || h < 1 || h > 4 || $8 != date[h] || $3 != days[$4]+7*(h-1)) { print "FAIL schedule row " NR; bad=1 }
  for (i=9;i<=13;i++) if ($i !~ /^[0-9]+$/) { print "FAIL non-integer row " NR; bad=1 }
  if (!($12 <= $10 && $10 <= $9 && $9 <= $11 && $11 <= $13 && $12 >= 0)) { print "FAIL bounds row " NR; bad=1 }
  if ($6 == "new") { for (i=9;i<=13;i++) new[id "," i]=$i }
  else if ($6 == "cumulative") { for (i=9;i<=13;i++) cum[id "," i]=$i }
  else { print "FAIL type row " NR; bad=1 }
}
END {
  if (rows != 32) { print "FAIL row count " rows; bad=1 }
  for (k in anchor) for (h=1;h<=4;h++) for (i=9;i<=13;i++) {
    actual=cum[k "," h "," i]; expected=anchor[k]
    for (j=1;j<=h;j++) expected+=new[k "," j "," i]
    if (actual != expected || actual < anchor[k]) { print "FAIL cumulative " k " +" h " column " i ": " actual " != " expected; bad=1 }
  }
  for (k in anchor) for (h=2;h<=4;h++) {
    if (cum[k "," h "," 13]-cum[k "," h "," 12] < cum[k "," h-1 "," 13]-cum[k "," h-1 "," 12]) { print "FAIL narrowing 90% cumulative interval " k " +" h; bad=1 }
    if (cum[k "," h "," 11]-cum[k "," h "," 10] < cum[k "," h-1 "," 11]-cum[k "," h-1 "," 10]) { print "FAIL narrowing 50% cumulative interval " k " +" h; bad=1 }
  }
  if (bad) exit 1
  print "PASS: 32 rows (16/country); all quantiles ordered; dates, non-negativity, widening cumulative intervals, and cumulative arithmetic valid."
}
