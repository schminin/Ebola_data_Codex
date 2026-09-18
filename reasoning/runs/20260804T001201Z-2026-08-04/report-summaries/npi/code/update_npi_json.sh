#!/bin/sh
set -eu

summary=/work/data/npi-summaries/npi_summary.json
screened=/work/data/npi-summaries/screened_reports.json
summary_tmp=$(mktemp /work/data/npi-summaries/.npi_summary.XXXXXX)
screened_tmp=$(mktemp /work/data/npi-summaries/.screened_reports.XXXXXX)
trap 'rm -f "$summary_tmp" "$screened_tmp"' EXIT HUP INT TERM

jq '
  def add_history($i):
    if any(.[$i].report_history[]; .file_name == "2026-08-02_INSP_report.pdf") then .
    else .[$i].report_history += [{
      "source": "INSP",
      "date_report": "2026-08-03",
      "file_name": "2026-08-02_INSP_report.pdf"
    }]
    end;

  .[0].npi_description = "DRC response teams carried out alert management and investigations, active case finding, retrospective reviews of cases and community deaths, contact listing and follow-up, mortality surveillance, and community-based and cross-border surveillance across affected and at-risk areas. On 2 August, teams saw 14,466 of 18,276 contacts under follow-up nationally (79.2%); all 55 contacts under follow-up in South Kivu were seen, including 41 staying in designated accommodation." |
  add_history(0) |
  .[1].npi_description = "DRC operated points of entry and points of control in affected provinces, screening travellers for Ebola symptoms, directing handwashing, providing prevention messages, detecting alerts, and referring validated alerts. On 2 August, 253,043 travellers passed through reporting sites in Ituri, North Kivu and South Kivu; 98.0% were screened, 97.6% washed their hands, and 98.9% received information. In Ituri, one deceased traveller was intercepted and swabbed." |
  add_history(1) |
  .[2].npi_description = "Suspected and confirmed Ebola cases in DRC were isolated in treatment or transit facilities, while standardized treatment and isolation capacity was established and expanded in affected health zones, including Bunia, Rwampara, Bambu, and Kasenyi. At the end of 2 August, 707 patients were in isolation across Ituri, North Kivu, Haut-Uele, Tshopo and South Kivu; South Kivu was isolating 20 suspected cases at Lwiro, the University Clinics of Bukavu and Katana." |
  add_history(2) |
  .[3].npi_description = "DRC decentralized diagnostic testing through mobile and point-of-care laboratory capacity, including deployments to Bunia, Mongbwalu, Mahagi, and additional health zones, alongside expanded PCR and GeneXpert testing. Diagnostic testing continued across all five affected provinces on 2 August; in Haut-Uele, one of 13 planned laboratories was operational." |
  add_history(3) |
  .[4].npi_description = "IPC measures were implemented and reinforced in DRC health facilities through screening and triage improvements, facility assessments, staff training and supervision, biomedical-waste management, hand hygiene, bio-cleaning, PPE use, and distribution of IPC supplies. On 2 August, teams followed and supported 27 health facilities in Ituri and trained 26 providers in Komanda; in North Kivu, they followed 66 facilities, briefed 228 providers, and supplied incomplete IPC kits to two facilities." |
  add_history(4) |
  .[5].npi_description = "Environmental decontamination was carried out around suspected and confirmed cases in DRC, covering households, health facilities, isolation rooms, ambulances, and other transport vehicles in affected provinces. On 2 August, Ituri teams opened and decontaminated 53 IPC rings, decontaminated five health facilities that had hosted confirmed cases within 48 hours, and decontaminated 53 of 136 case households within 48 hours. In Musienene, North Kivu, teams decontaminated one case household and one health facility where a case had stayed." |
  add_history(5) |
  .[6].npi_description = "Safe and dignified burial teams conducted burials and post-mortem infection-control interventions in affected DRC provinces; response staff and local Red Cross teams were trained or briefed on SDB procedures. On 2 August, teams completed 81 safe and dignified burials in Ituri and 40 in North Kivu; training of two teams in Tchomia was completed, and three ECUMER burial teams began operating in Lita." |
  add_history(6) |
  .[8].npi_description = "DRC risk communication and community engagement used door-to-door visits, mass sensitization, educational talks, local radio and recorded messages, social listening, religious and community leaders, schools, markets and transport sites to explain Ebola prevention, support alert reporting and contact follow-up, counter rumours, and promote isolation and safe burial. On 2 August, these activities continued in Ituri, North Kivu, South Kivu and Haut-Uele; South Kivu trained 1,100 community actors and 120 religious leaders and conducted 12,694 household visits, while all 34 targeted radio stations in North Kivu broadcast response messages." |
  add_history(8)
' "$summary" > "$summary_tmp"

jq '
  . as $records |
  reduce [
    {"source":"AfricaCDC","date_of_screening":"2026-08-04","file_name":"2026-07-30_bundibugyo_sitrep.pdf"},
    {"source":"AfricaCDC","date_of_screening":"2026-08-04","file_name":"2026-07-31_bundibugyo_sitrep.pdf"},
    {"source":"AfricaCDC","date_of_screening":"2026-08-04","file_name":"2026-08-01_bundibugyo_sitrep.pdf"},
    {"source":"INSP","date_of_screening":"2026-08-04","file_name":"2026-08-02_INSP_report.pdf"}
  ][] as $new ($records;
    if any(.[]; .file_name == $new.file_name) then . else . + [$new] end
  )
' "$screened" > "$screened_tmp"

jq -e 'type == "array"' "$summary_tmp" >/dev/null
jq -e 'type == "array"' "$screened_tmp" >/dev/null
chmod --reference="$summary" "$summary_tmp"
chmod --reference="$screened" "$screened_tmp"
mv "$summary_tmp" "$summary"
mv "$screened_tmp" "$screened"
trap - EXIT HUP INT TERM
