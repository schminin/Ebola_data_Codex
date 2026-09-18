def append_history($source; $date; $file):
  if any(.report_history[]?; .file_name == $file) then .
  else .report_history += [{"source": $source, "date_report": $date, "file_name": $file}]
  end;

.[2] |= (
  .pharma_description += " Africa CDC reported continuing treatment-centre capacity constraints: as of 12 August 2026, 634 patients were in isolation or CTEs nationally and Ituri had 438 patients for 973 beds, with no standard CTE in the six affected health zones of Haut-Uele; as of 13 August, 749 patients were in isolation or CTEs nationally and Ituri had 528 patients for 985 beds; as of 14 August, 777 patients were in isolation or CTEs nationally and Ituri had 540 patients for 991 beds; and as of 15 August, 730 patients were in isolation or CTEs nationally and Ituri had 548 patients for 991 beds. WHO reported as of 16 August 2026 that 33 treatment and transit facilities with 1,184 active beds were operational nationally, with 751 patients in isolation or receiving care; facilities in Ituri remained saturated, suspected-case beds in Nord-Kivu were fully occupied, no standardized Ebola Treatment Centre was operational across the six affected health zones of Haut-Uele, and treatment capacity in Tshopo remained limited."
  | append_history("AfricaCDC"; "2026-08-13"; "2026-08-12_bundibugyo_sitrep.pdf")
  | append_history("AfricaCDC"; "2026-08-14"; "2026-08-13_bundibugyo_sitrep.pdf")
  | append_history("AfricaCDC"; "2026-08-15"; "2026-08-14_bundibugyo_sitrep.pdf")
  | append_history("AfricaCDC"; "2026-08-16"; "2026-08-15_bundibugyo_sitrep.pdf")
  | append_history("AfroWHO"; "2026-08-16"; "2026-08-16_afro_who_reports.pdf")
)
| .[4] |= (
  .pharma_description += " WHO reported as of 16 August 2026 that medicines accounted for US$0.89 million of the emergency procurement pipeline for the Bundibugyo virus disease response; status at reporting: procurement pipeline continuing as requirements expanded."
  | append_history("AfroWHO"; "2026-08-16"; "2026-08-16_afro_who_reports.pdf")
)
| .[29] |= (
  .pharma_description += " WHO reported as of 16 August 2026 that enrolment in the PARTNERS platform trial was continuing across five study sites in DR Congo; the trial evaluates MBP134, remdesivir and their combination for treatment of confirmed Bundibugyo virus disease."
  | append_history("AfroWHO"; "2026-08-16"; "2026-08-16_afro_who_reports.pdf")
)
| .[32] |= (
  .pharma_description += " WHO reported as of 16 August 2026 that the EBO-PEP study was continuing to evaluate obeldesivir as post-exposure prophylaxis for high-risk contacts and remdesivir in children and in pregnant or breastfeeding people with high-risk exposure."
  | append_history("AfroWHO"; "2026-08-16"; "2026-08-16_afro_who_reports.pdf")
)
| .[46] |= (
  .pharma_description += " WHO reported as of 16 August 2026 that the University of Oxford's Phase I BD-Ebov trial of ChAdOx1 BDBV had begun vaccinating participants in the United Kingdom on 24 July 2026 and was continuing, while Phase I trials of Moderna's mRNA-1469 candidate began in Canada on 4 August 2026; preparations for additional studies in Uganda were continuing, subject to regulatory approval."
  | append_history("AfroWHO"; "2026-08-16"; "2026-08-16_afro_who_reports.pdf")
)
| . += [{
  "source": ["AfroWHO"],
  "report_history": [{"source": "AfroWHO", "date_report": "2026-08-16", "file_name": "2026-08-16_afro_who_reports.pdf"}],
  "location": "India",
  "starting_date": null,
  "end_date": null,
  "pharma_description": "Manufacture and stockpiling by the Serum Institute of India of approximately 620,000 doses of the ChAdOx1 BDBV vaccine, including 4,000 investigational doses supplied for clinical evaluation, reported by WHO as of 16 August 2026; status at reporting: stockpiled, with investigational supply provided."
}]
