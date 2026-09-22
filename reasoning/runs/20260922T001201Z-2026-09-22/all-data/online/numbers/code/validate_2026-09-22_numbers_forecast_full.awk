BEGIN {
  FS=","; expected="forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,median,lo50,hi50,lo90,hi90"
  anchor["DRC", "cases"]=7672; anchor["DRC", "deaths"]=3699
  anchor["Uganda", "cases"]=20; anchor["Uganda", "deaths"]=2
}
NR==1 { if ($0 != expected) { print "bad header"; bad=1 }; next }
{
  if (NF != 13 || $1 != "2026-09-22" || $7 !~ /^\+[1-4]$/ || $9<0 || $10<0 || $11<0 || $12<0 || $13<0 || !($12<=$10 && $10<=$9 && $9<=$11 && $11<=$13)) { print "bad row " NR; bad=1 }
  h=substr($7,2)+0; key=$4 SUBSEP $5 SUBSEP $6; n[key]++
  w50=$11-$10; w90=$13-$12
  if (h>1 && (w50 < prior50[key] || w90 < prior90[key])) { print "non-widening interval " NR; bad=1 }
  prior50[key]=w50; prior90[key]=w90
  if ($6=="new") for (f=9; f<=13; f++) weekly[$4 SUBSEP $5 SUBSEP h SUBSEP f]=$f
  if ($6=="cumulative") {
    for (f=9; f<=13; f++) { total=anchor[$4,$5]; for (i=1; i<=h; i++) total+=weekly[$4 SUBSEP $5 SUBSEP i SUBSEP f]; if ($f != total || $f < anchor[$4,$5]) { print "bad cumulative identity " NR; bad=1 } }
  }
}
END {
  for (key in n) if (n[key] != 4) { print "wrong horizon count for " key; bad=1 }
  if (NR != 33) { print "wrong row count"; bad=1 }
  exit bad
}
