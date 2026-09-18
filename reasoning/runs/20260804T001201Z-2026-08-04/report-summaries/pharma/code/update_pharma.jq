def add_history($source; $date; $file):
  if any(.report_history[]; .file_name == $file) then .
  else .report_history += [{"source": $source, "date_report": $date, "file_name": $file}]
  end;

map(
  if .location == "national" and .starting_date == "2026-06-07" then
    add_history("INSP"; "2026-08-03"; "2026-08-02_INSP_report.pdf")
    | .pharma_description += " On 2 August, INSP reported 707 patients in treatment, transit and isolation facilities (335 confirmed and 372 suspected), including 468 in Ituri, 186 in North Kivu, 31 in Haut-Uélé, 2 in Tshopo and 20 in South Kivu; North Kivu remained over capacity at 131.9% occupancy."
  elif .location == "Isiro" and .starting_date == "2026-07-13" then
    (if (.source | index("INSP")) then . else .source += ["INSP"] end)
    | add_history("INSP"; "2026-08-03"; "2026-08-02_INSP_report.pdf")
    | .pharma_description = "Plans were finalized on 13 July for a permanent 100-bed Ebola Treatment Centre and an Ebola survivor clinic in Isiro, and the proposed treatment-centre site was assessed. By 2 August, clinical service had started at the Isiro Ebola Treatment Centre while fit-out work continued."
  elif .location == "national" and .starting_date == "2026-07-02" then
    add_history("AfricaCDC"; "2026-08-02"; "2026-08-01_bundibugyo_sitrep.pdf")
    | .pharma_description += " On 1 August, a research update covering PARTNERS and EBO-PEP reported follow-up of 22 participants, including 19 under product or placebo and 3 under RMD."
  elif .location == "Ituri" and .starting_date == "2026-07-13" and (.pharma_description | startswith("The ALIMA-supported EBO-PEP")) then
    add_history("AfricaCDC"; "2026-08-02"; "2026-08-01_bundibugyo_sitrep.pdf")
    | .pharma_description += " The 1 August research update covering EBO-PEP and PARTNERS reported follow-up of 22 participants, including 19 under product or placebo and 3 under RMD."
  else . end
)
