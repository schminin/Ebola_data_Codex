BEGIN {
  FS=","; expected="forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,median,lo50,hi50,lo90,hi90"
  split("2026-09-06 2026-09-13 2026-09-20 2026-09-27", d, " ")
  split("7 14 21 28", dd, " ")
}
NR==1 { if ($0 != expected) fail("header"); next }
{
  n++; k=$4 SUBSEP $5 SUBSEP $6; kc[$4]++
  if ($7 !~ /^\+[1-4]$/) fail("horizon " NR)
  h=substr($7,2)+0
  if ($8 != d[h]) fail("date " NR)
  need=($4=="DRC" ? dd[h] : dd[h]+33)
  if ($3 != need) fail("days " NR)
  for (i=9;i<=13;i++) if ($i !~ /^[0-9]+$/) fail("noninteger " NR)
  if (!($12 <= $10 && $10 <= $9 && $9 <= $11 && $11 <= $13)) fail("order " NR)
  q[1]=$9; q[2]=$10; q[3]=$11; q[4]=$12; q[5]=$13
  if ($6=="new") for (i=1;i<=5;i++) nw[$4 SUBSEP $5 SUBSEP i SUBSEP h]=q[i]
  else {
    a=($4=="DRC" ? ($5=="cases" ? 6100 : 2950) : ($5=="cases" ? 20 : 2))
    for (i=1;i<=5;i++) { run=0; for (j=1;j<=h;j++) run+=nw[$4 SUBSEP $5 SUBSEP i SUBSEP j]; if (q[i] != a+run) fail("identity " NR) }
    width90=$13-$12; width50=$11-$10
    if (h>1 && width90 < lastwidth90[$4 SUBSEP $5]) fail("90 width " NR)
    if (h>1 && width50 < lastwidth50[$4 SUBSEP $5]) fail("50 width " NR)
    lastwidth90[$4 SUBSEP $5]=width90; lastwidth50[$4 SUBSEP $5]=width50
    if (h>1 && $9 < lastmed[$4 SUBSEP $5]) fail("cumulative median " NR)
    lastmed[$4 SUBSEP $5]=$9
    cum[$4 SUBSEP $5 SUBSEP h SUBSEP "median"]=$9
    cum[$4 SUBSEP $5 SUBSEP h SUBSEP "lo90"]=$12
    cum[$4 SUBSEP $5 SUBSEP h SUBSEP "hi90"]=$13
  }
}
END {
  if (NR != 33) fail("row count")
  if (kc["DRC"] != 16 || kc["Uganda"] != 16) fail("country rows")
  if (cum["DRC" SUBSEP "deaths" SUBSEP 4 SUBSEP "median"] / cum["DRC" SUBSEP "cases" SUBSEP 4 SUBSEP "median"] < .46 || cum["DRC" SUBSEP "deaths" SUBSEP 4 SUBSEP "median"] / cum["DRC" SUBSEP "cases" SUBSEP 4 SUBSEP "median"] > .51) fail("DRC median CFR")
  if (cum["DRC" SUBSEP "deaths" SUBSEP 4 SUBSEP "lo90"] / cum["DRC" SUBSEP "cases" SUBSEP 4 SUBSEP "lo90"] < .46 || cum["DRC" SUBSEP "deaths" SUBSEP 4 SUBSEP "lo90"] / cum["DRC" SUBSEP "cases" SUBSEP 4 SUBSEP "lo90"] > .51) fail("DRC low CFR")
  if (cum["DRC" SUBSEP "deaths" SUBSEP 4 SUBSEP "hi90"] / cum["DRC" SUBSEP "cases" SUBSEP 4 SUBSEP "hi90"] < .45 || cum["DRC" SUBSEP "deaths" SUBSEP 4 SUBSEP "hi90"] / cum["DRC" SUBSEP "cases" SUBSEP 4 SUBSEP "hi90"] > .51) fail("DRC high CFR")
  if (failures) exit 1
  print "PASS: 32 rows; quantiles, cumulative identities, and widening intervals validated"
}
function fail(x) { print "FAIL: " x > "/dev/stderr"; failures++ }
