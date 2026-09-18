def history: {source: "INSP", date_report: "2026-09-11", file_name: "2026-09-10_INSP_report.pdf"};

map(
  if .location == "Tshopo Province"
     and (.pharma_description | startswith("Experimental treatment in Tshopo Province:")) then
    .report_history += [history]
    | .pharma_description += " INSP reported for 10 September 2026 (published 11 September) that 119 people in Tshopo Province had received experimental treatment, including 14 confirmed cases and 105 people receiving post-exposure prophylaxis; 68 treatments had ended, 11 had been interrupted, and 26 were ongoing."
  elif .location == "Tshopo Province (Makiso-Kisangani, Kabondo, Mangobo and Bafwasende health zones); Bas-Uele Province (Buta health zone); and Ituri Province (Gombe health zone; Bunia vaccination preparation)"
       and (.pharma_description | startswith("Launch of the compassionate Ebola vaccination process using Ervebo:")) then
    .report_history += [history]
    | .location = "Tshopo Province (Makiso-Kisangani, Kabondo, Mangobo, Tshopo, Lubunga and Bafwasende health zones); Bas-Uele Province (Buta health zone); and Ituri Province (Gombe health zone; Bunia vaccination preparation)"
    | .pharma_description += " INSP reported for 10 September 2026 (published 11 September) that 2,006 of 11,000 targeted frontline personnel and workers had been vaccinated in Tshopo Province: 1,311 in Makiso-Kisangani, 301 in Kabondo, 287 in Mangobo, 89 in Tshopo and 18 in Lubunga. Of 4,500 doses received in Tshopo, 2,500 had been deployed to health zones, with 494 doses remaining there and 1,500 held frozen at the hub. Vaccinator training continued in Bunia, Ituri Province, in preparation for vaccination of people deprived of liberty scheduled to begin on 15 September 2026. Status at reporting: vaccination ongoing in Tshopo and preparation ongoing in Bunia; the Ervebo stockout in Buta continued to temporarily suspend vaccination of frontline personnel and workers."
  elif .location == "Bafwasende health zone (Tshopo Province)"
       and (.pharma_description | startswith("Preventive treatment began for three frontline people")) then
    .report_history += [history]
    | .pharma_description += " INSP reported for 10 September 2026 (published 11 September) that two frontline people had arrived at the Bafwasende health-zone referral hospital for preventive treatment; status at reporting: presented for treatment."
  elif .location == "Lubunga health zone (Tshopo Province)"
       and (.pharma_description | startswith("Deployment of three truckloads")) then
    .report_history += [history]
    | .pharma_description += " INSP reported for 10 September 2026 (published 11 September) delivery of essential generic medicines to Lubunga health zone; status at reporting: delivered."
  elif .location == "Météo, Tshopo Province"
       and (.pharma_description | startswith("Construction of an Ebola Treatment Centre (CTE) at Météo")) then
    .report_history += [history]
    | .pharma_description += " INSP reported for 10 September 2026 (published 11 September) that the Météo CTE had been handed over by the logistics pillar to the clinical-care pillar; status at reporting: handed over."
  elif .location == "Bafwasende health zone (Tshopo Province)"
       and (.pharma_description | startswith("Construction of an Ebola Treatment Centre (CTE) in Bafwasende")) then
    .report_history += [history]
    | .pharma_description += " INSP reported for 10 September 2026 (published 11 September) continued follow-up of CTE construction in Bafwasende; status at reporting: construction ongoing."
  else . end
)
