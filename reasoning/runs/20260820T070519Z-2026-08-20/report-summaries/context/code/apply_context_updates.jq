def history_item:
  {
    source: "AfricaCDC",
    date_report: "2026-08-17",
    file_name: "2026-08-16_bundibugyo_sitrep.pdf"
  };

def append_history:
  if any(.report_history[]; .file_name == history_item.file_name) then .
  else .report_history += [history_item]
  end;

map(
  if .category == "surveillance_data_quality" and .location == "Democratic Republic of the Congo" and (.context_description | startswith("Informal border crossings and weak alert management at points of entry remain significant detection gaps")) then
    .context_description += " On 16 August 2026, Africa CDC reported that point-of-entry/control functionality was still constrained by payment delays and logistics bottlenecks: Tshopo had only 35.0% activation and only one of 11 strategic sites in Ituri was operating continuously, limiting surveillance along mobility routes."
    | append_history
  elif .category == "health_system" and .location == "Ituri Province" and (.context_description | startswith("Isolation beds for suspected cases are close to saturation")) then
    .context_description += " Africa CDC reported on 16 August that, although overall Ituri treatment-bed occupancy was 58.2%, selected CTE sites remained saturated, indicating uneven local capacity strain."
    | append_history
  elif .category == "surveillance_data_quality" and .location == "Democratic Republic of the Congo" and (.context_description | startswith("Africa CDC identifies weak alert escalation and incomplete contact listing")) then
    .context_description += " Africa CDC reported on 16 August that daily contact follow-up was 82.2%, below its 85% operational threshold; performance was weaker in North Kivu, and reporting gaps persisted in affected provinces, including no data transmission from South Kivu."
    | append_history
  elif .category == "surveillance_data_quality" and .location == "South Kivu Province" and (.context_description | startswith("Reporting gaps leave South Kivu intermittently unmonitored")) then
    .context_description += " South Kivu did not transmit surveillance data for 16 August, so current provincial alert performance could not be assessed (Africa CDC report published 17 August)."
    | append_history
  else .
  end
)
