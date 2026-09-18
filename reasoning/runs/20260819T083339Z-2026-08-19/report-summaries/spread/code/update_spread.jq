def add_source($source):
  .source |= if index($source) then . else . + [$source] end;
def add_history($source; $date; $file):
  .report_history |= if any(.[]; .file_name == $file) then . else . + [{source: $source, date_report: $date, file_name: $file}] end;
def append_description($text):
  .spread_description = (.spread_description + " " + $text);
def is_location($location; $level; $country; $province):
  .location == $location and .location_level == $level and .country == $country and .province == $province;
def afro_update($location; $level; $country; $province; $text):
  if is_location($location; $level; $country; $province) then
    add_source("AfroWHO") | add_history("AfroWHO"; null; "2026-08-16_afro_who_reports.pdf") | append_description($text)
  else . end;
def afro_date_update($location; $province; $text):
  if is_location($location; "province"; "DRC"; $province) then
    .last_confirmed_case_date = "2026-08-16" |
    add_history("AfroWHO"; null; "2026-08-16_afro_who_reports.pdf") |
    append_description($text)
  else . end;

map(
  if is_location("Bas-Uélé"; "province"; "DRC"; "Bas-Uélé") then
    add_source("AfricaCDC") |
    add_history("AfricaCDC"; "2026-08-13"; "2026-08-12_bundibugyo_sitrep.pdf") |
    append_description("Africa CDC's Executive Situation Brief 87 (reporting date 12 August 2026; published 13 August) independently identifies Bas-Uélé as newly affected, reporting one new confirmed case in the province and a 100% case-fatality ratio based on its one confirmed case and one death; it does not provide a more precise onset or confirmation date than the already recorded information.")
  else . end
) |
map(
  if is_location("DRC"; "country"; "DRC"; null) then
    .last_confirmed_case_date = "2026-08-16" |
    add_history("AfroWHO"; null; "2026-08-16_afro_who_reports.pdf") |
    append_description("WHO's Weekly External Situation Report 14, with data as of 16 August 2026, reports 5,021 confirmed cases and 2,378 confirmed deaths across 55 health zones in six provinces; 76 of 404 samples tested that day across Ituri, North Kivu, Haut-Uélé and Tshopo were positive, advancing the country's most recent confirmed case date to 16 August 2026.")
  else . end
) |
map(afro_date_update("Ituri"; "Ituri"; "WHO's Weekly External Situation Report 14, with data as of 16 August 2026, reports continued concentrated transmission in Ituri, including 63 positive samples on 16 August; the province remains active and its most recent confirmed case date advances to 16 August 2026.")) |
map(afro_date_update("North Kivu"; "North Kivu"; "WHO's Weekly External Situation Report 14, with data as of 16 August 2026, reports positive samples from North Kivu on 16 August; the province remains active and its most recent confirmed case date advances to 16 August 2026.")) |
map(afro_date_update("Haut-Uélé"; "Haut-Uélé"; "WHO's Weekly External Situation Report 14, with data as of 16 August 2026, reports positive samples from Haut-Uélé on 16 August; the province remains active and its most recent confirmed case date advances to 16 August 2026.")) |
map(afro_date_update("Tshopo"; "Tshopo"; "WHO's Weekly External Situation Report 14, with data as of 16 August 2026, reports positive samples from Tshopo on 16 August; the province remains active and its most recent confirmed case date advances to 16 August 2026.")) |
map(afro_update("Bas-Uélé"; "province"; "DRC"; "Bas-Uélé"; "WHO's Weekly External Situation Report 14, with data as of 16 August 2026, independently reports that detection of a confirmed case and death in Bas-Uélé extended the outbreak to a sixth province; it does not provide a more precise first-case or last-confirmed-case date.")) |
map(afro_update("Buta"; "health_zone"; "DRC"; "Bas-Uélé"; "WHO's Weekly External Situation Report 14, with data as of 16 August 2026, identifies Buta health zone in Bas-Uélé as one of the latest affected health zones and among seven zones reporting confirmed cases for the first time since the outbreak began; it does not provide a more precise case date or pathway.")) |
map(afro_update("Tshopo"; "health_zone"; "DRC"; "Tshopo"; "WHO's Weekly External Situation Report 14, with data as of 16 August 2026, identifies Tshopo health zone as one of the latest affected health zones and among seven zones reporting confirmed cases for the first time since the outbreak began; it does not provide a more precise case date or pathway.")) |
map(afro_update("Gombari"; "health_zone"; "DRC"; "Haut-Uélé"; "WHO's Weekly External Situation Report 14, with data as of 16 August 2026, lists Gombari among seven health zones reporting confirmed cases for the first time since the outbreak began; it does not provide a more precise case date or pathway.")) |
map(afro_update("Bafwasende"; "health_zone"; "DRC"; "Tshopo"; "WHO's Weekly External Situation Report 14, with data as of 16 August 2026, lists Bafwasende among seven health zones reporting confirmed cases for the first time since the outbreak began; it does not provide a more precise case date or pathway.")) |
map(afro_update("Kabondo"; "health_zone"; "DRC"; "Tshopo"; "WHO's Weekly External Situation Report 14, with data as of 16 August 2026, lists Kabondo among seven health zones reporting confirmed cases for the first time since the outbreak began; it does not provide a more precise case date or pathway.")) |
map(
  if is_location("France"; "country"; "France"; null) then
    .status = "ended" |
    add_history("AfroWHO"; null; "2026-08-16_afro_who_reports.pdf") |
    append_description("WHO's Weekly External Situation Report 14, with data as of 16 August 2026, reports no new confirmed case in France for 43 consecutive days since the imported patient was discharged on 4 July 2026; no secondary transmission was detected and all five flight contacts completed follow-up without symptoms. This exceeds the 42-day threshold, so the episode is ended.")
  else . end
) |
map(
  if is_location("Adja"; "health_zone"; "DRC"; "Ituri") then
    .status = "silent" |
    add_history("AfroWHO"; null; "2026-08-16_afro_who_reports.pdf") |
    append_description("WHO's Weekly External Situation Report 14, with data as of 16 August 2026, names Adja among health zones with no new confirmed case during 27 July–16 August; the location is therefore silent, not ended.")
  else . end
) |
map(
  if is_location("Ariwara"; "health_zone"; "DRC"; "Ituri") then
    .status = "silent" |
    add_history("AfroWHO"; null; "2026-08-16_afro_who_reports.pdf") |
    append_description("WHO's Weekly External Situation Report 14, with data as of 16 August 2026, names Ariwara among health zones with no new confirmed case during 27 July–16 August; the location is therefore silent, not ended.")
  else . end
) |
map(
  if is_location("Boga"; "health_zone"; "DRC"; "Ituri") then
    .status = "silent" |
    add_history("AfroWHO"; null; "2026-08-16_afro_who_reports.pdf") |
    append_description("WHO's Weekly External Situation Report 14, with data as of 16 August 2026, names Boga among health zones with no new confirmed case during 27 July–16 August; the location is therefore silent, not ended.")
  else . end
) |
map(
  if is_location("Kambala"; "health_zone"; "DRC"; "Ituri") then
    .status = "ended" |
    add_history("AfroWHO"; null; "2026-08-16_afro_who_reports.pdf") |
    append_description("WHO's Weekly External Situation Report 14, with data as of 16 August 2026, names Kambala among health zones with no new confirmed case during 27 July–16 August. Its recorded last confirmed case date of 30 June 2026 is now more than 42 days earlier, so the episode is ended.")
  else . end
) |
map(
  if is_location("Rungu"; "health_zone"; "DRC"; "Haut-Uélé") then
    .status = "silent" |
    add_history("AfroWHO"; null; "2026-08-16_afro_who_reports.pdf") |
    append_description("WHO's Weekly External Situation Report 14, with data as of 16 August 2026, names Rungu among health zones with no new confirmed case during 27 July–16 August; the location is therefore silent, not ended.")
  else . end
)
