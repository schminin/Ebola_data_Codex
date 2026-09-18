def history_item:
  {source: "INSP", date_report: "2026-09-05", file_name: "2026-09-04_INSP_report.pdf"};
def add_history:
  if ([.report_history[]? | .file_name] | index("2026-09-04_INSP_report.pdf")) then .
  else .report_history += [history_item]
  end;
def add_source:
  .source |= (if index("INSP") then . else . + ["INSP"] end);
def case_word($n): if $n == 1 then "case" else "cases" end;
def update_description($n):
  .spread_description +=
    (" INSP SitRep No. 113 (reporting date 2026-09-04; published 2026-09-05) records "
     + ($n|tostring) + " new confirmed Ebola " + case_word($n)
     + " in this location during the preceding 24 hours. Its most recent confirmed case date advances to 2026-09-04; the outbreak is active.");
def health_key: .location_level + "|" + (.province // "") + "|" + .location;
def health_cases:
  {
    "health_zone|Ituri|Bambu": 1,
    "health_zone|Ituri|Bunia": 16,
    "health_zone|Ituri|Drodro": 1,
    "health_zone|Ituri|Komanda": 6,
    "health_zone|Ituri|Lita": 3,
    "health_zone|Ituri|Logo": 1,
    "health_zone|Ituri|Lolwa": 3,
    "health_zone|Ituri|Mandima": 2,
    "health_zone|Ituri|Mangala": 9,
    "health_zone|Ituri|Mongbwalu": 1,
    "health_zone|Ituri|Nizi": 5,
    "health_zone|Ituri|Rwampara": 5,
    "health_zone|North Kivu|Beni": 1,
    "health_zone|North Kivu|Biena": 1,
    "health_zone|North Kivu|Butembo": 4,
    "health_zone|North Kivu|Katwa": 13,
    "health_zone|North Kivu|Kyondo": 1,
    "health_zone|North Kivu|Lubero": 1,
    "health_zone|North Kivu|Manguredjipa": 1,
    "health_zone|North Kivu|Musienene": 7,
    "health_zone|North Kivu|Vuhovi": 1,
    "health_zone|Haut-Uélé|Isiro": 1,
    "health_zone|Haut-Uélé|Pawa": 1
  };
def province_cases:
  {"Ituri": 53, "North Kivu": 31, "Haut-Uélé": 2};
map(
  if .location_level == "country" and .location == "DRC" and .country == "DRC" then
    .last_confirmed_case_date = "2026-09-04"
    | .status = "active"
    | update_description(86)
    | add_source | add_history
  elif .location_level == "province" and (.location as $l | province_cases[$l] != null) then
    (.location as $l | province_cases[$l]) as $n
    | .last_confirmed_case_date = "2026-09-04"
    | .status = "active"
    | update_description($n)
    | add_source | add_history
  elif .location_level == "health_zone" and .status != "ended" and (health_cases[health_key] != null) then
    (health_cases[health_key]) as $n
    | .last_confirmed_case_date = "2026-09-04"
    | .status = "active"
    | update_description($n)
    | add_source | add_history
  else .
  end
)
| . + [
    {
      source: ["INSP"],
      report_history: [history_item],
      location: "Kayna",
      location_level: "health_zone",
      country: "DRC",
      province: "North Kivu",
      first_case_date: "2026-09-04",
      last_confirmed_case_date: "2026-09-04",
      status: "active",
      spread_pathway: null,
      spread_description: "Newly affected health zone in North Kivu Province, DRC. INSP SitRep No. 113 reports that Kayna became affected during the 24 hours ending 2026-09-04 and records 1 new confirmed Ebola case, taking North Kivu to 16 affected health zones. The report does not state how the disease reached Kayna."
    }
  ]
