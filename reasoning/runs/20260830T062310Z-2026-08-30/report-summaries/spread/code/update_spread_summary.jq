def history:
  if any(.report_history[]; .file_name == $file) then .
  else .report_history += [{source: "INSP", date_report: "2026-08-29", file_name: $file}]
  end;
def add_sentence($sentence): .spread_description += (" " + $sentence);

map(
  . as $entry |
  ([.location, .location_level, .country, (.province // "")] | join("|")) as $key |
  if $cases[$key] != null then
    $cases[$key] as $n |
    (if $n == 1 then "" else "s" end) as $plural |
    .last_confirmed_case_date = "2026-08-28" |
    .status = "active" |
    add_sentence("INSP SitRep N°106, for the reporting day of 28 August 2026, records \($n) new confirmed Ebola case\($plural) in this health zone; its most recent confirmed case date advances to 28 August 2026 and the outbreak remains active.") |
    history
  elif .location_level == "province" and .country == "DRC" and $province_cases[.location] != null then
    $province_cases[.location] as $n |
    (if $n == 1 then "" else "s" end) as $plural |
    .last_confirmed_case_date = "2026-08-28" |
    .status = "active" |
    add_sentence("INSP SitRep N°106, for the reporting day of 28 August 2026, records \($n) new confirmed Ebola case\($plural) in \(.location) Province; its most recent confirmed case date advances to 28 August 2026 and the outbreak remains active.") |
    history
  elif .location == "DRC" and .location_level == "country" and .country == "DRC" then
    .last_confirmed_case_date = "2026-08-28" |
    .status = "active" |
    add_sentence("INSP SitRep N°106, for the reporting day of 28 August 2026, records 82 new confirmed Ebola cases nationally; the most recent confirmed case date advances to 28 August 2026 and the outbreak remains active.") |
    history
  else .
  end
)
