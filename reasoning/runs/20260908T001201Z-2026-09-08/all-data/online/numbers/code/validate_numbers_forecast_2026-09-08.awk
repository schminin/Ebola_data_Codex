BEGIN {
  FS=","; expected="forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,median,lo50,hi50,lo90,hi90"
}
NR==1 { if ($0 != expected) { print "bad header"; exit 1 }; next }
{
  n++; key=$4 SUBSEP $5 SUBSEP $6; countries[$4]++; groups[key]++;
  if ($1 != "2026-09-08") bad("forecast date");
  if ($9 !~ /^[0-9]+$/ || $10 !~ /^[0-9]+$/ || $11 !~ /^[0-9]+$/ || $12 !~ /^[0-9]+$/ || $13 !~ /^[0-9]+$/) bad("integer");
  if (!($12 <= $10 && $10 <= $9 && $9 <= $11 && $11 <= $13)) bad("quantile order");
  if ($6=="cumulative" && $9<anchor($4,$5)) bad("cumulative below anchor");
  q[1]=$9; q[2]=$10; q[3]=$11; q[4]=$12; q[5]=$13;
  for (i=1;i<=5;i++) v[key SUBSEP $7 SUBSEP i]=q[i];
  dates[key SUBSEP $7]=$8; days[key SUBSEP $7]=$3;
}
function anchor(country, metric) { if(country=="DRC" && metric=="cases") return 6604; if(country=="DRC" && metric=="deaths") return 3175; if(country=="Uganda" && metric=="cases") return 20; if(country=="Uganda" && metric=="deaths") return 2; return -1 }
function bad(x) { print "FAIL: " x > "/dev/stderr"; fail=1 }
END {
  if(n!=32) bad("row count " n);
  if(countries["DRC"]!=16 || countries["Uganda"]!=16 || length(countries)!=2) bad("affected countries");
  for (c in countries) if(countries[c]!=16) bad("country rows " c);
  for (g in groups) if(groups[g]!=4) bad("group rows " g);
  for (g in groups) {
    split(g,a,SUBSEP); country=a[1]; metric=a[2]; typ=a[3]; prev50=-1; prev90=-1;
    for(h=1;h<=4;h++) {
      if (dates[g SUBSEP "+" h] == "") bad("missing horizon");
      if (h>1 && days[g SUBSEP "+" h] - days[g SUBSEP "+" (h-1)] != 7) bad("bad week spacing");
      expectedDate[1]="2026-09-13"; expectedDate[2]="2026-09-20"; expectedDate[3]="2026-09-27"; expectedDate[4]="2026-10-04";
      if (dates[g SUBSEP "+" h] != expectedDate[h]) bad("bad Sunday horizon");
      width50=v[g SUBSEP "+" h SUBSEP 3]-v[g SUBSEP "+" h SUBSEP 2];
      width90=v[g SUBSEP "+" h SUBSEP 5]-v[g SUBSEP "+" h SUBSEP 4];
      if(h>1 && width50<prev50) bad("50 interval contracts " g);
      if(h>1 && width90<prev90) bad("90 interval contracts " g);
      prev50=width50; prev90=width90;
      for(i=1;i<=5;i++) {
        x=v[g SUBSEP "+" h SUBSEP i];
        if(typ=="cumulative") {
          sum=anchor(country,metric);
          for(j=1;j<=h;j++) sum+=v[country SUBSEP metric SUBSEP "new" SUBSEP "+" j SUBSEP i];
          if(x!=sum) bad("cumulative identity " g " +" h);
        }
      }
    }
  }
  if(fail) exit 1; print "PASS: 32 rows; 16 rows/country; Sunday horizons; ordered integer quantiles; widening intervals; cumulative identities verified"
}
