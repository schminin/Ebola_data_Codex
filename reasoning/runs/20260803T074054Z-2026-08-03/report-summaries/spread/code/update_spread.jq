def history_item:
  {source: "INSP", date_report: "2026-08-02", file_name: "2026-08-01_INSP_report.pdf"};

def active_update($count):
  .last_confirmed_case_date = "2026-07-31"
  | .status = "active"
  | .spread_description |= sub(
      "On [0-9]{4}-[0-9]{2}-[0-9]{2}, the report recorded [^.]*\\.|The most recent explicitly supported confirmed-case date is [^.]+\\. It remained active under the report's 21-day criterion\\.";
      ("In reporting cumulative through 2026-07-31, the report recorded " + ($count|tostring) + " new confirmed " + (if $count == 1 then "case" else "cases" end) + ", confirming continued active transmission.")
    )
  | if any(.report_history[]; .file_name == "2026-08-01_INSP_report.pdf") then . else .report_history += [history_item] end;

map(
  if .location_level == "health_zone" and .country == "DRC" and .province == "Ituri" and .location == "Rwampara" then active_update(11)
  elif .location_level == "health_zone" and .country == "DRC" and .province == "Ituri" and .location == "Nizi" then active_update(10)
  elif .location_level == "health_zone" and .country == "DRC" and .province == "Ituri" and .location == "Bunia" then active_update(9)
  elif .location_level == "health_zone" and .country == "DRC" and .province == "Ituri" and .location == "Lita" then active_update(5)
  elif .location_level == "health_zone" and .country == "DRC" and .province == "Ituri" and .location == "Mongbwalu" then active_update(5)
  elif .location_level == "health_zone" and .country == "DRC" and .province == "Ituri" and .location == "Mangala" then active_update(3)
  elif .location_level == "health_zone" and .country == "DRC" and .province == "Ituri" and .location == "Nia Nia" then active_update(2)
  elif .location_level == "health_zone" and .country == "DRC" and .province == "Ituri" and .location == "Damas" then active_update(1)
  elif .location_level == "health_zone" and .country == "DRC" and .province == "Ituri" and .location == "Drodro" then active_update(1)
  elif .location_level == "health_zone" and .country == "DRC" and .province == "Ituri" and .location == "Komanda" then active_update(1)
  elif .location_level == "health_zone" and .country == "DRC" and .province == "Ituri" and .location == "Mambasa" then active_update(1)
  elif .location_level == "health_zone" and .country == "DRC" and .province == "North Kivu" and .location == "Katwa" then active_update(12)
  elif .location_level == "health_zone" and .country == "DRC" and .province == "North Kivu" and .location == "Butembo" then active_update(5)
  elif .location_level == "health_zone" and .country == "DRC" and .province == "North Kivu" and .location == "Beni" then active_update(4)
  elif .location_level == "health_zone" and .country == "DRC" and .province == "North Kivu" and .location == "Musienene" then active_update(1)
  elif .location_level == "health_zone" and .country == "DRC" and .province == "Haut-Uélé" and .location == "Pawa" then active_update(2)
  elif .location_level == "health_zone" and .country == "DRC" and .province == "Haut-Uélé" and .location == "Wamba" then active_update(1)
  elif .location_level == "province" and .country == "DRC" and .location == "Ituri" then
    .last_confirmed_case_date = "2026-07-31" | .status = "active"
    | .spread_description = "Ituri province in DRC remained the outbreak epicentre. In reporting cumulative through 2026-07-31, 49 new confirmed cases were reported across 11 already affected health zones, confirming continued active transmission; no new health zone was affected in the latest 24 hours."
    | if any(.report_history[]; .file_name == "2026-08-01_INSP_report.pdf") then . else .report_history += [history_item] end
  elif .location_level == "province" and .country == "DRC" and .location == "North Kivu" then
    .last_confirmed_case_date = "2026-07-31" | .status = "active"
    | .spread_description = "North Kivu province in DRC remained affected. In reporting cumulative through 2026-07-31, 22 new confirmed cases were reported in Katwa, Butembo, Beni and Musienene health zones, confirming continued active transmission; no new health zone was affected in the latest 24 hours."
    | if any(.report_history[]; .file_name == "2026-08-01_INSP_report.pdf") then . else .report_history += [history_item] end
  elif .location_level == "province" and .country == "DRC" and .location == "Haut-Uélé" then
    .last_confirmed_case_date = "2026-07-31" | .status = "active"
    | .spread_description = "Haut-Uélé province in DRC remained affected; its initial cases were imported or reclassified from Nia Nia Health Zone in Ituri. In reporting cumulative through 2026-07-31, three new confirmed cases were reported in Pawa and Wamba health zones, confirming continued active transmission; no new health zone was affected in the latest 24 hours."
    | if any(.report_history[]; .file_name == "2026-08-01_INSP_report.pdf") then . else .report_history += [history_item] end
  elif .location_level == "country" and .country == "DRC" and .location == "DRC" then
    .last_confirmed_case_date = "2026-07-31" | .status = "active"
    | .spread_description = "Laboratory testing confirmed Bundibugyo virus disease in DRC on 2026-05-14, and the country officially declared the outbreak on 2026-05-15. In reporting cumulative through 2026-07-31, 74 new confirmed cases in Ituri, North Kivu and Haut-Uélé showed continued active transmission in five affected provinces. No new health zone was affected in the latest 24 hours; Wanie-Rukula's attribution as Tshopo's fifth affected health zone remained pending harmonization."
    | if any(.report_history[]; .file_name == "2026-08-01_INSP_report.pdf") then . else .report_history += [history_item] end
  elif .location_level == "health_zone" and .country == "DRC" and .province == "South Kivu" and .location == "Miti-Murhesa" then
    .last_confirmed_case_date = "2026-06-10" | .status = "ended"
    | .spread_description = "Miti-Murhesa health zone in South Kivu, DRC, reported three confirmed Bundibugyo virus disease cases. It was already affected when first explicitly listed; no reliable first-case date was stated. The report explicitly anchored its latest confirmed case to 2026-06-10 and stated that 51–52 days had passed without a new confirmed case by 2026-08-01, beyond the 42-day threshold; the episode remained ended."
    | if any(.report_history[]; .file_name == "2026-08-01_INSP_report.pdf") then . else .report_history += [history_item] end
  elif .location_level == "province" and .country == "DRC" and .location == "South Kivu" then
    .last_confirmed_case_date = "2026-06-10" | .status = "ended"
    | .spread_description = "South Kivu province in DRC remained affected only in Miti-Murhesa health zone, with three cumulative confirmed cases. The report explicitly anchored the latest confirmed case to 2026-06-10 and stated that 51–52 days had passed without a new confirmed case by 2026-08-01, beyond the 42-day threshold; the provincial episode remained ended."
    | if any(.report_history[]; .file_name == "2026-08-01_INSP_report.pdf") then . else .report_history += [history_item] end
  else . end
)
