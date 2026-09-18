def same_location($e):
  .location == $e.location and
  .location_level == $e.location_level and
  .country == $e.country and
  .province == $e.province;

def history($e): {
  source: "INSP",
  date_report: $e.date_report,
  file_name: $e.file_name
};

def revise($e):
  .last_confirmed_case_date = $e.last_confirmed_case_date |
  .status = "active" |
  .spread_description = ((.spread_description // "") + " " + $e.note) |
  if any(.report_history[]; .file_name == $e.file_name) then .
  else .report_history += [history($e)]
  end;

def apply_events($events):
  map(. as $row | reduce $events[] as $e ($row; if same_location($e) then revise($e) else . end));

def event($location; $level; $country; $province; $date_report; $file_name; $last; $note): {
  location: $location,
  location_level: $level,
  country: $country,
  province: $province,
  date_report: $date_report,
  file_name: $file_name,
  last_confirmed_case_date: $last,
  note: $note
};

def events_26: [
  event("DRC"; "country"; "DRC"; null; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104, for the reporting day of 26 August 2026 (published 27 August), records 81 new confirmed Ebola cases nationally; the most recent confirmed case date advances to 26 August 2026 and the outbreak remains active."),
  event("Ituri"; "province"; "DRC"; "Ituri"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records 52 new confirmed Ebola cases in Ituri on 26 August 2026; the province remains active."),
  event("North Kivu"; "province"; "DRC"; "North Kivu"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records 22 new confirmed Ebola cases in North Kivu on 26 August 2026; the province remains active."),
  event("Haut-Uélé"; "province"; "DRC"; "Haut-Uélé"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records five new confirmed Ebola cases in Haut-Uélé on 26 August 2026; the province remains active."),
  event("Tshopo"; "province"; "DRC"; "Tshopo"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records two new confirmed Ebola cases in Tshopo on 26 August 2026; the province remains active."),
  event("Bambu"; "health_zone"; "DRC"; "Ituri"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records one new confirmed Ebola case in this health zone on 26 August 2026; it remains active."),
  event("Bunia"; "health_zone"; "DRC"; "Ituri"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records 19 new confirmed Ebola cases in this health zone on 26 August 2026; it remains active."),
  event("Komanda"; "health_zone"; "DRC"; "Ituri"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records four new confirmed Ebola cases in this health zone on 26 August 2026; it remains active."),
  event("Mandima"; "health_zone"; "DRC"; "Ituri"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records one new confirmed Ebola case in this health zone on 26 August 2026; it remains active."),
  event("Mangala"; "health_zone"; "DRC"; "Ituri"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records nine new confirmed Ebola cases in this health zone on 26 August 2026; it remains active."),
  event("Mongbwalu"; "health_zone"; "DRC"; "Ituri"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records one new confirmed Ebola case in this health zone on 26 August 2026; it remains active."),
  event("Nizi"; "health_zone"; "DRC"; "Ituri"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records eight new confirmed Ebola cases in this health zone on 26 August 2026; it remains active."),
  event("Rwampara"; "health_zone"; "DRC"; "Ituri"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records nine new confirmed Ebola cases in this health zone on 26 August 2026; it remains active."),
  event("Beni"; "health_zone"; "DRC"; "North Kivu"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records four new confirmed Ebola cases in this health zone on 26 August 2026; it remains active."),
  event("Butembo"; "health_zone"; "DRC"; "North Kivu"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records six new confirmed Ebola cases in this health zone on 26 August 2026; it remains active."),
  event("Katwa"; "health_zone"; "DRC"; "North Kivu"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records eight new confirmed Ebola cases in this health zone on 26 August 2026; it remains active."),
  event("Musienene"; "health_zone"; "DRC"; "North Kivu"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records two new confirmed Ebola cases in this health zone on 26 August 2026; it remains active."),
  event("Isiro"; "health_zone"; "DRC"; "Haut-Uélé"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records four new confirmed Ebola cases in this health zone on 26 August 2026; it remains active."),
  event("Wamba"; "health_zone"; "DRC"; "Haut-Uélé"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records one new confirmed Ebola case in this health zone on 26 August 2026; it remains active."),
  event("Makiso-Kisangani"; "health_zone"; "DRC"; "Tshopo"; "2026-08-27"; "2026-08-26_INSP_report.pdf"; "2026-08-26"; "INSP SitRep N°104 records two new confirmed Ebola cases in this health zone on 26 August 2026; it remains active.")
];

def events_27: [
  event("DRC"; "country"; "DRC"; null; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105, for the reporting day of 27 August 2026 (published 28 August), records 69 new confirmed Ebola cases nationally; the most recent confirmed case date advances to 27 August 2026 and the outbreak remains active."),
  event("Ituri"; "province"; "DRC"; "Ituri"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records 43 new confirmed Ebola cases in Ituri on 27 August 2026; the province remains active."),
  event("North Kivu"; "province"; "DRC"; "North Kivu"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records 13 new confirmed Ebola cases in North Kivu on 27 August 2026; the province remains active."),
  event("Haut-Uélé"; "province"; "DRC"; "Haut-Uélé"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records 11 new confirmed Ebola cases in Haut-Uélé on 27 August 2026; the province remains active."),
  event("Tshopo"; "province"; "DRC"; "Tshopo"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records two new confirmed Ebola cases in Tshopo on 27 August 2026; the province remains active."),
  event("Bambu"; "health_zone"; "DRC"; "Ituri"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records seven new confirmed Ebola cases in this health zone on 27 August 2026; it remains active."),
  event("Bunia"; "health_zone"; "DRC"; "Ituri"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records 11 new confirmed Ebola cases in this health zone on 27 August 2026; it remains active."),
  event("Fataki"; "health_zone"; "DRC"; "Ituri"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records one new confirmed Ebola case in this health zone on 27 August 2026; it remains active."),
  event("Gety"; "health_zone"; "DRC"; "Ituri"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105's table labels this health zone ‘Gethy’ and records one new confirmed Ebola case on 27 August 2026; it remains active."),
  event("Komanda"; "health_zone"; "DRC"; "Ituri"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records four new confirmed Ebola cases in this health zone on 27 August 2026; it remains active."),
  event("Lita"; "health_zone"; "DRC"; "Ituri"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records four new confirmed Ebola cases in this health zone on 27 August 2026; it remains active."),
  event("Mangala"; "health_zone"; "DRC"; "Ituri"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records one new confirmed Ebola case in this health zone on 27 August 2026; it remains active."),
  event("Nia-Nia"; "health_zone"; "DRC"; "Ituri"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records four new confirmed Ebola cases in this health zone on 27 August 2026; it remains active."),
  event("Nizi"; "health_zone"; "DRC"; "Ituri"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records four new confirmed Ebola cases in this health zone on 27 August 2026; it remains active."),
  event("Rwampara"; "health_zone"; "DRC"; "Ituri"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records five new confirmed Ebola cases in this health zone on 27 August 2026; it remains active."),
  event("Tchomia"; "health_zone"; "DRC"; "Ituri"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records one new confirmed Ebola case in this health zone on 27 August 2026; it remains active."),
  event("Beni"; "health_zone"; "DRC"; "North Kivu"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records four new confirmed Ebola cases in this health zone on 27 August 2026; it remains active."),
  event("Butembo"; "health_zone"; "DRC"; "North Kivu"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records three new confirmed Ebola cases in this health zone on 27 August 2026; it remains active."),
  event("Katwa"; "health_zone"; "DRC"; "North Kivu"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records five new confirmed Ebola cases in this health zone on 27 August 2026; it remains active."),
  event("Masereka"; "health_zone"; "DRC"; "North Kivu"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records one new confirmed Ebola case in this health zone on 27 August 2026; it remains active."),
  event("Isiro"; "health_zone"; "DRC"; "Haut-Uélé"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records one new confirmed Ebola case in this health zone on 27 August 2026; it remains active."),
  event("Pawa"; "health_zone"; "DRC"; "Haut-Uélé"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records four new confirmed Ebola cases in this health zone on 27 August 2026; it remains active."),
  event("Wamba"; "health_zone"; "DRC"; "Haut-Uélé"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records six new confirmed Ebola cases in this health zone on 27 August 2026; it remains active."),
  event("Bafwasende"; "health_zone"; "DRC"; "Tshopo"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records one new confirmed Ebola case in this health zone on 27 August 2026; it remains active."),
  event("Makiso-Kisangani"; "health_zone"; "DRC"; "Tshopo"; "2026-08-28"; "2026-08-27_INSP_report.pdf"; "2026-08-27"; "INSP SitRep N°105 records one new confirmed Ebola case in this health zone on 27 August 2026; it remains active.")
];

apply_events(events_26) | apply_events(events_27) + [
  {
    source: ["INSP"],
    report_history: [{source: "INSP", date_report: "2026-08-27", file_name: "2026-08-26_INSP_report.pdf"}],
    location: "Biena",
    location_level: "health_zone",
    country: "DRC",
    province: "North Kivu",
    first_case_date: null,
    last_confirmed_case_date: "2026-08-26",
    status: "active",
    spread_pathway: null,
    spread_description: "Health zone in North Kivu Province, DRC, newly affected during the 24 hours ending 26 August 2026. INSP reported one new confirmed Ebola case and one community death; the report does not state an exact first-case date or the pathway by which infection arrived."
  },
  {
    source: ["INSP"],
    report_history: [{source: "INSP", date_report: "2026-08-27", file_name: "2026-08-26_INSP_report.pdf"}],
    location: "Manguredjipa",
    location_level: "health_zone",
    country: "DRC",
    province: "North Kivu",
    first_case_date: null,
    last_confirmed_case_date: "2026-08-26",
    status: "active",
    spread_pathway: null,
    spread_description: "Health zone in North Kivu Province, DRC, newly affected during the 24 hours ending 26 August 2026. INSP reported one new confirmed Ebola case; the report does not state an exact first-case date or the pathway by which infection arrived."
  }
]
