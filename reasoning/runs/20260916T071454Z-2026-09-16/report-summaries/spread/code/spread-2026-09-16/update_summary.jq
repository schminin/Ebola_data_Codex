def history($source; $date; $file):
  if any(.report_history[]; .file_name == $file) then .
  else .report_history += [{"source": $source, "date_report": $date, "file_name": $file}]
  end;

def add_source($source):
  if (.source | index($source)) == null then .source += [$source] else . end;

def append_description($text):
  .spread_description = (.spread_description + " " + $text);

def daily_updates:
  [
    {"location":"DRC","location_level":"country","province":null,"count":58,"scope":"country"},
    {"location":"Ituri","location_level":"province","province":"Ituri","count":44,"scope":"province"},
    {"location":"North Kivu","location_level":"province","province":"North Kivu","count":12,"scope":"province"},
    {"location":"Haut-Uélé","location_level":"province","province":"Haut-Uélé","count":2,"scope":"province"},
    {"location":"Bunia","location_level":"health_zone","province":"Ituri","count":19,"scope":"health zone"},
    {"location":"Komanda","location_level":"health_zone","province":"Ituri","count":3,"scope":"health zone"},
    {"location":"Lita","location_level":"health_zone","province":"Ituri","count":3,"scope":"health zone"},
    {"location":"Mangala","location_level":"health_zone","province":"Ituri","count":1,"scope":"health zone"},
    {"location":"Mongbwalu","location_level":"health_zone","province":"Ituri","count":5,"scope":"health zone"},
    {"location":"Nia-Nia","location_level":"health_zone","province":"Ituri","count":2,"scope":"health zone"},
    {"location":"Nizi","location_level":"health_zone","province":"Ituri","count":3,"scope":"health zone"},
    {"location":"Rwampara","location_level":"health_zone","province":"Ituri","count":6,"scope":"health zone"},
    {"location":"Tchomia","location_level":"health_zone","province":"Ituri","count":2,"scope":"health zone"},
    {"location":"Beni","location_level":"health_zone","province":"North Kivu","count":6,"scope":"health zone"},
    {"location":"Biena","location_level":"health_zone","province":"North Kivu","count":1,"scope":"health zone"},
    {"location":"Butembo","location_level":"health_zone","province":"North Kivu","count":3,"scope":"health zone"},
    {"location":"Kyondo","location_level":"health_zone","province":"North Kivu","count":1,"scope":"health zone"},
    {"location":"Musienene","location_level":"health_zone","province":"North Kivu","count":1,"scope":"health zone"},
    {"location":"Isiro","location_level":"health_zone","province":"Haut-Uélé","count":1,"scope":"health zone"},
    {"location":"Pawa","location_level":"health_zone","province":"Haut-Uélé","count":1,"scope":"health zone"}
  ];

map(
  . as $entry
  | ([daily_updates[] | select($entry.location == .location and $entry.location_level == .location_level and ($entry.province // null) == (.province // null))] | first) as $u
  | if $u != null then
    .last_confirmed_case_date = "2026-09-13"
    | .status = "active"
    | append_description("INSP SitRep No. 122, reporting 13 September 2026 and published 14 September 2026, records \($u.count) new confirmed Ebola case(s) in this \($u.scope) during the preceding 24 hours; the most recent confirmed-case date advances to 2026-09-13 and the outbreak remains active.")
    | history("INSP"; "2026-09-14"; "2026-09-13_INSP_report.pdf")
  elif (.location_level == "health_zone" and (.location == "Adja" or .location == "Mahagi" or .location == "Lubunga" or .location == "Wanie-Rukula") and .status == "silent") then
    .status = "ended"
    | append_description("INSP SitRep No. 122, reporting 13 September 2026 and published 14 September 2026, reports no new confirmed-case notification for approximately 42 days; based on the existing most recent confirmed-case date, this episode has passed the 42-day threshold and is classified as ended.")
    | history("INSP"; "2026-09-14"; "2026-09-13_INSP_report.pdf")
  elif (.location == "Sud Ubangi" and .location_level == "province" and .country == "DRC") then
    add_source("AfroWHO")
    | append_description("WHO Weekly External Situation Report 18 (data as of 13 September 2026) independently identifies Sud Ubangi as the seventh affected province following the first confirmed case in Bulu Health Zone; it does not identify a transmission pathway.")
    | history("AfroWHO"; null; "2026-09-13_afro_who_reports.pdf")
  elif (.location == "Bulu" and .location_level == "health_zone" and .country == "DRC" and .province == "Sud Ubangi") then
    add_source("AfroWHO")
    | append_description("WHO Weekly External Situation Report 18 (data as of 13 September 2026) independently identifies Bulu as the latest affected health zone and reports that its first confirmed case expanded the outbreak to Sud Ubangi; it does not identify a transmission pathway.")
    | history("AfroWHO"; null; "2026-09-13_afro_who_reports.pdf")
  else . end
)
