def hist($source; $date; $file):
  {source: $source, date_report: $date, file_name: $file};

def add_hist($record):
  if any(.report_history[]; .file_name == $record.file_name) then .
  else .report_history += [$record]
  end;

map(
  if . == null then .
  else .
  end
)
| to_entries
| map(
    if .key == 2 then
      .value |= (
        .pharma_description += " WHO reported as of 13 September 2026 that case-management capacity comprised 49 treatment centres/units with 1,390 active beds nationally; capacity remained uneven, and Bas-Uele still had no dedicated treatment centre."
        | add_hist(hist("AfroWHO"; null; "2026-09-13_afro_who_reports.pdf"))
      )
    elif .key == 46 then
      .value |= (
        .pharma_description += " WHO reported as of 13 September 2026 that Phase 1 trials of Oxford's ChAdOx1 and Moderna's mRNA Bundibugyo-virus vaccine candidates continued; initial results from the Oxford trial were expected by the end of September 2026."
        | add_hist(hist("AfroWHO"; null; "2026-09-13_afro_who_reports.pdf"))
      )
    elif .key == 58 then
      .value |= (
        .source |= (if index("AfroWHO") then . else . + ["AfroWHO"] end)
        | .pharma_description += " INSP reported for 13 September 2026 (published 14 September) that 128 people in Tshopo Province had received experimental treatment, including 16 confirmed cases and 112 receiving post-exposure prophylaxis; 72 treatments had ended, 11 had been interrupted and 29 were ongoing. WHO reported the same aggregate as of 13 September, describing investigational treatment or prophylaxis; status at reporting: ongoing."
        | add_hist(hist("INSP"; "2026-09-14"; "2026-09-13_INSP_report.pdf"))
        | add_hist(hist("AfroWHO"; null; "2026-09-13_afro_who_reports.pdf"))
      )
    elif .key == 67 then
      .value |= (
        .pharma_description += " INSP reported for 13 September 2026 (published 14 September) that 2,307 of 11,703 targeted people in Tshopo Province had received Ervebo vaccination: 1,448 in Makiso-Kisangani, 313 in Mangobo, 312 in Kabondo, 150 in Tshopo and 84 in Lubunga; the Bafwasende site remained inactive. It also reported receipt of 500 Ervebo doses in Buta, Bas-Uele, and ongoing preparation in Bunia, Ituri, for vaccination of people deprived of liberty from 15 September 2026. WHO reported the same Tshopo total as of 13 September and stated that preparations had been completed to initiate vaccination of frontline workers in Bunia from 15 September; status at reporting: vaccination ongoing in Tshopo and preparation ongoing in Bunia."
        | add_hist(hist("INSP"; "2026-09-14"; "2026-09-13_INSP_report.pdf"))
        | add_hist(hist("AfroWHO"; null; "2026-09-13_afro_who_reports.pdf"))
      )
    elif .key == 75 then
      .value |= (
        .location = "Bas-Uele Province (Buta, Ganga and Dingila health zones)"
        | .source |= (if index("AfroWHO") then . else . + ["AfroWHO"] end)
        | .pharma_description += " INSP reported for 13 September 2026 (published 14 September) that nine high-risk contacts in Buta and Ganga were receiving prophylaxis; it also reported follow-up of contacts using compassionate prophylaxis in Buta and Dingila and post-exposure prophylaxis for high-risk contacts in Ganga. WHO reported as of 13 September that prophylaxis for high-risk contacts was ongoing in Bas-Uele; status at reporting: ongoing."
        | add_hist(hist("INSP"; "2026-09-14"; "2026-09-13_INSP_report.pdf"))
        | add_hist(hist("AfroWHO"; null; "2026-09-13_afro_who_reports.pdf"))
      )
    else . end
  )
| map(.value)
