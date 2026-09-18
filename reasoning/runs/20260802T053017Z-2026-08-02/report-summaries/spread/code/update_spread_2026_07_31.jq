def history:
  {source: "INSP", date_report: "2026-08-01", file_name: "2026-07-31_INSP_report.pdf"};

def update_entry($description):
  .last_confirmed_case_date = "2026-07-31"
  | .status = "active"
  | .spread_description = $description
  | if any(.report_history[]; .file_name == "2026-07-31_INSP_report.pdf")
    then .
    else .report_history += [history]
    end;

map(
  if .location == "Bunia" and .location_level == "health_zone" and .province == "Ituri" then
    update_entry("Bunia health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. It was already affected when first explicitly listed; no reliable first-case date was stated. On 2026-07-31, the report recorded 16 new confirmed cases, establishing that the zone remained active.")
  elif .location == "Nizi" and .location_level == "health_zone" and .province == "Ituri" then
    update_entry("Nizi health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. It was already affected when first explicitly listed; no reliable first-case date was stated. On 2026-07-31, the report recorded 10 new confirmed cases, establishing that the zone remained active.")
  elif .location == "Fataki" and .location_level == "health_zone" and .province == "Ituri" then
    update_entry("Fataki health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. It was explicitly reported as newly affected on 2026-06-16. On 2026-07-31, the report recorded 8 new confirmed cases, establishing that the zone remained active.")
  elif .location == "Rwampara" and .location_level == "health_zone" and .province == "Ituri" then
    update_entry("Rwampara health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. It was already affected when first explicitly listed; no reliable first-case date was stated. On 2026-07-31, the report recorded 6 new confirmed cases, establishing that the zone remained active.")
  elif .location == "Nia Nia" and .location_level == "health_zone" and .province == "Ituri" then
    update_entry("Nia Nia health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. On 2026-07-31, the report recorded 6 new confirmed cases, establishing that the zone remained active.")
  elif .location == "Mongbwalu" and .location_level == "health_zone" and .province == "Ituri" then
    update_entry("Mongbwalu health zone in Ituri, DRC, was the outbreak's initially affected health zone. No reliable first-case date was stated. On 2026-07-31, the report recorded 4 new confirmed cases, establishing that the zone remained active.")
  elif .location == "Lita" and .location_level == "health_zone" and .province == "Ituri" then
    update_entry("Lita health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. On 2026-07-31, the report recorded 1 new confirmed case, establishing that the zone remained active.")
  elif .location == "Mangala" and .location_level == "health_zone" and .province == "Ituri" then
    update_entry("Mangala health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. On 2026-07-31, the report recorded 1 new confirmed case, establishing that the zone remained active.")
  elif .location == "Nyankunde" and .location_level == "health_zone" and .province == "Ituri" then
    update_entry("Nyankunde health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. It was already affected when first explicitly listed in 2026-05-18 reporting; no reliable first-case date was stated. On 2026-07-31, the report recorded 1 new confirmed case, establishing that the zone remained active.")
  elif .location == "Beni" and .location_level == "health_zone" and .province == "North Kivu" then
    update_entry("Beni health zone in North Kivu, DRC, reported confirmed Bundibugyo virus disease. It was already affected when first explicitly listed in 2026-05-29 reporting; no reliable first-case date was stated. On 2026-07-31, the report recorded 7 new confirmed cases, establishing that the zone remained active.")
  elif .location == "Katwa" and .location_level == "health_zone" and .province == "North Kivu" then
    update_entry("Katwa health zone in North Kivu, DRC, reported confirmed Bundibugyo virus disease. It was already affected when first explicitly listed; no reliable first-case date was stated. On 2026-07-31, the report recorded 2 new confirmed cases, establishing that the zone remained active.")
  elif .location == "Butembo" and .location_level == "health_zone" and .province == "North Kivu" then
    update_entry("Butembo health zone in North Kivu, DRC, reported confirmed Bundibugyo virus disease. It was already affected when first explicitly listed; no reliable first-case date was stated. On 2026-07-31, the report recorded 1 new confirmed case, establishing that the zone remained active.")
  elif .location == "Kalunguta" and .location_level == "health_zone" and .province == "North Kivu" and .status == "active" then
    update_entry("Kalunguta health zone in North Kivu, DRC, reported a fresh re-introduction on 2026-07-26 after its previous outbreak episode had ended. The report recorded 1 new confirmed case on 2026-07-31, so the new episode remained active; no introduction pathway was stated.")
  elif .location == "Musienene" and .location_level == "health_zone" and .province == "North Kivu" then
    update_entry("Musienene health zone in North Kivu, DRC, reported confirmed Bundibugyo virus disease. On 2026-07-31, the report recorded 1 new confirmed case, establishing that the zone remained active.")
  elif .location == "Isiro" and .location_level == "health_zone" and .province == "Haut-Uélé" then
    update_entry("Isiro health zone in Haut-Uélé, DRC, reported confirmed Bundibugyo virus disease. On 2026-07-31, the report recorded 3 new confirmed cases, establishing that the zone remained active.")
  elif .location == "Pawa" and .location_level == "health_zone" and .province == "Haut-Uélé" then
    update_entry("Pawa health zone in Haut-Uélé, DRC, reported confirmed Bundibugyo virus disease. It was explicitly reported as newly affected on 2026-07-13. On 2026-07-31, the report recorded 1 new confirmed case, establishing that the zone remained active.")
  elif .location == "Ituri" and .location_level == "province" then
    update_entry("Ituri province in DRC remained the outbreak epicentre among five affected provinces. The report recorded 53 new confirmed cases on 2026-07-31 across nine already-affected health zones, so provincial transmission remained active.")
  elif .location == "North Kivu" and .location_level == "province" then
    update_entry("North Kivu province in DRC remained affected. The report recorded 12 new confirmed cases on 2026-07-31 in Beni, Katwa, Butembo, Kalunguta, and Musienene health zones, so provincial transmission remained active.")
  elif .location == "Haut-Uélé" and .location_level == "province" then
    update_entry("Haut-Uélé province in DRC remained affected; its initial cases were imported or reclassified from Nia Nia Health Zone in Ituri. The report recorded 4 new confirmed cases on 2026-07-31 in Isiro and Pawa, so provincial transmission remained active.")
  elif .location == "DRC" and .location_level == "country" then
    update_entry("Laboratory testing confirmed Bundibugyo virus disease in DRC on 2026-05-14, and the country officially declared the outbreak on 2026-05-15. On 2026-07-31, 69 new confirmed cases showed continued active transmission in five provinces. The official total remained 49 affected health zones, while Wanie-Rukula's attribution as a fifth affected Tshopo health zone awaited harmonization.")
  else .
  end
)
