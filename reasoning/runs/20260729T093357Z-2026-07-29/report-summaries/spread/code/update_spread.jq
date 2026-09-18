def addhist($source; $date; $file):
  if any(.report_history[]?; .file_name == $file) then .
  else .report_history += [{"source": $source, "date_report": $date, "file_name": $file}]
  end;

def whohist: addhist("AfroWHO"; "2026-07-26"; "2026-07-26_afro_who_reports.pdf");
def insp26hist: addhist("INSP"; "2026-07-27"; "2026-07-26_INSP_report.pdf");
def insp27hist: addhist("INSP"; "2026-07-28"; "2026-07-27_INSP_report.pdf");

def setlast($date):
  .last_confirmed_case_date = $date
  | .status = "active"
  | .spread_description |= gsub(
      "The (most recent explicitly supported confirmed-case date is|latest confirmed case was dated) [0-9]{4}-[0-9]{2}-[0-9]{2}[^.]*\\.";
      "The most recent explicitly supported confirmed-case date is \($date)."
    );

map(
  if .location_level == "health_zone" and .location == "Pawa" and .province == "Haut-Uélé"
    then setlast("2026-07-26") | whohist
  elif .location_level == "health_zone" and .location == "Rungu" and .province == "Haut-Uélé"
    then .source += (if (.source | index("AfroWHO")) == null then ["AfroWHO"] else [] end)
      | .last_confirmed_case_date = "2026-07-24"
      | .status = "active"
      | .spread_description = "Rungu health zone in Haut-Uélé, DRC, was newly affected during the reporting period ending 2026-07-26. INSP first reported it as newly affected on 2026-07-23; WHO's geographic table dated its most recent confirmed case to 2026-07-24. The zone remained active."
      | whohist
  elif .location_level == "health_zone" and .location == "Adja" and .province == "Ituri"
    then setlast("2026-07-26") | whohist
  elif .location_level == "health_zone" and .location == "Aru" and .province == "Ituri"
    then setlast("2026-07-22") | whohist
  elif .location_level == "health_zone" and .location == "Aungba" and .province == "Ituri"
    then .last_confirmed_case_date = "2026-07-26"
      | .status = "active"
      | .spread_description = "Aungba health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease and was explicitly reported as newly affected on 2026-05-29. WHO's 2026-07-26 geographic table dated its most recent confirmed case to 2026-07-26, ending the preceding silent interval and returning the same, not-yet-closed episode to active status."
      | whohist
  elif .location_level == "health_zone" and .location == "Bambu" and .province == "Ituri"
    then setlast("2026-07-26") | whohist
  elif .location_level == "health_zone" and .location == "Bunia" and .province == "Ituri"
    then setlast("2026-07-27") | whohist | insp27hist
  elif .location_level == "health_zone" and .location == "Drodro" and .province == "Ituri"
    then setlast("2026-07-26") | whohist
  elif .location_level == "health_zone" and .location == "Fataki" and .province == "Ituri"
    then setlast("2026-07-24") | whohist
  elif .location_level == "health_zone" and .location == "Kilo" and .province == "Ituri"
    then setlast("2026-07-27") | whohist | insp27hist
  elif .location_level == "health_zone" and .location == "Komanda" and .province == "Ituri"
    then setlast("2026-07-27") | insp27hist
  elif .location_level == "health_zone" and .location == "Lita" and .province == "Ituri"
    then setlast("2026-07-27") | whohist | insp27hist
  elif .location_level == "health_zone" and .location == "Logo" and .province == "Ituri"
    then setlast("2026-07-24") | whohist
  elif .location_level == "health_zone" and .location == "Lolwa" and .province == "Ituri"
    then setlast("2026-07-24") | whohist
  elif .location_level == "health_zone" and .location == "Mahagi" and .province == "Ituri"
    then .last_confirmed_case_date = "2026-07-27"
      | .status = "active"
      | .spread_description = "Mahagi health zone in Ituri, DRC, was explicitly reported as newly affected in the 2026-07-19 WHO report. Its first confirmed case was dated 2026-07-15. Confirmed cases continued through 2026-07-27, and the zone remained active."
      | whohist | insp27hist
  elif .location_level == "health_zone" and .location == "Mandima" and .province == "Ituri"
    then setlast("2026-07-27") | whohist | insp27hist
  elif .location_level == "health_zone" and .location == "Mongbwalu" and .province == "Ituri"
    then setlast("2026-07-27") | whohist | insp27hist
  elif .location_level == "health_zone" and .location == "Nia Nia" and .province == "Ituri"
    then setlast("2026-07-27") | insp26hist | insp27hist
  elif .location_level == "health_zone" and .location == "Nizi" and .province == "Ituri"
    then setlast("2026-07-27") | whohist | insp27hist
  elif .location_level == "health_zone" and .location == "Nyankunde" and .province == "Ituri"
    then setlast("2026-07-24") | whohist
  elif .location_level == "health_zone" and .location == "Rimba" and .province == "Ituri"
    then setlast("2026-07-24") | whohist
  elif .location_level == "health_zone" and .location == "Rwampara" and .province == "Ituri"
    then setlast("2026-07-27") | whohist | insp27hist
  elif .location_level == "health_zone" and .location == "Tchomia" and .province == "Ituri"
    then setlast("2026-07-27") | whohist | insp27hist
  elif .location_level == "health_zone" and .location == "Beni" and .province == "North Kivu"
    then setlast("2026-07-27") | insp26hist | insp27hist
  elif .location_level == "health_zone" and .location == "Butembo" and .province == "North Kivu"
    then setlast("2026-07-27") | whohist | insp27hist
  elif .location_level == "health_zone" and .location == "Katwa" and .province == "North Kivu"
    then setlast("2026-07-27") | whohist | insp27hist
  elif .location_level == "health_zone" and .location == "Kyondo" and .province == "North Kivu"
    then setlast("2026-07-26") | insp26hist
  elif .location_level == "health_zone" and .location == "Masereka" and .province == "North Kivu"
    then setlast("2026-07-22") | whohist
  elif .location_level == "health_zone" and .location == "Musienene" and .province == "North Kivu"
    then setlast("2026-07-27") | whohist | insp27hist
  elif .location_level == "province" and .location == "Ituri" and .country == "DRC"
    then .last_confirmed_case_date = "2026-07-27"
      | .status = "active"
      | .spread_description = "Ituri province in DRC remained the outbreak epicentre among five affected provinces, with confirmed cases reported on 2026-07-27."
      | whohist | insp27hist
  elif .location_level == "province" and .location == "North Kivu" and .country == "DRC"
    then .last_confirmed_case_date = "2026-07-27"
      | .status = "active"
      | .spread_description = "North Kivu province in DRC remained affected with active transmission and confirmed cases reported on 2026-07-27."
      | whohist | insp27hist
  elif .location_level == "province" and .location == "Haut-Uélé" and .country == "DRC"
    then .last_confirmed_case_date = "2026-07-26"
      | .status = "active"
      | .spread_description = "Haut-Uélé province in DRC remained affected; its initial cases were imported or reclassified from Nia Nia Health Zone in Ituri, and the latest confirmed case was reported in Pawa on 2026-07-26."
      | whohist
  elif .location_level == "country" and .location == "DRC"
    then .last_confirmed_case_date = "2026-07-27"
      | .status = "active"
      | .spread_description = "Laboratory testing confirmed Bundibugyo virus disease in DRC on 2026-05-14, and the country officially declared the outbreak on 2026-05-15. By 2026-07-27, active transmission involved five provinces and 48 health zones."
      | whohist | insp27hist
  elif .location_level == "country" and .location == "Uganda"
    then .spread_description = "Uganda confirmed its first imported case from DRC on 2026-05-15. The latest confirmed case, a truck driver travelling on the DRC–Uganda international route, was dated 2026-06-21. The last patient was discharged on 2026-07-16, and Uganda was on Day 10 of the 42-day end-of-outbreak countdown as of 2026-07-26; the episode remained silent, not ended."
      | whohist
  elif .location_level == "country" and .location == "France"
    then .spread_description = "France notified WHO on 2026-06-24 of one imported laboratory-confirmed case in a physician returning from Ituri, DRC. As of 2026-07-26, no secondary transmission had been detected and all five flight contacts had completed 21-day follow-up; the episode remained silent, not ended."
      | whohist
  elif .location_level == "province" and .location == "Kampala" and .country == "Uganda"
    then .spread_description = "Kampala, Uganda, reported imported and linked confirmed cases. The first was confirmed on 2026-05-15 and the latest confirmed case was dated 2026-06-21. By 2026-07-26, 35 days had passed without another confirmed case, so the location remained silent rather than ended."
      | whohist
  else .
  end
)
| . + [{
  "source": ["AfroWHO", "INSP"],
  "report_history": [
    {
      "source": "AfroWHO",
      "date_report": "2026-07-26",
      "file_name": "2026-07-26_afro_who_reports.pdf"
    },
    {
      "source": "INSP",
      "date_report": "2026-07-27",
      "file_name": "2026-07-26_INSP_report.pdf"
    }
  ],
  "location": "Kalunguta",
  "location_level": "health_zone",
  "country": "DRC",
  "province": "North Kivu",
  "first_case_date": "2026-07-26",
  "last_confirmed_case_date": "2026-07-26",
  "status": "active",
  "spread_pathway": null,
  "spread_description": "Kalunguta health zone in North Kivu, DRC, reported a new confirmed case on 2026-07-26 after its previous outbreak episode had ended. This is a fresh re-introduction; the report did not state how the virus reached the zone."
}]
