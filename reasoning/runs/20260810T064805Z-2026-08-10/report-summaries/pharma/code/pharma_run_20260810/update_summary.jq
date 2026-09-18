def aug05: {source:"INSP", date_report:"2026-08-06", file_name:"2026-08-05_INSP_report.pdf"};
def aug06: {source:"INSP", date_report:"2026-08-07", file_name:"2026-08-06_INSP_report.pdf"};
def aug07: {source:"INSP", date_report:"2026-08-08", file_name:"2026-08-07_INSP_report.pdf"};
def add_history($r):
  if any(.report_history[]; .file_name == $r.file_name) then .
  else .report_history += [$r]
  end;

(.[] | select(.location == "national" and .starting_date == "2026-06-07" and (.pharma_description | startswith("Clinical treatment capacity expanded")))) |=
  (.pharma_description += " On 5 August, INSP reported 468 patients in Ituri treatment facilities with 833 beds, 205 hospitalized patients in North Kivu, 4 in Tshopo and 17 in South Kivu; Haut-Uélé data were unavailable. On 6 August, Ituri facilities occupied 488 of 833 beds (59%), while North Kivu reported 235 cumulative admissions, including 187 confirmed cases. On 7 August, Ituri facilities held 595 patients across 860 beds (69.2%), with the Rwampara, ISTM and Nizi centres saturated; North Kivu reported 247 cumulative admissions, including 200 confirmed cases."
   | add_history(aug05) | add_history(aug06) | add_history(aug07))
|
(.[] | select(.location == "Nia-Nia" and .starting_date == "2026-07-17")) |=
  (.pharma_description = "Two tents were installed at the Nia-Nia Ebola Treatment Centre by 17 July, assembly of additional expansion tents was ongoing on 30 July, and seven tents were installed by 3 August. Finishing work on its clinical-care infrastructure continued on 5 August and remained in the finishing phase on 6 August."
   | add_history(aug05) | add_history(aug06))
|
(.[] | select(.location == "Tshopo" and .starting_date == "2026-08-03" and (.pharma_description | startswith("Construction began on a large-capacity")))) |=
  (.pharma_description = "Construction began on a large-capacity Ebola Treatment Centre in Tshopo, with the site-clearing area demarcated and workers recruited; progress was initially slowed by a site-management blockage. On 5 August, site assessment and treatment-circuit planning involved COUSP, IMC and IMA, and construction began with MSF support."
   | add_history(aug05))
|
(.[] | select(.location == "Wanie-Rukula" and .starting_date == "2026-07-30")) |=
  (.pharma_description = "Three high-risk frontline-worker contacts were receiving an unnamed experimental treatment in the Madula health area of Wanie-Rukula Health Zone; treatment continued through 31 July. By 3 August, treatment was continuing for two contacts, one of whom had been discharged; on 5 August, the report clarified that the discharged contact had received a single dose."
   | add_history(aug05))
|
(.[] | select(.location == "Tshopo" and .starting_date == "2026-08-03" and (.pharma_description | startswith("Experimental treatment continued")))) |=
  (.pharma_description = "Experimental treatment was reported for seven professional contacts of HC Kisangani; one contact’s treatment had been interrupted by 4 August, and six professionals were continuing treatment on day 6 on 5 August."
   | add_history(aug05))
|
(.[] | select(.location == "national" and .starting_date == "2026-07-02" and (.pharma_description | contains("PARTNERS clinical trial")))) |=
  (.pharma_description += " On 5 August, PARTNERS was ongoing with 60 participants: 40 at the CME Ebola Treatment Centre and 20 at the Elikya Ebola Treatment Centre."
   | add_history(aug05))
|
(.[] | select(.location == "Ituri" and .starting_date == "2026-07-13" and (.pharma_description | contains("EBO-PEP clinical study")))) |=
  (.pharma_description += " On 5 August, EBO-PEP was ongoing with 41 participants: 33 at the CME Ebola Treatment Centre and 8 at the Elikya Ebola Treatment Centre."
   | add_history(aug05))
|
. + [{
  source:["INSP"],
  report_history:[aug05],
  location:"Makiso-Kisangani",
  starting_date:"2026-08-05",
  end_date:null,
  pharma_description:"The HC Kisangani Ebola Treatment Centre was providing clinical treatment with 20 beds; four patients occupied the centre on 5 August, including two confirmed cases still under treatment."
}]
